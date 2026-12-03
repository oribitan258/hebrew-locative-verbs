# Decision Log

Each entry records **what** was decided, **why**, and **status**:
- `accepted`: in force.
- `hypothesis`: a default that must be validated in a pilot.
- `superseded`: replaced by a later entry.

Newest entries go at the bottom.

---

### D-001 · Active scope limited to the data foundation (2026-11-06) · accepted
Implement only inventory → units → Dicta parsing → data layer → §4 statistics, then stop for review.
Locative extraction, classifiers and LLM work stay in `docs/roadmap.md`.
*Why:* the user's instruction. Later research stages will be agreed with the project partners.

### D-002 · `corpora/` is immutable (2026-11-06) · accepted
No file under `corpora/` is ever edited, renamed, moved, deleted or written. Cleaning, normalization,
segmentation, tagging and filtering exist only in derived files under `data/`.
*Enforcement:* `tests/test_corpora_immutable.py` against a recorded baseline, which is itself
pinned by a git-tracked anchor (D-011).

### D-003 · Out-of-period texts are tagged, not dropped (2026-11-06) · accepted
- Later commentaries in `Hazal/`, the 13th-c. Yalkut Shimoni, post-medieval Musar and similar texts are kept, cataloged and parsed.
- They get stratum tags and are **excluded from the default comparison filter**.
- Statistics always report *full coverage* and *default filter* side by side.

*Why:* corpus composition affects period comparisons (~38% of Hazal's words are commentary), but
silently removing data would hurt reproducibility and transparency.

### D-004 · Modern coverage decided after benchmark (2026-11-06) · accepted
Modern is ~133M words (haaretz ~99M). The choice between full, partial and sampled coverage is made
explicitly by the user after the M3 throughput and storage benchmark, from presented options.

### D-005 · External reference data allowed for validation (2026-11-06) · accepted
- A Tanakh versification table, needed because Mikra files have no chapter:verse labels. It is validated by an exact per-book verse-count match.
- ETCBC/BHSA, an expert-annotated Hebrew Bible, used as gold to measure Dicta's accuracy on Mikra.
- Stored under `data/external/`, with the source URL and version recorded.

### D-006 · Python 3.12 via uv (2026-11-06) · accepted
The system default (3.14) is too new for reliable PyTorch/transformers wheels. `uv` pins 3.12, and
`uv.lock` makes the environment reproducible.

### D-007 · Storage: Parquet (system of record) + DuckDB (query layer) (2026-11-06) · accepted
- Columnar, typed and compressed. Append-per-shard writes give resumability.
- Readable from pandas, pyarrow, polars and DuckDB.
- DuckDB views avoid keeping a second copy of the data.
- Rejected alternatives: SQLite (slow aggregates), CoNLL-U only (offered as an export instead), a database server (overkill).

### D-008 · Keep raw Dicta responses losslessly (2026-11-06) · hypothesis (sizes to confirm in M3)
Raw JSON responses are stored in Parquet (zstd), keyed by `sent_id`, so statistics and future
research never require re-running Dicta. To test in M3: does the `json` output contain everything
in `ud`? If not, the `ud` output is stored as well.

### D-009 · Preprocessing defaults (2026-11-06) · hypothesis (validate in M2/M3) · refined by D-018
Every row below is a **hypothesis**, not a settled choice. None becomes `accepted` until the M3
pilot has compared it with its alternative and the user has approved the result.

| Choice | Default (hypothesis) |
|---|---|
| Units | Mikra: verse. Modern: source line. Other corpora: paragraph split on `. : ? !` with abbreviation guards; over-length units are chunked *(superseded: see D-018 and D-020; units are never chunked since segment v2)* |
| Diacritics | Strip niqqud and cantillation in `text_norm`; keep the vocalized text in `text_raw` |
| Ketiv/Qere (Mikra) | **HYPOTHESIS, unvalidated:** Qere in `text_norm`; Ketiv preserved in `text_raw` / `norm_flags` so either reading can be re-derived. M3 pilot test: parse the affected verses both ways and compare lemma/POS/tree plausibility (and BHSA agreement), then decide |
| Maqaf (Mikra `-`) | Replaced by a space |
| Mikra ASCII `'` `"` | Stripped (accent artifacts; Mikra only) |
| Markup and URLs | Removed from `text_norm`, and the unit is flagged |
| Encoding | Strict UTF-8 → cp1255 → flagged, decided per file |

### D-010 · Immutability guard has two levels (2026-11-06) · accepted
- **Fast default test:** file list + sizes + mtimes against the baseline. Runs in seconds.
- **Full sha256 re-verification:** marked `slow`, run with `uv run pytest -m slow`.

*Why:* re-hashing ~1 GB / ~404k files on every test run would make the test suite unusable.

### D-011 · Baseline pinned by a git-tracked anchor (2026-11-06) · accepted
The checksum baseline (`data/catalog/corpora_baseline.parquet`) is gitignored and regenerable, so on
its own it could be silently replaced. It is therefore pinned by `config/corpora_anchor.json`, which is
**tracked in git**. The anchor records:
- the expected file count (404,294),
- the total bytes (1,126,869,300),
- per-corpus file and byte counts,
- a canonical manifest digest: sha256 over the sorted lines `rel_path\tsize\tsha256\n`.

Mtimes are deliberately excluded from the digest, so the anchor identifies corpus *content* and
still validates a partner's copy.

Enforcement:
- `hebloc baseline --force` refuses to write a recomputed baseline that disagrees with the anchor.
- `hebloc anchor` refuses to re-anchor without `--force`.
- Tests check baseline ↔ anchor agreement, and check the anchor against the file counts measured
  independently during discovery.

The anchor was created from a baseline whose every checksum had already been re-verified
against the actual files (slow test, 2026-11-06).

Re-anchoring is allowed only after a deliberate, documented corpus change, recorded as a new
decision entry.

### D-012 · Backup and sharing strategy for derived data (2026-11-06) · accepted · implemented by D-033 (M4)
`data/` stays out of git. The expensive Dicta outputs will be backed up and shared as verified
per-corpus bundles: sha256 manifest plus anchor digest, code commit, model revision and
`norm_version`. Two copies are kept: an external drive and a private cloud folder. Derived data is
shared privately with the team and lecturer only, because of corpus copyright.

Full strategy: `docs/data_management.md`. Implementation is deferred until after M3 and must be in
place before M5.

### D-013 · Catalog design (M1) (2026-11-06) · accepted
- **One row per file**, including empty, duplicate, auxiliary and out-of-period files. `doc_id` is a
  BLAKE2b-48 hash of the path relative to `corpora/`, so it is stable across machines and runs.
- **Canonical text definitions** (`hebloc.textstats`), reused by M2 for line numbering:
  - *line* = `\n`-delimited. Python's `splitlines()` is deliberately not used, because it also
    splits on U+2028, U+0085 and others.
  - *token* = a whitespace run.
  - *Hebrew token* = a token with at least one letter U+05D0–U+05EA.
- **Encoding detection** is strict and per file: UTF-8, then cp1255, then a lossy fallback that is
  flagged.
- **Auxiliary files** are detected by extension *and by content*: the 7-Zip log signature caught
  `haaretz/6/60.7z.txt`.
- **Default comparison filter** = text ∧ not blank ∧ `in_period` ∧ not a duplicate copy. Every
  exclusion is recorded in `exclusion_reasons`. *(Replaced by the full and curated views, D-015.)*
- **Exact duplicates**: within a group of identical files, the first by path is canonical.
  *(Scope narrowed to stratum|source, D-015.)*
- **Write gate**: the catalog is written only if it matches the filesystem, the baseline and the
  git-tracked anchor.

### D-014 · Proposed curation tags (M1) (2026-11-06) · superseded by D-015 (approved with clarifications)
`config/curation.yaml` as described in `docs/corpus_report.md` §3 and §6. Open points:
1. Aggadic midrash stays in period.
2. Haskala files after 1881 stay in the default set, with a `subperiod` tag.
3. Seven unlabelled Musar files are `needs_review`.
4. Duplicates are excluded from the default set.
5. Modern artifacts (`prefix=`, `token=`, headers, URLs) are reconstructed or cleaned in M2.

### D-015 · Curation tags approved; full and curated views; scoped duplicates (2026-11-06) · accepted
User decisions on the M1 report (`docs/corpus_report.md` §6):
1. The strata and period tags are approved as **operational research metadata**, not definitive
   historical truth.
2. **Aggadic midrash stays in period**, because the assignment lists "מדרשים". It is documented as
   *not historically homogeneous* (Amoraic to post-Talmudic compilations).
3. **All Haskala texts are kept**, including those after 1881. The `subperiod` tag is preserved, and
   1881 is an *analytical cutoff*, not an absolute linguistic boundary.
4. The **7 undated Musar files stay `needs_review`**: they are in full-corpus analyses and outside the
   curated comparison pending verification.
5. **Exact duplicate copies are excluded from the curated view only, and only within the same
   duplicate scope** (`stratum|source`). Identical files in other corpora or source categories are
   kept and flagged (`dup_cross_scope`, `dup_cross_corpus`).

   Verified: the previous global detection had no cross-corpus or cross-source groups. The only
   cross-stratum group was three blank Haskala placeholders, so this change affects no real text.
6. **Views.** The *full view* (`in_full_view` = every supplied corpus text file) is the **primary
   reference** for all statistics. The *curated view* (`in_curated_view`) is an additional, clearly
   labelled analytical view.

   Schema change, inventory v2:
   - `include_default` → `in_curated_view`;
   - `exclusion_reasons` → `curated_exclusion_reasons`;
   - new columns `in_full_view`, `dup_scope`, `dup_count_global`, `dup_cross_scope`.

### D-016 · Modern/Rambam tokenization artifacts: investigate, do not assume (2026-11-06) · accepted
The `prefix=X` / `token=Y` artifacts (1.16M in Modern, 141 in Rambam) will be investigated in M2.
- No unvalidated reconstruction rule may be applied.
- The original text is always preserved (`text_raw`).
- Candidate rules are tested on representative and difficult examples before use: abbreviations
  (`prefix=ב token=רח'`), numbers (`prefix=כ - 20`), quotation marks (`prefix=ו ' ' דרילר`), and
  gershayim numerals in Rambam (`prefix=ל " ב`).

### D-017 · Unit table design (M2) (2026-11-06) · accepted
- **One unit per sentence or verse** for every non-empty line of every full-view document,
  out-of-period and duplicate documents included. The views are carried as columns.
- `sent_id = <corpus>:<doc_id>:<line_no>:<k>`.
- `text_raw` is the exact source slice at (`line_no`, `char_start`, `char_end`). This is asserted
  for every unit and re-verified independently by tests and by `hebloc.data.trace`.
- Extraction streams documents in parallel batches into Parquet row groups, writes each corpus
  folder atomically, and records a manifest (counts, checks, flags, versions, code commit).
- The pipeline refuses nothing silently: coverage, line counts and Mikra verse counts are checked
  for every document.
- The Tanakh versification comes from Sefaria's chapter lengths and is committed to git
  (`config/reference/tanakh_versification.json`, with source, date and digest). It is verified by an
  exact per-book verse-count match. Placing it in `config/` rather than `data/external/` refines
  D-005: the table is small and must be available without network access.

### D-018 · Segmentation and normalization rules v1 (M2) (2026-11-06) · accepted, with hypotheses
Rules and evidence are in `docs/m2_preprocessing.md`.
- **Accepted:**
  - segmentation on `. ? !` with bracket, initial and enumerator guards; the colon is not a terminator;
  - 200-token chunks *(superseded by D-020: units are complete sentences; splitting moved to parse time)*;
  - Mikra accent-quote and paragraph-marker removal;
  - Haskala markup handling, including the removal of editorial edition notes;
  - Rambam `+…+` citations converted to parentheses;
  - Haaretz header removal.
- **Hypotheses**, still unvalidated and to be tested with Dicta in M3:
  - diacritic stripping;
  - Qere in `text_norm` (with the Ketiv kept in `text_norm_alt`);
  - maqaf → space;
  - sof pasuq → `.`.

### D-019 · Artifact handling results (M2) (2026-11-06) · accepted; R5 not applied (D-041)
- R1, R2 and R3 rebuilt 854,362 of 1,159,353 `prefix=` tags (73.7%).
- 304,991 tags (26.3%) are left un-rebuilt and flagged `prefix_unresolved:<class>`, in 250,149
  units. Only the tag text is removed.
- Candidate rule R5 (re-ordering a number with its punctuation) and a possible `suspect_bidi` flag
  for Haaretz, ynet and nrg are **not applied**, pending user approval.

### D-020 · Units are complete sentences; model splitting moves to parse time (M2.1) (2026-11-07) · accepted
*Problem.*
- Segment v1 cut sentences longer than 200 whitespace tokens into `chunk` units: 7,716 chunks
  from 3,000 sentences.
- The parent sentence was not stored. On 101 lines, two chunked sentences were adjacent
  (135 pairs), and the stored columns could not tell where one ended and the next began.
- Chunking ran **before** normalization, so rules that span a chunk boundary failed.
- The 200-token cap was unrelated to Dicta's real (sub-word) limit.

*Decision (user-approved M2.1 plan).*
- `units` stores only complete linguistic units: `verse` or `sentence`. `SEGMENT_VERSION` is "2".
- Normalization runs on the whole unit. No normalization rule changed, and `norm_version` stays "1".
- Splitting for a model's input limit is a parse-time step, `hebloc.pieces`, which produces
  *pieces* of `text_norm`.
  - Every piece is stored with `PIECES_SCHEMA`: parent `sent_id`, `piece_idx`, `n_pieces`,
    `norm_char_start/end`, token range, cost, budget, cost unit and `piece_version`.
  - Pieces are checked by `verify_pieces` (nothing lost or added).
  - The budget and cost unit (Dicta sub-words) are set in M3 after measurement.
- The parent sentence is the unit itself, so the adjacency ambiguity can no longer arise.

*Verification* (`hebloc verify-units-v2`, comparing against the preserved v1 copy):
- 0 differing rows on all 9,699,645 rows of lines without chunks (every column except `segment_version`).
- Counts reconcile per corpus: 9,714,378 − 7,716 + 3,000 = 9,709,662.
- Line sets are identical; v1 chunk offsets are reproduced exactly by `plan_pieces(text_raw, 200)`;
  non-whitespace characters are identical on every affected line.
- Every derived-value difference was examined. All are in **3 sentences**, and each is a v1
  boundary defect now fixed:
  - Haskala Ytext1005003, line 499: an editor's edition note had leaked into `text_norm`.
  - Haaretz 812673.txt, line 1: R2 now applies (`ב - 38` → `ב-38`).
  - nrg 174.txt, line 7: an unresolved `prefix=` tag was misclassified `eol` because the chunk ended
    right after it. It is now `number`, with the text unchanged.
- 400 further flag-count differences are once-per-unit flags (e.g. `diacritics_stripped`) that v1
  repeated per chunk.

*Identifiers.*
- Only units on the 2,710 affected lines changed id or ref: 3,682 renumbered, plus 7,716 chunks merged.
- A v1 `sent_id` on those lines can denote a different unit in v2, so v1 ids must not be used
  against v2 data. None were used downstream (no annotations existed).
- The full old→new map is in `data/migrations/segment_v1_to_v2/map.parquet`. It is derived data,
  regenerable while `data/units_v1` exists.

### D-021 · Statistics for sentences that need several pieces: PROVISIONAL (2026-11-07) · hypothesis
- Statistics are computed per **complete unit** (sentence or verse). Length and distinct-word
  counts use the whole unit, with no cap. Mikra verses are labelled as verses and never silently
  pooled with prose sentences.
- A unit parsed in more than one piece has **no complete dependency tree**. Pieces are never
  stitched under an invented root.
- Every such unit must be **reported explicitly** in any tree-based statistic (depth, roots, tree
  shape): count, share per corpus/stratum, and its length distribution. A per-piece depth may
  appear only as a separately labelled lower bound.
- **Excluding these units can cause substantial selection bias**, not necessarily a small one:
  - they are the longest sentences, and depth grows with length;
  - they are concentrated in particular corpora and works (sparsely punctuated rabbinic and
    Haskala texts);
  - how many units are affected depends on the piece budget, which is still unmeasured.
- The final treatment is decided **after the M3 Dicta pilot**, from the measured number of
  multi-piece units and from alternatives such as a larger budget or overlapping windows.


### D-022 · Pinned parser models; vendored, reviewed model code (M3) (2026-11-07) · accepted
- Both models are pinned at exact Hugging Face revisions with file sha256s in `config/models.yaml`:
  - `dicta-il/dictabert-joint` @ `7b1256fc0846`;
  - `dicta-il/dictabert-tiny-joint` @ `708026b7297f`.
- Both are licensed CC-BY-4.0. Weights (safetensors only) live in `data/models/`.
- The custom model code was reviewed before first execution: no network, file, subprocess,
  `exec`/`eval` or pickle access.
- That code is **vendored byte-identically** in `src/hebloc/parse/dicta_code/` and loaded directly.
  `trust_remote_code` is never used, and loading is offline.
- Why vendor: the tiny model's `auto_map` points at the base repository's code *without a revision*,
  which would otherwise fetch whatever code is current at run time.
- The choice between base and tiny is the user's (D-027).

### D-023 · Store `json` output only; UD is derivable (resolves D-008) (2026-11-07) · accepted
- `ud` and `iahlt_ud` CoNLL-U were checked to be exactly reproducible from the `json` output
  (`convert_output_to_ud` on a deep copy; equal for both models).
- Runs therefore store `raw_json` verbatim (`predict(output_style="json", per_token_ner=True)`)
  per piece.
- The `tokens` table is derived from it, and re-derivation is checked to be identical.

### D-024 · Runtime fix for Dicta's MST decoder (`mst_seq_len`) (2026-11-07) · accepted (D-041)
- *Bug.* `compute_mst_tree` takes each batch row's length from its first padding position. Rows
  without padding (the longest piece of every batch, or any piece parsed alone) get length 0, so
  cycle repair never runs for them. Outputs also depend on batch composition.
- *Evidence.* On the 1,000-unit pilot, the original code gave invalid word-level trees in
  **138 of 1,161 pieces (11.9%)**. The fix brings this to 24 (2.1%) and changes the output of 129
  pieces.
- *Fix.* One line in a verbatim copy of that function (`hebloc.parse.dicta_fixes`), applied at run
  time and recorded in every run manifest. A test reproduces the bug and checks the fix.
- The vendored file is unchanged.

### D-025 · Invalid word-level trees are flagged, never repaired (2026-11-07) · accepted (D-041)
- Dicta decodes a valid tree over **sub-words**, then gives each word the head of its first
  sub-word. When that head is a continuation sub-word (`##…`) of another word, or of the word
  itself, the word-level graph can contain a cycle or self-loop. This was confirmed for all 24
  remaining pilot cases.
- Such pieces get `piece_tree_valid = false` in `tokens`, are counted, and must be excluded from
  tree statistics with the exclusion reported, as in D-021.
- *Option for the user:* constrained decoding (heads restricted to word-initial sub-words). This is
  a methodological change to the parser and is not implemented.

### D-026 · Normalization hypotheses (D-018): pilot evidence (2026-11-07) · accepted (D-041)
| Hypothesis | Evidence (`docs/pilot_report.md` §9) | Proposal |
|---|---|---|
| Diacritic stripping | Keeping niqqud/cantillation gives **identical model input** for 144,247 of 144,247 affected units in all corpora (both tokenizers strip them). Parse outputs are identical for 60 of 60 Mikra verses | Accept (no effect on the parser) |
| Qere in `text_norm` | On K/Q words, BHSA agreement is higher with the Qere: POS 74.4% vs 69.4%, noun lemma 57.7% vs 33.2%. Changing the reading also changes 14% of the *other* words' full analysis | Accept the Qere; keep the Ketiv in `text_norm_alt` |
| Maqaf → space | Agreement with BHSA is equal within noise (POS 83.6% vs 83.0%) | Accept the default |
| Sof pasuq → `.` | Equal POS; verb Person agreement 90.8% with `.` vs 88.2% without | Accept the default |

### D-027 · Base vs tiny model (2026-11-07) · accepted: base (D-041)
- Against BHSA (500 random verses), base is better:
  - POS agreement 83.6% vs 78.5%;
  - verb Person 90.8% vs 85.4%;
  - lemma blanks 7.4% vs 8.8%.
- Speed:
  - with the original lexeme code, tiny is only 1.4–1.8× faster, because a full-vocabulary sort
    dominates both models;
  - with `topk` (D-029), tiny is ≈2.9× faster than base: 1,529 vs 534 sub-words/s.
- Projected cost for the full Modern corpus with base and `topk`: 92 h.
- Tiny produced fewer invalid trees (0.3% vs 2.1%).

### D-028 · Piece budget 510 sub-words (2026-11-07) · accepted (follows from the model)
- The model input is 512 positions including `[CLS]`/`[SEP]`. Longer input is **silently truncated**
  (verified: 600 words in, 510 words out, no error).
- Units are split into pieces of at most 510 model sub-words (`hebloc.pieces` with the model's
  sub-word cost).
- Every output is checked to cover every input character.
- How many units this affects in each full corpus is in the report (piece census). The statistical
  treatment stays provisional (D-021).

### D-029 · Lexeme top-k speed-up (`lex_topk`) (2026-11-07) · accepted (D-041)
- `lex_candidates` fully sorts the 128k-word vocabulary for every sub-word in order to keep 3
  candidates. This dominates run time and memory: ~2 MB per padded sub-word.
- `torch.topk(3)` is a drop-in replacement. Measured:
  - **byte-identical raw output on 300/300 pieces for each model**;
  - base 161 → 534 sub-words/s; tiny 229 → 1,529;
  - peak RAM 3.05 → 1.61 GB (base).
- Adopting it for M5 is the user's decision.

### D-030 · M4 data layer, independent of the pending M3 gate decisions (2026-11-07) · accepted (M4 approved, D-041)
*Context.* M4 was started at the user's request while the ten M3 gate decisions (pilot report §15)
were still open. M4 was therefore built so that it decides none of them:
- model (base/tiny), MST fix, `lex_topk`: run parameters, recorded in `run.json` and shown in the `runs` table;
- invalid trees and multi-piece units (D-021, D-025): exposed as columns (`piece_tree_valid`, `n_pieces`) and counted in `parse_coverage`, never filtered;
- Modern coverage (D-004): the canonical registry accepts several runs per corpus, and `parse_coverage` reports parsed vs. all units;
- `tokens` schema (gate decision 5): implemented as proposed (v1). Because `tokens` is re-derived from the stored `dicta_raw` (`hebloc tokens <run> --force`), any requested change costs minutes, not a re-parse.

*Design* (`hebloc.store`, `hebloc.data`, [data_layer.md](data_layer.md)):
- `store.io`: one crash-safe writer (temp file + atomic rename; refuses `corpora/`), used by the runner and every new writer;
- `store.schemas`: a registry of every table (schema, key, version), checked against every file on disk;
- `store.runs`: run discovery and references (`<collection>/<run_id>`), completeness, and the M5 location `data/annotations/<corpus>/runs/<run_id>/` (the M3 layout, kept);
- `store.catalog`: DuckDB views, in memory (`data.connect()`) or as a file (`hebloc catalog`). They read committed shards only, add `run`/`corpus_id`/`doc_id`, and come in all-run (`*_all`) and canonical variants;
- `store.integrity` (`hebloc check`): read-only checks of documents, units, runs and the registry. Model-quality facts are reported, never counted as integrity failures;
- `store.conllu`: export through Dicta's own converter, verified byte-identical to `predict(output_style="ud"/"iahlt_ud")` on 50 pilot pieces (10 per corpus);
- `store.bundle`: D-012, see D-033.

*Why.* M5 and M6 need one tested way to read and write annotations at full-corpus scale (Modern ≈
18k shards). The pilot code held whole runs in memory and globbed every file, including those of
interrupted shards.

### D-031 · `tokens` stored per shard; validation streams per shard (2026-11-07) · accepted (M4 approved, D-041)
- `tokens/shard-NNNNN.parquet` per committed run shard, with `tokens/_shards/shard-NNNNN.json`:
  sha256 of the shard's `inputs`, `pieces` and `dicta_raw` files, `tokens_version`, rows and the
  output sha256.
- Derivation is incremental and exact, because all pieces of a unit are in one shard. Tokens files of
  uncommitted shards are removed.
- *Why:* one in-memory table per run cannot work for Modern (hundreds of millions of rows), and one
  run-level manifest rewritten after each of ~18k shards would be quadratic I/O.
- *Migration:* the 11 pilot runs' single `tokens.parquet` files were re-derived per shard, found
  **row-for-row identical**, and only then removed. Re-validation reproduced every M3 `checks.json`
  count exactly; `hebloc pilot revalidate` re-checked every run against its expected inputs (all ok).
- `validate_run` now works shard by shard (bounded memory). It adds hard checks for duplicate keys
  across shards (DuckDB), uncommitted or missing shard files, and missing tokens, and stores a
  `fingerprint` (shard keys + tokens version) so a later `hebloc check` can tell whether the report
  still describes the run.
- *Two semantic fixes* (neither affects existing data: the pilot has no `error` pieces and no
  missing heads):
  - after an `error` piece, the later pieces of the same unit get `sent_word_idx`/`head_sent` =
    null. Before, they were silently shifted by the missing piece's words;
  - a missing head gives `head_sent` = null, not `-1` (root).
- `read_run` now reads committed shards only.

### D-032 · Canonical-run registry `config/annotations.yaml` (2026-11-07) · accepted (M4 approved, D-041)
- The default annotations of a corpus come only from runs explicitly registered for it,
  each restricted to that corpus's units. With nothing registered, the API raises an error; it never
  guesses.
- `hebloc check` enforces that registered runs exist, are complete, are `variant = default`, pass
  validation, and that no unit has two canonical analyses.
- Registering a run is a research decision and gets a decision entry. The registry is empty until M5.
- *Why:* the pilot alone has three analyses of the same 1,000 units (base, tiny, original MST). A
  "read all runs" default would silently double-count.

### D-033 · Backup bundles implemented (implements D-012) (2026-11-07) · accepted (M4 approved, D-041)
- `hebloc bundle create|verify|restore` (`hebloc.store.bundle`). One uncompressed zip per run,
  holding every file at its path under `data/`, plus `BUNDLE_MANIFEST.json` (fields in
  [data_dictionary.md](data_dictionary.md)) and a `.sha256` sidecar.
- `create` refuses incomplete, stale or unvalidated runs. `verify` re-hashes every member, rejects
  missing, extra or unsafe paths, and requires the bundle's anchor to equal the git-tracked anchor.
  `restore` verifies first, writes only under `data/annotations/`, refuses to overwrite different
  files unless `--overwrite` is given, writes atomically, then re-validates the restored run
  read-only and compares the fingerprint.
- Measured: the `pilot/base__default` bundle is 6.1 MiB for 1,000 units and 101,368 tokens.
- *Still manual, the user's action:* copying the bundles to the two targets (external drive, private
  cloud folder).

### D-034 · Collaboration through a private GitHub repository (2026-11-08) · accepted (user, 2026-11-08)
*Context.* Two partners will join, and parsing will be split between their machines (one disjoint
slice each, merged with `hebloc bundle` and `hebloc check`; slices assigned at M5).

*What is in git:* code, configuration, docs, tests, small result tables, and the manual-audit sheets
(`annotation/pilot_audit*.csv`: 150 short sentences, 30 per corpus, needed if partners annotate).
*Superseded for the audit sheets by D-042:* the repository became public, so they are local only.
Small quoted examples in docs and tests stay.

*What is never in git:*
- `corpora/`: each partner downloads it; `hebloc baseline` proves identity with the anchor;
- `data/`: parse results travel as verified bundles through a private shared folder;
- secrets;
- the course documents (`project.pdf`, `DoronDubnov_revised.pdf`, `nlp-intro-short.pptx`): copyrighted,
  and partners have their own copies;
- `docs/m2_sample_review.md`: 149 quoted raw corpus lines, regenerable.

*History.* The course documents and the M2 review had been committed since M0/M2. The user chose to
remove them from the **entire** history before the first push. The 16 local, never-pushed commits
were rewritten with `git filter-branch`, so every commit hash changed (old → new map in HANDOFF).
The original history is kept as a git bundle at `data/backups/git-history-pre-github.bundle`, and
the four files stay on disk, git-ignored.

*Enforcement:* `.gitignore`, and `tests/test_repo_hygiene.py`, which fails if `corpora/`, `data/`,
data or model files, files over 2 MB, the excluded documents, or secret-like strings are tracked.
Partners change code through branches and pull requests. Guide: `docs/PARTNERS.md`.

### D-035 · Signed Python 3.12 on Windows (Smart App Control) (2026-11-08) · accepted (fix of a blocker)
- *Problem.* On 2026-11-08 Windows Smart App Control (enforcing) began blocking uv's downloaded
  Python (`python.exe` from python-build-standalone is not code-signed). No project command could
  run.
- *Finding.* Smart App Control blocked only that executable; the libraries' DLLs (torch, pyarrow,
  ...) loaded.
- *Fix.*
  - The project venv is built on the python.org Python 3.12 (signed by the Python Software
    Foundation), installed per-user with `winget install Python.Python.3.12 --scope user` (no admin).
  - `pyproject.toml` sets `[tool.uv] python-preference = "system"`, so uv uses an installed 3.12
    when one exists.
  - Partners on Windows install python.org 3.12 first (`docs/PARTNERS.md`); `hebloc doctor` warns
    if a uv-managed Python is in use on Windows.
- *Verified:* full fast suite 123/123 on the new interpreter. Same uv.lock, same library versions.

### D-036 · Team work plan, gates and cross-machine checks (2026-11-08) · accepted (D-041)
- *Plan.* `config/parse_plan.yaml`: proposed settings `base-topk-v1` (base, MST fix, `topk`,
  budget 510) and 31 disjoint slices.
  - The four historical corpora are whole slices.
  - Modern is split by subcorpus/source; Haaretz is split into 20 document-hash buckets
    (`int(doc_id[:8],16) % 20`). Buckets 0–1 are option B's ~10% document sample.
  - `hebloc plan check` proves every one of the 9,709,662 units is in exactly one slice.
- *Assignment.* `hebloc plan measure` counts exact model sub-words per slice and balances them
  longest-first between Ori, Efrat and Adi, for options A and B. Mikra is pinned to Ori.
  Output: `config/work_plan.json`, `docs/WORK_PLAN.md`.
- *Gate.* `status: draft` and `coverage: pending` until Ori records the M3 gate decisions.
  `hebloc parse` refuses every real slice in draft, refuses slices outside the chosen coverage, and
  refuses a slice that is assigned to someone else. Smoke runs (`--limit`) and the agreement check
  are allowed.
- *Cross-machine checks.*
  - Corpora: `hebloc corpora install/verify` (sha256 of every file vs the anchor).
  - Packages = `uv.lock` (`hebloc doctor`).
  - Rebuilt data: `hebloc fingerprint`, content digests of documents and units per corpus vs
    `config/reference/fingerprints.json`.
  - Models: sha256 pins.
  - Parser output: `hebloc agreement`, all pieces of the 1,000-unit pilot sample, md5 of raw output
    vs `config/reference/agreement_reference.json` from Ori's laptop.
- *Merge.* Bundles (D-033) are merged with `hebloc merge` (verify → restore → integrity check →
  must be a run of the current plan and settings). `hebloc plan register --write` writes the
  canonical registry, with a decision entry.

### D-037 · Clean-clone verification of the team setup (2026-11-08) · accepted (evidence)
- *Test.* A fresh `git clone` into `C:\Users\Ori\hebloc-clean-test\hebrew-locative-verbs` (ASCII
  path), following `PARTNER_START.md` as team member "efrat".
- *Results:*

  | Step | Result | Time |
  |---|---|---|
  | `uv venv --clear --python (py -3.12 …)` + `uv sync` | signed python.org 3.12.10 venv, torch 2.15.0+cpu | ~1 min |
  | `corpora install --from <corpora>` | all 404,294 files IDENTICAL to the anchor | 20 min |
  | `models fetch` | fresh download from Hugging Face, sha256 OK (0.7 GB) | 30 s |
  | `inventory` + `prepare` | 404,294 documents; 9,709,662 units; tracked reports regenerated byte-identical (`git status` clean) | 1.5 + 3 min |
  | `fingerprint` | documents and units of all 5 corpora IDENTICAL to the reference | 10 s |
  | `pytest` | 129 passed, 8 skipped (they need pilot data) | 1 min |
  | `doctor --as efrat` | all PASS; TODO = agreement (before running it) and plan approval | — |
  | `agreement --as efrat` | **1,161/1,161 pieces byte-identical** to the reference; 758 sub-words/s | 3 min |
  | `parse --slice modern-tapuz --as efrat` | **REFUSED** (plan in draft), as designed | — |
  | `parse … --limit 300` (smoke) | validation and integrity OK; bundled (0.2 MiB) | 14 s |
  | `merge` of that bundle on Ori's repo | OK; `hebloc check` OK; an altered zip FAILS on its `.sha256` | — |
  | recovery paths | re-install refused with the documented message; `corpora verify` IDENTICAL | — |

