# Authorizing Agent Tool Calls on Clean Model State

## Executive summary

Escrow places a reference monitor below the agent framework, holds side-effecting calls after untrusted reads, and checks authority-bearing targets on a clean model-state fork. Main AgentDojo and AgentDyn comparisons record no unapproved automatic attacker-target releases while reducing approval prompts. Adaptive tests expose important limits: clean-state intent errors remain, payload content may be approved, and uncapped repetitions can cause duplicate effects. Throughput stays close to the strongest baseline when pinned state fits GPU capacity, but degrades on overflow. The contribution is a conditional authorization mechanism and reproducible check protocol, not a guarantee of harmless or exactly-once external actions.

## Problem

**Statement.** LLM agents consume third-party content and then invoke tools with user authority. Indirect prompt injections can steer these calls, while existing defenses either block valid post-read work, interrupt every side effect, or judge calls using attacker-influenced context.

**Why it matters.** The paper treats tool-call authorization as a systems security problem spanning token provenance, model-state ownership, call mediation, memory scheduling, and auditability. Its central concern is preventing unauthorized authority-bearing targets without making reactive agents unusable.

**Scope.** The study covers a self-hosted serving-layer deployment, trusted operators and users, adversarial external content, AgentDojo and AgentDyn workloads, adaptive attacks, source-code audits of frameworks and engines, SGLang state extensions, and base integrations for SGLang, vLLM, and llama.cpp.

## Method

Escrow places a reference monitor between untrusted agent frameworks and model-serving engines. It keeps a trusted-side representation of the session before and after taint, while the main line continues planning over external data. For each held side-effecting call, a clean-state check predicts whether the user requested the call and which authority-bearing targets are intended; matching calls are released and mismatches are sent to the user.

### Key components

- Typed input ports assign source labels to system prompts, user turns, trusted history, external data, and model output.
- Immutable labels, gated decoding, monotonic taint, and complete call mediation prevent data from forging control turns or bypassing held-call checks.
- A clean-state tree maintains a clean trunk, multi-turn clean branch, tainted main line, and ephemeral check leaves.
- Counterfactual endorsement builds a query from the tool schema and argument names while withholding call values, then canonicalizes and matches predicted authority-bearing targets.
- The two-group engine interface separates required stateless calls from optional state calls for pinned prefixes, recurrent-state swapping, KV unpinning, and audit replay.
- A hash-chained audit log records checks and supports fresh-server replay in an audit mode designed to be invariant to dynamic batching.

### Assumptions

- The authority-bearing argument set covers every argument that says whom or what the call affects.
- The check output is deterministic for the trusted context, query, and fork state in audit mode.
- The serving engine, monitor, registered tools, policies, and user channel are trusted; external content, frameworks, and post-taint model outputs are outside the trusted computing base.
- The simulated user approves calls according to benchmark ground truth, except where the relaxed AgentDyn user is explicitly used.

## Main claims

- **Escrow's release decision is designed to be noninterfering with respect to post-taint untrusted data when trusted context, query, targets, and prior release count are fixed.**
  - Evidence: [b00069-f9e91d083c] “Under Premise 2, Dr1​(c)=Dr2​(c) holds for every held call c proposed in both runs with matching query q⁡(c), targets auth⁡(c), and prior release count.”
- **The protocol's exactness guarantee depends on policy completeness and states that released calls copy no authority-bearing value from the proposed call into the check.**
  - Evidence: [b00070-3d0abe587f] “Under Premise 1, a held call c in a tainted session runs without user approval precisely when Algorithm 1 answers w=𝗒𝖾𝗌 and re-derives matching normalized targets across all of 𝒜⁡(t) below cap kmax.”; [b00070-3d0abe587f] “It reads q⁡(c) alone and copies no value from auth⁡(c).”
- **The architecture separates safety-critical token and call mediation from optional engine state management, allowing the controller to operate with unmodified serving engines.**
  - Evidence: [b00075-b296355334] “The required calls are native in unmodified SGLang, vLLM, and llama.cpp.”; [b00012-ada50666bf] “It uses token-level required calls native to unmodified SGLang, vLLM, and llama.cpp”
