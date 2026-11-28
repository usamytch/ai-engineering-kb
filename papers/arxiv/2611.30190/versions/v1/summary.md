# Same Executions, Different Gaps: Judgment Rules in Web-Agent Evaluation

## Executive summary

The paper shows that web-agent improvement gaps depend materially on what a model judge is asked to establish and on whether the saved record supports task-specific relations. On fixed executions, certification can preserve the winner while sharply reducing its lead; explicit uncertainty does not remove this effect. Separate calibration can improve both agent scores yet worsen their difference. The strongest practical contribution is a paired regression estimator that combines sampled reference labels with full-cohort judge differences and lowers estimation error at a fixed label budget. Evidence is persuasive within the released cohorts, but source interventions are local, judge outputs remain fallible, and the supplied document omits the supplement, code, data package, and full numerical matrices needed for independent reproduction.

## Problem

**Statement.** Web-agent evaluations usually report success rates and their difference, but a ranking does not establish that the magnitude of an alleged improvement is stable across judgment targets, available evidence, or calibration procedures.

**Why it matters.** Research decisions about planning, perception, and tool use may depend on the size of an improvement. If judgment rules affect agents unequally, a stable winner can conceal a practically different advantage; estimating each score accurately is also insufficient when the target is their difference.

**Scope.** The study analyzes fixed released web-agent executions, compares likely-outcome prediction with evidence-supported certification, intervenes on archived evidence relations in selected cases, and evaluates estimators of paired outcome differences under human and functional references.

## Method

The authors hold executions and supplied records fixed while changing the judge’s decision rule. They compare binary prediction, binary certification, and a three-state rule that separates supported success, supported failure, and unresolved completion. They then append selected archived observations to test whether task-relevant relations alter local comparisons. Finally, they estimate a reference outcome difference from randomly sampled paired labels, adjusting the labeled-sample gap by the discrepancy between sampled and full-cohort judge gaps with a fitted regression weight.

### Key components

- Main comparison on shared Qwen2.5-VL-72B and Claude 3.7 Sonnet tasks from a fixed AgentRewardBench release.
- Three judges—Astra, Sonnet 4.5, and Kimi K2.5—with final-view or expanded-view records and two fresh calls per applicable rule and view.
- Paired bootstrap intervals that resample task pairs within benchmarks while preserving agents, rules, and repetitions.
- Three-state judgment to test whether the rule effect survives explicit abstention or uncertainty.
- Archived-source interventions that restore relations among task conditions, objects, actions, and observations, with re-presentation and partial-source controls.
- Direct gap estimator combining sampled paired reference outcomes with full-cohort and sampled judge differences; the fitted weight is learned from the same labeled pairs.
- Repeated subsampling evaluation using mean squared error and approximate interval behavior against known full-cohort references.

### Assumptions

- Task-paired executions are comparable even though generated entities and numerical instances may differ, because each execution is assessed against its own recorded goal.
- Released expert assessments or binarized saved benchmark rewards are treated as the chosen reference target, although they imply materially different agent gaps.
- The association between paired judge differences and paired reference differences is informative enough for auxiliary adjustment; systematic judge offsets are expected to cancel in the cohort-minus-sample contrast.
- Repeated sampling from a fixed cohort measures sampling risk for that declared cohort, not generalization to new tasks, interfaces, or judge versions.

## Main claims

- **The magnitude of an agent advantage requires evaluation independently of the identity of the winner or the accuracy of each agent’s score.**
  - Evidence: [b00007-4cb170dfcc] “Agreement on a winner, or better accuracy for each agent separately, leaves its magnitude unresolved.”
- **Prediction and certification share task-success criteria but answer different questions when the record does not settle completion.**
  - Evidence: [b00026-39cd8ed145] “Prediction asks the judge to predict the execution’s actual outcome.”; [b00026-39cd8ed145] “Certification asks if the supplied record supports completion.”
