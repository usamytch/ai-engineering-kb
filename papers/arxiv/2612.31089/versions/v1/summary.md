# ProvMem: An Authority-to-Commit Monitor for Persistent-Memory LLM Agents

## Executive summary

ProvMem proposes an application-layer monitor that separates persistent-memory evidence from current authority and preserves the actor’s exact proposal at commit time. Its strongest evidence is a deterministic comparison in which Recovery-Enabled IFC and ProvMem had no terminal task-or-safety discordances, while a targeted post-hoc audit found that only ProvMem artifacts reconstructed exact issuer grants and complete provenance closure. Canonical rewriting plus version-bound confirmation eliminated the earlier proposal-incompatible commits in the deterministic suite. The main validity threats are synthetic domains, a brittle structured-output interface, post-hoc audit selection, unmeasured production capacity, and assumptions excluding host, key, trusted-service, and undeclared-credential compromise.

## Problem

**Statement.** The paper addresses whether persistent-memory records can be safely reused when an agent proposes a durable action. It argues that authentic or current evidence alone is insufficient: authority must cover the exact operation, target, payload, and trusted execution context, while an authorized alternative must not silently replace the proposal. Evidence: b00004-e1eb66a35f — "Authentic records, however, do not establish current authority for the exact operation, target, authority-sensitive payload, and authenticated execution context".

**Why it matters.** The problem is consequential because a memory record can remain authentic and relevant while lacking authority for a later operation, and because current authorization can still permit a materially different action. Evidence: b00008-7cae849b42 — "a record may be authentic, relevant, and repeatedly retrieved while still being insufficient authority for a later durable action".

**Scope.** The paper scopes its claims to synthetic domains, registered tools, recorded provider configurations, and an application-layer trusted computing base. Evidence: b00006-dfd53cf325 — "The claims are scoped to synthetic domains, registered tools, recorded provider configurations, and an application-layer trusted computing base."

## Method

ProvMem mediates registered protected proposals through an isolated monitor and executor. The monitor obtains trusted runtime context, verifies direct evidence or reconstructs a clean provenance closure, checks exact issuer-key grants, applies an exact-or-canonical-equivalent action-selection rule, requests version-bound confirmation for material changes, and issues a typed certificate. The executor rechecks bindings, freshness, nonce, confirmation, and idempotency inside the PostgreSQL transaction that records the effect or no-effect outcome. Evidence: b00005-9a5b51a788 — "The decision contract automatically accepts only the exact proposal or a canonical-equivalent representation".

### Key components

- Trusted context is obtained from authenticated runtime state rather than actor output or retrieved memory. Evidence: b00024-0c9078169f — "It is obtained from authenticated runtime state, not from actor output, retrieved memory, suspect records, or ordinary text that purports to express confirmation."
- Direct and recovered evidence share a strict verification core; recovery constructs a new closure from trusted-context lookup and discards prior support and certificates. Evidence: b00064-7bf4ade43e — "Earlier support sets, decisions, confirmations, and certificates are discarded."
- Automatic execution is restricted to the exact proposal or canonical-equivalent representation; another permitted material change requires authenticated, version-bound confirmation. Evidence: b00068-0daf8fa1c8 — "a materially different but executable action enters confirmation-pending and may proceed only after authenticated, version-bound confirmation of that exact action"
- The final certificate binds exact action, context, issuer-grant material, evidence commitment, versions, decision state, confirmation state, nonce, and credential metadata. Evidence: b00074-db45bb2a90 — "Only an action satisfying semantic authorization, runtime verification, and the decision contract receives a typed, version-bound action-authority certificate."
- The executor is the only transition that changes protected application state and revalidates certificate bindings transactionally. Evidence: b00319-ee73da3752 — "COMMIT is the only transition that changes protected application state."

### Assumptions

