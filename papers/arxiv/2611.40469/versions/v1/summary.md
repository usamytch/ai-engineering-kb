# KVSeal: Serving Long-Context LLMs with Losslessly Compressed KV Caches

## Executive summary

KVSeal proposes lossless compression as the resident representation of LLM KV caches. Its page-local 4-bit exponent codes, bounded escape records, raw/compressed page lifecycle, and fused mixed-format attention preserve BF16 values bit-for-bit while reducing resident storage and KV traffic. On the supplied evaluation, it reports 1.306× kernel compression, up to 1.27× attention speedup over FlashAttention-2, and 1.19× end-to-end decode speedup over stock vLLM; capacity rises 24.0–26.4% across four models. The evidence is promising but bounded: high escape rates reverse kernel gains, prefill can regress for long queries, and interactions with eviction, preemption, asynchronous scheduling, other attention states, and broader hardware remain untested.

## Problem

**Statement.** Long-context serving makes the resident KV Cache both a capacity and decode-bandwidth bottleneck. The paper states that the cache “grows linearly with the context” and that “every decode step rereads all of it.” Existing approximate methods save resources by changing numerical values or restricting accessed history, creating a fidelity risk on long-context tasks.

**Why it matters.** The problem is consequential for serving systems because the paper reports that a single 256K-token Llama 3.1 8B sequence requires “about 32 GiB of BF16 K/V storage,” while decode attention must repeatedly process the cached history. A solution that preserves values exactly could improve capacity without the approximation error associated with quantization, sparsity, or eviction.

**Scope.** The paper studies resident KV compression for online serving, implemented by extending FlashAttention-2 and integrating with vLLM. The evaluation covers kernel performance, end-to-end decode serving, numerical correctness and task fidelity, and calibration robustness on NVIDIA RTX 4090 and L40S platforms.

## Method

KVSeal compresses completed KV pages online and keeps each page independently recoverable. It uses a calibrated contiguous Top-16 BF16 exponent window, fixed-length exponent codes, and page-local escape records for out-of-window values. Raw and compressed pages coexist behind one logical page interface. Attention consumes both representations through fused compressed and raw paths, reconstructing compressed values during attention and merging partial softmax states.

### Key components

- Page-local lossless format: common exponents use fixed-length 4-bit codes; exceptional values retain their original BF16 bits in page-local escape records.
- Compression-aware residency: OPEN, SEALED, COMPRESSED, and RAW states allow pages to be filled, compressed, reclaimed, or retained raw when escape capacity is exceeded.
- Mixed-format attention: compressed pages use fused reconstruction while raw pages use FlashAttention; partial outputs are merged with shared log-sum-exp normalization.
- Offline calibration: exponent windows and fixed K/V escape capacities are selected from calibration samples and held-out validation traces.
- Implementation: the system changes physical KV storage while preserving the logical page interface exposed to upper serving layers.

### Assumptions

- Escape rates remain stable as context length grows.
- Calibration data remain representative of serving inputs.
- Decode is sufficiently bandwidth-bound for reconstruction to overlap with KV loading.
- The tested page-local representation and attention integration generalize beyond the evaluated MHA/GQA configurations.

## Main claims

- **KVSeal preserves the original BF16 K/V representation exactly at the KV level.**
  - Evidence: [b00130-d2f62d2bbf] “The decoder reconstructs every compressed page to exactly the original BF16 bit pattern, including values stored in escape records.”; [b00050-d8d75ad589] “This design combines a fixed-length representation for common values with exact storage for the few exceptional values, without trading accuracy for compression.”
- **Page-local recovery is intended to make pages independently movable and reclaimable during dynamic serving.**
  - Evidence: [b00009-e6058e4b4c] “each cache page must carry all of its page-specific recovery data, so those data can move with the page and be reclaimed with it”; [b00051-a044ea9d8a] “KVSeal therefore does not rely on a global stream; it stores the data required for recovery in each page”
