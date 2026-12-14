# CATCH: Counterfactual Assessment of Trajectory Context Handling for Long-Horizon Agents

## Executive summary

CATCH introduces an access-aware benchmark for long-horizon context management. Its paired counterfactual design requires both variants to recover different multi-event states and actions after the route commits before the probe is known. Across fourteen routes, pre-probe artifacts score 0–26.3% PCS on Source-native, while post-probe raw-history retrieval scores 81.3–98.8%. On Fresh Semantic-Hard, lexical and dense retrieval fall to 13.8–21.3%, whereas a single generated-query route reaches 86.3%. Structured routes often recover state without selecting the correct action. The benchmark provides useful failure localization, but comparisons across access envelopes and splits are descriptive, and full reruns are limited by an unlocked backend.

## Problem

**Statement.** Long-horizon agents must decide what to retain before knowing which future evidence will matter. CATCH studies whether a committed context-management route preserves the distributed causal state required for a later action, while separating state availability, readout, and state-to-action errors.

**Why it matters.** Final-task scores can conflate missing state, failed probe-time retrieval, malformed or terminated chains, and incorrect application of the decision rule. CATCH makes these stages separately inspectable through counterfactual pairs, typed state outputs, and frozen artifacts.

**Scope.** The formal study evaluates fourteen routes on Source-native and Fresh Semantic-Hard splits, with counterfactual trajectories spanning eight relation families and 32K–128K horizons. The main comparison uses a shared executor, a 16K executor-visible ceiling, and the Terra backend.

## Method

Each route commits an artifact or storage state before a late-bound probe is revealed. A paired item changes one necessary causal member while preserving the background and probe, so the two variants require different states and actions. Paired compositional success credits a route only when both variants are correct.

### Key components

- Controller-private minimal evidence sets contain two to four distant events; complete sets are sufficient and singleton or leave-one-out sets are intended to be insufficient.
- The route contract specifies probe visibility, retained storage, commitment timing, authorized readout, and final artifact or readout limits.
- A common executor returns a typed state, an action or abstention, and a rationale; invalid, terminal, exhausted-retry, and disallowed outcomes remain in the denominator.
- Failure localization audits chain termination, evidence/readout, state recovery, and state-to-action mapping.
- Fresh applies deterministic aliases, indirect implications, cross-event lexical bridges, and tentative distractors before route execution.

### Assumptions

- The controller-defined evidence sets and deterministic state/action rules are valid representations of the intended task.
- The shared executor and fixed output schema provide a comparable downstream contract within the reported route evaluations.
- Within-envelope paired comparisons are more interpretable than cross-envelope rankings because access privileges differ.
- Frozen outputs support exact rescoring, but rerunning model generation is not assumed to be byte-identical.

## Main claims

- **CATCH measures actionable state preservation rather than isolated fact recall or token retention.**
  - Evidence: [b00010-4e04a9ab42] “CATCH organizes context-management failures into three stages: whether the required state remains available after commitment, whether the route can read it out once the probe arrives, and whether the recovered state supports the correct action.”
- **The paired intervention reduces credit for invariant answers that ignore the changed causal member.**
  - Evidence: [b00031-04f2740d03] “Because the gold state and action change, an invariant response cannot earn pair credit even when one side happens to match a frequent action.”
- **The benchmark explicitly evaluates access contracts rather than treating heterogeneous routes as an unqualified leaderboard.**
  - Evidence: [b00045-c4adbe59f1] “These tracks share the downstream executor and final context ceiling, but not retained storage or upstream resources.”; [b00059-ca84ac2250] “we do not attribute them to any single design factor such as commitment timing or semantic hardening.”
- **Fresh is a readout stress test, but its split contrast is not a causal estimate of semantic hardening.**
  - Evidence: [b00151-6ec4495824] “Their difference is therefore a descriptive contrast, not an estimate of the causal effect of semantic hardening.”

## Results

- **Availability is strongly conditioned on access timing. On Source-native, post-probe raw-history routes achieve 81.3–98.8% PCS, pre-probe artifacts achieve 0–26.3%, and hybrid routes achieve 21.3–52.5%.**
  - Context: This is the paper’s main access-envelope comparison; it is descriptive because the routes have different retained storage, probe visibility, and upstream resources.
  - Evidence: [b00071-a4151a5a83] “On source-native, Table 3 and Figure 2 show post-probe raw-history routes at 81.3–98.8% PCS, pre-probe artifacts at 0–26.3%, and hybrid readouts at 21.3–52.5%.”
