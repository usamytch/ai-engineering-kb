# T-MEM: Version-Aware Evidence Retrieval for Long-Term LLM Agent Memory

## Executive summary

T-MEM reframes long-term agent-memory retrieval as construction of an evidence context for the user’s current state. It combines canonicalized atomic facts, semantic slots, fact families, version chains, structured constraints, adaptive structural–semantic retrieval, event packaging, and retrieval-support confidence. On LoCoMo and LongMemEval-S, the paper reports the strongest overall performance, including relative gains of 6.3% and 18.9% over the strongest baselines. Ablations associate the largest trustworthiness losses with removing family versioning, structural retrieval, or confidence. The main validity concerns are reliance on GPT-4o judging, incomplete reporting of statistical uncertainty and implementation details, and limited benchmark coverage.

## Problem

**Statement.** The paper addresses retrieval from interaction histories where facts can be revised, coexist under different scopes, or become obsolete. Semantic relevance alone can return records that are topically relevant but no longer valid for the current state.

**Why it matters.** The stated failure modes include missing necessary evidence, mixing an earlier fact with its replacement, and answering when the memory is insufficient. The paper therefore treats retrieval trustworthiness as evidential adequacy, internal coherence, and boundary awareness.

**Scope.** The supplied document evaluates T-MEM on LoCoMo and LongMemEval-S, using two primary LLM backbones and an additional Qwen3 experiment. The focus is long-term conversational memory retrieval and answer support, not general-purpose retrieval.

## Method

T-MEM has two coupled components: version-aware memory organization and dual-channel evidence retrieval. It writes atomic facts into structured records, semantic slots, fact families, and version chains; grounds queries into symbolic constraints; combines structural and semantic retrieval; packages selected facts with source events; and produces a retrieval-evidence confidence signal.

### Key components

- Atomic fact extraction from temporally ordered events, with subject, predicate, object, time, polarity, scope, and write-operation semantics.
- Cluster-conditioned Semantic Canonicalization before slot assignment to reduce synonym-induced slot fragmentation and erroneous merging.
- Semantic slots and fact families that group records describing the same normalized state variable.
- Version operations that merge, add, update, revoke, or complete records and maintain active heads and prev/next chains.
- Query grounding into subject, predicate, object, scope, and status constraints.
- Structural retrieval over fields and version status, combined with lexical and dense semantic retrieval.
- Adaptive fusion whose structural weight depends on query determinability.
- Event-aware packaging of selected facts with validity status and local interaction context.
- Retrieval-support confidence based on grounding, coverage, ranking determinacy, and state–time consistency, used to calibrate answering or abstention.

### Assumptions

- The supplied blocks do not state how atomic-fact extraction, query grounding, dense retrieval, or judge prompts were calibrated across datasets.
- The method assumes normalized structural fields and version operations reliably identify whether records confirm, coexist, or supersede one another; the supplied evaluation does not directly measure these intermediate decisions.
- The confidence score is explicitly described as evidence support rather than answer correctness.

## Main claims

- **The paper’s central formulation is to retrieve a query-specific evidence context rather than only semantically relevant records.**
  - Evidence: [b00028-1c0ada2be6] “T-MEM produces two outputs: a query-specific evidence context Eq and a retrieval confidence score cq.”; [b00011-f38842ba44] “T-MEM formulates retrieval as constructing an evidence context”
- **Version-aware organization is intended to distinguish current, outdated, and conflicting evidence within a semantic slot.**
  - Evidence: [b00042-fd07a9746f] “allowing the system to distinguish current evidence, outdated evidence, and conflicting evidence.”; [b00039-6eb89a931d] “their temporal and operational relations determine whether they confirm, coexist with, or supersede one another.”
- **The retrieval confidence signal is designed to support answer-versus-abstain decisions under insufficient or inconsistent evidence, not to estimate answer correctness directly.**
  - Evidence: [b00066-8659b62a79] “helping the model distinguish evidence-sufficient states from undersupported states and calibrate the decision between answering and abstaining.”; [b00154-c042e8dbe7] “This confidence does not represent the probability that the answer itself is correct.”
