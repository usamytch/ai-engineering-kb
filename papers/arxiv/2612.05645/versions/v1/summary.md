# E2Mem: Learning to Evolve Agentic Memory Efficiently via Reasoning within Semantic Boundaries

## Executive summary

E2Mem constructs agentic memory from semantically coherent dialogue segments rather than fixed turns or chunks, then applies “think-then-memorize” generation, topic-triggered updates, and multi-turn GRPO with outcome and dense process rewards. On LongMemEval, the Qwen3-4B RL variant reports 78.2% accuracy, 42.1k memory tokens/sample, 54.7 agent calls/sample, and -63.9% relative memory compression. Controlled ablations favor unconstrained reasoning-driven generation and jointly weighted quality-efficiency rewards. However, evidence is concentrated on conversational data and 4B-scale RL, uses an LLM judge, and omits several replication artifacts. The training-free row is not a clearly matched same-backbone RL control: the surrounding text describes closed-source training-free models. Compression against raw history should not be read as the marginal effect of RL.

## Problem

**Statement.** The paper addresses long-horizon memory construction for LLM agents. It argues that current systems use turn-level or fixed-length chunks and predefined schemas, causing semantic fragmentation, redundancy, and broken cross-turn links.

**Why it matters.** The stated motivation is that fixed context windows and the “lost-in-the-middle” problem bottleneck consistency in long-horizon interactions.

**Scope.** The supplied evidence covers LongMemEval conversational memory, Qwen3-4B RL optimization, training-free closed-source variants, heuristic and RL baselines, segmentation and reward ablations, and case studies. Non-dialogue workflows and larger-scale models are explicitly identified as unevaluated areas.

## Method

E2Mem transforms a long-horizon dialogue into a compact memory bank through semantic boundary-aware segmentation, reasoning-driven memory generation, and topic-triggered memory updating. The construction and utilization process is optimized end-to-end with multi-turn GRPO and a bi-level reward design.

### Key components

- Lightweight segmentation compares adjacent user-turn embeddings with cosine similarity and searches the threshold from 0.20 to 0.50 with step size 0.05.
- Reasoning-driven generation first creates a planning trajectory that determines organization, token allocation, and retention strategy.
- The generated memory is a flexible triplet containing a semantic summary, tag list, and memory content with potentially multiple distinct items.
- Topic-triggered updating matches new memory against existing memories using summary and tag embeddings; similar memories are merged and otherwise appended independently.
- The reward combines exact-match sample-level outcome reward with turn-level quality and efficiency rewards.

### Assumptions

- A roughly complete semantic boundary is sufficient for the RL agent to learn continuous representations.
- User turns are the most informative source for boundary decisions, while assistant responses remain in produced segments.
- Minor segmentation noise can be filtered by reasoning-driven generation and consolidated by topic-triggered updating.
- Exact-match rewards are sufficiently useful for RL training even though final evaluation uses an LLM judge.

## Main claims

- **E2Mem claims that semantic-boundary segments preserve continuity and information integrity better than isolated or fixed-length chunks.**
  - Evidence: [b00003-9aefe4db3f] “E2Mem redefines the basic memory unit from isolated chunks to segments partitioned by semantic boundaries, ensuring semantic continuity and preserving information integrity during memory construction.”
- **The method claims to replace rigid memory schemas with autonomous reasoning over what to retain and how to organize it.**
  - Evidence: [b00010-4d4ad92355] “We replace rigid schemas with an autonomous reasoning mechanism, enabling the agent to freely determine memory structures without predefined constraints.”
- **The proposed RL formulation addresses reward sparsity by combining sample-level outcome signals with dense turn-level signals.**
  - Evidence: [b00058-82c44fead3] “We introduce a dense reward structure combining sample-level and turn-level reward signals, thereby enabling more expressive memory synthesis and finer-grained control over the information flow within the memory bank.”
- **The paper claims that lightweight cosine similarity balances semantic continuity and operational efficiency.**
  - Evidence: [b00106-beac6afbdb] “Consequently, our lightweight cosine similarity metric proves to be the optimal configuration for E2Mem, elegantly balancing robust semantic continuity with operational efficiency.”

