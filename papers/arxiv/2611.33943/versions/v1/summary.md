# What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench

## Executive summary

This paper audits SkillsBench source code and reanalyses its public trials, arguing that aggregate skill lift mixes genuine procedural assistance with undeclared grading conventions and harness-dependent controls. Three instruction–evaluation-gap tasks disproportionately contribute to measured lift. Apparent task regressions are unstable under sparse sampling: no negative-lift task survives pooled multiple-testing correction, although held-out apparent-loss cells remain negative on average. Most importantly, baseline-conditioned gates gain in same-log replay even under shuffled labels, while no tested gate significantly improves held-out performance. The audit is methodologically valuable and unusually reproducible, but its frozen, filtered snapshot, limited audit coverage, single-pair holdouts, and retrospective policy design prevent universal conclusions about skill safety or gating.

## Problem

**Statement.** The paper asks what large positive skill lifts actually measure, whether observed task-level drops represent real harm rather than sparse-run noise, and whether selective skill loading can reliably avoid such drops.

**Why it matters.** Observed per-task gains and drops are already used as signals for retiring, compressing, routing, retrieving, and optimizing skills, so benchmark confounding or noisy estimates can induce incorrect design decisions.

**Scope.** The study covers a frozen SkillsBench snapshot, source-level comparison of prompts, reference solutions, graders, and skill packages, plus statistical reanalysis and retrospective gating evaluation. It does not establish universal effects for skills or prospectively test a gate on untouched new data.

## Method

The authors normalize two public run exports into paired configuration–task cells, audit task and harness sources, estimate task lift from within-cell score differences, apply within-cell label-permutation tests with false-discovery control, and evaluate fixed gating rules through ordinary replay, shuffled-label replay, and held-out trial pairs.

### Key components

- Two public per-run exports are filtered to tasks in the audited repository with finite scores and both conditions represented, producing paired cells.
- For each cell, the analysis defines the no-skill and with-skill mean scores and their difference, then averages cell differences to obtain task lift.
- The source audit compares task prompts, oracle solutions, graders, and mounted skill packages, including controlled grader checks for omitted scoring requirements.
- Task-level inference uses within-cell condition-label permutations, Monte Carlo p-values, and false-discovery-rate correction.
- Gating evaluation compares a baseline cutoff, random-forest policies, and an observed-score oracle under same-log replay, shuffled-label replay, and held-out scoring.

### Assumptions

- Within-cell permutation inference assumes trials are exchangeable under the null.
- Cell-equal weighting is used for several descriptive lift summaries; these are not task-equal-weighted causal effects.
- Held-out intervals characterize task-sampling variation for a fixed fitted policy, not independent experimental replications.
- The frozen exports and audited repository commit are treated as the analysis target rather than the benchmark paper’s final subset.

## Main claims

- **Aggregate skill lift in this snapshot is not a pure measure of procedural skill usefulness: it also reflects grading conventions disclosed only through skills and differences in no-skill harness content.**
  - Evidence: [b00099-1f0ed40f8b] “The above three components of aggregate skill lift in this snapshot are: procedural guidance that effectively aids agents in task-solving, undeclared grading conventions communicated to the agent solely via the skill package”; [b00099-1f0ed40f8b] “and variations in the “no-skill” baseline content among harnesses.”
- **Raw negative-cell counts do not establish that skills cause harm, because loss visibility is constrained by the no-skill baseline and the observed count can arise amid heterogeneous effects.**
  - Evidence: [b00057-61f14dd7ba] “In the 823 cells where all no-skill trials fail (r0=0), a loss is arithmetically impossible.”; [b00067-9e44541dfc] “The above inequality does not show that all skills are harmless; in fact, “a combination of many beneficial skills and a few harmful skills” would also result in total losses below 327.7”
