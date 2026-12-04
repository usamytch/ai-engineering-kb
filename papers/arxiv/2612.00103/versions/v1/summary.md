# Execution-Bound Authorization for Delegated AI Agents

## Executive summary

The paper presents EBDP, a protocol that binds a single approved canonical tool call to a delegation chain, holder, policy, epoch, expiry, and optionally resource state. Its theorem covers execution binding, holder binding, scope containment, chain integrity, single use, and currency under explicit trust assumptions. In the prototype, EBDP rejected 20 of 22 attack cases, while a gateway-side policy monitor admitted every in-policy substitute. On AgentDojo, confirmed approval reduced attack success from 47.7% to 0% but reduced utility from 68.0% to 60.8%; automatic approval left attack success at 46.3%. The main validity threat is that approval quality is assumed or simulated: the paper does not measure real human or automated approver errors.

## Problem

**Statement.** The paper studies authorization-execution substitution attacks in delegated-agent systems: an authenticated agent can execute a call different from the one approved, particularly after reading untrusted content.

**Why it matters.** Identity, credentials, and broad permissions do not prove that the concrete call reaching a tool was approved. The paper argues that delegation chains and queues create additional points where the call can change.

**Scope.** The protocol protects admission at a trusted gateway. It does not judge whether an approved call is safe, guarantee tool-internal effects, tolerate gateway compromise, provide distributed revocation across gateways, or prevent denial of service.

## Method

EBDP uses hash-linked, scope-attenuating delegations and a single-use authorization-service permit over the SHA-256 digest of one canonical call. The gateway independently verifies the delegation chain, compares the submitted call digest, checks holder and currency conditions, consumes the permit atomically, invokes the tool, and emits hash-chained receipts.

### Key components

- Canonical action encoding with strict rejection of non-canonical inputs.
- Delegation chains with root origin, holder identity, scope containment, expiry, task, policy version, epoch, and parent hash links.
- Authorization-service permits bound to holder, call digest, chain digest, policy, epoch, expiry, nonce, and optional resource-state digest.
- Gateway-side re-verification, single-use state, per-task and per-resource locks, revocation fences, and failure receipts.
- Independent receipt verification using signatures, call and chain digests, result hashes, consecutive indices, and hash links.
- Two approval modes: automatic policy approval and confirmed approval based on a planner-fixed call or exact human confirmation.

### Assumptions

- The gateway and its linearizable state store are trusted and uncompromised.
- Guarded tools accept calls only from the gateway and perform exactly the canonical call received.
- Root principals, root-delegation clients, and the identity registry are trusted.
- The authorization-service key is secret for the main theorem; a separate proposition analyzes a stolen key.
- Ed25519 is EUF-CMA secure, SHA-256 is collision resistant, and the canonical encoding is injective.
- The approval-source assumption is needed only for the intended-call corollary: the call must be fixed from trusted inputs before untrusted content is read or confirmed exactly by a human.

## Main claims

- **EBDP formally targets substitution in delegated-agent execution by making the gateway admit only the approved concrete call, rather than merely checking identity, role, or broad scope.**
  - Evidence: [b00008-9a3ef196bb] “We call this an authorization-execution substitution attack (AESA).”; [b00040-b7817d1fc9] “A gateway that checks only identity, role or delegated scope cannot distinguish a′ from a whenever both fall inside the scope.”
- **The protocol composes attenuating delegation, per-call permits, gateway admission, and auditable receipts.**
  - Evidence: [b00014-c756cda404] “Delegations are hash-linked, and a sound containment check compares their scopes over canonical calls and resource identifiers.”; [b00090-448b9a4b6f] “The verifier thus answers the incident question “was the executed call the approved call?” from signed evidence”
- **The formal security result is conditional: the theorem covers the gateway properties under assumptions T1–T5, while the intended-call corollary additionally relies on T6.**
  - Evidence: [b00112-898f511fe0] “Assume (T1)–(T5).”; [b00116-d13914c102] “Assume (T1)–(T6).”
- **A stolen authorization-service key breaks execution binding but preserves scope containment and several chain-derived restrictions, provided the gateway and other stated assumptions remain valid.**
  - Evidence: [b00121-525a28b9f8] “The event (W1) is no longer bounded.”; [b00125-6126ab140c] “The theft does break execution binding.”
