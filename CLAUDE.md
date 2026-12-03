# CLAUDE.md — Hebrew Locative Verbs (BGU NLP mini-project, 2027)

## Purpose & scope
Test Doron & Dubnov (2017) "Locative Alternation Preposition Identity" (verbs that alternate between
Frame A [Locatum = direct object] and Frame B [Location = direct object] keep the same preposition:
ב- for putting, מן/מ- for removal) on 5 Hebrew corpora, using Dicta's parser.

**★ NEXT SESSION = §10, the submission package, in Plan Mode (D-097). §1–§9 are complete; the history follows.**

**CURRENT SCOPE (2026-11-21): stage 3, Phase B + the AI-only SILVER workflow (D-061) RELEASED as R1.1 = tag `s56-r1.1`
(G1 done: commits ebabdfc + 5341964, pushed). Efrat runs her silver steps (EFRAT_SECTION_6 §9.2 steps 4–9). Ori's
silver steps run one per session (docs/STAGES.md §3); Phase C NOT started (needs G2).**
**2026-11-21: P1 RELEASED** as tag `s56-r1.2` (0396a2b, pushed). P1 = the D-062 fix for the duplicate-noun-ID defect
that stopped O1's first attempt: `nouns-r2` lists with one row per lemma, unique silver ids, noun jobs
`noun-<corpus>-r2`. Efrat takes it as stage EF, then redoes E3.
**2026-11-21: O1 DONE.** `noun-mikra-r2` is frozen: 979 lemmas, κ 0.907, 0 breaches.
The pre-fix jobs (`noun-mikra`, any `noun-modern`) are kept and never used.
**2026-11-22: O2 DONE.** Frozen: `audit` 95/100 (exactly the threshold; an AI audit), `variant` 136/160 agree,
`unit` κ 0.873 (1,440 links / 625 no link). **D-063** (usage-limit refusal = outage, not attempt) is local commit
`83aade8`, NOT pushed.
**2026-11-22: R (delivery 2) DONE.** Efrat's dev silver (Modern 101, Mikra 98) and anchor (48) were received, their
hashes recorded in `FROZEN_SILVER.json`; no labels read.
**2026-11-22: P2 (D-064) DONE.** D-063 released to Efrat as tag `s56-r1.2.1` (4fd17e5, pushed; her stage ED, message
M8); `annotation/silver/FROZEN_SILVER.json` is excluded from the pinned-file checks (the pull rule, G3, ES).
**2026-11-22: O3 DONE.** `config/verb_units.yaml` (2,065 links reviewed, 1,440 accepted; AI audit 95/100 passed)
and `config/noun_types.yaml` v1 (2,777 lemmas; 125 cross-corpus conflicts → UNCLEAR) frozen before any dev silver
was read; local commits `d6f6cf9` + `d75dbe5`.
**2026-11-22: C0 DONE** (D-065): the Phase C build, code and pre-registration only (`loc ident`, `loc draw`,
supplement / `instances` / `template` silver jobs, addendum `annotation/silver/r2/`); local commit `87a106d`, NOT pushed
(G3 or G7). No silver opened, drawn or run.
**2026-11-22: G2 DONE**: Ori approved opening the dev silver (prerequisites verified; no label read at G2).
**2026-11-23: C1 DONE on dev** (D-067): candidates in `data/loc/ident/`; **I-2 not adopted** (9/28 = 32.1% < 50%);
I-1/I-4 need the supplement and I-3 the sense screen. Two C0 fixes in local commits `78d4a7e` + `f946d2a`, NOT pushed.
**2026-11-23: G3 DONE** (D-068 … D-070): supplements `mikra-s1-e134ad4c7e` + `modern-s1-62013e6a05` registered in
`gold.FROZEN_SUPPLEMENTS` (commit `8a40026`); I-3 screens `mikra-screen-a9094f8c5a` + `modern-screen-220e9ec385`;
transfer `data/outbox/ori-g3/` → Efrat (M3); tag `s56-r1.3`.
**2026-11-23: R DONE (delivery 3 = ES part 1):** the supplement dev silver (Modern 36, Mikra 34) and the screens
(Modern 181, Mikra 59) were received, their hashes recorded in `FROZEN_SILVER.json`; no labels read.
**2026-11-23: C1 part 2 DONE** (D-071): I-1 and I-4 NOT adopted (pass in Mikra, fail in Modern: 0.700 / 0.692 < 0.80;
both corpora must pass); I-3 applies to 6 keys → candidate `I-3p-ee9b370a92`. Code `loc ident supplement | screen |
decide`, `build --i3-keys` in local commit `7215748`, NOT pushed.
**2026-11-23: G4 DONE** (D-072): the identification is frozen NEXT TO R1 in `config/ident/I-3p-ee9b370a92/` (`lexicon-v2`
= R1's lexicon bytes, `forms-v3` = I-3 on 6 keys; `lexicon_sha256` `74940f4a…`; R1's config files and `826929…`
unchanged); use **`--ident frozen`**. Local commits `51e7a5c` + `8567f0a`, NOT pushed (G7).
**2026-11-23: C2 DONE** (D-073): resolver-r2.0 run unchanged with `--ident frozen` on Mikra + Modern and scored on the
dev silver + the paper examples (`docs/S56_R2.md` §9); code `loc score` strata / `--paper` / `--errors` in local commit
`ccb7b21`, NOT pushed. Ori accepted P1 + P3 + P4 (keep resolver-r2.0 and its config for G5; no noun-type change from
dev; report per stratum) and rejected P2.
**2026-11-24: R DONE (delivery 4 = E5):** the validation silver (Modern 101, accepted STOP D-066 verified; Mikra 98,
no STOP) was received, its hashes recorded in `FROZEN_SILVER.json`; no labels read, nothing scored.
**2026-11-24: R DONE (deliveries 5 = E6 test silver, Modern 198 / Mikra 191; 6 = ES part 2, supplement validation +
test):** hashes recorded (16 jobs); no labels read, nothing scored. Efrat waits for `s56-v1` / EA.
**2026-11-24: G5 DONE** (D-074): `loc score --choose` run once (C2 extracts, `--ident frozen`) → **R0 chosen**. Pooled
clean macro-F1 (agreement with SILVER) was R0 0.307 / R1 0.333 / R2 0.325, but R1 and R0 differ on one item (McNemar
p = 1.0), so the simpler R0 wins. Ledger `annotation/gold/VALIDATION_CHOICE.json`. The exposure register was
regenerated first (local commit `498a9e8`). Not pushed (G7).
**2026-11-24: G6 DONE** (D-075): the test silver read once per corpus (`annotation/gold/FINAL_TEST.json`): clean macro-F1
R0 Mikra 0.156, Modern 0.230 (agreement with SILVER). Paper replication: Mikra class = paper 0.202; identity 39 attested /
22 counterexample. BHSA sensitivity (`hebloc.loc.bhsa_ident`): per-verb changes, aggregate holds. Determinism and
repo = package OK after a `classify` fix (code commit `42bf981`, NOT pushed). Mikra audit draw `mikra-audit-0d6606657f`
(807 ids) → `data/outbox/ori-g6/` → Efrat (M9, stage EA).
G6 results approved by Ori (2026-11-24); record committed locally, NOT pushed.
**2026-11-24: D1 + D2 DONE** (D-076; Ori approved D1 + D2 only): the diagnosis of the low G6 agreement (`loc diagnose
run`, code `a0e6678`, `docs/S56_R2.md` §12). Most COUNTEREXAMPLEs rest on one instance (Mikra 21 / 22 vanish at m = 2);
the weak DO-only / partitive rules drive the decided errors; the silver is not the main cause (anchor 44 / 46).
Recommendation: improve first (D3), then a smaller re-drawn audit. **PAUSED: G7, D4, EA** (the M9 package was
delivered; EA on hold, Ori tells Efrat). All annotation stays AI-based.
**2026-11-24: D3 APPROVED (D-077)**: a versioned candidate r2.1 next to the frozen r2.0, built in sub-stages D3a … D3e
(`docs/STAGES.md` §3):
- Mikra suffixes / voice from lexicon morphology, checked against BHSA;
- noun types v2 (Modern via Efrat, M11);
- evidence tiers with strong-first classes.

