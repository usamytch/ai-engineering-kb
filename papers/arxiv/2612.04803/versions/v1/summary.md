# Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation

## Executive summary

This paper argues that client cancellation, remote reclamation, evaluation validity, and resource accounting are distinct observables. Its controlled OpenSandbox Docker probe varies identifier delivery and lifetime policy: normal and known-ID controls issue SDK deletion and reach absence at the first post-return check, whereas accepted creates cancelled before ID delivery retain containers beyond the tested horizon. Finite lifetimes eventually reclaim targets, while manual cleanup requires administration. The paper’s strongest contribution is an operation-level contract record tying ownership, acknowledgement, failure windows, postconditions, evidence, and accounting boundaries to engineering decisions. The findings are compelling for the tested backend and deterministic interruption point, but generalization is limited by one Docker implementation and host, right-censored manual retention, configured rather than measured capacity, and an untested reconciliation design.

## Problem

**Statement.** Software-agent harnesses must distinguish local caller termination from cleanup of accepted remote work, while also separating task validity, task outcome, lifecycle events, and resource cost. The paper frames this as a contract problem involving ownership, acknowledgement, failure windows, postconditions, and accounting boundaries.

**Why it matters.** Retained allocations can consume capacity for later tasks, and incomplete resets or changing dependencies can alter task starting conditions. A latency improvement can also coexist with higher reserved capacity, so acquisition speed alone is insufficient for cost or evaluation-quality decisions.

**Scope.** The paper combines an evidence-coded review of execution components and measurement cases with a controlled OpenSandbox Docker cancellation probe, a separate default-lifetime check, and a reporting checklist. Its native experiment addresses one backend, host, implementation, and deterministic post-acceptance cancellation boundary.

## Method

The authors define an operation-level execution contract C=(o,D,ω,α,F,Q), where the operation, state domain, owner or transfer rule, acknowledgement, considered failures, and required postcondition are recorded. They apply this record to execution-environment evidence, then experimentally isolate whether the SDK receives the created container identifier before cancellation. Reclamation is followed under finite and manual lifetimes, with a separate check of the SDK default lifetime.

### Key components

- A versioned contract record links state scope, lifecycle responsibility, acknowledgement, failure window, postcondition, evidence, configuration, and accounting boundary.
- The cancellation probe uses normal destroy, known-ID cancellation, and withheld-ID cancellation paths.
- The experiment uses an OpenSandbox Python SDK, lifecycle HTTP API, Docker backend, loopback response-gating proxy, ownership-scoped Docker perimeter, exact-target absence checks, and a sentinel container.
- Finite-lifetime and manual-lifetime policies are compared; native expiry and administrative removal are recorded separately.
- A six-field reporting checklist covers identity, state, contract, evidence, resources, and outcomes.
- The review distinguishes observed results, supported conclusions, and measurements needed for stronger decisions.

### Assumptions

- The cited supplied blocks are the complete evidence base for this analysis.
- The paper’s exact-target read-back is the relevant operational test for remote absence in the probe.
- The controlled path difference isolates identifier delivery at the stated interruption boundary; broader causal generalization is not assumed.
- The constructed resource ledgers and checklist examples are not treated as empirical experiments.

## Main claims

- **The paper’s central distinction is that cancellation completion does not establish reclamation of the remote allocation.**
  - Evidence: [b00006-e5b1e3bb3c] “The caller completed cancellation with CancelledError; the remote allocation remained.”; [b00042-5b75ec8414] “CancelledError establishes local termination; exact-resource read-back establishes remote absence.”
- **Identifier delivery determines whether the SDK can execute the tested deletion path, while lifetime policy determines subsequent reclamation.**
  - Evidence: [b00006-e5b1e3bb3c] “Identifier delivery determines the tested SDK cleanup path, and lifetime policy determines the subsequent reclamation path.”; [b00040-84a487ba94] “SDK deletion and backend expiry complete different cleanup obligations.”
- **The operation-level contract is intended to connect an engineering decision to the relevant state domain, owner, acknowledgement, failure window, postcondition, and evidence.**
  - Evidence: [b00020-0c4474e63c] “where o is the operation, D its state domain, ω the responsible owner or transfer rule, α its acknowledgement, F the failures considered, and Q the required postcondition.”; [b00007-e2bc3fafa5] “An operation-level contract record connects a specific question to its state domain, responsible component, acknowledgement, failure window, postcondition, and supporting evidence.”
- **The paper argues that evaluation cost must include retained and idle resources, and should be joined to valid outcomes rather than reported as acquisition latency alone.**
  - Evidence: [b00008-4c430c41a6] “evaluation cost additionally depends on the valid results delivered.”; [b00065-c045812853] “Choosing a pool for lower cost per valid evaluation requires lifecycle resource totals joined to valid completions”
