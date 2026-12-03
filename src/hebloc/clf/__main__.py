"""Section 7 commands: ``python -m hebloc.clf build [corpus ...]``."""

from __future__ import annotations

import argparse

from hebloc.clf import dataset, features
from hebloc.paths import CORPORA


def main() -> None:
    ap = argparse.ArgumentParser(prog="hebloc.clf")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="verb table and feature vectors")
    b.add_argument("corpora", nargs="*")
    args = ap.parse_args()
    if args.cmd == "build":
        dataset.RESULTS.mkdir(parents=True, exist_ok=True)
        dataset.verb_table().to_csv(dataset.RESULTS / "verbs.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
        for c in args.corpora or CORPORA:
            features.build(c)


if __name__ == "__main__":
    main()
