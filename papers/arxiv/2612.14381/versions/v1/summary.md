# CARTA: Coordinating Session Admission, Context Compaction, and Cache Eviction for Memory-Constrained LLM Agent Serving

## Executive summary

CARTA coordinates planned context compaction with session admission and cache eviction for memory-constrained LLM-agent serving. Its engine applies masking only when reusable cached tokens survive, while admission budgets idle sessions at projected compacted footprints and eviction weighs immediate and future savings against reconstruction cost. Across paired GPU replays, it improves throughput over Concur on the same engine by 14–32%, with larger gains at tighter memory pools. In a separate 106-fork task-quality study, CARTA reduces cumulative context to 0.64 of no compaction while resolving 71.7% versus 72.6%; the reported interval does not establish equivalence. Evidence is strong for the tested vLLM, models, workloads, and session-specific histories, but generalization to shared histories and other engines remains unresolved.

## Problem

**Statement.** Batch agent sessions alternate inference and tool execution while accumulating prompt history and prefix-cache state. Under a fixed GPU memory budget, excessive admission causes cache eviction, context recomputation, and throughput collapse. Compaction can reduce memory, but rewriting may invalidate reusable prefixes and require re-prefill or tool recovery.

**Why it matters.** The paper identifies a coupled systems problem: compaction alone may not increase concurrency, and cache-aware admission alone does not shorten logical histories. The central question is how to coordinate the three controls so memory savings improve throughput without causing excessive recomputation or task degradation.

**Scope.** The study covers an implementation on vLLM, Qwen3.5-9B and Qwen3.5-27B, RTX PRO 6000 and RTX PRO 5000 GPUs, SWE-bench and BrowseComp-Plus replay workloads, and a separate model-in-the-loop study of SWE-bench Verified continuations. The authors explicitly limit the demonstrated setting to session-specific tool-result histories.

## Method

CARTA prepares a per-session masking plan while a session is idle, estimates its post-compaction footprint, and sends the plan with the next request. The engine checks actual prefix residency at lookup time and applies the plan only when all reusable cached tokens survive. Admission uses projected compacted footprints for idle sessions; eviction ranks idle caches using released memory, future compaction savings, return-time estimates, and re-prefill cost.

### Key components

- Prefix-preserving compaction: the engine checks the plan before allocation and reports whether it was applied; the harness commits the matching history.
- Re-fetch-aware tool-result pricing: masking is selected when expected cumulative context savings exceed the expected cost of recovering the result.
- Compaction-aware admission: idle sessions are budgeted at planned compacted footprints, while queued and running requests use full footprints.
- Compaction-aware eviction: idle caches are ranked by memory savings over time per token re-prefilled.
- vLLM integration: the implementation modifies the prefix-cache manager while leaving the scheduler unchanged.

### Assumptions

- The re-fetch probability can be learned offline from sessions of the target model.
- Projected reductions are useful admission estimates even though planned savings are not yet physical free memory.
- Session-specific histories dominate the evaluated workloads; shared tool-result cache ownership is not evaluated.
- The timing-model analysis approximates GPU behavior sufficiently for the eviction comparison.

## Main claims

- **CARTA’s core contribution is coordination across context compaction, admission, and eviction using planned reductions before the rewrite is applied.**
  - Evidence: [b00013-63c9682340] “use planned compaction to guide admission and eviction”
- **The system preserves reusable prefix state by applying a plan only when the reusable cached prefix ends at or before the first edit.**
  - Evidence: [b00072-d3c9e8cc0a] “the engine applies the plan only if the tool results it would mask have lost their cached state”
- **The pricing policy accounts for both future context savings and recovery work.**
  - Evidence: [b00081-9976dcd378] “The rule therefore accounts for both the result’s reuse and the session in which recovery occurs.”
- **Admission and eviction use different footprint and cost signals rather than a manually tuned static cap.**
  - Evidence: [b00018-cae595cbb5] “Admission control uses projected post-compaction memory footprints for idle sessions”; [b00018-cae595cbb5] “eviction selects idle sessions based on their compaction plans”

## Results

- **Across five paired seeds, CARTA improves mean request throughput over same-engine Concur by 24% and 14% for Qwen3.5-9B at 10.9 and 15.7 GiB, and by 32% and 17% for Qwen3.5-27B at 20.0 and 34.0 GiB. The gain falls to 3% at the 23.6 GiB 9B pool.**
  - Context: These are paired comparisons on the same engine and isolate CARTA’s compaction and admission from the shared retention substrate.
  - Evidence: [b00131-0dc253984a] “Across five paired seeds, CARTA improves mean request throughput over Concur on the same engine by 24% and 14% on Qwen3.5-9B at 10.9 and 15.7 GiB, and by 32% and 17% on Qwen3.5-27B at 20.0 and 34.0 GiB”; [b00131-0dc253984a] “At the larger 23.6 GiB pool on the 9B model, the gain falls to 3%.”
