# Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories

## Executive summary

The paper introduces PantryBenchGen, an evidence-grounded pipeline for generating memory evaluations from real order histories while separating stored-memory quality from downstream agent behavior. Its central finding is that unconstrained question drafting collapses in diversity, whereas semantic-axis constraints improve variety and coverage across cohorts, cities, and authoring families. The evaluation also exposes a retention–abstention trade-off: richer representations answer more supported questions but abstain less reliably on unsupported ones. The strongest evidence is the controlled authoring-family comparison and replication on public DHRD. Main validity threats are LLM-dependent judging, limited human auditing, private-data non-reproducibility for the private cohort, static snapshot evaluation, and narrow food-commerce scope. The framework is useful for diagnostic benchmark construction, but reported memory-system values should not be treated as production rankings.

## Problem

**Statement.** Existing memory benchmarks often score an agent downstream of memory, so memory quality is confounded with reader behavior and harness effects. The paper instead asks what a fixed reader can recover from stored content.

**Why it matters.** The distinction matters because a benchmark can reward a capable answerer, long context, or accidental correctness rather than the memory representation itself. The paper also targets the lack of verified negative cases and measurable question diversity.

**Scope.** The study covers food-delivery order histories, with a private cohort and the public Delivery Hero Recommendation Dataset. It evaluates static exported representations and a SQL control; recommendations, live catalog lookup, updating, forgetting, and conflict resolution are outside scope.

## Method

PantryBenchGen samples a question specification before language generation, binds open values to one account's history, drafts and answers questions with LLMs, validates support with deterministic checks and two blind judges, and exports frozen contracts for memory-system evaluation.

### Key components

- Five semantic axes: memory type, lookup type, verb, noun, and situation.
- Compatibility rules and per-axis sampling liberties constrain specifications while encouraging under-covered categories.
- A classification flywheel compares requested and realized axis values and proposes taxonomy or compatibility updates.
- Gold answers contain a conclusion, reasoning, evidence level, and supporting facts; deterministic validation checks cited history rows.
- An LLM-free numeric audit recomputes count, superlative, and comparison claims.
- A standalone harness evaluates answerable and unanswerable questions separately from exported memory content.

### Assumptions

- Questions should be grounded only in information that can exist in the retained history.
- A fixed reader can isolate information sufficiency from end-to-end agent behavior.
- Evidence-level labels assigned by support judges are sufficiently reliable for the exported task file.
- The semantic taxonomy spans the aspects of memory the benchmark intends to measure.
- Class-wise answer accuracy and correct abstention are more informative than pooled accuracy.

## Main claims

- **The paper's main methodological contribution is PantryBenchGen, a pipeline for generating memory evaluation tasks grounded in order history and constrained by semantic axes.**
  - Evidence: [b00006-0ea7e31f38] “We present PantryBenchGen, a pipeline that generates memory evaluation tasks at scale, where tasks are grounded in user order history”
- **The framework treats diversity as measurable variety, coverage, and complexity rather than as an assumed property of generated questions.**
  - Evidence: [b00007-59441d8e92] “We operationalize diversity as three properties. Variety is the Vendi count over sentence embeddings (Friedman & Dieng, 2023). Coverage is the share of realized category pairs within the semantic axes. Complexity is the number and type of constrained axes and the values they take.”
- **The evaluation boundary is designed to isolate stored representations from downstream recommendation or live-agent behavior.**
  - Evidence: [b00016-76e181fe80] “The evaluation supplies a question and scores the answer against the exported content. Downstream tasks (recommendation, prediction) are out of scope, as are live catalogue lookups.”
- **Unsupported questions are converted into abstention cases whose gold answer requires no evidence, making hallucination measurable.**
  - Evidence: [b00019-3622663c60] “A plausible question that cannot be supported by the history becomes an unanswerable question whose gold answer is “There is no evidence to answer this question”.”
- **The authors explicitly position the reported memory-system scores as component diagnostics rather than production-system rankings.**
  - Evidence: [b00376-835b4806df] “All memory-approach numbers are component diagnostics over exported content snapshots evaluated with one shared answer model.”

## Results

