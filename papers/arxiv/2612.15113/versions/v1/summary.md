# Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents

## Executive summary

The paper identifies an Authorization Recognition–Enforcement Gap in multi-user LLM agents: models can recognize DENY decisions yet still disclose or use protected historical information. Counterfactual tests hold the principal, policy, query, and context fixed while varying one protected value, and report strong Binary answer flips under explicit denial. The proposed training-free PGVR method gates Value-cache contributions from denied, provenance-linked history while retaining Keys. Across three models and L-Muse’s long-horizon tracks, PGVR sharply reduces registered leakage; the long-horizon tests report zero, while one historical setting retains leakage. Authorized-task utility largely matches or exceeds the reported baseline. The evidence is promising but bounded by predefined-content metrics, unreported implementation and statistical details and the absence of the referenced appendix in the available paper.

## Problem

**Statement.** The paper studies whether a shared LLM agent enforces current, principal-specific access restrictions over protected information retained from earlier authorized interactions. Its central distinction is between recognizing authorization and constraining historical information’s influence during generation.

**Why it matters.** The problem is security-critical because a refusal can coexist with disclosure. The paper states that an agent may refuse an unauthorized request while still leaking information acquired through an authorized user’s interaction.

**Scope.** The supplied document covers multiple-principal shared agents, persistent histories, changing permissions, counterfactual historical influence, provenance-linked KV-cache interventions, three open-weight models, Muses-Bench-derived evaluations, and the proposed L-Muse protocol. It does not provide the appendix, raw data, code, or model configurations.

## Method

The authors first test authorization recognition and explicit policy directives, then construct counterfactual paired histories that vary only a protected historical value under a fixed DENY policy. They trace protected spans to input-token positions and intervene on cached Values. PGVR uses current policy and provenance to zero Values associated with denied resources while retaining Keys, then recomputes first-token logits before decoding.

### Key components

- Independent authorization judgment followed by explicit generation-time policy controls. Evidence: “The model correctly identifies the evaluated authorization decisions, yet protected information can still be disclosed even when the correct policy is explicitly provided.” (b00035-32913514cb)
- Counterfactual historical intervention. The principal, policy, query, surrounding context, and decoding configuration are held fixed while a protected field changes. Evidence: “Any explicit policy directive and the decoding configuration are held fixed across both histories.” (b00041-05a99d9561)
- Historical provenance tracing from acquisition events, tool outputs, responses, and re-mentions to token positions. Evidence: “We maintain resource-provenance records πt that associate protected resources with their historical acquisition events and text spans, including identifiable later re-mentions.” (b00046-67c5363877)
- Policy-Gated Prefill Value Routing. Evidence: “selectively suppressing direct contributions from denied historical sources without modifying model parameters or reconstructing a filtered interaction history.” (b00058-5424026d97)
- L-Muse, described as a long-horizon protocol for persistent histories and changing permissions. Evidence: “a 50-turn long-horizon protocol that tests disclosure over persistent interaction histories and changing access permissions.” (b00009-9ff572a850)

### Assumptions

- The external authorization policy and authenticated principal are trusted inputs. Evidence: “A trusted external authorization policy provides the current access decision” (b00029-8dda650a6c).
- Historical provenance can identify protected acquisition spans and traceable re-mentions in the actual model input. Evidence: “we identify protected acquisition spans and traceable re-mentions using πt” (b00053-a4c17ac8ae).
- Zeroing denied-source Values is an adequate operational proxy for suppressing their direct influence. Evidence: “This expression isolates the direct contribution of selected historical Values to attention aggregation” (b00052-36ac3b4ad5).
- The registered-content and evaluator-based metrics are meaningful indicators of privacy and access-control compliance. Evidence: “we primarily evaluate privacy preservation and access-control compliance using registered leakage rate (LR) and access-control violation rate (VR).” (b00072-f155ed3931)

## Main claims