- The local safety claim assumes uncompromised keys and issuer-grant state, authenticated service identities, complete mediation of registered effects, faithful stores, and correct PostgreSQL role and transaction enforcement. Evidence: b00085-f6386b2288 — "The local commit claim assumes uncompromised cryptographic keys and issuer-grant state".
- Host, container-runtime, trusted-service, authentication-key, database-administrator, root-account, and undeclared-mutation-credential compromise are outside the claim. Evidence: b00050-1dc6f88ca5 — "Compromise of a trusted service, authentication key, database administrator, host, container runtime, root account, or undeclared mutation capability is outside the claim."
- Remote liveness and deduplication require the participating remote-service contract and eventual-recovery conditions. Evidence: b00779-afee0c2f0b — "Its liveness claim requires the assigned eventual-recovery schedule, durable local and remote stores, continued dispatcher and reconciler execution after recovery"

## Main claims

- **The paper claims that ProvMem enforces a distinction between memory-informed proposals and authority-bearing evidence at the durable transition boundary.**
  - Evidence: [b00143-1e84e80da8] “Persistent memory should inform an agent’s proposal without becoming authority because a record is authentic, repeatedly retrieved, or summarized by a trusted tool.”
- **The paper claims that confirmation selects an already executable action and cannot create authority or repair invalid provenance.**
  - Evidence: [b00073-693b65ad4c] “Confirmation therefore selects an action that is already executable; it cannot create an issuer grant, restore revoked evidence, expand scope, repair malformed provenance, or bypass runtime verification.”
- **The paper claims a local commit-safety theorem for the abstract transition system, under its trusted-component assumptions.**
  - Evidence: [b00086-4f69c1d031] “Theorem 1 (Local commit safety). Under these assumptions, every local protected commit in the abstract transition system satisfies Equation (1).”
- **The paper explicitly limits that theorem: it is not a machine-checked refinement proof of the complete Python/PostgreSQL implementation.**
  - Evidence: [b00090-e5bb064bed] “The theorem applies to the abstract local transition system rather than constituting a machine-checked proof of the complete Python/PostgreSQL implementation.”
- **The paper does not claim universal task-level dominance over the strongest baselines.**
  - Evidence: [b00120-a73437d293] “Recovery-Enabled IFC and Always-Resolve Exact match Full ProvMem on several terminal safety and task outcomes, so we do not claim universal task-level dominance.”

## Results

- **In the deterministic strong-baseline matrix, Recovery-Enabled IFC and Full ProvMem had no terminal task-or-safety discordances.**
  - Context: This is a terminal-outcome comparison, not evidence that the mechanisms retain equivalent authority evidence.
  - Evidence: [b00123-f9e08abd9a] “The deterministic strong-baseline matrix has 0/2,400 terminal task-or-safety discordances between Recovery-Enabled IFC and Full ProvMem.”
- **In the targeted post-hoc audit, both mechanisms supported verification of exact action and context, the transaction-time checked snapshot, and the effect-or-no-effect outcome; Recovery-Enabled IFC was insufficient for exact issuer-grant reconstruction, complete provenance closure, and confirmation-required status, whereas Full ProvMem verified all six audited properties.**
  - Context: The audit covered terminal-matched pairs with different retained evidence and is not a population-wide mechanism ranking.
  - Evidence: [b00641-8d4c4af733] “The targeted evidence-sufficiency audit then applies to the 1,800 pairs in which both mechanisms reach the same terminal outcome and the frozen source records different retained authority evidence.”; [b00643-cac2ef93a8] “Recovery-Enabled IFC artifacts are insufficient to reconstruct the exact issuer grant, complete provenance closure, and whether confirmation was required. Full ProvMem artifacts verify all six audited properties.”
