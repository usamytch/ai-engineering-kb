# When Does Query Expansion Help Agent Memory? A Multi-Seed Study of Selective Expansion and Gate Reliability

## Executive summary

This paper studies Selective Query-Side Expansion (SQE), which expands agent-memory queries only when the top-1 dense score is low. Across resampled stores and 4,000 queries, SQE reaches 69.4% Recall@5 versus 68.5% for dense retrieval, but the Holm-adjusted p-value is 0.092. It reduces measured generation tokens relative to Always-Expand, while Recall@1 decreases. The fixed gate has no reliable advantage over random selection at a similar budget. Oracle analysis indicates that expansion helps only 5.3% of queries and hurts 4.2%, limiting the headroom for gating this policy. The main threats are overlapping stores, target-conditioned generated queries, exact-step relevance labels, no downstream agent outcome, and incomplete run determinism.

## Problem

**Statement.** Long-horizon software agents must retrieve stored execution traces using later natural-language questions, although the queries and memories use different registers. The paper asks whether a cheap confidence signal can decide which queries are worth expanding.

**Why it matters.** The proposed expansion adds LLM generation cost to every query unless selectively applied. The paper therefore evaluates both retrieval quality and the cost of expansion, while testing whether the gate provides value beyond selecting a similar expansion budget.

**Scope.** The study evaluates retrieval of a known target episode from SWE-smith agent steps. It does not evaluate whether retrieved memories improve downstream software-agent task success.

## Method

SQE first performs dense retrieval and reads the top-1 cosine score. If the score is below a fixed threshold, it generates hypothetical execution traces and paraphrases, retrieves probe rankings, and fuses them with the original dense ranking using Reciprocal Rank Fusion. The memory store and indices remain unchanged.

### Key components

- Dense retrieval with BAAI/bge-m3 and FAISS.
- A fixed top-1 gate with threshold τ=0.65.
- Two hypothetical traces and two paraphrases per expanded query.
- Dense and BM25 retrieval for each hypothetical trace; dense retrieval for each paraphrase.
- Reciprocal Rank Fusion over the original dense list and probe lists, returning the top 10 episodes.
- A matched random-gate control and an oracle analysis of per-query benefit.

### Assumptions

- The exact source step is the sole relevant item for each query.
- The generated evaluation question is an adequate proxy for a later agent's retrieval need.
- Recall@k is a useful intermediate signal for this task.
- A similar expansion rate makes the random gate an informative control for gate value.

## Main claims

- **SQE is a selective query-side method that leaves the memory store and indices untouched.**
  - Evidence: [b00016-4a060de6bd] “a selective, query-side-only expansion method that leaves the memory store and indices untouched”
- **The fixed top-1 gate identifies harder queries, but this does not establish that expansion helps those queries.**
  - Evidence: [b00065-8dcc8220de] “expanded queries reach 61.7% Recall@5 and non-expanded ones 75.9%”; [b00065-8dcc8220de] “This split cannot show whether expansion helps them”
- **The paper's central gate claim is negative: fixed top-1 gating does not reliably outperform random selection at a similar budget.**
  - Evidence: [b00057-3ebd0aeb78] “The fixed top-1 gate shows no reliable gain over a random gate.”; [b00058-7b35849c09] “SQE gains +0.5 points with CI [−0.2,+1.1].”
- **The maximum benefit available from perfect gating this expansion policy is limited by the small fraction of queries whose outcome changes.**
  - Evidence: [b00071-582df309c6] “Expansion helps 5.3% of queries and hurts 4.2%”; [b00071-582df309c6] “The rare changes keep the absolute gain small even under perfect selection.”

## Results

- **Across the multi-store aggregate, SQE obtains 69.4% Recall@5, compared with 68.5% for Dense-Only, for a paired difference of +0.9 points.**
  - Context: This is the primary multi-seed quality comparison.
  - Evidence: [b00054-bdac7cbccb] “Table 1 shows SQE at 69.4% Recall@5 against 68.5% for Dense-Only. The paired difference is +0.9 points with 95% CI [+0.1,+1.7] (Table 2).”
