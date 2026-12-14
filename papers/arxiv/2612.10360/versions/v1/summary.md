# A Memory You Can't Recall Is No Memory at All: MEMENTO for Query-Agnostic KV Cache Compression in Multi-Turn Inference

## Executive summary

MEMENTO is a training-free, query-agnostic KV-cache eviction method that estimates future accessibility by rereading completed context chunks and interleaving rereads with decoding. Across three agentic benchmarks, it generally outperforms the evaluated eviction baselines and approaches full-cache accuracy for Muse-Glimmer-30B on BrowseComp-Plus and SWE-bench Verified at substantially smaller cache budgets. The evidence is strongest for multi-turn workloads where later content revisits earlier context. However, the theoretical guarantee is conditional, the accuracy runs use one seed per benchmark/model, and the supplied blocks do not establish artifact availability or independent replication.

## Problem

**Statement.** Multi-turn agentic sessions accumulate user requests, tool outputs, and generated reasoning, while a bounded KV cache must evict entries before future queries are known. Existing policies use static statistics or attention from already-seen queries, which can retain tokens that were salient once but are not useful later.

**Why it matters.** Eviction is irreversible: an entry removed earlier cannot be recovered by reselection at a later turn. The paper therefore frames cache quality as future accessibility rather than present importance, directly connecting retention decisions to downstream attention and agent accuracy.

**Scope.** The paper studies streaming KV-cache eviction during prefill and decoding for multi-turn agentic inference. It evaluates three benchmarks, three models, full-attention layers, fixed cache budgets, throughput, memory, theoretical attention-output error, and method ablations.

## Method

MEMENTO rereads each completed chunk of the growing context. Attention from reread tokens gives cached entries accessibility credit; committed credits are averaged into a recall score, and low-scored entries are evicted when the cache exceeds its budget. Rereading is batched with the ordinary decoding forward pass.

### Key components

- Chunked context processing and a FIFO queue of completed chunks awaiting rereading.
- Reread attention used as an accessibility signal rather than writer/current-query attention.
- Running-mean aggregation of credits from the entry's own reread and later rereads that see it.
- Top-K eviction after commits, with a protected prefix and recency window.
- Interleaving reread tokens with decoding so scoring costs 1+ϵ forward passes per step rather than 2.

### Assumptions

- Future queries are not available at eviction time; MEMENTO uses reread queries as a proxy for future cues.
- The geometric comparison assumes fixed query and KV representations at a reference cache state.
- The theorem requires future demand for entries discarded by current-query selection, value separation, and sufficient reread coverage.
- The implementation assumes evicted entries are never recomputed or reloaded.
- Only full-attention layers are scored and evicted; other model-specific state is retained according to the setup.

## Main claims

- **The paper's central retention criterion is accessibility: entries should be retained when future queries are likely to attend to them, rather than because they look important to the current request.**
  - Evidence: [b00021-d5a2062407] “what to preserve among important tokens is not how important a token appears at eviction time but whether future queries will consistently attend to it.”; [b00012-b780037371] “a token that draws a single burst of attention and then lies dormant is available yet inaccessible.”
- **MEMENTO measures accessibility by rereading completed chunks and using the model's own attention as a proxy for future cues.**
  - Evidence: [b00016-4364324896] “MEMENTO splits the growing context into short chunks and, once a chunk is complete, feeds it to the model a second time”; [b00023-400a1f82da] “Rereading its memory context turns the model’s own attention into a test of which cached tokens later turns are likely to attend to”
- **Interleaving rereads with decoding is intended to keep the incremental computation close to one forward pass per decoding step.**
  - Evidence: [b00048-03c456f89b] “scoring costs 1+ϵ forwards per step rather than 2.”; [b00025-2070b77a3b] “scoring costs 1+ϵ forward passes per step rather than 2”
