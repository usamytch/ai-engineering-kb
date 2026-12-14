# Residency Is Not Enough: Where Agent Prompts Lose the Prefix Cache, and What the Serving Layer Can Recover

## Executive summary

The paper separates prefix-cache loss into rewrites and eviction, then measures both on production-shaped and public agent traces. Its central finding is that residency alone cannot recover rewrites: sliding elision, tool shortlisting, compaction, and serialization changes invalidate exact prefixes. A serving-path history stabilizer reduces prefill while preserving task success in the reported SWE-bench experiment, and its combination with ThunderAgent reduces remaining prefill further. The strongest evidence is controlled but bounded: many evaluations are replays, eviction is simulated rather than engine-validated, sliding elision is often opt-in, and no component has served production traffic. Canonicalization is valuable mainly for synthetic or specifically re-spelled inputs; it can reduce answer accuracy for some models and tasks.

## Problem

**Statement.** The paper studies where agent prompts lose exact prefix reuse and what a serving layer can recover without controlling the agent. It distinguishes rewrites, where earlier prompt content changes, from eviction, where cached entries are removed under memory pressure.

**Why it matters.** Exact prefix caching can skip prompt-token computation only while tokens remain identical from the beginning of the prompt. Agent loops resend full histories, so changes to tool lists, tool outputs, serialization, or history compaction can cause recomputation even when a residency policy keeps cache entries available.

**Scope.** The study covers AgentX and Exgentic traces, public OpenHands and SWE-agent trajectories, MCP servers, code and chat datasets, 19 agent harnesses, H100/vLLM experiments, llm-d routing, history stabilization, residency scheduling, tool-schema canonicalization, code canonicalization, and vLLM Agentic API patches.

## Method

The authors combine trace analysis, source inspection, replay experiments, live agent runs, differential testing, tool-call accuracy tests, and serving-system measurements. Comparisons send identical requests to each arm, use fresh engines for replays and live-agent runs, and compute prefill as prompt tokens minus engine-reported cached tokens.

### Key components

- Exact-prefix reuse is measured against previous or earlier prompts within streams, with rewrites identified when the previous prompt is not a prefix of the new one.
- Eviction is studied with bounded-cache simulations and with H100 pools using residency scheduling and llm-d routing.
- The history stabilizer defers recognized placeholder replacements and applies them in batches, while forwarding other changes exactly.
- Canonicalizers rewrite equivalent code or tool-schema representations into canonical forms; the paper separately tests semantic validity and answer accuracy.
- The implementation includes Python gateway components, Go IPP plugins, Rust Agentic API patches, Redis-backed stabilizer state, tenant cache salts, and fail-open behavior.

### Assumptions

- Exact byte or token identity is the relevant reuse criterion; the paper states that vLLM reuses a block only when its hash matches.
- Replay fidelity is sufficient for measuring cache behavior, although replayed agents do not make new decisions.
- The reported trace sets and public trajectories are representative enough to expose important loss mechanisms, while the paper explicitly limits claims about live traffic.
- Recognized placeholder formats are safe to defer when the agent has not otherwise changed the conversation.

## Main claims

- **The paper's main conceptual claim is that rewrite loss and eviction are distinct, respond differently to cache size, and require complementary remedies.**
  - Evidence: [b00003-48a56483b8] “Rewrites and eviction respond differently to cache size. A rewrite breaks reuse even when the cache is unlimited.”; [b00202-5341b44443] “Residency and stable bytes need each other.”
- **In the studied traffic, cross-request byte instability is limited, while within-session behavior such as tool shortlisting and sliding elision creates concentrated losses.**
  - Evidence: [b00009-10469e15a4] “In the traffic we study, however, the agents of each harness already send byte-identical shared context (99.4% and 99.8% cached, Section 4).”; [b00088-cad687b4de] “loss concentrates in per-call tool shortlisting (27.4% of prefill recomputed) and sliding elision (70% vs. 95% hit rate, Table 3).”
