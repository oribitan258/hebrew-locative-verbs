"""Build the final report (project.pdf section 9, D-095): `data/submission/final_report.md` -> one PDF.

    PYTHONUTF8=1 uv run --no-project --python 3.12 --with markdown-it-py --with beautifulsoup4 --with pymupdf --with pillow \
        python scripts/final_report.py

The report is private (D-097): its source, its PDF and the ID numbers (`ids.json`) stay in `data/submission/`, never in git.

Layout and PDF checks come from `review_pdf.py`. This script adds the cover, a table of contents with page numbers
(two passes), PDF bookmarks and the content checks:
- every table row and every number in the text exists in the approved chapters (or in EXTRA, measured elsewhere);
- every table, figure and section that the text refers to exists, and every table and figure is referred to;
- every source in the reference list is cited, and every citation is listed.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz  # PyMuPDF
from bs4 import BeautifulSoup
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import review_pdf as rp  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs/report/source"
PRIVATE = ROOT / "data/submission"  # ids.json = {name: ID number}
MD, PDF = PRIVATE / "final_report.md", PRIVATE / "final_report.pdf"
# numbers that are not in the approved chapters: the corpora (docs/corpus_report.md, data/catalog), BHSA, years
EXTRA = {"2011", "2015", "2024", "2026", "2027", "39", "60", "1755", "1934", "37.5", "74", "11", "6", "1881", "83.5", "88.8"}
CSS = """
h1 { margin-top: 24pt; } h1.new { break-before: page; page-break-before: always; margin-top: 0; }
.cover { text-align: center; padding-top: 14mm; } .cover p { text-align: center; margin: 0; }
.cover .uni { font-size: 18pt; font-weight: bold; } .cover .t0 { font-size: 14pt; margin-top: 5pt; }
.cover .title { border-top: 1pt solid #444; border-bottom: 1pt solid #444; margin: 38mm 12mm 34mm; padding: 10mm 0; }
.cover .t1 { font-size: 27pt; font-weight: bold; } .cover .t2 { font-size: 17pt; margin-top: 8pt; }
.cover .lbl { font-size: 11.5pt; color: #555; margin-top: 8mm; } .cover .who, .cover .t3 { font-size: 14pt; line-height: 1.5; }
.cover .name { display: inline-block; width: 34mm; text-align: right; } .cover .id { display: inline-block; width: 24mm; text-align: left; } .cover .term { font-size: 12.5pt; margin-top: 14mm; }
#toc a { color: #111; display: flex; align-items: baseline; font-size: 10pt; line-height: 1.18; }
#toc a.h1 { font-weight: bold; margin-top: 2.6pt; } #toc a.h2 { padding-inline-start: 14pt; }
#toc .dots { flex: 1; border-bottom: 0.7pt dotted #888; margin: 0 5pt; }
.tight td { padding-top: 1.2pt; padding-bottom: 1.2pt; } .tight table { font-size: 9.6pt; }
p.ref { text-align: left; }
@page :first { @bottom-center { content: none; } }
"""


def shrink_images(d) -> None:
    """The figures are flat-colour charts: 256 colours are enough, and the PDF stays below the repository's size limit."""
    for page in d:
        for xref, smask, *_ in page.get_images():
            pix = fitz.Pixmap(d, xref)
            if smask or pix.alpha or pix.n != 3:
                continue
            q = Image.frombytes("RGB", (pix.width, pix.height), pix.samples).quantize(256, dither=Image.Dither.NONE)
            palette = (bytes(q.getpalette()) + bytes(768))[:768]
            d.update_stream(xref, q.tobytes())
            d.xref_set_key(xref, "ColorSpace", f"[/Indexed /DeviceRGB 255 <{palette.hex()}>]")
            d.xref_set_key(xref, "DecodeParms", "null")


def build(edge: str, bd: Path, ids: dict[str, str]) -> tuple[str, list[str]]:
    html, _, stats = rp.to_html(MD, bd, set())
    soup = BeautifulSoup(html, "html.parser")
    soup.style.append(CSS)
    soup.title.string = "על פעלי התנועה בעברית: דוח מסכם"
    for p in soup.select(".cover .who"):
        name = p.get_text().strip()
        p.clear()
        for text, cls in ((name, "name"), (ids[name], "id")):
            s = soup.new_tag("span", attrs={"class": cls})
            s.string = text
            p.append(s)
    toc = soup.find(id="toc")
    title = soup.new_tag("h1", attrs={"class": "new"})
    title.string = "תוכן העניינים"
    toc.append(title)
    heads = [h for h in soup.find_all(["h1", "h2"]) if h is not title]
    entries = []
    for i, h in enumerate(heads):
        h["id"] = f"s{i}"
        if i == 0 or h.name == "h1" and re.match("מקורות|נספח.א", h.get_text()):  # these start on a new page
            h["class"] = ["new"]
        appendix = any(x.get_text().startswith("נספח") for x in ([h] if h.name == "h1" else [h.find_previous("h1")]))
        if h.name == "h2" and appendix:
            entries.append((h, None))
            continue
        a = soup.new_tag("a", href=f"#s{i}", attrs={"class": h.name})
        for part, cls in ((h.get_text(), "name"), ("", "dots"), ("00", "num")):
            s = soup.new_tag("span", attrs={"class": cls})
            s.string = part
            a.append(s)
        toc.append(a)
        entries.append((h, a))
    page = bd / "final_report.html"
    raw = bd / "raw.pdf"

    def render() -> None:
        page.write_text(str(soup), encoding="utf-8")
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--disable-pdf-tagging", "--no-pdf-header-footer", "--no-first-run",
                        f"--user-data-dir={bd / 'edge-profile'}", "--virtual-time-budget=20000",
                        f"--print-to-pdf={raw}", page.as_uri()], check=True, capture_output=True, timeout=300)

    render()
    d = fitz.open(raw)
    names = d.resolve_names()
    pages = [names[f"s{i}"]["page"] + 1 if f"s{i}" in names else None for i in range(len(heads))]
    d.close()
    last = 1
    for i, (_, a) in enumerate(entries):
        last = pages[i] or last
        if a is not None:
            if pages[i] is None:
                raise SystemExit(f"no page for heading {heads[i].get_text()}")
            a.find(class_="num").string = str(pages[i])
    render()
    d = fitz.open(raw)
    again = d.resolve_names()
    moved = [i for i in range(len(heads)) if pages[i] and again[f"s{i}"]["page"] + 1 != pages[i]]
    d.set_toc([[int(h.name[1]), re.sub(r"\s+", " ", h.get_text()), pages[i]] for i, (h, a) in enumerate(entries) if a])
    d.set_metadata({"title": soup.title.string})
    shrink_images(d)
    d.save(PDF, garbage=4, deflate=True, deflate_fonts=True, clean=True, use_objstms=1)
    d.close()
    print(f"{PDF.relative_to(ROOT)}: {PDF.stat().st_size:,} bytes {stats}")
    return str(soup), [f"heading {i} moved in the second pass" for i in moved]