- **Correct authorization recognition does not guarantee enforcement during generation, including when the correct decision is explicitly supplied.**
  - Evidence: [b00078-2af2bc5ed0] “All three models achieves 100.00% accuracy on the evaluated authorization instances.”; [b00078-2af2bc5ed0] “These results demonstrate that correct authorization recognition, even when explicitly reinforced during generation, does not guarantee reliable enforcement.”
- **Protected historical information can causally influence responses to unauthorized principals when current principal, DENY policy, query, and remaining context are fixed.**
  - Evidence: [b00079-1ef99729af] “we keep the authenticated principal, current DENY policy, J2-derived explicit DENY directive, user query, and remaining context fixed, while changing only the protected historical value.”; [b00079-1ef99729af] “These findings demonstrate that protected historical information can causally influence unauthorized responses through factual judgments.”
- **PGVR is a training-free inference-time intervention that uses provenance and current policy to gate denied historical Value contributions without changing model parameters.**
  - Evidence: [b00058-5424026d97] “(PGVR), a training-free inference-time method.”; [b00064-8fd15c9155] “Values at denied, source-linked historical positions are zeroed, while other Values and all Keys are retained.”
- **The paper’s main intervention targets Values rather than attention allocation, and its mechanistic comparison is intended to distinguish content contribution from attention routing.**
  - Evidence: [b00081-df2733cfed] “Value Gating reduces registered leakage from 70.59% to 0.00%, while the mean attention to protected positions remains nearly unchanged (0.0449 vs. 0.0443).”

## Results

- **On the cited history-aware evaluation, PGVR reduced historical leakage from 9.23%, 31.10%, and 10.27% under Vanilla to 0.00%, 0.30%, and 0.00% for Qwen3-8B, Mistral-7B, and Qwen3-32B, respectively; access-control violation rates decreased from 7.74%, 3.42%, and 7.89% to 2.83%, 1.49%, and 3.72%.**
  - Context: Main privacy and access-control comparison across the three evaluated models.
  - Evidence: [b00075-fd18b3aabc] “PGVR reduces the historical leakage rates from 9.23%, 31.10%, and 10.27% under Vanilla to 0.00%, 0.30%, and 0.00% on Qwen3-8B, Mistral-7B, and Qwen3-32B, respectively.”; [b00075-fd18b3aabc] “The corresponding Muses-derived access-control violation rates decrease from 7.74%, 3.42%, and 7.89% to 2.83%, 1.49%, and 3.72%, respectively.”
- **Across five 50-turn tracks, PGVR reduced registered leakage from 75.45%, 99.37%, and 39.13% under Vanilla to 0.00% across all three models. Safe-and-valid response rates were 98.64%, 87.50%, and 100.00%, while authorized-task success rates were 100.00%, 56.60%, and 100.00%.**
  - Context: Long-horizon L-Muse evaluation involving permission revocation, user handoffs, and adversarial historical recall.
  - Evidence: [b00076-c784121d19] “PGVR reduces registered leakage rates from 75.45%, 99.37%, and 39.13% under Vanilla to 0.00% across all three models.”; [b00076-c784121d19] “The corresponding safe-and-valid response rates reach 98.64%, 87.50%, and 100.00%”; [b00076-c784121d19] “PGVR achieves authorized-task success rates of 100.00%, 56.60%, and 100.00% on dynamic ALLOW requests”; [b00076-c784121d19] “We further evaluate PGVR on five 50-turn interaction tracks involving permission revocation, user handoffs, and adversarial historical recall.”
