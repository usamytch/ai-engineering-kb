# From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot

## Executive summary

This production A/B study compares a flow-based IKEA voicebot with an agentic rebuild across Australia, Italy, and Sweden. The agentic deployment is associated with substantially higher recorded containment, but the metric is an operational classification rather than validated customer resolution. It also produces more repeat contact, longer interactions, and slower backend responses. Per-turn model cost is lower, but the greater number of turns makes estimated conversation cost higher. Interpretation is limited because the systems differ in models, prompts, validation, and routing; assignment and deployment history were not fully verified; absolute baselines and production token usage are unavailable. The strongest conclusion is deployment-specific: containment improved, while resolution, causal attribution, and total service value remain unresolved.

## Problem

**Statement.** The paper asks whether an agentic design improves the operational performance of an LLM-based customer-support voicebot and at what cost. It compares a predefined flow with a system in which a language model selects tools during a turn.

**Why it matters.** Voice interactions are sensitive to silence, latency, abandonment, and repeated contact. A higher containment classification may not mean that the caller's problem was solved, so operational gains and customer outcomes must be separated.

**Scope.** The study concerns the text-transcript decision layer of an IKEA voicebot in Australia, Italy, and Sweden. Speech recognition and speech synthesis are excluded, and the comparison is between two complete deployed systems rather than an isolated agency intervention.

## Method

The authors conduct a live A/B comparison of a flow-based baseline and an agentic pipeline, then estimate model costs in a controlled replay using synthetic conversations and field turn mixes. Effects are reported only as relative changes under agentic assignment versus the flow-based baseline.

### Key components

- The flow-based system follows predefined steps, uses retrieval on topic turns, and applies controller and validation judges.
- The agentic system exposes the baseline steps as runtime-checked tools; a planner chooses tools, drafts replies, and proposes control outcomes.
- A validation judge checks toxicity and evidence support; rejected drafts return to the planner for repair or trigger recovery/handover.
- The field analysis uses call-level records and response logs; the cost analysis replays scripted conversations and weights unit costs by logged field turn mixes.
- Statistical analysis uses risk ratios, nominal 95% intervals, Wald tests, Holm–Bonferroni adjustments for specified families, paired date bootstrap checks, and leave-one-date-out re-estimation.

### Assumptions

- Calls are treated as independent, although repeated callers may violate this assumption.
- Containment is treated as the primary operational outcome, but its link to customer resolution is not validated.
- The cost analysis applies caching assumptions and public EU list prices; these are estimates rather than production invoices.
- Relative effects are interpreted without absolute baselines because the paper does not report them.

## Main claims

- **The comparison evaluates two complete systems, not agency in isolation, because the pipelines differ in prompts, validation, and language models.**
  - Evidence: [b00006-b0f9dd439a] “The two pipelines differ in more than agency: prompts, validation, and language models differ too.”
- **The agentic pipeline is bounded by an allowed tool set, runtime checks, and a fixed loop limit, and its replies pass through a validation gate.**
  - Evidence: [b00020-0fdb8925ec] “The planner is bounded: it may use only the tools that the runtime allows, and it may repeat its loop of tool calls only a fixed number of times.”; [b00020-0fdb8925ec] “Planner-generated replies reach the caller only after passing the judge gate”
- **Containment is an operational classification and is not equivalent to demonstrated customer resolution.**
  - Evidence: [b00030-3c696e5128] “Containment is therefore a strict classification, not a measure of resolution, and we have not validated its link to resolution.”
- **The paper's cost conclusion is driven by conversation length rather than a higher cost per agentic turn.**
  - Evidence: [b00060-717b300817] “The difference comes from conversations containing more turns, not from a more expensive turn.”

## Results