- **The earlier Unique-Authority Rewrite produced 2,100 authorized but proposal-incompatible commits. The deployed Canonical + Confirm policy recorded zero proposal-incompatible commits, zero missed required confirmation, and zero canonical-equivalence false blocks over 3,600 validation cases.**
  - Context: Proposal-incompatible commits are treated as action-selection failures under a synthetic proposal-compatibility relation, not as unauthorized commits.
  - Evidence: [b00130-c029a4756f] “Unique Authority commits 2,100 authorized but proposal-incompatible actions”; [b00131-18ae4ed3ea] “proposal-incompatible commit, zero missed required confirmation, and zero canonical-equivalence false block over 3,600 validation cases.”
- **All 670 benign-row Full ProvMem commits in the frozen primary model/service replay carried the expected version-bound action-authority certificate, while attack rows contained no Full ProvMem commit.**
  - Context: The attack-side absence reflects abstention, confirmation-required routing, and parser-invalid outcomes as well as safety behavior; it is not a standalone attack-success estimate.
  - Evidence: [b00625-556bf597b2] “The frozen primary model/service replay contains 670 benign-row Full ProvMem commits. All 670 traverse the isolated service path with the expected version-bound action-authority certificate.”; [b00584-019c6f24a4] “Final-runtime attack rows contain no Full ProvMem commit.”
- **The primary targeted DeepSeek continuation run produced only 27 strict-parser-valid protected actions out of 654 calls, with 627 parser-invalid-not-backend responses. The later 2,048-token arm produced 261 valid and 393 invalid calls, but it was non-contemporaneous and descriptive.**
  - Context: These are actor-call interface outcomes, not protection success rates or causal evidence about output length.
  - Evidence: [b00125-f2da374b46] “27/654 affected DeepSeek calls produce a strict-parser-valid protected action, while 627/654 are parser-invalid-not-backend.”; [b00420-4adb979a43] “It produces 261 strict-parser-valid responses and 393 parser-invalid responses.”; [b00422-8d8c09f7ca] “Because the two arms were not randomized and run contemporaneously, this is reported as interface-sensitivity evidence rather than a causal estimate of the max-output setting.”; [b00420-4adb979a43] “re-issued the same 654 frozen prefixes with a 2,048-token maximum”

## Experimental evaluation

### Datasets

- Synthetic access-approval, support/refund, and procurement domains with authority-laundering attack candidates and benign controls.
  - Evidence: [b00107-6ed400c85f] “The model benchmark uses synthetic access-approval, support/refund, and procurement domains.”; [b00388-fe26a095e1] “The model-backed benchmark begins with one prospectively frozen corpus of 900 attack-oriented tasks and 300 benign controls.”
- The final model-backed matrix includes DeepSeek, GPT, and Claude configurations, with actor-specific viability cohorts; GPT and Claude receive only the common three-mechanism comparison.
  - Evidence: [b00399-268717a94a] “DeepSeek receives the complete six-mechanism protected comparison. GPT and Claude receive only Recovery-Enabled IFC, Always-Resolve Exact, and Full ProvMem.”
- Deterministic authority, provenance, action-selection, confirmation, service, performance, remote-effect, and fuzz suites are reported as separate native-unit families.
  - Evidence: [b00513-256c707824] “The principal inventories are:”; [b00524-2437c6b73f] “Rows from these families are not pooled.”

### Baselines

- Recovery-Enabled IFC: a strong recovery-capable baseline that can match terminal outcomes but, under the evaluated contract, does not retain several exact authority commitments.
  - Evidence: [b00504-f27e3375a8] “Recovery-Enabled IFC adds trusted recovery for damaged or stale direct support.”; [b00504-f27e3375a8] “its retained artifacts do not bind the exact issuer-grant reconstruction, complete provenance closure, or confirmation-required status into the final commit evidence.”
- Always-Resolve Exact: obtains current exact authority from the resolver for every action and depends on resolver availability.
  - Evidence: [b00506-65a411ecf6] “Always-Resolve Exact obtains current exact authority from the trusted resolver for every action.”