- **Fused reconstruction is central to converting storage reduction into decode-attention speedup.**
  - Evidence: [b00080-334981e17e] “we therefore fuse page reconstruction with attention”; [b00033-c2a0984def] “compressed values should be reconstructed as they are consumed and kept within the on-chip workspace reusable by the current compute tile”
- **The system supports coexistence of raw and compressed pages without changing the logical KV sequence.**
  - Evidence: [b00010-c61be29163] “The serving system must manage their different physical representations without changing the logical KV sequence.”; [b00082-f08135a6aa] “Their logical positions remain unchanged.”

## Results

- **On the RTX 4090 kernel microbenchmark, KVSeal reports a 1.306 compression ratio, 542.4 GB/s encode throughput, and 532.0 GB/s decode throughput. The paper states that it leads the tested compressors in encode and decode throughput and exceeds the 502.8 GB/s raw BF16-copy reference in this microbenchmark.**
  - Context: The comparison includes nvCOMP Bitcomp, DietGPU, DFloat11, SplitZip, IBP-GPU, ZipServ, raw BF16 copying, and FlashAttention-2 as applicable.
  - Evidence: [b00105-50e10dc7b0] “KVSeal 1.306 542.4 ± 1.3 532.0 ± 1.4”; [b00113-f9efca63e6] “KVSeal leads the tested compressors in both encode and decode throughput, at 542.4 and 532.0 GB/s.”; [b00113-f9efca63e6] “Both throughputs also exceed the 502.8 GB/s raw BF16 copy reference in this microbenchmark.”; [b00104-6548d0ab84] “Table 1. BF16 KV encode/decode performance on RTX 4090.”
- **Fused compressed attention improves relative to raw attention as context grows: on RTX 4090, the reported speedup rises from 1.16× to 1.25×, and on L40S from 1.18× to 1.27× between 32K and 128K contexts.**
  - Context: The comparison uses single-query decode attention with 32K, 64K, and 128K KV histories. The paper attributes the trend to reduced KV traffic with lightweight reconstruction.
  - Evidence: [b00115-31f6f6f476] “KVSeal’s fused path improves as the context grows, from 1.16× to 1.25× on the RTX 4090 and from 1.18× to 1.27× on the L40S between 32K and 128K.”
- **At the shared 96K-token measurement point, KVSeal produces 1.13× to 1.19× end-to-end decode speedup across four models and increases capacity by 24.0–26.4%. For Llama-3.1-8B, the reported capacity limit rises from about 108K to 137K tokens per request under the same KV budget.**
  - Context: The serving comparison is against stock vLLM at PP=4 and batch=4, with the same per-GPU decode KV budget.
  - Evidence: [b00120-69d0a6d3f2] “At the shared measurement point of 96K tokens, this yields a 1.13× to 1.19× speedup across the four models.”; [b00120-69d0a6d3f2] “Across four models, KVSeal increases capacity by 24.0–26.4%”; [b00120-69d0a6d3f2] “the capacity limit for Llama-3.1-8B rises from about 108K to 137K tokens per request.”
- **Task fidelity remains close on the reported LongBench-v1 evaluation: the first generated token matches for over 98% of requests, while full output sequences match for 70.1% of Llama requests and 81.1% of Mistral requests. The six-task mean drops by 0.21 points for Llama and 0.09 points for Mistral.**
  - Context: The evaluation uses six LongBench-v1 tasks with 200 held-out examples per task. The paper distinguishes exact KV reconstruction from final-output bitwise equivalence because floating-point reduction order differs.
  - Evidence: [b00132-cb32281e47] “the first generated token matches between stock vLLM and KVSeal for over 98% of requests for both models”; [b00132-cb32281e47] “the full output token sequences match for 70.1% of Llama requests and 81.1% of Mistral requests.”; [b00132-cb32281e47] “The six-task mean drops by 0.21 points for Llama and 0.09 points for Mistral.”