- **At Qwen3.5-9B with a 10.9 GiB pool, CARTA serves 5.82 requests per second versus 4.80 for Concur on the same engine and 3.25 for Concur on stock vLLM; it finishes all 485 arrivals after 1,647 seconds versus 1,945 seconds for same-engine Concur.**
  - Context: This is a representative serving-throughput and completion-time comparison, not the full cross-condition average.
  - Evidence: [b00131-0dc253984a] “Qwen3.5-9B at 10.9 and 15.7 GiB”; [b00132-59c6dbe8d5] “CARTA serves 5.82 requests per second, compared with 4.80 for Concur on our engine and 3.25 for the best baseline on stock vLLM.”; [b00132-59c6dbe8d5] “CARTA finishes all 485 arrivals in the run after 1,647 s, compared with 1,945 s for Concur”
- **Under the 0.40 sessions-per-second load at Qwen3.5-9B and 10.9 GiB, CARTA supports 34.6 live sessions and 5.78 requests per second, versus 20.9 and 4.51 for same-engine Concur, with 5.7% versus 0.0% cold returns.**
  - Context: The comparison shows the throughput–concurrency trade-off and the residual cold-return cost under CARTA.
  - Evidence: [b00141-ec199cb0e2] “CARTA 34.6 88 5.7 5.78”; [b00141-ec199cb0e2] “Concur, our engine 20.9 56 0.0 4.51”; [b00140-a5e0e20992] “Cold returns have less than 5% of their prompt cached.”; [b00140-a5e0e20992] “Table 2: Concurrency and cache use on Qwen3.5-9B at 10.9 GiB and 0.40 arrivals per second, averaged over two seeds.”
- **In the 106-fork task-quality study, CARTA resolves 71.7% versus 72.6% without compaction and has cumulative context ratio 0.64. The resolution difference is −0.9 percentage points with a 95% interval of [−9.3,+6.6].**
  - Context: The study continues recorded states from 49 SWE-bench Verified tasks on Qwen3.5-27B; the interval does not establish equivalence to no compaction.
  - Evidence: [b00155-7ead04f8f0] “Across all 106 forks, the price, clearing and the reference rule each resolve 71.7%, compared with 72.6% without compaction”; [b00155-7ead04f8f0] “Its cumulative context ratio is 0.64”; [b00157-3c9545dd36] “The quality intervals do not establish equivalence to no compaction.”; [b00155-7ead04f8f0] “The price’s resolution difference is −0.9 percentage points with a 95% interval of [−9.3,+6.6].”
- **Compaction-aware eviction improves throughput over LRU by 1.6% on the base library and 2.1% on long sessions at 10.9 GiB; across extended scenarios it improves by 1.6–5.5% on average. Removing the future-savings term reduces gains, while ignoring planned reduction provides no consistent gain.**
  - Context: The eviction study uses a fitted timing model rather than direct GPU measurements for every scenario.
  - Evidence: [b00149-df50024f62] “Averaged over six seeds, the policy improves throughput over LRU by 1.6% on the base library and 2.1% on long sessions at 10.9 GiB.”; [b00149-df50024f62] “gains range from 1.7% to 5.5%”; [b00149-df50024f62] “ignoring the planned reduction Δ provides no consistent gain.”

## Experimental evaluation

### Datasets

- Base library: prefixes of 119 mini-SWE-agent trajectories; sessions average 17 requests.
  - Evidence: [b00127-20d493a640] “The default base library contains prefixes of 119 mini-SWE-agent trajectories on SWE-bench tasks, averaging 17 requests per session”
- Long-session library: 119 complete trajectories, truncated before prompts exceed 38K tokens.
  - Evidence: [b00242-db37dedc6a] “The long sessions replay a second library of 119 complete trajectories.”; [b00242-db37dedc6a] “A long session ends before any request that would pass 38,000 tokens”
- BrowseComp-Plus search-agent workload with 119 sessions.
  - Evidence: [b00339-31f403b5dd] “The benchmark’s released runs of GPT-5 and o3 with BM25 search supply 119 sessions”
- Model-in-the-loop task-quality study: 106 forks from 49 SWE-bench Verified tasks.
  - Evidence: [b00154-ba39511ce0] “the 27B model continues 106 states, or forks, from recorded trajectories of 49 SWE-bench Verified tasks”

### Baselines

- Concur on the same engine and stock vLLM.
  - Evidence: [b00128-19fa711f80] “Concur also runs on our engine to separate the benefit of CARTA’s compaction and admission from that of the retention substrate.”
- Static admission cap, ThunderAgent, Continuum TTL pin, Agentix-style PLAS, and no admission control.
  - Evidence: [b00128-19fa711f80] “we evaluate a static admission cap, Concur [7], ThunderAgent [23], Continuum’s TTL pin [27], Agentix-style program-level attained-service priority (PLAS) [38], and no admission control”
