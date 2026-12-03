# Project Roadmap — Hebrew Locative Verbs Across Periods

Status: **living document.** Part 1 (M0–M6) is done; M7 review is pending.

**§5–§6 CHECKPOINT 1 reached (2026-11-19).**
- **Approved:** the shared methodology **`S56-v1`** (D-053–D-056).
- **Where it is written:** in full in [EFRAT_SECTION_6.md](EFRAT_SECTION_6.md) §5, which is normative and is also
  Efrat's §6 handoff.
- **Stage 3 = §5 on Mikra.** Its plan is approved.
  - **Release R1 = tag `s56-r1`** (2026-11-20, D-057) is a provisional infrastructure milestone.
  - **OI-1/OI-2** were investigated, and the shared policy `vunit-v1` was approved (D-059).
  - **Phase B (the R2 code) is BUILT** (`docs/S56_R2.md`); STOP-B was decided on 2026-11-21 (D-060 accepted).
  - **AI-only SILVER annotation (D-061, 2026-11-21) is BUILT and RELEASED** as R1.1 = tag `s56-r1.1` (G1 done,
    pushed; zero manual data work; `annotation/S56_SILVER_PROTOCOL.md`).
  - **The ordered remaining stages, through §5 and §6 completion, are in [STAGES.md](STAGES.md)** (prerequisites,
    completion checks, handoffs, gates; `start` / `end-of-session`). In short:
    - Efrat's Claude Code makes the sentence silver and the Modern noun types (E1–E6);
    - Ori's Claude Code makes the Mikra and historical noun types, the unit links and the AI audit (O1–O3);
    - **Phase C** (identification and the resolver on dev silver; validation once; test once) needs Ori's approval
      (G2), and follows the pre-registered rules of D-059 (addendum).
- Efrat does no manual data work (D-061); her steps are EFRAT_SECTION_6 §9.2 as amended.
- **No paid external API** (D-054).
- **2026-12-03: §1–§7 are complete; §8 is next (D-091).** Still closed until Ori opens them: §9, §10 and §4 R7.

Authoritative spec: `project.pdf` (Hebrew; local copy, not in git). Paper: Doron & Dubnov (2017), *The locative alternation
in Biblical (and Modern) Hebrew*, `DoronDubnov_revised.pdf`.

---

## 0. Research objective (summary)

Doron & Dubnov describe two alignment frames for ditransitive locative verbs:

- **Frame A:** Agent V **Locatum**(direct object) P+Location. Example: מילא מים **ב**מיכל.
- **Frame B:** Agent V **Location**(direct object) P+Locatum. Example: מילא את המיכל **ב**מים.

They sort the verbs into three classes:

| Class | Count in BH | Frames | Semantics | Template tendency |
|---|---|---|---|---|
| **A/B** (alternating) | 45 | Both | Agent brings about a symmetric result state | Mostly Simple (paʕal) |
| **A** | 95 | Frame A only | Motion of the Locatum (directed motion) | 40% Causative (hifʕil) |
| **B** | 37 | Frame B only | Onset or loss of a mereological (part–whole) relation | 40% Intensive (piʕel) |

**Central claim (Locative Alternation Preposition Identity):** an A/B verb takes the *same*
preposition in both frames, ב- for verbs of putting and מן/מ- for verbs of removal. The paper
explains this by Biblical Hebrew being verb-framed (Talmy), which makes the result preposition
stative and symmetric. MH inherits the property. When MH loses an alternation, Frame A is what survives.

Assignment stages (`project.pdf`):

§2–§4 are closed (2026-11-16, D-050). Summary for the professor: [SECTIONS_2-4.md](SECTIONS_2-4.md).

