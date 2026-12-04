# When Nothing Announces the Change: Derivation-Certificate Memory under Silent Environment Drift

## Executive summary

This paper studies silent environment drift: databases and APIs change between agent episodes without changelogs, version signals, or user corrections. It introduces StaleWorld, a paired AppWorld benchmark, and Derivation-Certificate Memory (DCM), which verifies the live premises supporting a remembered answer or action target. Retrieval collapses after drift, while DCM-Core sharply reduces stale reuse and wrong-target actions at lower cost than memoryless re-solving. DCM-Repair further improves recovery through premise diffs and verified trajectory replay; DCM-Auto generalizes to unseen templates. The evidence is broad and includes noise, global drift, poisoning, semantic-pool, stochastic, seed, and architecture tests. Main validity threats are simulated APIs, limited model coverage, proxy baselines, and bounded soundness for compact certificates.

## Problem

**Statement.** The paper addresses agents that reuse memories after external application state changes silently. The central failure is not inaccurate historical memory or poor retrieval, but treating a semantically matching note as currently valid without checking its supporting environmental premises.

**Why it matters.** The risk is asymmetric: stale answers may be outdated, whereas stale action targets can cause irreversible external side effects. The paper therefore frames memory maintenance as a cost-sensitive decision among trusting, verifying, and re-solving.

**Scope.** The study covers executable multi-application tasks, answer and action targets, local and global drift, answer-preserving noise, adversarial rank jumps, memory poisoning, shared semantic pools, stochastic shocks, multiple seeds, and two Qwen model architectures. It does not establish production performance on live enterprise APIs.

## Method

The method stores a query, answer or action target, optional verified trajectory, and executable read-only premise certificates. At read time, a derivation guard checks internal consistency, then live probes test whether the stored premises still hold. Failed checks trigger abstention or, in DCM-Repair, premise-difference-guided revision.

### Key components

- StaleWorld uses paired stable and drift arms with audited current-world gold and per-task difference-in-differences.
- DCM-Core uses minimal operator certificates for boundaries, joins, targets, and document contents, plus a read-time derivation guard.
- DCM-Auto synthesizes read-only verifiers from unused solve budget, validates them in a four-layer sandbox, and abstains when checks fail.
- DCM-Repair exposes structured live premise differences and replays verified action trajectories only when surface anchors and action modalities align.
- The cost model compares verification, certificate construction, model calls, tokens, and environment interactions against re-solving.

### Assumptions

- The relevant answer or action target can be supported by a sufficiently compact set of read-only environmental premises.
- Read-only probes are safe and their cost can be compared with the cost of re-solving.
- The paired stable and drift arms differ through the specified out-of-band mutation while task, prompt structure, model, and budget remain matched.
- Compact k-horizon certificates are only assumed sound within their stated bounded-perturbation family; arbitrary rank jumps require complement scans.
- The benchmark’s current-world evaluators correctly represent post-mutation task success.

## Main claims

- **Silent drift defeats maintenance mechanisms that depend on incoming evidence or explicit drift events; read-time probing is required when the external mutation is not ingested into memory.**
  - Evidence: [b00008-9a975a9811] “Under silent environment drift, write-time invalidation never fires because no write arrives”
- **DCM treats stored notes as warranted beliefs whose reuse depends on live premise validity rather than timeless answers.**
  - Evidence: [b00012-d74a370061] “a memory note is reusable only while the minimal environmental premises that warranted its answer or action target still hold in the live world”
- **The proposed design explicitly trades certificate soundness and probe cost against re-solving cost.**
  - Evidence: [b00025-667644ca7b] “DCM certifies the minimal derivation premises of a specific answer or action target, prices verification against re-solving”
- **The paper distinguishes exact certificates, bounded k-horizon certificates, and a derivation guard against poisoned or self-contradictory notes.**
  - Evidence: [b00049-f669578c6c] “Exact Dependency Certificates (𝒟all): C captures the complete sufficient input projection of g”; [b00051-55418db0d8] “reducing read-time verification to O⁡(k) API calls.”; [b00053-79c88cac67] “a read-time Derivation Guard G⁡(C,a)∈{0,1} checks pure logical entailment”

## Results

- **In the paired post-window comparison on covered tasks, retrieval achieved .834 in the stable arm versus .184 in the drift arm; DCM-Core achieved .807 versus .706.**
  - Context: Primary silent local drift comparison on 700 covered tasks.
  - Evidence: [b00131-05da5cb82e] “retrieval stable .747 .806 .786 .829 .837 .834”; [b00131-05da5cb82e] “retrieval drift .741 .805 .784 .147 .203 .184”; [b00131-05da5cb82e] “DCM-Core stable .704 .766 .746 .791 .814 .807”; [b00131-05da5cb82e] “DCM-Core drift .699 .764 .742 .657 .731 .706”
