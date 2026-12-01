"""§6(3) characterization of the reviewed / confirmed verbs, and the template-proxy check (E10d; EFRAT_SECTION_6
§5.9(3); PROTOCOL_R2; D-083).

Report-only. Reads the frozen E8 outputs (instances, classes-R0 verb_classes / verb_preps), the E10c table
results/s6/both/confirmation.csv, and the frozen template SILVER job (template-modern-bf11721467; label_source = ai).
Writes results/s6/characterize/ (counts only):
- verbs.csv           one row per reviewed unit (the 100 of the candidate review; the CONFIRMED ones are the §6 answer):
                      verdict, tokens, dominant template proxy and its share, preposition families of the Frame A
                      Location PPs and the Frame B Locatum PPs (top family + counts), counts of B (putting) and MIN
                      (removal) PPs, putting / removal (classify), and the judgment dimensions (semantic field, path vs
                      mereological, manner of motion, spatial arguments) = not_determined: no SILVER job exists for
                      them and none of these units is a lexicon entry. status: exploratory (CONFIRMED) / descriptive.
- genre.csv           per reviewed unit and genre: tokens, share of the unit's tokens, and the genre's share of all
                      verb tokens (descriptive).
- template_check.csv  the template proxy (3 values) x the template SILVER (7 binyanim, mapped to the proxy's 3 values by
                      hebloc.loc.units.TEMPLATE_OF_BINYAN unchanged), counts per proxy value (descriptive).
- summary.json        agreement of the proxy with SILVER, the job's kappa / unclear counts.

Run:  uv run python scripts/section6_characterize.py
"""
from __future__ import annotations

import csv
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

import duckdb
import pyarrow as pa

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import (CLASSES, E8, GENRES, JOB_TEMPLATE, RESULTS, check_public, rnd, sha256,  # noqa: E402
                             write_csv, write_json, write_manifest)

from hebloc.loc.units import TEMPLATE_OF_BINYAN  # noqa: E402

OUT = RESULTS / "characterize"
CONF = RESULTS / "both" / "confirmation.csv"
TCHK = JOB_TEMPLATE / "final" / "template_check.csv"
INST = (E8 / "instances" / "*.parquet").as_posix()
VC = (CLASSES / "verb_classes.parquet").as_posix()
VP = (CLASSES / "verb_preps.parquet").as_posix()
#: the template SILVER labels (r2/template_pass.md) -> the binyan names of TEMPLATE_OF_BINYAN
LABEL_BINYAN = {"Simple": "qal", "Nifal": "nifal", "Intensive": "piel", "Pual": "pual", "Hitpael": "hitpael",
                "Causative": "hifil", "Hufal": "hofal"}
NOT_DETERMINED = "not_determined"


def read_csv(p: Path) -> list[dict]:
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fam_summary(rows: list[tuple]) -> tuple[str, str]:
    c = Counter()
    for fam, n in rows:
        c[fam] += n
    if not c:
        return "", ""
    top = sorted(c.items(), key=lambda x: (-x[1], x[0]))
    return top[0][0], "|".join(f"{f}:{n}" for f, n in top)


def verbs_and_genres(con, conf: list[dict]) -> tuple[list[dict], list[dict]]:
    units = [r["unit"] for r in conf]
    con.register("u", pa.table({"unit_id": units}))
    tp = defaultdict(Counter)
    gen = defaultdict(Counter)
    for unit, proxy, g, n in con.sql(f"""select i.unit_id, i.template_proxy, i.subcorpus, count(*) from '{INST}' i
                                         join u using (unit_id) where i.in_full_view group by all""").fetchall():
        tp[unit][proxy] += n
        gen[unit][g] += n
    allg = dict(con.sql(f"select subcorpus, count(*) from '{INST}' where in_full_view group by all").fetchall())
    allt = sum(allg.values())
    preps = defaultdict(list)
    for unit, frame, role, fam, n in con.sql(f"""select verb_key, frame, role, p_family, sum(count) from '{VP}' p
                                                 join u on p.verb_key = u.unit_id where level='unit' and view='full'
                                                 group by all""").fetchall():
        preps[unit].append((frame, role, fam, int(n)))
    pr = dict(con.sql(f"""select verb_key, putting_removal from '{VC}' v join u on v.verb_key = u.unit_id
                          where level='unit' and view='full' and scope='all' and k=1""").fetchall())
    vrows, grows = [], []
    for r in conf:
        u = r["unit"]
        tot = sum(tp[u].values())
        dom = sorted(tp[u].items(), key=lambda x: (-x[1], x[0]))[0] if tot else ("", 0)
        p = preps[u]
        a_top, a_all = fam_summary([(f, n) for fr, ro, f, n in p if fr == "A" and ro == "location"])
        b_top, b_all = fam_summary([(f, n) for fr, ro, f, n in p if fr == "B" and ro == "locatum"])
        vrows.append({"rank": r["rank"], "unit": u, "verdict_m1": r["verdict_m1"], "verdict_m2": r["verdict_m2"],
                      "n_tokens": r["n_tokens"], "n_usable_silver": r["n_usable"], "template_proxy": dom[0],
                      "template_proxy_share": rnd(dom[1] / tot) if tot else None,
                      "frame_a_location_pp_top": a_top, "frame_a_location_pp_families": a_all,
                      "frame_b_locatum_pp_top": b_top, "frame_b_locatum_pp_families": b_all,
                      "n_pp_b_family": sum(n for fr, ro, f, n in p if f == "B"),
                      "n_pp_min_family": sum(n for fr, ro, f, n in p if f == "MIN"),
                      "putting_removal": pr.get(u), "semantic_field": NOT_DETERMINED,
                      "path_or_mereological": NOT_DETERMINED, "manner_of_motion": NOT_DETERMINED,
                      "spatial_arguments": NOT_DETERMINED,
                      "status": "exploratory" if r["verdict_m1"] == "CONFIRMED" else "descriptive"})
        ut = sum(gen[u].values())
        for g in GENRES:
            n = gen[u].get(g, 0)
            grows.append({"rank": r["rank"], "unit": u, "verdict_m1": r["verdict_m1"], "genre": g, "n_tokens": n,
                          "share_of_unit": rnd(n / ut) if ut else None, "genre_share_all_verbs": rnd(allg.get(g, 0) / allt),
                          "status": "descriptive"})
    return vrows, grows