- **Fresh Semantic-Hard exposes a semantic readout bottleneck: lexical retrieval reaches 13.8% PCS, BGE-M3 reaches 21.3%, and Terra single-query reaches 86.3%.**
  - Context: The result supports a route-level readout distinction, but the single-query score includes query generation, parsing, and planner–executor reliability.
  - Evidence: [b00073-167a7be730] “Lexical retrieval and BGE-M3 reach 13.8% and 21.3% PCS, whereas Terra single-query reaches 86.3%;”; [b00083-8fe3fa980f] “Its score therefore includes planning, parsing, and provider reliability as well as evidence selection.”
- **Multi-hop readout reliability is a consequential negative result. Terra multi-hop terminates 149/320 chains and has 53.4% structural validity; the shared event index with lexical readout abstains on all 160 Fresh pairs, while multi-hop completes 22 joint pairs (13.8%).**
  - Context: These observations indicate that access to an index does not guarantee a successful semantic readout chain.
  - Evidence: [b00073-167a7be730] “Terra multi-hop terminates 149/320 chains and has 53.4% structural validity”; [b00073-167a7be730] “the lexical readout abstains on all 160 pairs while multi-hop recovers 70 state pairs and completes 22 joint pairs (13.8%).”
- **Correct state does not guarantee correct action. On Fresh, structured state recovers 73/160 state pairs but completes 22 joint pairs; event-index multi-hop moves from 70 to 22, and Mem0 from 48 to 5.**
  - Context: The gap is attributed to state-to-action mapping errors or loss/misapplication of the trajectory-embedded decision table.
  - Evidence: [b00075-a46afc94b0] “On Fresh, structured state recovers 73/160 state pairs but completes 22 joint pairs; event-index multi-hop moves from 70 to 22, and Mem0 from 48 to 5.”; [b00075-a46afc94b0] “These errors may reflect loss or misapplication of the trajectory-embedded decision table.”
- **For identity-preserving lexical routes, complete evidence supports 391/397 pairs (98.5%), whereas incomplete evidence supports 0/83; six complete-evidence misses remain downstream execution errors.**
  - Context: This is a useful diagnostic separation between missing causal evidence and downstream execution, but it does not extend directly to abstractive summaries or generated-query chains.
  - Evidence: [b00078-b5e8631e22] “complete artifacts support 391/397 pairs (98.5%), whereas incomplete artifacts support 0/83”; [b00078-b5e8631e22] “The six misses despite complete evidence expose downstream execution errors”

## Experimental evaluation

### Datasets

- Source-native: 160 pairs and 320 variants per split, rendered from 222 previously unused natural agent-trajectory records.
  - Evidence: [b00035-a5700336d7] “The grid contains 160 pairs (320 variants) per split”; [b00038-3c9dccf41c] “The source-native split is rendered from 222 previously unused natural agent-trajectory records”
- Fresh Semantic-Hard: 160 pairs and 320 variants, using 95 records from six other source files with deterministic semantic transformations and no record overlap.
  - Evidence: [b00038-3c9dccf41c] “Fresh uses 95 records from six other source files”; [b00161-6cb2f82cd9] “Pairs / variants 160 / 320 160 / 320”; [b00161-6cb2f82cd9] “Record overlap across splits 0”
- The shared grid covers eight relation families, evidence arities two through four, and 32K, 64K, and 128K horizons.
  - Evidence: [b00160-ffec282d64] “Each split crosses eight relation families, evidence arities two through four, and 32K, 64K, and 128K horizons.”

### Baselines

- Pre-probe active-context routes: sliding window, rolling summary, mission-aware summary, ACON rolling compression, structured causal state, and LLMLingua-2 compression.
  - Evidence: [b00047-d30b93dd60] “Sliding window 16K; rolling summary; mission-aware summary; ACON rolling compression (Kang et al. 2026); structured causal state; LLMLingua-2 compression”
- Post-probe raw-history baselines: BM25, lexical retrieval, Terra single-query, Terra multi-hop, and BGE-M3 dense retrieval.
  - Evidence: [b00047-d30b93dd60] “BM25 (Robertson and Zaragoza 2009); lexical retrieval; Terra single-query; Terra multi-hop; BGE-M3 dense retrieval (Chen et al. 2024)”
- Hybrid baselines: event index plus lexical readout, event index plus multi-hop readout, and Mem0 OSS.
  - Evidence: [b00047-d30b93dd60] “Event index + lexical; event index + multi-hop; Mem0 OSS (Chhikara et al. 2025)”

