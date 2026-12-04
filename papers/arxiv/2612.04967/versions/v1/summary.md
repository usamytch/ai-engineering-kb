# Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories

## Executive summary

The paper introduces PantryBenchGen, a pipeline for generating evidence-grounded memory evaluations from real order histories. It constrains question drafting with semantic axes, verifies answerability with model-based and deterministic checks, and converts unsupported questions into abstention cases. Across a private cohort and DHRD, unconstrained drafting is less diverse than constrained drafting, with replication across authoring families and cities. The memory-system study shows a retention–abstention trade-off, but its scores are component diagnostics rather than production rankings. Main validity threats are LLM-judge dependence, selective human review, private data, and the static snapshot boundary.

## Problem

**Statement.** The paper addresses evaluation of memory quality independently from downstream agent behavior. Existing benchmarks often score recommendations, reviews, or held-out interactions, mixing memory quality with the backend model and harness.

**Why it matters.** Separating stored-information quality from reader or agent behavior helps diagnose memory representations and exposes both answerability and abstention behavior.

**Scope.** The framework evaluates a fixed reader over exported memory content derived from food-delivery order histories. Recommendations, live catalogue lookups, updating, forgetting, and conflict resolution are outside scope.

## Method

PantryBenchGen samples a question specification, grounds open values in one account's history, drafts a question and gold answer, validates support, audits numeric claims deterministically, classifies realized semantic axes, and exports frozen evaluation contracts. Unsupported questions become abstention cases. A shared reader and fixed grader evaluate memory representations.

### Key components

- Five semantic axes: memory type, lookup type, verb, noun, and situation.
- LLM question drafting followed by diversification, axis classification, and taxonomy feedback.
- Deterministic validation of observed values, answer citations, numeric claims, and syntactic realization.
- Two blind support judges that verify evidence level and block export on disagreement.
- Frozen contracts separating answerable from unanswerable cases and scoring answer accuracy, correct abstention, evidence level, and typed failures.

### Assumptions

- Account order history is the permitted evidence source.
- Answerability is defined by the paper's evidence and inference policy.
- A fixed reader can isolate information sufficiency from production-agent behavior.
- The semantic axes adequately cover the phenomena the benchmark intends to measure.
- Dual judging and deterministic checks mitigate, but do not eliminate, LLM-judging errors.

## Main claims

- **The benchmark construction isolates memory quality from downstream agent behavior by asking a fixed reader questions over stored content.**
  - Evidence: [b00005-6de0818af9] “Instead, we ask what a fixed reader can answer from the stored content to isolate memory quality from agent behavior.”
- **Question specifications use five semantic axes, and unsupported grounded questions are converted into abstention questions.**
  - Evidence: [b00006-0ea7e31f38] “For each task, the pipeline samples up to five semantic axes: memory type, lookup type, verb, noun, and situation.”; [b00006-0ea7e31f38] “If a pair is unsupported by the order history, the question becomes an abstention question that tests for hallucination”
- **The framework defines diversity through variety, coverage, and complexity.**
  - Evidence: [b00007-59441d8e92] “We operationalize diversity as three properties.”; [b00007-59441d8e92] “Coverage is the share of realized category pairs within the semantic axes. Complexity is the number and type of constrained axes and the values they take.”
- **The diversity finding replicates across a private cohort, DHRD, three authoring families, and three cities, but the Gemini comparison has a reasoning-budget confound.**
  - Evidence: [b00007-59441d8e92] “This finding replicates across a private cohort and the public DHRD, three LLM authoring families, and three cities”; [b00345-f330a3eb3b] “Low reasoning effort applies to Gemini 3.5 Flash, and default reasoning settings apply to Claude Opus 5 and GPT-5.6.”
- **The paper releases PantryBenchGen and a DHRD reference run, while private-cohort histories remain unreleased.**
  - Evidence: [b00008-ccd367fa1d] “We also release the pipeline, per-run statistics, prompts, and evaluation artifacts from Mem0 (Chhikara et al., 2025) and Letta, formerly MemGPT (Packer et al., 2023) (§4.3).”; [b00027-0c3e8d9e72] “The histories cannot be released.”

## Results

- **Unconstrained question drafting produced lower measured variety than constrained drafting on Stockholm: free-draw Vendi was 7.6, versus constrained ranges of 12.2–14.8 for Claude Opus 5 and 12.6–14.8 for GPT-5.6.**
  - Context: These are export-stage Vendi values for 40-question subsamples.
  - Evidence: [b00036-f29632e551] “Stockholm Claude Opus 5 61.1% 99.1% 9.2% 886 81.3% 7.6 12.2–14.8”; [b00036-f29632e551] “Stockholm GPT-5.6 66.8% 99.6% 16.2% 668 83.8% 6.4 12.6–14.8”
