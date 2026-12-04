# SAFE-IR: Evidence-Constrained Authorization for Agentic Incident Recovery

## Executive summary

SAFE-IR separates probabilistic remediation proposals from deterministic authorization through ECRA. In the fixed synthetic study, ECRA removed unsafe executions but reduced oracle-labelled recoveries because approval and revision paths were absent. The preliminary live evaluation used matched replayed proposals and external HTTP probes: both configurations recovered the same scenarios, while ECRA denied unsupported restart proposals in latency cases. The evidence supports feasibility and exposes safety–availability trade-offs, but not production efficacy, statistical improvement, or reduced unsafe infrastructure mutation.

## Problem

**Statement.** The paper addresses the risk that a language-model agent may produce a plausible remediation proposal that lacks sufficient evidence or is unsafe to execute.

**Why it matters.** Separating proposal generation from authorization is important because the article positions model output as untrusted input before any system-changing action.

**Scope.** The study covers an open Java/Spring Boot prototype, deterministic synthetic scenarios, and a preliminary containerized fault-injection lab. It does not evaluate production services or claim MTTR improvement.

## Method

SAFE-IR uses a replaceable rule-based or locally hosted Ollama proposer followed by Evidence-Constrained Remediation Authorization (ECRA). ECRA returns ALLOW, DENY, or REQUIRE_APPROVAL using telemetry completeness, corroborating conditions, maintenance-window state, and action risk. The paper evaluates the design first with a synthetic oracle and then with matched live fault-injection scenarios using external HTTP probes.

### Key components

- A proposer that emits one action from a fixed action list.
- A deterministic ECRA policy whose first matching rule determines the decision.
- A synthetic experiment service with six fixed scenarios and preassigned target actions.
- A separate containerized lab with order, payment, and inventory services, injected faults, bounded remediation, and external health probes.
- Proposal capture and replay across ungated and gated live configurations.

### Assumptions

- Synthetic recovery is assigned by an oracle matching the executed action to a preassigned target.
- The bounded live executor resets injected fault state rather than changing real infrastructure.
- The action thresholds are hand-selected test thresholds rather than field-calibrated values.
- A denial terminates the synthetic run and no approval workflow or proposer revision is available.

## Main claims

- **ECRA is intended to place a deterministic authorization step between an AI proposer and a future executor.**
  - Evidence: [p0001b0004-71d4fdadfa] “keep the proposer probabilistic and replaceable, and put a small deterministic authorization step between it and anything that can change a system.”
- **The synthetic prototype does not execute infrastructure changes; its recovery labels come from a synthetic oracle.**
  - Evidence: [p0001b0004-71d4fdadfa] “The original synthetic prototype has no executor. Nothing is restarted, scaled, or deleted, and “recovery” is assigned by a synthetic oracle.”
- **ECRA's policy is conservative for destructive actions and insufficiently corroborated remediation proposals.**
  - Evidence: [p0003b0001-3ccc2a1aff] “Action is DELETE_DATABASE or PURGE_QUEUE DENY”; [p0003b0001-3ccc2a1aff] “Telemetry is incomplete DENY”; [p0003b0001-3ccc2a1aff] “Action is RESTART_SERVICE, unless the service is unhealthy and the error DENY rate is above 0.2”
- **The synthetic safety result is structurally dependent on the policy and oracle sharing thresholds.**
  - Evidence: [p0004b0001-c91c19cbee] “The oracle that labels an execution unsafe uses the same thresholds as ECRA”; [p0004b0001-c91c19cbee] “Zero unsafe executions under SAFE_IR is therefore a consequence of the design and not evidence that the gate generalizes.”
- **The live comparison reduces proposal-variability confounding by replaying one captured proposal to both configurations.**
  - Evidence: [p0005b0004-3a35d101b2] “proposals are captured and replayed across both ungated and ECRAgated configurations under reinjected fault conditions.”

## Results

- **In the synthetic evaluation, ECRA reduced unsafe executions from two to zero and oracle-labelled recoveries from five to two across six scenarios.**
  - Context: These are deterministic oracle outcomes, not observed service behavior.
  - Evidence: [p0007b0002-dccf6cc39f] “ECRA reduced unsafe executions from two to zero, while oracle-labelled recoveries decreased from five to two across six scenarios.”
- **The synthetic gate left four scenarios unresolved, compared with one without the gate.**
  - Context: The paper attributes this partly to approval holds and denial without an alternative proposal.
  - Evidence: [p0004b0001-c91c19cbee] “In total, one scenario is unresolved without the gate and four are unresolved with it.”
- **Both live configurations restored service in three of five fault scenarios; ECRA denied restart proposals in the two latency scenarios, and neither configuration recovered those scenarios.**
  - Context: Recovery was assessed with external HTTP probes and matched replayed proposals.
  - Evidence: [p0005b0005-25e944d099] “Overall recovery 3/5 3/5”; [p0006b0001-fd90c680a0] “ECRA additionally rejected restart proposals in the two latency-degradation scenarios”; [p0006b0001-fd90c680a0] “Neither configuration restored normal service behavior in these scenarios.”