- **The main kernel-level negative result is sensitivity to escape frequency: at 128K on RTX 4090, speedup falls from 1.23× at 0.1% escape rate to 1.11× at 1%, then to 0.85× at 5%, below raw FA2 parity.**
  - Context: The profiled workloads have lower cumulative prompt-KV escape rates, but the synthetic sweep demonstrates a failure regime for the fused kernel.
  - Evidence: [b00117-6b4cc35eb7] “speedup decreases from 1.23× at a target escape rate of 0.1% to 1.11× at 1%, then drops below parity to 0.85× at 5%”; [b00117-6b4cc35eb7] “the cumulative prompt-KV escape rate stays below 0.08% across all four models”; [b00117-6b4cc35eb7] “At 128K on the RTX 4090, speedup decreases from 1.23× at a target escape rate of 0.1% to 1.11× at 1%, then drops below parity to 0.85× at 5% (Figure 9).”

## Experimental evaluation

### Datasets

- PG-19 is used for offline calibration; LongBench-v1 is used for task-level evaluation; MATH and CodeSearchNet are added for cross-domain calibration testing.
  - Evidence: [b00101-95905b317d] “We use PG-19 (Rae et al., 2020) for offline calibration and LongBench-v1 (Bai et al., 2024) for task-level evaluation.”; [b00101-95905b317d] “we also use MATH (Hendrycks et al., 2021) and CodeSearchNet (Husain et al., 2019) alongside PG-19 and LongBench-v1.”
- The system models are Qwen3-4B-Instruct-2507, Llama-3.1-8B-Instruct, Mistral-Small-3.2-24B-Instruct-2506, and Qwen3-30B-A3B-Instruct-2507.
  - Evidence: [b00101-95905b317d] “For end-to-end serving, we run Qwen3-4B-Instruct-2507 and Llama-3.1-8B-Instruct on four RTX 4090 GPUs, and Mistral-Small-3.2-24B-Instruct-2506 and Qwen3-30B-A3B-Instruct-2507 on four L40S GPUs.”

### Baselines

- Kernel baselines include nvCOMP Bitcomp, DietGPU, DFloat11, SplitZip, IBP-GPU, ZipServ, raw BF16 copying, and FlashAttention-2 where applicable.
  - Evidence: [b00100-e3dfe55189] “These include nvCOMP Bitcomp, DietGPU, and DFloat11”; [b00100-e3dfe55189] “as well as SplitZip, IBP-GPU, and ZipServ”; [b00100-e3dfe55189] “Raw BF16 copying and FlashAttention-2 (Dao, 2023) serve as uncompressed references.”
- The end-to-end baseline is unmodified stock vLLM with its original FlashAttention-2 path.
  - Evidence: [b00100-e3dfe55189] “For end-to-end serving, vLLM (Kwon et al., 2023) is the unmodified baseline with its original FlashAttention-2 path.”

### Metrics

- Compression ratio and encode/decode throughput are measured for BF16 KV kernels.
  - Evidence: [b00112-a2bcafe88f] “we benchmark encoding and decoding on an RTX 4090 and compare the storage required by each method.”; [b00112-a2bcafe88f] “To express the storage savings as a compression ratio, we divide the original BF16 size by the size of the encoded representation.”
- Attention speedup is measured for single-query decode at 32K, 64K, and 128K histories; end-to-end serving uses median inter-token latency and maximum context capacity.
  - Evidence: [b00114-1adbd53615] “with 32K, 64K, and 128K KV histories.”; [b00119-230643186d] “We measure decode latency as the context grows from 16K tokens per request toward the KV capacity limit.”; [b00119-230643186d] “Figure 10 reports median inter-token latency (ITL) at the measured context lengths.”
- Task fidelity is assessed with first-token match, full-sequence match, and LongBench-v1 task scores.
  - Evidence: [b00132-cb32281e47] “The results show that the first generated token matches between stock vLLM and KVSeal”; [b00132-cb32281e47] “the full output token sequences match for 70.1% of Llama requests and 81.1% of Mistral requests.”

### Ablations

