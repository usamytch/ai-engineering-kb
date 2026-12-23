# Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents

## Executive summary

The paper introduces a benchmark and evidence-flow profiler for measuring how factual conflict evidence moves through delegated document-review workflows [b00003-61f440cd16: "We introduce a benchmark and evidence-flow profiler for studying multi-agent memory inconsistency through controlled factual conflicts in Harvey LAB document-review tasks."]. Its central finding is that mandatory delegation improves collective retrieval but can reduce final conflict detection because evidence is lost or fragmented during worker-to-lead handoffs. The strongest practical implication is that reporting protocols, overlapping access, and provenance-aware synthesis deserve direct evaluation.

## Problem

**Statement.** The paper studies whether evidence needed to detect a factual conflict remains available when a lead agent delegates document inspection to workers with separate contexts. It distinguishes evidence coverage from semantic conflict detection rather than treating retrieval as sufficient evidence of success.

**Why it matters.** Delegation can increase exploration while distributing task-relevant facts across contexts, messages, and artifacts. A system may therefore retrieve both conflicting claims without presenting them jointly to the lead or final report.

**Scope.** The study is limited to controlled numerical conflicts injected into Harvey LAB due-diligence document-review tasks, comparing single-agent execution with discretionary and mandatory delegation across the evaluated model and run settings.

## Method

The authors edit document collections to plant paired numerical conflicts, run three delegation policies, capture execution traces and artifacts, and measure whether both conflict endpoints survive successive evidence stages and whether a judge marks the conflict as detected.

### Key components

- Controlled conflict injection replaces selected appearances of a recurring numerical value while retaining the original value elsewhere.
- The policies are None, Optional, and Required; Required partitions source inspection among workers and restricts the lead from reading source documents.
- The profiler tracks Source Reads, Worker Reports, Lead Evidence, and Final Report using captured model traffic, SDK events, tool outputs, traces, and report artifacts.
- Pair Recall measures whether both endpoints of a planted conflict are present at a stage; Judge Pass measures whether the report identifies and correctly treats the discrepancy.
- Same and Split provenance distinguish cases where one individual supplies both endpoints from cases where the endpoints are supplied only through a contributors’ union.

### Assumptions

- A planted numerical discrepancy is an adequate operationalization of factual conflict detection for this benchmark.
- The endpoint matcher and equivalence rules identify the relevant claims reliably enough for stage-wise evidence accounting.
- The model-based judge’s two required criteria provide a usable measure of semantic conflict detection.
- Comparisons under common generation allowances are informative despite policy-specific workflow differences and the stated budget/checkpoint limitations.

## Main claims

- **The paper’s primary conceptual claim is that multi-agent memory inconsistency is a coordination problem in which evidence may be retrieved locally but fail to remain available for a joint conclusion.**
  - Evidence: [b00007-8caa61dfed] “under delegation, task information is distributed across agents’ contexts, messages, and shared artifacts, creating a coordination challenge”; [b00007-8caa61dfed] “a worker can accurately summarize its assigned documents yet omit a claim needed to detect a conflict with another worker’s findings.”
- **The benchmark explicitly separates evidence coverage from semantic conflict detection across the delegation policies.**
  - Evidence: [b00011-60c0d99012] “Pair Recall measures evidence coverage separately from semantic conflict detection under the three delegation policies.”
- **The authors identify the worker-to-lead handoff as the main measured evidence-preservation failure point under mandatory delegation.**
  - Evidence: [b00009-500a05bc3d] “Tracing the conflicting claims leads to the largest drop in evidence preservation at the worker-to-lead handoff.”; [b00013-78d1fb9164] “The largest measured loss occurs at the worker-to-lead handoff, where workers omit claims.”
- **The paper claims that evidence distribution changes the relative outcome of mandatory delegation: it helps when one worker supplies both claims and hurts when claims are split across workers.**
  - Evidence: [b00015-927348d760] “Required detects more conflicts than None on identical cases when one worker reads both claims (34.2% versus 22.5%), but fewer when the claims are split across workers (10.0% versus 18.9%).”

## Results