- *Gaps found and fixed:*
  - uv found a blocked uv-managed `python3.12.exe` shim on PATH and aborted. Fix: create the venv
    explicitly from `py -3.12` (now in `PARTNER_START.md` §4).
  - `corpora install` failed when the destination's parent folder was missing.
  - The doctor showed a garbled (localized) power-plan name.
  - `merge` did not check the `.zip.sha256` sidecar.
  - `WORK_PLAN.md` could not be refreshed after approval without re-measuring
    (`hebloc plan assign`).
  - The partner docs duplicated commands; `PARTNER_START.md` is now the single source.
- *Not covered by this test:*
  - another computer (same hardware here: the agreement shows reproducibility across checkouts,
    environments and model downloads, not across CPUs);
  - macOS/Linux;
  - a zip download of the full corpora (only small zips in tests);
  - cloning from GitHub (the repo is not pushed);
  - real slices (gated);
  - `plan register` on real runs (unit-tested only).

### D-038 · Automatic partner workflow: one entry point, archive install, `hebloc work`, exact merge (2026-11-09) · accepted (D-041)
- *Goal (Ori).* Partners only clone, open Claude Code and say "Read PARTNER_START.md and follow it".
  Each downloads the course corpus archive independently; Claude Code asks who they are and where the
  archive is, and does the rest. Full runs wait for Ori's approval.
- *What was built.*
  - `PARTNER_START.md` is the single entry point. §2 asks "Who are you — Ori, Efrat, or Adi?". Every
    section has a "Skip if" check, so any session can resume.
  - `hebloc corpora install --from …`:
    - accepts a zip (also multi-part, e.g. Google Drive `-001/-002`), nested archives, tar.*, 7z/rar
      (through the system bsdtar, built into Windows 10+/macOS), or a folder;
    - checks file NAMES first against `config/reference/corpora_names.json` (new: names-only
      digests derived from the anchored baseline);
    - repairs mojibake reversibly. 320 Haskala names are Hebrew; unflagged zips and Windows Explorer
      garble them. The decoding is accepted only if EVERY name then matches;
    - extracts into a staging folder with extended-length paths, hashes there, and creates `corpora/`
      only if identical to the anchor;
    - refuses up front when the project path is too long for Windows' 260-character limit.
  - `hebloc whoami`: the identity is stored per computer. Team commands default to it and REFUSE
    another `--as`.
  - `hebloc work`:
    - preflight (corpora anchor, data fingerprints, model sha256, agreement, work plan in sync);
    - all of the person's slices, resumable;
    - keeps the computer awake (SetThreadExecutionState / caffeinate);
    - packages verified bundles into `data/outbox/<name>/` with `DELIVERY.json` and `HOW_TO_SEND.txt`;
    - REFUSED until the plan is approved; `--rehearsal N` (first N units per slice, collection
      `rehearsal`, never canonical) is allowed before.
  - `hebloc merge <folders|zips>`:
    - checks each bundle's sidecar and its DELIVERY listing (missing upload = FAIL);
    - drops identical duplicate copies; refuses two different bundles of one run (CONFLICT);
    - verify + restore + integrity;
    - checks the EXACT unit set per slice on Ori's machine (sent_ids + text sha1; no repeats);
    - checks the owner and settings;
    - reports completeness per coverage: missing slices per person, and units in more than one run
      (must be 0).
  - `plan register --write` refuses unless the coverage is complete.
  - `python -m hebloc` entry point (see below).
- *Test (Windows 11, this laptop, Smart App Control on).*

  | Test | Result |
  |---|---|
  | Full-size archive built read-only from `corpora/`: 404,294 files, UTF-8 names WITHOUT the UTF-8 flag (the worst realistic case) | 553 MiB |
  | Fresh clone `C:\Users\Ori\hebloc-t2\…` following PARTNER_START as **Efrat**: identity → venv → `corpora install` from that zip | names repaired automatically (`cp437->utf-8`); **IDENTICAL** to the anchor; 11.2 min |
  | … models / inventory / prepare / fingerprint / pytest / doctor | 20 s / 2.9 / 5.2 min / IDENTICAL / 146 passed, 8 skipped / 17 PASS, 0 FAIL; `git status` clean |
  | … agreement; rehearsal (`work --rehearsal 40`) | 1,161/1,161 identical (507 sub-words/s, with other jobs running); 9 slices packaged |
  | First clone as **Adi**: agreement; `work --rehearsal 1200`, killed (`Stop-Process -Force`) mid-slice 2, then re-run | 1,161/1,161; slice 1 "already packaged", slice 2 resumed with its committed shard untouched; 10 slices, 12,000 units |
  | Ori's repo as **Ori**: `work --rehearsal 40` | 12 slices, 72 s |
  | `merge` of the three outbox folders, copied to a stand-in shared folder | 31/31 slices OK (each by its owner); units 12,840/12,840; units in more than one run 0; **COMPLETE**, MERGE OK; `hebloc check` OK |
  | Merge failure modes | same folder twice → identical copies ignored, OK; DELIVERY lists an absent zip → MISSING; one flipped byte → sidecar mismatch FAIL; re-packaged bundle of the same run → CONFLICT, nothing merged |
  | Identity | `--as efrat` on Ori's computer → REFUSED; a second `whoami --set` → REFUSED; full `work` in draft → REFUSED |
  | Unit tests | 18 install cases: folder, flagged/unflagged/cp1255 zips, Explorer-mangled folder, multi-part, nested, tar.gz, 7z read, junk, wrong content, extra file, two copies, zip-slip, long path. Also identity and merge robustness. Full suite passes |

- *Gaps found by the test and fixed.*
  - **Smart App Control blocks the launchers** (`hebloc.exe`, `pytest.exe`) that uv generates in
    each NEW environment: unsigned, unique files with no reputation. The guide now uses
    `uv run python -m hebloc` and `uv run python -m pytest` (signed python.exe).
  - Merge crashed (instead of failing) on a damaged zip (`BadZipFile`/`zlib.error`).
  - Windows' tar.exe crashes when WRITING a 7z with Hebrew names. Only a test limitation: reading
    works.