- **Retrieval submitted stale answers on 100.0% of eligible drifted episodes, while DCM-Core rejected 537/537 invalidated certificates and recorded 0/4,615 stale acceptances among verified cache hits.**
  - Context: Verification decision audit across answer episodes with established pre-drift memory.
  - Evidence: [b00137-c3b97559d8] “retrieval submits the outdated pre-drift answer 100.0% of the time (1,260/1,260)”; [b00137-c3b97559d8] “DCM-Core rejects 537/537 (100.0%) of invalidated certificates”; [b00137-c3b97559d8] “stale acceptance is strictly 0/4,615 (0.00%)”
- **On pure action tasks, retrieval produced 143 post-drift wrong-target actions, whereas DCM-Core produced 1, reducing the count by 143×.**
  - Context: The action-safety evaluation measures irreversible target mutations separately from completion accuracy.
  - Evidence: [b00140-78de99f56c] “Post-Drift (ep4--6) Wrong-Target Actions 1 (0.1%) 143 (16.8%) 1 (0.1%) 1 (0.1%)”; [b00142-4fa06b11e5] “DCM-Core slashes post-drift wrong-target actions by 143× (143→1)”
- **DCM-Core triggered 0/3,271 false suspensions under answer-preserving noise and maintained 0/822 wrong-target actions under coupled global drift.**
  - Context: Specificity and coupled-drift stress tests.
  - Evidence: [b00166-5a35a122a6] “DCM-Core triggers 0/3,271 (0.00%) false suspensions”; [b00161-f2461ed3a4] “records 0/822 (0.0%) wrong-target actions under global drift”
- **DCM-Repair achieved .723 post-drift accuracy in the policy comparison and .891 post/global accuracy in stochastic streams, exceeding the best TTL and reset policies at lower cost.**
  - Context: Head-to-head policy comparison and 10-episode stochastic multi-shock evaluation.
  - Evidence: [b00186-0437c7fdfb] “DCM-Repair Witness-Guided Repair + Action Replay .843 .723”; [b00213-96d639cafa] “DCM-Repair dominates every phase simultaneously—achieving .891 post/global accuracy (+77.1 pts over retrieval, +19.0 pts over the best TTL and reset)”; [b00212-65f1e6938a] “DCM-Repair .887 .937 (0.94) .891 .908 0 3.43 11.1s 58.9”

## Experimental evaluation

### Datasets

- StaleWorld contains 787 executable tasks and 3,608 runnable or materialized worlds across AppWorld applications, with Main, Transfer, and Held-Out splits.
  - Evidence: [b00066-e4c17b2e5e] “It comprises 787 logical tasks materialized into 3,608 runnable world directories”
- The benchmark includes paired stable/local-drift arms, answer-preserving noise, coupled global drift, template-disjoint transfer, and 29 unseen official templates.
  - Evidence: [b00010-f1d7ecb0b2] “paired stable and local-drift arms, two answer-preserving noise arms, a coupled global-drift arm, 200 template-disjoint transfer tasks, and 87 free-form held-out tasks across 29 unseen official templates”
- The evaluation reports 149,400 evaluated episodes and zero infrastructure errors.
  - Evidence: [b00016-edff8fcfea] “Across 149,400 evaluated episodes with zero infrastructure errors”

### Baselines

- Memoryless re-solving (no_memory).
  - Evidence: [b00060-b48c0c05f3] “Memoryless Re-Solving (no_memory) pays Csolve every episode regardless of stability.”
- Semantic retrieval, version-pinned retrieval_frozen, latest-wins retrieval, reset, TTL policies, oracle_certificate, and DCM ablations.
  - Evidence: [b00186-0437c7fdfb] “Policy Mechanism Class Stable Post (ep4--6) Drift Post (ep4--6)”; [b00212-65f1e6938a] “Policy Pre Phase Succ Noise Succ (LLM Calls) Post/Global Drift Succ”

### Metrics

- Lifecycle and post-drift accuracy, paired task-level DiD, stale submissions, certificate rejection recall, stale acceptances, wrong-target actions, action success, cost per success, token-dollar cost, wall-clock latency, probe counts, LLM calls, and false suspensions.
  - Evidence: [b00123-434b5af0f6] “We track physical metrics—LLM calls, input/output tokens, environment API calls (api_calls), read-time probe calls (verify_calls)”; [b00044-7407d83f7c] “we strictly separate lifecycle phases—Cold Start (ep1), Pre-Drift Reuse (ep2--3), Drift Shock (ep4), and Post-Drift Recovery (ep5--6)”

### Ablations