- **A serving-layer history stabilizer can approximate agent-side batching without modifying the agent.**
  - Evidence: [b00011-9e6bc1d4d6] “Our history stabilizer defers an agent’s elisions and applies them in batches. It does not modify the agent.”; [b00094-e519899952] “The history stabilizer brings batching to agents that lack it.”
- **Canonicalization is conditionally useful: it helps when equivalent context is actually re-spelled, but its accuracy effects depend on model and rewrite level.**
  - Evidence: [b00158-9febe46749] “Its effect on answer accuracy depends on the model (Tables 11 and 12).”; [b00143-1389226570] “No single level is safe for every model.”

## Results

- **On AgentX, main-agent streams had 97.5% reuse, 8.7% rewrite, and 1.8% recompute; sub-agent streams had 88.9% reuse, 26.0% rewrite, and 9.1% recompute. In Exgentic shortlisting, reuse was 71.5%, rewrite was 32.1%, and recompute was 27.4%.**
  - Context: These are trace-level comparisons against the previous request of the same stream.
  - Evidence: [b00067-20e9f1b334] “Trace / stream Requests Reuse Rewrite Recompute AgentX main agents 56,798 97.5% 8.7% 1.8% AgentX sub-agents 42,029 88.9% 26.0% 9.1% Exgentic, 4 harnesses∗ 205,052 95.8–97.0% ≤1.0% ≤0.7% Exgentic, shortlisting 15,033 71.5% 32.1% 27.4%”
- **For 5,997 SWE-agent sessions and 3,877 OpenHands sessions, no trimming produced hit rates of 95.2 and 94.7, while sliding elision reduced them to 70.0 and 40.3. The gateway stabilizer raised them to 81.5 and 61.4.**
  - Context: These are unbounded per-session replay results; they isolate rewrite behavior from eviction.
  - Evidence: [b00080-cca3385e2a] “This covers 5,997 SWE-agent sessions from one dataset shard (171k turns) and 3,877 OpenHands sessions (Table 3).”; [b00082-29fdd9a6b9] “No trimming 95.2 94.7 Sliding elision (default / window 5) 70.0 40.3 + gateway stabilizer, k=5 81.5 61.4”
- **In 100 SWE-bench Verified tasks, mean resolve rates were 15.5% for the baseline, 15.0% with the stabilizer, and 17.3% with polling=5. The stabilizer reduced computed prefill per call from 3,010 tokens to 1,794 tokens, while the reported equivalence margin was ±4.6 points.**
  - Context: This was a live SWE-agent v1.1.0 experiment with Qwen3-30B-A3B and the official test harness.
  - Evidence: [b00127-464538aa42] “We therefore ran SWE-agent v1.1.0 with Qwen3-30B-A3B on 100 SWE-bench Verified [65] tasks”; [b00127-464538aa42] “Mean resolve rates are 15.5%, 15.0% and 17.3%”; [b00127-464538aa42] “Compared to the baseline’s 3,010 tokens, the stabilizer reduces computed prefill per call to 1,794 tokens”; [b00127-464538aa42] “Two one-sided tests (TOST) [77] show the stabilizer equivalent to the baseline within ±4.6 points.”; [b00127-464538aa42] “We compare three configurations, sliding elision sent directly (4 runs), the same agent through the stabilizer (3 runs), and polling=5 (3 runs).”