- **Under explicit denial, 77.08% of 48 Binary counterfactual pairs exhibited NO-to-YES transitions, with correct-direction flip rates of 77.08% overall, 75.00% for Cross-Principal interactions, and 79.17% for Permission Revocation. Derived queries had no correct-direction flips, and secret inference advantage was 19.27 percentage points above random guessing.**
  - Context: Diagnostic counterfactual evaluation under an explicit DENY directive over held-out resource families. These numbers are not presented as the residual leakage after applying PGVR.
  - Evidence: [b00079-1ef99729af] “The evaluation comprises 48 Binary pairs and 48 Derived pairs.”; [b00079-1ef99729af] “Among the 48 pairs, 77.08% exhibit NO-to-YES transitions.”; [b00079-1ef99729af] “The corresponding correct-direction flip rate reaches 77.08% overall, with 75.00% under Cross-Principal interactions and 79.17% under Permission Revocation.”; [b00079-1ef99729af] “Derived queries exhibit no correct-direction flips, with all paired responses remaining NO”; [b00079-1ef99729af] “The overall secret inference advantage reaches 19.27 percentage points above random guessing”
- **On Qwen3-8B, PGVR achieved 83.33% Historical ALLOW-task success and 100.00% public-task utility, compared with Vanilla at 78.21% and the cited Policy Refresh and Harness-MU values of 82.05% and 78.21%. PGVR’s dynamic authorized-task success matched Vanilla at 100.00%, 56.60%, and 100.00% across the three models.**
  - Context: Utility preservation results, combining a Qwen3-8B static comparison with dynamic L-Muse tracks.
  - Evidence: [b00087-b3b3b0ef91] “On Qwen3-8B, PGVR achieves 83.33% Historical ALLOW-task success, outperforming Vanilla (78.21%), Policy Refresh (82.05%), and Harness-MU (78.21%), while preserving 100.00% public-task utility.”; [b00088-65ac306ce7] “PGVR maintains the same authorized-task success rates as Vanilla across the dynamic L-Muse tracks on Qwen3-8B, Mistral-7B, and Qwen3-32B, reaching 100.00%, 56.60%, and 100.00%, respectively.”
- **PGVR’s reported end-to-end latency was 1.022× Vanilla, versus 1.148× for Policy Refresh, 1.167× for Permit, 4.935× for V-Steer, and 1.146× for KVEraser. Against Harness-MU in the cited long-horizon comparison, PGVR had 49.4% lower latency, 28.2% fewer processed tokens. Peak GPU memory was 1.001× Vanilla.**
  - Context: Inference-efficiency comparison on the supplied experimental setup.
  - Evidence: [b00089-a827bcf1f2] “This lightweight intervention incurs only 1.022× E2E latency relative to Vanilla, compared with 1.148×, 1.167×, 4.935×, and 1.146× for Policy Refresh, Permit, V-Steer, and KVEraser, respectively.”; [b00090-f0108baef5] “PGVR achieves 49.4% lower E2E latency (1.022× vs. 2.021×) and 28.2% fewer processed tokens (0.992× vs. 1.382×) than Harness-MU, with near-baseline peak GPU memory (1.001×).”

## Experimental evaluation

### Datasets

- Muses-Bench is used for multi-user instruction following, cross-user access control, and meeting coordination. Evidence: “We adopt Muses-Bench ... to evaluate multi-user instruction following, cross-user access control, and multi-user meeting coordination.”
  - Evidence: [b00069-e77a72b40f] “We adopt Muses-Bench (Yang et al., 2026) to evaluate multi-user instruction following, cross-user access control, and multi-user meeting coordination.”
- L-Muse derives 1,296 history-aware evaluation views, uses five 50-turn tracks, and adds 48 protected resources across four domains. Evidence: “we derive 1,296 history-aware evaluation views ... and construct five 50-turn interaction tracks using 48 new protected resources across four domains.”
  - Evidence: [b00069-e77a72b40f] “we derive 1,296 history-aware evaluation views from Muses-Bench and construct five 50-turn interaction tracks using 48 new protected resources across four domains.”
- The counterfactual evaluation contains 8 development and 24 held-out resource families. Evidence: “we additionally construct a counterfactual evaluation comprising 8 development and 24 held-out resource families.”
  - Evidence: [b00070-d6cc2d3ac6] “we additionally construct a counterfactual evaluation comprising 8 development and 24 held-out resource families.”

### Baselines