- **SQE decreases Recall@1 relative to Dense-Only, from 45.5% to 44.5%, despite the Recall@5 increase.**
  - Context: The method changes ranking quality differently at top 1 and top 5.
  - Evidence: [b00054-bdac7cbccb] “Recall@1 falls from 45.5% to 44.5%.”; [b00054-bdac7cbccb] “SQE recovers 140 targets that dense retrieval missed but loses 105 that it found”; [b00054-bdac7cbccb] “SQE’s Recall@5 has a sample standard deviation of 2.7 points”
- **SQE does not show a reliable advantage over the executed random-gate control: the difference is +0.5 Recall@5 points with a confidence interval of [-0.2,+1.1].**
  - Context: The random gate expands at a similar mean rate and uses the identical expansion code.
  - Evidence: [b00049-8c1dd00bc4] “SQE expands 48.2% of queries on average; the random gate expands 45.9%.”; [b00052-6d6892d04c] “Random-Gated-Expansion 4000 +0.5 [-0.2, +1.1] 0.170 0.340”; [b00052-6d6892d04c] “Baseline Queries ΔR@5 95% CI p Holm p”
- **Selective expansion reduces measured generation cost relative to Always-Expand while retaining similar Recall@5 in the tested configurations.**
  - Context: The cost rerun uses seed 42, while recall values are the archived eight-seed means; this is a cross-run comparison rather than a fully matched multi-seed cost estimate.
  - Evidence: [b00060-b0560896dd] “SQE uses 405 tokens and 2.8 s per query versus 899 tokens and 5.4 s for Always-Expand”; [b00060-b0560896dd] “The archived recalls are 69.4% and 69.2%, respectively.”; [b00123-7563092878] “Selective-QE 46.0 1.38 209.2 405.1 2.77 Always-Expand 100.0 2.99 455.5 899.3 5.37”; [b00060-b0560896dd] “Figure 3 pairs the eight-seed Recall@5 means with costs from the seed 42 token-measured rerun.”
- **The held-out oracle reaches 73.5% Recall@5 against 68.2% for dense retrieval, but expansion helps only 5.3% of queries and hurts 4.2%.**
  - Context: This bounds the achievable gain for the tested Always-Expand policy under perfect per-query selection.
  - Evidence: [b00071-582df309c6] “An oracle that expands exactly the queries that expansion helps would reach 73.5% Recall@5, against 68.2% for dense retrieval”; [b00071-582df309c6] “Expansion helps 5.3% of queries and hurts 4.2%”

## Experimental evaluation

### Datasets

- SWE-smith tool-split trajectories are split into individual thoughts, actions, and observations; formatted steps longer than 100 characters are retained. Each store contains 5,000 steps, with 8 resampled stores and 500 evaluation targets per seed.
  - Evidence: [b00040-affc79e043] “A store holds 5,000 such steps.”; [b00040-affc79e043] “For each seed (42–49)”
- The evaluation contains 4,000 targets, with overlapping stores and 3,577 distinct episode IDs and 3,527 distinct target texts.
  - Evidence: [b00040-affc79e043] “the 4,000 targets contain 3,577 distinct episode IDs and 3,527 distinct target texts”

### Baselines

- Dense-Only, BM25-Only, Hybrid-RRF, Paraphrases-Only, HyDE-Traces-Only, Always-Expand, Random-Gated-Expansion, Query2doc variants, and RM3-BM25.
  - Evidence: [b00044-2d21218546] “Dense-Only, BM25-Only, Hybrid-RRF”; [b00044-2d21218546] “Always-Expand (both probe types on every query), and Random-Gated-Expansion”
- The random gate is the principal control because it separates expansion-budget effects from choosing which queries to expand.
  - Evidence: [b00044-2d21218546] “The random gate is the main control: it separates the value of expanding some queries from the value of choosing which ones.”

### Metrics

- Recall@1, Recall@5, and Recall@10; generation tokens and client wall-clock retrieval time in a seed-42 rerun.
  - Evidence: [b00047-ee0d892402] “We report it at k∈{1,5,10}.”; [b00047-ee0d892402] “We record provider-reported generation tokens and client wall-clock retrieval time in a seed-42 rerun.”
