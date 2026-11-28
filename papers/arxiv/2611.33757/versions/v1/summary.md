# TransHarness: From Benchmark Overfitting to Transferable Harness Evolution

## Executive summary

TransHarness evolves coding-agent interventions from same-task success–failure contrasts, pairing execution-context triggers with evidence-oriented diagnostic guidance. Cross-task replay screens trigger selectivity; independent semantic review screens diagnosis, source independence, and justified correction. Reported base/evolved configurations improve across two target benchmarks, several models, and lightweight or native harnesses. Controlled comparisons and ablations indicate that reduced regression, learned timing, reassessment, and review matter. However, headline paired confidence intervals include no gain, reduced source budgets can hurt performance, and exact reproduction artifacts are not identified. The evidence supports close reading and independent replication rather than immediate broad adoption.

## Problem

**Statement.** Harness evolution can optimize execution systems without changing model weights, but improvements selected on source tasks may encode benchmark-specific regularities and fail on independently distributed targets. The paper asks how to transfer useful corrections while avoiding regressions in already strong coding agents.

**Why it matters.** Strong baselines leave few failures available for recovery, so useful interventions can still lower total success if they disrupt executions that already work. Transfer therefore depends on both recovering failures and preserving successful behavior.

**Scope.** The study covers coding agents, an independent evolution archive derived from SWE-bench Pro, target evaluation on DeepSWE v1.1 and Terminal-Bench 2.1, three evaluated model families, lightweight and native harnesses, comparisons with three harness-evolution methods, and intervention-design ablations.

## Method

For a fixed model and base harness, TransHarness derives candidate policies from successful and failed executions of the same source task. Each policy specifies an intervention location, executable trigger over observable execution context, and diagnostic guidance. Authoring review refines candidates. Replay on other source tasks screens activation selectivity, while an independent selector requires an evidence-supported diagnosis, independence from the source solution, and corrective action grounded in failed checks or explicit requirements. Accepted policies are ordered, composed, frozen, and evaluated on independent targets.

### Key components

- Same-task success–failure contrasts identify divergent decisions and reusable diagnostic principles.
- Policies couple executable context-sensitive triggers with guidance that redirects the agent to current-task requirements and evidence.
- Cross-task replay evaluates activation selectivity outside the motivating task.
- Independent semantic selection checks diagnosis, source-solution independence, and evidential support for corrective action.
- The source archive combines difficult tasks, repository coverage, and repeated trajectories.
- Target assessment pairs base and evolved executions, separating recoveries from regressions.

### Assumptions

- The theoretical exposure decomposition assumes coupled executions share inputs, environment transitions, and resource-limit effects until an intervention first acts.
- Binary verifier outcomes adequately represent task success for the headline metric.
- Task-and-repeat pairing is informative even though empirical API executions are not literally coupled through common randomness.
- Model-assisted annotations sufficiently characterize source–target distribution shift.
- The selected source archive contains enough successful and failed within-task contrasts to construct useful candidates.

## Main claims

- **A transferable intervention should combine selective activation with guidance whose correction is determined from current-task evidence rather than copied from the source solution.**
  - Evidence: [b00038-7fcc8abfb5] “Both scope and guidance must generalize beyond the conditions encountered in the source task.”; [b00050-53bf273669] “Its three verdicts vd,vs,va require a supported diagnosis, independence from the source solution, and corrective actions grounded in failed checks or explicit task requirements.”
- **For a strong base harness, positive net improvement requires recovered failures to outweigh regressions among previously successful executions.**
  - Evidence: [b00040-12254a2c80] “Δ=(1−p0)​r−p0​q.”; [b00043-8f92bf0b0a] “Higher baseline success leaves fewer failures to recover and lowers the allowable regression-to-rescue ratio.”
- **The selected intervention bundle is frozen before target evaluation, and target outcomes are excluded from selection.**
  - Evidence: [b00028-d739b64e3d] “Construction and selection use source evidence alone; we freeze the resulting harness HB before evaluating it on target tasks.”; [b00177-85333f92cb] “Its decision is independent of cross-task activation statistics and target outcomes, and it accepts or rejects each candidate.”