- DCM-NoCert removes live verification; DCM-NoGate removes static worth gating; DCM-NoGuard removes the write-time completion guard while retaining read-time consistency checking.
  - Evidence: [b00173-5b3cf36394] “(1) DCM-NoCert removes pre-execution certificate verification”; [b00173-5b3cf36394] “(2) DCM-NoGate disables the static worth table”; [b00173-5b3cf36394] “(3) DCM-NoGuard disables the write-time completion guard”
- The paper also ablates interaction budgets, exact versus k-horizon verification, runtime versus static gating, semantic-pool collisions, and memory poisoning defenses.
  - Evidence: [b00168-23485d9ea1] “Table 9 evaluates 6 curated multi-hop tasks (4 certificate-bearing: 27e1026_1, 37a8675_1, 50e1ac9_1, 530b157_1; plus 2 high-fanin uncertified controls: 383cbac_1, fac291d_1) across tight (7/12), intermediate (10/15), and standard (15/20) [max_model_calls/max_interactions] budgets.”; [b00216-63daa3fde4] “injecting SQL mutations into items at rank >k so they leapfrog rank 1”

### Negative results

- k-horizon certificates detected 0/18 adversarial out-of-horizon deep jumps; exact complement scans detected 18/18.
  - Evidence: [b00218-a3e01e4657] “k-Horizon Boundary (k=3) 0/12 (0.0%) 0/6 (0.0%)”; [b00219-7e83f4cf5f] “Upgrading the verifier to an Exact Complement-Scan restores 18/18 (100.0%) detection”
- DCM-Core underperformed retrieval on stationary stable Covered-700 accuracy, and DCM-Core’s aggressive timeout wiping harmed action performance.
  - Evidence: [b00143-36a38ab205] “does DCM-Core trail retrieval slightly on stationary stable episodes (.807 vs. .834 on Covered-700) and post-drift action completion?”; [b00146-afd1d9bebb] “DCM-Core sets record=∅, discarding even valid certificates”
- On the smaller Sparse-MoE model, DCM-Repair underperformed DCM-Core under drift, which the paper attributes to sensitivity to juxtaposing outdated and live values.
  - Evidence: [b00237-adaacacc7b] “on drift (V=0) DCM-Core’s clean re-solve slightly outperforms DCM-Repair’s verbose diff block (.380 vs. .340)”


## Limitations

- The benchmark uses local SQLite/FastAPI microservices rather than production APIs; network jitter, rate limits, non-idempotent reads, and concurrent writers are not modeled.
  - Evidence: [b00241-c05d87a515] “real enterprise APIs introduce network jitter, rate limits, non-idempotent read side effects, and concurrent intra-episode writers not modeled here”
- Compact k-horizon certificates are not sound against arbitrary adversarial rank jumps, and DCM-Auto can miss secondary premises.
  - Evidence: [b00243-5481a1de68] “k-horizon boundary certificates are sound under bounded-rank perturbations (𝒟≤k) rather than arbitrary adversarial SQL edits”; [b00243-5481a1de68] “an under-constrained synthesized predicate can occasionally miss a secondary premise (3/48 held-out certificates at ep4)”
- The full benchmark sweep uses one dense Qwen model and seed, while multi-seed and cross-architecture checks use the smaller P0-100 benchmark.
  - Evidence: [b00249-9ce0ad0bb9] “full-787 sweeps use Qwen3.8-27B-FP8 at Seed 0, while multi-seed variance (Table 18) and cross-architecture validation on Sparse-MoE Qwen3.6-35B-A3B (Table 19) are conducted on the stratified 100-task P0-100 benchmark”
- Several prior systems are represented by policy proxies rather than reproduced end-to-end.
  - Evidence: [b00247-e20aea7a9e] “Our baselines (retrieval_frozen, reset, DCM-NoCert, DCM-NoGate) isolate the core algorithmic policies of version-pinned caching, outcome-triggered eviction, blind reuse, and unconditional live checking within an identical AppWorld harness, rather than reproducing external multi-agent orchestration codebases”

## Reproducibility

**Status:** partial

Reproduction is technically specified at the experimental-protocol level and includes frozen-data hashes, but artifact accessibility and end-to-end execution instructions are not established in the supplied document blocks.

**Available artifacts**

- The paper specifies hardware, inference engine, decoding settings, episode budgets, cost accounting, method identifiers, and frozen SHA-256 digests for benchmark files.
- The appendix provides a codebase mapping for StaleWorld, DCM-Core, DCM-Priced, DCM-Auto, DCM-Repair, and ablations.

**Missing pieces**

- The supplied blocks do not provide a repository URL, executable code, installation instructions, or a complete release manifest beyond file digests and CLI identifiers.
- The supplied blocks do not establish whether the benchmark, materialized worlds, model weights, and all evaluation scripts are publicly downloadable.

## AIDB assessment