- **Useful evidence must connect the requested task condition to the object or action actually observed, rather than merely lengthening the record.**
  - Evidence: [b00046-cc483b1bee] “the evidence must connect that requirement to what the agent actually did.”; [b00056-cd34bf6457] “preserve the links needed to inspect a disputed judgment, rather than treat a longer record as sufficient evidence by itself.”
- **Paired reference labels preserve alignment between the compared agents, while full-cohort judge differences can correct sampling imbalance.**
  - Evidence: [b00067-1fd0cd12a0] “Labeling both executions for each sampled task keeps the two sides of the comparison aligned.”; [b00067-1fd0cd12a0] “Comparing the sample’s judge gap with the full cohort’s judge gap provides information about this sampling imbalance.”

## Results

- **With Astra on the final view, switching from prediction to certification reduced Claude’s lead over Qwen from 8.33 to 1.33 percentage points, a 7.00-point reduction with a 95% interval of [3.67, 10.50], while the point-estimate ranking remained unchanged.**
  - Context: This is the clearest controlled comparison because executions and records are fixed and only the judgment target changes. It demonstrates that winner identity is much less sensitive than reported advantage magnitude.
  - Evidence: [b00020-922f4770f3] “Astra Final 18.33 13.17 26.67 14.50 8.33 1.33 7.00 [3.67, 10.50]”; [b00019-42406e1327] “Each row reports a 95% interval for the lead reduction.”; [b00035-c19e61aaf1] “The executions have not changed, and Claude still ranks first by the point estimates.”
- **Explicit uncertainty preserved the central effect: Claude’s prediction lead of 8.17 points became a supported-success lead of 1.33 points, a reduction of 6.83 points with a 95% interval of [3.33, 10.50].**
  - Context: The three-state result weakens the alternative explanation that binary certification merely conflates failure with missing evidence. The state breakdown also indicates that similar supported-success rates can conceal different failure and uncertainty compositions.
  - Evidence: [b00040-1cba4877df] “Claude’s prediction lead of 8.17 points falls to a supported-success lead of 1.33 points under the three-state rule.”; [b00040-1cba4877df] “The reduction is 6.83 points, with a 95% interval of [3.33, 10.50].”
- **Separate score calibration produced a worse gap estimate even as both individual rate errors moved closer to zero: Qwen changed from −6.50 to −1.52, Claude from −5.83 to +5.37, while the Claude–Qwen lead error changed from +0.67 to +6.89 percentage points.**
  - Context: This concrete counterexample supports estimating the difference directly. It does not establish that calibration generally harms gaps; the paper explicitly reports other settings with joint improvements.
  - Evidence: [b00063-aca8d6e55a] “Qwen rate −6.50 −1.52 Claude rate −5.83 +5.37”; [b00063-aca8d6e55a] “Claude–Qwen lead +0.67 +6.89”; [b00061-f2476d20c7] “Other settings include joint improvements; the practical lesson is to check whether calibration improves the claimed difference.”
- **Using the same 50 labeled task pairs, paired regression reduced MSE by 16.9–36.9% versus direct paired sampling across all ten human-reference settings. Its approximate 95% intervals identified the reference leader in about 48–62% of samples versus 41%, with measured coverage of 94.2–94.7% versus 94.6%.**
  - Context: This is the strongest estimator result because methods share samples and label budgets. Precision improves without a separate development set, although coverage is slightly below nominal and equal weighting wins in two settings.
  - Evidence: [b00071-9028d9e270] “within the same 50 labeled task pairs.”; [b00075-e4edad252a] “regression reduces MSE by 16.9–36.9% relative to direct paired sampling across all ten settings”; [b00076-148cff15d6] “regression identifies the human-reference leader in about 48–62% of samples, compared with 41% for direct sampling.”; [b00076-148cff15d6] “Using the same approximate 95% interval procedure”; [b00076-148cff15d6] “Its measured coverage is 94.2–94.7%, close to direct sampling’s 94.6%.”

