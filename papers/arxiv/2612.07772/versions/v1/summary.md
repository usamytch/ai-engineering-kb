# Plasmod: An Agent-Native Database for Event-Derived Memory, State, and Evidence

## Executive summary

Plasmod proposes an agent-native database that treats long-running execution context as persistent, event-derived state. Its dual-plane design keeps typed canonical objects, versions, relations, provenance, and governance authoritative while maintaining retrieval indexes as projections. The paper evaluates retrieval, heterogeneous ingestion, freshness, visibility, dynamic state access, reconstruction, and ablations. Results show strong throughput and latency at reported operating points, but retrieval comparisons are not recall-matched, several workloads are Plasmod-only, and the supplied blocks omit detailed experimental configuration and ablation measurements. The system provides traceable evidence, not factual correctness.

## Problem

**Statement.** Long-running agents produce heterogeneous, causally related, evolving records. Semantic retrieval alone does not determine object identity, current version, provenance, temporal validity, or access scope.

**Why it matters.** The paper argues that scattering logs, state stores, vector indexes, traces, and access metadata across components creates coordination and consistency costs. Evidence-bearing state access is therefore important for reliable agent execution.

**Scope.** The work targets database architecture and runtime behavior for agent memory, state, artifacts, provenance, retrieval, visibility, lifecycle, collaboration, and recovery. It does not claim to prescribe agent reasoning policies or guarantee factual correctness.

## Method

Plasmod appends runtime activities as causal events, materializes them into typed canonical objects, maintains retrieval projections, hydrates retrieved candidates from canonical state, and assembles policy-filtered evidence.

### Key components

- An append-only event backbone preserves causal history and supports replay.
- Typed canonical objects include Memory, AgentState, Artifact, and retained event objects.
- A canonical graph stores typed relations, versions, provenance, ownership, visibility, and lifecycle metadata.
- Retrieval indexes are derived projections rather than authoritative state.
- The query path performs candidate retrieval, canonical hydration, governance and lifecycle checks, and evidence assembly.
- Four coordinated chains handle ingest, query and evidence, memory lifecycle, and collaboration.
- Visibility modes distinguish strict, bounded-staleness, and eventual behavior; tiered storage supports hot, warm, and cold placement.

### Assumptions

- Canonical state is the authoritative source for identity, versions, lifecycle, and governance.
- Retrieval projections may be stale or incomplete, so hydration cannot discover objects absent from projections.
- Event history and canonical records are sufficient to reconstruct derived state when replay is available.
- The reported workloads and operating points are representative enough to assess the stated system mechanisms; the supplied blocks do not establish broader representativeness.

## Main claims

- **The central architectural contribution is a separation between authoritative canonical state and derived retrieval projections.**
  - Evidence: [b00012-c248aa3d78] “Vector, lexical, and other retrieval indexes are maintained as derived views rather than independent sources of truth.”; [b00037-024abdd82c] “This separation allows retrieval indexes to be rebuilt, replaced, or updated independently without changing canonical object identity, versioning, or lifecycle semantics.”
- **Plasmod represents agent execution through causal events and typed, versioned objects with explicit relations and governance metadata.**
  - Evidence: [b00011-1e303398a4] “The canonical state consists of typed objects—including Memory, AgentState, and Artifact—together with retained events, typed relations, object versions, and governance metadata.”; [b00053-77bdae2297] “Events may represent observations, messages, tool calls, tool results, state changes, artifact creation, relation changes, or explicit memory operations.”
- **The query design returns evidence-bearing results by hydrating candidates and adding canonical context under access constraints.**
  - Evidence: [b00118-68fe2e351a] “Hydration recovers object content, scope, lifecycle state, and version information.”; [b00118-68fe2e351a] “evidence assembly adds policy-filtered graph context, provenance, versions, and execution traces.”
- **The evaluation supports the narrower conclusion that Plasmod combines retrieval performance with agent-native state-management capabilities, but does not establish factual correctness.**
  - Evidence: [b00200-4da23964bc] “Plasmod provides traceable evidence for retrieved information without guaranteeing its factual correctness.”; [b00005-492aa36798] “Results show competitive retrieval performance, efficient heterogeneous ingestion, and accurate dynamic state access.”

## Results

- **On DEEP-10M, near Recall@10 of 0.954, Plasmod achieved 23,367.10 batch QPS at recall 0.95441 versus 4,360.62 QPS for System-A at recall 0.95390, reported as a 5.36× ratio. Serial throughput was 4,660.94 versus 2,753.79 QPS, or 1.69×.**
  - Context: This is a frontier comparison using 10 million vectors, TopK=10, and batch size 500; it is not a single parameter-setting comparison.
  - Evidence: [b00157-309b66d3ec] “Plasmod achieves 23,367.10 batch QPS at recall 0.95441, compared with 4,360.62 QPS for System-A at recall 0.95390, a 5.36× ratio.”; [b00157-309b66d3ec] “the corresponding serial throughputs are 4,660.94 and 2,753.79 QPS (1.69×).”; [b00157-309b66d3ec] “Near Recall@10 of 0.954”