## Results

- **On the main Qwen3-4B comparison, E2Mem with RL reports 78.2% accuracy, 131.4k input tokens/sample, 56.3k output tokens/sample, 42.1k memory tokens/sample, 54.7 agent calls/sample, and -63.9% relative compression.**
  - Context: This is the principal open-weight result in Table 1.
  - Evidence: [b00076-03abe02fa8] “E2Mem-4B w/ RL 78.2 131.4 56.3 42.1 (-63.9%) 54.7”
- **The main table reports 78.2% accuracy with RL versus 77.7% without RL, with 42.1k versus 44.7k memory tokens/sample and -63.9% versus -61.7% relative compression.**
  - Context: The paper describes training-free variants as closed-source models and the RL memory agent as Qwen3-4B. The table therefore does not clearly establish a matched-backbone causal RL comparison. Compression is measured relative to raw context.
  - Evidence: [b00076-03abe02fa8] “E2Mem w/o RL 77.7 133.5 57.4 44.7 (-61.7%) 49.2 E2Mem-4B w/ RL 78.2 131.4 56.3 42.1 (-63.9%) 54.7”; [b00170-7ec79c1356] “For the training-free variant (E2Mem w/o RL), we employ closed-source models, specifically GPT-4o-mini and Gemini-2.0-Flash.”
- **The segmentation ablation reports LLM-parsed segmentation at 78.6% accuracy and 34.81% compression ratio, attention-based segmentation at 77.9% and 36.62%, and cosine similarity at 78.2% and 36.07%.**
  - Context: The paper selects cosine similarity as the operational configuration despite the LLM-parsed variant’s higher reported accuracy.
  - Evidence: [b00104-f6ff5c6629] “LLM-parsed 78.6 (+0.4) 34.81 Attention-based 77.9 (-0.3) 36.62 Cos-sim (Ours) 78.2 36.07”; [b00106-beac6afbdb] “The results indicate that the LLM-parsed method performs fine-grained boundary detection, yields the best training performance.”
- **The memory-format ablation reports 78.2% accuracy and 36.07% compression ratio for unconstrained E2Mem, compared with 72.8% and 48.62% for E2Mem using the fixed format, and 71.6% and 55.21% for Mem-α.**
  - Context: This comparison isolates the representation-format change while retaining the E2Mem framework for the fixed-format variant.
  - Evidence: [b00108-a803e3a492] “Mem-α 71.6 55.21 E2Mem w/ Format 72.8 48.62 E2Mem (Ours) 78.2 36.07”
- **The reward ablation reports 72.6% accuracy and 41.09% compression ratio for outcome reward only, 78.2% and 36.07% for default E2Mem, and 74.6% and 27.34% for higher efficiency weighting.**
  - Context: The table supports the authors’ conclusion that jointly weighting quality and efficiency is preferable to strongly prioritizing compression alone.
  - Evidence: [b00116-bb790f7b86] “rout only 0 0 72.6 41.09 + rteff 0 0.05 73.2 32.74 + rtquality 0.1 0 77.8 49.57 E2Mem 0.1 0.05 78.2 36.07 Higher α 0.5 0.05 78.4 45.77 Higher β 0.1 0.10 74.6 27.34”

## Experimental evaluation

### Datasets

- LongMemEval is used for evaluation. The benchmark is partitioned into 300 training queries and 200 evaluation queries.
  - Evidence: [b00170-7ec79c1356] “we partition the 500 unique queries of the benchmark into two disjoint subsets: 300 queries for training and 200 queries for evaluation.”
- The training set has 300 samples, 1.9 average sessions, 21.9 average turns, and approximately 4.6k average tokens; the evaluation set has 200 samples, 47.7 average sessions, 493.5 average turns, and approximately 117k average tokens.
  - Evidence: [b00174-46a10783ae] “LongMemEval-Oracle (Train) 300 1.9 21.9 ∼4.6k LongMemEval-S (Eval) 200 47.7 493.5 ∼117k”