- **The review method intentionally separates evidence types and records unresolved fields instead of treating all reported measurements as equivalent.**
  - Evidence: [b00094-e1e2aa86b1] “Specifications, inspected code or test definitions, source-author executions, our trials, and analytical projections remain distinct evidence types.”; [b00054-6e65f0c50c] “Unlisted domains remain unassessed.”

## Results

- **In the 18-trial main campaign, all normal and known-ID control cells issued SDK deletion and recorded no retention beyond the tested 30-second threshold, while withheld-ID cells issued no SDK deletion and recorded retention beyond that threshold.**
  - Context: This is the primary controlled comparison. The table reports three repetitions per path/lifetime cell; the result concerns the observed deletion and retention outcomes, not an unmeasured universal cleanup guarantee.
  - Evidence: [b00027-6c699216db] “Normal 60 s 3/3 0/3 SDK known-ID 60 s 3/3 0/3 SDK withheld-ID 60 s 0/3 3/3”; [b00028-7f05b81948] “Main campaign: 18 trials, three per cell. Counts record SDK deletion requests and target retention beyond 30 s after caller terminal return.”
- **All three finite-lifetime withheld-ID targets were later reclaimed by native expiry, with removal brackets of 58.42–58.89 seconds after cancellation return; the three manual-lifetime targets remained through the declared horizon and were then removed administratively.**
  - Context: The result shows different cleanup owners and completion events. It does not establish the full manual-lifetime duration because the observation is horizon-limited.
  - Evidence: [b00040-84a487ba94] “All three 60 s targets were later reclaimed by native expiry, with logged callbacks and tagged removals; their removal brackets were 58.42–58.89 s after cancellation return.”; [b00040-84a487ba94] “The three manual-lifetime targets remained through the declared horizon and were then removed by separately logged administrative actions.”
- **The separate default-lifetime check found native expiry in all three sequential checks, with absence intervals [600.17, 600.50], [600.14, 600.55], and [599.94, 600.27] seconds.**
  - Context: These checks are separate from the main campaign and exercise omission of the SDK lifetime argument. The observation measures absence after backend creation, not merely caller cancellation latency.
  - Evidence: [b00044-48640d2f3c] “All three sequential checks ended in native expiry, with zero SDK DELETE and zero target administration.”; [b00045-a992fe41f5] “1 [600.17, 600.50] Native expiry 2 [600.14, 600.55] Native expiry 3 [599.94, 600.27] Native expiry”
- **Using the largest outward-rounded absence endpoint and the configured target caps, the paper reports 600.55 CPU-s and 150.14 GiB-s as capacity-time entries for the target.**
  - Context: This is configured-capacity accounting over the observed lifetime, not utilization or billed-charge measurement.
  - Evidence: [b00048-4df224afc6] “The largest outward-rounded absence upper endpoint, 600.55 s, multiplied by the fixed 1 CPU/256 MiB target caps gives 600.55 CPU-s and 150.14 GiB-s”
- **The paper reports that Sandman’s warm pool shortens grading acquisition while reserving 2.46 times the sandbox vCPU-hours, including idle capacity; steady-step improvement is inconclusive.**
  - Context: This is a reviewed external measurement case used to demonstrate why endpoint and accounting boundaries matter. It is not a new experiment conducted in the paper’s Docker probe.
  - Evidence: [b00065-c045812853] “Sandman’s warm pool reduces grading-acquisition delay and reserves 2.46 times the sandbox vCPU-hours, including idle.”; [b00065-c045812853] “steady-step improvement is inconclusive”

## Experimental evaluation

### Datasets

- OpenSandbox Docker lifecycle environment with normal, known-ID, and withheld-ID cancellation paths; finite and manual lifetime policies were tested, plus a separate default-lifetime check.
  - Evidence: [b00036-5b01e6ad42] “We tested the pinned OpenSandbox Python SDK and lifecycle HTTP API with the actual Docker backend”; [b00037-7aef96c932] “The main study crosses three paths—normal destroy, known-ID cancellation, and withheld-ID cancellation—with lifetime 60 s or timeout=None”
- The review corpus consisted of 54 candidates at the stated source cutoff, with 23 examined in detail; the eight measurement cases were selected as engineering examples.
  - Evidence: [b00093-019dbb7468] “Bounded search, citation expansion, and a competitor check identified 54 candidates”; [b00093-019dbb7468] “We examined 23 in detail”; [b00093-019dbb7468] “eight measurement cases were selected after reading to illustrate different inference boundaries”

### Baselines

- Normal destroy and known-ID cancellation are the experimental controls for withheld-ID cancellation.
  - Evidence: [b00026-36bb9ddbca] “The normal and known-ID paths are controls.”
