# Remember the Decision, Not the Description: A Rate-Distortion Framework for Agent Memory

## Executive summary

The paper frames bounded agent memory as decision-centric rate-distortion: histories may be merged when they share an approximately optimal action, not merely when they are descriptively similar. DeMem maintains K runtime states and refines partitions only on certified decision conflicts, with regret bounds separating compression, learning, and certification costs. Across synthetic diagnostics and conversational benchmarks, DeMem improves decision quality under matched budgets, including LoCoMo overall scores of 0.911 and 0.920 for GPT-4o-mini and GPT-4.1-mini, and LongMemEval scores of 0.853 and 0.896. The strongest mechanism evidence is the ablation and support audit, but the practical split trigger has 0.63 recall and the theory assumes deterministic answer-time decisions and stationary rewards.

## Problem

**Statement.** Long-horizon agents must answer from earlier interactions while access to history is restricted by a fixed runtime memory budget. The paper argues that descriptive similarity is an inadequate criterion because memory should preserve distinctions required for downstream decisions.

**Why it matters.** The stated mismatch is empirically consequential: descriptive similarity has weak evidence-compatibility association, and description-based retrieval recovers less gold evidence than DeMem under matched budgets.

**Scope.** The formal model is a contextual bandit with query-aware deterministic encoding into K runtime states. Experiments cover a synthetic Decoupled Bandit, LoCoMo, LongMemEval, MemoryArena, and supplementary backbone and mechanism studies.

## Method

The paper defines decision distortion as the loss from acting on a compressed state rather than full history, derives a rate-distortion frontier and exact forgetting boundary, then proposes DeMem, an online learner that certifies incompatibility and partitions contexts into at most K slots.

### Key components

- Query-aware encoder and deterministic decision rule over K runtime memory states.
- Exact forgetting boundary based on existence of a shared epsilon-optimal action.
- Decision covering and packing bounds for required memory states.
- Certified cannot-link relations from lower confidence certificates.
- Epoch-level greedy graph coloring with cluster-radius certification.
- UCB learning over memory states plus context-level certification exploration.
- Slot-based language-agent realization with routing, bounded slot contents, and answer generation.

### Assumptions

- Answer-time contexts are sampled i.i.d.; the assumption is over decision instances rather than dialogue turns.
- The static memory-distortion frontier uses deterministic encoders and deterministic decision rules.
- The main regret guarantee assumes a fixed reward function.
- The language-agent implementation uses deterministic decoding.
- The practical benchmark split trigger is candidate-restricted and based on held-out answer-level feedback.

## Main claims

- **The exact forgetting criterion is decision-theoretic: a set of histories can share one state at distortion epsilon exactly when one action is epsilon-optimal for every history in the set.**
  - Evidence: [b00052-b89f0fa7c0] “There exists a∈𝒜 with Δq​(h,a)≤ϵ for all h∈C.”; [b00054-c33fef2829] “There exists a one-state encoder on C and a deterministic decision rule whose worst-case distortion over C is at most ϵ.”
- **DeMem splits only when data certify that contexts cannot safely share a near-optimal action, using a one-sided cannot-link relation.**
  - Evidence: [b00082-619881021d] “split a memory state only when the data certify that some pair of contexts inside it cannot safely share a near-optimal action.”; [b00089-f5329031f6] “Whenever d¯t​(x,x′)>ϵ, the data certify that x and x′ cannot share any memory state whose cluster radius is at most ϵ.”
- **The theoretical regret upper bound separates realized compression error, statistical learning over K states, and context-level certification exploration.**
  - Evidence: [b00103-ab7d04231e] “Reg⁡(T)≤T⋅O⁡(ϵ¯Tcert)+O~​(A​K​T)+O⁡(A​NT​BT​(γ)).”; [b00104-8866ef7d20] “The three terms correspond to realized compression error, statistical learning over K memory states, and context-level certification exploration”
