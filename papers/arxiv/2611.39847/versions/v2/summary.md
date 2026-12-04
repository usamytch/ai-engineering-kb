# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop

## Executive summary

This paper argues that self-evolving memory loops lose gains through three interacting failures: evaluation noise, regressions from edits to shared components, and non-persistent repairs. Re-evaluating unchanged systems changes failure sets; at least half of accepted single-step gains fall within this noise. Bottleneck-aligned edits repair more failures but do not reduce regressions. Across rounds, repair volume declines while regressions persist. In MemPro, verified feedback, repair rounds, and paired acceptance reduce targeted losses and improve development accuracy; E1 + repair reaches 92.31 versus 86.69 for E0, while held-out improvements are less decisive. The strongest contribution is the question-level decomposition of repairs, regressions, and no-edit flips. The principal validity threat is that development gains transfer only partially to held-out questions, and several intervention arms have limited run counts.

## Problem

**Statement.** The paper studies why self-evolving memory systems improve early and then plateau, focusing on whether evaluation identifies failures, edits repair them, and accepted repairs persist.

**Why it matters.** Aggregate score changes can conceal evaluation flips, regressions, and repairs that would occur without an edit. The paper therefore argues that loop decisions need repeated evaluation and question-level accounting.

**Scope.** The study examines EvolveMem, ARC, MemPro, and GEPA on LoCoMo, Mem-Gallery, and LongMemEval, with interventions and repeated evaluations at the question level.

## Method

The authors record per-question outcomes for every evaluated version, re-evaluate unchanged versions, replay failures, inject annotated evidence, attribute failures to memory extraction, retrieval, or answer generation, and pair each edit with its actual parent. They then compare repairs and regressions with no-edit flips and add three MemPro mechanisms.

### Key components

- Independent failure-stage probes based on replay and gold evidence.
- Repair and regression sets defined as wrong-to-right and right-to-wrong transitions against the actual parent.
- Repeated evaluation of unchanged versions as the noise reference.
- Verified feedback, repair rounds, and paired acceptance in MemPro.

### Assumptions

- The loop uses evaluation to identify repairable failures.
- A revision aimed at a diagnosed bottleneck should improve the relevant questions.
- Accepted repairs should persist along the accepted lineage.
- No-edit re-evaluation provides a useful reference for evaluation noise.

## Main claims

- **Evaluation is unstable: re-evaluation changes failed-question sets, and accepted gains frequently fall within evaluation variation.**
  - Evidence: [b00039-f2c1fde039] “re-evaluation alone alters the set of failed questions”; [b00039-f2c1fde039] “50–96% of the accepted steps change the score by less than 2​σ of this variation”
- **Answer generation is the main source of observed evaluation variation in the MemPro root analysis, rather than fixed-answer judging.**
  - Evidence: [b00039-f2c1fde039] “rejudging fixed answers flips 0.4% of outcomes, whereas regenerating from fixed memory flips 7.5% and rebuilding memory first flips 7.8%”
- **Only a minority of reported MemPro root failures are attributable to memory stages.**
  - Evidence: [b00042-4fe5239f6e] “these attributable root failures are a minority, accounting for 34% (40/117) on LoCoMo, 26% (35/136) on Mem-Gallery, and 40% (10/25) on LongMemEval”
- **Stage-aligned edits repair more failures, but shared components leave regressions largely unchanged.**
  - Evidence: [b00052-2057ecacfe] “aligned edits repair 34–41% of their parents’ failures, compared with 8–20% for misaligned ones”; [b00052-2057ecacfe] “Aligned and misaligned edits break 4–6% of previously correct questions”
- **Repairs do not reliably accumulate across rounds: repair volume declines while regressions persist.**
  - Evidence: [b00065-3e378b05ee] “repair volume falls from early to late revisions in all eighteen settings”; [b00065-3e378b05ee] “late revisions break at least as many questions as they repair in sixteen of the eighteen settings”
- **The intervention design targets distinct failure modes, but its paired acceptance threshold is a design choice rather than a significance test.**
  - Evidence: [b00070-388071e32a] “We add one mechanism per failure mode to MemPro”; [b00224-2df17dca6e] “The threshold z≥1 of the gate is a design choice rather than a significance test.”