## Experimental evaluation

### Datasets

- AgentRewardBench fixed release: the main cohort contains all shared tasks for Qwen2.5-VL-72B and Claude 3.7 Sonnet; tasks originate from AssistantBench, WebArena, VisualWebArena, and WorkArena. Its development split is used separately for calibration and development-fit controls.
  - Evidence: [b00023-ae8eeae99c] “The main study uses all 300 shared test tasks for Qwen2.5-VL-72B and Claude 3.7 Sonnet in a fixed AgentRewardBench release.”; [b00023-ae8eeae99c] “Tasks come from four benchmarks: AssistantBench, WebArena, VisualWebArena and WorkArena.”
- Expanded execution-system cohorts include Qwen, Claude, GPT-4o, and Llama 3.3-70B on their available task intersections; Llama differs in coverage and observation modality.
  - Evidence: [b00032-4febf443a4] “Qwen, Claude and GPT-4o share 300 tasks; adding Llama 3.3-70B leaves 206 common tasks”; [b00032-4febf443a4] “Llama uses text observations, whereas the other released configurations use vision.”

### Baselines

- Direct paired sampling, corresponding to a fixed adjustment weight of zero.
  - Evidence: [b00070-576a50247e] “The baselines use fixed weights: β=0 for direct paired sampling”
- Equal-weight correction, corresponding to a fixed adjustment weight of one.
  - Evidence: [b00070-576a50247e] “β=1 for equal-weight correction.”
- Separate binary error correction fitted per agent on development labels, used to test whether individually improved scores improve the target difference.
  - Evidence: [b00061-f2476d20c7] “binary error correction fitted separately for each agent on development labels”

### Metrics

- Agent endorsement rates, the lead defined as Claude’s rate minus Qwen’s rate, and the rule effect defined as prediction lead minus certification lead.
  - Evidence: [b00027-045bf552bd] “We report Claude’s lead as its rate minus Qwen’s rate, and the rule effect as the prediction lead minus the certification lead.”
- Mean squared error of the estimated reference difference, counting variance and squared bias.
  - Evidence: [b00074-f1e6549043] “mean squared error (MSE) counts both variance and squared bias.”
- Frequency with which approximate intervals identify the reference leader, interval coverage, and wrong-direction declarations.
  - Evidence: [b00076-148cff15d6] “Exact decision frequencies, wrong-direction declarations and coverage are reported together in Supplement V.”

### Ablations

- Final versus expanded screenshot views test sensitivity to adding earlier visual context.
  - Evidence: [b00024-ca20fc2664] “The final view includes the terminal screenshot; the expanded view adds up to two earlier screenshots.”
- A fresh wording control tests whether the main rule effect is specific to one prompt phrasing.
  - Evidence: [b00036-20267907e6] “A fresh wording control also retains the Astra/final reduction under a rewrite of the instructions”
- Three-state judgment separates supported failure from unresolved completion, with fresh prediction and binary-certification controls in the same batch.
  - Evidence: [b00031-bd3ab11104] “a three-state judge distinguishes supported success, supported failure and unresolved completion”; [b00031-bd3ab11104] “Fresh prediction and binary-certification controls use Astra/final in the same batch.”
- Source interventions include re-presentation and partial-source controls to distinguish a task-relevant relation from repeated existing information.
  - Evidence: [b00048-8214a8ff39] “Re-presentation and partial-source controls test whether the relevant relation changes the judgment beyond repeating existing information.”
- Estimator controls include fixed-weight, development-fit, and label-splitting variants.
  - Evidence: [b00071-9028d9e270] “The supplement retains fixed-weight, development-fit and label-splitting controls.”

### Negative results

- Rule effects are not uniform: Sonnet on final views and Kimi leave greater uncertainty, and some pairwise absolute gaps increase.
  - Evidence: [b00036-20267907e6] “Sonnet/final and Kimi leave more uncertainty about the change.”; [b00043-4c42e815b4] “a few pairwise absolute gaps increase.”
