# STAGES.md: the ordered workflow for §5 (Ori) and §6 (Efrat) through completion

**This file is the single ordered tracker.** Every Claude Code session on Ori's or Efrat's computer:
- starts with `start` (§1);
- does **one** stage;
- ends with `end-of-session` (§2).

The methodology is `S56-v1` (`docs/EFRAT_SECTION_6.md` §5) with D-053 … D-061. Nothing here changes it. This file
only orders the approved work, names who hands what to whom, and says when the next stage may start.

> **Plan files (`~/.claude/plans/…`) are not durable:** each planning session overwrites them. Everything approved is
> recorded in the repo (this file, `docs/decisions.md`, `docs/HANDOFF.md`, the protocol). Never rely on a plan file.

**Current position (updated by Ori's `end-of-session`):**
- **★ NEXT for Ori: plan §10, the submission package, in Plan Mode (D-097). §1–§9 are complete.** The final report is approved and private (`data/submission/`, never in git).
- §5: **P0** done and pushed (2026-11-21). **P1** = the D-062 fix, released as tag `s56-r1.2` (0396a2b, pushed
  2026-11-21).
  - **O1 done (2026-11-21):** job `noun-mikra-r2` frozen (979 lemmas; final sha256 `47dc464e…c064`; κ 0.907;
    0 breaches; no STOP). The pre-fix job `noun-mikra` is kept unchanged and never used.
  - **R done (2026-11-21):** Efrat's delivery 1 (`noun-modern-r2`) was received and its hashes recorded in
    `annotation/silver/FROZEN_SILVER.json`, without reading any label. The commit of that record (★) is in the R row.
  - **O2 done (2026-11-22):** jobs `audit` (95 / 100 `Y`, exactly the threshold: the automatic links come into
    force at O3; an AI audit), `variant` (136 / 160 agree; P5 evidence only) and `unit` (κ 0.873; 1,440 links
    accepted, 625 no link) frozen; 0 breaches.
    - On the way, the usage limit refused 16 `unit` launches. **D-063** (Ori): such a refusal is an outage, not an
      attempt (`step` WAITs; `loc silver reclassify-outages`). Local commit `83aade8`.
    - **Both open items are resolved by P2 (D-064, 2026-11-22):** D-063 goes to Efrat as tag `s56-r1.2.1` (stage ED);
      `FROZEN_SILVER.json` is excluded from the pinned-file checks (the pull rule, G3, ES).
  - **P2 done (2026-11-22):** commit `4fd17e5`, annotated tag `s56-r1.2.1` → `4fd17e5`, pushed and verified on origin
    (with `f5b045c`, `83aade8`, `64c260a`, `055ed29`). Ori sends Efrat M8.
  - **R done again (2026-11-22): Efrat's delivery 2 (E4: Modern dev, Mikra dev, the anchor) received**, its hashes
    recorded in `FROZEN_SILVER.json` before any read (§5 row 2). No label was read; nothing was scored.
  - **O3 done (2026-11-22):** `config/verb_units.yaml` (2,065 SILVER links reviewed, 1,440 accepted; AI audit
    passed 95 / 100, so the 452 automatic links are in force) and `config/noun_types.yaml` **v1** (2,777 lemmas: Modern,
    Mikra, then the historical jobs `noun-hazal-r2` 213 / `noun-medieval-r2` 199 / `noun-haskala-r2` 315, κ 0.898 /
    0.877 / 0.875, 0 breaches; 125 cross-corpus conflicts → UNCLEAR). Both files frozen before any dev silver was read.
    Local commits `d6f6cf9` (checkpoint A) and `d75dbe5` (checkpoint B), each file approved by Ori.
  - **C0 done (2026-11-22, D-065):** the Phase C build (code and pre-registration only; no silver read, drawn or
    run). Local commit `87a106d`, **not pushed** (pushed only at G3 or G7). 325 tests passed; the pinned protocol
    files are byte-identical to `s56-r1.1`; `config/` unchanged; the R1 path is byte-identical.
  - **G2 done (2026-11-22):** Ori approved opening the dev silver. Prerequisites verified read-only: `frozen_file_ok`
    for `modern_dev_silver.csv`, `mikra_dev_silver.csv`, `anchor-mikra_silver.csv`; `config/noun_types.yaml` +
    `config/verb_units.yaml` unchanged since `d75dbe5`; pinned protocol files = `s56-r1.1`; 325 tests; `hebloc check`
    OK. No label read at G2.
  - **C1 done (2026-11-23, D-067):** the candidates were built in `data/loc/ident/` and evaluated on the dev silver
    only (`loc ident dev`).
    - **I-2 NOT adopted:** R1 was wrong in 9 / 28 re-keyed items = 32.1% < 50%.
    - I-0 is recorded as the baseline; I-5 is reported (Mikra 59 tokens, 0.49%).
    - **I-1 / I-4 → supplement, I-3 → sense screen (G3).** The supplement candidate is `I-1+I-4-fc200448c2`; its
      population is in D-067.
    - Two C0 code fixes, local commits `78d4a7e` and `f946d2a` (not pushed): the I-1 draft had applied nothing (the
      base → entry mapping), and `loc ident dev` mis-handled NONPAPER items.
  - **G3 done (2026-11-23, D-068 … D-070):** Ori approved the three draws.
    - Supplements `mikra-s1-e134ad4c7e` (120; dev 34) and `modern-s1-62013e6a05` (120; dev 36), from
      `I-1+I-4-fc200448c2`, registered in `gold.FROZEN_SUPPLEMENTS` (commit `8a40026`). The I-1-only stratum is small
      (Mikra 5, Modern 4 items): stated in D-068.
    - Screens `mikra-screen-a9094f8c5a` (59) and `modern-screen-220e9ec385` (181).
    - Redraws from the repo and the package give `items_match`. Efrat's path was rehearsed in a scratch clone.
    - The transfer folder `data/outbox/ori-g3/` (candidate files without `dev/`, the screen ids, `G3.json`) goes to
      Efrat with message M3.
  - **R done again (2026-11-23): Efrat's delivery 3 = ES part 1** (`sentence-modern-s1-62013e6a05-dev` 36,
    `sentence-mikra-s1-e134ad4c7e-dev` 34, `screen-modern-367a8ebb9f` 181, `screen-mikra-c1965bbc54` 59). Its hashes
    were recorded in `FROZEN_SILVER.json` before any read (§5 row 3); no label was read.
  - **C1 part 2 done (2026-11-23, D-071):** the rules applied to the supplement dev silver and the two screens, with
    Ori's readings (both corpora must pass; attribution by re-identification).
    - **I-1 and I-4 NOT adopted:** Mikra 6 / 7 = 0.857 and 24 / 29 = 0.828 pass, but Modern 7 / 10 = 0.700 and
      18 / 26 = 0.692 fail.
    - **I-3 applies to 6 keys** (כפר.S, צרר.S, רוה.C, נזל.C, גלל.S, ידה.I; ידה.I on one Modern instance) and not to 7.
    - Decided candidate **`I-3p-ee9b370a92`** (10 entry × host changes; dev: only MO0252 dropped, silver N).
    - Code: local commit `7215748` (`loc ident supplement | screen | decide`, `build --i3-keys`; 331 tests), not pushed.
  - **G4 done (2026-11-23, D-072):** the identification is frozen **next to R1**, in `config/ident/I-3p-ee9b370a92/`
    (byte copies of the decided candidate + a new manifest; registry `ident.FROZEN_IDENTIFICATION`). `lexicon-v2` =
    R1's lexicon bytes; `forms-v3` = R1 + I-3 on the 6 keys (10 changes). The frozen `lexicon_sha256` is `74940f4a…`;
    R1's config files and its `826929…` are unchanged (the frozen samples, supplements, noun lists and Efrat's checks
    depend on them).
    - Use: **`--ident frozen`** (verified on every use) on every R2 run from C2 on; defaults unchanged (decided at G7).
    - Local commits `51e7a5c` (code: `loc ident freeze`, `--ident frozen`, `lexicon check --ident`; R1 steps refuse
      `--ident`; `config/ident/** -text`; 2 tests) and `8567f0a` (the folder + D-072); not pushed (G7).
  - **C2 part 1 done (2026-11-23, D-073 PROPOSED):** resolver-r2.0 run unchanged with `--ident frozen` on Mikra and
    Modern and scored on the dev silver + the 50 dev paper examples (`docs/S56_R2.md` §9). Code `loc score` strata /
    `--paper` / `--errors`: local commit `ccb7b21` (334 tests), not pushed.
    - Macro-F1 R0 / R1 / R2 (agreement with SILVER, not accuracy): Mikra dev frozen sample 0.180 / 0.180 / 0.161,
      paper 0.431 / 0.431 / 0.415; Modern dev frozen sample 0.487 / 0.506 / 0.506. The supplement dev items are not
      identified (drawn by the not-adopted I-1+I-4).
    - Limits = identification scope, noun-type coverage, the Mikra parse; counterfactuals show the DO-only rules help.
    - Determinism: Mikra 16 / 16, Modern 270 / 270 files identical.
    - **D-073 decided (Ori, same session): P1 + P3 + P4 accepted, P2 (S3) rejected.** Resolver-r2.0 and its config go
      to G5 unchanged; no noun-type change; per-stratum reporting. C2 part 2 = that record only. **C2 complete.**
  - **R done again (2026-11-24): Efrat's delivery 4 = E5** (`sentence-modern-validation` 101,
    `sentence-mikra-validation` 98). `DELIVERY.json` `5e99a321…8a48` (= the sha256 Efrat sent); 141 / 141 hashes OK;
    hashes recorded in `FROZEN_SILVER.json` before any read (§5 row 4). **No validation label was read; nothing was
    scored.**
    - **D-066 receipt check passed:** `sentence-modern-validation` `FROZEN.json` has `accepted_stop = "D-066"`, and its
      `qc.json` and `QC_STOP.md` are byte-identical to the D-066 diagnostic copies (the job D-066 accepted, not rerun);
      `sentence-mikra-validation` has no STOP and no accepted STOP.
    - The download also held deliveries 1–3 again (`DELIVERY-1/2/3.json` = their recorded sha256; the 8 earlier jobs
      identical to their records): not received or merged again.
  - **R done again (2026-11-24): Efrat's deliveries 5 (E6) and 6 (ES part 2)**, each verified separately and recorded
    in `FROZEN_SILVER.json` before any read (§5 rows 5, 6); 16 jobs recorded. **No validation or test label was read;
    nothing was scored.**
    - The downloads arrived as `data/efrat-s6 (2)-20261124T080449Z-1-001/` (delivery 5) and
      `data/efrat-s6 (3)-20261124T080450Z-1-001/` (delivery 6), identified by manifest sha256; Drive had renamed
      repeated names with " (1)". Clean copies (the manifest + its listed files, original names, every hash verified):
      `data/incoming/efrat-s6/5/`, `6/`. The downloads are kept unchanged.
    - Delivery 5 = `sentence-modern-test` (198), `sentence-mikra-test` (191). Delivery 6 = the supplement validation and
      test jobs `sentence-modern-s1-62013e6a05-validation` (30) / `-test` (54), `sentence-mikra-s1-e134ad4c7e-validation`
      (31) / `-test` (55). Item counts = the frozen samples' splits. All made at `4e9e29f` (`s56-r1.3` + the delivery-3
      record), clean; protocol, guideline and prompts = Ori's; no STOP, none accepted; 0 breaches; 0 qc_format.
    - Delivery 4's manifest and jobs, and deliveries 1–3, also in these folders, are identical to their records: not
      received again (delivery 4 still has `accepted_stop = "D-066"` on `sentence-modern-validation`).
  - **G5 done (2026-11-24, D-074): R0 chosen.** `loc score --choose` was run once with the C2 extracts (`--ident frozen`)
    on the clean HEAD `498a9e8`. Ledger `annotation/gold/VALIDATION_CHOICE.json` `5aba011b…ed5f5`.
    - Pooled clean macro-F1 (agreement with SILVER): R0 0.307, R1 0.333 (best), R2 0.325. R1 vs R0 differ on one gold
      A/B item → McNemar p = 1.0 → the simpler R0 wins (`docs/S56_R2.md` §10).
    - Checkpoint A, before the read: the exposure register was regenerated (+7 Mikra supplement dev / test rows; no
      validation item changed) and committed locally as `498a9e8`.
    - No validation item was opened; no test label was read; `FINAL_TEST.json` is absent.
  - **G6 done (2026-11-24, D-075; approved by Ori 2026-11-24 (results as reported, incl. the low silver agreement, the limitations and the BHSA findings)).** On the clean HEAD `b6652ab`, `loc score --split test
    --final-test` was run once per corpus (ledger `annotation/gold/FINAL_TEST.json` `2d7897b3…`).
    - Clean macro-F1 **R0**: Mikra 0.156, Modern 0.230 (validation: 0.185 / 0.428). Agreement with SILVER, not
      accuracy. R1 / R2 secondary.
    - Paper replication (R0, k = 1): Mikra class = paper 0.202, identity strict 39 attested / 22 counterexample / 39 not
      testable.
    - BHSA sensitivity (`hebloc.loc.bhsa_ident`, commit `42bf981`): conclusions change per verb (49 of 155 shared keys
      change class), but the aggregate holds (paper agreement 0.290; counterexamples 20 / 61).
    - Determinism and repo = package OK, after a fix to two informational `classify` columns (Ori: fix + rebuild).
    - Mikra audit draw `mikra-audit-0d6606657f` (807 ids) → `data/outbox/ori-g6/` → Efrat (M9, stage EA).
    - Details: `docs/S56_R2.md` §11.
  - **D1 + D2 done (2026-11-24, D-076; Ori approved D1 + D2 only).** A diagnostic track before G7: `loc diagnose run`
    (code `a0e6678`) → `data/loc/diagnose/diagnose-d076-a0e6678/`. No validation or test item was read; G5 / G6
    artefacts are unchanged.
    - Causes of the low agreement: design strata the frozen identification cannot find; UNDETERMINED (missing
      objects, noun types, Mikra DO extraction); weak DO-only / partitive rules. Not mainly the silver (anchor 44 / 46).
    - Robustness: 21 / 22 Mikra and 34 / 40 Modern COUNTEREXAMPLEs disappear at ≥ 2 role-PP instances per frame
      (m = 2: Mikra 19 attested : 5 counterexample; Modern 170 : 19).
    - **Recommendation (D-076 criteria: C1 0.508, C2 0.955): improve first (D3), then a smaller re-drawn audit.**
      Details: `docs/S56_R2.md` §12.
  - **Paused by D-076: G7, D4 and EA.** M9 (the G6 audit package) was already delivered to Efrat; EA is on hold (Ori tells her not to start it).
  - **D3 approved (2026-11-24, D-077): a versioned candidate r2.1 next to the frozen r2.0.**
    - Ori's choices: evidence tiers + strong-first classes; noun types v2 (Ori's jobs + a conflict rule; the Modern
      extension to Efrat); Mikra suffixes / voice from lexicon-guided morphology, checked against BHSA.
    - Five sub-stages, D3a … D3e (§3), one per session. Every frozen artefact stays byte-identical (hashes in D-077).
    - No validation or test label is read; no push, no tag.
    - **D3a done (2026-11-24):** the D-077 pre-registration + these rows (docs only).
    - **D3b done (2026-11-24; AC2 reviewed and accepted by Ori):** code `7fbf80e` (local); the r2.0 regression holds
      (`050bcb214f` identical).
      - **AC2 failed for both components:** S1 precision 0.805 < 0.95; S2 0.731 (active subset 0.571 → fallback
        scope 0.200) < 0.90.
      - So both are OFF, never tuned or retried: extract-r2.1 = r2.0 rows + `do_source` / `voice_source` (Mikra only,
        Ori).
      - D-077 addendum (incl. two corrected hash typos); `docs/S56_R2.md` §13.1.
    - **D3c done (2026-11-24; Ori approved the scope, the code commit, checkpoint A (sizes) and checkpoint B (the
      file)):** `config/noun_types_v2.yaml` `c9ddbac6…c7d69` (3,296 lemmas; v1 unchanged).
      - Scope (Ori): Mikra now; the historical r3 jobs and Efrat's `noun-modern-r3` are merged later as v2.1.
      - Code `0f275a9` + file / registry `cbfecb7` (local); 367 tests.
      - Pre-registered r2.1 extracts `mikra-lexicon-r21-e512b9346b` / `modern-lexicon-r21-9deeda7aaa` (rows = r2.0).
      - `noun-mikra-r3` (519; κ 0.842; 0 breaches); conflict rule v2: 112 type-over-UNCLEAR, 13 stay UNCLEAR.
      - The Modern list (2,000) → Efrat (`data/outbox/ori-d3c/`, M11, her stage EN); rehearsal at `s56-r1.3` OK.
      - D-077 addendum D3c.
    - **D3d done (2026-11-24; Ori approved the plan, the code commit and the two readings):** code `b401d52` (local,
      not pushed; 382 tests).
      - `resolver-r2.1` (`config/locative_resolver_r2.1.yaml`; `resolve --resolver r2.1`, R0 only): outcomes = r2.0;
        `complementary_two_sided` / `_one_sided` (ANIMATE counts as typed); `tier` strong / weak.
      - classify-r2.1: strong-first at every k (strong evidence alone whenever a key has any, even when that gives
        INSUFFICIENT_EVIDENCE at k = 2 / 3); `weak_only`, `class_all_evidence`, `identity_verdict_m2`.
      - `--roles <tag>` selectors (score with `--roles`: dev only). Folder of the candidate: `roles-R0.r21.ntv2`.
      - Checks: the r2.0 SQL is byte-identical; the frozen Mikra roles / classes are reproduced byte for byte; r2.1 vs
        `roles-R0.ntv2` on Mikra: 0 / 12,016 differ; every D-077 hash unchanged.
      - D-077 addendum D3d; `docs/S56_R2.md` §13.3.
    - **D3e done (2026-11-24 / 25; Ori approved the plan, the strict AC3 reading, the code commit and this record):
      r2.1 was NOT accepted as the D4 candidate.** AC2 and AC3 failed; AC1, AC4, AC5 and AC6 were met.
      - Code `3264f11` (`loc diagnose ladder`; local, not pushed; 388 tests). Ladder record
        `data/loc/diagnose/ladder-d077-3264f11/`. BHSA on r2.1: `mikra-lexicon-bhsa-r21-05c786af93`.
      - AC3: Mikra DO recall unchanged 0.5075 (strict; caused by AC2); **Modern decided precision 13/18 → 14/22 =
        0.636 < 0.667**.
      - Every instance change comes from noun types v2 (L1 → L2). Strong-first (L3) changes no outcome; it cuts the
        weak share of class evidence (Mikra 0.47 → 0.06, Modern 0.37 → 0.001).
      - **r2.0 stays the primary §5 result**; G5 / G6 ledgers and every frozen artefact unchanged. Details:
        `docs/S56_R2.md` §13.4, D-077 addendum D3e.
  - **Methodology review done (2026-11-25):** the read-only review against `project.pdf`
    ([S5_METHODOLOGY_REVIEW.md](S5_METHODOLOGY_REVIEW.md)).
  - **P3 done (2026-11-25, D-078; Ori accepted Option A + the reporting-only items of B).**
    - r2.0 (R0, noun types v1, `--ident frozen`) stays the primary §5 pipeline for all five corpora. The F1 track is
      closed: no D4, no redesign.
    - The G5 / G6 results are unchanged. The strong-evidence and m = 2 / 3 views are **exploratory sensitivity
      analyses**, not confirmatory proof.
    - **D4 and the old EA (the 807-item draw) stay paused. G7 is a separate ★ stage, not decided.** Adi's
      responsibilities are unchanged (*superseded by D-079: Adi has no §5 role*).
    - Docs-only local commit; no push, no tag.
  - **P4 done (2026-11-25, D-079; docs only): Ori owns all of §5; Adi is removed from §5.**
    - H1 = Hazal, Medieval and Haskala, all run centrally.
    - O4 becomes a coverage check after H1, and O5 no longer waits for G7.
    - G7 (only `s56-v1` for Efrat and the historical test-silver question) and D4 / EA stay paused.
    - Local docs commit; no push, no tag.
  - **H1 done (2026-11-25; S56_R2 §15):** the frozen r2.0 pipeline ran on Hazal, Medieval and Haskala, centrally on
    the clean `70f3729` (R0, noun types v1, `--ident frozen`). Folders: `hazal-lexicon-5e96e5fef0` (162,221
    instances), `medieval-lexicon-b3831ff285` (80,448) and `haskala-lexicon-449ebadb17` (116,245).
    - Checks: `loc verify` OK on all three; determinism 23 / 23 data files identical per corpus; repo = package 4 / 4
      per corpus (same ids).
    - Nothing frozen changed: the frozen Mikra / Modern folders (376 / 376 files), the frozen hashes, the ledgers and
      the pinned files; `src/`, `config/` and `annotation/` unchanged. Tests and `hebloc check` OK.
    - All figures are descriptive (no historical SILVER). Local docs commit; no push, no tag.
  - **O4 done (2026-11-25; S56_R2 §16):** a read-only coverage check on the clean `762eb82`.
    - All five corpora have complete, frozen r2.0 outputs; `loc verify` gave 20 / 20 OK (extract, `roles-R0`,
      `classes-R0` and `report-R0` per corpus).
    - Provenance chain, settings and run lists (= `config/annotations.yaml`) are as recorded.
    - Reconciliation: instances = roles rows = the sum of the R0 outcomes, and every figure equals §11.2 / §15.2. 0
      problems.
    - **Caveats:**
      - `unit_link_*` = 0 is expected by construction: lexicon mode sets `link_status = 'lexicon'` and `unit_id` = the
        lexicon key, and the unit links matter only for §6.
      - The PROVISIONAL `report.md` header is a label only. No code change; `SECTION_5.md` cites the CSVs and states
        each figure's status.
      - Neither affects §5 completeness.
    - Nothing changed; local docs commit; no push, no tag.
  - **O5a done (2026-11-25; D-080; S56_R2 §17; Ori approved the plan, the code commit and the tables).**
    - **D-080, decided at the O5 `start`:**
      - no audit at O5 (no draw, nothing to Efrat; the S56-v1 audit is a stated limitation);
      - O5 is split into O5a (statistics) and O5b (`SECTION_5.md`);
      - the status labels primary / sensitivity / descriptive / exploratory.
    - **The run.** Code `4f977fd` (`loc section5 run`, local; 392 tests). The run on that clean commit is
      `data/loc/section5/section5-o5-4f977fd` = `results/loc/section5/` (14 tables).
    - **Checks.** Reconciliation OK in all five corpora (Mikra / Modern views byte-identical to D-076); determinism
      16 / 16; `loc verify` OK; frozen artefacts unchanged.
    - **Status.** The tables are reproducible pipeline outputs, **not validated linguistic conclusions** (Ori). Two
      findings need care in O5b:
      - 8 of 9 §8 "lost alternation" verbs are A/B in Modern: **unresolved**;
      - Table 1 violations: 4 on the verb's own key, 17 on combined keys.
  - **O5b done (2026-11-28; D-081; S56_R2 §18): ★ §5 COMPLETE (Ori approved CP3).**
    - `docs/SECTION_5.md`: the Hebrew §5 chapter (nine sections, about 3,800 words of prose, 6 tables, 3 figures),
      cut before CP3 to what project.pdf §5 / §9 / §10 require.
    - `docs/SECTION_5_SUPPLEMENT.md`: method details, the moved tables and figures, the traceability table, the
      reproduction notes.
    - Report-only scripts outside `src/` (D-081): `scripts/section5_figures.py`, `section5_evidence.py`,
      `section5_qc.py`; outputs in `results/loc/section5_figures/`.
    - Checks: QC 390 tagged values, 0 errors, 0 untraced; figures deterministic; `loc verify` OK; `src/`, `config/`,
      `annotation/`, `results/loc/section5/` unchanged; `hebloc check` OK. No pipeline change, experiment or audit.
    - Local commit only; no push, no tag.
  - **Next (§5 has no further stage):** WAIT for Ori's ★ decision on **G7** (paused; CHECKPOINT 2 = tag `s56-v1`, the
    only route to Efrat's E7) and on the next assignment sections (§1, §7, §8, §9, §10; roadmap). D4 and EA stay paused.
  - **G7 DONE (2026-11-28, D-082): R2 released as annotated tag `s56-v1`, pushed with `main`.**
    - No historical test silver. R2 = the frozen r2.0 pipeline, unchanged. The tag pin needs no code change.
    - Ori approved ★ A, ★ B (the rehearsal of E7–E9 + the full-history hygiene inspection, all as expected) and ★ C.
    - The isolation test is run with `--model opus`: the default `haiku` failed twice, and that is not reported as
      a pass.
    - Ori sends Efrat **M4** (§8). **Next for Ori: WAIT** for Efrat's §6 delivery (E12) → R → E-done; the remaining
      report sections (§1, §7, §8, §9, §10) need Ori's opening. §5 stays COMPLETE. D4 and EA stay paused.
  - **Review PDFs (2026-11-29; not a stage):** `docs/pdf/SECTION_5.pdf` (11 pages) and `SECTION_5_SUPPLEMENT.pdf`
    (22 pages), A4 review copies approved by Ori; commit `18d0f24`, pushed (`main` only). The Markdown files stay
    authoritative; final formatting is §9 (D-081). `s56-v1` and everything frozen unchanged. Next for Ori: still WAIT.
  - **D-083 (2026-12-01): how §6 ends.**
    - Efrat owns all of §6, including the Hebrew chapter `SECTION_6.md` and its review PDFs.
    - No intermediate deliveries: Delivery 8 (the E9 jobs) is not received.
    - She stays at `s56-v1` until the end of E11.
    - E12 is one pull request from her fork, after a private backup of the restricted data and a publication-hygiene
      PASS.
    - E-done is Ori's light merge check (no data, no recomputation), then the squash merge and the sync of both
      computers.
    - New report-only tools: `scripts/publication_hygiene.py`, `scripts/review_pdf.py`.
    - **Next for Ori: WAIT** for M13 (the pull request).
  - **E-done DONE (2026-12-01; D-083 addendum): ★ §6 COMPLETE.**
    - M13 = pull request #1 (`efratbou:section6`, `68172d5`). Ori's merge check, all PASS:
      - hygiene PASS (control 10 / 10, 72 added files, all permitted);
      - E8 / E9 manifests = the announcement (`f0f8b71`, `s56-v1`, clean);
      - `RESTRICTED_DATA.json` = M13's backup sha256 `e5ec1129…dc54`;
      - chapter QC OK; PDFs checked.
    - Squash-merged by Ori → `0c44175`, tree = the reviewed commit. `src/` / `config/` = `s56-v1`; §5 unchanged.
    - Record commit `0ad9ea3` pushed (`main` only, no tag); **M14** sent to Efrat.
    - **Final sync verified (2026-12-01):** Ori and Efrat both at `0ad9ea3` = `origin/main`, tracked trees clean, tags = remote, all four review PDFs present. D-083 item 8 is met; E-done is closed.
    - **D-084:** the final submission package (§9–§10) is a separate, clean, compact package built from the repo.
      It is recorded now and **not** started.
    - **2026-12-03: the language editing of §1–§7 is finished (D-088, D-089): eight PDFs in `docs/report/`.** The §7 results were corrected
      (D-090).
    - **★ 2026-12-03: §7 and the language editing of §1–§7 are COMPLETE (D-091)**: approved by Ori and pushed (`main` only).
    - **★ 2026-12-03: §8 is COMPLETE (D-092, D-093)**: DictaBERT vectors in the §7 classifier; chapter `docs/report/chapter_8.pdf`, approved by Ori.
      Pushed with Ori's approval (`main` only; the two exceptions are in D-093).
    - **NEXT SESSION = §9, the final report, not started.** Start in **Plan Mode** and follow Ori's instructions in **D-094**
      (`docs/decisions.md`): first a plan for Ori's approval. §10 stays closed. D4 and the old EA stay paused.