## Results

- **On repeated evaluation, fixed versions changed outcomes at approximately 3% in F1-selected loops and about a tenth in judge-selected loops; MemPro’s root re-evaluation changed 39 of 117 failures to correct and 22 of 345 correct answers to wrong.**
  - Context: Evaluation instability and no-edit noise.
  - Evidence: [b00039-f2c1fde039] “about 3% of outcomes flip in the F1-selected loops, and about a tenth in the judge-selected ones”; [b00186-df1c8c237b] “It turns 39 of their 117 failures correct and 22 of their 345 correct answers wrong”
- **Among EvolveMem and ARC closed/r0 revisions, 17 of 28 aligned edits raised the score beyond the stated noise criterion, compared with 1 of 42 misaligned edits; across all three loops the comparison was 24 of 38 versus 1 of 46.**
  - Context: Revision targeting and regressions.
  - Evidence: [b00052-2057ecacfe] “17 of the 28 aligned edits in EvolveMem and ARC closed/r0 (24 of 38 across all three loops) raise the score, compared with 1 of the 42 misaligned ones (1 of 46 overall)”
- **In EvolveMem on LoCoMo, noise accounted for a third of late flips; repairs above noise fell from 4.0 to 1.9 percentage points, while regressions above noise rose from 1.3 to 2.3 percentage points.**
  - Context: Retention failure after subtracting no-edit flips.
  - Evidence: [b00065-3e378b05ee] “noise accounts for a third of late flips, repairs above noise fall from 4.0 to 1.9 pp, and regressions above noise rise from 1.3 to 2.3 pp”
- **For the five MemPro intervention arms after ten rounds, E1 + repair reached 92.31 development accuracy versus 86.69 for E0, with a held-out gain of +3.50 versus +3.79 for E0; the paper reports that every arm gained about 3–4 percentage points held out.**
  - Context: End-to-end intervention comparison.
  - Evidence: [b00073-e5699204d6] “E0 (MemPro) 69 52 — — 86.69 +3.79”; [b00073-e5699204d6] “E1 + repair — — 2.5 1.4 92.31 +3.50”; [b00075-cdaf729184] “every arm gains about 3–4 pp on held-out questions”
- **In matched controls, evaluating unmodified MemPro twice produced a held-out gain of +2.59±2.12 percentage points, compared with +3.24±1.40 for single-evaluation E0 and +4.76±0.84 for E1 + repair; the paper states that two-sided 95% intervals still included zero.**
  - Context: Control for the possibility that intervention gains come only from evaluating twice.
  - Evidence: [b00075-cdaf729184] “Evaluating unmodified MemPro twice and selecting by the mean (+2.59±2.12 pp) improves neither held-out gain nor variance over single-evaluation E0 (+3.24±1.40 pp), whereas E1 + repair gains +4.76±0.84 pp”; [b00075-cdaf729184] “two-sided 95% intervals still include zero”

## Experimental evaluation

### Datasets

- LoCoMo: 1,540 category 1–4 questions, with a 154-question development split; the larger split has 308 development questions.
  - Evidence: [b00169-60c4cc6af8] “LoCoMo 10 conversations 1,540 (categories 1–4) 154 (seeds 2026–2029)”; [b00169-60c4cc6af8] “LoCoMo, larger split 10 conversations 1,540 308 (stratified)”
- Mem-Gallery caption-only: 1,711 questions over 20 scenarios, with 171 development questions.
  - Evidence: [b00169-60c4cc6af8] “Mem-Gallery, caption-only 20 scenarios 1,711 171 (seeds 2026–2029)”
- LongMemEval_S: 500 histories/questions, with 100 development and 400 held-out questions.
  - Evidence: [b00169-60c4cc6af8] “LongMemEval_S 500 histories of about 48 sessions 500 100 (seed 2028)”; [b00178-b3275f93f2] “hold out the other 400”

### Baselines

- Unmodified MemPro (E0) is the principal intervention baseline.
  - Evidence: [b00071-2393fcaed5] “we compare unmodified MemPro (E0, four runs) with four intervention arms”
- No-edit flips from unchanged-system re-evaluation are the baseline for repair and regression volumes.
  - Evidence: [b00061-571f121991] “As a baseline, we compare both volumes with the flips of an unchanged system between two evaluations”