- **The optimal K-state partition problem is computationally hard even when the reward matrix is known.**
  - Evidence: [b00078-4480cc6c49] “deciding whether ϵ∞⋆​(K)≤ϵ is NP-complete.”; [b00296-a2d9b23261] “finding a K-state partition whose clusters each admit a shared low-distortion action is NP-hard.”
- **The implementation explicitly distinguishes memory control from downstream task decisions and realizes the abstract state through slots, routing, and a conditioned policy.**
  - Evidence: [b00468-9c32617352] “The implementation contains three modules:”; [b00469-64eeede669] “Memory slots {𝒮k}k=1K storing compressed state information.”; [b00471-a088f37285] “Router eθ​(xt)∈[K] selecting a slot identity.”; [b00473-f440db7ea9] “Policy πϕ, whose downstream behavior is conditioned on the selected slot and its maintained state realization.”

## Results

- **On LoCoMo, DeMem has the highest overall score for both reported backbones: 0.911 with GPT-4o-mini and 0.920 with GPT-4.1-mini.**
  - Context: Main LoCoMo comparison under the shared benchmark protocol.
  - Evidence: [b00130-088f38bd32] “GPT-4o-mini FullContext”; [b00130-088f38bd32] “DeMem 0.919±0.031 0.868±0.043 0.847±0.042 0.932±0.018 0.911±0.040 ”; [b00130-088f38bd32] “GPT-4.1-mini FullContext”; [b00130-088f38bd32] “DeMem 0.921±0.039 0.908±0.040 0.831±0.048 0.935±0.037 0.920±0.038”
- **On LongMemEval, DeMem again has the best overall score on both backbones: 0.853 for GPT-4o-mini and 0.896 for GPT-4.1-mini.**
  - Context: The table reports mean LLM-judge scores over five runs, with category-level standard deviations and overall confidence-interval half-widths.
  - Evidence: [b00734-5e77197f3f] “GPT-4o-mini Full Context”; [b00734-5e77197f3f] “DeMem 0.901±0.042 0.812±0.048 0.867±0.045 0.837±0.043 0.846±0.050 0.929±0.040 0.853±0.046 ”; [b00734-5e77197f3f] “GPT-4.1-mini Full Context”; [b00734-5e77197f3f] “DeMem 0.930±0.039 0.885±0.044 0.917±0.041 0.875±0.040 0.885±0.047 0.936±0.038 0.896±0.043”
- **On MemoryArena, DeMem reaches the highest average success rate, 0.24, versus 0.20 for RAG, 0.16 for Long Context, and 0.14 for Mem0.**
  - Context: The comparison uses Success Rate across five task categories under the benchmark protocol.
  - Evidence: [b00739-f9eee4446f] “DeMem (Ours) 0.08 0.68 0.03 0.05 0.52 0.27 0.16 0.29 0.39 0.55 0.67 0.24”; [b00740-355262da65] “DeMem obtains the highest average success rate across the five SR-based categories, with an Avg SR of 0.24 compared with 0.20 for RAG, 0.16 for Long Context, and 0.14 for Mem0.”
- **The LoCoMo mechanism audit shows DeMem with the highest support purity and coverage and the lowest conflict and contamination: 0.394, 0.825, 0.273, and 0.241, respectively.**
  - Context: These are support-level metrics on an annotated LoCoMo subset under a matched answer stack; DeMem also has Judge Mean 0.914.
  - Evidence: [b00793-a2ceb0026e] “DeMem (Ours) 0.394 0.273 0.825 0.241 0.914”; [b00794-c4f562917e] “DeMem achieves the highest support purity and gold-support coverage, while simultaneously attaining the lowest within-slot conflict and support contamination.”
- **The certified split trigger is selective but incomplete: split precision is 0.85 and split recall is 0.63, while only 4.6% of routing events trigger a split.**
  - Context: This is a consequential validity result: the method favors avoiding unnecessary splits, but misses a substantial fraction of annotated conflicts.
  - Evidence: [b00847-6dca166d0f] “Splits / routing events 4.6%”; [b00851-86bac40dc4] “Metric Value Split Precision 0.85 Split Recall 0.63”; [b00853-1de081b76d] “Recall is moderate at 63%: roughly one in three genuine evidence conflicts is not detected”