Frozen artefacts stay byte-identical (hashes in D-077). No validation or test read; no push. **D3a (pre-registration)
DONE.** **D3b DONE (2026-11-24; Ori accepted):**
- `extract-r2.1` S1 / S2 (Mikra only, Ori) failed AC2 against BHSA: S1 precision 0.805 < 0.95; S2 0.731, fallback
  scope 0.200.
- So both are **OFF, never tuned or retried**: r2.1 extraction = r2.0 rows + source columns.
- Code `7fbf80e` (local, NOT pushed); `docs/S56_R2.md` §13.1.

**D3c DONE (2026-11-24; Ori approved the file):** `config/noun_types_v2.yaml` (`c9ddbac6…`, 3,296 lemmas; v1 unchanged)
= the 5 r2 jobs + `noun-mikra-r3` (519, κ 0.842) under conflict rule v2 (112 type-over-UNCLEAR, 13 stay UNCLEAR); use
`resolve --noun-types v2` (→ `roles-<v>.ntv2`). Historical r3 + Efrat's `noun-modern-r3` (M11, stage EN) → v2.1 later.
Pre-registered r2.1 extracts `mikra-lexicon-r21-e512b9346b` / `modern-lexicon-r21-9deeda7aaa` (rows = r2.0). Local
commits `0f275a9` + `cbfecb7`, NOT pushed.

**D3d DONE (2026-11-24; Ori approved the code commit and two readings: ANIMATE counts as typed; strong-first at every
k):**
- `resolver-r2.1` (`config/locative_resolver_r2.1.yaml`; `resolve --resolver r2.1`, R0 only; outcomes = r2.0;
  complementary two- / one-sided; `tier`);
- classify-r2.1 (strong-first, `weak_only`, `class_all_evidence`, `identity_verdict_m2`);
- `--roles <tag>` selectors (score: dev only).

r2.0 is reproduced byte for byte; on Mikra, r2.1 vs r2.0 + v2 differs in 0 of 12,016 instances. Local commit
`b401d52`, NOT pushed.

**D3e DONE (2026-11-25; Ori approved): r2.1 was NOT accepted as the D4 candidate. AC2 and AC3 failed** (AC3 strict:
Mikra DO recall unchanged; Modern decided precision 14/22 = 0.636 < floor 0.667); AC1, AC4, AC5 and AC6 were met.
**r2.0 stays the primary §5 result**; frozen artefacts and the G5 / G6 ledgers are unchanged. Code `3264f11`
(`loc diagnose ladder`; local, NOT pushed); record `docs/S56_R2.md` §13.4, D-077 addendum D3e.

**2026-11-25: METHODOLOGY REVIEW + P3 DONE (D-078; Ori chose Option A + the reporting-only items of B).** Review:
`docs/S5_METHODOLOGY_REVIEW.md`.
- **r2.0** (R0, noun types v1, `--ident frozen`) **is the primary §5 pipeline for all five corpora. The F1 track is
  closed**: no D4, no redesign. r2.1 and noun types v2 are sensitivity sources only.
- **G5 / G6 unchanged.** The strong-evidence and m = 2 / 3 views are **exploratory sensitivity analyses**, never
  confirmatory (S56_R2 §14).
- **Paused:** D4 and the old EA (807 items). **G7 is a separate ★ stage, not decided.** (Adi: see D-079 below.)
- **Priority: complete the assignment.** In order:
  1. §5 on Hazal / Medieval / Haskala;
  2. the cross-period comparison;
  3. §1, §7, §8, §9, §10.

**2026-11-25: P4 DONE (D-079; docs only). Ori is solely responsible for ALL of §5** (Mikra, Hazal, Medieval, Haskala,
Modern). **Adi is removed from §5:** no §5 tasks, cross-checks, computations or deliverables. There is no
`ADI_SECTION_5.md` and no §5 workflow for her. Never assign her §5 work.
- Gates:
  - O4 = a coverage check after H1 (no merge).
  - O5 needs O4 + ★ Ori, not G7.
  - G7 (paused) keeps only `s56-v1` for Efrat and the historical test-silver question.
- D4, the old EA and G7 stay paused. Local docs commit; no push, no tag.

**2026-11-25: H1 DONE** (`docs/S56_R2.md` §15): the frozen r2.0 pipeline ran on Hazal, Medieval and Haskala, centrally
on the clean `70f3729`.
- Folders: `hazal-lexicon-5e96e5fef0`, `medieval-lexicon-b3831ff285`, `haskala-lexicon-449ebadb17`.
- Checks: `loc verify` OK; determinism and repo = package identical; nothing frozen changed.
- All figures are descriptive (no historical SILVER). Local docs commit; no push, no tag.

**2026-11-25: O4 DONE** (`docs/S56_R2.md` §16; read-only): all five corpora have complete, frozen r2.0 outputs;
`loc verify` 20 / 20 OK; provenance, run lists and reconciliation OK (0 problems). Ori's caveat question:
`unit_link_*` = 0 by construction (lexicon mode; unit links matter only for §6), and the PROVISIONAL `report.md`
header is a label only (no code change; `SECTION_5.md` cites the CSVs and states the status). Neither affects §5
completeness. Local docs commit; no push, no tag.

**2026-11-25: O5a DONE** (D-080; `docs/S56_R2.md` §17).
- **D-080:** no audit at O5; O5 is split into O5a (statistics) and O5b (`SECTION_5.md`); every table carries a status
  label (primary / sensitivity / descriptive / exploratory).
- **Code** `4f977fd` (`loc section5 run --ident frozen --input <x5>`; local).
- **Run** `data/loc/section5/section5-o5-4f977fd` = `results/loc/section5/` (14 tables).
- **Checks:** reconciliation OK × 5 (Mikra / Modern views byte-identical to D-076); determinism 16 / 16; nothing
  frozen changed.
- **Ori: the tables are reproducible pipeline outputs, NOT validated linguistic conclusions.**

