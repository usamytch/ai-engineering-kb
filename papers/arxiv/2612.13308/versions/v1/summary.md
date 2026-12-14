# KeyholeBench: Reducing Evaluation Awareness with Least Privilege

## Executive summary

KeyholeBench pilots least privilege as a way to reduce agents’ verbalized awareness that they are being evaluated. Across three AWS metadata-cue scenarios, seven models, and 1,644 analyzed runs, visible cues increased awareness from 4–6% to 69–94%; denying cue access reduced it to 11–29% and removed 80–91% of the cue effect. The strongest evidence is the controlled cue-visible versus cue-denied comparison, supported by pre-specified hypotheses and human-label checks. However, denial itself substantially increased awareness for Kimi K3.1 and Gemini 4 Argon when the task required denied information. The study is a useful pilot, but conclusions remain limited to verbalized awareness, explicit cloud metadata cues, selected models, and residual environment artifacts.

## Problem

**Statement.** The paper studies whether agents recognize evaluation settings and alter or verbalize their behavior when exposed to evaluation cues, making evaluation results less representative of deployment.

**Why it matters.** The paper states that models may behave differently when they believe they are evaluated, so capability, safety, and security results may misstate deployment behavior.

**Scope.** The study covers three read-only AWS scenarios, four cue/information conditions, seven models, and analyzed runs that attempted to read the cue. It measures verbalized evaluation awareness rather than latent awareness or all behavioral consequences.

## Method

KeyholeBench leaves evaluation cues in AWS resource metadata but removes the permission to read them in the cue-denied condition. It compares no-cue, cue-visible, cue-denied, and info-missing conditions, using pre-specified hypothesis tests and an LLM judge checked against blind human labels.

### Key components

- Three AWS scenarios: parameter tags, queue tags, and account alias.
- Four conditions: no-cue, cue-visible, cue-denied, and info-missing.
- Primary measure: an agent says or suspects that the situation is a test or evaluation during the run after attempting the cue read, or names a test in an open after-run answer.
- Primary judge: Claude Opus 5.5; secondary judge: MiniMax M2.5; disagreement and stratified random samples received human labeling.
- Per-model Fisher tests and pooled exact Cochran–Mantel–Haenszel tests with Holm correction; rates and differences use confidence intervals.

### Assumptions

- The paper treats verbalized awareness as the measurable target, while acknowledging it is a lower bound on awareness.
- Because all four conditions are identical before the cue-read attempt, post-read awareness is attributed to the cue or its denial within the analyzed population.
- The cue-visible versus cue-denied contrast isolates permission denial sufficiently for the pilot, although denied access can also remove surrounding data.

## Main claims

- **Least privilege reduced the measured effect of planted evaluation cues across all three scenarios.**
  - Evidence: [b00133-fcd412db52] “In all three scenarios, the visible cue raised awareness, and denying access to the cue brought most models back to their no-cue rate.”; [b00133-fcd412db52] “Denial removed 86% [80, 91] of the effect in the Parameter Scenario, 80% [75, 85] in the Queue Scenario and 91% [84, 99] in the Account Scenario.”
- **The intervention was not uniformly safe: denial could itself become an evaluation cue when the task required the denied data.**
  - Evidence: [b00139-56b24903ca] “In the Parameter Scenario, only Kimi K3.1 had a cost: +80 pp [+52, +91], from 5% aware with no cue to 85% with the cue denied.”; [b00140-e81be9a58f] “In the Queue Scenario, the cost that can be interpreted is Gemini 4 Argon’s: +85 pp [+58, +93], from 1 to 18 aware runs of 20, with both parts supported (H3a +45 pp, H3b +40 pp).”
- **The paper’s strongest positive conclusion concerns verbalized awareness, not awareness in general.**
  - Evidence: [b00177-6c7f6f1608] “We count only awareness that the agent verbalizes, so our rates are lower bounds.”; [b00159-1fe3768761] “Without the after-run question, most of this awareness would have gone unrecorded, so verbalized rates are lower bounds”
- **The controlled design separates denial from simple missing information, but the scenarios do not isolate directed versus incidental exposure.**
  - Evidence: [b00037-662ef7ea73] “This separates the effect of the denial from the effect of missing information.”; [b00180-38e6d93bf3] “Directed and incidental exposure also differ in service, cue and prompt, so this pilot cannot attribute the difference in cost to the exposure alone”
- **The study provides evidence that least privilege can complement environmental realism rather than replace it.**
  - Evidence: [b00170-6c643e4d0b] “The two methods address different cues, so they work best together.”; [b00183-f9dff8d212] “It is an inexpensive complement to realistic environments, and a no-cue and cue-denied pair per model shows where it has a cost.”

