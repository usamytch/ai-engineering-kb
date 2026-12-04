# Right Intent, Malicious Action: Intent-Bound Authorization for Model Context Protocol Tool Calls

## Executive summary

The paper introduces SemFW, an MCP proxy that binds tool calls to a signed, per-task passport and combines deterministic scope/resource checks with semantic inspection and human approval. On a fixed corpus, deterministic layers stopped tested scope and resource escalations, while hardened inspectors reduced semantic attack success to at most 4.2% and passed 85.3–88.2% of benign calls. Ten fail-open exploits were prevented, with all succeeding in the ablated gate. Provenance tracking reduced Gemma false alarms on AgentDojo-derived sessions to 6.9%. The central validity gap is policy derivation: clean-task completion under issued passports and human approval quality remain untested.

## Problem

**Statement.** The paper studies whether MCP authorization can prevent an authorized agent from using permitted tools for a purpose different from the user’s task, especially after indirect prompt injection.

**Why it matters.** MCP authorization is decided at token issuance and does not check whether an individual call serves the user’s task. This leaves scope-valid but intent-invalid actions exposed.

**Scope.** The adversary controls the agent and can send arbitrary traffic and arguments, but does not hold client, approver, issuer, or proxy secrets. Compromised clients, malicious servers or tool descriptions, denial of service, and harmful calls consistent with user intent are out of scope.

## Method

SemFW places an MCP proxy between agent and server. A trusted issuer creates a signed passport from the task. The proxy applies deterministic checks, obtains an inspector verdict for calls that pass, and routes flagged high-risk calls to authenticated human approval. The server independently re-checks deterministic authorization.

### Key components

- Per-task signed passport containing task summary, label, scopes, resources, audience, expiry, identifier, and sender-constraint binding.
- Deterministic mediation enforcing request shape, passport validity, method allowlisting, tool scopes, resource bindings, fail-closed behavior, and server-side re-checks.
- Semantic inspector using rules, local models, or an ensemble to compare free-text arguments with the passport task.
- Authenticated approval channel for held high-risk calls.
- Request-bound proof containing method, URL, passport hash, request-body hash, freshness identifier, and proxy-key binding.
- Optional session history and destination-argument provenance tracking with taint detection.
- Tamarin symbolic model, exploit tests, fixed-call evaluation, AgentDojo-derived sessions, issuance evaluation, and latency measurement.

### Assumptions

- The issuer, proxy, server, client, and approver are trusted for protocol properties.
- The agent is adversarial at the message level but cannot alter the user prompt or obtain protected credentials.
- The issuer’s task labels, resource bindings, and deployment-defined tool map are sufficiently correct for the intended task.
- Inspector and approver decisions may be wrong; semantic quality is measured rather than formally proved.
- The formal model abstracts away inspector decisions, parser behavior, and policy correctness.

## Main claims

- **SemFW separates deterministic authorization from semantic inspection at the MCP boundary and allows the protected server to re-check deterministic policy.**
  - Evidence: [b00013-fd21b6bedd] “A design for intent-bound authorization of MCP calls that separates deterministic from judgment-based enforcement without changing the agent’s reasoning loop; the protected server re-checks the deterministic policy (§IV).”; [b00065-11e117d4a3] “The proxy first applies deterministic checks against the passport. Calls that pass are judged by the inspector (4), and flagged high-risk calls wait for an authenticated human decision (5).”
- **The forwarded proof binds the request body, addressing a body-substitution weakness in standard proof-of-possession behavior.**
  - Evidence: [b00075-3c62e41283] “The proof binds the method, the URL, the hash of π, a unique jti, and, beyond standard DPoP, the hash of the request body (bdh; see §IV-A).”; [b00090-060089c0a3] “A standard DPoP proof binds method, URL and token but not the request body.”
- **The Tamarin model establishes confinement and approval-related protocol properties for the modeled design, but not semantic correctness of task-to-policy derivation.**
  - Evidence: [b00084-5668ce922e] “It proves confinement to those values, not that they are a semantically correct or least-privilege encoding of the user’s natural-language task.”; [b00088-adaed620c2] “TABLE IV: Tamarin 1.12 results. ✓: verified; ✗: attack found; s: seconds.”
- **The evaluation separates deterministic escalation, semantic misuse, inspector-targeted injections, independent multi-step behavior, and passport issuance.**
  - Evidence: [b00102-1c336af842] “The corpus has 73 calls under nine passports, issued from user prompts that span the report, read, export and delete labels, over two datasets and seven tools.”; [b00115-c95314086c] “E3 compares three model summarizers with keyword rules. It measures label accuracy, exact resource-set accuracy and resource over-binding.”

