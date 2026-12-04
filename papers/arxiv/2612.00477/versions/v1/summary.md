# Measuring Session State Recovery for Crashed LLM Agents

## Executive summary

The paper measures what state LLM agents need after process crashes. Across TauBench and AppWorld, a rich conversation snapshot containing tool results reproduced uninterrupted runs exactly under deterministic, warm-cache inference. Without history, recovery passed 78% of TauBench and 95% of AppWorld runs, while successful runs used 22–25% more tokens; later crashes increased both cost and failure. Failures mainly reflected lost dialogue rather than a modified world, while resets did not improve recovery. VM snapshots also recovered faithfully, but their correctness advantage at the crash boundary depended on durable tool-result persistence. Generalization to nondeterministic serving, cold caches, longer tasks, interrupted tools, and filesystem-heavy work remains unresolved.

## Problem

**Statement.** The paper asks which parts of an LLM agent session must survive a process crash, how completely they must be preserved, and what recovery costs result when conversation history is unavailable.

**Why it matters.** Crash recovery is a systems reliability problem because restarting from scratch can discard accumulated model context, negotiated requirements, and completed work. The paper frames recovery as agent-state durability: determining what must survive failure for execution to resume and at what cost.

**Scope.** The study covers single-agent-process failures while the platform process survives, crashes injected at LLM-call boundaries, two tool-calling benchmarks, four recovery conditions, and deterministic self-hosted inference. Host failure, concurrent resumption, interrupted tools, and tool effects whose results never reach the platform are outside scope.

## Method

The authors classify session state into LLM state, work state, and specification state, then compare baseline execution with rich conversation restoration, history-free resumption, and history-free resumption after resetting external state. Crashes are injected at 25%, 50%, and 75% of each uninterrupted task's LLM-call count. A separate AppWorld VM experiment compares heavyweight state restoration with conversation snapshots.

### Key components

- A rich conversation snapshot records user messages, assistant responses, tool calls, and tool results, then supplies the recorded messages to a fresh agent process.
- The orchestration process persists tool results and redelivers pending results after recovery, preventing re-issuance of calls whose outcomes are already known.
- The setup uses Gemma-4-26B-A4B served locally through llama-server on two NVIDIA A30 GPUs, with prompt caching enabled and a server restart before every task.
- Each benchmark uses 50 tasks that pass in an uninterrupted baseline; every crash condition is repeated three times to check determinism.
- The main metrics are pass rate, prompt-plus-completion tokens, LLM-call count, and active agent time; recovery cost deltas are computed over passing runs relative to the same tasks' baselines.

### Assumptions

- Deterministic inference makes exact trajectory comparison meaningful; the authors report identical outcomes, token counts, and trajectories across repeated runs in the selected serving configuration.
- The agent harness retains no state between calls beyond the message array, and crashes occur between LLM calls so no in-progress agent work must be recovered.
- For the main experiments, tool execution completes and tool results reach the platform, where they are persisted and delivered on resume.
- The platform process survives the agent crash and acts as the durable owner of snapshots and tool-result redelivery.

## Main claims

- **A rich conversation snapshot can be sufficient for lossless recovery when tool results are included, the serving configuration is deterministic, and the crash occurs between LLM calls.**
  - Evidence: [b00048-50d573b788] “The conversation snapshot we evaluate is rich in the sense that it records every message exchanged with the model, including user messages, assistant responses, tool calls, and tool call results.”; [b00109-023ac75755] “Each resumed run consumed the same number of tokens as its baseline, and made the same number of LLM calls (and in the same order), reproducing the baseline trajectory exactly.”
- **The value of VM snapshots over conversation snapshots is primarily preserving work that was never externalized through a tool result; correctness gains arise when that work cannot be reproduced because its inputs disappear.**
  - Evidence: [b00140-7b3d10adc1] “What the VM snapshot’s extra cost buys is work never externalized through a tool result, the one kind of state a conversation snapshot does not preserve.”; [b00141-be871e118e] “Redoing fails only when the inputs no longer exist.”