- **The theoretical advantage over current-query selection is conditional, not universal.**
  - Evidence: [b00215-7ff7cce949] “when the current query accurately predicts future needs, query-dependent selection can win.”; [b00257-267220ac6d] “the claim is robustness to a specified shift in retrieval needs, not dominance for every future-query distribution.”
- **The paper reports that MEMENTO is the strongest evaluated eviction method on the stated benchmark/model combinations.**
  - Evidence: [b00027-ef7fd8d4bf] “MEMENTO attains the highest accuracy among the eviction methods we evaluate at the same budget”; [b00102-8ae7af50fd] “On every benchmark we run with Muse-Glimmer-30B and Qwen3.8-27B, MEMENTO is the strongest eviction method”

## Results

- **In the next-turn overlap analysis, MEMENTO achieved 56.1% overlap, compared with 54.1% for SnapKV, 51.2% for past attention, and 29.0% for random selection.**
  - Context: Muse-Glimmer-30B, M=4096 KV per head, BrowseComp-Plus and τ2-bench retail evidence analysis.
  - Evidence: [b00055-1f730847ff] “Random 29.0 Key norm 29.4 Value norm 30.8 Key distinctiveness (KeyDiff) 21.5 Past attention (H2O) 51.2 SnapKV 54.1 MEMENTO 56.1”; [b00052-045942e45a] “After each turn, every method keeps M=4096 KV per head”
- **On BrowseComp-Plus with Muse-Glimmer-30B, MEMENTO reached 51.0% accuracy versus 55.0% for the full cache and 37.5% for Expected Attention. With Qwen3.8-27B, it reached 48.5% versus 58.0% for the full cache and 38.5% for H2O.**
  - Context: Fixed-budget accuracy comparison at M=4096 entries per KV head.
  - Evidence: [b00080-baa53feff0] “MEMENTO answers 51.0% of the queries with Muse-Glimmer-30B, against 55.0% with the full cache and 37.5% for the strongest baseline”; [b00080-baa53feff0] “With Qwen3.8-27B it answers 48.5%, against 58.0% and 38.5% for H2O.”
- **On τ2-bench, MEMENTO matched the full cache on Muse-Glimmer-30B retail at 83.3% and led H2O by 15 to 38 points on retail and telecom.**
  - Context: Three-domain customer-service benchmark under the fixed cache budget.
  - Evidence: [b00081-eb227581e0] “matches the full cache on Muse-Glimmer-30B retail (83.3%). On retail and telecom it leads H2O, the strongest baseline in five of the six columns, by 15 to 38 points.”
- **On SWE-bench Verified with Muse-Glimmer-30B, MEMENTO resolved 71.5% of instances versus 73.5% for the full cache and 65.0% for Expected Attention; median session length was 74 steps for both MEMENTO and the full cache, versus 87 for Expected Attention.**
  - Context: 200-instance SWE-bench Verified run with M=8192.
  - Evidence: [b00078-ea395a2f36] “Full KV cache 73.5 (147) 199 0 1 74 Expected Attention 65.0 (130) 164 10 26 87 MEMENTO 71.5 (143) 189 1 10 74”; [b00082-95ebbf91d1] “Its sessions run a median of 87 steps, against 74 with the full cache”; [b00082-95ebbf91d1] “MEMENTO”; [b00082-95ebbf91d1] “sessions take the full cache’s median of 74 steps.”
- **In the throughput experiment, a 24 GiB budget fit six MEMENTO requests versus one full-attention request, and the six-request MEMENTO configuration achieved 4.2× the throughput of the single full-cache request.**
  - Context: Qwen3-8B, one H200 GPU, a 28.7k-token request.
  - Evidence: [b00085-781d6bd539] “Under full attention, the KV of one request reaches 3.9 GiB, and only one request fits. Under MEMENTO, the KV of a request is capped at 0.63 GiB, and six fit”; [b00085-781d6bd539] “together decode at 4.2× the throughput of the single full-cache request”; [b00085-781d6bd539] “We cap the whole process at 24 GiB, Qwen3-8B’s weights included.”

## Experimental evaluation

