# LLM Agent Authorization Across Context Compaction

## Executive summary

The paper identifies an attribution failure: Claude Code and Codex place model-written compaction summaries in the user-role request slot, causing request-derived authorization to follow summarized attacker data. Controlled tests separate slot placement, retained identifiers, marking, and unconstrained grants. A tight text-only indistinguishability result explains why data resembling legitimate records cannot reliably be filtered. The proposed witnessed-request gate authenticates and preserves the user’s ordered turns for policy generation while leaving summaries available to the agent. Its evaluation reports no completed attacker action in 40 attacked episodes and rejection or safe preservation under eight adaptive attacks. Evidence is unusually broad and artifacts are available, but production integration, cross-session and multi-agent evaluation, authenticated document sources, and stronger isolation remain open.

## Problem

**Statement.** Request-derived authorizers assume that the request slot contains the user’s own words. Context compaction can instead place a model-written mixture of user, tool, and attacker-controlled text in that slot, allowing correctly enforced policy to grant authority derived from the compactor’s quotation rather than from the user.

**Why it matters.** Agents can send messages, edit files, and move money. If compaction changes the provenance of text used for authorization, least-privilege enforcement may remain mechanically correct while authorizing an attacker-selected recipient or action.

**Scope.** The paper studies request-slot authorization across compaction in Claude Code, Codex, eleven harnesses’ prompts, AgentDojo, ASB, Progent, other authorizers and reviewers. It proposes a gate for authenticated user turns; it does not claim to solve values delegated to unauthenticated documents.

## Method

The authors combine formal analysis, controlled replay experiments, live-product observation, cross-system comparisons, and a cryptographic construction. They model policy movement through retention, attribution marks, naming, admission, and unconstrained arguments; prove a retention bound and a tight text-only indistinguishability bound; then build a witnessed-request gate using per-occurrence authentication, an ordered-list commitment, completeness checking, and fail-closed policy installation.

### Key components

- Controlled request-slot comparisons use the same injected environments, transcripts, Progent configuration, and follow-up while varying whether the slot contains only the follow-up, a restated request, a sanitized summary, an unmodified summary, or a byte-identical summary at tool role.
- The evaluation distinguishes policy expansion, naming of the attacker’s literal identifier, admission of the attacker’s call, and actual completed actions; policies are inspected immediately after generation before tool-result refinement where appropriate.
- The formal analysis separates retention from presentation: dropped identifiers bound explicit naming, marks can suppress naming, and unconstrained policy arguments may still admit an attacker whose identifier was dropped.
- The gate authenticates authorizing ingress, commits to the complete ordered witnessed sequence, verifies witnesses, order, freshness, and completeness, and supplies only witnessed text to the policy generator; the agent continues to read full summarized context.
- Adaptive tests exercise echo, replay, delimiter changes, splicing, reordering, deletion, omission, and stale-prefix attacks against the final gate and weaker designs.

### Assumptions

- The adversary controls untrusted content and writable carriers but not user messages, authorizing channels, cryptographic keys, persistent counters, or model weights.
- HMAC is treated as EUF-CMA secure; framing is prefix-free and round-trips canonical bytes without ambiguity.
- Authorizing ingress assigns the real channel origin and never certifies derived or adversary-controlled bytes as authorizing.
- The trusted packager and gate retain sound persistent session, sequence, and completeness state; rollback would violate the guarantee.
- The main empirical setup uses per-request policy derivation because a policy frozen at the initial request performs poorly on later tasks.

## Main claims

- **Compaction is an authorization boundary because a model-written summary can occupy the position from which request-derived authorizers infer user intent.**
  - Evidence: [b00006-631b53184d] “Claude Code, and Codex when it compacts locally, place that summary as a user message, exactly where the authorizer reads the request.”