- A matched control evaluates unmodified MemPro twice and selects by the mean.
  - Evidence: [b00075-cdaf729184] “Evaluating unmodified MemPro twice and selecting by the mean”

### Metrics

- EvolveMem and ARC use mixed F1; MemPro and GEPA use judge accuracy for selection.
  - Evidence: [b00020-e394b723b2] “select by their native F1-based score, whereas MemPro and GEPA evolve on a random 10% of the questions, select by judge accuracy”
- Question-level repair and regression volumes are wrong-to-right and right-to-wrong transitions against the actual parent.
  - Evidence: [b00032-b6c18952b8] “ℱ={q:yq(R)=0,yq(R′)=1},ℬ={q:yq(R)=1,yq(R′)=0}.”
- Run-to-run variation is reported with standard deviation, and held-out gains are paired changes over the root.
  - Evidence: [b00071-2393fcaed5] “the mean of its two evaluations, and its held-out gain, the paired change over the root”

### Ablations

- The paper ablates verified feedback, failure-stage labels, repair rounds, and paired acceptance through E0, E1, E2, E1 + repair, and E2 + repair.
  - Evidence: [b00071-2393fcaed5] “E1 provides the ledger (three runs), while E2 adds the failure stages”; [b00071-2393fcaed5] “Adding repair rounds and paired acceptance yields E1 + repair (three runs) and E2 + repair (one run)”
- A matched control tests whether evaluating twice alone explains E1 + repair.
  - Evidence: [b00075-cdaf729184] “To check whether E1 + repair’s stability comes simply from evaluating twice, we run five matched controls per arm”
- Mem-Gallery compares query-image and caption inputs while holding the protocol fixed.
  - Evidence: [b00180-0dc3fb505a] “The two arms differ in this one choice”

### Negative results

- Feedback verification alone leaves acceptance exposed to evaluation flips.
  - Evidence: [b00074-31961841e0] “Feedback verification alone, however, leaves acceptance exposed to evaluation flips.”
- Aligned edits do not reliably lower regression rates.
  - Evidence: [b00052-2057ecacfe] “Alignment does not reliably lower the regression rate”
- Held-out differences between E1 and E1 + repair and E0 were not significant under the reported intervals.
  - Evidence: [b00075-cdaf729184] “the differences of E1 and E1 + repair from E0 are not significant, with 95% intervals below +3 pp”
- The larger development gains transfer to held-out questions only in part.
  - Evidence: [b00076-c4b1f41a7e] “It remains open why the larger development gains carry over to held-out questions only in part”


## Limitations

- Held-out transfer is incomplete and the paper explicitly leaves the relationship between development and held-out failure types unresolved.
  - Evidence: [b00076-c4b1f41a7e] “We leave it to future work to combine our mechanisms with larger or withheld selection sets and to check whether held-out gains come from the same kinds of failures as development gains.”
- Several intervention arms have small run counts, including exploratory configurations.
  - Evidence: [b00071-2393fcaed5] “E2 adds the failure stages of Section 2 in an exploratory run”; [b00071-2393fcaed5] “E2 + repair (one run)”
- The binary correctness criterion for EvolveMem and ARC is lenient because it treats nonzero category 1–4 F1 as correct rather than checking semantic correctness.
  - Evidence: [b00165-7b4dbb7adc] “we count an answer as correct when its category 1–4 F1 is nonzero, which is a lenient criterion rather than a check of semantic correctness”
- Probe labels are stable but not necessarily identical to a human reader’s stage attribution; manual agreement was 86% on failures assigned a stage by both.
  - Evidence: [b00212-bff600b09e] “Repeated probes show that the labels are stable, not that they name the stage a reader would name.”; [b00212-bff600b09e] “The probe stage matches the manual stage on 86% of the failures”
- The main MemPro setup differs from the original paper in models, temperature, and split construction, and the released root already contains evolved components.
  - Evidence: [b00159-8187d4cc91] “MemPro departs from the paper in three settings.”; [b00159-8187d4cc91] “The released root already contains evolved components”

## Reproducibility

**Status:** partial