- §6: **COMPLETE (2026-12-01, E-done; merge `0c44175`).** Earlier: Efrat has done EF, E3, E4, ES (parts 1 and 2), E5 and **E6** (deliveries 4–6 received 2026-11-24).
  **`s56-v1` is released (2026-11-28): her next stage is E7** (the §6 announcement), then E8–E12. **The Mikra audit draw was delivered (`data/outbox/ori-g6/`, M9),
  but EA is ON HOLD (D-076) until Ori decides after D2.** Her progress is in her `STATE.md`.
  - **D3c (2026-11-24): the Modern nouns-r3 list goes to her (`data/outbox/ori-d3c/`, M11) → stage EN (`noun-modern-r3`,
    2,000 lemmas) → a delivery → R → noun types v2.1.** Optional for D3; nothing waits for it.
  - **E5 STOP decided (2026-11-23, D-066):** `sentence-modern-validation` stopped on **T5** (9/101 = 8.9% `qc_format`
    after the rerun; frame κ 0.938, 0 breaches). Ori accepted it with stated reliability (SG3 option 1). Inferred
    cause: the pinned prompt and the checker disagree (`none`/`none` on a non-locative item; empty `confidence` when
    `is_target_verb = N`); the validation failure reasons were not opened. Efrat finalizes with
    `--accept-stop D-066` (message M10), then continues E5 with Mikra validation → delivery 3. Diagnostic folder
    `data/efrat-s6-stop-20261123T072020Z-1-001/` (kept; its `FAILURE_REASONS_CONTAINS_VALIDATION_LABELS.json` is never
    opened before G5).