- **Same-log evaluation of a gate conditioned on the measured no-skill baseline is biased because the same noisy quantity affects the decision, target, and fallback outcome.**
  - Evidence: [b00092-9a414012b5] “Estimated from at most three trials, r0 serves as a gate input feature, forms the negative half of the training target Δ=r1−r0, and directly provides the fallback score when the gate skips loading.”; [b00092-9a414012b5] “offline replay selects on a noisy baseline measurement and evaluates on the exact same random realization”
- **The study does not show that gating is intrinsically ineffective; it only rejects strong conclusions from the tested fixed policies and evaluation design.**
  - Evidence: [b00107-6349f739b0] “our hold-out protocol is a retrospective robustness test of a pre-defined fixed policy, not a prospective experiment on untouched new data”; [b00107-6349f739b0] “do not rule out the possibility of training an effective gate with an independent probe set.”

## Results

- **The analyzed snapshot contains 7,554 paired runs forming 1,421 cells across 83 observable tasks; average no-skill and with-skill scores are 30.06% and 48.75%, with 547 positive, 705 tied, and 169 negative cells.**
  - Context: This establishes the empirical sample and shows that the reported aggregate difference coexists with relatively sparse negative cells.
  - Evidence: [b00025-d47a04a270] “Paired runs included in the analysis 7,554”; [b00025-d47a04a270] “Tasks with at least one paired cell 83 of 87 Paired cells (first / second batch export) 1,421 (471 / 950)”; [b00025-d47a04a270] “Average score without / with skill 30.06% / 48.75% Cells with Δ>0 / Δ=0 / Δ<0 547 / 705 / 169”
- **The three retained instruction–evaluation-gap tasks cover 63 cells and average 5.0% without skills versus 79.6% with skills, a +74.6 pp lift. Removing them reduces the cell-equal mean lift from 18.7 to 16.1 pp, but the controlled checks do not identify how much lift the omitted requirements caused.**
  - Context: This is the strongest source-audit finding: a small group of tasks contributes disproportionately, while causal attribution remains unresolved because skills also provide broader guidance.
  - Evidence: [b00033-45ef5ceccc] “Total for three tasks 63 5.0 / 79.6 +74.6”; [b00035-9353396957] “removing them would reduce the cell-equal-weighted mean lift from 18.7 to 16.1 pp.”; [b00035-9353396957] “These tests do not quantify how much of the observed skill lift is attributable to that requirement, because the skills also provide broader procedural guidance.”
- **After 100,000 within-cell permutations and false-discovery control over 83 tasks, 26 tasks have significant positive lift and none has significant loss; among 17 negative tasks, the smallest uncorrected two-sided p-value is 0.15.**
  - Context: This undermines claims based on nominal negative task means, but low power means absence of significance is not proof of harmlessness.
  - Evidence: [b00062-ce52666f00] “Using 100,000 permutations with add-one correction, we compute two-sided Monte Carlo p-values for all 83 tasks, and control the false discovery rate (FDR) at 10%”; [b00063-bf5de85938] “A total of 26 tasks reach significance, and without exception all are positive lifts”; [b00063-bf5de85938] “the smallest two-sided p-value among all 17 negative tasks is 0.15 (one-sided 0.075).”
- **Apparent-loss cells selected on decision trials average −56.2 pp there but −9.9 pp on held-out pairs, with a 95% interval of [−16.8,−2.7]; thus selection noise greatly magnifies losses, yet the selected group remains negative on average.**
  - Context: This consequential nuance prevents the stronger interpretation that every observed regression is merely noise.
  - Evidence: [b00071-f9915ddc11] “average −56.2 pp on decision trials, but −9.9 pp on held-out trial pairs (95% interval [−16.8,−2.7])”; [b00071-f9915ddc11] “As the mean of the hold-out set is still negative, apparent-loss cells are not truly random noise on average.”
