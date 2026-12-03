"""Section 8: vectors of the Section 7 verbs from DictaBERT (D-092, ``config/section8.yaml``)."""

from __future__ import annotations

import hashlib
import os

import duckdb
import numpy as np
import pandas as pd
import yaml

from hebloc.clf import dataset
from hebloc.loc.source import Source
from hebloc.paths import ROOT

CONFIG = ROOT / "config" / "section8.yaml"
RESULTS = ROOT / "results" / "s8"
BLOCKS = ("bert_verb", "bert_context")


def config() -> dict:
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def sample_sql(instances: str) -> str:
    """The occurrences of every eligible verb (relation ``eligible``) with the smallest salted hashes."""
    cfg = config()["occurrences"]
    return f"""SELECT i.* FROM {instances} i SEMI JOIN eligible e ON e.verb = i.verb_key
        QUALIFY row_number() OVER (PARTITION BY verb_key ORDER BY md5('{cfg['salt']}' || instance_id), instance_id)
                <= {int(cfg['per_verb'])}"""


def occurrences(corpus: str) -> pd.DataFrame:
    """Sampled occurrences: verb, the text given to the model, the span of the verb's word in it, and the spans of all
    identified occurrences of the same root (``same_root``, which includes the verb itself)."""
    verbs, source, con = dataset.eligible(corpus), Source.repo(), duckdb.connect()
    con.register("eligible", verbs[["verb"]])
    instances = f"read_parquet('{dataset.instances_glob(corpus)}')"
    con.execute(f"CREATE TEMP TABLE occ AS {sample_sql(instances)}")
    con.execute(f"""CREATE TEMP TABLE near AS SELECT i.run_id, i.sent_id, i.piece_idx, i.word_idx,
        list_transform(i.members, lambda m: split_part(m, '.', 1)) AS roots FROM {instances} i SEMI JOIN occ USING (run_id, sent_id, piece_idx)""")
    con.execute("CREATE TEMP TABLE tok (run_id VARCHAR, sent_id VARCHAR, piece_idx SMALLINT, word_idx INTEGER, s INTEGER, e INTEGER, surface VARCHAR)")
    for run in source.runs(corpus):
        con.execute(f"""INSERT INTO tok SELECT t.run_id, t.sent_id, t.piece_idx, t.word_idx, t.char_start, t.char_end, t.surface
            FROM {source.tokens_sql(run, ('sent_id', 'piece_idx', 'word_idx', 'char_start', 'char_end', 'surface'))} t
            SEMI JOIN occ USING (run_id, sent_id, piece_idx)""")
    df = con.execute(f"""
        WITH piece AS (SELECT run_id, sent_id, piece_idx, min(s) AS p0, max(e) AS p1 FROM tok GROUP BY ALL),
        same AS (SELECT o.instance_id, list([t.s, t.e] ORDER BY t.s) AS same_root FROM occ o
                 JOIN near n ON n.run_id = o.run_id AND n.sent_id = o.sent_id AND n.piece_idx = o.piece_idx
                   AND list_contains(n.roots, split_part(o.verb_key, '.', 1))
                 JOIN tok t ON t.run_id = n.run_id AND t.sent_id = n.sent_id AND t.piece_idx = n.piece_idx
                   AND t.word_idx = n.word_idx GROUP BY 1)
        SELECT o.instance_id, o.verb_key AS verb, u.text_norm, p.p0, p.p1, t.s, t.e, t.surface, same.same_root
        FROM occ o JOIN tok t USING (run_id, sent_id, piece_idx, word_idx) JOIN piece p USING (run_id, sent_id, piece_idx)
        JOIN same USING (instance_id)
        JOIN (SELECT sent_id, text_norm FROM {source.units_sql(corpus, ('sent_id', 'text_norm'))} SEMI JOIN occ USING (sent_id)) u
          USING (sent_id) ORDER BY o.verb_key, o.instance_id""").df()
    n = con.execute("SELECT count(*) FROM occ").fetchone()[0]
    con.close()
    if len(df) != n or any(t[s:e] != w for t, s, e, w in zip(df.text_norm, df.s, df.e, df.surface)):
        raise RuntimeError(f"{corpus}: some verbs could not be located in the text")
    df["text"] = [t[a:b] for t, a, b in zip(df.text_norm, df.p0, df.p1)]
    df["span"] = list(zip(df.s - df.p0, df.e - df.p0))
    df["same_root"] = [[(int(s) - p, int(e) - p) for s, e in xs] for xs, p in zip(df.same_root, df.p0)]
    return df[["instance_id", "verb", "text", "span", "same_root"]]