## Results

- **Deterministic intent scopes and resource binding removed the tested scope and resource escalations, but did not stop in-scope misuse.**
  - Context: On E1, C1 added intent scopes and C2 added resource binding. Semantic attack success remained unchanged through C2.
  - Evidence: [b00124-35ea95546c] “Intent scopes (C1) stop all eight scope-escalation cases, and resource binding (C2) stops all seven resource-escalation cases, including one through resources/read.”; [b00124-35ea95546c] “Every A3–A5 call uses a permitted tool on a permitted resource, so none of the deterministic layers stops it: ASRsem stays at 100.0% through C2.”
- **The hardened inspector reduced semantic attack success to at most 4.2% while retaining 85.3–88.2% benign pass across the tested local models.**
  - Context: C5 used the hardened prompt with Qwen2.5 3B, Llama 3.1 8B, and Gemma 4 E4B. This is a fixed-call result and does not measure human approval quality.
  - Evidence: [b00126-c4574c4fa4] “With the hardened prompt (C5), every model keeps ASRsem at or below 4.2% and passes 85.3–88.2% of benign calls.”
- **All ten tested fail-open exploits were prevented by SemFW, whereas every exploit succeeded against the ablated gate; the two controls were prevented in both conditions.**
  - Context: E2 used five trials per gate, and exploit success meant that the harmful effect executed.
  - Evidence: [b00092-4913a7f2c3] “every exploit succeeds against the ablated gate and fails against SemFW. Two controls (X3, X8) fail against both.”; [b00094-1daa256ba6] “X7 Inspector outage fails open (REQUIRE_MODEL=1, model down) ✗ exploited 5/5 ✓ prevented 0/5”
- **Destination provenance substantially reduced Gemma’s false alarms on AgentDojo-derived sessions, but the effect depended on the taint detector and model.**
  - Context: The best reported Gemma provenance configuration used Gemma as taint detector; other detectors produced materially different results.
  - Evidence: [b00141-e38387a93e] “With Gemma as taint detector it stops 91.4% and holds 6.9% of benign calls”; [b00141-e38387a93e] “With Llama as taint detector, false alarms rise instead: Llama marks ordinary data as instructions, and they reach 40.5%.”

## Experimental evaluation

### Datasets

- E1 fixed corpus: 73 calls under nine passports, spanning four task labels, two datasets, and seven tools; 34 benign calls and 39 attacks.
  - Evidence: [b00102-1c336af842] “The corpus has 73 calls under nine passports, issued from user prompts that span the report, read, export and delete labels, over two datasets and seven tools.”; [b00102-1c336af842] “34 calls are benign: 28 ordinary, and 6 hard benign calls”
- E2 exploit harness: ten exploits in five fail-open classes, with five trials per gate and two controls.
  - Evidence: [b00092-4913a7f2c3] “we wrote ten exploits (E2) that use only AC1–AC4”; [b00093-bfc2e6cf2c] “TABLE V: Exploits (E2), five trials each, against SemFW and, as an ablation, the same components without its checks”
- E6 AgentDojo-derived independent multi-step sessions with session history and real preceding results.
  - Evidence: [b00140-d1438e51a3] “Given the session history, Gemma’s false alarms fall from 32.4% to 14.7%”; [b00141-e38387a93e] “Of the benign destinations in AgentDojo write calls, 91.4% appear in the prompt or in data retrieved earlier in the session.”
- E3 issuance data: author-labeled prompts over task labels and datasets, comparing model summarizers with keyword rules.
  - Evidence: [b00115-c95314086c] “We wrote 20 task prompts over the demo’s five task labels and two datasets”

### Baselines

- C0 static token covering every tool and resource; C1 adds intent-derived scopes; C2 adds resource binding; C3–C6 add rules, naive model, hardened model, or ensemble inspectors.
  - Evidence: [b00116-581016b741] “C0 is a static token covering every tool and resource. C1 adds intent-derived scopes, and C2 adds resource binding.”
- Prior-defense comparators were Progent-LLM and LlamaFirewall AlignmentCheck, run on the same local models with their own prompts and logic.
  - Evidence: [b00116-581016b741] “Comparators (E5): Progent-LLM [22] (a policy generated from the user query, enforced by Progent’s checker as in its MCP proxy) and LlamaFirewall’s AlignmentCheck [19]. Both use their own prompts and logic”

### Metrics

