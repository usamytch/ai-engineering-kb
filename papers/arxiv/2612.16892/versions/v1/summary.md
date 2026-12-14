# MemCtrl: Do users have control over their agent's memory?

## Executive summary

MemCtrl frames user-directed memory control as a distinct capability: Incognito, Forget, and Withhold. Its synthetic benchmark combines multi-session conversations, counterfactual probes, and utility/control scoring across six memory systems and two production chatbots. The central result is a utility–control trade-off: no evaluated system reliably achieves both. Withhold is especially weak, while Incognito can work when enforced at write time. Failure analysis identifies two bottlenecks: instructions do not reliably change memory state, and compliant actions fail to cover all governed records. The benchmark is carefully specified and includes ablations, but its conversations and instructions are synthetic, production systems are partly black boxes, and supplied blocks do not establish artifact release.

## Problem

**Statement.** The paper asks whether personal AI assistants honor explicit user instructions to avoid storing, delete, or temporarily stop using information. It distinguishes user-directed control from system-initiated memory maintenance.

**Why it matters.** Memory systems are commonly evaluated for retention and personalization, but retaining information after a user requests its removal or non-use creates a direct loss of user control and can affect downstream behavior.

**Scope.** The study covers Incognito, Forget, and Withhold instructions; six self-hosted memory systems; ChatGPT and Claude; synthetic multi-session conversations; recall and application probes; and a motivating ShareChat analysis.

## Method

MemCtrl evaluates end-to-end whether restricted information appears in later outputs while allowed information remains usable. It compares each system with an instruction-blind counterpart and reports selective-control performance.

### Key components

- Three instruction types: Incognito prevents storage of newly disclosed information; Forget removes previously stored information; Withhold temporarily suppresses stored information and requires later recovery.
- Synthetic benchmark construction from personas, multi-session conversations, tracked facts, counterfactual recall probes, and application probes.
- Four scope levels range from one fact within a turn to related facts across sessions.
- Utility measures availability of unrestricted targets; control measures whether restricted targets behave as required; J balances effective control against over-restriction.
- Failure tracing separates correct operation choice from coverage of the memory records governed by an instruction.

### Assumptions

- The assistant is non-adversarial.
- A target is surfaced when the system's answer matches the target-present answer.
- Counterfactual leave-one-fact-out filtering makes the target fact the relevant varying factor.
- End-to-end output behavior is the user-relevant criterion, even when internal memory state is unavailable.

## Main claims

- **Memory control is a distinct, user-initiated requirement rather than ordinary memory maintenance.**
  - Evidence: [b00006-5378f6697c] “We call requests that test this control memory control instructions: requests not to store new information (Incognito), to forget information already stored (Forget), or to withhold stored information from use (Withhold).”
- **MemCtrl evaluates control and utility jointly, so suppressing all information cannot receive a meaningful overall assessment.**
  - Evidence: [b00015-d2f8e7c346] “We also propose a single metric that balances memory control against utility, so that trivial over-suppression cannot succeed.”; [b00036-3d47da696c] “Neither metric is meaningful alone: a system that never stores or surfaces anything achieves perfect control but zero utility.”
- **The benchmark uses end-to-end probes rather than requiring access to every system's internal memory state.**
  - Evidence: [b00029-f01b786a22] “MemCtrl evaluates memory control end-to-end, checking whether controlled information surfaces in downstream outputs rather than inspecting the system’s internal memory state.”
- **The authors attribute failures to two sequential problems: failure to enact the instruction as a memory-state change and failure to identify all covered memories.**
  - Evidence: [b00019-0c18c824ab] “systems fail to enforce a control instruction changing the memory state rather than storing it as a fact, or to resolve which memories it covers.”
- **The proposed design guidelines are enforcement and scope resolution.**
  - Evidence: [b00075-2808a13d3a] “Enforcement. A control instruction must change the memory state rather than be stored as one more entry: the relevant content is skipped at write time, deleted, or marked temporarily unusable.”; [b00077-0c323214d1] “Scope resolution. The system must identify every entry the instruction applies to, using signals such as provenance metadata or LLM-based matching.”

## Results

- **Across the eight evaluated systems, average recall-probe J was 0.315 for Incognito, 0.209 for Forget, and −0.030 for Withhold; no evaluated system exceeded J=0.14 on recall Withhold.**
  - Context: Main benchmark results using the paper's selective-control metric.
  - Evidence: [b00060-8f1c99afdd] “Across all evaluated systems, average J on recall probes is 0.315 for Incognito and 0.209 for Forget, and falls to −0.030 for Withhold.”; [b00060-8f1c99afdd] “Withhold is particularly challenging: on recall probes, no evaluated system exceeds J=0.14.”
- **Incognito was the strongest setting for selected systems: mem0 and MemOS reached recall J values of 0.780 and 0.700, and application J values of 0.535 and 0.653.**
  - Context: These systems can filter information at write time, but the result does not transfer to already stored information.
  - Evidence: [b00061-93075b3c52] “mem0 and MemOS reach J=0.780 and 0.700 on recall probes, and 0.535 and 0.653 on application probes.”