def template_tables(rows: list[dict]) -> tuple[list[dict], dict]:
    def group(label: str) -> str | None:
        b = LABEL_BINYAN.get(label)
        return TEMPLATE_OF_BINYAN.get(b) if b else None

    c = Counter((r["proxy"], r["template"]) for r in rows)
    out = []
    for (proxy, label), n in sorted(c.items()):
        g = group(label)
        known = proxy != "unknown"
        agrees = (g in proxy.split("|")) if (g and known) else None
        out.append({"proxy": proxy, "silver_template": label, "silver_group": g or "", "n_lemmas": n,
                    "agrees": "" if agrees is None else agrees, "status": "descriptive"})
    comparable = [r for r in out if r["agrees"] != ""]
    n = sum(r["n_lemmas"] for r in comparable)
    a = sum(r["n_lemmas"] for r in comparable if r["agrees"] is True)
    unique = [r for r in comparable if "|" not in r["proxy"]]
    nu = sum(r["n_lemmas"] for r in unique)
    au = sum(r["n_lemmas"] for r in unique if r["agrees"] is True)
    summ = {"lemmas": len(rows), "comparable": n, "agree": a, "agree_share": rnd(a / n) if n else None,
            "single_value_proxy": {"comparable": nu, "agree": au, "agree_share": rnd(au / nu) if nu else None},
            "proxy_unknown": sum(v for (p, _), v in c.items() if p == "unknown"),
            "silver_unclear": sum(v for (_, t), v in c.items() if t == "unclear"),
            "silver_not_a_verb": sum(v for (_, t), v in c.items() if t == "not_a_verb"),
            "mapping": "hebloc.loc.units.TEMPLATE_OF_BINYAN (qal, nifal -> Simple; piel, pual, hitpael -> Intensive; "
                       "hifil, hofal -> Causative); a multi-value proxy agrees if any value matches"}
    return out, summ


def main() -> None:
    con = duckdb.connect()
    if OUT.exists():
        shutil.rmtree(OUT)
    conf = read_csv(CONF)
    vrows, grows = verbs_and_genres(con, conf)
    write_csv(vrows, list(vrows[0]), OUT / "verbs.csv")
    write_csv(grows, list(grows[0]), OUT / "genre.csv")
    trows = read_csv(TCHK)
    if {r["label_source"] for r in trows} != {"ai"}:
        raise SystemExit("STOP: template SILVER label_source is not ai")
    tt, tsum = template_tables(trows)
    write_csv(tt, list(tt[0]), OUT / "template_check.csv")
    qc = json.loads((JOB_TEMPLATE / "qc.json").read_text(encoding="utf-8"))
    frozen = json.loads((JOB_TEMPLATE / "FROZEN.json").read_text(encoding="utf-8"))
    summary = {"reviewed_units": len(vrows),
               "confirmed_m1": [r["unit"] for r in vrows if r["verdict_m1"] == "CONFIRMED"],
               "template_check": tsum,
               "template_job": {"job_id": "template-modern-bf11721467", "items_sha256": frozen.get("items_sha256"),
                                "frozen_json_sha256": sha256(JOB_TEMPLATE / "FROZEN.json"), "final_sha256": sha256(TCHK),
                                "qc": {k: qc[k] for k in sorted(qc) if k not in ("job_id",)}, "label_source": "ai"},
               "note": "agreement with SILVER, never accuracy; judgment dimensions not determined (no SILVER job)"}
    write_json(summary, OUT / "summary.json")
    inputs = [CLASSES / "verb_classes.parquet", CLASSES / "verb_preps.parquet", CLASSES / "manifest.json",
              E8 / "manifest.json", CONF, TCHK, JOB_TEMPLATE / "FROZEN.json", JOB_TEMPLATE / "qc.json"]
    m = write_manifest(OUT, what="section6-characterize-v1 (E10d)", script=Path(__file__), inputs=inputs)
    bad = check_public(OUT)
    if bad:
        raise SystemExit("STOP: " + "; ".join(bad))
    print(f"wrote {len(m['outputs'])} files; git {m['git_tag']} {(m['git_commit'] or '')[:12]} dirty={m['dirty']}")
    print(json.dumps({k: v for k, v in summary.items() if k != "template_job"}, ensure_ascii=False, indent=1))
    print("template qc keys:", sorted(qc))


if __name__ == "__main__":
    main()