- **On NFCorpus, the Plasmod HNSW row reports 77179.98 batch QPS, 0.9816 recall, 0.21 ms mean latency, and 206.33 MB memory. The same table reports System-C HNSW at 6377.10 batch QPS, 0.9993 recall, 2.08 ms mean latency, and 141.98 MB memory.**
  - Context: The paper explicitly frames these as quality–efficiency trade-offs rather than recall-matched comparisons.
  - Evidence: [b00156-af3778bdbf] “System-C HNSW 623.76 507.60 6377.10 559.20 0.9993 2.08 1.90 2.10 2.25 141.98”; [b00156-af3778bdbf] “Plasmod HNSW 1219.54 41.94 77179.98 5707.08 0.9816 0.21 0.17 0.19 0.26 206.33”; [b00154-18ab29fd81] “These results therefore illustrate quality–efficiency trade-offs at the measured operating points rather than strictly recall-matched comparisons.”
- **For shared observation, tool-result, and memory workloads, Plasmod reported 841.28, 517.74, and 496.32 write QPS, respectively, corresponding to 10.88×, 7.71×, and 7.50× the System-D rates. Its write-latency p95 was 64.37–148.69 ms versus 818.60–922.89 ms for System-D.**
  - Context: State, artifact, and relation operations were evaluated for Plasmod only, so those object types do not provide a direct baseline comparison.
  - Evidence: [b00161-6ba17eabc3] “Plasmod achieves 841.28, 517.74, and 496.32 write QPS for observation, tool-result, and memory records, respectively—10.88×, 7.71×, and 7.50× those of System-D.”; [b00161-6ba17eabc3] “Plasmod’s write-latency p95 is 64.37–148.69 ms for these shared types, compared with 818.60–922.89 ms for System-D.”
- **Under mixed writes, Plasmod query p95 increased from 13.00 to 24.06 ms and W2V p95 increased from 17.95 to 246.16 ms as the target write rate increased from 10 to 500 events/s. At the reported operating points, Plasmod had lower query p95 and W2V p95 than System-D at all three target rates.**
  - Context: Queries were triggered by successful writes and executed by one foreground thread, so achieved query QPS is not saturated query capacity.
  - Evidence: [b00168-9ec169876c] “Plasmod’s query p95 rises from 13.00 to 24.06 ms as the target write rate increases from 10 to 500 events/s, while W2V p95 increases from 17.95 to 246.16 ms.”; [b00168-9ec169876c] “At the measured operating points, Plasmod has lower query p95 and W2V p95 than System-D across all three target write rates.”
- **For the evaluated Plasmod dynamic-state update paths, state hit rate and query accuracy reached 100%. Average query latency was 0.281 ms for tool-result-to-state updates, 0.510 ms for artifact updates, and 0.451 ms for relation updates.**
  - Context: The comparison table reports System-D for the shared tool-result and artifact workloads, while relation updates are reported for Plasmod.
  - Evidence: [b00180-29a1b1bfa9] “For the evaluated Plasmod update paths, state hit rate and query accuracy reach 100%”; [b00177-fd815f4dff] “Plasmod tool result → state 1344 0.281”; [b00177-fd815f4dff] “Plasmod artifact update 1105 0.510”; [b00177-fd815f4dff] “Plasmod relation update 1982 0.451”

## Experimental evaluation

### Datasets

- NFCorpus for index-family comparison and retrieval measurements.
  - Evidence: [b00153-a2df63093a] “We assess the retrieval data plane using multiple index families on NFCorpus”
- DEEP-10M with 10 million vectors, TopK=10, and batch size 500.
  - Evidence: [b00157-309b66d3ec] “We evaluate DEEP-10M with 10 million vectors, TopK=10, and a batch size of 500.”
- Normalized framework-execution records for agent-native workloads.
  - Evidence: [b00151-2b17473d47] “Agent-native workloads use normalized framework-execution records”
- Heterogeneous records covering observations, tool results, memories, states, artifacts, and relations.
  - Evidence: [b00160-c3a3079da6] “including observations, tool results, memories, states, artifacts, and relations”

### Baselines

- System-A through System-D are database baselines; System-E is a native search library.
  - Evidence: [b00151-2b17473d47] “System-A through System-D denote database baselines, and System-E a native search library”