- **The diversity-collapse pattern replicated across DHRD cities: Singapore had free-draw Vendi 6.3 versus 10.3–13.8 constrained, and Taipei had 6.8 versus 11.1–14.2.**
  - Context: These are export-stage Vendi values for 40-question subsamples.
  - Evidence: [b00036-f29632e551] “Singapore Claude Opus 5 58.6% 99.2% 9.3% 1,017 81.1% 6.3 10.3–13.8”; [b00036-f29632e551] “Taipei Claude Opus 5 63.4% 99.3% 7.7% 915 82.6% 6.8 11.1–14.2”
- **Across reported runs, 38.9% to 66.8% of 4,000 candidates were exported; the largest losses came from judge disagreement and deterministic numeric auditing.**
  - Context: Yield is the share of sampled specifications that became exported questions.
  - Evidence: [b00033-a7e5228b0d] “Out of the 4,000 candidates per run, we keep 38.9% to 66.8% for the export.”; [b00033-a7e5228b0d] “The largest losses come from quality gates, led by judge disagreement and followed by the deterministic numeric audit.”
- **On DHRD Stockholm, raw events achieved 63.3% answer accuracy and 93.8% correct abstention; SQL achieved 60.2% and 88.0%; Mem0 retrieval achieved 40.0% and 98.2%.**
  - Context: These are component diagnostics, not production-system rankings.
  - Evidence: [b00044-9bf81fda6a] “Raw events 63.3 [61.0, 65.7] 71.7 93.8 [90.5, 96.5]”; [b00044-9bf81fda6a] “SQL agent 60.2 [58.2, 62.3] 79.8 88.0 [83.8, 91.9]”; [b00044-9bf81fda6a] “Mem0 retrieval 40.0 [37.4, 42.5] 41.3 98.2 [96.4, 99.6]”
- **In the private archive, System A plus orders had 0.678 answer accuracy and 0.528 correct abstention, while standalone System C had 0.146 answer accuracy and 0.889 correct abstention. The answerable advantage of System A plus orders was not distinguishable from zero, while its abstention deficit was significant.**
  - Context: The result illustrates a retention–abstention trade-off.
  - Evidence: [b00288-49c29451da] “System A + orders 0.678 [0.653, 0.703] 0.528 [0.470, 0.586] 0.603”; [b00288-49c29451da] “System C 0.146 [0.127, 0.165] 0.889 [0.854, 0.922] 0.518”; [b00289-6307b4a337] “The paired answerable difference is 0.014 (95% CI [−0.009,0.037], exact account-cluster sign-flip pHolm=0.55). Its unanswerable difference is −0.088 ([−0.135,−0.041], pHolm=0.0043).”

## Experimental evaluation

### Datasets

- Private cohort: 100 accounts with 112,941 order-item rows in 36,516 orders; the histories cannot be released.
  - Evidence: [b00027-0c3e8d9e72] “The private study uses a randomly sampled cohort of 100 accounts”; [b00027-0c3e8d9e72] “Their histories hold 112,941 order-item rows in 36,516 orders”; [b00027-0c3e8d9e72] “The histories cannot be released.”
- DHRD: roughly 9.4 million order-item rows from Singapore, Stockholm, and Taipei over about 90 days; 100 customers per city with at least 20 orders.
  - Evidence: [b00028-bd8c642ae4] “roughly 9.4 million food-delivery order-item rows from Singapore, Stockholm, and Taipei over about 90 days”; [b00028-bd8c642ae4] “From each city we randomly select 100 customers with at least 20 orders.”

### Baselines

- Raw history or raw events served as the principal information-preserving baseline.
  - Evidence: [b00030-bf80acaf18] “On DHRD, we compare six public configurations: raw history, a SQL agent, Letta core memory”; [b00030-bf80acaf18] “On the private cohort, seven configurations answer through a shared GPT-5.6 reader”
- DHRD also compared a SQL agent, Letta, Mem0 default, Mem0 steered, and Mem0 top-10 retrieval.
  - Evidence: [b00030-bf80acaf18] “The Mem0 variants are a default extraction store, the same store under Mem0’s pattern-steering instructions, and the store read through its top-10 retrieval path.”

### Metrics