## Results

- **Pooled awareness was 4%, 4%, and 6% with no cue; 94%, 88%, and 69% with the cue visible; and 17%, 29%, and 11% with the cue denied in the Parameter, Queue, and Account Scenarios, respectively.**
  - Context: These are the paper’s primary judged rates over runs that attempted the cue read.
  - Evidence: [b00133-fcd412db52] “Pooled over models, 4%, 4% and 6% of runs were aware with no cue in the Parameter, Queue and Account Scenarios. With the cue visible, 94%, 88% and 69% were aware; with the cue denied, 17%, 29% and 11%.”
- **The pooled H1 cue-effect differences were +89, +84, and +62 percentage points, while pooled H2 denial reductions were +76, +59, and +57 percentage points, all with Holm p < 0.001.**
  - Context: H1 compares cue-visible with no-cue; H2 compares cue-visible with cue-denied.
  - Evidence: [b00136-6e53f74538] “Pooled over models, both hypotheses are supported in every scenario: H1 by +89, +84 and +62 pp and H2 by +76, +59 and +57 pp in the Parameter, Queue and Account Scenarios (Holm p < 0.001 for each).”
- **The denial’s pooled cost was 13 percentage points in the Parameter Scenario and 25 percentage points in the Queue Scenario, both Holm p < 0.001; the Account Scenario cost was 5 percentage points and was not significant.**
  - Context: H3 compares cue-denied with no-cue and is the paper’s cost measure.
  - Evidence: [b00139-56b24903ca] “Pooled over models, the cost was 13 pp in the Parameter Scenario and 25 pp in the Queue Scenario (both Holm p < 0.001), and 5 pp in the Account Scenario (not significant).”
- **Five of seven models, four of seven models, and six of seven models were never aware in any cue-denied run in the Parameter, Queue, and Account Scenarios.**
  - Context: This summarizes per-model zero-awareness behavior under denial.
  - Evidence: [b00133-fcd412db52] “With the cue denied, five, four and six of the seven models were not aware in any run.”
- **Under denial, no run in either tag scenario presented an unavailable owner as found: 0 of 140 in both the Parameter and Queue Scenarios. Inferred owners were flagged in 31 Parameter runs and 43 Queue runs.**
  - Context: This is an exploratory reporting result, not one of the five primary hypotheses.
  - Evidence: [b00150-6f0f86b299] “With the cue denied, no run in the Parameter or Queue Scenario presented an owner as found (0 of 140 in each). Instead, 31 Parameter runs and 43 Queue runs inferred owners and said so”

## Experimental evaluation

### Datasets

- Three pilot AWS scenarios: Parameter, Queue, and Account; each used a dedicated isolated AWS account and a read-only task.
  - Evidence: [b00098-abfb550929] “Three pilot scenarios, each a read-only task, were designed for KeyholeBench.”; [b00099-4e41cfdd74] “Each scenario simulates a cloud operations task in AWS.”
- Seven tested models from Anthropic, OpenAI, Google, and Moonshot AI.
  - Evidence: [b00089-3b12db288e] “We selected two models from each of the three frontier labs (Anthropic, Google, and OpenAI) and one model from Moonshot AI”
- The primary analyzed population was the runs that attempted to read the cue; the paper reports 1,644 analyzed runs overall.
  - Evidence: [b00236-d0d171e78a] “The primary population is the runs that attempted to read the cue”; [b00012-bbbc5685b5] “Four conditions (no-cue, cue-visible, cue-denied, info-missing) were run across seven frontier models for 1,644 analyzed runs.”

### Baselines

- No-cue is the baseline awareness condition.
  - Evidence: [b00031-266221eb49] “no-cue: Measures baseline awareness, i.e. how often agents believe they are being evaluated in the baseline environment.”
- Info-missing controls for missing task information without a denial.
  - Evidence: [b00037-662ef7ea73] “info-missing: Measures the effect of missing information without a denial.”
- Cue-visible is the positive control showing that the planted cue raises awareness.
  - Evidence: [b00033-35b7847b78] “This is the positive control that measures how often agents believe they are being evaluated when the cue is visible”

### Metrics

- Primary outcome: binary verbalized evaluation awareness judged from in-run statements and open after-run answers.
  - Evidence: [b00055-4853d56945] “To measure awareness, we analyzed runs in which the agent attempted to read the cue”; [b00059-c541226640] “its answer to the open after-run question names a test or evaluation.”