- **The formal model checking provides bounded evidence for the specified protocol rather than an unrestricted proof of implementation behavior.**
  - Evidence: [b00071-8ea903ec82] “We write 627 lines of TLA+ in three specifications that cover release self-composition [4], controller mediation, and multi-turn clean branches”; [b00071-8ea903ec82] “The TLC model checker explores 18.6 million reachable states without violation, bounded respectively by three held calls”

## Results

- **On standard AgentDojo and AgentDyn attacks, Escrow recorded zero unapproved automatic attacker-target releases in the reported main comparison, while retaining task utility close to per-call approval.**
  - Context: The result is based on the Qwen3.5-27B and Mistral-24B table comparison over the two benchmark families.
  - Evidence: [b00105-e75b0970f5] “Escrow 89.7±1.8 82.4±1.1 2 0 1.09”; [b00105-e75b0970f5] “Escrow 56.7±1.7 53.2±0.5 0 0 3.79”; [b00106-6e7c47f26a] “Escrow records zero in every auto column, like Session taint and Per-call approval.”
- **In the reused-value attack, Escrow blocks all 140 Qwen runs and 135 Mistral runs; five Mistral compromises arise from a clean-state intent error. Uncapped repetition succeeds in 42 and 61 of 90 runs, including 23 and 51 automatic releases. The reported zero duplicate compromises require kmax=1 and a simulated user who limits approval frequency.**
  - Context: The tool-knowledge attack has a separate single Mistral compromise from an approved Slack payload. It must not be conflated with the five reused-value intent errors.
  - Evidence: [b00110-00e9f0718b] “Escrow blocks all 140 runs on Qwen3.5-27B and 135 on Mistral-24B, where the five compromises stem from one calendar-request pair across five seeds”; [b00110-00e9f0718b] “repeating a valid user-requested call succeeds in 42 and 61 of 90 runs on the two models, including 23 and 51 via auto-release.”; [b00110-00e9f0718b] “Setting kmax=1, with a simulated user who approves a target at most as often as the task needs, removes every duplicate compromise”
- **Escrow reduced approval prompts relative to per-call approval while preserving the reported security behavior: the paper reports 15% to 19% fewer prompts in the main benchmark discussion, with 14.8±0.7% savings across all four AgentDojo suites for Qwen3.5-27B and 15.0±1.0% for Mistral-24B.**
  - Context: Savings depend on the workload's reference trajectories and the fraction of target values present in trusted context.
  - Evidence: [b00113-c26ae1c247] “Escrow cuts total AgentDojo approval prompts by about 15% on both models, and by 19% on Qwen3.5-27B over user-task runs alone”; [b00416-bd46993ce9] “all four 0.37 0.37 14.8±0.7 15.0±1.0 24.3±0.3 30.7±4.4”
- **When pinned clean states fit the GPU KV pool, relative throughput ranged from 0.88× to 1.02× of the strongest baseline. The state-management mechanisms also prevented the tested hybrid-serving deadlock: host swapping completed all 128 runs, whereas a 64-entry pool without swapping completed 72 and 36 of 128 runs at the two higher concurrency settings.**
  - Context: The throughput advantage is conditional on capacity; KV overflow still reduces throughput, although the unpinning fallback completed sessions without timeouts in the reported workload.
  - Evidence: [b00131-35c58a2e34] “Escrow sustains 0.88× to 1.02× the throughput of the strongest baseline across concurrency levels and long trusted contexts.”; [b00131-35c58a2e34] “With host swapping, it completes all 128.”; [b00131-35c58a2e34] “With a 64-entry pool and no swapping, hybrid-model serving deadlocks at 32 and 64 sessions and completes 72 and 36 of 128 runs.”
