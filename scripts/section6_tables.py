"""§6(1) classification tables on Modern (E10a; EFRAT_SECTION_6 §5.9(1), §9.3 step 4; D-083).

Report-only. Reads the frozen E8 outputs only (classes-R0/verb_classes, instances, roles-R0/roles, the E8 manifests)
and writes results/s6/tables/:
- classes.csv            verbs (and tokens) per class: every level / view / scope / k, all keys and per key kind,
                          and the >= 20-token view. status: primary = unit / full / all / k = 1 / all keys / >= 1 token;
                          every other row = sensitivity, except the per-key-kind rows (descriptive).
- outcomes_by_genre.csv  R0 instance outcomes per genre (subcorpus) and view (descriptive).
- class_tokens_by_genre.csv  tokens per genre of the verbs of each PRIMARY class (descriptive; classes are never
                          recomputed per genre).
- unlemmatized.csv       the form: bucket (Dicta lemma [BLANK]): tokens, types, outcomes, classes (descriptive).
- verb_classes_unit_part<n>.csv  one row per non-unlemmatized verb unit at the primary view, with its k = 2 / 3 and
                          curated classes: the "dataset with each verb's category" for §7, split in parts of 6,000 rows
                          (n_tokens desc) only for the 2 MB file limit. With the unlemmatized keys it is also in
                          data/s6/tables/verb_classes_unit_all.csv (private only because of its size).
- manifests/             copies of the E8 (extract, roles-R0, classes-R0) and E9 draw manifest.json files.

Run:  uv run python scripts/section6_tables.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import (CLASS_ORDER, CLASSES, DRAW_REVIEW, DRAW_TEMPLATE, E8, GENRES, OUTCOME_ORDER,  # noqa: E402
                             PRIVATE, RESULTS, ROLES, check_public, key_kind, rnd, write_csv, write_manifest)

OUT = RESULTS / "tables"
POUT = PRIVATE / "tables"
VC = (CLASSES / "verb_classes.parquet").as_posix()
INST = (E8 / "instances" / "*.parquet").as_posix()
ROLE = (ROLES / "roles" / "*.parquet").as_posix()
#: E8 announcement (STAGES.md §6, s56-v1): unit / full / all / k = 1.
PART_ROWS = 6000
ANNOUNCED = {"A": 5702, "A/B": 5967, "B": 3995, "AMBIGUOUS": 326, "NON_LOCATIVE": 4206, "INSUFFICIENT_EVIDENCE": 42967}


def classes_table(con) -> list[dict]:
    rows = con.sql(f"select level, view, scope, k, verb_key, class, n_tokens from '{VC}'").fetchall()
    agg: dict[tuple, list[int]] = {}
    for level, view, scope, k, key, cls, ntok in rows:
        kinds = ("all", key_kind(key))
        for kind in kinds:
            for mt in (1, 20):
                if ntok < mt:
                    continue
                a = agg.setdefault((level, view, scope, k, kind, mt, cls), [0, 0])
                a[0] += 1
                a[1] += ntok
    tot: dict[tuple, list[int]] = {}
    for (level, view, scope, k, kind, mt, cls), (nv, nt) in agg.items():
        t = tot.setdefault((level, view, scope, k, kind, mt), [0, 0])
        t[0] += nv
        t[1] += nt
    out = []
    for key in sorted(agg, key=lambda x: (x[0] != "unit", x[1] != "full", x[2] != "all", x[3], x[4] != "all", x[4],
                                          x[5], CLASS_ORDER.index(x[6]))):
        level, view, scope, k, kind, mt, cls = key
        nv, nt = agg[key]
        tv, tt = tot[key[:6]]
        primary = (level, view, scope, k, kind, mt) == ("unit", "full", "all", 1, "all", 1)
        status = "primary" if primary else ("descriptive" if kind != "all" else "sensitivity")
        out.append({"level": level, "view": view, "scope": scope, "k": k, "key_kind": kind, "min_tokens": mt,
                    "class": cls, "n_verbs": nv, "share_verbs": rnd(nv / tv), "n_tokens": nt,
                    "share_tokens": rnd(nt / tt), "status": status})
    return out


def genre_tables(con) -> tuple[list[dict], list[dict]]:
    con.sql(f"""create temp table j as
        select i.subcorpus g, i.in_full_view f, i.in_curated_view c, i.unit_id u, r.outcome o
        from '{INST}' i join '{ROLE}' r using (instance_id)""")
    n = con.sql("select count(*) from j").fetchall()[0][0]
    if n != 19_612_455:
        raise SystemExit(f"STOP: instances x roles join gave {n:,} rows, expected 19,612,455")
    oc = []
    for view, col in (("full", "f"), ("curated", "c")):
        rows = con.sql(f"select g, o, count(*) from j where {col} group by all").fetchall()
        tot = {}
        for g, o, c in rows:
            tot[g] = tot.get(g, 0) + c
            tot["ALL"] = tot.get("ALL", 0) + c
        cnt = {}
        for g, o, c in rows:
            cnt[(g, o)] = c
            cnt[("ALL", o)] = cnt.get(("ALL", o), 0) + c
        for g in ("ALL",) + GENRES:
            for o in OUTCOME_ORDER:
                c = cnt.get((g, o), 0)
                oc.append({"view": view, "genre": g, "outcome": o, "n_instances": c,
                           "share": rnd(c / tot[g]) if tot.get(g) else None,
                           "status": "descriptive"})
    con.sql(f"""create temp table pc as select verb_key, class from '{VC}'
                where level='unit' and view='full' and scope='all' and k=1""")
    rows = con.sql("select j.g, pc.class, count(*) from j join pc on j.u = pc.verb_key where j.f group by all").fetchall()
    tot, cnt = {}, {}
    for g, cls, c in rows:
        cnt[(g, cls)] = c
        cnt[("ALL", cls)] = cnt.get(("ALL", cls), 0) + c
        tot[g] = tot.get(g, 0) + c
        tot["ALL"] = tot.get("ALL", 0) + c
    ct = []
    for g in ("ALL",) + GENRES:
        for cls in CLASS_ORDER:
            c = cnt.get((g, cls), 0)
            ct.append({"view": "full", "genre": g, "class_primary": cls, "n_tokens": c,
                       "share": rnd(c / tot[g]) if tot.get(g) else None, "status": "descriptive"})
    return oc, ct


def unlemmatized_table(con) -> list[dict]:
    out = []
    for view, col in (("full", "f"), ("curated", "c")):
        tot = con.sql(f"select count(*) from j where {col}").fetchall()[0][0]
        n, types = con.sql(f"select count(*), count(distinct u) from j where {col} and u like 'form:%'").fetchall()[0]
        out.append({"view": view, "measure": "tokens", "value": "", "n": n, "share": rnd(n / tot),
                    "status": "descriptive"})
        out.append({"view": view, "measure": "types", "value": "", "n": types, "share": None, "status": "descriptive"})
        oc = dict(con.sql(f"select o, count(*) from j where {col} and u like 'form:%' group by all").fetchall())
        for o in OUTCOME_ORDER:
            out.append({"view": view, "measure": "outcome", "value": o, "n": oc.get(o, 0),
                        "share": rnd(oc.get(o, 0) / n) if n else None, "status": "descriptive"})
    cl = dict(con.sql(f"""select class, count(*) from '{VC}' where level='unit' and view='full' and scope='all' and k=1
                         and verb_key like 'form:%' group by all""").fetchall())
    nt = sum(cl.values())
    for cls in CLASS_ORDER:
        out.append({"view": "full", "measure": "class_k1_types", "value": cls, "n": cl.get(cls, 0),
                    "share": rnd(cl.get(cls, 0) / nt) if nt else None, "status": "descriptive"})
    return out


VCOLS = ["verb_key", "key_kind", "class", "class_k2", "class_k3", "class_curated", "class_no_function_use",
         "n_tokens", "n_with_object", "n_a", "n_b", "n_nonlocative", "n_ambiguous", "n_undetermined",
         "n_function_use", "function_class", "in_lexicon", "paper_class", "agrees_with_paper", "putting_removal",
         "identity_verdict", "identity_family", "status"]


def verb_rows(con) -> list[dict]:
    base = con.sql(f"""
        select p.verb_key, p.class, k2.class, k3.class, cu.class, nf.class, p.n_tokens, p.n_with_object, p.n_a, p.n_b,
               p.n_nonlocative, p.n_ambiguous, p.n_undetermined, p.n_function_use, p.function_class, p.in_lexicon,
               p.paper_class, p.agrees_with_paper, p.putting_removal, p.identity_verdict, p.identity_family
        from (select * from '{VC}' where level='unit' and view='full' and scope='all' and k=1) p
        left join (select verb_key, class from '{VC}' where level='unit' and view='full' and scope='all' and k=2) k2 using (verb_key)
        left join (select verb_key, class from '{VC}' where level='unit' and view='full' and scope='all' and k=3) k3 using (verb_key)
        left join (select verb_key, class from '{VC}' where level='unit' and view='curated' and scope='all' and k=1) cu using (verb_key)
        left join (select verb_key, class from '{VC}' where level='unit' and view='full' and scope='no_function_use' and k=1) nf using (verb_key)
        order by p.n_tokens desc, p.verb_key""").fetchall()
    out = []
    for r in base:
        d = dict(zip(VCOLS[:2] + VCOLS[2:-1], [r[0], key_kind(r[0])] + list(r[1:])))
        d["status"] = "primary"
        out.append(d)
    return out


def main() -> None:
    con = duckdb.connect()
    cls = classes_table(con)
    prim = {r["class"]: r["n_verbs"] for r in cls if r["status"] == "primary"}
    if prim != ANNOUNCED:
        raise SystemExit(f"STOP: primary class counts {prim} != the E8 announcement {ANNOUNCED}")
    print("check: primary class counts = the E8 announcement")
    if OUT.exists():
        shutil.rmtree(OUT)
    if POUT.exists():
        shutil.rmtree(POUT)
    write_csv(cls, list(cls[0]), OUT / "classes.csv")
    oc, ct = genre_tables(con)
    write_csv(oc, list(oc[0]), OUT / "outcomes_by_genre.csv")
    write_csv(ct, list(ct[0]), OUT / "class_tokens_by_genre.csv")
    un = unlemmatized_table(con)
    write_csv(un, list(un[0]), OUT / "unlemmatized.csv")
    vr = verb_rows(con)
    pub = [r for r in vr if r["key_kind"] != "unlemmatized"]
    for i in range(0, len(pub), PART_ROWS):       # split only for the 2 MB file limit; order = n_tokens desc, key
        write_csv(pub[i:i + PART_ROWS], VCOLS, OUT / f"verb_classes_unit_part{i // PART_ROWS + 1}.csv")
    write_csv(vr, VCOLS, POUT / "verb_classes_unit_all.csv", public=False)
    mdir = OUT / "manifests"
    copies = {"e8_extract.manifest.json": E8 / "manifest.json", "e8_roles-R0.manifest.json": ROLES / "manifest.json",
              "e8_classes-R0.manifest.json": CLASSES / "manifest.json",
              "e9_draw_review.manifest.json": DRAW_REVIEW / "manifest.json",
              "e9_draw_template.manifest.json": DRAW_TEMPLATE / "manifest.json"}
    mdir.mkdir(parents=True, exist_ok=True)
    for name, src in copies.items():
        shutil.copyfile(src, mdir / name)
    inputs = [CLASSES / "verb_classes.parquet", E8 / "manifest.json", ROLES / "manifest.json",
              CLASSES / "manifest.json", DRAW_REVIEW / "manifest.json", DRAW_TEMPLATE / "manifest.json"]
    m = write_manifest(OUT, what="section6-tables-v1 (E10a)", script=Path(__file__), inputs=inputs, private=POUT,
                       extra={"note": "instances and roles-R0 are identified by the E8 manifests (their parquet "
                                      "hashes); they are read, not re-hashed",
                              "primary": "unit / full / all / k = 1 / all keys / >= 1 token",
                              "announced_primary_counts": ANNOUNCED})
    bad = check_public(OUT)
    if bad:
        raise SystemExit("STOP: " + "; ".join(bad))
    print(f"wrote {len(m['outputs'])} public + {len(m['private_outputs'])} private files; git {m['git_tag']} "
          f"{(m['git_commit'] or '')[:12]} dirty={m['dirty']}")
    print("primary:", prim)


if __name__ == "__main__":
    main()
