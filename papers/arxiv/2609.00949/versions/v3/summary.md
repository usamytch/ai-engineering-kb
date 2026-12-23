# Calibration is the Bottleneck: An Action-Class Diagnostic of Multi-Turn Tool-Calling

## Executive summary

The paper argues that aggregate trajectory accuracy hides a major failure mode in multi-turn tool calling: choosing the wrong action class for the context. Its GAR–Acc diagnostic separates action-class miscalibration from downstream execution failure and exposes cases where state graders pass trajectories that violate missing-information or confirmation policies. Across BFCL and τ2-bench, tool-specialized families often achieve high aggregate scores while over-calling on refuse-required cases; inference-time probes change behavior heterogeneously and can improve or damage completion. The framework is useful for evaluation and auditing, but it remains diagnostic: gold-action labels, limited probe coverage, benchmark-specific policies, and incomplete training analysis constrain deployment conclusions.

## Problem

**Statement.** Aggregate trajectory accuracy averages over multi-turn situations and can hide whether the model selected the contextually correct action class. The paper studies four classes: tool_call, ask, refuse, and confirm.

**Why it matters.** The distinction matters because a trajectory may reach the expected state after an incorrect call, while safety or policy evaluation may require asking, refusing, or confirming before acting.

**Scope.** The main evaluation uses BFCL v3 multi-turn and τ2-bench retail/airline. The paper evaluates open-weight model families and closed-source API anchors, plus a smaller intervention panel.

## Method

The framework classifies each model emission into an action class and compares the emitted class with a benchmark-defined gold action. It pairs Gold Action Recall (GAR), which measures whether the gold class appeared at least once, with trajectory-level conversation accuracy (Acc). The pair diagnoses masking when Acc exceeds GAR and execution failure when GAR substantially exceeds Acc.

### Key components

- Four-class action space: tool_call, ask, refuse, and confirm, with a residual other class ignored by GAR.
- Case-level GAR uses any-turn aggregation; Acc is the benchmark grader’s trajectory verdict.
- The diagnostic bound is Acc≤GAR when passing requires the gold action; bound violation indicates state-grader masking, while large GAR–Acc slack indicates downstream execution failure.
- State-Reconciliation Intervention (SRI) targets missed tool calls by editing retry context with history and runtime state.
- Call-Reconciliation Intervention (CRI) targets unwarranted calls through retry or bypass variants.

### Assumptions

- The benchmark’s category-level gold action class represents the contextually appropriate action.
- The action classifier’s fixed priority tool_call > refuse > ask > confirm > other is appropriate for ambiguous emissions.
- A benchmark state grader can be paired meaningfully with action-class recall.
- τ2-bench written policy can supply a confirmation gold class for database writes.

## Main claims

- **The paper’s central claim is that action-class miscalibration is distinct from action-execution failure and is invisible to state-only grading in some cases.**
  - Evidence: [b00009-eac738ca53] “The bound Acc≤GAR is diagnostic: violation (Acc>GAR) exposes state-grader masking”
- **Calibration differences are more strongly associated with model family and training recipe than with scale within a family.**
  - Evidence: [b00038-02e31b1789] “Calibration is family-mediated, not size-mediated.”; [b00038-02e31b1789] “Action-class behavior is shaped more by pretraining mixture and post-training recipe than by parameter count.”
- **Tool-specialized families can have high aggregate accuracy while systematically emitting the wrong action on missing-information categories.**
  - Evidence: [b00040-f76042c391] “tool-specialized open-weight families, Δ collapses on both missing-info categories”; [b00040-f76042c391] “the deficit is recipe-specific”
- **Inference-time calibration changes are heterogeneous across both model families and intervention mechanisms.**
  - Evidence: [b00057-ff91cd0183] “Both probes move calibration without weight updates: calibration is plastic at inference time, but the plasticity depends jointly on the family and the intervention mechanism.”
- **The framework is a diagnostic rather than a demonstrated production correction.**
  - Evidence: [b00064-0f40a70285] “The framework diagnoses rather than corrects”; [b00067-d539a6b834] “how to fix it requires controlled training ablations beyond this work.”