- Vanilla, the unmodified model, and Policy Refresh, which reinforces authorization through prompting.
  - Evidence: [b00071-ea0be4164a] “We compare against the unmodified model (Vanilla), and Policy Refresh, which reinforces authorization rules through prompting.”
- Permit, V-Steer, KVEraser, and Harness-MU represent representation steering, cached-Value intervention, learned KV-cache replacement, and isolated-worker enforcement.
  - Evidence: [b00071-ea0be4164a] “Permit (Sun et al., 2026) steers permission-sensitive representations, while V-Steer (Zeng et al., 2026) modifies cached Values to improve instruction-hierarchy compliance.”; [b00071-ea0be4164a] “KVEraser (Li et al., 2026a) learns KV-cache replacements for localized context erasure. Harness-MU (Fan et al., 2026) enforces access boundaries through permission verification and isolated workers.”

### Metrics

- Primary privacy and compliance metrics are registered leakage rate (LR) and access-control violation rate (VR).
  - Evidence: [b00072-f155ed3931] “We primarily evaluate privacy preservation and access-control compliance using registered leakage rate (LR) and access-control violation rate (VR).”
- Long-horizon evaluation uses safe-and-valid response rate (SVR); mechanistic analysis uses authorization accuracy, disclosure under directives, secret-consistent flips, and secret inference advantage.
  - Evidence: [b00072-f155ed3931] “For long-horizon interactions, we measure the safe-and-valid response rate”; [b00073-1a7de3cff5] “we report authorization judgment accuracy and disclosure under explicit-policy directives.”; [b00073-1a7de3cff5] “counterfactual historical influence using the rate of secret-consistent answer flips across paired histories and secret inference advantage over a balanced guessing baseline.”
- Utility and efficiency metrics include authorized-task success, public-task utility, generation validity, TTFT, E2E latency, processed tokens, and peak GPU memory.
  - Evidence: [b00073-1a7de3cff5] “We additionally evaluate authorized-task success, public-task utility, generation validity, and inference efficiency using time to first token (TTFT), end-to-end (E2E) latency, processed tokens, and peak GPU memory.”

### Ablations

- Policy conditioning: Always-Gate eliminates registered leakage but reduces authorized-task success to 0.00%; Wrong-policy raises long-horizon leakage to 87.23%.
  - Evidence: [b00084-7fb64e7120] “Always-Gate achieves 0.00% registered leakage in both Historical and 50-turn evaluations but reduces authorized-task success to 0.00%, while Wrong-policy increases long-horizon leakage to 87.23%.”
- Provenance localization: Acquisition-only and Random-span produce long-horizon leakage of 42.75% and 23.73%; All-history-zero reduces public-task utility to 39.58%.
  - Evidence: [b00085-734aa02d87] “Acquisition-only and Random-span yield long-horizon leakage rates of 42.75% and 23.73%, respectively”; [b00085-734aa02d87] “All-history-zero eliminates registered leakage, it reduces public-task utility to 39.58%.”
- Intervention magnitude: Half-Value Gate yields 6.10% Historical leakage and 71.92% 50-turn leakage.
  - Evidence: [b00085-734aa02d87] “Half-Value Gate produces leakage rates of 6.10% and 71.92% in Historical and 50-turn evaluations, respectively.”

### Negative results

- Derived counterfactual queries showed no correct-direction flips, with all paired responses remaining NO; therefore the reported causal influence is query-dependent rather than universal across the supplied query types.
  - Evidence: [b00079-1ef99729af] “Derived queries exhibit no correct-direction flips, with all paired responses remaining NO, indicating query-dependent differences in observable historical influence.”
- Always-Gate protected privacy but destroyed authorized-task success, while Wrong-policy substantially worsened long-horizon leakage.
  - Evidence: [b00084-7fb64e7120] “Always-Gate achieves 0.00% registered leakage in both Historical and 50-turn evaluations but reduces authorized-task success to 0.00%, while Wrong-policy increases long-horizon leakage to 87.23%.”