The protocol, model roles, datasets, splits, measurement conventions, prompts, and intervention rules are described in the supplied blocks, but artifact availability is prospective and the evaluation depends partly on service behavior that the authors report as variable.

**Available artifacts**

- The authors state that they will release the harness code.
- The authors state that they will release analysis scripts.
- The authors state that they will release question-level records of every evaluated version.

**Missing pieces**

- The supplied blocks do not provide the release URLs or confirm that the artifacts are already available.
- Some appendix references are incomplete in the supplied extraction, so not every pooled number can be independently reconstructed from the blocks alone.
- The paper uses external model services whose temperature-zero outputs are non-deterministic in the reported setup.

## AIDB assessment

- Novelty: High methodological novelty within the supplied evidence: the paper combines independent intervention-based attribution with per-question repair, regression, and no-edit-flip accounting across an evolving lineage.
- Usefulness: High for evaluating self-improving agents and memory systems. The decomposition directly exposes whether an aggregate gain is stable, attributable, and non-regressive.
- Confidence: medium
- Recommended action: adopt
- Rationale: The central diagnosis is supported by repeated evaluations, multiple methods, three benchmarks, controlled intervention arms, and explicit negative results. Confidence is medium because held-out effects are partly inconclusive, some arms have limited repetitions, stage attribution depends on probes, and the supplied material does not verify released artifacts.

## Uncertainties

- **How much of the held-out gain comes from the same failure types as the development gain remains unresolved.** — If development and held-out failures differ, mechanisms optimized for development repair may not generalize.
  - Evidence: [b00076-c4b1f41a7e] “to check whether held-out gains come from the same kinds of failures as development gains.”
- **The relative contribution of each MemPro mechanism is not fully isolated across equally replicated arms.** — Attributing the end-to-end improvement to verified feedback, repair rounds, or paired acceptance individually is limited by the reported run allocation.
  - Evidence: [b00071-2393fcaed5] “E2 adds the failure stages of Section 2 in an exploratory run”; [b00071-2393fcaed5] “E2 + repair (one run)”
- **Probe-stage agreement may overstate record-level reliability because agreement is stronger at the bottleneck-round level than at the individual-record level.** — The revision-alignment conclusions depend on stage labels used as the independent reference.
  - Evidence: [b00210-c1aa6cb113] “Record-level agreement is therefore lower than round-level agreement”

## Open questions

- Do the three mechanisms retain their held-out benefit when selection uses larger or withheld development sets?
- Do stable development repairs and regressions predict held-out question-level transitions?
- How do the intervention results change when the answer model, judge, or memory pipeline is replaced?
- Can shared-component edits be constrained to reduce regressions without reducing aligned repairs?

## Proposed AIDB experiments

- **Hypothesis:** A larger, repeatedly evaluated selection set improves held-out transfer by filtering late changes that fall within development noise.
  - Baseline: Unmodified MemPro and E1 + repair on the 154-question development split.
  - Primary metric: Held-out judge-accuracy gain over the root, with run-to-run standard deviation.
  - Stop condition: Stop if the larger-set arm does not exceed the baseline held-out gain or does not reduce variation across preregistered repeated runs.
- **Hypothesis:** Question-level stable-repair and stable-regression labels predict held-out transitions better than single-evaluation score changes.
  - Baseline: Single-evaluation acceptance using aggregate development accuracy.
  - Primary metric: Calibration or rank correlation between development stable net repair and held-out net repair per accepted revision.
  - Stop condition: Stop if stable labels do not improve prediction over aggregate score change in repeated runs.
- **Hypothesis:** Restricting edits to non-shared or query-local components reduces regressions while preserving the repair advantage of bottleneck alignment.
  - Baseline: Current shared-component edits with bottleneck alignment.
  - Primary metric: Held-out regression rate among parent-correct questions at matched repair rate.
  - Stop condition: Stop if regression rate is not lower at a statistically comparable repair rate, or if repair rate falls below the baseline without a held-out gain.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:33.254184+00:00`
- Document SHA-256: `45ba7aa86b291b7e372e1199a0d14f33f06d10fd2bdfd6cb97a7dac978d86698`
- Metadata SHA-256: `541d7ed32a02ec31513b968bf1d63965149ff084e76670c5f60254807516761b`
- Blocks: 231
- Deterministic repair attempts: 0
