"""Section 8: locating and masking the verb, the model vectors, and the root-cluster comparison."""

import duckdb
import numpy as np
import pandas as pd
import pytest

from hebloc.clf import embed, section8, train

# [CLS] w0 | verb = 3 sub-words | w4 | same root again = 2 sub-words | [SEP]
OFFSETS = [(0, 0), (0, 3), (4, 5), (5, 7), (7, 9), (10, 12), (13, 15), (15, 18), (0, 0)]
IDS = [2, 10, 11, 12, 13, 14, 15, 16, 3]


def test_all_subwords_of_the_verb_are_found():
    assert embed.subwords(OFFSETS, (4, 9)) == [2, 3, 4]
    assert embed.subwords(OFFSETS, (0, 3)) == [1]          # special tokens are never part of a word


def test_masking_hides_the_whole_word_and_its_length():
    ids, at = embed.mask(IDS, [[2, 3, 4], [6, 7]], [2, 3, 4], 99)
    assert ids == [2, 10, 99, 14, 99, 3] and at == 2
    ids, at = embed.mask(IDS, [[2, 3, 4], [6, 7]], [6, 7], 99)
    assert ids == [2, 10, 99, 14, 99, 3] and at == 4


def test_vectors_average_the_last_four_layers_and_ignore_padding():
    torch = pytest.importorskip("torch")
    from transformers import BertConfig, BertModel

    torch.manual_seed(0)
    cfg = BertConfig(vocab_size=100, hidden_size=8, num_hidden_layers=5, num_attention_heads=2, intermediate_size=16)
    model = BertModel(cfg, add_pooling_layer=False).eval()
    got = embed.hidden(model, [(IDS, [2, 3, 4]), ([2, 10, 3], [1])], pad_id=0)
    with torch.inference_mode():
        layers = model(input_ids=torch.tensor([IDS]), output_hidden_states=True).hidden_states[-4:]
    want = torch.stack(layers).mean(0)[0, [2, 3, 4]].mean(0).numpy()
    assert np.allclose(got[0], want, atol=1e-5)


def test_sampling_is_limited_and_repeatable(monkeypatch):
    cfg = embed.config()
    cfg["occurrences"]["per_verb"] = 3
    monkeypatch.setattr(embed, "config", lambda: cfg)
    con = duckdb.connect()
    con.register("eligible", pd.DataFrame({"verb": ["v"]}))
    con.register("i1", pd.DataFrame({"verb_key": ["v"] * 9 + ["w"], "instance_id": [f"x{i}" for i in range(10)]}))
    first = con.execute(embed.sample_sql("i1")).df()
    assert len(first) == 3 and set(first.verb_key) == {"v"}
    con.register("i2", pd.DataFrame({"verb_key": ["v"] * 9, "instance_id": [f"x{i}" for i in reversed(range(9))]}))
    assert set(con.execute(embed.sample_sql("i2")).df().instance_id) == set(first.instance_id)


def test_macro_f1_equals_the_section_7_measure():
    y, p = np.array(["A", "A", "A/B", "B", "B"]), np.array(["A", "B", "A/B", "A", "B"])
    c = section8.confusion(y, p, np.array([0, 1, 1, 2, 3]), 4)
    assert section8.macro_f1(c.sum(0)) == pytest.approx(train.scores(y, p)["f1"])


def test_bootstrap_draws_whole_roots_within_strata():
    roots = pd.DataFrame({"root": list("abcde"), "stratum": ["A", "A", "A", "B", "B"]})
    w = section8.root_weights(roots, 50, 1)
    assert (w[:, :3].sum(1) == 3).all() and (w[:, 3:].sum(1) == 2).all()


def test_comparison_finds_a_clear_improvement_and_no_difference():
    rng, rows = np.random.default_rng(0), []
    for corpus in ("x", "y"):
        for i in range(60):
            label = train.LABELS[i % 3]
            for v in ("bert_verb", "own_morph", "word2vec", "bert_verb+own_morph"):
                guess = label if v == "bert_verb" else "A" if v == "word2vec" else train.LABELS[(i + i // 3) % 3]
                rows.append((corpus, v, f"v{i}", f"r{i // 2}", label, guess))
    out = section8.compare(pd.DataFrame(rows, columns=["corpus", "vector", "verb", "root", "label", "predicted"]))
    assert out.improvement.tolist() == [True, True, False]
    assert out.difference[2] == out.low[2] == out.high[2] == 0


def test_combined_classifier_averages_probabilities():
    y = np.array(["A", "A/B", "B"] * 10, dtype="U3")
    x = np.array([[float(i % 3 == k) for k in range(3)] for i in range(30)])
    fold = np.repeat(np.arange(10), 3)
    assert (section8.combined([x, x], fold, y[None], [None, None])[0] == y).all()
    assert (section8.combined([x, x], fold, y[None], [None, None]) == train.held_out(x, fold, y[None])).all()