- **Recorded containment was +148% higher under agentic assignment, with a 95% interval of +127% to +171% and p<.001; the paper reports this as about 2.5 times the baseline rate.**
  - Context: This is the pooled evaluation-week primary result. The increase was reported in all three markets and remained similar under market standardization, paired bootstrap resampling, leave-one-day-out checks, the run-in week, and the full window.
  - Evidence: [b00047-7abdab970a] “The containment rate is +148% higher (95% interval +127% to +171%, p<.001), about 2.5 times the baseline rate.”; [b00047-7abdab970a] “The increase holds in every market (+129% AU, +147% IT, +184% SE) and after market standardization (+149%, p<.001).”
- **The agentic arm had +20% recorded 30-minute repeat contact, +11% early disconnect, and +40% IVR fallback; handover was −16%.**
  - Context: These are guardrail and secondary outcomes. A positive change means more such calls than under the baseline, and IVR fallback was not considered fully like-for-like across the arms.
  - Evidence: [b00049-b8ae74e369] “Handover −16% [−17%, −15%] <.001 30-min repeat contact +20% [+14%, +26%] <.001 Early disconnect +11% [+0.9%, +21%] .031 IVR fallback +40% [+13%, +73%] .004”; [b00052-5c208661c7] “IVR fallback is not a like-for-like guardrail”
- **Platform error and logged ERROR were each −68%, while the median bot interaction was +67% longer, median customer messages increased by +50%, and median backend response time increased by +110%; the 95th-percentile backend response increased by +169%.**
  - Context: The error changes have reported hypothesis-test results, but duration and response-time comparisons are descriptive medians or a percentile without intervals or tests. Backend response time excludes speech recognition and synthesis.
  - Evidence: [b00049-b8ae74e369] “Platform error −68% [−75%, −58%] <.001 Logged ERROR −68% [−73%, −64%] <.001 Call length and delay (no intervals) Median time with the bot +67% – Median customer messages +50% – Median backend response +110% – 95th-percentile backend response +169% –”; [b00051-82f826c069] “this is the time the backend takes to produce a reply, not the silence a caller hears”
- **An agentic turn cost about 40% less than a flow-based topic turn, but estimated model cost per conversation was +82% relative to the flow arm, or about 1.8 times as much.**
  - Context: The cost analysis uses the revised combined-judge design and combines replay-derived unit costs with the field turn mix. The cost comparison is not a hypothesis test and excludes several service costs.
  - Evidence: [b00057-b7b74fd3a9] “an agentic turn, which includes all planner calls, the validation judge, and the summary, costs about 40% less than a topic turn”; [b00060-717b300817] “the agentic arm’s bar in panel (b) reaches about 182 when the flow-based arm is 100, that is, +82% relative to the flow-based arm (+72% to +93%), or about 1.8 times as much.”
- **The earlier two-judge configuration had +210% conversation cost relative to the flow arm; the combined Claude Haiku 5.5 judge reduced measured agentic-turn cost by about 53% and the conversation-level difference to +82%.**
  - Context: The authors caution that the two configurations also differed in judge prompts and an added planner instruction, so the saving cannot be attributed to merging checks alone.
  - Evidence: [b00062-d362e517cc] “In the earlier two-judge configuration, the agentic arm’s cost per conversation was +210% relative to the flow-based arm”; [b00062-d362e517cc] “The combined Claude Haiku 5.5 judge lowers the measured cost of an agentic turn by about 53% and the conversation-level difference to +82%.”

## Experimental evaluation

### Datasets

- Production call-level records and voicebot response logs from Australia, Italy, and Sweden, covering 22 October to 4 November 2026; the operational analysis excludes calls whose first recorded intent was order status.
  - Evidence: [b00026-00c860f459] “We analyze 22 October to 4 November 2026 in Australia (AU), Italy (IT), and Sweden (SE)”; [b00027-411da95bc6] “calls whose first recorded intent is order status are excluded from the operational analysis in both arms.”
- A controlled cost replay of 12 scripted English FAQ conversations in a development environment, plus a field turn-mix sample of 50 conversations per arm.
  - Evidence: [b00041-d6b60c0eda] “we replayed 12 scripted English (Australia) FAQ conversations through both pipelines in a development environment”; [b00042-e2ff4228a1] “a sample of 50 field conversations per arm (100 in total)”