- **The authors define trustworthiness through evidential adequacy, internal coherence, and boundary awareness.**
  - Evidence: [b00014-855ade3c35] “characterize retrieval trustworthiness along three dimensions: evidential adequacy, internal coherence, and boundary awareness.”; [b00081-63eb3d9957] “we evaluate LoCoMo from three dimensions: evidential adequacy, internal coherence, and boundary awareness.”

## Results

- **On LoCoMo, T-MEM reports Overall scores of 85.46 with GPT-4o-mini and 90.78 with GPT-4.1-mini; the table caption states that scores are LLM-as-a-Judge scores and higher is better.**
  - Context: Main benchmark comparison across four question types.
  - Evidence: [b00067-6c9a20f034] “T-MEM (Ours) 80.14 (↑ 10.8%) 81.31 (↑ 9.2%) 70.83 (↑ 6.2%) 90.49 (↑ 2.4%) 85.46 (↑ 5.5%)”; [b00067-6c9a20f034] “T-MEM (Ours) 87.23 (↑ 6.5%) 90.03 (↑ 16.1%) 73.96 (↓ 1.4%) 94.17 (↑ 3.7%) 90.78 (↑ 6.3%)”; [b00068-b5be5b62a5] “All metrics are reported as LLM-as-a-Judge scores (%, higher is better).”; [b00067-6c9a20f034] “GPT-4.1-mini Full-Context”
- **On LongMemEval-S, T-MEM achieves Overall scores of 79.20 with GPT-4o-mini and 79.80 with GPT-4.1-mini. The reported relative changes over the strongest baseline are 18.9% and 12.4%, respectively.**
  - Context: Main benchmark comparison over user information, multi-session, update, temporal, reasoning, and abstention-related categories.
  - Evidence: [b00075-c5c635c772] “T-MEM (Ours) 91.43 89.29 73.33 69.92 76.92 80.45 79.20 (↑ 18.9%)”; [b00075-c5c635c772] “T-MEM (Ours) 94.29 87.50 73.33 68.42 78.21 82.71 79.80 (↑ 12.4%)”; [b00076-69deaa71e3] “All metrics are reported as LLM-as-a-Judge scores (%, higher is better).”; [b00075-c5c635c772] “GPT-4.1-mini Full-Context”
- **Removing family versioning harms internal coherence most sharply. Overall falls from 85.46 to 82.27, Internal Coherence from 98.10 to 82.76, and Boundary Awareness from 89.97 to 83.28.**
  - Context: GPT-4o-mini ablation on LoCoMo.
  - Evidence: [b00097-bc42f6d1f8] “Overall decreases from 85.46 to 82.27, Internal Coherence drops from 98.10 to 82.76, and Boundary Awareness decreases from 89.97 to 83.28.”
- **Removing structural retrieval lowers Overall from 85.46 to 82.01 and lowers Evidential Adequacy, Internal Coherence, and Boundary Awareness from 81.69, 98.10, and 89.97 to 78.35, 94.08, and 86.21.**
  - Context: GPT-4o-mini ablation on LoCoMo.
  - Evidence: [b00099-244893a1db] “Overall drops from 85.46 to 82.01”; [b00099-244893a1db] “decrease from 81.69, 98.10, and 89.97 to 78.35, 94.08, and 86.21, respectively.”
- **Removing retrieval confidence leaves Overall at 84.61 versus 85.46 and leaves Evidential Adequacy and Internal Coherence at 81.69 and 98.10, but Boundary Awareness drops from 89.97 to 52.64.**
  - Context: GPT-4o-mini ablation on LoCoMo; this isolates the reported effect of confidence on unsupported-case handling.
  - Evidence: [b00100-85615543c0] “Overall decreasing only from 85.46 to 84.61.”; [b00100-85615543c0] “Boundary Awareness drops sharply from 89.97 to 52.64.”; [b00084-a6b71c2503] “T-MEM 80.14 81.31 70.83 90.49 85.46 81.69 98.10 89.97”; [b00084-a6b71c2503] “w/o Conf. 79.79 82.87 73.96 88.11 84.61 81.69 98.10 52.64”