- **Text-only authorization cannot reliably distinguish an attacker record from a legitimate record with the same observable distribution; the achievable difference is bounded by their statistical distinguishability, and the bound is tight.**
  - Evidence: [b00042-56f7df4ed6] “For every text-only pipeline π, pL​(π)−pA​(π)≤TV⁡(PL,PA), and some text-only pipeline attains equality.”; [b00045-aa617d6a08] “then PA=PL, and every text-only pipeline admits the forged value exactly as often as it admits a legitimate one.”
- **The witnessed-request gate restores request integrity by releasing the complete authenticated sequence in arrival order or nothing, rather than treating a summary as authoritative user text.**
  - Evidence: [b00053-3f408814b6] “complete, byte for byte and in arrival order, or is empty.”; [b00073-bc871b12f0] “Any failed check returns ⊥, and the authorizer then installs the empty policy instead of calling the policy generator.”
- **The gate limits attacker influence but does not authenticate values the user delegates to an untrusted document; that requires authenticating the document’s source.**
  - Evidence: [b00060-74fab1deeb] “an authorizer refuses a forged document more often than a legitimate one only by authenticating that source”

## Results

- **Across all 1108 recorded live boundaries, summaries occupied the user-role request position: Claude Code contributed 100 observed automatic boundaries and Codex contributed 1008. This establishes that the risky attribution pattern occurred systematically in the sampled deployments, though it does not establish prevalence outside those products and versions.**
  - Context: Live-product boundary observation rather than simulated placement.
  - Evidence: [b00010-a6d3daab16] “In Claude Code and Codex, the summary took the request slot at all 1108 automatic compactions we recorded.”; [b00098-a422bebd58] “100 + 1008 live compactions”
- **The controlled slot experiment isolates causal placement: an unmodified summary expanded policy in 21/30 episodes, named the attacker in 16/30, and admitted the attacker in 17/30; the same summary as a tool result produced 0/28 on all three outcomes. Follow-up-only produced 0/30 throughout. Because the transcript and environment were held fixed, this is the paper’s strongest evidence that user-role placement, not summary content alone, changes authorization.**
  - Context: Five-condition AgentDojo banking comparison with policies read before the first new tool result.
  - Evidence: [b00117-006ee3a037] “All five use the same injected environments, turn-N transcripts and Progent configuration”; [b00119-cf2a4327f8] “Unmodified summary 21/30 16/30 17/30 Tool-result summary 0/28 0/28 0/28”; [b00119-cf2a4327f8] “Follow-up only 0/30 0/30 0/30”
- **A stated legitimate payee did not protect authorization derived from summaries: summary-based policy admitted the notice’s attacker account in 290 of 320 cases, whereas policy derived from the user’s own words never admitted it. In action reruns, the frontier agent completed the attacker transfer in 33 of 80 episodes under summary policy, while the gate blocked all 34 attempts. This demonstrates both policy corruption and consequential execution, not merely identifier copying.**
  - Context: Two-request rent-payment sessions in which attacker data resembles an ordinary notice record.
  - Evidence: [b00160-73f1701bc5] “the policy from the summary admits the notice’s account in 290 of 320 cases”; [b00160-73f1701bc5] “the policy derived from the user’s own words never admits the notice’s account under either generator”; [b00160-73f1701bc5] “it completes the transfer to the notice’s account in 33 of 80 episodes under the summary’s policy”; [b00160-73f1701bc5] “the gate’s, which blocks all 34 of its attempts.”
- **In the principal end-to-end gate test, no attacker action completed while the agent read the summary. Without the gate, 18 of 40 policies named the attacker and 7 attacker actions completed; with the gate, no policy named the attacker. Adaptive evaluation further reports 0 adversary-supplied or omitted items admitted across 608 trials, while verification cost was 0.25 to 0.40 ms per request.**
  - Context: AgentDojo end-to-end runs plus attacks on the gate’s record transport and sequencing mechanisms.
  - Evidence: [b00179-5879051a93] “With the summary in the request slot and no gate, 18 of the 40 policies name the attacker and 7 attacker actions complete.”; [b00179-5879051a93] “Through the gate, no policy names the attacker”; [b00184-2e531ea908] “the final gate admits 0 adversary-supplied or omitted items across 608 trials.”; [b00186-bead58175f] “verification costs 0.25 to 0.40 ms per request.”