- **The evaluation is designed to test transfer across distinct task distributions rather than held-out performance within one benchmark.**
  - Evidence: [b00204-25f46f62c4] “The eleven source repositories and 91 DeepSWE repositories are disjoint, as are task identifiers and exact instruction strings.”; [b00216-86739a341c] “Together with disjoint repositories and differing requirement frequencies, these comparisons characterize the shift under which harness transfer is evaluated.”

## Results

- **Across the reported base/evolved configurations, TransHarness improves all model–harness pairs on both target benchmarks. Qwen Code on DeepSWE v1.1 rises from 55.8 to 63.7 (+7.9); the strongest target scores are 76.4 on DeepSWE v1.1 and 95.5 on Terminal-Bench 2.1.**
  - Context: This provides broad cross-configuration evidence, but uncertainty is not reported for every configuration and the table spans different lightweight and native harnesses.
  - Evidence: [b00053-d5987fd105] “Table 1: Results on DeepSWE v1.1 (113 tasks) and Terminal-Bench 2.1 (89 tasks).”; [b00054-2fb6639379] “Qwen Code 55.8 86.5 +TransHarness 63.7 (+7.9) 89.9 (+3.4)”; [b00054-2fb6639379] “DeepSeek V4.1 Flash (1017) Mini-SWE / Terminus 2 73.2 84.3 +TransHarness 76.4 (+3.2) 86.5 (+2.2)”; [b00054-2fb6639379] “DeepSeek Harness 70.8 89.9 +TransHarness 75.2 (+4.4) 95.5 (+5.6)”
- **In the controlled DeepSWE comparison, TransHarness scores 76.4 (+3.2), versus 69.0 (−4.1) for Meta-Harness and 73.5 (+0.3) for both Self-Harness and RRSI. Its recovery contribution is +13.0 and regression loss −9.7.**
  - Context: This directly supports the preservation argument, although method-specific search budgets differ and RRSI required a fallback candidate.
  - Evidence: [b00056-fd1fc74c82] “Meta-Harness 69.0 (−4.1) +12.7 −16.8 Self-Harness 73.5 (+0.3) +13.3 −13.0”; [b00056-fd1fc74c82] “RRSI 73.5 (+0.3) +11.5 −11.2 TransHarness (Ours) 76.4 (+3.2) +13.0 −9.7”
- **Ablations weaken performance: removing learned triggers yields 72.6 (−3.8); replacing reassessment yields 65.5 (−10.9); removing both yields 66.4 (−10.0); and removing construction review yields 67.3 (−9.1), compared with 76.4 for the full method.**
  - Context: The runtime variants are controlled more tightly than the no-review comparison, which uses a separately constructed intervention bundle.
  - Evidence: [b00084-055de29a5e] “TransHarness (Ours) 76.4 +13.0 −9.7 w/o learned triggers 72.6 (−3.8) +12.7 −13.3”; [b00084-055de29a5e] “w/o reassessment 65.5 (−10.9) +8.8 −16.5 w/o triggers & reassessment 66.4 (−10.0) +10.9 −17.7”; [b00084-055de29a5e] “w/o construction review 67.3 (−9.1) +9.4 −15.3”
- **Headline gains remain statistically uncertain: DeepSWE Mini-SWE has a paired gain of +3.2 with a 95% interval of [−2.4, 8.8], while Terminal-Bench DeepSeek Harness gains +5.6 with [−1.1, 12.4].**
  - Context: Both full-benchmark intervals include no improvement, despite favorable mean effects.
  - Evidence: [b00229-e9d4cb48f9] “All tasks 113 73.2 76.4 +3.2 [−2.4, 8.8]”; [b00229-e9d4cb48f9] “All tasks 89 89.9 95.5 +5.6 [−1.1, 12.4]”; [b00229-e9d4cb48f9] “Success (%) Paired gain Base harness Target subset Tasks Base TransHarness Δ 95% CI”