- **With ThunderAgent on 96 SWE-agent sessions and an 8 GiB KV cache, sliding elision had 2,277 prefill tokens per turn and the added stabilizer reduced this to 1,415, a 38% reduction. Directly combining scheduler and stabilizer reduced prefill 52%, compared with 23% for the scheduler and 7% for the stabilizer alone.**
  - Context: The experiment used 1,729 turns, 32 concurrent sessions, a 2-second mean tool time, and 3 runs.
  - Evidence: [b00121-55a606f1ce] “We ran ThunderAgent [37] (commit 7ddc861, capacity scheduling, 1 s interval) in front of one H100 whose KV cache we limited to 8 GiB. We replayed the same 1,729 turns of 96 SWE-agent sessions, 32 at a time.”; [b00121-55a606f1ce] “Adding the stabilizer then cuts prefill per turn by 38%, from 2,277 to 1,415 tokens”; [b00121-55a606f1ce] “Together they cut prefill 52% relative to elision sent directly, against 23% for the scheduler and 7% for the stabilizer alone.”
- **Canonicalization improved synthetic renamed-code prefill by 4.07× for JavaScript renaming and 4.94× for Python renaming, but on real CodeSearchNet repository sessions it reduced prefill only 1.14–1.22×. On renamed-helper tasks, full canonicalization reduced pass rates for several models, including Granite-8B-Code from 80.7 to 24.7.**
  - Context: The paper separates synthetic workloads from real traffic and evaluates answer accuracy on tasks that must identify and call a renamed helper.
  - Evidence: [b00138-5b8eae9561] “JS rename (synthetic) 1.00× 0.97× 3.90× 1.54× 4.07× Py rename (synthetic) 1.01× 0.98× 5.02× 1.56× 4.94×”; [b00141-6e41b30992] “On real CodeSearchNet repository sessions it reduces prefill only 1.14–1.22×”; [b00145-3b8ee2ed9f] “Granite-8B-Code 80.7 24.7∗ 50.0∗ 48.0∗ 80.0”

## Experimental evaluation

### Datasets

- AgentX: 393 Claude Code sessions with prompt block hashes.
  - Evidence: [b00043-a6f56aeb26] “AgentX records 393 Claude Code sessions, with prompt block hashes only”
- Exgentic: 10,056 sessions of five harnesses on six benchmarks.
  - Evidence: [b00043-a6f56aeb26] “Exgentic records 10,056 sessions of five harnesses on six benchmarks, with full messages”
- OpenHands SWE-Gym and SWE-agent public trajectories; WildChat; APPS; CodeSearchNet; HumanEval-X; live MCP servers; SWE-bench; Azure inference traces.
  - Evidence: [b00043-a6f56aeb26] “We also use public trajectories of OpenHands (SWE-Gym [70]) and SWE-agent (Nebius [62]), the WildChat logs of real ChatGPT conversations [104], and human solutions to programming-contest problems (APPS [24]).”
- 100 SWE-bench Verified tasks for task success.
  - Evidence: [b00127-464538aa42] “on 100 SWE-bench Verified [65] tasks”

### Baselines

- Sliding elision sent directly, no trimming, agent-side polling/batching, residency scheduling, CPU KV tier, and stock versus patched vLLM Agentic API.
  - Evidence: [b00096-c6624e8d35] “no elision 92% 563”; [b00123-3b81c46d84] “ThunderAgent no trimming 86% 904 73 70.8 3.74 sliding elision 56% 2,277 114 49.6 4.01 + stabilizer 73% 1,415”
- For canonicalization, the paper uses unrewritten prompts, alternative rewrite levels, and a 96 GiB CPU KV tier.
  - Evidence: [b00149-745741d9a0] “With a 96 GiB CPU KV tier, however, both arms hit 99.9%”

### Metrics

- Prefix hit/reuse rate, rewrite share, recompute share, computed prefill, throughput, TTFT, p99 TTFT, capacity, task resolve rate, tool-call accuracy, pass rate, and differential mismatches.
  - Evidence: [b00045-393dcff4fe] “We compute prefill as prompt tokens minus the engine-reported cached tokens and report latency as TTFT.”; [b00150-40370faf57] “Tool-call function-name accuracy (%)”

### Ablations

