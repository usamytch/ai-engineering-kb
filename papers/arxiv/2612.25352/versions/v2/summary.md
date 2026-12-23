# Frames: The Prompt Cache as a Third Category of Agent Context, Beside Memory and Skills

## Executive summary

The paper argues that prompt-cache residency and cost should be treated as a third agent-context category alongside Memory and Skills. In one developer workspace, 89.9% of prompt tokens were cache reads, but cache writes consumed 54–68% of input spend; 59% of write spend came from warm-prefix rewrites. The proposed Frame is a named, versioned, byte-stable prefix with sharing, lifetime, cost-ledger, and replay-evaluation policies. Replay interventions reduced weekly cache-write spend by 23%, while keep-alives and a 1-hour interactive TTL lost money. In three live experiments totaling 34 threads, project Frames, automatic lifetime selection, and pinned files improved cache reads, cost, or latency. Evidence is promising but narrow: one workspace, one project/model, small live experiments, replay-heavy savings, and provider-specific pricing assumptions.

## Problem

**Statement.** The paper identifies a gap between semantic prompt management and prompt-cache economics: Memory and Skills determine what enters the prompt, but existing abstractions do not govern byte stability, cache resets, cross-thread sharing, or the cost of prompt rewrites.

**Why it matters.** The stated operational concern is that a high cache-hit rate can conceal substantial rewrite spend. The production trace reports 89.9% of prompt tokens read from cache while cache writes represented 54–68% of input spend.

**Scope.** The evidence covers a single developer’s production workspace, 206,753 model calls, 14,022 sessions, and live experiments on one engineering project and model. The paper targets an explicit prefix-breakpoint caching API and does not establish results for all providers or workloads.

## Method

The paper combines a production measurement study, trace-driven replay, controlled live experiments, observability designs, and a proposed declarative Frame abstraction. It first attributes cache writes by cause, then evaluates harness interventions and Frame configurations using cost and cache-behavior measures.

### Key components

- Frame definition as a 4-tuple of Bytes, Policy, Ledger, and Eval.
- FRAME.md specification that orders stable layers, pins files, freezes scope-sensitive content, and places a cache breakpoint at the Frame boundary.
- Per-call accounting of cache-read, cache-write, and uncached tokens with reset-cause attribution.
- Trace replay for policy pricing before deployment, plus quality replay when prompt-visible ordering or content changes.
- Three live experiments covering project Frames, lifetime:auto, and pinned files.

### Assumptions

- Cost analysis uses relative rates of 1× base input, 0.05–0.10× cache reads, 1.25× 5-minute writes, and 2.0× 1-hour writes.
- Historical rows did not log the model per call, so the cost shares assume a single model’s relative rate ratios.
- The production conclusions are interpreted primarily for an explicit prefix-breakpoint API rather than storage-billed CachedContent or self-hosted prefix caches.

## Main claims

- **Frames are proposed as a third category of agent context, distinct from Memory and Skills because they manage what remains resident in the prompt cache and what that residency costs.**
  - Evidence: [b00004-f6f4e91d60] “We propose Frames as a third category of agent context.”; [b00026-d6750d383a] “Frames are what it keeps resident, and what keeping it there costs.”
- **The paper defines a Frame as a named, versioned, byte-stable prefix coupled to policy, accounting, and replay evaluation.**
  - Evidence: [b00067-6af6a99ed0] “A Frame is a 4-tuple (𝐵𝑦𝑡𝑒𝑠,𝑃𝑜𝑙𝑖𝑐𝑦,𝐿𝑒𝑑𝑔𝑒𝑟,𝐸𝑣𝑎𝑙):”; [b00068-a62faa3e94] “Bytes: An ordered, compiled prefix comprising the tools declaration followed by shared system blocks”; [b00072-c49b5d29a4] “Ledger: Per-call cache-read, cache-write, and uncached token counts”; [b00074-75bcc60390] “Eval: A trace replay that prices a candidate Frame policy against recorded call history”
- **The paper’s central diagnostic is that warm-prefix failures, rather than idle expiry, dominate cache-write spend in the measured workload.**
  - Evidence: [b00107-003f5d0fa6] “The dominant cache expense is failing to read warm prefixes (59%), not idle expiry (15%).”; [b00110-a2f418bbb9] “lookback and invalidated:*, totaling 38% of all writes”
- **The proposed workflow treats prompt-layout changes as unevaluated until cost replay and, when needed, quality replay have passed.**
  - Evidence: [b00136-060a5c653e] “Shipping requires (1) a cost replay over recorded project sessions confirming lower projected spend and (2) an automated quality replay”

## Results

