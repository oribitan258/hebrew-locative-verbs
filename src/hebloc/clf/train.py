"""Training and evaluation of Section 7: one classifier per vector type, tested only on held-out verbs."""

from __future__ import annotations

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from hebloc.clf import dataset, features
from hebloc.paths import CORPORA

LABELS = ["A", "A/B", "B"]


def make_folds(y: np.ndarray, roots: np.ndarray, k: int, seed: int) -> np.ndarray:
    """Fold number of every verb: stratified by label, verbs of one root together."""
    fold = np.empty(len(y), dtype=int)
    for i, (_, test) in enumerate(StratifiedGroupKFold(k, shuffle=True, random_state=seed).split(y, y, roots)):
        fold[test] = i
    return fold


def prepare(train: np.ndarray, test: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Fill and standardize with the training verbs only, then rotate to at most len(train) dimensions.
    L2 logistic regression gives the same predictions after a rotation; it is only faster."""
    pre = make_pipeline(SimpleImputer(keep_empty_features=True), StandardScaler()).fit(train)
    train, test = pre.transform(train), pre.transform(test)
    axes = np.linalg.svd(train, full_matrices=False)[2].T
    return train @ axes, test @ axes


def classifier() -> LogisticRegression:
    return LogisticRegression(C=1.0, class_weight="balanced", max_iter=1000)


def held_out(x: np.ndarray, fold: np.ndarray, labelings: np.ndarray, keep: dict[int, np.ndarray] | None = None) -> np.ndarray:
    """Held-out predictions for each labeling (row) of the verbs. ``keep``: the columns chosen in each fold."""
    out = np.empty_like(labelings)
    for f in np.unique(fold):
        test = fold == f
        xf = x if keep is None else x[:, keep[f]]
        z_train, z_test = prepare(xf[~test], xf[test])
        for i, y in enumerate(labelings):
            out[i, test] = classifier().fit(z_train, y[~test]).predict(z_test)
    return out


def scores(y: np.ndarray, pred: np.ndarray) -> dict[str, float]:
    p, r, f, _ = precision_recall_fscore_support(y, pred, labels=LABELS, zero_division=0)
    out = {"accuracy": accuracy_score(y, pred), "precision": p.mean(), "recall": r.mean(), "f1": f.mean()}
    for i, c in enumerate(LABELS):
        out |= {f"precision_{c}": p[i], f"recall_{c}": r[i], f"f1_{c}": f[i]}
    return out


def shuffled(y: np.ndarray, fold: np.ndarray, n: int, seed: int) -> np.ndarray:
    """``n`` label shuffles inside the folds, so every fold keeps its class sizes."""
    rng, out = np.random.default_rng(seed), np.tile(y, (n, 1))
    for row in out:
        for f in np.unique(fold):
            row[fold == f] = rng.permutation(row[fold == f])
    return out


def evaluate(matrices: dict[str, np.ndarray], verbs: pd.DataFrame, jobs: int = -2,
             keep: dict[str, dict[int, np.ndarray]] | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Scores and held-out predictions of all classifiers and baselines on the same folds."""
    cfg = dataset.config()["evaluation"]
    y = verbs.label.to_numpy(dtype="U3")
    fold = make_folds(y, verbs.root.to_numpy(), cfg["folds"], cfg["seed"])
    labelings = np.vstack([y, shuffled(y, fold, cfg["label_shuffles"], cfg["seed"])])
    preds = dict(zip(matrices, Parallel(n_jobs=jobs)(delayed(held_out)(x, fold, labelings, (keep or {}).get(v)) for v, x in matrices.items())))
    best = np.max([[scores(t, p)["f1"] for t, p in zip(labelings[1:], a[1:])] for a in preds.values()], axis=0)
    held = {"always_A": np.full(len(y), "A", dtype="U3"),
            "frequency": held_out(np.log(verbs.occurrences.to_numpy(float))[:, None], fold, y[None])[0]}
    table = pd.DataFrame([{"vector": n, **scores(y, p)} for n, p in (held | {n: a[0] for n, a in preds.items()}).items()])
    floor = max(table.f1[:2].max(), np.quantile(best, 0.95))
    table["chance_f1"] = np.quantile(best, 0.95)
    table["sufficient"] = (table.f1 > floor) & ~table.vector.isin(list(held))
    pred = pd.concat([pd.DataFrame({"vector": n, "verb": verbs.verb, "binyan": verbs.binyan, "label": y, "predicted": p})
                      for n, p in (held | {n: a[0] for n, a in preds.items()}).items()], ignore_index=True)
    return table, pred


def run() -> None:
    """All corpora, on all their verbs and on the verbs common to the five."""
    cfg, table, all_scores, all_preds = dataset.config()["evaluation"], dataset.verb_table(), [], []
    for corpus in CORPORA:
        for name in ("all", "common"):
            verbs = table[(table.corpus == corpus) & (table.common | (name == "all"))].reset_index(drop=True)
            fold = make_folds(verbs.label.to_numpy(dtype="U3"), verbs.root.to_numpy(), cfg["folds"], cfg["seed"])
            feats, chosen = features.select(dataset.OUT / f"{corpus}.parquet", list(verbs.verb), fold)
            mats = {v: features.matrix(feats, list(verbs.verb), b) for v, b in features.vector_types().items()}
            keep = {v: {f: m.columns.isin(c) for f, c in chosen.items()} for v, m in mats.items()}
            s, p = evaluate({v: m.to_numpy() for v, m in mats.items()}, verbs, keep=keep)
            all_scores.append(s.assign(verbs=name, corpus=corpus))
            all_preds.append(p.assign(verbs=name, corpus=corpus))
            print(corpus, name, len(verbs), flush=True)
    for frames, file in ((all_scores, "scores.csv"), (all_preds, "predictions.csv")):
        df = pd.concat(frames, ignore_index=True)
        df = df[["verbs", "corpus", *[c for c in df if c not in ("verbs", "corpus")]]]
        df.to_csv(dataset.RESULTS / file, index=False, encoding="utf-8-sig", lineterminator="\n", float_format="%.4f")


def binyan_check() -> None:
    """Supplementary analysis, added after the results were known (D-086 addendum): how much of ``own_morph`` is the
    binyan? Same verbs, folds and classifier as ``run``."""
    cfg, rows = dataset.config()["evaluation"], []
    for corpus in CORPORA:
        verbs = dataset.eligible(corpus)
        y = verbs.label.to_numpy(dtype="U3")
        fold = make_folds(y, verbs.root.to_numpy(), cfg["folds"], cfg["seed"])
        own = pd.read_parquet(dataset.OUT / f"{corpus}.parquet", filters=[("block", "==", "own_morph")])
        binyan = own.feature.str.startswith("binyan=")
        for name, part in (("binyan_only", own[binyan]), ("own_morph_without_binyan", own[~binyan])):
            pred = held_out(features.matrix(part, list(verbs.verb), ["own_morph"]).to_numpy(), fold, y[None])[0]
            rows.append({"corpus": corpus, "vector": name, **scores(y, pred)})
    pd.DataFrame(rows).to_csv(dataset.RESULTS / "binyan_check.csv", index=False, encoding="utf-8-sig",
                              lineterminator="\n", float_format="%.4f")


def classify(verb: str, corpus: str, vector: str) -> str:
    """The category of one verb, from a classifier trained on the verbs of all other roots."""
    verbs = dataset.eligible(corpus)
    if verb not in set(verbs.verb):
        raise SystemExit(f"{verb}: no vectors in {corpus}. Known verbs: results/s7/verbs.csv")
    this = (verbs.verb == verb).to_numpy()
    train = (verbs.root != verbs.root[this].item()).to_numpy()
    feats, chosen = features.select(dataset.OUT / f"{corpus}.parquet", list(verbs.verb), train.astype(int))
    m = features.matrix(feats, list(verbs.verb), features.vector_types()[vector])
    x = m.loc[:, m.columns.isin(chosen[0])].to_numpy()       # chosen with fold 0 (this root) left out
    z_train, z = prepare(x[train], x[this])
    return str(classifier().fit(z_train, verbs.label[train]).predict(z)[0])