- The paper also contrasts warm-pool and pool-off configurations in the reviewed Sandman case, but does not present that comparison as its own native experiment.
  - Evidence: [b00008-4c430c41a6] “This is the equal-weight mean of three paired pool-on/pool-off ratios.”

### Metrics

- SDK deletion requests, target retention beyond 30 seconds after caller terminal return, exact-resource absence, reclamation owner, and time to observed absence.
  - Evidence: [b00028-7f05b81948] “Counts record SDK deletion requests and target retention beyond 30 s after caller terminal return.”; [b00042-5b75ec8414] “exact-resource read-back establishes remote absence”
- Capacity-time in CPU-seconds and GiB-seconds under configured caps.
  - Evidence: [b00048-4df224afc6] “gives 600.55 CPU-s and 150.14 GiB-s”
- For reviewed measurement cases, the paper distinguishes acquisition latency, full-cycle latency, memory quantities, resource reservations, valid outcomes, and cost-to-quality denominators.
  - Evidence: [b00063-e02fab3a51] “Its cases distinguish peak from integrated memory, framework layout from mechanism attribution, analytical billing from native measurement”

### Ablations

- —

### Negative results

- The paper reports no conclusive steady-step improvement for the reviewed Sandman warm-pool comparison.
  - Evidence: [b00055-b25595a6af] “steady-step gain is inconclusive.”
- Manual-lifetime targets were not observed to disappear within the declared observation horizon; they required separate administrative removal.
  - Evidence: [b00040-84a487ba94] “The three manual-lifetime targets remained through the declared horizon and were then removed by separately logged administrative actions.”
- The paper does not claim that its capacity-time entries measure utilization or billed charges.
  - Evidence: [b00102-c6346f691d] “Capacity-time uses configured caps; utilization and billed charges require separate measurements.”


## Limitations

- External validity is limited because the native study covers one Docker implementation and host, a live backend, and one deterministic post-acceptance cancellation boundary.
  - Evidence: [b00102-c6346f691d] “The native study covers one Docker implementation and host, a live backend, and deterministic post-acceptance cancellation.”
- Manual-lifetime retention is right-censored at the observation horizon, so the experiment does not establish when those allocations would otherwise be reclaimed.
  - Evidence: [b00102-c6346f691d] “Manual-lifetime retention is right-censored at the observation horizon.”
- The resource accounting uses configured caps rather than measured utilization or billed charges.
  - Evidence: [b00102-c6346f691d] “Capacity-time uses configured caps; utilization and billed charges require separate measurements.”
- The proposed create-intent reconciliation mechanism is not experimentally validated.
  - Evidence: [b00102-c6346f691d] “Create-intent reconciliation is a design recommendation awaiting controlled comparison.”
- The resource ledger and completed checklist examples are constructed rather than empirical measurements.
  - Evidence: [b00102-c6346f691d] “The resource ledger and filled checklist are constructed examples.”
- The review corpus and conclusions are tied to the source versions and commits pinned in the stated review cohort; some sources were only partially accessible.
  - Evidence: [b00101-e1db1d2695] “Our findings apply to the source versions and commits pinned in the November 13 review cohort.”; [b00101-e1db1d2695] “Training Recipes was partially accessible”

## Reproducibility

**Status:** partial

Reproducibility is stronger than a narrative-only paper because the protocol, source locators, hashes, corrections, logs, trial rules, and artifact package are described. It remains partial because the supplied evidence does not establish independent rerun success, manual retention is censored, configured caps substitute for utilization, and at least one worked application explicitly retains an unresolved image digest.

**Available artifacts**

- The reproducibility package contains PROTOCOL_DETAILS.md, the 251-entry ledger, source hashes and locators, corrections, search history, COHORT_54.md, and the search record.
- The paper identifies the OpenSandbox source commit e65472623417 and the experimental seed 20261115.
- The protocol records the pinned SDK/API, Docker setup, image and execd binary, resource caps, proxy behavior, observation rules, and trial accounting.

**Missing pieces**

- The supplied blocks do not provide a verified execution result from an independent rerun.
- The native study is bounded to one Docker implementation and host.
- Utilization and billed-charge measurements are absent.
- The create-intent reconciliation recommendation lacks a controlled comparison.
- For the constructed SWE-bench-style application, the unresolved image digest blocks exact replay.

## AIDB assessment

