# Agent Memory Scaling Laws for Verified Trainium Kernel Generation

## Executive summary

The paper studies whether fixed in-context curricula reduce the search cost of formally verified Trainium-kernel generation. In a Rust/Verus testbed with four main held-out targets, task-relevant curricula outperform unrelated verified Rust context, and teacher curation reaches about a 2.9× output-token speedup with 52% lower total solve cost including prefill. An offline “spec lift” score correlates strongly with downstream speedup and supports greedy curriculum selection. Curriculum also improves weaker-agent solve rates and executable-kernel runtime at fixed search cost. The evidence is promising but bounded by a small, substrate-specific task set, a fixed two-iteration search budget, model-specific scoring, and incomplete transfer: the shared curriculum underperforms random kernels on some additional targets.

## Problem

**Statement.** The paper addresses how the size and composition of fixed in-context memory affect the output-token cost of reaching a formally verified hardware-kernel solution.

**Why it matters.** In verifier-guided generation, eventual correctness may be attainable by weaker agents given enough search, so the paper treats time-to-solution as the distinguishing efficiency measure.

**Scope.** The study is limited to Trainium/NKI-style kernels represented in Rust and verified with Verus, with transpilation and runtime checks used to assess executable-kernel consequences.

## Method

The authors give AutoHelix a fixed target specification plus an optional precomputed curriculum, then compare search cost, acceptance, cost, and runtime across curriculum conditions and agent models.

### Key components

- Rust representations of Trainium kernels with frozen specifications and Verus proofs.
- AutoHelix iterative search with fixed verifier and acceptance checks.
- Cumulative curricula drawn from an 18-kernel train pool and four principal held-out targets.
- Output tokens to first accepted solution as the primary search-cost proxy.
- Teacher curation, random selection, unrelated verified Rust, embedding retrieval, target-material, and contrast-derived-memory conditions.
- Spec lift computed by GLM 5.3 Flash before search and evaluated against Opus 4.6 downstream speedup.
- Transpilation of accepted Rust/Verus programs to executable Python NKI kernels for measured runtime evaluation.

### Assumptions

- Output tokens are an adequate proxy for search time: “We treat output tokens as a concrete proxy for search time in our empirical curriculum setting.” [b00138-372b853c77]
- The power-law interpretation relies on generalized Hilberg scaling and a relation between log speedup and algorithmic mutual information: “Assume GHL scaling as defined above, and that the log speedup equals I⁡(h:D)” [b00158-8eed902888].
- The practical agent-loop extension assumes that a solution fits within the maximum token budget: “our extension to practical agent loops further assumes that a solution fits within a max token budget” [b00057-7b09846c3d]
- The Rust/Verus proof is treated as a representation-level correctness result, not a complete hardware-execution proof: “These proofs establish correctness of the Rust model, not of floating-point execution on hardware.” [b00024-604aa198a1]

## Main claims

- **Task-relevant curricula yield a composition-dependent scaling relationship between curriculum size and verified-solution search cost, while generic verified Rust context provides little benefit.**
  - Evidence: [b00053-dbd7663625] “composition, not just curriculum length, matters: task-domain kernel curricula produce larger mean log-speedups than generic verified Rust context”; [b00056-bfe426ceee] “The mean-log-speedup curves in Figure 1 generally increase with curriculum size.”
- **Teacher-curated curricula are more effective than random-kernel curricula under the paper’s measured scaling-law fit.**
  - Evidence: [b00056-bfe426ceee] “0.41 for the teacher-curated curriculum versus 0.26 for the random-kernel curriculum.”; [b00011-7e20c830f1] “teacher-curated curricula achieve a larger γ than randomly selected ones”
- **Spec lift is intended as an offline curriculum-selection criterion that can be evaluated before search and is associated with downstream speedup.**
  - Evidence: [b00060-c72f77af51] “We compare curricula using the same specification and can select a curriculum before the search agent attempts to solve the target task.”; [b00064-d38f2d9d8d] “spec lift is strongly correlated with downstream Opus 4.6 log speedup (r=0.95)”
- **Curriculum benefits extend beyond token efficiency to weaker-agent solve probability and executable-kernel performance.**
  - Evidence: [b00068-566575c0ec] “Haiku 4.5 has a much lower solve rate without task-relevant curriculum, so curriculum enables the agent to solve the task.”; [b00070-92395edde5] “The verified curriculum improves the runtime frontier as well”