### Baselines

- The main comparison includes FullText, Naive RAG, LightMem, A-Mem, MemAgent-7B, and Mem-α-4B, alongside E2Mem without RL and E2Mem with RL.
  - Evidence: [b00076-03abe02fa8] “FullText 60.6 - - 116.7 - Naive RAG 60.4 - - 116.7 - LightMem 71.6 121.7 24.7 18.5 (-84.2%) 177.8 A-Mem 74.1”
- The paper categorizes methods into heuristic-based training-free methods and RL-based methods.
  - Evidence: [b00179-edb90255cc] “We compare E2Mem against a comprehensive set of baselines categorized into two streams: heuristic-based (training-free) methods and RL-based methods.”

### Metrics

- Effectiveness is measured with Accuracy using GPT-4o-mini as an LLM judge; RL training uses Exact Match instead.
  - Evidence: [b00181-e0ea343478] “For effectiveness, we report Accuracy (Acc). Following prior protocols, evaluation is conducted using GPT-4o-mini as an LLM judge”; [b00181-e0ea343478] “our end-to-end RL training exclusively relies on the more rigorous Exact Match (EM) reward”
- Efficiency is measured using total input/output tokens, memory tokens, and agent calls per sample.
  - Evidence: [b00181-e0ea343478] “For efficiency, we explicitly track the computational overhead per sample, including: (1) Total Input/Output Tokens”
- The segmentation ablation reports memory compression ratio as memory tokens divided by raw context tokens.
  - Evidence: [b00103-cfa0b6c46b] “Memory compression ratio (CR) = Memory Tokens / Raw Context Tokens.”

### Ablations

- Fixed memory granularity versus semantic boundary-aware segmentation compares turn-level, fixed 2048-token chunk-level, and semantic boundary-aware segmentation.
  - Evidence: [b00102-86c3fe107c] “We compare three granularities: (1) Turn-level, which treats each dialogue turn as a memory unit; (2) Chunk-level, which uses fixed-length segments (2048 tokens); and (3) Semantic Boundary-aware (E2Mem)”
- Segmentation methods compare LLM-parsed, attention-based, and cosine-similarity segmentation.
  - Evidence: [b00106-beac6afbdb] “we implement the Attention-based segmentation from LightMem and the LLM-parsed method from SeCom for comparison”
- Memory representation compares Mem-α, E2Mem with Mem-α’s format, and unconstrained E2Mem.
  - Evidence: [b00110-6116fd036f] “we compare: (1) the baseline Mem-α; (2) E2Mem w/ Format (using Mem-α’s Format); and (3) E2Mem.”
- Reward ablations vary outcome-only reward, efficiency weighting, quality weighting, the default setting, higher quality weighting, and higher efficiency weighting.
  - Evidence: [b00116-bb790f7b86] “rout only 0 0 72.6 41.09 + rteff 0 0.05 73.2 32.74 + rtquality 0.1 0 77.8 49.57 E2Mem 0.1 0.05 78.2 36.07 Higher α 0.5 0.05 78.4 45.77 Higher β 0.1 0.10 74.6 27.34”

### Negative results

- LLM-parsed segmentation has the best reported accuracy in the segmentation table, while the paper states that its external-LLM boundary calls impose massive computational overhead.
  - Evidence: [b00104-f6ff5c6629] “LLM-parsed 78.6 (+0.4) 34.81”; [b00106-beac6afbdb] “this approach requires invoking an external LLM at each turn to determine boundaries, introducing a massive computational overhead”
- Increasing the efficiency weight to 0.1 causes a notable accuracy drop to 74.6%, which the paper attributes to discarding critical information.
  - Evidence: [b00114-00fa680324] “prioritizing efficiency (β=0.1) leads to aggressive compression but results in a notable performance drop (74.6% Acc), indicating that critical information was discarded.”
- The quality-heavy setting improves accuracy by only 0.2% while increasing storage costs.
  - Evidence: [b00114-00fa680324] “Heavily weighting quality (α=0.5) yields diminishing returns, improving accuracy by only 0.2% while significantly increasing storage costs.”