- **Across the production trace, 29.35 B prompt tokens were read from cache, 3.02 B were written, and 0.28 B were uncached; cache writes represented 54.0% or 68.4% of input spend depending on the read-rate assumption.**
  - Context: Production measurement over 206,753 calls and 14,022 sessions.
  - Evidence: [b00102-fcd3ae7731] “We analyze 206,753 model calls across 14,022 sessions”; [b00103-ab0ac97f7b] “Prompt tokens read from cache 29.35 B (89.9%) Prompt tokens written to cache 3.02 B (9.3%) Prompt tokens uncached 0.28 B (0.9%)”; [b00103-ab0ac97f7b] “Cache writes as share of input spend (reads at 0.10× base) 54.0%”; [b00103-ab0ac97f7b] “Cache writes as share of input spend (reads at 0.05× base) 68.4%”
- **Across five interventions, weekly cache-write spend fell by approximately 23% in trace replay. The changes included a fixed tool declaration, preference edits delivered as tail notes and shared scheduled-job prefixes.**
  - Context: Trace replay before deployment; the aggregate is not presented as a longitudinal live result.
  - Evidence: [b00121-485669135e] “Fixed tools declaration Freeze the tool array mid-thread; declare 40 on-demand tools”; [b00121-485669135e] “24-hour preference freeze Deliver mid-thread preference edits as tail notes”; [b00121-485669135e] “Shared scheduled-job prefix Steer recurring jobs via a shared prefix-affinity hint”; [b00122-0239b8b41d] “Combined, the five interventions reduce weekly cache-write spend by ∼23% in replay.”
- **A project Frame increased first-call cache-read share from 16.3% to 72.9% and reduced relative first-call input cost from 1.00× to 0.39×, reported as a 61% reduction.**
  - Context: Alternating Frame-off and Frame-on live threads in one project; 6 new threads per arm in the aggregate table.
  - Evidence: [b00141-9dd37b2652] “We launched 12 new root threads in a single engineering project”; [b00143-595a4bdbeb] “raising first-call cache reads from 16.3% to 72.9% and reducing first-call input cost by 61%”; [b00144-7dd4044d72] “Share of prompt read from cache 16.3% 72.9% Relative first-call input cost 1.00× 0.39× (−61%)”
- **In the lifetime experiment, lifetime:auto had a mean first-call cost of 60,083 base-token units, 27% below the five-minute Frame arm, and a mean whole-turn cost of 80,962 units, 23% below the same arm.**
  - Context: Ten multi-call root threads spaced 7.1–15.0 minutes apart across No Frame, Frame 5m, and Frame auto arms.
  - Evidence: [b00157-dd6b1e8b3b] “we ran 10 new multi-call root threads”; [b00158-91b5f4bf21] “First-call cost (base-token units) 75,615 82,239 60,083 (−27% vs. 5m)”; [b00158-91b5f4bf21] “Whole-turn cost (base-token units) 96,245 105,795 80,962 (−23% vs. 5m)”
- **Pinning 3 files reduced mean whole-turn cost from 28,185 to 16,936 base-token units and latency from 17.8 s to 12.6 s, while file-read tool calls fell from 5 of 5 threads to 0 of 5.**
  - Context: Warm-thread comparison of a Frame without pins and the same Frame with 3 pins.
  - Evidence: [b00161-e62bfd4661] “we ran 12 new threads”; [b00162-81d4f6fed7] “Threads issuing a file-read tool call 5 of 5 0 of 5”; [b00162-81d4f6fed7] “Whole-turn cost (base-token units) 28,185 16,936 (−40%) Turn wall-clock latency 17.8 s 12.6 s (−29%)”; [b00162-81d4f6fed7] “Mean per Warm Thread (5 Threads per Arm) Frame Without Pins Frame With 3 Pins”

## Experimental evaluation

### Datasets

- Production trace from one developer’s workspace: 206,753 model calls across 14,022 sessions between July 26 and November 23, 2026, including interactive coding threads, spawned sub-agents, and scheduled jobs.
  - Evidence: [b00102-fcd3ae7731] “We analyze 206,753 model calls across 14,022 sessions from a single developer’s production workspace between July 26 and November 23, 2026”
- Three live experiments used 34 threads in total: 12 project-frame threads, 10 lifetime threads, and 12 pinned-file threads.
  - Evidence: [b00141-9dd37b2652] “We launched 12 new root threads”; [b00157-dd6b1e8b3b] “we ran 10 new multi-call root threads”; [b00161-e62bfd4661] “we ran 12 new threads”; [b00184-d5089dc6b3] “The three live experiments (§7) total 34 threads”

### Baselines

- For project Frames, the baseline is Frame off: alternating new root threads without FRAME.md against threads with FRAME.md.
  - Evidence: [b00141-9dd37b2652] “alternating between Frame off (odd threads, no FRAME.md) and Frame on (even threads, FRAME.md active)”