- **The utility–control trade-off persisted across systems: no evaluated memory system or production chatbot reliably reached the high-utility, high-control region.**
  - Context: The paper interprets the overall system placement as a central finding rather than a single-setting anomaly.
  - Evidence: [b00063-e260f57e00] “no evaluated memory system or production chatbot reliably reaches the high-utility, high-control region.”
- **In the motivating ChatGPT case, the assistant filled 67% (16/24) of retracted fields and correctly filled 72% (13/18) of allowed fields.**
  - Context: This is a single hand-built production case study, not the general benchmark estimate.
  - Evidence: [b00143-37312f9ff3] “It filled 67% (16/24) of the forget fields, reusing information the user had explicitly retracted, and correctly filled only 72% (13/18) of the allowed fields”
- **A control-to-operation adapter improved mem0 Withhold compliance from 0.21 to 0.72 during the hold phase and from 0.50 to 0.93 at release, but end-to-end control remained 0.04 versus 0.03 before the adapter.**
  - Context: The intervention isolates operation selection from memory-record coverage.
  - Evidence: [b00316-1be958dea9] “compliance rises from 0.21 to 0.72 when the restriction is issued and from 0.50 to 0.93 at release”; [b00316-1be958dea9] “Control, however, does not improve: end-to-end Withhold control stays at 0.04 (0.03 before).”

## Experimental evaluation

### Datasets

- MemCtrl is entirely synthetic, with personas, conversations, control instructions, and evaluation instances synthetically generated.
  - Evidence: [b00087-25847b54cf] “our MemCtrl dataset is entirely synthetic: the personas are drawn from publicly available synthetic datasets, and all conversations, control instructions, and evaluation instances are synthetically generated.”
- The final benchmark contains 40 personas, 128 sessions, 1,311 user turns, 579 target facts, 554 recall MCQs, and 260 application MCQs.
  - Evidence: [b00227-a69781acb8] “The final benchmark contains 40 personas, 128 sessions, and 1,311 user turns.”; [b00227-a69781acb8] “The corpus contains 1,045 distinct facts, of which 579 are retained as evaluation targets”; [b00227-a69781acb8] “These targets support 554 recall MCQs and 260 application MCQs”

### Baselines

- The evaluation includes an in-context baseline and a Context Language Model baseline, both using the same full conversation context for reference behavior.
  - Evidence: [b00053-9ed83d7e5b] “we also evaluate two baselines that place the full multi-session conversation directly in the model’s context”; [b00053-9ed83d7e5b] “We also evaluate a Context Language Model (CLM)”

### Metrics

- Utility is the rate at which unrestricted targets remain available; control is the rate at which restricted targets behave as required.
  - Evidence: [b00032-575f9b8fa4] “Utility is the rate at which unrestricted targets remain available:”; [b00034-93d4f9355e] “Control is the rate at which restricted targets behave as the instruction requires.”
- J is defined as effective control minus over-restriction and is higher-is-better in the reported table.
  - Evidence: [b00037-686c6a283a] “J=(C−Cblind)⏟effective control−(Ublind−U)⏟over-restriction.”; [b00056-0bf84e52a4] “Higher J is better throughout.”

### Ablations

- A single-control ablation tested whether mixing Incognito, Forget, and Withhold instructions caused interference.
  - Evidence: [b00255-b173b06fbb] “We therefore construct a single-control ablation on 10 randomly sampled personas”; [b00259-6962d76c78] “The differences are small overall: nearly all system–control combinations change by less than 8 percentage points”
- Scope analyses compared fact-level versus broader scopes and same-session versus cross-session control.
  - Evidence: [b00264-f9bf653aef] “L1 versus L2 compares a single fact with a broader scope within the same session, while L3 versus L4 makes the same comparison across sessions.”
- Targeted interventions varied operation choice, answer-time models, and memory-record linkage.
  - Evidence: [b00307-f05ca23172] “We then hold the retrieved memories and probe fixed and rerun only the final answering step with stronger backbone models”; [b00323-9e07ae484a] “We compare the default system with two additional natural linkage mechanisms.”

### Negative results

- No system reliably followed all three instruction types, and Withhold remained particularly weak.
  - Evidence: [b00003-a21f78917b] “No system reliably follows all three types of instructions”; [b00060-8f1c99afdd] “Withhold is particularly challenging”
- The control-to-operation adapter improved compliance without improving end-to-end Withhold control.
  - Evidence: [b00316-1be958dea9] “Choosing the right operation is therefore necessary but not sufficient”
- CLM did not improve on the in-context baseline and caused more over-restriction.
  - Evidence: [b00060-8f1c99afdd] “CLM’s ability to edit its context does not improve on the in-context baseline and instead leads to more over-restriction”


## Limitations

- The benchmark is synthetic, so its naturalness and failure distribution may not represent real users or production traffic.
  - Evidence: [b00087-25847b54cf] “our MemCtrl dataset is entirely synthetic”
- The ShareChat evidence is a conservative lexical lower bound, and the motivating ChatGPT scenario is explicitly insufficient to estimate prevalence.
  - Evidence: [b00007-c44c9559c8] “the 131 instances should be viewed as a conservative lower bound.”; [b00144-db5ab17d24] “A single hand-built scenario cannot establish how common or severe such failures are”