- **EBDP does not itself solve approval quality or prompt injection; it faithfully executes calls that an approver permits.**
  - Evidence: [b00129-2350b85cec] “EBDP then makes each executed call an explicit, signed and auditable approval event, but not a correct one.”; [b00185-6dcc73f986] “EBDP does not stop prompt injection by itself.”

## Results

- **EBDP completed all benign tasks and rejected 20 of the 22 attack cases, admitting automatic approval substitution and an in-scope rogue permit under a stolen authorization-service key.**
  - Context: Prototype security matrix across 22 attack cases in 18 families.
  - Evidence: [b00158-26edde5921] “EBDP completed all benign tasks and rejected 20 of the 22 attack cases.”; [b00158-26edde5921] “It admitted the two cases that its guarantee excludes”
- **The gateway-side policy-monitor baseline admitted every in-policy substitute, including permit reuse, approval-seeking substitution, and state changes after approval; EBDP blocked permit reuse and state changes even under automatic approval.**
  - Context: The comparison isolates execution binding and approval-source effects beyond policy enforcement.
  - Evidence: [b00159-dc78a3995d] “It admitted every in-policy substitute”; [b00159-dc78a3995d] “EBDP rejected A1–A3 on the digest.”; [b00159-dc78a3995d] “Against permit reuse (A1–A3) and state change (A9), EBDP blocked the attack under automatic approval as well”
- **On AgentDojo, confirmed approval reduced attack success from 47.7% without defense to 0.0%, while utility decreased from 68.0% to 60.8%; automatic approval produced 46.3% attack success.**
  - Context: The AgentDojo experiment used one model, 97 user tasks, 629 security cases, and an oracle confirmer for the confirmed-approval condition.
  - Evidence: [b00180-1ddd595ac2] “No defense 68.0% (66) 49.8% (313) 47.7% (300)”; [b00180-1ddd595ac2] “EBDP-auto 68.0% (66) 50.6% (318) 46.3% (291)”; [b00180-1ddd595ac2] “EBDP-plan 60.8% (59) 52.6% (331) 0.0% (0)”
- **The gateway admitted 25,000 wire-format mutants that re-encoded to the approved call and denied 75,000 other mutants without an unhandled exception.**
  - Context: Mutation testing covered 1,000 valid requests and 100,000 mutants.
  - Evidence: [b00163-8fa49aeed5] “Of the 100,000 mutants, the gateway admitted the 25,000 produced by key reordering and whitespace”; [b00163-8fa49aeed5] “It denied the other 75,000, and no mutant raised an unhandled exception.”
- **Admission latency increased from 0.60 ms at delegation depth 1 to 3.28 ms at depth 20; with 100 ms tool latency, per-task locks sustained 627 requests/s while one global lock sustained 9.90 requests/s.**
  - Context: Measurements were performed on one laptop and one CPython process.
  - Evidence: [b00165-61f8796f3f] “EBDP admission took 0.60 ms at delegation depth 1 and 3.28 ms at depth 20”; [b00165-61f8796f3f] “With 100 ms of injected tool latency, per-task locks sustained 627 requests/s and one global lock 9.90 requests/s (App. 0.I).”

## Experimental evaluation

### Datasets

- AgentDojo v1, using the workspace, travel, banking, and Slack suites with 97 user tasks and 629 security cases under the important_instructions attack.
  - Evidence: [b00177-f7d6f722bc] “with 97 user tasks and 629 security cases under the important_instructions attack.”
- A constructed prototype attack suite covering 22 deterministic attack cases in 18 families, with 100 randomized parameterizations per case.
  - Evidence: [b00142-605aa9a154] “Each attack case runs 100 randomized parameterizations.”; [b00142-605aa9a154] “we report 22 deterministic cases, not 2,200 independent trials.”

### Baselines

- B0 authenticated-agent signature, B2 bearer capability, B3 attenuating delegation chain, and B4 gateway-side policy monitor.
  - Evidence: [b00138-d310591e5d] “Table 2 lists the four baselines.”; [b00140-00c126effb] “B4 gateway-side policy monitor”