---

## 0. Words used here

| Word | Meaning |
|---|---|
| **AUTO** | The next stage may start in the next session, with no approval. |
| **★ APPROVAL** | Ori must approve (in the session) before the next stage starts. |
| **DEP** | Wait for the named input (usually a delivery from the other person, or a release). |
| **CONTINUE** | `end-of-session` result: the next stage is eligible now. |
| **SEND TO PARTNER** | `end-of-session` result: this session produced a handoff. Send it exactly as printed. |
| **WAIT** | `end-of-session` result: nothing is eligible until the named input or approval arrives. |
| **Delivery** | A folder made by `loc silver deliver` (or `hebloc work` / the §6 outbox), with `DELIVERY.json`. It travels by Google Drive, OneDrive or USB, **never by git**. |
| **Pinned protocol files** (D-065) | `annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv`: byte-identical to `s56-r1.1` forever. The G3 and ES checks compare exactly these. Phase C additions live in new files (`annotation/silver/r2/`) and are not in this list. |
| **Pinned files** | `annotation/` (the protocol, the prompts, the guideline, the worked examples, the anchor ids), `config/`, `src/`, `pyproject.toml`, `uv.lock`, **except `annotation/silver/FROZEN_SILVER.json`** (Ori's SG2 record of received hashes: not an input of any job; D-064). As a git pathspec, **PINNED** = `annotation/ config/ src/ pyproject.toml uv.lock ':(exclude)annotation/silver/FROZEN_SILVER.json'`. |

---

## 1. `start` (whole message "start", "go", "continue" or "status")

Claude Code does these steps in order and shows each result.

1. **`git status`.** If tracked files are modified: STOP, show the list, never discard it.
2. **Synchronize with GitHub** (`git fetch origin --tags`):
   - **Ori:** `git pull` if origin is ahead (only Ori pushes, so this is a fast-forward).
   - **Efrat (the pull rule):**
     - If `git diff --quiet HEAD origin/main -- annotation/ config/ src/ pyproject.toml uv.lock ':(exclude)annotation/silver/FROZEN_SILVER.json'`
       succeeds, the update is documentation only: `git pull`. (Since D-064 the exclusion is part of the rule: Ori's
       `FROZEN_SILVER.json` record is not a pinned file.)
     - Otherwise do **not** pull. Read the announcements with `git show origin/main:docs/STAGES.md` (§6 below). If an
       announcement names a tag for Efrat (`s56-r1.2` = the D-062 fix, `s56-r1.2.1` = D-063 + D-064,
       `s56-r1.3` = a supplement, `s56-v1`):
       `git merge --ff-only <tag>`, then run the checks
       that announcement lists.
     - Never `git checkout` a tag (a detached checkout breaks later pulls), and never pull pinned files in any other
       way.
     - **From E7 until the end of E11 (D-083): no pull at all, not even a documentation-only one.** `main` stays at
       `s56-v1`, so that every manifest records `git_tag` `s56-v1`. Fetch, and read the announcements with
       `git show origin/main:docs/STAGES.md`. E12 starts with the fast-forward pull. An output already made at a
       docs-only descendant stays valid (D-082) and is never rerun for that reason.
3. **Environment:** `uv sync`, then `uv run python -m pytest -q` (all pass), then `uv run python -m hebloc whoami`.
4. **Read the state:**
   - **Ori:** this file and `docs/HANDOFF.md` "Current position"; list deliveries waiting in `data/incoming/`
     (any folder with a `DELIVERY.json` not yet in `annotation/silver/FROZEN_SILVER.json` or merged).
   - **Efrat:** this file and her `data/outbox/efrat-s6/STATE.md` (created at her first `end-of-session` if
     missing).
5. **Report** the stage that is next for this person and whether it is eligible (its prerequisites in §3 / §4 are
   met and any ★ approval is recorded).
   - **Eligible:** propose that one stage in Plan Mode. Execute only after approval (Ori approves his stages; Efrat
     approves hers).
   - **Not eligible:** print **WAIT**, what is missing and from whom, and stop.

## 2. `end-of-session` (whole message "end-of-session", or `/end-of-session`)

1. **Checks:** run the completion checks of the stage just done (§3 / §4). If one fails, the stage is not done.
2. **Persistent record.**
   - **Ori** updates:
     - the "Current position" line at the top of this file, and the `Status` cells in §3 / §5;
     - `docs/HANDOFF.md` "Current position";
     - the CLAUDE.md scope line, and the `docs/roadmap.md` §5 / §6 rows when a stage changes them;
     - `docs/decisions.md` (only if a decision was taken);
     - the memory.

     Show the diff. **Commit and push only on Ori's approval** in that session. A push is needed whenever Efrat must
     see an announcement.
   - **Efrat** updates `data/outbox/efrat-s6/STATE.md` (local, never git; format in §7). She never commits.
3. **Print exactly one result:**
   - **CONTINUE:** "Next session: `start` → stage `<id>`."
   - **SEND TO PARTNER:** the folder to send, the channel, the message (§8 templates), then what this person does
     next (usually WAIT).
   - **WAIT:** for what, from whom, and what `start` will check.

---

## 3. §5: Ori (Ori's computer)

| Id | Prerequisites | Tasks | Completion checks | Outputs / handoff | Next | Status |
|---|---|---|---|---|---|---|
| **P0** | Ori's approval of the workflow plan | Docs only: this file, the restored Phase C rules (D-059 addendum), stale-doc fixes, `start` / `end-of-session` | Full tests; `hebloc check`; pinned files unchanged since `s56-r1.1` | Commit + push (★) → **SEND TO PARTNER** (§8 M1) | AUTO → O1 | done, pushed 2026-11-21 |
| **P1** | O1 stopped (the duplicate-noun-ID defect); Ori's plan approval | D-062: `nouns-r2` lists (one row per lemma); unique item ids in every silver job; versioned noun job ids; pre-fix jobs kept but inactive; the import rule. Tests. The Mikra and Modern r2 lists (verified). Docs | Full tests; `hebloc check`; `git diff --quiet s56-r1.1 -- annotation/ config/`; old `noun-mikra` byte-identical | Commit + tag **`s56-r1.2`** + push (★) → **SEND TO PARTNER** (§8 M7) | ★ APPROVAL → O1 | done; `s56-r1.2` pushed 2026-11-21 |
| **O1** | P1 | Mikra noun types: `loc nouns list --corpus mikra` (→ `mikra-nouns-r2-826929982d`, 979 lemmas; from the clean `s56-r1.2` tree, `nouns_to_label.csv` sha256 `f26714a0…cbd7`), then `loc silver create --task noun --corpus mikra --list data/loc/nouns/mikra/mikra-nouns-r2-826929982d/nouns_to_label.csv` → job `noun-mikra-r2`, then `loc silver step noun-mikra-r2` until `finalized` (protocol §9). The stopped pre-fix job `noun-mikra` is never used (D-062) | QC thresholds met; access logs clean; job frozen | Job `noun-mikra-r2` (local) | AUTO → O2 | done 2026-11-21: `noun-mikra-r2` frozen (final sha256 `47dc464e…c064`; κ 0.907; 0 breaches) |
| **O2** | P0 | Units (D-061): `create --task unit --sheet data/loc/review/units/unit_review.csv --examples-csv …/unit_review_examples.csv`, `--task audit --sheet …/audit.csv`, `--task variant --sheet …/paper_variants.csv`; `step` each until `finalized` | Each job frozen; audit result ≥ 95 / 100 or the pre-registered withdrawal (D-059 P2) | Jobs `unit`, `audit`, `variant` (local); the P5 evidence | DEP: Efrat's Modern nouns (E3) → O3 | done 2026-11-22: all frozen; audit 95/100; variant 136/160 agree; unit κ 0.873, 1,440 / 625; 0 breaches (16 usage-limit outages, D-063) |
| **P2** | O2; Ori's plan approval (2026-11-22) | D-064 (docs only): release D-063 to Efrat as tag **`s56-r1.2.1`**; `FROZEN_SILVER.json` excluded from the pinned-file checks (the pull rule, G3, ES); stage ED + its announcement in §6; template M8 | Full tests; `hebloc check`; `git diff --quiet s56-r1.1 HEAD -- annotation/ config/ ':(exclude)annotation/silver/FROZEN_SILVER.json'`; `git diff --quiet s56-r1.2 HEAD -- config/ pyproject.toml uv.lock`; a rehearsal of Efrat's path in a scratch clone | Commit + tag `s56-r1.2.1` + push (★) → **SEND TO PARTNER** (§8 M8) | AUTO → O3 | done 2026-11-22: `4fd17e5` = tag `s56-r1.2.1`, pushed; rehearsal of Efrat's path OK |
| **R** | A delivery from Efrat in `data/incoming/efrat-s6/<n>/` (any time) | `loc silver receive <folder>` only: hashes into `annotation/silver/FROZEN_SILVER.json`. **Never read the labels.** Update §5 "Partner status" | Hashes match `DELIVERY.json` | Commit of `FROZEN_SILVER.json` (★, before any read) | Back to the stage that waited | delivery 1 (`noun-modern-r2`) received 2026-11-21; delivery 2 (dev × 2 + anchor) received 2026-11-22; delivery 3 (ES part 1: supplement dev × 2 + screens × 2) received 2026-11-23; delivery 4 (E5: validation × 2, D-066 check passed) received 2026-11-24; deliveries 5 (E6: test × 2) and 6 (ES part 2: supplement validation × 2 + test × 2) received 2026-11-24; see §5 |
| **O3** | O1, O2, Efrat's E3 received (R) | `loc nouns merge --automated` (Modern, Mikra) → historical nouns (`loc nouns list --exclude-typed`, a noun job, merge) → `loc units merge` / `audit --automated` → freeze `config/noun_types.yaml` v1 and the unit map | Merge checks; cross-corpus conflicts listed (D-061 G1 rule); `loc verify`; tests | Config commit (★ Ori approves each merged **file**, never rows) | DEP: Efrat's dev silver (E4) | done 2026-11-22: `d6f6cf9` (units + audit + Modern/Mikra nouns) and `d75dbe5` (historical nouns; `noun_types.yaml` v1 sha256 `88fb829e…6b99`); 125 conflicts → UNCLEAR; checks OK |
| **C0** | O3 (reads no silver) | **Phase C build**, in Plan Mode (★ plan approval first): supplement silver jobs that do not collide (`job_id` is `sentence-<corpus>-<split>` today); I-2, I-3, I-4 code; the I-3 sense-screen draw; the §6 silver tasks (EFRAT §5.9(2) candidate review, §5.9(3) template proxy); the class/identity audit task (EFRAT §5.5, §5.6) and who runs it under D-061 | Full tests; pinned protocol files unchanged | Local code commit (pushed only at G3 or G7) | ★ APPROVAL; then DEP: dev silver | **DONE 2026-11-22**, local commit `87a106d` (not pushed). Built (D-065): `hebloc.loc.ident` (I-1 … I-4 candidate folders, I-5 report), `hebloc.loc.draws` (screen / review / template / audit ids), supplement jobs `sentence-<supplement id>-<split>`, SILVER tasks `instances` + `template`, addendum `annotation/silver/r2/PROTOCOL_R2.md`; audits → Efrat (EA); R1 path byte-identical |
| **G2** | O3, C0, dev silver of **both** corpora + the anchor received (R) and QC-passed | — | — | — | ★ APPROVAL → C1 | **approved 2026-11-22 (Ori)**; prerequisites verified (SG2 hashes of the 3 received files, frozen configs, pinned files, tests, `hebloc check`); no label read |
| **C1** | G2 | Identification candidates I-0 … I-5 on dev silver + the paper examples, by the **pre-registered rules** (D-059 addendum) | Each rule applied exactly as written | A decision record per candidate | ★ G3 if a supplement or sense screen is needed, else ★ G4 | **dev part DONE 2026-11-23 (D-067)**: I-2 not adopted (9 / 28 = 32.1%); I-1 / I-4 need the supplement and I-3 the screen → G3; their decisions are completed after ES → R. Local commits `78d4a7e`, `f946d2a` (not pushed). **Part 2 DONE 2026-11-23 (D-071)**: I-1, I-4 not adopted (Modern 0.700 / 0.692 < 0.80; Mikra passes); I-3 on 6 keys → candidate `I-3p-ee9b370a92`; local commit `7215748` (not pushed) |
| **G3** | C1 needs a supplement / screen | Ori approves each draw (decision id): the supplement first (`loc gold supplement --ident <I-1+I-4 candidate> --ordinal <n> --approval …`, then registered in `gold.FROZEN_SUPPLEMENTS`), then the I-3 screen (`loc draw screen --ident <I-3 candidate> --approval …`). Push the code + tag **`s56-r1.3`** (pinned protocol files byte-identical to `s56-r1.1`; `s56-r1.2` is the D-062 fix) + an announcement in §6 with the ids, counts and `items_sha256` | `git diff --quiet s56-r1.1 s56-r1.3 -- annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv` (D-065; replaces the D-064 `annotation/` pathspec, which also refused additions) | **SEND TO PARTNER** (§8 M3) | DEP: Efrat's ES delivery → R → C1 | **done 2026-11-23** (D-068 … D-070): supplements `mikra-s1-e134ad4c7e`, `modern-s1-62013e6a05` (registered, `8a40026`); screens `mikra-screen-a9094f8c5a`, `modern-screen-220e9ec385`; transfer `data/outbox/ori-g3/` |
| **G4** | C1 complete | Freeze `lexicon-v2` / `forms-v3` (P5 decided here, file level) | Tests; `loc lexicon check`; `loc verify` | Commit (★) | ★ APPROVAL → C2 | **done 2026-11-23 (D-072)**: frozen next to R1 in `config/ident/I-3p-ee9b370a92/` (`lexicon_sha256` `74940f4a…`; R1 `826929…` unchanged); use `--ident frozen`; local commits `51e7a5c`, `8567f0a` (not pushed) |
| **C2** | G4 | Resolver development on dev silver + the paper examples | Determinism | Commit | DEP: validation silver (E5) received → G5 | **done 2026-11-23 (D-073)**: resolver-r2.0 unchanged, scored on dev + paper (`S56_R2.md` §9); code `ccb7b21`; determinism identical; Ori accepted P1 + P3 + P4 (keep resolver-r2.0 for G5), rejected P2 |
| **G5** | C2, validation silver of both corpora received | `loc score --choose` (once; ledger) | Ledger `annotation/gold/VALIDATION_CHOICE.json` written | Commit (★) | DEP: test silver (E6) received → G6 | **done 2026-11-24 (D-074): R0 chosen** (pooled clean macro-F1 R0 0.307 / R1 0.333 / R2 0.325; R1 vs R0 one discordant item, McNemar p = 1.0); ledger `5aba011b…`; exposure register regenerated first (`498a9e8`) |
| **G6** | G5, test silver of both corpora received | `loc score --final-test` once per corpus; the BHSA identification sensitivity run; the paper replication; determinism; repo = package; then the Mikra class / identity audit ids (`loc draw audit --input <Mikra extract> --variant <chosen>`, D-065) | Ledgers; all checks | Results in `docs/S56_R2.md` (★); the audit draw folder → **SEND TO PARTNER** (§8 M9) | ★ APPROVAL → G7 | **done 2026-11-24 (D-075)**: test once (`FINAL_TEST.json` `2d7897b3…`; clean R0 Mikra 0.156, Modern 0.230); paper replication (Mikra 0.202; 39 / 22 / 39); BHSA sensitivity (per-verb changes, aggregate holds); determinism + repo = package OK after the classify fix (`42bf981`); audit draw `mikra-audit-0d6606657f` (807) → `data/outbox/ori-g6/` (M9); **results approved by Ori 2026-11-24** |
| **D1** | G6; Ori's approval (D-076) | Read-only diagnosis of the low G6 agreement: `loc diagnose run` (dev silver, dev paper examples, anchor, unlabelled extracts, reported aggregates; never validation / test labels) | `loc verify`; tests; ledgers and `config/` unchanged | `docs/S56_R2.md` §12 | AUTO → D2 | **done 2026-11-24** (`a0e6678`; `data/loc/diagnose/diagnose-d076-a0e6678/`) |
| **D2** | D1; view definitions + criteria fixed in D-076 | Robustness views: identity at m = 1 / 2 / 3 + dominant family; strong-evidence classes; conditional extraction recall; per-stratum CIs; the audit-draw profile; the C1 / C2 recommendation | m = 1 reproduces the primary verdict | §12 + the recommendation | ★ Ori decides (D3 / D4 / EA / G7, each paused) | **done 2026-11-24**: C1 0.508, C2 0.955 → "improve first (D3), then a smaller re-drawn audit" |
| **D3a** | D2; Ori's approval of the D3 plan (D-077) | Pre-registration: D-077 (the r2.1 components, thresholds, acceptance criteria AC1–AC6, the ablation ladder, the frozen hashes), these rows | Tests; `hebloc check`; frozen hashes = D-077; pinned files = `s56-r1.1`; `src/` and `config/` unchanged | Local docs commit (★) | AUTO → D3b | **done 2026-11-24** |
| **D3b** | D3a | `extract-r2.1` (opt-in; `morph.analyses`; S1 morph suffix object, S2 morph voice; `do_source` / `voice_source`); `hebloc.loc.bhsa_morph` + `loc ident bhsa-morph` (BHSA `prs` / `vs` on aligned verses; never an input); `score` `do_recall_corrected` | AC2 (S1 precision ≥ 0.95, S2 ≥ 0.90; a failing component is switched off); `forms()` = union of `analyses()`; r2.0 regression (Mikra = `050bcb214f`); tests; frozen hashes | Local code commit (★) | ★ Ori reviews AC2 → D3c | **done 2026-11-24**: code `7fbf80e`; r2.0 regression = `050bcb214f`; AC2 `mikra-bhsa-morph-9fd6a6aae6`: S1 0.805, S2 0.731 / fallback 0.200 → **both OFF** (accepted by Ori; not tuned); Mikra only (Ori); `S56_R2.md` §13.1 |
| **D3c** | D3b | Noun types v2: `nouns-r3` lists from the r2.1 extracts (untyped argument lemmas; Mikra n ≥ 1, others 95% coverage, ≤ 2,000); jobs `noun-mikra-r3`, then `noun-{hazal,medieval,haskala}-r3` (Ori); conflict rule v2; registry + `resolve --noun-types`; the Modern list → Efrat after a scratch-clone rehearsal at `s56-r1.3` (M11) | QC per job; v1 unchanged; `loc verify`; tests | `config/noun_types_v2.yaml` (★ Ori approves the file); maybe **SEND TO PARTNER** (M11) | ★ APPROVAL → D3d (does not wait for Efrat) | **done 2026-11-24**: scope Mikra now (historical + Efrat's Modern → v2.1 after D3e, Ori); code `0f275a9`; extracts `mikra-lexicon-r21-e512b9346b`, `modern-lexicon-r21-9deeda7aaa` (rows = r2.0); lists Mikra 519, Modern 2,000; `noun-mikra-r3` κ 0.842, 0 breaches; `config/noun_types_v2.yaml` `c9ddbac6…c7d69` approved + registered (`cbfecb7`); rehearsal OK → `data/outbox/ori-d3c/` (M11) |
| **D3d** | D3c | `resolver-r2.1` (outcomes unchanged; `complementary_two_sided` / `_one_sided`; `tier`); classify r2.1 (strong-first, `weak_only`, `class_all_evidence`; identity m = 1 / 2); `config/locative_resolver_r2.1.yaml`; folders `roles-<v>.r21.ntv2`; `--roles` selectors | Rule zero (permutation test); the missing `do_only_*` / `_multi_pp` / `multiple_bare_np` / `same_inherent_type` tests; r2.0 byte-regression; frozen hashes | Local code commit (★) | AUTO → D3e | **done 2026-11-24**: code `b401d52` (382 tests); readings approved by Ori (ANIMATE typed; strong-first at every k); r2.0 SQL byte-identical, frozen Mikra roles / classes reproduced byte for byte; r2.1 vs `roles-R0.ntv2` on Mikra 0 / 12,016 differ; `S56_R2.md` §13.3 |
| **D3e** | D3d | Build Mikra + Modern r2.1; the ablation ladder L0–L3; evaluation (BHSA components; dev per stratum with clustered CIs and right → wrong causes; paper examples by tier; unlabelled extract views; the BHSA identification sensitivity re-run); determinism; repo = package | AC1–AC6 (D-077) | `docs/S56_R2.md` §13 + a recommendation on D4 (★) | ★ Ori decides (D4 / EA / G7) | **done 2026-11-24 / 25**: code `3264f11`; ladder `ladder-d077-3264f11`; AC1, AC4, AC5, AC6 met; **AC2, AC3 NOT met** (AC3 strict: Mikra DO recall unchanged; Modern decided precision 14/22 < floor 0.667) → **r2.1 NOT accepted as the D4 candidate; r2.0 stays primary** (Ori); next: Ori's methodology review; D4 / EA / G7 paused; `S56_R2.md` §13.4 |
| **P3** | D3e; Ori's methodology review (read-only, 2026-11-25) and his choice | Docs only (D-078): `docs/S5_METHODOLOGY_REVIEW.md` (the review as approved); D-078 (Option A + the reporting-only items of B; the F1 track closed; exploratory status of the strong-evidence and m = 2 / 3 views; the remaining mandatory deliverables; the H1 feasibility evaluation); these rows; S56_R2 §14 | `src/`, `config/`, `annotation/` unchanged; frozen hashes and ledgers unchanged; tests; `hebloc check` | Local docs commit (★); no push, no tag | ★ APPROVAL → H1 | **done 2026-11-25** |
| **P4** | P3; Ori's final decision on §5 ownership and his approval of the P4 plan (2026-11-25) | Docs only (D-079): Ori owns all of §5; Adi removed from §5; H1 = the three historical corpora, centrally; O4 = a coverage check after H1; O5 no longer waits for G7; G7 keeps only `s56-v1` + the historical test-silver question. These rows, HANDOFF, CLAUDE.md, roadmap, EFRAT_SECTION_6 §3 / §4 (ownership text only), PARTNER_START, S56_R2, memory | `src/`, `config/`, `annotation/` unchanged; tests; `hebloc check` | Local docs commit (★); no push, no tag | AUTO → H1 | **done 2026-11-25** |
| **H1** | P4; a clean tree; **corpora = Hazal, Medieval, Haskala, all centrally on Ori's computer (D-079)**; the plan below approved by Ori 2026-11-25 (`start` re-checks eligibility) | **Pre-flight** (any failure → STOP, fix nothing): tests; `hebloc check`; `loc lexicon check --ident frozen` (`lexicon_sha256` `74940f4a…`); the D-077 frozen-hash list, `VALIDATION_CHOICE.json` and `FINAL_TEST.json` = their records; `loc verify` on `mikra-lexicon-050bcb214f` and `modern-lexicon-809d3c3aef`. **Then per corpus C, in order Hazal → Medieval → Haskala** (one registered run each), the frozen r2.0 pipeline, unchanged (no `--extract-version` / `--resolver` / `--noun-types`): `loc extract --corpus C --mode lexicon --ident frozen` → `loc resolve --input <folder> --variant R0 --ident frozen` → `loc classify … --variant R0 --ident frozen` → `loc stats … --variant R0 --ident frozen` → `loc verify <folder>`; wall time per step recorded. No silver, no scoring, no noun-type, rule, threshold or code change; corpus quirks are **reported, never fixed**; a code failure → STOP for Ori. Exploratory views (strong-first, m = 2 / 3) and the cross-period table wait for O5 | `loc verify` OK on each new folder; **determinism** (roles / classes / report rebuilt from a scratch copy of the extract: every file's sha256 identical); **repo = package** (`loc extract … --source package --package data/share/hebloc-analysis-pack --out <scratch>`: instances + arguments byte-identical, whole corpus); `src/`, `config/`, `annotation/` unchanged; the frozen Mikra / Modern outputs, the ledgers and the 16 D-077 hashes unchanged; tests; `hebloc check` | `data/loc/<C>/<C>-lexicon-<id>/` + `roles-R0`, `classes-R0`, `report-R0` (local); record in `docs/S56_R2.md` §15 (per corpus: instances, R0 outcomes, classes, identity strict k = 1, flags, timings, folder ids + manifest sha256; all **descriptive**: no SILVER, parser accuracy measured on Mikra only) + these rows (★ local docs commit; no push, no tag) | AUTO → O4 | **done 2026-11-25** (clean `70f3729`): `hazal-lexicon-5e96e5fef0` (162,221), `medieval-lexicon-b3831ff285` (80,448), `haskala-lexicon-449ebadb17` (116,245); `loc verify` OK × 3; determinism 23 / 23 data files per corpus; repo = package 4 / 4 per corpus; frozen outputs, hashes, ledgers, pinned files unchanged; tests; `hebloc check`; `S56_R2.md` §15 |
| **G7** | G6 (**paused by D-076**; D3 done with r2.1 not accepted, D-077; **D-078: not decided, a separate ★ stage**; D-079: no longer gates O4); **opened by Ori 2026-11-28 (D-082)** | **CHECKPOINT 2.** R2 release notes; EFRAT_SECTION_6 §7 I2 / I3 and §9.3 exact commands; tag **`s56-v1`**, push. Decide the historical test-silver question. (D-079: no stage-2 split, no Adi workflow, no `ADI_SECTION_5.md`). **D-082 sequence:** ★ A = the docs (D-082, release notes), reviewed before the commit C; ★ B = a rehearsal of E7–E9 at C in a clean scratch clone (repo = package against `modern-all-verbs-66a5e7f8a7`; the lexicon subset and its R0 roles = `modern-lexicon-809d3c3aef`) + a hygiene inspection of the **full history of every unpushed commit**; ★ C = **only on Ori's explicit final release approval**: annotated tag `s56-v1` → C, a docs-only announcement in §6 (the expected values from B), push. Any unexpected difference → STOP, never an automatic fix | Step 0 pre-flight (tests, `hebloc check`, `loc lexicon check --ident frozen`, the D-077 hashes, pinned files); `loc verify` on every rehearsal folder; the cross-checks; the hygiene inspection; tag on origin → C; `git diff --quiet s56-v1 origin/main -- src/ config/` | **SEND TO PARTNER** (§8 M4 to Efrat) | — (Efrat's E7) | **done 2026-11-28 (D-082): `s56-v1` released.** Step 0 OK; historical test silver **none**; the tag pin needs no code change; ★ A approved (docs commit C `0d6b169`; no Drive transfer). ★ B, all as expected: E7 git checks; clone tests 361 / 29 skipped / 2 failed for lack of `corpora/` and `data/catalog/` only (Efrat must pass the full suite); `hebpack.verify` OK; lexicon `74940f4a…`; isolation test **haiku failed 2 / 2** (preflight skipped, no violation), `--model opus` ok 1 / 1 (D-061 D-i model; the protocol names none); E8 `modern-all-verbs-66a5e7f8a7` (= repo, all 54 instance / argument files byte-identical); the lexicon subset + its arguments + R0 roles = `modern-lexicon-809d3c3aef`; `loc verify` × 3; the E9 draws + jobs; hygiene over all 33 unpushed commits clean (positive control 30 / 30). ★ C approved: docs-only commit D (this record + the §6 announcement), **annotated tag `s56-v1` → D**, pushed with `main` → M4 |
| **O4** | H1 (D-079: no merge; Ori ran every corpus centrally) | Coverage check: all five corpora have frozen r2.0 outputs (Mikra, Modern from G6; Hazal, Medieval, Haskala from H1); `loc verify` on each primary folder. **Also (Ori, 2026-11-25), read-only:** verify explicitly whether the H1 caveats (S56_R2 §15.2: coverage rows `unit_link_*` = 0 in every corpus; the fixed PROVISIONAL `report.md` header) affect the completeness or the interpretation of the §5 deliverables. Report only; nothing is fixed or changed without a separately approved plan | `loc verify` OK × 5; all five corpora present | — | ★ APPROVAL → O5 | **done 2026-11-25** (clean `762eb82`; read-only): `loc verify` 20 / 20 OK (5 extracts × extract / roles-R0 / classes-R0 / report-R0); settings, provenance chain and run lists as recorded; reconciliation 0 problems (= §11.2 / §15.2); caveats: `unit_link_*` = 0 by construction (lexicon mode; the unit links matter only for §6), the PROVISIONAL header is a label only (no code change; SECTION_5 states the status); neither affects completeness; `S56_R2.md` §16 |
| **O5a** | O4; ★ Ori's approval (D-079: not G7); D-080 | Report code `hebloc.loc.section5` (`loc section5 run --ident frozen --input <x5>`) + tests → one run on a clean commit → `data/loc/section5/section5-o5-<commit7>/` = `results/loc/section5/`. Contents: the central §5 statistics (identity, classes, §8 predictions, per corpus) and the D-078 reporting-only additions (identity on the paper's own A/B verbs; base-rate contrast; template proportions; Table 1 never B; identity at m = 1 / 2 / 3; the cross-period table). Every table has a status column: primary / sensitivity / descriptive / exploratory (D-080). **No audit (D-080)** | `loc verify` OK; reconciliation (classify manifests, `report-R0`, D-076 views); determinism; frozen hashes unchanged; tests; `hebloc check` | Local code commit (★ checkpoint A); the tables (★ checkpoint B); docs + results commit | AUTO → O5b | **done 2026-11-25** (D-080; S56_R2 §17): code `4f977fd`; run `section5-o5-4f977fd` (manifest `ca6aef82…a40c`); reconciliation OK × 5; Mikra / Modern views = D-076 byte for byte; determinism 16 / 16; tables approved by Ori as reproducible pipeline outputs, not validated linguistic conclusions |
| **O5b** | O5a | `docs/SECTION_5.md` from the O5a tables (cites CSVs, not `report.md`). **Ori's six requirements (D-080):** (1) pipeline classifications ≠ established linguistic facts; (2) the **8** §8 "lost alternation" disagreements are **unresolved findings, not proof the paper is wrong**, with counts and uncertainty; (3) discuss resolver errors, lexical sense differences, identification ambiguity; (4) separate the **4** own-key Table 1 violations from the **17** combined-key cases; (5) primary results stay primary, every exploratory analysis is labelled; (6) name the conclusions that need further auditing. Also: the §5 keys are the lexicon entries (S56_R2 §16.2); Hazal / Medieval / Haskala descriptive only; SILVER comparisons = agreement, never accuracy; the audit not run (limitation, D-080). No pipeline change, no new experiment, no audit | Every figure traces to a `results/loc/section5/` or G5 / G6 ledger value; `results/loc/section5` verifies; `src/`, `config/`, `annotation/` unchanged | **§5 COMPLETE** (★ Ori approves) | — | **done 2026-11-28 (D-081; S56_R2 §18): ★ §5 COMPLETE** (CP3 approved by Ori). `docs/SECTION_5.md` + `docs/SECTION_5_SUPPLEMENT.md`; report-only scripts in `scripts/` (outputs `results/loc/section5_figures/`, deterministic); QC 390 tagged values, 0 errors, 0 untraced; `loc verify` OK; nothing frozen changed |
| *O5 (superseded by D-080, kept for history)* | O4; ★ Ori's approval (D-079: not G7) | Central §5 statistics (identity, classes, §8 predictions, per corpus), plus the D-078 reporting-only additions (identity on the paper's own A/B verbs; base-rate contrast; template proportions; Table 1 never B; identity at m = 1 / 2 / 3; the cross-period table), each labelled primary or exploratory; the class / identity audit ids of every corpus (`loc draw audit`, D-065) → Efrat (§8 M9, stage EA) → R; the audits are reported as error analysis (agreement with SILVER); `loc verify` → `docs/SECTION_5.md` | `loc verify` OK; reconciliation | **§5 COMPLETE** (★ Ori approves) | — | split into O5a + O5b; the audit clause withdrawn (D-080) |