- **Unconstrained drafting produced substantially lower question variety than constrained drafting on the Stockholm cohort: 7.6 distinct questions per 40 free draws versus 12.2 to 14.8 for constrained questions.**
  - Context: This comparison is central to the paper's diversity-collapse claim and is reported for exported questions.
  - Evidence: [b00036-f29632e551] “Stockholm Claude Opus 5 61.1% 99.1% 9.2% 886 81.3% 7.6 12.2–14.8”; [b00007-59441d8e92] “a Vendi count over sentence embeddings finds 7.6 distinct questions per 40 exported free draws, against 12.2 to 14.8 for constrained questions”
- **The diversity-collapse pattern replicated across the private cohort, all three DHRD cities, and three authoring families; free draws were the least diverse population in every city.**
  - Context: The replication changes data source, city, and authoring family, so it supports robustness of the pattern but does not isolate every factor simultaneously.
  - Evidence: [b00343-d786efbaaf] “Free draws are the least diverse population in every city, and constraining a single axis removes most of the collapse in every city.”; [b00352-73b94fd36d] “The free-draw collapse appears in all three runs”
- **Exported questions showed high requested-axis adherence, with the reported runs ranging from 98.8% to 99.6%; pair coverage ranged from 72.0% to 83.8% in the Stockholm authoring-family comparison.**
  - Context: These metrics indicate strong structural adherence but incomplete coverage of all possible combinations.
  - Evidence: [b00349-934b0617a1] “Constrained axes match their request 98.8% to 99.6% of the time”; [b00349-934b0617a1] “Pairwise combination coverage tracks export volume and spans 72.0% to 83.8%”
- **On the DHRD Stockholm memory-system study, correct abstention ranged from 88.0% to 98.2%, while answer accuracy ranged from 40.0% to 63.3% across the six public configurations.**
  - Context: The trade-off is between retaining enough material to answer supported questions and avoiding unsupported answers; these are snapshot diagnostics, not production rankings.
  - Evidence: [b00044-9bf81fda6a] “Raw events 63.3 [61.0, 65.7] 71.7 93.8 [90.5, 96.5]”; [b00044-9bf81fda6a] “Mem0 retrieval 40.0 [37.4, 42.5] 41.3 98.2 [96.4, 99.6]”; [b00047-0259611822] “Every public configuration abstains correctly on 88.0% to 98.2% of the unanswerable questions.”
- **The private archive showed a retention–calibration trade-off: System A + orders had 0.678 answer accuracy and 0.528 correct abstention, while standalone System C had 0.146 answer accuracy and 0.889 correct abstention.**
  - Context: The paper reports that no approach leads on every question type and that richer context answers more but abstains less reliably.
  - Evidence: [b00288-49c29451da] “System A + orders 0.678 [0.653, 0.703] 0.528 [0.470, 0.586]”; [b00288-49c29451da] “System C 0.146 [0.127, 0.165] 0.889 [0.854, 0.922]”; [b00309-6883b8a266] “It gives no single ranking.”

## Experimental evaluation

### Datasets

- Private cohort: 100 accounts from a production food and grocery delivery platform, with 112,941 order-item rows in 36,516 orders; the histories cannot be released.
  - Evidence: [b00027-0c3e8d9e72] “The private study uses a randomly sampled cohort of 100 accounts”; [b00027-0c3e8d9e72] “Their histories hold 112,941 order-item rows in 36,516 orders”
- Public DHRD run: roughly 9.4 million order-item rows from Singapore, Stockholm, and Taipei over about 90 days; 100 customers per city were selected for the public cohort.
  - Evidence: [b00028-bd8c642ae4] “roughly 9.4 million food-delivery order-item rows from Singapore, Stockholm, and Taipei over about 90 days”; [b00028-bd8c642ae4] “From each city we randomly select 100 customers with at least 20 orders.”

### Baselines

- Raw order events or raw orders are the primary information-retention baselines.
  - Evidence: [b00030-bf80acaf18] “On DHRD, we compare six public configurations: raw history, a SQL agent, Letta core memory”
- The public comparison also includes a SQL agent, Letta, and three Mem0 variants.
  - Evidence: [b00030-bf80acaf18] “and three Mem0 variants”

### Metrics