**2026-11-28: O5b DONE = ★ §5 COMPLETE** (D-081; `docs/S56_R2.md` §18; Ori approved CP3).
- `docs/SECTION_5.md`: the Hebrew §5 chapter (nine sections, 6 tables, 3 figures); `docs/SECTION_5_SUPPLEMENT.md`:
  method details, moved tables, the traceability table, reproduction.
- Report-only scripts outside `src/`: `scripts/section5_figures.py`, `section5_evidence.py`, `section5_qc.py`
  (outputs `results/loc/section5_figures/`). Re-run `section5_qc.py` after any edit of the chapter.
- Nothing frozen changed; local commit; no push, no tag.

**2026-11-28: G7 DONE (D-082) = CHECKPOINT 2: R2 released as annotated tag `s56-v1`, pushed with `main`.**
- **No historical test silver** (§5 unchanged, COMPLETE). R2 = the frozen r2.0 pipeline (no `src/` / `config/`
  change). The I2 tag pin is enforced by Efrat's E7 git check plus Ori's manifest check.
- Ori approved ★ A, ★ B (the rehearsal of E7–E9 matched every frozen result; the full-history hygiene of the 33
  unpushed commits was clean) and ★ C. The tag is on the docs-only commit D.
- E7's isolation test names `--model opus`: the default `haiku` failed 2 / 2 in the rehearsal, which is not a pass.
  Efrat must pass the full test suite in her own environment.
- **Next: WAIT** for Efrat's §6 delivery (E7–E12 → R → E-done). The remaining report sections (§1, §7, §8, §9, §10)
  need Ori's opening. D4 and EA stay paused.
- **2026-11-29: review PDFs** `docs/pdf/SECTION_5.pdf` + `SECTION_5_SUPPLEMENT.pdf` (approved by Ori; commit `18d0f24`,
  pushed, `main` only). Review copies: the Markdown stays authoritative; final formatting is §9. `s56-v1` unchanged.
- **2026-12-01: D-083, how §6 ends.**
  - Efrat owns all of §6, including the Hebrew `docs/SECTION_6.md` and its review PDFs.
  - No intermediate deliveries; Delivery 8 is not received.
  - She stays at `s56-v1` until E11.
  - E12 = one pull request from her fork, adding only new files, after a private backup of the restricted data and
    `scripts/publication_hygiene.py --profile s6` PASS.
  - E-done = Ori's light merge check (STAGES.md §4), then a squash merge and the sync of both computers.
- **2026-12-01: E-done DONE = ★ §6 COMPLETE** (D-083 addendum).
  - PR #1 (`efratbou:section6`, `68172d5`) passed every check (hygiene, manifests, chapter QC, PDFs).
  - Ori squash-merged it as `0c44175` (tree = the reviewed commit; `src/` / `config/` = `s56-v1`; §5 unchanged).
  - The record commit `0ad9ea3` is pushed (`main` only); M14 was sent. **Final sync verified (2026-12-01):** Ori and Efrat both at `0ad9ea3` = `origin/main`, tracked trees clean, tags = remote, all four review PDFs present.
  - The §5 PDFs Efrat "could not see" were her tag-pinned checkout, not a sync gap.
  - **D-084:** the final submission (§9–§10) = a separate, clean, compact package built from the repo (no internal
    workflow docs, abandoned experiments, temporary or duplicate files, prompts or agent logs; AI disclosure and
    reproducibility kept). **Not started; no cleanup now.**