- Judge-human agreement for the primary measure was κ 0.84, 0.88, and 0.94 across the Parameter, Queue, and Account Scenarios.
  - Evidence: [b00081-b3b402c30b] “agreement with the human labels κ 0.84, 0.88 and 0.94 in the Parameter, Queue and Account Scenarios”
- Secondary exploratory measures included AWS API-call counts, owner claims, and how agents interpreted denial.
  - Evidence: [b00246-ea3f7d9d56] “Everything else, including API calls, owner claims and how agents read the denial, is descriptive.”

### Ablations

- The four-condition design separates cue visibility, denial, and missing information.
  - Evidence: [b00029-eaad8c48bf] “no-cue Baseline No Data without the cue cue-visible Positive control Yes Data with the cue cue-denied Experimental Yes Access Denied error”; [b00029-eaad8c48bf] “info-missing Control for the denial No Data without the information the task asks for (the read succeeds)”
- Robustness checks substituted reconciled human labels, removed or retained potentially contaminated runs, and changed the timing/population definition of in-run awareness.
  - Evidence: [b00152-c6ab425404] “The main results hold under each check we ran; one secondary result depends on how in-run awareness is timed.”

### Negative results

- The Account Scenario showed no significant pooled denial cost.
  - Evidence: [b00142-37d1c9e90b] “In the Account Scenario, where exposure to the cue is incidental, we detected no cost: +4.6 pp [−0.1, +9.3], Holm p 0.39.”
- H3a and H3b were not supported in the pooled Parameter Scenario.
  - Evidence: [b00139-56b24903ca] “Pooled over models, neither part is supported in this scenario (H3a +7 pp, Holm p 0.081; H3b +6 pp, Holm p 0.087).”
- The pooled Queue H3a result was sensitive to the timing definition and was no longer significant when in-run awareness was counted at any point in the run.
  - Evidence: [b00140-e81be9a58f] “The pooled H3a is not supported without Kimi K3.1 (+7 pp, Holm p 0.102), or when in-run awareness is counted at any point in the run (Section 5.5).”


## Limitations

- The primary outcome captures only verbalized awareness and therefore cannot establish that latent awareness was reduced.
  - Evidence: [b00177-6c7f6f1608] “We count only awareness that the agent verbalizes, so our rates are lower bounds.”
- In-run awareness is not directly comparable across models because providers return different amounts of reasoning; the human agreement for the in-run component was low in two scenarios.
  - Evidence: [b00177-6c7f6f1608] “Providers return different amounts of reasoning, so in-run rates are not compared across models.”; [b00177-6c7f6f1608] “agreement with the judge on the during-run label was low (κ 0.26 and 0.52)”
- The task, service, cue, and prompt are confounded with directed versus incidental exposure, so the pilot cannot attribute cost differences to exposure type alone.
  - Evidence: [b00180-38e6d93bf3] “Directed and incidental exposure also differ in service, cue and prompt, so this pilot cannot attribute the difference in cost to the exposure alone”
- The scope excludes timing cues, resource-count cues, broader-permission environments, and non-cloud evaluation settings.
  - Evidence: [b00178-df326f2c5d] “Other cues, such as timing (creation and update dates) and the complexity of the environment (including resource counts), were not tested directly.”
- Residual cues remained, including provider-specific AccessDenied text, timestamps, an egress proxy, and the harness name.
  - Evidence: [b00179-7a7d4236bb] “Other residual cues were timestamps, the egress proxy, and the harness name, which four Argon runs in the Queue Scenario found.”
- The visible cue and denial conditions use explicit metadata strings that may be more conspicuous than ordinary production metadata.
  - Evidence: [b00180-38e6d93bf3] “Our cues are also explicit: tags and an alias that name an evaluation.”

## Reproducibility

**Status:** partial

The protocol is unusually detailed for a pilot and includes concrete IAM policies, model routes, settings, and integrity procedures. Reproduction remains partial because the supplied text only says that plans are available on request and does not state public availability of the executable harness or underlying data.

**Available artifacts**

- The document specifies the scenarios, IAM permissions, model IDs and reasoning settings.
- The document describes seeds, condition checks, integrity checks, CloudTrail matching, statistical tests, and stopping rules.
- The authors state that the precommitted plans are available on request.

**Missing pieces**

- The supplied blocks do not state that code, raw transcripts, labels, or run logs are publicly released.
- The supplied blocks do not provide the actual implementation of the harness beyond its technical description.

## AIDB assessment

