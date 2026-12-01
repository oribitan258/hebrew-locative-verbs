"""QC for the §6 chapter (docs/SECTION_6.md) and its supplement (docs/SECTION_6_SUPPLEMENT.md); E11, D-083.

Modelled on scripts/section5_qc.py (D-081), with the same tags:
    <!--e:EVIDENCE_ID[,ID2...]-->   a value in results/s6/evidence/evidence_map.csv (scripts/section6_evidence.py)
    <!--p:PAGE-->                   a number quoted from the paper (checked by hand against the PDF)
Checks:
  1. every e-tag: the printed value equals the evidence value (formatting rules below);
  2. numbers WITHOUT a tag: each must be structural (section, table, figure, page, footnote, k / m, 95%) or repeat a
     value tagged in either file; anything else is reported as untraced;
  3. the §5 conventions (D-081, D-083 item 2):
     - every table / figure caption (a line starting "**טבלה" or "**איור") names its status ("מעמד:");
     - every image link resolves to an existing file;
     - the chapter names no internal stage, gate, decision id, tag or commit; neither file says "accuracy" or
       "צינור", and "דיוק" appears only as "דיוק המנתח" (the parser);
     - open placeholders (<!-- PLACEHOLDER ... -->) are listed (a warning: the chapter is not final while any remains);
  4. rewrites the traceability table (supplement, between the APPENDIX-A markers).
Exit code 1 if any check fails (placeholders alone do not fail).

Run:  uv run python scripts/section6_qc.py [--no-write]
Formatting rules: "12,016" = 12016; "69.0%" = share 0.690 (within 0.05 points); "0.251" = 0.2511 rounded to the
printed decimals; "3/19" exact; "a–b" ranges against "[lo, hi]"; Hebrew class / verdict labels against their codes.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "SECTION_6.md"
SUPP = ROOT / "docs" / "SECTION_6_SUPPLEMENT.md"
DOCS = [("פרק", DOC), ("משלים", SUPP)]
EMAP = ROOT / "results" / "s6" / "evidence" / "evidence_map.csv"

LABELS = {"עדות לא מספקת": "INSUFFICIENT_EVIDENCE", "לא לוקטיבי": "NON_LOCATIVE", "עמום": "AMBIGUOUS",
          "לא נקבע": "UNDETERMINED", "אושר": "CONFIRMED", "לא אושר": "NOT_CONFIRMED", "לא הוכרע": "UNDECIDED",
          "תואם": "consistent", "אינו תואם": "inconsistent", "אין מפתח": "ABSENT",
          "קל": "Simple", "פיעל": "Intensive", "הפעיל": "Causative", "שניהם": "BOTH",
          "ב-": "B", "מן": "MIN", "ל-": "LE", "על": "AL", "אל": "EL", "אחרת": "OTHER", "בלי צירוף": "none",
          "לא נקבעו": "not_determined", "תוצר ניתוח או תפקידים": "c_artefact", "חילוף לא מרחבי": "d_non_spatial",
          "קריסת למה": "b_collapse", "חילוף אמיתי אפשרי": "a_candidate"}
NUM = r"\d[\d,]*(?:\.\d+)?%?"
PRINTED = re.compile(
    r"(`[^`]+`|\d+/\d+|" + NUM + r"\s*\(\d+(?:\.\d+)?%\)|" + NUM + r"–" + NUM + r"|" + NUM +
    r"|R\d|A/B|A|B|" + "|".join(re.escape(x) for x in sorted(LABELS, key=len, reverse=True)) + r")\s*$")
TAG = re.compile(r"<!--([ep]):(.*?)-->")


def fnum(s: str) -> float:
    return float(s.replace(",", "").rstrip("%"))


def match(printed: str, value: str) -> bool:
    p = printed.strip().strip("`").replace("\\|", "|")
    v = value.strip()
    if p in LABELS:
        return LABELS[p] == v
    if p == v:
        return True
    m = re.fullmatch(r"(\d+)\s*\((\d+(?:\.\d+)?)%\)", p)
    if m:
        mv = re.fullmatch(r"(\d+)\s*\(([\d.]+)\)", v)
        return bool(mv) and m.group(1) == mv.group(1) and abs(float(m.group(2)) -
                                                              100 * float(mv.group(2))) <= 0.05 + 1e-9
    m = re.fullmatch(r"(" + NUM + r")–(" + NUM + r")", p)
    if m:
        mv = re.fullmatch(r"\[([\d.]+), ([\d.]+)\]", v)
        if not mv:
            return False
        return all(match(a, b) for a, b in zip(m.groups(), mv.groups()))
    try:
        fv = float(v)
    except ValueError:
        return False
    if p.endswith("%"):
        return abs(fnum(p) - 100 * fv) <= 0.05 + 1e-9
    if "." in p:
        d = len(p.split(".")[1])
        return abs(round(fv, d) - fnum(p)) < 10 ** -(d + 3) or abs(fv - fnum(p)) <= 0.5 * 10 ** -d + 1e-12
    return fnum(p) == fv


# Structural numbers: removed before the untraced-number scan.
STRUCTURAL = [
    r"\b[56]\.\d+(?:\.\d+)?[אב]?",               # chapter sections, tables, figures (and §5 cross-references)
    r"טבלאות [56]\.\d+–[56]\.\d+", r"איורים [56]\.\d+–[56]\.\d+",
    r"עמ'\s*\d+(?:–\d+)?(?:\s*ו-\d+)?",           # paper pages
    r"הער(?:ה|ות)\s*\d+(?:\s*(?:ו-|–)\d+)?(?:,\s*עמ'\s*\d+(?:\s*ו-\d+)?)?",  # footnotes
    r"סעיף\s*\d+(?:\.\d+)*", r"סעיפים\s*\d+(?:\.\d+)?–\d+(?:\.\d+)?", r"פרק(?:ים)?\s*\d+(?:–\d+)?",
    r"דוגמה\s*\(\d+\)", r"טבלה\s*\d+", r"טבלאות\s*\d+(?:,\s*\d+)*\s*ו-\d+",
    r"\b[km]\s*=\s*\d", r"95%", r"\b[mk]\s*≥\s*\d", r"\b20(?=\s*מופעים)",  # 20 = the pre-set evidence threshold
    r"\bR[012]\b", r"\bF1\b", r"macro-F1", r"\bS56-v1\b", r"sha256", r"\b2017\b",
    r"Doron & Dubnov 2017", r"\(\d\)", r"\*\*\d\.", r"(?m)^\s*\d\.", r"p\s*=",
    r"נ\d", r"pp\. \d+–\d+",                      # supplement sections; the citation
    r"\bf[1-4]_\w+",                              # figure file stems
]

#: Internal names the chapter must not contain (D-083 item 2: no internal stage names, gates or commits).
FORBIDDEN_CHAPTER = [
    (r"\bE(?:[1-9]|1[0-2])[a-e]?\b", "stage name"), (r"\b(?:G[1-7]|O[1-5][ab]?|H1|D[1-4][a-e]?)\b", "stage / gate"),
    (r"\bD-0\d\d\b", "decision id"), (r"\bs56-", "release tag"), (r"\bM\d{1,2}\b", "message id"),
    (r"(?<![0-9A-Za-z])(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}(?![0-9A-Za-z])", "commit-like hash"),
]
FORBIDDEN_BOTH = [(r"accuracy", "'accuracy'"), (r"צינור", "'צינור'"),
                  (r"confirmed alternat|(?:פעלים|פועל)\s+(?:מתחלפים|מתחלף)\s+שאושר|שאושר[וה]?\b|\bאושרו?\b|\bאישרה\b",
                   "'confirmed' wording (Ori: 'SILVER found both frames in the sampled instances')"),
                  (r"(?<!ולא כ)דיוק(?! המנתח)", "'דיוק' (allowed only as 'דיוק המנתח' or 'ולא כדיוק')")]


def check_doc(label: str, text: str, ev: dict, printed_values: set, rows: list, paper: list,
              errors: list) -> str:
    """Check the e-tags of one document; return the untagged-number scan text of its body."""
    body = re.sub(r"<!-- APPENDIX-A START -->.*?<!-- APPENDIX-A END -->", "", text, flags=re.S)
    blank = list(body)
    for m in TAG.finditer(body):
        kind, ref = m.groups()
        pm = PRINTED.search(body[:m.start()])
        if not pm:
            errors.append(f"[{label}] no printed value before tag {ref}")
            continue
        printed = pm.group(1)
        for i in range(pm.start(1), m.end()):
            blank[i] = " "
        for part in re.findall(r"\d[\d,]*(?:\.\d+)?%?", printed):
            printed_values.add(part.replace(",", ""))
        if kind == "p":
            paper.append((printed, ref))
            continue
        for one in ref.split(","):
            if one not in ev:
                errors.append(f"[{label}] unknown evidence id {one}")
                continue
            if not match(printed, ev[one]["value"]):
                errors.append(f"[{label}] MISMATCH {one}: printed {printed!r} vs evidence {ev[one]['value']!r}")
            rows.append((label, printed, one, ev[one]))
    scan = TAG.sub("", "".join(blank))
    scan = re.sub(r"<!--.*?-->", "", scan, flags=re.S)           # other comments (placeholders)
    scan = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", scan)            # image links
    scan = re.sub(r"\[[^\]]*\]\([^)]*\)", "", scan)              # links
    scan = re.sub(r"`[^`]*`", "", scan)                        # code spans (keys, file names)
    for pat in STRUCTURAL:
        scan = re.sub(pat, " ", scan)
    return scan


def conventions(label: str, path: Path, text: str, errors: list, warnings: list) -> None:
    body = re.sub(r"<!-- APPENDIX-A START -->.*?<!-- APPENDIX-A END -->", "", text, flags=re.S)
    for ln in body.splitlines():
        if re.match(r"\*\*(?:טבלה|איור)\s", ln) and "מעמד:" not in ln:
            errors.append(f"[{label}] caption without a status label: {ln[:70]}")
    for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", body):
        if not (path.parent / m.group(1)).resolve().is_file():
            errors.append(f"[{label}] missing image: {m.group(1)}")
    prose = TAG.sub("", body)
    checks = FORBIDDEN_BOTH + (FORBIDDEN_CHAPTER if label == "פרק" else [])
    for pat, what in checks:
        for m in re.finditer(pat, prose):
            ctx = prose[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
            errors.append(f"[{label}] forbidden {what}: …{ctx}…")
    for m in re.finditer(r"<!--\s*PLACEHOLDER(.*?)-->", body, flags=re.S):
        warnings.append(f"[{label}] open placeholder:{m.group(1).strip()[:80]}")


def main() -> int:
    write = "--no-write" not in sys.argv
    ev = {r["id"]: r for r in csv.DictReader(open(EMAP, encoding="utf-8-sig"))}
    texts = {label: path.read_text(encoding="utf-8") for label, path in DOCS}
    errors, warnings, rows, paper = [], [], [], []
    printed_values: set = set()
    scans = {label: check_doc(label, texts[label], ev, printed_values, rows, paper, errors) for label, _ in DOCS}
    for label, path in DOCS:
        conventions(label, path, texts[label], errors, warnings)

    untraced, repeats = [], []
    for label, scan in scans.items():
        for m in re.finditer(NUM, scan):
            tok = m.group(0).rstrip(",.")
            if tok in ("0",):
                continue
            key = tok.replace(",", "")
            line = scan[max(0, m.start() - 40):m.end() + 20].replace("\n", " ")
            (repeats if key in printed_values else untraced).append((label, tok, line))

    files: dict = {}
    first: dict = {}
    for label, printed, eid, r in rows:
        files.setdefault((printed, eid), [])
        if label not in files[(printed, eid)]:
            files[(printed, eid)].append(label)
        first.setdefault((printed, eid), r)
    lines = [
        "כל מספר בפרק ובקובץ זה שנלקח מן התוצאות מסומן בתג נסתר, והסקריפט `scripts/section6_qc.py` בודק שהוא זהה "
        "לערך שבמפת הראיות (`results/s6/evidence/evidence_map.csv`). הטבלה נבנית מחדש מן התגים בכל הרצה.", "",
        "| # | הערך | מופיע ב- | מזהה הראיה | מקור | בורר | שדה | מעמד |",
        "|---|---|---|---|---|---|---|---|"]
    for n, ((printed, eid), r) in enumerate(first.items(), 1):
        lines.append(f"| {n} | {printed.replace('|', '¦')} | {' + '.join(files[(printed, eid)])} | `{eid}` | "
                     f"`{r['source']}` | {r['selector'].replace('|', '¦')} | {r['field']} | {r['status']} |")
    if paper:
        lines += ["", "**מספרים שצוטטו מן המאמר** (נבדקו מול המאמר):", "", "| הערך | עמוד במאמר |", "|---|---|"]
        for printed, page in sorted(set(paper), key=lambda t: (int(t[1]), t[0])):
            lines.append(f"| {printed} | {page} |")
    appendix = "\n".join(lines)
    if write:
        new = re.sub(r"(<!-- APPENDIX-A START -->\n).*?(<!-- APPENDIX-A END -->)",
                     lambda mm: mm.group(1) + appendix + "\n" + mm.group(2), texts["משלים"], flags=re.S)
        if new != texts["משלים"]:
            SUPP.write_bytes(new.encode("utf-8"))

    print(f"tagged values checked: {len(rows)} (distinct {len(first)}); paper numbers: {len(set(paper))}")
    for label, _ in DOCS:
        print(f"  {label}: {sum(1 for r in rows if r[0] == label)} tagged values")
    print(f"errors: {len(errors)}")
    for e in errors:
        print("  ", e)
    print(f"untagged numbers that repeat a tagged value: {len(repeats)}")
    for label, tok, line in repeats:
        print(f"   [{label}] {tok:>10} | {line}")
    print(f"untraced numbers: {len(untraced)}")
    for label, tok, line in untraced:
        print(f"   [{label}] {tok:>10} | {line}")
    print(f"warnings (open placeholders): {len(warnings)}")
    for w in warnings:
        print("  ", w)
    ok = not errors and not untraced
    print("QC OK" if ok else "QC FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