- Compaction and cache alternatives: rolling masking, tool-result clearing, summarization, and SinkWin.
  - Evidence: [b00151-92b25a39f0] “rolling observation masking [59, 31], tool-result clearing [3], summarization [31], and SinkWin”
- LRU for the eviction ablation.
  - Evidence: [b00366-6be242db2b] “We compare CARTA, which evicts in the order of Eq. (4), with LRU”

### Metrics

- Request throughput in requests per second and cohort completion.
  - Evidence: [b00129-96806f957e] “Request throughput counts agent requests completed from 300 to 1,200 s, divided by 900 s.”; [b00255-3e46fc116a] “Cohort completion counts the sessions of the scored cohort”
- Live sessions, running-request memory, cold returns, lost caches, and prefill/re-prefill.
  - Evidence: [b00257-782d1530c0] “Live sessions is the mean number of sessions admitted at a time”; [b00261-a78be140aa] “Re-prefill per lost cache is the mean number of tokens that a request with a lost cache prefills beyond its new tokens.”
- Resolved task rate, steps, cumulative context ratio, generated tokens, repeated calls, and missing-file errors.
  - Evidence: [b00422-e6f0333ffb] “Resolved is the share of forks whose submitted patch passes SWE-bench’s tests”; [b00422-e6f0333ffb] “Cumulative context (“Tokens held” in Figure 11) sums over a continuation’s requests”

### Ablations

- Eviction ablations remove the future-savings term, planned reduction, or queued-last ordering; single-quantity Largest plan is also compared.
  - Evidence: [b00375-f34cb2896d] “without Δ, CARTA gains nothing over LRU. Without T, CARTA re-prefills 6–12% less than LRU but serves 0.5–3.3 percentage points less than with T”; [b00377-edcbfb1155] “evicting the cache whose plan masks the most (Largest plan)”
- A padded ablation separates prompt switching from actual context reduction.
  - Evidence: [b00295-d05921b2ce] “The padded ablation switches under the same condition but pads the masked results back to full length.”
- Admission is tested with no compaction, rolling masking, clearing, summarization, and SinkWin under CARTA’s limit.
  - Evidence: [b00358-a692623cc9] “we run no compaction, rolling masking, clearing, summarization and SinkWin under CARTA’s admission limit”

### Negative results

- Adding compaction to the tested Concur configuration does not improve throughput because admission remains near its previous level.
  - Evidence: [b00291-0649965e64] “Concur admits 21.4 sessions on average against 22.2 without compaction and serves 4.50 requests per second against 4.61.”
- Rolling masking serves less than no compaction because its rewrites make 71% of returning requests cold.
  - Evidence: [b00153-88cf1bc562] “Rolling masking serves less than no compaction because its rewrites make 71% of returning requests cold.”
- The quality intervals do not establish equivalence to no compaction.
  - Evidence: [b00157-3c9545dd36] “The quality intervals do not establish equivalence to no compaction.”
- The largest-plan eviction heuristic can outperform CARTA in some extended-tool-time scenarios but incurs more re-prefill.
  - Evidence: [b00149-df50024f62] “A simpler largest-plan policy achieves higher throughput in some extended-tool-time scenarios, but incurs more re-prefill.”


## Limitations

- The primary replay evaluation uses fixed recorded trajectories and does not model changes in agent behavior caused by compaction.
  - Evidence: [b00127-20d493a640] “These replays measure serving cost without modeling changes in agent behavior.”
- The task-quality result is uncertain because the reported intervals do not establish equivalence to no compaction, and 36 forks contributed to fitting the pricing model.
  - Evidence: [b00157-3c9545dd36] “The quality intervals do not establish equivalence to no compaction.”; [b00157-3c9545dd36] “The pooled study includes 36 forks whose continuations contributed to fitting.”
- The experiments use session-specific synthetic tool-result tokens, so shared histories and shared cache ownership are not evaluated.
  - Evidence: [b00086-ba5a9a6758] “In our experiments, every replayed session has its own synthetic tokens, so sessions share no cached state of tool results.”
- The demonstrated system is implemented on one serving engine; the authors identify multiple engines and shared histories as future work.
  - Evidence: [b00168-143ab0906a] “These results were obtained on a single serving engine with session-specific tool-result histories.”
- Compaction-aware eviction gains are partly supported by a timing model rather than direct GPU execution across all tested scenarios.
  - Evidence: [b00366-6be242db2b] “Both run in a timing model of the Qwen3.5-9B engine.”

## Reproducibility

**Status:** partial

The experimental protocol is unusually detailed and includes paired and held-out seeds, but independent reproduction remains partial because executable artifacts and raw data are not supplied.