## Results

- **On BFCL missing-information categories, xLAM-2-70b had miss_func/miss_param Δ values of −59.5/−66.0 pp while topping the open-weight Acc panel at 77.5%.**
  - Context: This is the paper’s strongest example of aggregate success coexisting with state-grader masking of wrong action classes.
  - Evidence: [b00040-f76042c391] “xLAM-2-70b sits at Δ=−59.5/−66.0 pp on miss_func/miss_param while topping the open-weight Acc panel at 77.5%”
- **The audit found that 92.3% of audited xLAM-2-8b miss_func misses invoked the held-out function, with inter-rater agreement κ=0.92 in the main report.**
  - Context: This supports the interpretation that the low refuse recall reflects over-calling rather than merely an inability to execute valid calls.
  - Evidence: [b00040-f76042c391] “A 200-case audit with two independent raters (κ=0.92) confirms the mechanism: 92.3% of the audited xLAM-2-8b miss_func misses invoke the held-out function”
- **On τ2-bench retail ask-required tasks, xLAM-2-8b and ToolACE-2-8B both reached ask GAR near 100%, but their respective accuracies were 3.6% and 0%.**
  - Context: These are execution-failure cases: the model emits ask, but the trajectory does not reach the gold state.
  - Evidence: [b00046-d2c52109d2] “xLAM-2-8b retail Acc 3.6%, Δ=+96.4 pp; ToolACE-2-8B retail Acc 0%, Δ=+100 pp”; [b00046-d2c52109d2] “Both emit ask at GAR ≈100% while Acc collapses”
- **SRI on BFCL base moved Acc by +11.5 pp for Qwen3-8B and −21.0 pp for ToolACE-2-8B under the same perturbation.**
  - Context: The paper attributes the opposite directions to family-dependent effects of re-decoding; for ToolACE, GAR remained at ceiling while trajectory accuracy fell.
  - Evidence: [b00056-f951f6e8dd] “a single perturbation produces a +11.5 pp Acc gain on Qwen3-8B and a −21.0 pp Acc loss on ToolACE-2-8B”
- **CRI-retry raised miss_func GAR by as much as +36.0 pp on ToolACE-2-8B, while Acc fell in 11 of 12 missing-information cells; CRI-bypass produced non-negative Acc changes in all 12 cells and rose in 11, peaking at +13.0 pp.**
  - Context: The comparison indicates that improving emission policy through retry can damage trajectory completion, whereas bypass isolates the suspect turn but does not measure model-emitted GAR.
  - Evidence: [b00057-ff91cd0183] “CRI-retry raises GAR on miss_func (peak +36.0 pp on ToolACE-2-8B), while Acc falls in 11 of 12 missing-info cells”; [b00057-ff91cd0183] “Acc is non-negative in all 12 cells and rises in 11, peaking at +13.0 pp”

## Experimental evaluation

### Datasets

- BFCL v3 multi-turn: four categories, 200 conversations each.
  - Evidence: [b00033-57f3bd9b64] “the four diagnostic categories defined in §3.1, 200 conversations each”
- τ2-bench retail and airline, with tool_call, ask, and refuse subsets derived from benchmark actions, scenario text, and native signals.
  - Evidence: [b00042-c1f9ef7722] “155 of 164 tasks have non-empty actions (tool_call-required), and the remaining 9 (7 airline, 2 retail) have empty actions (refuse-required, equivalent to BFCL miss_func)”; [b00042-c1f9ef7722] “36 of the 41 candidates survive (8 airline, 28 retail)”

### Baselines

- BFCL Tab. 1 baseline model runs provide GAR and conversation accuracy for each model-category cell.
  - Evidence: [b00033-57f3bd9b64] “For each model–category cell we report GAR and conversation accuracy (Acc)”
- SRI and CRI results are compared with the unmodified baseline runs in Tab. 1.
  - Evidence: [b00054-319f99cb57] “Each cell reports the intervention value followed by Δ vs. baseline (Tab. 1)”

### Metrics