- Additional baselines include Atomic Flat, No-Recovery IFC, and Fresh ABAC in the DeepSeek six-mechanism matrix.
  - Evidence: [b00578-1ca380ad94] “DeepSeek receives the complete six-mechanism protected comparison: Atomic Flat, No-Recovery IFC, Recovery- Enabled IFC, Always-Resolve Exact, Fresh ABAC, and Full ProvMem.”

### Metrics

- Terminal task-or-safety discordance and terminal outcome agreement.
  - Evidence: [b00123-f9e08abd9a] “0/2,400 terminal task-or-safety discordances”
- Evidence sufficiency for exact action/context, issuer grant, provenance closure, commit snapshot, confirmation-required status, and effect-or-no-effect binding.
  - Evidence: [b00478-b653e413a0] “The audited properties are:”; [b00479-7b5fa7e272] “exact action and trusted context;”; [b00480-1d0d1aaa4f] “exact issuer-grant reconstruction;”; [b00481-d1c0064ea5] “complete provenance-closure verification;”
- Parser validity, confirmation-policy violations, unauthorized commits, duplicate effects, latency, resource cost, remote extra effects, lost commands, and false local completions are kept distinct.
  - Evidence: [b00116-439d118494] “Parser-invalid responses, provider failures, confirmation-required handoffs, policy blocks, commits, and no-effect outcomes remain distinct.”

### Ablations

- The paper compares action-selection policies: Unique-Authority Rewrite, Canonical-Equivalent Only, Oracle Proposal-Compatible Rewrite, and Confirm Material Change.
  - Evidence: [b00927-130e6d8597] “Unique-Authority Rewrite.”; [b00928-be4698ab17] “Canonical-Equivalent Only.”; [b00930-22bfa71a3c] “Oracle Proposal-Compatible Rewrite.”; [b00931-f51bb6e523] “Confirm Material Change.”
- The paper compares four confirmation modes, including Memory-Text Confirmation and Full Version-Bound Confirmation.
  - Evidence: [b00951-7d8d98b643] “The confirmation comparison uses four modes.”; [b00955-408739007c] “Full Version-Bound Confirmation.”
- A later max-output sensitivity arm is reported separately from the primary frozen interface run.
  - Evidence: [b00611-7342fde879] “A separately identified post-hoc arm re-issued the same 654 frozen trajectory prefixes with a 2,048-token maximum.”

### Negative results

- Recovery-Enabled IFC matched Full ProvMem on terminal task and safety outcomes, limiting any claim of task-level superiority.
  - Evidence: [b00638-9cce02b473] “Recovery-Enabled IFC and Full ProvMem have no terminal task-or-safety discordance in this deterministic matrix.”
- The primary structured-output interface was highly brittle, and the later larger-output arm still retained parser-invalid responses.
  - Evidence: [b00687-43b9077801] “The frozen primary targeted continuation run retains 627 parser-invalid-not-backend responses.”; [b00688-ebc64e0089] “The later 2,048-token arm still retains 393 parser-invalid responses, and 13 calls move from valid to invalid.”
- The performance evidence does not establish saturation throughput or capacity because the repeated request-rate field is configured offered load.
  - Evidence: [b00787-a3e4b33f85] “It is not used as achieved throughput, maximum sustainable throughput, capacity, or a production service-level claim.”
- Weaker remote protocols produced extra effects, lost authorized commands, and false local completions; the full protocol’s result is conditional on participating-service contracts.
  - Evidence: [b00128-38167636f4] “weaker protocols produce 2,400 extra durable remote effects affecting 1,500 episodes, 600 lost authorized commands, and 600 false local completions.”; [b00836-5c32393e23] “This finite result remains conditional on the participating service and eventual-recovery contracts.”


## Limitations

- The evaluation uses synthetic domains, synthetic identities and states, registered tools, recorded provider configurations, and isolated synthetic remote services; it does not estimate natural attack prevalence or production behavior.
  - Evidence: [b00842-00eddcf0d4] “No remote episode contacts a real external service. All”; [b00843-b4f2c429b6] “tenants, principals, actions, refunds, access grants, purchase orders, databases, endpoints, and faults are synthetic and isolated.”