## Experimental evaluation

### Datasets

- Decoupled Bandit synthetic environment with descriptive representations and latent decision identities that are intentionally only partially aligned.
  - Evidence: [b00124-445a033218] “We use a Decoupled Bandit in which each context has a descriptive representation and a latent decision identity that are intentionally misaligned”
- LoCoMo, LongMemEval, and MemoryArena conversational or agentic memory benchmarks.
  - Evidence: [b00126-51f6f8776b] “We evaluate on LoCoMo [22], LongMemEval [41], and MemoryArena [10]”
- Annotated LoCoMo subsets for support-level audits, partition intervention, approximation-bridge validation, and split auditing.
  - Evidence: [b00779-1be4feaff3] “We construct an annotated subset of LoCoMo in which each evaluation instance is associated with a gold support set”; [b00843-c4640cf35f] “We then assess split quality using the gold support annotations from the annotated LoCoMo subset”

### Baselines

- Synthetic baselines: unconstrained Oracle, CLUB-style online clustering, Feature-KMeans, Feature-RAG, epsilon-greedy feature clustering, and Random Partition.
  - Evidence: [b00124-445a033218] “Baselines include an unconstrained Oracle, CLUB-style online clustering [7], description-aware methods (Feature-KMeans, Feature-RAG, ϵ-greedy feature clustering), and a Random Partition control.”
- Conversational baselines: FullContext, RAG, LangMem, Mem0, Zep, Nemori, EMem-G, and Mnemis.
  - Evidence: [b00126-51f6f8776b] “against FullContext, RAG [18], LangMem [15], Mem0 [3], Zep [30], Nemori [24], EMem-G [52], and Mnemis [39].”
- Feedback-aware baselines: MemSkill and MemAct.
  - Evidence: [b00951-73970c91c7] “we additionally compare against two methods whose memory policies are shaped by downstream task signals or memory actions: MemSkill and MemAct.”

### Metrics

- Cumulative regret, empirical memory-distortion curves, and mismatch-severity sweeps in the synthetic environment.
  - Evidence: [b00124-445a033218] “We report cumulative regret, an empirical memory–distortion curve (varying K), and a mismatch-severity sweep”
- Benchmark answer scores from two held-out LLM judges, binary on LoCoMo and graded on LongMemEval.
  - Evidence: [b00126-51f6f8776b] “Answers are scored by two held-out LLM judges, gpt-4o-mini and gpt-4.1-mini (binary on LoCoMo, graded on LongMemEval)”
- MemoryArena Success Rate, Progress Score, and sub-task Progress Score.
  - Evidence: [b00737-b70b34a437] “SR denotes Success Rate (binary task completion), PS denotes Progress Score (partial completion), and sPS denotes sub-task Progress Score.”
- Support purity, within-slot conflict rate, gold-support coverage, support contamination, and Judge Mean.
  - Evidence: [b00781-8de3b8750d] “compute four support-level metrics:”; [b00782-d1490fdc01] “Support Purity (↑): the average purity of gold support facts within the selected memory state.”; [b00784-cd322a8976] “Within-slot Conflict Rate (↓): the fraction of co-routed items inside the selected memory state whose gold supports are mutually incompatible for the downstream question.”

### Ablations

- The paper ablates dynamic splitting, heuristic/aggressive/random splitting, feature-based routing, and description-only summaries.
  - Evidence: [b00766-35a26e3c61] “(i) no dynamic splitting, (ii) heuristic splitting, (iii) aggressive splitting, (iv) random splitting, (v) feature-based routing, and (vi) description-only memory summaries.”
