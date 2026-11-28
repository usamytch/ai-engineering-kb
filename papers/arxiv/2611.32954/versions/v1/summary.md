# LoomKV: Lossless KV Cache Compression from GPU Memory to SSD for LLM Serving

## Executive summary

LoomKV is a lossless KV-cache compression system for external DRAM/SSD tiers and the GPU pool, integrated with LMCache and unmodified vLLM. Its calibrated code stores BF16 KV at about 70–71% of raw size across nine models. Controlled AgentX experiments show capacity equivalence: compressed tiers follow the performance curve of raw tiers enlarged by the inverse stored ratio, while compressed GPU pages increase usable token capacity. Gains are large near cache-capacity and concurrency cliffs, but compression adds up to 2.2% throughput cost when capacity already suffices. Evidence is unusually broad for a systems paper, including end-to-end workloads, kernel comparisons, ablations, repeats, and accuracy checks. Adoption confidence remains moderated by single-node H800-only evaluation, untested distributed architectures, constrained pool-mode shapes, and absent release artifacts in the supplied material.

## Problem

**Statement.** LLM serving reuses long prompt prefixes through KV caches, but external-tier capacity determines whether reusable prefixes survive until reuse, while GPU-pool capacity independently limits concurrent long requests. Lossy compression can expand capacity but changes stored KV and may change outputs.

**Why it matters.** Capacity misses force expensive prefill recomputation, while a full GPU pool creates request queues even when external-cache hits are high. A lossless design could expand both resources without model- and task-specific accuracy requalification.

**Scope.** The paper targets online KV storage across GPU memory, host DRAM, and SSD. It studies BF16 and FP8 KV, tiered single-node serving, and decode attention, but does not establish results for the distributed and architectural cases listed as untested.

## Method

LoomKV uses a static, calibrated per-head codebook. For BF16, it stores the low byte verbatim and encodes the high byte through a two-level fixed-width escape code. Tier mode uses TileStream records, exact-length DRAM/SSD objects, warp-parallel decompression directly into scattered GPU pages, and asynchronous length/read pipelines. Pool mode uses FragPack records packed into smaller shared-budget GPU pages and a fused kernel that decompresses into registers while computing decode attention.

### Key components

- A two-level fixed-width code with per-head, per-layer K/V codebooks calibrated offline from one forward pass; raw fallback bounds worst-case storage.
- TileStream separates byte classes into streams and adds grouped tile indexes so GPU warps can independently restore records directly into paged engine memory.
- Exact-length tier allocation converts variable compressed lengths into actual DRAM/SSD capacity without changing byte-based eviction or prefetch policy.
- FragPack orders values by tensor-core consumer fragments, pools variable-length budgets across GPU-page records, and maintains overflow plus a record map.
- A fused pool-mode kernel stages records asynchronously, decompresses into registers, and immediately feeds tensor-core attention operations.
- Deferred store-length readback and rotating GPU load buffers prevent handler-thread synchronization and GPU scheduling waits from serializing cache traffic.

### Assumptions

- Model-specific static codebooks remain representative after calibration; the paper tests domain and context-length stability but does not prove it for arbitrary models or distribution shifts.
- Capacity benefits require saved bytes to reduce allocator reservations; exact-length objects or shared-budget pages are therefore integral rather than incidental optimizations.
- Tier and pool modes should be selected from the active bottleneck: external-cache misses, an internal engine queue, both, or neither.
- The main capacity-equivalence conclusions assume the tested LMCache/vLLM allocation, eviction, write-through, and scheduling behavior.

## Main claims

- **The paper claims that lossless compression addresses two distinct capacity bottlenecks without changing stored KV bits.**
  - Evidence: [b00007-1d368a22c8] “First, external cache capacity determines how much previously computed KV can be retained for reuse.”; [b00007-1d368a22c8] “Second, GPU KV capacity limits how many long requests can run concurrently.”; [b00048-2db82728c2] “Compression preserves every bit of the stored KV.”
