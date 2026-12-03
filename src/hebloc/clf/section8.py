"""Section 8: do DictaBERT vectors improve the Section 7 classifiers? ``python -m hebloc.clf.section8 embed|train``."""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from hebloc.clf import dataset, embed, features, train
from hebloc.paths import CORPORA

COMBINED = "bert_verb+own_morph"
NEW = [*embed.BLOCKS, COMBINED]
REFERENCES = ["always_A", "frequency", "word2vec", "own_morph"]


def combined(xs: list[np.ndarray], fold: np.ndarray, labelings: np.ndarray, keeps: list[dict | None]) -> np.ndarray:
    """As ``train.held_out``, with the class probabilities of one classifier per matrix averaged equally."""
    out = np.empty_like(labelings)
    for f in np.unique(fold):
        test = fold == f
        kept = [x if k is None else x[:, k[f]] for x, k in zip(xs, keeps)]
        zs = [train.prepare(x[~test], x[test]) for x in kept]
        for i, y in enumerate(labelings):
            models = [train.classifier().fit(a, y[~test]) for a, _ in zs]
            prob = sum(m.predict_proba(b) for m, (_, b) in zip(models, zs))
            out[i, test] = models[0].classes_[prob.argmax(1)]
    return out


def confusion(y: np.ndarray, pred: np.ndarray, groups: np.ndarray, n_groups: int) -> np.ndarray:
    """Counts (group, true class, predicted class)."""
    out, code = np.zeros((n_groups, 3, 3)), {c: i for i, c in enumerate(train.LABELS)}
    np.add.at(out, (groups, [code[c] for c in y], [code[c] for c in pred]), 1)
    return out


def macro_f1(c: np.ndarray) -> np.ndarray:
    """Macro-F1 of confusion matrices (..., true, predicted); a class without verbs and predictions counts 0."""
    total = c.sum(-1) + c.sum(-2)
    return np.divide(2 * np.diagonal(c, axis1=-2, axis2=-1), total, out=np.zeros_like(total), where=total > 0).mean(-1)


def root_weights(roots: pd.DataFrame, n: int, seed: int) -> np.ndarray:
    """How often each root is drawn in every bootstrap sample: (n, roots), drawn within the strata."""
    rng, out = np.random.default_rng(seed), np.zeros((n, len(roots)))
    for _, idx in sorted(roots.groupby("stratum").indices.items()):
        out[:, idx] = rng.multinomial(len(idx), np.full(len(idx), 1 / len(idx)), size=n)
    return out


def compare(pred: pd.DataFrame) -> pd.DataFrame:
    """The planned comparisons: macro-F1 difference averaged over the corpora, with root-cluster intervals.
    ``pred``: corpus, vector, verb, root, label, predicted."""
    cfg = embed.config()["evaluation"]
    boot = cfg["bootstrap"]
    roots = pred.groupby("root").label.agg(lambda s: "|".join(sorted(set(s)))).rename("stratum").reset_index()
    group = dict(zip(roots.root, range(len(roots))))
    w, rows = root_weights(roots, boot["samples"], boot["seed"]), []
    alpha = (1 - boot["joint_confidence"]) / len(cfg["comparisons"])
    corpora = sorted(pred.corpus.unique())
    f1 = {}                                                 # vector -> (observed per corpus, bootstrap mean over corpora)
    for v in sorted({v for pair in cfg["comparisons"] for v in pair}):
        cs = [confusion(g.label, g.predicted, g.root.map(group).to_numpy(), len(roots))
              for g in (pred[(pred.vector == v) & (pred.corpus == c)] for c in corpora)]
        f1[v] = (np.array([macro_f1(c.sum(0)) for c in cs]), np.mean([macro_f1(np.tensordot(w, c, 1)) for c in cs], axis=0))
    for a, b in cfg["comparisons"]:
        low, high = np.quantile(f1[a][1] - f1[b][1], [alpha / 2, 1 - alpha / 2])
        diff = f1[a][0] - f1[b][0]
        rows.append({"new": a, "reference": b, "f1_new": f1[a][0].mean(), "f1_reference": f1[b][0].mean(), "difference": diff.mean(),
                     "low": low, "high": high, "improvement": low > 0, **{f"difference_{c}": d for c, d in zip(corpora, diff)}})
    return pd.DataFrame(rows)