**§5 depends on Efrat** (approved, D-061) for: the Modern noun types (O3), and the dev (G2), validation (G5) and test
(G6) silver of both corpora, plus any supplement (G3). **§5 does not depend on Adi** (D-079: Ori runs every corpus
centrally).

## 4. §6: Efrat (Efrat's computer; steps of `docs/EFRAT_SECTION_6.md` §9)

| Id | Prerequisites | Tasks | Completion checks | Outputs / handoff | Next |
|---|---|---|---|---|---|
| **E1** | `s56-r1.1` in her checkout | §9.2 step 4: T1, T2, `loc silver isolation-test` | `"ok": true`; both samples `items_match = true` | — | AUTO |
| **E2** | E1 | §9.2 step 5: worked examples | 15 / 15 (T3) | — | AUTO |
| **EF** | The P1 announcement in §6 (`s56-r1.2`, D-062) | Take the fix: `git merge --ff-only s56-r1.2`; checks as announced. A pre-fix `noun-modern` job (any state) is kept untouched and never stepped, finalized or delivered | All announced checks OK | — | AUTO → E3 (redone), and the current E4–E6 stage continues |
| **ED** | The P2 announcement in §6 (`s56-r1.2.1`, D-063 + D-064) | Take the release at the start of a session, never while a `step` is running: `git merge --ff-only s56-r1.2.1`; checks as announced; `reclassify-outages` only for a STOP caused by refused launches | All announced checks OK | — | AUTO → the current E5 / E6 stage continues |
| **E3** | E2, EF | §9.2 step 6: the Modern r2 list (`loc nouns list --corpus modern --source package`; row count and sha256 as announced in §6) → `create` → job `noun-modern-r2` → pass A imported (`dropped_duplicate` lemmas relabelled in an isolated pass A), pass B → `deliver noun-modern-r2` | List = announced; QC; frozen | **SEND TO PARTNER** (§8 M2) | AUTO → E4 |
| **E4** | E2 | §9.2 step 7: Modern dev → Mikra dev → anchor → `deliver` | QC per job; frozen | **SEND TO PARTNER** (M2) | AUTO → E5 |
| **E5** | E4 | Modern validation → Mikra validation → `deliver` | Same | **SEND TO PARTNER** (M2) | AUTO → E6 |
| **E6** | E5 | Modern test → Mikra test → `deliver` | Same | **SEND TO PARTNER** (M2) | WAIT: a G3 announcement (→ ES) or `s56-v1` (→ E7) |
| **ES** | A G3 announcement in §6 | `git merge --ff-only s56-r1.3`; check `git diff --quiet s56-r1.1 HEAD -- annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv` (D-065); place Ori's G3 folder (the candidate files + the screen ids; check `G3.json`); redraw the announced supplement from the package (`items_sha256` = the announced one, `items_match`); jobs: supplement `sentence-<supplement id>-<split>` (dev first), screen `create --task instances --purpose screen --ids <Ori's screen folder>` (the screen is drawn by Ori, D-070) → `deliver` | `items_match`; QC; frozen | **SEND TO PARTNER** (M2) | WAIT |
| **E7** | `s56-v1` announced (§8 M4) | §9.3 step 1: `git merge --ff-only s56-v1`, `uv sync`, tests, `hebpack.verify`, `loc lexicon check --ident frozen`, `loc silver isolation-test --model opus` (exact commands: EFRAT_SECTION_6 §7 "R2 release notes", D-082) | All OK; **the full test suite passes in her environment**; `git diff --quiet s56-v1 HEAD -- src/ config/`; the values of the §6 announcement | — | AUTO |
| **E8** | E7 | §9.3 steps 2–3: `loc extract --mode all-verbs --ident frozen` → `resolve --variant R0 --ident frozen` → `classify --variant R0 --ident frozen` → `swap --variant R0` on Modern from the package → `loc verify` (extract, `roles-R0`, `classes-R0`) | Verify OK; output ids, counts and hashes = the §6 announcement | `results/` | AUTO |
| **E9** | E8 | §5.9(2) candidate review (`loc draw review --input <all-verbs extract> --variant <chosen>` → `create --task instances --purpose review`) and §5.9(3) template-proxy check (`loc draw template --input <all-verbs extract>` → `create --task template`), by the silver protocol and its addendum `annotation/silver/r2/PROTOCOL_R2.md` (D-065) | QC; frozen | `data/loc/silver/` (local; **no delivery**, D-083: Delivery 8 was sent before D-083 and is not received) | AUTO |
| **E10** | E9 | §9.3 step 4: analyses (Plan Mode; Efrat approves each) | Each table re-runs from its script | `results/s6/` (publication-safe) and her private `data/` | AUTO |
| **E11** | E10 | §9.3 step 5 (D-083): the Hebrew chapter `docs/SECTION_6.md` (+ `docs/SECTION_6_SUPPLEMENT.md` if needed), with the §5 conventions; limitations include R2's agreement with the Modern test silver; feedback to §5 | Complete; every number traceable to `results/s6/` | the chapter | AUTO |
| **E12** | E11 | §9.3 step 6 (D-083): the fast-forward pull; the review PDFs (`scripts/review_pdf.py`); the private backup + `results/s6/RESTRICTED_DATA.json`; branch `section6`; **hygiene PASS before any push**; fork; one pull request to `main` | `review_pdf.py` "CHECKS OK"; `publication_hygiene.py --profile s6` PASS; `tests/test_repo_hygiene.py`; backup reopened and its sha256 checked | **SEND TO PARTNER** (§8 M13: the pull request link) | WAIT: Ori's merge check |
| **EN** | Ori's D3c folder (`ori-d3c`, §8 M11; D-077) | No `git` step (the pin `s56-r1.3` is unchanged): check `D3C.json` (sha256 of `nouns_to_label.csv`); place the list at `data/loc/nouns/modern/modern-nouns-r3-74940f4a88/`; `loc silver create --task noun --corpus modern --list <that folder>/nouns_to_label.csv` → `noun-modern-r3` (2,000 items, `items_sha256` = `D3C.json`) → `step` until `finalized` → `deliver` | `items_sha256` = Ori's; QC; frozen | **SEND TO PARTNER** (M2) | Back to the current stage (EA stays on hold) |
| **EA** | An audit draw folder from Ori (§8 M9; Mikra after G6; *no draw at O5, D-080*; on hold, D-076 / D-078) | Class / identity audit (EFRAT §5.5, §5.6; D-065): `loc silver create --task instances --purpose audit --ids <folder> --source package --package <package>` → `step` until `finalized` → `deliver` | `items_sha256` = Ori's; QC; frozen | **SEND TO PARTNER** (M2) | Back to the current stage |
| **E-done** | E12's pull request (M13) | **Ori's merge check (D-083 item 7; no data handled, nothing recomputed):** (1) `git fetch origin pull/<n>/head:pr-s6`; `uv run python scripts/publication_hygiene.py --range origin/main..pr-s6 --profile s6` → PASS; (2) the committed manifests: `git_commit` `f0f8b71` (or a D-082 docs-only descendant), `dirty` false, the E8 ids / counts / `classes-R0` hashes and the E9 job ids / `items_sha256` = the §6 announcement; (3) reading `SECTION_6.md` + the PDFs for the §5 conventions. A finding → a review comment, fixed on her branch. Then **squash merge**, `git pull --ff-only`, a docs-only record commit, push, M14; both computers then verify the sync (D-083 item 8) | Ori's acceptance (★) = the merge | **§6 COMPLETE** | — **done 2026-12-01** (D-083 addendum: all checks PASS; PR #1 squash-merged as `0c44175`; M14; both computers synced at `0ad9ea3`) |

**§6 depends on §5 only through releases:** `s56-r1.1` (now), `s56-r1.2` (the D-062 noun-ID fix), `s56-r1.2.1` (D-063 outages + D-064 checks), `s56-r1.3` (only
if Ori requests a supplement), and
`s56-v1` (R2). Any STOP of a T1–T7 or S1–S10 rule ends Efrat's session with **SEND TO PARTNER** (§8 M6).

## 5. Partner status (Ori updates it on each receipt)

| Delivery | From | Jobs | Received | `DELIVERY.json` sha256 | Recorded in `FROZEN_SILVER.json` |
|---|---|---|---|---|---|
| 1 (`data/incoming/efrat-s6/1/`; copy of `data/efrat-s6/efrat-s6/`) | Efrat (E3) | `noun-modern-r2` (1,668 items; made at `s56-r1.2`, clean; no QC STOP) | 2026-11-21 (`loc silver receive`; 81/81 hashes OK) | `51e3c7d9100052160cbad04d0a100dfb81601c195613b5cb94fbfbbfbcad44e8` | yes: final `noun_types_modern.csv` sha256 `88382c7d…1454` (labels NOT read) |
| 2 (`data/incoming/efrat-s6/2/`; verified copy of the Drive download `data/efrat-s6/efrat-s6 (1)-20261122T095313Z-1-001/efrat-s6 (1)/`: `silver (1)` → `silver`, `DELIVERY (1).json` → `DELIVERY.json`, bytes unchanged) | Efrat (E4) | `sentence-modern-dev` (101), `sentence-mikra-dev` (98), `anchor-mikra` (48); made at `a820d3e` (`s56-r1.2` + docs), clean; protocol, guideline and prompts = Ori's; no QC STOP, none accepted; 0 breaches; 0 qc_format; abstention 4.95 / 2.04 / 4.17%; first-run frame κ 1.0 / 0.916 / 0.922 | 2026-11-22 (`loc silver receive`; 176/176 hashes OK) | `acc3200bffc6b05a6acd540c4782a11b86ef85fa3439ed488a2d7c36dce81e95` | yes: `modern_dev_silver.csv` `b120c2b6…eaab`, `mikra_dev_silver.csv` `a62809f4…eb5c`, `anchor-mikra_silver.csv` `0bea5c56…e460` (labels NOT read) |
| 3 (`data/incoming/efrat-s6/3/`; verified byte-identical copy (525 / 525 files) of the download `data/efrat-s6-2/efrat-s6/`, which is kept unchanged; the folder is her whole outbox: the delivery 1 / 2 jobs again (identical to their records), `DELIVERY-1.json` / `DELIVERY-2.json` (= deliveries 1 and 2), `STATE.md`, proposals and `code/`, none of them received or merged) | Efrat (ES part 1) | `sentence-modern-s1-62013e6a05-dev` (36), `sentence-mikra-s1-e134ad4c7e-dev` (34), `screen-modern-367a8ebb9f` (181), `screen-mikra-c1965bbc54` (59); made at `s56-r1.3` (`2e8d660`), clean; protocol, guideline, prompts and `PROTOCOL_R2.md` = Ori's; no QC STOP, none accepted; 0 breaches; 0 qc_format; abstention 11.1 / 2.9 / 6.1 / 1.7%; first-run frame κ 1.0 / 1.0 / 0.913 / 0.918, is_target_verb κ 1.0 in all four | 2026-11-23 (`loc silver receive`; 256 / 256 hashes OK) | `002ae1820fccb2ef552d8b91f03961e5d9f32175edb3e16e50e17ef72de72572` | yes: `modern-s1-62013e6a05_dev_silver.csv` `e5ffaf71…d0eb`, `mikra-s1-e134ad4c7e_dev_silver.csv` `5ee6da49…15c6`, `screen-modern-367a8ebb9f_silver.csv` `9924a681…8e97`, `screen-mikra-c1965bbc54_silver.csv` `869e7102…0004` (labels NOT read) |
| 4 (`data/incoming/efrat-s6/4/`; verified byte-identical copy (667 / 667 files) of the download `data/efrat-s6-20261124T074929Z-1-001/efrat-s6/`, which is kept unchanged; again her whole outbox: the delivery 1–3 jobs (identical to their records), `DELIVERY-1/2/3.json` (= deliveries 1–3), `STATE.md`, proposals and `code/`, none of them received or merged) | Efrat (E5) | `sentence-modern-validation` (101; frozen at `b7e8ef2` = `s56-r1.2.1` + docs, clean; **QC STOP T5 accepted: `accepted_stop = "D-066"`**, `qc.json` + `QC_STOP.md` byte-identical to the D-066 diagnostic copies; qc_format 9 / 101 = 8.9%; abstention 10.9%; first-run frame κ 0.938), `sentence-mikra-validation` (98; frozen at `s56-r1.3` `2e8d660`, clean; no QC STOP, none accepted; qc_format 0; abstention 5.1%; first-run frame κ 0.917); protocol, guideline and prompts = Ori's; 0 breaches; is_target_verb κ 1.0 in both; delivery made at `s56-r1.3`, clean | 2026-11-24 (`loc silver receive`; 141 / 141 hashes OK; D-066 check passed) | `5e99a32150b5d5b22b14c39aba52f98fe54b26c7c052db56023088aa8e478a48` | yes: `modern_validation_silver.csv` `0047bd80…4aa1`, `mikra_validation_silver.csv` `0f2db059…15ad` (labels NOT read) |
| 5 (`data/incoming/efrat-s6/5/`: `DELIVERY.json` + its 212 listed files under their original names, each hash verified, taken from the Drive download `data/efrat-s6 (2)-20261124T080449Z-1-001/efrat-s6 (2)/` (kept unchanged; Drive renamed `silver` → `silver (1)`, `DELIVERY.json` → `DELIVERY (1).json` and the earlier jobs' names); the download also holds deliveries 1–4 (`DELIVERY-1…4.json` = their recorded sha256; 10 earlier jobs identical to their records), `STATE.md`, proposals, `code/`: none received or merged) | Efrat (E6) | `sentence-modern-test` (198; first-run frame κ 0.924; abstention 3.5%), `sentence-mikra-test` (191; κ 0.957; abstention 3.1%); frozen and delivered at `4e9e29f` (`s56-r1.3` + the delivery-3 record), clean; protocol, guideline and prompts = Ori's; no QC STOP, none accepted; 0 breaches; 0 qc_format | 2026-11-24 (`loc silver receive`; 212 / 212 hashes OK) | `46cadcfe8b07f7141ddfa4149f0133ec0090f7c5428fa3370ac6228065ac3c73` | yes: `modern_test_silver.csv` `a05d34db…a5ab`, `mikra_test_silver.csv` `bee40193…e0d1` (labels NOT read) |
| 6 (`data/incoming/efrat-s6/6/`: `DELIVERY.json` + its 192 listed files, original names, each hash verified, from the Drive download `data/efrat-s6 (3)-20261124T080450Z-1-001/efrat-s6 (3)/` (kept unchanged; same renames); the download also holds deliveries 1–5 (`DELIVERY-1…5.json` = their sha256; the earlier jobs identical to their records / to delivery 5): none received again) | Efrat (ES part 2) | `sentence-modern-s1-62013e6a05-validation` (30; κ 0.761), `sentence-mikra-s1-e134ad4c7e-validation` (31; κ 1.0), `sentence-modern-s1-62013e6a05-test` (54; κ 0.943), `sentence-mikra-s1-e134ad4c7e-test` (55; κ 0.942); counts = the registered supplements' splits; frozen and delivered at `4e9e29f`, clean; protocol, guideline and prompts = Ori's; no QC STOP, none accepted; 0 breaches; 0 qc_format; abstention 3.3 / 6.5 / 1.9 / 3.6% | 2026-11-24 (`loc silver receive`; 192 / 192 hashes OK) | `333b462366837767d3e310b53e4fe8cf9abc017eaf26b733cbe916daedbeeeb8` | yes: `modern-s1-62013e6a05_validation_silver.csv` `bfbcfe41…caf3`, `mikra-s1-e134ad4c7e_validation_silver.csv` `812ece9d…a73d`, `modern-s1-62013e6a05_test_silver.csv` `7f87c501…4113`, `mikra-s1-e134ad4c7e_test_silver.csv` `d775bee7…6c83` (labels NOT read) |

## 6. Announcements for Efrat (read by her `start` from origin)

- 2026-11-21: P0 (this file) is documentation only. Your pin holds: the pull rule (§1 step 2) allows it. Continue
  E1–E6 and use `start` / `end-of-session` from now on.
- **2026-11-21: `s56-r1.2` = the D-062 noun-ID fix (P1). Take it (stage EF), then redo E3.**
  - **What it is.**
    - Noun lists now have one row per lemma (`nouns-r2`). The r1 lists repeated a lemma tagged both NOUN and PROPN:
      Modern 1,763 rows for 1,734 lemmas.
    - Every silver job must have unique item ids.
    - Noun jobs are named after the list version (`noun-modern-r2`).
    - `annotation/` and `config/` are byte-identical to `s56-r1.1`.
    - The sentence, anchor and worked-example jobs behave exactly as before.
  - **EF (at the start of a session, never while a `step` is running).**
    1. `git status`: if tracked files are modified, STOP (M6).
    2. `git fetch origin --tags`, then `git merge --ff-only s56-r1.2`.
    3. These must all succeed, otherwise STOP (M6):
       - `git diff --quiet s56-r1.1 HEAD -- annotation/ config/`;
       - `git merge-base --is-ancestor s56-r1.1 HEAD`;
       - `uv sync`;
       - `uv run python -m pytest -q` (all pass).
    4. **A `noun-modern` job made before the fix, in any state** (created, in progress, frozen or delivered): keep it,
       and never step, finalize, import into or deliver it. The code refuses it anyway; `loc silver status noun-modern`
       still reads it. If it was already delivered, say so in your next M2 message: Ori records it, and it is never
       merged.
    5. Record EF in `STATE.md`. Your frozen sentence jobs and deliveries are untouched; continue your current
       E4–E6 stage as before.
  - **E3 again, with the corrected list:**
    1. `uv run python -m hebloc loc nouns list --corpus modern --source package --package <your package folder>`
       → `data/loc/nouns/modern/modern-nouns-r2-826929982d/`.
    2. **Check the list.** Its `nouns_to_label.csv` must have **1,668 data rows** (one per lemma) and sha256
       **`155e9b55639d4c4b6eb86e4709fff0db5299deecef4f9e8859da78afb7d0bd4f`**.
       - These are the values of Ori's repo-built list, so a match proves repo = package.
       - Any difference is a STOP (M6); never work around it.
       - The list is shorter than r1 (1,763 rows) because each lemma's NOUN and PROPN evidence is now summed, so the
         85% coverage cut is reached with fewer lemmas.
    3. `uv run python -m hebloc loc silver create --task noun --corpus modern --list data/loc/nouns/modern/modern-nouns-r2-826929982d/nouns_to_label.csv`
       → job `noun-modern-r2`.
    4. `uv run python -m hebloc loc silver import-pass noun-modern-r2 --pass A --from <your earlier proposals CSV> [--confidence-column <name>]`.
       - The result lists `dropped_duplicate`: lemmas that had two proposal rows. They, and lemmas new in r2, are
         labelled by an isolated pass A in the next step.
    5. `uv run python -m hebloc loc silver step noun-modern-r2`, repeated until `finalized` (or `STOP` → M6).
    6. `uv run python -m hebloc loc silver deliver noun-modern-r2 --out data/outbox/efrat-s6 --who efrat` → M2.
- **2026-11-22: `s56-r1.2.1` = D-063 (a launch refused by the usage limit is an outage, not an attempt) + D-064 (the
  corrected pull rule). Take it at the start of your next session (stage ED), never while a `step` is running.**
  - **What it is.**
    - D-063 (code: `src/hebloc/loc/silver.py`, `src/hebloc/cli.py`, tests). A launch that the Claude Code client
      refuses before doing anything (the usage / session limit) used to be filed as a breach, so two refusals raised a
      false SG3 STOP. Now it is kept on file as an outage, it is not an attempt, and `step` prints `WAIT` (exit code 3).
    - D-064 (docs). `annotation/silver/FROZEN_SILVER.json` is Ori's record of the hashes he received. It is not a
      pinned file, so the pull rule (§1 step 2) and the ES check exclude it.
    - The protocol, prompts, guideline, worked examples, anchor ids and `config/` are byte-identical to `s56-r1.1`;
      `pyproject.toml` and `uv.lock` to `s56-r1.2`. Every label rule and QC threshold is unchanged.
  - **ED (at the start of a session, never while a `step` is running).**
    1. `git status`: if tracked files are modified, STOP (M6).
    2. `git fetch origin --tags`, then `git merge --ff-only s56-r1.2.1`.
    3. These must all succeed, otherwise STOP (M6):
       - `git merge-base --is-ancestor s56-r1.2 HEAD`;
       - `git diff --quiet s56-r1.1 HEAD -- annotation/ config/ ':(exclude)annotation/silver/FROZEN_SILVER.json'`;
       - `git diff --quiet s56-r1.2 HEAD -- pyproject.toml uv.lock`;
       - `uv sync`;
       - `uv run python -m pytest -q` (all pass).
    4. **New behaviour.** A `step` that prints `"action": "WAIT"` (exit code 3) was refused by the usage limit. Stop
       stepping and run `step` again after the reset time it prints. It is not a STOP; send no M6.
    5. **An open (not frozen) job whose `QC_STOP.md` was caused by refused launches** (sessions with 0 tool calls):
       run `uv run python -m hebloc loc silver reclassify-outages <job>` once.
       - If it reports a `stop_superseded` file, continue with `step`.
       - Otherwise the STOP stands: M6.
       - Frozen jobs and earlier deliveries are never touched.
    6. Record ED in `STATE.md`, then continue your current stage (E5 or E6) as before.
    7. `annotation/silver/FROZEN_SILVER.json` is now in your checkout. Never edit or use it. When Ori later updates
       only that record, your pull rule treats it as documentation.
- **2026-11-23: D-066, Ori's decision on your E5 STOP (T5, `sentence-modern-validation`): accepted with stated
  reliability.** Documentation only: no release, no code, protocol, prompt or `config/` change; your pin is unchanged.
  - Run `uv run python -m hebloc loc silver finalize sentence-modern-validation --accept-stop D-066` once, at the start
    of a session; check that `FROZEN.json` has `"accepted_stop": "D-066"`.
  - Never rerun, edit or re-step that job; keep `QC_STOP.md` and every attempt.
  - Then continue E5: Mikra validation → `deliver` both validation jobs → M2. A STOP on Mikra validation is a new M6;
    D-066 covers only `sentence-modern-validation`.
- **2026-11-23: `s56-r1.3` = the G3 release (D-068, D-069, D-070): two supplements and two I-3 sense screens. Take it
  at the start of a session (stage ES), never while a `step` is running.**
  - **What it is.**
    - The Phase C code (C0, D-065; C1 fixes, D-067) and the registered supplements (`gold.FROZEN_SUPPLEMENTS`).
    - `config/` now holds the frozen noun types and unit map (O3). Your sentence jobs do not read them.
    - The pinned protocol files are byte-identical to `s56-r1.1`; `pyproject.toml` and `uv.lock` to `s56-r1.2`.
      The Phase C additions are new files in `annotation/silver/r2/`. Every label rule and QC threshold is unchanged.
    - Ori sends you the folder **`ori-g3`** (Drive / OneDrive / USB) with message M3. It holds ids and lexicon files
      only: no corpus text, no labels.
  - **Take the release (at the start of a session; finish nothing half-way: a running job stays as it is).**
    1. `git status`: if tracked files are modified, STOP (M6).
    2. `git fetch origin --tags`, then `git merge --ff-only s56-r1.3`.
    3. These must all succeed, otherwise STOP (M6):
       - `git merge-base --is-ancestor s56-r1.2.1 HEAD`;
       - `git diff --quiet s56-r1.1 HEAD -- annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv`;
       - `git diff --quiet s56-r1.2 HEAD -- pyproject.toml uv.lock`;
       - `uv sync`;
       - `uv run python -m pytest -q` (all pass).
    4. **Place Ori's folder** (copy, never edit):
       - `ori-g3/ident/I-1+I-4-fc200448c2/` → `data/loc/ident/I-1+I-4-fc200448c2/`;
       - `ori-g3/draws/screen/` → `data/loc/draws/screen/` (two folders: `mikra/mikra-screen-a9094f8c5a/`,
         `modern/modern-screen-220e9ec385/`).

       Every file's sha256 must equal the one in `ori-g3/G3.json` (`G3.json` itself has sha256
       `09280ef7e487d2b41558e54d63225951144cc3d9837d481c70276734cc387472`). Any difference is a STOP (M6).
    5. Record the release in `STATE.md`.
  - **ES, part 1 (after the job you are running now is finalized, before you open the next E5 / E6 job):** the
    supplement **dev** jobs and the two screens. Ori needs them first, to complete C1.
    1. **Redraw both supplements from your package.** Each must print the announced id and size, and its
       `manifest.json` must show `"frozen_check": {"items_match": true}` and the announced `items_sha256`. Anything
       else is a STOP (M6).
       ```
       uv run python -m hebloc loc gold supplement --source package --package <package folder> --corpus mikra --ident data/loc/ident/I-1+I-4-fc200448c2 --ordinal 1 --size 120 --approval D-068
       uv run python -m hebloc loc gold supplement --source package --package <package folder> --corpus modern --ident data/loc/ident/I-1+I-4-fc200448c2 --ordinal 1 --size 120 --approval D-069
       ```
       | Supplement | Items (dev / validation / test) | `items_sha256` |
       |---|---|---|
       | `mikra-s1-e134ad4c7e` | 120 (34 / 31 / 55) | `c79826c30e751a20e3a19903aee9ec53ce0aea67889d31adbc005f707e9a3b0c` |
       | `modern-s1-62013e6a05` | 120 (36 / 30 / 54) | `348bcb94123f958641eddb7e2c5ca19f4853c7126522baa2144be918e8027154` |

       The Modern draw reads all of Modern: it takes a while.
    2. **Create and step the jobs** (the pinned sentence prompt, guideline and QC; each job finalized and frozen
       before the next is opened):
       ```
       uv run python -m hebloc loc silver create --task sentence --corpus modern --split dev --sample data/loc/gold/modern/modern-s1-62013e6a05
       uv run python -m hebloc loc silver step sentence-modern-s1-62013e6a05-dev --source package --package <package folder>
       uv run python -m hebloc loc silver create --task sentence --corpus mikra --split dev --sample data/loc/gold/mikra/mikra-s1-e134ad4c7e
       uv run python -m hebloc loc silver step sentence-mikra-s1-e134ad4c7e-dev --source package --package <package folder>
       uv run python -m hebloc loc silver create --task instances --purpose screen --corpus modern --ids data/loc/draws/screen/modern/modern-screen-220e9ec385 --source package --package <package folder>
       uv run python -m hebloc loc silver step screen-modern-367a8ebb9f --source package --package <package folder>
       uv run python -m hebloc loc silver create --task instances --purpose screen --corpus mikra --ids data/loc/draws/screen/mikra/mikra-screen-a9094f8c5a --source package --package <package folder>
       uv run python -m hebloc loc silver step screen-mikra-c1965bbc54 --source package --package <package folder>
       ```
       Repeat each `step` until `finalized` (`WAIT` = the usage limit, as before; a STOP → M6). Expected `create`
       results (Ori's rehearsal from the package): `sentence-mikra-s1-e134ad4c7e-dev` 34 items, `items_sha256`
       `3ca27b3b83d78c16b83a5dd2dd234e12d4a3d2c5e474b9fb0c627d305269b671`; `screen-mikra-c1965bbc54` 59 items,
       `6e0b12a6306959d5c60d11c6a60a61cdc13bf176c1387936eb1c403025066252`; `screen-modern-367a8ebb9f` 181 items,
       `aa82ad0988dad7087d9b9394a22274ab5c996359906b85767c36d07821d654cc`. A different count or hash is a STOP (M6).
    3. `uv run python -m hebloc loc silver deliver sentence-modern-s1-62013e6a05-dev sentence-mikra-s1-e134ad4c7e-dev screen-modern-367a8ebb9f screen-mikra-c1965bbc54 --out data/outbox/efrat-s6 --who efrat`
       → M2.
    4. Then continue E5 / E6 as before.
  - **ES, part 2 (after E6):** the supplement **validation**, then **test** jobs, Modern then Mikra, created and
    stepped the same way (`--split validation`, then `--split test`) → `deliver` → M2.
- **2026-11-28: `s56-v1` = R2 (CHECKPOINT 2, D-082). Take it at the start of a session (stage E7), then E8 → E12.**
  - **What it is.**
    - The frozen §5 pipeline r2.0, unchanged since §5:
      - the G4 identification (`--ident frozen`);
      - resolver-r2.0, variant R0;
      - `config/noun_types.yaml` v1;
      - the unit map and the function list.

      Components and sha256 are in EFRAT_SECTION_6 §7 "R2 release notes".
    - The completed §5 results, in git:
      - `docs/SECTION_5.md` and `docs/SECTION_5_SUPPLEMENT.md`;
      - `results/loc/section5/` (tables);
      - `results/loc/section5_figures/` (figures);
      - the G5 / G6 ledgers in `annotation/gold/`.
    - Nothing comes by Drive. Everything you need is the tag plus your D-051 package.
    - The pinned protocol files are byte-identical to `s56-r1.1`; `pyproject.toml` and `uv.lock` to `s56-r1.2`.
    - There is no historical test silver (D-082).
  - **E7 (at the start of a session, never while a `step` is running).**
    1. `git status`: if tracked files are modified, STOP (M6).
    2. `git fetch origin --tags`, then `git merge --ff-only s56-v1`.
    3. These must all succeed, otherwise STOP (M6):
       - `git merge-base --is-ancestor s56-r1.3 HEAD`;
       - `git diff --quiet s56-r1.1 HEAD -- annotation/S56_SILVER_PROTOCOL.md annotation/S56_GUIDELINE.md annotation/silver/prompts/ annotation/silver/worked_examples.csv annotation/silver/anchor_ids.csv`;
       - `git diff --quiet s56-r1.2 HEAD -- pyproject.toml uv.lock`;
       - `git diff --quiet s56-v1 HEAD -- src/ config/` (the tag pin);
       - `uv sync`;
       - `uv run python -m pytest -q`: **the full suite must pass in your environment**. In Ori's scratch clone, 2 tests
         failed only because the clone has no `corpora/` and no `data/catalog/` (EFRAT §7 note). You have both, so
         any failure is a STOP;
       - `uv run python -m hebpack.verify` in your package folder → `VERIFY OK: 212 files, 5.15 GiB`;
       - `uv run python -m hebloc loc lexicon check --ident frozen` → `lexicon_sha256 74940f4a88a9ac089b317d46689a0dc294f93ab335a91b846b2b520ea3a30074`, `OK`;
       - `uv run python -m hebloc loc silver isolation-test --model opus` → `"ok": true`.
         - Run it once.
         - The default `haiku` failed twice in Ori's rehearsal (the canary reads were skipped, no violation). Only
           `--model opus` passed. Do not report the Haiku runs as passed.
         - A non-ok result is a STOP (M6), never a retry loop.
    4. Record E7 in `STATE.md`.
  - **E8 (the commands of EFRAT §7, from your package). Run `extract` and `classify` detached** (Ori: extract 61 min,
    classify 17 min, resolve 1 min). Expected values, all from Ori's rehearsal at the tag in a clean clone:
    - `loc extract` → `modern-all-verbs-66a5e7f8a7`: **19,612,455 instances, 21,069,756 arguments**; "units: audit
      passed, auto links in force True". The folder id must be exactly this; it is also the id of Ori's repo-built
      extract.
    - `loc resolve` → `rules-R0@s56-v1`: A 1,307,935; B 671,258; NON_LOCATIVE 2,464,991; AMBIGUOUS 116,440;
      UNDETERMINED 15,051,831.
    - `loc classify` → unit level, full view, k = 1: A 5,702; A/B 5,967; B 3,995; AMBIGUOUS 326; NON_LOCATIVE 4,206;
      INSUFFICIENT_EVIDENCE 42,967.
    - sha256 in `classes-R0/`:
      - `verb_classes.parquet` `b6e0608f7022b746542646ad462b8bb2319c7c93fbd9c48f4552776d10a73083`;
      - `verb_profiles.parquet` `8f7ed9787ac461732695fc4916c5075140172b8cd7d70b12396b12bb54f9fdf2`;
      - `swap_candidates.parquet` `6c7f56f28d19d4aa1bb86484f13d5cb6b21c8d936944b64ee94863b678268b7c`.
    - `loc verify` → `OK` on `<X>`, `<X>/roles-R0` and `<X>/classes-R0`. Each manifest shows `git_tag` `s56-v1` and
      `dirty` false.
    - `loc swap` prints Hebrew. A Windows console may show it garbled; the parquet file is authoritative.
    - Any other id, count or hash is a STOP (S1, M6). Never work around it.
  - **E9.**
    - `loc draw review --input <X> --variant R0` → `modern-review-9db391c893`, 1,000 items, `items_sha256`
      `91ce1bb5edee23b57778456d63295dad326073460122bcc99e4a6738b75265fc`.
    - `loc draw template --input <X>` → `modern-template-f1a58cb0a3`, 200 items, `items_sha256`
      `bf11721467bc7f8ccda35d9b8a8c216c37bec06064fdf28a6f230bcb9d6c31f0`.
    - `loc silver create --task instances --purpose review --corpus modern --ids data/loc/draws/review/modern/modern-review-9db391c893 --source package --package <package>`
      → job `review-modern-91ce1bb5ed`, 1,000 items, `items_sha256`
      `1d3ea2db3e66a8ab21d13add2381e22144d86cc5bda6558068625f3438a64c95`.
    - `loc silver create --task template --ids data/loc/draws/template/modern/modern-template-f1a58cb0a3` → job
      `template-modern-bf11721467`, 200 items, `items_sha256`
      `c9fcc96061b68ef11bb21579aff182729ffddd01f010b4534e792ab11c13fd92`.
    - Then `step` each job until `finalized` (the protocol and `annotation/silver/r2/PROTOCOL_R2.md`). *(Superseded by
      D-083: no `deliver` and no M2 after E9; continue with E10.)*
  - **E10–E12** as in EFRAT §9.3 steps 4–6 (as revised by D-083, below).
  - **Unchanged:** EA stays on hold; EN (`noun-modern-r3`) stays optional.
- **2026-12-01: D-083, how §6 is finished. Documentation only: `s56-v1`, `src/`, `config/` and the protocol are
  unchanged. Read it with `git show origin/main:docs/STAGES.md` and `git show origin/main:docs/EFRAT_SECTION_6.md`.
  Do not pull yet.**
  - **You own all of §6:** computations, statistics, tables, figures, analysis, and a complete Hebrew chapter
    `docs/SECTION_6.md` (+ `docs/SECTION_6_SUPPLEMENT.md` if needed) with review PDFs. The chapter replaces `REPORT.md`
    and follows the §5 conventions (EFRAT §9.3 step 5).
  - **No intermediate deliveries.** E9 goes straight to E10. Delivery 8 needs nothing more; Ori does not receive it.
  - **Stay at `s56-v1` until the end of E11** (§1 step 2). Your reset to the tag was right.
  - **E12 = one pull request from your fork,** after a private backup of the restricted data and a hygiene PASS. The
    exact steps, the permitted files and the checks are in EFRAT §9.3 step 6 and §10. **Nothing is pushed anywhere
    before `publication_hygiene.py` reports PASS:** a pull request's commits stay on GitHub for good.
  - **Then:** Ori's merge check (E-done) → merge → M14 → you pull, and both computers verify that they are in sync.
- **2026-12-01: E-done. Your pull request #1 is merged (`0c44175`); §6 is COMPLETE.** Every check passed (D-083
  addendum E-done). Your D-083 tag pin ends now.
  - Do the M14 sync (EFRAT §9.3 step 6.9):
    1. `git switch main`
    2. `git pull --ff-only`
    3. `git branch -D section6`
    4. check: HEAD = `origin/main`; no tracked changes; local tags = remote tags.
  - After the sync, `docs/pdf/` holds all four review PDFs (§5 and §6). The §5 PDFs came after `s56-v1`, so your
    tag-pinned checkout did not have them; this was not a sync fault.
  - If Claude Code says it cannot render a PDF ("pdftoppm is not installed"), the file is fine: open it in Edge, or
    extract its text with PyMuPDF.
  - Keep your private backup; the fork may be deleted. No further §6 stage. EA stays on hold; EN stays optional.

## 7. Efrat's `STATE.md` (local: `data/outbox/efrat-s6/STATE.md`, never git)

```
# §6 state — Efrat (local; never in git; travels with each delivery)
Current stage: E<n> — <done | in progress | waiting>
Last session: <date> — <what was done, checks passed>
Deliveries sent: <n>. <date> <jobs> DELIVERY.json sha256 <hash> via <Drive/OneDrive/USB>
Waiting for: <nothing | Ori's decision on QC_STOP <job> | announcement s56-r1.3 | s56-v1 | Ori's merge check>
Backup (D-083): <archive name> <bytes> sha256 <hash>, checked <date>; pull request: <link> <open | merged>
Next: start → E<n+1>
```

## 8. Message templates (printed by `end-of-session`)

- **M1 (Ori → Efrat, after P0's push):** "I pushed a documentation-only update (STAGES.md). Type `start`: your Claude
  Code will pull it (your pin still holds). From now on, begin each session with `start` and finish it with
  `end-of-session`."
- **M2 (Efrat → Ori, each delivery):** "Delivery `<n>` (`<jobs>`) is at `<link>`. `DELIVERY.json` sha256 `<hash>`."
  Ori downloads it into `data/incoming/efrat-s6/<n>/` → stage R.
- **M3 (Ori → Efrat, a supplement):** "Supplement `<id>` approved (`<decision>`). Type `start`: it fast-forwards to
  `s56-r1.3` and runs ES."
- **M7 (Ori → Efrat, after P1's push):** "I released `s56-r1.2` (D-062: a fix for duplicate noun IDs in the noun
  lists; the protocol, prompts and guideline are unchanged). Type `start`: it fast-forwards to `s56-r1.2` (stage EF)
  and then redoes E3 with the corrected Modern noun list. Do not use your earlier `noun-modern` job; keep it. Your
  sentence work (E4 on) is not affected."
- **M8 (Ori → Efrat, after P2's push):** "I released `s56-r1.2.1` (D-063: a launch refused by the usage limit is now a
  WAIT, not a breach; D-064: the pull rule ignores my `FROZEN_SILVER.json` record). The protocol, prompts, guideline
  and config are unchanged. At the start of your next session type `start`: it fast-forwards to `s56-r1.2.1` (stage
  ED), then continues your current stage. Never take it while a `step` is running."
- **M9 (Ori → Efrat, an audit draw; D-065):** "The class / identity audit ids for `<corpus>` (`<draw id>`,
  `items_sha256` `<hash>`, `<n>` instances; ids only) are at `<link>`. At the start of your next session, type `start`:
  it runs stage EA (`create --task instances --purpose audit`), then continues your current stage."
- **M10 (Ori → Efrat, a decision on her QC STOP; first used for D-066):** "Decision on your STOP `<rule>` on `<job>`:
  **`<decision id>`, `<option>`**. At the start of your next session type `start`, then run
  `uv run python -m hebloc loc silver finalize <job> --accept-stop <decision id>` and check that `FROZEN.json` shows
  `"accepted_stop": "<decision id>"`. Do not rerun, edit or re-step the job. Then continue `<stage>` as planned."
- **M4 (Ori → Efrat, R2; expanded by D-082):** "`s56-v1` (R2, CHECKPOINT 2) is released on GitHub.
  - **What you receive** (all in git, with the tag; nothing comes by Drive):
    - the frozen §5 pipeline (code + config, unchanged since §5);
    - its exact commands for §6 (EFRAT_SECTION_6 §7 'R2 release notes' and §9.3);
    - the expected values of every step (the STAGES.md §6 announcement);
    - our completed §5 results.
  - **What to do:** at the start of your next session type `start`. It fast-forwards to `s56-v1` and runs E7 (the
    checks), then E8 (the all-verbs runs on Modern from your package), E9 (the candidate review and template SILVER
    jobs), E10–E12 (your §6 analyses, `REPORT.md`, the delivery). Any difference from the announced values is a STOP
    (M6).
  - **Where the §5 results are:** `docs/SECTION_5.md` (the chapter) and `docs/SECTION_5_SUPPLEMENT.md`;
    `results/loc/section5/` (tables) and `results/loc/section5_figures/` (figures). Read them for your feedback to §5;
    never recompute them.
  - **Not affected:** EA stays on hold; EN (`noun-modern-r3`) stays optional."
- **M5 (Ori → Adi, R2): withdrawn (D-079).** Adi has no §5 role.
- **M11 (Ori → Efrat, the D3 Modern noun list; D-077; only after the scratch-clone rehearsal at `s56-r1.3` passes):**
  "The Modern noun list `<list id>` (`<n>` lemmas, `nouns_to_label.csv` sha256 `<hash>`) is at `<link>`. Place it at
  `data/loc/nouns/modern/<list id>/`, check the sha256, then `loc silver create --task noun --corpus modern --list
  <that folder>/nouns_to_label.csv` → job `noun-modern-r3` → `step` until `finalized` → `deliver` → M2. No `git` step;
  your pin is unchanged. EA stays on hold."
- **M12 (Ori → Efrat, after D-083's push; sent once):** "D-083 changes how §6 ends: you own all of §6, there are no
  intermediate deliveries, and E12 is one pull request from your fork. Stay at `s56-v1` until the end of E11. Read
  D-083 with `git show origin/main:docs/decisions.md`, then the §6 announcement of 2026-12-01 and EFRAT §9.3 / §10 /
  §12 with `git show origin/main:<file>`, and continue your current stage." (The full message for her Claude Code was
  given with D-083.)
- **M13 (Efrat → Ori, E12):** "§6 is ready for your merge check: pull request `<link>` (branch `section6`, commit
  `<sha>`). `publication_hygiene.py --profile s6`: PASS, positive control `<k>/<k>`. `review_pdf.py`: CHECKS OK. Backup
  `<archive>` sha256 `<hash>`, kept privately."
- **M14 (Ori → Efrat, after the merge):** "Merged; §6 is COMPLETE, and my record commit is pushed. At the start of your
  next session: `git switch main`, `git pull --ff-only`, `git branch -D section6`, then check that `git rev-parse HEAD`
  = `git rev-parse origin/main`, that `git status --porcelain --untracked-files=no` is empty and that
  `git show-ref --tags` = `git ls-remote --tags origin`. Keep your backup. You may delete your fork."
- **M6 (Efrat → Ori, a STOP):** "STOP `<rule>` at `<stage>`: `<message>`; `git describe --tags --always`; `<job>`
  `QC_STOP.md` / `DELIVERY.json`." Efrat then WAITs for Ori's project-level decision.

## 9. Open items that do not block the next stage

- B1: resolved at C0 (D-065): supplement jobs, I-1 … I-5, the screen draw, the §6 silver tasks, the class /
  identity audit task (run by Efrat's Claude Code, stage EA).
- B2: Efrat's Claude Code must support `--restricted` (E1 isolation test; a STOP goes to Ori).
- B3: the confidence-column name of her Modern pass A file (`import-pass --confidence-column`, E3).
- B4: the CHECKPOINT 2 decisions. The stage-2 split is **resolved by D-079** (Ori runs everything centrally). The
  historical test silver is **resolved by D-082** (2026-11-28): none; Hazal / Medieval / Haskala stay descriptive.
- B5 (D-064): once O3's `config/` commit is pushed, `config/` differs from Efrat's tag, so her documentation-only pulls
  stop until the next announced tag. Announcements still reach her (`git show origin/main:docs/STAGES.md`). This is
  by design; no action.
- B6 (O3, information): of the 125 cross-corpus conflicts in `noun_types.yaml` v1, only 13 are type vs type; 112 are
  UNCLEAR in one corpus vs a type in another. The released merge rule (`s56-r1.1`, G1) counts both as conflicts →
  UNCLEAR. Kept as is; a change would need a decision entry and a code change.
- B8 (D-083, information): Delivery 8 (`review-modern-91ce1bb5ed`, `template-modern-bf11721467`) followed the old E9
  announcement. It is not received (no stage R; Ori's code never reads these labels) and stays with Efrat as a second
  copy. The jobs' hashes reach git in `results/s6/RESTRICTED_DATA.json` with the pull request.
- B9 (E-done, information; not fixed, D-083 addendum): `publication_hygiene.py` crashes printing its summary to a
  piped cp1252 console (use `PYTHONIOENCODING=utf-8`); `review_pdf.py` needs an absolute `--out` and a wait for Edge
  on some computers; `gh repo fork <repo> --remote` is rejected by gh 2.106 (add the remote by hand).
- B10 (D-084, + its addendum of editorial decisions: what goes in the main report, the shared §5 + §6 appendix, the
  package, or is omitted): at §9–§10, a separate, clean, compact submission package (report, research code, dependencies, cited
  results, reproduction instructions, AI disclosure), built from the repo without deleting from it. Not started; no
  cleanup before Ori opens §9–§10.
- B7 (O3, information): the historical `--exclude-typed` lists held 727 rows (Hazal 213, Medieval 199, Haskala 315;
  497 distinct lemmas), not the ~110 estimated in `S56_R1.md`; the pre-registered 85% cut was applied unchanged.