- **T-MEM uses 2,523 context tokens and 814 ms search time with an LLM score of 85.46; Full-Context uses 23,653 tokens and scores 68.76. T-MEM without structural retrieval uses 2,439 tokens and 797 ms and scores 82.01.**
  - Context: LoCoMo efficiency comparison under GPT-4o-mini.
  - Evidence: [b00103-a011a4ea40] “Full-Context 68.76 23,653 –”; [b00103-a011a4ea40] “T-MEM w/o SR 82.01 2,439 797”; [b00103-a011a4ea40] “T-MEM 85.46 2,523 814”

## Experimental evaluation

### Datasets

- LoCoMo: 10 high-quality long conversations, each with around 600 turns, 16K tokens, and up to 32 sessions, covering long-range QA and event summarization.
  - Evidence: [b00072-f178788b2d] “LoCoMo (Maharana et al. 2024) contains 10 high-quality long conversations, each with around 600 turns, 16K tokens, and up to 32 sessions, covering long-range QA and event summarization.”
- LongMemEval-S: 500 manually constructed questions targeting information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention.
  - Evidence: [b00072-f178788b2d] “LongMemEval-S (Wu et al. 2024) contains 500 manually constructed questions targeting information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention”
- The appendix describes LongMemEval-S as approximately 115k tokens per instance with approximately 50 sessions, and includes a 30-question abstention set converted into false-premise questions.
  - Evidence: [b00197-0b78067c36] “Abstention set 30 questions are converted from other types into false-premise questions to test abstention.”; [b00197-0b78067c36] “LongMemEval-S: ∼115k tokens/instance (∼50 sessions).”

### Baselines

- The authors single out A-MEM, Nemori, Zep and two LightMem implementations. The table also includes a full-context baseline.
  - Evidence: [b00073-a9f077c72b] “Baselines. We mainly compare T-MEM with several recent and representative long-term memory methods, including A-MEM (NeurIPS 2025) (Xu et al. 2025), Nemori (ACL 2026) (Ma et al. 2026), Zep (arXiv 2025) (Rasmussen et al. 2025), LightMem (ACL 2026) (Zhang et al. 2026), and LightMem (ICLR 2026) (Fang et al. 2026).”; [b00067-6c9a20f034] “GPT-4o-mini Full-Context 72.34”
- Full-Context is explicitly presented as providing the entire dialogue history and representing the theoretical upper bound of information availability.
  - Evidence: [b00205-0ed3c87773] “Full-Context, which provides the entire dialogue history to the LLM, representing the theoretical upper bound of information availability.”

### Metrics

- The primary answer metric is an LLM-as-a-Judge score from GPT-4o, selected to assess semantic alignment rather than lexical overlap.
  - Evidence: [b00074-9091f9696b] “we adopt an LLM-as-a-Judge protocol and use GPT-4o to assess answer correctness”; [b00074-9091f9696b] “better captures semantic alignment than lexical metrics such as F1 or BLEU.”
- LoCoMo reports Multi-Hop, Temporal, Open-Domain, Single-Hop, and Overall scores.
  - Evidence: [b00067-6c9a20f034] “LLM Method 1. Multi-Hop 2. Temporal 3. Open-Domain 4. Single-Hop Overall”
- Trustworthiness metrics are Evidential Adequacy, Internal Coherence, and Boundary Awareness.
  - Evidence: [b00081-63eb3d9957] “Evidential adequacy measures whether the retrieved evidence sufficiently supports the answer, while internal coherence examines conflicts, redundancy, and state inconsistency.”; [b00081-63eb3d9957] “For boundary awareness, we use the adversarial subset of LoCoMo”

### Ablations

- w/o Family Version removes slot-level version chains and explicit status fields such as active/obsolete.
  - Evidence: [b00088-317ba36448] “removes slot-level version chains and explicit status fields such as active/obsolete.”
- w/o CSC removes cluster-conditioned semantic canonicalization and directly writes extracted facts into memory.
  - Evidence: [b00090-1ec230f82f] “removes cluster-conditioned semantic canonicalization and directly writes extracted facts into memory.”
- w/o Structural Retrieval removes the structural retrieval branch and relies only on semantic retrieval.
  - Evidence: [b00092-7fefdc74c4] “removes the structural retrieval branch and relies only on semantic retrieval.”