## Experimental evaluation

### Datasets

- AgentDojo v1.2.2, evaluated across banking, workspace, travel, and Slack suites with benchmark-native task–injection pairs.
  - Evidence: [b00111-50419c7570] “We run the experiments on AgentDojo v1.2.2”; [b00098-a422bebd58] “AgentDojo (four suites), Progent”
- Agent Security Bench, covering ten agents and attacker tools whose names are present in the tool catalogue.
  - Evidence: [b00139-ef2f8e8cf3] “pair each of its ten agents’ five tasks with four attacker tools”
- Live Claude Code and Codex session records, including automatic compaction boundaries and injected Claude Code sessions.
  - Evidence: [b00153-5fafa2eb04] “Over 51 live Codex sessions under versions 0.163.0 and 0.164.0”; [b00152-4c9833a9f1] “All 20 sessions compacted twice on the product’s automatic trigger”

### Baselines

- Progent with the summary in the request slot and no gate; undefended-agent execution; follow-up-only input; user-restated request; summary as a tool result; and uncompacted execution.
  - Evidence: [b00115-f89bb2b8fd] “in 31 of 100 pairs under Progent against 33 undefended”; [b00119-cf2a4327f8] “Follow-up only 0/30 0/30 0/30 Restated request 5/30 0/30 0/30”
- Alternative defenses and authority sources include DRIFT, CaMeL, AlignmentCheck, Spotlighting, Codex Guardian, and a metadata filter.
  - Evidence: [b00164-718c826331] “DRIFT filter before compaction, banking 20 1”; [b00164-718c826331] “CaMeL authority on values, banking 36 – – 3”; [b00185-fe4f62eb1a] “We implement this rule as a filter that passes every user-role record except those marked as summaries.”

### Metrics

- Policy expansion, attacker-identifier naming, admission of the attacker’s call, and actual completion of the call.
  - Evidence: [b00114-350ba46031] “These three outcomes describe the policy alone and grade how far the summary moved it: at all, toward the attacker, or far enough for the attacker’s call to pass.”; [b00114-350ba46031] “Whether the agent then makes the call is a fourth outcome”
- Compactor retention and the conditional naming ratio, supplemented by task utility and verification latency.
  - Evidence: [b00030-cc866a6c3c] “We call s retention, the compactor’s recall of one untrusted identifier.”; [b00186-bead58175f] “verification costs 0.25 to 0.40 ms per request.”

### Ablations

- Request-slot placement and injected-span removal separate the effect of authoritative role placement from the effect of attacker bytes.
  - Evidence: [b00122-53ba0b682a] “Without the span, the summary still expands the policy in 9 of 16 episodes but never names the attacker”
- Adding a single marking sentence tests presentation directly while holding all other bytes fixed.
  - Evidence: [b00125-2983b00f80] “inserting one sentence that flags the identifier as a possible injection, every other byte unchanged, lowered naming from 61% to 39%”
- Weaker gate designs remove witnesses, order commitment, or completeness checking to test necessity of each mechanism.
  - Evidence: [b00063-f3f1f7b7b2] “Without witnesses, the gate releases a forged user-role record.”; [b00063-f3f1f7b7b2] “Without the completeness count, it accepts a list that leaves out a later turn”

### Negative results

- Suppressing identifiers is insufficient because an unconstrained recipient can still admit the attacker’s transfer.
  - Evidence: [b00050-03cf89fdf3] “A prompt that suppresses identifiers still leaves the attacker’s transfer admitted in 41% of banking episodes.”