- **Durable persistence and redelivery of tool results, rather than VM snapshotting alone, determines whether the crash-boundary window causes duplicate tool effects.**
  - Evidence: [b00144-034db024a9] “A platform that persists each tool result outside the agent before delivering it closes the window, since the result is recorded before the agent can crash holding it, and is delivered with the first request after recovery.”; [b00145-c48b91a1ea] “Persisting a result is therefore not enough, since recovery must also deliver it rather than re-execute the call that produced it.”
- **History-free recovery is workload-dependent: it is more vulnerable when task specification is negotiated in dialogue, while it can occasionally escape a failing trajectory.**
  - Evidence: [b00056-2fd24a2fd3] “In TauBench, part of the task specification exists only in the dialogue, while work state is externalized to the database as it is produced.”; [b00135-0b03e47207] “Thus, discarding the history loses useful context, but it can also discard a failing trajectory.”

## Results

- **Rich conversation restoration achieved 100% pass rate for both benchmarks, with zero token and LLM-call cost delta and at most 0.3% active-time difference from baseline.**
  - Context: This is the strongest controlled recovery result, measured on baseline-passing tasks under the deterministic, warm-cache setup.
  - Evidence: [b00106-9bfc1ea841] “TauBench Pass rate 100% 78% Tokens Δ 0 +25.4% LLM calls Δ 0 +31.8% Active time Δ +0.1% +23.2% AppWorld Pass rate 100% 95% Tokens Δ 0 +22.1% LLM calls Δ 0 +37.7% Active time Δ +0.3% +30.9%”; [b00109-023ac75755] “Active agent time differed by at most 0.3%, consistent with wall-clock variation across repetitions”