- **Acceptance hardening is necessary because proof success alone can admit implementations that satisfy the formal contract while violating the intended kernel structure.**
  - Evidence: [b00072-c64c39baf1] “Passing the Verus contract is necessary, but it does not always mean the agent solved the task we intended.”; [b00075-dac5bb96aa] “Failure modes that can be specified mechanically are promoted to deterministic gates”

## Results

- **Across four held-out targets, teacher-curated curricula reached about a 2.9× output-token speedup over no curriculum, while the lowest displayed normalized total cost was about 0.48×, or 52% lower, including curriculum prefill and generation.**
  - Context: This is the principal Opus 4.6 efficiency result for the time-optimized curriculum comparison.
  - Evidence: [b00054-4c4fe5342d] “about a 2.9× output-token speedup over no curriculum across the four held-out targets.”; [b00067-7fe7c4c669] “the lowest displayed normalized total cost is about 0.48× the no-curriculum cost, or 52% lower.”
- **The fitted scaling exponent was 0.41 for the teacher-curated curriculum and 0.26 for the random-kernel curriculum, with the authors interpreting this as an aggregate trend rather than a universal per-target exponent.**
  - Context: The fit compares the decay of log-excess speedup against curriculum size for Opus 4.6.
  - Evidence: [b00056-bfe426ceee] “0.41 for the teacher-curated curriculum versus 0.26 for the random-kernel curriculum.”; [b00056-bfe426ceee] “We interpret this as an aggregate trend over the held-out targets, not as a claim that every target shares the same exponent or saturation point.”
- **Spec lift had correlation r=0.95 with downstream Opus 4.6 log speedup, and the greedy curriculum constructed from it exceeded the random-kernel curriculum at every token budget.**
  - Context: The score is computed before target search using GLM 5.3 Flash; downstream searches use Opus 4.6.
  - Evidence: [b00064-d38f2d9d8d] “spec lift is strongly correlated with downstream Opus 4.6 log speedup (r=0.95)”; [b00064-d38f2d9d8d] “Figure 4b shows that the resulting curriculum’s log-speedup AUC (which rewards reaching larger speedup early) grows with the token budget, exceeding the random kernel curriculum at every budget.”
- **For the largest teacher-curated comparison, total output fell from 1.000 to 0.374, a 62.6% reduction; reasoning fell from 0.869 to 0.287 and accounted for 93.0% of the total output reduction.**
  - Context: This analysis uses task-wise normalization and a selected Opus 4.6 trajectory sample for reasoning-topic attribution.
  - Evidence: [b00353-1c1f90e750] “Total output falls from 1.000 to 0.374, a 62.6% reduction under this task-wise normalization.”; [b00353-1c1f90e750] “Reasoning falls from 0.869 to 0.287, accounting for 93.0% of the total output reduction.”
- **The shared teacher curriculum did not transfer uniformly to six additional held-out tasks: random kernels outperformed it on mul and relu at larger curriculum budgets, and the relative ordering changed with budget on gemv.**
  - Context: This is a negative transfer result from the additional-task ablation, not a claim that the teacher curriculum was worse on every additional target.
  - Evidence: [b00321-a17e1e9744] “random kernels outperform it on mul and relu at larger curriculum budgets, and the relative ordering changes with budget on gemv.”

## Experimental evaluation

### Datasets

- The main evaluation uses an 18-kernel train pool and four principal held-out targets: layernorm, max, batchnorm2d, and depthwise_conv.
  - Evidence: [b00038-acc174c860] “the following held-out target kernels: layernorm, max, batchnorm2d, and depthwise_conv.”; [b00038-acc174c860] “the following set of 18 train kernels”
- An additional transfer evaluation uses six more held-out tasks: clamp, gemv, mean, mul, relu, and silu.
  - Evidence: [b00320-c1a49936e0] “we extend the two-iteration Opus 4.6 evaluation to six additional held-out tasks: clamp, gemv, mean, mul, relu, and silu.”

### Baselines

- No curriculum, seeded random kernel curricula, and unrelated verified Rust/Verus snippets are the principal controls.
  - Evidence: [b00041-6e531ca808] “No curriculum No examples or memories are provided”; [b00041-6e531ca808] “Random kernel curriculum Seeded random draws from the 18 train kernels”; [b00041-6e531ca808] “Random Rust code Unrelated verified Rust/Verus snippets”
- The target-solution oracle is used as an upper-bound diagnostic rather than an ordinary curriculum.
  - Evidence: [b00054-4c4fe5342d] “The target-solution (oracle) marker supplies a verified implementation of the target task itself as context, and is included as an upper-bound diagnostic.”