- Question-generation metrics: yield, axis adherence, unanswerable share, judge disagreement, pair coverage, and Vendi diversity.
  - Evidence: [b00035-dabc3b5426] “Yield is the share of the 4,000 sampled specifications that end as exported questions.”; [b00035-dabc3b5426] “Pair coverage is the share of all sampleable pairs of axis values that appear in at least one exported question.”; [b00035-dabc3b5426] “Vendi is the effective number of different questions in a subsample of 40 exported questions.”
- Memory-system metrics are answer accuracy on answerable questions and correct-abstention rate on unanswerable questions, with evidence-level and failure-code diagnostics.
  - Evidence: [b00241-4fefaa0f56] “For answerable questions the harness reports answer accuracy. For unanswerable questions it reports the correct-abstention rate.”

### Ablations

- Constraint-degree comparisons contrast free draws with one to five constrained semantic axes.
  - Evidence: [b00359-2f9f9a0fe2] “Free draws are the unconstrained population. Constrained is the min–max over constraint degrees 1–5.”
- The Stockholm cohort varies only the authoring family across Claude Opus 5, GPT-5.6, and Gemini 3.5 Flash using byte-identical sampled plans.
  - Evidence: [b00345-f330a3eb3b] “their sampled plans are byte-identical. The authoring family changes: Claude Opus 5, GPT-5.6, and Gemini 3.5 Flash.”
- The public memory study compares raw history, SQL, Letta, and three Mem0 configurations under a shared reader and judge.
  - Evidence: [b00030-bf80acaf18] “we compare six public configurations: raw history, a SQL agent, Letta core memory”; [b00030-bf80acaf18] “three Mem0 variants”

### Negative results

- The fully unconstrained control had the worst private-run survival, at 32%.
  - Evidence: [b00251-1d1a15757e] “the fully unconstrained control survives worst (32%).”
- Memory compression particularly harmed temporal questions relative to aggregate questions.
  - Evidence: [b00048-73361e0a36] “Every public configuration of Table 4 scores lower on time-ordered questions than on aggregate ones.”
- No orders-backed approach outperformed raw history in any corrected private-cohort slice comparison.
  - Evidence: [b00299-57fb9f5c5d] “After correction, no orders-backed approach outperformed raw history in any slice.”


## Limitations

- The semantic axes constrain the benchmark's construct coverage; substitution behavior and seasonal item trends are not represented.
  - Evidence: [b00052-cec0e6de01] “The semantic axes bound what the questions are able to test.”
- The verification pipeline favors objective lookup questions and leaves more subjective personalization-relevant memory untested.
  - Evidence: [b00053-21516e892c] “resulting questions skew towards objective lookup questions as opposed to more subjective questions”
- Many pipeline stages depend on LLM quality, including drafting, validation, classification, and judging.
  - Evidence: [b00054-d389afb1f3] “Many stages of our pipeline are LLM-dependent”
- Human review was limited and not blinded or representative enough to establish gold-label accuracy.
  - Evidence: [b00055-f7583de14e] “no blinded audit has yet compared these verdicts with human labels”; [b00378-90be29843d] “The reviewed subset was selected for clarity, consistent grading, and power to separate systems”
- The private-cohort results cannot currently be reproduced externally because the underlying customer histories are unavailable.
  - Evidence: [b00066-0381ad3337] “external reproduction of the private-cohort results is not currently possible.”
- The memory-system evaluation is static and does not test updating, forgetting, or conflict resolution.
  - Evidence: [b00056-de23826b34] “The benchmark asks questions over a fixed history snapshot.”
- The domain is food and grocery commerce, and transfer beyond food commerce remains untested.
  - Evidence: [b00379-55386e1566] “Transfer beyond food commerce remains untested”

## Reproducibility

**Status:** partial

The public generation-side replication is supported by pinned, checksummed data, deterministic cohort construction, archived provenance, released corpus, and analysis artifacts. The private cohort and its memory-system panel are not externally reproducible because the histories are unavailable. The paper states that only cost telemetry remains internal.

**Available artifacts**

- PantryBenchGen framework code
- DHRD cohort builder with pinned manifests
- Generated question-answer corpus
- Complete run statistics and results
- Memory-system evaluation outputs
- Analysis script reproducing the DHRD tables