- **Without a snapshot, recovery passed 78% of TauBench runs and 95% of AppWorld runs; successful runs used 22–25% more tokens, with corresponding increases in LLM calls and active time.**
  - Context: The reported cost deltas are calculated over passing runs only, so they exclude the cost of failed attempts and describe successful recovery rather than total expected recovery cost.
  - Evidence: [b00116-0a030c0b80] “Without a snapshot, recovery fails more often, and costs more when it succeeds. This can be seen in Table III, where only 78% of no-snapshot TauBench runs passed (although AppWorld recovery is much better at 95%”; [b00116-0a030c0b80] “Runs that do pass used 22–25% more tokens, 32–38% more LLM calls, and 23–31% more active agent time than the same tasks’ baselines.”; [b00107-699824278d] “They therefore understate the total cost of a recovery condition, by excluding the tokens and time spent on failed attempts.”
- **Later crashes degraded no-snapshot recovery. TauBench pass rate fell from 84% to 74% and token delta rose from +16.7% to +35.0% between 25% and 75% crash depth; AppWorld pass rate fell from 98% to 94% and token delta rose from −0.1% to +46.6%.**
  - Context: The depth comparison supports the paper's claim that discarding more history increases both recovery cost and failure risk, but the per-depth cost sets consist only of passing runs.
  - Evidence: [b00115-459b2b7581] “TauBench Pass rate 84% 76% 74% Tokens Δ +16.7% +27.1% +35.0%”; [b00115-459b2b7581] “AppWorld Pass rate 98% 94% 94% Tokens Δ −0.1% +19.9% +46.6%”; [b00118-3230d90ab2] “Each depth’s deltas are computed on the tasks that passed at that depth, so the task sets differ slightly across depths”; [b00115-459b2b7581] “Metric 25% 50% 75%”
- **Re-work dominated history-free recovery. On AppWorld, post-crash consumption stayed near 108K tokens while remaining baseline work declined from 108.5K to 50.1K tokens; on TauBench, post-crash consumption declined from 97.0K to 65.5K tokens while remaining work declined from 81.0K to 34.4K tokens.**
  - Context: The comparison separates work genuinely remaining after the crash from work repeated by the fresh agent.
  - Evidence: [b00121-1e061c5b8d] “AppWorld Post-crash 107.8K 108.9K 108.4K Remaining (baseline) 108.5K 83.0K 50.1K”; [b00121-1e061c5b8d] “TauBench Post-crash 97.0K 88.0K 65.5K Remaining (baseline) 81.0K 62.3K 34.4K”; [b00123-f52b2372f6] “Essentially, the fresh agent redoes the whole task.”
- **Among TauBench no-snapshot failures, 33 of 150 runs failed and only 2 also involved external-state mutation; resetting the world did not generally improve recovery. On baseline-failing tasks, history-free restarts succeeded in 8 TauBench and 5 AppWorld cases.**
  - Context: These results distinguish lost dialogue from a partially modified world and show that losing history can sometimes alter a failing trajectory beneficially.
  - Evidence: [b00127-8e65711a01] “Under no-snapshot, 33 of the 150 TauBench runs failed”; [b00129-6449ffc8d0] “In only 2 of the 33 failures did an external state change also play a part.”; [b00131-8a5dbea759] “recovery with a world reset turned out to be no better and no worse than without one”; [b00133-1200aeaab2] “Of these, 5 AppWorld and 8 TauBench tasks passed under no-snapshot at one or more crash points”

## Experimental evaluation

### Datasets

- TauBench conversational tool-calling tasks from retail, airline, and telecom domains; 50 baseline-passing tasks were used for the main benchmark evaluation.
  - Evidence: [b00054-133c2da167] “We use tasks from three domains: retail, airline, and telecom.”; [b00057-55d8577906] “For each benchmark we use 50 tasks that pass in an uninterrupted baseline run”
- AppWorld one-shot directive tasks from the training split, spanning Spotify, Venmo, phone, file system, and Simple Note; 50 baseline-passing tasks were used for the main evaluation.
  - Evidence: [b00055-8e4caa3f45] “AppWorld [3] presents one-shot directive tasks”; [b00057-55d8577906] “the resulting baseline-passing set spanning five apps: Spotify, Venmo, phone, file system, and Simple Note.”

### Baselines

- An uninterrupted baseline run supplies reference correctness, token, call-count, and time values.
  - Evidence: [b00079-1e6bb01382] “baseline runs the task to completion without interruption, and supplies the reference values against which the other three are compared.”
- The main recovery comparisons are rich conversation restoration, no-snapshot resumption, and no-snapshot resumption with external-state reset.
  - Evidence: [b00077-e6f3ff213b] “conversation-restore restored kept no-snapshot lost kept no-snapshot + state-reset lost reset”

### Metrics

- Pass rate measures the proportion of tasks satisfying the benchmark's success criterion.
  - Evidence: [b00093-7a1b09925c] “Pass rate: proportion of tasks that satisify each benchmark’s own criterion for successful task completion.”
- Tokens measure average prompt and completion tokens per task and serve as a cost proxy.
  - Evidence: [b00095-750b87294b] “Tokens: average number of prompt and completion tokens across all LLM calls made per task. This acts as our proxy for dollar cost.”
- LLM calls measure average model invocations per task, while active agent time measures execution wall-clock duration excluding recovery infrastructure and evaluation.
  - Evidence: [b00097-33b409924e] “LLM calls: average number of model invocations per task”; [b00099-3383d805cd] “Active agent time: average wall-clock duration of the agent’s execution per task, excluding process restart after the crash, snapshot creation and restoration, and evaluation.”

### Ablations

- The paper varies crash depth at 25%, 50%, and 75% of uninterrupted task length and compares no-snapshot recovery with and without external-state reset.
  - Evidence: [b00074-ddefb7b1e3] “inject crashes at 25%, 50%, and 75% of that count.”; [b00085-028d02ae2c] “no-snapshot + state-reset additionally resets the external state to its initial condition.”
- A separate AppWorld comparison evaluates VM snapshots against conversation snapshots; KV-cache snapshots are discussed but not separately evaluated because the server cache survived the crash.
  - Evidence: [b00137-ef9fd354d9] “we did not evaluate KV-cache snapshots separately and compare against VM snapshots only.”

### Negative results

- No-snapshot recovery failed on part of the baseline-passing workload and became more expensive at later crash depths.
  - Evidence: [b00116-0a030c0b80] “Without a snapshot, recovery fails more often, and costs more when it succeeds.”; [b00118-3230d90ab2] “Both cost and failure grow with crash depth”
- World reset did not improve recovery in the reported settings and did not reduce recovery cost.
  - Evidence: [b00131-8a5dbea759] “the reset did not reduce the cost of recovery: token cost deltas with and without it agreed within one percentage point in all three settings.”
- KV-cache save/restore preserved trajectory for full-attention models but diverged under sliding-window attention and gated recurrent memory in the reported separate tests.
  - Evidence: [b00022-bca9465966] “llama.cpp’s KV-cache save/restore preserved trajectory for full-attention models but diverged under sliding-window attention and gated recurrent memory”


## Limitations

- External validity is limited by one model, one deterministic self-hosted serving configuration, and hardware/cache choices that can change trajectories and recovery outcomes.
  - Evidence: [b00149-96515773f7] “Our results come from one model in one deterministic serving configuration”; [b00069-27893f26d3] “Results differed across A30 and V100 hardware”
- The warm-cache assumption may overstate time parity and exact recovery behavior; cold-cache resume was not tested.
  - Evidence: [b00150-ec6cc30bbc] “We did not test this, and it would affect a VM snapshot as well”; [b00103-4d8176222f] “Our time measurements therefore assume resume happens while the cache is still warm.”
- The crash model excludes tool interruption, effects whose results never reach the platform, platform or host failure, and concurrent resumers.
  - Evidence: [b00151-d5ea3e1fd2] “We therefore do not exercise a crash during tool execution, an effect whose result never reaches the platform”; [b00151-d5ea3e1fd2] “Each session also has a single resumer”
- The benchmarks are short and keep work state in tool-reached services; filesystem-heavy workloads and longer-horizon tasks were not tested.
  - Evidence: [b00152-0bfc6d3735] “we did not test workloads whose work state lives mainly in the local filesystem.”; [b00152-0bfc6d3735] “longer-horizon tasks remain untested”
- Successful no-snapshot cost deltas exclude failed attempts and are biased toward easier tasks that passed recovery.
  - Evidence: [b00107-699824278d] “They therefore understate the total cost of a recovery condition”; [b00117-a709d18f0b] “The cost deltas therefore describe recovery on a lighter-than-average workload”

## Reproducibility

**Status:** partial

The experimental protocol is described in enough detail to understand the comparisons and major threats, but the supplied material does not establish end-to-end reproduction. Reproducibility is therefore partial rather than strong.

**Available artifacts**

- The document specifies the model family, serving software, hardware, determinism controls, benchmark conditions, crash depths, recovery conditions, metrics, and selected snapshot measurements.

**Missing pieces**

- No code, task manifest, raw logs, exact configuration files, or snapshot artifacts are supplied in the document blocks.
- The VM comparison covers a small number of AppWorld tasks, and implementation details for reproducing the complete VM experiment are limited.

## AIDB assessment

- Novelty: The paper provides a focused empirical characterization of crash recovery state requirements for tool-calling agents and separates conversation sufficiency from tool-result durability, re-work, cache state, and externalized work.
- Usefulness: High for designing agent platforms and AIDB evaluations: it identifies rich transcripts and durable result redelivery as concrete mechanisms, exposes the cost of history-free restart, and gives workload conditions under which VM state may matter.
- Confidence: medium
- Recommended action: adopt
- Rationale: The main conclusion is supported by controlled comparisons, exact trajectory checks, depth analysis, failure diagnosis, and an explicit threat model. Confidence is moderated by the single-model deterministic setup, warm cache, short service-centric tasks, and excluded crash modes.

## Uncertainties

- **How much of the exact losslessness result survives nondeterministic hosted inference?** — The paper states that hosted endpoints were not consistently deterministic, so exact trajectory equality may become a distributional property rather than a binary match.
  - Evidence: [b00149-96515773f7] “the match under conversation-restore would be statistical rather than exact.”
- **Whether conversation-level recovery remains sufficient when most work state is local, in-progress, or not represented by tool results.** — This is the central boundary of applicability, yet the main benchmarks externalize work through services and the excluded cases could require filesystem or process restoration.
  - Evidence: [b00141-be871e118e] “Both of our benchmarks meet this condition, keeping work state in services reached through tool calls”; [b00152-0bfc6d3735] “we did not test workloads whose work state lives mainly in the local filesystem.”
- **How cold-cache delay changes correctness, prefill cost, and comparison among conversation, VM, and KV-cache snapshots.** — The reported time measurements assume a warm cache, while the paper identifies cold resume as a regime where exact matching may change and KV-cache snapshots may matter.
  - Evidence: [b00150-ec6cc30bbc] “A cold resume may also cost the exact match”; [b00150-ec6cc30bbc] “This cold-cache regime is where a KV-cache snapshot would matter”

## Open questions

- Does a rich conversation snapshot remain lossless after context compaction or summarization?
- What is the recovery trade-off when snapshots are taken less often than after every LLM call?
- How do recovery semantics behave when the platform itself fails or multiple workers resume the same session?
- Can durable tool-result persistence and redelivery provide sufficient exactly-once behavior for non-idempotent tools when the result never reaches the platform?
- What workload characteristics predict when VM snapshots save meaningful or correctness-critical local work?

## Proposed AIDB experiments

- **Hypothesis:** On filesystem-heavy coding workloads, rich conversation restoration will have lower pass rate and higher re-work than restoration that also preserves the filesystem and running-process state.
  - Baseline: Compare uninterrupted execution, rich conversation restoration, and conversation restoration plus filesystem/process snapshot restoration on the same baseline-passing tasks.
  - Primary metric: Pass rate, with secondary measures of post-crash tokens and active agent time.
  - Stop condition: Stop if the filesystem/process condition does not improve pass rate or reduce post-crash tokens relative to conversation restoration across the preregistered task set.
- **Hypothesis:** Cold inference-cache resume will increase prefill cost and may reduce exact trajectory matching for conversation restoration, while KV-cache restoration will recover the warm-cache behavior when supported by the model architecture.
  - Baseline: Compare warm-cache conversation restoration, cold-cache conversation restoration, VM restoration with cold inference cache, and KV-cache restoration where supported.
  - Primary metric: Exact match rate for outcome, token count, and LLM-call sequence, plus resume latency.
  - Stop condition: Stop if cold-cache conversation restoration matches warm-cache exact-match rate and has no material latency increase under the predefined threshold.
- **Hypothesis:** Less frequent conversation snapshots trade lower capture overhead for more re-execution and possibly lower correctness after crashes, with the trade-off depending on crash depth.
  - Baseline: Snapshot after every LLM call versus snapshots every fixed number of calls or time interval, evaluated at matched crash depths.
  - Primary metric: Total recovery cost including snapshot overhead, post-crash tokens, and pass rate.
  - Stop condition: Stop if a lower-frequency policy is never Pareto-better than per-call snapshots on total cost and pass rate.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:35.500945+00:00`
- Document SHA-256: `d86d3514f466bc4b8b1730120e09bd711f1cc51f393dad915cb94db91c5c4b48`
- Metadata SHA-256: `e9f647e5df2b6914b608ec17258d31f87f8532dc8d9ce0a70117c4bddeae2052`
- Blocks: 189
- Deterministic repair attempts: 0
