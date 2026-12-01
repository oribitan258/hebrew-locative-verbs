"""§6(1) evaluation against the paper and the §8 Modern Hebrew predictions (E10b; EFRAT_SECTION_6 §5.9(1); D-083).

Report-only. Reads the frozen E8 classes-R0/verb_classes and the committed §5 tables (results/loc/section5/: the Mikra
class per key, and the lexicon-mode Modern MH table for the cross-check). Writes results/s6/eval/:
- paper_confusion.csv  the paper's BH class (A, A/B, B) x the Modern all-verbs class, on the unit keys whose paper class
                       is A / A/B / B (classify's paper_comparable). key_set = comparable (all such keys; primary at
                       k = 1) or exact (keys that are exactly one entry; sensitivity); k = 1 primary, 2 / 3 sensitivity.
- paper_prf.csv        per class precision / recall / F1 and macro-F1, "agreement with the paper's BH classes" (never
                       accuracy): reference = the paper class; a Modern class outside A / A/B / B counts as a miss
                       (recall) and is reported as n_undecided. A change A/B -> A is what §8 expects for many verbs,
                       so disagreement here is not an error rate.
- mh_predictions.csv, mh_never_b.csv  hebloc.loc.section5.mh_rows (the §5 code, unchanged) fed with the all-verbs
                       Modern classes at k = 1 / 2 / 3 and the §5 Mikra classes. The exploratory strong-first column
                       of §5 is not recomputed here (left empty).
- mh_vs_section5.csv   every entry whose Modern class or verdict differs from the §5 lexicon-mode table (a cross-check;
                       differences are listed, not hidden).
- summary.json

Run:  uv run python scripts/section6_eval.py
"""
from __future__ import annotations

import csv
import shutil
import sys
from collections import Counter
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import CLASS_ORDER, CLASSES, RESULTS, ROOT, check_public, rnd, write_csv, write_json, write_manifest  # noqa: E402

from hebloc.loc import ident as IDN  # noqa: E402
from hebloc.loc.section5 import is_exact, mh_rows  # noqa: E402

OUT = RESULTS / "eval"
VC = (CLASSES / "verb_classes.parquet").as_posix()
S5 = ROOT / "results" / "loc" / "section5"
FRAME = ("A", "A/B", "B")


def read_csv(p: Path) -> list[dict]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def classes(con, k: int, min_tokens: int = 1) -> dict[str, dict]:
    rel = con.sql(f"""select verb_key, class, paper_class, paper_comparable, n_tokens, n_a, n_b from '{VC}'
                      where level='unit' and view='full' and scope='all' and k={k} and n_tokens >= {min_tokens}
                      order by verb_key""")
    return {r["verb_key"]: r for r in rel.to_arrow_table().to_pylist()}


def paper_tables(con) -> tuple[list[dict], list[dict], dict]:
    conf, prf, summ = [], [], {}
    for k in (1, 2, 3):
        vc = classes(con, k)
        for key_set in ("comparable", "exact"):
            rows = [r for r in vc.values() if r["paper_comparable"] and (key_set == "comparable" or is_exact(r["verb_key"]))]
            status = "primary" if (k, key_set) == (1, "comparable") else "sensitivity"
            c = Counter((r["paper_class"], r["class"]) for r in rows)
            for pc in FRAME:
                for mc in CLASS_ORDER:
                    conf.append({"k": k, "key_set": key_set, "paper_class": pc, "modern_class": mc,
                                 "n_keys": c.get((pc, mc), 0), "status": status})
            f1s = []
            for cl in FRAME:
                tp = c.get((cl, cl), 0)
                pred = sum(v for (pc, mc), v in c.items() if mc == cl)
                ref = sum(v for (pc, mc), v in c.items() if pc == cl)
                und = sum(v for (pc, mc), v in c.items() if pc == cl and mc not in FRAME)
                p = tp / pred if pred else None
                r = tp / ref if ref else None
                f = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
                f1s.append(f)
                prf.append({"k": k, "key_set": key_set, "class": cl, "n_paper": ref, "n_modern": pred, "n_agree": tp,
                            "n_undecided": und, "precision": rnd(p), "recall": rnd(r), "f1": rnd(f), "status": status})
            macro = sum(x or 0.0 for x in f1s) / len(f1s)
            n = len(rows)
            agree = sum(v for (pc, mc), v in c.items() if pc == mc)
            decided = sum(v for (pc, mc), v in c.items() if mc in FRAME)
            prf.append({"k": k, "key_set": key_set, "class": "MACRO", "n_paper": n, "n_modern": decided, "n_agree": agree,
                        "n_undecided": n - decided, "precision": None, "recall": None, "f1": rnd(macro), "status": status})
            summ[f"k{k}_{key_set}"] = {"keys": n, "decided": decided, "agree": agree, "macro_f1": rnd(macro),
                                       "agree_share_of_decided": rnd(agree / decided) if decided else None}
    return conf, prf, summ