- Novelty: High. The paper combines paired causal controls for silent database drift with premise-level live certificate verification, priced abstention, zero-prior verifier synthesis, and witness-guided action repair.
- Usefulness: High for systems that reuse memory while interacting with mutable external state, especially where wrong-target actions have irreversible consequences. The strongest practical evidence concerns stale-action reduction, noise specificity, and cost-aware reuse.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence is unusually broad and includes controlled comparisons, negative results, ablations, adversarial tests, stochastic shocks, semantic-pool evaluation, multi-seed variance, and cross-architecture validation. Confidence is moderated by simulated APIs, limited full-scale model coverage, proxy baselines, and incomplete artifact-access information.

## Uncertainties

- **How well certificate verification transfers to production APIs with concurrency, rate limits, latency, and non-idempotent reads.** — These factors could change both certificate reliability and the economic comparison with re-solving.
  - Evidence: [b00241-c05d87a515] “real enterprise APIs introduce network jitter, rate limits, non-idempotent read side effects, and concurrent intra-episode writers not modeled here”
- **Whether DCM-Auto’s synthesized predicates remain reliable on broader task families and more varied models.** — The method’s zero-prior advantage depends on safe abstention balancing incomplete premise coverage against usable certificate acceptance.
  - Evidence: [b00243-5481a1de68] “an under-constrained synthesized predicate can occasionally miss a secondary premise (3/48 held-out certificates at ep4)”
- **Whether the reported advantages persist against full implementations of external memory-maintenance systems rather than policy proxies.** — Proxy baselines may omit capabilities or failure modes of the original systems.
  - Evidence: [b00247-e20aea7a9e] “Our baselines (retrieval_frozen, reset, DCM-NoCert, DCM-NoGate) isolate the core algorithmic policies of version-pinned caching, outcome-triggered eviction, blind reuse, and unconditional live checking within an identical AppWorld harness, rather than reproducing external multi-agent orchestration codebases”
- **How sensitive DCM-Repair is to model scale and prompt presentation.** — The smaller Sparse-MoE result reverses the relative ordering of DCM-Core and DCM-Repair under drift.
  - Evidence: [b00237-adaacacc7b] “on drift (V=0) DCM-Core’s clean re-solve slightly outperforms DCM-Repair’s verbose diff block (.380 vs. .340)”

## Open questions

- Can certificates be generated and checked robustly when external APIs expose incomplete, paginated, eventually consistent, or permission-dependent views?
- What is the best adaptive policy for selecting exact scans, bounded certificates, or re-solving as dependency fan-in and volatility change online?
- Can DCM-Repair’s diagnostic format be calibrated for smaller or differently trained models without reducing recovery accuracy?
- How should certificate invalidation handle concurrent writers during the same action episode?
- What artifact release and independent replication protocol would verify the reported benchmark hashes and results?

## Proposed AIDB experiments

- **Hypothesis:** The DCM safety and cost advantages persist under production-like API conditions with latency, rate limits, eventual consistency, and concurrent writers.
  - Baseline: Memoryless re-solving, semantic retrieval, DCM-Core, and DCM-Repair under the same API workload and episode budgets.
  - Primary metric: Post-drift wrong-target action rate, paired DiD, and cost per successful episode.
  - Stop condition: Stop if DCM-Core or DCM-Repair exceeds memoryless re-solving on wrong-target action rate, or if its cost per success is higher without a statistically supported safety improvement.
- **Hypothesis:** Adaptive selection among k-horizon, exact complement-scan, and re-solving improves the soundness-cost frontier over a fixed certificate policy.
  - Baseline: Fixed k-horizon DCM-Core, exact complement-scan, and memoryless re-solving.
  - Primary metric: Detection recall under adversarial mutations, false-suspension rate under answer-preserving noise, and cost per success.
  - Stop condition: Stop if the adaptive policy fails to improve the Pareto frontier on at least one safety metric without worsening the other primary metrics.
- **Hypothesis:** A shorter, model-calibrated epistemic diagnostic preserves DCM-Repair’s recovery benefit on smaller models while avoiding its Sparse-MoE drift regression.
  - Baseline: Original DCM-Repair diagnostic, DCM-Core, and memoryless re-solving on the Sparse-MoE model.
  - Primary metric: Post-drift accuracy, action success, wrong-target actions, and cost per success.
  - Stop condition: Stop if the revised diagnostic does not exceed original DCM-Repair’s drift accuracy or increases wrong-target actions on any evaluated task family.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:34.332972+00:00`
- Document SHA-256: `9f90c3ed741e8b9a24b0f606238c817bae63143372bf663ffbc4366935719773`
- Metadata SHA-256: `6fd3139a4f1ff85c59d786e0af9fca2f59332c2f73a2db80bf7580691b30b34e`
- Blocks: 305
- Deterministic repair attempts: 0