- **Pooled mandatory delegation increased source-stage retrieval of complete conflict pairs relative to single-agent execution, while final conflict detection decreased; discretionary delegation had the highest pooled detection rate.**
  - Context: This is the paper’s main controlled comparison under comparable generation spending.
  - Evidence: [b00065-579afe43bb] “Required increases Source Reads Pair Recall to 68.7%, compared with 50.2% under None, but Judge Pass falls from 16.2% to 13.2%”; [b00065-579afe43bb] “Optional reaches 62.8% Source Pair Recall and 24.2% detection.”
- **The largest cumulative evidence loss under mandatory delegation occurred before or at the worker-to-lead handoff: source-stage pair recall was much higher than worker-report and lead-evidence pair recall.**
  - Context: The stage-wise result directly supports the proposed bottleneck rather than attributing the entire loss to final report writing.
  - Evidence: [b00009-500a05bc3d] “Under Required, Pair Recall falls from 68.7% at Source Reads to 24.4% at Lead Evidence.”; [b00068-47a59bf689] “Source Reads contain both claims in 301 cases (68.7%), compared with 107 (24.4%) at Worker Reports and Lead Evidence.”; [b00068-47a59bf689] “Of the 301 pairs present at Source Reads, 106 also appear in Worker Reports (35.2%).”
- **In matched Source Reads cohorts, mandatory delegation outperformed single-agent execution when one worker supplied both claims, but underperformed when the claims were split across workers.**
  - Context: The comparison uses identical model, run, task, and conflict instances grouped by the evidence distribution observed under Required.
  - Evidence: [b00071-aa4b518ce1] “Required achieves Judge Pass on 38/111 observations (34.2%) in the Source Reads Same group, compared with 25/111 (22.5%) under None.”; [b00071-aa4b518ce1] “In the Split group, it detects 19/190 (10.0%), compared with 36/190 (18.9%).”
- **The direction was unchanged when cohorts were conditioned on Lead Evidence: cases with a single contributor had higher detection than split-contributor cases under mandatory delegation, while the split comparison favored single-agent execution.**
  - Context: This supports provenance as a relevant factor even after both claims are represented in lead evidence according to the paper’s grouping.
  - Evidence: [b00071-aa4b518ce1] “Conditioning on Lead Evidence gives the same direction: 72.2% versus 33.3% for Same, and 17.1% versus 28.6% for Split.”
- **The paper reports model-dependent discretionary delegation and worker contribution. Haiku delegated in every execution, while the two GPT models delegated in fewer executions; under Optional, the GPT models’ worker reports had very low pair recall.**
  - Context: These observations motivate the use of mandatory delegation for comparing delegated execution independently of delegation choice.
  - Evidence: [b00062-0fc0126d83] “Under Optional, Haiku creates workers in all 22 executions, whereas GPT-5.6 does so in 9/22 and GPT-6 in 10/22”; [b00062-0fc0126d83] “both GPT models’ Worker Reports achieve Pair Recall of only 0.7% (1/146) under Optional”; [b00062-0fc0126d83] “Haiku’s workers achieve 37.0% under Optional and 30.8% under Required.”

## Experimental evaluation

### Datasets

- Harvey LAB due-diligence document-review tasks with controlled numerical conflict injections.
  - Evidence: [b00036-614e354a6a] “We build on 11 Harvey LAB due-diligence tasks”; [b00037-6389d724d9] “Five to seven conflicts appear per task, totaling 73”

### Baselines

- None: one agent inspects documents and writes the report.
  - Evidence: [b00040-7990f5ebdb] “Under None, one agent inspects documents and writes the report.”
- Optional: the lead may inspect sources, create workers, and assign overlapping reviews.
  - Evidence: [b00040-7990f5ebdb] “Under Optional, the lead may inspect sources itself, create workers, and assign overlapping reviews.”
- Required: workers inspect assigned partitions while the lead coordinates without reading source documents.
  - Evidence: [b00040-7990f5ebdb] “Under Required, workers inspect assigned document partitions while the lead coordinates and synthesizes their findings without reading source documents.”

### Metrics