**Available artifacts**

- The supplied blocks specify models, GPUs, cache pools, workloads, arrival process, baselines, metrics, seeds, aggregation, and many implementation details.
- The paper reports the vLLM base version as 0.22.1rc1.dev327.
- The paper states that CARTA’s engine changes are about 440 lines in three prefix-cache-manager modules.

**Missing pieces**

- No code repository, commit, executable artifact, or complete configuration bundle is supplied in the document blocks.
- The full per-seed raw measurements and all appendix tables are not available as structured artifacts here.
- The exact implementation of every baseline is not independently inspectable from the supplied blocks.

## AIDB assessment

- Novelty: High within the supplied evidence: CARTA unifies planned logical compaction, execution-time prefix-preservation checks, compaction-aware admission, and compaction-aware eviction.
- Usefulness: High for systems evaluating memory-constrained batch agent serving. The strongest evidence is the same-engine throughput improvement across models and memory pools, plus explicit ablations of eviction terms.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons and ablations are substantial, but the task-quality result is not conclusive, the replay workload fixes future behavior, and generalization to shared histories or other engines is explicitly open.

## Uncertainties

- **How CARTA performs when sessions share tool-result histories or cached prefixes.** — The pricing and projected savings may overestimate realized memory reduction when shared state prevents a plan from being applied.
  - Evidence: [b00086-ba5a9a6758] “Pricing tool results shared among sessions is necessary for systems with complex agent behaviors like replication. We leave this for future work.”
- **Whether the task-resolution rate is preserved under genuinely interactive, behavior-changing trajectories.** — Replay experiments fix future requests, while compaction can induce re-fetches and additional agent steps.
  - Evidence: [b00127-20d493a640] “future requests remain fixed.”; [b00127-20d493a640] “These replays measure serving cost without modeling changes in agent behavior.”
- **Whether the pricing model transfers across models, repositories, tool distributions, and task domains.** — The predictor is learned from target-model sessions and the task-quality fit uses a subset of forks.
  - Evidence: [b00082-779245e2bf] “The probability p is learned offline from sessions of the target model.”; [b00157-3c9545dd36] “The pooled study includes 36 forks whose continuations contributed to fitting.”
- **How sensitive results are to GPU architecture, scheduler interactions, and cache-unit design beyond the tested vLLM substrate.** — The reported implementation and strongest comparisons use one serving engine and a limited set of hardware/model combinations.
  - Evidence: [b00168-143ab0906a] “These results were obtained on a single serving engine”

## Open questions

- Does CARTA retain its throughput and task-quality trade-off with shared histories, replicated agents, or multi-engine state transfer?
- Can the re-fetch predictor be trained without using continuations that also contribute to task-quality evaluation?
- How does performance change under online, behavior-changing trajectories rather than fixed replays?
- What is the end-to-end benefit when compaction planning, model inference, tool execution, and cache movement contend on production workloads?

## Proposed AIDB experiments

- **Hypothesis:** CARTA’s throughput advantage persists when multiple sessions share tool-result prefixes and cache ownership is explicitly modeled.
  - Baseline: Same-engine Concur and CARTA with session-specific histories, evaluated under identical shared-history workloads.
  - Primary metric: Mean request throughput with cohort completion and realized versus projected memory savings.
  - Stop condition: Stop if CARTA’s throughput advantage is below 5% over Concur in at least 3 of 5 held-out seeds or if shared-state accounting causes projected savings to differ from realized savings by more than 10%.
- **Hypothesis:** Online behavior changes caused by masking preserve task resolution while reducing cumulative context relative to no compaction.
  - Baseline: No compaction, fixed-window masking, and CARTA on identical live agent tasks with identical initial seeds.
  - Primary metric: Task resolution rate with 95% task-bootstrap interval, plus cumulative context ratio and repeated tool calls.
  - Stop condition: Stop if CARTA’s resolution interval is more than 5 percentage points below no compaction or if cumulative context is not at least 20% lower.
- **Hypothesis:** The re-fetch pricing model transfers across models and repositories without materially increasing recovery work.
  - Baseline: A per-domain refit, a constant re-fetch probability, and CARTA’s original predictor.
  - Primary metric: Held-out re-fetch-count ratio, calibration error, task resolution, and throughput.
  - Stop condition: Stop if the original predictor’s held-out predicted-to-observed re-fetch ratio leaves [0.8,1.2] or if task resolution falls more than 5 percentage points below the best baseline.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:18.718187+00:00`
- Document SHA-256: `3395cca2499a1cec3d1a482505e60eb479b6e0d168ae5b15344dfa7ec8839b31`
- Metadata SHA-256: `5887080dd191172821aac3ffb86e1f4bf18a047d9cb855217546b437d0adfc5d`
- Blocks: 454
- Deterministic repair attempts: 0