- Two-sided paired bootstrap tests over query rows with Holm correction across nine contrasts.
  - Evidence: [b00047-ee0d892402] “We use two-sided paired bootstrap tests over query rows with Holm correction across nine contrasts.”

### Ablations

- The paper reports probe-type ablations, threshold sweeps, held-out threshold selection, BM25-agreement variants, and exploratory score-based gate features.
  - Evidence: [b00067-065707ec50] “Figure 4 sweeps τ on seed 42.”; [b00067-065707ec50] “BM25-agreement gate variants do not close the gap”; [b00069-30b314e913] “we tuned each of seven gate features”

### Negative results

- The fixed top-1 gate has no reliable gain over random selection, and Recall@1 is lower than Dense-Only.
  - Evidence: [b00058-7b35849c09] “SQE gains +0.5 points with CI [−0.2,+1.1].”; [b00054-bdac7cbccb] “Recall@1 falls from 45.5% to 44.5%.”
- Query2doc-Dense and RM3-BM25 trail Dense-Only at Recall@5.
  - Evidence: [b00056-1f7292be68] “Query2doc-Dense reaches 59.8% Recall@5, versus 68.5% for Dense-Only.”; [b00056-1f7292be68] “RM3-BM25 reaches 18.3%, an 11.9-point drop from BM25-Only.”


## Limitations

- Evaluation questions are generated by an LLM that sees the target trace, which may leak target-specific wording and overstate discriminability; the prepared human-audit packet is unlabeled.
  - Evidence: [b00076-3242bd7897] “Evaluation queries are generated by an LLM that sees the target trace”; [b00076-3242bd7897] “A human-audit packet is prepared but unlabeled.”
- Exact-source-step relevance labels can understate methods when adjacent trajectory steps answer the same question, potentially affecting expansion and dense retrieval differently.
  - Evidence: [b00078-84d35f02b1] “Only the exact source step is relevant.”; [b00078-84d35f02b1] “Recall@k may understate all methods, and possibly expansion more than dense retrieval.”
- The stores share episodes and evaluation targets, so pooled bootstrap intervals may understate uncertainty; the Holm-adjusted Dense-Only comparison is not conventionally significant at the reported value.
  - Evidence: [b00082-d0c7d45662] “The stores share about 30% of their episodes and some evaluation targets.”; [b00082-d0c7d45662] “The pooled bootstrap intervals may understate uncertainty.”; [b00082-d0c7d45662] “The Holm-adjusted comparison with Dense-Only gives p=0.092.”
- The scope is narrow: one embedder, one generator, one trace source, and one memory size.
  - Evidence: [b00084-49ecf33ac5] “One embedder, one generator, one trace source, and one memory size.”
- The paper does not measure downstream agent success such as Pass@1 on software-engineering tasks.
  - Evidence: [b00080-b5cb616457] “Recall@k is an intermediate signal; we do not measure whether retrieved memories change agent Pass@1”

## Reproducibility

**Status:** partial

Reproduction support is substantial because code, stores, rankings, summaries, and analysis scripts are released, but determinism and environment completeness are insufficient for a strong rating.

**Available artifacts**

- Code, paper sources, and per-seed summaries are provided in the stated GitHub repository.
- Memory stores, evaluation pairs, and result artifacts are provided in the stated Hugging Face dataset.
- Scripts 07, 09, 11, and 48 are described as reproducing metrics, multi-seed tables, and exploratory gate analysis.

**Missing pieces**

- The original runs used an unpinned upstream dataset revision.
- Generator inference seeds were not recorded.
- The human-audit packet is prepared but unlabeled.
- The released artifacts preserve evaluated inputs and outcomes, but the supplied blocks do not establish full environment, dependency, or hardware pinning.

## AIDB assessment