- All reported component ablations degrade performance; heuristic, aggressive, and random split variants underperform certified splitting.
  - Evidence: [b00139-89c6e9abf6] “Figure 3(b) shows that all ablations degrade performance.”; [b00139-89c6e9abf6] “heuristic, aggressive, and random split variants all underperform the certified split rule.”
- DeMem-Core retains slot structure, routing, and certified refinement and reaches an overall LoCoMo score of 90.8.
  - Evidence: [b00568-b47a1be829] “This variant keeps the same budgeted slot structure, routing mechanism, and conflict-driven refinement rule”; [b00572-79b31989f9] “DeMem-Core reaches an overall LoCoMo score of 90.8.”

### Negative results

- The practical split trigger has moderate recall: 0.63, meaning some genuine conflicts remain undetected.
  - Evidence: [b00851-86bac40dc4] “Metric Value Split Precision 0.85 Split Recall 0.63”; [b00853-1de081b76d] “roughly one in three genuine evidence conflicts is not detected”
- When all K slots are active, witnesses above the saturation threshold are logged but not split, so conflicts can remain unresolved.
  - Evidence: [b00529-8f8532ac19] “witnesses that still exceed this threshold are logged in 𝒞sat, but the corresponding split is not executed.”; [b00530-569c9e2e2c] “Conflicts discovered after capacity saturation may therefore remain unresolved”
- Description similarity is statistically significant on the full sample but has negligible discriminative power, with AUC 0.548.
  - Evidence: [b00879-e51de70c1b] “All pairs 0.103 < 0.01 0.548”; [b00880-afe40f5d57] “AUC =0.548, only slightly above random ranking.”


## Limitations

- The main theory assumes deterministic answer-time encoders and decision rules, so its frontier does not directly cover stochastic deployed answer policies.
  - Evidence: [b00205-9f08e44dd9] “The memory-distortion frontier in the main text is defined over deterministic encoders and deterministic decision rules.”
- The principal regret analysis assumes a fixed reward function; non-stationary extensions require restart assumptions and leave adaptive change detection open.
  - Evidence: [b00438-5682a2b10e] “The regret guarantees of Section 4.2 assume a fixed reward function μ.”; [b00463-183c22fb25] “Providing sharp adaptive guarantees for DeMem requires a separate change-detection analysis, which we leave to future work.”
- The benchmark implementation uses a candidate-restricted answer-conflict test rather than the full online feedback setting.
  - Evidence: [b00578-c977d9ea79] “We therefore instantiate the same one-sided refinement principle using candidate-restricted answer-conflict scoring”
- The practical trigger is conservative and misses conflicts, while slot saturation prevents further splitting.
  - Evidence: [b00853-1de081b76d] “The system deliberately favors avoiding unnecessary splits (high precision) over catching every conflict (high recall)”; [b00530-569c9e2e2c] “Conflicts discovered after capacity saturation may therefore remain unresolved”
- The realistic benchmark evaluation relies primarily on LLM judges, despite a 150-instance human-agreement study.
  - Evidence: [b00126-51f6f8776b] “Answers are scored by two held-out LLM judges”; [b00895-5de2aa3bd3] “we randomly sample 150 evaluation instances from the LoCoMo test set”

## Reproducibility

**Status:** partial

The document provides substantial methodological and evaluation detail, but the supplied material does not establish end-to-end executable reproducibility.

**Available artifacts**

- Formal definitions, theorem statements, proof sketches, algorithm descriptions, benchmark protocols, ablation variants, and evaluation tables are supplied in the document.

**Missing pieces**

- No code repository or executable implementation is supplied in the provided blocks.
- Exact prompt templates and implementation details are referenced in appendices but not fully included as executable artifacts.
- The supplied blocks do not establish availability of raw outputs, seeds, or complete configuration files.

## AIDB assessment