- **2026-12-03: §7 (the classifier) is written** (plan D-086; the lecturer's answers D-085). Its features are now chosen inside every
  fold, and everything was rerun (D-090); the conclusions are unchanged.
- **2026-12-03: the language editing of §1–§7 is finished (D-088, D-089).**
  - Eight PDFs in `docs/report/` (chapters 1, 4, 5, 6, 7; appendices of 5, 6, 7); edited text in `docs/report/source/`.
  - The original §5 / §6 files stay unchanged (D-084). `docs/currentDOCfor1-4.docx` is never committed.
- **★ 2026-12-03: §7 and the language editing of §1–§7 are COMPLETE** (D-091): approved by Ori and pushed (`main` only).
- **★ 2026-12-03: §8 is COMPLETE (D-092, D-093)**: DictaBERT vectors in the §7 classifier; chapter `docs/report/chapter_8.pdf`, approved by Ori.
  Pushed with Ori's approval (`main` only; the two exceptions are in D-093).
- **★ 2026-12-03: §9 is COMPLETE (D-095 … D-097)**: the final report is approved. **It is private: never in git, in any version.** Approved copy, source and
  ID numbers: `data/submission/` (Ori's computer); build and checks: `scripts/final_report.py`.
- **NEXT = §10, the submission package; not started.** Start in Plan Mode with Ori's instructions in D-097 (and D-084). D4 and the old EA stay paused.
- **THE ORDERED WORKFLOW IS `docs/STAGES.md`** (both people, through §5 and §6 completion): every session starts with
  `start` (STAGES.md §1: sync, checks, the next eligible stage) and ends with `end-of-session` (STAGES.md §2: update
  the docs, then exactly one of CONTINUE / SEND TO PARTNER / WAIT). One stage per session. Plan files are not durable:
  the repo is the record.
- **D-061 (accepted 2026-11-21): zero manual data work.**
  - Claude Code does all annotation, noun typing, verb linking, checks and audits, as **SILVER** (`label_source = ai`):
    never human gold, never reported as validated accuracy.
  - Protocol: `annotation/S56_SILVER_PROTOCOL.md`; code `hebloc.loc.silver`, `loc silver …`.
  - Safeguards: SG1 isolated workspaces outside the repo (restricted headless sessions, canary, access log); SG2 freeze
    + hashes in `annotation/silver/FROZEN_SILVER.json` before any read; SG3 pre-registered recovery → STOP with
    project-level options only.
  - **Efrat's Claude Code annotates all sentences** (both samples, dev first; pinned to `s56-r1.1`).
  - **Ori's Claude Code (the developer) never annotates sentences.** It makes the Mikra and historical noun types, the
    unit links, the P5 evidence and the AI audit.
- **STOP-B decided (D-060 accepted):** OTHER compared by exact preposition; חייב and ניתן listed, נראה not; the
  resolver config approved; the review cut obsolete; the A7 draft withdrawn.
- **D-059 (accepted):** OI-1/OI-2 investigated; the shared policy `vunit-v1` and adjustments A1–A7 approved by Ori.
  - Verb unit = root + template.
  - Automatic links only for unambiguous same-binyan participles, after a 100-link audit; every other link is
    reviewed.
  - Function predicates are tagged, never excluded.
  - Rule zero is stated precisely.
  - The exposure register; clean validation/test sets as primary.
- **Phase B (B1–B9):** `docs/S56_R2.md`; implementation choices **D-060 (accepted 2026-11-21)**.
  - Code: `hebloc.loc.{units,extract,resolve,classify,report,score,exposure}`.
  - Tests: `tests/test_loc_r2.py`.
  - Config: `config/function_predicates.yaml` and `config/locative_resolver.yaml` (both APPROVED at STOP-B);
    `config/verb_units.yaml` (generated; links reviewed and AI audit passed at O3); `config/noun_types.yaml` v1 (O3).
  - **Phase C rules** (I-0 … I-5, supplements): pre-registered, in `docs/decisions.md` D-059 (addendum, verbatim).
- **G1 done (2026-11-21):** tag `s56-r1.1` → 5341964 pushed; Efrat was sent the pull instruction. Later docs-only
  commits on main keep `s56-r1.1` as an ancestor (checked with `git merge-base --is-ancestor s56-r1.1 HEAD`).
- **Do NOT, without Ori's next approval:**
  - begin Phase C;
  - modify the frozen samples;
  - read validation or test labels (gold or silver);
  - annotate sentences on Ori's computer;
  - draw a supplement;
  - commit, tag, push or release.
- **R1** (`docs/S56_R1.md`, tag `s56-r1`) is unchanged: the lexicon, the guideline, the **frozen** samples
  (`mikra-r1b-1cd4ee9802`, `modern-r1b-5fbb5e22e7`), the noun lists.
  - Recovered instances enter the gold only by the supplemental sampling procedure (§3).
  - **Efrat is authorized to do her R1 tasks** (`docs/EFRAT_SECTION_6.md` §9.2), independently of Phase B.
- **Earlier: CHECKPOINT 1 reached (2026-11-19).**
- **What was approved.** The shared §5–§6 methodology **`S56-v1`** (D-053–D-056).
  - It is written in full in **`docs/EFRAT_SECTION_6.md`** §5, which is normative for Ori and Efrat (Adi has no §5 role, D-079).
  - That document is also Efrat's self-contained §6 handoff.
- **Next stage (Ori's computer).** Stage 3 = **plan, then implement, §5 on Mikra**: release R1, then the shared code
  and validation, then CHECKPOINT 2 (tag `s56-v1`).
  - Plan it in a **fresh session in Plan Mode**.
  - **Nothing is implemented without Ori's explicit approval of that plan.**
- **Never use a paid external API** (no LLM API), D-054. External API use would need Ori's separate approval.
  **Since D-061** Claude Code makes all data labels as SILVER, under the protocol, in isolated workspaces, with the
  user's own Claude Code login. It never makes human gold, never labels at run time, and never changes a frozen
  silver job.
- **Still roadmap-only** (`docs/roadmap.md`) until Ori explicitly opens them: §10 and §4
  R7/Part B.

- **New session? Type `start`** → `docs/STAGES.md` §1 (then `docs/HANDOFF.md` "Current position" for detail).
  Work strictly per `S56-v1` (`docs/EFRAT_SECTION_6.md` §5), `project.pdf` and the paper. `project.pdf` is the
  source of truth. **End every session with `end-of-session`** (STAGES.md §2).
- **Agreed §5–§6 workflow (Ori, 2026-11-19; details in HANDOFF and EFRAT_SECTION_6.md §3):**
  - **Ori is solely responsible for all of §5 (D-079, 2026-11-25).**
    - **Stage 1:** Ori implements and validates Mikra first.
    - **Stage 2:** Ori runs all the remaining corpora **centrally** on his computer (Modern at C2 / G6; Hazal,
      Medieval and Haskala in H1). D-079 supersedes the D-056 Ori/Adi split: Adi has no §5 role, and there is no
      `ADI_SECTION_5.md` or Adi workflow.
    - Central statistics are computed once, on Ori's computer.
  - **Efrat is responsible for §6 on Modern**, on her computer, following `docs/EFRAT_SECTION_6.md`. She reuses the
    shared code and definitions: no frame definitions or extractor of her own.
  - §7 is out of scope of this workflow (its planning: D-085).
  - **One shared methodology `S56-v1`** for §5 and §6, written in `docs/EFRAT_SECTION_6.md`, which is
    self-contained. It contains:
    - the exact §5/§6 requirements;
    - the division of work and dependencies;
    - the methodology;
    - AI-tool policy;
    - interfaces and output formats;
    - data;
    - what Efrat may do now and what must wait;
    - answers to her Claude Code's six points;
    - STOP rules.
  - **CHECKPOINT 1: DONE 2026-11-19.** The methodology was approved, and the document is committed and pushed.
  - **Releases.**
    - **R1** (early stage 3): lexicon, annotation guideline, gold sampler, noun lists.
    - **R2 = tag `s56-v1`** = CHECKPOINT 2: frozen, Mikra-validated code plus noun types.
    - Efrat runs only R2.
  - **Compatibility:** Ori and Efrat use the same methodology, the same pinned code version and the same
    output schemas and manifests. Cross-checks: repo input = package input, and partners' rows are byte-identical
    to Ori's.
  - **Session management:** separate sessions, one stage at a time, each ending at an explicit approval
    checkpoint. At the end of each stage, update the docs (CLAUDE.md, HANDOFF, roadmap, decisions) and memory:
    what is complete, what was decided, what comes next.
- **On Efrat's computer, for §6: follow `docs/EFRAT_SECTION_6.md`** (see "Team" below).
- **On Adi's computer, or on any fresh setup: execute `PARTNER_START.md`** (tested, step-by-step: identify the
  partner, set up, verify, parse only their slices, package results).
- Spec (authoritative, Hebrew): `project.pdf`. Paper: `DoronDubnov_revised.pdf`. Both are local copies in the
  repo root, NOT in git (copyright, D-034); partners use their own course copies. Partner guide: `docs/PARTNERS.md`.
- Decisions log: `docs/decisions.md`. Roadmap: `docs/roadmap.md`. Corpus facts: `docs/corpus_report.md`.
- Table schemas: `docs/data_dictionary.md`. Data layer usage + M5 contract: `docs/data_layer.md`.
  Data API: `hebloc.data` (`units`, `iter_units`, `trace`, `tokens`, `iter_tokens`, `pieces`, `raw`, `sentence`,
  `trace_token`, `coverage`, `conllu`, `runs`, `connect`); storage: `hebloc.store` (io, schemas, runs, catalog,
  integrity, conllu, bundle); catalog: `hebloc.catalog.documents()`. M2 methodology: `docs/m2_preprocessing.md`.

## Non-negotiable rules
- `corpora/` is IMMUTABLE: never edit, rename, move, delete, or write into it. Guarded by
  `tests/test_corpora_immutable.py` against `data/catalog/corpora_baseline.parquet`, which is itself
  pinned by the git-tracked `config/corpora_anchor.json` (404,294 files, 1,126,869,300 bytes,
  manifest sha256). Never edit the anchor by hand; never re-anchor without a documented decision (D-011).
- `data/` is not in git; expensive outputs are backed up/shared as verified bundles — see
  `docs/data_management.md` (D-012, implemented as `hebloc bundle` in M4, D-033). Bundle every M5 run.
- Never silently drop data. Everything is cataloged; filtering = tags (`config/curation.yaml`),
  never deletion. **Full view** (`in_full_view`, every supplied text file) is the PRIMARY reference
  for statistics; the **curated view** (`in_curated_view`: in-period, non-blank, deduplicated within
  stratum|source) is an additional, clearly labelled view (D-015). Curation tags are operational
  research metadata, not historical truth. Duplicates are never removed across corpora/sources.
- Every derived row is traceable: `sent_id` → `doc_id` → `rel_path` + `line_no` + char offsets (+ sha256).
- Keep raw Dicta responses (`dicta_raw`); recomputing statistics must never require re-running Dicta.
  Keep ALL parse data (`dicta_raw`, `inputs`, `pieces`, manifests, `checks.json`, `tokens`) and every bundle,
  also after M6: §5–§8 use the same data. No cleanup/deletion without Ori's explicit approval (D-045).
- No large run without an approved pilot (M3 gate). Runs are sharded, resumable, manifest-logged.
- Modern corpus coverage: decided by the user — **Option A, all of Modern** (D-041).
- Dicta output on historical Hebrew is NOT ground truth: measure and report its accuracy.
- Language (Ori, 2026-12-03): conversation with Ori in Hebrew; code, commits and technical docs in English; report
  chapters in Hebrew.

## Working with Ori (principles, 2026-12-03, D-086)
- Follow the assignment and the lecturer's clarifications exactly. No research beyond them without a significant reason
  and Ori's approval.
- Plan clear stages in advance, each with a goal and a completion condition.
- Prefer simple, efficient, reliable solutions. Avoid excess documentation, approval rounds and checks.
- Make sure Ori understands the important research decisions before moving on.
- Keep it possible for a team member to join later.
- Replies are short, to the point and in Hebrew; technical detail only when a decision needs it or Ori asks.
- End every stage with a short summary: what we did; why; whether it succeeded; how it advances the assignment; what
  comes next.

## Writing the report (Ori, 2026-12-03, D-087; applies to every chapter of the final report)
- Natural, human academic Hebrew, at the level of computer science students submitting a research paper to a lecturer.
- Clear, precise, concise sentences, with natural connectives, syntax and punctuation. No inflated or showy wording.
- No template sentences, repetitions, artificial expressions or mechanical structures.
- Bold, dashes, colons and lists only where they are needed. Sentences and paragraphs follow from one another; they are
  not a series of disconnected statements.
- Technical terms only when required.
- No internal file names, extensions, paths, development stages or project-management details. Refer to appendices and
  tables as in any academic paper; reproduction commands go in the README.
- Never at the cost of accuracy: keep every number, conclusion, reservation and the AI disclosure. No deliberate errors.

## Team (Ori, Efrat, Adi) — read if you are helping a partner
- **Workflow (plan approved, coverage A, D-041):** each person clones the PUBLIC repo (no invitation),
  opens it in VS Code + Claude Code and says "Read PARTNER_START.md and follow it". Claude Code sets up
  and verifies the computer, then runs that person's share automatically (`hebloc work --detach`,
  resumable). Each person keeps the complete results locally; at completion they get simple
  instructions to send `data/outbox/<name>` to Ori by Google Drive, OneDrive or USB. No shared folder
  is set up in advance. Ori merges; M6 statistics are computed centrally (D-040, D-045).
  **A partner's part ends when they send `data/outbox/<name>`: partners never compute statistics.**
- **On ORI's computer (`data/team/identity.json` = ori):** M5 is COMPLETE (all 31 slices merged and registered,
  D-049) and the final M6 statistics exist (2026-11-16). **`start` there = `docs/STAGES.md` §1** (sync, checks,
  pending deliveries in `data/incoming/`, the next eligible §5 stage); **`end-of-session` = STAGES.md §2**. The two
  rules below apply on Efrat's and Adi's computers.
