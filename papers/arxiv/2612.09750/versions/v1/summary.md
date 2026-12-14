# Equip, Don’t Replace: Query-Time Memory Organisation with Retrieval as a Tool

## Executive summary

This paper studies multi-evidence question answering over a personal corpus of emails, images, and videos. On ATM-Bench-Hard, a hybrid query-adaptive retriever reaches 19.2 QS, while oracle evidence reaches 40.1 QS, locating a substantial bottleneck after retrieval. Three retrieval-replacement agents underperform or incur very high token costs. REMMI keeps the retriever as a tool and builds a query-time event timeline: QS rises from 32.8 to 49.8 for the strong model, with lower tokens per QS point. The evidence supports a useful division of labour—pipelines retrieve individual evidence, while agents organise and compose it—but generalisation is limited by one persona, one benchmark, a small Hard split, and unresolved event-definition effects.

## Problem

**Statement.** The paper addresses questions whose evidence is distributed across heterogeneous personal-memory items and must be retrieved, grouped into episodes, ordered, and composed into an answer.

**Why it matters.** The task is difficult because the evidence is scattered across modalities and time, while existing systems perform poorly on multi-evidence questions.

**Scope.** The study evaluates ATM-Bench, using one persona’s multi-year corpus, Standard and Hard splits, fixed SGM ingestion, retrieval comparisons with a fixed answerer, and query-time organisation experiments on Hard.

## Method

The study first strengthens retrieval, then tests agents that replace retrieval, measures the oracle ceiling, and finally equips an organising agent with the frozen hybrid retriever as a callable tool.

### Key components

- A four-channel retriever combines metadata filtering, BM25, dense text retrieval, and CLIP-style text-to-image matching; weighted reciprocal-rank fusion is followed by reranking.
- REMMI analyses question anchors, alternates between native search and the hybrid retrieval tool, organises candidates into a chronological event timeline, and answers from that organised view.
- REMMI-Scaffold mandates the retrieval tool and adds tool-use rules, answer-format typing, and verification.
- The experimental controls hold the SGM memory representation fixed and vary retrieval, organisation, answering model, and procedural scaffolding.

### Assumptions

- The fixed SGM ingestion is an appropriate common representation for all systems.
- The benchmark’s LLM-judge QS is an informative measure of answer quality.
- The Hard split is intended to represent multi-evidence personal-memory questions.
- The retrieved evidence and event timeline provide the relevant information needed for answering.

## Main claims

- **The main bottleneck is not retrieval alone; answer generation and multi-evidence aggregation remain limiting factors.**
  - Evidence: [b00004-8a7bd5a882] “Even oracle retrieval leaves most multi-evidence questions unanswered, indicating that answer generation falls short as well.”; [b00041-778c59ae98] “The remaining failure lies after retrieval: six evidence items scattered through a ten-item context, spanning up to 933 days, must be temporally ordered, cross-referenced, and jointly reasoned over.”
- **A hybrid, query-adaptive retriever is a strong retrieval floor on ATM-Bench.**
  - Evidence: [b00034-ef9ee20a89] “The full pipeline is first among Memory and RAG systems on both splits, on both QS and R@10.”; [b00033-970e27d889] “The four ranked lists are fused with weighted reciprocal-rank fusion”
- **Replacing the retrieval pipeline with autonomous agentic search is ineffective at smaller evaluated model scales and expensive at larger scale.**
  - Evidence: [b00038-118e58f0b6] “In the single-pass Hard results, the autonomous variants score 0.0–2.5 QS at 8–14B, at 14–1,000 times the baseline token cost.”; [b00114-8a8ce63da4] “Autonomous agent (Qwen3.6-27B) Hard none 3 38.61 +27.02 0–1 ∼208,000 40–48”
- **Query-time organisation is capability-dependent, and tool-equipped organisation is the strongest evaluated approach within the reported model conditions.**
  - Evidence: [b00065-b68968a03a] “org_dynamic runs the identical design under both models: it gains +3.5 under the weak model but +16.0 under the strong one.”; [b00066-5a9606153e] “The tool-equipped agent is the best system under both models.”