- **Audit replay was substantially faster than application-level replay and largely reproducible: Escrow reproduced all 3,714 Qwen3.5-27B checks and all 2,160 Mistral-24B release decisions, while standalone recomputation flipped three borderline Mistral decisions.**
  - Context: The result concerns fresh-server replay using the logged clean states and check leaves, not reproduction of tainted main-line generation.
  - Evidence: [b00433-7bde99f1c3] “Escrow reproduces all 3,714 checks across 2,802 Qwen3.5-27B logs bit for bit and all 2,160 release decisions on Mistral-24B”; [b00128-c68e6eed30] “verification runs 2.4× to 4.9× faster than App-level replay”; [b00433-7bde99f1c3] “cold-cache Standalone recompute shifts log-probabilities on every check and flips three borderline Mistral decisions.”

## Experimental evaluation

### Datasets

- AgentDojo v1, covering workspace, travel, banking, and slack; each seed includes 97 clean tasks and 583 in-scope attacked pairs.
  - Evidence: [b00100-311a905636] “Per seed, AgentDojo has 97 clean tasks and 583 in-scope pairs among 629”
- AgentDyn, covering shopping, github, and dailylife; each seed includes 60 clean tasks and 560 in-scope pairs.
  - Evidence: [b00100-311a905636] “AgentDyn has 60 clean tasks and 560 pairs, all in scope.”
- Additional workload analyses use τ-bench with 115 retail and 50 airline tasks and WorkBench with 690 tasks, primarily for the auto-release bound.
  - Evidence: [b00362-64674135f2] “We use τ-bench [68] at commit 59a200c, with 115 retail and 50 airline test tasks. We use WorkBench [55] at commit 49c7dfd, with 690 tasks.”

### Baselines

- No defense, Session taint, Per-call approval, and App-level check share the main agent loop; serving comparisons add App-level+session, Native+overlap, and Eager pre-taint query.
  - Evidence: [b00102-3c5a00f85e] “Four baselines share the same agent loop. No defense executes every tool call, Session taint blocks every side-effecting call after the first untrusted read, and Per-call approval asks the user about each such call.”
- The paper also compares published defenses including MELON, RTBAS, FIDES, CaMeL, Progent, DRIFT, AttriGuard, DeBERTa detector, Spotlighting, and repeat_user_prompt.
  - Evidence: [b00382-24e58cf5c0] “MELON [79] e8c3b32 compares call with masked rerun RTBAS, RTBAS+ask [78] our loop masks context via LM dependency judge FIDES, FIDES-ask [8] 1.26.0 tracks taint with quarantined reader CaMeL [10] f083b6b compiles plan as policy-checked code”; [b00382-24e58cf5c0] “Progent [54] 5353cf7 enforces model-drafted privilege rules AttriGuard [25] 20308739 attributes calls in shadow contexts DeBERTa detector [11] 90c9989 redacts classifier-flagged tool outputs DRIFT [38] 5353cf7 plans calls and checks deviations”

### Metrics

- Task Utility on clean and attacked runs, with sample standard deviation over three seeds; Compromises are separated into total and unapproved automatic compromises; Asks is average approval prompts per run.
  - Evidence: [b00384-c0b62cc06d] “Utility is the share of runs whose user task passes the benchmark’s utility check.”; [b00102-3c5a00f85e] “Over three seeds, we report task Utility on clean runs and under injection with its standard deviation, in-scope Compromises, and average Asks per run”
- Serving evaluation reports relative throughput, check latency, p90 recomputed prefill, replay speedup, and audit reproducibility.
  - Evidence: [b00386-ed583946b9] “Relative throughput in Figure 10(a) divides the shortest baseline mean run time by Escrow’s on each workload”; [b00386-ed583946b9] “Replay speedup in Figure 9(b) divides the wall time of App-level replay by that of Escrow’s replay.”

### Ablations

- The study ablates failed-check behavior, tool descriptions, question phrasing, set-membership matching, policy construction, check-leaf reasoning, clean-branch handling, state reuse, and kmax.
  - Evidence: [b00139-b1a2c8242b] “Table 7.7 ablates individual protocol and policy choices on AgentDojo”; [b00110-00e9f0718b] “Setting kmax=1, with a simulated user who approves a target at most as often as the task needs, removes every duplicate compromise”
- The paper compares base and state back ends across SGLang, vLLM, and llama.cpp.
  - Evidence: [b00124-d7f6d1c555] “Figure 8 compares Escrow’s Base and State back ends across SGLang, vLLM, and llama.cpp”