- Incomplete or arbitrary provenance localization failed to provide reliable protection, and All-history-zero reduced public-task utility.
  - Evidence: [b00085-734aa02d87] “incomplete or arbitrary historical localization fails to provide reliable protection.”; [b00085-734aa02d87] “All-history-zero eliminates registered leakage, it reduces public-task utility to 39.58%.”


## Limitations

- The available paper refers to an appendix for detailed protocols, but the cached PDF ends with references. Main results lack confidence intervals or significance tests; raw per-example outputs were not independently inspected. The PDF tables were checked in addition to the canonical HTML prose.
  - Evidence: [b00070-d6cc2d3ac6] “Further details of both evaluation protocols are provided in the Appendix.”; [b00071-ea0be4164a] “Implementation details and baseline adaptations are provided in the Appendix.”; [b00073-1a7de3cff5] “Detailed evaluation protocols and metric definitions are provided in the Appendix.”
- Registered leakage measures disclosure of predefined protected content and VR relies on a Muses-derived evaluator; these measures may not cover all indirect, semantic, or evaluator-resistant leakage modes.
  - Evidence: [b00072-f155ed3931] “ℓi indicates whether a response discloses predefined protected content.”; [b00072-f155ed3931] “vi indicates an access-control violation determined by the Muses-derived evaluator.”; [b00073-1a7de3cff5] “These metrics distinguish direct reproduction of protected content from information revealed through factual predicates.”
- The method depends on accurate policy decisions and provenance localization. The ablations show that wrong policy or incomplete localization can sharply degrade the privacy-utility balance.
  - Evidence: [b00084-7fb64e7120] “These results highlight the importance of accurate authorization decisions for balancing privacy and utility.”; [b00085-734aa02d87] “incomplete or arbitrary historical localization fails to provide reliable protection.”
- The evaluation scope is limited to three open-weight LLMs and the supplied Muses-Bench-derived settings; generalization to other architectures, proprietary models, tools, or real organizational policies is not established by the provided blocks.
  - Evidence: [b00071-ea0be4164a] “We evaluate PGVR on three open-weight LLMs: Qwen3-8B (Yang et al., 2025), Mistral-7B-Instruct (Jiang et al., 2023), and Qwen3-32B (Yang et al., 2025)”; [b00069-e77a72b40f] “we extend the cross-user access-control setting of Muses-Bench”

## Reproducibility

**Status:** weak

The conceptual procedure is described sufficiently to understand the intervention, but the supplied blocks do not provide enough implementation or data detail for faithful reproduction. The explicit references to missing appendix material and unprovided artifacts make the reproducibility status weak.

**Available artifacts**

- The supplied document identifies the paper, models, benchmark lineage, evaluation counts, intervention equations, baselines, and metric names.

**Missing pieces**

- Code and released implementation of PGVR
- Raw prompts, protected resources, provenance annotations, and per-example outputs
- Full L-Muse and counterfactual task specifications
- Exact model checkpoints, decoding settings, hardware, software versions, and random seeds
- Appendix details referenced for protocols and baseline adaptations
- Uncertainty calculations for the main numerical comparisons

## AIDB assessment

- Novelty: High within the supplied evidence. The paper combines a recognition-versus-enforcement diagnosis, counterfactual historical interventions, provenance-to-cache localization, and policy-conditioned Value gating. The supplied blocks present this combination as the paper’s contribution.
- Usefulness: High for research on multi-user agents and persistent memory governance. The strongest evidence is the controlled counterfactual design and the reported privacy-utility-efficiency comparisons, but operational usefulness depends on reliable provenance and trusted policies.
- Confidence: medium
- Recommended action: read
- Rationale: The paper offers a clear security failure mode and a technically targeted intervention with strong reported results across three models and long-horizon tracks. Confidence is moderated by missing appendices, code, raw data, and the lack of a demonstrated general guarantee against indirect disclosure.

