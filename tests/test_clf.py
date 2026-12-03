"""Section 7: the feature vectors are checked against hand-computed values on a tiny parsed sentence."""

import duckdb
import numpy as np
import pandas as pd
import pytest
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from hebloc.clf import dataset, features, train


def tok(sent, i, form, lemma, upos, head, deprel, prefix=None, suffix=None, **kw):
    return dict(sent_id=sent, piece_idx=0, word_idx=i, form=form, host=form, lemma=lemma, upos=upos, head=head,
                deprel=deprel, prefix=prefix, prefix_upos=["ADP"] if prefix else [], suffix=suffix,
                gender=kw.get("gender"), number=kw.get("number"), person=None, tense=kw.get("tense"))


# s1: "דני מילא , מים במיכל"   s2: "מילא על הר"
TOKENS = pd.DataFrame([
    tok("s1", 0, "דני", "דני", "PROPN", 1, "nsubj"),
    tok("s1", 1, "מילא", "מילא", "VERB", -1, "root", gender="Masc", tense="Past"),
    tok("s1", 2, ",", ",", "PUNCT", 1, "punct"),
    tok("s1", 3, "מים", "מים", "NOUN", 1, "obj", number="Plur"),
    tok("s1", 4, "במיכל", "מיכל", "NOUN", 1, "obl", prefix="ב"),
    tok("s2", 0, "מילא", "[BLANK]", "VERB", -1, "root", tense="Past"),
    tok("s2", 1, "על", "על", "ADP", 2, "case"),
    tok("s2", 2, "הר", "הר", "NOUN", 0, "obl"),
])


@pytest.fixture()
def shares():
    con = duckdb.connect()
    con.register("tokens", TOKENS)
    con.register("occurrences", pd.DataFrame({"verb": ["v", "v"], "sent_id": ["s1", "s2"], "piece_idx": [0, 0],
                                              "word_idx": [1, 0]}))
    con.register("c", features.count_run(con, "occurrences", "tokens"))
    out = features.blocks(con, pd.DataFrame({"verb": ["v"], "binyan": ["Intensive"], "occurrences": [2]})).df()
    return {b: dict(zip(g.feature, g.share)) for b, g in out.groupby("block")}


def test_windows_skip_punctuation_and_keep_sides_apart(shares):
    assert shares["word_w1"] == {"before:דני": 0.5, "after:מים": 0.5, "after:על": 0.5}
    assert shares["word_w2"] == {"before:דני": 0.5, "after:מים": 0.5, "after:במיכל": 0.5, "after:על": 0.5, "after:הר": 0.5}
    assert shares["pos_w2"] == {"before:PROPN": 0.5, "after:NOUN": 1.0, "after:ADP": 0.5}   # once per occurrence


def test_arcs_syntax_and_paths(shares):
    assert shares["syntax_arc"] == {"child:nsubj": 0.5, "child:obj": 0.5, "child:obl+ב": 0.5, "child:obl+על": 0.5}
    assert shares["path_2"] == {"nsubj": 0.5, "obj": 0.5, "obl+ב": 0.5, "obl+על": 0.5}
    assert shares["own_morph"] == {"gender=Masc": 0.5, "tense=Past": 1.0, "binyan=Intensive": 1.0}


def test_thirty_vector_types():
    assert len(features.vector_types()) == 30


def test_features_are_chosen_from_the_training_verbs_only(tmp_path, monkeypatch):
    cfg = dataset.config() | {"max_features": 1}
    monkeypatch.setattr(dataset, "config", lambda: cfg)
    rows = [("x", "a"), ("x", "b"), ("x", "c"), ("y", "d"), ("y", "e")]      # x: 3 verbs of fold 0 ; y: 2 verbs of fold 1
    df = pd.DataFrame([{"block": "b", "feature": f, "verb": v, "n": 1, "share": 1.0} for f, v in rows])
    df.to_parquet(tmp_path / "f.parquet", index=False)
    feats, chosen = features.select(tmp_path / "f.parquet", list("abcde"), np.array([0, 0, 0, 1, 1]))
    assert {f: c.tolist() for f, c in chosen.items()} == {0: [("b", "y")], 1: [("b", "x")]}
    assert set(feats.feature) == {"x", "y"}


def test_word2vec_is_weighted_by_frequency():
    forms = pd.DataFrame({"verb": ["v", "v", "v"], "feature": ["a", "b", "unknown"], "n": [3, 1, 9]})
    out = features.word2vec_block(forms, {"a": np.array([1.0, 0.0]), "b": np.array([0.0, 1.0])})
    assert out.share.tolist() == [0.75, 0.25]


def test_labels_come_from_the_paper_only():
    lex = dataset.lexicon()
    assert lex.label.value_counts().to_dict() == {"A": 96, "A/B": 45, "B": 37}


def synthetic(signal: float):
    rng = np.random.default_rng(1)
    y = np.array(["A"] * 60 + ["A/B"] * 30 + ["B"] * 10)
    x = rng.normal(size=(100, 300))
    x[:, :3] += signal * (y[:, None] == np.array(train.LABELS))
    verbs = pd.DataFrame({"verb": [f"v{i}" for i in range(100)], "root": [f"r{i // 2}" for i in range(100)],
                          "binyan": "Simple", "label": y, "occurrences": 10})
    return x, verbs


def test_training_finds_a_planted_signal_and_nothing_in_noise(monkeypatch):
    cfg = dataset.config()
    cfg["evaluation"]["label_shuffles"] = 20
    monkeypatch.setattr(dataset, "config", lambda: cfg)
    for signal, expected in ((8.0, True), (0.0, False)):
        x, verbs = synthetic(signal)
        table, _ = train.evaluate({"x": x}, verbs, jobs=1)
        assert table.set_index("vector").sufficient["x"] == expected


def test_folds_keep_roots_together_and_rotation_changes_nothing():
    x, verbs = synthetic(2.0)
    y, roots = verbs.label.to_numpy(dtype="U3"), verbs.root.to_numpy()
    fold = train.make_folds(y, roots, 10, 7)
    assert pd.Series(fold).groupby(roots).nunique().max() == 1
    test = fold == 0
    a, b = train.prepare(x[~test], x[test])
    plain = make_pipeline(StandardScaler(), train.classifier()).fit(x[~test], y[~test])
    assert np.allclose(train.classifier().fit(a, y[~test]).predict_proba(b), plain.predict_proba(x[test]), atol=1e-2)