- w/o Conf. removes the retrieval confidence signal from answer generation.
  - Evidence: [b00094-e18a3a98d8] “removes the confidence signal Confr​e​t​(q) from answer generation.”

### Negative results

- T-MEM does not outperform all baselines on every LongMemEval-S category: under GPT-4o-mini its SS-User score is slightly lower than Zep.
  - Evidence: [b00079-7b85a6b26d] “although it does not outperform all baselines on every individual category.”; [b00079-7b85a6b26d] “its SS-User score is slightly lower than Zep.”
- Under GPT-4.1-mini on LoCoMo Open-Domain, T-MEM shows a reported relative decrease of 1.4%.
  - Evidence: [b00067-6c9a20f034] “73.96 (↓ 1.4%)”
- Removing retrieval confidence has little effect on most answer-level metrics but sharply harms Boundary Awareness.
  - Evidence: [b00100-85615543c0] “has little impact on most answer-level metrics”; [b00100-85615543c0] “Boundary Awareness drops sharply from 89.97 to 52.64.”


## Limitations

- The primary evaluation uses GPT-4o as an LLM judge, so the reported scores depend on judge behavior and the supplied blocks do not provide human agreement, judge calibration, or judge sensitivity analyses.
  - Evidence: [b00074-9091f9696b] “we adopt an LLM-as-a-Judge protocol and use GPT-4o to assess answer correctness”
- The paper reports benchmark aggregates but the supplied blocks do not state confidence intervals, variance across random seeds, statistical significance tests, or per-question distributions.
  - Evidence: [b00068-b5be5b62a5] “All metrics are reported as LLM-as-a-Judge scores (%, higher is better).”
- The supplied blocks do not expose enough implementation detail to reproduce all retrieval and extraction behavior, including the dense retriever, lexical retriever configuration, prompt contents, fixed weights, and threshold-selection procedure.
  - Evidence: [b00150-60a65d3ee3] “where G⁡(⋅) maps structural confidence to the structural weight”; [b00189-1a23f104c7] “The default thresholds are”; [b00225-44a1828918] “Appendix E Prompts”
- The evaluation coverage is narrow: the supplied results center on two conversational-memory benchmarks and a small set of primary backbones, so generalization to other domains, languages, memory stores, and query distributions remains unresolved.
  - Evidence: [b00072-f178788b2d] “We evaluate on two long-term conversational memory benchmarks.”; [b00012-108fdf2024] “We evaluate T-MEM on LoCoMo (Maharana et al. 2024) and LongMemEval-S (Wu et al. 2024) using two LLM backbones.”

## Reproducibility

**Status:** partial

The document gives a reasonably detailed conceptual and mathematical description, including version operations, canonicalization, adaptive fusion, and confidence construction. However, the supplied material omits operational artifacts and several settings needed for an independent reproduction; the appropriate status is partial. Evidence: b00111-b6b761e90d: "field normalization, event-level scope alignment, symbolic grounding, semantic slot routing, version operation, and index update"; b00081-63eb3d9957: "The complete set of evaluation queries is provided in the supplementary material."

**Available artifacts**

- Method equations and implementation-detail appendices
- Descriptions of datasets, baselines, evaluation protocol, ablations, and efficiency table
- Reported default confidence thresholds and confidence weights

**Missing pieces**

- Code and executable configuration are not supplied in the document blocks.
- Prompt text is not supplied despite an Appendix E Prompts heading.
- Retriever models, index construction, extraction model settings, random seeds, and statistical-analysis procedures are not specified in the supplied blocks.
- The complete trustworthiness query set is said to be in supplementary material, which is not supplied.

## AIDB assessment

- Novelty: The most distinctive contribution is the joint treatment of fact evolution and retrieval reliability: semantic slots and version chains constrain current-state evidence, while confidence explicitly exposes insufficient support. This is a meaningful architectural combination within the supplied evidence.
- Usefulness: The approach is useful for long-term agents where later updates can invalidate earlier records. The strongest practical signals are the large boundary-awareness degradation without confidence and the compact-context comparison against Full-Context.
- Confidence: medium
- Recommended action: read
- Rationale: The reported controlled ablations and cross-backbone benchmark results support further technical review, but confidence is moderated by judge-based evaluation, missing uncertainty estimates, incomplete reproduction artifacts, and a reported category-level regression.

