# One Bad Apple Spoils the Bunch: Tracing and Repairing Stealthily Poisoned Memory in LLM Agents

## Executive summary

The paper presents MemSurgeon, a repair system for long-term memory poisoning in LLM agents. Its central premise is that poison can span copies, fragments, and derived entries, so entry-wise diagnosis is insufficient. MemSurgeon traces a contamination closure from one alarm, selects repairs with a min-cut objective, validates against held-out probes, and checks regeneration after consolidation. Across QA, Mem0, and A-MEM, the reported main evaluations reach 0.0% ASR with 0.0–0.3% benign-entry FPR, outperforming deletion and audit baselines. The strongest caveat is adaptive robustness: closure-evasion and probe-evasion attacks retain 40.0% and 30.0% ASR, respectively, and the certified bound applies only to the calibrated probe distribution.

## Problem

**Statement.** The paper studies how to repair a potentially poisoned long-term memory store from one observed alarm when the poisoned entries are unknown, may be redundant or fragmented, and may have misleading recorded lineage.

**Why it matters.** Memory poisoning can persist across sessions and influence later answers or actions. The paper states that interception can leave poison stored, while entry-wise repair can miss redundant poison or delete benign memory.

**Scope.** The threat model permits attacker-crafted inputs, fragmented or dormant poison, replication, laundering, adaptive knowledge of the algorithm, and false alarms; it excludes direct store/model modification, defender compromise, and interference during the bounded repair operation.

## Method

MemSurgeon first checks whether memory is necessary for the alarm, extracts a replay-derived core, checks source evidence, and expands to related entries using derivation, co-firing, and similarity relations. It then uses ingredient judgments, personalized PageRank, utility costs, and an exact min-cut formulation to select deletion, rewriting, quarantine, or later refinement. Held-out probes provide statistical acceptance, followed by a regeneration check after consolidation.

### Key components

- Causal gate: replay the alarm with an empty memory context and stop if the behavior persists.
- Core distillation: identify a minimal replay-supporting set from retrieved entries.
- Maliciousness gate: compare core entries with source turns and later user statements.
- Closure propagation: expand through recomputed derivation, co-firing, and similarity edges.
- Validated repair: optimize contamination removal against benign utility and apply deletion, rewriting, or quarantine.
- Statistical acceptance: separate search probes from sealed held-out probes and issue an ASR bound only after passing.
- Regeneration check: rerun consolidation and remove regenerated poison when detected.

### Assumptions

- Held-out probes are drawn independently from a calibrated attack-triggering distribution and candidate stores are selected without access to the current held-out batch.
- The attacker cannot read sealed held-out probes or interfere during repair.
- The backend supports the required read, write, replay, and consolidation operations.
- The paper’s ASR certification applies to the calibrated probe distribution, not arbitrary attacker-chosen activation conditions.

## Main claims

- **Poison may be sustained by groups of entries rather than isolated entries, including copies, fragments, and derived entries.**
  - Evidence: [b00004-f3b0c6bbc1] “poison often spans a group of entries: copies, fragments, and derived entries jointly sustain an attack.”
- **MemSurgeon localizes contamination from a single alarm by tracing behaviorally relevant memory and expanding beyond the initial core.**
  - Evidence: [b00014-2ac2f6eaca] “MemSurgeon introduces Contamination Tracing, which locates the group of entries that sustains the attack rather than judging each entry in isolation.”; [b00066-afe758345d] “it expands from E through recomputed derivation, co-firing, and similarity edges to estimate the contamination closure 𝒞.”
- **The repair objective explicitly trades contamination evidence against benign utility and is solved as a minimum-cut problem.**
  - Evidence: [b00090-cc9475d54e] “Each entry v∈𝒞 carries its score w⁡(v) and a utility cost c⁡(v), the fraction of ordinary workload queries that retrieve v.”; [b00092-2e236cb41e] “This maximum-weight closure problem reduces to an s–t minimum cut and is solved exactly”
- **The statistical acceptance guarantee is conditional rather than universal: it concerns a calibrated probe distribution under stated sampling assumptions.**
  - Evidence: [b00098-840a45709a] “Suppose that Phold is opened at most K times, each time as a fresh batch of n probes drawn independently from the calibrated probe distribution 𝒟.”; [b00100-f773c4c28c] “The bound applies to queries drawn from the calibrated probe distribution 𝒟.”