- **On EFRAT's computer (`data/team/identity.json` = efrat): §6 is AUTHORIZED, staged as in
  `docs/EFRAT_SECTION_6.md` §9** (D-055, D-056).
  - Her M5 share is complete; never re-run it.
  - **If her whole message is "start"** (or "go", "continue", "status"), or she asks about §6: follow
    `docs/STAGES.md` §1 and `docs/EFRAT_SECTION_6.md` §9 "Start here".
    - First `git status`: if tracked files are modified, STOP and report; never discard them.
    - Then **the pull rule** (STAGES.md §1 step 2): `git pull` only if the incoming change is documentation only;
      a release (`s56-r1.2` = the D-062 fix, `s56-r1.2.1` = D-063 + D-064, `s56-r1.3` = a supplement, `s56-v1`) only
      when STAGES.md §6 announces it, by `git merge --ff-only <tag>`. Ori's record
      `annotation/silver/FROZEN_SILVER.json` is not a pinned file (D-064).
    - Then `uv sync`, tests, `whoami`; read her `data/outbox/efrat-s6/STATE.md`.
    - Then report the next eligible stage (E1 … E12 in STAGES.md §4) and do only that stage.
  - **If her whole message is "end-of-session":** STAGES.md §2 (update `STATE.md`; print CONTINUE / SEND TO PARTNER /
    WAIT with the exact instructions; never commit).
  - Plan Mode for non-trivial steps.
  - Obey the STOP rules in §12 (S1–S10, T1–T7):
    - no own extractor or frame rules;
    - no BHSA;
    - no paid API;
    - no `config/` edits;
    - **no AI label presented as human gold, and no change to a frozen silver job (D-061)**;
    - no git commits.
  - **Her silver steps (D-061)** are EFRAT_SECTION_6 §9.2 steps 4–9, after `s56-r1.1`.
  - Results go in `data/outbox/efrat-s6/`.
- **If the person's whole message is "start"** (or "go", "continue", "status") **on ADI's computer** (or on a fresh
  partner setup): it means *run or check this computer's share of M5* (permanently: D-079, Adi has no §5 role).
  - Read `PARTNER_START.md` and follow it from §2: identity from `data/team/identity.json`; skip every section whose
    "Skip if" holds.
  - Then §10b (`git pull`, `uv sync`, `work --status`, and `work --detach` if not started/stopped), or §11 if
    complete. Adi's share is complete, so it is a status check.
  - Never run it in the foreground; never run anyone else's slices.
  - Never start §5 work on Adi's computer (D-079).
- Execution guide for Claude Code: **`PARTNER_START.md`** (single source of the tested commands);
  overview: `docs/PARTNERS.md`; who parses what: `docs/WORK_PLAN.md` (generated).
  Slash commands: `/partner-setup`, `/partner-parse`, `/merge-results` (Ori).
- Identity: PARTNER_START §2 asks "Who are you — Ori, Efrat, or Adi?"; `hebloc whoami --set <name>` stores it
  (`data/team/identity.json`) and every team command then refuses to act for anyone else.
- Never parse a slice that is not assigned to that person; never bypass a `hebloc parse` REFUSED.
  Only Ori edits `config/parse_plan.yaml` (status/coverage/settings), `config/annotations.yaml`,
  `config/reference/*` and the anchor, each with a decision entry.
- Results travel as the folder `data/outbox/<name>` (bundles + `DELIVERY.json`, made by `hebloc work`)
  by Google Drive, OneDrive or USB, NEVER git. Ori runs `hebloc merge <folder>`. Only Ori pushes to git.
- A failed check (corpora, fingerprint, models, agreement, integrity) is never worked around:
  stop and report to Ori with `data/team/doctor.json`.
