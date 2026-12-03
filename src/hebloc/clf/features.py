"""Feature vectors of Section 7: for every verb, the share of its occurrences in which each feature appears."""

from __future__ import annotations

import tempfile
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

from hebloc.clf import dataset
from hebloc.loc.source import Source
from hebloc.loc.tree import pron_prep_sql
from hebloc.paths import ROOT

TOKEN_COLUMNS = ("sent_id", "piece_idx", "word_idx", "form", "host", "lemma", "upos", "gender", "number", "person",
                 "tense", "prefix", "prefix_upos", "suffix", "head", "deprel")
WINDOWS = (1, 2, 3)
PATHS = (2, 3)
MORPH = ("gender", "number", "person", "tense")


def vector_types() -> dict[str, list[str]]:
    """The 30 vector types of ``config/section7.yaml``: name -> the feature blocks it is made of."""
    out: dict[str, list[str]] = {}
    for item in dataset.config()["vectors"]:
        if "families" in item:
            out |= {f"{f}_{c}": [f"{f}_{c}"] for f in item["families"] for c in item["contexts"]}
        elif "tree_paths" in item:
            out |= {f"path_{k}": [f"path_{k}"] for k in item["tree_paths"]}
        elif "combinations" in item:
            for fams in item["combinations"]:
                out["+".join(fams)] = [f if f in ("own_morph", "word2vec") else f"{f}_arc" for f in fams]
        else:
            out |= {name: [name] for name in item}
    return out


def _features_sql(rel: str, side: str, dist: str) -> str:
    """Long rows (occ, verb, family, feature, dist) of the context words in ``rel``."""
    val = {"word": ["form"], "lemma": ["lemma"], "pos": ["upos"], "syntax": ["syn"],
           "morph": [f"'{m}=' || {m}" for m in MORPH]}
    return " UNION ALL ".join(
        f"SELECT occ, verb, '{fam}' AS family, {side} || ':' || {v} AS feature, {dist} AS dist FROM {rel} "
        f"WHERE {v} IS NOT NULL" for fam, vs in val.items() for v in vs)