- System-D is used for shared ingestion workloads, mixed-write freshness, and as the Best-effort visibility baseline.
  - Evidence: [b00160-c3a3079da6] “Plasmod and the System-D-based baseline share observation, tool-result, and memory workloads”; [b00173-c22b1185cb] “with the Best-effort mode of System-D as the baseline”

### Metrics

- Retrieval: index construction cost, batch and serial throughput, recall, query latency, and memory consumption.
  - Evidence: [b00154-18ab29fd81] “We report index construction cost, batch and serial throughput, recall, query latency, and memory consumption.”
- Agent-native ingestion: write throughput, write latency, write-to-visible latency, and projection lag.
  - Evidence: [b00160-c3a3079da6] “we measure write throughput, write latency, write-to-visible (W2V) latency, and projection lag.”
- Mixed-write freshness: achieved query QPS, query p50 and p95 latency, W2V p95, and visibility-lag p95.
  - Evidence: [b00168-9ec169876c] “We report achieved query QPS, query p50 and p95 latency, W2V p95 latency, and visibility-lag p95.”
- Visibility modes: query throughput, query tail latency, W2V latency, and visibility lag.
  - Evidence: [b00173-c22b1185cb] “We compare the three modes in terms of query throughput, query tail latency, write-to-visible (W2V) latency, and visibility lag”

### Ablations

- Event-log reconstruction, typed canonical materialization, evidence and provenance, governance, and tiered storage.
  - Evidence: [b00184-2a11fb957f] “We ablate five mechanisms: event-log reconstruction, typed canonical materialization, evidence and provenance, governance, and tiered storage.”
- Evidence ablations separately remove evidence assembly, edge expansion, proof tracing, or limit expansion to one hop.
  - Evidence: [b00187-76274bd667] “Removing evidence assembly or relying on vector-only retrieval eliminates structured evidence.”; [b00187-76274bd667] “Limiting expansion to one hop reduces the available evidence context.”

### Negative results

- Several baselines attain higher recall on NFCorpus, especially for some IVF configurations.
  - Evidence: [b00154-18ab29fd81] “Several baselines attain higher recall, especially in some IVF configurations.”
- L2NormSort can lose its benefit for larger batches because reordering cost outweighs the throughput gain.
  - Evidence: [b00158-3178099a4d] “its reordering cost can outweigh the benefit for larger batches.”
- Freshness degrades with increasing mixed-write load: W2V p95 rises from 17.95 to 246.16 ms across the reported Plasmod target rates.
  - Evidence: [b00168-9ec169876c] “W2V p95 increases from 17.95 to 246.16 ms.”
- Hydration validates retrieved candidates but cannot discover objects absent from retrieval projections.
  - Evidence: [b00098-0e65e69945] “hydration can validate retrieved candidates but cannot discover objects not yet included in the retrieval projections.”


## Limitations

- Retrieval comparisons are not strictly recall-matched, so throughput and latency advantages cannot be interpreted as dominance at equal retrieval quality.
  - Evidence: [b00154-18ab29fd81] “These results therefore illustrate quality–efficiency trade-offs at the measured operating points rather than strictly recall-matched comparisons.”
- Several heterogeneous-ingestion object types lack a direct baseline comparison because state, artifact, and relation ingestion were evaluated for Plasmod only. Dynamic-state experiments are reported separately.
  - Evidence: [b00160-c3a3079da6] “state, artifact, and relation operations are evaluated for Plasmod only.”
- The coupled mixed-write workload does not measure saturated query capacity.
  - Evidence: [b00168-9ec169876c] “Reported query QPS is the completion rate under this coupled workload, not the maximum throughput of a saturated query benchmark.”
- The paper reports traceability rather than factual correctness.
  - Evidence: [b00200-4da23964bc] “Plasmod provides traceable evidence for retrieved information without guaranteeing its factual correctness.”
- The supplied blocks refer repeatedly to supplementary sections for complete schema, configurations, workload construction, procedures, and ablation results, but those supplementary blocks are not supplied.
  - Evidence: [b00047-12f5a6ab5d] “Supplementary Section provides the complete schema, field definitions, materialization mappings, and invariants.”; [b00184-2a11fb957f] “Complete results appear in Supplementary Section .”

## Reproducibility

**Status:** partial

Partial reproducibility is supported by the stated open-source availability and reported experimental structure, but the supplied blocks do not contain enough configuration and procedural detail to independently reproduce the full evaluation.

**Available artifacts**

- The paper states that the project is open-sourced at https://github.com/CodeSoul-co/Plasmod.
- The supplied document includes named datasets, baselines, metrics, tables, workloads, and ablation categories.

**Missing pieces**

