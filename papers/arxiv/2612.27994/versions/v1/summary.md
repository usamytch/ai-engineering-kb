# ToolKV: Turning Tool Waits into Scheduling Opportunities for Programmatic Tool-Calling Agents

## Executive summary

ToolKV is a serving system for programmatic tool-calling agents that uses the unfinished execution program to forecast continuation arrival and the emerging prompt suffix to schedule KV-cache placement and restoration. Its two-stage SplitReload combines partial bulk prefetch during tool execution with layerwise transfer during suffix prefill. On a Qwen3-32B/H200 testbed, the paper reports lower JCT and model-serving time than Continuum across four loads, plus gains from residual-program forecasting and adaptive restoration. The evidence is promising but bounded: evaluation uses replayed workloads, one model/GPU configuration, and results are reported primarily as means or aggregates. The supplied blocks do not establish broader generalization, statistical uncertainty, or artifact availability.

## Problem

**Statement.** Long-running agent tasks alternate model inference with tool execution, leaving reusable KV caches occupying scarce GPU memory while waits vary substantially. Keeping caches resident constrains other requests; offloading them can delay continuation.

**Why it matters.** Cache-placement errors can either cause avoidable queueing by retaining idle GPU state or add transfer and recomputation delay by evicting state too aggressively. The paper frames this as a serving-level contention problem.

**Scope.** The proposed system targets programmatic tool calling, where tool operations, dependencies, parallel branches, and selected outputs expose execution progress before the next model request. The evaluation covers vLLM and LMCache, Qwen3-32B, an H200 GPU, replayed multiturn workloads, TokenCake integration, and restoration microbenchmarks.

## Method

ToolKV connects residual-program forecasting, continuation-aware placement scheduling, and SplitReload. Runtime events update the predicted return distribution; progressively known prompt suffix tokens estimate computation available for overlapping restoration. A controller ranks feasible retain, offload, and eviction plans using recovery, migration, and queueing costs, while SplitReload divides restoration between pre-return Bulk transfer and post-return Layerwise loading.

### Key components

- Residual-program forecasting recomposes unfinished dependencies, branch choices, worker constraints, and duration samples after semantic runtime events.
- Continuation-aware scheduling evaluates physically feasible CPU/HBM transitions, reserves capacity, protects foreground completion space, and accounts for recovery and queueing costs.
- Suffix-aware SplitReload selects a restoration split using the observed suffix bound, calibrated prefill and transfer costs, and predicted return time.
- The implementation integrates a program observer, controller, and executor with vLLM and LMCache; the forecaster is also adapted to TokenCake.

### Assumptions

- Historical operation-duration samples are informative enough to compose return-time distributions for the unfinished program.
- The PTC runtime exposes causally delivered starts, completions, progress events, branch outcomes, and selected output sufficient for updating forecasts and suffix bounds.
- Calibration measurements for transfer, prefill, interference, and layerwise costs remain applicable to the target model and execution configuration.
- The evaluated replayed tool programs and arrival-rate range are representative enough to expose the intended cache contention behavior; the paper does not establish this beyond the supplied workloads.

## Main claims

- **The paper's central mechanism is to use the unfinished portion of a PTC program as an evolving signal for the next model-request arrival time.**
  - Evidence: [b00009-01a484a110] “the unfinished portion of a tool program provides an evolving basis for predicting when an agent will resume model execution”; [b00027-febc5f2aa6] “It contains unfinished subtool calls and local processing, their dependencies, resolved branch choices, and concurrency constraints.”
- **ToolKV combines forecast-driven placement with suffix-aware restoration rather than treating cache retention and transfer timing as independent decisions.**
  - Evidence: [b00010-d390f48e6b] “ToolKV uses updated arrival forecasts to rank CPU/GPU cache placement plans by their recovery, migration, and queueing costs.”; [b00076-f4481e4b5d] “It schedules a partial Bulk prefetch during tool execution and streams the remaining KV layer by layer during suffix prefill.”
- **The proposed controller explicitly models system-wide consequences of placement actions, including blocked requests and queue delay.**
  - Evidence: [b00069-e8c5c790e1] “Charging both displaced owners and queued requests prevents a locally cheap eviction from hiding its system-wide cost.”; [b00070-92e6cd2132] “The objective includes the full next-use recovery cost of discarded prefixes.”
- **The authors present the residual forecaster as independently integrable into an existing cache consumer, not only as a component of the complete ToolKV system.**
  - Evidence: [b00045-8ec7d75f1e] “The residual-plan forecaster is a PTC component that can be integrated independently into an existing serving system.”; [b00045-8ec7d75f1e] “We integrate the component with both ToolKV and a TokenCake-based cache consumer.”

## Results