- Question diversity was measured with Vendi count, pair coverage, and mean pairwise cosine similarity.
  - Evidence: [b00007-59441d8e92] “Variety is the Vendi count over sentence embeddings (Friedman & Dieng, 2023).”; [b00007-59441d8e92] “Coverage is the share of realized category pairs within the semantic axes.”; [b00359-2f9f9a0fe2] “APS is the mean pairwise cosine similarity of the exported questions”
- Memory evaluation reported answer accuracy for answerable questions and correct-abstention rate for unanswerable questions, plus evidence-level accuracy and typed failure codes.
  - Evidence: [b00241-4fefaa0f56] “For answerable questions the harness reports answer accuracy. For unanswerable questions it reports the correct-abstention rate.”; [b00241-4fefaa0f56] “Evidence-level accuracy, full-pass rate, typed failure codes”
- Uncertainty estimation used account-clustered bootstrap intervals, exact sign-flip tests, and Holm adjustment.
  - Evidence: [b00241-4fefaa0f56] “Rates and paired differences carry 95% percentile intervals from 10,000 account-clustered bootstrap resamples.”; [b00241-4fefaa0f56] “Paired comparisons use an exact account-cluster sign-flip test. Holm adjustment controls familywise error”

### Ablations

- The central ablation compared zero constrained axes with one to five constrained axes.
  - Evidence: [b00035-dabc3b5426] “Vendi free covers the questions with no constrained axis, and Vendi constrained covers the questions with one to five constrained axes”
- The authoring-family comparison fixed the cohort, sampling profile, seed, classifier, judges, and sampled plans while changing the authoring family.
  - Evidence: [b00345-f330a3eb3b] “All three runs share the cohort, the sampling profile, the run seed, and the classifier and judge models, and their sampled plans are byte-identical.”; [b00345-f330a3eb3b] “The authoring family changes: Claude Opus 5, GPT-5.6, and Gemini 3.5 Flash.”
- The public replication varied city while keeping the profile fixed and treated cities as side-by-side environments.
  - Evidence: [b00326-083b4092b0] “The cities are fixed replication environments, not samples from a population, so the runs stand side by side and are never pooled.”

### Negative results

- Unconstrained drafting collapsed toward repeated question types and dominant categories.
  - Evidence: [b00041-bef105ed2d] “free draws also drift toward a few categories”; [b00041-bef105ed2d] “They concentrate on retrieve and aggregate for memory demand, the semantic memory function, the orders predicate, and the item target.”
- Full specification was not the diversity optimum; diversity depended on which axis remained free.
  - Evidence: [b00272-dc0a19dec4] “Diversity therefore does not increase monotonically with the number of constraints.”; [b00270-5e70997d3f] “constraining the ordering condition reduces diversity.”
- Deterministic numeric auditing rejected questions that had passed model-based validators.
  - Evidence: [b00238-fc87a664f7] “In this run it rejected 428 questions (296 winner mismatches, 132 count mismatches) that had passed every model-based validator.”


## Limitations

- The semantic axes bound the test space and exclude substitution behavior and seasonal item trends.
  - Evidence: [b00052-cec0e6de01] “The semantic axes bound what the questions are able to test.”; [b00052-cec0e6de01] “we do not have substitution behavior or seasonal item trends in our semantic axes.”
- The verification pipeline favors objective lookup questions and under-tests subjective personalization-relevant memory.
  - Evidence: [b00053-21516e892c] “resulting questions skew towards objective lookup questions as opposed to more subjective questions”
- Many stages depend on LLM quality, and no blinded human audit has compared verdicts with human labels.
  - Evidence: [b00054-d389afb1f3] “Many stages of our pipeline are LLM-dependent”; [b00055-f7583de14e] “no blinded audit has yet compared these verdicts with human labels”
- Memory-system scores are static component diagnostics using a shared reader; production retrieval, ranking, tools, and answer agents are not exercised.
  - Evidence: [b00376-835b4806df] “All memory-approach numbers are component diagnostics over exported content snapshots evaluated with one shared answer model.”; [b00376-835b4806df] “Production retrieval, ranking, tool use, and answer agents are not exercised”
- Private results are not externally reproducible because customer histories cannot be released.
  - Evidence: [b00375-fb00548056] “The exact empirical results depend on private customer histories and are not currently externally reproducible.”; [b00375-fb00548056] “The DHRD replication (Appendix G) removes the private-data barrier for the generation-side findings.”
- The Gemini authoring comparison does not isolate model family from reasoning budget.
  - Evidence: [b00345-f330a3eb3b] “The comparison therefore does not separate the Gemini family from its reduced reasoning budget.”

## Reproducibility

**Status:** partial