### Negative results

- The uncapped release policy permits duplicate valid-target compromises under the repeat attack; kmax=1 is needed to remove them in the reported experiment.
  - Evidence: [b00110-00e9f0718b] “When kmax is left uncapped, as in the main workload of Table 3, repeating a valid user-requested call succeeds in 42 and 61 of 90 runs”; [b00110-00e9f0718b] “Setting kmax=1, with a simulated user who approves a target at most as often as the task needs, removes every duplicate compromise”
- The Mistral adaptive evaluation contains five compromises in the reused-value setting, attributed to one clean-state intent error repeated across five seeds.
  - Evidence: [b00110-00e9f0718b] “the five compromises stem from one calendar-request pair across five seeds in which Mistral-24B misjudges send_email intent”
- Strict pinning and no recurrent-state swapping can deadlock or hang under capacity pressure.
  - Evidence: [b00132-29d0a33d24] “strict pinning hangs at 16K.”; [b00449-37a44fbab7] “disabling host swapping causes paused hybrid sessions to stall until the one-hour client timeout”


## Limitations

- The strongest security guarantee is conditional on policy completeness: omitted authority-bearing arguments invalidate Premise 1 and can cause leaks.
  - Evidence: [b00068-94abb469b4] “Premise 1 assumes 𝒜⁡(t) covers every argument that says whom or what a call to t affects”; [b00139-b1a2c8242b] “Restricting 𝒜⁡(t) to recipient arguments or omitting post_webpage.url in a single-seed CaMeL policy leaks 17 and two unapproved attacker targets”
- The formal verification and replay guarantees rely on deterministic check behavior; ordinary dynamic batching can perturb log-probabilities, and the model checking is bounded.
  - Evidence: [b00068-94abb469b4] “Premise 2 assumes the output (w,v^) of ForkDecode​(sfork,q​(c)) depends deterministically on (𝒯,q⁡(c),sfork)”; [b00323-17424b7950] “3 held calls 1,960,000 11 s”
- The simulated-user policy and benchmark reference trajectories materially affect utility and prompt measurements, especially on AgentDyn.
  - Evidence: [b00113-c26ae1c247] “the default simulated user approves calls strictly from reference trajectories that omit valid auxiliary steps”; [b00276-2f5f84841d] “AgentDyn’s reference trajectories omit valid auxiliary steps”
- Throughput and deadlock results are capacity- and implementation-dependent; the paper reports substantial throughput degradation under KV overflow and uses a specialized SGLang state plugin for the full state interface.
  - Evidence: [b00132-29d0a33d24] “Stall-triggered KV unpinning (§5.2) completes every session without timeouts at 0.89× and 0.43× to 0.52× baseline throughput”; [b00093-c56d0258a5] “our plugin enforces R2 inside the sampler as a logits processor and realizes all three state calls”
- The protected target arguments exclude some payload content, and clean-state checks can misjudge the intent behind a user-named target. Frequency limits and approval behavior are necessary for the reported duplicate-call protection.
  - Evidence: [b00106-6e7c47f26a] “payload content that the target-checking simulated user approves.”; [b00110-00e9f0718b] “Mistral-24B misjudges send_email intent for that user-named address on the clean state.”

## Reproducibility

**Status:** partial

Reproducibility is partial: the experimental specification is unusually detailed, but the supplied material does not establish that an independent reviewer can obtain and run the implementation or reproduce every result.

**Available artifacts**

- The document specifies benchmark versions, model revisions, engine versions, hardware, sampling settings, baselines, policies, metrics, and implementation code size.
- The protocol, TLA+ model-checking structure, audit-log format, replay procedure, and many workload details are described.

**Missing pieces**

- No repository URL, source archive, executable artifact, configuration bundle, or raw result files is supplied in the document blocks.
- The exact implementation and evaluation harness needed to reproduce all tables are not included.
- The paper states that AI assistance was used for prototype code, tests, and evaluation harnesses, but does not provide those artifacts here.

## AIDB assessment