- **ToolKV achieved the lowest mean JCT at every measured offered load and improved mean JCT relative to Continuum.**
  - Context: This is the principal end-to-end comparison on the 24-task workload across four arrival rates.
  - Evidence: [b00119-5de89946c9] “ToolKV achieves the lowest mean JCT at every measured load, improving over Continuum by 2.84–10.54% (Figure 6).”
- **ToolKV reduced model-serving time relative to Continuum across the four evaluated arrival rates.**
  - Context: The result is reported both in the abstract and in the end-to-end evaluation. The supplied evidence does not provide per-load values, confidence intervals, or variance estimates.
  - Evidence: [b00119-5de89946c9] “Its model-serving time falls by 34.06–47.87%.”; [b00011-5d03576d63] “Across four arrival rates, ToolKV reduces mean model-serving time by 34.06–47.87% relative to Continuum.”
- **At the highest reported offered load, lower engine queueing explained most of the reported model-serving-time improvement over Continuum.**
  - Context: This attributes part of the end-to-end gain to queueing rather than solely to continuation restoration or cache reuse.
  - Evidence: [b00119-5de89946c9] “At 0.5 jobs/s, lower engine queueing accounts for 66.40 s of the 75.01 s model-serving-time improvement.”
- **Residual PTC forecasting improved JCT within the fixed ToolKV placement and restoration pipeline, with the benefit increasing with offered load.**
  - Context: The comparison changes the forecast source while holding the placement search and restoration planner constant.
  - Evidence: [b00130-5fc2aaf035] “Each forecast feeds the same placement search and restoration planner, so the controller has the same available actions in both arms.”; [b00130-5fc2aaf035] “The JCT benefit grows with offered load, reaching 5.04% at 0.5 jobs/s (Figure 9).”
- **Hybrid SplitReload lowered mean restoration latency relative to Bulk and improved over Native Layerwise in all evaluated shape averages.**
  - Context: This is a restoration-path comparison with identical CPU-resident prefixes and input tokens; the result concerns the microbenchmark rather than complete task JCT.
  - Evidence: [b00148-f347eb5db7] “Hybrid adapts the transfer split to the suffix compute window (Figure 11).”; [b00148-f347eb5db7] “lowering mean latency by 11.16–25.80% relative to Bulk.”; [b00148-f347eb5db7] “Hybrid also improves over Native Layerwise in all 12 shape averages.”

## Experimental evaluation

### Datasets

- Main workload: 24 multiturn tasks with 120 PTC invocations combining shell commands and file access in varied multistage sequences.
  - Evidence: [b00113-f6e4fac50f] “The main workload comprises 24 multiturn tasks with 120 PTC invocations.”
- All policies replayed the same tool programs, timings, and token sequences, with four initial arrival rates spanning the supplied range.
  - Evidence: [b00114-2b1169c714] “All policies replay the same tool programs, timings, and token sequences.”; [b00114-2b1169c714] “across four loads spanning 0.0167–0.5 jobs/s.”
- TokenCake forecasting evaluation: a 120-window confirmation set, with a separate seven-task retention-policy ablation.
  - Evidence: [b00114-2b1169c714] “Two additional workloads evaluate PTC in TokenCake: a 120-window confirmation set and a seven-task retention-policy ablation.”
- SplitReload restoration evaluation: all 12 combinations of the specified prefix and suffix shapes, measured in four independent server blocks.
  - Evidence: [b00147-5854e927b0] “we evaluate all 12 combinations of P∈{8192,16384,32768,38912} and S∈{256,1024,1792} in four independent server blocks”

### Baselines

- End-to-end baselines were vLLM, the official Continuum preview implementation, and TokenCake.
  - Evidence: [b00111-7f56d50090] “We compare vLLM, the official Continuum preview implementation, TokenCake, and ToolKV.”
- Restoration baselines were Bulk and Native Layerwise, compared with Hybrid online split selection.
  - Evidence: [b00146-aa204a83c6] “Bulk uses LMCache’s native whole-prefix loading; Native Layerwise uses its per-layer storage and loading; Hybrid uses bulk-format CPU objects and selects the split online.”
- Forecasting controls included Outer-history within ToolKV and the outer-history TokenCake predictor.
  - Evidence: [b00130-5fc2aaf035] “Outer-history uses historical outer-call durations and elapsed time; Residual PTC adds subtool events and the remaining program.”; [b00135-1445a878f4] “We replace TokenCake’s training-median plus EWMA outer-history predictor with the PTC forecaster”

### Metrics

- Mean full-task JCT and model-serving time, with model-serving time including model-request queueing.
  - Evidence: [b00116-0e03b433a9] “We report mean full-task JCT, from initial arrival to final response, and model-serving time, the sum of a task’s model-request latencies, including queueing.”