### Datasets

- BrowseComp-Plus: a fixed random subset of 200 of 830 queries; search returns top-5 documents, each cut to 512 tokens.
  - Evidence: [b00269-86cb03098a] “We use a fixed random subset of 200 of the 830 queries”
- τ2-bench: 325 tasks consisting of 114 retail, 114 telecom, and 97 banking tasks.
  - Evidence: [b00270-ec6a6ac53a] “all 114 retail tasks, the 114 base telecom tasks”; [b00270-ec6a6ac53a] “and all 97 banking tasks”
- SWE-bench Verified: 200 instances run with mini-SWE-agent in fixed container images and the official harness.
  - Evidence: [b00271-dbdd6e08fa] “On SWE-bench Verified [25] we run mini-SWE-agent [66] in each instance’s container image, fixed by image ID.”; [b00077-2825fd1126] “SWE-bench Verified. Muse-Glimmer-30B, 200 instances”

### Baselines

- Full KV cache reference.
  - Evidence: [b00072-7a67502d42] “The reference is the full KV cache.”
- StreamingLLM, KeyDiff, Expected Attention, LagKV, H2O, SnapKV, and RocketKV.
  - Evidence: [b00072-7a67502d42] “Seven eviction methods run against MEMENTO.”; [b00072-7a67502d42] “Four are query-agnostic”; [b00072-7a67502d42] “Three rank an entry by the attention of queries already seen”
- FastKVzip and DBTrimKV are evaluated separately as trained baselines.
  - Evidence: [b00301-ac6f1b76d4] “FastKVzip and DBTrimKV score entries with a trained gate”

### Metrics

- BrowseComp-Plus accuracy, τ2-bench pass1, and SWE-bench Verified resolved rate; higher is better.
  - Evidence: [b00071-65cde61fee] “accuracy on BrowseComp-Plus, judged by Qwen3-32B; pass1 on τ2-bench, one trial per task; and the resolved rate on SWE-bench Verified, from the official harness.”
- Cache size is reported as KV per head; throughput and memory are also measured in the serving experiment.
  - Evidence: [b00071-65cde61fee] “The appendix also reports cache size as KV/head”; [b00085-781d6bd539] “Throughput under a memory budget.”

### Ablations

- Budget, recency window, and block size; no-refresh scoring; credit-merge rules; per-head versus global allocation; prefill reread placement; reader versus writer attention.
  - Evidence: [b00090-a3d5b1623f] “MEMENTO’s accuracy follows the budget M and is insensitive to the recency window W and the block size B”; [b00092-a73591c737] “Merge rule Score after k later rereads”; [b00096-d54820c66d] “Table 5 runs MEMENTO with a fixed per-head budget”; [b00343-6f6995ea6e] “A copy after each chunk is never worse”; [b00346-3d18503123] “What separates MEMENTO from the baselines is the attention of the rereads, not the merge.”

### Negative results

- Qwen3-8B showed weak absolute SWE-bench performance: the full KV cache resolved 6 of 200 instances, while MEMENTO resolved 3.
  - Evidence: [b00298-f268223f8d] “Qwen3-8B full KV cache 6 3.0”; [b00298-f268223f8d] “MEMENTO 3 1.5”; [b00299-80e6ad8e47] “Qwen3-8B resolves 6 of the 200 instances even with the full KV cache”
- The no-refresh ablation performed poorly at M=4096, reaching 13.0% on BrowseComp-Plus, and only caught up at M=16384.
  - Evidence: [b00090-a3d5b1623f] “The no-refresh rule”; [b00090-a3d5b1623f] “reaches 13.0% at M=4096 and catches up with MEMENTO only at M=16384”
- FastKVzip substantially underperformed MEMENTO on BrowseComp-Plus and SWE-bench Verified.
  - Evidence: [b00304-038b290505] “Muse-Glimmer-30B 55.0 7.0 51.0”; [b00304-038b290505] “Muse-Glimmer-30B 73.5 31.5 71.5”