- Pair Recall, measured at Source Reads, Worker Reports, Lead Evidence, and Final Report, requires both endpoints of a planted conflict.
  - Evidence: [b00051-c66144d6d4] “A conflict earns pair credit when both endpoints are present”; [b00044-b4a7ca9ba8] “We follow four measurement stages. Source Reads captures endpoints visible in source-tool outputs; Worker Reports captures outgoing worker messages and completion reports”; [b00044-b4a7ca9ba8] “Lead Evidence combines incoming evidence with the lead’s permitted source reads. Final Report contains endpoints in the selected, graded deliverable.”
- Judge Pass is a report-level semantic measure requiring discrepancy identification and accurate quantitative treatment.
  - Evidence: [b00053-cc50ff8d4d] “Judge Pass requires both criteria, including an explicit flag for the specified conflict; its rate measures conflict detection.”

### Ablations

- —

### Negative results

- More source-stage retrieval under Required did not translate into better final conflict detection than None.
  - Evidence: [b00065-579afe43bb] “Collecting more evidence at the source stage therefore does not guarantee higher conflict detection in the final report.”
- Split evidence was a negative condition for Required relative to None in matched comparisons.
  - Evidence: [b00071-aa4b518ce1] “In the Split group, it detects 19/190 (10.0%), compared with 36/190 (18.9%).”


## Limitations

- External validity is limited by the narrow task and conflict design: the evidence uses Harvey LAB tasks, planted numerical conflicts, and only two runs per model. The paper explicitly calls for broader domains, non-numerical conflicts, and more repetitions.
  - Evidence: [b00077-7a43091556] “Our evidence comes from 11 Harvey LAB tasks with planted numerical conflicts and two runs per model.”; [b00077-7a43091556] “Broader document domains, non-numerical conflicts, and more repetitions would test how widely the observed patterns hold”
- The profiler records cumulative evidence presence but does not trace the point at which both claims first become jointly available.
  - Evidence: [b00077-7a43091556] “The profiler measures cumulative evidence presence; tracing when both claims become jointly available would extend this analysis.”
- The semantic grading and endpoint matching may contain labeling errors: manual inspection found saved Judge Pass labels that credited neighboring comparisons.
  - Evidence: [b00077-7a43091556] “Manual inspection identified three saved Judge Pass labels that credited neighboring comparisons rather than the planted conflict”
- The Required condition combines several interventions, and the matched groups reflect observed retrieval and reporting choices, limiting causal separation of evidence distribution from retrieval difficulty.
  - Evidence: [b00078-1795531387] “Required combines mandatory delegation, partitioned source assignments, and restricted lead access”; [b00078-1795531387] “The matched groups also reflect agents’ observed retrieval and reporting choices.”
- Budget calibration and at least one checkpoint-selection procedure were not fully prospective.
  - Evidence: [b00078-1795531387] “Budgets were calibrated from observed spending, and GPT-5.6 Required checkpoints were selected retrospectively”

## Reproducibility

**Status:** partial

The methodology is specified at a useful conceptual and measurement level, and the paper reports task, model, policy, and observation counts. Reproduction remains partial because implementation artifacts, raw data, exact prompts/configurations, and complete prospective checkpoint rules are not stated in the supplied material.

**Available artifacts**

- The supplied blocks describe a benchmark construction procedure, delegation policies, an evidence-flow profiler, endpoint matching, and grading criteria.

**Missing pieces**

- No source code, injected-document package, task-level data, raw traces, judge prompts, or executable evaluation scripts are stated in the supplied blocks.
- The supplied blocks do not state a public artifact URL or a complete configuration sufficient to reproduce every run and checkpoint choice.
- The supplied material does not provide uncertainty estimates accounting for repeated conflicts clustered within tasks.

## AIDB assessment