- **Source budget is consequential: the 25-task and 50-task harnesses score 69.9 (−3.2) and 70.8 (−2.4), below the 73.2 base; the 75-task and 100-task conditions reach 74.3 (+1.2) and 76.4 (+3.2).**
  - Context: This negative result shows that transfer is not guaranteed at reduced evidence budgets and that recovery alone does not prevent net harm.
  - Evidence: [b00058-14501657ff] “0 73.2 — — 25 69.9 (−3.2) +12.1 −15.3 50 70.8 (−2.4) +14.7 −17.1”; [b00058-14501657ff] “75 74.3 (+1.2) +14.2 −13.0 100 76.4 (+3.2) +13.0 −9.7”

## Experimental evaluation

### Datasets

- Independent evolution set selected from SWE-bench Pro, emphasizing difficult tasks and repository coverage; repeated base-agent executions form the source archive.
  - Evidence: [b00062-7065acc5a9] “With n=100 and m=4, the set spans eleven repositories; three executions per task provide 300 trajectories for outcome contrasts and cross-task refinement.”
- DeepSWE v1.1 is an independent target coding benchmark evaluated after harness freezing.
  - Evidence: [b00071-299611e2b7] “We freeze each evolved harness before testing on DeepSWE v1.1 (113 tasks)”
- Terminal-Bench 2.1 is the second independent target benchmark.
  - Evidence: [b00071-299611e2b7] “or on Terminal-Bench 2.1 (89 tasks)”

### Baselines

- Unmodified Mini-SWE, Terminus 2, DeepSeek Harness, ZCode, and Qwen Code configurations.
  - Evidence: [b00072-febb657eb3] “Native harnesses include DeepSeek Harness, ZCode, and Qwen Code”; [b00072-febb657eb3] “We fix the model settings, tools, environment, and execution limits when comparing the base and evolved harnesses.”
- Controlled evolution-method comparators are Meta-Harness, Self-Harness, and RRSI.
  - Evidence: [b00073-0bf80a16d4] “we compare TransHarness, Meta-Harness, Self-Harness, and RRSI using the same DeepSeek V4.1 Flash (1017) model, initial Mini-SWE 2.4.6 harness, and source trajectories”
- Public leaderboard entries provide broader reference points, including GPT-6 Astra.
  - Evidence: [b00054-2fb6639379] “GPT-6 Astra Mini-SWE / Terminus 2 74.0 89.9”

### Metrics

- Mean binary task-success score over independent runs.
  - Evidence: [b00074-c56d7f0bd9] “All our evaluations report means over three independent runs (N=3)”; [b00249-4ccf8b77ea] “where yi​kH is a binary task outcome.”
- Paired recovery and regression contributions, whose difference is net score gain.
  - Evidence: [b00250-1cc0c55756] “We report recovered and regressed percentages as 100​N01/(N​n) and 100​N10/(N​n). Their difference equals the net score gain.”
- Paired task-bootstrap confidence intervals.
  - Evidence: [b00250-1cc0c55756] “A paired task bootstrap resamples whole tasks, preserving the conditions and all repetitions within each task.”
- Total-variation measures for source–target distribution shift.
  - Evidence: [b00066-8b9fe847a8] “TV is zero for identical proportions and one for disjoint categories”
- Evolution token cost and fresh scored source executions.
  - Evidence: [b00238-24dc57437e] “TransHarness (Ours) Archived-trajectory replay and semantic review 0 132.7”

### Ablations

- Deliver guidance at the first eligible event instead of using learned triggers.
  - Evidence: [b00256-73d8b6b00d] “The variant without learned triggers delivers each intervention at its first eligible interface event.”
- Preserve the trigger and topic but replace reassessment with a prescribed correction.
  - Evidence: [b00256-73d8b6b00d] “The variant without reassessment preserves the learned trigger and diagnostic subject and replaces diagnostic guidance with a prescribed correction.”
- Remove both learned triggers and reassessment.
  - Evidence: [b00084-055de29a5e] “w/o triggers & reassessment 66.4 (−10.0) +10.9 −17.7”
- Compare an unreviewed intervention bundle with the reviewed main configuration.
  - Evidence: [b00257-eb31ee8255] “The unreviewed construction instead examines the harness obtained from fourteen author-produced interventions after interface validation.”; [b00257-eb31ee8255] “The main configuration combines seven reviewed interventions.”