- **Three main gates gain +2.12 to +2.95 pp in ordinary replay but +4.5 to +6.5 pp after labels are shuffled; their held-out gains range from −0.33 to +0.12 pp and all corresponding intervals cross zero.**
  - Context: The null replay exposes evaluation-induced gains, while independent scoring supplies no statistically significant evidence that these gates beat always loading skills.
  - Evidence: [b00087-b3edfaf5a9] “Baseline cutoff +2.92 (+1.93, +4.02) 43% +4.5 36% +3.7 +0.12 (−0.67, +0.93)”; [b00087-b3edfaf5a9] “RF gate, max gain +2.95 (+1.95, +4.06) 59% +6.5 82% +4.0 −0.01 (−0.85, +0.87)”; [b00087-b3edfaf5a9] “RF gate, risk averse +2.12 (+1.03, +3.27) 85% +5.7 94% +3.7 −0.33 (−1.26, +0.65)”

## Experimental evaluation

### Datasets

- A retrospective early-run archive and a leaderboard summary export are normalized into a frozen paired-cell dataset.
  - Evidence: [b00022-935e971d0d] “Two per-run exported datasets that were publicly available at the time of the frozen snapshot have been used in our analysis.”; [b00022-935e971d0d] “only a “(configuration, task) cell” was saved when records existed in both cases”
- The final analysis sample comprises paired runs from tasks present in the audited repository and having finite scores.
  - Evidence: [b00022-935e971d0d] “Runs whose tasks are in the audited repository commit and have finite scores were kept”

### Baselines

- Always load skills is the reference policy for gating gains.
  - Evidence: [b00086-16032c7428] “Gains (pp) Relative to “Always Load Skills” Under Three Evaluations”
- The experimental conditions are no-skill and with-skill runs within each configuration–task cell.
  - Evidence: [b00020-deabd49d4a] “Each configuration runs each task under both conditions, without and with the skill package.”
- Gating comparators include a no-skill-score cutoff, three random-forest variants, and a best-of-two observed-score selector.
  - Evidence: [b00079-c6c40959c7] “Baseline cutoff: load skills only when r0<0.8.”; [b00080-daab37eef5] “two random forests [12] use 17 features”; [b00081-645c0f2cbf] “Oracle-selector for Best-of-two: directly selects the condition with the highest observed score.”

### Metrics

- Cell lift is the with-skill mean minus the no-skill mean; task lift is the mean cell lift.
  - Evidence: [b00023-59a5a9f70f] “let Δ=r1−r0; the lift of a task is the mean of Δ across its constituent cells.”
- Task significance uses two-sided Monte Carlo permutation p-values with false-discovery-rate control.
  - Evidence: [b00062-ce52666f00] “we compute two-sided Monte Carlo p-values for all 83 tasks, and control the false discovery rate (FDR) at 10%”
- Gate evaluation reports gain relative to always loading, negative-cell removal rate, confidence intervals, and loss-prediction ROC-AUC.
  - Evidence: [b00088-312d94bc86] ““Removal” refers to the proportion of cells with Δ<0 where the strategy does not load skills.”; [b00094-a1b3abd11c] “the risk forest’s ROC-AUC of 0.878 for predicting Δ<0”

### Ablations

- The analysis removes the three grading-gap tasks descriptively to measure their contribution to aggregate lift.
  - Evidence: [b00035-9353396957] “removing them would reduce the cell-equal-weighted mean lift from 18.7 to 16.1 pp.”
- Loss prediction compares all features against baseline-and-harness forests, cell-level folds against task-grouped folds, and all cells against the positive-baseline subset.
  - Evidence: [b00094-a1b3abd11c] “Within the r0>0 subset where losses can actually occur, the 17-feature forest reaches 0.65 under cell-level cross-validation but drops to 0.52 when holding out entire tasks.”
- Condition-label shuffling removes genuine skill effects to measure replay-induced apparent gains.
  - Evidence: [b00084-ae37396197] “Given that shuffling inherently eliminates any skill effect, any positive effect or loss removal rate must be artificially created by the assessment process.”

### Negative results

- No negative-lift task is statistically significant after the pooled permutation analysis and multiple-testing correction.
  - Evidence: [b00063-bf5de85938] “No negative-lift task comes close to significance”
- None of the evaluated gates achieves statistically significant held-out improvement.
  - Evidence: [b00091-b4f74a4fdb] “After scoring in held-out trials, none of the strategies achieved a statistically significant improvement”