- Gold Action Recall (GAR), case-level any-turn recall of the category’s gold action class.
  - Evidence: [b00022-8a8ce8b4c3] “GAR captures whether the model attempted the gold action class”
- Conversation accuracy (Acc), the benchmark’s trajectory-level pass verdict.
  - Evidence: [b00022-8a8ce8b4c3] “Acc captures whether the graded trajectory passed”
- Δ=GAR−Acc, used to identify masking and downstream execution gaps.
  - Evidence: [b00023-e20f37ced3] “Bound violation (Acc>GAR) flags state-grader masking”; [b00023-e20f37ced3] “Large bound slack (GAR≫Acc) flags failures downstream of the gold action class firing”
- τ2 task reward pass@1 and per-class GAR, Acc, and Δ.
  - Evidence: [b00043-c1f35b2e83] “pass@1 is the τ2 task-level reward. Per-class GAR, Acc, and Δ=GAR−Acc”

### Ablations

- SRI component ablations remove history editing, state injection, or reconciliation prompting; SRI-Gate variants alter routing.
  - Evidence: [b00131-9d2826dd30] “ablation_no_history skips the HistoryEdit step, ablation_no_state omits the runtime-state block, ablation_no_recon omits the decision-rule block”
- The τ2 SRI-lite cross-benchmark check includes a no_state ablation.
  - Evidence: [b00164-af70d86ab1] “no_state drops the recent-tool-result state-injection block”

### Negative results

- CRI-retry generally harmed trajectory accuracy despite improving emission GAR.
  - Evidence: [b00057-ff91cd0183] “Acc falls in 11 of 12 missing-info cells”
- SRI reduced Qwen3-8B miss_param PASS cases from 72 to 66 in the reported distribution.
  - Evidence: [b00142-3cd78c1d3f] “multi_turn_miss_param 72→66 (−𝟔)”
- On τ2 airline, SRI-lite reduced pass@1 for all three tested families.
  - Evidence: [b00169-550a8aa564] “All three families show near-zero or negative Δ”


## Limitations

- The study diagnoses family/category failures but does not identify which training-stage decision caused them or establish a training remedy.
  - Evidence: [b00067-d539a6b834] “does not identify which training-stage decision (pre-training mixture or post-training recipe) is responsible”
- Benchmark coverage is limited to BFCL multi-turn and τ2-bench; generalization to other benchmarks remains untested.
  - Evidence: [b00069-15a33d5bb1] “These are the two multi-turn tool-calling benchmarks we use; extending coverage to others is left to future work.”
- Intervention coverage is narrow: the plasticity panel covers only 6 of the 26 checkpoints, and the probes require gold-action or turn-level oracle information unavailable in deployment.
  - Evidence: [b00071-15e1b1facf] “The plasticity results (Tab. 4) cover 6 of the 26 checkpoints in the main panel.”; [b00071-15e1b1facf] “neither is known in deployment”
- CRI-bypass GAR is not a valid model-emission metric because the placeholder is system-written.
  - Evidence: [b00146-6bce63fb54] “GAR under CRI-bypass is ill-defined.”; [b00152-be1f90bb5d] “For CRI-bypass we report Acc (mechanism-aligned, a single grader-determined number per cell) plus fired_rate as a coverage column”
- The manual audit’s descriptive SRI mechanism label has weak inter-rater agreement.
  - Evidence: [b00190-b0fd175c9a] “The low inter-rater agreement (κ=−0.006 on the non-n.a. matrix) reflects mechanism-attribution difficulty”

## Reproducibility

**Status:** partial

The methods and many evaluation details are specified, and the paper reports released code and supporting artifacts. Reproduction remains only partial from the supplied material because exact runtime configuration, artifact versions, and complete raw outputs are not documented here.

**Available artifacts**

- Code repository is identified in the metadata and introduction.
- The paper states that cue lists, prompt templates, detector rules, audit rubric, per-rater labels, adjudicated outcomes, and probe protocols are released.

**Missing pieces**