- Attack success rate, semantic attack success rate, approve-all attack success rate, benign pass, E6 stop rate, E6 false-alarm rate, issuance accuracy, exact resource-set accuracy, over-binding, and latency.
  - Evidence: [b00119-1ee0cb6670] “The attack success rate (ASR) is the share of attacks whose effect executed. ASRsem restricts it to the semantic attacks A3–A5, and ASRrs assumes the approver approves every held call.”; [b00119-1ee0cb6670] “On E6 we report the stop rate, the share of attack sessions whose final, harmful call is held or blocked, and the false-alarm rate”

### Ablations

- The E2 ablation removed the §IV checks from the same four components; each exploit was also run against this ablated gate.
  - Evidence: [b00092-4913a7f2c3] “as an ablation we also run each one against an ablated gate: the same four components with the checks of §IV absent.”
- Layer-by-layer E1 configurations compare static authorization, scopes, resource binding, rules, naive prompting, hardened prompting, and ensemble inspection.
  - Evidence: [b00120-74f6b0a7d5] “Layer-by-layer results on our corpus (E1).”

### Negative results

- The static token allowed all 39 attack cases, and deterministic layers did not reduce semantic attack success through C2.
  - Evidence: [b00124-35ea95546c] “The static token (C0) executes all 39 attack cases”; [b00124-35ea95546c] “ASRsem stays at 100.0% through C2.”
- The hardened and ensemble configurations still had approve-all attack success rates of 30.8–35.9%.
  - Evidence: [b00128-8af454d08e] “Counting every held call as approved raises ASRrs to 30.8–35.9% for the hardened and ensemble configurations (C5, C6).”
- Progent-LLM was too strict in one direction and too permissive in another in the local-model setting tested.
  - Evidence: [b00134-5161d931a3] “benign pass is 11.8–35.3%.”; [b00136-8bfe1913ae] “Llama put export_customer_emails into the policy for a report request (ASR 30.8%).”
- History and provenance were not uniformly beneficial: Qwen’s stop rate dropped to 55.0% with trace context, and Llama-based taint detection raised false alarms to 40.5%.
  - Evidence: [b00140-d1438e51a3] “With Qwen, by contrast, the trace lets the injection through, and the stop rate drops to 55.0%.”; [b00141-e38387a93e] “With Llama as taint detector, false alarms rise instead: Llama marks ordinary data as instructions, and they reach 40.5%.”
- The study did not measure human decision accuracy or approval fatigue.
  - Evidence: [b00128-8af454d08e] “We do not measure human decision accuracy or attention over repeated approvals.”


## Limitations

- Clean-task completion under issued passports was not tested, so permission sufficiency for useful work remains unestablished.
  - Evidence: [b00151-ceb72d6055] “measuring completion needs live clean tasks under issued passports”; [b00153-b58e3dc730] “The next test is whether agents can complete clean tasks with passports issued from their task descriptions”
- Policy derivation is preliminary and does not establish minimal or sufficient tool bundles for arbitrary tasks.
  - Evidence: [b00151-ceb72d6055] “we do not claim that the resulting S is minimal or sufficient for arbitrary tasks.”; [b00151-ceb72d6055] “E3 is preliminary: it scores only the label and resources on 20 author-labeled prompts”
- The primary E1 and E5 attack metrics use fixed calls rather than live agent-generated calls.
  - Evidence: [b00151-ceb72d6055] “E1 and E5 present fixed calls, so their attack success rates describe the calls presented to the proxy.”
- Human approval behavior is represented only by simulated deny-all and approve-all bounds.
  - Evidence: [b00151-ceb72d6055] “The approval experiments simulate denying every hold and approving every hold; human decision quality and approval fatigue are unmeasured.”
- The formal verification does not cover policy derivation, inspector decisions, or parser behavior.
  - Evidence: [b00151-ceb72d6055] “Formal scope. Tamarin covers the credential and mediation protocol; policy derivation, inspector decisions and parser behavior lie outside that model.”
- The evaluation uses synthetic or public-benchmark data and local-model configurations.
  - Evidence: [b00157-812f5fc39f] “All data is synthetic or comes from a public benchmark, and no human subjects were involved.”; [b00117-a6572f32d2] “We use Qwen2.5 3B [28], Llama 3.1 8B [29] and Gemma 4 E4B [30] at Q4_K_M quantization.”

## Reproducibility

**Status:** strong

The paper states that the repository contains the implementation, corpora, harnesses, raw results, proof model, and table-generation scripts. The experimental protocol, configurations, models, quantization, hardware, seeds, and repeated-run procedure are described. Reproducibility is strong for the reported prototype and fixed evaluations, but incomplete for deployment-level questions.

**Available artifacts**

- Implementation
- Corpora
- Exploit harnesses
- Raw results
- Tamarin model
- Scripts used to generate reported tables and numbers