- **The procedural scaffold helps the weak model but is not uniformly beneficial for the strong model.**
  - Evidence: [b00070-6e37921318] “Relative to REMMI, its mean QS is 7.8 points higher under the weak model and 5.8 points lower under the strong model.”; [b00072-1c87431aec] “The weak model does best when given -Scaffold’s procedure”

## Results

- **The hybrid retriever achieves 60.3 Standard QS and 19.2 Hard QS, with R@10 of 83.3 and 42.0 respectively, under the fixed Qwen3-VL-8B answerer.**
  - Context: Main retrieval comparison against leaderboard systems.
  - Evidence: [b00032-423e48c090] “Ours (hybrid) RAG 60.3 83.3 19.2 42.0”; [b00032-423e48c090] “Standard Hard System Type QS↑ R@10↑ QS↑ R@10↑”
- **Even with the gold evidence handed directly to the fixed answerer, Hard answer quality reaches only 40.1 QS. This establishes a post-retrieval limitation in that answerer, while imperfect retrieval remains another bottleneck.**
  - Context: Oracle-gap analysis on Hard.
  - Evidence: [b00041-778c59ae98] “Handing the ground-truth evidence directly to the fixed answerer yields only 40.1 QS on Hard”
- **For the strong model, REMMI reaches 49.8±5.5 QS and 225k tokens per QS point, compared with 32.8±3.4 QS and 321k for the flat-store baseline.**
  - Context: Three-run organisation experiment on ATM-Bench-Hard.
  - Evidence: [b00118-74c28a702d] “Flat store (baseline) 32.8±3.4 — 22/71/3 2 335k 321k”; [b00118-74c28a702d] “REMMI 49.8±5.5 +17.0 33/73/36 0 360k 225k”
- **For the weak model, REMMI-Scaffold reaches 30.5±7.0 QS and 376k tokens per QS point, compared with 18.3±1.7 QS and 554k for the flat-store baseline.**
  - Context: Three-run organisation experiment on ATM-Bench-Hard.
  - Evidence: [b00116-ab3241280d] “Flat store (baseline) 18.3±1.7 — 17/36/3 26 325k 554k”; [b00116-ab3241280d] “REMMI-Scaffold 30.5±7.0 +12.1 33/37/23 15 366k 376k”
- **The strong-model comparison between org_dynamic and REMMI improves mean QS by 1.0 and lowers tokens per QS point from 277k to 225k, but the paired comparison provides no clear evidence of a quality improvement.**
  - Context: Component-wise tool-availability comparison.
  - Evidence: [b00069-0f6c3cae04] “Mean QS increases by 0.9 points under the weak model and 1.0 under the strong model.”; [b00069-0f6c3cae04] “The strong-model comparison provides no clear evidence of a quality improvement (7 wins / 6 losses / 18 ties).”; [b00069-0f6c3cae04] “Tokens per QS point decrease from 707k to 589k and from 277k to 225k”

## Experimental evaluation

### Datasets

- ATM-Bench contains roughly four years of one persona’s data: 6,741 emails, 3,759 images, and 533 videos, totalling 11,033 memory items.
  - Evidence: [b00024-0e04cb2db4] “6,741 emails, 3,759 images, and 533 videos, totalling 11,033 memory items.”
- The Standard split has 1,013 predominantly single-evidence questions; the Hard split has 31 multi-hop questions requiring 6.3 evidence items on average and spanning up to 933 days.
  - Evidence: [b00024-0e04cb2db4] “The Standard split has 1,013 predominantly single-evidence questions. The Hard split has 31 multi-hop questions that require 6.3 evidence items on average, spanning up to 933 days.”

### Baselines

- The flat-store agent baseline uses the same agent loop over the unorganised corpus, with native search only and no organisation instructions.
  - Evidence: [b00056-a15996db12] “The flat-store baseline is the same agent loop over the unorganised corpus, with native search only and no organisation instructions”
- Retrieval comparisons include ATM-RAG, MemPalace, ScrapMem, Self-RAG, MemoryOS, A-Mem, HippoRAG2, and mem0.
  - Evidence: [b00031-d326f3be19] “Baselines as on the public leaderboard”
- Agentic replacement baselines include an autonomous retrieval agent, an LLM router, and query decomposition.
  - Evidence: [b00037-bab0d3c545] “Three LLM-agentic designs”

### Metrics