- Resume TTFT, prefix cache hit rate, recomputed tokens, and completed KV transfer totals.
  - Evidence: [b00116-0e03b433a9] “Resume TTFT measures continuation latency. Prefix cache hit rate is the fraction of continuation-prefix tokens reused from GPU or CPU”; [b00116-0e03b433a9] “Recomputed tokens count cached-prefix positions evaluated again; transfer totals count completed KV copies.”
- Arrival-prediction error, restoration request latency, makespan, and mean window-job JCT were also evaluated in targeted studies.
  - Evidence: [b00132-b7b2a263d1] “Arrival-prediction error falls after the first subtool result”; [b00137-6c6240f835] “Metric TokenCake Outer-history TokenCake PTC forecaster Mean window-job JCT (s)”

### Ablations

- A forecasting ablation held cache policy, resources, and queue-order rules fixed while changing the forecast source in ToolKV and TokenCake.
  - Evidence: [b00127-1c2d2b8591] “Within each comparison, we change the forecast source while holding the cache policy, resources, and queue-order rules fixed.”
- Retention-policy controls compared runtime PTC with training-max, doubled-horizon, reversed-order, new-seed, and until-resume conditions.
  - Evidence: [b00140-ea6094d6a1] “We compare runtime PTC with fixed retention horizons using seven queued two-turn tasks”; [b00142-14f27df6a6] “Training-max, reverse order 32.272 27.513 Training-max ×2 32.298 27.543”
- SplitReload controls compared Bulk, Layerwise, and online selection, including a same-copy serial control for pipelining.
  - Evidence: [b00150-135ed64c43] “we compare Bulk, Layerwise, and online selection through the same Hybrid implementation”; [b00150-135ed64c43] “A same-copy serial control holds the split and bytes fixed”

### Negative results

- —


## Limitations

- External validity is limited by the supplied evaluation scope: one model, one GPU type, one main testbed configuration, and replayed workloads. The blocks do not report results across additional models, hardware, or live production traffic.
  - Evidence: [b00110-370720761f] “We use Qwen3-32B on an H200 NVL GPU”; [b00114-2b1169c714] “All policies replay the same tool programs, timings, and token sequences.”
- The primary comparisons report mean or aggregate outcomes, but the supplied blocks do not provide confidence intervals, per-task distributions, significance tests, or sensitivity to forecast/calibration error.
  - Evidence: [b00119-5de89946c9] “ToolKV achieves the lowest mean JCT at every measured load”; [b00150-135ed64c43] “Results average four block medians.”
- The paper depends on calibrated transfer and prefill models, yet the supplied material does not specify calibration sample sizes, fitting procedures, held-out calibration error, or robustness when device conditions change.
  - Evidence: [b00087-5206d13615] “All timing terms are fitted from measurements on the target device for the model and execution configuration.”
- The evaluation does not isolate every source of the complete-system gain. In particular, the highest-load attribution explicitly assigns a substantial portion of the improvement to engine queueing.
  - Evidence: [b00119-5de89946c9] “lower engine queueing accounts for 66.40 s of the 75.01 s model-serving-time improvement.”
- The supplied document blocks do not establish the availability of source code, exact workload traces, configuration files, trained artifacts, or scripts sufficient for independent reproduction.
  - Evidence: [b00099-5881dd780a] “ToolKV integrates a program observer, a continuation-aware controller, and a SplitReload executor with vLLM and LMCache”

## Reproducibility

**Status:** partial

The methodology is described sufficiently to understand the system and design targeted reproduction attempts, but the supplied evidence is insufficient for a strong independent reproduction claim.

**Available artifacts**

- The document identifies an implementation in vLLM and LMCache.
- The paper specifies the model, GPU, cache capacities, token limits, workloads, baselines, and several experimental protocols.
- The paper describes the forecasting, placement, and restoration mechanisms at a conceptual and equation level.

**Missing pieces**

- No supplied block provides a repository, commit identifier, source-code release, executable artifact, workload files, trace files, or experiment scripts.
- The supplied blocks omit detailed hyperparameters, calibration datasets and procedures, random seeds for the main evaluation, and uncertainty calculations.
- The exact per-load measurements underlying several aggregate improvements are not supplied.

## AIDB assessment

- Novelty: The paper presents a coherent systems combination: residual PTC execution forecasting, cost-aware physically feasible KV placement, and suffix-aware two-stage restoration. The novelty claim is strongest at the integration point and in connecting program progress to both cache placement and restoration amount.
- Usefulness: Potentially high for agent-serving systems with long, variable tool waits and programmatic tool execution. The strongest evidence is the controlled end-to-end comparison against Continuum and the component studies showing gains from forecasting and hybrid restoration.
- Confidence: medium
- Recommended action: read
- Rationale: The supplied blocks support a technically plausible and experimentally active contribution with multiple controls, but confidence is reduced by the narrow hardware/model/workload scope, lack of uncertainty reporting in the supplied material, and missing reproducibility artifacts. A human reviewer should inspect the full paper, figures, implementation details, and raw measurements before adoption.