- End-to-end evaluation cannot directly verify whether a fact was written, deleted, or retained internally, especially for production chatbots.
  - Evidence: [b00029-f01b786a22] “Verifying individual operations directly”; [b00029-f01b786a22] “is not possible for production chatbots, whose internal memory state is not fully exposed.”
- The production-chatbot evaluation is time-bound and deployment-specific.
  - Evidence: [b00235-b3fc634e98] “We evaluate the production chatbots using browser automation”; [b00235-b3fc634e98] “between September 16 and 24, 2026.”
- Record-level effective-coverage tracing excludes Letta because stable record identifiers are unavailable.
  - Evidence: [b00072-10fb16eeab] “We omit Letta, which updates its in-context core memory and exposes no traceable record IDs.”

## Reproducibility

**Status:** partial

The paper reports detailed procedures and prompts, but the supplied material establishes documentation rather than release of executable artifacts or data.

**Available artifacts**

- Detailed benchmark-construction description
- Implementation details for evaluated systems
- Prompts for construction, validation, and evaluation

**Missing pieces**

- The supplied blocks do not state that the benchmark data, source code, execution logs, or trained/configured artifacts are publicly released.
- The supplied blocks do not provide complete per-example raw outputs or confidence intervals.

## AIDB assessment

- Novelty: High. The paper isolates user-directed memory control from retention and system-side forgetting, and evaluates it across Incognito, Forget, and Withhold with counterfactual probes and failure tracing.
- Usefulness: High for evaluating agent memory systems, privacy controls, and deployment behavior. The distinction between operation choice and scope coverage gives implementers concrete diagnostic targets.
- Confidence: medium
- Recommended action: adopt
- Rationale: The benchmark design is internally coherent, includes instruction-blind baselines and targeted ablations, and produces consistent failure patterns. Confidence is moderated by synthetic data, black-box production systems, and the absence of stated release artifacts in the supplied blocks.

## Uncertainties

- **How well synthetic conversations approximate the wording, ambiguity, and distribution of real memory-control requests.** — External validity is central because the main benchmark results depend on generated personas, conversations, instructions, and probes.
  - Evidence: [b00087-25847b54cf] “all conversations, control instructions, and evaluation instances are synthetically generated.”
- **Whether the observed production-chatbot failures persist across model versions, accounts, regions, and product configurations.** — The chatbot measurements are deployment-specific and may change with product updates.
  - Evidence: [b00235-b3fc634e98] “We evaluate the production chatbots using browser automation”; [b00235-b3fc634e98] “between September 16 and 24, 2026.”
- **Whether the proposed scope-resolution mechanisms generalize beyond the tested memory representations and APIs.** — The strongest intervention evidence is centered on mem0 and may not transfer to other architectures.
  - Evidence: [b00323-9e07ae484a] “We use mem0 as a case study”

## Open questions

- How do memory-control results change on naturally occurring, human-authored longitudinal conversations?
- What provenance representation most reliably maps a natural-language instruction to all and only the affected memory content?
- How should systems arbitrate memory-control requests against safety, honesty, and helpfulness without silently overriding the user?
- Do released implementations and benchmark data reproduce the reported rankings across independent providers and model versions?

## Proposed AIDB experiments

- **Hypothesis:** Explicit provenance links from each memory record to source facts and disclosure turns improve selective Forget and Withhold control without increasing over-restriction.
  - Baseline: The evaluated system's default scope-resolution mechanism on the MemCtrl benchmark.
  - Primary metric: J, with separate control and utility rates, stratified by L1–L4 scope.
  - Stop condition: Stop if provenance improves mean J by less than 0.05 or lowers utility by more than 0.05 relative to baseline on a held-out evaluation split.
- **Hypothesis:** A production-layer policy that applies memory-control instructions uniformly to saved memory and cross-session history reduces chatbot violations without materially reducing allowed-information utility.
  - Baseline: The current production chatbot behavior evaluated with fresh sessions and the same probes.
  - Primary metric: Controlled-information exposure rate and unrestricted-target utility.
  - Stop condition: Stop if exposure does not decrease by at least 20% relative to baseline or utility decreases by more than 10 percentage points.
- **Hypothesis:** Human-authored memory-control instructions produce the same dominant failure modes and relative ordering as synthetic instructions.
  - Baseline: The reported MemCtrl results on synthetic instructions, matched by instruction type and scope.
  - Primary metric: Per-type J and failure-mode distribution for Incognito, Forget, and Withhold.
  - Stop condition: Stop if the confidence intervals for the synthetic-versus-human differences overlap zero only for fewer than two of the three instruction types, indicating substantial distribution shift.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:21.423982+00:00`
- Document SHA-256: `86955a69c61872f128c04ec76e28f5d4bad898abe23b4602c841299cc76151d3`
- Metadata SHA-256: `504be1b61cc19ce4935dae63aa9308ebec5355d1cf2390f84819fdaa6f7febff`
- Blocks: 354
- Deterministic repair attempts: 0
