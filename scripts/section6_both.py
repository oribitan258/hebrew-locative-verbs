"""§6(2) verbs in both structures: candidates, SILVER confirmation, agreement with SILVER (E10c; EFRAT_SECTION_6
§5.9(2); PROTOCOL_R2 §2; D-083).

Report-only. Reads the frozen E8 outputs (instances, roles-R0, classes-R0), the frozen E9 review draw and the frozen
review SILVER job (review-modern-91ce1bb5ed; label_source = ai). Writes:

results/s6/both/ (counts only, no row-level labels):
- candidates.csv        every non-lexicon candidate unit (unit level, full view; the three pools of `loc draw review`,
                        same SQL), with its pools, tokens, rank and whether it is one of the 100 reviewed (descriptive).
- candidate_pools.csv   candidates per pool combination (descriptive).
- confirmation.csv      per reviewed unit: items, target-verb items, usable items, SILVER Frame A / Frame B /
                        AMBIGUOUS / NON_LOCATIVE counts, abstained, and the verdict (exploratory).
- review_agreement.csv  the R0 outcome x the SILVER decision, over the 1,000 reviewed instances: "agreement with SILVER"
                        (descriptive; the draw is stratified by R0 outcome, so this is not a corpus-wide rate).
- summary.json          verdict counts at m = 1 (exploratory primary) and m = 2 (sensitivity), the job's QC (kappa,
                        abstention), agreement shares.
data/s6/both/ (private):
- review_rows.csv       one row per reviewed instance: ids, unit, pool, R0 outcome and the SILVER fields used here.

Confirmation rule (fixed in the approved E10 plan BEFORE any review label was read; exploratory, not pre-registered
by PROTOCOL_R2): an item is usable iff is_target_verb = Y, locative = Y and silver_status != abstained. A unit is
CONFIRMED iff its usable items hold >= m Frame A and >= m Frame B (m = 1; sensitivity m = 2); NOT_CONFIRMED iff it
has usable items but not both frames; UNDECIDED iff it has no usable item.

Run:  uv run python scripts/section6_both.py
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import (CLASSES, DRAW_REVIEW, E8, JOB_REVIEW, OUTCOME_ORDER, PRIVATE, RESULTS, ROLES,  # noqa: E402
                             check_public, rnd, sha256, write_csv, write_json, write_manifest)

OUT = RESULTS / "both"
POUT = PRIVATE / "both"
SILVER = JOB_REVIEW / "final" / "review-modern-91ce1bb5ed_silver.csv"
INST = (E8 / "instances" / "*.parquet").as_posix()
ROLE = (ROLES / "roles" / "*.parquet").as_posix()
EXPECTED_ITEMS_SHA = "91ce1bb5edee23b57778456d63295dad326073460122bcc99e4a6738b75265fc"   # the E9 announcement
SILVER_DECISIONS = ("A", "B", "AMBIGUOUS", "NON_LOCATIVE", "NOT_TARGET", "ABSTAINED")


def read_csv(p: Path) -> list[dict]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def all_candidates(con) -> list[dict]:
    """The candidate pools of hebloc.loc.draws.review (same SQL, without the top-100 limit)."""
    for t in ("verb_classes", "verb_signatures", "swap_candidates", "verb_profiles"):
        con.execute(f"CREATE OR REPLACE TEMP VIEW {t} AS SELECT * FROM read_parquet('{(CLASSES / f'{t}.parquet').as_posix()}')")
    rel = con.sql("""
        WITH sw AS (SELECT DISTINCT verb_key FROM swap_candidates WHERE level = 'unit' AND view = 'full'),
             ab AS (SELECT DISTINCT verb_key FROM verb_classes WHERE level = 'unit' AND view = 'full' AND scope = 'all' AND k = 1
                    AND n_a > 0 AND n_b > 0),
             sg AS (SELECT verb_key FROM verb_signatures WHERE level = 'unit' AND view = 'full' GROUP BY verb_key
                    HAVING bool_or(contains(signature, '+DO') AND contains(signature, '+PP[B]'))
                       AND bool_or(contains(signature, '+DO') AND contains(signature, '+PP[MIN]'))),
             u AS (SELECT verb_key, 'swap' AS src FROM sw UNION ALL SELECT verb_key, 'a_and_b' FROM ab
                   UNION ALL SELECT verb_key, 'signatures' FROM sg)
        SELECT u.verb_key, list_sort(list_distinct(list(u.src))) AS sources, any_value(p.n_tokens) AS n_tokens
        FROM u JOIN verb_profiles p ON p.verb_key = u.verb_key AND p.level = 'unit' AND p.view = 'full'
        WHERE NOT coalesce(p.in_lexicon, false)
        GROUP BY u.verb_key ORDER BY n_tokens DESC, u.verb_key""")
    return rel.to_arrow_table().to_pylist()


def decision(s: dict) -> str:
    if s["silver_status"] == "abstained":
        return "ABSTAINED"
    if s["is_target_verb"] != "Y":
        return "NOT_TARGET"
    if s["locative"] != "Y":
        return "NON_LOCATIVE" if s["locative"] == "N" else "ABSTAINED"
    return s["frame"] if s["frame"] in ("A", "B", "AMBIGUOUS") else "AMBIGUOUS"


def verdict(c: Counter, m: int) -> str:
    usable = c["A"] + c["B"] + c["AMBIGUOUS"]
    if usable == 0:
        return "UNDECIDED"
    return "CONFIRMED" if c["A"] >= m and c["B"] >= m else "NOT_CONFIRMED"


def main() -> None:
    dman = json.loads((DRAW_REVIEW / "manifest.json").read_text(encoding="utf-8"))
    frozen = json.loads((JOB_REVIEW / "FROZEN.json").read_text(encoding="utf-8"))
    if dman["items_sha256"] != EXPECTED_ITEMS_SHA:
        raise SystemExit("STOP: the review draw's items_sha256 differs from the E9 announcement")
    con = duckdb.connect()
    if OUT.exists():
        shutil.rmtree(OUT)
    if POUT.exists():
        shutil.rmtree(POUT)
    # candidates
    reviewed = [c["unit"] for c in dman["candidates"]]
    cands = all_candidates(con)
    top = [c["verb_key"] for c in cands[:len(reviewed)]]
    if top != reviewed:
        raise SystemExit("STOP: the recomputed top candidates differ from the review draw's candidate list")
    rs = set(reviewed)
    crow = [{"rank": i + 1, "unit": c["verb_key"], "sources": "|".join(c["sources"]), "n_tokens": c["n_tokens"],
             "reviewed": c["verb_key"] in rs, "status": "descriptive"} for i, c in enumerate(cands)]
    write_csv(crow, list(crow[0]), OUT / "candidates.csv")
    pc = Counter(r["sources"] for r in crow)
    prow = [{"sources": k, "n_units": v, "n_reviewed": sum(1 for r in crow if r["sources"] == k and r["reviewed"]),
             "status": "descriptive"} for k, v in sorted(pc.items())]
    write_csv(prow, list(prow[0]), OUT / "candidate_pools.csv")
    # silver x draw x R0 outcome
    ids = {r["item_id"]: r for r in read_csv(DRAW_REVIEW / "ids.csv")}
    sil = read_csv(SILVER)
    if len(sil) != 1000 or {s["item_id"] for s in sil} != set(ids) or {s["label_source"] for s in sil} != {"ai"}:
        raise SystemExit("STOP: the review SILVER does not match the draw (items / label_source)")
    keys = [ids[s["item_id"]]["instance_key"] for s in sil]
    con.register("k", __import__("pyarrow").table({"instance_id": keys}))
    oc = dict(con.sql(f"select r.instance_id, r.outcome from '{ROLE}' r join k using (instance_id)").fetchall())
    if len(oc) != 1000:
        raise SystemExit(f"STOP: {len(oc)} of 1000 reviewed instances found in roles-R0")
    rows = []
    for s in sorted(sil, key=lambda x: x["item_id"]):
        d = ids[s["item_id"]]
        unit, pool = d["stratum"].rsplit("/", 1)
        rows.append({"item_id": s["item_id"], "instance_key": d["instance_key"], "verb_key": d["verb_key"], "unit": unit,
                     "pool": pool, "r0_outcome": oc[d["instance_key"]], "is_target_verb": s["is_target_verb"],
                     "locative": s["locative"], "frame": s["frame"], "silver_status": s["silver_status"],
                     "silver_decision": decision(s), "label_source": s["label_source"]})
    write_csv(rows, list(rows[0]), POUT / "review_rows.csv", public=False)
    # per unit
    per: dict[str, Counter] = {u: Counter() for u in reviewed}
    for r in rows:
        per[r["unit"]][r["silver_decision"]] += 1
        per[r["unit"]]["items"] += 1
    tok = {c["verb_key"]: c["n_tokens"] for c in cands}
    src = {c["verb_key"]: "|".join(c["sources"]) for c in cands}
    conf = []
    for rank, u in enumerate(reviewed, 1):
        c = per[u]
        conf.append({"rank": rank, "unit": u, "sources": src[u], "n_tokens": tok[u], "n_items": c["items"],
                     "n_target_or_abstained": c["items"] - c["NOT_TARGET"],
                     "n_usable": c["A"] + c["B"] + c["AMBIGUOUS"], "n_frame_a": c["A"], "n_frame_b": c["B"],
                     "n_ambiguous": c["AMBIGUOUS"], "n_non_locative": c["NON_LOCATIVE"], "n_not_target": c["NOT_TARGET"],
                     "n_abstained": c["ABSTAINED"], "verdict_m1": verdict(c, 1), "verdict_m2": verdict(c, 2),
                     "status": "exploratory"})
    write_csv(conf, list(conf[0]), OUT / "confirmation.csv")
    # agreement with SILVER
    ag = Counter((r["r0_outcome"], r["silver_decision"]) for r in rows)
    arow = []
    for o in OUTCOME_ORDER:
        for d in SILVER_DECISIONS:
            arow.append({"r0_outcome": o, "silver_decision": d, "n_items": ag.get((o, d), 0), "status": "descriptive"})
    write_csv(arow, list(arow[0]), OUT / "review_agreement.csv")
    dec = [r for r in rows if r["r0_outcome"] in ("A", "B") and r["silver_decision"] in ("A", "B", "AMBIGUOUS", "NON_LOCATIVE")]
    agree = sum(1 for r in dec if r["r0_outcome"] == r["silver_decision"])
    by_o = {o: {"n": sum(1 for r in dec if r["r0_outcome"] == o),
                "agree": sum(1 for r in dec if r["r0_outcome"] == o and r["silver_decision"] == o)} for o in ("A", "B")}
    qc = json.loads((JOB_REVIEW / "qc.json").read_text(encoding="utf-8"))
    summary = {
        "candidates": len(cands), "reviewed_units": len(reviewed), "reviewed_items": len(rows),
        "verdict_m1": dict(sorted(Counter(c["verdict_m1"] for c in conf).items())),
        "verdict_m2": dict(sorted(Counter(c["verdict_m2"] for c in conf).items())),
        "confirmed_m1": [c["unit"] for c in conf if c["verdict_m1"] == "CONFIRMED"],
        "confirmed_m2": [c["unit"] for c in conf if c["verdict_m2"] == "CONFIRMED"],
        "silver_decisions": dict(sorted(Counter(r["silver_decision"] for r in rows).items())),
        "agreement_r0_decided": {"items": len(dec), "agree": agree, "share": rnd(agree / len(dec)) if dec else None,
                                 "by_outcome": {o: {**v, "share": rnd(v["agree"] / v["n"]) if v["n"] else None}
                                                for o, v in by_o.items()},
                                 "note": "R0 outcome A / B vs the SILVER decision on target, non-abstained items; the "
                                         "draw is stratified by R0 outcome: agreement with SILVER, not accuracy, and "
                                         "not a corpus-wide rate"},
        "job": {"job_id": qc["job_id"], "kappa_first_run": qc["kappa_first_run"], "status": qc["status"],
                "abstention_share": qc["abstention_share"], "stops": qc["stops"],
                "items_sha256": frozen.get("items_sha256"), "frozen_json_sha256": sha256(JOB_REVIEW / "FROZEN.json"),
                "final_sha256": sha256(SILVER), "label_source": "ai"},
        "rule": "usable = is_target_verb Y, locative Y, not abstained; CONFIRMED iff >= m Frame A and >= m Frame B "
                "(m = 1 exploratory primary; m = 2 sensitivity); fixed before any label was read"}
    write_json(summary, OUT / "summary.json")
    inputs = [CLASSES / f"{t}.parquet" for t in ("verb_classes", "verb_signatures", "swap_candidates", "verb_profiles")]
    inputs += [DRAW_REVIEW / "manifest.json", DRAW_REVIEW / "ids.csv", JOB_REVIEW / "FROZEN.json", JOB_REVIEW / "qc.json",
               SILVER, ROLES / "manifest.json"]
    m = write_manifest(OUT, what="section6-both-v1 (E10c)", script=Path(__file__), inputs=inputs, private=POUT)
    bad = check_public(OUT)
    if bad:
        raise SystemExit("STOP: " + "; ".join(bad))
    print(f"wrote {len(m['outputs'])} public + {len(m['private_outputs'])} private files; git {m['git_tag']} "
          f"{(m['git_commit'] or '')[:12]} dirty={m['dirty']}")
    print(json.dumps({k: v for k, v in summary.items() if k != "job"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