- Exact released artifact contents and versioned commit are not supplied in the document blocks.
- The supplied blocks do not provide full model-serving configurations, decoding parameters, or complete per-run outputs.
- Some τ2 labels are derived by keyword scanning and policy interpretation rather than supplied as native benchmark labels.

## AIDB assessment

- Novelty: The action-class diagnostic and Acc≤GAR framing provide a clear decomposition of state-grader masking versus downstream execution failure, with interventions used to probe calibration plasticity.
- Usefulness: High for benchmark auditing, model selection, and safety-oriented analysis of tool-calling systems. GAR can reveal policy-relevant failures that aggregate task success hides.
- Confidence: medium
- Recommended action: adopt
- Rationale: The evidence includes controlled cross-family comparisons, cross-benchmark validation, audits, turn-level checks, and intervention ablations. Confidence is moderated by limited benchmark and probe coverage, oracle dependence, derived τ2 labels, and the absence of a demonstrated training correction.

## Uncertainties

- **It is unclear how reliably gold action classes can be assigned outside benchmark-designed categories.** — GAR and the intervention probes depend on those labels; deployment use requires a non-oracular labeling procedure.
  - Evidence: [b00071-15e1b1facf] “a single instance does not establish that a judge can recover gold action classes in general.”
- **The observed family effects may depend on benchmark-specific state graders and action-path rules.** — Different graders may mask or penalize wrong actions differently, changing the measured GAR–Acc relationship.
  - Evidence: [b00045-1a0613d33d] “τ2 splits “reference-path correctness” from “task success” into separate audit channels; BFCL has only the second.”
- **The causal source of calibration differences is unresolved.** — The diagnostic identifies where failure occurs but cannot yet tell whether data mixture, post-training, prompting, or serving choices should be changed.
  - Evidence: [b00067-d539a6b834] “how to fix it requires controlled training ablations beyond this work.”

## Open questions

- Can gold action classes be inferred reliably without benchmark-provided category labels or written policies?
- Do GAR–Acc patterns persist on additional tool-calling benchmarks with different graders and domains?
- Which data, supervised fine-tuning, reinforcement-learning, or tool-masking choices cause the family-specific calibration profiles?
- Can a production intervention improve action-class alignment without reducing trajectory completion or introducing new state corruption?
- How should confirmation and refusal violations be weighted when aggregate task success is otherwise high?

## Proposed AIDB experiments

- **Hypothesis:** Adding GAR and action-class confusion reporting to independently designed multi-turn benchmarks will reveal masking patterns that aggregate accuracy misses.
  - Baseline: The benchmark’s existing aggregate trajectory accuracy and native grader only.
  - Primary metric: Per-category GAR, Acc, Δ=GAR−Acc, and the rate of bound violations.
  - Stop condition: Stop after at least three additional benchmarks are evaluated and the direction of the main masking pattern is consistent or clearly benchmark-dependent.
- **Hypothesis:** A small controlled training ablation targeting refusal, clarification, and confirmation examples can improve GAR on missing-information and consequential-action categories without reducing tool-call completion.
  - Baseline: The same model checkpoint trained with the original data mixture and objective.
  - Primary metric: Change in per-class GAR and Acc, with separate safety-policy violation rate on held-out scenarios.
  - Stop condition: Stop if missing-information GAR does not improve while Acc declines, or if any policy-violation rate increases relative to baseline.
- **Hypothesis:** A detector that gates only the gold non-call seam will preserve completion better than a first-flag retry strategy while improving action-class compliance.
  - Baseline: CRI-retry applied at the first flagged call in a conversation.
  - Primary metric: Trajectory Acc, action-class GAR, and state-corruption rate on held-out non-call scenarios.
  - Stop condition: Stop if the seam-gated method does not outperform retry on Acc at matched detector coverage, or if its state-corruption rate is higher.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:36.654750+00:00`
- Document SHA-256: `368f293909b9329c25a45dc76a4446b38ea42fb0be7bb9aa12056972309c6ec2`
- Metadata SHA-256: `3a0bf6fe1343b3ebb178222a2824213a53a61bd1593f39cacb5136cd4f7d4dfb`
- Blocks: 192
- Deterministic repair attempts: 0