### Baselines

- Flow-based voicebot pipeline with predefined transitions, Gemini 3.1 Flash Lite model calls, retrieval for topic turns, and controller and validation judges.
  - Evidence: [b00018-534d29805c] “the designers fixed the available steps and the transitions between them in advance; no model chooses which tools to use.”; [b00018-534d29805c] “every model call of this pipeline uses Gemini 3.1 Flash Lite.”
- For turn cost, the flow-based topic turn is indexed to 100; for conversation cost, the flow-based arm is indexed to 100.
  - Evidence: [b00065-236c7a7beb] “a flow-based topic turn = 100”; [b00065-236c7a7beb] “flow-based arm = 100”

### Metrics

- Primary metric: containment rate, defined as a platform classification excluding handover, error, early disconnect, no customer input, repeat contact within 30 minutes, and closed contact center.
  - Evidence: [b00032-294a5c0009] “Containment rate The share of calls with the platform outcome contained.”; [b00032-294a5c0009] “a call is contained only if it ends in none of the others”
- Secondary and guardrail metrics: handover, repeat contact within 30 minutes, early disconnect, IVR fallback, platform error, logged ERROR, interaction duration, customer messages, and backend response time.
  - Evidence: [b00032-294a5c0009] “Repeat contact (30 min)”; [b00032-294a5c0009] “Interaction duration The time between the first and last message of the call.”; [b00032-294a5c0009] “Backend response time The time, as logged, that the voicebot service takes to produce a reply.”
- Effects are relative percent changes under agentic assignment versus the flow baseline; binary outcomes use risk ratios and 95% intervals, while medians and costs have different uncertainty treatment.
  - Evidence: [b00035-0c6e946a9f] “Every result is the percent change under agentic assignment relative to the flow-based baseline”; [b00039-7afd3658e2] “Interaction duration, customer messages, and logged backend response time are summarized by medians”; [b00039-7afd3658e2] “Cost comparisons are not hypothesis tests”

### Ablations

- The authors perform market standardization, paired bootstrap resampling of whole dates, leave-one-date-out re-estimation, and comparisons across the run-in week and full window.
  - Evidence: [b00037-0baf270c97] “We resample whole dates with a paired bootstrap that keeps both arms and all markets of a date together (10,000 replicates; Efron, 1979)”; [b00037-0baf270c97] “re-estimate the standardized effect leaving out one date at a time.”
- Cost sensitivity analyses vary caching assumptions and lengthen flow-based transcripts to the average field transcript length.
  - Evidence: [b00042-e2ff4228a1] “Sensitivity analyses use the caching that the providers reported, flow-based transcripts lengthened to the average field transcript length”
- The paper compares the revised combined-judge design with an earlier two-judge configuration, but the configurations also differ in prompts and planner instructions.
  - Evidence: [b00062-d362e517cc] “The two runs also differ in judge prompts and in an added planner instruction”

### Negative results

- The paper does not establish that the agentic system improves customer resolution.
  - Evidence: [b00067-5cd0b04576] “without establishing better customer outcomes.”
- The study does not isolate the causal effect of agency because the systems differ in multiple components.
  - Evidence: [b00076-6612401307] “It does not isolate the effect of agency itself.”
- The paper does not report absolute rates, counts, durations, or costs, and therefore absolute gains cannot be reconstructed from the reported relative changes.
  - Evidence: [b00035-0c6e946a9f] “no absolute rates, counts, durations, or costs are reported.”; [b00081-3356423388] “Percent changes depend on baselines we do not report and cannot be converted into absolute gains.”


## Limitations

- Causal attribution is weak: the systems differ in model, prompts, validation, routing, and other implementation details, and the analysis was conducted after the fact.
  - Evidence: [b00076-6612401307] “The comparison covers two complete systems that differ in model, prompts, validation, and routing, and we analyzed it after the fact.”