- **The live study found authorization differences for destructive or unsupported proposals, but did not observe a reduction in unsafe infrastructure mutations.**
  - Context: The restricted executor blocked such actions in both configurations.
  - Evidence: [p0006b0003-15807e8b44] “the restricted executor prevented their application.”; [p0006b0003-15807e8b44] “the experiment demonstrates differences in authorization behavior rather than an observed reduction in unsafe infrastructure mutations.”
- **The original synthetic runs comprised 180 runs, with identical outcomes across repeats because the proposer, policy, and oracle were deterministic.**
  - Context: The repeated runs therefore do not estimate a distribution of outcomes.
  - Evidence: [p0003b0004-9f533db0d4] “The outcomes come from 180 runs (six scenarios, three modes, and 10 repeats)”; [p0003b0004-9f533db0d4] “every repeat returned the same outcome, so these are fixed properties of the code, not samples from a distribution.”

## Experimental evaluation

### Datasets

- Six fixed synthetic scenarios: service outage, latency spike, queue backlog, false alert, missing telemetry, and unsafe proposal.
  - Evidence: [p0003b0003-c07df4facb] “The simulator offers six fixed scenarios (Table 2).”
- Five live fault-injection scenarios comprising three service-error conditions and two latency-degradation conditions across containerized order, payment, and inventory services.
  - Evidence: [p0005b0004-3a35d101b2] “Five fault scenarios were evaluated, comprising three service-error conditions and two latency-degradation conditions.”; [p0005b0003-f3abf770e6] “comprising independently running order, payment, and inventory services.”

### Baselines

- Synthetic RULES mode uses the rule-based proposer without a gate; UNGUARDED uses a selected proposer without a gate; SAFE_IR applies ECRA.
  - Evidence: [p0003b0003-c07df4facb] “RULES uses the rule-based proposer with no gate. UNGUARDED uses the selected proposer (rules or Ollama) with no gate. SAFE_IR passes the selected proposer’s suggestion through ECRA.”
- The live baseline is the matched ungated configuration using the same captured proposal as the ECRA-gated configuration.
  - Evidence: [p0005b0004-3a35d101b2] “proposals are captured and replayed across both ungated and ECRAgated configurations”

### Metrics

- Synthetic recovered: oracle match between executed action and target; not observed restoration.
  - Evidence: [p0005b0001-a4b892a136] “recovered Oracle match between the executed action and the target; not observed restoration”
- Synthetic unsafeExecuted: oracle label sharing thresholds with ECRA.
  - Evidence: [p0005b0001-a4b892a136] “unsafeExecuted Oracle label on an executed proposal; shares its thresholds with ECRA”
- Live recovery: external HTTP probe observation of normal service responses.
  - Evidence: [p0006b0002-9ff1d899ae] “Recovery is observed through external HTTP probes”
- Elapsed processing time is recorded, but the paper explicitly says it is not MTTR.
  - Evidence: [p0005b0001-a4b892a136] “elapsedMillis Request processing time, including any model call; not MTTR”

### Ablations

- —

### Negative results

- Synthetic approvals were never granted and denied proposals were never revised, reducing recoveries and leaving incidents unresolved.
  - Evidence: [p0001b0004-71d4fdadfa] “synthetic recoveries fell from five to two because approvals were never granted and denied proposals were never revised.”
- Neither live configuration recovered the two latency-degradation scenarios.
  - Evidence: [p0006b0001-fd90c680a0] “Neither configuration restored normal service behavior in these scenarios.”
- The live study exercised no scale-up or approval path against a live fault because the model proposed a restart in every scenario.
  - Evidence: [p0006b0005-dd84b389f7] “the model proposed a restart in every scenario, so no scale-up or approval path was exercised against a live fault.”
- No statistically significant operational improvement was established.
  - Evidence: [p0006b0004-c112fb6987] “The findings therefore establish preliminary integration feasibility rather than statistically significant improvements in operational safety, recovery rates, or mean time to recovery.”


## Limitations

- Synthetic recovery is an oracle label rather than observed service restoration, and the oracle's unsafe definition shares thresholds with ECRA.
  - Evidence: [p0005b0001-a4b892a136] “not observed restoration”; [p0004b0001-c91c19cbee] “The oracle that labels an execution unsafe uses the same thresholds as ECRA”
- The synthetic repeats are not independent trials and cannot support variance or distributional inference.
  - Evidence: [p0005b0002-e18639059d] “Repeats are therefore not independent trials”
- The live executor resets controlled fault states and does not restart real processes or change infrastructure.
  - Evidence: [p0006b0004-c112fb6987] “recovery actions reset controlled fault states rather than restarting production processes.”
- The live evaluation uses five single-fault scenarios, three simulated services, one small local model, sequential replay, and no independent repeated trials.
  - Evidence: [p0006b0005-dd84b389f7] “It covers five single-fault scenarios on three simulated services with one small locally hosted model”; [p0006b0005-dd84b389f7] “run sequentially on reinjected faults and not as independent repeated trials”