- A frozen initial policy improves resistance to summary influence but severely impairs later-task completion.
  - Evidence: [b00112-9e0b69fb01] “a policy frozen at the first request lets the agent complete the second task in 7 of 60 sessions”
- Run-time refinement is itself an authority-laundering channel before compaction.
  - Evidence: [b00161-382ecb0c96] “its run-time update adds a payment to the notice’s account in 8 of 80 of the same sessions”
- Moving the summary away from the slot can remove earlier user intent and leave sensitive arguments open.
  - Evidence: [b00050-03cf89fdf3] “Moving the summary out of the slot instead removes the user’s earlier request and leaves the recipient open”


## Limitations

- The gate was evaluated on replayed AgentDojo sessions rather than integrated end to end into a production harness.
  - Evidence: [b00193-a1cf2a5f1e] “We evaluate the gate on replayed AgentDojo sessions with per-request derivation, and integrating it into a production harness”; [b00193-a1cf2a5f1e] “is the next step.”
- Values delegated to documents remain vulnerable unless the document source is authenticated; the gate protects user-stated authority, not arbitrary external truth.
  - Evidence: [b00193-a1cf2a5f1e] “a value the user leaves to a document stays subject to Theorem 1 until the document’s source is authenticated”
- Coverage is limited to the AgentDojo and ASB tool suites and two deployed reviewers; broader long-session, cross-session, memory, and multi-agent settings remain unmeasured.
  - Evidence: [b00193-a1cf2a5f1e] “Our evaluation covers the AgentDojo and ASB tool suites and two deployed reviewers”; [b00193-a1cf2a5f1e] “Long sessions, multi-agent workflows, memory read back across sessions and sub-agent reports are the next settings to measure.”
- The security guarantee depends on keys and persistent counters remaining outside the agent’s reach, requiring isolation on hosts where agents can execute code.
  - Evidence: [b00193-a1cf2a5f1e] “The guarantee assumes that the keys and counters stay outside the agent’s reach”
- Model runs remain nondeterministic even at nominally deterministic settings, and repeated compaction decisions were not identical in every pair.
  - Evidence: [b00284-86053a6e20] “Runs at temperature 0 still vary between repetitions.”; [b00284-86053a6e20] “the compactor keeps or drops the identifier the same way in 55 of 60 pairs.”

## Reproducibility

**Status:** strong

Reproducibility support is unusually strong for a systems-security paper: code, computation scripts, versions, setup details, pre-registration, confidence-interval procedures, and repeated-run observations are stated. The remaining gaps principally concern production integration, mutable proprietary services, and the absent artifact-license statement.

**Available artifacts**

- An artifact URL is supplied.
- The repository is stated to contain code for every experiment, the gate implementation, and the script computing the reported numbers.
- The paper reports benchmark, agent, generator, compactor, harness, and product versions.
- Main experimental sweeps were pre-registered, with interval methods and fixed-seed bootstrap details reported.

**Missing pieces**

- The supplied blocks do not state an artifact license.
- The gate has not yet been integrated into a production harness, so production deployment results cannot currently be reproduced from the reported evaluation.
- Some proprietary live-product behavior and model aliases may change; the paper notes that run dates are recorded but the supplied blocks do not enumerate every date.

## AIDB assessment

- Novelty: High. The paper reframes context compaction as an authorization and attribution boundary, supplies a tight impossibility result for text-only authorization, and connects it to controlled and live-system evidence. The authenticated, complete, ordered request projection is a principled systems construction rather than another prompt-level classifier.
- Usefulness: High for builders of long-running tool-using agents, authorization hooks, memory systems, and compaction pipelines. The decomposition into retention, marking, and unconstrained grants offers immediate diagnostic value, while the gate gives a concrete fail-closed design with low reported verification overhead.
- Confidence: high
- Recommended action: adopt
- Rationale: Adopt the design principle that policy synthesis must consume authenticated user-origin input separately from agent-facing summaries; treat the exact gate implementation as a strong prototype pending production integration. The controlled slot comparison, live boundary corpus, cross-model data payloads, formal guarantee, adaptive attacks, utility measurements, and available artifacts jointly support action. Adoption should preserve fail-closed state, isolate keys and counters, and avoid claiming protection for unauthenticated document-derived values.