- A synthetic escape-rate sensitivity sweep varies target escape rate at fixed context lengths and measures attention speed relative to raw FA2.
  - Evidence: [b00117-6b4cc35eb7] “we construct synthetic KV inputs with controlled escape rates and measure attention speed relative to raw FA2 at fixed context lengths.”
- A prefill comparison evaluates fused compressed attention against materialization followed by regular FA2 while varying the number of new query tokens with cached history held at 32K.
  - Evidence: [b00126-a5b2af3aba] “we vary the number of new query tokens while holding the cached KV history at 32K.”

### Negative results

- At a 5% target escape rate, the compressed attention kernel is slower than raw FA2.
  - Evidence: [b00117-6b4cc35eb7] “then drops below parity to 0.85× at 5%”
- For 32K query tokens during prefill, fused compressed attention reaches 1.67–1.86× the stock time, while materialization reaches 0.98–1.02×.
  - Evidence: [b00126-a5b2af3aba] “reaching 1.67–1.86× the stock time at 32K tokens.”; [b00126-a5b2af3aba] “this ratio falls to 0.98–1.02× as the one-time reconstruction cost becomes small relative to attention computation.”
- Full generated-token sequences do not always match despite bit-exact KV reconstruction.
  - Evidence: [b00131-6bf19551a3] “two attention implementations that consume identical K/V bits can still produce small differences in intermediate statistics and output values.”; [b00132-cb32281e47] “the full output token sequences match for 70.1% of Llama requests and 81.1% of Mistral requests.”


## Limitations

- The evaluation does not establish compatibility with eviction, preemption, or asynchronous scheduling.
  - Evidence: [b00144-24fe4b9892] “interactions with eviction, preemption, and asynchronous scheduling remain to be evaluated.”
- The prototype covers MHA and GQA, but not other attention-state designs such as MLA latents or recurrent states.
  - Evidence: [b00146-9ab332730c] “Our prototype evaluates MHA and GQA.”; [b00146-9ab332730c] “Extending page-local compression to them would require adapting to their different layouts and update rules.”
- Performance may be less favorable on hardware with relatively more memory bandwidth, and the reported benefit is not guaranteed outside the tested platforms.
  - Evidence: [b00147-050b1cb3d3] “This balance may be less favorable on accelerators with more memory bandwidth relative to compute”; [b00147-050b1cb3d3] “On such hardware, compression may save capacity without accelerating attention.”
- Prefill can regress for long query batches, and the crossover point may shift with history length or GPU.
  - Evidence: [b00148-15572d7223] “With many new queries, attention can be compute-bound, so KV loading may not hide reconstruction.”; [b00148-15572d7223] “For other history lengths or GPUs, the switch point may shift”
- Calibration robustness is tested only over the supplied domains and model setup; the method explicitly depends on representative calibration data.
  - Evidence: [b00138-e386fd7fa2] “calibration data remain representative of the inputs encountered during serving.”; [b00140-165c5d9d97] “These results provide strong evidence that calibrated windows transfer across the tested domains”

## Reproducibility

**Status:** partial

The experimental setup is described well enough to understand the comparisons and reproduce the broad protocol, but the supplied material does not establish artifact availability or complete configuration-level reproducibility.

**Available artifacts**

- The paper reports an implementation of approximately 15K lines: about 8K Python, 5K CUDA, and 2K C++.
- The evaluation hardware, CUDA versions, warm-up counts, iteration counts, PP setting, and measured-run counts are described.

**Missing pieces**

- The supplied blocks do not state that source code, calibration traces, raw measurements, scripts, or configuration files are publicly released.
- The supplied blocks do not provide complete per-model calibration configurations, all kernel launch parameters, or the full numerical contents of plotted figures.
- The supplied blocks do not report confidence intervals or variance for end-to-end latency and task-fidelity results.

## AIDB assessment