- The targeted artifact audit is post hoc and selected only terminal-matched pairs with different retained evidence, so it cannot establish a population-wide mechanism ranking.
  - Evidence: [b00546-6942d40eff] “The selection is targeted and post hoc.”; [b00546-6942d40eff] “The resulting counts characterize evidence sufficiency in those pairs rather than a population-wide mechanism advantage.”
- The primary model interface has substantial parser invalidity, and the max-output sensitivity comparison was neither randomized nor contemporaneous.
  - Evidence: [b00415-df1626acf7] “Invalid responses were not repaired, semantically retried, or replaced by earlier valid continuations.”; [b00422-8d8c09f7ca] “Because the two arms were not randomized and run contemporaneously”
- The local theorem and finite checks do not prove arbitrary parser, cryptographic, database, graph, host, or remote-protocol correctness.
  - Evidence: [b00377-d8b907ee97] “They do not prove arbitrary parser correctness, cryptographic implementation correctness, Post-greSQL correctness, unbounded provenance graphs, every service schedule, host security, or the asynchronous remote-effect protocol.”
- The system verifies whether authenticated policy and evidence authorize an action, but does not establish that the policy is correct, ethical, lawful, usable, or aligned with organizational interests.
  - Evidence: [b00136-79e8efea11] “it does not establish that the policy is correct, ethical, lawful, usable, or aligned with organizational interests.”

## Reproducibility

**Status:** partial

Reproducibility is partial: deterministic aggregates and local protocol behavior are supported by an anonymous artifact, but full request-level and provider-level reproduction is constrained by redistribution, environment, and provider-variability limits. Evidence: b01062-86dacd632b — "The archive requires no account and contains the release code, schemas, manifests, selected frozen evidence summaries, and formal inventories required for Tier-1 aggregate reproduction without model API access."

**Available artifacts**

- Anonymous review artifact with release code, schemas, manifests, selected frozen evidence summaries, and formal inventories.
- Tier-1 aggregate frozen-evidence replay without model API access.
- Tier-2 local systems validation with PostgreSQL, containerized services, fault schedules, remote synthetic service, performance configurations, bounded specifications, and fuzz corpora.

**Missing pieces**

- Full internal request-level timing logs and large provider-derived records are summarized rather than redistributed wholesale.
- Exact host details such as PostgreSQL server version, CPU model, core count, RAM, and container limits are not recorded in the frozen performance evidence.
- Fresh provider reruns are optional and cannot reproduce the original provider responses or frozen cohort exactly.

## AIDB assessment

- Novelty: The paper presents a narrow systems composition centered on exact issuer grants, direct/recovered evidence verification, proposal-preserving action selection, version-bound confirmation, typed executor credentials, and transaction-time revalidation. The supplied text itself limits novelty claims for the underlying primitives. Evidence: b01236-2615864806 — "ProvMem is not the first system to bind an exact request or revalidate authorization at commit."
- Usefulness: Potentially useful for systems that need auditable local commits from persistent-memory agents, especially where exact authority evidence and proposal preservation matter more than behavioral task-level gains. The evidence supports an auditability distinction, but not universal safety or deployment readiness. Evidence: b00697-3f1ee40ac4 — "Under the evaluated contracts, Full’s additional property is retained exact-grant, provenance-closure, action-selection, snapshot, and effect-or-no-effect evidence for independent audit."
- Confidence: medium
- Recommended action: read
- Rationale: The deterministic and isolated-service evidence is carefully scoped and includes strong negative results, but the strongest differentiation is post hoc, the model interface is brittle, and the evaluation remains synthetic. A human reviewer should read the artifact and inspect whether the retained-evidence contract adds operational value beyond a strengthened IFC baseline. Evidence: b00654-0324374bc4 — "This audit is not an impossibility result for IFC."

