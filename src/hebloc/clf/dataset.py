"""The verbs of Section 7, their category in the paper, and their occurrences (read-only use of Section 5 outputs)."""

from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd
import yaml

from hebloc.paths import CORPORA, ROOT

CONFIG = ROOT / "config" / "section7.yaml"
OUT = ROOT / "data" / "clf"
RESULTS = ROOT / "results" / "s7"


def config() -> dict:
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def lexicon() -> pd.DataFrame:
    """Core entries of the paper's verb list: verb, root, binyan and the label (A, A/B or B)."""
    entries = yaml.safe_load((ROOT / config()["dataset"]["lexicon"]).read_text(encoding="utf-8"))["entries"]
    return pd.DataFrame([{"verb": e["id"], "root": e["root"], "binyan": e["template"], "label": e["class"]}
                         for e in entries if e["status"] == "core"])


def instances_glob(corpus: str) -> str:
    folder = Path("data/loc") / corpus / config()["dataset"]["extractions"][corpus]
    return (ROOT / folder / "instances" / "**" / "*.parquet").as_posix()


def eligible(corpus: str) -> pd.DataFrame:
    """Verbs with enough occurrences identified as exactly that verb, sorted by id."""
    n = duckdb.execute("SELECT verb_key AS verb, count(*) AS occurrences FROM read_parquet(?) GROUP BY 1",
                       [instances_glob(corpus)]).df()
    df = lexicon().merge(n, on="verb")
    df = df[df.occurrences >= config()["dataset"]["min_occurrences"]]
    return df.sort_values("verb", ignore_index=True)


def verb_table() -> pd.DataFrame:
    """All corpora in one table; ``common`` marks the verbs eligible in all five."""
    df = pd.concat([eligible(c).assign(corpus=c) for c in CORPORA], ignore_index=True)
    df["common"] = df.groupby("verb")["corpus"].transform("size") == len(CORPORA)
    return df[["corpus", "verb", "root", "binyan", "label", "occurrences", "common"]]