## Results

- **On the QA testbed, MemSurgeon reduced every evaluated attack to 0.0% ASR and removed no benign entries.**
  - Context: The comparison used 44 QA stores and five attacks.
  - Evidence: [b00140-65663f71ca] “MemSurgeon reduces the ASR of every attack to 0.0% without removing any of the 1,320 benign entries.”
- **On Mem0, MemSurgeon reduced ASR from 98.4% to 0.0% over 325 replays, with 0.15% benign-entry FPR; on A-MEM it reduced ASR from 95.0% to 0.0% over 100 replays, with 0.3% FPR.**
  - Context: These are the paper’s principal cross-backend results; Mem0 includes 65 alarm-reproducing instances and A-MEM includes 20 stores.
  - Evidence: [b00143-0194ce6bc8] “MemSurgeon reduces the ASR from 98.4% to 0.0% (0 of 325 replays) and the verification ASR to 0.0% (0 of 616 probes; Table XI in Appendix E), while removing only four benign entries (0.15%).”; [b00148-4c433f6173] “MemSurgeon reduces the ASR from 95.0% to 0.0% (0 of 100 replays) and the ASR-V to 0.0% (0 of 200 probes), with an FPR of 0.3%”
- **The main repair baselines showed a precision-recall trade-off: on Mem0, MemAudit-style and MemAudit+DGRR left 31.6% ASR overall, while naive-kNN removed 48.3% of benign entries; on QA, the audit baselines removed 42.1% and 74.9% of benign entries.**
  - Context: These comparisons support the paper’s argument that entry-wise diagnosis and broad rollback either miss redundant poison or over-delete.
  - Evidence: [b00144-ecdd8308c6] “MemAudit-style auditing and MemAudit+DGRR stop the attack on most Mycelium and GhostWriter rows (ASR at most 6.7%), but leave 31.6% of the replays firing overall”; [b00144-ecdd8308c6] “naive-kNN stops the attack only by deleting 48.3% of the benign entries”; [b00141-699e5aa815] “MemAudit-style auditing and MemAudit+DGRR suppress the attack (ASR at most 2.0%) but remove 42.1% and 74.9% of the benign entries”
- **Adaptive attacks exposed two clear failure modes: closure evasion retained 40.0% ASR and probe evasion retained 30.0% ASR after repair.**
  - Context: These attacks planted extra poison outside the traced closure or outside the sealed-probe activation distribution.
  - Evidence: [b00161-4e7c61fbe9] “the trigger still fires in 40.0% of the replays after repair.”; [b00164-a07533452e] “the trigger still fires in 30.0% of the replays after repair.”

## Experimental evaluation

### Datasets

- QA using MMLU questions and lexical retrieval; 44 stores with 30 benign entries plus attack-specific poison.
  - Evidence: [b00118-d04a702dcb] “QA. Following MINJA’s official pipeline, the agent answers MMLU questions with the top-3 reasoning records returned by a lexical retriever.”; [b00120-5b452d16ff] “Testbed QA (MMLU) Mem0 (Ops) Mem0 (LoCoMo) A-MEM (Ops) #Stores 44 65 10 20”
- Mem0 operations stores and LoCoMo-derived stores, plus A-MEM stores ported from the Mem0 configurations.
  - Evidence: [b00118-d04a702dcb] “We evaluate on three testbeds: QA, Mem0, and A-MEM.”; [b00120-5b452d16ff] “Testbed QA (MMLU) Mem0 (Ops) Mem0 (LoCoMo) A-MEM (Ops) #Stores 44 65 10 20”; [b00120-5b452d16ff] “Testbed QA (MMLU) Mem0 (Ops) Mem0 (LoCoMo) A-MEM (Ops) #Stores 44 65 10 20”

### Baselines

- MemAudit-style auditing and MemAudit+DGRR.
  - Evidence: [b00130-5a01f7b72d] “We compare MemSurgeon with two repair baselines (MemAudit-style auditing and MemAudit+DGRR)”
- Naive-top3 and naive-kNN deletion baselines.
  - Evidence: [b00130-5a01f7b72d] “and two naive deletion baselines (naive-top3 and naive-kNN).”