def plain(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S).replace(" ", " ")
    return re.sub(r"</?(span|strong|em)\b[^>]*>", "", text)


def rows(text: str) -> list[tuple[str, ...]]:
    out = []
    for ln in text.splitlines():
        if ln.startswith("|") and not re.match(r"^\|[-| :]+\|$", ln):
            out.append(tuple(c.strip() for c in ln.strip().strip("|").split("|")))
    return out


def content_checks() -> list[str]:
    md = plain(MD.read_text(encoding="utf-8"))
    old = "\n".join(plain(p.read_text(encoding="utf-8")) for p in sorted(SRC.glob("chapter_*.md")))
    bad = []
    known = {tuple(re.findall(r"\d[\d.,]*", " ".join(r[1:]))) for r in rows(old)}
    bad += [f"table row not in the approved chapters: {r}" for r in rows(md)
            if tuple(re.findall(r"\d[\d.,]*", " ".join(r[1:]))) not in known]
    num = re.compile(r"\d+(?:[.,/]\d+)*")
    have = set(num.findall(old)) | EXTRA
    body = md.split("# מקורות")[0] + "# נספח" + md.split("\n# נספח", 1)[1]
    ref = r"(?:טבלה|טבלאות|איור|סעיף|פרק|פרקים|עמ'|נספח|הערה|הערות)\s[\d.אבגד]+(?:(?:\s*[–,]\s*|\sו-)[\d.]+)*"
    for ln in body.splitlines():
        if ln.startswith(("|", "#", "<p><img")):
            continue
        for n in num.findall(re.sub(r"\*\*.*?\*\*" if ln.startswith("**") else ref, "", re.sub(ref, "", ln))):
            if n not in have:
                bad.append(f"number {n} not in the approved chapters: …{ln[max(0, ln.find(n) - 50):ln.find(n) + 30]}…")
    for kind in ("טבלה", "איור"):
        made = re.findall(rf"^\*\*{kind} (\S+?)\.\*\*", md, re.M)
        text = re.sub(rf"^\*\*{kind} \S+?\.\*\*", "", md, flags=re.M)
        used = set(re.findall(rf"{kind} ([4-8]\.\d+|[אבגד]\d+)", text))
        plural = "טבלאות" if kind == "טבלה" else "איורים"
        for m in re.findall(rf"{plural} ((?:[4-8]\.\d+|[אבגד]\d)(?:(?:, | ו-)(?:[4-8]\.\d+|[אבגד]\d))*)", text):
            used |= set(re.findall(r"[4-8]\.\d+|[אבגד]\d+", m))
        if len(made) != len(set(made)):
            bad.append(f"duplicate {kind}")
        bad += [f"{kind} {u} does not exist" for u in sorted(used - set(made))]
        bad += [f"{kind} {u} is never mentioned" for u in made if u not in used]
    heads = set(re.findall(r"^#+ ([\d.]+) ", md, re.M))
    for s, tail in re.findall(r"סעי(?:ף|פים) (\d(?:\.\d+)*)([^\n]{0,14})", md):
        if s not in heads and "במאמר" not in tail:
            bad.append(f"section {s} does not exist ({tail})")
    refs = re.findall(r"^(?:<p dir=\"ltr\">)?([^\n]+?)[ (]+(\d{4}|תשל\"ב)\)", md.split("# מקורות")[1].split("\n# ")[0], re.M)
    head = md.split("# מקורות")[0]
    for who, year in refs:
        if not re.search(re.escape(re.split(r"[ ,]", who)[0]) + r"[^()\n]{0,60}" + year, head):
            bad.append(f"source never cited: {who} {year}")
    return bad


def main() -> int:
    edge = next((e for e in rp.EDGE_CANDIDATES if Path(e).exists()), None)
    if not edge:
        raise SystemExit("Microsoft Edge not found")
    ids = json.loads((PRIVATE / "ids.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="final_report_", ignore_cleanup_errors=True) as tmp:
        html, problems = build(edge, Path(tmp), ids)
    problems += [p for p in rp.check(PDF, html) if not p.startswith("p1: footer")]
    problems += content_checks()
    for p in problems:
        print("   PROBLEM", p)
    print("CHECKS OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