| § | Stage | Status (reviewed 2026-11-16) |
|---|---|---|
| §1 | Background reading and summaries (paper ch. 1–3; morphology/syntax of each period, with sources; classifiers; Acc/P/R/F) | **★ COMPLETE (2026-12-03):** [report/chapter_1.pdf](report/chapter_1.pdf) (D-089) |
| §2 | Corpora | **Done** (M1: 404,294 files cataloged; M2: 9,709,662 units) |
| §3 | Dicta parsing of every verse/sentence | **Done** (M5: all units of all five corpora, all of Modern, 31/31, D-049). Dicta has no construct state or binyan (§3.2 lists construct) |
| §4 | Statistics R1–R6 | **Done, final** (2026-11-16); analysis draft awaits Ori's approval |
| §4 | "Any additional statistic" (R7) | **In progress, exploratory (Efrat):** analysis package D-051; findings reviewed by Ori before the report. Part B of the main design stays deferred (D-046). Parser accuracy vs BHSA was done as an extra |
| §5 | Test the claim (Mikra first, then the other corpora) | **Methodology approved** (`S56-v1`, CHECKPOINT 1, 2026-11-19). Ori leads; stage 3 = Mikra (R1 → code → validation → CHECKPOINT 2 = tag `s56-v1`); stage 2 = Ori ∥ Adi, split by corpus with a balanced workload, decided at CHECKPOINT 2, M5-style workflow. **R1 released 2026-11-20 (`s56-r1`, provisional, D-057).** **Phase B built 2026-11-20 (D-059, D-060 accepted).** **SILVER workflow released 2026-11-21 (D-061, tag `s56-r1.1`).** **D-062 fix released 2026-11-21 (`s56-r1.2`); O1 done (Mikra noun silver frozen).** **O2 done 2026-11-22 (unit links, AI audit 95/100, P5 evidence frozen; D-063).** **P2 (D-064): D-063 to Efrat as `s56-r1.2.1`; `FROZEN_SILVER.json` excluded from the pinned-file checks.** **O3 done 2026-11-22 (unit map + `noun_types.yaml` v1, 2,777 lemmas, frozen).** **C0 done 2026-11-22 (Phase C build, D-065; local commit, not pushed).** **G2 done 2026-11-22.** **C1 done on dev 2026-11-23 (D-067): I-2 not adopted; I-1/I-4 → supplement, I-3 → sense screen.** **G3 done 2026-11-23 (D-068 … D-070): supplements mikra-s1 / modern-s1 registered, I-3 screens drawn; tag `s56-r1.3` → Efrat's ES.** **R done 2026-11-23: ES part 1 received (delivery 3).** **C1 part 2 done 2026-11-23 (D-071): I-1, I-4 not adopted; I-3 on 6 keys (`I-3p-ee9b370a92`).** **G4 done 2026-11-23 (D-072): identification frozen next to R1 (`config/ident/I-3p-ee9b370a92`, `--ident frozen`).** **C2 done 2026-11-23 (D-073): resolver-r2.0 kept unchanged for G5.** **R done 2026-11-24: E5 validation silver received (delivery 4; D-066 check passed; no label read); then deliveries 5 (E6 test silver) and 6 (ES part 2: supplement validation + test).** **G5 done 2026-11-24 (D-074): R0 chosen on the clean validation silver (pooled macro-F1 R0 0.307 / R1 0.333 / R2 0.325; McNemar p = 1.0).** **G6 done 2026-11-24 (D-075): test read once (clean R0 macro-F1 Mikra 0.156, Modern 0.230); paper replication (Mikra 0.202; identity 39 attested / 22 counterexample); BHSA sensitivity (per-verb changes, aggregate holds); determinism + repo = package OK; Mikra audit draw → Efrat (EA); results approved by Ori.** **D1 + D2 done 2026-11-24 (D-076): diagnosis of the low agreement + robustness views (counterexamples mostly single-instance); recommendation: improve first (D3).** **D3 approved 2026-11-24 (D-077): a versioned candidate r2.1 (Mikra suffixes / voice checked against BHSA, noun types v2, evidence tiers), sub-stages D3a … D3e; D3a (pre-registration) done.** **D3b done 2026-11-24: extract-r2.1 S1 / S2 (Mikra only) failed AC2 against BHSA (S1 0.805 < 0.95; S2 0.731, fallback 0.200 < 0.90) → both off, not tuned (accepted by Ori).** **D3c done 2026-11-24: noun types v2 (`config/noun_types_v2.yaml`, 3,296 lemmas: v1 + conflict rule v2 + `noun-mikra-r3`), approved by Ori; the Modern list → Efrat (M11).** **D3d done 2026-11-24: resolver-r2.1 (evidence tiers; outcomes = r2.0) + classify-r2.1 (strong-first classes, m = 2 identity), code approved by Ori; r2.0 reproduced byte for byte.** **D3e done 2026-11-25: ablation ladder L0–L3; AC1, AC4, AC5, AC6 met, AC2 and AC3 NOT met → r2.1 NOT accepted as the D4 candidate; r2.0 stays the primary §5 result (S56_R2 §13.4).** **Methodology review done 2026-11-25 ([S5_METHODOLOGY_REVIEW.md](S5_METHODOLOGY_REVIEW.md)); D-078: Option A + the reporting-only items of B. r2.0 is primary for all five corpora; the F1 track is closed (no D4); G5 / G6 unchanged; the strong-evidence / m = 2 views are exploratory. D4 and the old EA are paused; G7 is not decided.** **P4 done 2026-11-25 (D-079): Ori is solely responsible for all of §5; Adi is removed from §5; O4 = a coverage check after H1 and O5 no longer waits for G7. Next: H1 = the frozen r2.0 pipeline on Hazal, Medieval and Haskala, all centrally, then O4 and the cross-period comparison (O5).** **H1 done 2026-11-25: the frozen r2.0 pipeline ran on Hazal, Medieval and Haskala, centrally (S56_R2 §15; descriptive, no historical SILVER; verify, determinism, repo = package OK).** **O4 done 2026-11-25: coverage check (S56_R2 §16): all five corpora complete and verified (`loc verify` 20 / 20, reconciliation 0 problems); the `unit_link_*` = 0 rows and the PROVISIONAL report header do not affect §5 completeness. Next: ★ O5 (central §5 statistics + the cross-period comparison; needs Ori's approval).** **O5a done 2026-11-25 (D-080; S56_R2 §17): the central §5 statistics, the D-078 reporting-only views and the cross-period table over all five corpora, 14 tables in `results/loc/section5/` (code `4f977fd`; reconciliation OK, determinism, nothing frozen changed); approved as reproducible pipeline outputs, not validated linguistic conclusions. No audit at O5 (D-080).** **O5b done 2026-11-28 (D-081; S56_R2 §18): `docs/SECTION_5.md` (the Hebrew §5 chapter) + `docs/SECTION_5_SUPPLEMENT.md`; ★ §5 COMPLETE (Ori approved CP3). Next: Ori's ★ decision on G7 (`s56-v1` for Efrat's §6) and on the report sections.** **G7 done 2026-11-28 (D-082): R2 released as tag `s56-v1` for Efrat's §6.** **Review PDFs 2026-11-29: [pdf/SECTION_5.pdf](pdf/SECTION_5.pdf) + [pdf/SECTION_5_SUPPLEMENT.pdf](pdf/SECTION_5_SUPPLEMENT.pdf) (review copies; the Markdown stays authoritative; final formatting in §9).** Stages: [STAGES.md](STAGES.md) §3 |
| §6 | Extend to all verbs in one corpus | **★ COMPLETE (2026-12-01, E-done; PR #1 squash-merged as `0c44175`):** [SECTION_6.md](SECTION_6.md) + [SECTION_6_SUPPLEMENT.md](SECTION_6_SUPPLEMENT.md), review PDFs in [pdf/](pdf/), results in `results/s6/` (Efrat; D-083 addendum E-done). History: **Handoff ready:** [EFRAT_SECTION_6.md](EFRAT_SECTION_6.md). Owner: Efrat; corpus = **Modern** (D-055). Her silver deliveries (E1–E6 + ES: Modern noun types, the sentence silver of both samples and the supplements, D-061) are **all received (deliveries 1–6, 2026-11-24)**; her §6 runs after R2 (`s56-v1`). **R2 released 2026-11-28 (G7, D-082):
tag `s56-v1`; her next stage is E7.** Optional D3 task (2026-11-24): the Modern nouns-r3 list → `noun-modern-r3` (stage EN, M11) → noun types v2.1. **D-083 (2026-12-01): Efrat owns all of §6 (computations, analysis, the Hebrew chapter `docs/SECTION_6.md` + review PDFs); no intermediate deliveries; she stays at `s56-v1` until E11; E12 = one pull request from her fork after a private backup of the restricted data and a publication-hygiene PASS; E-done = Ori's light merge check, then the squash merge and the sync of both computers.** Stages: [STAGES.md](STAGES.md) §4 |
| §7 | Classifiers (lexical, morphological, syntactic and word2vec features; 10-fold CV; Acc/P/R/F1) | **★ COMPLETE (2026-12-03, D-091):** [SECTION_7.md](SECTION_7.md) and its appendix. Features chosen inside every fold, everything rerun (D-090); approved; the push waits for Ori |
| §8 | LLM integration | **NEXT (D-091)**; not started (R7). It begins with the assignment's instructions and the lecturer's suggestion, which Ori brings. Policy (D-054): no paid external API without Ori's separate approval. Claude Code assists only human-reviewed steps of §5–§6, disclosed in the report |
| §9 | Report | Partial: the §4 part (`stats_report.md` + draft `stats_analysis.md`), the §5 chapter ([SECTION_5.md](SECTION_5.md), COMPLETE) and the §6 chapter ([SECTION_6.md](SECTION_6.md), COMPLETE); integration and final formatting wait for Ori's opening (D-081, D-084). **The §1–§7 chapters are edited: [report/](report/) (D-089)** |
| §10 | Submission (report, data, code) | Not started. Code is in the public repo. **D-084 (2026-12-01):** the submission is a separate, clean, compact package built from the repo (report, research code, dependencies, cited results, reproduction instructions, AI disclosure; no internal workflow docs, abandoned experiments, temporary/duplicate files, prompts or agent logs). The editorial decisions for integrating §5 and §6 (main report / shared appendix / package / omitted) are in the D-084 addendum. Planned and built only when Ori opens §9–§10 |
| §11 | Personal initiative | Ongoing. Examples: parser accuracy on all of Mikra vs BHSA; full provenance; exact-units merge |

---

## Part 1 — Active scope: data foundation (M0–M7)

Detailed milestone definitions are kept in the approved plan and summarized here.

| Milestone | Goal | Key output |
|---|---|---|
| M0 Foundation | Reproducible environment, persistent context, immutability guard | CLAUDE.md, this file, `decisions.md`, uv env, git, guard test |
| M1 Inventory | Every file cataloged: encoding, counts, metadata, strata (nothing dropped) | `data/catalog/documents.parquet`, `docs/corpus_report.md`, `config/curation.yaml` |
| M2 Units | Verses and sentences with provenance (raw and normalized text, char offsets, refs) | `data/units/<corpus>/*.parquet` |
| M3 Pilot (gate) | ~1,000 units end to end; schema; storage and throughput benchmark; quality audit; BHSA check; **Modern coverage options for a user decision** | `docs/pilot_report.md` |
| M4 Data layer | Parquet schemas, atomic shard writer, DuckDB catalog, Python API, CoNLL-U export, integrity tests | `src/hebloc/store`, `hebloc.data`, `docs/data_dictionary.md` |
| M5 Full parse | All units in scope, resumable and sharded | `data/annotations/...` |
| M6 Statistics | Exactly the §4 statistics (R1–R6) per corpus, full view (D-046; R7 extras deferred); parser accuracy on Mikra vs BHSA. Built 2026-11-12; accuracy final; **FINAL statistics for all five corpora 2026-11-16** (31/31 merged and registered, D-049; `final-20261116-565826e3c1`); analysis draft [stats_analysis.md](stats_analysis.md) | `data/stats`, `results/stats`, `docs/stats_report.md`, [stats_analysis.md](stats_analysis.md), [m6_design.md](m6_design.md) |
| M7 Review | Stop and review with the partners | — |

---

## Part 2 — Long-term roadmap

> **R1–R4 are SUPERSEDED by the approved methodology `S56-v1`** ([EFRAT_SECTION_6.md](EFRAT_SECTION_6.md) §5;
> D-053–D-056, 2026-11-19). The main differences from the draft below:
> - **Roles.** Locatum/Location roles come from a local resolver (R0, R1, R2) chosen on validation gold, with no
>   verb-class priors.
> - **Outcomes and classes.** Instance outcomes and verb classes include NON_LOCATIVE, AMBIGUOUS and
>   UNDETERMINED/INSUFFICIENT_EVIDENCE.
> - **Identity.** The test is the paper's existence claim.
> - **§6.** Modern, every verb lemma.
> - **Validation.** Gold sizes are 400 (Mikra) + 400 (Modern), with a dev / validation / test split.
>
> R1–R4 are kept below for history only. R5–R8 remain unapproved drafts.
>
> **Agreed workflow for §5–§6 (Ori, 2026-11-19).** `project.pdf` and the paper win over R1–R4 below. Details:
> `docs/HANDOFF.md` and EFRAT_SECTION_6.md §3.
> - **§5 (R1–R3): Ori leads.** Ori implements and validates Mikra first.
>   - Then Ori and **Adi** divide the remaining corpora **by corpus**, with a balanced workload, and work in
>     parallel. **The split is decided at CHECKPOINT 2.**
>   - Adi's workflow mirrors M5 (assignments, data, automated execution, validation, packaging, verified merge) in
>     her existing repo clone.
>   - Her handoff is `docs/ADI_SECTION_5.md`, started with `start`.
> - **Compatibility:** the same methodology, pinned code version and output formats for Ori, Adi and Efrat.
> - **§6 (R4): Efrat**, on her computer, on **Modern** (D-055), following
>   [EFRAT_SECTION_6.md](EFRAT_SECTION_6.md). She reuses the shared methodology and code.
> - **One shared methodology** for both sections, written in `docs/EFRAT_SECTION_6.md` (self-contained, for
>   Efrat's Claude Code).
> - **Mandatory checkpoint 1:** once Ori approves the methodology, STOP, complete `docs/EFRAT_SECTION_6.md` and
>   tell Ori it is ready to transfer. No implementation until Ori approves the next stage. **DONE 2026-11-19.**
> - **Mandatory checkpoint 2:** once §5 is validated on Mikra, STOP: split stage 2 between Ori and Adi, build and
>   test Adi's workflow, write `docs/ADI_SECTION_5.md` and her `start` rule, and tell Ori it is ready for Adi.
> - *Superseded in part by D-079 (2026-11-25):* the Adi bullets above no longer apply. Ori runs all of §5 stage 2
>   centrally; there is no split, no Adi workflow and no `ADI_SECTION_5.md`. Checkpoint 2 (G7) keeps only tag
>   `s56-v1` and the historical test-silver question. *(D-082, 2026-11-28: G7 opened; no historical test silver.)*
> - **Sessions:** one stage per session, each ending at an approval checkpoint, with docs and memory updated.
> - **§7 (R5–R6):** out of scope.

### R1 — Locative-verb lexicon (§5 prerequisite)
- Transcribe the paper's verb classes into `config/locative_verbs.yaml`. For each verb: root/lemma, binyan, class (A, A/B, B), putting/removal, paper section and page, and example references with the expected frame.
- Sources in the paper:
  - §4.1 (causative A verbs) and §5 (causative A/B verbs).
  - §6.1 (intensive B verbs, plus the intensive A and A/B lists).
  - Footnote 33 (Simple-template A/B, A and B lists).
  - Tables 1–4.
- Check the totals: **95 A, 45 A/B, 37 B**.
- Map the paper's citation forms (roots, 3ms forms) to Dicta's lemma conventions.
- Build a gold set from the paper's ~100 numbered examples (verse, verb, frame, preposition). Correct versification to Hebrew numbering, because the paper sometimes cites English/KJV numbering (e.g. "Ezra 9:10" = Hebrew 9:11, "Psalms 52:5" = Hebrew 52:7).

### R2 — Frame extraction and the preposition-identity test on Mikra (§5, stage 1)
- For each occurrence of a lexicon verb:
  - Find the direct object: an את-marked or unmarked obj, a clitic (suffix) object, or the passive subject (the paper counts passive and middle forms).
  - Find the PP dependents and their preposition: ב, מ/מן, על, אל, ל, מעל, מתוך…
- Compute a deterministic **syntactic signature**, e.g. `V + obj + PP[ב]`.
- **Assign Locatum vs Location roles.** This is the methodological crux: מילא את המיכל במים and מילא מים במיכל have the *same* syntactic shape, so Frame A vs B is a semantic decision. Use transparent, logged heuristics: verb-class priors, noun semantic lists (place, container, body part vs substance), definiteness, and the paper's elided-preposition rule (footnote 13).
- Known pitfalls from the paper:
  - Elided Locatum ב- with indefinite nouns (fn 13, 21).
  - Partitive מן (fn 24, 27).
  - Instrumental ב- (fn 7).
  - על in place of ב- (fn 22).
- Aggregate per verb: observed class, preposition per frame, and the identity rate for A/B verbs. Compare with the paper using a confusion matrix.
- Validate on the paper's gold examples and a hand-annotated random sample (~150 occurrences). Separate parser errors from rule errors.

### R3 — All corpora (§5, stage 2)
- Run the same pipeline per corpus and stratum.
- Test the paper's §8 predictions:
  - alternations are preserved in MH;
  - when an alternation is lost, Frame A is preserved (שם, הסיר, היזה, ירה, אסף, חסך, גזל, מחה);
  - MH has new alternating manner verbs (שטף, שפשף, ניער, ניגב, קרצף…).
- Run a manual audit per corpus, because parser accuracy differs by period.

### R4 — Extend the scope (§6)
- In one corpus, classify *all* verbs: compute frame-signature distributions for every verb with obj+PP patterns and score its class.
- Find verbs that occur in both frames and characterize them.
- Corpus choice will be made on evidence: Mikra (paper ground truth) or a Modern genre (more data, better parser accuracy).

### R5 — Verb feature vectors (§7)
*Early draft. The lecturer's answers (D-085) take precedence over R5 and R6.*

Labelled verbs come from the R1 lexicon plus validated R4 additions. Vectors are aggregated per verb, and each family is a separate vector set:

| Family | Contents |
|---|---|
| **Lexical** | Neighbouring lemmas in a context window |
| **Morphological** | The verb's own features and its neighbours' features, including binyan |
| **Syntactic** | Dependency paths rooted at the verb; deprel and preposition profiles |
| **word2vec** | Dicta's vectors (link still needed, ask the professor); fallbacks are gensim trained on our lemmatized corpora, or mean DictaBERT embeddings |
| **Combinations** | Concatenations of the above |

Apply a minimum-frequency threshold and report which verbs it excludes.

### R6 — Classifiers (§7)
- Models: scikit-learn LogisticRegression, LinearSVC, RandomForest, NaiveBayes, kNN, each crossed with each feature family.
- Evaluation: stratified, repeated 10-fold CV, split at the verb level (no lemma leakage).
- Metrics: Accuracy, macro and per-class P/R/F1, against a majority baseline.
- Analysis: ablations, and whether the results depend on verb class or corpus. The dataset is small (~180 verbs), so report variance.

### R7 — LLM integration (§8)
- *An early draft, not a plan (D-091): the direction is chosen with Ori at the start of §8.*
- **Policy (D-054):** no paid external API without Ori's separate approval. Locally run models are a possible
  option, to be decided if §8 is opened.
- Use DictaLM (or another LLM) as an *evaluated annotator*: Locatum/Location role labelling, frame judgments, and noun semantic classes.
- Measure agreement with the R2 gold set and compare with the rule-based method. Never use LLM output as ground truth.

### R8 — Report and submission (§9–10)
- Report: research question; literature review (§1 reading, the students' own work); §4 statistics and analysis; results of §5–8; conclusions.
- Submission: report, relevant data, relevant code, with a README and reproduction instructions.

### Personal-initiative opportunities (§11)
- Measure Dicta's accuracy on Biblical Hebrew against ETCBC/BHSA gold.
- Compare binyan profiles per period against the paper's template claims.
- Contrast original vs translated Modern literature (`literary/O` vs `literary/T`).
- Contrast Arabic-translated vs original medieval works.