- QS is the benchmark answer-quality score, computed by an LLM judge and averaged over questions in a split; R@10 measures the fraction of gold evidence among the top-ten retrieved items.
  - Evidence: [b00025-1dc8e4c340] “QS is the mean judgement over all questions in a split, as a percentage. Recall@10 (R@10) is the fraction of a question’s gold evidence among the top-10 retrieved items”
- The paper also reports billed tokens per question and total tokens per QS point.
  - Evidence: [b00025-1dc8e4c340] “We additionally report billed tokens per question and total tokens per QS point”

### Ablations

- The study varies organisation timing, organisation type, retrieval-tool availability, and procedural scaffolding through flat, heuristic, static, hybrid, dynamic, REMMI-Scaffold, and REMMI systems.
  - Evidence: [b00050-7057db5c97] “One system occupies each evaluated cell: the flat-store agent baseline; org_heuristic and org_static”
- The component-wise comparison contrasts org_dynamic with REMMI for tool availability and REMMI with REMMI-Scaffold for procedural scaffolding.
  - Evidence: [b00069-0f6c3cae04] “The comparison between org_dynamic and REMMI evaluates the addition of the retrieval tool”; [b00070-6e37921318] “REMMI-Scaffold adds a package of prompt-level constraints”

### Negative results

- The evaluated autonomous systems at smaller scales have lower answer quality than the hybrid baseline; the larger autonomous system attains higher quality at substantially greater token cost.
  - Evidence: [b00039-6bc91b0f3f] “Takeaway: At 8–14B scale, the evaluated autonomous systems have lower QS than the hybrid baseline. The 27B system achieves higher QS at substantially greater token cost. These observations motivate integrating retrieval within the agent’s workflow.”
- Heuristic organisation was approximately level with the weak flat baseline, and static structure did not exceed run noise for the strong answerer.
  - Evidence: [b00064-400b484dae] “Heuristic day-gap structure is level with the flat baseline under the weak model (−0.1)”; [b00064-400b484dae] “for the strong answerer its effect (+4.7±7.7) does not exceed run noise.”
- The strong-model addition of the retrieval tool to org_dynamic did not provide clear evidence of a quality improvement.
  - Evidence: [b00069-0f6c3cae04] “The strong-model comparison provides no clear evidence of a quality improvement”


## Limitations

- External validity is limited because all findings use one benchmark and one persona; repeated runs do not characterize variation across users, corpus sizes, or modality compositions.
  - Evidence: [b00078-77b6dd5929] “All findings are on one benchmark and one persona.”; [b00078-77b6dd5929] “Repeated runs estimate variability within this setting but do not characterise variation across users, corpus sizes, or modality compositions.”
- The Hard split is small, so split-level significance is weak despite paired-replicate analysis.
  - Evidence: [b00078-77b6dd5929] “The Hard split is small (n=31); our paired-replicate protocol mitigates but cannot remove this.”
- Event-definition strategies are not independently varied in the query-time comparisons, so their individual effects remain unknown.
  - Evidence: [b00078-77b6dd5929] “the query-time comparisons do not independently vary event-definition strategies. Their individual effects therefore remain unquantified.”
- The mechanistic explanation for the two operating modes remains partly interpretive, and the scaffold’s individual instructions are not isolated.
  - Evidence: [b00078-77b6dd5929] “The mechanistic account of the two operating modes, though supported by trace analyses, remains partly interpretive.”; [b00070-6e37921318] “they do not isolate the contributions of its individual instructions.”
- Retrieval scores reflect within-split tuning, and the original server deployment snapshot is unavailable.
  - Evidence: [b00123-8006d93295] “Fusion weights were tuned on the reporting splits and then held fixed across tool-equipped conditions”; [b00123-8006d93295] “the original server deployment snapshot is unavailable.”

## Reproducibility

**Status:** partial

The experimental design and major controls are described in detail, and the paper reports three independent runs for organisation systems. Reproduction is therefore plausible but not fully verifiable from the supplied document blocks, especially for the reconstructed retriever and repository-dependent implementation details.

**Available artifacts**

- Code, prompts, and the reconstructed retrieval configuration are stated to be available in the REMMI repository.
- The paper reports retrieval implementation details, model identifiers, fusion weights, routing rules, retrieval budgets, and interface details as repository documentation items.

**Missing pieces**