### Metrics

- Primary metric: paired compositional success, the mean pair-level score requiring correct state and action on both variants.
  - Evidence: [b00053-0cba8a34f8] “The primary score is its mean over 160 pairs.”; [b00068-870ace9294] “PCS requires correct state and action on both variants.”
- Diagnostics include state-only and action-only pair success, abstention, structural validity, and state-to-action mapping errors.
  - Evidence: [b00053-0cba8a34f8] “State-only and action-only pair success, abstention, structural validity, and state-to-action mapping errors are diagnostics.”
- Uncertainty intervals are 95% percentile bootstrap intervals using 10,000 resamples clustered by 56 source cores under a fixed seed.
  - Evidence: [b00061-c81710f64c] “We report 95% percentile intervals from 10,000 bootstrap resamples clustered by 56 source cores under a fixed seed.”

### Ablations

- Fresh applies deterministic aliases, indirect state implications, lexical bridges, and tentative distractors; the reported mean probe-term recall changes from 1.0 before transformation to 0.00625 afterward.
  - Evidence: [b00169-74acc12f61] “The mean is 1.0 before the Fresh transformation and 0.00625 after it.”
- Complete-evidence, full-context, single-member, leave-one-out, rule-only, and rule-removed controls test sufficiency, necessity, and rule dependence.
  - Evidence: [b00079-3275d4805f] “Complete minimal evidence and full context yield 319/320 and 318/320 correct variants, while all 956 leave-one-out and 956 single-member controls abstain.”; [b00079-3275d4805f] “Rule-only and rule-removed controls produce the required abstention on 317/320 and 320/320 variants”
- A zero-call leave-one-source-file-out sensitivity analysis tests whether the Fresh readout advantage depends on one source file.
  - Evidence: [b00189-ff2d39b363] “we remove every pair whose core uses each Fresh source file in turn.”

### Negative results

- Pre-probe active-context routes have very low Source-native PCS, including 0.0 for the sliding-window route and 0.0 for LLMLingua-2 compression.
  - Evidence: [b00067-6d782fe9e7] “Sliding window 16K 0.0 0.0”; [b00067-6d782fe9e7] “LLMLingua-2 compression 1.9 0.0”
- Mission-aware summary falls to 5.6% PCS on Fresh with 86.3% abstention.
  - Evidence: [b00073-167a7be730] “Mission-aware summary instead falls to 5.6% with 86.3% abstention.”
- On bounded tool-use tasks, summary policy gains are inconsistent: it improves WebShop for Terra but loses goals for Sol and DS-Flash.
  - Evidence: [b00149-e885f0da2f] “On WebShop, it gained three goals with Terra and lost one with Sol and three with DS-Flash.”


## Limitations

- Cross-envelope route comparisons are not causal because routes differ in probe visibility, storage, commitment timing, indexing, upstream calls, and model resources.
  - Evidence: [b00174-4b1f189642] “The tracks are capability envelopes, not a shared-resource leaderboard: probe visibility, retained storage, index construction, and upstream model calls differ by design.”
- Native–Fresh differences are unpaired descriptive contrasts because the source cores and collection times differ.
  - Evidence: [b00082-2f9940d51b] “Their source cores and collection times differ, so the gap is descriptive.”
- The main results are conditional on one dynamic Terra backend, one 16K executor ceiling, eight controller-defined families, six source files, and action outputs without live side effects.
  - Evidence: [b00082-2f9940d51b] “The fourteen-route comparison uses one dynamic Terra backend, a 16K executor ceiling, eight controller-defined families, six source files, and actions without live side effects.”
- The benchmark does not test privacy, deletion, authorization, provenance expiry, governance preservation under compaction, interactive recovery, or live side effects.
  - Evidence: [b00084-5b96623a37] “CATCH does not test whether retained state should remain available: privacy, deletion, authorization, provenance expiry, preservation of governance constraints under compaction”
- Generated-query and abstractive-memory routes cannot be fully audited for internal evidence loss from surface artifacts alone.
  - Evidence: [b00055-72f6af6ab2] “for abstractive summaries, structured stores, and generated-query chains, surface absence is not equivalent to state loss”

## Reproducibility

**Status:** partial

Exact rescoring of a frozen run appears feasible if the released receipts and predictions are available, but full rerun reproducibility is weak because the backend is not locked and seed 42 is only best-effort across versions.

**Available artifacts**

