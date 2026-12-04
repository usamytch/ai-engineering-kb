# LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents

## Executive summary

LongMemOS presents a Rust, single-executable memory system with deterministic, zero-LLM, zero-learned-embedding ingestion into encrypted append-only storage. Across five benchmark families and 10,957 evaluations, it reports strong LongMemEval and LoCoMo Cat 1–4 results, but materially weaker LoCoMo Cat 5 and MemoryAgentBench multi-hop conflict resolution. The evaluation is auditable through a frozen engine digest and published judgments, yet external systems were not rerun under a shared protocol, reader models materially affect some outcomes, and causal failure attribution remains unresolved. The strongest evidence supports an engineering contribution around write-path cost, provenance, and deployment simplicity; it does not establish broad controlled superiority over alternative memory systems.

## Problem

**Statement.** The paper addresses long-horizon enterprise agent memory where facts, preferences, and policies evolve across multi-session histories. It identifies write-time model calls, lossy rewriting, deployment footprint, and auditability as system-level challenges.

**Why it matters.** The stated enterprise requirements include offline operation, local data residency, access scoping, immutable provenance, and lower ongoing inference cost.

**Scope.** The paper evaluates one frozen LongMemOS binary across five public benchmark families, six evaluation sets, and system-efficiency and reader-sensitivity studies. It does not provide shared-protocol reruns of external systems.

## Method

LongMemOS separates deterministic ingestion from retrieval, version resolution, and optional asynchronous consolidation. Incoming turns are stored verbatim in encrypted append-only storage; retrieval uses deterministic lexical, structural, temporal, and cross-lingual paths.

### Key components

- Zero-LLM, zero-learned-embedding, zero-network write path.
- Encrypted append-only local ledger with UTF-8 boundary splitting, monotonic sequence numbers, timestamps, and SHA-256 verification.
- Mandatory scope and classification pre-filtering before retrieval scoring or graph traversal.
- Multi-path deterministic retrieval with a lightweight graph index and optional semantic plugin interface.
- Explicit supersedes chains and optional off-path asynchronous consolidation.
- UAMP v0.2.0 data-plane integration, idempotency, strong commit visibility, and isolated administrative control plane.

### Assumptions

- The supplied benchmark judgments and published manifests are sufficient for offline aggregate verification.
- The reported frozen engine digest identifies the evaluated implementation.
- Benchmark-specific reader and judge configurations are accepted as the paper’s evaluation protocol; cross-paper comparisons are contextual rather than controlled.
- The paper’s deterministic write path is the relevant cost boundary for its USD 0 write-time model-charge claim.

## Main claims

- **The central architectural claim is that ingestion can be deterministic and independent of LLM, learned-embedding, and outbound-network calls.**
  - Evidence: [b00030-55ba87fdc0] “On every POST /v2/memories/ingest request, LongMemOS executes zero LLM calls, zero learned embedding computations, and zero outbound network calls.”
- **The system preserves immutable source material and supports later integrity verification rather than destructively rewriting history at write time.**
  - Evidence: [b00031-5981a0ae98] “Incoming UTF-8 payloads are stored verbatim in an encrypted append-only local ledger.”; [b00032-55bcce9b85] “Any byte-level alteration between commit and verification is detected against the retained digest.”
- **The retrieval design applies authorization and time filtering before candidate scoring or graph traversal.**
  - Evidence: [b00035-1c3b9808e2] “Prior to candidate scoring or graph traversal, queries filter strictly by authorized read_scopes, ABAC classification ceilings”
- **The evaluation protocol uses one frozen engine digest and publishes sanitized judgments for offline recomputation.**
  - Evidence: [b00051-97d1a78e24] “All six evaluation sets record the identical frozen engine SHA-256 digest: 6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba.”; [b00055-d5de7ed623] “All 10,957 sanitized predictions, item-level judge scores, and manifests are published”
- **The authors explicitly limit comparative interpretation because external systems were not rerun under a shared protocol.**
  - Evidence: [b00060-47cf5c5762] “we did not rerun external systems under a shared protocol and do not assert controlled head-to-head dominance across mismatched protocols.”

