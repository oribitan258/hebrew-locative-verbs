"""Shared helpers for the §6 report-only scripts (scripts/section6_*.py; E10, D-083).

Report-only, outside src/. Reads only the frozen E8 outputs (the all-verbs extract at s56-v1, roles-R0, classes-R0)
and the frozen E9 SILVER jobs. It never writes into data/loc/ or results/loc/.
- Publication-safe outputs go to results/s6/<part>/ (ids, lemmas, counts, rates; no corpus text, no row-level SILVER).
- Private rows (row-level SILVER labels, anything quoting text) go to data/s6/<part>/ (never in git).

Every output folder gets a manifest.json: the sha256 of every input and output and of the producing script, plus the
git state (hebloc.loc.manifest.git_state). It holds no timestamps, so a re-run is byte-identical.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

from hebloc.loc.manifest import git_state

ROOT = Path(__file__).resolve().parents[1]
E8 = ROOT / "data" / "loc" / "modern" / "modern-all-verbs-66a5e7f8a7"
ROLES = E8 / "roles-R0"
CLASSES = E8 / "classes-R0"
DRAW_REVIEW = ROOT / "data" / "loc" / "draws" / "review" / "modern" / "modern-review-9db391c893"
DRAW_TEMPLATE = ROOT / "data" / "loc" / "draws" / "template" / "modern" / "modern-template-f1a58cb0a3"
JOB_REVIEW = ROOT / "data" / "loc" / "silver" / "jobs" / "review-modern-91ce1bb5ed"
JOB_TEMPLATE = ROOT / "data" / "loc" / "silver" / "jobs" / "template-modern-bf11721467"
RESULTS = ROOT / "results" / "s6"
PRIVATE = ROOT / "data" / "s6"
MAX_BYTES = 2_000_000          # the limit of tests/test_repo_hygiene.py and publication_hygiene.py

#: The primary §6 view (S56-v1; the §5 conventions, D-078 / D-080).
PRIMARY = {"level": "unit", "view": "full", "scope": "all", "k": 1}
GENRES = ("news", "kneset", "blogs", "medical", "literary", "tapuz")
CLASS_ORDER = ("A", "A/B", "B", "AMBIGUOUS", "NON_LOCATIVE", "INSUFFICIENT_EVIDENCE")
OUTCOME_ORDER = ("A", "B", "AMBIGUOUS", "NON_LOCATIVE", "UNDETERMINED")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def key_kind(key: str) -> str:
    """lexicon (a paper / lexicon entry id), unit (unit:<root+template>), lemma (lemma:<lemma>),
    unlemmatized (form:<written form>, Dicta lemma [BLANK])."""
    if key.startswith("unit:"):
        return "unit"
    if key.startswith("lemma:"):
        return "lemma"
    if key.startswith("form:"):
        return "unlemmatized"
    return "lexicon"


def rnd(x, nd: int = 4):
    return None if x is None else round(float(x), nd)


def write_csv(rows: list[dict], cols: list[str], path: Path, *, public: bool = True) -> Path:
    """UTF-8 with BOM, LF line ends, fixed column order. Public files must stay <= 2 MB."""
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n", extrasaction="raise")
    w.writeheader()
    for r in rows:
        w.writerow({c: ("" if r.get(c) is None else r.get(c)) for c in cols})
    data = ("﻿" + buf.getvalue()).encode("utf-8")
    if public and len(data) > MAX_BYTES:
        raise SystemExit(f"REFUSED: {path} would be {len(data):,} bytes > {MAX_BYTES:,} (publication limit)")
    path.write_bytes(data)
    return path


def write_json(obj, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    return path


def check_public(folder: Path) -> list[str]:
    """Size limit and no local user paths in any public output."""
    import re
    bad = []
    up = re.compile(rb"[A-Za-z]:[\\/]+Users[\\/]+", re.I)
    for f in sorted(p for p in folder.rglob("*") if p.is_file()):
        b = f.read_bytes()
        if len(b) > MAX_BYTES:
            bad.append(f"{f.relative_to(ROOT)}: {len(b):,} bytes > {MAX_BYTES:,}")
        if up.search(b):
            bad.append(f"{f.relative_to(ROOT)}: contains a local user path")
    return bad


def write_manifest(folder: Path, *, what: str, script: Path, inputs: list[Path], extra: dict | None = None,
                   private: Path | None = None) -> dict:
    """manifest.json for a results/s6/<part> folder (and the hashes of its private companion files)."""
    def rel(p: Path) -> str:
        return p.resolve().relative_to(ROOT).as_posix()

    outs = sorted(p for p in folder.rglob("*") if p.is_file() and p.name != "manifest.json")
    priv = sorted(p for p in private.rglob("*") if p.is_file()) if private and private.exists() else []
    git = git_state()
    m = {"what": what, "script": rel(script), "script_sha256": sha256(script),
         "git_commit": git["git_commit"], "git_tag": git["git_tag"], "dirty": git["dirty"],
         "inputs": {rel(p): sha256(p) for p in sorted(inputs)},
         "outputs": {rel(p): sha256(p) for p in outs},
         "private_outputs": {rel(p): sha256(p) for p in priv},
         "label_source_note": "SILVER = AI labels (label_source = ai, D-061): agreement with SILVER, never accuracy",
         **(extra or {})}
    write_json(m, folder / "manifest.json")
    return m