- The single-request throughput result was below full attention: MEMENTO achieved 0.92× the full-attention per-request speed in the 24 GiB setting.
  - Evidence: [b00319-4032bf2840] “Single request, 24 GiB MEMENTO 1 167.6 167.6 0.92×”


## Limitations

- The strongest theoretical comparison is conditional on future-query demand, value separation, coverage, and fixed representations; it does not establish dominance for every future-query distribution.
  - Evidence: [b00215-7ff7cce949] “The comparison in Eq. (11) is conditional”; [b00249-46b842e579] “It bounds a local attention operation with fixed representations, rather than accumulated changes to a complete autoregressive trajectory.”
- The reported accuracy experiments use one run per benchmark and model with seed 42, limiting direct assessment of variance and statistical robustness from the supplied blocks.
  - Evidence: [b00073-8195d325d3] “Each method is run once per benchmark and model, with seed 42.”
- The principal experiments cover three benchmarks and three specified models, so generalization to other agents, architectures, domains, and cache policies is not established by the supplied evidence.
  - Evidence: [b00069-aed26a5edd] “We use Muse-Glimmer-30B [40], Qwen3.8-27B [53] and Qwen3-8B [65], with reasoning on.”
- MEMENTO permanently discards evicted entries and does not test recovery through host-memory reload as part of its core method.
  - Evidence: [b00323-e12edef1ed] “MEMENTO discards an evicted entry and never reloads it”
- Some benchmark outcomes depend on external judges, simulated users, harness limits, and termination rules, which may affect interpretation of end-task accuracy.
  - Evidence: [b00269-86cb03098a] “A Qwen3-32B judge”; [b00269-86cb03098a] “grades the final answer”; [b00270-ec6a6ac53a] “τ2-bench”; [b00270-ec6a6ac53a] “simulates the customer with GPT-4.1”; [b00271-dbdd6e08fa] “A session that reaches 250 LLM calls”; [b00271-dbdd6e08fa] “ends without a patch”

## Reproducibility

**Status:** partial

The protocol is described in considerable operational detail, including model settings, benchmark harnesses, cache schedules, and implementation choices. Reproduction is therefore plausible in principle, but the supplied document blocks do not establish artifact availability or independent replication, and the main accuracy runs are single-seed.

**Available artifacts**

- Detailed algorithmic descriptions and equations for rereading, scoring, eviction, prefill, and turn boundaries.
- Model, benchmark, budget, block-size, recency-window, seed, hardware, and implementation details.
- Reported tables for main comparisons, ablations, throughput, memory, trained scorers, and additional analyses.

**Missing pieces**

- No supplied block provides a code repository, checkpoint package, executable artifact, or release instructions.
- No supplied block provides raw per-instance predictions, logs, or independent repeated-run results.
- The full appendix is referenced, but only the supplied blocks can be assessed here; unavailable artifacts cannot be assumed.

## AIDB assessment

- Novelty: High. The paper presents a distinctive training-free eviction signal: repeated reread attention as a direct accessibility test, combined with interleaved scheduling during memory-bound decoding.
- Usefulness: High for multi-turn agent serving where later requests revisit earlier context and irreversible eviction makes future demand important. The strongest evidence is the consistent advantage over listed eviction baselines and the serving-memory trade-off.
- Confidence: medium
- Recommended action: read
- Rationale: The method is clearly specified and supported by controlled comparisons, ablations, theoretical conditions, and throughput measurements. Confidence remains medium because the central claims rely on one run per configuration, limited model/benchmark coverage, conditional theory, and no supplied evidence of independent reproduction.

## Uncertainties

- **How much of the accuracy gain comes from reread attention itself versus the particular chunking, protected-prefix, recency-window, and eviction schedule outside the reported ablations?** — This determines whether the result is a broadly transferable accessibility principle or a tightly coupled implementation effect.
  - Evidence: [b00088-2bb1197b57] “Each ablation changes one part of MEMENTO and holds the rest fixed”; [b00090-a3d5b1623f] “MEMENTO’s accuracy follows the budget M and is insensitive to the recency window W and the block size B”