- Novelty: High. The paper’s central contribution is a decision-centric rate-distortion formulation for runtime agent memory, including an exact forgetting boundary, memory-distortion frontier, and certified online refinement.
- Usefulness: High for systems constrained by answer-time memory budgets. The controlled mismatch experiment, matched-budget benchmark results, ablations, and partition audits connect the abstraction to practical memory organization.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence is internally coherent and broad, with strong controlled comparisons and mechanism audits. Confidence is tempered by incomplete executable artifacts, dependence on LLM-judge evaluation, conservative split recall, and the gap between the formal online model and one-pass conversational implementation.

## Uncertainties

- **How much of the benchmark gain is attributable to decision-aware partitioning versus the richer full-system realization remains only partially isolated.** — DeMem-Core supports a substantial contribution from slot organization, but the full system also includes routing and realization choices.
  - Evidence: [b00576-311e5b9aa1] “The full implementation improves further by using richer slot realizations and a stronger generation-time use of the selected memory state”
- **The practical trigger’s 0.63 recall leaves unresolved how performance changes when missed conflicts accumulate under longer horizons or tighter budgets.** — Missed conflicts can remain merged, and saturation can prevent later correction.
  - Evidence: [b00851-86bac40dc4] “Split Recall 0.63”; [b00530-569c9e2e2c] “Conflicts discovered after capacity saturation may therefore remain unresolved”
- **The reported theory-to-system bridge depends on benchmark-specific answer-level feedback and candidate sets.** — Generalization to other tasks, feedback channels, and stochastic policies is not directly established by the supplied evidence.
  - Evidence: [b00581-f0473ac0ee] “In our main experiments B=2, corresponding to two held-out feedback scorers:”; [b00578-c977d9ea79] “One-pass conversational benchmarks such as LoCoMo provide an answer-level evaluation interface under deterministic decoding.”

## Open questions

- How does DeMem perform with genuinely stochastic answer policies or non-deterministic tool-use decisions?
- How should the memory budget and split threshold be selected when the reward structure drifts continuously or adversarially?
- What is the performance and computational cost when the number of observed contexts makes pairwise conflict testing impractical?
- How sensitive are the gains to judge calibration, answer-generation backbone, and candidate-set construction?
- Can the system recover missed conflicts after slot saturation without violating the fixed runtime budget?

## Proposed AIDB experiments

- **Hypothesis:** Decision-aware refinement improves accuracy over semantic retrieval most when descriptive similarity is weak, while preserving the same injected-memory budget.
  - Baseline: Cosine top-k retrieval and DeMem under identical final answer-context character budgets, with mismatch severity swept from aligned to strongly misaligned.
  - Primary metric: Answer accuracy and gold-evidence recall as functions of mismatch severity.
  - Stop condition: Stop after five independent runs per condition and report the hypothesis as unsupported if DeMem does not exceed cosine top-k on both primary metrics in the high-mismatch regime.
- **Hypothesis:** Improving conflict recall yields larger gains than enriching slot realization when routing is the dominant implementation error.
  - Baseline: Full DeMem, a calibrated higher-recall split trigger, and a richer-summary variant, all under the same K-slot and answer-time budgets.
  - Primary metric: Overall answer accuracy, split recall, routing error, and state-realization error.
  - Stop condition: Stop if the higher-recall trigger does not reduce routing error or improve accuracy relative to full DeMem, or if it exceeds the fixed K-slot budget.
- **Hypothesis:** A post-saturation repair mechanism can reduce unresolved conflict without increasing memory footprint.
  - Baseline: Current threshold-based split suppression after all K slots are active.
  - Primary metric: Accuracy, within-slot conflict rate, and unresolved-conflict rate at fixed K and fixed injected-memory budget.
  - Stop condition: Stop if repair does not reduce within-slot conflict rate while maintaining or improving answer accuracy across five runs.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:36.234877+00:00`
- Document SHA-256: `a6c040219bee6932cc7d98d49f7d2e7707ac2dfbeafbc25124fd19e532ab0ef2`
- Metadata SHA-256: `1bd8568078fbd259b8f2960cc054c5b8386bd2f9c86bd6b4909be447c0879fc8`
- Blocks: 970
- Deterministic repair attempts: 0
