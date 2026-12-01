"""The private backup of the §6 restricted data and its public record (D-083 item 6; EFRAT_SECTION_6 §9.3 step 6.3).

Report-only, outside src/. Three steps:

    uv run python scripts/section6_restricted.py archive --out <folder outside the repo>
    uv run python scripts/section6_restricted.py verify --zip <a copy of the archive, e.g. downloaded back>
    uv run python scripts/section6_restricted.py record --zip <the archive>

- `archive` writes a deterministic zip (sorted entries, fixed timestamps) of the restricted folders below, with a
  SHA256SUMS.txt inside it. It never writes into the repo.
- `verify` reopens a copy of the zip and compares every file's sha256 with SHA256SUMS.txt AND with the file in the
  repo's data/ folder.
- `record` writes results/s6/RESTRICTED_DATA.json: ids, counts and hashes only (no labels, texts, links or local
  paths): every frozen SILVER job of Efrat's outbox, the archive, and the E8 output ids with their manifest sha256.

The E8 folders (data/loc/modern/, about 9 GB) are not backed up: they are reproducible byte for byte from the package
at s56-v1 (D-083).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from section6_common import E8, RESULTS, sha256, write_json  # noqa: E402

ARCHIVE_NAME = "efrat-s6-restricted-20261201.zip"
LOCATION = "Efrat's private cloud storage"
# Every folder of Efrat's own data/ that holds SILVER labels, quotes corpus text, or records how they were made.
FOLDERS = ["data/outbox/efrat-s6", "data/s6", "data/loc/silver", "data/loc/gold", "data/loc/draws",
           "data/loc/logs", "data/loc/nouns", "data/loc/ident"]
OUTBOX_JOBS = ROOT / "data" / "outbox" / "efrat-s6" / "silver"
JOBS = ROOT / "data" / "loc" / "silver" / "jobs"
SUMS = "SHA256SUMS.txt"
FIXED_TIME = (2026, 12, 1, 0, 0, 0)


def _files() -> list[Path]:
    out = []
    for d in FOLDERS:
        p = ROOT / d
        if not p.is_dir():
            raise SystemExit(f"missing folder: {d}")
        out += [f for f in p.rglob("*") if f.is_file()]
    return sorted(out, key=lambda f: f.relative_to(ROOT).as_posix())


def cmd_archive(a) -> int:
    out = Path(a.out).resolve()
    try:
        out.relative_to(ROOT)
        raise SystemExit("the archive must be written OUTSIDE the repo")
    except ValueError:
        pass
    out.mkdir(parents=True, exist_ok=True)
    files = _files()
    sums = "".join(f"{sha256(f)}  {f.relative_to(ROOT).as_posix()}\n" for f in files)
    z = out / ARCHIVE_NAME
    with zipfile.ZipFile(z, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        def put(name: str, data: bytes):
            zi = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, data)
        put(SUMS, sums.encode("utf-8"))
        for f in files:
            put(f.relative_to(ROOT).as_posix(), f.read_bytes())
    (out / (ARCHIVE_NAME + ".sha256")).write_text(f"{sha256(z)}  {ARCHIVE_NAME}\n", encoding="utf-8")
    print(f"{z}\n  files: {len(files):,}  bytes: {z.stat().st_size:,}  sha256: {sha256(z)}")
    return 0


def cmd_verify(a) -> int:
    z = Path(a.zip)
    bad, n = [], 0
    with zipfile.ZipFile(z) as zf:
        if zf.testzip() is not None:
            bad.append("zip CRC error")
        listed = {}
        for line in zf.read(SUMS).decode("utf-8").splitlines():
            h, name = line.split("  ", 1)
            listed[name] = h
        names = set(zf.namelist()) - {SUMS}
        if names != set(listed):
            bad.append(f"entries differ from {SUMS}: {sorted(names ^ set(listed))[:5]}")
        for name in sorted(names):
            h = hashlib.sha256(zf.read(name)).hexdigest()
            n += 1
            if h != listed.get(name):
                bad.append(f"{name}: sha256 differs from {SUMS}")
            src = ROOT / name
            if not src.is_file() or sha256(src) != h:
                bad.append(f"{name}: differs from the repo's data/ file")
    for b in bad[:20]:
        print("  PROBLEM", b)
    print(f"{z.name}: {n:,} files, sha256 {sha256(z)}")
    print("BACKUP VERIFIED" if not bad else f"BACKUP FAILED: {len(bad)} problem(s)")
    return 1 if bad else 0


def _job(jdir: Path) -> dict:
    jid = jdir.name
    fz = json.loads((jdir / "FROZEN.json").read_text(encoding="utf-8"))
    src = JOBS / jid
    if sha256(src / "FROZEN.json") != sha256(jdir / "FROZEN.json"):
        raise SystemExit(f"{jid}: outbox FROZEN.json differs from the job folder")
    items = json.loads((src / "items.json").read_text(encoding="utf-8"))
    if len(fz["files"]) != 1:
        raise SystemExit(f"{jid}: expected one final file")
    (final, final_sha), = fz["files"].items()
    if sha256(jdir / final) != final_sha:
        raise SystemExit(f"{jid}: final file sha256 differs from FROZEN.json")
    return {"job_id": jid, "task": items["task"], "purpose": items.get("purpose"), "corpus": items["corpus"],
            "split": items.get("split"), "items": len(items["items"]), "items_sha256": items["items_sha256"],
            "frozen_json_sha256": sha256(jdir / "FROZEN.json"), "final_file": Path(final).name,
            "final_sha256": final_sha, "accepted_stop": fz.get("accepted_stop"),
            "frozen_git_tag": fz["git"]["git_tag"], "frozen_git_commit": fz["git"]["git_commit"][:12]}


def cmd_record(a) -> int:
    z = Path(a.zip)
    if z.name != ARCHIVE_NAME:
        raise SystemExit(f"expected {ARCHIVE_NAME}")
    with zipfile.ZipFile(z) as zf:
        n_files = len(zf.namelist()) - 1
    jobs = [_job(d) for d in sorted(OUTBOX_JOBS.iterdir()) if (d / "FROZEN.json").exists()]
    e8 = {"extract": E8.name,
          "outputs": {name: {"id": f"{E8.name}/{sub}" if sub else E8.name, "manifest_sha256": sha256(E8 / sub / "manifest.json")}
                      for name, sub in (("extract", ""), ("roles-R0", "roles-R0"), ("classes-R0", "classes-R0"))},
          "backed_up": False,
          "note": "reproducible byte for byte from the package at s56-v1 (D-083); copies of the manifests in results/s6/tables/manifests/"}
    doc = {"what": "Restricted §6 data: kept privately by Efrat, available to Ori on request (D-083 item 6). "
                   "Ids, counts and hashes only: no labels, texts, links or local paths.",
           "label_source_note": "SILVER = AI labels (label_source = ai, D-061): agreement with SILVER, never accuracy",
           "archive": {"name": ARCHIVE_NAME, "bytes": z.stat().st_size, "sha256": sha256(z), "files": n_files,
                       "folders": FOLDERS, "inner_checksums": SUMS, "location": LOCATION},
           "silver_jobs": jobs, "e8": e8,
           "script": "scripts/section6_restricted.py",
           "script_sha256": sha256(Path(__file__))}
    out = write_json(doc, RESULTS / "RESTRICTED_DATA.json")
    print(f"{out.relative_to(ROOT)}: {len(jobs)} jobs; archive {doc['archive']['sha256'][:12]}…")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("archive"); s.add_argument("--out", required=True); s.set_defaults(f=cmd_archive)
    s = sub.add_parser("verify"); s.add_argument("--zip", required=True); s.set_defaults(f=cmd_verify)
    s = sub.add_parser("record"); s.add_argument("--zip", required=True); s.set_defaults(f=cmd_record)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
