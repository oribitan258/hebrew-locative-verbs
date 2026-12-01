"""Figures for the §6 chapter (E10e; EFRAT_SECTION_6 §9.3 step 4; D-083).

Report-only. Reads ONLY the E10 tables in results/s6/ (tables/, eval/, both/) and writes results/s6/figures/:
- f1_classes   the class of every Modern verb unit: share of verbs and share of tokens, primary (k = 1) and the
               sensitivity views (k = 3; units with >= 20 tokens);
- f2_genre     the resolver's instance outcomes per genre (full view);
- f3_paper     the Modern class of the verbs with a paper (BH) class, per paper class: agreement with the paper;
- f4_review    the candidate review: the SILVER decision per resolver outcome (agreement with SILVER);
each as PNG (200 dpi) + SVG, the exact plotted values in figure_data/*.csv, and manifest.json.

Deterministic: fixed SVG hash salt, no date / software metadata, fixed ordering. Hebrew labels are passed in logical
order (matplotlib >= 3.11 applies the bidi algorithm; main() refuses an older matplotlib), as in
scripts/section5_figures.py, whose validated palette and style are reused.

Run:  uv run python scripts/section6_figures.py
"""
from __future__ import annotations

import csv
import shutil
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import GENRES, RESULTS, check_public, write_csv, write_manifest  # noqa: E402

OUT = RESULTS / "figures"
DATA = OUT / "figure_data"

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
C_A, C_AB, C_B, C_AMB, C_NL, C_NONE, C_NT = "#257de0", "#00b894", "#f47230", "#6a4ce2", "#f2a600", "#d4d4d4", "#a3a3a3"
WHITE_ON = {C_A, C_AB, C_B, C_AMB}

CLASS = [("A", "A", C_A), ("A/B", "A/B", C_AB), ("B", "B", C_B), ("AMBIGUOUS", "דו-משמעי", C_AMB),
         ("NON_LOCATIVE", "לא לוקטיבי", C_NL), ("INSUFFICIENT_EVIDENCE", "אין די ראיות", C_NONE)]
OUTCOME = [("A", "מבנה A", C_A), ("B", "מבנה B", C_B), ("AMBIGUOUS", "דו-משמעי", C_AMB),
           ("NON_LOCATIVE", "לא לוקטיבי", C_NL), ("UNDETERMINED", "לא הוכרע", C_NONE)]
SILVER = [("A", "מבנה A", C_A), ("B", "מבנה B", C_B), ("AMBIGUOUS", "דו-משמעי", C_AMB),
          ("NON_LOCATIVE", "לא לוקטיבי", C_NL), ("NOT_TARGET", "לא הפועל הנבדק", C_NT), ("ABSTAINED", "נמנע", C_NONE)]
GENRE_HE = {"ALL": "כל הקורפוס", "news": "חדשות", "kneset": "כנסת", "blogs": "בלוגים", "medical": "רפואה",
            "literary": "ספרות", "tapuz": "פורומים (תפוז)"}


def read(rel: str) -> list[dict]:
    with open(RESULTS / rel, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def setup() -> None:
    plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
                         "xtick.color": INK2, "ytick.color": INK, "axes.spines.top": False,
                         "axes.spines.right": False, "svg.hashsalt": "section6-figures", "svg.fonttype": "path"})


def save(fig, stem: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{stem}.png", dpi=200, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(OUT / f"{stem}.svg", bbox_inches="tight", metadata={"Date": None, "Creator": None})
    plt.close(fig)


def stacked(ax, rows: list[tuple[str, dict[str, float], str]], cats: list[tuple[str, str, str]]) -> None:
    """100% horizontal stacked bars; rows = (label, {cat: count}, right-hand note). Segments >= 6% are labelled."""
    for i, (label, vals, note) in enumerate(rows):
        y = len(rows) - 1 - i
        tot = sum(vals.values()) or 1
        left = 0.0
        for key, _, col in cats:
            v = vals.get(key, 0) / tot
            if v > 0:
                ax.barh(y, v, left=left, height=0.62, color=col, edgecolor="white", linewidth=1.0)
                if v >= 0.06:
                    ax.text(left + v / 2, y, f"{100 * v:.0f}%", ha="center", va="center", fontsize=8.5,
                            color="white" if col in WHITE_ON else INK)
            left += v
        ax.text(1.01, y, note, ha="left", va="center", fontsize=8.5, color=INK2)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in reversed(rows)])
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)


def legend(fig, cats, ncol: int) -> None:
    fig.legend(handles=[Patch(facecolor=c, label=h) for _, h, c in cats], loc="lower center", ncol=ncol,
               frameon=False, fontsize=8.5, handlelength=1.2, columnspacing=1.0, bbox_to_anchor=(0.5, -0.02))


def dump(name: str, rows: list[tuple[str, dict[str, float], str]], cats) -> None:
    out = [{"row": r[0], **{k: r[1].get(k, 0) for k, _, _ in cats}, "note": r[2]} for r in rows]
    write_csv(out, ["row"] + [k for k, _, _ in cats] + ["note"], DATA / f"{name}.csv")