- Novelty: The most distinctive contribution is the combination of an operation-level contract record with a controlled identifier-delivery cancellation probe and explicit resource-accounting boundaries. The individual ideas of cleanup ownership, lifecycle tracking, and evaluation cost are connected into a practical evidence model rather than introduced as isolated mechanisms.
- Usefulness: High for designing or auditing software-agent harnesses. The paper supplies concrete reporting fields, a Q30-style postcondition, separate lifecycle timestamps, outcome categories, and resource denominators that can prevent false claims based only on caller completion or startup latency.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the reporting and measurement discipline, especially separate cancellation from remote absence, record reclamation ownership, preserve incomplete and censored outcomes, and join resource totals to valid completions. Treat the empirical reclamation rates and timing as backend-specific until cross-backend and cross-host replication is available. The evidence is internally coherent and controlled, but the stated scope and limitations prevent high-confidence generalization.

## Uncertainties

- **Whether the identifier-delivery mechanism is the dominant cause of the observed cleanup difference across other SDKs, backends, or transport implementations.** — The native study isolates this boundary in one Docker implementation, but broader causal portability is not demonstrated.
  - Evidence: [b00036-5b01e6ad42] “We tested the pinned OpenSandbox Python SDK and lifecycle HTTP API with the actual Docker backend”; [b00102-c6346f691d] “The native study covers one Docker implementation and host”
- **The duration and reclamation behavior of manual-lifetime allocations after the declared observation horizon.** — The paper establishes retained resources and administrative cleanup, but not autonomous reclamation timing for this policy.
  - Evidence: [b00040-84a487ba94] “The three manual-lifetime targets remained through the declared horizon”; [b00102-c6346f691d] “Manual-lifetime retention is right-censored at the observation horizon.”
- **Whether configured-capacity accounting predicts actual utilization or monetary cost.** — A capacity-time denominator can support reservation accounting but cannot by itself establish efficiency under utilization- or billing-based decisions.
  - Evidence: [b00102-c6346f691d] “utilization and billed charges require separate measurements.”
- **Whether stable create identities or backend lookup reduce retained allocations without introducing additional cost or failure modes.** — The paper recommends reconciliation but does not compare it experimentally.
  - Evidence: [b00102-c6346f691d] “Create-intent reconciliation is a design recommendation awaiting controlled comparison.”

## Open questions

- Does the same cancellation-versus-reclamation separation hold across multiple container backends, hosts, SDK versions, and network-failure modes?
- What is the full reclamation distribution for manual-lifetime targets beyond the declared horizon?
- Does pre-registering create intent measurably reduce orphaned allocations and retained capacity without harming valid task completion?
- How do measured utilization, billed charges, cleanup tails, and valid outcomes change the ranking of warm, cold, suspended, and pooled execution policies?
- Which verifier, parser, dependency, and reset controls are sufficient to make reuse comparisons valid across real agent benchmarks?

## Proposed AIDB experiments

- **Hypothesis:** A stable create-intent identity plus backend lookup reduces accepted-but-unidentified retained allocations after cancellation compared with the current withheld-ID path.
  - Baseline: The existing withheld-ID cancellation path with no SDK DELETE and the paper’s current ownership-scoped lookup behavior.
  - Primary metric: Fraction of accepted creates with confirmed remote absence within a prespecified reclamation window, with retained capacity-time reported separately.
  - Stop condition: Stop after a preregistered number of accepted cancellations per condition or earlier if the identity mechanism causes a safety violation, ambiguous ownership, or an increase in retained allocations.
- **Hypothesis:** The observed identifier-dependent cleanup pattern generalizes across execution backends and hosts, but reclamation latency distributions differ by backend policy.
  - Baseline: The paper’s OpenSandbox Docker implementation and normal/known-ID/withheld-ID paths.
  - Primary metric: Per-condition confirmed-absence rate within the same post-return window, plus time-to-absence distribution and reclamation owner.
  - Stop condition: Stop when every backend-host condition has completed the preregistered repetitions or when exact-target observation cannot be maintained.
- **Hypothesis:** Resource accounting based on measured utilization and billed charges changes policy ranking relative to configured-capacity accounting, especially for warm pools.
  - Baseline: Configured-capacity ledger and the warm-pool comparison that reports 2.46 times reserved sandbox vCPU-hours including idle capacity.
  - Primary metric: Valid evaluations per CPU-second, GiB-second, and dollar, including preparation, idle reservations, retries, and cleanup tails.
  - Stop condition: Stop when each policy reaches the preregistered valid-completion count and confidence interval, or when billing/utilization data are unavailable for a condition.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-12-04T11:09:50.294002+00:00`
- Document SHA-256: `1fee09bb453a0173a85231f97424ccaec45e4c62bb7ac4927c1eb8570acd8746`
- Metadata SHA-256: `1d868f5daf4f2454398a8b9e3f5b133aaa11c6aad723df597e8827b6c17fb96d`
- Blocks: 138
- Deterministic repair attempts: 0