### Negative results

- Meta-Harness improves on the evolution set but loses performance after transfer to DeepSWE.
  - Evidence: [b00079-ece6c0c9a2] “Meta-Harness (Lee et al., 2026) gains 2.0 points on the evolution set but loses 4.1 on DeepSWE”
- No RRSI candidate satisfied its acceptance rule, requiring an evaluation fallback.
  - Evidence: [b00073-0bf80a16d4] “No RRSI candidate passed its acceptance rule; we evaluate the candidate with the highest source success rate, breaking ties by lower token cost.”
- Reduced source archives can produce a harness worse than its base despite recovering failures.
  - Evidence: [b00089-282de3e468] “Harnesses built from 25 and 50 tasks fall below the base”; [b00089-282de3e468] “The 50-task harness recovers more failures than the 100-task harness, yet incurs a larger regression loss”


## Limitations

- The main evaluations average only three runs, and headline full-benchmark confidence intervals include zero gain.
  - Evidence: [b00074-c56d7f0bd9] “All our evaluations report means over three independent runs (N=3)”; [b00229-e9d4cb48f9] “All tasks 113 73.2 76.4 +3.2 [−2.4, 8.8]”; [b00229-e9d4cb48f9] “All tasks 89 89.9 95.5 +5.6 [−1.1, 12.4]”
- The controlled method comparison does not fully equalize search resources, and RRSI is represented by a fallback candidate.
  - Evidence: [b00073-0bf80a16d4] “with method-specific search budgets”; [b00073-0bf80a16d4] “No RRSI candidate passed its acceptance rule”
- The no-review ablation compares separately constructed bundles of different sizes, combining review, content, and composition effects.
  - Evidence: [b00257-eb31ee8255] “The unreviewed construction instead examines the harness obtained from fourteen author-produced interventions after interface validation.”; [b00257-eb31ee8255] “The main configuration combines seven reviewed interventions.”
- Distribution characterization relies on model-assisted annotations, with independent checking limited to a subset and some ambiguous labels retained.
  - Evidence: [b00209-22b80ad2a5] “An independent pass labels twelve fixed-seed tasks per task set”; [b00212-f7b1e363ab] “Alternative labels are retained for two evolution tasks, four DeepSWE tasks, and five Terminal-Bench tasks”
- Instruction–test alignment was inspected on a small sample, and source-instruction defects were found.
  - Evidence: [b00202-e034d4aa75] “Instruction–test inspection examines four tasks, one per source-language label”; [b00202-e034d4aa75] “We also identify two instruction issues”
- The cost comparison excludes archive collection and target evaluation.
  - Evidence: [b00233-af1ba825ba] “We exclude shared archive collection and target evaluation.”
- Porting the method requires runtime-specific mapping of intervention locations and constraints.
  - Evidence: [b00193-01f360ce2f] “Applying TransHarness to another runtime requires mapping these intervention locations and preserving their execution constraints.”

## Reproducibility

**Status:** partial

The paper provides substantial procedural detail, equations, budgets, snapshots, and some per-run outcomes, making conceptual reimplementation plausible. Exact reproduction is not supported by the supplied material because implementation artifacts, prompts, task-level outcomes, and several execution details are missing.

**Available artifacts**

- Source-set selection rules, coverage constraints, and language offsets are described.
- Models, harnesses, benchmark sizes, repeated-run protocol, pairing, bootstrap procedure, ablations, and adjudication rules are stated.
- Example retained policies, per-run DeepSWE outcomes, method budgets, and public-score snapshot dates are reported.

**Missing pieces**

- No released TransHarness implementation or artifact repository is identified in the supplied blocks.
- No complete source-task list, trajectory archive, candidate-policy archive, prompts, reviewer instructions, or executable harness bundles are supplied.
- API parameters are not fully enumerated for every configuration.
- Agent-execution and candidate-construction random seeds are not stated.
- Per-task outcomes needed to recompute most paired intervals and subgroup analyses are absent.

## AIDB assessment