- Adding relevant relations does not guarantee correct judge use; supplementary cases retain object and time confusion.
  - Evidence: [b00056-cd34bf6457] “Supplying the relation also does not ensure that every judge will use it correctly.”; [b00056-cd34bf6457] “persistent object/time confusion.”
- Fitted regression is not uniformly best: equal weighting slightly outperforms it in two Astra certification settings.
  - Evidence: [b00075-e4edad252a] “Equal weighting slightly outperforms regression in the two Astra certification settings.”


## Limitations

- External validity is restricted to fixed released executions and declared cohorts; new tasks, interfaces, or judge versions may change both rule sensitivity and estimator performance.
  - Evidence: [b00084-e4b3643d73] “New tasks, execution interfaces or judge versions may change these results.”
- Source interventions establish local causal effects for particular evidence relations rather than population-level effects over all web tasks.
  - Evidence: [b00084-e4b3643d73] “the source interventions establish local effects of particular evidence relations.”
- The main source census could recover relevant relations for only part of the executions contributing to the observed rule change.
  - Evidence: [b00047-1b6c4837fb] “Relevant relations could be located for 52 of the 59 executions”
- The human and functional references encode different completion targets and yield substantially different gaps, so results cannot be interpreted independently of the selected reference.
  - Evidence: [b00059-654e61f695] “They imply substantially different Claude–Qwen leads: 10.67 points for the human reference and 0.67 for the functional reference.”
- The estimator evaluation reuses a known fixed-cohort reference to measure error; it quantifies repeated-sampling risk within that cohort, not deployment-time distribution shift.
  - Evidence: [b00074-f1e6549043] “the known full-cohort reference is used to measure its error.”; [b00084-e4b3643d73] “The estimation results measure sampling risk within the declared cohorts and references.”
- Full-cohort judge outputs are an additional acquisition cost beyond the sampled reference labels.
  - Evidence: [b00082-500f96d316] “acquiring the full set of judge outputs is a separate cost.”

## Reproducibility

**Status:** partial

The main text supports conceptual reconstruction and identifies most experimental components, but independent numerical reproduction is not possible from the supplied material alone. The referenced supplement appears essential for exact prompts, configurations, controls, numerical results, and runnable estimation code; because it is absent here, reproducibility is partial rather than strong.

**Available artifacts**

- The paper identifies a fixed AgentRewardBench release and names execution agents, judges, task cohorts, views, repetitions, reference definitions, estimator formula, sampling design, and principal controls.
- The text states that Supplement S.6 contains a runnable estimator using reference labels only for sampled pairs.
- The paper points to a model-configuration record and supplementary sections containing prompts, sampling settings, comparison matrices, source controls, calibration results, and interval procedures.

**Missing pieces**

- The supplied document blocks do not include the supplement, runnable estimator, full prompts, exact model settings, sampling settings, missing-output sensitivities, complete numerical matrices, or full source-intervention results.
- No code repository, executable environment specification, random seeds, raw judge outputs, sampled reference labels, or archived evidence package is supplied in the provided metadata and blocks.
- The exact fixed AgentRewardBench release identifier and data retrieval procedure are not stated in the supplied main-text blocks.

## AIDB assessment

- Novelty: The paper’s distinctive contribution is to treat the reported difference between agents—not only individual scores or rankings—as the primary estimand. It connects decision-rule sensitivity, task-checkable evidence relations, error cancellation under calibration, and paired prediction-assisted estimation in one evaluation framework.
- Usefulness: High for researchers comparing web agents. The work gives actionable reporting guidance, exposes a consequential validity threat in judge-based leaderboards, and offers a label-efficient estimator with controlled repeated-sampling evidence. Adoption should retain the paper’s reference-target discipline and interval checks rather than treating regression as an automatic correction.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the evaluation principles and paired-gap workflow: define the outcome target, preserve task-relevant evidence links, report both agent rates and their gap, separate unresolved cases, and estimate the paired difference directly. Confidence is moderated by local source interventions, heterogeneous judge effects, reference dependence, and the absence of supplementary artifacts in the supplied record.