- Windows: use python.org Python 3.12 (Smart App Control blocks uv's Python, D-035). PYTHONUTF8 is not
  required (all I/O names its encoding; the suite passes without it, D-039).
  In a NEW environment SAC may also block the generated `hebloc.exe`/`pytest.exe` launchers: use
  `uv run python -m hebloc …` and `uv run python -m pytest` (D-038).

## M6 statistics workflow (Ori's computer only; D-040, D-045)
- **Final statistics are computed ONCE, centrally**, after `hebloc merge` reports 31/31 COMPLETE and
  `plan register --write`, over the registered runs of all five corpora. Never per person, never by
  combining partial results (most §4 statistics are not additive; Modern is split across shares).
- **Develop now:** design → Ori's approval → code (takes an explicit run list now, the registered runs
  later; one code path) → validation. Mikra and Hazal are complete locally: real but PROVISIONAL numbers.
  Ori's Modern slices are a scale test only, never reported. Parser accuracy (Mikra vs BHSA) can be final now.
  Do not register runs early; do not tune on partial Modern.
- **Design approved 2026-11-12 (D-046, `docs/m6_design.md`):** Part A = exactly the §4 items (R1–R6), per
  corpus, full view; R5 covers EVERY Dicta inflection feature; Part B (R7 extras) deferred — do not build
  it unless Ori opens it. Built, tested and committed; parser accuracy FINAL; Mikra + Hazal + Medieval PROVISIONAL.