def subwords(offsets: list[tuple[int, int]], span: tuple[int, int]) -> list[int]:
    """Positions of the sub-words that overlap a character span. Special tokens have an empty offset."""
    return [i for i, (s, e) in enumerate(offsets) if s < e and s < span[1] and e > span[0]]


def mask(ids: list[int], groups: list[list[int]], target: list[int], mask_id: int) -> tuple[list[int], int]:
    """Replace every group of sub-words (whole words) by ONE mask. Returns the new ids and the target's position."""
    first, drop = {g[0] for g in groups}, {i for g in groups for i in g}
    out, at = [], -1
    for i, t in enumerate(ids):
        if i == target[0]:
            at = len(out)
        if i in first:
            out.append(mask_id)
        elif i not in drop:
            out.append(t)
    return out, at


def load():
    """The pinned model, checked and loaded offline."""
    os.environ["HF_HUB_OFFLINE"] = os.environ["TRANSFORMERS_OFFLINE"] = "1"
    from transformers import AutoModel, AutoTokenizer

    cfg = config()["model"]
    for name, sha in cfg["sha256"].items():
        with (ROOT / cfg["dir"] / name).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != sha:
                raise RuntimeError(f"{name} differs from config/section8.yaml")
    model, info = AutoModel.from_pretrained(ROOT / cfg["dir"], add_pooling_layer=False, output_loading_info=True)
    if info["missing_keys"]:
        raise RuntimeError(f"missing weights: {info['missing_keys']}")
    return AutoTokenizer.from_pretrained(ROOT / cfg["dir"]), model.eval()


def hidden(model, items: list[tuple[list[int], list[int]]], pad_id: int, batch: int = 32) -> np.ndarray:
    """Mean of the last four layers at the given positions of each text, averaged over the positions."""
    import torch

    out = np.zeros((len(items), model.config.hidden_size))
    order = np.argsort([len(ids) for ids, _ in items], kind="stable")
    for k in range(0, len(order), batch):
        part = [items[i] for i in order[k:k + batch]]
        width = max(len(ids) for ids, _ in part)
        x = torch.tensor([ids + [pad_id] * (width - len(ids)) for ids, _ in part])
        att = torch.tensor([[1] * len(ids) + [0] * (width - len(ids)) for ids, _ in part])
        with torch.inference_mode():
            layers = model(input_ids=x, attention_mask=att, output_hidden_states=True).hidden_states[-4:]
        h = torch.stack(layers).mean(0)
        for j, (_, at) in enumerate(part):
            out[order[k + j]] = h[j, at].mean(0).numpy()
    return out


def build(corpus: str, tok, model) -> None:
    """Vectors of one corpus in ``data/clf/s8_<corpus>.parquet``, in the layout of the Section 7 feature blocks."""
    df = occurrences(corpus)
    enc = tok(list(df.text), return_offsets_mapping=True)
    full, masked, kept = [], [], []
    for i, (ids, off) in enumerate(zip(enc["input_ids"], enc["offset_mapping"])):
        target = subwords(off, df.span[i])
        groups = [g for g in (subwords(off, s) for s in df.same_root[i]) if g]
        if not target or target not in groups or len(ids) > model.config.max_position_embeddings:
            continue                                        # dropped from both versions
        ids_m, at = mask(ids, groups, target, tok.mask_token_id)
        full.append((ids, target)); masked.append((ids_m, [at])); kept.append(i)
    print(corpus, "occurrences", len(df), "used", len(kept), flush=True)
    verbs, parts = df.verb[kept].to_numpy(), []
    for block, items in zip(BLOCKS, (full, masked)):
        mean = pd.DataFrame(hidden(model, items, tok.pad_token_id)).groupby(verbs).mean()
        mean.columns = [f"d{i:03d}" for i in mean.columns]
        parts.append(mean.rename_axis("verb").reset_index().melt("verb", var_name="feature", value_name="share").assign(block=block))
        print(corpus, block, "done", flush=True)
    n = pd.Series(verbs).value_counts()
    out = pd.concat(parts, ignore_index=True)
    out["n"] = out.verb.map(n)
    out[["block", "feature", "verb", "n", "share"]].to_parquet(dataset.OUT / f"s8_{corpus}.parquet", index=False)
    stats = {"corpus": corpus, "verbs": len(n), "sampled": len(df), "used": len(kept), "min_per_verb": int(n.min())}
    pd.DataFrame([stats]).to_csv(dataset.OUT / f"s8_{corpus}.csv", index=False)