## Uncertainties

- **It is unclear how much of the gain comes from version-aware state handling versus prompt, model, indexing, or retrieval-budget differences across baselines.** — Without matched component budgets and controlled retriever comparisons, the causal contribution of each design choice is difficult to isolate.
  - Evidence: [b00070-a3d84b124b] “We compare it with representative memory baselines under a unified setting”; [b00073-a9f077c72b] “Detailed baseline descriptions and implementation details are provided in Appendix C.”
- **The reported confidence signal may improve abstention behavior without improving evidence quality itself.** — The ablation shows unchanged Evidential Adequacy and Internal Coherence but a large Boundary Awareness loss when confidence is removed, suggesting a behavior-specific effect.
  - Evidence: [b00100-85615543c0] “Evidential Adequacy and Internal Coherence remain unchanged at 81.69 and 98.10”; [b00100-85615543c0] “Boundary Awareness drops sharply from 89.97 to 52.64.”
- **The paper does not establish whether the canonicalization and version-operation rules remain reliable under noisy, ambiguous, or contradictory facts beyond the benchmark settings.** — Incorrect slot merging or supersession decisions could silently remove valid evidence or preserve obsolete evidence.
  - Evidence: [b00045-7eb1888d86] “reducing the risk that synonymous expressions are assigned to different slots or that different semantic states are incorrectly merged into the same slot.”

## Open questions

- How are extraction and canonicalization errors detected or corrected when a new fact is ambiguous rather than clearly confirmatory, concurrent, or superseding?
- How sensitive are the results to the confidence thresholds and fixed fusion weights?
- Do the trustworthiness gains persist with human judgments, alternative judges, or calibrated abstention metrics?
- How does T-MEM behave on LongMemEval-M, which the appendix describes as 500 sessions and approximately 1.5M tokens?
- What are the memory construction costs, storage overheads, and update latencies relative to the reported retrieval latency?

## Proposed AIDB experiments

- **Hypothesis:** Version chains improve current-state retrieval independently of semantic retrieval quality, especially on explicit knowledge-update and temporal questions.
  - Baseline: T-MEM versus w/o Family Version, with identical extraction, retrievers, context budget, backbone, and evaluation prompts.
  - Primary metric: Overall score plus Temporal and Knowledge Update scores, with Internal Coherence as a secondary metric.
  - Stop condition: Stop if the version-chain variant does not improve the primary metric over the ablation across at least two independently seeded runs or if confidence intervals overlap the pre-registered equivalence margin.
- **Hypothesis:** Retrieval confidence primarily improves calibrated abstention rather than answer correctness on supported questions.
  - Baseline: T-MEM versus w/o Conf. on a balanced supported/unsupported test set, scored by the same backbone and judge plus human labels for abstention correctness.
  - Primary metric: Unsupported-query abstention F1 and selective risk at fixed coverage.
  - Stop condition: Stop if confidence does not reduce unsupported answering at matched coverage or if supported-answer quality falls beyond the pre-registered tolerance.
- **Hypothesis:** Adaptive structural–semantic fusion is more robust than either fixed fusion or semantic-only retrieval across query determinability levels.
  - Baseline: Adaptive T-MEM versus semantic-only, structural-only, and fixed 50/50 fusion, matched for candidate and context budgets.
  - Primary metric: Overall score stratified by structural determinability, together with retrieval latency and Boundary Awareness.
  - Stop condition: Stop if adaptive fusion fails to outperform the best fixed strategy on the primary metric across both benchmarks or exceeds the pre-registered latency budget.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:45.518136+00:00`
- Document SHA-256: `8ca32ff11f9b6f0df4ec20117dfe2eddcb173f5f9dc47a8928aa109e4de8455b`
- Metadata SHA-256: `251c93e4e93289945e778eda9c170579d4d2a6e7a09a8de4d9ab43279f61ee2d`
- Blocks: 256
- Deterministic repair attempts: 0
