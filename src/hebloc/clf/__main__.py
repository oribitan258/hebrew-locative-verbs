"""Section 7 commands: ``python -m hebloc.clf build [corpus ...]``."""

from __future__ import annotations

import argparse

from hebloc.clf import dataset, features, train
from hebloc.paths import CORPORA


def main() -> None:
    ap = argparse.ArgumentParser(prog="hebloc.clf")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="verb table and feature vectors")
    b.add_argument("corpora", nargs="*")
    sub.add_parser("train", help="train and evaluate all classifiers")
    sub.add_parser("binyan-check", help="supplementary analysis of the own_morph vector")
    c = sub.add_parser("classify", help="the category of one verb, e.g. classify מלא.I")
    c.add_argument("verb")
    c.add_argument("--corpus", choices=CORPORA, default="modern")
    c.add_argument("--vector", choices=list(features.vector_types()), default="own_morph")
    args = ap.parse_args()
    if args.cmd == "build":
        dataset.RESULTS.mkdir(parents=True, exist_ok=True)
        dataset.verb_table().to_csv(dataset.RESULTS / "verbs.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
        for c in args.corpora or CORPORA:
            features.build(c)
    elif args.cmd == "train":
        train.run()
    elif args.cmd == "binyan-check":
        train.binyan_check()
    else:
        print(train.classify(args.verb, args.corpus, args.vector))


if __name__ == "__main__":
    main()