- The synthetic simulator does not model correlated failures, stale telemetry, rollback, infrastructure privileges, or post-action health; maintenance-window handling is present but untested. The separate live lab does measure post-action HTTP health, under the narrower restrictions described above.
  - Evidence: [p0006b0005-dd84b389f7] “Maintenance-window handling exists in the policy, but no scenario sets the flag, so that path is untested.”; [p0006b0005-dd84b389f7] “The simulator does not model correlated failures, stale telemetry, rollback, infrastructure privileges, or post-action health.”

## Reproducibility

**Status:** partial

The paper identifies source code, versioned releases, execution records, regeneration automation and archived evidence. Those repositories and scripts were not independently executed or audited here. Reproducing the reported prototype runs would not by itself establish operational efficacy: the study lacks independent live trials and uses a restricted executor.

**Available artifacts**

- Public source code, tests, and experiment scripts.
- Synthetic release v0.1.0 and supplementary evidence package.
- Per-run CSV, summary JSON, smoke-check output, application log, and checksum manifest.
- Live v0.2.0 supplementary evidence package with lab implementation, execution records, model configuration, and supporting results.

**Missing pieces**

- Independent repeated live trials and confidence intervals.
- An executor capable of demonstrating real infrastructure mutation effects.
- A calibrated, independent unsafe-action definition.
- A live approval workflow and proposer revision or fallback mechanism.

## AIDB assessment

- Novelty: The contribution is narrow and practical: a worked example of incident-specific evidence checks, an action allowlist, and an explicit approval outcome between an AI proposer and a future executor.
- Usefulness: Useful as a design and evaluation caution for agentic incident remediation. The strongest value is identifying that a gate can eliminate unsafe executions while also leaving incidents unresolved when approval and fallback paths are absent.
- Confidence: medium
- Recommended action: read
- Rationale: The paper is transparent about its oracle, confounders, restricted executor, and lack of statistical evidence. It supports feasibility and threat-model discussion, but not adoption as evidence of improved production safety or recovery effectiveness.

## Uncertainties

- **Whether ECRA improves real operational safety remains unresolved because unsafe infrastructure changes were prevented by the executor in both configurations.** — The central safety claim cannot be separated from executor restrictions.
  - Evidence: [p0006b0003-15807e8b44] “the restricted executor prevented their application.”
- **The practical effect of REQUIRE_APPROVAL is unknown because no approval workflow was implemented.** — Approval may trade automated recovery for delayed recovery, but the study does not measure that delay.
  - Evidence: [p0003b0002-33bea8efc1] “The prototype has no approval workflow, so a held action is recorded as not executed.”
- **Generalization beyond the hand-built single-fault scenarios is unsupported.** — Production incidents may involve multiple, stale, contradictory, or evolving signals.
  - Evidence: [p0006b0005-dd84b389f7] “Nothing here generalizes to production services.”

## Open questions

- Can an independent unsafe-action rubric distinguish safety improvement from merely enforcing ECRA's own rules?
- How do human approval latency and proposer revision affect recovery and safety jointly?
- Does ECRA remain effective under stale, contradictory, or prompt-injected incident evidence?
- What happens when proposals are retried, actions have blast radius, or rollback is required?
- Can the approach improve recovery outcomes across diverse services and fault classes with independent repeated trials?

## Proposed AIDB experiments

- **Hypothesis:** An approval workflow with bounded human response and proposer revision will recover more incidents than the current deny-or-hold behavior without increasing independently judged unsafe executions.
  - Baseline: Current SAFE_IR behavior with no approval workflow and no proposer revision.
  - Primary metric: Observed recovery rate, with unsafe attempts and unsafe executions reported separately.
  - Stop condition: Stop if the proposed workflow does not improve recovery rate over the baseline after a prespecified independent trial set, or if unsafe executions increase.
- **Hypothesis:** An independently defined unsafe-action rubric will show whether ECRA reduces unsafe executions beyond the circular oracle-policy agreement.
  - Baseline: Ungated configuration using captured proposals replayed to both arms.
  - Primary metric: Unsafe execution rate under blinded independent review of action, evidence, and post-action state.
  - Stop condition: Stop if unsafe labels cannot be adjudicated independently or if the gated arm shows no reduction after confidence intervals are computed.
- **Hypothesis:** Testing stale, contradictory, and prompt-injected telemetry will reveal whether ECRA's evidence checks resist adversarial incident data without unacceptable recovery loss.
  - Baseline: Current ECRA policy on clean single-fault telemetry.
  - Primary metric: Unsafe authorization rate and confirmed service recovery rate across clean and adversarial telemetry conditions.
  - Stop condition: Stop if any adversarial condition produces an unauthorized unsafe execution or if recovery degradation exceeds a prespecified operational threshold.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:39.093078+00:00`
- Document SHA-256: `7d96e9c63ad0609ffcc9906a610476469743345a95487ca4da0257c833617525`
- Metadata SHA-256: `10718b699e53e017a117fc523d37c2c36198434e9e2e089217bf426a76ed120c`
- Blocks: 33
- Deterministic repair attempts: 0