## Limitations

- The cosine-similarity segmenter is coarse and may miss nuanced semantic shifts in highly interleaved or implicit conversations.
  - Evidence: [b00121-752bcdfc12] “In highly interleaved or implicit conversations, simple embedding similarity might fail to capture nuanced semantic shifts, leading to suboptimal segment boundaries.”
- The evaluation is primarily conversational and does not establish transfer to browsing, coding, embodied control, or multimodal workflows.
  - Evidence: [b00123-da93945f4d] “It remains to be investigated how well the “think-then-memorize” paradigm and our RL-driven memory evolution strategies transfer to these non-dialogue agentic workflows.”
- End-to-end multi-turn RL training is evaluated only with 4B-size memory-agent models; larger frontier models are not tested.
  - Evidence: [b00125-7d73434528] “Our experiments only adopt memory agent models with 4B size”; [b00125-7d73434528] “we have not explored end-to-end multi-turn RL training on larger-scale frontier models”
- Training and evaluation contexts have a substantial scale disparity.
  - Evidence: [b00172-b3ce2d9c06] “This represents a massive scaling gap, where the evaluation context is roughly 25× longer than the training environment.”
- The training-free and RL variants are described with different model families, leaving the backbone of the main training-free row unclear. The narrative attributes a large storage reduction to RL, but the main table compares compression with raw history, not with the training-free row.
  - Evidence: [b00170-7ec79c1356] “For the training-free variant (E2Mem w/o RL), we employ closed-source models, specifically GPT-4o-mini and Gemini-2.0-Flash.”; [b00099-6fbc0c143b] “lowering memory tokens by over 60% compared to the heuristic initialization”; [b00076-03abe02fa8] “E2Mem w/o RL 77.7 133.5 57.4 44.7 (-61.7%) 49.2 E2Mem-4B w/ RL 78.2 131.4 56.3 42.1 (-63.9%) 54.7”

## Reproducibility

**Status:** partial

Reproduction appears feasible at the conceptual and configuration level, but independent replication and uncertainty estimation remain incomplete because implementation artifacts, exact prompts, seeds, and run-level statistics are not supplied.

**Available artifacts**

- The supplied blocks provide segmentation details, threshold-search range and step size, dataset partitions, model identities, embedding model, retrieval depth, training framework, GPU count, learning rate, batch size, rollout count, training steps, checkpoint selection, reward weights, baselines, metrics, and prompt appendix references.

**Missing pieces**

- The supplied blocks do not state released source code, exact prompts, complete baseline implementation details, random seeds, variance or confidence intervals, statistical significance tests, or runtime cost beyond GPU count.
- The prompt appendix is introduced, but the supplied content does not include the actual prompt text.
- The supplied blocks do not provide per-query results, subgroup analysis, or multiple-run aggregation.

## AIDB assessment

- Novelty: The combination of semantic-boundary segmentation, unconstrained reasoning-driven memory generation, topic-triggered consolidation, and bi-level multi-turn RL is a coherent methodological contribution. The controlled representation-format ablation is especially supportive.
- Usefulness: The method is potentially useful for long conversational agents because the reported results combine accuracy with lower memory and agent-call costs. Practical usefulness is less established outside conversational benchmarks and 4B-scale RL training.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence supports a promising accuracy-efficiency trade-off and several positive controlled ablations, but confidence is moderated by the single benchmark family, LLM-judge evaluation, short-to-long training distribution shift, limited model scale, coarse segmentation limitations, and incomplete reproducibility artifacts.

## Uncertainties

- **The magnitude of the RL benefit is unclear because the direct comparison reports 78.2% with RL versus 77.7% without RL, while the paper describes the RL impact as substantial.** — The claim that RL is the main source of improvement may depend on factors beyond the small direct accuracy difference.
  - Evidence: [b00076-03abe02fa8] “E2Mem w/o RL 77.7 133.5 57.4 44.7 (-61.7%) 49.2 E2Mem-4B w/ RL 78.2 131.4 56.3 42.1 (-63.9%) 54.7”; [b00099-6fbc0c143b] “The impact of Reinforcement Learning is substantial.”