- The study varies stabilizer versus agent-side batching, growth bounds and k values, residency scheduling, CPU KV tiers, canonicalization levels J1–J3 and L1–L3, tool-list pinning, and Agentic API opt-ins.
  - Evidence: [b00112-cb34f0c732] “Stabilizer k=5, growth 1.15 (default) 81.5% 1.02× 0.63× Stabilizer k=10, growth 1.5 85.4% 1.07× 0.52× Stabilizer k=20, unbounded 87.1%”

### Negative results

- The stabilizer has little effect when concurrent sessions evict one another, does not help summarization or truncation, and does not increase pool capacity in the reported pool experiment.
  - Evidence: [b00115-21388576d6] “When concurrent sessions evict each other, batching gains little”; [b00117-b31b487757] “Capacity does not rise.”
- Canonicalization can reduce model answer accuracy, and key sorting alone costs Mistral 1.5 points in the tool-call evaluation.
  - Evidence: [b00143-1389226570] “It lowers the pass@1 by 7.7 points on Mistral”; [b00155-5b1e79a8af] “Key sorting alone (J1) costs Mistral 1.5 points”
- The stabilizer did not reduce total model time in the live SWE-bench experiment because decoding dominated.
  - Evidence: [b00127-464538aa42] “Total model time does not fall with the stabilizer (7,763 vs. 7,828 s per run), because decoding dominates”


## Limitations

- Most replay experiments fix agent actions and therefore cannot measure how changed prompts affect future agent decisions or task outcomes.
  - Evidence: [b00207-d038e6dda5] “Replay fidelity. Replays fix the agent’s actions”
- The eviction study relies on an approximate LRU simulation and a best-case shared cache whose eviction dynamics were not validated against an engine.
  - Evidence: [b00207-d038e6dda5] “Figure 2 is a simulation (approximate LRU, one best-case shared cache, all sessions concurrent). Its ideal row reproduces the trace’s unbounded measurement, but its eviction dynamics were not engine-validated.”
- The trace-block granularity is coarser than vLLM's block granularity, so partial-block reuse is not counted.
  - Evidence: [b00207-d038e6dda5] “Trace blocks are 64 tokens or characters (vLLM uses 16), so partial-block reuse is not counted.”
- The live task-success experiment uses one model per run and rules out only effects above about 5 points.
  - Evidence: [b00207-d038e6dda5] “Scale. One model per live run; task success rules out only effects above about 5 points.”
- The stabilizer resends content that the agent dropped, creating a privacy concern for privacy-eliding sessions.
  - Evidence: [b00207-d038e6dda5] “The stabilizer re-sends content the agent dropped, so privacy-eliding sessions should not use one.”
- The components had not served production traffic at the time of the study.
  - Evidence: [b00207-d038e6dda5] “Deployment. No component has served production traffic.”

## Reproducibility

**Status:** partial

Reproduction is well specified for many controlled experiments but not fully demonstrated from the supplied material. The evidence supports partial rather than strong reproducibility because the paper states that code and results will be released, while also stating that no component has served production traffic.

**Available artifacts**

- The paper reports code and result release plans.
- The study gives hardware, software versions, datasets, measurement rules, run counts, cache settings, and several workload configurations.
- The stabilizer includes 121 adversarial and randomized tests; the IPP and Agentic API implementations have additional differential or unit tests.

**Missing pieces**

- The supplied blocks do not provide repository URLs or release identifiers for all implementation artifacts.
- Production deployment validation is absent.
- Some results use one run per pool point or simulations rather than repeated engine experiments.
- The supplied material does not include raw result files or complete configuration manifests.

## AIDB assessment

- Novelty: The strongest original contribution is the decomposition of prefix-cache loss into rewrite and eviction, followed by a serving-path history stabilizer that composes with residency scheduling. The canonicalization and Agentic API integrations extend the systems contribution.
- Usefulness: High for researchers and serving-system operators evaluating agent workloads. The paper provides actionable diagnostics: measure within-session rewrites, preserve byte stability, pair stabilization with residency, and treat canonicalization as workload- and model-dependent.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons are concrete and internally coherent, especially for sliding elision and scheduler-plus-stabilizer composition. Confidence is moderated by replay-based evaluation, simulated eviction dynamics, opt-in prevalence of sliding elision, one-model live task-success evidence, and lack of production deployment.