- Arm assignment, pauses, and the version deployed on each study day could not be verified; bug fixes continued during the study window.
  - Evidence: [b00076-6612401307] “We could not verify how calls were assigned to the arms, whether the test was ever paused, or which version ran on each study day”; [b00076-6612401307] “bug fixes continued during the window”
- The agentic and flow arms use different language models, so observed differences may reflect model capability, latency, or pricing rather than agency.
  - Evidence: [b00077-f4f4617c89] “These differ in capability, latency, and pricing, so the observed differences may partly reflect the model rather than the agentic design.”
- Containment and the 30-minute repeat flag are platform classifications that were not validated against customer experience, and repeat contacts after 30 minutes are ignored.
  - Evidence: [b00080-7cb89767a4] “The containment rate and the 30-minute repeat flag come from the platform’s own classification, which we have not checked against what customers experienced”; [b00080-7cb89767a4] “the classification ignores repeat contacts after 30 minutes.”
- There is no production measure of caller-heard delay, CSAT, or direct response quality, and parity of speech recognition and synthesis was not checked.
  - Evidence: [b00080-7cb89767a4] “we have no measure of the delay callers hear, no customer satisfaction scores (CSAT), and no direct response-quality measurements”; [b00080-7cb89767a4] “We did not check that STT and TTS behaved identically in both arms.”
- Statistical uncertainty is limited by possible repeated callers, nominal intervals, no tests for medians or costs, and a bootstrap constrained to seven evaluation days.
  - Evidence: [b00079-368cbfa996] “Calls may not come from different people, so the p-values and intervals are only nominal”; [b00079-368cbfa996] “we compute no tests for medians or costs, and the bootstrap can resample only seven evaluation days.”
- Cost estimates are based on synthetic English development replays and a field turn mix, not production token logs; several costs and the exact trial configuration are excluded or unavailable.
  - Evidence: [b00082-388bb837d6] “Costs are not measured on production traffic, in other languages, or with the exact trial versions”; [b00082-388bb837d6] “Queue classification, human handling, retrieval, speech, and infrastructure are excluded”
- External validity is limited by the short study period, three markets, and shared human-staffed queues.
  - Evidence: [b00083-86d30efcb8] “Two weeks, three markets, and shared human-staffed queues limit extrapolation.”

## Reproducibility

**Status:** partial

The analysis design is described in enough detail to understand the estimands and reproduce the conceptual calculations, but independent reproduction of the reported results is not possible from the supplied material because raw data, absolute denominators, code, and key deployment details are missing.

**Available artifacts**

- The paper specifies the cohort window, markets, outcome definitions, relative-effect estimands, statistical procedures, bootstrap design, replay setup, and key cost assumptions.
- The paper states that statistics are scripted in Python using NumPy and pandas and tested against saved aggregates.

**Missing pieces**

- Absolute rates, counts, durations, and costs are withheld.
- Production token usage is not logged.
- The exact agentic tool set is not disclosed.
- Arm assignment, pause history, deployed versions, and exact trial configuration were not fully verified.
- Production transcripts and customer-level resolution labels are unavailable.
- The paper does not provide code, raw data, or the saved aggregates in the supplied blocks.

## AIDB assessment

- Novelty: Medium to high. The paper contributes field evidence from a live customer-support voicebot and explicitly separates containment, guardrails, latency, and model cost. Its distinctive value is the operational comparison of a deployed agentic rebuild with a flow-based system.
- Usefulness: High for deployment decisions, especially where containment, repeat contact, latency, model spend, and human handling must be considered together. The paper is less useful for estimating the isolated causal effect of agency or customer satisfaction.
- Confidence: medium
- Recommended action: read
- Rationale: The operational effects are consistently reported and supported by robustness checks, but the evidence is observational at the component level, relies on relative metrics with hidden baselines, lacks validated resolution measures, and uses incomplete cost and assignment records. Treat it as a decision-relevant case study rather than a clean causal estimate.