- Audited placeholder and license directories show no detected performance harm.
  - Evidence: [b00045-b2ddbd1a6e] “We found no evidence that these residual files harm task performance”
- Two suspected instruction–evaluation-gap candidates were rejected after further investigation.
  - Evidence: [b00036-0d600929b9] “Further investigation eliminated the two previous candidate tasks.”


## Limitations

- The frozen snapshot differs from the final benchmark subset, the exports use different filtering rules, and some raw rows lack finite scores; exact rankings and loss counts may therefore differ.
  - Evidence: [b00103-98a29f8c91] “Frozen snapshot is different from the final subset reported in the benchmark paper”; [b00103-98a29f8c91] “the two exports have different upstream filtering rules”
- At most three trials per condition yield low power and unstable cell differences; non-significance cannot establish absence of harm.
  - Evidence: [b00063-bf5de85938] “with at most three trials per condition, task-level tests have low statistical power”
- Held-out evaluation excludes low-count cells, scores each cell with one held-out pair, reuses trials across repeated splits, and omits refitting variation from its intervals.
  - Evidence: [b00104-02e14e1b1f] “Held-out evaluation scores decisions with only a single-trial pair per cell and excludes 219 low-trial-count cells.”; [b00104-02e14e1b1f] “bootstrap intervals do not account for variation due to refitting forests on new task samples.”
- Permutation validity depends on within-cell exchangeability, which correlated API or container failures could violate.
  - Evidence: [b00105-0641624f40] “Within-cell label permutation assumes trials under a given cell are exchangeable under the null.”; [b00105-0641624f40] “exchangeability is violated, and p-values or intervals may be skewed in either direction.”
- The source audit is incomplete, and no new agent experiments test patched prompts or determine retained procedural lift.
  - Evidence: [b00106-a02d8aed26] “The scope of our source audit is limited”; [b00106-a02d8aed26] “we cannot determine the amount of lift that would be retained when prompts specify grading rules.”
- Gate thresholds and hyperparameters were chosen after broad visibility into the data, so the holdout is retrospective rather than prospective.
  - Evidence: [b00107-6349f739b0] “forest hyperparameters and gate thresholds were selected and fixed.”; [b00107-6349f739b0] “not a prospective experiment on untouched new data”

## Reproducibility

**Status:** strong

The paper reports an unusually complete public package and states that every table and figure is directly reproducible. Reproducibility is strong for the frozen retrospective analysis, but not for unperformed causal controls, prospective gating, or independently replicated holdout estimates.

**Available artifacts**

- Standardized trial and cell tables with per-row exclusion reasons
- Source-audit ledger and proposed prompt patches
- Controlled grader-check scripts
- Static checkers for placeholders and non-skill directories
- Complete reanalysis pipeline
- Random seeds, package versions, input hashes, and held-out trial identifiers

**Missing pieces**

- New agent runs using patched prompts
- Prospective evaluation on untouched trials and tasks
- Independent replications for held-out scoring
- Raw-trajectory re-extraction of OpenHands directory and leak counts

## AIDB assessment

- Novelty: High methodological novelty for agent-skill evaluation: it combines source-level grader auditing with noise-aware task inference, shuffled-label falsification, and independent held-out scoring to expose how baseline coupling can manufacture gating gains.
- Usefulness: Highly useful for benchmark maintainers and researchers who act on task-level skill gains. The work supplies concrete audit artifacts and practical evaluation controls, but its findings should guide methodology rather than be treated as a universal verdict on skill harm or gating.
- Confidence: high
- Recommended action: adopt
- Rationale: Adopt the paper’s evaluation safeguards—explicit grading contracts, task-grouped validation, shuffled-label null checks, and held-out scoring. Do not adopt its point estimates as universal priors because snapshot mismatch, sparse trials, incomplete audit coverage, and retrospective tuning materially constrain external validity.

## Uncertainties