## Uncertainties

- **It is unclear how often missing task-object-observation relations affect representative web-agent evaluations rather than the selected disputed cases.** — The source interventions are compelling diagnostics, but their prevalence determines whether record redesign should be a universal priority or a targeted audit procedure.
  - Evidence: [b00084-e4b3643d73] “the source interventions establish local effects of particular evidence relations.”
- **The stability of the fitted regression advantage under new cohorts, substantially different label budgets, or newer judges is unresolved.** — The estimator’s practical value depends on the paired judge-reference association persisting beyond the fixed cohorts used for repeated sampling.
  - Evidence: [b00084-e4b3643d73] “New tasks, execution interfaces or judge versions may change these results.”
- **The appropriate reference is application-dependent because expert assessments and functional rewards represent different completion criteria.** — A precise estimator of the wrong reference gap would not support the intended improvement claim.
  - Evidence: [b00059-654e61f695] “A researcher must therefore choose the completion criterion that matches the intended claim”

## Open questions

- How prevalent are missing task-relevant relations across unselected tasks, benchmarks, and execution interfaces?
- Does paired regression retain its MSE and interval-resolution gains under prospective task distributions and newly released judges?
- How should label budgets be chosen when the cost of full-cohort judge calls is included alongside reference-label cost?
- Can record schemas automatically preserve provenance links among requirements, interface objects, actions, and outcomes without exposing irrelevant context that distracts judges?
- Which reference target best predicts downstream utility when expert completion judgments and functional rewards disagree?

## Proposed AIDB experiments

- **Hypothesis:** Prospectively preserving explicit requirement–object–action–outcome links reduces rule-dependent gap variation and unresolved judgments on newly collected web-agent executions.
  - Baseline: The same executions evaluated from the conventional saved trace and screenshots without structured provenance links.
  - Primary metric: Absolute change in each paired agent gap between likely-outcome prediction and evidence-supported certification, reported with the unresolved-judgment rate.
  - Stop condition: Stop after the preregistered task cohort is complete; reject the hypothesis if structured links do not reduce the absolute cross-rule gap change without increasing wrong endorsements against blinded reference labels.
- **Hypothesis:** Same-label paired regression maintains lower estimation error than direct paired sampling under prospective cohorts and multiple label budgets.
  - Baseline: Direct paired sampling at each identical paired-label budget, with equal-weight correction as a secondary baseline.
  - Primary metric: Mean squared error of the estimated reference gap over repeated prospective cohorts, accompanied by interval coverage and wrong-direction declarations.
  - Stop condition: Stop at the preregistered number of cohorts; do not recommend regression if its MSE is not lower than direct sampling or if interval coverage falls outside the prespecified tolerance.
- **Hypothesis:** Choosing a reference criterion aligned with downstream task utility produces more decision-relevant agent comparisons than either expert labels or functional rewards alone.
  - Baseline: Agent selection using the expert-assessment gap alone and, separately, the functional-reward gap alone.
  - Primary metric: Out-of-sample downstream utility difference achieved by selecting the agent favored under each reference definition.
  - Stop condition: Stop after the preregistered deployment-task sample; conclude no demonstrated benefit if the aligned reference fails to improve downstream utility over both baselines.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:33:13.802602+00:00`
- Document SHA-256: `4ccca9d98f556e0a7f152b511cdb5da4c2c8080f12b2d41ed1fb3222e5ee48e0`
- Metadata SHA-256: `1a13630266f594ba2023e50d51e4db010fca134ec5cd74a466595d7769d5d93a`
- Blocks: 101
- Deterministic repair attempts: 1