- **The paper claims that compressed external tiers are capacity-equivalent to proportionally larger raw tiers.**
  - Evidence: [b00143-7d6457f095] “A compressed cache tier behaves like a raw tier with 1.4× its capacity—the inverse of the 0.71 stored ratio.”; [b00149-860a34e5b3] “Replotting every run by raw-equivalent DRAM plus SSD bytes (dividing tier mode’s physical bytes by 0.709 on Qwen3 and 0.707 on GLM-4) collapses both modes onto a single curve on both models.”
- **The paper claims that pool mode turns compression into usable GPU token capacity while preserving fixed-size page-table management.**
  - Evidence: [b00066-59787cdaa6] “Pool mode preserves the engine’s fixed-size page-table layout so GPU memory management stays unchanged”; [b00155-f4f9f36742] “Pool mode fits 1.31–1.34× as many KV tokens in the same GPU budget”
- **The paper distinguishes exact tier-mode output preservation from pool mode’s numerically accurate but differently rounded attention.**
  - Evidence: [b00170-6d87b7abbc] “greedy decoding outputs with compressed tiers match raw-tier outputs by SHA-1 hash”; [b00171-a1e50cfd10] “Because the fused kernel accumulates attention outputs in a different floating-point summation order from FA3, final logits differ only at rounding precision”

## Results