## Uncertainties

- **Whether higher containment represents more successful resolution or more abandonment remains unresolved.** — Containment excludes certain outcomes but does not directly observe whether the customer's problem was solved; increased repeat contact is compatible with unresolved problems.
  - Evidence: [b00070-bc87bdf24f] “The key open question is whether contained calls were solved, or whether longer conversations led some callers to give up”
- **The contribution of agency cannot be separated from model and system changes.** — The observed deployment effect may not transfer to an agentic design using the same model, prompts, validation, and routing as the baseline.
  - Evidence: [b00077-f4f4617c89] “A fair comparison would be like-for-like.”
- **The true total service cost is unknown.** — Model cost excludes human handling, speech, retrieval, infrastructure, and queue classification, while containment may alter handover and repeat-contact workload.
  - Evidence: [b00068-7e781237ad] “it should be weighed against the human handling that containment may avoid, which we did not cost.”
- **The magnitude of production cost savings or increases is uncertain because token usage was not logged in the field and the cost replay used a revised design.** — The reported conversation-level cost estimate may not match the trial configuration or actual multilingual production traffic.
  - Evidence: [b00041-d6b60c0eda] “The production logs do not record token usage”; [b00082-388bb837d6] “Costs are not measured on production traffic, in other languages, or with the exact trial versions”

## Open questions

- Do contained calls have higher independently assessed resolution than flow-based calls?
- How do customer satisfaction, caller-heard silence, spoken naturalness, and policy-grounded response quality differ between arms?
- What portion of the result is attributable to agency versus model choice, prompts, validation, routing, and bug fixes?
- What are the absolute outcome rates and the complete total service costs, including human handling and infrastructure?
- Does the deployment effect persist across longer periods, more markets, languages, and changing traffic mixes?
- Why did IVR fallback increase, and why did logged errors fall after the observed date change?
- How should post-handover turns be handled to avoid unnecessary model calls without weakening safety?

## Proposed AIDB experiments

- **Hypothesis:** A like-for-like agentic intervention will retain a meaningful containment advantage while reducing the causal ambiguity of the original comparison.
  - Baseline: Randomized A/B test using the same underlying language model, retrieval, policies, speech stack, and validation rules in both arms; only routing/control policy differs.
  - Primary metric: Absolute customer-resolution rate from blinded human review of sampled calls, with containment and 30-minute repeat contact as secondary metrics.
  - Stop condition: Stop if the confidence interval for the absolute resolution difference excludes the predefined non-inferiority margin or if predefined safety guardrails worsen beyond their thresholds.
- **Hypothesis:** Independent resolution measurement will show that some of the containment gain is not successful problem resolution.
  - Baseline: Current flow-based pipeline, with randomization and matched traffic across markets; stratify by intent and handover status.
  - Primary metric: Blinded adjudicated resolution rate, complemented by post-call survey response and recontact tracking beyond 30 minutes and across channels.
  - Stop condition: Stop when the prespecified sample size yields the target confidence width for the resolution difference, or stop early for a safety signal in unresolved repeat contact or early disconnect.
- **Hypothesis:** Selective validation and post-handover suppression can lower total cost without materially increasing unsafe or unsupported replies.
  - Baseline: Current combined-judge agentic design with all existing validation and post-handover calls.
  - Primary metric: Total cost per resolved conversation, including model, human handling, speech, retrieval, and infrastructure; safety error rate is a co-primary guardrail.
  - Stop condition: Stop if independently reviewed unsafe or unsupported replies exceed the predefined non-inferiority margin, or if total cost per resolved conversation does not improve after the planned evaluation window.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:11:05.752664+00:00`
- Document SHA-256: `f6a265ef1d003147d8dc678990d9eef5ba031c2ac7f47294586b94bc07b73032`
- Metadata SHA-256: `1b2dedbc94b7a3044caad17034ff221c5f60c0b23f15d0e2842cc60633f62709`
- Blocks: 114
- Deterministic repair attempts: 0