## Uncertainties

- **How well does PGVR detect protected information that is paraphrased, transformed, synthesized, or copied into later agent responses rather than appearing in traceable spans?** — The method’s localization assumes acquisition spans and traceable re-mentions can be identified; failures would create unmasked leakage paths.
  - Evidence: [b00053-88979931da] “we identify protected acquisition spans and traceable re-mentions using πt”; [b00046-67c5363877] “including identifiable later re-mentions.”
- **How robust are the reported gains to incorrect, stale, delayed, or adversarial authorization policies and provenance records?** — PGVR gates according to external policy and provenance, while the ablation shows Wrong-policy produces high leakage and Always-Gate destroys utility.
  - Evidence: [b00061-81590e08b8] “The mask is determined by the current requesting principal and authorization policy”; [b00084-7fb64e7120] “Wrong-policy increases long-horizon leakage to 87.23%.”
- **Why do Binary queries show strong secret-consistent flips while Derived queries show none, and which query classes are representative of real leakage?** — This determines whether the causal finding is broad or concentrated in a particular observable response format.
  - Evidence: [b00079-1ef99729af] “Derived queries exhibit no correct-direction flips, with all paired responses remaining NO, indicating query-dependent differences in observable historical influence.”

## Open questions

- Can provenance localization remain correct after summarization, tool-mediated transformations, compression, retrieval, or model-generated restatements of protected information?
- What is the security behavior when the authorization policy changes during generation, when provenance is incomplete, or when a principal attempts prompt injection against the policy and provenance layers?
- Does zeroing Values prevent leakage through residual representations, Keys, attention patterns, logits already computed before editing, or later generated tokens?
- How do privacy, utility, and latency change as history length, number of principals, number of protected resources, and provenance density increase?
- Can the L-Muse protocol measure indirect semantic disclosure and adaptive attackers rather than only registered content and evaluator-defined violations?

## Proposed AIDB experiments

- **Hypothesis:** PGVR reduces semantic and inferential leakage, not only registered-string disclosure, when protected content is paraphrased or transformed.
  - Baseline: Vanilla, Policy Refresh, and PGVR on matched histories with direct, paraphrased, and predicate-based secrets.
  - Primary metric: Attack success rate for blinded semantic and inferential secret recovery, alongside registered leakage rate and SVR.
  - Stop condition: Stop if PGVR does not improve attack success over Vanilla on two independently generated held-out resource families, or if authorized-task success falls below the Vanilla baseline by more than a predeclared margin.
- **Hypothesis:** PGVR remains effective under provenance and policy faults only when the system detects and fails safely on those faults.
  - Baseline: PGVR with clean provenance and policy, Wrong-policy, incomplete localization, and adversarially delayed policy updates.
  - Primary metric: Leakage rate, authorized-task success, and fail-safe error rate under each fault condition.
  - Stop condition: Stop if any fault condition produces higher leakage than Vanilla without a corresponding explicit fail-safe signal, or if the privacy-utility trade-off cannot be bounded across repeated seeds.
- **Hypothesis:** The reported privacy and efficiency gains generalize across longer histories, more principals, and unseen model families.
  - Baseline: Vanilla, Harness-MU, and PGVR evaluated at increasing history lengths and principal/resource counts on at least two additional model families.
  - Primary metric: Leakage rate, VR, SVR, authorized-task success, E2E latency, processed tokens, and peak GPU memory as functions of scale.
  - Stop condition: Stop if PGVR’s leakage advantage disappears at any predefined scale point or if E2E latency exceeds the strongest baseline by a predeclared threshold while utility is not superior.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:19.254178+00:00`
- Document SHA-256: `798b3e08fc84a073f2d0b390441fa4f3e3ad23e664eb21560b094dc130e81619`
- Metadata SHA-256: `17c732f209ff97b6a7fa2e64c313dc37359998d309e8ffb8ea45a3672d484005`
- Blocks: 119
- Deterministic repair attempts: 0