- Protocol contracts, data hashes, route authorizations, append-only raw outputs, score receipts, aggregate releases, reference states/actions, per-variant predictions, and scoring contracts are described as frozen artifacts.
- The paper states that the code is available at the supplied repository URL.

**Missing pieces**

- A locked public Terra model snapshot is unavailable.
- Original request and response traces are additionally required to reconstruct every intermediate model exchange.
- Public trajectory files redact credential-like strings, so public-file generations are not identical to the original frozen inputs.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines late-bound access contracts, paired single-member counterfactuals, typed state/action scoring, and staged failure localization into one benchmark.
- Usefulness: High for evaluating long-horizon memory and context-management systems when the review question concerns whether retained information remains actionable. The explicit access envelopes and state/action decomposition make failure modes more interpretable than final-task success alone.
- Confidence: medium
- Recommended action: adopt
- Rationale: The construct has strong internal controls, shared executor contracts, complete-evidence diagnostics, and explicit denominator handling. Confidence is moderated by descriptive cross-track comparisons, one dynamic backend, limited source-file blocks for sensitivity analysis, and partial full-rerun reproducibility.

## Uncertainties

- **How much of Terra single-query’s Fresh advantage comes from query generation versus executor compatibility or planner–executor alignment?** — The end-to-end route score combines evidence selection, planning, parsing, provider reliability, and execution, so it does not isolate a single algorithmic capability.
  - Evidence: [b00083-8fe3fa980f] “This end-to-end definition matches deployed routes, but it does not isolate planner quality”
- **Whether Fresh and Source-native differ in intrinsic task difficulty beyond lexical hardening.** — The splits use disjoint source records and collection times, so cross-split score changes cannot be interpreted as a controlled treatment effect.
  - Evidence: [b00169-74acc12f61] “This statistic measures a construction property; it does not by itself prove that the two disjoint splits have equal difficulty.”
- **Why some state-correct/action-wrong cases occur when the rule table is present.** — This determines whether the bottleneck is rule salience, representation, executor reasoning, or another alignment issue.
  - Evidence: [b00143-fb1c12625c] “The executor input contained the original rule table in all 11 cases.”; [b00143-fb1c12625c] “This intervention also makes the rule more salient, so it cannot establish what information was absent from the original summary.”

## Open questions

- Can access envelopes be equalized enough to support causal comparisons between commitment policies?
- Do the observed state-to-action failures persist with independently trained or instruction-matched executors?
- How do privacy, deletion, authorization, provenance expiry, and governance constraints alter the definition of actionable memory?
- Can generated-query routes retain their Fresh advantage across locked model versions and broader source-file populations?

## Proposed AIDB experiments

- **Hypothesis:** After matching retained storage, upstream model-call budget, probe visibility, and final readout size, late-binding readout still improves PCS over pre-probe commitment for multi-event counterfactual tasks.
  - Baseline: The existing pre-probe active-context and post-probe raw-history routes, evaluated under a newly matched resource contract.
  - Primary metric: Paired compositional success on paired counterfactual items, with state-only and action-only success as secondary diagnostics.
  - Stop condition: Stop if the matched-contract PCS difference is not statistically distinguishable from zero across preregistered source cores, or if any route violates the matched access contract.
- **Hypothesis:** The Terra single-query advantage is primarily caused by semantic query generation rather than Terra-specific planner–executor alignment.
  - Baseline: Direct lexical retrieval, single-query retrieval with interchangeable query generators, and complete-evidence execution using the same executor.
  - Primary metric: Fresh PCS plus readout-chain completion rate, stratified by query generator and executor.
  - Stop condition: Stop if query-generator identity explains less variance than executor identity, or if the advantage disappears when request/response traces and model versions are locked.
- **Hypothesis:** Making the decision rule explicit and separately verifiable reduces state-correct/action-wrong errors in structured-memory routes.
  - Baseline: The current structured causal state, event-index multi-hop, and Mem0 routes with the existing executor input.
  - Primary metric: State-correct/action-correct pair success and single-variant mapping-error rate.
  - Stop condition: Stop if explicit rule verification does not reduce mapping errors relative to baseline or increases invalid/abstention outcomes enough to reduce PCS.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:19.961316+00:00`
- Document SHA-256: `f250b880f606f696290a3f08837f435e56db0e68382d0339da443935d0f15c0c`
- Metadata SHA-256: `ce064df9d2ddcd5782a98e7a77ed039e86452e97b563defe2310dd5386c41842`
- Blocks: 208
- Deterministic repair attempts: 0