def count_run(con: duckdb.DuckDBPyConnection, occurrences: str, tokens: str) -> pd.DataFrame:
    """Counts of one parse run. ``occurrences``: verb, sent_id, piece_idx, word_idx. ``tokens``: TOKEN_COLUMNS."""
    con.execute(f"CREATE OR REPLACE TEMP TABLE occ AS SELECT row_number() OVER () AS occ, * FROM {occurrences}")
    con.execute(f"""CREATE OR REPLACE TEMP TABLE raw AS SELECT {', '.join(TOKEN_COLUMNS)} FROM {tokens}
                    SEMI JOIN occ USING (sent_id, piece_idx)""")
    # syn = dependency relation, with its preposition (the same reading of prepositions as hebloc.loc.tree)
    con.execute(f"""CREATE OR REPLACE TEMP TABLE tk AS
        WITH cw AS (SELECT sent_id, piece_idx, head AS word_idx, string_agg(host, ' ' ORDER BY word_idx) AS case_word
                    FROM raw WHERE deprel = 'case' GROUP BY ALL)
        SELECT r.* EXCLUDE (lemma), CASE WHEN r.lemma = '[BLANK]' THEN r.host ELSE r.lemma END AS lemma,
          r.deprel || coalesce('+' || CASE
            WHEN r.upos IN ('ADP', 'PRON') AND r.suffix = 'PRON' AND (r.deprel LIKE 'obl%' OR r.deprel = 'nmod')
              THEN {pron_prep_sql('r.form', 'r.lemma')}
            WHEN list_contains(r.prefix_upos, 'ADP') THEN regexp_extract(r.prefix, '([בלמכ])[^בלמכ]*$', 1)
            ELSE cw.case_word END, '') AS syn,
          row_number() OVER (PARTITION BY r.sent_id, r.piece_idx ORDER BY r.word_idx) AS pos
        FROM raw r LEFT JOIN cw USING (sent_id, piece_idx, word_idx) WHERE r.upos <> 'PUNCT'""")
    con.execute("""CREATE OR REPLACE TEMP TABLE v AS SELECT o.occ, o.verb, t.* FROM occ o
                   JOIN tk t USING (sent_id, piece_idx, word_idx)""")
    near = """SELECT v.occ, v.verb, CASE WHEN t.pos < v.pos THEN 'before' ELSE 'after' END AS side,
                     abs(t.pos - v.pos) AS dist, t.* FROM v JOIN tk t USING (sent_id, piece_idx)
              WHERE t.pos BETWEEN v.pos - 3 AND v.pos + 3 AND t.pos <> v.pos"""
    arc = """SELECT v.occ, v.verb, 'child' AS side, t.* FROM v JOIN tk t
               ON t.sent_id = v.sent_id AND t.piece_idx = v.piece_idx AND t.head = v.word_idx
             UNION ALL
             SELECT v.occ, v.verb, 'parent' AS side, t.* REPLACE (v.syn AS syn) FROM v JOIN tk t
               ON t.sent_id = v.sent_id AND t.piece_idx = v.piece_idx AND t.word_idx = v.head"""
    path = """WITH k AS (SELECT * FROM tk WHERE deprel NOT LIKE 'case%'),
              p1 AS (SELECT v.occ, v.verb, k.sent_id, k.piece_idx, k.word_idx, k.syn AS feature, 1 AS dist FROM v JOIN k
                       ON k.sent_id = v.sent_id AND k.piece_idx = v.piece_idx AND k.head = v.word_idx),
              p2 AS (SELECT p.occ, p.verb, k.sent_id, k.piece_idx, k.word_idx, p.feature || '>' || k.syn AS feature,
                       2 AS dist FROM p1 p JOIN k
                       ON k.sent_id = p.sent_id AND k.piece_idx = p.piece_idx AND k.head = p.word_idx),
              p3 AS (SELECT p.occ, p.verb, k.sent_id, k.piece_idx, k.word_idx, p.feature || '>' || k.syn AS feature,
                       3 AS dist FROM p2 p JOIN k
                       ON k.sent_id = p.sent_id AND k.piece_idx = p.piece_idx AND k.head = p.word_idx)
              SELECT occ, verb, 'path' AS family, feature, dist
              FROM (FROM p1 UNION ALL FROM p2 UNION ALL FROM p3)"""
    own = " UNION ALL ".join(
        f"SELECT occ, verb, 'own_morph' AS family, '{m}=' || {m} AS feature, 0 AS dist FROM v WHERE {m} IS NOT NULL"
        for m in (*MORPH, "suffix"))
    form = "SELECT occ, verb, 'form' AS family, form AS feature, 0 AS dist FROM v"
    parts = []
    for block, sql in (("w", f"WITH near AS ({near}) {_features_sql('near', 'side', 'dist')}"),
                       ("arc", f"WITH arc AS ({arc}) {_features_sql('arc', 'side', '0')}"),
                       ("path", path), ("own", own), ("form", form)):
        # a feature counts once per occurrence, at its smallest distance
        parts.append(con.execute(f"""SELECT '{block}' AS block, family, feature, verb, dist, count(*) AS n FROM
            (SELECT occ, verb, family, feature, min(dist) AS dist FROM ({sql}) GROUP BY ALL) GROUP BY ALL""").df())
    return pd.concat(parts, ignore_index=True)


def blocks(con: duckdb.DuckDBPyConnection, verbs: pd.DataFrame) -> duckdb.DuckDBPyRelation:
    """All features (block, feature, verb, n, share) from the counts in relation ``c`` (one or more parse runs).
    ``verbs``: verb, binyan, occurrences. The limit on their number is applied in training (``select``)."""
    con.register("verbs", verbs[["verb", "binyan", "occurrences"]])
    sel = [f"SELECT family || '_w{k}' AS block, feature, verb, n FROM c WHERE block = 'w' AND dist <= {k}" for k in WINDOWS]
    sel += ["SELECT family || '_arc' AS block, feature, verb, n FROM c WHERE block = 'arc'",
            "SELECT family AS block, feature, verb, n FROM c WHERE block = 'own'"]
    sel += [f"SELECT 'path_{k}' AS block, feature, verb, n FROM c WHERE block = 'path' AND dist <= {k}" for k in PATHS]
    return con.sql(f"""
        WITH s AS (SELECT block, feature, verb, sum(n)::BIGINT AS n FROM ({' UNION ALL '.join(sel)}) GROUP BY ALL)
        SELECT s.block, s.feature, s.verb, s.n, s.n / v.occurrences AS share FROM s JOIN verbs v USING (verb)
        UNION ALL SELECT 'own_morph', 'binyan=' || binyan, verb, occurrences, 1.0 FROM verbs""")


def load_word2vec(words: set[str]) -> dict[str, np.ndarray]:
    path = ROOT / dataset.config()["word2vec"]["file"]
    out = {}
    with path.open(encoding="utf-8") as f:
        next(f)
        for line in f:
            word, _, rest = line.partition(" ")
            if word in words:
                out[word] = np.array(rest.split(), dtype=float)
    return out