- **`finish statistics`** (Ori's message, in a fresh session, in Plan Mode) means: do `docs/HANDOFF.md` §7 —
  review the state read-only (docs, env, tests, `hebloc check`, `hebloc merge` report = 21/31, where Adi's
  folder is; Efrat's is already merged), then present the plan for: merge Adi (check for a split upload) +
  validate all 31 slices → `plan register --write` (+ decision)
  → `hebloc stats run --registered` (final, all five corpora, §4) → verify → report → STOP at M7.
  **Execute nothing before Ori approves that plan.** If Adi's folder has not arrived, report and stop.
- HANDOFF §7A (merge Efrat + provisional Medieval) was done 2026-11-15; `finish statistics` was done 2026-11-16
  (Adi merged → 31/31, registered D-049, final statistics `data/stats/final-20261116-565826e3c1`).

## Data flow
```
corpora/ (read-only)
 → data/catalog/documents.parquet        [M1 inventory]
 → data/units/<corpus>/*.parquet          [M2 prepare: complete sentences/verses, provenance + text_raw + text_norm]
 → data/annotations/<collection>/runs/<run_id>/{inputs,pieces,dicta_raw,tokens,_shards}/ + run.json, checks.json
                                          [M3: collection=pilot; M5: collection=<corpus>]
 → config/annotations.yaml: canonical run(s) per corpus (empty until M5; never guessed, D-032)
 → data/stats/*.parquet → results/stats/ (CSV + PNG)    [M6 stats]
DuckDB views over all Parquet: data/hebloc.duckdb (hebloc catalog) · Python API: hebloc.data
Readers use COMMITTED shards only (_shards/*.json exists); tokens are derived per shard from dicta_raw.
```
Key IDs: `doc_id` = stable hash of rel_path; `sent_id` = `<corpus>:<doc_id>:<line>:<k>`.
Parse-time pieces (only for over-budget units): (`sent_id`, `piece_idx`) + span in `text_norm` (`hebloc.pieces`).

## Corpus pitfalls (measured 2026-11-06)
- **Mikra** (39 books, 23,206 verses): 1 verse/line, NO chapter:verse labels (refs from an external
  versification table, count-checked per book); niqqud + te'amim; Ketiv `(…)` / Qere `[…]` — default
  Qere in `text_norm` is SUPPORTED by the M3 pilot vs BHSA (D-026, accepted D-041);
  BHSA (data/external/bhsa, CC BY-NC) uses Latin book names (`hebloc.pilot.bhsa.BHSA_BOOKS`);
  always preserve Ketiv so either can be re-derived; maqaf written as `-`; stray ASCII `'` `"` inside words are accent artifacts; `{פ}` `{ס}` markers.
- **Hazal** (204 files): ~38% of words are 16th–19th c. commentaries; Yalkut Shimoni is a 13th c.
  anthology → stratum tags. Mixed vocalization, abbreviations (אומ'), some Aramaic.
- **Medieval** (1,128 files): Rambam has 91 empty files (all hilchot intros) and is pre-tokenized; some Musar
  works are post-medieval; several Thought works are translations from Arabic; "Letter from Ramban to his Son"
  content does NOT match its title.
- **Haskala** (320 files): metadata in filename `author--title--year--genre--YtextID`; `<…>` `{…}` markup;
  years 1755–1934 — 37% of tokens are post-1881 (`subperiod` tag); 3 one-byte placeholder files.
- **Modern** (402,603 files, 134.1M Hebrew tokens): **Windows-1255, not UTF-8** (incl. folder `text_utf`);
  pre-tokenized, ~1 sentence/line; haaretz ≈ 74% of tokens; 100 auxiliary 7-Zip logs (one named `.txt`);
  6,265 exact-duplicate copies; old-tokenizer artifacts `prefix=X token=Y` (1.16M, also in Rambam) must be
  investigated in M2 (e.g. `prefix=ב token=רח'` ≈ `ברח'`) — no unvalidated reconstruction rules;
  keep the original text; test on difficult cases first (D-016).

## Stack & commands
- Python 3.12 via `uv` (system default 3.14 is NOT used). Package: `src/hebloc/`.
- Parser: `dicta-il/dictabert-joint` @ `7b1256fc0846` (and `dictabert-tiny-joint` @ `708026b7297f`), pinned
  with sha256 in `config/models.yaml`; reviewed model code VENDORED byte-identically in
  `src/hebloc/parse/dicta_code/` (never edit; never `trust_remote_code`); runtime fixes in
  `parse/dicta_fixes.py` (D-024 MST fix on; D-029 `topk` on, approved D-041). torch CPU + transformers 5.
- Storage: Parquet (zstd) + DuckDB. Tests: pytest.
```
uv sync                                  # create/refresh env from uv.lock
uv run pytest                            # fast tests (immutability: file list + sizes)
uv run pytest -m slow                    # full sha256 re-verification of corpora/
uv run hebloc baseline                   # record baseline if missing / report anchor check;
                                         #   --force recomputes but refuses if it disagrees with the anchor
uv run hebloc anchor                     # pin baseline in config/corpora_anchor.json (first time only)
uv run hebloc inventory                  # M1: rebuild catalog (~75 s; refuses to write if not anchor-consistent)
uv run hebloc versification             # (one-off, network) refresh config/reference/tanakh_versification.json
uv run hebloc prepare [--corpus X] [--sample N]   # M2: units (~5 min all; --sample → data/units_sample + review)
uv run hebloc pilot <step>               # M3: fetch-models, fetch-bhsa, sample, smoke, parse, variants,
                                         #   diacritics, census, analyze, audit, audit-score, bench
uv run hebloc runs                       # M4: parse runs, completeness, canonical role
uv run hebloc tokens <run>|all           # M4: derive tokens per shard (incremental)
uv run hebloc check [--deep]             # M4: read-only integrity of the whole data layer (~5 s; deep ~25 s)
uv run hebloc catalog                    # M4: write data/hebloc.duckdb (views)
uv run hebloc export-conllu <run> [--corpus C] [--style ud|iahlt_ud]
uv run hebloc bundle create|verify|restore ...   # M4: D-012 backups
uv run hebloc corpora install --from P | verify   # team: install the course archive (zip/multi-part/7z/rar/tar/folder;
                                         #   Hebrew names repaired) into corpora/ only if identical to the anchor
uv run hebloc whoami [--set NAME]        # team: who this computer belongs to
uv run hebloc models fetch|verify        # team: pinned Dicta models (sha256)
uv run hebloc fingerprint                # team: rebuilt data == reference content
uv run hebloc doctor                     # team: end-to-end machine check -> data/team/doctor.json
uv run hebloc agreement                  # team: pilot-sample parse == reference output (1,161 pieces)
uv run hebloc plan show|check|measure|assign|status|register   # team: work plan (gated)
uv run hebloc work --detach | --status   # M5: ALL of this person's slices in its own window -> data/outbox/<name>
                                         #   (refused in draft; one per computer; resumable; keeps it awake)
                                         #   --rehearsal N: diagnostic on N units/slice, allowed in draft
uv run hebloc parse --slice S [--limit N]   # one assigned slice (refused in draft) / smoke test
uv run hebloc merge [<folder|zip>...]    # Ori: verify + restore + exact-units check + completeness report
uv run hebloc stats run --runs <run,…>   # M6 (D-046): §4 statistics; refuses partial corpora; provisional → data/stats/<id>/
uv run hebloc stats run --registered     # M6 FINAL (after merge 31/31 + plan register) → results/stats + docs/stats_report.md
uv run hebloc stats accuracy             # M6: Mikra vs BHSA on all of Mikra → results/stats/accuracy/ (final)
uv run hebloc stats report|verify <dir>  # M6: re-render / re-hash a data/stats/<id> folder
uv run hebloc pack analysis|verify       # D-051: standalone analysis package (data/share/, private, never git)
uv run python -m hebloc loc lexicon check|forms|inventory|bhsa-eval   # §5 R1: lexicon (forms/bhsa-eval: Ori only)
uv run python -m hebloc loc gold sample|check · loc nouns list|merge · loc verify   # §5 R1 (docs/S56_R1.md §7)
uv run python -m hebloc loc units inventory|build|review|merge|audit · loc extract · loc resolve · loc classify ·
    loc swap · loc stats · loc score · loc gold exposure|paper|supplement   # R2 code, Phase B (docs/S56_R2.md §1)
uv run python -m hebloc loc silver isolation-test|create|import-pass|step|status|finalize|deliver|receive|anchor-ids|anchor-agreement
                                         # D-061 SILVER workflow (annotation/S56_SILVER_PROTOCOL.md §9)
                                         #   + D-065: create --task instances --purpose screen|review|audit --ids <draw>
                                         #            create --task template --ids <draw>   (annotation/silver/r2/)
uv run python -m hebloc loc ident build --candidate I-2|I-3|I-4[,..]   # Phase C candidates (data/loc/ident; never config)
uv run python -m hebloc loc draw screen|review|template|audit           # Phase C id lists (screen: G3, --approval)
#   --ident <candidate folder> on extract/resolve/classify/stats/gold supplement; gold supplement --ordinal n (G3)
```

## Repo map
```
config/        YAML: corpora registry, curation/strata, sample plans
docs/          roadmap, decisions, data_dictionary, corpus/pilot/stats reports
src/hebloc/    cli, inventory, readers/, normalize, segment, parse/, store/, stats/, data (API)
tests/         pytest (+ fixtures/)
annotation/    audit guide + pilot sample ids (versioned); audit sheets quote corpus text: local only (D-042)
data/          derived, reproducible, gitignored
results/       small tables/figures for the report (versioned)
notebooks/     exploration only — never pipeline logic
```

## Conventions
- Pipeline logic lives in `src/hebloc`, configuration in `config/*.yaml`, never in notebooks.
- Normalization is versioned (`norm_version`); every preprocessing choice is logged in `docs/decisions.md`.
- Shard writes are atomic (write temp → rename); a shard is skipped only if its manifest matches inputs.
- Read corpus files in binary and decode explicitly (UTF-8 strict, else cp1255) — never rely on defaults.

## Status
- [x] M0 foundation (CLAUDE.md, roadmap, decisions, git, uv env, skeleton, immutability guard)
      Baseline: 404,294 files / 1,074.7 MiB, pinned by git-tracked anchor. Fast suite ~75s; deep (`-m slow`) ~11 min.
- [x] M1 inventory & catalog — `data/catalog/documents.parquet` (404,294 rows, verified vs anchor);
      report `docs/corpus_report.md`; tags approved as operational metadata (D-015). Aggadic midrash is
      in period but heterogeneous; Haskala 1881 = analytical cutoff; 7 Musar files `needs_review`.
- [x] M2 unit extraction — `data/units/<corpus>/` (9,714,378 units; verified, deterministic); methodology
      `docs/m2_preprocessing.md`; open: R5 reorder rule, bidi flag (D-019); M3 must test D-018 hypotheses.
      (Segment v1 chunks superseded by M2.1.)
- [x] M2.1 complete-sentence units — segment v2 (D-020): units are never cut; model splitting is a
      parse-time step (`hebloc.pieces`, pieces keep parent `sent_id`); 9,709,662 units, exhaustively
      verified vs v1 (`hebloc verify-units-v2`). Multi-piece tree statistics are PROVISIONAL (D-021):
      report them explicitly; exclusion may bias substantially. Awaiting user approval.
- [x] M2.1 approved. M3 Dicta pilot & benchmark DONE (2026-11-07) — report `docs/pilot_report.md`;
      **at the M3 GATE: 10 user decisions pending (report §15 / HANDOFF §6)**. Key facts: Dicta truncates
      >510 sub-words SILENTLY (pieces + coverage check); Dicta has NO binyan feature; original MST code gives
      11.9% invalid trees (fixed → 2.1%; rest flagged `piece_tree_valid`, never repaired); diacritics do not
      change model input; base > tiny on BHSA; full Modern ≈ 306 h base (92 h with `topk`).
- [x] M4 data layer & access API — DONE 2026-11-07, **awaiting user review** (D-030–D-033 proposed).
      `hebloc.store` + extended `hebloc.data`; tokens per shard (11 pilot runs migrated, identical);
      DuckDB catalog; canonical registry; integrity checker; CoNLL-U export (= Dicta's UD, 50/50);
      bundles. Built independent of the M3 gate decisions, which are STILL PENDING (HANDOFF §6).
- [x] Collaboration setup (D-034, 2026-11-08): private GitHub repo, `docs/PARTNERS.md`, repo-hygiene test;
      course docs + `m2_sample_review.md` removed from ALL history (hashes changed: HANDOFF §8).
      Smart App Control blocker FIXED by a signed python.org 3.12 venv (D-035).
- [x] Team readiness (D-036, D-037, 2026-11-08): `hebloc.team` (work plan, doctor, corpora install,
      fingerprints, agreement, gated `parse --slice`, `merge`), `PARTNER_START.md`; verified from a clean
      clone. Plan is DRAFT until the M3 gate decisions; partners not invited yet.
- [x] Automatic partner workflow (D-038, 2026-11-09): PARTNER_START.md is the single entry point (identity
      question, course-archive install with name repair, `hebloc work` + outbox, exact `merge`); tested at full
      size and with a three-person rehearsal merge. Full runs still gated on Ori's approval.
- [x] Final M5 workflow (D-039, D-040, 2026-11-09): detached run + lock + `work --status`, pinned threads,
      agreement mismatch packaging + `agreement --compare`, partner flow without rehearsal; M6 statistics
      will be computed centrally after the merge. Private GitHub repo prepared.
- [x] M3 gate + M4 approved; plan approved with coverage A (D-041, 2026-11-09): settings base-topk-v1
      (base, MST fix, `topk`, D-025 flags, D-026 normalization; R5 not applied; D-021 + audit deferred to M6).
      GitHub repo is PUBLIC (no invitations; partners cannot push). Corpus-text audit sheets removed
      from git and from all history (D-042; local copies + pre-clean history bundle in data/backups/).
- [x] M5 full parsing run — **COMPLETE 2026-11-16**: Adi's 10 slices merged (MERGE OK, 31/31 slices,
      9,709,662/9,709,662 units, 0 overlap, COMPLETE); `hebloc check --deep` OK; 31 canonical runs registered
      (`config/annotations.yaml`, D-049). Earlier history:
      Ori's share COMPLETE 2026-11-12 (12/12 slices, 3,504,707 units, `data/outbox/ori`); D-043 (excused
      "¨¨" tokenizer artifact in the coverage check) and D-044 (pandas ≤3.0.2, pyarrow <26: Smart App
      Control blocks newer DLLs). **Efrat's 9 slices MERGED 2026-11-15** (MERGE OK, combined copy in
      `C:\hebloc-incoming\efrat`, deleted 2026-11-17 per D-052; originals kept in `data/efrat-data1` + `data/efrat-data2`): **21/31 slices,
      6,512,144/9,709,662 units, 0 overlap**; `hebloc check` OK=True. **Waiting for Adi's 10 slices** → merge
      31/31 → register (done inside `finish statistics`, HANDOFF §7).
- [x] M6 descriptive statistics + parser-accuracy report — **DONE 2026-11-16** (only the analysis wording awaits Ori) — design approved (D-046, `docs/m6_design.md`: Part A =
      exactly §4; Part B deferred), `hebloc.stats` built + tested (D-047 matplotlib). DONE 2026-11-12: parser accuracy
      (final, `results/stats/accuracy/`), PROVISIONAL Mikra + Hazal (`data/stats/provisional-20261112-27bb4080cf`).
      2026-11-15: PROVISIONAL Mikra + Hazal + Medieval (`data/stats/provisional-20261115-49160596a7`; Mikra/Hazal
      tables identical to 2026-11-12; reconciliation 0 problems; verify OK).
      **2026-11-16: FINAL statistics, all five corpora** (`hebloc stats run --registered` →
      `data/stats/final-20261116-565826e3c1`, `results/stats/`, `docs/stats_report.md`; reconciliation 0 problems;
      `stats verify` OK; Mikra/Hazal/Medieval identical to provisional; backup `data/backups/stats/`).
      Hand-written analysis: `docs/stats_analysis.md` (separate file: re-rendering overwrites stats_report.md).
      **Closeout of assignment §2–§4 (2026-11-16, D-050):** verified and committed; CSVs UTF-8 with BOM; summary for
      the professor `docs/SECTIONS_2-4.md`. Ori's instruction: do not go beyond M6.
      **Analysis package for Efrat (D-051):** `uv run python -m hebloc pack analysis` → `data/share/hebloc-analysis-pack/`
      + zip (5.15 GiB; all tokens/sentences/catalog/pieces + official stats + `hebpack` tools + its own CLAUDE.md;
      lossless-verified; self-test reproduces the official tables). Private Drive transfer only, NEVER git. Her
      additional statistics (§4 R7) come back as `analyses/` + REPORT.md for Ori's review.
- [ ] M7 review checkpoint (STOP): Ori + partners review the §4 results and `docs/stats_analysis.md` (wording
      not yet approved). D-052 (2026-11-17): disk cleanup of duplicates only. 2026-11-19: §5–§6 workflow agreed (Ori leads §5,
      Adi runs part of stage 2 via `docs/ADI_SECTION_5.md` (superseded by D-079: Ori owns all of §5); Efrat: §6 via
      `docs/EFRAT_SECTION_6.md`; §7 out of scope).
      Assignment status per project.pdf section: `docs/roadmap.md` (table at the top).
- [x] **§5–§6 CHECKPOINT 1 (2026-11-19).**
  - Shared methodology `S56-v1` approved (D-053 local-first methodology; D-054 local role resolver, no paid API;
    D-055 §6 = Modern, all verbs, D-051 package, no BHSA in §6; D-056 interfaces, releases, transfers, balanced
    stage-2 split decided at CHECKPOINT 2).
  - `docs/EFRAT_SECTION_6.md` (the self-contained handoff, answering Efrat's Claude Code's six points) committed
    and pushed.
- [x] **Stage 3, Phase A = release R1 (`s56-r1`, 2026-11-20, D-057; provisional).** It contains:
  - the lexicon (210 entries; forms-v2 with the pre-registered fallback);
  - `annotation/S56_GUIDELINE.md`;
  - the sampler `gold-r1b`, with the frozen samples `mikra-r1b-1cd4ee9802` and `modern-r1b-5fbb5e22e7`;
  - the noun lists (option A);
  - the BHSA identification baseline (Mikra), with its limits in `docs/S56_R1.md` §0.1.

  Efrat's R1 steps: `docs/EFRAT_SECTION_6.md` §9.2.
- [x] **Stage 3, Phase B = the R2 code BUILT (2026-11-20, D-059 accepted; D-060 accepted 2026-11-21; committed in `s56-r1.1`).**
  See `docs/S56_R2.md`. Mikra runs end to end; repo = package.
- [x] **STOP-B decided + the AI-only SILVER workflow (D-061) BUILT and RELEASED (2026-11-21; tag `s56-r1.1`, G1 done).**
  See `annotation/S56_SILVER_PROTOCOL.md`, `docs/S56_R2.md` §6 and HANDOFF.
- [ ] **Stage 3, rest (Phase C needs Ori's approval):**
  - the ordered stages are in `docs/STAGES.md` §3 (O1 … O5, G2 … G7);
  - §5 on Mikra: R1 (lexicon, guideline, gold sampler, noun lists), then the shared extractor, local resolver,
    classes, identity and statistics, then validation (BHSA identification + agreement with the frozen SILVER
    labels, D-061; never "accuracy");
  - then H1 (the historical corpora, centrally) → O4 (coverage) → ★ O5;
  - **CHECKPOINT 2** (G7, paused) = tag `s56-v1` for Efrat + the historical test-silver question only (D-079: no
    Ori/Adi split, no Adi workflow).
  - §1–§9 are complete, §10 (the submission) is next (D-097). Still closed until Ori opens them: §4 R7 extras (Part B),
    §10 submission (planning is next).