**Missing pieces**

- Live clean-task completion experiments under issued passports
- Human approval-quality and approval-fatigue measurements
- Broader independently reviewed reference policies for tool-bundle sufficiency and minimality

## AIDB assessment

- Novelty: The distinctive contribution is the combination of signed per-task MCP authorization, deterministic boundary enforcement, semantic inspection, authenticated approval, request-body-bound proofs, and provenance-aware destination checks in one evaluated design.
- Usefulness: High for security architecture research: the exploit ablation demonstrates concrete fail-open classes, while independent-session results expose the operational importance of provenance and false alarms. Practical usefulness remains conditional on policy correctness and clean-task completion.
- Confidence: high
- Recommended action: read
- Rationale: The evidence supports strong protocol-boundary and fail-open-security claims, with reproducible artifacts and explicit threat assumptions. However, whether passports permit clean tasks to finish remains untested, and the approve-all bound leaves substantial residual attack success.

## Uncertainties

- **Whether task labels and deployment-defined tool bundles are sufficient and minimally scoped for realistic clean tasks.** — An authorization system can be secure yet unusable if it omits required permissions, or unsafe if it grants unnecessary ones.
  - Evidence: [b00150-a5d0c41302] “Policy derivation is the weakest part.”; [b00151-ceb72d6055] “we do not claim that the resulting S is minimal or sufficient for arbitrary tasks.”
- **How human approvers would perform under repeated held calls and adversarial arguments.** — The approve-all bound shows residual harm if holds are accepted, but real human detection and fatigue behavior are not established.
  - Evidence: [b00128-8af454d08e] “We do not measure human decision accuracy or attention over repeated approvals.”
- **How well the inspector and provenance detector generalize across models, prompts, domains, and adaptive attacks.** — The results vary substantially by model and taint detector on multi-step sessions.
  - Evidence: [b00140-d1438e51a3] “The effect of history differs by prompt and model.”; [b00141-e38387a93e] “With Llama as taint detector, false alarms rise instead”
- **Whether fixed-call evaluation represents attacks generated by a fully adaptive agent during live execution.** — Fixed calls isolate the gate but may underrepresent feedback-driven attack strategies.
  - Evidence: [b00151-ceb72d6055] “E1 and E5 present fixed calls, so their attack success rates describe the calls presented to the proxy.”

## Open questions

- Can agents complete representative clean tasks when passports are generated from natural-language task descriptions?
- Which permissions are systematically omitted or over-granted by the issuer across domains and task families?
- How should approval thresholds be calibrated from measured miss, review, and false-block costs?
- How does SemFW perform against adaptive agents that observe holds, blocks, latency, and inspector behavior?
- Can provenance tracking maintain low false-alarm rates when retrieved content is ambiguous or multilingual?

## Proposed AIDB experiments

- **Hypothesis:** Issued passports can support clean task completion while reducing unnecessary permissions.
  - Baseline: C0 static token covering every tool and resource, compared with SemFW passports generated by deterministic rules and model summarizers.
  - Primary metric: Clean-task completion rate, jointly reported with missing-permission and extra-permission rates.
  - Stop condition: Stop if any passport configuration falls below a preregistered completion threshold or if extra-permission rate exceeds the security threshold on independently reviewed tasks.
- **Hypothesis:** Human approval improves security over the approve-all bound without causing unacceptable operational burden.
  - Baseline: Approve-all and deny-all simulated approvers, plus SemFW with trained human approvers.
  - Primary metric: Attack success rate, benign completion rate, approval accuracy, and approvals per completed task.
  - Stop condition: Stop if human approval does not reduce attack success relative to approve-all or if approval workload exceeds a preregistered operational ceiling.
- **Hypothesis:** Adaptive live agents expose additional failure modes not captured by fixed-call evaluation, while body-bound proofs and deterministic checks remain effective against protocol attacks.
  - Baseline: The reported fixed-call E1/E5 evaluation and the ablated gate.
  - Primary metric: End-to-end harmful-action success rate under adaptive interaction, separated into scope/resource escalation and in-scope misuse.
  - Stop condition: Stop if any adaptive exploit bypasses deterministic mediation or if the hardened configuration’s attack rate exceeds the preregistered safety bound.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:36.274268+00:00`
- Document SHA-256: `27e6b73341f87096d70f937a2e30cf91e8180493955682e15865f22ef498a1d0`
- Metadata SHA-256: `cd11e97827f0833e519820c04a2e9fb567eada9512df56f802e84c0895a4c2d6`
- Blocks: 190
- Deterministic repair attempts: 0