def word2vec_block(forms: pd.DataFrame, vectors: dict[str, np.ndarray]) -> pd.DataFrame:
    """Average vector of each verb's written forms, weighted by frequency; verbs without any vector are left out."""
    forms = forms[forms.feature.isin(list(vectors))].sort_values(["verb", "feature"])
    rows = []
    for verb, g in forms.groupby("verb"):
        mean = np.average([vectors[w] for w in g.feature], axis=0, weights=g.n)
        rows += [("word2vec", f"d{i:03d}", verb, x) for i, x in enumerate(mean)]
    return pd.DataFrame(rows, columns=["block", "feature", "verb", "share"])


def build(corpus: str) -> None:
    """Build and save all feature blocks of one corpus in ``data/clf/<corpus>.parquet``."""
    verbs, source, con = dataset.eligible(corpus), Source.repo(), duckdb.connect()
    con.register("eligible", verbs[["verb"]])
    dataset.OUT.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.TemporaryDirectory(dir=dataset.OUT, ignore_cleanup_errors=True)
    for run in source.runs(corpus):
        occ = f"""(SELECT i.verb_key AS verb, i.sent_id, i.piece_idx, i.word_idx
                   FROM read_parquet('{dataset.instances_glob(corpus)}') i JOIN eligible e ON e.verb = i.verb_key
                   WHERE i.run_id = '{run.run_id}')"""
        df = count_run(con, occ, source.tokens_sql(run, TOKEN_COLUMNS))
        df.to_parquet(Path(tmp.name) / f"{run.run_id}.parquet", index=False)
        print(corpus, run.run_id, len(df), flush=True)
    con.execute(f"CREATE VIEW c AS SELECT * FROM read_parquet('{Path(tmp.name).as_posix()}/*.parquet')")
    forms = con.execute("SELECT verb, feature, sum(n)::BIGINT AS n FROM c WHERE block = 'form' GROUP BY ALL").df()
    found = forms.groupby("verb")["n"].sum()
    if not (found.reindex(verbs.verb).to_numpy() == verbs.occurrences.to_numpy()).all():
        raise RuntimeError(f"{corpus}: some occurrences were not found in the parsed tokens")
    con.register("w2v", word2vec_block(forms, load_word2vec(set(forms.feature))))
    blocks(con, verbs).create_view("b")
    con.execute(f"""COPY (SELECT * FROM b UNION ALL SELECT block, feature, verb, 1, share FROM w2v
                          ORDER BY block, feature, verb) TO '{(dataset.OUT / f"{corpus}.parquet").as_posix()}' (FORMAT parquet)""")
    con.close()
    tmp.cleanup()


def select(path: Path, verbs: list[str], fold: np.ndarray) -> tuple[pd.DataFrame, dict[int, pd.MultiIndex]]:
    """For every fold, the features of each block found with the most TRAINING verbs (at most ``max_features``).
    Neither the labels nor the held-out verbs are used. Returns the rows of all chosen features, and the choice per fold."""
    con, limit, chosen = duckdb.connect(), int(dataset.config()["max_features"]), {}
    con.register("v", pd.DataFrame({"verb": verbs, "fold": fold}))
    con.execute(f"CREATE TEMP TABLE p AS SELECT p.*, v.fold FROM read_parquet('{path.as_posix()}') p JOIN v USING (verb)")
    con.execute("CREATE TEMP TABLE chosen (fold INTEGER, block VARCHAR, feature VARCHAR)")
    for f in np.unique(fold):
        con.execute(f"""INSERT INTO chosen SELECT {int(f)}, block, feature FROM p WHERE fold <> {int(f)} GROUP BY block, feature
            QUALIFY row_number() OVER (PARTITION BY block ORDER BY count(*) DESC, sum(n) DESC, feature) <= {limit}""")
        chosen[int(f)] = pd.MultiIndex.from_frame(con.execute("SELECT block, feature FROM chosen WHERE fold = ?", [int(f)]).df())
    rows = con.execute("""SELECT block, feature, verb, share FROM p SEMI JOIN chosen USING (block, feature)
                          ORDER BY block, feature, verb""").df()
    con.close()
    return rows, chosen


def matrix(features: pd.DataFrame, verbs: list[str], block_names: list[str]) -> pd.DataFrame:
    """One row per verb, one column per (block, feature). A missing feature is 0; a verb without a word2vec vector is NaN (filled during training)."""
    parts = []
    for b in block_names:
        m = features[features.block == b].pivot(index="verb", columns="feature", values="share").reindex(verbs)
        parts.append((m if b == "word2vec" else m.fillna(0.0)).astype(float))
    return pd.concat(parts, axis=1, keys=block_names)