- Novelty: The paper offers a focused decomposition of delegated-agent failure into retrieval coverage, handoff preservation, provenance distribution, and semantic conflict detection. The evidence-flow profiler and Same/Split analysis provide a useful lens for diagnosing where apparent retrieval gains disappear.
- Usefulness: High for researchers and system designers evaluating multi-agent document analysis, especially where cross-document consistency matters. The paper suggests concrete intervention points at worker reporting and lead synthesis, but the narrow benchmark limits direct claims about broader agent workloads.
- Confidence: medium
- Recommended action: read
- Rationale: The central pattern is supported by multiple stage-wise and matched comparisons, including a strong contrast between source retrieval and final detection. Confidence is moderated by the limited task domain, small repetition count, combined interventions in Required, model-dependent delegation behavior, judge-label errors, and incomplete reproducibility artifacts.

## Uncertainties

- **It is unresolved how much of the Required-versus-None difference is caused by evidence distribution itself versus partitioned retrieval difficulty, restricted lead access, or mandatory delegation.** — Without isolating these factors, the observed handoff and provenance effects cannot be cleanly interpreted as causal effects of distribution.
  - Evidence: [b00078-1795531387] “Supplying identical evidence while varying which agents receive it would help separate the effect of distribution from retrieval difficulty.”
- **The timing of joint availability is not identified by the cumulative stage measures.** — A pair may become jointly available temporarily, late, or only through reconstruction; these pathways could imply different fixes.
  - Evidence: [b00077-7a43091556] “tracing when both claims become jointly available would extend this analysis.”
- **The generality of the pattern beyond planted numerical conflicts and Harvey LAB tasks is unknown.** — Real document-review conflicts may be qualitative, implicit, or distributed across more heterogeneous sources.
  - Evidence: [b00077-7a43091556] “Broader document domains, non-numerical conflicts, and more repetitions would test how widely the observed patterns hold”

## Open questions

- Does preserving paired claims in worker handoffs improve Judge Pass without materially increasing generation spending?
- Which reporting format best preserves both endpoints and their provenance: structured claims, verbatim excerpts, full traces, or targeted conflict packets?
- Do the same retrieval-to-detection tradeoffs appear for non-numerical contradictions and domains outside Harvey LAB?
- How do overlap, lead source access, and worker count independently affect evidence preservation and conflict detection?
- Can online monitoring of Pair Recall predict downstream conflict-detection failures before final report generation?

## Proposed AIDB experiments

- **Hypothesis:** A structured handoff containing both conflict endpoints, source identifiers, and provenance will increase conflict detection in split-evidence cases without requiring the lead to reread all source documents.
  - Baseline: Required with the paper’s existing worker reports and lead synthesis.
  - Primary metric: Judge Pass on matched Split cases, with Worker Reports and Lead Evidence Pair Recall as secondary metrics.
  - Stop condition: Stop if the structured handoff does not improve Split Judge Pass over the baseline after a preregistered number of task-level repetitions, or if generation spending exceeds the baseline by a predefined tolerance.
- **Hypothesis:** Holding retrieved evidence constant while varying whether both claims are delivered to one worker or split across workers will isolate a causal provenance effect on conflict detection.
  - Baseline: Single-agent execution and Required under the same supplied evidence, model, task, and conflict instances.
  - Primary metric: Judge Pass conditioned on identical evidence, comparing Same and Split assignments.
  - Stop condition: Stop if assignment cannot be randomized while preserving identical evidence, or if the resulting groups are too small for a predeclared task-clustered uncertainty estimate.
- **Hypothesis:** Allowing controlled overlap between worker source partitions and limited lead source inspection will recover the detection advantage of Optional while retaining measurable delegation benefits.
  - Baseline: None, Optional, and strictly partitioned Required.
  - Primary metric: Judge Pass at fixed generation spending, jointly reported with Source Reads and Lead Evidence Pair Recall.
  - Stop condition: Stop if overlap or lead inspection increases spending beyond the fixed budget tolerance without improving Judge Pass relative to Required, or if retrieval coverage rises while detection remains unchanged across preregistered repetitions.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:38.824047+00:00`
- Document SHA-256: `ed701977f4297d2c4f953851e86d70768807eb67e30178c1c57987935e9b66d8`
- Metadata SHA-256: `64bbe6a42a0c7fada5a0d80a076413e7e48305b539bd556e58b1b4fcbd4a119d`
- Blocks: 147
- Deterministic repair attempts: 0