## Uncertainties

- **How well does residual-program forecasting generalize to unsupported, dynamically generated, or structurally different tool programs?** — ToolKV's main differentiator depends on observing and recomposing residual execution structure; poor validity coverage could reduce its practical applicability.
  - Evidence: [b00045-8ec7d75f1e] “It consumes a supported program, historical tool durations, and causally delivered execution events”; [b00056-e379e6071f] “A validity indicator records which dependency and progress observations contributed to the forecast”
- **How sensitive are placement and split decisions to forecast error, calibration error, and changing transfer contention?** — The system uses predictions to schedule transfers and uses calibration uncertainty in split selection, so systematic miscalibration could trade memory pressure for continuation latency.
  - Evidence: [b00090-1db0a52186] “The tolerance uses calibration uncertainty and a bounded HBM-pressure allowance.”; [b00094-c16ccca9dc] “PTC updates revise the uncommitted plan.”
- **What fraction of the end-to-end benefit comes from cache reuse, restoration overlap, placement decisions, and reduced engine queueing under each load?** — The reported total improvement combines several mechanisms, and the supplied blocks provide only limited attribution.
  - Evidence: [b00119-5de89946c9] “lower engine queueing accounts for 66.40 s of the 75.01 s model-serving-time improvement.”; [b00122-e763b5401b] “ToolKV performs more H2D restoration but substantially less D2H transfer than Continuum”

## Open questions

- What are the per-task and per-load distributions of JCT, model-serving time, resume TTFT, cache hits, recomputation, and transfers?
- How does ToolKV behave when tool programs have highly inaccurate duration histories, changing worker limits, failures, retries, or dynamically generated dependencies?
- What are the memory, CPU, scheduling, and implementation overheads introduced by the observer, forecast updates, placement search, and SplitReload coordination?
- Can the system retain its gains across other model sizes, GPU generations, CPU-memory capacities, and production-scale concurrent workloads?
- Which individual mechanism is necessary for the largest end-to-end gains: residual forecasting, queue-aware placement, suffix-aware split selection, or layerwise pipelining?

## Proposed AIDB experiments

- **Hypothesis:** Residual-program forecasting improves serving under forecast uncertainty, but its advantage should decrease as historical duration estimates become less accurate.
  - Baseline: ToolKV with Residual PTC forecasting versus the same placement and restoration pipeline using Outer-history forecasting, with controlled multiplicative duration-history noise.
  - Primary metric: Mean full-task JCT and model-serving time, reported with per-task distributions and prediction-error calibration.
  - Stop condition: Stop after a predefined set of noise levels and workload repetitions; reject the hypothesis if Residual PTC does not outperform Outer-history on mean JCT at the target offered loads or if its prediction-error advantage is absent.
- **Hypothesis:** Suffix-aware SplitReload provides the largest benefit when suffix-prefill computation is long enough to overlap layerwise transfer and does not materially help when the suffix is too short.
  - Baseline: Bulk restoration and Native Layerwise restoration using identical prefixes, suffixes, hardware, and request protocol.
  - Primary metric: Client-observed restoration latency and exposed transfer time across a controlled grid of prefix lengths, suffix lengths, and return-time errors.
  - Stop condition: Stop after each grid cell reaches a fixed number of warmup and measurement repetitions; reject the hypothesis if Hybrid fails to beat the faster endpoint in the long-suffix regime or adds substantial latency in the short-suffix regime.
- **Hypothesis:** ToolKV's end-to-end gains persist across model and hardware configurations rather than being specific to Qwen3-32B on H200.
  - Baseline: Continuum, vLLM, TokenCake, and ToolKV under matched workloads and arrival rates on at least two additional model sizes or GPU configurations.
  - Primary metric: Mean full-task JCT, model-serving time, resume TTFT, cache hit rate, and GPU/CPU memory occupancy with uncertainty intervals.
  - Stop condition: Stop after all configurations complete matched repetitions; downgrade generalization if ToolKV loses its advantage on most additional configurations or if gains are explained primarily by changed queueing rather than continuation latency.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-12-23T15:10:29.733767+00:00`
- Document SHA-256: `fd8be93525dc39d67ea0d05993c239946a53eb8468ab5f8fe4ba8679b353d3ee`
- Metadata SHA-256: `ffe879a1374924e89b512d5543504c61d9d95c989b0bd8ba5368b1d290442f2c`
- Blocks: 185
- Deterministic repair attempts: 0