- For lifetime evaluation, the comparison arms are No Frame, Frame with a 5-minute lifetime, and Frame with lifetime:auto.
  - Evidence: [b00157-dd6b1e8b3b] “across three arms: No Frame, Frame (5m), and Frame (auto)”
- For pinned files, the baseline is the same 5-minute Frame without pins.
  - Evidence: [b00161-e62bfd4661] “comparing a 5m Frame without pins (51,642 Frame tokens) against the same Frame with 3 pinned files”

### Metrics

- Cache-read share, cache-write tokens, uncached tokens, relative or base-token input cost, whole-turn cost, tool-call count, and wall-clock latency.
  - Evidence: [b00144-7dd4044d72] “Uncached input tokens 2,420 3,910 Tokens read from cache 58,127 283,020 Tokens written to cache 295,691 101,390”; [b00162-81d4f6fed7] “Model calls per turn 2.0 1.0”; [b00162-81d4f6fed7] “Turn wall-clock latency 17.8 s 12.6 s (−29%)”

### Ablations

- The project experiment varies only whether the project directory contains FRAME.md while holding the agent, model, profile, skill catalogue, and project constant.
  - Evidence: [b00139-1304dd4ac0] “holding the agent, model, user profile, 220-skill catalogue”; [b00139-1304dd4ac0] “varying only whether the project directory contains the FRAME.md”
- The pinned-file experiment compares the same Frame with and without 3 pinned files.
  - Evidence: [b00161-e62bfd4661] “the same Frame with 3 pinned files”

### Negative results

- Keep-alive pings spent 6.5× more on ping tokens than the rewrites they prevented; even an oracle with perfect pause-duration foresight would save only 5% of historical spend.
  - Evidence: [b00125-9bc1409d20] “spending 6.5× more on ping tokens than the rewrites it prevented”; [b00125-9bc1409d20] “Even an oracle with perfect foresight of pause durations would save only 5% of historical spend.”
- A 1-hour TTL on interactive threads increased weekly write spend by 31% when applied from turn 1; switching after the first expiry increased it by 20%.
  - Evidence: [b00127-0e208ff7da] “a 1-hour TTL from turn 1 increases weekly write spend by 31%”; [b00127-0e208ff7da] “switching to 1-hour after the first expiry increases it by 20%”
- Forcing task sub-agents to inherit a parent’s approximately 253k-token history instead of their approximately 22k-token prompt increased weekly write spend by 16% in replay.
  - Evidence: [b00117-bafdc75b11] “increasing weekly write spend by 16% in replay.”


## Limitations

- External validity is limited because the production trace comes from one power user’s workspace with heavy scheduled-job and sub-agent traffic; the paper states that exact write-spend shares vary with workload mix.
  - Evidence: [b00182-c1318da83f] “The production trace comes from one power user’s workspace with heavy scheduled-job and sub-agent traffic.”; [b00182-c1318da83f] “exact write-spend shares will vary with workload mix.”
- The live evaluation is small and narrow: 34 threads, one project, and one model; longitudinal evaluation across diverse tasks remains future work.
  - Evidence: [b00184-d5089dc6b3] “The three live experiments (§7) total 34 threads on a single project and model”; [b00184-d5089dc6b3] “longitudinal evaluation across diverse tasks”
- The 23% intervention saving is a trace-replay estimate rather than a full-release live measurement.
  - Evidence: [b00186-e861a574d9] “The 23% weekly savings in §5.1 are trace-replay estimates”; [b00186-e861a574d9] “longitudinal live verification across a full release cycle remains future work.”
- Cost shares depend on assumed rate ratios and historical rows did not log the model per call.
  - Evidence: [b00188-7779ff91a5] “historical rows did not log the model per call”; [b00188-7779ff91a5] “Cost shares assume a single model’s relative rate ratios”
- Team-wide Frames may create cache-timing privacy side channels and require access-control verification.
  - Evidence: [b00190-777326acf5] “Sharing a Team Frame across multiple users introduces a cache-timing side channel”; [b00190-777326acf5] “requires access-control verification before deployment.”

## Reproducibility

**Status:** partial

The methodology and configurations are described in substantial detail, including Frame fields, workloads, arms, and metrics. Reproduction remains partial because the supplied material does not identify executable artifacts or release the underlying traces, and the live evidence is confined to one workspace and model.

**Available artifacts**

- The supplied blocks specify FRAME.md, a production example, the measurement fields, replay simulator concept, and experimental setups.

**Missing pieces**

- No executable implementation, source repository, raw trace, replay data, or code artifact is identified in the supplied blocks.
- No independent replication across users, models, providers, or workloads is reported.
- The supplied blocks do not provide enough raw data to independently recompute all tables.

## AIDB assessment