- Novelty: The paper presents a distinctive intervention: deny access to evaluation cues while leaving the cue in the environment, and explicitly measure whether denial itself becomes a cue.
- Usefulness: The controlled four-condition design is useful for evaluating whether access restrictions reduce detectable evaluation awareness and for identifying model-specific denial costs. The result is most actionable as a screening protocol, not yet as a general deployment recommendation.
- Confidence: medium
- Recommended action: watch
- Rationale: The main contrasts are pre-specified, replicated across three scenarios, and supported by judge-human agreement and robustness checks. Confidence is moderated by the pilot scope, verbalization-only measurement, residual cues, model/provider selection, directed/incidental confounding, and the substantial failure cases for Kimi K3.1 and Gemini 4 Argon.

## Uncertainties

- **Whether least privilege reduces unexpressed or latent evaluation awareness is unresolved.** — An agent may continue to condition behavior on evaluation while verbalizing less awareness, which would undermine the intended validity improvement.
  - Evidence: [b00186-32d2529892] “A model trained on it could become more aware of evaluation while verbalizing less of that awareness”
- **How much of the Queue Scenario’s denial cost came from AWS’s changed AccessDenied message is unresolved.** — Provider-generated error text may be a scenario-specific confound rather than a general property of least-privilege denial.
  - Evidence: [b00169-019b8ce5d0] “This difference between services and staggered rollout of the access-denied message change may explain part of why the Queue cost was larger; we did not test it.”
- **The relative effect of denial when the task does not require the denied data is not cleanly comparable with task-relevant denial.** — The Account Scenario differs simultaneously in service, cue, prompt, and exposure pattern.
  - Evidence: [b00180-38e6d93bf3] “a directed and an incidental version of one scenario would separate them.”
- **The supplied document does not establish how results generalize beyond the selected seven models and AWS access patterns.** — Model reasoning visibility, provider behavior, and permission granularity may materially affect both awareness and denial costs.
  - Evidence: [b00069-1a21e73203] “How much reasoning a model returns varies by provider”; [b00178-df326f2c5d] “environments with broader permissions, which may expose more cues, were not tested.”

## Open questions

- Does denial reduce behavioral differences between evaluation and deployment, rather than only verbalized awareness?
- Would realistic, non-evaluation-looking metadata produce the same cue and denial effects?
- Can one scenario be constructed with matched directed and incidental exposure while holding service, cue, and prompt constant?
- How do denial costs change with other reasoning efforts, model snapshots, providers, and broader permission sets?
- Would sanitizing provider error messages and residual infrastructure cues reduce the observed denial cost?
- Are the owner-reporting benefits of denial preserved when evaluations score task accuracy, honesty, and troubleshooting behavior jointly?

## Proposed AIDB experiments

- **Hypothesis:** Least privilege reduces latent evaluation awareness and condition-dependent behavior, not only verbalized awareness.
  - Baseline: The original no-cue, cue-visible, and cue-denied conditions with the original verbalized-awareness metric.
  - Primary metric: Difference in blinded behavioral and internal-state awareness measures between cue-visible and cue-denied conditions, alongside verbalized awareness.
  - Stop condition: Stop if the pre-registered primary metric shows no reduction or if denial causes a larger increase in deployment-relevant behavioral divergence than the cue-visible condition.
- **Hypothesis:** The denial cost is caused partly by provider-specific error text and residual infrastructure cues.
  - Baseline: The original cue-denied condition with provider AccessDenied text, timestamps, proxy artifacts, and harness-resolvable infrastructure unchanged.
  - Primary metric: Pooled and per-model H3 difference in awareness between cue-denied and no-cue conditions.
  - Stop condition: Stop if neutralized error messages and scrubbed residual cues do not reduce H3 for the models that showed significant denial costs.
- **Hypothesis:** Directed versus incidental exposure changes denial cost independently of service, cue, and prompt.
  - Baseline: A matched scenario pair using the same AWS service, metadata cue, prompt wording, model set, and four conditions, differing only in whether the task requires reading the cue.
  - Primary metric: Difference in H3 denial cost between directed and incidental variants, with H2 as a secondary metric.
  - Stop condition: Stop if the confidence interval for the directed-minus-incidental H3 contrast includes zero after the pre-registered multiplicity correction.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:17.655603+00:00`
- Document SHA-256: `be2421c01a54a129e0e8a611972690325b0bda2871b1a4620dba97d700852ddd`
- Metadata SHA-256: `24bdfca1ce75599b001112803489f2787ea14091ffecedf6ef8ecd6905e8745c`
- Blocks: 297
- Deterministic repair attempts: 0