### Metrics

- Primary search metric: generated output tokens to the first accepted verified solution, including reasoning and model-generated tool-call tokens.
  - Evidence: [b00043-3d3c5d52e9] “the number of generated output tokens in the transcript prefix ending at the first accepted solution.”; [b00043-3d3c5d52e9] “This includes reasoning/thinking tokens and model-generated tokens used for tool calls”
- Secondary metrics include log speedup, normalized total USD cost including curriculum prefill, solve rate, simulated runtime, and measured NKI latency.
  - Evidence: [b00067-7fe7c4c669] “This accounting includes the inference cost paid during target solving, including curriculum prefill and agent generation.”; [b00298-81ce41a150] “The plotted NKI timing is the arithmetic mean of the three per-shape benchmark means.”

### Ablations

- The paper varies curriculum selection and content through teacher-curated, length-ordered, random, embedding-based, target-material, contrast-derived-memory, proof-content, speclemma, and additional held-out-task conditions.
  - Evidence: [b00244-f4e5cac841] “Teacher-curated kernel curriculum (length-ordered)”; [b00244-f4e5cac841] “Titan embedding retrieval / Qwen3 embedding retrieval”; [b00324-7abcf732cb] “Figures 20 and 21 ablate the content of each curriculum example”
- The paper compares Opus 4.6 with Haiku 4.5 and reports standard and time-optimized run families.
  - Evidence: [b00036-61f1d797d3] “experiments use Opus 4.6 with high reasoning effort; we additionally report results for Haiku 4.5”; [b00324-7abcf732cb] “standard Opus 4.6 runs, as opposed to the time-optimized runs”

### Negative results

- For Haiku 4.5, two targets never solve without curriculum, making the no-curriculum baseline undefined for those targets; imputed-baseline magnitudes depend on the assumed success floor.
  - Evidence: [b00057-43d81abc0b] “On the other two, Haiku 4.5 never solves, so the baseline is undefined”; [b00310-ff164d9bf7] “The magnitudes, however, grow as pmin shrinks”
- The teacher-curated fit for Haiku 4.5 is not informative because the curve plateaus early.
  - Evidence: [b00308-6b4e2377be] “The teacher-curated curve plateaus early, so its fit is not informative (R2≈0).”
- The shared teacher curriculum does not uniformly transfer to additional held-out tasks.
  - Evidence: [b00321-a17e1e9744] “the shared teacher curriculum’s advantage over random kernel curricula does not transfer uniformly.”


## Limitations

- The primary evaluation is narrow: four main targets within one Rust/Verus-to-NKI substrate, so external validity to harder kernels, other hardware, and other verifiers is unresolved.
  - Evidence: [b00078-3cbc5d5afd] “we evaluate targets within the current Rust/Verus-to-NKI substrate.”; [b00080-1f855cb25e] “This would enable evaluation on more difficult held-out kernels”
- The formal proof does not establish correctness of the Python NKI translation, compiler lowering, hardware scheduling, or exact floating-point execution.
  - Evidence: [b00133-cc82dd752d] “It does not by itself prove that a Python NKI translation, the Neuron compiler, hardware scheduling, or exact IEEE floating-point execution on hardware is correct.”
- The scaling-law interpretation is not uniformly valid for weaker agents that exhaust the budget or never solve.
  - Evidence: [b00057-43d81abc0b] “Weaker agents such as Haiku 4.5 often violate this assumption, frequently exhausting the budget without solving”
- The reasoning-topic attribution is descriptive and response-level, not an exact causal partition of hidden reasoning tokens.
  - Evidence: [b00355-76e5ca64a3] “The dominant-topic analysis is consequently descriptive: it does not identify an exact semantic partition of hidden reasoning or establish which reasoning process caused the savings.”
- Construction cost for the curriculum pool is excluded from the reported total solve cost.
  - Evidence: [b00067-7fe7c4c669] “It does not include the one-time cost of constructing the curriculum pool.”

## Reproducibility

**Status:** partial

The methodological description is unusually detailed, including fixed budgets, model identifiers, curriculum construction, guardrails, and accounting rules. Reproduction remains partial because the supplied document blocks do not contain the executable artifacts or raw data required for an independent rerun.

**Available artifacts**

- The document specifies the agent models and identifiers.
- The document specifies the train/test split, curriculum types, ladders, acceptance rubric, token accounting, and runtime protocols.
- The document describes the AutoHelix initial project state and references representative curriculum files.
- The document provides detailed timing configurations and aggregation procedures.

**Missing pieces**