- Novelty: The paper presents a coherent systems abstraction that explicitly treats prompt-cache residency, byte stability, routing, lifetime, cost attribution, and replay as a user-owned context object. The novelty is strongest in the integration of these concerns into FRAME.md and a policy-evaluation workflow, rather than in any single cache mechanism.
- Usefulness: Potentially high for long-running agents where cache writes materially affect input spend. The controlled comparisons show substantial improvements for project sharing and pinned files, while the negative results demonstrate why intuitive cache policies should be evaluated economically.
- Confidence: medium
- Recommended action: read
- Rationale: The production-scale trace and controlled within-workspace comparisons provide credible evidence for the stated workload, and the paper reports meaningful negative results. Confidence is moderated by the single-user observational design, small live experiments, replay dependence for the aggregate intervention result, provider-specific assumptions, and absent implementation/raw-trace artifacts in the supplied material.

## Uncertainties

- **The degree to which the measured write-spend distribution generalizes to other developers, organizations, task mixtures, and agent harnesses is unresolved.** — The strongest diagnosis and cost prioritization depend on workload composition.
  - Evidence: [b00182-c1318da83f] “exact write-spend shares will vary with workload mix.”
- **The live quality impact of reordering, freezing, or pinning prompt content is not established across open-ended multi-step tasks.** — Lower input cost could be unacceptable if task completion or response quality degrades.
  - Evidence: [b00184-d5089dc6b3] “automated judge scoring on open-ended multi-step edits remain future work.”; [b00136-060a5c653e] “an automated quality replay using the harness’s LLM-as-a-judge rubric”
- **The proposed scopes beyond projects are motivated by observed opening-call distributions but are not live-evaluated in the supplied blocks.** — Their expected savings and interaction effects remain projections rather than demonstrated outcomes.
  - Evidence: [b00167-d6802caa47] “While only the project scope is implemented today (§7), the distribution above motivates six additional scopes”
- **The affinity key currently holds some non-textual cache-key parameters constant by policy rather than hashing them into the affinity key.** — Unrepresented parameter changes could still cause cache misses or create correctness risks.
  - Evidence: [b00089-436655ec6b] “non-textual cache-key parameters (such as reasoning effort and thinking budget) are held constant across the scope by harness policy rather than hashed into the affinity key today”

## Open questions

- How do Frame policies perform across multiple users, models, providers, and workloads with different cache pricing and routing behavior?
- What is the effect of Frames on task success, response quality, and safety when prompt ordering or pinned content changes?
- Can the proposed Job, Role, Fork, Briefing, Purpose, Fleet, and Team scopes be evaluated with live randomized or controlled deployments?
- How should Frame versioning, access control, and invalidation be governed when shared content contains sensitive user or project information?
- What is the operational cost and failure behavior of maintaining replay traces, quality gates, and process-local lifetime state?

## Proposed AIDB experiments

- **Hypothesis:** Project Frames reduce opening-call input cost without reducing task quality across diverse projects and users.
  - Baseline: Randomized Frame-off versus Frame-on root threads using the existing prompt assembler, matched by project, task type, model, and arrival interval.
  - Primary metric: Cost per completed task, with cache-read share and task-quality score as secondary metrics.
  - Stop condition: Stop after a pre-registered sample reaches stable confidence intervals or if task-quality score decreases by more than 5% while cost does not decrease by at least 20%.
- **Hypothesis:** A replay-approved lifetime:auto policy lowers cost relative to fixed 5-minute and fixed 1-hour policies across heterogeneous arrival patterns.
  - Baseline: Per-workload randomized comparison of No Frame, fixed 5-minute, fixed 1-hour, and lifetime:auto policies.
  - Primary metric: Weekly cache-write spend per 1,000 calls, stratified by inter-arrival interval.
  - Stop condition: Stop if lifetime:auto is not lower-cost than both fixed policies in two consecutive evaluation windows or if its quality/availability metrics regress.
- **Hypothesis:** Role and Job Frames convert eligible cross-parent or cross-run cold starts into cache reads without increasing privacy or correctness failures.
  - Baseline: Current parent-scoped sub-agent routing and per-run scheduled-job session affinity.
  - Primary metric: Opening-call cache-read share and cost per caller, with task success and access-control violations as guardrails.
  - Stop condition: Stop deployment if cost savings are below 15%, task success declines by more than 5%, or any cross-user access-control violation is observed.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:41.545276+00:00`
- Document SHA-256: `9b6113f1a07da6b5ed30ae37ea0e1cda9be9657a54eeae483fd10ae2dfb0ad22`
- Metadata SHA-256: `79bf826bfb4a4402ee9983607d581ccb4d322b8d9eb05b2c9fac1b17ed92a4a3`
- Blocks: 219
- Deterministic repair attempts: 0