- Novelty: High within the supplied evidence. The paper combines page-local lossless KV coding, independent page lifecycle management, and fused mixed-format attention for resident online KV serving. Its distinction is explicitly framed as applying compression to a cache whose state changes as requests grow.
- Usefulness: High for long-context serving research and systems evaluation. The strongest evidence is the combination of storage reduction, longer capacity, decode speedup, and preserved KV bits. The method is most useful when decode is bandwidth-bound and escape rates remain low.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled kernel and end-to-end comparisons support the central performance claim, while the task-fidelity study supports practical preservation of behavior. Confidence is moderated by the synthetic high-escape failure regime, prefill regressions for long queries, partial reproducibility information, and untested serving mechanisms and hardware.

## Uncertainties

- **How often do real production workloads exceed the calibrated escape-capacity regime?** — The kernel falls below parity at the tested 5% escape rate, and overflow pages remain raw; workload tails therefore affect both speed and capacity.
  - Evidence: [b00117-6b4cc35eb7] “then drops below parity to 0.85× at 5%”; [b00067-12a3ab91e1] “Such a page is retained in its original BF16 representation as a RAW page.”
- **How does KVSeal behave under dynamic scheduling and cache-management operations?** — The design depends on page identity, reference lifetime, reclamation, and raw/compressed pool availability, but several interactions are explicitly unevaluated.
  - Evidence: [b00144-24fe4b9892] “interactions with eviction, preemption, and asynchronous scheduling remain to be evaluated.”
- **What is the practical deployment crossover between fused attention and materialization for different GPUs and history lengths?** — The paper reports a crossover for one fixed history setting, while the authors state that the switch point may shift.
  - Evidence: [b00148-15572d7223] “The crossover in Figure 12 was measured with a fixed KV history.”; [b00148-15572d7223] “For other history lengths or GPUs, the switch point may shift”

## Open questions

- What are the p99 latency, throughput, and capacity effects under continuous batching with heterogeneous request lengths?
- How much additional raw-pool capacity is required under distribution shift, adversarial prompts, or domains outside the tested calibration set?
- Can the page-local representation be extended to MLA latents, recurrent states, or quantized KV while preserving a clearly defined losslessness guarantee?
- How do eviction, preemption, prefix sharing, offload, and prefill–decode disaggregation interact under sustained load?
- What are the energy and cost implications when compression reduces memory traffic but adds encoding, metadata, and reconstruction work?

## Proposed AIDB experiments

- **Hypothesis:** KVSeal improves p99 decode latency and usable capacity under realistic continuous batching when cumulative escape rates remain near the profiled regime.
  - Baseline: Unmodified stock vLLM with its original FlashAttention-2 path using the same per-GPU KV budget and request traces.
  - Primary metric: p99 inter-token latency at matched throughput, together with maximum served context before out-of-memory or decoding stop.
  - Stop condition: Stop if KVSeal fails to improve p99 latency or usable capacity on at least two of three workload mixes, or if raw fallback exceeds 1% of logical head-pages.
- **Hypothesis:** Adaptive escape capacities selected online from recent requests reduce RAW fallback without materially increasing resident slot footprint.
  - Baseline: The paper's fixed calibrated K/V capacities and protected RAW reserve.
  - Primary metric: Page-pair RAW fallback rate and resident bytes per logical KV token at matched workload and context length.
  - Stop condition: Stop if adaptive capacities do not reduce fallback rate by at least 50% or increase resident bytes by more than 5%.
- **Hypothesis:** A query-length and history-length policy can avoid prefill regressions while retaining decode gains across GPUs.
  - Baseline: The reported fixed-policy choice between fused compressed attention and one-time materialization followed by FA2.
  - Primary metric: Time to first token and prefill throughput across query lengths and cached histories, normalized to stock FA2.
  - Stop condition: Stop if the policy is slower than stock FA2 by more than 5% in any target operating region or fails to retain at least 90% of the decode speedup.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:33.874332+00:00`
- Document SHA-256: `8817554b79aa6be28472c09bdfe2bbc57470412946c98ec36c0c7608dcdcc863`
- Metadata SHA-256: `6f0ff56998f09c283374ed40f46a010eea64c9adcb413a582312fcd2683d28bc`
- Blocks: 205
- Deterministic repair attempts: 0