- **Across nine evaluated models, calibrated TileStream stores BF16 KV at 0.705–0.709 of raw size; FP8 records span 0.853–0.873, and FragPack BF16 spans 0.700–0.705.**
  - Context: This is the central space result. Uniformity across the evaluated Qwen, Llama, and GLM models supports the capacity argument, although model families and hardware remain limited.
  - Evidence: [b00128-b3a2c12a49] “calibrated TileStream records compress BF16 KV tightly and uniformly across all nine Qwen, Llama, and GLM models (0.705–0.709”; [b00128-b3a2c12a49] “compresses FP8 KV to 0.853–0.873.”; [b00128-b3a2c12a49] “FragPack reaches slightly tighter BF16 ratios (0.700–0.705)”
- **Near LMCache’s external-tier capacity cliff, tier mode provides 2.7–3.6× raw goodput and lowers mean engine TTFT by 1.9–3.1×; raw-equivalent replots and enlarged raw controls support capacity equivalence rather than an unexplained kernel effect.**
  - Context: The benefit is regime-dependent: it is strongest between the raw and compressed cliffs and tapers where both configurations fit or both miss the working set.
  - Evidence: [b00148-305d5ea28b] “tier mode delivers 2.8–2.9× raw’s goodput at 640 GB and 2.7–3.6× across repeats at 480 GB, cutting mean engine TTFT by 1.9–3.1×”; [b00149-860a34e5b3] “tier mode at 880 GB physical (1241 raw-equivalent GB, serving 9.3–12.5 req/min across repeats) matches a proportionally enlarged 1231 GB raw control (10.7 req/min)”; [b00148-305d5ea28b] “Outside the cliff region, gains taper as expected (1.2–1.4× at 800 GB where raw recovers, and 1.3× at 400 GB where neither holds the working set).”
- **With ample external tiers, pool mode raises usable GPU capacity by 1.31–1.34×; at admission 12 it delivers 1.5× raw goodput and matches raw’s best admission-8 result, while at admission 16 it delivers 2.5× raw goodput.**
  - Context: This isolates GPU-pool pressure because all compared runs retain a high external-tier hit rate. The result demonstrates a concurrency benefit, not merely better external caching.
  - Evidence: [b00155-f4f9f36742] “Pool mode fits 1.31–1.34× as many KV tokens in the same GPU budget”; [b00160-d47b611c12] “Once admission rises to S=12, the raw pool runs out of pages”; [b00160-d47b611c12] “delivers 1.5× raw’s goodput (matching raw’s best result at S=8)”; [b00160-d47b611c12] “At S=16, both pools queue, yet pool mode runs 14.0 concurrent requests against raw’s 11.1 and delivers 2.5× its goodput.”
- **On the production-derived AI IDE trace with both levels constrained, tier mode improves goodput by 1.24× and pool mode by 1.59× over raw; pool mode also surpasses the larger raw reference despite using one-third of its DRAM and one-quarter of its SSD.**
  - Context: This second workload strengthens external validity beyond AgentX, but it remains a single internal trace on the same model and node class.
  - Evidence: [b00166-df04e7642b] “Tier mode nearly restores total hit rate (0.86 vs. 0.87)—cutting mean TTFT by 5.6× and lifting goodput by 1.24×”; [b00166-df04e7642b] “raising goodput by 1.59× over raw”; [b00166-df04e7642b] “outperforming even the large raw reference despite having one-third the DRAM and one-quarter the SSD”
- **When raw capacity already suffices, tier compression costs up to 2.2% throughput. Tier mode is bit-exact end to end, whereas pool mode is lossless in storage but only matches the reference attention numerically because its summation order differs.**
  - Context: This is consequential operationally: the paper recommends disabling compression when neither capacity level is constrained.
  - Evidence: [b00168-06d377c2c3] “Where raw tiers already hold the working set, compression costs at most 2.2% of throughput.”; [b00170-6d87b7abbc] “greedy decoding outputs with compressed tiers match raw-tier outputs by SHA-1 hash”; [b00171-a1e50cfd10] “mean absolute decode error matches FA3 (3.1×10−5 vs. 3.1×10−5 on BF16; 3.0×10−5 vs. 5.1×10−4 on FP8”

## Experimental evaluation

### Datasets

- AgentX replay of cc-traces: session trees with subagents and recorded think times; the primary end-to-end workload.
  - Evidence: [b00120-e26adb2537] “replaying the 393 Claude Code sessions of cc-traces [24] as session trees with subagents and recorded think times”; [b00120-e26adb2537] “prompts reach 254K tokens (median 89K).”
- A production-derived internal AI IDE open-loop trace used as the second workload.
  - Evidence: [b00166-df04e7642b] “This trace replays an internal AI IDE service open-loop over three hours (5,098 requests at 0.47 req/s; mean prompt 68K, p99 192K; mean output 505 tokens)”
- Compression-ratio evaluation over nine Qwen, Llama, and GLM models, plus domain and long-context probes.
  - Evidence: [b00127-9dd8e675e8] “Across all nine models, LoomKV stores BF16 KV at 0.70–0.71 of its raw size”; [b00129-025168770f] “prose, source code, Chinese chat, math, synthetic needles, and random tokens at 0.706–0.709 BF16”
- GSM8K and RULER tasks used to compare pool-mode accuracy with FA3 and lossy FP8 KV.
  - Evidence: [b00171-a1e50cfd10] “End-to-end accuracy agrees on GSM8K [32] and 32K–128K RULER [33] multi-key needles and five-hop variable tracking”

### Baselines

- Unmodified LMCache with raw BF16 KV; uncompressed FP8 KV as a lossy capacity baseline.
  - Evidence: [b00119-78dbf4af1f] “The raw BF16 baseline runs unmodified LMCache; the lossy baseline configures vLLM with uncompressed FP8 KV”
- Kernel baselines: raw copy, SplitZip, ExANS, nvCOMP ANS, Bitcomp, LZ4, plus offline-size comparisons with ZipServ and ZipFusion.
  - Evidence: [b00119-78dbf4af1f] “benchmark LoomKV’s kernels against SplitZip, ExANS, and three nvCOMP compressors (ANS, Bitcomp, LZ4), and compare offline sizes with ZipServ and ZipFusion.”
- FA3 and FlashInfer for pool-mode decode-attention timing and FA3 for numerical comparison.
  - Evidence: [b00140-f8bcb0214f] “compares our fused BF16 decode kernel against FA3”; [b00140-f8bcb0214f] “and FlashInfer [16] at full GPU clock.”

### Metrics

- Goodput, engine TTFT, inter-token latency, hit rate, prompt throughput, queue length, and running-request count.
  - Evidence: [b00121-a8bbb49a6b] “goodput (requests/min meeting engine TTFT ≤2 s and inter-token latency (ITL) ≤40 ms), hit rate (share of prompt tokens served from cache), and throughput (prompt tokens/s).”; [b00157-04e701ff2c] “Wait /s”
- Stored ratio and raw-equivalent compression/decompression throughput for kernel evaluation.
  - Evidence: [b00133-116ec999b9] “TABLE II: Stored Ratio and Throughput (Raw-Equivalent GB/s)”
- Byte-level verification, output hashes, mean absolute decode error against an FP64 reference, task accuracy, and paired statistical testing.
  - Evidence: [b00137-32d9cdd3cf] “Table II benchmarks single-GPU throughput with byte-for-byte verification.”; [b00171-a1e50cfd10] “against an FP64 reference, mean absolute decode error matches FA3”; [b00171-a1e50cfd10] “within one standard error, paired McNemar p≥0.42”

### Ablations

- Code-design ablation compares two-level coding with ZipServ, a single-level escape code, ALP-RD, and SplitZip-style coding, and studies codebook granularity.
  - Evidence: [b00131-1bc3622c56] “two-level 3+3 (3.20 bits/high byte) beats every alternative”; [b00131-1bc3622c56] “Panel (b) justifies per-head codebooks”
- Exact-length allocation ablation shows that fixed slots fail to convert the full byte saving into cache capacity.
  - Evidence: [b00153-d306eeb63a] “replacing exact-length allocation with 0.90-size fixed slots shrinks L1 gain to 1.11× and drops 640 GB goodput from 13.5 to 8.4 req/min.”
- Load-buffer ablation tests synchronization hiding under GPU contention.
  - Evidence: [b00138-2bf4d766f7] “with one load buffer, every PCIe copy waits for the prior decompression”; [b00138-2bf4d766f7] “Rotating four load buffers cuts latency to 90 ms”
- GPU-page allocation compares shared budgets, worst-case reservation, and ideal packing.
  - Evidence: [b00161-d1a95d8ad5] “Shared-budget pages yield 1.38× raw blocks—versus 1.33× if reserving the worst-case 2 KB per record and 1.42× for ideal zero-slack packing.”

### Negative results

- Compression offers no capacity benefit when raw tiers and the raw pool already fit the working set, and it can reduce throughput.
  - Evidence: [b00174-6fb8929e89] “When raw tiers and the raw pool already hold the working set without queueing, compression adds no capacity benefit and costs up to 2.2% of throughput.”
- One pool-kernel shape is slower than FlashInfer, and FP8 pool mode loses its kernel lead at the power cap.
  - Evidence: [b00140-f8bcb0214f] “only 1×32K rises to 1.23×”; [b00141-4771e01d9c] “On FP8 KV, however, the fused kernel loses its lead at the cap (0.98–1.15× FlashInfer and 1.21–1.30× FA3 above 32K tokens).”
- Raw LMCache at the tighter GPU budget was omitted because runs stalled, limiting the completeness of that comparison.
  - Evidence: [b00161-d1a95d8ad5] “Raw LMCache is omitted at 28 GB because its runs stalled”; [b00161-d1a95d8ad5] “a vLLM small-pool scheduling artifact.”
- LZ4 produced essentially no compression on the tested interleaved BF16 representation.
  - Evidence: [b00137-32d9cdd3cf] “LZ4 finds no byte-level matches in interleaved BF16 (ratio 1.0005, stored raw).”


## Limitations

- The evaluation is restricted to single-node PCIe serving and low tensor-parallel degrees; distributed cache-server and broader parallelism behavior is unknown.
  - Evidence: [b00177-841853231e] “Our evaluation covers single-node serving at TP 1 and TP 2 over PCIe.”; [b00177-841853231e] “Pipeline and expert parallelism, multi-engine shared cache servers, multi-head latent attention (MLA), and FP4 KV remain untested”
- Pool mode currently supports a narrow set of KV formats and attention shapes, limiting immediate portability.
  - Evidence: [b00177-841853231e] “Pool mode’s current backend supports BF16 and FP8 KV, 128-dimension heads, GQA group sizes up to 8, and 128-token blocks.”
- FP8 pool-mode gains are structurally constrained by worst-layer page sizing and slower fused attention under the tested power cap.
  - Evidence: [b00177-841853231e] “FP8 pool mode yields limited end-to-end gain”; [b00177-841853231e] “shared pages must be sized for the hardest-to-compress layer (0.906 ratio versus 0.838 mean)”; [b00177-841853231e] “the FP8 fused kernel runs slower than FA3 at the power cap.”
- The main end-to-end evidence uses one server configuration dominated by H800 GPUs, two principal models, and two long-context workloads; generalization to other accelerators, shorter prompts, and other serving stacks is unresolved.
  - Evidence: [b00118-3a4369bfec] “The server has 1 TB of DRAM, 15 TB of SSD, and two H800 GPUs (80 GB, 700 W).”; [b00118-3a4369bfec] “Unless noted, we serve Qwen3-30B-A3B-Instruct at TP 2”; [b00118-3a4369bfec] “alongside GLM-4-9B-Chat-1M”
- Pool mode does not promise bit-identical results relative to FA3; it changes floating-point accumulation order and therefore requires backend validation.
  - Evidence: [b00048-2db82728c2] “The fused attention kernel uses a different summation order from the original backend, so its outputs may differ slightly due to floating-point rounding”

## Reproducibility

**Status:** partial

The methodological description is strong enough to understand and potentially reimplement the design, and experiment repetition is stated. Independent numerical reproduction is nevertheless only partial because the implementation and several exact inputs are absent from the supplied record.

**Available artifacts**

- Detailed system architecture, record layouts, allocation rules, kernel dataflow, hardware and software versions, workload sizing, metric definitions, and repeat protocol are supplied.
- AgentX and cc-traces are identified in the paper, and the paper states that the inference engine is unmodified vLLM with LMCache integration.
- Tables report end-to-end and microbenchmark configurations, while accuracy checks describe byte verification, hashes, reference errors, and statistical tests.

**Missing pieces**

- No source-code repository, implementation archive, build instructions, configuration files, scripts, container image, or commit identifiers are provided in the supplied metadata or document blocks.
- The internal AI IDE trace is not supplied, preventing independent reproduction of the second workload.
- Calibration inputs, generated codebooks, exact request schedules, raw run outputs, confidence data for most comparisons, and energy measurements are not provided as artifacts.
- The supplied material does not state artifact availability or licensing for LoomKV itself.

## AIDB assessment

- Novelty: High at the systems-integration level: the paper combines a GPU-friendly lossless KV code with allocator-aware capacity realization in external tiers and the GPU pool, direct paged decompression, fused decode attention, and asynchronous transfer scheduling. Related lossless compressors cover subsets of this path, but the paper positions LoomKV as an end-to-end hierarchy-wide design.
- Usefulness: High for long-context, multi-turn, and agent-serving deployments whose bottleneck is measurable cache capacity. The operating-regime guidance is actionable: tier mode for external misses, pool mode for GPU queues or dual pressure, and no compression when capacity is ample. Near-cliff gains are substantial, but applicability depends on workload reuse, supported shapes, and hardware.
- Confidence: medium
- Recommended action: watch
- Rationale: The controlled comparisons, capacity-equivalence controls, ablations, second workload, and exactness tests make the central mechanism credible. A watch recommendation rather than immediate adoption reflects missing artifacts, single-node H800 concentration, an unavailable internal trace, untested distributed modes, and pool-backend constraints. A reproducible release and cross-hardware validation could justify adoption.

## Uncertainties

- **Whether the measured compression ratio and fused-kernel advantage persist on other accelerator generations and memory systems.** — The design’s benefit depends on balancing reduced bytes against decompression, attention, PCIe, and scheduling costs; those balances are hardware-specific.
  - Evidence: [b00135-69e2cbff79] “One H800, Qwen3-30B-A3B KV”; [b00141-4771e01d9c] “Under sustained AgentX serving, both H800 GPUs sit at their 700 W power cap in over 99% of busy samples.”
- **How capacity equivalence behaves with distributed cache servers, pipeline or expert parallelism, and non-GQA attention forms.** — These are common scale-out deployment patterns, and pool mode includes a custom attention backend whose mapping and coordination may require redesign.
  - Evidence: [b00177-841853231e] “Pipeline and expert parallelism, multi-engine shared cache servers, multi-head latent attention (MLA), and FP4 KV remain untested”
- **How robust offline calibration remains under model updates, fine-tunes, unusual activation distributions, or workloads beyond those tested.** — A ratio regression can shrink usable capacity or increase raw fallback, and the paper’s static-codebook argument is empirical rather than universal.
  - Evidence: [b00061-a69a1e56da] “Codebooks remain static after server startup”; [b00061-a69a1e56da] “calibrates model-specific codebooks offline from a single 1024-token forward pass”
- **The repeat variability and statistical confidence of the AI IDE improvement are not fully characterized in the supplied blocks.** — The trace is the main evidence for simultaneous tier and pool pressure, yet the document reports point comparisons without the repeat protocol stated for the principal experiments.
  - Evidence: [b00122-dbc0542d42] “We run every experiment three times and report the median”; [b00117-01678272f8] “setup details specific to the code microbenchmarks, kernel benchmarks, and the second workload appear in Q1, Q2, and Q5.”

## Open questions

- Will the authors release the LoomKV implementation, kernel code, codebook generator, run configurations, and raw measurement logs?
- How does LoomKV perform on other GPU generations, interconnects, CPU architectures, SSD devices, and power limits?
- Can pool mode support additional head dimensions, block sizes, MHA, MLA, pipeline parallelism, and expert parallelism without losing its capacity or latency advantage?
- What monitoring policy should automatically choose among tier mode, pool mode, and disabled compression without oscillation near a capacity cliff?
- How often must codebooks be recalibrated after model fine-tuning or serving-distribution changes, and what fallback rate should trigger recalibration?

## Proposed AIDB experiments

- **Hypothesis:** LoomKV’s capacity-equivalence curve remains stable across accelerator generations even if its kernel-speed advantage changes.
  - Baseline: Raw BF16 LMCache/vLLM and LoomKV tier and pool modes on at least two additional GPU generations, using identical AgentX request schedules and matched physical KV budgets.
  - Primary metric: Goodput plotted against raw-equivalent capacity, accompanied by mean TTFT, prompt throughput, stored ratio, and decompression or fused-attention time.
  - Stop condition: Stop after each configuration has enough repeated runs for a confidence interval narrow enough to distinguish a five-percent goodput difference, or reject the hypothesis if compressed and enlarged-raw curves diverge systematically beyond that margin.
- **Hypothesis:** A runtime controller based on tier hit rate and engine queue length selects the best mode without paying compression overhead in unconstrained regimes.
  - Baseline: Always-off, always-tier, and always-pool policies under a workload that transitions among ample capacity, external-tier pressure, GPU-pool pressure, and dual pressure.
  - Primary metric: SLO-compliant requests per minute over the entire trace, with mode-switch count and throughput overhead reported as secondary metrics.
  - Stop condition: Stop when all regimes have been visited repeatedly; reject the controller if it underperforms the best static policy by more than five percent overall or causes persistent switching without a bottleneck change.
- **Hypothesis:** Static codebooks calibrated from one short pass remain capacity-safe after model fine-tuning and substantial workload-domain shift.
  - Baseline: Original static codebook, newly domain-calibrated codebook, generic fallback codebook, and raw storage across several fine-tuned checkpoints and adversarial token distributions.
  - Primary metric: Stored ratio including metadata, alignment, and raw fallback, measured per layer and over complete cache objects.
  - Stop condition: Stop after every checkpoint-domain pair reaches long-context steady state; reject robustness if the original static codebook loses more than two percentage points of stored ratio versus domain calibration or materially increases raw fallback.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:39:47.172682+00:00`
- Document SHA-256: `e2e284a5120ecbe6d1da8a07e86b64f05f8469b726d6fa79a338c8f93357ab82`
- Metadata SHA-256: `77e7cda4051b6ed04b88ebeec1ff1f4a689a3d2f773c4e8d0ee9f3294a8f1c4a`
- Blocks: 239
- Deterministic repair attempts: 0