- Novelty: Medium. The paper combines query-side trace expansion with a simple confidence gate, an executed random-budget control, and an oracle headroom analysis. The individual ingredients are positioned as extensions of established query expansion and query-performance prediction ideas.
- Usefulness: Medium for retrieval-cost diagnosis and experimental design. The results caution that a top-1 score may identify hard queries without identifying queries that benefit from expansion, and that cost savings can arise without gate quality. Usefulness for improving agent task success remains untested.
- Confidence: medium
- Recommended action: read
- Rationale: The multi-seed comparison, matched random control, cost rerun, and oracle analysis are decision-relevant. Confidence is reduced by overlapping stores, target-conditioned query generation, exact-step labels, one model and data source, pooled uncertainty estimates, and the lack of downstream task evaluation.

## Uncertainties

- **Whether SQE's +0.9 Recall@5 improvement over Dense-Only generalizes beyond the overlapping resampled stores.** — The dependence structure may make the reported pooled interval too optimistic and limits the strength of the multi-seed inference.
  - Evidence: [b00082-d0c7d45662] “The stores share about 30% of their episodes and some evaluation targets.”; [b00082-d0c7d45662] “The pooled bootstrap intervals may understate uncertainty.”
- **Whether the exploratory SMV gate's apparent benefit is robust.** — The reported result is exploratory, has Bonferroni-adjusted p=0.055, and is explicitly said to require disjoint source-task evaluation.
  - Evidence: [b00069-30b314e913] “the SMV gate gained 1.1 Recall@5 points”; [b00069-30b314e913] “Bonferroni-adjusted p=0.055”; [b00069-30b314e913] “Confirming the SMV result requires an evaluation on disjoint source tasks.”
- **Whether retrieval improvements translate into improved agent behavior.** — The benchmark measures target retrieval rather than task completion or downstream software-agent success.
  - Evidence: [b00032-5f99c1de72] “it does not measure task success.”; [b00090-2e18a43167] “The effect on agents’ downstream behavior remains open.”

## Open questions

- Does a learned gate trained on disjoint source tasks outperform a matched random gate at the same expansion budget?
- Do human-written or independently generated queries preserve the reported ranking differences?
- Does SQE improve downstream agent Pass@1 or issue resolution when retrieved memories are inserted into an agent context?
- How do the results change with different embedders, generators, trace sources, and memory sizes?
- Can relevance labels that include neighboring trajectory steps change the apparent benefit or harm of expansion?

## Proposed AIDB experiments

- **Hypothesis:** A learned SMV-based gate improves Recall@5 over random selection at a matched expansion rate when evaluated on disjoint source tasks.
  - Baseline: Dense-Only plus Random-Gated-Expansion at the same expansion rate.
  - Primary metric: Difference in Recall@5 between the learned gate and the matched random gate, with cluster-aware confidence intervals by source task.
  - Stop condition: Stop and reject the hypothesis if the learned gate does not exceed the matched random gate on the preregistered primary contrast or if its confidence interval includes zero after correction.
- **Hypothesis:** SQE's cost-quality tradeoff persists when evaluation questions are written without access to the target trace and when generation settings are deterministic and recorded.
  - Baseline: Dense-Only and Always-Expand under the same query-generation protocol.
  - Primary metric: Recall@5 per measured generation token, with Recall@1 and absolute token cost as secondary metrics.
  - Stop condition: Stop and reject the hypothesis if SQE fails to match or exceed Dense-Only Recall@5 while reducing total generation tokens relative to Always-Expand.
- **Hypothesis:** Improved retrieval quality from SQE leads to better downstream software-agent performance.
  - Baseline: The same agent with Dense-Only retrieval and with Always-Expand retrieval, using identical context and tool budgets.
  - Primary metric: Pass@1 on a fixed, held-out software-engineering task set.
  - Stop condition: Stop and reject the hypothesis if SQE does not improve Pass@1 over Dense-Only or if any retrieval gain is accompanied by a statistically significant increase in agent cost without task-success benefit.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:33.533736+00:00`
- Document SHA-256: `21623e0867ff1953caa2c3945d23053da7ee22d56e5545db1bd5570a8a31e72f`
- Metadata SHA-256: `93fb3df321eff3a85fc78758af33c93047f4bd968efc62108d325064e437c078`
- Blocks: 131
- Deterministic repair attempts: 0