- Exact implementation revision and dependency environment.
- Complete benchmark configurations and parameter sweeps beyond the reported settings.
- Detailed construction of normalized framework-execution workloads.
- Supplementary schema, engine decomposition, scan procedure, and complete ablation measurements.
- Variance, repetitions, hardware, deployment topology, and statistical uncertainty for the main comparisons.

## AIDB assessment

- Novelty: High at the systems-abstraction level: the paper unifies causal event history, typed canonical state, maintained retrieval projections, evidence construction, governance, and visibility in one agent-native database model.
- Usefulness: Potentially high for AIDB because the design directly addresses evidence provenance, versioned state, access scope, and freshness—concerns that matter when retrieved information must be auditable.
- Confidence: medium
- Recommended action: read
- Rationale: The architecture is clearly specified and the evaluation contains meaningful controlled comparisons, especially for retrieval throughput, ingestion, freshness, visibility, and dynamic state. Confidence is limited by non-recall-matched retrieval comparisons, Plasmod-only workloads for some object types, missing supplementary details, and the absence of factuality evaluation.

## Uncertainties

- **Whether the retrieval gains persist under recall-matched, latency-constrained comparisons across all index families.** — The strongest retrieval claims may depend on selected operating points rather than an equivalent quality target.
  - Evidence: [b00154-18ab29fd81] “rather than strictly recall-matched comparisons.”
- **How representative the normalized framework-execution records are of real long-running multi-agent workloads.** — Generalization from synthetic or framework-derived records to production execution patterns is not established by the supplied blocks.
  - Evidence: [b00151-2b17473d47] “Agent-native workloads use normalized framework-execution records”
- **Whether visibility semantics provide enforceable freshness bounds under wider concurrency and distributed deployment.** — The paper states that latency alone does not establish a staleness bound and identifies distributed deployment as future work.
  - Evidence: [b00173-c22b1185cb] “latency alone does not establish a staleness bound.”; [b00200-4da23964bc] “Future work will extend Plasmod toward a cloud-native agent database”
- **How evidence construction affects end-to-end agent task quality, not only evidence structure and retrieval-system metrics.** — The supplied evaluation does not report downstream task accuracy, factuality, or human assessment of evidence usefulness.
  - Evidence: [b00200-4da23964bc] “without guaranteeing its factual correctness.”

## Open questions

- What are the exact hardware, software, concurrency, and deployment settings for each experiment?
- How do all systems compare at matched recall, matched tail latency, and matched memory budgets?
- What are the measured costs of evidence assembly, graph expansion, governance checks, and hydration separately?
- How does Plasmod behave under distributed failures, cross-tenant workloads, concurrent policy changes, and projection backlog?
- Does evidence-bearing retrieval improve downstream agent decisions, task completion, or factuality?
- What quantitative results support each ablation beyond the qualitative descriptions supplied here?

## Proposed AIDB experiments

- **Hypothesis:** At matched Recall@10, Plasmod maintains a throughput and tail-latency advantage over Systems A–D across NFCorpus and DEEP-10M.
  - Baseline: Systems A–D using the same dataset, hardware, batch sizes, recall targets, and memory budget.
  - Primary metric: Batch QPS and p95 latency at fixed Recall@10 targets.
  - Stop condition: Stop if Plasmod does not outperform the strongest baseline on both batch QPS and p95 latency at two or more matched recall targets.
- **Hypothesis:** Canonical hydration and evidence assembly improve provenance completeness without unacceptable end-to-end query overhead.
  - Baseline: Vector-only retrieval and retrieval plus hydration without evidence assembly.
  - Primary metric: Evidence completeness rate, provenance-link coverage, and p95 end-to-end query latency.
  - Stop condition: Stop if evidence completeness does not improve over vector-only retrieval or if p95 latency exceeds the baseline by a predefined operational budget.
- **Hypothesis:** Explicit visibility modes preserve correctness under concurrent mixed writes better than System-D Best-effort behavior.
  - Baseline: System-D Best-effort and Plasmod Strict, Bounded Staleness, and Eventual modes under identical concurrent write/query workloads.
  - Primary metric: Freshness violation rate, W2V p95, visibility-lag p95, and query accuracy for latest state.
  - Stop condition: Stop if any Plasmod mode cannot maintain the specified freshness target without a statistically significant accuracy regression.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:13.805809+00:00`
- Document SHA-256: `797c1e4740dbda7764f612edb7a40b94b5f8530bc24a5a6b56246f2794116eea`
- Metadata SHA-256: `e61f34f0a532e32250ebb55ea324a46f72f83cb1e3978e1c9253659ffbf2f4d1`
- Blocks: 283
- Deterministic repair attempts: 0