def run() -> None:
    cfg, table = dataset.config()["evaluation"], dataset.verb_table()
    s7 = pd.read_csv(dataset.RESULTS / "predictions.csv", encoding="utf-8-sig")
    all_scores, all_preds = [], []
    for corpus in CORPORA:
        bert = pd.read_parquet(dataset.OUT / f"s8_{corpus}.parquet")
        for name in ("all", "common"):
            verbs = table[(table.corpus == corpus) & (table.common | (name == "all"))].reset_index(drop=True)
            ids, y = list(verbs.verb), verbs.label.to_numpy(dtype="U3")
            fold = train.make_folds(y, verbs.root.to_numpy(), cfg["folds"], cfg["seed"])
            feats, chosen = features.select(dataset.OUT / f"{corpus}.parquet", ids, fold)
            mats = {v: features.matrix(feats, ids, b) for v, b in features.vector_types().items()}
            keep = {v: {f: m.columns.isin(c) for f, c in chosen.items()} for v, m in mats.items()}
            x = {v: m.to_numpy() for v, m in mats.items()} | {b: features.matrix(bert, ids, [b]).to_numpy() for b in embed.BLOCKS}
            if any(np.isnan(x[b]).any() for b in embed.BLOCKS):
                raise RuntimeError(f"{corpus}: a verb has no DictaBERT vector")
            labelings = np.vstack([y, train.shuffled(y, fold, cfg["label_shuffles"], cfg["seed"])])
            jobs = [delayed(train.held_out)(m, fold, labelings, keep.get(v)) for v, m in x.items()]
            jobs.append(delayed(combined)([x["bert_verb"], x["own_morph"]], fold, labelings, [None, keep["own_morph"]]))
            preds = dict(zip([*x, COMBINED], Parallel(n_jobs=-2)(jobs)))
            old = s7[(s7.verbs == name) & (s7.corpus == corpus)].pivot(index="verb", columns="vector", values="predicted").loc[ids]
            changed = [v for v in mats if not (old[v].to_numpy() == preds[v][0]).all()]
            if changed:
                raise RuntimeError(f"{corpus} {name}: Section 7 is not reproduced for {changed}")
            best = np.max([[train.scores(t, p)["f1"] for t, p in zip(labelings[1:], a[1:])] for a in preds.values()], axis=0)
            held = {v: old[v].to_numpy() for v in REFERENCES} | {v: preds[v][0] for v in NEW}
            s = pd.DataFrame([{"verbs": name, "corpus": corpus, "vector": v, **train.scores(y, p)} for v, p in held.items()])
            s["chance_f1"] = np.quantile(best, 0.95)
            s["sufficient"] = (s.f1 > max(s.f1[:2].max(), s.chance_f1[0])) & s.vector.isin(NEW)
            all_scores.append(s)
            all_preds += [verbs[["verb", "root", "binyan", "label"]].assign(verbs=name, corpus=corpus, vector=v, predicted=p) for v, p in held.items()]
            print(corpus, name, len(verbs), flush=True)
    preds = pd.concat(all_preds, ignore_index=True)
    embed.RESULTS.mkdir(parents=True, exist_ok=True)
    for df, file in ((pd.concat(all_scores), "scores.csv"), (compare(preds[preds.verbs == "all"]), "comparisons.csv"),
                     (preds[["verbs", "corpus", "vector", "verb", "binyan", "label", "predicted"]], "predictions.csv"),
                     (pd.concat([pd.read_csv(dataset.OUT / f"s8_{c}.csv") for c in CORPORA]), "occurrences.csv")):
        df.to_csv(embed.RESULTS / file, index=False, encoding="utf-8-sig", lineterminator="\n", float_format="%.4f")


def main() -> None:
    ap = argparse.ArgumentParser(prog="hebloc.clf.section8")
    ap.add_argument("cmd", choices=["embed", "train"])
    ap.add_argument("corpora", nargs="*")
    args = ap.parse_args()
    if args.cmd == "train":
        return run()
    tok, model = embed.load()
    for c in args.corpora or CORPORA:
        embed.build(c, tok, model)


if __name__ == "__main__":
    main()