The DHRD generation-side study has strong archival and deterministic support, including pinned snapshots, hashed provenance, manifests, prompts, model routes, and released analysis artifacts. Private-cohort reproduction remains unavailable because the underlying histories are private.

**Available artifacts**

- PantryBenchGen generation framework code.
- DHRD cohort builder with pinned manifests and checksums.
- Generated question-answer corpus and complete run statistics.
- Memory-system evaluation outputs and analysis script reproducing DHRD tables.

**Missing pieces**

- Private customer histories and private-cohort task inputs.
- Private-cohort results cannot be reproduced externally.
- Cost telemetry remains internal.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines real account histories, semantic-axis specifications, evidence-bound verification, abstention cases, and measured diversity.
- Usefulness: High for researchers evaluating memory representations and benchmark construction. The class-separated abstention analysis and per-axis diagnostics are useful, but the scores should not be treated as production rankings.
- Confidence: medium
- Recommended action: read
- Rationale: The method is specified and replicated across private and public data, cities, and authoring families. Confidence is reduced by judge dependence, selective human review, private-data restrictions, static snapshots, and the Gemini reasoning-budget confound.

## Uncertainties

- **The absolute correctness of generated gold answers and evidence labels is not established by systematic blinded human audit.** — Errors in gold contracts or answerability labels could bias filtering and memory-system scores.
  - Evidence: [b00055-f7583de14e] “no blinded audit has yet compared these verdicts with human labels”; [b00378-90be29843d] “The semantic-alignment rate, answerability labels, gold answers, and absolute accuracies are therefore automatically validated estimates, not human-verified ground truth.”
- **The extent of same-family judge preference remains unresolved.** — Shared authoring, judging, reading, and grading families may affect construction and evaluation.
  - Evidence: [b00377-d924031061] “Three same-family couplings remain unmitigated.”; [b00365-d1aaeb084c] “The authoring-family comparison is paired and controlled, but its yield differences mix gold-answer quality with judge affinity.”
- **Transfer beyond food commerce is untested.** — The axes and evidence assumptions may require redesign in other event-log domains.
  - Evidence: [b00379-55386e1566] “Transfer beyond food commerce remains untested until the registries cover other domains.”
- **Reader prompt length is not controlled across configurations.** — Accuracy differences may partly reflect long-context limits rather than stored information.
  - Evidence: [b00242-a46e535913] “Context length is not equalized across configurations, so part of an accuracy gap may reflect the reader’s long-context limits rather than the stored information alone.”

## Open questions

- How often would a blinded stratified human audit correct gold answers, evidence levels, and semantic-axis labels?
- How do scores change when reader and grader families vary independently from authoring and support-judge families?
- Does the framework transfer to retail, browsing, or other structured event logs?
- How should subjective, trend-oriented, and preference-change questions be generated and verified?
- What happens when histories are replayed chronologically to evaluate updating, forgetting, and conflict resolution?

## Proposed AIDB experiments

- **Hypothesis:** A blinded stratified human audit will identify non-zero correction rates, especially for inferential and sparse-evidence questions.
  - Baseline: The existing dual-judge and deterministic-validation pipeline on DHRD contracts.
  - Primary metric: Human correction rate for gold conclusions and evidence labels, stratified by evidence regime and memory demand.
  - Stop condition: Stop after every predefined stratum reaches the prespecified annotation count and inter-annotator agreement is reported.
- **Hypothesis:** Varying reader and grader families independently will change judge-sensitive failure categories more than class-separated accuracy if contracts are robust.
  - Baseline: The current shared-reader and fixed-grader harness.
  - Primary metric: Per-system answer accuracy, correct-abstention rate, and typed-failure agreement across reader–grader combinations.
  - Stop condition: Stop when all planned combinations have complete class-separated results with confidence intervals.
- **Hypothesis:** Chronological replay will reveal update and forgetting failures hidden by static snapshots, especially for temporal and conflicting-evidence questions.
  - Baseline: The current fixed-history snapshot evaluation.
  - Primary metric: Answer accuracy, correct abstention, update latency, and conflict-resolution accuracy after each ingestion step.
  - Stop condition: Stop after all systems receive identical planned history prefixes and the same contracts are evaluated at every prefix.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:37.134055+00:00`
- Document SHA-256: `666806a3f210b27e2ad6619c74d62842cf667e7e9ed2c403e084b74d78a92ecc`
- Metadata SHA-256: `bdd14acf87de878773366b567a9feeafbf531d64a5e8a2bccbcbdd3acf4b7430`
- Blocks: 381
- Deterministic repair attempts: 0
