"""Review-copy PDFs of report chapters written in Markdown (presentation only; the Markdown stays authoritative).

Report-only tool outside `src/` (D-081, D-083). It made `docs/pdf/SECTION_5*.pdf` and is the tool for the §6 review
PDFs, so that both chapters look the same.

    uv run --no-project --python 3.12 --with markdown-it-py --with beautifulsoup4 --with pymupdf \
        python scripts/review_pdf.py docs/SECTION_6.md docs/SECTION_6_SUPPLEMENT.md --out docs/pdf

(If Smart App Control blocks uv's own Python, pass the python.org 3.12 executable to `--python`.)

Pipeline: Markdown -> HTML (markdown-it-py, CommonMark + tables, raw HTML kept) -> presentation post-processing
(BeautifulSoup) -> Microsoft Edge headless `--print-to-pdf` (A4) -> PyMuPDF lossless re-save.
- Fonts: David (Hebrew), Times New Roman (Latin), Courier New (code); all embedded. Page number at the foot.
- Figures: an image whose sibling `.svg` exists is replaced by the vector SVG of the same figure.
- Bidi: Latin / formula runs, numeric ranges ("0.855–0.988") and code spans are left-to-right isolates.
- Links: a link to another Markdown file built in the same call becomes a relative link to its PDF (GoToR); any
  other relative link is unwrapped (its text stays), so no local path enters the PDF.
- Checks (exit 1 on failure): every font embedded; no local path (`file:`, `C:/`, `Users`, `AppData`) in any PDF
  object or stream; the footer of page n is "n"; no text beyond the side margins. Words of the source missing from
  the PDF text layer are listed for review (a bold boundary inside a word and pointed Hebrew can be false alarms).
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import fitz  # PyMuPDF
from bs4 import BeautifulSoup, Comment, NavigableString
from markdown_it import MarkdownIt

EDGE_CANDIDATES = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                   r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
FONTS = "file:///C:/Windows/Fonts/"
MM = 72 / 25.4
MARGIN_MM = {"top": 20, "right": 19, "bottom": 21, "left": 19}

CSS = r"""
@font-face { font-family: Body; src: url("%(F)sdavid.ttf"); unicode-range: U+0590-05FF, U+FB1D-FB4F; font-weight: normal; font-style: normal; }
@font-face { font-family: Body; src: url("%(F)sdavidbd.ttf"); unicode-range: U+0590-05FF, U+FB1D-FB4F; font-weight: bold; font-style: normal; }
@font-face { font-family: Body; src: url("%(F)sdavid.ttf"); unicode-range: U+0590-05FF, U+FB1D-FB4F; font-weight: normal; font-style: italic; }
@font-face { font-family: Body; src: url("%(F)stimes.ttf"); unicode-range: U+0000-058F, U+0600-FB1C, U+FB50-FFFF; font-weight: normal; font-style: normal; }
@font-face { font-family: Body; src: url("%(F)stimesbd.ttf"); unicode-range: U+0000-058F, U+0600-FB1C, U+FB50-FFFF; font-weight: bold; font-style: normal; }
@font-face { font-family: Body; src: url("%(F)stimesi.ttf"); unicode-range: U+0000-058F, U+0600-FB1C, U+FB50-FFFF; font-weight: normal; font-style: italic; }
@font-face { font-family: Body; src: url("%(F)stimesbi.ttf"); unicode-range: U+0000-058F, U+0600-FB1C, U+FB50-FFFF; font-weight: bold; font-style: italic; }
@page {
  size: A4;
  margin: 20mm 19mm 21mm 19mm;
  @bottom-center { content: counter(page); font-family: "Times New Roman"; font-size: 9pt; color: #444; }
}
html { font-family: Body, "Times New Roman", serif; font-size: 11.5pt; line-height: 1.55; color: #111; }
body { margin: 0; }
div[dir=rtl] { direction: rtl; }
p, li { text-align: justify; text-justify: inter-word; orphans: 3; widows: 3; hyphens: none; } p.noj, li.noj { text-align: right; }
h1 { font-size: 17pt; margin: 0 0 9pt; padding-bottom: 5pt; border-bottom: 0.8pt solid #333; line-height: 1.3; }
h2 { font-size: 13.5pt; margin: 15pt 0 5pt; line-height: 1.3; }
h3 { font-size: 12pt; margin: 11pt 0 4pt; line-height: 1.3; }
h1, h2, h3 { break-after: avoid; page-break-after: avoid; font-weight: bold; }
p { margin: 0 0 6.5pt; }
ul, ol { margin: 0 0 6.5pt; padding-inline-start: 18pt; }
li { margin-bottom: 2.5pt; }
strong { font-weight: bold; }
code { font-family: "Courier New", monospace; font-size: 0.86em; direction: ltr; unicode-bidi: isolate;
       background: #f2f2f2; padding: 0 2pt; border-radius: 1.5pt; } code.nw { white-space: nowrap; }
.ltr { direction: ltr; unicode-bidi: isolate; } .nw { white-space: nowrap; }
blockquote { direction: ltr; text-align: left; margin: 6pt 24pt 8pt; padding: 3pt 9pt; border-left: 1.5pt solid #888;
             font-size: 11pt; }
blockquote em { font-style: italic; }
p[dir=ltr] { text-align: left; }
hr { border: none; border-top: 0.6pt solid #999; margin: 12pt 0 9pt; }
a { color: #1a3d7a; text-decoration: none; }
/* tables */
.tcap { margin: 10pt 0 3pt; font-size: 10.5pt; break-after: avoid; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%%; margin: 0 0 10pt; font-size: 10pt; line-height: 1.35;
        border-top: 1.1pt solid #222; border-bottom: 1.1pt solid #222; }
thead { display: table-header-group; }
th { font-weight: bold; border-bottom: 0.7pt solid #222; padding: 3pt 5pt; text-align: center; vertical-align: bottom; }
td { padding: 2.4pt 5pt; border-bottom: 0.3pt solid #d0d0d0; text-align: center; vertical-align: top; }
td:first-child, th:first-child { text-align: right; }
tr { break-inside: avoid; page-break-inside: avoid; }
table.small { break-inside: avoid; page-break-inside: avoid; }
table.trace { font-size: 7.2pt; line-height: 1.25; table-layout: fixed; }
table.trace td, table.trace th { padding: 1.5pt 3pt; }
table.trace code { font-size: 0.92em; background: none; padding: 0; white-space: normal; } table.trace .nw { white-space: normal; }
table.trace th:nth-child(1) { width: 3.7%%; } table.trace th:nth-child(2) { width: 9.6%%; } table.trace th:nth-child(3) { width: 6.3%%; } table.trace th:nth-child(4) { width: 14.2%%; } table.trace th:nth-child(5) { width: 23.6%%; } table.trace th:nth-child(6) { width: 16%%; } table.trace th:nth-child(7) { width: 17.2%%; } table.trace th:nth-child(8) { width: 9.4%%; } table.trace td { overflow-wrap: anywhere; border-bottom: none; }
/* figures */
.fig { break-inside: avoid; page-break-inside: avoid; margin: 8pt 0 10pt; }
.fig p.img { text-align: center; margin: 0 0 4pt; }
.fig img { width: 100%%; max-height: 112mm; object-fit: contain; }
.fig p.fcap { font-size: 10.2pt; margin: 0; }
.keep { break-inside: avoid; page-break-inside: avoid; }
""" % {"F": FONTS}

# the traceability table of a supplement (columns: #, value, appears in, evidence id, ...): small type, fixed widths
TRACE_HEADER = ["#", "הערך", "מופיע ב-", "מזהה הראיה"]
# a Latin / formula run inside Hebrew text: starts with a Latin letter, ends with a Latin letter, digit, ')' or '%'
RUN = re.compile(r"[A-Za-z][A-Za-z0-9 .,&:;=<>≥≤'’+\-–/()\[\]|~*_%]*[A-Za-z0-9)\]%]|[A-Za-z]")
# a numeric range with an en dash (a hyphen between digits is already a number separator in the bidi algorithm)
RANGE = re.compile(r"\d(?:[\d.,]*\d)?%?\s?–\s?\d(?:[\d.,]*\d)?%?")


def _balanced(s: str) -> str:
    while s.endswith(")") and s.count("(") < s.count(")"):
        s = s[:-1].rstrip()
    while s.endswith("]") and s.count("[") < s.count("]"):
        s = s[:-1].rstrip()
    return s


def _in_ltr(node) -> bool:
    for p in node.parents:
        if p.name in ("code", "blockquote", "style", "script", "title") or p.get("dir") == "ltr" \
                or "ltr" in (p.get("class") or []):
            return True
    return False


def _ltr_span(soup, text: str, nowrap: bool):
    span = soup.new_tag("span", attrs={"class": "ltr nw" if nowrap else "ltr", "dir": "ltr"})
    span.string = text
    return span


def _replace(t, pieces) -> None:
    for piece in pieces:
        t.insert_before(NavigableString(piece) if isinstance(piece, str) else piece)
    t.extract()


def isolate_latin(soup) -> int:
    n = 0
    for t in list(soup.find_all(string=True)):
        if isinstance(t, Comment) or not isinstance(t, NavigableString) or _in_ltr(t) or not re.search("[A-Za-z]", t):
            continue
        s = str(t)
        if not re.search("[\u05d0-\u05ea]", s) and s.strip():  # no Hebrew at all: one LTR run, punctuation included
            core = s.strip()
            _replace(t, [s[: len(s) - len(s.lstrip())], _ltr_span(soup, core, len(core) <= 24), s[len(s.rstrip()):]])
            n += 1
            continue
        out, pos = [], 0
        for m in RUN.finditer(s):
            run = _balanced(m.group(0))
            if not run:
                continue
            out += [s[pos:m.start()], _ltr_span(soup, run, len(run) <= 24)]
            pos = m.start() + len(run)
            n += 1
        _replace(t, out + [s[pos:]])
    return n


def isolate_ranges(soup) -> int:
    n = 0
    for t in list(soup.find_all(string=True)):
        if isinstance(t, Comment) or not isinstance(t, NavigableString) or _in_ltr(t) or not RANGE.search(t):
            continue
        s, out, pos = str(t), [], 0
        for m in RANGE.finditer(s):
            out += [s[pos:m.start()], _ltr_span(soup, m.group(0), True)]
            pos = m.end()
            n += 1
        _replace(t, out + [s[pos:]])
    return n


def to_html(md_path: Path, bd: Path, stems: set[str]) -> tuple[str, str, dict]:
    soup = BeautifulSoup(MarkdownIt("commonmark", {"html": True}).enable("table").render(
        md_path.read_text(encoding="utf-8")), "html.parser")
    h1 = soup.find("h1")
    title = h1.get_text(" ", strip=True) if h1 else md_path.stem
    stats = {"svg": 0, "images": 0, "tables": 0, "links_pdf": 0, "links_unwrapped": 0}
    for c in soup.find_all("code"):  # GitHub shows "\|" inside a table cell as "|"
        c["dir"] = "ltr"
        if len(c.get_text()) <= 20:
            c["class"] = ["nw"]
        if "\\|" in c.get_text():
            c.string = c.get_text().replace("\\|", "|")
    for k, img in enumerate(soup.find_all("img")):  # figures: <p><img></p> + its caption paragraph -> .fig
        src = (md_path.parent / img["src"]).resolve()
        svg = src.with_suffix(".svg")
        use = svg if svg.exists() else src
        if not use.exists():
            raise SystemExit(f"{md_path}: image not found: {img['src']}")
        name = f"fig{k:02d}{use.suffix}"
        shutil.copyfile(use, bd / name)
        img["src"] = name
        stats["svg" if use.suffix == ".svg" else "images"] += 1
        p = img.find_parent("p")
        if p is None:
            continue
        p["class"] = ["img"]
        cap = p.find_next_sibling()
        box = soup.new_tag("div", attrs={"class": "fig"})
        p.insert_before(box)
        box.append(p.extract())
        if cap is not None and cap.name == "p" and cap.find("strong") and cap.get_text().startswith("איור"):
            cap["class"] = ["fcap"]
            box.append(cap.extract())
    for tbl in soup.find_all("table"):  # table captions ("טבלה …" right before a table) stay with their table
        stats["tables"] += 1
        prev = tbl.find_previous_sibling()
        if prev is not None and prev.name == "p" and prev.get_text().startswith("טבלה"):
            prev["class"] = ["tcap"]
        if [th.get_text(strip=True) for th in tbl.find_all("th")][:4] == TRACE_HEADER:
            tbl["class"] = ["trace"]
        elif len(tbl.find_all("tr")) <= 14:
            tbl["class"] = ["small"]
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if re.match(r"^(https?:|mailto:|#)", href):
            continue
        if href.split("#")[0].endswith(".md") and Path(href.split("#")[0]).stem in stems:
            a["href"] = Path(href.split("#")[0]).stem + ".pdf"
            stats["links_pdf"] += 1
        else:  # a relative link to a repo file: keep the text, drop the link (it would become a local path)
            a.unwrap()
            stats["links_unwrapped"] += 1
    for c in soup.find_all("code"):  # blocks holding a long code span are right-aligned (justify would stretch it)
        if len(c.get_text()) > 12 and not c.find_parent("table"):
            blk = c.find_parent(["p", "li"])
            if blk is not None:
                blk["class"] = (blk.get("class") or []) + ["noj"]
    stats["ltr_runs"] = isolate_latin(soup)
    stats["ranges"] = isolate_ranges(soup)
    for tbl in soup.find_all("table", class_="trace"):  # break only after identifier separators, never in a word
        for td in tbl.find_all("td"):
            col = len(td.find_previous_siblings("td"))
            if col == 1:  # value column: a combined key may break after "|", a number never
                for t in list(td.find_all(string=True)):
                    if not isinstance(t, Comment) and re.search("[|\u00a6]", t):
                        t.replace_with(NavigableString(re.sub("(?<=[|\u00a6])", "\u200b", str(t))))
                continue
            if col < 3:
                continue
            td["dir"] = "ltr"  # identifier columns: one left-to-right cell (ids may contain Hebrew keys)
            for t in list(td.find_all(string=True)):
                if isinstance(t, Comment) or not re.search(r"[/._=,:+(]", t):
                    continue
                t.replace_with(NavigableString(re.sub(r"(?<=[/_=,:+])|(?<=\.)(?!\d)|(?=\()", "\u200b", str(t))))
    html = ("<!doctype html><html lang='he' dir='rtl'><head><meta charset='utf-8'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{soup}</body></html>")
    return html, title, stats


def print_pdf(edge: str, html_path: Path, pdf_path: Path, bd: Path, stems: set[str]) -> int:
    if pdf_path.exists():
        pdf_path.unlink()
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run",
                    f"--user-data-dir={bd / 'edge-profile'}", "--virtual-time-budget=15000",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()], check=True, capture_output=True, timeout=300)
    d = fitz.open(pdf_path)
    n = 0
    for page in d:  # Chrome writes links as absolute file:/// URIs: make them relative links to the sibling PDF
        for ln in page.get_links():
            target = ln.get("uri") or ln.get("file") or ""
            if re.match(r"^(https?:|mailto:)", target) or ln.get("kind") == fitz.LINK_GOTO:
                continue
            stem = Path(target.replace("file:///", "")).stem
            if stem not in stems:
                raise SystemExit(f"{pdf_path.name}: unexpected link {target}")
            page.delete_link(ln)
            page.insert_link({"kind": fitz.LINK_GOTOR, "from": ln["from"], "file": stem + ".pdf", "page": 0})
            n += 1
    tmp = pdf_path.with_suffix(".tmp.pdf")
    d.save(tmp, garbage=4, deflate=True, deflate_fonts=True, clean=True)
    d.close()
    tmp.replace(pdf_path)
    return n


def check(pdf_path: Path, html: str) -> list[str]:
    problems = []
    soup = BeautifulSoup(html, "html.parser")
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    for s in soup.find_all(["style", "title"]):
        s.extract()
    tok = re.compile(r"[א-ת]+|[A-Za-z]+|\d+")
    src = Counter(tok.findall(re.sub(r"[֑-ׇ]", "", soup.get_text(" "))))
    d = fitz.open(pdf_path)
    W, H = d[0].rect.width, d[0].rect.height
    text = ""
    for i, page in enumerate(d, 1):
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for sp in ln["spans"]:
                    x0, _, x1, _ = sp["bbox"]
                    if sp["text"].strip() and (x0 < (MARGIN_MM["left"] - 1) * MM or x1 > W - (MARGIN_MM["right"] - 1) * MM):
                        problems.append(f"p{i}: text beyond the side margin: {sp['text'][:30]!r}")
        foot = [w[4] for w in page.get_text("words") if w[1] > H - MARGIN_MM["bottom"] * MM]
        if foot != [str(i)]:
            problems.append(f"p{i}: footer {foot}, expected ['{i}']")
        text += page.get_text() + "\n"
    if any(f[1] == "n/a" or not f[0] for p in d for f in p.get_fonts()):
        problems.append("a font is not embedded")
    raw = bytearray()
    for x in range(1, d.xref_length()):
        try:
            raw += d.xref_object(x).encode("utf-8", "replace")
            if d.xref_is_stream(x):
                raw += d.xref_stream(x) or b""
        except Exception:  # noqa: BLE001 — a free xref slot
            pass
    for pat in (rb"file:", rb"C:/", rb"C:\\", rb"AppData", rb"Users[/\\]"):
        if re.search(pat, raw):
            problems.append(f"local path pattern {pat!r} inside the PDF")
    got = Counter(tok.findall(re.sub(r"[֑-ׇ]", "", text)))
    missing = {t: n - got.get(t, 0) for t, n in src.items() if got.get(t, 0) < n}
    print(f"   {len(d)} pages A4={round(W) == 595 and round(H) == 842}; words missing from the text layer "
          f"(review, usually bold boundaries or pointed Hebrew): {sum(missing.values())} {dict(list(missing.items())[:12])}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("markdown", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=Path("docs/pdf"))
    ap.add_argument("--edge", default=next((e for e in EDGE_CANDIDATES if Path(e).exists()), None))
    a = ap.parse_args()
    if not a.edge:
        raise SystemExit("Microsoft Edge not found; pass --edge <msedge.exe>")
    a.out.mkdir(parents=True, exist_ok=True)
    stems = {m.stem for m in a.markdown}
    bad = 0
    with tempfile.TemporaryDirectory(prefix="review_pdf_") as tmp:
        bd = Path(tmp)
        for md in a.markdown:
            html, title, stats = to_html(md.resolve(), bd, stems)
            hp = bd / f"{md.stem}.html"
            hp.write_text(html, encoding="utf-8")
            pdf = a.out / f"{md.stem}.pdf"
            stats["links_rewritten"] = print_pdf(a.edge, hp, pdf, bd, stems)
            print(f"{pdf}  ({title})  {stats}  {pdf.stat().st_size:,} bytes")
            problems = check(pdf, html)
            for p in problems:
                print(f"   PROBLEM {p}")
            bad += len(problems)
    print("CHECKS OK" if not bad else f"CHECKS FAILED: {bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