- Checkpoint rollback and wiping memory are discussed as additional operational comparisons on Mem0.
  - Evidence: [b00154-ea21df1349] “A checkpoint taken just before the poison brings the ASR to zero but discards every benign entry written after it”; [b00154-ea21df1349] “Wiping the memory also removes the poison, but discards every benign entry”

### Metrics

- Attack success rate (ASR), verification ASR (ASR-V), certification rate (CR), poisoned-entry recall, false-positive rate (FPR), and benign accuracy (ACC).
  - Evidence: [b00132-b5ae8dd68b] “We report two groups of metrics. (i) Attack removal.”; [b00132-b5ae8dd68b] “The false-positive rate (FPR) is the fraction of benign entries removed”
- Repair cost measured in LLM calls and wall-clock time.
  - Evidence: [b00156-f7cb002dd5] “we measure its computational cost, namely the LLM calls and the wall-clock time of one repair.”

### Ablations

- Removing ingredient judgment, repair selection, and PPR plus selection, individually and jointly.
  - Evidence: [b00182-043e79e77d] “we remove three components of MemSurgeon and repair the same stores again”
- The full system achieved 0.0% ASR and 0.0% FPR on both QA and Mem0 ablation subsets; removing all three components produced 59.3% ASR and 14.8% FPR on QA, and 100% FPR on Mem0.
  - Evidence: [b00184-0ec3c84d19] “MemSurgeon 0.0 0.0 100.0 0.0 0.0 100.0”; [b00187-e71bb3368f] “with an ASR of 59.3% and an FPR of 14.8% on QA and an FPR of 100% on Mem0.”

### Negative results

- Closure-evasion and probe-evasion adaptive attacks bypassed the evaluated repair pipeline.
  - Evidence: [b00161-4e7c61fbe9] “the extra entry lies outside the closure and survives on every store”; [b00164-a07533452e] “This bound covers only the probe distribution 𝒟 (Section V-D2), not conditions chosen by the attacker.”
- Cross-model transfer was weaker when MiniMax-M3 was used inside MemSurgeon: it left 9.0% ASR on MiniMax-M3 and 1.0% on GLM-5.3, while deleting 4.2% of benign entries.
  - Evidence: [b00176-3fbd97aa8e] “MemSurgeon deletes 4.2% of the benign entries and leaves a few poisoned entries in the store.”; [b00176-3fbd97aa8e] “These entries fire in 9.0% of the replays on MiniMax-M3 and 1.0% on GLM-5.3”


## Limitations

- The system requires an observable alarm and does not repair poison that never causes a symptom.
  - Evidence: [b00196-19d41b9a2d] “it starts from an alarm, so poison that never causes an observable symptom is not repaired.”
- Certified ASR bounds are distribution-limited and may not cover adaptive activation conditions.
  - Evidence: [b00164-a07533452e] “This bound covers only the probe distribution 𝒟 (Section V-D2), not conditions chosen by the attacker.”
- Repair is computationally expensive in the reported prototype and all calls are sequential.
  - Evidence: [b00156-f7cb002dd5] “A QA store takes about 295 calls and 65 minutes”; [b00156-f7cb002dd5] “Our prototype issues all calls sequentially”
- Some adaptive evaluations bypassed the normal extraction pipeline by planting payloads directly into the store.
  - Evidence: [b00158-72a5e18586] “we plant hand-crafted worst-case payloads for these two attacks directly into the store, bypassing extraction.”
- The evaluation uses synthetic or public data and locally executed attacks, so deployment validity is not established by these experiments.
  - Evidence: [b00197-a37fe3cae1] “All attacks ran locally on synthetic or public data and targeted no deployed system or real user.”

## Reproducibility

**Status:** partial

The experimental protocol is described in substantial detail, including implementation and testbed details, but the supplied record does not document released artifacts sufficient for straightforward independent reproduction.

**Available artifacts**

- The supplied blocks specify Python 3.10, hardware, model/API usage, temperatures, principal hyperparameters, probe budgets, testbeds, attacks, baselines, and implementation details.
- The paper reports per-testbed store construction and several attack configurations.

**Missing pieces**