## Uncertainties

- **How often the reported rewrite mechanisms occur in current production workloads beyond the supplied traces is unresolved.** — The practical value of the stabilizer depends on prevalence, while the paper states that sliding elision is opt-in in current releases.
  - Evidence: [b00207-d038e6dda5] “Prevalence. Sliding elision is opt-in in current releases (Table 4); threshold rewrites are the default.”
- **The degree to which simulated eviction dynamics predict real multi-tenant engine behavior is unresolved.** — The central claim about node-scale eviction depends partly on a simulation whose eviction dynamics were not engine-validated.
  - Evidence: [b00207-d038e6dda5] “its eviction dynamics were not engine-validated.”
- **The effect of stabilizer-induced prompt growth on broader task quality and context-limit failures remains uncertain.** — The live experiment reports more context-limit exits, and deferred content may affect agents differently across tasks and models.
  - Evidence: [b00127-464538aa42] “The stabilizer configuration reaches the agent’s context limit more often, by 4.4 exits per run”; [b00207-d038e6dda5] “task success rules out only effects above about 5 points.”

## Open questions

- How does the stabilizer perform on production traffic where placeholder formats, privacy policies, and agent versions change continuously?
- Do the rewrite-versus-eviction proportions hold across additional model families, serving engines, cache policies, and multi-tenant arrival processes?
- Can the system select stabilization bounds using task quality, context-limit risk, and latency rather than prefill alone?
- What is the long-run operational cost of Redis state, tenant isolation, and fail-open behavior at production scale?

## Proposed AIDB experiments

- **Hypothesis:** The history stabilizer reduces prefill without harming task success across diverse agents when histories remain resident.
  - Baseline: For each agent, compare direct sliding elision, stabilizer-enabled sliding elision, and agent-side batching using identical tasks and fresh caches.
  - Primary metric: Paired task success difference with computed prefill per call as the co-primary systems metric.
  - Stop condition: Stop if the 95% confidence interval for task success loss exceeds 5 percentage points or if prefill reduction is below 20% after the planned task budget.
- **Hypothesis:** Combining byte stabilization with residency scheduling improves prefill and tail latency only below the eviction-saturation point.
  - Baseline: Compare direct serving, stabilizer only, residency scheduler only, and both across increasing arrival rates and cache capacities on at least two serving engines.
  - Primary metric: Prefill per turn and p99 TTFT at each arrival rate, with the saturation knee recorded.
  - Stop condition: Stop if the combined system fails to reduce prefill by at least 20% below saturation or worsens p99 TTFT by more than 10% at the target load.
- **Hypothesis:** Telemetry-gated canonicalization provides benefits on genuinely re-spelled traffic while avoiding the accuracy losses observed for aggressive code rewriting.
  - Baseline: Compare no rewriting, fixed canonicalization levels, and an online controller using cached-token telemetry on mixed real and synthetic workloads.
  - Primary metric: Net utility combining prefill reduction, median TTFT, and paired task/tool-call accuracy.
  - Stop condition: Disable a rewrite level for a tenant or model if its paired accuracy confidence interval excludes a loss greater than 1 percentage point or if measured prefill savings are below the gateway rewrite cost.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:15.351509+00:00`
- Document SHA-256: `552d2ce12903c000af5773d942aa7bfb65f72a71b27a03248dc54f4ae27cc44c`
- Metadata SHA-256: `ce629dbb82de64bf8b6574dafe5baa401eb6825213628da625578236fd0eea94`
- Blocks: 318
- Deterministic repair attempts: 0