- **How much of the large lift on the three gap tasks comes from disclosed grading rules rather than legitimate procedural guidance?** — Without patched-prompt agent runs, the benchmark cannot isolate the construct it intends to measure.
  - Evidence: [b00035-9353396957] “To separate procedural help from the disclosure of scoring rules, a base prompt that explicitly presents the grading contract would be needed.”; [b00035-9353396957] “we have not conducted new agent experiments with the modified prompts”
- **Do the negative held-out effects arise from skills themselves or correlated interference within experimental conditions?** — The distinction determines whether remediation should change skill content, execution infrastructure, or sampling design.
  - Evidence: [b00071-f9915ddc11] “the observed data cannot tell apart the harm due to the skill itself from the interference between experiments in the same condition.”
- **How much cross-condition contamination is present in the analyzed sample?** — Unverified skill loading in controls would bias the meaning of both baseline scores and lift.
  - Evidence: [b00053-c9a73c9aee] “we have not reported a contamination rate for our sample”; [b00053-c9a73c9aee] “cross-condition isolation requires explicit confirmation.”
- **Would a gate trained with an independent probe set generalize to unseen tasks?** — The negative held-out result concerns fixed retrospectively selected policies, not all possible selective-loading methods.
  - Evidence: [b00107-6349f739b0] “do not rule out the possibility of training an effective gate with an independent probe set.”

## Open questions

- Do patched prompts that fully disclose grader-enforced conventions preserve any lift on the three audited gap tasks?
- Which specific skills or task families exhibit reproducible harm under adequately powered, independently randomized trials?
- Can a gate trained only on an independent probe set outperform always loading on untouched tasks without showing gains under shuffled labels?
- Would re-extraction from raw trajectories confirm harness skill exposure and allow a defensible contamination estimate?
- Do the two unaudited high-impact tasks contain additional instruction–evaluation gaps or other benchmark validity problems?

## Proposed AIDB experiments

- **Hypothesis:** Explicitly adding each omitted grading convention to the base prompt will substantially reduce the measured skill lift on the three gap tasks while preserving any lift attributable to broader procedural guidance.
  - Baseline: Original no-skill prompt, original with-skill condition, and patched-prompt no-skill condition, using the same agents, harness, and randomized run budget.
  - Primary metric: Task-equal and cell-equal pass-rate difference between patched-prompt no-skill and with-skill conditions, with task-level uncertainty intervals.
  - Stop condition: Stop after the preregistered per-condition run count reaches power for the smallest practically important lift, or earlier only for a prespecified safety or infrastructure failure.
- **Hypothesis:** A gate trained on an independent probe set and validated on entirely unseen tasks will not reproduce the artificial gains observed in same-log replay and may provide genuine improvement over always loading.
  - Baseline: Always load skills, never load skills, the paper’s baseline cutoff, and a shuffled-label version of the complete training and evaluation pipeline.
  - Primary metric: Held-out task-level gain over always loading, accompanied by the same metric under shuffled labels.
  - Stop condition: Reject deployment if the confidence interval includes no practically meaningful gain, or if shuffled-label gain exceeds the preregistered null tolerance.
- **Hypothesis:** Increasing independent trials per condition will shrink batch sign flips and distinguish persistent harmful skill effects from sampling noise.
  - Baseline: The existing sparse-run estimates compared with a newly randomized, balanced evaluation using unchanged skill packages and fixed harness contents.
  - Primary metric: Replication rate of task-lift sign and the number of negative tasks passing multiplicity-corrected tests at a preregistered minimum harmful effect.
  - Stop condition: Stop when every targeted task reaches the preregistered power or when sequential monitoring shows that the remaining detectable effect is below the practical-harm threshold.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:34:59.183257+00:00`
- Document SHA-256: `14e48c6386f5f84e0ed0bffabf979c2be9900fc3c30c47f6a9ebd319c5084b5a`
- Metadata SHA-256: `a719641cdaa3a44be6c67e644728907b4d69107be328ca44f5fdf06b53b348f9`
- Blocks: 139
- Deterministic repair attempts: 0
