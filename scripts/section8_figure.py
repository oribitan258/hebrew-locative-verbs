"""Section 8: macro-F1 of the DictaBERT classifiers and their references, from results/s8/scores.csv (report-only).

Run:  uv run python scripts/section8_figure.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "results" / "s8"
CORPORA = {"mikra": "מקרא", "hazal": 'חז"ל', "medieval": "ימי הביניים", "haskala": "השכלה", "modern": "מודרנית"}
ROWS = {"always_A": "בסיס: תמיד A", "frequency": "בסיס: שכיחות", "word2vec": "word2vec (פרק 7)",
        "own_morph": "מורפולוגיה של הפועל (פרק 7)", "bert_context": "DictaBERT: המשפט, הפועל מוסתר",
        "bert_verb": "DictaBERT: הפועל במשפט", "bert_verb+own_morph": "DictaBERT + מורפולוגיה של הפועל"}


def main() -> None:
    plt.rcParams.update({"font.family": "Arial", "font.size": 9})
    d = pd.read_csv(OUT / "scores.csv", encoding="utf-8-sig")
    d = d[d.verbs == "all"]
    f1 = d.pivot(index="vector", columns="corpus", values="f1").loc[list(ROWS), list(CORPORA)]
    good = d.pivot(index="vector", columns="corpus", values="sufficient").loc[list(ROWS), list(CORPORA)]
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    ax.pcolormesh(f1, cmap=LinearSegmentedColormap.from_list("blue", ["#f2f7fd", "#1c5cab"]), vmin=0.2, vmax=0.6,
                  edgecolor="white", linewidth=2)
    for i in range(len(ROWS)):
        for j in range(len(CORPORA)):
            v, g = f1.iat[i, j], good.iat[i, j]
            ax.text(j + 0.5, i + 0.5, f"{v:.2f}" + ("*" if g else ""), ha="center", va="center",
                    color="white" if v > 0.465 else "#191919", fontweight="bold" if g else "normal")
    ax.set_xticks([j + 0.5 for j in range(len(CORPORA))], list(CORPORA.values()))
    ax.set_yticks([i + 0.5 for i in range(len(ROWS))], list(ROWS.values()))
    ax.invert_yaxis()
    ax.invert_xaxis()           # Hebrew reading order
    ax.yaxis.tick_right()
    ax.xaxis.tick_top()
    ax.tick_params(length=0, colors="#191919")
    ax.spines[:].set_visible(False)
    fig.savefig(OUT / "f1.png", dpi=200, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