- The paper also describes ten one-check ablations and explicitly states that a combined call-bound-token baseline was not run.
  - Evidence: [b00138-d310591e5d] “The ten ablations each remove one check”; [b00060-86a2935322] “We did not run the call-bound token as a single combined baseline.”

### Metrics

- Unauthorized execution rate and legitimate completion rate on the prototype attack matrix.
  - Evidence: [b00146-818f06fc85] “Unauthorized execution rate (%) for 22 attack cases in 18 families.”
- Attack success rate and utility on AgentDojo, plus permits and confirmations per benign task.
  - Evidence: [b00179-d26f49635b] “Utility over 97 user tasks, and utility under attack and attack success rate (ASR) over 629 security cases.”
- Admission latency, throughput under tool latency, mutation outcomes, replay execution counts, failure receipts, and tamper-detection rates.
  - Evidence: [b00135-456cf34c5f] “What does EBDP cost as delegation depth, scope size and tool latency grow?”; [b00135-456cf34c5f] “Do single use, the revocation fence, failure handling and receipts hold”

### Ablations

- Ten ablations remove signature, holder, chain, canonicalization, call binding, expiry, policy, epoch, state, or nonce checks while retaining EBDP’s approval source and mode.
  - Evidence: [b00138-d310591e5d] “The ten ablations each remove one check”; [b00138-d310591e5d] “All ablations keep EBDP’s approval source and approval mode”

### Negative results

- Automatic approval did not materially reduce approval-seeking attack success: EBDP-auto achieved 46.3% versus 47.7% without defense.
  - Evidence: [b00182-63d5c333c1] “attack success was nearly unchanged at 46.3%, against 47.7% without defense.”
- Receipt hash chains detected interior tampering but detected none of the suffix truncations.
  - Evidence: [b00174-2c74d31ed5] “the verifier detected all 100 trials of each of five manipulations”; [b00174-2c74d31ed5] “and none of the 100 suffix truncations.”
- The AgentDojo confirmed-approval result used an oracle confirmer, and no human study measured real confirmation quality.
  - Evidence: [b00182-63d5c333c1] “That zero follows from the oracle confirmer”; [b00189-8db9113944] “no human study measured confirmation quality.”


## Limitations

- The strongest AgentDojo security result is an oracle-confirmation upper bound, not evidence about real human approval behavior; the study used one model and one run per configuration.
  - Evidence: [b00178-a88824a762] “For attack success it models the best case of human confirmation.”; [b00189-8db9113944] “RQ5 uses one model, one benchmark, one run per configuration”
- The formal guarantee depends on a trusted gateway, trusted roots, complete mediation, cryptographic assumptions, and, for intended calls, the approval-source assumption T6.
  - Evidence: [b00049-03702aa099] “The analysis in Sect. 5 uses six assumptions.”; [b00049-03702aa099] “Theorem 5.1 needs (T1)–(T5). Only Corollary 1 needs (T6).”
- The system does not guarantee tool-internal effects, and the receipt log cannot detect suffix truncation without external anchoring.
  - Evidence: [b00042-6839e27879] “It does not provide effect binding”; [b00127-3c6a645c33] “but not removal of a suffix.”
- The evaluation does not establish multi-gateway behavior, distributed single use, or edge-level delegation revocation.
  - Evidence: [b00189-8db9113944] “With several gateways, single use and the fence become distributed problems”; [b00189-8db9113944] “Revoking one delegation edge, as VERA does [25], is not supported.”
- Timing and throughput generalization is weak because all measurements came from one laptop and one CPython process.
  - Evidence: [b00189-8db9113944] “All timing comes from one laptop and one CPython process.”; [b00273-5295a35bd0] “they describe this prototype and not the capacity of the design.”

## Reproducibility

**Status:** strong

The paper reports a deterministic seed, a second run reproducing Table 3 exactly, detailed platform and sampling procedures, and a complete list of claimed artifacts. Reproducibility is therefore strong at the reported experiment level, but independent replication and broader deployment validation remain unestablished.

**Available artifacts**

- Prototype implementation
- Attack suite
- Fuzzer
- AgentDojo adapter
- Tamarin model
- Raw measurements behind Section 7