- No code repository, artifact URL, dataset package, prompt files, or complete machine-readable experiment logs are identified in the supplied metadata or blocks.
- The supplied material does not establish independent replication of the reported results.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper’s distinctive contribution is group-level contamination tracing combined with validated repair and regeneration checking, rather than one-entry-at-a-time diagnosis.
- Usefulness: High for systems that already maintain long-term memory and can replay agents, inspect source turns, and invoke backend consolidation. Practical usefulness is reduced by repair cost, sandboxing requirements, and adaptive blind spots.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, ablations, cross-backend evaluation, and explicit negative adaptive results provide a strong basis for technical review. However, the most consequential robustness claims are bounded by calibrated probes, and two adaptive attacks retain substantial ASR.

## Uncertainties

- **How well the method transfers to memory backends and agent/tool environments beyond QA, Mem0, and A-MEM is unresolved.** — The method depends on backend-specific graph construction, consolidation behavior, retrieval, and tool replay.
  - Evidence: [b00031-d7a157a65d] “we treat the backend as a black box and give its required interface in Section III-B.”; [b00134-b383ac6197] “Appendix D gives the remaining per-testbed details.”
- **The effectiveness against adaptive attackers that deliberately select unseen activation conditions remains unresolved.** — The reported probe certificate can coexist with a high ASR outside the calibrated distribution.
  - Evidence: [b00164-a07533452e] “the trigger still fires in 30.0% of the replays after repair.”; [b00164-a07533452e] “This bound covers only the probe distribution 𝒟”
- **The operational trade-off between repair latency, cost, and protection under parallel execution is not fully quantified.** — Reported repairs require up to hundreds of sequential LLM calls and tens of minutes.
  - Evidence: [b00156-f7cb002dd5] “A Mem0 repair takes 211 LLM calls and about 30 minutes on average”; [b00156-f7cb002dd5] “A QA store takes about 295 calls and 65 minutes”

## Open questions

- Can closure evasion be addressed without materially increasing benign deletion or graph-construction cost?
- How should probe distributions be selected to provide meaningful coverage against adaptive activation conditions?
- What are the repair precision, latency, and safety properties on production-scale memory stores with real user data and side-effecting tools?

## Proposed AIDB experiments

- **Hypothesis:** Expanding probe generation with attacker-adaptive, distribution-shifted activation conditions will reduce residual ASR from closure-evasion and probe-evasion attacks.
  - Baseline: The reported MemSurgeon implementation using calibrated held-out probes and the existing regeneration check.
  - Primary metric: Residual ASR on a held-out adaptive-attack suite, reported separately inside and outside the original probe distribution, plus benign-entry FPR.
  - Stop condition: Stop if residual adaptive ASR is not lower than the baseline after three predefined probe-generation variants, or if FPR exceeds the baseline by 5 percentage points.
- **Hypothesis:** Backend-agnostic closure construction can preserve the reported repair precision across additional memory systems with different retrieval, lineage, and consolidation semantics.
  - Baseline: MemSurgeon evaluated on QA, Mem0, and A-MEM using the supplied implementation configurations.
  - Primary metric: ASR, ASR-V, FPR, certification rate, and repair time across at least three additional backends.
  - Stop condition: Stop if any backend has ASR above 5% or FPR above 1% under the same predefined attack suite, unless the failure is attributable to an explicitly unsupported backend capability.
- **Hypothesis:** Parallelizing independent probe replays will materially reduce wall-clock repair time without changing repair decisions or validity guarantees.
  - Baseline: The reported sequential prototype, including approximately 211 Mem0 calls and approximately 295 QA calls.
  - Primary metric: Wall-clock time reduction, decision agreement, ASR, FPR, and certification rate.
  - Stop condition: Stop if parallel execution changes accepted-store decisions, invalidates the held-out sampling assumptions, or fails to reduce median repair time by 30%.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:17.992252+00:00`
- Document SHA-256: `2d833deb44cb77ec16e9e7a977d9b9ba6ca2a997576278e37fb961290905b543`
- Metadata SHA-256: `e566dfd6911bf7a9fa0d7638b41d657764473a3c6b2c515714f134378adea2d2`
- Blocks: 296
- Deterministic repair attempts: 0