- The original server deployment snapshot is unavailable.
- The supplied blocks do not provide the repository contents, exact prompts, full configuration values, or raw per-question outputs.
- The retrieval configuration is reconstructed from retained drivers and optimisation outputs rather than the original deployment.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper explicitly distinguishes an agent replacing retrieval from an agent invoking an optimised retrieval pipeline as a tool, and studies query-time event organisation.
- Usefulness: High for systems design and evaluation planning. The controlled comparisons suggest that retrieval quality and multi-evidence composition should be assigned to different components, while model capability should determine whether procedural scaffolding is used.
- Confidence: medium
- Recommended action: read
- Rationale: The strongest evidence is replicated across three-run Hard-split experiments and supported by oracle-gap and trace analyses. Confidence is moderated by the small single-persona evaluation, within-split retrieval tuning, incomplete isolation of scaffold components, unresolved event-definition effects, and the absence of the original deployment snapshot.

## Uncertainties

- **The incremental quality effect of retrieval-tool availability is unclear for the strong model.** — The mean improvement is small relative to uncertainty, and the paired comparison reports no clear quality improvement.
  - Evidence: [b00069-0f6c3cae04] “The strong-model comparison provides no clear evidence of a quality improvement (7 wins / 6 losses / 18 ties).”
- **It is unclear which individual scaffold components cause the weak-model gain.** — Tool-use rules, answer typing, and verification are bundled, so deployment guidance cannot attribute benefit to one intervention.
  - Evidence: [b00070-6e37921318] “they do not isolate the contributions of its individual instructions.”; [b00074-842c9cdd05] “the discipline that accompanies the mandate: tool-usage rules, answer typing, and verification, which the traces cannot disentangle further.”
- **The placement principle may not transfer beyond the tested model points and corpus setting.** — The evidence does not establish how the capability interaction changes across models, users, corpus sizes, or modality mixtures.
  - Evidence: [b00078-77b6dd5929] “The capability interaction is established at two model points.”; [b00078-77b6dd5929] “The proposed placement principle therefore remains subject to validation in additional settings”

## Open questions

- Does query-time semantic event definition outperform heuristic or static event construction when varied independently?
- Which scaffold component—mandatory tool use, answer typing, or verification—drives weak-model gains?
- Does the tool-equipped organisation strategy retain its advantage across additional users, corpus scales, and modality compositions?
- How much of REMMI’s gain comes from event organisation versus iterative search and answer verification?
- Can the arithmetic and aggregation failures on Number questions be reduced without increasing token cost?

## Proposed AIDB experiments

- **Hypothesis:** Independent semantic event-definition ablations will identify a component that improves Hard QS beyond query-time organisation with the current event construction.
  - Baseline: REMMI with the paper’s current event-definition strategy.
  - Primary metric: Hard-split QS with paired per-question comparisons and tokens per QS point.
  - Stop condition: Stop if no event-definition variant improves mean QS over the baseline while its paired confidence interval excludes zero, or if token cost increases without a quality gain.
- **Hypothesis:** The weak-model benefit of REMMI-Scaffold is attributable primarily to answer typing and verification rather than mandatory tool use alone.
  - Baseline: REMMI-Scaffold with all three procedural constraints enabled.
  - Primary metric: Hard-split QS and paired win/loss counts for leave-one-component-out variants.
  - Stop condition: Stop if no leave-one-component-out variant changes QS or error composition meaningfully relative to the full scaffold.
- **Hypothesis:** The placement principle generalizes across users and modality mixtures, with REMMI or REMMI-Scaffold selected according to model capability.
  - Baseline: Flat store, org_dynamic, REMMI, and REMMI-Scaffold under the same answerer and evaluation protocol.
  - Primary metric: Per-user Hard QS, confidence intervals, and tokens per QS point.
  - Stop condition: Stop if the tool-equipped systems do not maintain a consistent QS advantage over flat and organisation-only baselines across held-out settings.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:14.078166+00:00`
- Document SHA-256: `c241bb5be6900ac80cd7ea40767e2325203f0d9fd00b6cb8d42cfa61d8d4e19d`
- Metadata SHA-256: `72ce9b370ecb80209c8956e737b6d8a675bb65c4e36c7361122cef150245ba01`
- Blocks: 125
- Deterministic repair attempts: 0