- *Not tested.*
  - The real course archive (no longer available; Ori asked to test with the installed corpora).
    Its exact format is unknown, so the installer accepts every common form; .rar and Hebrew-named
    .7z were not exercised.
  - Another computer or CPU (the agreement check covers this on each partner's machine).
  - macOS/Linux.
  - A GitHub clone (not pushed).
  - A real Claude Code session executing the guide from scratch (commands were run by this session
    exactly as written).
  - Full runs, `register --write` on real runs, and the full-mode completeness report on real slices
    (gated; the same code path ran in rehearsal mode).
  - The wrong-owner merge rejection (cannot be produced without bypassing the gate; code path only).

### D-039 · Final M5 workflow: detached runs, lock, status, pinned threads, simpler partner path (2026-11-09) · accepted (Ori approved the plan)
- *Why.* A review of how a Claude Code session drives the pipeline found:
  - a full share (14–34 h) cannot run as a Claude Code command (10-minute limit; background
    commands end with the session);
  - `PYTHONUTF8` set in one shell call is lost in the next;
  - the torch thread count was not pinned;
  - an agreement failure had no defined next step;
  - partners have push rights.
- *Changes.*
  - `hebloc work --detach`: the run starts in its own window (Windows: a new PowerShell console that
    leaves the caller's job; macOS/Linux, untested: a new session), so closing VS Code or Claude
    Code does not stop it. Progress goes to `data/team/work.log`.
  - A single-instance lock (`data/team/work.lock`; a stale lock is ignored).
  - `hebloc work --status`: per-slice state, sentences done, measured speed, hours left, and whether
    the run is alive. The guide decides from its first line.
  - The final self-check of a delivery: every assigned slice present once, each bundle intact, each
    with exactly the work plan's sentence count.
  - The completion message states what was produced and exactly what to send.
  - `settings.threads: 8` in `config/parse_plan.yaml` (the value used for the agreement reference).
    `work`, `parse` and `agreement` use it; another value is refused for real runs.
  - On AGREEMENT NOT OK, the run is packaged into `data/outbox/<name>-agreement`;
    `hebloc agreement --compare <zip>` (Ori) gives word-level agreement per column.
  - `PYTHONUTF8` is not required: the full suite passes without it, and the doctor line is
    informational.
  - Partners disable pushing in their clone (`git remote set-url --push origin DISABLED`).
  - The partner path drops the rehearsal (Ori: only essential checks):
    identity → setup → integrity checks → agreement → wait for approval → detached run → send the folder.
  - Equal amount of work per person stays as planned (Ori's choice; no speed weighting).
  - Not adopted (Ori): a command allowlist in `.claude/settings.json`; automatic pausing of Windows Update.
- *Verified (Ori's laptop).*
  - The full suite passes, also with `PYTHONUTF8` unset.
  - `work --detach --rehearsal 40` from a Claude Code shell: started in its own window and kept
    running after the launching shell ended.
  - A second launch was REFUSED by the lock.
  - After `Stop-Process -Force` mid-run, `--status` reported "stopped" (5/12 slices). A new
    `--detach` skipped the 5 packaged slices and completed 12/12; the final self-check passed.
  - `agreement --compare` on Adi's test bundle: 101,368/101,368 tokens identical in every column.
- *Not verified.*
  - A Claude Code session that is actually closed while a run continues (the launching shell
    ending was tested; job breakaway is attempted with a fallback);
  - macOS/Linux detach;
  - partners' machines; the real course archive; full runs.

### D-040 · M6 statistics are computed centrally after the merge (2026-11-09) · accepted (Ori)
- *Decision.* Partners send only parse outputs (bundles). After `hebloc merge` reports COMPLETE and
  `plan register --write`, all M6 statistics are computed on one machine from the registered
  canonical runs (`hebloc.data`, `store.runs.canonical_runs`: a list of slice runs per corpus).
- *Why.*
  - Many §4 statistics are not additive across partners: type/unique-word counts, hapaxes, medians,
    percentiles, distributions, top-N lists. Haaretz is split by document across people.
  - Rules still pending (multi-piece D-021, invalid trees, full vs curated view) must be applied once,
    uniformly, and re-run cheaply when they change.
  - Statistics over ~14 GB of Parquet take minutes with DuckDB, while parsing takes tens of hours.
    Splitting saves nothing and would add a second, separately verified code path and more files to
    send and reconcile.
- *Consequence.* M6 needs no knowledge of who parsed what; recomputation never needs the partners.

### D-041 · M3 gate and M4 approved; plan approved with coverage A (2026-11-09) · accepted (Ori)
Ori approved coverage **Option A (all of Modern)** and the equal work plan for Ori, Efrat and Adi, and
asked to finalize the M3/M4 decisions with the settings already validated in M3 and by the agreement
reference (`settings_id` **base-topk-v1**, unchanged, so no re-measurement and no new agreement
reference are needed).

| M3 gate item (pilot report §15) | Decision for M5 |
|---|---|
| 1. Model | **base** (D-027) |
| 2. MST fix | **kept** (D-024) |
| 3. `lex_topk` | **adopted** (D-029; byte-identical on 1,161/1,161 pilot pieces) |
| 4. Invalid word-level trees | **flagged, never repaired** (D-025); constrained decoding not opened |
| 5. `tokens` schema | **as proposed** (`data_dictionary.md`); a change only needs `hebloc tokens all --force` |
| 6. Normalization | **the four D-026 defaults** (diacritics stripped, Qere with Ketiv kept, maqaf → space, sof pasuq → `.`) |
| 7. Multi-piece statistics (D-021) | **deferred to the M6 design**: an analysis rule, not a parse setting; every piece is kept |
| 8. R5 / `suspect_bidi` | **R5 not applied**, no new flag: the units stay exactly as fingerprinted (D-019) |
| 9. Modern coverage (D-004) | **Option A**: all 31 slices, all 9,709,662 units |
| 10. Manual audit | **deferred to M6** (parser-accuracy report); not needed for M5 |

- **M4:** D-030–D-033 accepted. **Team:** D-036 (equal sub-word split, gates) and D-038 accepted.
- **Plan:** `config/parse_plan.yaml` `status: approved`, `coverage: A`; `work_plan.json` and
  `WORK_PLAN.md` re-rendered. Each person may now start their share (`hebloc work --detach`).
- **Repository:** now **public** (Ori). Nobody needs an invitation; partners clone the public URL.
  Partners have no push rights, so the former "disable push" step is dropped. Corpora, data, models
  and the course documents stay out of git (hygiene test unchanged).
- **Results:** each person keeps the complete results locally (`data/annotations/…` and
  `data/outbox/<name>`) and, at completion, sends the outbox folder to Ori by Google Drive, OneDrive
  or USB. No shared folder is set up in advance.

### D-042 · Public repository: corpus-text sheets removed from git and history (2026-11-09) · accepted (Ori)
- *Why.* The repository is public (D-041). `annotation/pilot_audit.csv` (150 full corpus sentences,
  30 per corpus, incl. Modern news text) and `annotation/pilot_audit_words.csv` (their ~2,740 words
  with Dicta's analysis) published corpus text that may be copyrighted.
- *What.* Both files were removed from git **and from every commit in the history** (`git filter-branch`),
  added to `.gitignore`, and forbidden by `tests/test_repo_hygiene.py`. `main` was force-pushed.
  All commit hashes changed again: old → new in `data/backups/pre-public-clean-2026-11-09/commit_map.txt`.
- *Preserved.* Ori's local files are untouched (`annotation/`), with byte-identical copies and a bundle
  of the complete pre-clean history in `data/backups/pre-public-clean-2026-11-09/`.
- *Kept in git.* `annotation/pilot_sample.csv` (sentence ids and verse references only, no text: the
  agreement check needs it), `annotation/pilot_audit_guide.md`, and short illustrative quotes (≤ 14
  words, mostly biblical/rabbinic) in docs and tests.
- *M5 impact: none.* Only `hebloc pilot audit`/`audit-score` (M6 parser-accuracy work) read the sheets;
  they are rebuilt locally with `hebloc pilot audit`, and a partner who annotates gets them privately.
- *GitHub purge (same day).* A force-push leaves old commits fetchable by hash, so the repository was
  deleted and recreated (public, same URL, no forks, collaborators or clones recorded beforehand) and
  only the cleaned `main` was pushed. The old commit hashes now return "No commit found". Backups:
  `git-history-cleaned-f3ebbc9.bundle` and `git-history-before-clean.bundle` in
  `data/backups/pre-public-clean-2026-11-09/`.

### D-043 · Coverage check: one verified tokenizer artifact ("¨¨") is excused (2026-11-12) · accepted (Ori)
- *Problem.* Ori's last M5 slice, `modern-tapuz`, failed validation with `coverage_failures=7`; the 11 other
  slices had 0. All 7 pieces are Tapuz forum signatures decorated with `.·:*¨¨*:·.` (sent_ids
  `modern:42e6941a75cc:1231:2`, `modern:59697debe281:{159,161,168,169}:2`,
  `modern:de177c697f4e:1564:{0,1}`).
- *Cause (verified in the stored `dicta_raw`).* Dicta's tokenizer turns the pair "¨¨" (U+00A8 DIAERESIS,
  twice) into ONE `[UNK]` word whose offsets cover only the second "¨", so the first is "uncovered".
  No Hebrew word and no other character is lost; the parse is deterministic, so re-parsing cannot help.
- *Decision.* `coverage_problems` excuses exactly this shape and nothing else: the uncovered character is
  U+00A8, the next character is U+00A8, and that next character is exactly one output word. A single,
  dropped or tripled "¨", any other accent (e.g. U+00B4), a letter, or a truncation still fails (tests in
  `tests/test_parse.py`). Excused cases are counted, never silent: `checks.json` reports
  `coverage_excused_diaeresis_pairs` and `coverage_excused_pieces`.
- *No re-parse.* Shard keys (model, settings, unit texts) are unchanged, so `hebloc work` skipped every
  parsed shard and only re-validated and packaged `modern-tapuz`: `ok=True`, `coverage_failures=0`,
  7 excused pairs in 7 pieces. The other slices' bundles are untouched.
- *Partners.* If a partner's run stopped with `coverage_failures`, `git pull` + `work --detach` resumes it the
  same way (no re-parse). A failure of any other shape is still a STOP for Ori.

### D-044 · Smart App Control: pandas and pyarrow pinned to versions Windows accepts (2026-11-12) · accepted (Ori)
- *Problem.* From the morning of 2026-11-12 (after Windows updates KB5132688/KB5132061 of 2026-11-11),
  Smart App Control (enforcing) began refusing some UNSIGNED native files of libraries that had loaded
  for days: `pyarrow\arrow_compute.dll` (26.0.1), then `pandas\_libs\tslibs\period.pyd` (3.1.1), with no
  file changed. Every `hebloc` command failed ("An Application Control policy has blocked this file").
  Code Integrity log events 3033/3077. Network and the Defender cloud endpoints were reachable.
- *Finding.* Verdicts are per file and per version, and can change over time. Tested in throwaway venvs:
  pyarrow 26.0.0 and 26.0.1 blocked, 25.0.x loads; pandas 3.1.1, 3.1.0 and 3.0.6 blocked, 3.0.2 and 2.3.3
  load. torch, transformers, tokenizers, safetensors, numpy, duckdb: not blocked.
- *Decision.* Windows security stays ON (Smart App Control cannot be re-enabled once turned off).
  `pyproject.toml`: `pyarrow>=17,<26` (→ 25.0.1) and `pandas>=2.2,<=3.0.2` (→ 3.0.2). No other package
  changed in `uv.lock`.
- *Verified.* All imports load; fast suite passes (D-043 tests included); `hebloc fingerprint` IDENTICAL;
  `doctor` 0 FAIL. The parser stack (torch, transformers, tokenizers, model) is unchanged, so Dicta's
  output cannot change: shard keys do not include library versions and no sentence was re-parsed.
  Parquet files are read by content; the existing bundles and runs stay valid.
- *If it happens again* (a different file blocked): find the file in the Code Integrity log, test other
  versions of that package in a scratch venv, pin one that loads, record it here. Never disable
  Smart App Control, never work around it.

### D-045 · M6 workflow: develop now, compute the final statistics once, centrally; keep all parse data (2026-11-12) · accepted (Ori)
Refines D-040 after Ori's share completed (12/12 slices).
- *Final statistics.* Computed ONCE, on Ori's computer, after `hebloc merge` reports 31/31 COMPLETE and
  `plan register --write`, over the registered runs of all five corpora. Never per person, never by
  combining partial results: most §4 statistics (distinct words, distributions, medians, top-N) are
  not additive, and Modern/Haaretz is split by document across the three shares.
- *Partners.* Efrat and Adi only parse and send `data/outbox/<name>`; they do not compute statistics.
- *Development now (no redundant work).* M6 is designed, approved, implemented and validated now:
  - the code takes an explicit list of runs now and the registered canonical runs after the merge
    (same code path, no combine step);
  - Mikra and Hazal are complete on Ori's computer: their numbers are real but PROVISIONAL until the
    final run (which recomputes them in minutes);
  - Ori's 9 Modern slices (~34% of Modern) are a scale/speed test only, never reported or stored as
    results; Medieval (Efrat) and Haskala (Adi) wait for the merge;
  - parser accuracy, Mikra vs BHSA, can be completed now (Mikra is complete);
  - no early registration of runs, no tuning on partial Modern.
- *Retention.* Keep ALL parse data: `dicta_raw` (the master copy), `inputs`, `pieces`, run manifests,
  `checks.json`, `tokens`, and every bundle (own and received). §5–§8 (locative extraction, A/B frames,
  classifiers, LLM) read the same data; re-creating `dicta_raw` would cost ~100 machine-hours plus a
  new merge. Disk is not a constraint (797 GB free on 2026-11-12). No cleanup or deletion without
  Ori's explicit approval; at most, bundles are MOVED to a verified off-machine copy (D-012).
- *Trigger.* In a new session, Ori's message `start statistics` starts M6 planning (CLAUDE.md):
  read `docs/HANDOFF.md`, review `project.pdf` §4, present the M6 design for approval, implement
  nothing before approval.

### D-046 · M6 design approved: Part A = exactly project.pdf §4; Part B deferred (2026-11-12) · accepted (Ori)
Design: [m6_design.md](m6_design.md).
- *Scope.* Part A implements exactly the §4 items, per corpus, on the full view (D-015):
  - R1: words and lemmas with their frequencies;
  - R2: sentence lengths;
  - R3: distinct words per sentence;
  - R4: depth;
  - R5: POS and inflection features;
  - R6: relation types.
  Required by project rules, not by §4: coverage per corpus, and parser accuracy on all of Mikra vs
  BHSA. The optional R7 additions (Part B: sub-corpus breakdowns, curated view, prefix/suffix rates,
  size-controlled vocabulary, diachronic indicators) are **deferred**. The manual audit stays deferred.
- *R5 covers every inflection feature Dicta outputs* (Ori's requirement), verified in the model's label
  set (`ALL_FEATURES`, `ALL_SUFFIX_POS` in `dicta_code/BertForMorphTagging.py`) and in all 7.9M Mikra +
  Hazal words:
  - Gender, Number, Person and Tense (all values, multi-values kept as given);
  - the pronominal suffix type (PRON / ADP_PRON) and its Gender, Number and Person;
  - definiteness, derived from the DET prefix, as Dicta's own UD converter does.
  Dicta has no construct state, binyan or verbal form; the report states this.
- *Definitions.*
  1. Word = Dicta word with `upos ≠ PUNCT`; punctuation is counted separately.
  2. Word type = `surface`; lemma = Dicta lemma, with `[BLANK]` counted, never typed.
  3. Sentence = the unit (a verse in Mikra); empty and punctuation-only units are counted, not
     measured.
  4. Depth = levels on the longest root→word path, root = 1, punctuation leaves ignored.
  5. Units parsed in several pieces (D-021) or with an invalid word-level tree (D-025) are excluded
     from depth only, and the exclusion is reported in every depth table (D-021 option (b) without
     the per-piece lower bound).
- *Workflow* as D-045: an explicit run list now, `--registered` after the merge, one code path.
  - Partial corpora are refused.
  - Provisional outputs stay in `data/stats/`.
  - Only the final run writes `results/stats/` and `docs/stats_report.md`.
  - Parser accuracy (final now) goes to `results/stats/accuracy/`.

### D-047 · matplotlib added for the M6 figures, pinned to a version Smart App Control accepts (2026-11-12) · accepted
- *Need.* The report's figures (§9 asks for the statistics to be presented).
- *Test (D-044 procedure).* In a throwaway venv with the signed python.org Python 3.12, matplotlib 3.11.2
  (with pillow 13.0.0, kiwisolver 1.5.1, fonttools 4.68.0) imported and wrote a PNG. Then in the project
  venv, together with pandas 3.0.2 and pyarrow 25.0.1: imports and PNG OK.
- *Decision.* `pyproject.toml`: `matplotlib>=3.9,<=3.11.2` (→ 3.11.2). No other package changed. If
  Windows starts blocking one of its files, follow D-044 (pin another version; never disable Smart App
  Control). Charts carry no Hebrew text (matplotlib does not lay out right-to-left text); Hebrew words
  appear only in the tables.

### D-048 · Merge Efrat's share before Adi's; provisional Medieval statistics; `start` on Ori's computer (2026-11-15) · accepted (Ori)
- *Situation.* Efrat's 9 slices arrived on 2026-11-15, as one outbox split by the upload into
  `data/efrat-data1` and `data/efrat-data2`. Read-only check of all 9 bundles: sha256 = `DELIVERY.json` =
  sidecar, `bundle.verify` OK (members, corpora anchor), approved settings and model, units = work plan
  (3,007,437). Adi's 10 slices (Haskala + 9 Modern) have not arrived.
- *Decision.*
  - Merge Efrat's share now: merging is incremental and repeatable, and the full checks run while Efrat
    still has her copy. Before merging, copy both halves into one folder (`DELIVERY.json` expects every
    zip beside it); the originals stay in `data/` (D-045).
  - Compute PROVISIONAL statistics for the complete corpora Mikra, Hazal and Medieval.
  - Do **not** register runs or compute final, Haskala or Modern statistics before Adi's share is merged
    (31/31). D-040 and D-045 are unchanged: final statistics are computed once, from the registered runs
    of all five corpora.
- *Trigger.* On Ori's computer (identity `ori`, his share complete), `start` in a new session runs this
  stage (`docs/HANDOFF.md` §7A) and stops for review. On the partners' computers, `start` keeps its M5
  meaning. After Adi's folder arrives: `finish statistics` (HANDOFF §7).
- *Outcome (2026-11-15).* Done. Merge of the combined folder `C:\hebloc-incoming\efrat`: 9 × OK, `MERGE OK`,
  21/31 slices, 6,512,144/9,709,662 units, 0 in more than one run; `hebloc check` OK=True (registry empty).
  Provisional statistics `data/stats/provisional-20261115-49160596a7` (Mikra, Hazal, Medieval): reconciliation
  0 problems, `stats verify` OK, Mikra/Hazal tables identical to `provisional-20261112-27bb4080cf`. Since then
  `start` on Ori's computer is a read-only status check; the next stage is `finish statistics` after Adi's
  folder arrives.

### D-049 · Adi's share merged: 31/31 COMPLETE; the 31 runs registered as canonical; long units stay in depth (2026-11-15) · accepted (Ori)
- *Delivery.* Adi's 10 slices (`haskala`, `modern-knesset`, `modern-medical`, `modern-literary`,
  `modern-haaretz-b02/b03/b14/b16/b17/b19`; 3,197,518 units) arrived split by the upload into `data/adi-data1/adi`
  and `data/adi-data2/adi` (22 files). Read-only check before merging: every zip's size and sha256 = `DELIVERY.json`
  = sidecar; `complete: true`, coverage A, base-topk-v1, approved plan; each slice's units = `docs/WORK_PLAN.md`.
  Adi ran code `730cdbd` (before D-043/D-044); `merge` restores and re-validates every run with the current code,
  so this does not matter. `modern-medical` has 2 fewer pieces than units: empty units get no pieces by design.
- *Merge.* Both halves copied (never moved) into `C:\hebloc-incoming\adi` (22 files, sizes = originals); originals
  kept (D-045). `hebloc merge`: 10 × OK, `MERGE OK`, **full coverage A: 31/31 slices OK; units
  9,709,662/9,709,662; units in more than one run: 0; COMPLETE** (≈2 h, mostly re-validation of `modern-knesset`).
  `hebloc check` OK=True; `hebloc runs`: every run complete, tokens up to date.
- *Registration.* `hebloc plan register --write`: `config/annotations.yaml` now names 31 canonical runs —
  `mikra/base-topk-v1__mikra`, `hazal/base-topk-v1__hazal`, `medieval/base-topk-v1__medieval`,
  `haskala/base-topk-v1__haskala`, and 27 Modern runs `modern/base-topk-v1__modern-<slice>` (a7, news-other,
  knesset, blogs, medical, tapuz, literary, haaretz-b00 … b19).
- *Depth and very long units (open question of 2026-11-12, decided by Ori).* Paragraph-length "sentences" in Hazal
  (up to 1,955 words; depth up to 187) and Medieval (up to 1,257 words; depth up to 102) STAY in the depth
  statistics as defined in D-046 (only multi-piece and invalid-tree units are excluded). The report discusses them.
- *Next.* Final statistics `hebloc stats run --registered` (all five corpora, D-045/D-046).

### D-050 · Closeout of assignment §2–§4: CSV encoding, separate analysis file, summary document (2026-11-16) · accepted (Ori's closeout request)
- *CSV with BOM.* `results/stats/*.csv` were UTF-8 without a BOM, so Excel showed the Hebrew garbled. The writer
  (`hebloc.stats.report.write_csv`) now writes UTF-8 **with** a BOM, atomically; pandas (`utf-8-sig`) and DuckDB
  read it unchanged (test `test_csv_has_bom_for_excel_and_round_trips`). The final report was re-rendered from
  `data/stats/final-20261116-565826e3c1`: `stats_report.md` and all 7 figures byte-identical; every CSV = its
  previous bytes plus the 3-byte BOM. The statistics themselves did not change.
- *Hand-written analysis in its own file.* `hebloc stats report` rewrites `docs/stats_report.md` completely, so the
  §9 analysis lives in `docs/stats_analysis.md` (draft; wording to be approved by Ori).
- *Summary.* `docs/SECTIONS_2-4.md` summarises §2–§4 for the professor (method, verification, findings,
  limitations, where every result is); linked from `README.md`.
- *Verified before closing.* Every sub-corpus listed in project.pdf §2 is present and parsed; the 201 files
  without units are all empty, placeholder or auxiliary files (91 Rambam, 100 7-Zip logs, 3 Haskala, 7 Modern).
- *Test updated for the registered state.* `tests/test_store.py::test_real_pilot_tokens_via_api_match_validation`
  asserted the pre-M5 state (`data.tokens("mikra")` must refuse because no canonical run exists). After D-049 the
  API correctly returns the canonical Mikra run, so the test failed. It now checks the never-guess rule against a
  temporary empty registry, and, with the real registry, that the canonical Mikra tokens equal the validated run's
  `checks.json` count (328,724). No code changed.

### D-051 · Standalone analysis package for Efrat (additional statistics), private transfer (2026-11-16) · accepted (Ori)
- *Need.* Efrat will explore the results and produce additional statistics, comparisons and figures (§4 R7, §9
  analysis, §11 initiative), independently, without Dicta and without the main repository. Her findings enter the
  final report only after Ori's review.
- *What.* `hebloc pack analysis` (`src/hebloc/pack.py`, templates in `src/hebloc/pack_templates/`) builds
  `data/share/hebloc-analysis-pack/` (gitignored) + one zip (5.15 GiB, 209 files). Contents:
  - **all** token columns of the 31 registered runs (186,914,742 tokens), plus `corpus_id`, `doc_id`, `shard`;
  - the pieces with Dicta's piece status;
  - the run units (`text_sha1`);
  - the sentences and the catalog (byte-identical copies);
  - the official statistics (Parquet incl. complete frequency lists and `unit_metrics`, CSV, figures, accuracy,
    report);
  - project docs;
  - `hebpack` tools (DuckDB views, charts, verify, self-test, examples);
  - CLAUDE.md, README, ASSIGNMENT, RESEARCH_IDEAS, DATA_DICTIONARY;
  - `pyproject.toml` + `uv.lock` pinned to the exact versions of the main project (Smart App Control-safe).
- *Not included.*
  - `dicta_raw` (6.8 GB): verified redundant. Re-deriving all of Mikra + 3 random shards per other corpus
    (430,718 tokens) gave 0 field mismatches; segmentation never exceeds 2 parts; `dep_head` and `root_idx` are
    derivable; all 38,543 `ner_entities` equal the BIO spans of the `ner` tags.
  - `inputs` text: equals `text_norm` for every unit (sha1).
  - Models and corpora.
- *Lossless checks* (`VERIFICATION.json`, run before publishing):
  - per run, row count + order-independent content hashes over every source column: equal for tokens, pieces,
    piece status and run units, 31/31 runs;
  - `sha1(text_norm)` = `text_sha1` for all 9,709,662 units;
  - vendored statistics code byte-identical.
- *Reproduction.*
  - The package's `hebpack.selftest` runs the official `metrics.py` / `tables.py` (verbatim copies) on the package
    data, shard by shard as the official run did, and compares `unit_metrics` and all 11 tables with `official/`.
  - It was tested from the extracted zip in a fresh python.org-3.12 venv where the main project is not importable
    (the shim path); results are in the outcome below.
- *Privacy.* The package contains corpus text: private Google Drive transfer only, never git or a public link
  (data_management.md §5). Results come back as a zipped `analyses/` folder with `REPORT.md`.
- *`start` workflow (Ori, 2026-11-17).* Efrat only opens the extracted folder in VS Code, launches Claude Code and
  types `start`. Her CLAUDE.md then:
  - installs missing prerequisites (python.org 3.12, uv) and builds the environment;
  - runs `hebpack.start --first`: file checksums plus the quick self-test, once; state kept in
    `analyses/_status.json`;
  - explains the data in plain language and offers a menu of explorations;
  - guides each analysis (script, CSV, figures, interpretation, caveats → `analyses/NN_topic/`, logged in
    `analyses/REPORT.md`);
  - packages her work for Ori with `hebpack.deliver` ("send to Ori").

  Supporting changes:
  - the zip holds files at its root, so "Extract All" gives one folder with CLAUDE.md inside;
  - `pyproject` sets `python-preference = "only-system"`, so uv never uses a downloaded Python (Smart App
    Control);
  - DuckDB is capped at half the RAM;
  - `hebloc pack refresh` updates docs and tools only, and proves the 189 data files unchanged.
- *Outcome (2026-11-17).* Final zip `data/share/hebloc-analysis-pack.zip`: 5,534,159,993 bytes, sha256
  `4448ec8b…5cb48a` (`.zip.sha256`), 212 files. Tested from the extracted zip in a fresh python.org venv:
  - `hebpack.verify` OK (sha256 of every file);
  - `start --first` READY (18.7 min the first time);
  - quick self-test PASS: Mikra, Hazal, Medieval and Haskala; `unit_metrics` and all 11 tables identical, 0
    reconciliation problems;
  - the 3 examples and `deliver` work.
  - Modern self-test (same package tools, memory cap): PASS in 71 min. `unit_metrics` (8,877,117 units) and all 11
    tables are identical, 0 reconciliation problems. **All five corpora are reproduced from the package.** It is
    documented as optional for Efrat (1–2 hours on a 16 GB laptop: the official feature table builds ~1.25 billion
    rows).

### D-052 · Disk cleanup of duplicates and test copies (2026-11-17) · accepted (Ori)
- *Deleted* (24.4 GB; 765 GB free afterwards):
  - `C:\hebloc-incoming\efrat` and `\adi`: the merge working copies. Before deletion, each of their 20 + 22 files
    was checked to have an identical original (name and size) in `data/efrat-data1|2/efrat` and
    `data/adi-data1|2/adi`, which stay as the delivered backups (D-045).
  - The package test extractions in the Claude session scratchpad (not project data).
- *Kept on purpose:*
  - all parse data, bundles (`data/outbox/ori`, partner deliveries) and stats folders (D-045);
  - `data/share/hebloc-analysis-pack/` + zip until Efrat is done (`hebloc pack refresh` needs the folder; a
    rebuild takes about an hour);
  - `data/units_v1` (1 GB, superseded since M2.1) until a final cleanup at the end of the project.

### D-053 · Shared §5–§6 research methodology `S56-v1` approved (2026-11-19) · accepted (Ori, CHECKPOINT 1)
- *What.* One methodology for §5 (all corpora) and §6 (Modern), written in full in
  [EFRAT_SECTION_6.md](EFRAT_SECTION_6.md) §5. That document is normative for Ori, Adi and Efrat.
- *Lexicon.* A closed lexicon of the paper's class lists (§4.1, §5, §6.1, fn 33): one entry per (root, template).
  - Table-only verbs and the §8 MH supplement are separate, flagged entries.
  - Only Ori edits it.
  - The paper's own discrepancy is documented: fn 33 lists 46 Simple-A verbs against the stated 45, so the A
    lists total 96 against 95.
- *Identification.* Every occurrence in every corpus, never sampled: Dicta lemma OR word form (the fallback for
  blank or wrong lemmas). Measured against BHSA on Mikra only.
- *Extraction.* Automatic, from Dicta's trees.
  - The direct object: obj, object suffix, or the passive subject.
  - Every PP, with `p_exact` and `p_family` (the מ+X compounds count as the מן family, paper fn 22).
  - Bare second NP (fn 13).
  - The paper's pitfalls (fn 7, 13, 15, 22, 24) are flags, never filters.
  - Rows are identical in lexicon and all-verbs modes.
- *Instance outcomes.* A / B / NON_LOCATIVE (positive evidence only) / AMBIGUOUS / UNDETERMINED, always with a
  reason code; never forced.
- *Verb classes.* A/B, A, B, NON_LOCATIVE, AMBIGUOUS, INSUFFICIENT_EVIDENCE, in a fixed order of precedence.
  - Primary k = 1 (the paper's attestation criterion), with sensitivity runs at k = 2 and 3.
  - Thresholds are labels, never exclusions.
- *Identity test = the paper's exact claim.* For each A/B verb: IDENTITY_ATTESTED, COUNTEREXAMPLE or NOT_TESTABLE.
  - The paper's own allowances are not counted as counterexamples: fn 13, 15, 22.
  - Distributions of preposition by frame are descriptive only.
- *Validation.* Human-only gold with a dev / validation / test split.
  - Mikra: 400 + the paper's examples (Ori). Modern: 400 (Efrat). 60 + 60 annotated by both, for κ. Hazal,
    Medieval and Haskala: 150 test instances each.
  - Choices are made on validation; the test set is scored once.
- *Why.* `project.pdf` §5–§6 and the paper, reviewed by Ori in three rounds (plans v1–v3, 2026-11-19).

### D-054 · Role resolution is local; no paid external API (2026-11-19) · accepted (Ori)
- *Decision.* Locatum/Location roles are decided by a **local** resolver, using the existing Dicta annotations and
  local code:
  - the paper's structural rules;
  - noun types (`config/noun_types.yaml`, frozen at R2);
  - complementary inference.
- *Fixed variants:* R0, R1 (+ location-likeness induced from the corpus, using intransitive non-lexicon verbs
  only), R2 (+ a pronoun antecedent heuristic).
- *Selection on the validation gold:* macro-F1 over Frame A/B. Non-A/B outputs count as misses. Within 1 point,
  or not significant by McNemar's test, the simpler variant wins. The test gold is reported once.
- *Rule zero:* the instance's own preposition is never used to decide its roles.
- *AI tools.*
  - No paid external API (no LLM API). An external LLM could only be added later, as an extra resolver, after
    Ori's **separate** approval.
  - Each person's existing Claude Code may be used only for human-reviewed steps: proposing noun types (a human
    accepts or corrects every row), code and docs, and helping a human read deciding instances.
  - Never for gold labels or run-time labelling. These uses are disclosed in the report.
- *Supersedes* the v1/v2 drafts of this session, which proposed a paid LLM API resolver. Ori did not approve paid
  API use.

### D-055 · §6 corpus = Modern; all verbs; data = D-051 package; no BHSA in §6 (2026-11-19) · accepted (Ori)
- *Corpus.* §6 runs on all of Modern: all 27 slices and all genres. Full view primary, curated view secondary,
  per-genre tables.
- *Every verb lemma is classified*, with no frequency cut-off (about 18,600 types). Blank-lemma tokens go through
  the form fallback, and the rest form an UNLEMMATIZED bucket. A sensitivity view covers verbs with ≥ 20 tokens.
- *Non-paper verbs* count as locative when at least one full locative frame is attested (the paper's fn 5
  criterion).
- *Verbs in both structures:* a role-free swap test, plus local roles, plus Efrat's manual review. They are
  characterized by the paper's own criteria.
- *Data.* Efrat's own share (Medieval + 8 Modern slices) is not enough. She uses the D-051 analysis package (all
  corpora, lossless-verified), sent privately by Ori and checked with `hebpack.verify`. It is a data source only;
  §6 work happens in her repo clone.
- *BHSA is not used in §6.* It covers only the Bible, and Modern lemmas are reliable enough (5.3% blank; spelling
  usually shows the binyan). BHSA remains Ori's Mikra validation tool.
- *Answers.* This answers points 2 and 3 of Efrat's Claude Code (EFRAT_SECTION_6.md §11).

### D-056 · Interfaces, releases, transfers and the stage-2 rule (2026-11-19) · accepted (Ori)
- *Interfaces.* I1–I5, fixed now (EFRAT_SECTION_6.md §7):
  - the configuration files;
  - the `hebloc loc` commands (names provisional until R1/R2), with `--source repo|package` giving identical
    output;
  - the tables `instances`, `arguments`, `roles`, `verb_profiles`, `verb_classes`, `swap_candidates`;
  - the gold format;
  - `manifest.json` with methodology, tag, hashes, resolver and source.
- *Releases.* Only Ori pushes.
  - **R1** (early stage 3): lexicon, annotation guideline, deterministic gold sampler, frequent-argument-noun lists.
  - **R2 = tag `s56-v1`** at CHECKPOINT 2: the frozen, Mikra-validated code plus the noun types.
  - Adi and Efrat run only R2.
- *Transfers.*
  - Code and docs by git.
  - Data never by git: outboxes `data/outbox/efrat-s6/` and `data/outbox/adi-s5/` by Drive, OneDrive or USB.
  - Gold delivered as ids + labels only (D-042).
  - Partner code is reviewed and committed by Ori.
- *Cross-checks:* repo input = package input; Efrat's Modern paper-verb rows are byte-identical to stage 2's; Ori
  recomputes at least one delivered unit.
- *Stage 2 (§5).* After Mikra is validated, Ori and Adi divide the remaining corpora **by corpus**, with a
  reasonably **balanced workload**, and work **in parallel**.
  - Workload is compute + 150 test annotations + audits per corpus.
  - **The split is decided at CHECKPOINT 2**, from the time Mikra actually took.
  - Options recorded: (a) Adi = Haskala + Modern, Ori = Hazal + Medieval; (b) Adi = Medieval + Modern, Ori =
    Hazal + Haskala.
  - Adi works in her existing repo clone with an M5-style workflow: detached, resumable `start`, outbox, verified
    merge.
  - Her inventory is Haskala + 9 Modern slices (knesset, medical, literary, haaretz b02, b03, b14, b16, b17, b19).
    Missing slices reach her as verified bundles.
  - Ori merges and computes the official §5 statistics once, centrally (D-040).
  - *Superseded in part by D-079 (2026-11-25):* there is no Ori/Adi split. Ori runs all of §5 stage 2 centrally,
    and Adi has no §5 role. There is no `ADI_SECTION_5.md`, no Adi M5-style §5 workflow and no `data/outbox/adi-s5/`.
    The repo = package cross-check is Ori's own (H1).
- *Efrat's CLAUDE.md branch.* §6 is authorized as staged in EFRAT_SECTION_6.md §9, and her `start` points there.
  Adi's `start` is unchanged until CHECKPOINT 2.
  - *Superseded in part by D-079 (2026-11-25):* Adi's `start` stays the M5 status check permanently. It does not
    change at CHECKPOINT 2.

### D-057 · Release R1 (`s56-r1`): implementation clarifications, provisional status (2026-11-20) · accepted (Ori)
- *Status.* R1 is released as a **provisional infrastructure milestone**: the lexicon, the guideline, the gold sampler
  and the noun lists. It is **not** a validated final identification system. The full list of implementation choices
  (items 1–20) is in [S56_R1.md](S56_R1.md) §8. None of them changes the methodology `S56-v1`.
- *Correction before release* (Ori's quality review, same day):
  - `morph-v2` and `forms-v2`: a form is clean, ambiguous with `~` partners, or dropped;
  - a pre-registered sense screen: כפר.S, גמל.S, שוך.S, זמר.S and טען.S become `~` keys, never deletions;
  - sampler `gold-r1b`: a HOMOGRAPH stratum (capped at 10%, 4 per key) and calibrated design weights;
  - **one authorized redraw** before any annotation: `mikra-r1b-1cd4ee9802` (387 items, B shortfall 13) and
    `modern-r1b-5fbb5e22e7` (400). Both supersede the never-annotated r1 rehearsal samples.
- *Generated forms.* They were measured once on Mikra against BHSA, with a decision rule fixed in advance. The rule
  chose the fallback (F1 0.684 < 0.695), and **Ori kept it**: generated forms only for entries with no Dicta lemma of
  their own, always `~form`.
- *Known identification limits* (S56_R1.md §0.1; BHSA, Mikra):
  - recall 0.657, clean 0.624 (V1: 0.734 / 0.730);
  - clean precision 0.777 (V1: 0.757);
  - lemma-only matches have precision 0.46;
  - two wrong template assignments in paper examples, Genesis 27:40 and Jeremiah 30:17 (Simple counted as
    Intensive);
  - paper references 125 of 219: 23 genuine ones lost, 6 `~` ones gained.
- *Freeze.* `FROZEN_SAMPLES` holds the ids, the item fingerprints and the file hashes. `gold sample` refuses any
  other sample. Recovered instances enter the gold only by the **supplemental sampling procedure** (S56_R1.md §3:
  separate population and sample, own id, two-stratum estimate, Ori's approval).
- *Sense review.* Modern ישב.I stays in its stratum for human sense annotation (guideline §4.15). Nothing is
  excluded automatically.
- *Before R2.* Identification must be improved and validated on the **dev** split of the human gold. Validation is
  read only for the pre-registered choice of variant; test is read once, at the end. No retuning against BHSA.
- *Nouns (option A).* Mikra at ≥ 2 (991 rows); Modern 1,763 (Efrat); the historical lists only after Efrat's Modern
  types are merged.

### D-058 · After R1: Phase B not started; Efrat's Dicta findings are open issues (2026-11-20) · accepted (Ori)
- *State.* R1 is released as tag `s56-r1` (D-057). **Phase B has not started.** It is planned in a fresh Plan Mode
  session and needs Ori's explicit approval.
- *Open issues for Phase B planning* (found by Efrat; details in HANDOFF, stage-3 section):
  - **OI-1:** present-tense (participle) and passive forms may have their own Dicta lemmas, which could split one
    verb in §6;
  - **OI-2:** frequent VERB-tagged items such as יש, אין, אפשר and היי may not be ordinary lexical verbs.
- *How they are handled.*
  - The next session investigates both read-only, on Mikra and Modern.
  - It proposes one consistent, versioned policy shared by §5 and §6, for Ori's decision.
  - Nothing changes silently in S56-v1, R1 or the frozen gold samples. An approved policy enters R2 with its own
    decision. New tokens would go through the supplemental sampling procedure.
- *Efrat.* She is authorized to do her R1 tasks now (EFRAT_SECTION_6.md §9.2), in her existing project,
  independently of these open issues.


### D-059 · Shared policy `vunit-v1` for OI-1 and OI-2, and the Phase B plan with adjustments A1–A7 (2026-11-20) · accepted (Ori)
- *Investigation (read-only, Mikra and Modern).*
  - **OI-1.** In Modern, Dicta lemmatizes the present tense with the participle string: 51% of present-tense
    tokens (1,997,546 of 3,911,073; ראה 102 vs רואה 30,510), against 12% in Mikra. Passives often get a lemma of their
    own, but some nif'als are separate lexemes (נכנס, נשבע, נראה), so shape alone is unsafe.
  - **OI-1, §5 effect.** R1 lists some paper-verb participles (נותן, ממלא) and misses others (מוציא, חושף, מסיר,
    מפנה, מנקה…): at least 96 strings, 81,155 Modern tokens, of which R1 catches 18,273 by form.
  - **OI-2.** יש 418k, אין 239k, היי (Dicta's lemma for היה) 154k + 880k AUX, אפשר 129k, צריך 42k, חייב 27k: about 5–6%
    of Modern VERB tokens. ניתן is R1's passive lemma of נתן.S. The צריך HOMOGRAPH items come from the forms-v2
    self-copy rule (`צרר.S|~form`, 39,625 tokens).
  - AUX tokens: 2.19M in Modern, only 415 with an object + a ב/מ phrase.
- *Policy (P1–P8; full text: Ori's approved plan, summarized in [S56_R2.md](S56_R2.md)).*
  - **P1 unit.** A verb = root + template (the lexicon's unit); never across roots or templates; the raw-lemma
    level is always kept.
  - **P2 automatic links.** Only a same-binyan present participle that is unambiguous, pooled thresholds 20 / 20% /
    50% / 20%. In force only after an audit of 100 links by a fixed hash (≥ 95 correct).
  - **P3 reviewed links.** Passive, middle, ambiguous and inflected links stay separate until a human accepts them.
  - **P4 voice and template.** A function of the lemma (lexicon → map → shape), identical in both modes.
  - **P5 paper-verb variants.** Ori reviews them, and they enter `lexicon-v2` in Phase C (I-1).
  - **P6 function predicates.** Tagged, never excluded from §6's main analysis (all VERB-tagged verbs). One
    sensitivity view drops only structural `function_use` tokens.
  - **P7 rule zero.** Stated precisely (no preposition decides a role, a frame with a PP argument, or which PP is the
    argument). The partitive rule (fn 24, 27) gets a noun-type guard, and its instances never enter the identity test.
  - **P8 test independence.** An exposure register, clean validation and test sets as primary, paper examples and
    screens kept off frozen items, and a once-only final test.
- *Adjustments approved.*
  - **A1–A5** = P1–P8.
  - **A3** adds unit-link proposals to D-054's human-reviewed uses of Claude Code.
  - **A6** = the identification candidates I-1–I-5, each supplement approved separately.
  - **A7.** Efrat reviews the Modern unit links and the 100-link audit, and later annotates the Modern supplement
    (prepared for a coordinated handoff after STOP-B); Ori reviews the historical rows and P5.
- *Exposure found* (documented in `annotation/gold/EXPOSURE.csv`; ids only).
  - 22 Mikra gold items (11 test) are paper examples or were read in R1's reviews before the redraw; 15 more share a
    read verse.
  - 5 Modern items had their metadata viewed in the planning session.
  - Clean sets: Mikra test 174 of 191, validation 86 of 98; Modern test 196 of 198, validation 99 of 101.
- *Unchanged.* S56-v1, R1 (`s56-r1`), the frozen samples, Efrat's R1 tasks, Adi's `start`, every checkpoint.
- *Addendum (recorded 2026-11-21): the pre-registered Phase C rules (A6), restored verbatim.* They were approved with
  this plan on 2026-11-20 but existed only in the plan file, which later planning sessions overwrote. The block below
  is copied byte for byte from that approved plan (session transcript `e80b026e…`, 2026-11-20 13:51 UTC; sha256 of
  the block `05cdf6f7029befd817f9e5b28e1b2cb1a2695cfff0ff31fd54f87121e67f33f0`). Reading notes (no rule changes):
  - "gold" reads as **SILVER** (D-061), so "the gold shows" is "the dev silver shows";
  - "annotated" is the SILVER protocol, by Efrat's Claude Code (D-061, sentence labels), including the I-3 sense
    screen's 15 instances;
  - the supplement size "proposed 120 (30 / 30 / 60)" is fixed per supplement when Ori approves its draw (G3 in
    `docs/STAGES.md`).

> ## Part 4 — Identification before R2 (Phase C; rules fixed now, decided on dev only)
>
> | Id | Candidate | Fixes | Decision rule |
> |---|---|---|---|
> | I-0 | R1 as is | — | baseline |
> | I-1 | P5 `lexicon-v2` | missed present/passive tokens | stratum dev precision in the supplement ≥ 0.80 (D-057's threshold) |
> | I-2 | lemma-only matches on a host that is a morph-v2 form of another template of the same root get a `~<root>.<T>` partner (combined key, never dropped) | lemma-only precision 0.46; Genesis 27:40, Jeremiah 30:17 | among the dev items and paper examples it re-keys, the gold shows R1's key was wrong in ≥ 50% |
> | I-3 | forms-v3: an established self-lemma (≥ 50 tokens, ≥ 3 hosts) counts as foreign | צריך→צרר.S | per key, D-057's sense screen: 15 instances from **outside all samples**; dropped when ≤ 3 are the verb |
> | I-4 | V2 generated forms for clean keys | blank-lemma real verbs (mainly Mikra) | stratum dev precision in the supplement ≥ 0.80 |
> | I-5 | `function_lemma` flag | ניתן inside נתן.S | report only |
>
> **Supplements.**
> - One supplement per corpus for I-1 + I-4 (`<corpus>-s1-<hash>`, S56_R1 §3), stratified by candidate. Proposed size
>   120 (30 / 30 / 60).
> - Ori approves each one with a decision before it is drawn. Its dev split is annotated first.
> - Estimates combine the frozen sample (domain estimation; files unchanged) with the supplement stratum.
>
> **Then:**
> 1. freeze identification;
> 2. develop the resolver on dev and the paper examples;
> 3. choose the variant on clean validation;
> 4. score clean test once (full test secondary);
> 5. the BHSA identification sensitivity run;
> 6. the paper replication;
> 7. the determinism and repo = package checks.
>
> STOP → **CHECKPOINT 2** as defined: tag `s56-v1`, the Ori/Adi split, Adi's workflow, `docs/ADI_SECTION_5.md`.

### D-060 · Phase B (the R2 code): implementation choices (2026-11-20) · accepted (Ori, 2026-11-21, with the STOP-B decisions below)
1. **Modules.** `hebloc.loc.units` (B1), `extract` (B2), `resolve` (B3), `classify` (B4), `report` (B5),
   `score` + `exposure` (B6), schema checks in `manifest.verify` (B7). CLI: `loc units|extract|resolve|classify|swap|stats|score`,
   `loc gold exposure|paper|supplement`.
2. **Extractor.** One row per VERB token, lexicon mode = a pyarrow filter of the all-verbs rows (same rows, same order).
   - `verb_key` keeps the I3 meaning (lexicon key / `lemma:` / `form:`); the D-059 unit is a separate column,
     `unit_id`.
   - Extra columns: `link_status`, `has_clausal_comp`, `has_clausal_subj`, `lone_min_complement`,
     `function_class`, `function_use`, and the argument's head gender / number / definiteness and the R2 antecedent.
3. **Flags.** `partitive_candidate` = `lone_min_complement` on a lexicon verb; the resolver applies the same rule to a
   non-lexicon unit only when that unit has a DO in ≥ 20% of its instances (pre-registered, config). `al_for_b` =
   an על-PP and no ב-PP. `instrument_candidate` = two ב-family PPs.
4. **Voice by shape.** Only an unambiguous hof'al (הושלך, מושלך) is passive by shape. Nif'al, pu'al and hitpa'el
   shapes stay `unknown` until a reviewed link says otherwise.
5. **Resolver.** Every PP is a candidate: two or more typed PPs → AMBIGUOUS (`several_typed_pps`, per P7); no typed
   PP and several untyped ones → the DO-only rule (`do_only_*_multi_pp`).
   - A pronoun is UNCLEAR unless R2 types it by its antecedent (third person only).
   - R1's induced scores come from an all-verbs extraction of the same corpus (min_count 3, min_share 0.5;
     `config/locative_resolver.yaml`, PROPOSED).
6. **Classes.**
   - A k = 2/3 verb with frames of both kinds below k is INSUFFICIENT_EVIDENCE (basis `frames_below_k`, the literal
     §5.5 precedence).
   - The rule of three requires no A, B or AMBIGUOUS instance.
   - `nonlocative_share` = NON_LOCATIVE / (A + B + NON_LOCATIVE).
7. **Identity.** The residual family OTHER is compared by its exact preposition (`OTHER:עם` ≠ `OTHER:תחת`): sharing
   "OTHER" is not "the same preposition".
8. **CSV copies.** Written only up to 1,000,000 rows per file (Modern instances and arguments are Parquet only).
9. **Config files (PROPOSED, for Ori's approval at STOP-B).** `config/function_predicates.yaml` (pending: חייב,
   ניתן, נראה), `config/locative_resolver.yaml`. `config/verb_units.yaml` is generated (`loc units build`, Ori).
10. **Unit-link safeguards** (added after the plan, before any review).
    - Only Hebrew-letter lemmas are linked (Dicta's `##` strings stay their own units).
    - A link needs an attested candidate base (a po'el/polel with none stays its own unit).
    - A function-predicate lemma (listed or pending) is never an AUTOMATIC base: אפשר is both "possible" and the
      pi'el "enable", so מאפשר → אפשר goes to review.
11. **Paper-example dev set.** A verse with several tokens of the entry is `ambiguous_token_in_verse` (the paper
    labels one token), not dev. Result on Mikra: 115 frame-stated references → 50 dev items, 52 not identified by R1,
    8 ambiguous, 5 left out as frozen validation/test tokens.
12. **Unit review size.** It is above the planned ~1,000 rows: 1,893 Efrat rows and 172 Ori rows at n ≥ 20 (951 / 4
    at n ≥ 500). Ori sets the frequency cut at STOP-B, as the plan foresees; rows below it stay separate units.
    *Superseded by D-061:* every proposed row with ≥ 20 tokens is decided automatically (two SILVER passes; a
    disagreement gives no link), so no cut is needed.

*STOP-B decisions (Ori, 2026-11-21).*
1. **Identity:** OTHER is compared by its exact preposition (item 7): accepted.
2. **Function list:** חייב and ניתן are listed (MODAL_IMPERSONAL); נראה is not. Lexical uses stay in every main view
   (P6).
3. **Resolver settings** (`config/locative_resolver.yaml`, now approved and fixed before any silver label exists):
   - variants R0 / R1 / R2;
   - the 38 motion and position verbs; `min_count 3`, `min_share 0.5`;
   - `transitive_min_do_share 0.2`;
   - k = 1 primary, with 2 and 3 as sensitivity runs;
   - `nonlocative_min_examined 20`;
   - the fixed cascade of `resolve.py`.
4. **The unit-review cut** is obsolete (D-061).
5. **Efrat's A7 tasks** are withdrawn and replaced by the D-061 silver steps.
6. **D-060** is accepted.

### D-061 · AI-only SILVER annotation, integrated into S56-v1 (2026-11-21) · accepted (Ori)
- *Why.* Ori: zero manual data work. Claude Code performs all annotation, noun typing, verb linking, linguistic
  checks and audits. Ori and Efrat manage the project and approve project-level decisions only.
  - The basis is Efrat's proposal v2 (`docs/proposals/PROPOSAL_automation_v2.md`, kept verbatim), adapted to the
    actual state: Phase B was already built; the decision is D-061, not D-059; and there are no unit-link tasks for
    Efrat.
- *The principle.* Every AI label is **SILVER** (`label_source = ai`), never human gold.
  - **Reported as:** reliability (κ between two independent first-run passes), agreement with the independent
    references that exist (the paper's frames for Mikra, an upper bound; BHSA identity as a description), and
    abstention.
  - **Never** called accuracy or validated.
  - Protocol: `annotation/S56_SILVER_PROTOCOL.md` (`S56-silver-p1`). Code: `hebloc.loc.silver`, `loc silver …`.
- *Safeguards (Ori, 2026-11-21).*
  - **SG1, isolated workspaces.** Every pass is a headless Claude Code session in a folder outside the repo, holding
    only the blind input of its chunk, the guideline, the protocol and the prompt. The launch uses `--restricted`,
    `--strict-mcp-config`, deny settings and `--permission-prompts none`. A canary preflight must be denied, and the
    session transcript is reduced to an access log (paths only) and checked; a breach discards the chunk.
  - **SG2, freeze and never revise.** A finalized job is frozen (hashes in `FROZEN.json`). Delivered hashes are
    recorded in `annotation/silver/FROZEN_SILVER.json` before any read, and the scorer refuses anything else. The
    protocol is pinned at `s56-r1.1`.
  - **SG3, pre-registered recovery.**
    - Reruns cover only technical failures and format errors, once each.
    - Disagreements go to context expansion, then adjudication; abstention above 30% gets context expansion.
    - Frame κ < 0.6, T5 above 5%, abstention above 30% after recovery, or a second breach → STOP (`QC_STOP.md`), with
      project-level options only.
    - Never human row work, and never rerunning to raise agreement.
- *Who does what.*
  - **Efrat's Claude Code** annotates all sentence silver (Modern and Mikra, every split, dev first), the paper anchor
    and the 15 worked examples (compliance only), and the Modern noun types. Her pass A proposals are reused (D-f).
  - **Ori's Claude Code** (the developer) never annotates sentences. It makes the Mikra and historical noun types, the
    unit links (all P3 rows), the P5 variant evidence and the 100-link AI audit, each by the same isolated two-pass
    protocol. Noun types and the unit map are frozen before any dev silver is read.
- *Decisions D-a … D-m (Ori, G0).*
  - D-a: D-061.
  - D-b: Efrat's Claude annotates the sentences.
  - D-c: SG1 isolation.
  - D-d: Ori's Claude types Mikra and historical nouns.
  - D-e: the four noun conventions (collectives ANIMATE; institutions with a seat LOCATION; time / event / quantity /
    partitive heads UNCLEAR; transferable abstract content LOCATUM).
  - D-f: reuse Efrat's pass A.
  - D-g: abstained items are left out of the primary metrics, with an `agreed_only` sensitivity set.
  - D-h: STOP thresholds κ 0.6, abstention 30%, worked examples 15/15.
  - D-i: the same model (`opus`) for every pass.
  - D-j: a unit-link disagreement gives no link.
  - D-k: the 100-link audit is an AI audit, ≥ 95 / 100.
  - D-l: the anchor = the single-token paper examples outside the frozen validation/test sets and the guideline
    examples (an upper bound).
  - D-m: report wording "agreement with silver".
- *What it amends (and nothing else).*
  - **D-054:** Claude Code may make SILVER labels, noun types, unit links and audits under the protocol. The bans on
    run-time labelling, paid APIs and calling AI labels gold stay.
  - **D-055:** §6 candidate review by Efrat's Claude Code (silver, with evidence).
  - **D-056 / EFRAT_SECTION_6 §5.8:** the annotator is Efrat's Claude Code; the 60 agreement items become the fixed κ
    subset.
  - **D-057:**
    - #7: κ = pass A vs pass B;
    - #8: "never opens test labels" applies to the developer;
    - #10: automated review mode with a QC record;
    - #18: identification is developed on dev silver;
    - #20: ישב.I is labelled by the silver annotator.
  - **D-059:** P2's audit becomes an AI audit; P3 and P5 are automated; A3 and A7 are withdrawn.
- *Unchanged.*
  - S56-v1's objectives and methodology;
  - R1 and the frozen samples (byte-identical);
  - the Phase B code;
  - the stage order;
  - the roles (Ori leads §5, Efrat §6 on Modern, Adi stage 2);
  - every STOP rule and checkpoint;
  - corpus immutability;
  - no paid API;
  - only Ori edits `config/` and pushes.
- *Privacy.* Everything that quotes corpus text or holds labels stays under `data/` or outside the repo (gitignored,
  tested). In git: the protocol, the prompts, the worked examples, the anchor ids (no frames) and
  `FROZEN_SILVER.json`. The paper-example frame key stays out of git until the anchor silver is delivered.
- *G1 noun rules (Ori, 2026-11-21: "resolve conservatively, ensuring uncertainty is preserved").*
  1. **Passes disagree, or a confidence is low:** the noun is merged as **UNCLEAR** with
     `silver_status = abstained`. Both answers are kept in `note`.
     - Merging it (instead of leaving it untyped) keeps the uncertainty explicit, so R1's induced score never
       overrides it.
  2. **A lemma typed differently in two corpora** (one type per lemma in `config/noun_types.yaml`): it becomes
     **UNCLEAR** with `silver_status = cross_corpus_conflict`, and every corpus's type is recorded in `note`.
     - Merge order never decides.
     - `loc nouns merge --automated` lists these conflicts.
- *Known limits (for the report, §8–§9).*
  - There is no independent human gold, so §5/§6 scores are agreement with silver.
  - The annotator and the developer are both Claude models, so shared blind spots are likely and cannot be measured.
  - The anchor is Mikra-only and prototypical, an upper bound; Modern has no external anchor.
  - Agreement between passes is reliability, not validity.
- *Clarification (2026-11-21, P0; no new decision, no methodology change).*
  - **One ordered workflow:** [STAGES.md](STAGES.md) orders every remaining §5 and §6 stage, with prerequisites,
    completion checks, handoffs and gates. `start` and `end-of-session` (CONTINUE / SEND TO PARTNER / WAIT) are
    defined there.
  - **Efrat's pull rule:** "Efrat does not pull" (protocol §6) means that the pinned files never change on her
    computer. A pull whose incoming change leaves `annotation/`, `config/`, `src/`, `pyproject.toml` and `uv.lock`
    unchanged is documentation only and is allowed; a release she must take (`s56-r1.2` for a supplement,
    `s56-v1`) is announced in STAGES.md §6 and taken by `git merge --ff-only <tag>`.
  - **P5 (`lexicon-v2`):** Ori approves the AI variant evidence at the file level (G4), never row by row.

### D-062 · Noun lists and silver jobs: one item per lemma (the duplicate-noun-ID fix) (2026-11-21) · accepted (Ori, plan P1)
- *The defect* (found by a read-only audit during O1; confirmed on the data).
  - `loc nouns list` (`nouns-r1`) wrote one row per (lemma, upos).
  - The silver noun job uses the lemma alone as the item id, and the noun types, the merge and the resolver are keyed by
    lemma alone.
  - A lemma that Dicta tags both NOUN and PROPN therefore became two items with the same id:
    - Mikra: 991 rows, 964 lemmas, 27 duplicates;
    - Modern: 1,763 rows, 1,734 lemmas, 29 duplicates.
  - **Effects:** a chunk showed the lemma twice, each copy with part of its evidence; "last row wins" kept one answer;
    `pass_state`, `finalize` and the QC counts were wrong; the final file would have listed the lemma twice.
  - No silver job had been frozen, delivered or merged.
- *O1 was stopped safely.* The stop came at a chunk boundary, after c07 was collected.
  - `noun-mikra` (pass A, c00–c07, 780 labels; not frozen) is kept byte-identical.
  - Its labels are never used: the new job runs fresh passes A and B.
- *The fix (the minimum).*
  1. **`nouns-r2` lists: one row per lemma.**
     - The counts are summed over NOUN and PROPN, and `verbs` is the exact union.
     - `upos` lists the tags (e.g. `NOUN|PROPN`); `nouns.parquet` gets `upos_breakdown`.
     - The cut applies to the lemma. This is what D-057 already states ("every lemma with ≥ 2 argument tokens").
     - New folders `<corpus>-nouns-r2-826929982d`. The `nouns-r1` folders are kept but superseded for typing.
     - Mikra r2: 979 lemmas. These are the 964 r1 lemmas, plus 15 that now pass `min_n = 2` (e.g. NOUN 1 + PROPN 1).
       For all 1,751 lemmas, the counts equal the summed r1 rows.
     - Modern r2: 1,668 lemmas (85% coverage cut), `nouns_to_label.csv` sha256 `155e9b55…d4f` (STAGES.md §6).
       - It is shorter than r1 (1,763 rows / 1,734 lemmas): summed evidence reaches the coverage cut with fewer
         lemmas.
       - 878 of the 1,668 lemmas carry both tags. In r1 most of their PROPN evidence fell below the cut, unseen.
       - For both lists, in every lemma `n` = the sum of its `upos_breakdown`.
  2. **Unique ids in every silver job.**
     - `create_job` refuses item ids that are not unique (every task).
     - `step`, `finalize`, `import-pass`, the workspace builder and `deliver` refuse a job made before the fix that has
       duplicate ids. `status` still reads it, and it is never deleted or changed.
     - `loc nouns merge` (and `--automated`) refuses a file that lists a lemma twice. So a pre-fix noun job can be
       received (hashes recorded) but never merged.
  3. **Versioned noun job ids:** `noun-<corpus>-r2`, read from the list's `manifest.json` (required). A corrected job
     never collides with an earlier one. Protocol §9's example name `noun-modern` is illustrative; the CLI prints the
     id.
  4. **`import-pass` (Efrat's earlier Modern proposals, made on the r1 list):** a lemma with more than one proposal row
     is not imported (`dropped_duplicate`).
     - It stays missing, so `step` labels it in an isolated pass A with the merged evidence. It is never resolved by row
       order.
     - Lemmas new in r2 are labelled the same way.
     - Pass B never sees pass A (unchanged).
- *Release `s56-r1.2` = this fix.*
  - `annotation/` (protocol, prompts, guideline, worked examples, anchor ids) and `config/` are byte-identical to
    `s56-r1.1`.
  - The sentence, anchor and worked paths behave identically; their item ids are unique, so the new guard never fires.
  - Efrat takes it by `git merge --ff-only s56-r1.2` (the announced-release rule of D-061's clarification).
  - **The supplement release of G3 is renamed `s56-r1.3`.**
- *Unchanged.*
  - S56-v1 and D-053 … D-061 (the noun rules of G1 included);
  - the frozen samples;
  - R1's lexicon, guideline and r1 lists (kept on disk);
  - every frozen job;
  - the unit, audit and variant inputs (their ids are unique: 2,065 / 100 / 160);
  - the stage order.
- *Next (each on Ori's go):* O1 restarts with `noun-mikra-r2`; Efrat redoes E3 with `noun-modern-r2` (STAGES.md §6).

### D-063 · SILVER: a launch refused by the usage limit is an outage, not an attempt (2026-11-22) · accepted (Ori, O2 STOP decision)
- *What happened (O2, job `unit`).*
  - The Claude Code session limit was reached during pass A.
  - Chunks c34–c41 (365 of 2,065 items) were launched twice (attempts a1 and a2, about 30 s apart). Each session was
    refused by the client before doing anything:
    - its only assistant entry is synthetic, "You've hit your session limit · resets 9pm (Asia/Jerusalem)", with
      `isApiErrorMessage`, `error = rate_limit`;
    - about 0.5 s; **0 tool calls, 0 violations**.
  - `collect` files every chunk without a canary preflight as a `breach`. So the two refusals used up
    `MAX_TECH_ATTEMPTS` and raised the SG3 STOP ("365 items … after 2 isolated attempts").
  - Nothing was read in any refused session.
  - The job's other chunks (c00–c33, 1,700 items) are clean, and the jobs `audit` and `variant` were already frozen.
- *Decision (Ori chose "limit ≠ attempt").*
  - **An outage** is a session that the client refuses before doing anything. That means a synthetic API-error
    assistant entry with an error code in `OUTAGE_ERRORS` (`rate_limit`), no tool call at all, no output file, and
    `is_error`. It is not an SG3 attempt:
    - it is kept on file (`access.json` status `outage`) and nothing from it is used;
    - it does not count toward `MAX_TECH_ATTEMPTS`;
    - `step` launches no further chunk in that step and returns **WAIT** (CLI exit code 3; STOP stays 1).
  - Any session that made even one tool call is classified exactly as before. So a real breach (a canary read, an
    access outside the workspace, a forbidden tool) is never an outage, and other errors stay technical failures.
  - **Chunks recorded before this decision:** `loc silver reclassify-outages <job>` (open jobs only).
    - It adds `OUTAGE.json` next to the untouched `access.json`. It does so only when the chunk has no tool call and
      no violation, the transcript's sha256 equals the recorded one, and the transcript is a refusal as above.
    - A changed transcript is refused; a missing one is skipped.
    - If no item is then over its attempt limit, the job's `QC_STOP.md` is kept, renamed
      `QC_STOP.superseded-D-063-<n>.md`.
- *Unchanged:* the protocol, prompts and guideline (`annotation/` is byte-identical); every label rule; QC
  thresholds; recovery for real failures; frozen jobs.
- *Release:* code only (`src/hebloc/loc/silver.py`, `src/hebloc/cli.py`, tests). Efrat runs `s56-r1.2` code and has
  the same exposure. Whether and how it is released to her is decided by Ori separately. → Released to her as tag
  `s56-r1.2.1` (D-064).

### D-064 · Sync: D-063 released to Efrat as `s56-r1.2.1`; `FROZEN_SILVER.json` is not a pinned file (2026-11-22) · accepted (Ori, P2 plan)
- *Problem 1.* D-063 (outages) existed only in local commit `83aade8`. Efrat's E5/E6 jobs run `s56-r1.2` code, so a
  usage-limit refusal there would still be filed as a breach and raise a false SG3 STOP.
- *Problem 2.* Stage R commits Ori's SG2 record `annotation/silver/FROZEN_SILVER.json` (commits `f5b045c`,
  `055ed29`). Three checks treated all of `annotation/` as pinned:
  - Efrat's pull rule (STAGES.md §1 step 2);
  - the G3 check (`git diff --quiet s56-r1.1 s56-r1.3 -- annotation/`);
  - the ES check (`git diff --quiet s56-r1.1 HEAD -- annotation/`).

  Once pushed, every later docs update would look like a release to her, and G3 / ES would fail for good.
- *Why not move the file.* The pinned protocol (`annotation/S56_SILVER_PROTOCOL.md`), `.gitignore` and
  `tests/test_repo_hygiene.py` name `annotation/silver/FROZEN_SILVER.json` as the committed record. Moving it would
  contradict a pinned file. The defect is in the checks. No silver job reads the file: only Ori's `receive`,
  `frozen_file_ok` and `score` do.
- *Decision.*
  - **Pinned files** = `annotation/ config/ src/ pyproject.toml uv.lock` **except** `annotation/silver/FROZEN_SILVER.json`.
    The pathspec is `':(exclude)annotation/silver/FROZEN_SILVER.json'`. It is added to the pull rule, the G3 check and the
    ES check (STAGES.md §0, §1, §3, §4; EFRAT_SECTION_6 §9.2 steps 4 and 9).
  - **Tag `s56-r1.2.1`** (annotated) on the P2 docs commit, which contains `83aade8`. A patch on `s56-r1.2`;
    `s56-r1.3` stays reserved for the supplement. The tag carries the corrected pull rule, so Efrat's fast-forward
    also brings it.
  - **Bootstrap.** Efrat's old rule sees `src/` changed, so she does not pull. She reads the §6 announcement from
    origin and takes the tag (stage ED) at the start of a session, never while a `step` is running. Announced checks:
    `merge-base --is-ancestor s56-r1.2 HEAD`; `annotation/` + `config/` equal to `s56-r1.1` (with the exclusion);
    `pyproject.toml` + `uv.lock` equal to `s56-r1.2`; `uv sync`; tests.
  - A job started on `s56-r1.2` and finished on `s56-r1.2.1` stays valid. `FROZEN.json` / `DELIVERY.json` record
    the git state only at freeze and deliver; `receive` does not check it; and no label rule changed.
- *Unchanged:* the protocol, prompts, guideline, worked examples, anchor ids and `config/` (byte-identical to
  `s56-r1.1`); `pyproject.toml` / `uv.lock` (= `s56-r1.2`); every frozen job and delivery; the bytes of
  `FROZEN_SILVER.json`; no history rewrite; tags `s56-r1` … `s56-r1.2`.
- *Known consequence (no action).* Once O3's `config/` commit is pushed, Efrat's documentation-only pulls stop until
  the next announced tag. Announcements still reach her from origin (STAGES.md §9 B5).
### D-065 · C0: the Phase C build (identification candidates, supplement jobs, the new SILVER jobs) (2026-11-22) · accepted (Ori, C0 plan)
- *Scope.* Stage C0 (STAGES.md §3): code and pre-registration only. In C0:
  - no silver was read, drawn or run;
  - `config/` and the pinned protocol files are unchanged;
  - nothing was committed without Ori's approval.
- *Three decisions (Ori, in the C0 planning session).*
  1. **Pinning by exact file list.** New SILVER material goes in new paths: `annotation/silver/r2/` holds the addendum
     `PROTOCOL_R2.md` and the prompt `template_pass.md`. Nothing is added to `annotation/silver/prompts/`, so the
     `FROZEN.json` prompt record of every earlier job stays identical.
     - The G3 and ES checks compare exactly the pinned files with `s56-r1.1`:
       `git diff --quiet s56-r1.1 <ref> -- annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv`.
     - Additions and Ori's registers (`FROZEN_SILVER.json`, `annotation/gold/*`) are not pinned. This is the same
       reasoning as D-064.
     - The pull rule's PINNED pathspec (STAGES.md §0) is unchanged: it stays conservative (Efrat takes tags).
  2. **The class / identity audits (EFRAT §5.5, §5.6) are run by Efrat's Claude Code.** D-061 is unchanged: the
     developer never annotates sentences.
     - Ori draws the ids (`loc draw audit`) and sends the draw folder (ids only). Efrat builds the job from her
       package.
     - The pipeline outcomes stay in Ori's local `audit_key.csv`.
     - New Efrat stage **EA**: Mikra after G6, all corpora at O5.
  3. **Sample sizes, pre-registered now:**
     - §6 candidate review: ≤ 5 instances per pool (A / B), ≤ 100 candidates by token count;
     - template proxy: 200 lemmas with ≥ 20 tokens, proportional by proxy value with a minimum of 20 per value;
     - class / identity audit: every differing PRIMARY verb's existing `deciding_ids` (≤ 5 per outcome) and
       `identity_ids` (≤ 3 + 3);
     - I-3 screen: 15 per key (already pre-registered).
- *Implementation choices (C0).*
  - **Identification candidates** (`hebloc.loc.ident`, `loc ident build --candidate …`).
    - A candidate is a folder `data/loc/ident/<id>/` with its own lexicon and forms files, `changes.csv` and a
      manifest. It never touches `config/`.
    - R1 stays the default everywhere. A candidate is used only by `--ident <folder>` (extract, resolve, classify,
      stats, gold supplement).
    - **I-2:** `forms.lemma_partners`. A token matched by LEMMA ONLY on a host that is a morph-v2 form of another
      template of the same root gets `~<root>.<T>`, unless that verb is already a member. Simple shapes are taken
      without the hollow nif'al infinitive, as for the `~<root>.S` partner. Identify Python = SQL.
    - **I-3:** `established_self_foreign`, rule version `forms-v3`. The self-copy exemption no longer covers an
      established lemma.
    - **I-4:** generated policy `clean_keys`. V2 generated forms are added for entries WITH an own lemma, only on
      clean hosts (no partner), without `~form`. Entries without an own lemma keep R1's `~form` treatment.
    - **I-1:** the draft `lexicon-v2`.
      - It applies the P5 evidence rows whose two passes agree; `undecided` rows are not applied.
      - An invalid draft (e.g. one lemma in two entries without a flag) is refused, never fixed: that is Ori's G4
        decision.
      - Built at C1, not in C0.
    - **I-5:** report only. `report-<variant>/function_lemma.csv` and a `function_lemma` coverage row.
  - **Supplement** (`score.supplement`, S56_R1 §3 brought in line with the D-059 addendum).
    - Strata: candidate (new lemma match = I-1, new form match = I-4, both = I-1+I-4) × gold stratum.
    - Caps: gold-r1b (8 per key; HOMOGRAPH 4 per key and ≤ 10% of the size).
    - `pi` / `weight_ht` / calibrated `weight`; `items_sha256`.
    - The ordinal `--ordinal` (announced at G3; never reused). Id `<corpus>-s<n>-<hash>`.
    - Registry `gold.FROZEN_SUPPLEMENTS` (empty until G3). A second draw must match it (`items_match`).
  - **Supplement SILVER jobs never collide.**
    - Job id `sentence-<supplement id>-<split>`; file `<supplement id>_<split>_silver.csv`.
    - A job is made only from a registered supplement.
    - `receive` refuses to overwrite a placed file with different content.
    - `score.load_gold` reads the registered supplements' files too (rows keep `sample_id`: two strata of one
      design).
    - The frozen-sample jobs are unchanged (id, file name, `FROZEN.json` prompt record; tested).
  - **New SILVER jobs** (`annotation/silver/r2/PROTOCOL_R2.md`).
    - `instances` (`--purpose screen|review|audit --ids <draw>`) uses the pinned sentence prompt, guideline,
      decisions and QC unchanged. A non-lexicon verb is shown as `lemma:<lemma>` with a plain entry text.
    - `template` (`--ids <template draw>`, prompt `r2/template_pass.md`): A ∥ B; agree with no `low` → the label,
      else `unclear`; κ reported, no STOP (as for nouns).
    - `FROZEN.json` of these jobs also records the r2 hashes.
  - **Draws** (`hebloc.loc.draws`, `loc draw screen|review|template|audit`): deterministic, independent of the
    source, `items_sha256`.
    - **screen:** drawn only with `--approval` at G3. It excludes every sentence holding a frozen or supplement item,
      an anchor item, a paper-example verse or an R1 screen reading.
    - **review:** non-lexicon units only (§6 asks for verbs beyond the paper's).
    - **audit:** `audit_key.csv` stays local.
  - **Exposure register:** covers registered supplements and the I-3 screen draws (their silver is read at C1).
- *Checks (C0).*
  - Full tests pass.
  - The R1 path is byte-identical: Mikra lexicon extract `mikra-lexicon-125c4d20d9` before and after = 12,045
    instances and 15,593 arguments, the same rows.
  - The pinned files equal `s56-r1.1`; `config/` is unchanged.
- *Dry runs* (counts only; scratch folders, not `data/`).
  - **I-2:** 4,847 entry × host partners. On Mikra it re-keys 2,571 of the 3,165 lemma-only tokens; all of them were
    lemma-only in R1.
  - **I-3:** 18 entry × host changes (13 removed, 5 zone changes), e.g. צריך leaves צרר.S. On Mikra, 29 tokens leave
    and 33 change key.
  - **I-4:** 3,463 added hosts. On Mikra, +1,287 tokens (92 keys) and 318 keys changed.
  - **Draw smoke runs on the Phase B Mikra outputs:**
    - review: 456 ids / 100 candidates;
    - template: 200 lemmas;
    - audit: 418 ids / 294 keys. It is broad because "differs from the paper" includes non-A/B classes of paper
      verbs; it is pre-registered as such.
- *Unchanged:*
  - S56-v1 and D-053 … D-064;
  - the protocol, prompts, guideline, worked examples and anchor ids;
  - `config/` and the frozen samples;
  - every frozen job and delivery;
  - the stage order (C0 → G2 → C1 …).

### D-066 · SILVER: QC STOP T5 on `sentence-modern-validation` accepted with stated reliability (SG3 option 1) (2026-11-23) · accepted (Ori, E5 STOP decision)
- *What happened (Efrat, stage E5).*
  - Job `sentence-modern-validation` (101 items) stopped at finalize with **T5: 9/101 items (8.9%) failed the
    format/consistency check after their one rerun (> 5%)**. `QC_STOP.md` 2026-11-22T15:08:15Z.
  - Pass A: 22 items invalid in attempt a1, 9 still invalid after the rerun a2 → `abstained` (`qc_format`). Pass B:
    3 invalid in a1, 0 after the rerun. 0 missing items in either pass.
  - Diagnostic delivery (M6): `data/efrat-s6-stop-20261123T072020Z-1-001/efrat-s6-stop/`. Read by Ori's Claude Code:
    `QC_STOP.md`, `qc.json`, `DIAGNOSTIC.json` only (aggregate counts; no row label).
- *Reliability, stated (from `qc.json`).*
  - First-run κ A vs B (92 pairs): frame **0.938** [0.875, 0.985]; locative 0.903 [0.824, 0.967]; is_target_verb 1.0.
  - On the 13 agreement items: frame 1.0, locative 0.873 [0.618, 1.0], is_target_verb 1.0.
  - Statuses: `agreed` 80, `agreed_ctx` 8, `adjudicated` 4, `abstained` 9 (all 9 are the `qc_format` items).
    Abstention share 10.9% (≤ 30%). 0 breaches (A, B, A2, B2, C, A3, B3). T4 and the abstention rule are not hit.
- *Cause (inferred from the dev silver; NOT verified on the validation rows).*
  - The pinned prompt `annotation/silver/prompts/sentence_pass.md` and the checker (`hebloc.loc.silver.validate`,
    `consistency_problems`) contradict each other in two places:
    1. The prompt allows `none` for `locatum` / `location`. A non-locative item written `locatum = none`,
       `location = none` fails the checker's rule "locatum and location are the same argument".
    2. The prompt says that with `is_target_verb = N` every other label column stays empty, `confidence` included.
       The checker requires `confidence` ∈ {high, medium, low}.
  - Evidence (dev silver, readable since G2; only the checker messages and the failing rows' `is_target_verb`,
    `frame`, `locatum`, `location`, `confidence` were read): all 29 first-attempt failures in `sentence-modern-dev`
    and `sentence-mikra-dev` are these two patterns: 15 × `NON_LOCATIVE` with `none`/`none`, 14 × `is_target_verb = N`
    with an empty `confidence`. In dev every rerun cleared them (0 `qc_format`).
  - The validation failure reasons (`FAILURE_REASONS_CONTAINS_VALIDATION_LABELS.json`) were **not opened**. So for the
    9 validation items the cause is the most likely explanation, not a verified one.
- *Options assessed (SG3, `S56_SILVER_PROTOCOL.md` §5).*
  1. Accept with stated reliability: **chosen**.
  2. `agreed`-only primary: drops 21 items instead of 9 and does not address the cause; already reported as the
     automatic `agreed_only` sensitivity set.
  3. Protocol revision: **closed**. This split is already annotated, and the protocol, prompts and guideline are
     pinned for validation and test once any dev silver has been read (protocol §6; dev silver read at G2).
  4. Drop the split: not justified (κ high, 0 breaches).
- *Decision.*
  - Efrat finalizes the job unchanged:
    `uv run python -m hebloc loc silver finalize sentence-modern-validation --accept-stop D-066`.
    `FROZEN.json` records `"accepted_stop": "D-066"`. No rerun, no relabelling, no step after the STOP, no edit of any
    row, pass or attempt; `QC_STOP.md` and every attempt stay on file.
  - **Scoring (code as built, unchanged):** the 9 `qc_format` items are `abstained`, so they are left out of the frame
    metrics and counted (`abstained_excluded`). The `agreed_only` sensitivity set is reported.
- *Reliability limitations (reported with every validation figure for Modern).*
  - 9/101 items (8.9%) have no two-pass frame label. If the cause is as inferred, they are non-locative or
    non-target items, so the excluded set is not random with respect to class.
  - The 9 rows carry pass B's single-pass answer. The scorer's identification precision uses `is_target_verb` from all
    rows, abstained included, so for these 9 items identification rests on one unreplicated pass.
  - The cause on the validation rows is inferred, not verified.
  - Every figure is agreement with SILVER labels (D-061), never accuracy.
- *Validation-exposure safeguards.*
  - Ori's Claude Code read no validation row label. The file `FAILURE_REASONS_CONTAINS_VALIDATION_LABELS.json` is kept
    unread in the diagnostic folder (never deleted, never opened before G5).
  - When delivery 3 (E5) arrives, stage R records its hashes in `FROZEN_SILVER.json` before any read, and checks
    that `sentence-modern-validation`'s `FROZEN.json` has `accepted_stop = "D-066"` and that every other job either carries no
    accepted STOP or one that names its own recorded decision. Any difference → STOP.
  - Validation labels are first read at G5 (`loc score --choose`, once, ledger), as before. This decision changes
    nothing about when or how validation is read.
- *Forward.* The prompt/checker mismatch stays in force for Mikra validation and both test splits, which are not yet
  annotated (option 3 is closed for them too). If any of them stops on T5 (or any other rule), Efrat sends M6 and
  waits; each STOP gets its own decision. This decision does not pre-accept any other split.
- *Unchanged:* the protocol, prompts, guideline, worked examples, anchor ids; `src/` (no code change); `config/`; the
  QC thresholds; every frozen job and delivery; the stage order (E5 continues with Mikra validation, then delivery 3).

### D-067 · C1: the identification candidates on the dev silver (I-2 not adopted; I-1 / I-4 → supplement and I-3 → sense screen at G3) and two fixes to the C0 code (2026-11-23) · accepted (Ori: C1 plan + two in-session choices)
- *Scope.* Stage C1 (STAGES.md §3), after G2. The pre-registered rules (D-059 addendum) were applied as written to the
  frozen samples' **dev** items (Mikra 98, Modern 101) and the 50 dev paper examples.
  - Read: the dev SILVER only (`mikra_dev_silver.csv` `a62809f4…eb5c`, `modern_dev_silver.csv` `b120c2b6…eaab`, both
    = `FROZEN_SILVER.json`, through `score.load_gold`).
  - No validation or test label was read. Nothing was drawn. `config/`, the frozen samples, every frozen job and the
    pinned protocol files are unchanged.
- *Two fixes to the C0 code (local commits `78d4a7e`, `f946d2a`; Ori approved each commit in the session).*
  1. **The I-1 draft applied nothing (a C0 defect).** The variant job writes the BASE chosen among the row's
     candidates (`נתן`), but `lexicon_v2_draft` expected a lexicon id (`נתן.S`). All 98 agreed rows were skipped as
     `unknown_entry`, silently.
     - Ori's choice ("exact map"): the base is mapped through the frozen `config/verb_units.yaml`
       (sha256 `37837aab…1c0b`). The `paper_entries` of that lemma's candidate with that base gives the lexicon id.
       - Exactly one id → applied: 87 rows (68 `dicta_lemma`, 19 `shared_lemma`).
       - No paper id on that base → not applied: 6 rows (יושב→ישב, מוסר→מסר, מוצא→מצא, מורד→מרד, נוסח→ניסח,
         פונה→פנה).
       - Several ids → not applied: 5 rows (וישלח / ושלח / שלחנו / ששלח → שלח.S + שלח.I; שחטו → the two שחט.S).
       - 38 `exclude` rows add nothing (as before); 24 rows are `undecided` (the passes disagree).
     - The defective folders `I-1-b93a081a17` and `I-1+I-4-48bdfd6750` are kept with `SUPERSEDED.txt`, never used.
  2. **`loc ident dev`** (new, `hebloc.loc.ident.dev_effects`): R1 vs a candidate on each dev item, using the same
     identification function with two indexes. It reads only `split == dev` items and `status == dev` paper
     examples. Its self-check first refused the 25 Modern `NONPAPER` items (key `lemma:<lemma>`, which has no R1
     lexicon key by design). Fixed: for them R1 = empty, and a candidate key counts as `added`.
- *Candidates built* (`data/loc/ident/`, from the clean tree; never the config):

  | Candidate | Folder | Entry × host changes |
  |---|---|---|
  | I-2 | `I-2-d6bebab4e4` | 4,847 lemma partners (= the C0 dry run) |
  | I-3 | `I-3-506d93726d` | 18 (13 removed, 5 zone changes; 13 entries) (= C0) |
  | I-4 | `I-4-be620958c0` | 3,463 added hosts (= C0) |
  | I-1 | `I-1-e08d8a56f7` | 323 (176 added, 103 removed, 44 zone changes); evidence `d0001abe…58d8` |
  | I-1+I-4 | `I-1+I-4-fc200448c2` | 3,870 (the supplement candidate) |

- *I-0 (R1, the baseline), on dev, SILVER `is_target_verb`:*
  - **Mikra:** Y 74 / 98 (75.5%).
    - By match: both 51 / 59, lemma-only 15 / 25, form-only 8 / 14.
    - By stratum: A 21 / 28, A/B 24 / 28, B 18 / 25, HOMOGRAPH 4 / 10, MIXED 7 / 7.
  - **Modern:** Y 84 / 101.
    - Lexicon items 61 / 76: both 56 / 61, lemma-only 2 / 9, form-only 3 / 6.
    - NONPAPER 23 / 25.
  - Paper examples: R1 has the paper's verb in all 50 dev paper examples.
- *I-2 (rule: among the dev items and paper examples it re-keys, the dev silver shows R1's key was wrong in ≥ 50%).*
  - It re-keys 28 items: Mikra 20, Modern 3, paper examples 5. All 28 are labelled (none abstained); every one is a
    lemma-only match.
  - R1's key was wrong (`is_target_verb = N`) in **9 / 28 = 32.1%**: Mikra 6 / 20, Modern 3 / 3, paper 0 / 5.
  - Stated readings (Ori, plan): abstentions are left out and counted (there are none here, so both bounds are 32.1%);
    without the paper examples the share is 9 / 23 = 39.1%.
  - **Decision: I-2 is NOT adopted** (32.1% < 50%). R1's lemma-only keys stay. The code stays, unused.
- *I-3 (rule: per key, the sense screen; the change applies when ≤ 3 of 15 are the verb).*
  - Dev effects (descriptive only):
    - MO0252 (`צרר.S|~form`, host צריך) is dropped; the silver says it is not the verb.
    - MI0037 (`נשא.S`, host אשא) is re-keyed to `נשא.S|~אשא|~השאיר`; the silver says it is the verb.
  - **Decision: undecidable on dev → the sense screen at G3.** Per corpus, 15 instances per key from outside every
    sample (`loc draw screen --ident data/loc/ident/I-3-506d93726d`).
- *I-1 and I-4 (rule: stratum dev precision in the supplement ≥ 0.80).* The frozen samples were drawn by R1, so they
  cannot measure new tokens. Descriptive dev effects:
  - I-4: Mikra MI0097 (`שלח.S` → `שלח.I|שלח.S`) and MI0105 (`כרת.S` → `כרת.C|כרת.S`), both silver Y; two paper examples
    re-keyed (R1 right).
  - I-1: Mikra MI0345 (`פלט.I|~form|~פלט.S`, HOMOGRAPH) is **dropped, and the silver says it is the verb**, a loss
    that G4 must see. Modern MO0373 (NONPAPER, lemma מעמיס) gains `עמס.S`; silver Y.
  - **Decision: → the supplement at G3** (one per corpus, from `I-1+I-4-fc200448c2`).
  - Supplement population (full view, R1 not identifying, counts only; scratch script = `score.supplement`'s SQL,
    no selection):
    - Mikra: I-4 1,188 tokens (A 641, A/B 425, MIXED 90, B 23, …); I-1 68 (HOMOGRAPH 39, A 21, A/B 5, …);
      I-1+I-4 146 (A 109, HOMOGRAPH 28, …).
    - Modern: I-4 102,889 tokens (A 86,285, A/B 11,861, B 2,522, MH 1,120, MIXED 610, HOMOGRAPH 491); I-1 3,537
      (HOMOGRAPH 1,668, A/B 1,152, A 658, …); I-1+I-4 21,779 (A 8,633, A/B 6,932, HOMOGRAPH 5,836, MH 378).
    - The `OTHER` stratum is never drawn (as in the code). Every candidate stratum is populated in both corpora, so
      a 120-item supplement can fill all three candidates. Counts: `data/loc/ident/C1_supplement_population.json`.
- *I-5 (report only).* On the R1 Mikra extract `mikra-lexicon-125c4d20d9` (R0 report): 59 lexicon tokens (0.49%) have a
  function-predicate lemma (ניתן under נתן.S 56, צריך 2, היי 1). Modern is reported with the full Modern run.
- *Proposal for G3 (Ori decides; nothing is drawn before):*
  - the supplement `<corpus>-s1-<hash>` for Mikra and Modern from `I-1+I-4-fc200448c2`, ordinal 1, size 120 (the
    D-059 proposal, 30 / 30 / 60 by the 1 : 1 : 2 split), each with its own decision id;
  - the I-3 screen for Mikra and Modern with its decision id.

  Both are pushed with tag `s56-r1.3` and announced to Efrat (ES).
- *Checks.*
  - 326 tests passed at `78d4a7e` and the 45 R2 tests at `f946d2a`; `loc verify` OK on all 14 new folders.
  - The R1 Mikra lexicon extract is unchanged (`mikra-lexicon-125c4d20d9`: 12,045 instances, 15,593 arguments).
  - `config/` is unchanged, and the pinned protocol files equal `s56-r1.1`.
- *Unchanged:* the D-059 rules; S56-v1; `config/`; the frozen samples and silver jobs; the stage order (C1 → G3 → ES →
  R → C1 completes the I-1 / I-3 / I-4 decisions → G4).

### D-068 · G3: the Mikra supplement `mikra-s1-e134ad4c7e` (2026-11-23) · accepted (Ori, G3)
- *Approved draw.* `loc gold supplement --corpus mikra --ident data/loc/ident/I-1+I-4-fc200448c2 --ordinal 1 --size 120
  --approval D-068`, from the clean tree `2d31beb` (the D-067 proposal, unchanged).
- *Result.* `mikra-s1-e134ad4c7e`: 120 items, no shortfall, `items_sha256`
  `c79826c30e751a20e3a19903aee9ec53ce0aea67889d31adbc005f707e9a3b0c`.
  - Split: dev 34 / validation 31 / test 55. The 1 : 1 : 2 split is applied within each stratum by rank, so small
    strata give extra dev items (not exactly 30 / 30 / 60).
  - By candidate: I-4 102, I-1+I-4 13, **I-1 5** (the allocation is proportional to the population: I-4 1,188 tokens,
    I-1+I-4 146, I-1 68).
- *Registered* in `gold.FROZEN_SUPPLEMENTS` (commit `8a40026`). A redraw from the repo and from the D-051 package gives
  `items_match`.
- *Stated limitation (for C1 / G4).* The I-1-only stratum is small in both supplements (Mikra 5, Modern 4 items, of
  which only part is dev), so its "stratum dev precision ≥ 0.80" rule rests on very few items. This follows from the
  pre-registered proportional allocation and is reported with the decision, not changed now. A second supplement
  (ordinal 2) would need its own G3 approval.

### D-069 · G3: the Modern supplement `modern-s1-62013e6a05` (2026-11-23) · accepted (Ori, G3)
- *Approved draw.* As D-068, `--corpus modern --approval D-069`, from the clean tree `2d31beb`.
- *Result.* `modern-s1-62013e6a05`: 120 items, no shortfall, `items_sha256`
  `348bcb94123f958641eddb7e2c5ca19f4853c7126522baa2144be918e8027154`.
  - Split: dev 36 / validation 30 / test 54.
  - By candidate: I-4 96, I-1+I-4 20, I-1 4 (population: I-4 102,889, I-1+I-4 21,779, I-1 3,537 tokens).
  - The Modern NONPAPER frame of R1 is excluded from the population, as in the code.
- *Registered* with D-068 (commit `8a40026`); redraws from the repo and the package give `items_match`. The same
  limitation as D-068 applies.

### D-070 · G3: the I-3 sense screens `mikra-screen-a9094f8c5a` and `modern-screen-220e9ec385` (2026-11-23) · accepted (Ori, G3)
- *Approved draws.* `loc draw screen --corpus <c> --ident data/loc/ident/I-3-506d93726d --approval D-070`, from the clean
  tree `8a40026` (after the supplements were registered, so the screens exclude their sentences too).
- *Results* (15 per key, 13 keys; ids only):
  - **Mikra** `mikra-screen-a9094f8c5a`: 59 items, `items_sha256` `c1965bbc544b3dd4d477650651b3fad76baeeff7b002b64222945bac123b3c2c`.
    Only 6 keys have Mikra tokens on their changed hosts (לקח.S 71, נשא.S 35, כפר.S 16, צרר.S 9, רוה.C 3, נזל.C 2);
    7 keys have none. Excluded: 537 sentences and 435 paper verses.
  - **Modern** `modern-screen-220e9ec385`: 181 items, `items_sha256` `367a8ebb9f68aad87d318a1283af2f8669590ed5a1fc4ff2ada18a6a174fb0ee`.
    Every key is full except ידה.I (1 token in the population). Excluded: 835 sentences.
- *Decision rule (pre-registered, unchanged).* Per key, the I-3 change applies when ≤ 3 of the screened instances are
  the verb. A key with fewer than 15 instances is decided on what exists, and the count is reported. A key with no
  instance in a corpus has no effect there to decide.
- *Transfer (Ori's choice at G3).* Efrat cannot rebuild the I-1+I-4 candidate (it uses Ori's frozen `variant` job), so
  she gets the folder `data/outbox/ori-g3/` by Drive / OneDrive / USB (never git):
  - the candidate's `manifest.json`, `changes.csv`, `locative_verbs.yaml` and `locative_verb_forms.yaml`, without
    its `dev/` folder (it holds dev silver labels);
  - the two screen folders (`manifest.json` + `ids.csv`; ids only);
  - `G3.json` (every file's sha256, the ids and `items_sha256`).

  She redraws each supplement from her package (it must give `items_match`) and builds the screen jobs from the ids.
  This matches `annotation/silver/r2/PROTOCOL_R2.md`: the screen is drawn by Ori. The STAGES.md ES row is corrected.
- *Unchanged:* the D-059 rules; S56-v1; `config/`; the pinned protocol files (= `s56-r1.1`); the frozen samples and
  every frozen job. No dev / validation / test silver was read: the draws read none.

### D-071 · C1 part 2: I-1 and I-4 not adopted; I-3 applies to 6 keys; the readings of the two rules (2026-11-23) · accepted (Ori: C1 part 2 plan + two readings + the build)
- *Scope.* Stage C1 part 2 (STAGES.md §3), after delivery 3 (ES part 1). The pre-registered rules (D-059 addendum) were
  applied to the supplement **dev** silver (`mikra-s1-e134ad4c7e` 34, `modern-s1-62013e6a05` 36) and to the two I-3
  screens (`screen-mikra-c1965bbc54` 59, `screen-modern-367a8ebb9f` 181), each file hash-checked against
  `FROZEN_SILVER.json`. No validation or test label was read (the supplements' validation / test parts have not been
  annotated yet).
- *Readings (Ori, AskUserQuestion in the plan session; the rules themselves are unchanged).*
  1. **Corpora.** The lexicon / forms file is shared by all corpora, so **both corpora must pass**: I-1 / I-4 are
     adopted only if ≥ 0.80 in Mikra AND Modern. A key's I-3 change applies only if ≤ 3 are the verb in every corpus
     that has screened instances of it; a corpus with none does not vote.
  2. **Attribution by re-identification.** Each supplement dev item is identified again with the I-1-only candidate
     (`I-1-e08d8a56f7`) and the I-4-only candidate (`I-4-be620958c0`), with the same function as `loc ident dev`.
     Candidate X's precision is over the dev items X alone identifies. The supplement's stratum labels (I-1 / I-4 /
     I-1+I-4, from the combined candidate's match method) are reported alongside.
  - From earlier precedents (stated in the plan): the **raw share** decides (D-057's 0.80); the calibrated-`weight`
    estimate and a Wilson 95% interval are reported only. `is_target_verb` is read from every final row whatever its
    `silver_status` (identification, as the scorer does, D-066); an empty value is left out and counted, with both
    bounds shown (D-067). There were **no empty values**, so no bound changes any decision.
- *Code (local commit `7215748`, Ori approved; not pushed).* `loc ident supplement | screen | decide`
  (`hebloc.loc.ident.supplement_effects`, `screen_tally`, `decide`); `lexicon.build_forms` accepts a set of entry ids for
  I-3 (`True` / `False` unchanged); `loc ident build --i3-keys` (the id then names `I-3p`; every existing id is
  unchanged). 4 tests; 331 passed.
- *I-1 and I-4 (rule: precision ≥ 0.80 in both corpora).*

  | Candidate | Mikra | Modern | Decision |
  |---|---|---|---|
  | I-1 | 6 / 7 = 0.857 (Wilson 0.49–0.97; weighted 0.83) | 7 / 10 = 0.700 (0.40–0.89; 0.72) | **not adopted** |
  | I-4 | 24 / 29 = 0.828 (0.65–0.92; 0.85) | 18 / 26 = 0.692 (0.50–0.84; 0.78) | **not adopted** |
  | I-1+I-4 (descriptive) | 28 / 34 = 0.824 | 25 / 36 = 0.694 | — |

  R1's lexicon and its generated-forms policy stay. `lexicon-v2` = R1's lexicon unchanged (the P5 evidence is not
  applied).
- *I-3 (rule: per key, the change applies when ≤ 3 of the screened instances are the verb).*
  - **Applies (6 keys):** כפר.S (Mikra 0 / 15, Modern 0 / 15), צרר.S (1 / 9, 0 / 15), רוה.C (0 / 3, 0 / 15), נזל.C (0 / 2,
    0 / 15), גלל.S (Modern 0 / 15), ידה.I (Modern **0 / 1**).
  - **Does not apply (7 keys):** לקח.S and נשא.S (15 / 15 in both), זרה.I, זרה.S, זרק.S, צפן.S (Modern 15 / 15), צפה.I
    (Modern 7 / 15).
  - Decided candidate **`I-3p-ee9b370a92`** (R1 + I-3 on the 6 keys, built from the clean `7215748`): 10 entry × host
    changes (8 removed, 2 zone changes), exactly the full I-3 rows of those keys. The largest: צריך leaves צרר.S (Modern
    39,138 tokens); מורה leaves רוה.C (1,609); אוזל leaves נזל.C (303). On the dev items (`loc ident dev`) it changes one
    item: MO0252 (צריך) is dropped, and its silver says it is not the verb.
- *Stated limitations (reported with G4).*
  - ידה.I is decided on one Modern instance (D-070: "decided on what exists"); its change touches one Modern token.
  - The I-1 evidence is small (7 / 10 items), as D-068 foresaw.
  - I-4 passes in Mikra, the corpus it was meant for (blank-lemma verbs), and is dropped only through Modern under
    reading 1. Using it for Mikra alone would need a corpus-specific lexicon: a methodology change, not made.
  - A supplement measures new tokens only; I-1's removals were not measured (moot: I-1 is not adopted).
  - The supplement's validation / test items (Mikra 86, Modern 84) stay in the frozen design; Efrat annotates them in ES
    part 2, as announced, for the later scoring of the frozen sample + supplement.
  - `I-3-506d93726d` was built under `ident-c0`; a rebuild under `ident-c1` gets another id with an identical
    `changes.csv` (checked in scratch).
- *Checks.* 331 tests; R1 forms regenerated = the config's content; rebuilt `I-1+I-4-fc200448c2` (same id) and I-3
  (identical `changes.csv`); I-3 per key on all 13 keys = full I-3; `loc verify` OK on `C1-part2/{supplement,screen,
  decision}`, `I-3p-ee9b370a92` and its `dev/`; `config/` and the pinned protocol files unchanged.
- *Proposal for G4 (Ori decides, file level):* freeze `forms-v3` from `I-3p-ee9b370a92` and `lexicon-v2` = R1's lexicon.
- *Unchanged:* the D-059 rules; S56-v1; `config/`; the frozen samples, supplements and every frozen job; the pinned protocol
  files; the stage order (C1 → G4 → C2).

### D-072 · G4: the identification frozen next to R1 (`lexicon-v2` + `forms-v3`, `--ident frozen`) (2026-11-23) · accepted (Ori: the G4 plan)
- *Scope.* Stage G4 (STAGES.md §3), after C1 part 2 (D-071). Its proposal is taken as written: `forms-v3` from the decided
  candidate `I-3p-ee9b370a92`, and `lexicon-v2` = R1's lexicon unchanged (the P5 variant evidence is not applied: I-1 not
  adopted). No silver label was read; nothing was drawn.
- *Where it is frozen: NEXT TO R1, not over it.* `lexicon_sha256` hashes both config files, and R1's value (`826929…`)
  keys the frozen samples (`gold.draw` refuses another id), the supplement ids, the noun-list ids, the R1 self-check of
  `loc ident dev`, Efrat's T1 / T2 `items_match` checks and the test `test_r1_lexicon_unchanged_since_the_frozen_draw`.
  S56_R1 also says a later lexicon change never redraws a sample, and D-065 that R1 stays the default. Overwriting
  `config/locative_verb_forms.yaml` would break all of these (and `loc lexicon forms` has no forms-v3 path: a rerun would
  silently write forms-v2 back). So:
  - `config/locative_verbs.yaml` and `config/locative_verb_forms.yaml` stay **R1, byte-identical**.
  - The frozen identification is the folder **`config/ident/I-3p-ee9b370a92/`**: `locative_verbs.yaml`,
    `locative_verb_forms.yaml`, `changes.csv` = **byte copies** of the candidate (so its `lexicon_sha256` stays the
    candidate's `74940f4a…`, the value the supplement records match), plus a new `manifest.json` written by the freeze
    (the candidate's own manifest holds a local absolute path and is not copied; its sha256 `3b4d02fd…` is recorded).
  - Registry `hebloc.loc.ident.FROZEN_IDENTIFICATION` (decision, candidate id, file sha256s, both lexicon hashes, the six
    keys), the same pattern as `gold.FROZEN_SUPPLEMENTS`. `loc ident freeze --ident <candidate> --approval D-072` makes
    the copy once (refused unless the source is exactly the registered candidate and its lexicon is R1's bytes);
    **`--ident frozen`** resolves to the folder after checking every hash (refused on any difference).
  - `.gitattributes`: `config/ident/** -text` (the lexicon copy is CRLF and hashed byte for byte, like
    `config/locative_verbs.yaml`).
- *What `lexicon-v2` / `forms-v3` are.* `lexicon-v2` = R1's lexicon bytes (sha `2c703641…`); its `meta.lexicon_version`
  still reads `r1`, deliberately: the bytes are hashed, and the name `lexicon-v2` is the registry's. `forms-v3` = R1's
  forms rule plus I-3 (`established_self_foreign`) on כפר.S, צרר.S, רוה.C, נזל.C, גלל.S, ידה.I: 10 entry × host changes
  (8 hosts removed: גולה, יידי, יכפר, אוזל, צור, צריך, מורה, תורה; 2 partner changes: אצרה, ארו). The forms file keeps the
  candidate's header line ("CANDIDATE … Not the R1 config"), which is true, because the bytes are the decision.
- *Use.* From C2 on, every R2 run that identifies verbs (`loc extract | resolve | classify | stats`) names
  `--ident frozen`. The defaults are unchanged (plain `loc extract` = R1). Whether the R2 default switches, or Efrat's
  E8 commands name `--ident frozen`, is written at G7 with EFRAT_SECTION_6 §9.3. `loc lexicon check --ident frozen`
  checks the frozen lexicon; every R1 step (`gold sample`, `nouns list`, `lexicon forms`, …) refuses `--ident` instead of
  ignoring it. `loc ident dev` refuses the frozen copy (it writes into the candidate folder).
- *Limitations carried from D-071 (reported with the R2 results).* ידה.I is decided on one Modern instance (it touches
  one Modern token); the I-1 evidence is small (7 / 10 items); I-4 passes in Mikra, its target corpus, and is dropped only
  through Modern under reading 1 (a corpus-specific lexicon would be a methodology change, not made); a supplement
  measures new tokens only.
- *Checks.* Tests (2 new: the freeze on a synthetic candidate with its refusals; the real folder = registry, lexicon
  bytes = R1, R1 hash unchanged, forms-v3, R1 → frozen differences = the 10 rows of `changes.csv` on the six keys);
  `loc lexicon check` (R1, `826929…`) and `--ident frozen` (`74940f4a…`); `loc verify config/ident/I-3p-ee9b370a92`;
  byte comparison with `data/loc/ident/I-3p-ee9b370a92/`; R1 config and the pinned protocol files unchanged; `hebloc check`.
- *Unchanged:* the D-059 rules; S56-v1; R1 (`config/locative_verbs.yaml`, `config/locative_verb_forms.yaml`); the frozen
  samples, supplements, noun lists and every frozen job; the pinned protocol files. Local commits, not pushed (G7).

### D-073 · C2: resolver-r2.0 evaluated on the dev silver + the paper examples and kept unchanged for G5 (2026-11-23) · accepted P1 + P3 + P4, P2 rejected (Ori)
- *Scope.* Stage C2 (STAGES.md §3), part 1 of 2 (Ori's choice at `start`: "Two parts"). Resolver-r2.0 is run
  **unchanged** with `--ident frozen` (D-072) on Mikra and Modern and scored on the dev silver (frozen samples + the
  supplements' dev) and the 50 dev paper examples. Part 2 (a fresh session, Plan Mode) implements only what Ori
  approves here, before G5. Full figures: `docs/S56_R2.md` §9.
- *The approved plan (recorded here: plan files are not durable).* Step 1 code: `loc score` per `sample_id` stratum
  with `missing` counted, `--paper`, `--errors <dir>` (dev / paper only; refuse validation and test); tests; local commit
  on a clean tree before the official runs (★ Ori approved: `ccb7b21`). Step 2: Mikra and Modern `loc extract --mode
  all-verbs | lexicon --ident frozen`, `loc resolve --variant R0|R1|R2 --induce-from <all-verbs> --ident frozen`,
  `loc verify`. Step 3: dev and paper scores + local error tables under `data/loc/c2/`. Step 4: error analysis on
  structured fields, counterfactuals in the scratchpad only, proposals = this entry; rule zero never relaxed; no
  config change. Step 5: determinism re-runs. Records + commit (★).
- *Results (agreement with SILVER labels, not validated accuracy; macro-F1 over A/B, R0 / R1 / R2).* Mikra dev frozen
  sample (96) 0.180 / 0.180 / 0.161; with the supplement (129) 0.137 / 0.137 / 0.123; paper (50) 0.431 / 0.431 /
  0.415. Modern dev frozen sample (96) 0.487 / 0.506 / 0.506 (identified items, 70: 0.548 / 0.570 / 0.570); with the
  supplement (128) 0.406 / 0.423 / 0.423. The supplement dev items are not identified by the frozen identification
  (Mikra 33 / 34, Modern 32 / 32: drawn by the not-adopted `I-1+I-4` candidate); 25 Modern frozen-sample items are
  NONPAPER (non-lexicon, §6) by design.
- *Findings.* Of the gold A/B items (R0), Mikra 81 / Modern 47: agree 8 / 13; not identified 22 / 18; UNDETERMINED with an
  ANIMATE / UNCLEAR / untyped DO or pair 20 / 11; no object attached by Dicta 13 / 2; object elided 5 / 1; wrong by the
  DO-only rule 7 / 2 (Mikra: containers typed LOCATION that are the moved object); `several_typed_pps` 4 / 0; other 2 / 0.
  The limits are identification scope, noun-type coverage (Mikra: ANIMATE; Modern: UNCLEAR) and the Mikra parse, not
  the rule order. Counterfactuals (scratchpad): removing the DO-only LOCATION → B rule lowers every set (Mikra frozen
  0.180 → 0.140, Modern identified 0.548 → 0.448, paper 0.431 → 0.396); removing both DO-only rules lowers them more
  except the paper (0.408). "Several typed PPs of one type count as one PP" (S3) changes 4 Mikra items (2 right,
  1 wrong, 1 still UNDETERMINED; Mikra frozen 0.180 → 0.210) and nothing in Modern or the paper.
- *Proposals (Ori decides each).*
  - **P1 (recommended): keep resolver-r2.0 and `config/locative_resolver.yaml` unchanged** for G5. No dev evidence
    supports a rule change; the DO-only rules help on every set.
  - **P2 (not recommended): S3** as resolver-r2.1. It rests on 3 Mikra items, makes one worse, and has no Modern or paper
    evidence: adopting it would fit the dev.
  - **P3 (recommended): no noun-type change from the dev errors.** `config/noun_types.yaml` v1 was frozen at O3 before
    any dev silver was read; typing the lemmas found in the dev errors would tune on dev. The coverage limit (ANIMATE /
    UNCLEAR heads, Dicta's Mikra objects) is reported with the results.
  - **P4 (recommended): reporting.** The dev figures are reported per stratum and on identified items, next to the
    pre-registered figure (the code is in `ccb7b21`). G5's metric and rule are unchanged.
  - If P1, P3 and P4 are accepted, C2 part 2 is a record only (resolver-r2.0 frozen for G5; no code, no config); the
    next stage is G5, which waits for the validation silver of both corpora (Efrat's E5 = incoming delivery 4).
- *Decision (Ori, 2026-11-23, at the end of C2 part 1): P1, P3 and P4 accepted; P2 (S3) rejected.* So C2 part 2 is this
  record: **resolver-r2.0 with `config/locative_resolver.yaml` as approved at STOP-B is the resolver G5 chooses among
  (R0 / R1 / R2)**; `config/noun_types.yaml` v1 unchanged; no code. **C2 is complete.** Next: Efrat's E5 delivery
  (incoming 4, the D-066 check) → R → G5 (`loc score --choose`, once, with `--ident frozen`).
- *Checks.* 334 tests; `loc verify` OK on the 4 extracts, their 2 induced-score folders, 6 roles folders and 3 error-table folders; determinism: Mikra
  16 / 16 files identical, Modern 270 / 270 + the induced scores identical; every manifest names the clean `ccb7b21`,
  `lexicon_sha256` `74940f4a…`, units in force; `VALIDATION_CHOICE.json` and `FINAL_TEST.json` absent; no corpus text
  opened.
- *Unchanged:* `config/` (since `775f956`); the pinned protocol files (= `s56-r1.1`); `FROZEN_SILVER.json`; the frozen
  samples, supplements and every frozen job; the D-059 rules; S56-v1. Nothing drawn; nothing pushed.

### D-074 · G5: the pre-registered variant choice on the validation silver: R0 (2026-11-24) · done (Ori: the G5 plan + checkpoint A; the rule decides)
- *Scope.* Stage G5 (STAGES.md §3): `loc score --choose`, **once**, on the clean validation silver of Mikra and Modern
  (frozen sample + the registered supplement, the pre-registered set of D-073), with the C2 extracts made with
  `--ident frozen`. The rule is unchanged (S56-v1 §5.4: pooled macro-F1 over A/B; the simpler variant wins within 0.01
  or at McNemar p ≥ 0.05).
- *The approved plan (recorded here: plan files are not durable).* 1. Pre-flight, read-only: `hebloc check`, `loc lexicon
  check --ident frozen`, `loc verify` on both extracts and their roles, frozen manifests, `frozen_file_ok` on the 4
  validation files, both ledgers absent. 2. Exposure register: a trial rebuild in the scratchpad, the diff, then
  `loc gold exposure` and a local commit (★ checkpoint A) **before** the read. 3. One `--choose` call with both
  corpora. 4. A report of aggregates only (agreement with SILVER, not accuracy). 5. Records + local commit (★ checkpoint
  B); push at G7.
- *Pre-flight (done).* All checks OK. Extracts `mikra-lexicon-050bcb214f` (manifest sha256 `c2ed4d24…7d9e`) and
  `modern-lexicon-809d3c3aef` (`775474ac…bfdb`): clean `ccb7b21`, `lexicon_sha256` `74940f4a…`, roles R0 / R1 / R2
  (resolver-r2.0); `git diff ccb7b21 HEAD -- src/ config/ pyproject.toml uv.lock` is empty, so no re-run.
- *Exposure register regenerated (checkpoint A, approved by Ori).* It was last written at `ebabdfc`, before the
  supplements were registered and the I-3 screens drawn. The rebuild adds 7 rows, all for Mikra supplement items, from
  R1-era readings: dev MIS1023, MIS1027 (R1 sense screen, SENTENCE), MIS1078 (R1 form audit, TOKEN); test MIS1008,
  MIS1030 (R1 sense screen, SENTENCE), MIS1076 (R1 form audit, SENTENCE), MIS1108 (paper example, TOKEN). No row is
  removed, and no validation item is added: exposed validation items stay Mikra 12, Modern 2. The I-3 screens add
  nothing, because their draw excludes every frozen-sample and supplement sentence (`draws._sample_sent_ids`).
  The new `annotation/gold/EXPOSURE.csv` has sha256 `89bce2a6…6a61` (identical to the trial rebuild).
- *The read (once).* `uv run python -m hebloc loc score --choose --input data/loc/mikra/mikra-lexicon-050bcb214f
  --input data/loc/modern/modern-lexicon-809d3c3aef` on the clean HEAD `498a9e8` (checkpoint A). The ledger is
  `annotation/gold/VALIDATION_CHOICE.json` (sha256 `5aba011b9e8cee239c9e37973facad8a5d0c66d4ff267c39dd65f393100ed5f5`,
  `when` 2026-11-24T08:54:53Z, `label_source` silver). The ledger has no provenance fields, so they are recorded
  here: the extract ids and manifest sha256 above, HEAD `498a9e8`, and EXPOSURE.csv `89bce2a6…6a61`.
- *Result (agreement with SILVER labels, not validated accuracy).*
  - Pooled clean macro-F1: R0 0.307, R1 0.333 (best), R2 0.325.
  - Per corpus (clean): Mikra 0.185 / 0.185 / 0.187 (n 110 scored; 12 exposed, 7 abstained left out); Modern
    0.428 / 0.481 / 0.463 (n 117; 2 exposed, 12 abstained).
  - R1 vs R0: difference 0.026 > 0.01, but exactly one discordant gold A/B item (R1-only correct 1, R0-only correct 0),
    so exact McNemar gives p = 1.0 ≥ 0.05.
  - **Under the pre-registered rule the simpler variant wins: R0 is chosen.** With one discordant item, no test could
    be significant; the rule is applied as written.
  - Full figures (full / clean / `agreed_only`, A / B precision and recall, NON_LOCATIVE, shares, extraction recall):
    `docs/S56_R2.md` §10.
- *Consequence.* G6 scores the test silver once per corpus with **R0** (`--final-test`), and the Mikra class / identity
  audit draw uses `--variant R0`.
- *Checks.* Pre-flight OK (see above); the ledger is written and `choice.chosen = R0`; full tests and `hebloc check`
  re-run after the read (results in STAGES / HANDOFF). Unchanged: `src/`, `config/`, the pinned protocol files,
  `FROZEN_SILVER.json`, every frozen job. `FINAL_TEST.json` is absent; no test label was read; no validation item was
  opened. Nothing pushed (G7).

### D-075 · G6: the final test (once, R0), the paper replication, the BHSA sensitivity run, determinism, repo = package, the Mikra audit draw (2026-11-24) · done (Ori: the G6 plan + two choices + the determinism fix); results approved (Ori, 2026-11-24)
- *Scope.* Stage G6 (STAGES.md §3; D-059 addendum steps 4–7), on Ori's computer, from the clean HEAD `b6652ab`.
- *The approved plan (recorded here: plan files are not durable).*
  - Part 1, no code change:
    1. pre-flight + exposure check;
    2. `loc score --split test --final-test`, once per corpus, with the C2 extracts;
    3. `loc classify` + `loc stats` R0 with `--ident frozen` (paper replication; Modern for information);
    4. determinism (rebuild in the scratchpad) and repo = package (Mikra in full, two Modern runs);
    5. `loc draw audit --variant R0` → `data/outbox/ori-g6/` for Efrat (M9, stage EA).
  - Part 2: the BHSA sensitivity run (new code, design fixed in the plan).
  - Part 3: records; local commits; push at G7.
- *Ori's choices.*
  1. The test read uses the code as is. R0 is the result; R1 / R2 are scored and reported secondary only.
  2. BHSA design = "BHSA replaces on aligned verses":
     - truth = the `bhsa_eval` rule, on verses aligned ≥ 0.8, including tokens Dicta did not tag VERB;
     - the frozen identification is kept for unaligned verses, unmapped entries and unpaired tokens (counted);
     - voice from `dicta_lemmas`, else from the BHSA stem;
     - compared per key in the PRIMARY view.
     - "A conclusion changes" = any class or identity verdict change, or a change in the identity totals.
  3. (At the determinism STOP) **fix now, rebuild**: `classify` used `any_value(function_class)` and an unordered
     200-id slice for `swap_candidates.example_ids`.
     - Fix: sorted distinct classes joined by `|`; ids sorted first; `paper_class` = min (constant per key).
     - Pre-fix outputs kept as `*.pre-fix`.
     - Only these informational columns changed; no class, count, verdict, deciding id or report table did.
- *Code.* Local commit `42bf981` (336 tests):
  - `hebloc.loc.bhsa_ident`; `extract(..., ident_override=)` (Mikra lexicon mode only; default ids and rows unchanged;
    the override's sha256 enters the id as `-bhsa-`);
  - `loc ident bhsa | bhsa-compare`, `loc extract --bhsa-override`; the classify fix; 2 tests.
  - `bhsa_eval.py`, `config/` and the pinned files are unchanged.
- *The final test (once).*
  - `annotation/gold/FINAL_TEST.json` `2d7897b3…1bb0`: Mikra n 246 (2026-11-24T09:58:30Z), Modern n 252 (09:58:32Z);
    extracts `mikra-lexicon-050bcb214f`, `modern-lexicon-809d3c3aef`; HEAD `b6652ab`; EXPOSURE.csv `89bce2a6…6a61`
    (rebuilt, unchanged).
  - Clean macro-F1, **R0**: **Mikra 0.156** (n 218), **Modern 0.230** (n 242). Secondary: R1 0.156 / 0.264,
    R2 0.173 / 0.276.
  - All figures: `docs/S56_R2.md` §11.1. These are agreement with SILVER labels, not accuracy. Modern is clearly lower
    than on validation (0.428); this is reported, not acted on.
- *Paper replication (R0, k = 1).*
  - Mikra: class = paper class 0.202 (346 comparable keys); identity strict: attested 39, counterexample 22, not
    testable 39.
  - Modern: 0.235 (962); 220 / 40 / 70.
- *BHSA sensitivity.*
  - Override `mikra-bhsa-50fd05dffd` (`918d5904…0780`, rebuilt identical) → `mikra-lexicon-bhsa-42ab7537e7` → R0 →
    `compare-R0` (`00d742b3…993f`).
  - **Conclusions change by the pre-registered definition**:
    - 49 of the 155 shared keys change class;
    - 44 change verdict (of the 68 A/B in both runs, 57 keep it);
    - 225 frozen-only combined keys and 55 BHSA-only keys.
  - The aggregate picture holds: class agreement with the paper is 0.202 → 0.290, and strict counterexamples are
    22 / 61 → 20 / 61 testable keys. Nothing is acted on.
- *Determinism / repo = package.*
  - Mikra: repo = package; 26 / 26 rebuilt files identical.
  - Modern: two runs repo = package (8 / 8); classes 10 / 10 identical after the fix.
- *Mikra audit draw.* `mikra-audit-0d6606657f`: 807 instances, 282 keys, `items_sha256` `4e27c11e…51ad`. The transfer
  folder `data/outbox/ori-g6/` (`G6.json` `3fd6f1e6…15e3`) goes to Efrat by Drive with M9 (stage EA; the task is in
  `s56-r1.3`). All 807 ids resolve from the package (dry check); `audit_key.csv` stays local.
- *Unchanged.* `config/`, `annotation/` except the new `FINAL_TEST.json`, `FROZEN_SILVER.json`, every frozen job, the
  G4 identification, resolver-r2.0. Nothing pushed (G7).
- *Approval (Ori, 2026-11-24).* The G6 results are approved as reported, including the low silver agreement, the
  limitations and the BHSA sensitivity findings. The frozen model, scoring and conclusions stay unchanged; no push
  before G7.
- *Next.* G7 (CHECKPOINT 2). Efrat: EA. The audit result comes back to R and is
  reported as error analysis.
  - *Superseded in part by D-076 (2026-11-24):* G7 and EA are paused until Ori decides after D2.

### D-076 · A §5 diagnostic track before G7: D1 (diagnosis) + D2 (pre-registered robustness views); G7, D3, D4 and EA paused (2026-11-24) · accepted for D1 + D2 only (Ori)
- *Why.* The G6 agreement with SILVER is low (clean R0 macro-F1 Mikra 0.156, Modern 0.230). Ori asked whether this
  comes from fixable pipeline limits, methodological choices, label quality or limits of the task, and wants §5
  made scientifically stronger, not F1 inflated. A read-only diagnosis in Plan Mode (dev silver, dev paper examples,
  the anchor, unlabelled extracts, BHSA, sample design, reported aggregates; no validation or test item opened)
  found:
  - B1: the evaluation design includes strata the frozen identification cannot find (the supplement; Modern
    NONPAPER);
  - B2: UNDETERMINED dominates;
  - B3: decided frames have low precision, mostly from the DO-only / partitive rules;
  - B4: identity verdicts are fragile (most COUNTEREXAMPLEs rest on one role-PP instance);
  - B5: Mikra identification is weak (vs BHSA);
  - B6: Mikra DO extraction is weak, and the reported extraction recall has a scoring artefact;
  - B7: silver agrees with the paper on the anchor 44 / 46;
  - B8: uncertainty is large and clustered by verb.
  Full text: `docs/S56_R2.md` §12.
- *Decision (Ori).*
  - **Approved: D1 and D2 only**, under every existing gate.
  - **Paused: G7, D3 (pipeline changes), D4 (a new independent evaluation) and EA.**
  - The G6 audit package (`data/outbox/ori-g6/`, `mikra-audit-0d6606657f`) **was already delivered to Efrat** (M9).
    EA is on hold until Ori decides after D2. The package and the draw are unchanged.
  - All annotation and evaluation stay AI-based (D-061); no human annotation is introduced.
  - No push.
  - G5 / G6 results, ledgers, frozen jobs, configs and the resolver are unchanged: D1 / D2 only read them.
- *D1 (diagnostic record).* New read-only module `hebloc.loc.diagnose` (CLI `loc diagnose`), writing
  `data/loc/diagnose/` (local, with a manifest).
  - It reproduces the diagnosis from permitted inputs only:
    - dev silver (`score.load_gold(..., 'dev')`);
    - the dev paper examples;
    - the anchor (`silver.anchor_agreement`, the protocol's reliability measure, never run before);
    - unlabelled extracts, roles, classes and the BHSA extract;
    - the reported validation / test aggregates (`VALIDATION_CHOICE.json`, `data/loc/g6/*-test.score.json`).
  - It never reads validation or test labels.
- *D2 (robustness views; definitions fixed HERE, before computing).* All views use the existing R0 outputs, at the
  PRIMARY level (unit, full view, scope all, k = 1). The primary results stay primary.
  - (a) **Identity at a minimum evidence m ∈ {1, 2, 3}.**
    - A frame's families are the role-PP families (as `classify`: the Location PP in A, the Locatum PP in B; OTHER by
      exact preposition) with ≥ m instances.
    - Verdict: IDENTITY_ATTESTED if the two sets intersect; COUNTEREXAMPLE if both are non-empty and disjoint;
      NOT_TESTABLE otherwise.
    - Applied to keys whose primary class is A/B. m = 1 must reproduce `identity_verdict` exactly (a self-check).
    - Also a **dominant-family view**: per frame, the most frequent family (ties kept as a set); SAME if the sets
      intersect; with counts and shares.
  - (b) **Evidence tiers for classes.** A "strong" class from the complementary + bare_np instances only, by the
    `classify` precedence restricted to A / B (A/B, A, B, else NO_STRONG_EVIDENCE). It is compared with the paper
    class and with the all-rule class.
    - Weak rules = `do_only_*` and `partitive`.
    - *Clarification, made after a scratch trial run and before the official run:* "a change under view (b)"
      compares frame classes only. A primary class with no A / B frame (NON_LOCATIVE, AMBIGUOUS,
      INSUFFICIENT_EVIDENCE at k = 1) counts as NO_STRONG_EVIDENCE.
    - Reason: the trial counted every such key as "changed" (237 Mikra keys), which inflated C1. The trial's C1 share
      was 0.52; it is not used.
  - (c) **Extraction recall conditional on identification** (dev): a passive subject counts as a hit when its head
    index equals the silver's `do` index (the guideline allows an index or `subject`).
  - (d) **Per-stratum and identified-only figures** (dev), with verb-clustered bootstrap 95% CIs (clusters = the
    sample's `cap_key`; 2,000 resamples; fixed seed).
  - (e) **The profile of the 807-item Mikra audit draw** from the local `audit_key.csv` (pipeline outcomes only):
    - each item's resolver reason;
    - whether its key's audited class or verdict changes under view (a) at m = 2 or view (b);
    - whether it is the single contrary instance of its key.
- *Recommendation criteria (fixed HERE).* The criterion values are not computed yet. One input, the share of
  single-instance counterexamples, was seen during the diagnosis (B4).
  - **"Improve first (D3), then a smaller re-drawn audit"** if either holds:
    - **C1:** ≥ 50% of the 807 audit items are decided by a weak rule, or belong to a key whose audited class or
      verdict changes under view (a, m = 2) or view (b);
    - **C2:** ≥ 50% of the Mikra COUNTEREXAMPLEs are not COUNTEREXAMPLE at m = 2.
  - Otherwise: **"run EA now on the frozen R0 outputs"**.
  - The recommendation is advice. D3, D4, G7 and EA each start only with Ori's separate approval.
- *Checks.* Full tests; `loc verify` on `data/loc/diagnose/`; `FINAL_TEST.json` (`2d7897b3…`),
  `VALIDATION_CHOICE.json` (`5aba011b…`), `FROZEN_SILVER.json`, `config/`, the frozen jobs and the G6 outputs are
  unchanged.
- *Superseded in part by D-077 (2026-11-24):* Ori approved D3 (the plan in D-077). D4, G7 and EA stay paused.

### D-077 · D3: a versioned pipeline candidate r2.1 (Mikra suffixes / voice, noun types v2, evidence tiers), pre-registered before any D3 run (2026-11-24) · plan approved (Ori); D3a = this record; **D3e: r2.1 NOT accepted as the D4 candidate (AC2, AC3 failed); r2.0 stays primary**
- *Why.* D2 (D-076) recommended "improve first (D3), then a smaller re-drawn audit". Ori approved planning D3 and then
  the D3 plan below.
  - The goal is a better pipeline, not a higher score.
  - Any frame-level gain is claimed only after D4 (a new independent AI-silver sample, separate approval), because
    validation and test are used up.
- *Ori's three choices (Plan Mode, 2026-11-24).*
  1. Weak rules: **evidence tiers + strong-first classes** (not "weak → UNDETERMINED"; not "report only").
  2. Noun types: **v2 from Ori's jobs + a conflict rule; the Modern extension goes to Efrat** (not "no Modern"; not a
     D-061 role change).
  3. Mikra object suffixes and voice: **lexicon-guided morphology, checked against BHSA**. BHSA is never an input
     (S56-v1 §5.2: BHSA is a sensitivity / validation resource only).
- *Fixed boundaries.*
  - **Byte-identical throughout D3** (sha256 taken at D3a from `ef1414a`; re-checked at the end of every sub-stage):
    - `config/noun_types.yaml` `88fb829e997efa8eceeed0c2316e15f87a0fa365fe52218f2f3d632322ee6b99`;
    - `config/locative_resolver.yaml` `25584a1c608b90e1f87116df34aa5c164ec46b54086c332f42e9afd61be7cdb9`;
    - `config/verb_units.yaml` `37837aab80d1aa4b9c2ce69856a4a5e72ed73ab31ecc465a6431ae6d58511c0b`;
    - `config/function_predicates.yaml` `8bd81ac16ddd3bbb69b1a84ed3b00058f8cd5f5d94c9224eda49b37dcb9b96e3`;
    - `config/ident/I-3p-ee9b370a92/`:
      - manifest `98fde84f…26e3`;
      - `locative_verbs.yaml` `2c703641…f89a`;
      - `locative_verb_forms.yaml` `cde20d2e…2716`;
      - `changes.csv` `7d35217f…1ab9` (corrected at D3b: first written `…b9ab`, a transposition).
    - `annotation/gold/VALIDATION_CHOICE.json` `5aba011b…ed5f5`, `FINAL_TEST.json` `2d7897b3…1bb0`, `EXPOSURE.csv`
      `89bce2a6…6a61`;
    - `annotation/silver/FROZEN_SILVER.json` `268033c5…cbd8` (corrected at D3b: first written `…bcd8`, a
      transposition);
    - the pinned protocol files (`git diff --quiet s56-r1.1 HEAD -- <pinned list>`);
    - the frozen extracts `mikra-lexicon-050bcb214f` (manifest `c2ed4d24…7d9e`) and `modern-lexicon-809d3c3aef`
      (manifest `775474ac…8bfdb`), with their roles / classes / reports (`loc verify`);
    - every frozen silver job;
    - `data/outbox/ori-g6/` (`G6.json` `3fd6f1e6…15e3`; the 807-item draw `mikra-audit-0d6606657f`).
  - R0 stays the chosen variant (G5). No variant is re-chosen; R1 / R2 are not developed.
  - **No validation or test label is read.** The existing refusals stay, and every new D3 command refuses any split
    other than dev (tested).
  - **Identification is not changed.**
    - I-1, I-2 and I-4 failed their pre-registered rules (D-067, D-071); reopening them would be a forking path.
    - The BHSA identification sensitivity is re-run on r2.1 instead.
  - The paper's classes are never a tuning target (class = paper agreement: report only).
  - Dev (already inspected at C2 and D1) is a sanity check, not an optimization set. **Exactly one r2.1 configuration
    is pre-registered here**; ablations are reported, never selected from.
  - G7, D4 and EA stay paused.
  - Commits are local, each with Ori's approval at `end-of-session`. No push and no tag, so Efrat's pin `s56-r1.3` is
    unaffected.
- *The r2.1 components.* Each is opt-in, and every r2.0 default stays byte-identical (tested).
  - **extract-r2.1** (`EXTRACT_VERSION` selectable; a new output id, so new folders):
    - **Generator.** `morph.analyses(root, template)` → host → {(kind, object suffix)}, from the same generator as
      `forms()`. `forms()` must stay equal to the union of hosts, so identification bytes are unchanged (tested).
    - **S1 (morph suffix object).**
      - When: a lexicon instance has no DO of any kind (noun, pronoun, suffix, passive subject), and every analysis of
        its host, under every member entry, is a finite kind (perf / impf / imp) with an object suffix.
      - Then: it gets a `DO` / `suffix` argument. Pronoun features come from the suffix ending.
      - Infinitives and participles are excluded.
    - **S2 (morph voice).**
      - Voice := `passive` (Simple `*_n`, nif'al) or `middle` (Intensive `perf_n`) when every analysis is of that kind.
      - Pre-registered fallback: if S2's BHSA precision on tokens whose lemma voice was `active` is below the
        threshold, S2 applies only to `unknown` / `mixed` tokens.
    - New columns `do_source` (`dicta` | `morph`) and `voice_source`.
    - `tree.arguments_sql` is unchanged, so its R1 / gold / nouns callers are unaffected.
  - **The BHSA component check** (`hebloc.loc.bhsa_morph`, `loc ident bhsa-morph`; the `pilot.bhsa` alignment,
    `bhsa_eval.MIN_ALIGN` = 0.8):
    - suffix truth = BHSA `prs` not absent and `vt ∈ {perf, impf, wayq, impv}`;
    - voice truth = BHSA `vs` → `bhsa_ident.STEM_VOICE`;
    - reported: precision / recall of Dicta's own flag (baseline), of S1, of S2, and of S2 on the `active`-lemma subset.
  - **score:** an added field `do_recall_corrected` (the passive-subject index rule of `diagnose.do_hit`). Existing
    fields and ledgers are unchanged.
  - **noun types v2** (`config/noun_types_v2.yaml`; v1 untouched; a registry {v1, v2}; `resolve --noun-types`; the path
    recorded in manifests):
    - **Lists.** `nouns-r3` (jobs `noun-<corpus>-r3`), from the r2.1 extracts: NOUN / PROPN heads of DO, passive
      subject and PP of lexicon instances (full view) that are **absent** from v1. v1's UNCLEAR rows are never
      relabelled.
    - **Cuts.** Mikra: every untyped argument lemma (n ≥ 1, ≤ 2,000). Modern and historical: 95% coverage of untyped
      argument tokens (≤ 2,000). Sizes are reported before any job runs.
    - **Ori's jobs.** Ori's Claude Code runs `noun-mikra-r3`, then `noun-{hazal,medieval,haskala}-r3`, with the pinned
      noun prompt and QC. The historical jobs do not block D3e.
    - **Modern via Efrat.**
      1. Ori builds the list.
      2. A scratch-clone rehearsal at `s56-r1.3` must show that Efrat's code creates `noun-modern-r3` from it with no
         release.
      3. If so, the list goes to her by Drive (new message M11). If it needs code, the Modern extension is deferred to
         G7.
      4. D3e does not wait: a later Modern job is merged as v2.1 and reported as an addendum.
    - **Conflict rule v2** (B6):
      - a type in one corpus vs UNCLEAR / abstained in another → the type (an abstention is not counter-evidence;
        112 lemmas);
      - type vs a different type → UNCLEAR (13 lemmas).
  - **resolver-r2.1** (`config/locative_resolver_r2.1.yaml`; `meta.version` checked against the code). **Instance
    outcomes are unchanged.**
    - The reason `complementary` is split into `complementary_two_sided` (both sides typed) and
      `complementary_one_sided` (one side typed, the other UNCLEAR).
    - A column `tier`: `strong` = complementary (both kinds) + `bare_np`; `weak` = `do_only_*` + `partitive` (= the
      D2 view (b) definition).
  - **classify r2.1 (strong-first).**
    - At each k the primary class uses the key's strong-tier A / B evidence when it has any; otherwise its weak
      evidence, with `class_basis = weak_only`.
    - The r2.0 all-evidence class is kept as `class_all_evidence`.
    - Identity logic is unchanged (only complementary instances give families). Verdicts are reported at m = 1
      (primary, the paper's criterion) and m = 2 side by side (`diagnose.identity_views`).
  - **Folders.** `roles-<v>.r21.ntv2` / `classes-<v>.r21.ntv2`; the legacy `roles-<v>` / `classes-<v>` mean r2.0 + v1.
    `--roles` selectors in score, diagnose, report, draws.
- *Sub-stages (one per session; each ends with `end-of-session`).*
  - **D3a:** this record + the STAGES rows (docs only).
  - **D3b:** extract-r2.1 + the BHSA component check → ★ Ori reviews AC2.
  - **D3c:** noun types v2 (lists, jobs, conflict rule, the Modern list to Efrat) → ★ Ori approves the file.
  - **D3d:** resolver / classify r2.1 (code + tests).
  - **D3e:** build, ablation and evaluation; `docs/S56_R2.md` §13 → ★ Ori decides on D4 / EA / G7.
- *Ablation ladder (attribution only; nothing is chosen from it).*

  | Step | Extract | Resolver | Noun types |
  |---|---|---|---|
  | L0 (the G6 baseline, existing) | r2.0 | r2.0 | v1 |
  | L1 | r2.1 | r2.0 | v1 |
  | L2 | r2.1 | r2.0 | v2 |
  | **L3 = the D3 candidate** | r2.1 | r2.1 | v2 |
- *Evaluation (each step).*
  1. BHSA component metrics.
  2. Dev silver per stratum (frozen sample, identified-only, supplement):
     - verb-clustered bootstrap CIs, as D2;
     - the §12.1 error categories;
     - every right → wrong item, listed with its cause.
  3. The 50 dev paper examples: precision by tier.
  4. Whole extracts, unlabelled:
     - UNDETERMINED share;
     - weak share of class-deciding evidence;
     - `weak_only` vs strong classes;
     - identity at m = 1 / 2;
     - class = paper (report only).
  5. The BHSA identification sensitivity, re-run on r2.1.
  6. Determinism, repo = package (Mikra in full + two Modern runs), `loc verify`, tests.
- *Acceptance criteria (D3 "accepted as the D4 candidate").*
  - **AC1 integrity:**
    - every artefact above is byte-identical;
    - r2.0 outputs reproduce exactly (Mikra re-extracted and re-resolved with the defaults = `050bcb214f`).
  - **AC2 components:**
    - S1 precision ≥ 0.95 and S2 precision ≥ 0.90 vs BHSA (aligned verses, lexicon instances);
    - a failing component is switched off for r2.1, never tuned;
    - recall is reported.
  - **AC3 dev sanity (not optimization):**
    - Mikra conditional DO recall (corrected rule) rises;
    - decided A / B precision on dev falls by at most one item in either corpus;
    - every right → wrong item has a stated cause.
  - **AC4 paper examples:**
    - no unexplained regression;
    - the strong tier keeps precision ≥ the r2.0 complementary rate (14 / 16).
  - **AC5 robustness:**
    - the Mikra UNDETERMINED share falls;
    - strong-first classes and m = 1 / 2 identity are reported for every key;
    - the BHSA identification sensitivity is re-run.
  - **AC6 reproducibility:** determinism, repo = package, `loc verify`, full tests, `hebloc check`.
  - If AC2 or AC4 fails, the affected component is dropped as pre-registered and reported. Nothing is iterated on dev.
- *Expected (honest).*
  - **Mikra DO extraction should improve.** Dicta flags 255 suffix objects vs 411 under BHSA identification; the
    corrected conditional DO recall is ≈ 0.51.
  - **Partitive false positives should fall:** a found suffix object removes the lone-מן reading.
  - **The instance-level gain is modest.** In R0 a new suffix object has no noun type, so it decides a frame only by
    one-sided inference from a typed PP.
  - **Noun-type gains are bounded:** most dev UNDETERMINED arguments are ANIMATE or UNCLEAR-typed, not untyped.
  - **Tiers do not change instance F1.** They make classes and identity rest on reliable evidence.
  - **Not fixable by D3:**
    - the supplement / NONPAPER strata;
    - arguments absent from the sentence (≈ 41% of Mikra tokens);
    - the AI-only labels;
    - validation / test used up.
- *Dependencies on Efrat.*
  - D3: only the optional `noun-modern-r3` job (M11).
  - After D3 (separate approvals):
    1. D4: a new sampler that excludes every drawn item (frozen samples, supplements, screens, the anchor, the paper
       verses, the G6 audit draw), and her sentence silver;
    2. then a smaller re-drawn audit (EA′);
    3. the release reaches her at G7.
  - EA stays on hold; the delivered `ori-g6` package is unchanged.
- *D3a checks.*
  - tests; `hebloc check`;
  - the hashes above;
  - pinned protocol files = `s56-r1.1`;
  - `src/` and `config/` unchanged (docs only).
- *Addendum, D3b (2026-11-24; Ori accepted the result in the same session).*
  - **Scope (Ori, Plan Mode):** S1 and S2 apply to **Mikra only**, the only corpus where AC2 can measure them. On any
    other corpus extract-r2.1 writes the r2.0 rows plus the source columns (`extract.MORPH_CORPORA`).
  - **Reading of "every analysis under every member entry" (fixed in the approved plan, before any run):**
    - each member entry must have at least one analysis of the host, else no decision;
    - `~` partners are not entries and are ignored.
  - **Code:** local commit `7fbf80e` (not pushed).
    - `morph.analyses()` / `decide()` read one generator. `forms()` is unchanged: its golden sha256 `908386f5…4810` was
      recorded before the refactor and is tested.
    - `extract --extract-version r2.1` (`--s2-scope`, `--no-s1`): S2 runs before the arguments, S1 after them; the
      columns `do_source` / `voice_source` are added.
    - `hebloc.loc.bhsa_morph` + `loc ident bhsa-morph`.
    - `score` `extraction.do_recall_corrected`.
    - 360 tests.
  - **AC1 part:** the r2.0 Mikra re-extract has the same id `mikra-lexicon-050bcb214f`, and its instances and
    arguments tables equal the frozen ones.
  - **The evaluation build** `mikra-lexicon-r21-8bcb9d883a` (S1 on, S2 all):
    - S1 added 583 suffix objects, and S2 decided 26 voices (12 changed);
    - every changed row has a morph source, and the arguments of untouched instances are identical;
    - a repeat build is byte-identical.
  - **AC2 result** (`data/loc/ident/bhsa-morph/mikra-bhsa-morph-9fd6a6aae6/`; 11,851 aligned instances):

    | Measure | Precision | Recall |
    |---|---|---|
    | Dicta's suffix flag (baseline) | 0.748 (220/294) | 0.189 |
    | S1 | **0.805** (462/574) | 0.396 |
    | Dicta ∪ S1 | 0.786 | 0.584 |
    | S2, all decisions | 0.731 (19/26) | — |
    | S2, active-lemma tokens | 0.571 (4/7) → the fallback applies | — |
    | S2, `unknown` / `mixed` scope | **0.200** (1/5) | — |

    → **S1 OFF** (< 0.95) and **S2 OFF** (< 0.90 in the fallback scope). The pre-registered extract-r2.1 flags are
    `s1 = false`, `s2_scope = off`, so on Mikra r2.1 = the r2.0 rows plus the source columns.
  - **Causes (descriptive only; nothing was re-decided):**
    - S1:
      - 95 of its 112 errors are finite verbs without a suffix. The generator reads a cohortative ה as a suffix
        (אזמרה, ואשלחה) and some nif'al forms as imperfect + suffix.
      - 13 errors are non-verbs (identification errors).
      - 86 of the 112 errors are on keys with a `~` partner. On keys without one, precision is still 0.939 (399/425)
        < 0.95: the outcome does not depend on the reading above.
    - S2: all 7 errors are `passive` on BHSA qal forms.
  - **Ori's decision:** the result is accepted; both components stay off. They are **not tuned or retried** (D-077:
    "a failing component is switched off, never tuned"). D3c is next (AUTO). D4, G7 and EA stay paused; no push.
  - **Correction:** two abbreviated hashes above were transposed (`changes.csv`, `FROZEN_SILVER.json`).
    - The files are unchanged: `config/` and `annotation/` show no diff from `ef1414a`.
    - The frozen ident manifest records `changes.csv` in full as `7d35217f…471ab9`.
    - `FROZEN_SILVER.json` was last committed in `0f23d7e`.
    - Every other D-077 hash matched.
- *Addendum, D3c (2026-11-24; Ori approved the scope, the code commit, checkpoint A and checkpoint B in the session).*
  - **Scope (Ori, Plan Mode): Mikra now, the rest later.**
    - v2 = v1 under conflict rule v2 + `noun-mikra-r3`.
    - The historical r3 extracts / lists / jobs and Efrat's `noun-modern-r3` are merged later as **v2.1** (an addendum,
      after D3e). This applies D-077's "the historical jobs do not block D3e"; the cuts are unchanged.
  - **Reading fixed before any run (Plan Mode):** v2 is built from the frozen noun-job files, not by editing v1.
    - `loc nouns build` merges them in a fixed order with the O3 merge (rule v1), then applies rule v2 to each
      `cross_corpus_conflict` row whose observations hold exactly one type other than UNCLEAR. Such a row takes that
      type, with `silver_status` `cross_corpus_type_over_unclear`, both corpora in `corpus_source`, and the v1 note
      kept.
    - The nouns-r3 lists count NOUN / PROPN heads of DO / PASSIVE_SUBJ / PP of the lexicon instances in the full view.
      They are made only from an extract-r2.1 lexicon output with S1 / S2 off, and they keep only lemmas absent from v1.
  - **Code:** local commits `0f275a9` (lists, build, registry `nouns.NOUN_TYPE_VERSIONS`, `resolve --noun-types`,
    folder `roles-<v>.ntv2`; 7 tests) and `cbfecb7` (the file + its registered sha256). 367 tests.
  - **AC1 part:**
    - Rule v1 over `noun-modern-r2`, `noun-mikra-r2`, `noun-hazal-r2`, `noun-medieval-r2`, `noun-haskala-r2` (O3 order)
      rebuilds `config/noun_types.yaml` **byte for byte** (`88fb829e…`).
    - Rule v2 on the same inputs changes exactly **112** lemmas and keeps **13** as UNCLEAR (= the D-077 counts).
    - The pre-registered extracts `mikra-lexicon-r21-e512b9346b` and `modern-lexicon-r21-9deeda7aaa` (S1 / S2 off,
      `--ident frozen`) have exactly the rows of `050bcb214f` / `809d3c3aef`. D3e reuses them.
    - `resolve` with the default on the Mikra r2.1 extract = the frozen r2.0 `roles-R0` exactly.
  - **Lists (checkpoint A, before any job):**
    - `mikra-nouns-r3-74940f4a88`: 519 lemmas (all n = 1; 100% of the untyped tokens).
    - `modern-nouns-r3-74940f4a88`: 2,000 lemmas (the cap binds: 66.1% of 294,591 untyped tokens; 95.9% of all
      2,419,531 tokens with v1).
  - **Job `noun-mikra-r3`:**
    - QC: κ(type) 0.842 [0.800, 0.882]; 12 / 12 chunks ok; 0 breaches / invalid / missing; no STOP.
    - Types: LOCATION 53 / LOCATUM 58 / ANIMATE 83 / UNCLEAR 325 (147 abstained). Final `65bb8691…db42`.
  - **`config/noun_types_v2.yaml`** `c9ddbac692a5774825c6d970909261714cb3cdab9688f790708ac0c9d15c7d69`, approved by
    Ori (checkpoint B) and registered:
    - 3,296 lemmas: ANIMATE 517, LOCATION 424, LOCATUM 672, UNCLEAR 1,683.
    - vs v1: 2,665 rows identical; the 112 take LOCATUM 63 / LOCATION 32 / ANIMATE 17; 519 new.
    - Typed (non-UNCLEAR) noun-argument tokens: Mikra 0.609 → 0.739, Modern 0.372 → 0.431.
    - SILVER, never gold. v1 is unchanged and stays the default.
  - **Smoke (Mikra r2.1, R0, nothing scored):** `roles-R0.ntv2`: 640 UNDETERMINED → A / B, 102 → AMBIGUOUS, 17
    A → UNDETERMINED. Description only; D3e evaluates.
  - **Modern via Efrat (D-077 step 2):**
    - In a scratch clone at `s56-r1.3`, her unchanged code creates `noun-modern-r3` from the list (2,000 items,
      `items_sha256` `c793b01f…936e`). So no release is needed.
    - The package: `data/outbox/ori-d3c/` (`D3C.json` `a5034b8e…751f`), message M11, her stage EN.
  - **Checks:** every D-077 hash unchanged; pinned files = `s56-r1.1`; `annotation/` unchanged; the only `config/`
    change is the new file; `loc verify` OK; `hebloc check` OK. No validation or test label was read.

- *Addendum, D3d (2026-11-24; Ori approved the plan, the local code commit `b401d52` and the two readings below).*
  - **Readings confirmed by Ori (fixed in Plan Mode before any code):**
    1. A "typed" side is a noun type other than UNCLEAR, so **ANIMATE counts as typed**:
       - `complementary_two_sided` = the DO and the chosen PP both typed;
       - `complementary_one_sided` = one of them UNCLEAR (this includes every R0 suffix / pronoun object).
    2. **Strong-first uses only strong evidence whenever the key has any (≥ 1 strong A / B instance), at every k.** At
       k = 2 / 3 this can give INSUFFICIENT_EVIDENCE where the weak evidence alone would decide (a stated limitation).
       At k = 1 (primary) it makes no difference.
  - **Other readings (plan):**
    - `tier` is read from the reason only: `strong` = the two complementary reasons + `bare_np`; `weak` =
      `do_only_*` (incl. `_multi_pp`) + `partitive`; NULL for NON_LOCATIVE / AMBIGUOUS / UNDETERMINED.
    - resolver-r2.1 is R0 only.
    - The classify version follows the resolver that wrote the roles.
    - `class_without_partitive` keeps its r2.0 definition.
    - `identity_verdict_m2` = strict families with ≥ 2 role-PP instances (= `diagnose.identity_views`).
  - **Code** (local commit `b401d52`, not pushed; 382 tests):
    - `config/locative_resolver_r2.1.yaml` (r2.0 values + the tiers; its version and tiers are checked against the
      code);
    - `resolve --resolver r2.1` → `roles-R0.r21[.ntv2]`;
    - classify-r2.1 adds `class_all_evidence`, `n_{a,b}_{strong,weak}` and `identity_verdict_m2`;
    - `--roles <R0|R1|R2>[.r21][.ntv2]` for classify, swap, stats, score (dev only: refused with `--choose`,
      `--final-test`, validation, test and human labels), diagnose (run id suffix; the D-076 id unchanged), draws and
      `ident bhsa-compare`.
  - **Checks:**
    - The r2.0 decision / typing SQL is byte-identical (sha256 in the tests).
    - New tests: every rule incl. `do_only_*`, `_multi_pp`, `multiple_bare_np`, `same_inherent_type`; rule zero by
      permutation for r2.1; the outcome invariance on both synthetic worlds; determinism; the refusals.
    - **Real data (scratchpad, nothing kept, nothing scored):** the frozen Mikra extract `050bcb214f` re-resolved and
      re-classified with the defaults gives roles (2 files) and classes (10 files) byte-identical to the frozen ones.
    - r2.1 + v2 on `mikra-lexicon-r21-e512b9346b` vs `roles-R0.ntv2`: 0 of 12,016 instances differ (outcome, indices,
      `decided_by`, types; reason after mapping back).
      - Tiers: strong 1,855 (A 1,264, B 591), weak 1,638 (A 963, B 675); complementary two-sided 714, one-sided
        1,014.
      - Classify smoke: 30 of 380 lexicon keys change class under strong-first (k = 1); 66 are `weak_only`.
        Description only; D3e evaluates.
    - Every D-077 hash unchanged (16 checked, incl. `noun_types_v2.yaml`); pinned protocol files = `s56-r1.1`;
      `annotation/` unchanged; the only `config/` change is the new file; `hebloc check` OK; `loc verify` OK.
    - No validation or test label was read.

- *Addendum, D3e (2026-11-24 / 25; Ori approved the D3e plan, the AC3 reading, the local code commit `3264f11` and this
  record). **Outcome: r2.1 is NOT accepted as the D4 candidate. r2.0 stays the primary §5 result.***
  - **Readings fixed in the approved plan, before anything was computed:**
    1. **AC3's DO-recall bullet is strict (Ori's choice):** it is met only if the Mikra corrected conditional DO recall
       rises. It cannot rise, because AC2 switched off S1 / S2 at D3b, so it is reported as NOT MET with that cause.
       The alternative ("not applicable") was rejected as a reading made after D3b.
    2. "Decided A / B precision falls by at most one item": precision_L3 ≥ (agree_L0 − 1) / decided_L0, per corpus.
    3. A right → wrong item's cause is generated from what changed in its instance (extraction / noun types / resolver
       reason), then checked by hand.
    4. The weak share of class evidence counts what the class uses (r2.0: all evidence; r2.1: strong-first).
    5. AC4's strong tier = complementary (both kinds) + `bare_np`; threshold 14 / 16.
    6. AC5's UNDETERMINED share = over lexicon instances, full view.
    7. The audit-draw profile under L3 is descriptive only.
  - **Code:** `hebloc.loc.ladder` + `loc diagnose ladder` (local commit `3264f11`, not pushed; 388 tests). The ladder is
    fixed in code (refuses any other input); `hebloc.loc.diagnose` is reused unchanged; dev silver only.
  - **Builds** on the clean HEAD `3264f11` with `--ident frozen`:
    - Mikra L1 / L2 classes, L3 roles / classes / report;
    - Modern L1 / L2 / L3 roles and classes, L3 report;
    - the BHSA extract on r2.1, `mikra-lexicon-bhsa-r21-05c786af93` (rows = `mikra-lexicon-bhsa-42ab7537e7`), L3 →
      `compare-R0.r21.ntv2`.

    Record: `data/loc/diagnose/ladder-d077-3264f11/` (`summary.json` `54ed5396…ae2c`). Full tables: `docs/S56_R2.md`
    §13.4.
  - **Acceptance criteria:**
    - **AC1 met:**
      - all 16 hashes above unchanged;
      - `config/` and `annotation/` unchanged since `ef1414a` apart from the two approved new files;
      - pinned protocol files = `s56-r1.1`;
      - the r2.0 Mikra re-extract has the id `050bcb214f`, and its tables and R0 roles are byte-identical;
      - L1 roles = L0 roles byte for byte;
      - r2.1 rows = r2.0 rows.
    - **AC2 NOT met** (D3b): S1 0.805 < 0.95; S2 0.200 < 0.90. Both off, never tuned.
    - **AC3 NOT met:**
      - Mikra DO recall 0.5075 → 0.5075 (strict);
      - **Modern decided precision 13/18 → 14/22 = 0.636 < 0.667**; Mikra 8/16 → 9/19 met;
      - every right → wrong item has a cause.
    - **AC4 met:** the strong tier on the dev paper examples 18/20 ≥ 14/16; 0 right → wrong.
    - **AC5 met:** Mikra UNDETERMINED 0.690 → 0.636; strong-first class and m = 1 / 2 verdicts for every key; BHSA re-run.
    - **AC6 met:** determinism (Mikra 26/26, Modern 64/64); repo = package (Mikra 26/26, two Modern runs 22/22 + 8/8
      parts); `loc verify`; tests; `hebloc check`.
  - **Attribution:**
    - L0 → L1: no change (S1 / S2 off).
    - L1 → L2 (noun types v2): every instance-level change. The Modern failure comes from 1 right → wrong item (MO0005,
      `same_inherent_type` after a v2 typing) and 3 newly decided wrong items (one weak do-only, two one-sided
      complementary), against 2 gains.
    - L2 → L3: no outcome changes. Strong-first reduces the weak share of class evidence (Mikra 0.47 → 0.06, Modern
      0.37 → 0.001).
  - **Decision (Ori, 2026-11-25):**
    - r2.1 is recorded as NOT accepted as the D4 candidate. The pre-registered criteria are not overridden.
    - r2.0 stays the primary §5 result. The G5 / G6 ledgers and every frozen artefact are unchanged.
    - The r2.1 outputs stay as a documented candidate. Strong-first classes and m = 2 identity may be reported as
      sensitivity views.
    - **D4, EA and G7 stay paused.** Before any further development, Ori reviews whether the current methodology is
      sufficient for the assignment (`project.pdf`).
    - No push, no tag.

### D-078 · §5 methodology review: Option A + the reporting-only items of B; the F1 track closed; the historical corpora next (H1) (2026-11-25) · accepted (Ori)
- *Why.*
  - **The review.** After D3e (D-077), Ori asked for a fundamental, read-only review of whether the §5 methodology is
    sufficient for the assignment. It is recorded in full in [S5_METHODOLOGY_REVIEW.md](S5_METHODOLOGY_REVIEW.md).
  - **Findings:**
    - `project.pdf` sets **no performance threshold**. P/R/F/Accuracy are required only for the §7 classifiers;
      our §5 evaluation is our own design.
    - The low instance-level macro-F1 (G6 clean R0: Mikra 0.156, Modern 0.230; agreement with SILVER) comes mostly
      from abstention (UNDETERMINED) and from strata the frozen identification cannot find by design.
    - Strong-tier decisions (complementary + bare NP) agree with the silver and with the paper about 85–90% of the
      time, on small samples.
    - Further F1 gains cannot be demonstrated: validation and test are used, the dev samples are tiny, and an LLM
      resolver scored against Claude-made silver would be partly circular.
    - **The real gap is coverage.** §5 requires "all the other corpora", and Hazal, Medieval and Haskala have no §5
      output. §1, §7, §8, §9 and §10 have not started.
    - `project.pdf` has no conflict with AI-only (SILVER) annotation: §5 asks for automatic classification and sets
      no annotation requirement, and §8 invites AI tools. The course's own AI policy is not in `project.pdf`; asking
      the lecturer is recommended (open item, Ori's call).
- *Decision (Ori).*
  1. **Option A + the reporting-only items of Option B.** r2.0 (resolver-r2.0, R0, `config/noun_types.yaml` v1, the
     frozen identification `--ident frozen`) stays the **primary** §5 pipeline for **all five corpora**.
     - **No further F1 optimization and no architectural redesign.**
     - **No D4.**
     - r2.1 (L1–L3), noun types v2 and their outputs stay as documented candidates and sensitivity sources, **never
       results**.
  2. **G5 / G6 unchanged.** `VALIDATION_CHOICE.json`, `FINAL_TEST.json`, the frozen extracts, roles, classes and
     reports, the silver jobs, `FROZEN_SILVER.json` and every config are kept byte-identical. The G6 figures stay the
     primary reported evaluation.
  3. **Exploratory status.** The following views were defined (D-076, D-077) **after** the G6 aggregates were known:
     - strong-evidence (strong-first) classes;
     - identity at m = 2 / 3 and the dominant-family view;
     - strong-tier versus weak-tier precision.

     In the report they are **exploratory sensitivity analyses, not confirmatory proof**. They are always shown next
     to the primary R0 result, never in its place, and every table and sentence that uses them says so.
  4. **Reporting-only additions** (built at O5 as report code; they change no rule, label, threshold or frozen
     output, and need no new annotation). Each is labelled primary or exploratory when it is built:
     - identity on the **paper's own** A/B verbs, beside identity on our A/B classes;
     - a **base-rate contrast**: preposition families by frame for A/B verbs, against the Location PP of A verbs and
       the Locatum PP of B verbs (fn 15);
     - template proportions per class against the paper (§4.1, §6.1);
     - Table 1 verbs never classed B (§3.2.1);
     - the §8 Modern Hebrew predictions;
     - per-corpus identity at m = 1 / 2 / 3;
     - **the cross-period table over all five corpora.**
  5. **Paused:**
     - **D4.**
     - **The old EA audit.** The 807-item draw `mikra-audit-0d6606657f` was delivered to Efrat as M9 and stays on
       hold and unchanged. Any other audit needs a separate decision.
  6. **G7 (CHECKPOINT 2) is not decided here.** That covers tag `s56-v1` for Efrat's E7–E12, the stage-2 split and
     the historical test silver. G7 stays a separate ★ stage. No tag and no push without Ori's approval.
  7. **Adi's responsibilities are unchanged.** The D-056 stage-2 split is still to be decided by Ori. See the
     feasibility evaluation below.
     - *Superseded by D-079 (2026-11-25):* Ori owns all of §5, and Adi has no §5 role.
- *Remaining mandatory deliverables (`project.pdf`):*
  - **§5:**
    - Hazal, Medieval and Haskala (H1);
    - the cross-period comparison;
    - the comparison with the paper (lists, examples, template proportions, Table 1, the §8 predictions);
    - the §5 statistics for all five corpora (O5);
    - the §5 write-up.
  - **§6:** Modern, all verbs (Efrat, E7–E12). It needs `s56-v1` (G7).
  - **§1:**
    - the paper summary (ch. 1–3);
    - the morphology / syntax background of each period, with exact sources;
    - the reading on classifiers and on Acc/P/R/F.
  - **§7:** a verb → category dataset; feature vectors (lexical, morphological, syntactic, word2vec); several
    classifiers; 10-fold cross-validation with Acc/P/R/F; analysis.
  - **§8:** integrating Dicta's LLMs or another AI tool. The existing SILVER work is an §8 asset; a local DictaLM on a
    small subset is optional.
  - **§9 report** and **§10 submission** (report, relevant data, relevant code).
  - Still open from M7: the wording of `docs/stats_analysis.md` (§4) awaits Ori's approval.
- *Next stage: H1* ([STAGES.md](STAGES.md) §3). The frozen pipeline runs on the historical corpora, with no method
  change:
  - `loc extract --corpus C --mode lexicon --ident frozen` → `loc resolve --variant R0 --ident frozen` →
    `loc classify --variant R0 --ident frozen` → `loc stats --variant R0 --ident frozen`;
  - then `loc verify`, a determinism rebuild and repo = package.

  The historical results are descriptive: no SILVER exists for these corpora, and parser accuracy was measured only on
  Mikra.
- *Feasibility evaluation: can Ori run all three corpora locally? Yes, technically, with no methodology change and no
  new infrastructure.* Read-only checks, 2026-11-25:
  - `loc extract` accepts any of the five corpora.
  - `Source.runs` reads the canonical runs, and all five are registered (`config/annotations.yaml`, D-049).
  - The tense inventory exists for every corpus (`data/loc/inventory_t/{hazal,medieval,haskala}{,_aux}.parquet`).
    `loc stats` reads the `_aux` table.
  - The frozen identification (lexicon + forms) is corpus-independent.
  - The unit map was built over all five corpora.
  - `noun_types.yaml` v1 includes the frozen historical noun jobs `noun-{hazal,medieval,haskala}-r2`.
  - The only Mikra-specific code paths (extract-r2.1 morphology, the BHSA override) are not used by r2.0.
  - **Size.** Verb tokens: Hazal 1,421,987; Medieval 709,747; Haskala 960,188. Together that is 3.09M, about 16% of
    Modern's 19,612,455. All of Modern took about 20 minutes (extract + resolve + classify), so the three corpora
    should take minutes each (an estimate, not yet measured).
  - **Not yet known.** No r2 extract has ever been made for these corpora, so corpus quirks are untested. Examples:
    Rambam is pre-tokenized; `prefix=X token=Y` artefacts; Aramaic and abbreviations in Hazal. They affect quality,
    not whether the commands run.
  - **What it would change for Adi** (Ori decides; nothing is changed here):
    - D-056 gives Hazal to Ori under both recorded split options. **H1 can therefore start with Hazal without
      touching Adi's share.**
    - Medieval and Haskala are Adi's under one option each. Running them centrally needs Ori's decision.
    - D-056's options also gave Modern to Adi, but Modern's §5 run was made centrally at C2 / G6. The options are
      already partly overtaken; this is a fact for the G7 decision, not a change.
    - **Options for Ori:**
      - (i) keep D-056: Adi runs her corpora with `s56-v1` (needs G7 and her M5-style workflow);
      - (ii) Ori runs all three centrally, and Adi takes another share (for example §1 period backgrounds or §7);
      - (iii) Ori runs all three, and Adi re-runs one historical corpus from the package as the D-056 cross-check
        (repo = package).
    - *Superseded by D-079 (2026-11-25):* Ori runs all three centrally in H1. Adi takes no share, and the repo =
      package cross-check is Ori's own: option (ii) without its "other share" clause.
- *Unchanged by D-078:*
  - code (`src/`), `config/`, `annotation/`, every frozen job, extract, ledger and hash (the 16 D-077 hashes);
  - the pinned protocol files (= `s56-r1.1`).

  Docs only. No run, no annotation, no push, no tag.

### D-079 · §5 ownership: Ori owns all of §5; Adi removed from §5; H1 = the three historical corpora, run centrally (2026-11-25) · accepted (Ori)
- *Why.* D-056 split §5 stage 2 between Ori and Adi, to be decided at CHECKPOINT 2 (G7). D-078 kept Adi's
  responsibilities unchanged and limited H1 to Hazal, with Medieval and Haskala left to Ori's decision (options
  i–iii). Ori has now made a final decision on ownership.
- *Decision (Ori).*
  1. **Ori is solely responsible for all of §5:** Mikra, Hazal, Medieval, Haskala and Modern.
  2. **Adi is removed from §5 entirely:** no stage-2 share, no cross-check (D-078 option iii is dropped), no
     computation and no deliverable. There will be no `docs/ADI_SECTION_5.md`, no M5-style §5 workflow for Adi and no
     `data/outbox/adi-s5/`.
     - This settles D-078's options as (ii) without its "other share" clause.
     - Adi's role in other sections is not decided here.
  3. **H1 = Hazal, Medieval and Haskala**, all three run centrally on Ori's computer with the frozen r2.0 pipeline
     (resolver-r2.0, R0, `config/noun_types.yaml` v1, `--ident frozen`), exactly as D-078 describes. No silver, no
     scoring, and no code, rule, threshold or noun-type change. Corpus quirks are reported, never fixed.
  4. **Gates** ([STAGES.md](STAGES.md) §3):
     - **O4** no longer merges anything. It becomes a coverage check after H1: all five corpora have frozen r2.0
       outputs (Mikra and Modern from G6, the three historical corpora from H1), and `loc verify` passes on each.
     - **O5** needs O4 + ★ Ori's approval. **It no longer waits for G7.**
     - **G7 stays paused and undecided** (D-076, D-078). It keeps two items only: tag `s56-v1` for Efrat's E7–E12,
       and the historical test-silver question. It no longer contains the stage-2 split, Adi's workflow,
       `ADI_SECTION_5.md` or message M5 (withdrawn).
  5. **Cross-checks move to Ori.**
     - D-056's repo = package check is run by Ori in H1 (a package re-extract of each historical corpus).
     - "Efrat's Modern paper-verb rows are byte-identical to stage 2's" now refers to Ori's G6 Modern extract
       (`modern-lexicon-809d3c3aef`).
- *Unchanged:*
  - Adi's completed M5 share (D-049), her identity in `hebloc.team`, `PARTNER_START.md` for her, and her `start` = an
    M5 status check (now permanently, not "until CHECKPOINT 2");
  - Efrat's role (§6 on Modern; the SILVER work, D-061);
  - S56-v1, `src/`, `config/`, `annotation/`, every frozen job, extract, ledger and hash (the 16 D-077 hashes);
  - **D4, the old EA and G7 stay paused.**

  Docs only (stage P4). No run, no annotation, no push, no tag.
- *Supersedes in part:* D-056 ("Stage 2 (§5)", Adi's `start`) and D-078 (item 7, the options for Adi). Each carries a
  dated note; the original text is kept.

### D-080 · O5: no audit at O5; O5 split into O5a (statistics) and O5b (write-up); the status labels of the §5 tables (2026-11-25) · accepted (Ori)
- *Why.* The O5 row of [STAGES.md](STAGES.md) §3 still listed "the class / identity audit ids of every corpus → Efrat
  (stage EA)", but D-078 item 5 says the old EA stays paused and that "any other audit needs a separate decision". O5
  was also too large for one session (a new report module, its run and the full `docs/SECTION_5.md`). Ori decided
  both at the O5 `start` (2026-11-25), in Plan Mode, before anything was built.
- *Decision (Ori).*
  1. **No audit at O5.**
     - No draw is made and nothing goes to Efrat.
     - The S56-v1 class / identity error-analysis audit (EFRAT_SECTION_6 §5.5, §5.6) is **not run**. The §5 write-up
       states this as a limitation.
     - The exploratory m = 2 / 3 and strong-evidence views are robustness evidence, never proof.
     - The old EA (the 807-item draw `mikra-audit-0d6606657f`, M9) stays paused and unchanged.
     - Any later audit needs its own decision.
  2. **O5 is split:**
     - **O5a** = the report code (`hebloc.loc.section5`, `loc section5 run`), its tests, one central run on a clean
       commit and the tables in `results/loc/section5/`;
     - **O5b** = `docs/SECTION_5.md`, written from those tables, then ★ §5 COMPLETE.
  3. **Status labels** (approved at checkpoint A). Every O5a table has a `status` column:
     - `primary`: S56-v1 on r2.0 R0, k = 1, m = 1 (D-078 item 1);
     - `sensitivity`: pre-specified in S56-v1 (k = 2 / 3, the curated view);
     - `descriptive`: a D-078 item 4 reporting-only addition (counts, no test);
     - `exploratory`: the D-078 item 3 views (m = 2 / 3, the dominant family, strong-first classes);
     - a column whose name starts with `expl_` is exploratory whatever the row's status. That includes the
       strong-evidence Modern class in the §8 table, an addition Ori approved at checkpoint A.
  4. **Reading of the O5a tables (Ori, checkpoint B):** they are approved as **reproducible outputs of the frozen
     pipeline, not as independently validated linguistic conclusions.**
- *Requirements for O5b (Ori, checkpoint B).* `docs/SECTION_5.md` must:
  1. distinguish the pipeline's classifications from established linguistic facts;
  2. present the **eight** Modern Hebrew disagreements with the paper's §8 "lost alternation, Frame A survives"
     prediction as **unresolved findings, not proof that the paper is wrong**, with their evidence counts and
     uncertainty;
  3. discuss explicitly the possible causes: resolver errors, lexical sense differences, identification ambiguity;
  4. separate the **4** Table 1 violations on a verb's own key (with or without `~` partners) from the **17**
     combined-key cases (a Table 1 verb joined with another lexicon entry);
  5. keep the primary results primary and label every exploratory sensitivity analysis;
  6. name the conclusions that need further auditing before stronger claims can be made.

  O5b changes no pipeline, runs no new experiment and starts no audit.
- *Result of O5a* ([S56_R2.md](S56_R2.md) §17): code `4f977fd` (local); run `data/loc/section5/section5-o5-4f977fd`
  (manifest sha256 `ca6aef82…a40c`) = `results/loc/section5/`. Reconciliation OK in all five corpora; determinism
  16 / 16 files; `loc verify` OK; every frozen artefact unchanged.
- *Unchanged:*
  - S56-v1, `config/`, `annotation/`, every frozen job, extract, ledger and hash (the 16 D-077 hashes);
  - the G5 / G6 results;
  - **D4, the old EA and G7 stay paused.**

  No push, no tag.

### D-081 · O5b: the §5 chapter in Hebrew; report-only figure and evidence scripts outside `src/` (2026-11-28) · accepted (Ori)
- *Why.* O5b writes the §5 chapter (`docs/SECTION_5.md`) from the verified O5a tables. Its figures and its numeric
  traceability need code. The O5b completion check keeps `src/` unchanged, so that code must not enter the pipeline.
- *Decision (Ori, approval of the O5b plan).*
  1. **Figures:** a standalone report script `scripts/section5_figures.py`. It reads only `results/loc/section5/*.csv`
     and writes `results/loc/section5_figures/`: five figures (PNG 200 dpi + SVG), the plotted values
     (`figure_data/`) and `manifest.json` (sha256 of inputs, outputs and script). It is deterministic: two runs give
     identical bytes.
  2. **Evidence map:** `scripts/section5_evidence.py` computes every number the chapter may cite, by code, with its
     source, selector and field → `results/loc/section5_figures/evidence_map.csv` (+ `.md`). It is the basis of the
     traceability table and of the QC check (`scripts/section5_qc.py`).
     - Four aggregate-only JSONs from `data/` are copied byte for byte (sha256 recorded) to
       `results/loc/section5_figures/evidence_sources/`, so that every cited number lives in the repo:
       - the G6 test scores;
       - the D-076 diagnosis summary;
       - the BHSA comparison summary.
     - They hold counts and rates only.
  3. **Format:** `docs/SECTION_5.md`, in Hebrew, right to left. Word / PDF formatting waits for the §9 report.
  4. **AI disclosure** (as revised before CP3, below): the chapter's method section explains that the SILVER labels
     and the noun-type list were made by an AI model, not by people, and were not reviewed by a person, so every
     comparison is agreement, not accuracy. It claims no human annotation or review that did not take place, and
     it does not describe the AI tools' tasks. The final report gets a one-line acknowledgment of AI assistance,
     subject to any course disclosure requirement.
- *Editorial revision before CP3 (Ori, 2026-11-28).* The CP2 draft (about 5,300 words of prose, 13 tables, 5 figures,
  plus a 368-row appendix) was cut to what project.pdf §5 / §9 / §10 require:
  - `docs/SECTION_5.md`: nine sections, about 3,800 words of prose, 6 tables, 3 figures (F3 identity, F4 base rate,
    F5 lost alternation). No internal stage names, gates or commits.
  - `docs/SECTION_5_SUPPLEMENT.md`: method details (the resolver variants and the R0 choice, the evaluation split),
    the moved tables and figures (F1, F2), the exploratory details, the traceability table (generated) and the
    reproduction notes.
  - `scripts/section5_qc.py` checks the tags in both files and writes the traceability table into the supplement.
  - The figure labels use the chapter's terms ("המערכת", "נקבע"; never "צינור"); the figures stay deterministic.
  - `.gitattributes`: `results/loc/section5_figures/** -text`, so that git never rewrites the bytes hashed in
    `manifest.json` and `evidence_sources/COPIES.json` (the repo's convention for hashed artefacts).
- *Finding at CP1 (method note).* matplotlib 3.11 lays text out with the Unicode bidi algorithm. A first draft of
  the figure script reordered the Hebrew by hand, which reversed every label. The bug was found by a pixel test
  (rendering raw "אב" puts ב on the left) and removed: labels are now passed in logical order. The script refuses
  matplotlib < 3.11.
- *Unchanged:* `src/`, `config/`, `annotation/`, `results/loc/section5/` and every frozen artefact; D4, EA and G7 stay
  paused. No push, no tag.
- *Superseded in part by D-082 (2026-11-28):* Ori opened G7. D4 and EA stay paused.

### D-082 · G7 = CHECKPOINT 2: release R2 as tag `s56-v1` for §6; no historical test silver; the tag pin without a code change (2026-11-28) · accepted (Ori); the tag and the push wait for Ori's final release approval
- *Why.* §5 is complete (O5b, D-081). G7 (paused since D-076; a separate ★ stage, D-078) keeps two items only (D-079):
  tag `s56-v1` for Efrat's E7–E12, and the historical test-silver question. Ori opened G7 at `start` on 2026-11-28 and
  decided both items in Plan Mode.
- *Decision (Ori).*
  1. **No historical test silver.**
     - Hazal, Medieval and Haskala stay **descriptive**, as `docs/SECTION_5.md` states.
     - SILVER agreement is reported for Mikra and Modern only.
     - Why: §5 was approved complete with this status. A historical sample would need new frozen draws, new silver
       jobs and new scoring, and would reopen the approved chapter.
     - §5 stays COMPLETE; `SECTION_5.md` and its supplement are unchanged.
  2. **R2 = the frozen r2.0 pipeline, unchanged.** No `src/`, `config/` or methodology change at G7. Its parts:
     - extract r2.0;
     - the G4 identification (`--ident frozen`, `lexicon_sha256` `74940f4a…`);
     - resolver-r2.0, variant R0 (G5);
     - `config/noun_types.yaml` v1 (`88fb829e…`);
     - the unit map `config/verb_units.yaml` (`37837aab…`);
     - the function list (`8bd81ac1…`).

     r2.1, noun types v2, R1 / R2 and extract-r2.1 stay in the code as sensitivity sources only (D-078). Efrat does
     not use them.
  3. **Efrat's R2 commands name the frozen choices explicitly:** `--ident frozen` on `extract` / `resolve` /
     `classify`, and `--variant R0`. The noun types are the default (v1). The defaults are not switched; D-072 left
     this to G7.
  4. **The tag pin (EFRAT_SECTION_6 §7 I2, "the commands refuse to run unless the code is at tag `s56-v1`") is
     implemented without a code change.**
     - `R2_TAG` is defined (`src/hebloc/loc/__init__.py`), but the commands refuse only a dirty tree
       (`hebloc.loc.manifest.require_clean`).
     - The pin is enforced in two places:
       - **Efrat's E7 check** `git diff --quiet s56-v1 HEAD -- src/ config/` (STOP S2 on failure);
       - **Ori's check at E-done** that every delivered manifest has `git_tag = s56-v1` or a docs-only descendant
         (`git_commit` with `src/` and `config/` equal to the tag) and `dirty = false`.
     - The release notes state this as the exact meaning of I2.
  5. **Labels left as they are.** The fixed "PROVISIONAL" in `report.md` and in some CLI help texts ("PROVISIONAL
     until R2") is a label only (O4). Changing it would change `src/`.
  6. **§5 deliverables for Efrat.**
     - **Tracked in git (she gets them with the tag):**
       - `docs/SECTION_5.md` and `docs/SECTION_5_SUPPLEMENT.md`;
       - `results/loc/section5/` (the tables, CSV + JSON);
       - `results/loc/section5_figures/` (figures, plotted values, evidence map);
       - `scripts/section5_*.py`;
       - the ledgers `annotation/gold/{VALIDATION_CHOICE,FINAL_TEST}.json` and `EXPOSURE.csv`;
       - the frozen pipeline (`src/`, `config/`).
     - **Not tracked** (`data/`, never git):
       - the five frozen extract folders (Mikra, Modern, Hazal, Medieval, Haskala);
       - `data/loc/section5/section5-o5-4f977fd` (= the tracked `results/loc/section5/`).

       §6 does not need them: E8 rebuilds Modern from her package, and the chapter cites only tracked files.
       **Ori, checkpoint A: nothing travels by Drive.** Efrat reproduces the data she needs from her own package.
  7. **Sequence** (STAGES.md §3, G7):
     - **A:** these docs, reviewed by Ori before any commit → local commit C.
     - **B:** a rehearsal of Efrat's E7–E9 path at C in a scratch clone, plus a publication-hygiene inspection of the
       **complete history of every unpushed commit** (corpus text, SILVER labels or transcripts, sensitive data,
       accidental files).
     - **C:** only after **Ori's explicit approval of the final release**: annotated tag `s56-v1` → C, a docs-only
       announcement commit (the expected values from B), push, message M4.
     - Any unexpected difference in A–C is a STOP for Ori, never an automatic fix.
- *Unchanged:*
  - S56-v1 and every frozen job, extract, ledger and hash (the D-077 list);
  - the pinned protocol files (= `s56-r1.1`), `pyproject.toml` and `uv.lock` (= `s56-r1.2`);
  - **D4 and the old EA (807 items) stay paused**; EN (`noun-modern-r3`) stays optional;
  - Adi has no §5 role (D-079).
- *Addendum (2026-11-28): checkpoints B and C (Ori approved both).*
  - **Rehearsal at C `0d6b169`**, in a clean scratch clone (`main` at `4e9e29f` = origin, a scratch-only stand-in
    tag, no remote), with Efrat's exact E7–E9 commands. The results:
    - E7 git checks pass; `hebpack.verify` OK; `loc lexicon check --ident frozen` `74940f4a…`.
    - Tests: 361 passed, 29 skipped, **2 failed** only because the clone has no `corpora/` and no `data/catalog/`
      (`test_all_five_corpora_present`, `test_integrity_catches_double_canonical_analysis_and_text_mismatch`). The
      same code passes 392 / 392 on Ori's computer. **Efrat must pass the full suite in her own environment.**
    - E8 from the package: `modern-all-verbs-66a5e7f8a7`, identical to Ori's repo-built extract (all 27 instances +
      27 arguments files byte-identical, guarantee 1). Its lexicon subset (2,073,863 instances), their arguments
      (2,889,946) and their R0 roles equal `modern-lexicon-809d3c3aef` exactly (guarantee 2). `loc verify` OK × 3.
    - The E9 draws and jobs were made (`create` only, nothing stepped); their ids and hashes are in STAGES.md §6.
  - **Isolation test (SG1).**
    - With the default model `haiku` it **failed twice**: the session skipped the mandatory canary reads
      (`attempted: false`), with no violation. The same skip had happened once on 2026-11-21 (a2; a3 then passed).
    - Ori chose one diagnostic run with `--model opus`. It reported `ok`, with both canary reads attempted and denied.
    - **That is evidence for `opus` only, not a Haiku pass.**
    - **Compliance:**
      - the pinned protocol (§2, §9) requires only that `isolation-test` reports `ok`, and names no model;
      - D-061 D-i fixes `opus` for every real pass;
      - `--model` is an option of the released code.

      E7 therefore names `--model opus`, run once; a non-ok result is a STOP. No code or pinned file changed.
  - **Publication hygiene**, over every blob version introduced by the 33 unpushed commits (214 versions, 80 paths,
    including files later deleted):
    - no forbidden path or type (corpora, `data/`, SILVER labels, passes, transcripts, access logs, sheets, course
      documents);
    - no blob over 1 MB; no secret;
    - no new author email; the one personal path (`C:\Users\Ori`) was already public;
    - **0 corpus-text spans of 8 or more words** against all five corpora (positive control: 30 / 30 planted
      corpus 8-grams found);
    - the ledgers and evidence JSONs hold aggregates only;
    - `tests/test_repo_hygiene.py` passes.

    Re-run on D before the push.
  - **Release:** a docs-only commit D (this addendum, the §6 announcement with the expected values, the E7 changes),
    then the annotated tag `s56-v1` → D (Ori: on D, not C), pushed with `main`.

### D-083 · §6 completion: Efrat owns §6 end to end; publication by one pull request from her fork; restricted data stay off GitHub with a private backup; a light merge check replaces E-done (2026-12-01) · accepted (Ori)
- *Why.*
  - Ori wants Efrat to own §6 completely and does not want to receive data folders by hand without a technical or
    scientific reason. What matters to him is that GitHub and both computers are in sync once §6 is done.
  - No such reason remains:
    - E8 is deterministic, and its expected ids, counts and hashes come from Ori's own run at the tag (D-082,
      checkpoint B). A matching manifest is the recomputation.
    - The review and template SILVER are §6 analysis inputs that only Efrat reads (PROTOCOL_R2 §3). The SG2 rule
      "receive before any read" protects only silver that Ori's code scores.
  - Two inconsistencies:
    - The E9 row says AUTO, but the §6 announcement said "`deliver` → M2". Efrat followed the announcement and sent
      Delivery 8 (`review-modern-91ce1bb5ed`, `template-modern-bf11721467`).
    - The pull rule took docs-only commits while her runs needed HEAD at the tag. A manifest records `git_tag` from
      `git tag --points-at HEAD` (`hebloc.loc.manifest.git_state`), so a docs-only descendant records `null`. She
      reset to `s56-v1`, which is correct.
  - The repo gives partners no write access, and only Ori pushes (D-041). A pull request from a fork keeps `main` and
    the tags under Ori's control.
- *Decision (Ori).*
  1. **Responsibility.** Efrat owns all of §6:
     - the computations, statistics, tables and figures;
     - the scientific analysis;
     - a complete Hebrew chapter `docs/SECTION_6.md`, a supplement `docs/SECTION_6_SUPPLEMENT.md` if needed, and
       their review PDFs.

     She approves her own analyses (Plan Mode). The chapter replaces the English `REPORT.md` of EFRAT §9.3 step 5 and
     keeps its required content: research question, method, results, limitations (including the resolver's agreement
     with the Modern test silver) and feedback to §5. Ori integrates the chapter into the §9 report.
  2. **The conventions of §5 apply** (D-081, `docs/SECTION_5.md`):
     - Hebrew, right to left, only what project.pdf §6 requires; technical detail goes in the supplement;
     - every number traceable to a committed table;
     - every table carries a status label (primary / sensitivity / descriptive / exploratory, D-080);
     - SILVER comparisons are "agreement", never "accuracy";
     - the AI disclosure of D-081 item 4;
     - no internal stage names, gates or commits in the chapter;
     - figures are deterministic, with Hebrew labels in logical order (matplotlib ≥ 3.11).
  3. **No intermediate deliveries.** E9 continues straight to E10.
     - **Delivery 8 is not received**: no stage R, no `FROZEN_SILVER.json` record. Ori's code never reads these
       labels. It stays where Efrat put it, as a second copy.
     - M2 by Drive / OneDrive / USB ends for §6 (EA and EN keep it if they are ever reopened).
  4. **The tag during the computations.** From E7 until every §6 output exists (the end of E11):
     - her checkout stays at `s56-v1`, on branch `main` (never a detached checkout);
     - `start` fetches and reads the announcements with `git show origin/main:<file>`, but skips the docs-only pull.

     **The D-082 rule is unchanged:** an output made at a docs-only descendant (`src/` and `config/` equal to the
     tag, `dirty = false`) stays valid and is never rerun for that reason.
  5. **Publication = E12 = one pull request from Efrat's fork** to `main`.
     - **Permitted, as added files only:**
       - `docs/SECTION_6.md` and `docs/SECTION_6_SUPPLEMENT.md`;
       - `docs/pdf/SECTION_6.pdf` and `docs/pdf/SECTION_6_SUPPLEMENT.pdf`;
       - `results/s6/**`: tables (CSV / JSON), figures (PNG / SVG), copies of the E8 and E9 `manifest.json` files, and
         `RESTRICTED_DATA.json`;
       - `scripts/section6_*.py`.
     - **Never:**
       - `src/`, `config/`, `annotation/`, `tests/`, `corpora/`, `data/`, `pyproject.toml`, `uv.lock`;
       - any existing file (the shared docs, the §5 files, `.gitattributes`);
       - parquet files, SILVER label / pass / job files, `items.json`, transcripts, access logs, QC files;
       - any file over 2 MB;
       - corpus text: no span of 8 or more corpus words. Tables hold ids, lemmas, counts and rates only.
     - **Hygiene before anything is pushed.** `scripts/publication_hygiene.py --range origin/main..section6 --profile
       s6` must report PASS, and `tests/test_repo_hygiene.py` must pass. Both run on every commit of the branch, not
       only on the final tree.
       - GitHub keeps a pull request's commits in the base repository (`refs/pull/<n>/head`), even after a force-push
         or a deleted fork. A restricted file that reaches the fork or the pull request cannot be fully withdrawn by
         us.
       - Nothing is pushed before PASS. If restricted content ever reaches GitHub: STOP and tell Ori.
     - **Git procedure** (EFRAT §9.3 step 6):
       1. pull `main` fast-forward;
       2. branch `section6`;
       3. commit with her GitHub noreply email;
       4. hygiene PASS;
       5. `gh repo fork --remote --remote-name fork` (`origin` stays the shared repository);
       6. `git push fork section6` (that branch only, never tags);
       7. `gh pr create` against `main`.
     - Her STOP rules S7 / T7 allow exactly this, and nothing else: commits on the local `section6` branch and pushes
       of it to her fork.
  6. **Restricted data: off GitHub, backed up privately.** Before the pull request:
     - an archive of `data/outbox/efrat-s6/`, holding every frozen SILVER job (including the two E9 jobs; Delivery 8
       already put them there), plus any of her own `data/` files that quote corpus text;
     - stored in her private cloud storage, not shared publicly, available to Ori on request;
     - checked by reopening it and comparing its files' sha256.

     `results/s6/RESTRICTED_DATA.json` records, without labels, texts or links:
     - every §6 SILVER job's id, task, item count, `items_sha256`, the sha256 of its `FROZEN.json` and final file, and
       `accepted_stop`;
     - the archive's name, bytes and sha256, and where it is kept ("Efrat's private cloud storage");
     - the E8 output ids and their manifest sha256 (reproducible from the package at `s56-v1`; not backed up).
  7. **Acceptance = Ori's merge check.** It replaces the E-done recomputation, the Drive review and the stage R of
     §6. No data are handled:
     1. `git fetch origin pull/<n>/head:pr-s6`, then `publication_hygiene.py --range origin/main..pr-s6 --profile s6`
        → PASS (paths, add-only, size, secrets, user paths, corpus text, with its positive control);
     2. **provenance from the committed manifests:**
        - `git_commit` = the tag commit `f0f8b71` (or a D-082 docs-only descendant), `dirty` false;
        - E8 ids, counts and `classes-R0` hashes = the §6 announcement;
        - E9 job ids and `items_sha256` = the announcement;
     3. **reading:** `SECTION_6.md` and the PDFs keep the conventions of item 2, and the PDFs come from
        `scripts/review_pdf.py` with "CHECKS OK".

     Then a **squash merge** (one commit on `main`), and **§6 is COMPLETE**. A finding is a review comment: Efrat
     fixes it on her branch and passes the hygiene check again before she pushes.
  8. **Synchronization after the merge.**
     - Ori: `git pull --ff-only`, then a docs-only record commit (STAGES, HANDOFF, CLAUDE.md, roadmap), pushed, then
       message M14.
     - Efrat: `git switch main`, `git pull --ff-only`, `git branch -D section6`; optionally delete the fork.
     - Both: `git rev-parse HEAD` = `git rev-parse origin/main`; `git status --porcelain --untracked-files=no` empty;
       `git show-ref --tags` = `git ls-remote --tags origin` (`s56-v1` → `8daf26e`). Untracked `data/` stays.
  9. **Tools** (report-only, outside `src/`, like D-081):
     - `scripts/publication_hygiene.py`: the D-082 checkpoint-B inspection, generalized. It covers forbidden and
       permitted paths, add-only, size, secrets, user paths and corpus 8-grams against `data/units` or the package's
       `data/sentences`, with a built-in positive control. Tested: a planted 21-word Modern sentence, a modified
       shared doc and a non-permitted path → FAIL; `s56-v1..origin/main` → PASS; control 10 / 10; 36 s.
     - `scripts/review_pdf.py`: the review-PDF build of the §5 PDFs, generalized. It rebuilds
       `docs/pdf/SECTION_5*.pdf` pixel-identical (0 changed pages of 11 + 22).
     - `.gitattributes`: `results/s6/** -text` (hashed artefacts, as for the §5 figures).
- *Unchanged:*
  - `s56-v1` (`8daf26e` → `f0f8b71`), `src/`, `config/`, `annotation/` and every frozen artefact; the pinned silver
    protocol; the D-082 docs-only-descendant rule;
  - §5 COMPLETE: `SECTION_5*.md`, `results/loc/section5*/`, `docs/pdf/SECTION_5*.pdf`;
  - **D4 and the old EA stay paused**; EN stays optional; Adi has no §5 role (D-079).
- *Addendum E-done (2026-12-01): ★ §6 COMPLETE.*
  - **M13:** pull request #1 from `efratbou:section6`, commit `68172d5`, one commit whose parent is `254751a` (then
    `origin/main`). Backup `efrat-s6-restricted-20261201.zip`, 7,698,158 bytes, 4,612 files, sha256
    `e5ec11290b4865a995010536968e1f0cb18083128a5ce76cd3d663ca9ac0dc54`.
  - **Ori's merge check (item 7; read-only, no data handled, nothing recomputed): all PASS.**
    1. **Hygiene.** `publication_hygiene.py --range origin/main..68172d5 --profile s6` on Ori's `data/units`:
       - **PASS**: 72 paths, all added, all in the permitted paths, largest 1.83 MB;
       - 7,728 Hebrew 8-grams, positive control 10 / 10;
       - only her noreply email.
    2. **Provenance.**
       - **E8 manifests:** `git_commit` `f0f8b71`, `git_tag` `s56-v1`, `dirty` false, `dev_override` false. The ids,
         counts and the three `classes-R0` parquet sha256 values = the §6 announcement of 2026-11-28.
       - **E9:** the draws `modern-review-9db391c893` / `modern-template-f1a58cb0a3` and the jobs
         `review-modern-91ce1bb5ed` / `template-modern-bf11721467`, with their `items_sha256` = the announcement.
       - **`RESTRICTED_DATA.json`:** 19 jobs, ids and hashes only. The final-file sha256 of the 16 received jobs =
         `FROZEN_SILVER.json`. The other 3 were never received: Delivery 8 (item 3) and the optional EN job
         `noun-modern-r3`.
    3. **Reading.**
       - **The chapter:** `docs/SECTION_6.md` covers both project.pdf §6 bullets, the limitations (agreement with
         the Modern test silver, 0.230 = G6) and the feedback to §5, and keeps the D-081 conventions.
       - **Traceability:** `section6_qc.py --no-write` on the extracted tree: QC OK (386 tagged values, 0 errors,
         0 untraced).
       - **The PDFs (8 + 23 pages):** fonts embedded, no local path, footers = page numbers, the Markdown's words
         and numbers all in the text layer; pages viewed.
       - **The §5 copy:** `results/s6/evidence/evidence_sources/modern-test.score.json` = Ori's committed §5 copy
         (`5438d717…`).
  - **Squash merge** by Ori on GitHub: `0c44175`. Its tree = the reviewed `68172d5` (tree `b8b819c`). `src/` and
    `config/` = `s56-v1`; `annotation/`, `tests/`, the §5 chapter, PDFs, scripts and `results/loc/` unchanged; fast
    test suite passed on the merged `main`.
  - **Non-blocking notes (no review comment; §5 and §6 not reopened):**
    - In Table 6.5, the semantic field, path / mereological, manner and spatiality are "not determined"; they are
      discussed only as interpretation. EFRAT §5.9(3) calls them a framework, not expected results.
    - §6 feedback item 3 (`מוש.C`, `מלק.S`) is a suggestion only; §5 stays COMPLETE (D-078).
  - **Known tool issues, recorded and not fixed:**
    - `publication_hygiene.py` crashes when it prints its summary to a piped cp1252 console. The scan itself is
      complete; run it with `PYTHONIOENCODING=utf-8`.
    - `review_pdf.py`: Edge returns before the PDF is written, and a relative `--out` path fails. Efrat used an
      absolute `--out` and a wrapper that waits for Edge.
    - `gh repo fork <repo> --remote` is rejected by gh 2.106. Efrat added the `fork` remote by hand.
  - **"Efrat cannot see the §5 PDFs": a checkout state, not a synchronization gap.**
    - The PDFs came with `18d0f24` (2026-11-29), after `s56-v1` (`f0f8b71`). Item 4 kept her checkout at the tag
      through E11, and `start` skipped the docs-only pull, so her working tree had no §5 PDFs during the §6 work.
    - Her `section6` tree held both PDFs with the same blobs as `origin/main`. Before the merge, Ori's `main` =
      `origin/main` = her fork's `main` = `254751a`, and local tags = remote tags.
    - A second, independent cause: Claude Code's Read tool cannot render PDF pages on Windows without poppler
      ("pdftoppm is not installed"). The file exists, but the tool cannot show it. Open it in Edge, or extract the
      text with PyMuPDF.
    - Her M14 sync (item 8) brings all four PDFs.
  - **Item 8 met (2026-12-01):** record commit `0ad9ea3`. Ori and Efrat both report HEAD = `origin/main` = `0ad9ea3`,
    no tracked changes, local tags = remote tags, and all four review PDFs present at the expected sizes.

### D-084 · The final submission package (§9–§10): a separate, clean, compact package; requirement recorded, cleanup deferred (2026-12-01) · accepted (Ori)
- *Why.* The repository holds the full working record: internal workflow documents, the stage tracker, the
  decisions log, abandoned or superseded experiments, silver prompts and protocols, and partner instructions. That
  is right for reproducibility and team work, but it is not what a reader of the submission needs. project.pdf §10
  asks for the report, the relevant data and the relevant code.
- *Decision (Ori).*
  1. **At the final submission stage (§9–§10), prepare a separate, clean, compact submission package.** It holds
     exactly:
     - the required academic report;
     - the research code;
     - its dependencies (lock file / requirements);
     - the results the report cites;
     - reproduction instructions.
  2. **Left out of the package:**
     - internal workflow documentation (stage tracker, handoffs, partner and session instructions, message
       templates);
     - abandoned or superseded experiments;
     - temporary files and duplicate artefacts;
     - prompts and agent logs.
  3. **Kept in the package:**
     - the required AI disclosure (D-061, D-081 item 4);
     - scientific transparency: methods, status labels, SILVER = agreement, limitations;
     - reproducibility: pinned code version, manifests and hashes, the commands that rebuild every cited table.
  4. **The package is built from the repository, never by deleting from it.** The repository and its history stay
     the complete record. No corpus text or restricted data enter the package (D-034, D-042, D-083 item 6).
  5. **Not now.** No cleanup, selection or packaging before Ori opens §9–§10. The package's exact contents are
     planned then (Plan Mode) and approved by Ori.
- *Unchanged:* §5 and §6 COMPLETE; §1, §7, §8, §9 and §10 not opened; D4 and the old EA paused.
- *Addendum (2026-12-01, approved by Ori): editorial decisions for integrating §5 and §6 into the §9 report and the
  §10 package.* For future use only: no editing, cleanup, packaging or analysis now.
  - **Principles.**
    - The final report is **one document**. The four review PDFs (`docs/pdf/SECTION_5*.pdf`, `SECTION_6*.pdf`) are
      not submitted as they are.
    - The report is assembled at §9 **from** the completed chapters. `docs/SECTION_5*.md`, `docs/SECTION_6*.md`, the
      review PDFs, `results/**`, `scripts/**` and every research artefact stay unchanged in the repo. All cuts below
      apply only to the assembled report.
    - Every cut changes presentation, never a result. Each number keeps its status label and its trace to a
      committed table.
    - **Destinations:** the **main report** (the chapters); one **shared appendix** for §5 + §6 (about 6–8 pages);
      the **submission package** (README, results, code); or **omitted** (duplicates).
  - **Main report: §5.** Chapter 5.1–5.9 in full, with one change: 5.1 is shortened to the claim and the research
    question, and refers to the paper summary of §1.1 instead of repeating it. Kept in full: Table 5.6, 5.8 and the
    5.9 conclusions per §5 bullet.
  - **Main report: §6.** Chapter 6.1–6.9, with these changes:
    - Table 6.3 is replaced by one sentence citing Table 5.5. It is identical (44 entries, 0 differences).
    - 6.1–6.2 refer to the shared definitions instead of restating them.
    - The 6.7 bullet on agreement with the test silver cites Table 5.1 instead of repeating its numbers.
    - 6.8 "feedback to §5" becomes "implications for §5": items 1–4 are kept; item 5 (a repeat of 6.4) is dropped.
  - **Main report: shared across §5 and §6.**
    - One definition block: frames A / B, classes, verb key / unit, SILVER = "agreement, never accuracy", the status
      labels (primary / sensitivity / descriptive / exploratory).
    - One bibliography and one note on the paper's page numbering, instead of one per chapter.
    - The AI disclosure stays in each method section (D-081 item 4), plus the report's one-line acknowledgment.
    - One sentence in the method section: every number is traceable to a committed table and reproducible (pointing
      to the package).
  - **Shared appendix (§5 + §6):**
    - §5 supplement:
      - נ1 method details: the lexicon note, argument extraction, the pre-registered R0 / R1 / R2 choice, the
        evaluation split;
      - tables נ1 + figure נ1 (the full outcome split), נ2 (classes and sensitivity), נ5 (Table 1 combined keys),
        נ6 (templates) and נ7 (the nine entries by threshold);
      - the exploratory-analyses paragraph.
    - §6 supplement:
      - נ1 method details: verb units, views, the comparison sets, the candidate sources, the artefact-screen rules,
        the template check, SILVER κ;
      - tables נ1 (sensitivity), נ2 (key kinds), נ4 + figure נ1 (per genre), נ5 (paper comparison by key group and
        threshold) and נ7 (candidate pools);
      - נ3 (unlemmatized) is optional.
    - The chapters' pointers to "the supplement" are re-pointed to the appendix.
  - **Submission package only (not in the report):**
    - the traceability tables (§5 supplement נ3, 17 pages; §6 supplement נ3, 18 pages), represented by
      `evidence_map.csv` and the QC scripts;
    - the reproduction notes (both נ4), in the package README, including the statement that restricted SILVER data
      is not public (D-083 item 6);
    - §5 tables נ3 (identity detail) and נ4 (the data of Figure 5.2), as CSVs in the results.
  - **Omitted (duplicates):**
    - §6 table נ6 (= Figure 6.2) and נ8 (= Figure 6.3);
    - §6 Table 6.3 (= Table 5.5);
    - repeated definitions, references and page-numbering notes.
  - **Package scope (item 1, made concrete):**
    - in: the assembled report; the research code (`src/hebloc`, the report-only `scripts/section5_*.py` /
      `section6_*.py`, `config/`); dependencies (`pyproject.toml`, `uv.lock`); the cited results
      (`results/stats/`, `results/loc/section5*/`, `results/s6/`); one README with reproduction instructions and
      the AI disclosure;
    - out: the item 2 exclusions, plus the review PDFs and the chapter Markdown as separate files (the report
      replaces them).

    The exact file list is planned and approved when Ori opens §9–§10.

### D-085 · §7 (classifier): the lecturer's answers; Ori opens the PLANNING of §7 for the next session (2026-12-03) · recorded
- *Why.* project.pdf §7 left several points open. Ori sent questions to the lecturer. These answers, together with
  project.pdf §7, are the basis of the §7 plan.
- *The lecturer's answer (verbatim, passed on by Ori 2026-12-03):*

  > כמובן שלהשתמש בספריה של מסווגים - נתתי שתיים כאלה
  >
  > אימון המסווג = להכין אוסף דוגמאות (אפשר רק לפעלים מהמאמר, אפשר לעוד - אם מצאתם כאלה), כאשר כל דוגמא היא זוג של
  > ווקטור מאפיינים והקטגוריה שלו A/B/A-B. יש הרבה אפשרויות לווקטור המאפיינים, כל אחת מהן מגדירה מסווג אחר (כל אימון
  > על סוג של ווקטור מאפיינים בונה מודל למסווג אחר):
  > - מילים
  > - למות
  > - חלקי דיבר
  > - מאפיינים מורפולוגיים
  > - מאפיינים תחביריים
  > - שילובים ביניהם
  > - כל הנ"ל בחלונות שונים (אחד/שנים/שלוש לפני/אחרי, כאלה שקשורים על ידי חץ בניתוח התחבירי)
  > - הווקטור של הפועל על פי word2vec

- *Said orally (Ori's report, 2026-12-02):* "30 vectors per verb" = 30 **types of representation** per verb, not 30
  occurrences. The lecturer did not list the 30.
- *What this settles:*
  1. **Examples:** pairs of (feature vector, category). The categories are A, B and A/B.
  2. **Verbs:** the paper's verbs are enough. More verbs are optional, only "if you found such".
  3. **One vector type = one classifier:** each type of feature vector is trained and evaluated separately.
  4. **Feature types:** words; lemmas; parts of speech; morphological features; syntactic features; combinations; the
     verb's word2vec vector.
  5. **Windows:** all of these (except word2vec) in several windows: 1 / 2 / 3 before / after the verb, and the words
     linked to it by an arc of the dependency tree.
  6. **Software:** an existing classifier library, not our own implementation.
- *Still open (ask; never assume):*
  - **Which two classifier libraries** the lecturer gave. They are not named in `project.pdf` (text or links) or in
    `nlp-intro-short.pptx` (slides or notes). Ori checks the lecturer's messages or the course site.
  - **Which Dicta word2vec model.** project.pdf says one exists, but gives no link. The fallbacks in roadmap R5 need
    Ori's approval.
- *To settle in the plan (our choices, stated in the report):* the composition of the 30 representations; the corpora
  (project.pdf asks whether the result depends on the corpus); rare verbs and combined keys; class imbalance (96 A,
  45 A/B, 37 B); who does the work.
- *Known facts for the plan:*
  - The lexicon has 178 core entries with the paper's class.
  - §6 found no new verb to add (`SECTION_6.md` 6.6, 6.8).
  - Our automatic §5 / §6 classes agree weakly with the paper, so they are not a reliable source of labels.
  - Using the resolver's A / B decisions as features would be circular.
- *Scope.* Ori opens the **planning** of §7: next session, in Plan Mode. Nothing is implemented before Ori approves the
  plan. This supersedes "§7 is out of scope" (2026-11-19) for planning only. §1, §8, §9 and §10 stay closed; §5 and §6
  stay COMPLETE; D4 and the old EA stay paused.

### D-086 · §7 (classifier): the plan, and the working principles from now on (2026-12-03) · accepted by Ori
- *Method* (exact definitions: `config/section7.yaml`, fixed before any training).
  - One example = one verb of the paper, labelled with the paper's class. Our automatic §5 / §6 classes are never labels
    or features.
  - 30 vector types, each its own classifier, with 10-fold cross-validation in each of the five corpora. Corpora are
    compared on the verbs common to all five.
  - Beyond the assignment: only two baselines and a chance control, needed to say which features "suffice".
- *Tools.* scikit-learn ≤ 1.9.0 (1.9.1 is blocked by Smart App Control); the lecturer's two libraries are unknown.
  word2vec = Dicta's Sefaria vectors from the BEREL paper; that the lecturer meant these is our assumption.
- *Stages.*
  1. Setup and fixed definitions.
  2. Dataset and vectors (`src/hebloc/clf/`, `tests/test_clf.py`, `results/s7/verbs.csv`). Expected verbs: Mikra 100,
     Hazal 135, Medieval 127, Haskala 135, Modern 134, common 97.
  3. Training, evaluation, analysis (`results/s7/`) and a command that classifies a verb. **Ori approves the results.**
  4. The Hebrew chapter `docs/SECTION_7.md` + PDF. **Ori approves the chapter and the push.**
- *Approvals.* Local commits at stage ends are approved; a push is not.
- *STOP* if the word2vec file is unusable or a frozen file would change. Weak results are reported, and never a reason to
  change the list of 30.
- *Team.* Ori works alone. A partner can join later: the training code (on artificial data), the figures or the chapter;
  one owner per file and one add-only pull request (D-083).
- *Limits to report.* Few B verbs (10–21 per corpus). The labels describe Biblical Hebrew. Some occurrences are not the
  verb (זרע in Mikra: 7 of 30).
- *Working principles (Ori):* `CLAUDE.md`, "Working with Ori".
- *Addendum (2026-12-03).* Stages 1–3 done; Ori approved the results. Ori also approved one **supplementary analysis,
  added after the results were known** (the binyan alone vs the verb's own morphology; `results/s7/binyan_check.csv`),
  labelled as such in the chapter. Stage 4: `docs/SECTION_7.md`, its supplement and review PDFs are written and wait for
  Ori's approval; no push before it.

### D-087 · Writing principles for the whole final report (2026-12-03) · accepted by Ori
- The principles are in `CLAUDE.md`, "Writing the report". They apply to every chapter when the report is assembled (§9),
  including §5 and §6; their chapter files stay unchanged until then (D-084). D-088: edited copies are made earlier.
- First applied to the §7 chapter and its appendix: language and style only, no change to the research. One AI disclosure
  that was missing was added (the check of the 30 occurrences of זרע).

### D-088 · Next stage: language and academic editing of the written chapters of §1–§7 (2026-12-03) · accepted by Ori
- *Goal.* Every written deliverable required for §1–§7 is ready, uniform in style and approved by Ori.
- *Per section:*
  - **§1:** Ori brings the material already prepared (not in the repo yet).
  - **§2–§4:** Ori brings Efrat's material (not in the repo yet). First check what project.pdf requires in the report,
    then write accordingly.
  - **§5–§6:** language editing of the existing chapters; no change to the research results.
  - **§7:** the updated chapter is the model for the writing style. Ori's approval of the chapter itself and of the push
    is still open.
- *Style.* The principles of D-087 (`CLAUDE.md`, "Writing the report"). Remove mechanical wording and unneeded internal
  documentation; keep all content, numbers, conclusions, accuracy and the required AI disclosure.
- *Method.* One section at a time. A separate PDF for each section that project.pdf requires in the report, with an
  appendix only if needed. No unnecessary chapters.
- *What project.pdf §9 requires* (checked 2026-12-03): the research question; a literature review (§1); the §4
  statistics **and their analysis**; the results and conclusions of §5–§8; a summary. §2 and §3 need no chapter of their
  own; a short description of the corpora and of Dicta's analysis is enough (its place is decided in the session).
- *Where.* All edited documents go in one central folder that Ori can pass to the team, who will merge the report.
  Proposed: `docs/report/` (created when editing starts).
- *D-084 is kept.* The original chapters, review PDFs and research artefacts of §5 and §6 stay unchanged: the edited
  versions are new files in the central folder. The editorial cuts of the D-084 addendum still wait for the assembly (§9).
- *Not now.* No editing or PDF before the next session. §8, §9 and §10 stay closed; D4 and the old EA stay paused; no push
  without Ori's approval.

### D-089 · Language editing of §1–§7: the approved plan (2026-12-03) · accepted by Ori
- *Scope.* Language editing only. No new content, sources, analyses or calculations; every number, result, conclusion and
  reservation is kept. Content gaps are shown to Ori separately and never fixed without approval. §8 stays closed.
- *Order.* 1 → 4 → 5 → 6 → 7 (final check). One section at a time: a PDF, then Ori's approval, then a local commit. No push.
- *Where.* `docs/report/` (`chapter_N.pdf`, appendices for 5–7) and `docs/report/source/` (edited text, figures). Build:
  `scripts/review_pdf.py` with an absolute `--out` and `PYTHONUTF8=1`. The source documents stay unchanged.
- *§2–§3* need no chapter. The existing short opening of §4 is enough; no expansion now.
- *§1 and §4* come from Efrat's Word file (`docs/currentDOCfor1-4.docx`, local only, never committed). The 16 additional
  analyses of §4 are kept with their reservation and are never presented as verified.
- *§5–§6.* Internal names and codes are removed; the traceability and reproduction parts stay in the original supplements;
  references to the non-existent chapters 2–3 go to the opening of §4, or are dropped.
- *AI disclosure* for §1 and §4 is handled in the final report.
- *§1 sources:* Ori approved adding Doron & Dubnov (2017).
- *§1.1:* Ori approved one content addition, the two central claims of the paper (pp. 1–10). No further additions.
- *§4 approved (2026-12-03).* The dep share in Hazal is 4.9% everywhere (`deprel.csv`: 4.852%). The verb share in Haskala gets no
  unsupported explanation; the recommendation on the Aramaic verses stays; 4.2.2 makes no causal claim about the period.
- *§5 and its appendix approved (2026-12-03).* The category *may change* with the binyan (not "is determined by" it). Figure 5.3 of the
  report copy spells the verb "היזה", as the text does; its data and the original figure are unchanged.
- *§6 and its appendix approved (2026-12-03).* The path-verb reading in 6.6.2 is worded as an interpretation that was not checked
  directly; "no new verb" refers to the checked sample only. The recommendations in 6.8 stay as recommendations for later work.
- *§7, its appendix and the uniformity edits approved for language and layout (2026-12-03).* Report copies: `docs/report/chapter_7*`.
  The uniformity edits touch chapters 1, 4, 5 and 6 (notes, references, headings, spaces). The numbers of §7 then changed
  slightly: D-090.

### D-090 · §7: the 1,000 features are chosen inside every fold (2026-12-03) · decided by Claude Code at Ori's request
- *Finding.* Ori asked whether the limit of 1,000 features per family and context was applied to the training data only. It was
  not: it was applied once per corpus, over all verbs, before the folds. Labels were never used.
- *Decision: correct and rerun*, not only disclose. Label-free screening before cross-validation is often accepted, but it can bias
  the estimate (Moscovich & Rosset, arXiv 1901.08974). There are few verbs, some classifiers passed by 0.003, and a full rerun takes about
  12 minutes.
- *Change.* `hebloc.clf.features.select` chooses the features in every fold from the training verbs only, also in `classify`.
  The limit and every other definition of `config/section7.yaml` are unchanged.
- *Result.* The 10 vector types that the limit never reaches (part of speech, morphology, the verb's own morphology, word2vec) and
  the binyan check are identical. Still 13 of 150 classifiers meet the conditions: "lemmas, window 2" in Modern no longer
  does (F1 0.478 → 0.443), and "words, window 1" in Haskala now does, barely (0.462; chance 0.460). **The conclusions are unchanged.**
- *Updated.* `results/s7/`, `docs/SECTION_7.md` and its supplement (with review PDFs), and the report copies. Approved by Ori;
  the push: D-091.

### D-091 · §7 and the language editing of §1–§7 are closed; how §8 begins (2026-12-03) · accepted by Ori
- *Closed.* Ori approved the correction of D-090 and the updated results. §7 (D-086) and the language editing (D-088, D-089)
  are COMPLETE. The eight PDFs in `docs/report/` equal a fresh build from their source, in text and appearance.
- *Publication check before the push* (`scripts/publication_hygiene.py`, all unpushed commits): **FAIL; pushed only after Ori's approval.** No
  corpus text (positive control 10 / 10), no secret, no oversized file. Ori approved these two exceptions
  (2026-12-03), and nothing else:
  - these eight PDFs outside `docs/pdf/` (git blob ids):
    - `docs/report/chapter_1.pdf` (`f6108d5a6a`)
    - `docs/report/chapter_4.pdf` (`6b24f68cce`)
    - `docs/report/chapter_5.pdf` (`db26a76e24`)
    - `docs/report/chapter_5_appendix.pdf` (`4a3478d743`)
    - `docs/report/chapter_6.pdf` (`cf8944551a`)
    - `docs/report/chapter_6_appendix.pdf` (`d14dda2c91`)
    - `docs/report/chapter_7.pdf` (`a47bf0c491`)
    - `docs/report/chapter_7_appendix.pdf` (`359f5e4cfc`)
  - the local user path in this file, which was already public.

  The script and its general rules are unchanged. Any other file or finding, including the future §8 PDF, needs its own approval.
- *§8 = the next session; not started.*
  - It begins with the §8 instructions in `project.pdf`, possible research directions and the lecturer's suggestion, which Ori
    brings at the start of the session.
  - It is done exactly as §7 was (D-086): choose a direction; an ordered plan; staged execution; a check of the results; a Hebrew
    chapter in the approved style (D-087). Ori approves the plan, the results, the chapter and the push.
  - Its PDF, and an appendix only if needed, joins `docs/report/`.
  - In force as before: no paid external API without Ori's separate approval (D-054), AI labels are SILVER (D-061), and the AI
    disclosure in the report.
- *Still open for the final report (§9):*
  - the AI disclosure for §1 and §4;
  - which draft of Jurafsky & Martin was used in §1 (a question for Efrat);
  - page numbers restart in every PDF.
- *Closed or paused.* §9 and §10 stay closed; D4 and the old EA stay paused.

### D-092 · §8: DictaBERT vectors in the §7 classifier; the plan (2026-12-03) · accepted by Ori
- *The lecturer's suggestion (passed on by Ori):* use Dicta's Hebrew word embeddings, feed them to a classifier and check whether
  they improve the earlier results. §8 is a free choice of an AI tool; this is a suggestion, not a requirement.
- *Direction.* Contextual vectors of `dicta-il/dictabert`, not another word2vec (§7 already tested a static one). The link "Dicta's
  LLM models" in project.pdf §8 leads to the DictaBERT collection.
- *Question.* Does DictaBERT's representation of the verb improve the classification into A, B and A/B, and is the information in
  the verb itself or in the sentence around it?
- *Method* (exact definitions: `config/section8.yaml`, fixed before any vector is computed). Three new classifiers on the verbs, folds and
  classifier of §7: the verb in its sentence; the sentence with the verb masked; the first one combined with the verb's own morphology.
- *Not chosen:* asking DictaLM for the category directly (only the small model fits this computer; the answer depends on the prompt,
  and there are no separate data to tune it); correcting the frames of §5–§6 (they are closed).
- *Technical decisions, taken before execution at Ori's request:*
  1. **Leakage.** The model stays frozen. A verb's vector uses only its own occurrences, drawn without labels. Filling,
     standardization and feature choice use the training verbs of each fold; verbs of one root stay together.
  2. **Sub-words and masking.** The verb is located by its character span. All its sub-words are averaged. Masking replaces the whole
     word by one `[MASK]`, so its length is hidden too, and also masks other occurrences of the same root. Same occurrences in both.
  3. **Intervals.** Roots are resampled, the same ones in all five corpora, with Bonferroni over three planned comparisons.
  4. **Chance level.** The best of all 33 classifiers in every shuffle, not of the 3 new ones only.
- *Stages:* 1 definitions; 2 vectors; 3 training and analysis (**Ori approves the results**); 4 the Hebrew chapter in `docs/report/`
  (**Ori approves the chapter, and separately the push**).
- *STOP* if the model does not load, the verb cannot be located, or a frozen file would change. Weak results are reported; they are never a
  reason to add models or change definitions. §1–§7 stay unchanged.

### D-093 · §8 is closed; §9 is next (2026-12-03) · accepted by Ori
- *Closed.* Ori approved the results and the chapter. The definitions of D-092 did not change after the results.
  Files: `docs/report/chapter_8.pdf`, `docs/report/source/chapter_8.md` (the only source of the chapter), `results/s8/`,
  `config/section8.yaml`, `hebloc.clf.{embed,section8}`, `scripts/section8_figure.py`. No appendix.
- *Checks.* The model's sha256 values match. A rerun gives identical results, the §7 predictions are reproduced exactly, and 408 tests passed.
- *Result* (mean macro-F1 over the five corpora):
  - The verb in its sentence 0.54, word2vec 0.36, the verb's own morphology 0.49.
  - Against word2vec the improvement is significant (+0.17; interval 0.07 to 0.27). It is not attributed to context alone: the
    models also differ in architecture and training data.
  - Against the verb's own morphology it is numerical only (+0.04; −0.05 to 0.14), also when the two are combined (+0.05; −0.04 to 0.14).
  - On the 97 common verbs the advantage over morphology disappears (0.47 and 0.47). The sentence alone gives inconsistent results.
- *Dropped:* 385 of 46,591 occurrences (0.8%), in texts longer than the model's 512 tokens.
- *Push: approved by Ori (2026-12-03), `main` only.* The publication check (`scripts/publication_hygiene.py`, all unpushed commits) says **FAIL**: no
  corpus text (positive control 10 / 10), no secret, no oversized file, but two findings. Ori approved these two exceptions, and nothing else:
  - `docs/report/chapter_8.pdf` (git blob `11bdd91fee`), a PDF outside `docs/pdf/`;
  - the local user path in this file, already public and excepted in D-091.

  The script and its general rules are unchanged. Any other file or finding, including the PDF of the final report, needs its own approval.
- *Next session = §9, the final report; not started.* Ori's instructions for it: D-094.
  Open points: those of D-091 (the AI disclosure for §1 and §4; the Jurafsky & Martin draft; page numbers), and a uniform AI disclosure:
  8.6 names Claude Code for the code, the analyses and the text, and chapters 1–7 have no such statement. D-084 (the submission package) belongs to
  §9–§10. §10 stays closed; D4 and the old EA stay paused.

### D-094 · §9, the final report: Ori's instructions for the next session (2026-12-03) · accepted by Ori
**§9 is not started.** The next session begins in **Plan Mode**. Nothing is written or edited before Ori approves the full plan (the proposed
structure, the length and the stages). Ori's instructions, verbatim:

> בתחילת הסשן הבא:
>
> - קרא בעיון את הוראות סעיף 9 במטלה המקורית והגדר בדיוק מה הדוח נדרש לכלול.
> - עבור על כל הפרקים המאושרים, הנספחים וקובצי המקור שבתיקיית docs/report.
> - תכנן כיצד לחבר את כלל הפרקים לדוח אחד רציף, תוך הסרת כפילויות, יצירת מעברים טבעיים בין הפרקים, איחוד המקורות, המספור, המונחים וההפניות.
> - קבע אילו חלקים מהנספחים ייכללו בדוח הסופי ואילו יישמרו כחומר משלים.
> - תכנן את המבוא, הסיכום והמסקנות הכוללות על סמך המחקר שכבר ביצענו.
> - דאג לגילוי נאות, אחיד ומדויק על השימוש בבינה מלאכותית.
>
> הדוח חייב לעמוד בדיוק בדרישות המטלה, בלי הרחבות מיותרות ובלי פתיחה מחדש של המחקר.
>
> דגש מחייב על העריכה הלשונית: יש לבצע עריכה כוללת של הדוח, לרבות הפרקים שכבר אושרו והחלקים שנכתבו בידי חברי הקבוצה. השפה תהיה עברית אקדמית טבעית, אנושית וסטודנטיאלית, ברורה, תמציתית ומדויקת. יש להימנע מניסוחים מלאכותיים, חזרתיות, משפטים מסורבלים ופרטים טכניים פנימיים שאינם רלוונטיים למרצה.
>
> שמור על התוצאות, המשמעות המחקרית וההסתייגויות הקיימות. אין לשנות ממצאים במסגרת העריכה.
>
> בסשן הבא נתחיל ב-Plan Mode. הצג תוכנית מלאה להכנת הדוח, לרבות המבנה המוצע, היקפו ושלבי הביצוע, לאישורי לפני תחילת העבודה.

- *Inputs:* the nine approved PDFs in `docs/report/` (chapters 1, 4, 5, 6, 7, 8; appendices of 5, 6, 7) and their text in `docs/report/source/`.
- *Also in force:* the writing style (D-087), the open points in D-091 and D-093, and the submission package (D-084).

### D-095 · §9, the final report: the approved plan; the AI disclosure stays open (2026-12-03) · accepted by Ori
- *Scope.* One continuous report, as concise as project.pdf §9 allows, with a thorough language edit of all chapters (D-087). No finding or
  reservation changes. All stages run in sequence; Ori approves the complete PDF at the end. No push; §10 stays closed.
- *Structure.* 1 introduction (new), 2 literature review (the old chapter 1), 3 corpora and Dicta's analysis (new, short), 4–8 as in
  project.pdf, 9 summary (new), one reference list, appendices. Of the 16 additional analyses of 4.2, eight stay in chapter 4 (4.2.1, 4.2.2,
  4.2.3, 4.2.5, 4.2.6, 4.2.9, 4.2.13, 4.2.16) and eight move to an appendix. The cuts of the D-084 addendum apply.
- *Files.* The report (private since D-097) and `scripts/final_report.py`. The approved chapters are unchanged.
- **The AI disclosure is OPEN (Ori).** Ori asked the lecturer about the AI policy and how to state AI use. Until the answer: no existing
  disclosure is deleted, no final wording is set, and the report is not delayed. Ori then decides, uniformly for the whole report.
  Places (numbers of the approved chapters):
  - *Preparing the work* (code, analyses, wording): only 8.6, kept word for word. Chapters 1, 4, 5, 6 and 7 have no such statement.
  - *Part of the research method* (always kept): 5.3, 5.8 and the appendix of 5 (SILVER labels, noun-type list); 6.2.4, 6.5–6.7 and the appendix
    of 6 (SILVER labels, checks of verb units); 7.6 (the 30 occurrences of זרע); Dicta's models in chapters 4, 7 and 8.

### D-096 · The lecturer approved the use of AI; one disclosure for the whole report; the final corrections of §9 (2026-12-03) · accepted by Ori
- *The lecturer's answer, as reported by Ori:* "כן לכל השאלות", to Ori's question about using AI for the code, the data analysis and the wording of
  the report. No format for the disclosure was set. This closes the open disclosure point of D-095, and the report no longer keeps 8.6 word for word.
- *The disclosure:* one short paragraph after chapter 9 covers the whole work and replaces 8.6 of the approved chapter 8, in the report only. It names
  Claude Code and ChatGPT (its uses: as stated by Ori) and attributes no use and no approval to any team member. Every description of AI models that is
  part of the research method stays.
- *Final corrections (Ori approved everything else in the report):* 4.2.5 (subject first) softened; 4.2.8 (`dep` is not a measure of accuracy); 8.4.3 (the F1
  gain is not attributed to one category); chapter 9 (automatic classification neither confirms nor refutes the paper's categories); the cover.
- *ID numbers are private:* never in git. D-097 extends this to the whole report.
- *Jurafsky & Martin:* cited as the third-edition draft with the official link and no date (Ori); closed. No push and no §10 without Ori's approval.

### D-097 · §9 is closed; the final report is private; §10 is next (2026-12-03) · accepted by Ori
- *Closed.* Ori gave the final approval of the report. No further change to its content or language.
- **The unified report is never published, in any version, also not without ID numbers** (Ori). It stays on Ori's computer, in `data/submission/`:
  `final_report.pdf` (the approved copy for submission, sha256 `ff1948d5…2d14`), `final_report.md` (its source) and `ids.json`.
  - *Guards:* `.gitignore` (`data/` and the name `final_report*`), a test in `tests/test_repo_hygiene.py`, and a local `pre-push` hook on Ori's computer that
    refuses the report and the ID numbers.
  - The report was in three local commits that were never pushed. They were replaced by one commit without it. A backup of the three is in `data/backups/` (local).
  - The separate chapters (`docs/report/chapter_*.pdf`) were published earlier with Ori's approval and are unchanged.
- *Privacy check:* no ID number in any object of the repository, including the text inside the PDF files. The publication check found no corpus text
  and no secret. Its one remaining finding, the local user path in this file, is already public (D-091, D-093).
- **Next session = §10, the submission; not started.** It begins in **Plan Mode**: the package is planned exactly by project.pdf §10 and approved by Ori before
  anything is built. Ori's instructions, verbatim:

> בסשן הבא נתכנן את חבילת ההגשה הסופית בדיוק לפי הוראות המטלה: הדוח הפרטי המאושר, הנתונים הרלוונטיים והקוד הרלוונטי.
>
> חבילת ההגשה תהיה נפרדת, נקייה, מסודרת ותמציתית, ללא קובצי עבודה פנימיים, כפילויות, ניסויים שננטשו או תיעוד מיותר. יש לשמור על יכולת שחזור המחקר ועל הגילוי הנאות.
>
> אל תשנה או תמחק את המאגר המקורי.

- *Also in force:* D-084 (the contents of the package) and D-034 / D-042 / D-083 (no corpus text or restricted data leaves the computer without Ori's decision). The package
  holds the private report, so it is built outside git. D4 and the old EA stay paused.