- **How stable are the reported task-level differences across random seeds and benchmark subsets?** — Single-run results cannot separate method effects from sampling or agent stochasticity.
  - Evidence: [b00073-8195d325d3] “Each method is run once per benchmark and model, with seed 42.”
- **How well does reread accessibility transfer to models or workloads whose future queries do not resemble cues generated by rereading prior context?** — The method's proxy assumption is central, while the theorem explicitly conditions its comparison on coverage and future-query demand.
  - Evidence: [b00016-4364324896] “the reread a stand-in for the future cue”; [b00257-267220ac6d] “reread scores do not automatically minimize δR”
- **What is the end-to-end serving cost under diverse request lengths, batch sizes, and arrival patterns beyond the specified Qwen3-8B experiment?** — The efficiency claim depends on memory bandwidth, batching, CUDA-graph behavior, and workload shape.
  - Evidence: [b00320-02fa7eaf06] “With aligned arrivals its p99 step is 13.4 ms”; [b00321-a7cb7e0f21] “The three MEMENTO rows run the same rereads and differ only in when they run”

## Open questions

- Does MEMENTO retain its advantage when evaluated with multiple independent seeds and confidence intervals on every benchmark/model pair?
- How does performance change under substantially smaller budgets, larger budgets, and budgets allocated per layer or per head?
- Can reread credit be combined with safe host-memory offloading or selective recomputation without losing the accessibility advantage?
- What workload properties predict when current-query eviction will outperform rereading, as allowed by the conditional theorem?
- How does MEMENTO compare with a stronger current-query or retrieval-based baseline under exactly matched allocation, schedule, and implementation conditions?

## Proposed AIDB experiments

- **Hypothesis:** MEMENTO's advantage is robust to stochastic variation and benchmark resampling.
  - Baseline: Full KV cache, H2O, SnapKV, Expected Attention, and MEMENTO under the paper's default settings.
  - Primary metric: Mean and 95% confidence interval for benchmark accuracy, pass1, and resolved rate over at least 5 independent seeds and fixed resampled benchmark subsets.
  - Stop condition: Stop if MEMENTO is not higher than the strongest eviction baseline on at least 2 of the 3 benchmarks, or if its confidence interval overlaps the baseline by less than a practically meaningful 2 percentage points.
- **Hypothesis:** Reread attention provides most of the benefit independently of the specific credit-merge rule and schedule.
  - Baseline: MEMENTO with mean credit aggregation and interleaved rereading; matched variants using writer attention, own-chunk-only rereading, latest-credit, sum, and maximum aggregation.
  - Primary metric: Accuracy or resolved rate at matched KV/head budget, plus reread-token latency overhead.
  - Stop condition: Stop if replacing reread attention with writer attention reduces the primary metric by less than 1 percentage point across all benchmarks, or if any variant exceeds the interleaved method by 2 percentage points or more.
- **Hypothesis:** MEMENTO's serving advantage persists under heterogeneous multi-request workloads rather than only fixed-length synchronized requests.
  - Baseline: Full attention with CPU offloading, StreamingLLM, and MEMENTO with interleaved rereading.
  - Primary metric: Requests per second, p99 decode-step latency, peak GPU memory, and task metric under mixed request lengths and staggered arrivals.
  - Stop condition: Stop if MEMENTO fails to reduce peak GPU memory by at least 30% or fails to exceed full attention throughput at matched quality on the evaluated workload mix.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:14.733006+00:00`
- Document SHA-256: `6ad5535bd3b8ec9746666b842f587c08702ebee469bde54c4ae708b65690b588`
- Metadata SHA-256: `d41dce156bdda803dd8c175bfb99ac8d38cea43529f2a966d2a8a5c9d9788ad9`
- Blocks: 352
- Deterministic repair attempts: 0