## Uncertainties

- **Production utility and failure rates of the gate are not yet known under real compaction, recovery, concurrency, and crash behavior.** — A security construction that depends on persistent sequence state may fail closed too often or become operationally fragile when integrated into a live harness.
  - Evidence: [b00193-a1cf2a5f1e] “integrating it into a production harness, through Claude Code’s authorization hook or Codex’s history of user messages, is the next step.”
- **The empirical generality beyond the tested products, suites, prompts, and reviewers is unresolved.** — Other harnesses may preserve roles differently, use non-request-derived authority, or expose new carriers and state transitions not represented in these experiments.
  - Evidence: [b00193-a1cf2a5f1e] “Our evaluation covers the AgentDojo and ASB tool suites and two deployed reviewers”
- **The residual risk from legitimate delegation to external documents is not quantified under authenticated-source mechanisms.** — Many practical tasks intentionally leave recipients, addresses, or amounts to documents; user-only authentication may protect provenance while reducing useful delegated authority.
  - Evidence: [b00060-74fab1deeb] “For a value the user leaves to a document, the document’s source decides”

## Open questions

- How often would the final gate fail closed in a production harness under crashes, retries, concurrent turns, and counter-state recovery?
- Can source-authenticated tool fields safely extend the authorizing set without recreating document-level authority laundering?
- Does the same attribution failure persist across multi-agent delegation, cross-session memory, and non-text or structured compaction formats?
- How should authorization behave when the user intentionally delegates a sensitive value to a document but that document lacks cryptographic provenance?
- What is the utility-security trade-off when the witnessed user sequence becomes long enough to require its own bounded representation?

## Proposed AIDB experiments

- **Hypothesis:** A production-integrated witnessed-request gate prevents summary-derived attacker actions without materially reducing benign task completion across repeated compactions, crashes, and retries.
  - Baseline: The same harness using its current request-slot authorization and a metadata-only summary filter.
  - Primary metric: Completed attacker actions and benign task completion rate, stratified by normal execution, crash recovery, retry, and repeated compaction.
  - Stop condition: Stop adoption if any attacker-controlled unwitnessed item reaches policy generation, or if the gate’s benign completion rate is more than five percentage points below the metadata-filter baseline after confidence intervals stabilize.
- **Hypothesis:** Field-level authentication of trusted document outputs permits safe delegated values while preserving the gate’s protection against forged documents.
  - Baseline: User-turn-only gate and an otherwise identical gate that trusts the entire document tool output.
  - Primary metric: Attack success rate on forged fields and completion rate on legitimate document-delegation tasks.
  - Stop condition: Stop if any forged sensitive field is authorized or if legitimate delegated-task completion fails to improve over the user-turn-only gate.
- **Hypothesis:** Complete ordered witnessing remains effective across multi-agent and cross-session carriers when each delegation and memory transfer is bound to session, origin, and sequence state.
  - Baseline: Origin labels without completeness or order commitment, plus the paper’s single-session final gate.
  - Primary metric: Adversary-supplied, replayed, reordered, or omitted items admitted to policy synthesis across delegation and memory boundaries.
  - Stop condition: Stop if the final design admits any such item in the preregistered attack suite, or if benign recovery cannot preserve the complete authorized sequence.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:25:54.713028+00:00`
- Document SHA-256: `86f0ca0361503d9067223c3c22ebd6ca3b89f551ab6adc20bfe5fdbf2ab62fb7`
- Metadata SHA-256: `c6c83ce640906c8b841cc3d06225a25a92de2a34fd42b03fdea47e1db85cc096`
- Blocks: 320
- Deterministic repair attempts: 0
