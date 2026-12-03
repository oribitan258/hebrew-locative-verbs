"""Section 7: figure and verb-type table from results/s7/scores.csv and predictions.csv (report-only).

Run:  uv run python scripts/section7_figures.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "results" / "s7"
CORPORA = {"mikra": "מקרא", "hazal": 'חז"ל', "medieval": "ימי הביניים", "haskala": "השכלה", "modern": "מודרנית"}
FAMILY = {"word": "מילים", "lemma": "למות", "pos": "חלקי דיבר", "morph": "מורפולוגיה", "syntax": "תחביר"}
CONTEXT = {"w1": "חלון 1", "w2": "חלון 2", "w3": "חלון 3", "arc": "קשתות"}
OTHER = {"always_A": "בסיס: תמיד A", "frequency": "בסיס: שכיחות", "path_2": "מסלולים בעץ, עד 2", "path_3": "מסלולים בעץ, עד 3",
         "own_morph": "מורפולוגיה של הפועל עצמו", "word2vec": "word2vec"}


def label(vector: str) -> str:
    if vector in OTHER:
        return OTHER[vector]
    if "+" in vector:
        return "שילוב: " + " + ".join(FAMILY.get(f, {"own_morph": "הפועל עצמו"}.get(f, f)) for f in vector.split("+"))
    family, context = vector.rsplit("_", 1)
    return f"{FAMILY[family]}, {CONTEXT[context]}"


def heatmap(scores: pd.DataFrame) -> None:
    plt.rcParams.update({"font.family": "Arial", "font.size": 9})
    d = scores[scores.verbs == "all"]
    order = list(d.vector.unique())
    f1 = d.pivot(index="vector", columns="corpus", values="f1").loc[order, list(CORPORA)]
    good = d.pivot(index="vector", columns="corpus", values="sufficient").loc[order, list(CORPORA)]
    fig, ax = plt.subplots(figsize=(6.4, 9))
    ax.pcolormesh(f1, cmap=LinearSegmentedColormap.from_list("blue", ["#f2f7fd", "#1c5cab"]), vmin=0.2, vmax=0.6,
                  edgecolor="white", linewidth=2)
    for i in range(len(order)):
        for j in range(len(CORPORA)):
            v, g = f1.iat[i, j], good.iat[i, j]
            ax.text(j + 0.5, i + 0.5, f"{v:.2f}" + ("*" if g else ""), ha="center", va="center",
                    color="white" if v > 0.465 else "#191919", fontweight="bold" if g else "normal")
    ax.set_xticks([j + 0.5 for j in range(len(CORPORA))], list(CORPORA.values()))
    ax.set_yticks([i + 0.5 for i in range(len(order))], [label(v) for v in order])
    ax.invert_yaxis()
    ax.invert_xaxis()           # Hebrew reading order
    ax.yaxis.tick_right()
    ax.xaxis.tick_top()
    ax.tick_params(length=0, colors="#191919")
    ax.spines[:].set_visible(False)
    fig.savefig(OUT / "f1_by_vector.png", dpi=200, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def by_binyan(pred: pd.DataFrame) -> None:
    """Accuracy per binyan: always A, and the average of the 30 classifiers."""
    p = pred[(pred.verbs == "all") & (pred.vector != "frequency")].copy()
    p["correct"] = p.label == p.predicted
    p["kind"] = p.vector.where(p.vector == "always_A", "mean_of_30")
    t = p.groupby(["corpus", "binyan", "kind"]).correct.mean().unstack()
    t.insert(0, "n_verbs", p[p.vector == "always_A"].groupby(["corpus", "binyan"]).size())
    t.loc[list(CORPORA)].to_csv(OUT / "by_binyan.csv", encoding="utf-8-sig", lineterminator="\n", float_format="%.4f")


if __name__ == "__main__":
    heatmap(pd.read_csv(OUT / "scores.csv"))
    by_binyan(pd.read_csv(OUT / "predictions.csv"))