def norm(v) -> str:
    return "" if v is None else str(v).lower() if isinstance(v, bool) else str(v)


def main() -> None:
    con = duckdb.connect()
    lex = IDN.load(IDN.resolve_folder(IDN.FROZEN_NAME))
    if OUT.exists():
        shutil.rmtree(OUT)
    conf, prf, psum = paper_tables(con)
    write_csv(conf, list(conf[0]), OUT / "paper_confusion.csv")
    write_csv(prf, list(prf[0]), OUT / "paper_prf.csv")
    mik = {r["verb_key"]: {"class": r["mikra_class"]} for r in read_csv(S5 / "verb_by_period.csv") if r["mikra_class"]}
    vcs = {"modern": classes(con, 1), "modern_k2": classes(con, 2), "modern_k3": classes(con, 3), "mikra": mik}
    mr, nb, msum = mh_rows(vcs, lex, None)
    for r in mr:
        r["expl_modern_class_strong"] = None       # §5's exploratory strong-first view is not recomputed for §6
    write_csv(mr, list(mr[0]), OUT / "mh_predictions.csv")
    write_csv(nb, list(nb[0]), OUT / "mh_never_b.csv")
    # cross-check against §5 (lexicon mode)
    s5 = {r["entry"]: r for r in read_csv(S5 / "mh_predictions.csv")}
    cmp_cols = ["modern_class_k1", "verdict_k1", "modern_class_k2", "verdict_k2", "modern_class_k3", "verdict_k3",
                "modern_n_a", "modern_n_b"]
    diffs = []
    for r in mr:
        o = s5.get(r["entry"])
        for c in cmp_cols:
            a, b = norm(r[c]), ("<missing entry>" if o is None else o.get(c, ""))
            if a != b:
                diffs.append({"entry": r["entry"], "prediction": r["prediction"], "column": c, "section6_all_verbs": a,
                              "section5_lexicon_mode": b, "status": "descriptive"})
    write_csv(diffs, ["entry", "prediction", "column", "section6_all_verbs", "section5_lexicon_mode", "status"],
              OUT / "mh_vs_section5.csv")
    s5nb = {r["entry"]: r for r in read_csv(S5 / "mh_never_b.csv")}
    nb_diff = [r["entry"] for r in nb if norm(r["modern_class_k1"]) != s5nb.get(r["entry"], {}).get("modern_class_k1")]
    summary = {"paper": psum, "mh": msum, "mh_vs_section5": {"entries": len(mr), "differing_cells": len(diffs),
               "differing_entries": sorted({d["entry"] for d in diffs}), "never_b_class_differences": nb_diff},
               "lexicon_sha256": lex.sha256,
               "note": "agreement with the paper's BH classes, never accuracy; Modern change is expected by §8"}
    write_json(summary, OUT / "summary.json")
    inputs = [CLASSES / "verb_classes.parquet", S5 / "verb_by_period.csv", S5 / "mh_predictions.csv",
              S5 / "mh_never_b.csv"]
    m = write_manifest(OUT, what="section6-eval-v1 (E10b)", script=Path(__file__), inputs=inputs,
                       extra={"lexicon_sha256": lex.sha256, "primary": "unit / full / all / k = 1, comparable keys"})
    bad = check_public(OUT)
    if bad:
        raise SystemExit("STOP: " + "; ".join(bad))
    print(f"wrote {len(m['outputs'])} files; git {m['git_tag']} {(m['git_commit'] or '')[:12]} dirty={m['dirty']}")
    import json
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