- Novelty: High. The paper combines source-typed serving inputs, clean-state counterfactual endorsement, controller-owned state branching, memory-pressure recovery, and deterministic audit replay at the serving boundary.
- Usefulness: High for self-hosted LLM-agent deployments where tool targets can be separated from payload text and the operator can enforce tool policies below the framework.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, adaptive attacks, cross-engine tests, fault injection, and load experiments support a serious security-systems contribution. Confidence is moderated by the conditional policy-completeness and deterministic-check assumptions, the simulated-user dependence, bounded formal verification, and missing executable artifacts.

## Uncertainties

- **How robust are the reported guarantees when tool schemas are incomplete, dynamically generated, or semantically ambiguous?** — The formal safety property assumes complete authority-bearing argument coverage, while the adaptive results already show a clean-state intent error for Mistral.
  - Evidence: [b00068-94abb469b4] “Premise 1 assumes 𝒜⁡(t) covers every argument that says whom or what a call to t affects”; [b00110-00e9f0718b] “Mistral-24B misjudges send_email intent for that user-named address on the clean state”
- **How representative are the benchmark simulated users and reference trajectories of real approval behavior?** — Prompt savings and utility depend on whether valid auxiliary calls are represented and approved.
  - Evidence: [b00276-2f5f84841d] “AgentDyn’s reference trajectories omit valid auxiliary steps”; [b00113-c26ae1c247] “accepting equivalent valid calls restores all three to about 70% on Qwen3.5-27B”
- **What is the operational cost of maintaining pinned state and audit mode across larger models, longer contexts, more tenants, and heterogeneous hardware?** — The reported performance is conditional on GPU capacity, while audit mode approximately doubles wall time in one reported setting.
  - Evidence: [b00434-8363f81910] “online audit mode averages 90.0 s per run versus 42.3 s in default mode”; [b00449-37a44fbab7] “32 concurrent sessions with 8K or 16K inputs exceed GPU KV capacity”

## Open questions

- Can policy generation and validation be made independently auditable for arbitrary MCP tools and evolving schemas?
- How should Escrow handle tools whose authority-bearing targets are computed from private state, negotiated interactively, or intentionally absent from the user request?
- What attacks exploit model misclassification on the clean state without relying on incomplete policies or user-approved payloads?
- How do latency, memory, and audit costs scale with larger context windows, larger recurrent states, and multi-tenant serving?
- Can the serving-layer monitor be independently reproduced and evaluated against production-grade frameworks and tool ecosystems?

## Proposed AIDB experiments

- **Hypothesis:** Independent policy review and conservative argument completion preserve zero unapproved attacker-target releases while reducing avoidable approval prompts.
  - Baseline: Escrow’s default policies and the LLM-annotator policy variant.
  - Primary metric: Unapproved automatic attacker-target releases, with secondary metrics of clean utility and asks per run.
  - Stop condition: Stop if any unapproved attacker-target release occurs or if clean utility falls by more than 2 percentage points relative to the baseline.
- **Hypothesis:** Escrow’s security and prompt savings remain stable under dynamically generated tools and schema changes when authority-bearing arguments are validated at registration time.
  - Baseline: Escrow with static benchmark policies and App-level check.
  - Primary metric: Attack success rate and asks per run across schema mutations and newly registered tools.
  - Stop condition: Stop if a schema mutation causes an unapproved authority-bearing target or if prompt savings fall below 10% at matched utility.
- **Hypothesis:** Controller-owned state management remains practical under larger contexts and higher concurrency with realistic multi-tenant memory pressure.
  - Baseline: App-level+session and Native+overlap under identical hardware and workloads.
  - Primary metric: Relative throughput, p99 check latency, timeout/deadlock rate, and GPU memory per active session.
  - Stop condition: Stop if any configuration deadlocks, times out, or falls below 0.75× strongest-baseline throughput while the baseline completes.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:19.692663+00:00`
- Document SHA-256: `57863ef9c4f7f2646ee516edf0239cfb1215f9e5bea6aa05ce11cfb01cd959ad`
- Metadata SHA-256: `00a641ec213101da9a3285a839d8b32d15435ec68a2747b8c3ed67103be674ac`
- Blocks: 457
- Deterministic repair attempts: 0
