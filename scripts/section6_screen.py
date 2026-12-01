"""§6(3) artefact screen of the units for which SILVER found both frames in the sampled instances (m = 1)
(E11; Ori's instruction on the characterization; EFRAT_SECTION_6 §5.9(3); D-083).

Report-only. Reads only the step-2 tables (the frozen E8 extract: instances/*.parquet, arguments/*.parquet), the ids and
SILVER frames of the reviewed instances (private data/s6/both/review_rows.csv, made in E10c from the frozen review job;
label_source = ai) and the unit list (results/s6/both/summary.json, confirmed_m1). No new SILVER job, no manual label.

Supporting instances = the reviewed instances of these units whose SILVER decision is Frame A or Frame B.

Writes results/s6/characterize/screen/ (counts, single word forms and lemmas only; never a sentence):
- forms.csv            unit, SILVER frame, form, form pattern, n
- voice_template.csv   unit, frame, voice, template_proxy, n
- objects.csv          unit, frame, object slot (DO / PASSIVE_SUBJ / none), do_kind, head_upos, deprel, is_pronoun,
                       head_lemma, genuine (rule 2 below), n
- preps.csv            unit, frame, p_family, p_exact, PP head_lemma, n
- status.csv           per unit: A / B supporting counts at each screen step, the status and its basis
- summary.json, manifest.json

FORM PATTERNS (fixed before the first run). A form is matched whole, after optional proclitics
ו / ש / כש / וש / וכש / ה / וה / שה. Order: ambiguous, then each non-base verb, then base; else `other`.
  בא     base      בא(ה|ו|ת|תי|נו|תם|תן|ים|ות) · [יתאנ]בוא(ו|י) · (מ)לבוא · לבא · בוא(י|ו)
         nonbase   הביא: הביא(ה|ו) · הבא(תי|ת|נו|תם|תן) · מביא(ה|ים|ות) · [יתאנ]ביא(ו|י) · (מ)להביא ·
                   הובא(ה|ו) · מובא(ת|ים|ות) · [יתאנ]ובא(ו)
         ambiguous הבא(ה|ים|ות)  (definite participle "the next / coming", or the imperative / noun of הביא)
  יצא    base      יצא(ה|ו|תי|ת|נו|תם|תן) · יוצא(ת|ים|ות) · [תאנ]צא(ו|י) · (מ)לצאת · צא(י|ו)
         nonbase   הוציא: הוציא(ה|ו) · הוצא(תי|נו|תם|תן|ו) · מוציא(ה|ים|ות) · [יתאנ]וציא(ו|י) · (מ)להוציא
         ambiguous הוצאה · הוצאת · הוצא · מוצא(ת|ים|ות)  (nouns "expense / publisher / origin", or the passive)
         note      יוצא is counted as base; unpointed, it is also the passive future of הוציא.
  נכנס   base      נכנס(ה|ו|תי|ת|נו|תם|ים|ות) · [יתאנ]י?כנס(ו|י) · ייכנס(ו) · (מ)להי?כנס · היכנס(ו|י)
         nonbase   הכניס: הכניס(ה|ו) · הכנס(תי|נו|תם) · מכניס(ה|ים|ות) · [יתאנ]כניס(ו|י) · (מ)להכניס ·
                   הוכנס(ה|ו) · מוכנס(ת|ים|ות) · [יתאנ]וכנס(ו)
                   התכנס: התכנס(ה|ו|תי|נו) · מתכנס(ת|ים|ות) · [יתאנ]תכנס(ו) · (מ)להתכנס
         ambiguous הכנס · הכנסת · הכנסה  (imperatives, the noun "income", הכנסת = also "the Knesset")
  זכה    base      זכה · זכתה · זכו · זכי(תי|ת|נו|תם|תן) · זוכ(ה|ים|ות)
         nonbase   זיכה: זיכ(ה|תה|ו|יתי|ית|ינו) · מזכ(ה|ים|ות)
         ambiguous [יתאנ]זכה · [יתנ]זכו · (מ)לזכות  (the future and infinitive of זכה and זיכה are spelled alike)
         note      זוכה is counted as base; unpointed, it is also the passive past of זיכה.

STATUS RULES (fixed before the first run; applied in order):
  1. (b) collapse   if, after removing the `nonbase` instances, the unit no longer has >= 1 A and >= 1 B instance.
                    Sensitivity (reported, not used): also removing `ambiguous`.
  2. (c) artefact   if, after step 1, removing the instances whose object is not genuine leaves no A + B. Not genuine:
                    no DO / passive subject; or head_upos not NOUN / PROPN / PRON (pronoun and suffix objects are
                    genuine, and reported); or a head lemma in TIME_MEASURE.
  3. otherwise      `screen_passed`: (a) candidate genuine alternation or (d) non-spatial alternation is a judgment
                    from preps.csv, recorded in JUDGMENT below with its reason and marked as interpretation.

Run:  uv run python scripts/section6_screen.py      (deterministic: a re-run is byte-identical)
      AFTER scripts/section6_characterize.py, which clears results/s6/characterize/ before writing; the screen keeps its
      own manifest.json (characterize's manifest does not list screen/).
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import E8, PRIVATE, RESULTS, check_public, write_csv, write_json, write_manifest  # noqa: E402

OUT = RESULTS / "characterize" / "screen"
REVIEW_ROWS = PRIVATE / "both" / "review_rows.csv"
BOTH_SUMMARY = RESULTS / "both" / "summary.json"

P = r"^(?:ו|ש|כש|וש|וכש|ה|וה|שה)?"
PATTERNS = {
    "unit:בא": {
        "ambiguous": [r"הבא(?:ה|ים|ות)?"],
        "nonbase": {"הביא": [r"הביא(?:ה|ו)?", r"הבא(?:תי|ת|נו|תם|תן)", r"מביא(?:ה|ים|ות)?", r"[יתאנ]ביא(?:ו|י)?",
                             r"מ?להביא", r"הובא(?:ה|ו)?", r"מובא(?:ת|ים|ות)?", r"[יתאנ]ובא(?:ו)?"]},
        "base": [r"בא(?:ה|ו|ת|תי|נו|תם|תן|ים|ות)?", r"[יתאנ]בוא(?:ו|י)?", r"מ?לבוא", r"לבא", r"בוא(?:י|ו)?"],
    },
    "unit:יצא": {
        "ambiguous": [r"הוצאה", r"הוצאת", r"הוצא", r"מוצא(?:ת|ים|ות)?"],
        "nonbase": {"הוציא": [r"הוציא(?:ה|ו)?", r"הוצא(?:תי|נו|תם|תן|ו)", r"מוציא(?:ה|ים|ות)?", r"[יתאנ]וציא(?:ו|י)?",
                              r"מ?להוציא"]},
        "base": [r"יצא(?:ה|ו|תי|ת|נו|תם|תן)?", r"יוצא(?:ת|ים|ות)?", r"[תאנ]צא(?:ו|י)?", r"מ?לצאת", r"צא(?:י|ו)?"],
    },
    "unit:נכנס": {
        "ambiguous": [r"הכנס", r"הכנסת", r"הכנסה"],
        "nonbase": {"הכניס": [r"הכניס(?:ה|ו)?", r"הכנס(?:תי|נו|תם)", r"מכניס(?:ה|ים|ות)?", r"[יתאנ]כניס(?:ו|י)?",
                              r"מ?להכניס", r"הוכנס(?:ה|ו)?", r"מוכנס(?:ת|ים|ות)?", r"[יתאנ]וכנס(?:ו)?"],
                    "התכנס": [r"התכנס(?:ה|ו|תי|נו)?", r"מתכנס(?:ת|ים|ות)?", r"[יתאנ]תכנס(?:ו)?", r"מ?להתכנס"]},
        "base": [r"נכנס(?:ה|ו|תי|ת|נו|תם|ים|ות)?", r"[יתאנ]י?כנס(?:ו|י)?", r"ייכנס(?:ו)?", r"מ?להי?כנס",
                 r"היכנס(?:ו|י)?"],
    },
    "unit:זכה": {
        "ambiguous": [r"[יתאנ]זכה", r"[יתנ]זכו", r"מ?לזכות"],
        "nonbase": {"זיכה": [r"זיכ(?:ה|תה|ו|יתי|ית|ינו)", r"מזכ(?:ה|ים|ות)"]},
        "base": [r"זכה", r"זכתה", r"זכו", r"זכי(?:תי|ת|נו|תם|תן)", r"זוכ(?:ה|ים|ות)"],
    },
}
TIME_MEASURE = {"שנה", "יום", "שבוע", "חודש", "שעה", "דקה", "רגע", "פעם", "בוקר", "ערב", "לילה", "עשור", "אחוז", "שקל",
                "דולר", "מיליון", "אלף", "מאה", "נקודה", "מטר", "קילומטר"}
GENUINE_UPOS = {"NOUN", "PROPN", "PRON"}
#: Judgments for units that pass rules 1-2 (filled only after the screen; each with its reason; interpretation).
#: Approved by Efrat after the first run (2026-12-01): rule 3 is widened to allow (c) by judgment when the objects are
#: nominal but cannot be the paper's roles; the status_kind column says "judgment" for every entry here.
_ROLE = ("intransitive motion verb: the mover is the subject; the Frame A objects look like post-verbal subjects "
         "tagged obj, the Frame B objects are bare place nouns (goal / source); no internal Locatum argument")
JUDGMENT: dict[str, tuple[str, str]] = {
    "unit:בא": ("c_artefact", _ROLE),
    "unit:יצא": ("c_artefact", _ROLE + "; the Frame B ב- phrase is temporal (יום)"),
    "unit:נכנס": ("c_artefact", _ROLE),
    "unit:זכה": ("d_non_spatial", "זכה ב-פרס ~ זיכה X ב-פרס: transfer of possession, not space; both Frame B forms "
                                  "are spelled like the Piel זיכה (ambiguous), so the strict sensitivity loses Frame B"),
}


def full(p: str) -> re.Pattern:
    return re.compile(P + p + "$")


def form_pattern(unit: str, form: str) -> str:
    spec = PATTERNS[unit]
    if any(full(p).match(form) for p in spec["ambiguous"]):
        return "ambiguous"
    for verb, pats in spec["nonbase"].items():
        if any(full(p).match(form) for p in pats):
            return f"nonbase:{verb}"
    if any(full(p).match(form) for p in spec["base"]):
        return "base"
    return "other"


def has_both(rows: list[dict]) -> tuple[int, int, bool]:
    a = sum(r["frame"] == "A" for r in rows)
    b = sum(r["frame"] == "B" for r in rows)
    return a, b, a >= 1 and b >= 1


def main() -> int:
    units = json.loads(BOTH_SUMMARY.read_text(encoding="utf-8"))["confirmed_m1"]
    with open(REVIEW_ROWS, encoding="utf-8-sig", newline="") as fh:
        rev = [r for r in csv.DictReader(fh) if r["unit"] in units and r["silver_decision"] in ("A", "B")]
    ids = sorted({r["instance_key"] for r in rev})
    frame_of = {r["instance_key"]: (r["unit"], r["silver_decision"]) for r in rev}

    con = duckdb.connect()
    con.execute("CREATE TEMP TABLE ids(instance_id VARCHAR)")
    con.executemany("INSERT INTO ids VALUES (?)", [(i,) for i in ids])
    inst = {r[0]: r for r in con.execute(
        f"SELECT i.instance_id, i.form, i.voice, i.template_proxy, i.do_kind FROM read_parquet('{E8.as_posix()}/instances/*.parquet') i "
        "JOIN ids USING (instance_id)").fetchall()}
    args = con.execute(
        f"SELECT a.instance_id, a.arg_idx, a.slot, a.do_kind, a.head_upos, a.deprel, a.is_pronoun, a.head_lemma, a.p_exact, "
        f"a.p_family FROM read_parquet('{E8.as_posix()}/arguments/*.parquet') a JOIN ids USING (instance_id) "
        "ORDER BY a.instance_id, a.arg_idx").fetchall()
    missing = sorted(set(ids) - set(inst))
    if missing:
        raise SystemExit(f"STOP: {len(missing)} supporting instances not found in the extract")

    by_inst: dict[str, list] = {i: [] for i in ids}
    for a in args:
        by_inst[a[0]].append(a)

    rows = []          # one per supporting instance (in memory only; never written)
    for i in ids:
        unit, frame = frame_of[i]
        _, form, voice, tproxy, _ = inst[i]
        objs = [a for a in by_inst[i] if a[2] in ("DO", "PASSIVE_SUBJ")]
        obj = next((a for a in objs if a[2] == "DO"), objs[0] if objs else None)
        if obj is None:
            o = {"slot": "none", "do_kind": "", "head_upos": "", "deprel": "", "is_pronoun": "", "head_lemma": ""}
            genuine = False
        else:
            o = {"slot": obj[2], "do_kind": obj[3] or "", "head_upos": obj[4] or "", "deprel": obj[5] or "",
                 "is_pronoun": str(bool(obj[6])), "head_lemma": obj[7] or ""}
            genuine = (o["do_kind"] in ("pronoun", "suffix") or o["head_upos"] in GENUINE_UPOS) and \
                o["head_lemma"] not in TIME_MEASURE
        rows.append({"id": i, "unit": unit, "frame": frame, "form": form or "", "pattern": form_pattern(unit, form or ""),
                     "voice": voice or "", "template_proxy": tproxy or "", "obj": o, "genuine": genuine,
                     "pps": [a for a in by_inst[i] if a[2] == "PP"]})

    def tally(keyf, cols):
        c = Counter(keyf(r) for r in rows)
        out = [dict(zip(cols, k), n=n) for k, n in c.items()]
        return sorted(out, key=lambda d: (d["unit"], d["frame"], -d["n"], [str(d[x]) for x in cols]))

    forms = tally(lambda r: (r["unit"], r["frame"], r["form"], r["pattern"]), ["unit", "frame", "form", "pattern"])
    vt = tally(lambda r: (r["unit"], r["frame"], r["voice"], r["template_proxy"]),
               ["unit", "frame", "voice", "template_proxy"])
    ocols = ["slot", "do_kind", "head_upos", "deprel", "is_pronoun", "head_lemma"]
    objects = tally(lambda r: (r["unit"], r["frame"], *[r["obj"][c] for c in ocols], str(r["genuine"])),
                    ["unit", "frame", *ocols, "genuine"])
    pc = Counter()
    for r in rows:
        for a in r["pps"] or [None]:
            pc[(r["unit"], r["frame"], a[9] if a else "none", a[8] if a else "", a[7] if a else "")] += 1
    preps = sorted([{"unit": k[0], "frame": k[1], "p_family": k[2], "p_exact": k[3], "head_lemma": k[4] or "", "n": n}
                    for k, n in pc.items()], key=lambda d: (d["unit"], d["frame"], -d["n"], d["p_family"], d["p_exact"],
                                                            d["head_lemma"]))

    status, summ = [], {}
    for u in sorted(units):
        ur = [r for r in rows if r["unit"] == u]
        a0, b0, _ = has_both(ur)
        s1 = [r for r in ur if not r["pattern"].startswith("nonbase:")]
        a1, b1, ok1 = has_both(s1)
        s1x = [r for r in s1 if r["pattern"] != "ambiguous"]
        a1x, b1x, ok1x = has_both(s1x)
        s2 = [r for r in s1 if r["genuine"]]
        a2, b2, ok2 = has_both(s2)
        nonbase = sorted({r["pattern"].split(":", 1)[1] for r in ur if r["pattern"].startswith("nonbase:")})
        if not ok1:
            st, basis, kind = "b_collapse", "real verb(s): " + ", ".join(nonbase), "rule"
        elif not ok2:
            st, basis, kind = "c_artefact", "no A + B left with a genuine object", "rule"
        elif u in JUDGMENT:
            (st, basis), kind = JUDGMENT[u], "judgment"
        else:
            st, basis, kind = "screen_passed", "judgment (a) / (d) pending", "pending"
        rec = {"unit": u, "a_all": a0, "b_all": b0, "a_base": a1, "b_base": b1, "a_base_strict": a1x, "b_base_strict": b1x,
               "both_base_strict": ok1x, "a_genuine": a2, "b_genuine": b2,
               "n_nonbase": sum(r["pattern"].startswith("nonbase:") for r in ur),
               "n_ambiguous": sum(r["pattern"] == "ambiguous" for r in ur),
               "n_other_form": sum(r["pattern"] == "other" for r in ur),
               "n_not_genuine": sum(not r["genuine"] for r in ur), "nonbase_verbs": "|".join(nonbase),
               "status": st, "basis": basis, "status_kind": kind,
               "semantic_field": "not_determined", "path_or_mereological": "not_determined",
               "manner_of_motion": "not_determined", "spatial_arguments": "not_determined", "status_label": "exploratory"}
        status.append(rec)
        summ[u] = {k: rec[k] for k in ("a_all", "b_all", "status", "basis")}

    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(forms, ["unit", "frame", "form", "pattern", "n"], OUT / "forms.csv")
    write_csv(vt, ["unit", "frame", "voice", "template_proxy", "n"], OUT / "voice_template.csv")
    write_csv(objects, ["unit", "frame", *ocols, "genuine", "n"], OUT / "objects.csv")
    write_csv(preps, ["unit", "frame", "p_family", "p_exact", "head_lemma", "n"], OUT / "preps.csv")
    write_csv(status, list(status[0]), OUT / "status.csv")
    write_json({"supporting_instances": len(rows), "units": summ,
                "rules": "see the docstring of scripts/section6_screen.py (fixed before the first run)",
                "note": "SILVER = AI labels; the screen uses only the instances where SILVER found Frame A or B; "
                        "counts and single word forms only"}, OUT / "summary.json")
    write_manifest(OUT, what="section6-screen-v1: artefact screen of the m = 1 units (E11, Ori's instruction)",
                   script=Path(__file__), inputs=[REVIEW_ROWS, BOTH_SUMMARY])
    bad = check_public(OUT)
    if bad:
        print("PUBLIC CHECK FAILED:", *bad, sep="\n  ")
        return 1
    print(f"supporting instances: {len(rows)}")
    for s in status:
        print(f"  {s['unit']}: A/B {s['a_all']}/{s['b_all']} -> base {s['a_base']}/{s['b_base']} -> genuine "
              f"{s['a_genuine']}/{s['b_genuine']}; nonbase {s['n_nonbase']}, ambiguous {s['n_ambiguous']}, "
              f"other {s['n_other_form']}: {s['status']} ({s['basis']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