**Missing pieces**

- Private customer histories and the private-cohort empirical results
- Internal cost telemetry

## AIDB assessment

- Novelty: High for the supplied evidence: the paper combines real order histories, pre-specified semantic axes, evidence-bound question generation, generated abstention cases, and measurable diversity with a component-level memory evaluation.
- Usefulness: High for benchmark construction and diagnosis of memory representations, especially when the goal is to separate recall, evidence calibration, and question coverage. Lower for estimating end-to-end production quality because the harness uses static exports and a shared reader.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the framework as a diagnostic benchmark-construction pattern, while treating the reported system scores as non-production diagnostics. The strongest evidence is the repeated free-draw collapse and the controlled authoring-family comparison. Confidence is moderated by LLM judge dependence, limited human audit, private-data non-reproducibility, and unresolved construct coverage.

## Uncertainties

- **The extent to which LLM judge preferences affect authoring-family yield and gold-answer validation is unresolved.** — The same model families participate in authoring, classification, reading, and judging, so measured differences may partly reflect family-specific conventions.
  - Evidence: [b00365-d1aaeb084c] “The authoring-family comparison is paired and controlled, but its yield differences mix gold-answer quality with judge affinity.”
- **The absolute correctness of gold answers and answerability labels is not established by a systematic blinded human audit.** — Universal failures and low scores may reflect difficult memory questions, defective gold contracts, or both.
  - Evidence: [b00289-6307b4a337] “A universal failure does not separate a hard question from a defective gold answer.”
- **The best semantic-axis design for subjective personalization and domains outside food commerce is unknown.** — The measured diversity is conditional on the taxonomy and may omit important memory constructs.
  - Evidence: [b00052-cec0e6de01] “the axes still bound the diversity of the generated corpus”; [b00379-55386e1566] “Transfer beyond food commerce remains untested”

## Open questions

- How do blinded human labels change gold-answer accuracy, evidence-level labels, and system comparisons?
- Do the diversity and coverage findings transfer to retail, browsing, or other structured event logs?
- How should subjective trend and preference questions be grounded without sacrificing verification quality?
- What changes when histories are replayed over time and the benchmark measures updating, forgetting, and conflict resolution?
- Can reader and grader families be varied independently enough to quantify same-family coupling?

## Proposed AIDB experiments

- **Hypothesis:** A blinded, stratified human audit will reveal a non-trivial but bounded correction rate for gold answers and answerability labels, with larger corrections in inferential and sparse-evidence cases.
  - Baseline: The current two-judge support process and fixed grading judge.
  - Primary metric: Human-versus-pipeline agreement for answerability, evidence level, and gold-answer correctness, reported by evidence regime and memory demand.
  - Stop condition: Stop after the pre-registered audit sample yields stable confidence intervals for all primary strata or after the audit budget is exhausted.
- **Hypothesis:** Varying reader and grader model families independently will preserve the free-draw diversity collapse but change some memory-system accuracy and abstention estimates.
  - Baseline: The current shared reader and fixed grader configuration.
  - Primary metric: Change in answer accuracy, correct-abstention rate, and pairwise system ordering across reader–grader combinations.
  - Stop condition: Stop when every planned reader–grader cell has reached the pre-registered account-clustered sample size and no new ordering changes appear after the final bootstrap analysis.
- **Hypothesis:** Temporal replay will expose failures in updating and forgetting that are invisible in the static snapshot benchmark.
  - Baseline: The current static exported-history evaluation.
  - Primary metric: Answer accuracy, correct-abstention rate, and stale-memory error rate at each ingestion checkpoint.
  - Stop condition: Stop when all histories have been replayed through the planned checkpoints and the confidence interval for the primary stale-memory comparison excludes no effect or the experiment reaches its maximum checkpoint budget.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:39.224397+00:00`
- Document SHA-256: `666806a3f210b27e2ad6619c74d62842cf667e7e9ed2c403e084b74d78a92ecc`
- Metadata SHA-256: `3abcea91d6cc4d8f676ba5fde333aaa2f3e42633a409606fd428d0f61ea13f8d`
- Blocks: 381
- Deterministic repair attempts: 0