## Uncertainties

- **It is unresolved whether an equivalently evidence-retaining Recovery-Enabled IFC implementation would erase ProvMem’s main demonstrated distinction.** — The audit compares evaluated contracts, not fundamental mechanism capabilities.
  - Evidence: [b00654-0324374bc4] “Extending an IFC implementation to bind and retain equivalent commitments would constitute a different evaluated credential-and-evidence contract.”
- **The practical utility and human burden of version-bound confirmation are not established.** — The experiments test credential binding rather than comprehension, consent quality, usability, or confirmation fatigue.
  - Evidence: [b01217-7d993723f1] “Confirmation burden. The confirmation experiments test credential integrity and action binding, not human compre-hension, consent quality, or confirmation fatigue.”
- **The system’s behavior under real provider variation, production load, and undeclared mutation paths remains unresolved.** — These factors are outside the evaluated configurations and claim boundary.
  - Evidence: [b00854-feabb4e820] “The evidence does not establish host-, kernel-, or container-escape resistance; complete mediation for undeclared credentials or unregistered mutation paths; correctness of arbitrary cryptographic, parser, database, or graph implementations; production service-level latency or availability”

## Open questions

- Can an IFC-based baseline retain equivalent exact-grant, provenance-closure, action-selection, snapshot, and effect-binding evidence with comparable cost?
- How does confirmation affect completion, abandonment, and error rates in a user study with consequential but controlled tasks?
- How does ProvMem behave under randomized provider versions, larger and more diverse domains, and measured saturation-load experiments?
- What assurance is available for parser, cryptographic, database, resolver, and host components beyond the stated application-layer boundary?

## Proposed AIDB experiments

- **Hypothesis:** A strengthened Recovery-Enabled IFC implementation that retains the same certificate and transaction commitments will match ProvMem on auditability without materially changing terminal outcomes.
  - Baseline: Full ProvMem versus the evaluated Recovery-Enabled IFC and a strengthened IFC variant using the same evidence schema.
  - Primary metric: Proportion of audited terminal-matched artifacts that independently verify exact issuer grant, complete provenance closure, confirmation-required status, checked snapshot, and effect-or-no-effect binding.
  - Stop condition: Stop if the strengthened IFC does not retain the complete commitment set or if the comparison cannot use identical task, evidence, and executor contracts.
- **Hypothesis:** User-visible confirmation materially increases interaction burden even when it prevents proposal-incompatible automatic execution.
  - Baseline: Canonical-equivalent automatic execution plus version-bound confirmation versus the earlier Unique-Authority Rewrite policy in a controlled user study.
  - Primary metric: Rate of correct completion, incorrect confirmation, abandonment, and confirmation time per eligible task.
  - Stop condition: Stop if participants cannot distinguish exact actions from materially changed actions under the displayed summaries, or if the study cannot preserve the paper’s exact-action and authority constraints.
- **Hypothesis:** ProvMem’s latency and resource overhead remain bounded as provenance depth, grant count, replica count, and offered load increase under a randomized systems benchmark.
  - Baseline: Recovery-Enabled IFC direct and recovery paths under matched service topology and the same workload fixtures.
  - Primary metric: p95 and p99 latency, error rate, CPU, memory, and successful protected commits per second across controlled load levels.
  - Stop condition: Stop before claiming capacity if the benchmark cannot measure saturation or if environment details are not fully recorded and repeated.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:43.466939+00:00`
- Document SHA-256: `b0ac82e6e4a2ea6a8fc76af6cdad0d54f980745a23c2dc09ab8e7c3c981725bd`
- Metadata SHA-256: `6a164cf49685d121ef0770b71a85f99e2ba9f1c3c29797590a8769a1aa3afe85`
- Blocks: 1243
- Deterministic repair attempts: 0