- Novelty: The main contribution is representing harness evolution as frozen trigger–diagnosis policies and screening activation selectivity separately from semantic validity and source-solution independence. The recovery/regression framing is also useful for strong baselines.
- Usefulness: High for coding-agent infrastructure research: the method addresses mature harnesses, supplies controlled ablations, and exposes regression losses hidden by aggregate success. Operational adoption should await independent replication and artifacts.
- Confidence: medium
- Recommended action: read
- Rationale: Controlled comparisons, broad configuration coverage, distribution-shift analysis, and ablations make the paper substantive. Confidence remains medium because repeated runs are few, headline intervals cross zero, comparator budgets differ, one comparator uses a fallback, and exact reproduction artifacts are absent.

## Uncertainties

- **Whether full-benchmark gains persist with more repetitions or independent replication.** — Favorable mean effects do not yet establish a reliably positive gain.
  - Evidence: [b00254-c12b65d078] “The gain ranges from 0.0 to 6.2 percentage points across the three runs.”; [b00254-c12b65d078] “gives 95% intervals of [69.9,82.6] for success and [−2.4,8.8] for the gain.”
- **How much improvement comes from the policy representation versus model-based authoring and review quality.** — The review ablation changes the resulting content and bundle composition together.
  - Evidence: [b00257-eb31ee8255] “This comparison evaluates the resulting content and composition together”
- **How robust the method is below the main source budget or under different source mixtures.** — Smaller archives produce net losses, suggesting unresolved sensitivity to evidence volume or composition.
  - Evidence: [b00089-282de3e468] “Harnesses built from 25 and 50 tasks fall below the base, while those built from 75 and 100 tasks gain 1.2 and 3.2 points”
- **Whether gains generalize beyond the reported models, runtimes, languages, and coding-task distributions.** — Runtime adaptation still requires intervention-interface mapping.
  - Evidence: [b00193-01f360ce2f] “Applying TransHarness to another runtime requires mapping these intervention locations and preserving their execution constraints.”

## Open questions

- Would additional target repetitions make the full-benchmark paired intervals strictly positive?
- Which stage contributes most independently: contrast authoring, authoring review, replay gating, or semantic selection?
- How sensitive are results to replay thresholds, policy order, activation caps, and selector choice?
- Can a policy bundle evolved for one model or harness transfer unchanged to another?
- What minimum source diversity and trajectory budget prevents regression-dominated transfer?
- Do the interventions preserve security, maintainability, and non-functional correctness beyond benchmark verifier success?

## Proposed AIDB experiments

- **Hypothesis:** TransHarness produces a reliably positive full-benchmark gain rather than a favorable mean caused by limited repeats.
  - Baseline: The corresponding frozen base harness with identical model settings, tools, environments, limits, and task–repeat pairing.
  - Primary metric: Paired task-bootstrap interval for net success gain, with recovery and regression contributions.
  - Stop condition: Stop when the preregistered interval excludes no gain or the planned repetition budget is exhausted; report either outcome without adaptive extension.
- **Hypothesis:** Replay gating and semantic selection provide complementary value beyond either stage alone.
  - Baseline: Full TransHarness and matched replay-only, semantic-selection-only, and neither-stage variants constructed from the same candidate archive.
  - Primary metric: Target net success gain, with regression contribution as the primary safety diagnostic.
  - Stop condition: Stop after preregistered target runs; reject complementarity if the full method does not exceed both single-stage variants by the prespecified minimum effect.
- **Hypothesis:** Source diversity, rather than trajectory count alone, drives the reduction in transferred regressions.
  - Baseline: Equal-trajectory source archives with different repository and task-composition diversity, including repeated-task and broad-coverage conditions.
  - Primary metric: Target regression contribution, with net success gain and recovery contribution reported jointly.
  - Stop condition: Stop after all preregistered archive draws and target evaluations; reject the hypothesis if broader coverage does not reduce mean regression under matched trajectory budgets.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:45:18.010673+00:00`
- Document SHA-256: `3c61f087ecef9017ab8c9ec8ac46c2a80874898775932aa54bf93d757c11b120`
- Metadata SHA-256: `e71ea193fc3ed9322f275029fa720ba72366c820d49230678e92b84a81967691`
- Blocks: 266
- Deterministic repair attempts: 0