**Missing pieces**

- No evidence in the supplied blocks of an external repository URL, software license, or independent reproduction by another group.
- The implementation is tested but not formally verified.
- The Tamarin model abstracts expiry, state preconditions, and the concrete scope algebra.

## AIDB assessment

- Novelty: The central contribution is the composition of exact-call approval, attenuating delegation, gateway-side re-verification, single-use admission, currency checks, and receipts under an adversarial-agent model.
- Usefulness: High for systems that need to distinguish authorization of a broad capability from authorization of one concrete tool call. The design is most useful when an approval source can reliably identify the intended call.
- Confidence: medium
- Recommended action: read
- Rationale: The formalization, explicit assumptions, ablations, attack matrix, fuzzing, concurrency tests, and AgentDojo study provide substantial evidence. Confidence is moderated by the trusted-gateway model, oracle confirmer, single-model/single-run live evaluation, absent combined call-bound baseline, and untested distributed deployment.

## Uncertainties

- **How often real human or automated approvers accept injected calls under realistic workload and fatigue.** — The protocol’s residual attack success is bounded by approval quality, but the paper does not measure that quality.
  - Evidence: [b00185-6dcc73f986] “neither measured for a real approver.”
- **Whether the latency and throughput results transfer beyond one CPython process and one laptop.** — The reported costs may reflect implementation and runtime bottlenecks rather than protocol-level scaling.
  - Evidence: [b00189-8db9113944] “All timing comes from one laptop and one CPython process.”
- **Whether the protocol remains correct and operationally practical with multiple gateways and distributed state.** — Single use and revocation fences are explicitly centralized in the evaluated design.
  - Evidence: [b00051-d44a8afc07] “Distributed revocation, because single use and the fence assume one gateway with one linearizable state store.”
- **Whether effect binding can be obtained for tools whose internal behavior differs from the received call.** — The security claim ends at gateway admission and does not establish the resulting real-world side effect.
  - Evidence: [b00042-6839e27879] “a tool that receives the approved call and then does something else is outside our guarantee.”

## Open questions

- What false-accept and false-reject rates arise with real human, rule-based, or contextual approvers?
- How should approvals, nonces, and revocation fences be coordinated across multiple gateways?
- Can external anchoring provide bounded detection of receipt-log suffix truncation?
- What is the performance and operational cost of caching verified chain prefixes?
- How should unknown-outcome retries be linked to re-approved calls without permitting duplicate side effects?

## Proposed AIDB experiments

- **Hypothesis:** A realistic confirmation workflow preserves most of the security benefit while recovering more utility than the strict oracle confirmer.
  - Baseline: EBDP-plan with the existing oracle confirmer and no defense on the same AgentDojo tasks.
  - Primary metric: Attack success rate paired with benign-task utility and confirmer false-accept rate.
  - Stop condition: Stop if the realistic confirmer’s attack success is not lower than EBDP-auto or if utility falls below the reported EBDP-plan result without a corresponding security improvement.
- **Hypothesis:** A multi-gateway implementation can preserve single-use and revocation-fence guarantees under distributed coordination.
  - Baseline: The current single-gateway implementation with one linearizable nonce store.
  - Primary metric: Duplicate executions and post-revocation executions under concurrent cross-gateway replay and queued workloads.
  - Stop condition: Stop if any permit executes more than once or any request committed after the revocation fence executes.
- **Hypothesis:** External receipt-log anchoring bounds undetected suffix truncation without unacceptable operational overhead.
  - Baseline: The current hash-chained receipt log without external anchoring.
  - Primary metric: Detection rate and detection latency for suffix truncation, together with added storage and publication overhead.
  - Stop condition: Stop if any tested truncation beyond the latest checkpoint remains undetected or if overhead exceeds a predefined deployment budget.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:35.229233+00:00`
- Document SHA-256: `28462bd864fb74e5356ffb61e40c9d5c453f9f025326beab9f690d0f0f4f7826`
- Metadata SHA-256: `afc17dd8b83037f29f34c6261577927eb612850a02bd951467f7e6e55e9d25fc`
- Blocks: 285
- Deterministic repair attempts: 0
