"""Evidence map for the §6 chapter (docs/SECTION_6.md + docs/SECTION_6_SUPPLEMENT.md); E11, D-083 (as D-081 for §5).

Report-only, outside src/. Every number the chapter may cite is computed here BY CODE from a committed table and written
with its provenance (source file, selector, field, status) to results/s6/evidence/evidence_map.csv.
scripts/section6_qc.py compares the chapter's tagged numbers against this map and builds the traceability table.

Sources (all in results/s6/, made by the E10 scripts at s56-v1; ids, lemmas, counts and rates only):
  tables/*.csv, eval/*.csv + summary.json, both/*.csv + summary.json, characterize/*.csv + summary.json
plus one aggregate-only file COPIED byte for byte (sha256 in evidence_sources/COPIES.json), so that every cited number
lives under results/s6/:
  results/loc/section5_figures/evidence_sources/modern-test.score.json   (R0's agreement with the Modern test SILVER;
                                                                          committed with §5 at s56-v1)

Ids are generated systematically from each table's key columns, so any cell of a table can be cited. Ids never contain
a comma (the QC accepts several ids in one tag, separated by commas).

Run:  uv run python scripts/section6_evidence.py      (deterministic: a re-run is byte-identical)
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import RESULTS, ROOT, check_public, sha256, write_csv, write_json, write_manifest  # noqa: E402

OUT = RESULTS / "evidence"
EV = OUT / "evidence_sources"
COPIES = {
    "modern-test.score.json": ROOT / "results/loc/section5_figures/evidence_sources/modern-test.score.json",
}

#: file -> (id prefix, key columns, value columns). The row's own `status` column is the evidence status.
TABLES = {
    "tables/classes.csv": ("cls", ["level", "view", "scope", "k", "key_kind", "min_tokens", "class"],
                           ["n_verbs", "share_verbs", "n_tokens", "share_tokens"]),
    "tables/outcomes_by_genre.csv": ("out", ["view", "genre", "outcome"], ["n_instances", "share"]),
    "tables/class_tokens_by_genre.csv": ("gcls", ["view", "genre", "class_primary"], ["n_tokens", "share"]),
    "tables/unlemmatized.csv": ("unl", ["view", "measure", "value"], ["n", "share"]),
    "eval/paper_prf.csv": ("prf", ["k", "key_set", "class"],
                           ["n_paper", "n_modern", "n_agree", "n_undecided", "precision", "recall", "f1"]),
    "eval/paper_confusion.csv": ("pconf", ["k", "key_set", "paper_class", "modern_class"], ["n_keys"]),
    "eval/mh_predictions.csv": ("mh", ["entry"],
                                ["prediction", "expected", "modern_class_k1", "modern_n_a", "modern_n_b",
                                 "verdict_k1", "verdict_k2", "verdict_k3", "mikra_class_k1"]),
    "eval/mh_never_b.csv": ("neverb", ["entry"], ["paper_class", "mikra_class_k1", "modern_class_k1"]),
    "both/candidate_pools.csv": ("pool", ["sources"], ["n_units", "n_reviewed"]),
    "both/confirmation.csv": ("rev", ["unit"],
                              ["rank", "n_tokens", "n_items", "n_usable", "n_frame_a", "n_frame_b", "n_ambiguous",
                               "n_non_locative", "n_not_target", "n_abstained", "verdict_m1", "verdict_m2"]),
    "both/review_agreement.csv": ("ragr", ["r0_outcome", "silver_decision"], ["n_items"]),
    "characterize/verbs.csv": ("chv", ["unit"],
                               ["n_tokens", "n_usable_silver", "template_proxy", "template_proxy_share",
                                "frame_a_location_pp_top", "frame_b_locatum_pp_top", "n_pp_b_family",
                                "n_pp_min_family", "putting_removal"]),
    "characterize/genre.csv": ("chg", ["unit", "genre"], ["n_tokens", "share_of_unit", "genre_share_all_verbs"]),
    "characterize/template_check.csv": ("tpl", ["proxy", "silver_template"], ["n_lemmas"]),
    # the artefact screen (section6_screen.py); its `status` column is the unit's screen status, so the evidence status
    # comes from `status_label` (see STATUS_COL); the other screen tables have no status column: exploratory
    "characterize/screen/status.csv": ("scr", ["unit"],
                                       ["a_all", "b_all", "a_base", "b_base", "a_base_strict", "b_base_strict",
                                        "a_genuine", "b_genuine", "n_nonbase", "n_ambiguous", "n_other_form",
                                        "n_not_genuine", "status", "status_kind", "semantic_field",
                                        "path_or_mereological", "manner_of_motion", "spatial_arguments"]),
    "characterize/screen/forms.csv": ("scrform", ["unit", "frame", "form"], ["pattern", "n"]),
    "characterize/screen/objects.csv": ("scrobj", ["unit", "frame", "slot", "head_lemma"],
                                        ["do_kind", "head_upos", "deprel", "genuine", "n"]),
    "characterize/screen/voice_template.csv": ("scrvt", ["unit", "frame", "voice", "template_proxy"], ["n"]),
}
STATUS_COL = {"characterize/screen/status.csv": "status_label"}
DEFAULT_STATUS = {"characterize/screen/forms.csv": "exploratory", "characterize/screen/objects.csv": "exploratory",
                  "characterize/screen/voice_template.csv": "exploratory"}

#: JSON summaries flattened to <prefix>.<path>; lists are cited by their length only.
JSONS = {
    "eval/summary.json": ("eval", "primary"),
    "both/summary.json": ("both", "exploratory"),
    "characterize/summary.json": ("char", "exploratory"),
    "characterize/screen/summary.json": ("scrsum", "exploratory"),
}

ROWS: list[dict] = []
SEEN: set = set()


def rel(p: Path) -> str:
    return p.resolve().relative_to(ROOT).as_posix()


def add(cid: str, what: str, value, source: str, selector: str, field: str, status: str) -> None:
    if "," in cid:
        raise SystemExit(f"evidence id with a comma: {cid!r}")
    if cid in SEEN:
        raise SystemExit(f"duplicate evidence id: {cid!r}")
    SEEN.add(cid)
    ROWS.append({"id": cid, "what": what, "value": "" if value is None else value, "source": source,
                 "selector": selector, "field": field, "status": status})


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def frac(a, b) -> str:
    return f"{int(a)}/{int(b)}"


def flatten(prefix: str, obj, source: str, status: str, path: str = "") -> None:
    if isinstance(obj, dict):
        for k in sorted(obj):
            flatten(prefix, obj[k], source, status, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        if obj and all(not isinstance(x, (dict, list)) for x in obj) and len(obj) == 2 and \
                all(isinstance(x, (int, float)) for x in obj):
            add(f"{prefix}.{path}", f"{prefix} {path} (interval)", f"[{obj[0]}, {obj[1]}]", source, path,
                "[lo, hi]", status)
        else:
            add(f"{prefix}.{path}.count", f"{prefix} {path}: number of items", len(obj), source, path, "len",
                status)
    else:
        add(f"{prefix}.{path}", f"{prefix} {path}", obj, source, path, "value", status)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    EV.mkdir(parents=True, exist_ok=True)
    copied = {}
    for name, src in COPIES.items():
        dst = EV / name
        shutil.copyfile(src, dst)
        if sha256(dst) != sha256(src):
            raise SystemExit(f"copy mismatch: {name}")
        copied[name] = {"from": rel(src), "sha256": sha256(dst)}

    inputs: list[Path] = []

    # ------------------------------------------------------------ every table cell, by its key columns
    for name, (prefix, keys, vals) in TABLES.items():
        path = RESULTS / name
        inputs.append(path)
        src = f"results/s6/{name}"
        for r in read_csv(path):
            kid = ".".join(f"k{r[c]}" if c == "k" else (f"min{r[c]}" if c == "min_tokens" else (r[c] or "-"))
                           for c in keys).replace("|", "+")   # "|" would split a Markdown table cell
            sel = ", ".join(f"{c}={r[c]}" for c in keys)
            st = r.get(STATUS_COL.get(name, "status"), DEFAULT_STATUS.get(name, ""))
            for v in vals:
                add(f"{prefix}.{kid}.{v}", "", r[v], src, sel, v, st)  # what = selector

    # ------------------------------------------------------------ derived values (sums and fractions)
    src = "results/s6/tables/classes.csv"
    groups = defaultdict(lambda: [0, 0])
    for r in read_csv(RESULTS / "tables/classes.csv"):
        g = (r["level"], r["view"], r["scope"], r["k"], r["key_kind"], r["min_tokens"], r["status"])
        groups[g][0] += int(r["n_verbs"])
        groups[g][1] += int(r["n_tokens"])
    for (lv, vw, sc, k, kk, mt, st), (nv, nt) in sorted(groups.items()):
        sel = f"level={lv}, view={vw}, scope={sc}, k={k}, key_kind={kk}, min_tokens={mt}"
        add(f"cls.{lv}.{vw}.{sc}.k{k}.{kk}.min{mt}.TOTAL.n_verbs", f"classes: {sel}: all classes, verbs", nv, src,
            sel, "sum(n_verbs)", st)
        add(f"cls.{lv}.{vw}.{sc}.k{k}.{kk}.min{mt}.TOTAL.n_tokens", f"classes: {sel}: all classes, tokens", nt, src,
            sel, "sum(n_tokens)", st)

    src = "results/s6/tables/outcomes_by_genre.csv"
    tot = defaultdict(int)
    for r in read_csv(RESULTS / "tables/outcomes_by_genre.csv"):
        tot[(r["view"], r["genre"])] += int(r["n_instances"])
    for (vw, gn), n in sorted(tot.items()):
        add(f"out.{vw}.{gn}.TOTAL.n_instances", f"instances, all outcomes ({vw}, {gn})", n, src,
            f"view={vw}, genre={gn}", "sum(n_instances)", "descriptive")

    ev = json.loads((RESULTS / "eval/summary.json").read_text(encoding="utf-8"))
    src = "results/s6/eval/summary.json"
    for key, p in ev["paper"].items():
        add(f"eval.paper.{key}.agree_of_decided", f"paper agreement ({key}): agree / decided",
            frac(p["agree"], p["decided"]), src, f"paper.{key}", "agree/decided", "primary")
    for pred, d in ev["mh"]["predictions"].items():
        n = sum(d.values())
        add(f"eval.mh.{pred}.n", f"§8 prediction {pred}: entries", n, src, f"mh.predictions.{pred}", "sum", "primary")
        for verdict, c in d.items():
            add(f"eval.mh.{pred}.{verdict}.frac", f"§8 prediction {pred}: {verdict} / entries", frac(c, n), src,
                f"mh.predictions.{pred}", f"{verdict}/sum", "primary")
    nb = ev["mh"]["never_B"]
    add("eval.never_b.frac", "never-B violations (vs the paper's class) / entries",
        frac(nb["modern_B_vs_paper"], nb["entries"]), src, "mh.never_B", "modern_B_vs_paper/entries", "primary")

    bo = json.loads((RESULTS / "both/summary.json").read_text(encoding="utf-8"))
    src = "results/s6/both/summary.json"
    for o, d in bo["agreement_r0_decided"]["by_outcome"].items():
        add(f"both.r0_vs_silver.{o}.frac", f"R0 outcome {o}: agree with SILVER / items", frac(d["agree"], d["n"]),
            src, f"agreement_r0_decided.by_outcome.{o}", "agree/n", "exploratory")
    add("both.r0_vs_silver.all.frac", "R0 outcome A or B: agree with SILVER / items",
        frac(bo["agreement_r0_decided"]["agree"], bo["agreement_r0_decided"]["items"]), src,
        "agreement_r0_decided", "agree/items", "exploratory")
    conf = read_csv(RESULTS / "both/confirmation.csv")
    src_c = "results/s6/both/confirmation.csv"
    for m in ("m1", "m2"):
        nc = [r for r in conf if r[f"verdict_{m}"] == "NOT_CONFIRMED"]
        for col, lab in (("n_frame_a", "A"), ("n_frame_b", "B"), ("n_ambiguous", "AMBIGUOUS")):
            add(f"rev.not_confirmed_{m}.with_{lab}", f"NOT_CONFIRMED units ({m}) with >= 1 usable {lab} item",
                sum(int(r[col]) > 0 for r in nc), src_c, f"verdict_{m}=NOT_CONFIRMED", f"count({col} > 0)",
                "exploratory")
    for m in ("m1", "m2"):
        for u in bo[f"confirmed_{m}"]:
            add(f"both.confirmed_{m}.{u}", f"confirmed at {m}: {u}", "CONFIRMED", src, f"confirmed_{m}", "member",
                "exploratory")

    src = "results/s6/characterize/screen/preps.csv"
    inputs.append(RESULTS / "characterize/screen/preps.csv")
    fam = defaultdict(int)
    for r in read_csv(RESULTS / "characterize/screen/preps.csv"):
        fam[(r["unit"], r["frame"], r["p_family"])] += int(r["n"])
    for (u, f, p), n in sorted(fam.items()):
        add(f"scrpp.{u}.{f}.{p}", f"screen: PPs of family {p} in the {u} Frame {f} supporting instances", n, src,
            f"unit={u}, frame={f}, p_family={p}", "sum(n)", "exploratory")

    ch = json.loads((RESULTS / "characterize/summary.json").read_text(encoding="utf-8"))
    src = "results/s6/characterize/summary.json"
    tc = ch["template_check"]
    add("char.template_check.frac", "template proxy agrees with the template SILVER / comparable lemmas",
        frac(tc["agree"], tc["comparable"]), src, "template_check", "agree/comparable", "descriptive")
    sv = tc["single_value_proxy"]
    add("char.template_check.single.frac", "single-value proxy agrees / comparable",
        frac(sv["agree"], sv["comparable"]), src, "template_check.single_value_proxy", "agree/comparable",
        "descriptive")

    # ------------------------------------------------------------ JSON summaries, flattened
    for name, (prefix, status) in JSONS.items():
        path = RESULTS / name
        inputs.append(path)
        flatten(prefix, json.loads(path.read_text(encoding="utf-8")), f"results/s6/{name}", status)

    # ------------------------------------------------------------ the copied test score (as §5, table 5.1)
    ts = json.loads((EV / "modern-test.score.json").read_text(encoding="utf-8"))
    src = "results/s6/evidence/evidence_sources/modern-test.score.json"
    r0 = ts["sets"]["clean"]["variants"]["R0"]
    sel = "sets.clean.variants.R0"
    add("test.n", "Modern test SILVER, clean set: labelled instances (R0)", r0["n"], src, sel, "n", "primary")
    add("test.macro_f1", "Modern test SILVER, clean set: macro-F1 (agreement)", r0["macro_f1"], src, sel, "macro_f1",
        "primary")
    add("test.undetermined", "Modern test SILVER, clean set: share undetermined", r0["share_undetermined"], src, sel,
        "share_undetermined", "primary")
    for c in ("A", "B"):
        d = r0[c]
        add(f"test.{c}.precision", f"test {c}: R0 decisions agreeing / R0 decisions", frac(d["tp"], d["tp"] + d["fp"]),
            src, f"{sel}.{c}", "tp/(tp+fp)", "primary")
        add(f"test.{c}.recall", f"test {c}: labelled items R0 found / labelled items",
            frac(d["tp"], d["tp"] + d["fn"]), src, f"{sel}.{c}", "tp/(tp+fn)", "primary")
    add("test.exposed_excluded", "test items excluded as exposed", ts["exposed_excluded"], src, "exposed_excluded",
        "value", "primary")

    # ------------------------------------------------------------ write
    cols = ["id", "what", "value", "source", "selector", "field", "status"]
    write_csv(ROWS, cols, OUT / "evidence_map.csv")
    # No .md copy (unlike §5): the map is ~1.8 MB, and a second copy would only add bytes to the publication.
    stale = OUT / "evidence_map.md"
    if stale.exists():
        stale.unlink()
    write_json(copied, EV / "COPIES.json")
    inputs += list(COPIES.values())
    write_manifest(OUT, what="§6 evidence map: every number the chapter may cite, with its source (E11, D-083)",
                   script=Path(__file__), inputs=inputs,
                   extra={"n_values": len(ROWS), "copies": copied})
    bad = check_public(OUT)
    if bad:
        print("PUBLIC CHECK FAILED:", *bad, sep="\n  ")
        return 1
    print(f"OK: {len(ROWS)} evidence values; {len(copied)} source copy verified; public check OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
