# results/s6 — §6 on Modern Hebrew: tables and figures

Report-only outputs of `scripts/section6_*.py`. They are computed from the frozen §6 runs at tag `s56-v1`:
- the all-verbs extraction `modern-all-verbs-66a5e7f8a7`, with `roles-R0` and `classes-R0`;
- two SILVER jobs: the candidate review `review-modern-91ce1bb5ed` and the template check
  `template-modern-bf11721467`.

SILVER labels are AI labels (`label_source = ai`). Comparisons with them are **agreement with SILVER**, never accuracy.

These files hold ids, lemmas, counts and rates only: no corpus text and no row-level SILVER labels. Those stay in
private files, recorded by hash in each `manifest.json` (`private_outputs`).

## Run order

Each script rewrites only its own folder, and every run is byte-identical (see the hashes in `manifest.json`).
`section6_characterize.py` clears `characterize/`, including `characterize/screen/`, so the screen runs after it.

```
uv run python scripts/section6_tables.py        # tables/
uv run python scripts/section6_eval.py          # eval/
uv run python scripts/section6_both.py          # both/
uv run python scripts/section6_characterize.py  # characterize/ (reads both/confirmation.csv)
uv run python scripts/section6_screen.py        # characterize/screen/ (after characterize; own manifest.json)
uv run python scripts/section6_figures.py       # figures/      (reads tables/, eval/, both/)
uv run python scripts/section6_evidence.py      # evidence/     (reads all of the above)
uv run python scripts/section6_qc.py            # checks docs/SECTION_6.md + SECTION_6_SUPPLEMENT.md against evidence/
```

## Status labels (the §5 conventions)

| Label | Meaning |
|---|---|
| primary | the S56-v1 definitions: verb unit, full view, scope `all`, k = 1 |
| sensitivity | the same definitions in a pre-specified variant: k = 2 / 3, the curated view, `no_function_use`, verbs with ≥ 20 tokens, the lemma level, exact paper keys |
| descriptive | counts with no test (genres, the unlemmatized bucket, candidate pools, agreement tables) |
| exploratory | defined in the §6 analysis plan: the decision rule of the candidate review (SILVER found both frames in the sampled instances, m = 1 / m = 2), the artefact screen and the description of those verbs |

## Folders

| Folder | Content |
|---|---|
| `tables/` | §6(1): verbs and tokens per class (`classes.csv`); outcomes and class tokens per genre; the unlemmatized bucket; one row per verb unit with its class (`verb_classes_unit_part1–3.csv`, split only for the 2 MB file limit); copies of the E8 and E9 manifests (`manifests/`) |
| `eval/` | agreement with the paper's BH classes (confusion table, precision / recall / F1); the §8 Modern Hebrew predictions (the §5 code, unchanged); a cross-check with the §5 lexicon-mode table (0 differences) |
| `both/` | §6(2): all candidate units by pool; the confirmation verdict per reviewed unit (counts only); the resolver outcome × the SILVER decision |
| `characterize/` | for the reviewed and confirmed verbs: template proxy, preposition families, putting / removal, genre; the template proxy × the template SILVER |
| `characterize/screen/` | the artefact screen of the units where SILVER found both frames (m = 1), on their SILVER-supporting instances only: form patterns, voice / template proxy, object heads, prepositions (counts and single words); the status per unit (rule or judgment) |
| `figures/` | f1–f4 as PNG + SVG; the plotted values are in `figure_data/` |
| `evidence/` | `evidence_map.csv`: every number the chapter may cite, with its source table, selector and field; `evidence_sources/` holds a byte copy of the §5 Modern test-silver score (`COPIES.json` records its sha256) |