def f1() -> None:
    c = read("tables/classes.csv")

    def get(k: str, mt: str, measure: str) -> dict[str, float]:
        return {r["class"]: float(r[measure]) for r in c if r["level"] == "unit" and r["view"] == "full"
                and r["scope"] == "all" and r["k"] == k and r["key_kind"] == "all" and r["min_tokens"] == mt}

    views = [("ראשי: דוגמה אחת לכל מבנה", "1", "1"), ("רגישות: 3 דוגמאות לכל מבנה", "3", "1"),
             ("רגישות: פעלים עם 20 מופעים לפחות", "1", "20")]
    fig, axes = plt.subplots(2, 1, figsize=(8.2, 4.6))
    for ax, measure, title in ((axes[0], "n_verbs", "חלק מהפעלים"), (axes[1], "n_tokens", "חלק מהמופעים")):
        rows = []
        for lab, k, mt in views:
            v = get(k, mt, measure)
            rows.append((lab, v, f"n = {int(sum(v.values())):,}"))
        stacked(ax, rows, CLASS)
        ax.set_title(title, loc="right", color=INK, fontsize=10)
        dump(f"f1_{measure}", rows, CLASS)
    legend(fig, CLASS, 6)
    fig.suptitle("סיווג כל הפעלים בעברית המודרנית (יחידת פועל, תצוגה מלאה)", color=INK, fontsize=11)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    save(fig, "f1_classes")


def f2() -> None:
    o = read("tables/outcomes_by_genre.csv")
    rows = []
    for g in ("ALL",) + GENRES:
        v = {r["outcome"]: float(r["n_instances"]) for r in o if r["view"] == "full" and r["genre"] == g}
        rows.append((GENRE_HE[g], v, f"n = {int(sum(v.values())):,}"))
    fig, ax = plt.subplots(figsize=(8.2, 3.6))
    stacked(ax, rows, OUTCOME)
    dump("f2_genre", rows, OUTCOME)
    legend(fig, OUTCOME, 5)
    ax.set_title("הכרעת המבנה לכל מופע פועל, לפי סוגה (תצוגה מלאה)", loc="right", color=INK, fontsize=11)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    save(fig, "f2_genre")


def f3() -> None:
    p = read("eval/paper_confusion.csv")
    rows = []
    for pc in ("A", "A/B", "B"):
        v = {r["modern_class"]: float(r["n_keys"]) for r in p
             if r["k"] == "1" and r["key_set"] == "comparable" and r["paper_class"] == pc}
        rows.append((f"במאמר: {pc}", v, f"n = {int(sum(v.values())):,}"))
    fig, ax = plt.subplots(figsize=(8.2, 2.9))
    stacked(ax, rows, CLASS)
    dump("f3_paper", rows, CLASS)
    legend(fig, CLASS, 6)
    ax.set_title("המחלקה בעברית המודרנית של הפעלים שיש להם מחלקה במאמר (התאמה למאמר)", loc="right", color=INK,
                 fontsize=11)
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    save(fig, "f3_paper")


def f4() -> None:
    a = read("both/review_agreement.csv")
    rows = []
    for o, he in (("A", "המערכת: מבנה A"), ("B", "המערכת: מבנה B")):
        v = {r["silver_decision"]: float(r["n_items"]) for r in a if r["r0_outcome"] == o}
        rows.append((he, v, f"n = {int(sum(v.values())):,}"))
    fig, ax = plt.subplots(figsize=(8.2, 2.5))
    stacked(ax, rows, SILVER)
    dump("f4_review", rows, SILVER)
    legend(fig, SILVER, 6)
    ax.set_title("בדיקת המועמדים: הכרעת תיוג הכסף לפי קביעת המערכת (הסכמה עם תיוג הכסף)", loc="right", color=INK,
                 fontsize=11)
    fig.tight_layout(rect=(0, 0.12, 1, 1))
    save(fig, "f4_review")


def main() -> None:
    major, minor = (int(x) for x in matplotlib.__version__.split(".")[:2])
    if (major, minor) < (3, 11):
        raise SystemExit("REFUSED: matplotlib >= 3.11 is needed for logical-order Hebrew labels; found "
                         + matplotlib.__version__)
    if OUT.exists():
        shutil.rmtree(OUT)
    setup()
    f1()
    f2()
    f3()
    f4()
    inputs = [RESULTS / p for p in ("tables/classes.csv", "tables/outcomes_by_genre.csv", "eval/paper_confusion.csv",
                                    "both/review_agreement.csv")]
    m = write_manifest(OUT, what="section6-figures-v1 (E10e)", script=Path(__file__), inputs=inputs,
                       extra={"matplotlib": matplotlib.__version__})
    bad = check_public(OUT)
    if bad:
        raise SystemExit("STOP: " + "; ".join(bad))
    print(f"wrote {len(m['outputs'])} files; git {m['git_tag']} {(m['git_commit'] or '')[:12]} dirty={m['dirty']}")


if __name__ == "__main__":
    main()