## Results

- **LongMemOS achieved 95.40% on LongMemEval-S and 92.40% on LongMemEval-M, using the same 500 item IDs and a substantially longer history for M.**
  - Context: History-length comparison.
  - Evidence: [b00066-5132c0bc7b] “LongMemOS achieves 95.40% (477/500) on LongMemEval-S”; [b00066-5132c0bc7b] “92.40% (462/500) on LongMemEval-M”
- **On LoCoMo, the overall score was 86.61%, with 92.86% on Categories 1–4 and 65.02% on adversarial Category 5.**
  - Context: The Category 5 gap is a consequential within-benchmark weakness.
  - Evidence: [b00085-55e4239eb6] “LongMemOS scores 86.61% overall (1,720/1,986)”; [b00085-55e4239eb6] “92.86% across Categories 1–4 (1,430/1,540: Cat 1”; [b00085-55e4239eb6] “65.02% on Category 5 adversarial questions (290/446)”
- **PersonaMem-v2 128k produced a 75.92% mean score, 80.36% pass rate, and 65.42% high-score rate.**
  - Context: The distribution was concentrated toward high scores, but weaker slices remained for neutral preferences and knowledge queries.
  - Evidence: [b00068-499030b77b] “LongMemOS achieves a mean score of 75.92% (3,796.0/5,000) and a pass rate (≥0.5) of 80.36% (4,018/5,000).”; [b00068-499030b77b] “65.42% (3,271/5,000) achieve high scores ≥0.9”
- **MemoryAgentBench showed strong single-hop conflict resolution at 91.00% but very weak multi-hop conflict resolution at 10.00%.**
  - Context: This is the clearest benchmark evidence of uneven capability across conflict-reasoning regimes.
  - Evidence: [b00078-923ae3852b] “LongMemOS scores 91.00% SubEM (91/100; 90.00% EM, 90.33% token F1)”; [b00080-cee6966e26] “LongMemOS scores 10.00% SubEM (10/100; 10.00% EM, 11.45% token F1).”
- **A paired recall-depth replay increased annotated LoCoMo Cat 5 turn coverage from 76.250% at K=20 to 88.125% at K=100, but the replay did not record downstream reader score deltas.**
  - Context: The result supports a retrieval-coverage hypothesis, not a demonstrated end-task improvement.
  - Evidence: [b00105-7f3b8ba1c0] “Annotated turn coverage increased monotonically from 76.250% (122/160 at K=20) to 83.125% (133/160 at K=50) and 88.125% (141/160 at K=100)”; [b00105-7f3b8ba1c0] “latency and downstream Reader score deltas were not recorded in this replay”; [b00105-7f3b8ba1c0] “we replayed all 156 failed LoCoMo Cat 5 questions”

## Experimental evaluation

### Datasets

- LongMemEval-S and LongMemEval-M; 500 items each, reusing the same item IDs.
  - Evidence: [b00062-75b4643049] “LongMemEval-S [13] 500”; [b00062-75b4643049] “LongMemEval-M [13] 500”
- LoCoMo Full with 1,986 items; BEAM 1M and 10M subsets with 900 items; PersonaMem-v2 128k with 5,000 open-ended items; MemoryAgentBench Full with 2,071 items.
  - Evidence: [b00062-75b4643049] “LoCoMo (Full) [8] 1,986”; [b00062-75b4643049] “BEAM (1M & 10M subsets) [10] 900”; [b00062-75b4643049] “PersonaMem-v2 128k [5] 5,000 Open-ended”; [b00062-75b4643049] “MemoryAgentBench (Full) [3] 2,071”

### Baselines

- Published reference results are contextual only: the paper states that readers, prompts, metrics, and aggregation conventions differ and that systems were not rerun under a shared protocol.
  - Evidence: [b00063-60d40c0b13] “Published system-level reference results from original papers (different readers, prompts, and aggregation conventions; not rerun under a shared protocol).”
- Reported references include GPT-4o Full-Context, Zep, PreCoMem, GPT-5-Chat, GPT-5-mini Full-Ctx, Mem0, Infini Memory-A, Raw-RAG, and MemMachine.
  - Evidence: [b00064-4150b04a3e] “Benchmark Reference System Source Reported Original Metric, Protocol & Scope”

### Metrics

- Accuracy, pass rate, mean rubric score, open-ended mean score, SubEM, EM, token F1, Recall@10, Recall@5, latency, memory, and write-time model fee.
  - Evidence: [b00062-75b4643049] “477/500 (95.40% accuracy)”; [b00078-923ae3852b] “90.00% EM, 90.33% token F1”; [b00082-72a1084d4c] “at R@5 (14.0833% vs. 23.00% at R@10)”; [b00090-a85123f295] “Write-time LLM / embedding API charges per ingest USD 0.00”

### Ablations

- A paired reader-sensitivity comparison held retrieval outputs fixed across deepseek-v4.1-flash-1017 and gemini-4-carbon on 225 items.
  - Evidence: [b00092-513c17d8ab] “225 items verified byte-identical in Stage-S prompt SHA-256 across both arms”
- A recall-depth replay compared K∈{20,50,100} on failed LoCoMo Cat 5 questions.
  - Evidence: [b00105-7f3b8ba1c0] “directly against frozen binary 6fe5dc92 on isolated per-dialogue databases at K∈{20,50,100}”

### Negative results

- Multi-hop conflict resolution was 10.00% SubEM, and the paper labels it a clear limitation.
  - Evidence: [b00080-cee6966e26] “Multi-hop conflict resolution remains a clear limitation of our frozen binary”
- The LoCoMo Cat 5 diagnostic found that 69 of 156 incorrect answers contained the distractor string, while 155 of 156 failed items already had all annotated gold turns in the Reader dossier.
  - Evidence: [b00098-e880576400] “the historical Reader dossier already contained all annotated gold turns for 155 items”; [b00098-e880576400] “Yet 69 of 156 incorrect answers contained the adversarial distractor string”
- The MAB long-document summarization slice had 35.91% macro key-point recall and missed 1,659 annotated points.
  - Evidence: [b00100-9d7ec5cd22] “macro key-point recall was 35.91%”; [b00100-9d7ec5cd22] “935 of 2,594 points were recovered (36.04%) and 1,659 were missed”


## Limitations

- External comparisons are not controlled head-to-head comparisons because the paper uses different readers, prompts, metrics, and aggregation conventions.
  - Evidence: [b00060-47cf5c5762] “we did not rerun external systems under a shared protocol”
- Reader quality materially affects synthesis-heavy outcomes; the paired study explicitly precludes a general reader-independence claim.
  - Evidence: [b00095-62f811df57] “generation quality remains influential on synthesis-heavy tasks and precluding any general claim of reader independence.”
- Causal attribution for failures is unresolved because the study lacks paired Reader counterfactuals and hop-level annotations.
  - Evidence: [b00097-4ad500bf5d] “exclusive five-way causal counts remain unresolved (null) because definitive attribution requires paired Reader counterfactuals and hop-level annotations.”
- The recall-depth replay measured coverage only and did not establish latency or downstream answer-quality gains.
  - Evidence: [b00105-7f3b8ba1c0] “latency and downstream Reader score deltas were not recorded in this replay”
- Public export contains redacted free-text prediction spans, and published verification is distinct from replay of unpublished raw prompt transcripts.
  - Evidence: [b00055-d5de7ed623] “We explicitly distinguish offline verification of published judgments and aggregate scores from independent replay of unpublished raw prompt transcripts.”; [b00057-2d39b53f2d] “719 of 10,957 published prediction lines (6.56%, 1,347 localized lexical spans) carry conservative [redacted] masks”

## Reproducibility

**Status:** partial

The published kit supports offline verification of judgments and aggregates, but not full end-to-end reproduction of every model-mediated stage or controlled baseline comparison.

**Available artifacts**

- Frozen engine digest and benchmark execution metadata.
- 10,957 sanitized predictions, item-level scores, and manifests.
- Offline verifier and manifest digest.
- UAMP v0.2.0 specification.
- Published diagnostic failure analysis.

**Missing pieces**

- Independent replay of unpublished raw prompt transcripts.
- Full public release of per-item multi-reader ablations.
- Definitive causal annotations for retrieval, synthesis, abstention, and version propagation.
- A shared-protocol rerun of external baseline systems.

## AIDB assessment

- Novelty: High systems novelty in the supplied record: the paper combines a zero-LLM write path, immutable verifiable storage, deterministic retrieval, explicit version chains, and enterprise isolation in a single executable.
- Usefulness: Potentially high for offline or regulated deployments where write-time model cost, endpoint availability, provenance, and operational footprint are primary constraints. Benchmark evidence is mixed for difficult multi-hop conflict reasoning and adversarial abstention.
- Confidence: medium
- Recommended action: read
- Rationale: The architecture and audit artifacts are substantial, but the evidence does not justify broad superiority claims: external baselines were not rerun under a shared protocol, reader sensitivity is material, and key failure causes remain unresolved.

## Uncertainties

- **How much of the reported benchmark performance comes from the memory system versus the configured reader and judge models.** — Reader sensitivity can change measured outcomes and weakens attribution to the memory subsystem.
  - Evidence: [b00095-62f811df57] “generation quality remains influential on synthesis-heavy tasks”
- **Whether increasing retrieval depth improves final answer quality rather than only evidence coverage.** — The replay showed coverage gains but did not measure downstream score changes.
  - Evidence: [b00105-7f3b8ba1c0] “This replay measured turn-level coverage only”
- **Which component causes multi-hop conflict-resolution failures.** — Engineering priorities differ if the bottleneck is retrieval, synthesis, or version propagation.
  - Evidence: [b00102-7ca9ccac78] “the respective causal contributions of retrieval, synthesis, and version propagation remain unmeasured.”

## Open questions

- Can LongMemOS match or exceed strong external systems under identical readers, prompts, metrics, and aggregation rules?
- Does deeper retrieval improve end-task accuracy on LoCoMo Cat 5 and MemoryAgentBench CR-MH?
- Can the system resolve multi-hop conflicts without introducing write-time model calls or unacceptable latency?
- How do access-control, snapshot, and supersedes-chain guarantees behave under concurrent multi-agent workloads?
- What is the complete reproducibility boundary for raw prompts, model versions, judge behavior, and redacted outputs?

## Proposed AIDB experiments

- **Hypothesis:** Increasing retrieval depth from K=20 to K=100 improves final answer accuracy on LoCoMo Cat 5 and MemoryAgentBench CR-MH without unacceptable latency.
  - Baseline: Frozen LongMemOS at K=20 with the same reader, prompts, and benchmark items.
  - Primary metric: End-task accuracy or SubEM, with P95 retrieval latency as a secondary metric.
  - Stop condition: Stop if the primary metric does not improve by at least 3 percentage points, or if P95 retrieval latency increases by more than 2x.
- **Hypothesis:** A bounded deterministic two-hop traversal improves MemoryAgentBench CR-MH while preserving single-hop conflict resolution.
  - Baseline: Current frozen-binary retrieval and version-resolution path.
  - Primary metric: CR-MH SubEM, with CR-SH SubEM as a non-regression metric.
  - Stop condition: Stop if CR-MH does not improve by at least 10 percentage points or CR-SH falls by more than 2 percentage points.
- **Hypothesis:** Holding retrieval fixed, reader model choice explains a measurable share of variance in PersonaMem-v2 and MemoryAgentBench scores.
  - Baseline: The paper’s deepseek-v4.1-flash-1017 reader configuration.
  - Primary metric: Paired per-item score difference and bootstrap confidence interval across a preregistered multi-reader sample.
  - Stop condition: Stop if the confidence interval for the reader effect includes zero and the absolute paired mean difference is below 1 percentage point.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:36.799212+00:00`
- Document SHA-256: `884af63e4c54a59b14676b2427c86798d0b84c7e73be048f094d5e8a983e3e64`
- Metadata SHA-256: `1d185737a9a6b6906ceed88f4bd6a9ed6b0b1d9e033d629f6edbee788df94be5`
- Blocks: 129
- Deterministic repair attempts: 0