- **Compression-ratio direction and interpretation are potentially confusing because tables label CR with a downward arrow while the prose defines it as memory tokens divided by raw context tokens.** — A reviewer needs an unambiguous definition to compare memory efficiency across methods.
  - Evidence: [b00103-cfa0b6c46b] “Memory compression ratio (CR) = Memory Tokens / Raw Context Tokens.”; [b00104-f6ff5c6629] “Method Acc ↑ (%) CR ↓ (%)”
- **Final accuracy relies on GPT-4o-mini as an LLM judge rather than solely on deterministic exact match.** — Judge choice and calibration can affect reported accuracy and cross-method comparisons.
  - Evidence: [b00181-e0ea343478] “evaluation is conducted using GPT-4o-mini as an LLM judge to compare the model’s generated answers against ground-truth references.”
- **The paper claims scalability across a roughly 25× training-evaluation context gap, but intermediate context lengths are not reported.** — An endpoint comparison cannot distinguish smooth length generalization from a threshold or distribution-specific effect.
  - Evidence: [b00172-b3ce2d9c06] “the evaluation context is roughly 25× longer than the training environment.”

## Open questions

- How stable are accuracy and efficiency across random seeds and independent training runs?
- How much of the main improvement comes from segmentation, reasoning-driven format, topic-triggered updating, or RL under matched compute and model conditions?
- How does E2Mem perform at intermediate context lengths?
- Does the approach transfer to non-dialogue agent tasks?
- How does performance scale at larger model sizes?
- What are the exact LLM-judge prompts, scoring rubric, and agreement statistics?

## Proposed AIDB experiments

- **Hypothesis:** The reported RL benefit remains positive and statistically reliable across independent runs.
  - Baseline: E2Mem without RL and E2Mem with RL using the same Qwen3-4B backbone, dataset partition, reward weights, retrieval procedure, and compute budget.
  - Primary metric: LongMemEval-S Accuracy measured by both GPT-4o-mini judge and exact match, with memory tokens/sample and agent calls/sample as secondary metrics.
  - Stop condition: Stop after at least five independent seeds per condition; reject the hypothesis if the 95% confidence interval for the paired accuracy difference includes zero or if RL increases memory tokens and agent calls without a reliable accuracy gain.
- **Hypothesis:** Semantic-boundary segmentation provides a better accuracy-efficiency frontier than fixed chunking across context lengths.
  - Baseline: Turn-level segmentation, fixed 2048-token chunking, cosine-similarity segmentation, and LLM-parsed segmentation under matched model and inference budgets.
  - Primary metric: Accuracy versus memory compression ratio and agent calls/sample across multiple context-length bins.
  - Stop condition: Stop if cosine similarity is not on the Pareto frontier in at least three context-length bins, or if its accuracy degradation relative to LLM-parsed segmentation exceeds a preregistered threshold without compensating efficiency gains.
- **Hypothesis:** Reasoning-driven memory generation improves rationale retention and reduces retrieval errors on interleaved or causally dependent topics.
  - Baseline: Unconstrained E2Mem versus E2Mem using Mem-α’s fixed format under the same model, queries, retrieval procedure, and compute budget.
  - Primary metric: Answer accuracy on rationale-dependent cases, supplemented by rationale-preservation, irrelevant-retrieval, and memory-token-cost scores.
  - Stop condition: Stop if the unconstrained format does not improve rationale-dependent accuracy or if its memory-token cost exceeds the fixed-format baseline without compensating accuracy gain.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:38.247358+00:00`
- Document SHA-256: `9f0a04a745ba9226217985965b44ff824f441663a4b7d77edb74fe27aeb4d375`
- Metadata SHA-256: `6d9551cd6e45c4f8afd47bbab3e4e7baf50f00470cbea6b5f4917a6b24da2d72`
- Blocks: 202
- Deterministic repair attempts: 0