- No executable code, raw trajectory data, curriculum manifests, model outputs, or acceptance logs are supplied in the provided blocks.
- The exact numerical data behind most plotted curves and reported aggregate estimates are not included.
- The paper does not provide enough supplied material to independently rerun the full experiment or verify all figure-level statistics.

## AIDB assessment

- Novelty: The paper presents a distinctive empirical framing of verified code-generation memory as a scaling-law problem, combining curriculum composition, formal acceptance, output-token search cost, and an offline specification-likelihood score.
- Usefulness: High for research on verifier-guided agents and test-time memory selection. The strongest practical signal is that task-relevant memory improves efficiency, weaker-agent solve rates, and executable-kernel search outcomes, while the transfer ablation warns against assuming one shared curriculum generalizes.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons and explicit guardrails support the central within-benchmark conclusions. Confidence is moderated by the small task scope, model-specific evaluation, incomplete raw artifacts, undefined weaker-agent baselines on some targets, and non-uniform transfer.

## Uncertainties

- **Whether the observed exponent reflects a stable law beyond the measured curriculum range is unclear.** — A fitted power law over a limited range may describe local saturation behavior rather than a general scaling principle.
  - Evidence: [b00010-b43bac6595] “over the range we test (up to about 60k context tokens)”; [b00056-bfe426ceee] “an aggregate trend over the held-out targets”
- **The causal mechanism behind reasoning-token savings is not established by the topic labels.** — The paper associates savings with proof development, but the attribution is response-level and does not identify the process causing the reduction.
  - Evidence: [b00355-76e5ca64a3] “does not identify an exact semantic partition of hidden reasoning or establish which reasoning process caused the savings.”
- **It is unresolved whether spec lift remains predictive when the scoring model, target family, or curriculum pool changes.** — The score uses GLM 5.3 Flash as a proxy while downstream searches use Opus 4.6, so portability of the selector is not demonstrated.
  - Evidence: [b00060-c72f77af51] “we use GLM 5.3 Flash (glm-5.3-flash-fp8) for likelihood scoring as a proxy.”; [b00059-42769e6bcd] “The x-axis score is computed with GLM 5.3 Flash, while the downstream speedups are measured using Opus 4.6 searches.”

## Open questions

- Does the curriculum scaling relationship persist for harder fused kernels and a broader operation set?
- How much of the observed benefit survives when curriculum construction cost is amortized over a realistic workload?
- Can spec lift select curricula robustly across different scoring models and search agents?
- Would adaptive curricula that add examples during solving outperform the fixed curricula studied here?
- How do curriculum benefits compare with beam search or communicating parallel agents at equal total token and communication budgets?

## Proposed AIDB experiments

- **Hypothesis:** The teacher-curated curriculum’s advantage over random selection decreases on target families that differ structurally from the curation tasks.
  - Baseline: Random kernel curriculum with matched cumulative token budgets.
  - Primary metric: Mean log speedup over no curriculum on a newly held-out target set, with target-level confidence intervals.
  - Stop condition: Stop after a preregistered target set and fixed trajectory count are completed; reject the hypothesis if the teacher curriculum is not worse than random on at least one structurally distant target family.
- **Hypothesis:** Spec lift remains predictive of downstream speedup when the scoring model and search agent are changed.
  - Baseline: Random curriculum ordering and embedding-similarity ordering at matched token budgets.
  - Primary metric: Correlation between pre-search spec lift and downstream log speedup, reported separately for each scorer–agent pairing.
  - Stop condition: Stop after evaluating all scorer–agent pairings on the same held-out targets; treat the selector as non-robust if correlation is near zero or reverses sign in a majority of pairings.
- **Hypothesis:** Adaptive curricula reduce total token cost more than fixed curricula when both are charged for every supplied token.
  - Baseline: Best fixed teacher-curated curriculum size selected using the paper’s prefill-inclusive cost criterion.
  - Primary metric: Total output plus prefill tokens to first accepted solution, alongside solve rate at the fixed per-trajectory budget.
  - Stop condition: Stop after equalized compute across conditions; require adaptive curriculum to improve the primary metric without reducing acceptance validity or executable-kernel quality.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:37.558797+00:00`
- Document SHA-256: `c139714408d36d007cbb153189738e2f69b91f43383759fbdd0dd4b319a8e0c6`
- Metadata SHA-256: `e037e3e197596359a184a4a3c6f33cfdf34cc5adc165535d9c2d8e50ac68eeed`
- Blocks: 365
- Deterministic repair attempts: 0
