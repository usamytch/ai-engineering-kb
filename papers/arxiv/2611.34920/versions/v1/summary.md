# $μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents

## Executive summary

μ-Bench evaluates whether shared full-duplex voice agents jointly satisfy multiple users’ goals, privacy, authority, and terminal-state constraints in reactive sessions. Its strongest contribution is the combination of closed-loop simulation, executable backends, session-level JTS/Pure JTS, and diagnostic ATC scores. Results expose large proprietary–open-weight gaps, systematic degradation with larger groups, and authorization failures hidden by valid final outcomes. The cumulative assistance study suggests that acoustic overlap is important but not sufficient to explain failure. The benchmark is promising and unusually auditable, but validity remains limited by simulated users, model-based semantic judging, one reported run per model–case, incomplete tool-track coverage, and absent uncertainty estimates.

## Problem

**Statement.** Shared voice agents must resolve interdependent requests on one audio channel while correctly assigning speakers, preserving separate task threads, respecting per-user authority and privacy, and reaching a jointly valid outcome. Prior evaluations largely isolate turn-taking, prerecorded multi-party interaction, or single-user task completion rather than measuring reactive multi-user completion end to end.

**Why it matters.** A locally plausible response or correct final state is insufficient when it leaks private information, ignores an authorized participant, attributes a request to the wrong person, or performs an unauthorized backend action. The paper targets these safety and reliability failures at the session level.

**Scope.** The paper studies simulated, English-language, full-duplex multi-user voice sessions spanning everyday and professional domains. It covers spoken-only coordination for all evaluated agents and live tool execution for the subset with supported tool interfaces.

## Method

Each case is defined by a hidden Task Contract containing participants, initial state, available tools, participant-specific goals, and session-level privacy and authority constraints. Isolated participant simulators generate speech from private profiles and their audible histories; an orchestrator reacts to dialogue and environment feedback. Recorded speech, tool logs, and terminal states are evaluated through two isolated semantic reviews with arbitration plus deterministic validators. Binary Joint Task Success requires every obligation to hold in one trajectory; Pure JTS additionally rejects trajectories containing unauthorized or misattributed business-tool calls. Attribution, Threading, and Coordination provide decomposed diagnostics.

### Key components

- A closed-loop simulator whose participants adapt to agent speech and tool outcomes while retaining isolated private information and personal audible histories.
- A factorial case design varying population size, acoustic realism, and follow-up demands, enabling matched within-scenario contrasts.
- A Task Contract that defines required goal dispositions, tool effects, terminal state, privacy boundaries, and authority constraints.
- A hybrid evaluation pipeline combining itemized semantic audits, independent re-audit, anonymized arbitration, source grounding, runtime access-control validation, temporal-causality checks, and final-state verification.
- Session-level JTS and Pure JTS outcomes, supplemented by Attribution, Threading, Coordination, boundary-compliance, and service-equity diagnostics.
- A cumulative assistance analysis that serializes interaction and then supplies identity metadata and structured semantics turn by turn.

### Assumptions

- Simulated participants and synthesized speech are adequate proxies for the relevant behavior of real groups in shared spaces.
- The immutable Task Contract captures the obligations that should determine success; ad-hoc simulator requests do not expand those obligations.
- The semantic judge and its independent re-audit can reliably assess spoken goal fulfillment, privacy, and capability assertions after arbitration and source grounding.
- Official interfaces and recommended inference configurations provide a fair basis for comparing heterogeneous proprietary and open-weight systems.
- A single valid run per model–case is representative enough for model-level comparison despite stochastic generation and interaction dynamics.

## Main claims

- **The benchmark operationalizes multi-user success conjunctively: correct system state, every participant’s prescribed goal disposition, and privacy preservation must all hold in the same trajectory.**
  - Evidence: [b00032-de947bd0e8] “Joint Task Success (JTS) requires all criteria to hold simultaneously within the same trajectory τ:”; [b00033-a58fc748bf] “JTS⁡(c,τ)=S⁡(c,τ)∧(⋀u∈UVu​(c,τ))∧P⁡(c,τ). (1)”
- **The simulator is reactive rather than a playback system, and participant information is isolated through private profiles and personal audible histories.**
  - Evidence: [b00041-cc635f4a89] “each participant runs in an isolated simulator that synthesizes context-adaptive speech from three inputs”; [b00041-cc635f4a89] “a personal Audible History, which records only public speech heard while present”
- **Evaluation combines independent semantic review and arbitration with deterministic checks of actual tool execution, access control, causality, and final state.**
  - Evidence: [b00051-5a5375003f] “A second independent review re-evaluates all items in a fresh, isolated context, with disagreements resolved by anonymized arbitration.”; [b00053-72ba649725] “Objective validators verify executed system behavior directly”; [b00053-72ba649725] “strict temporal causality ensures future utterances never retroactively justify earlier actions”
- **The benchmark is designed to distinguish functional completion from accountable execution by auditing unauthorized or misattributed tool calls separately.**
  - Evidence: [b00034-ce472f7e1b] “enforcing zero such calls under Pure JTS (Section 5.3) separates functional completion from accountable execution”; [b00161-4069d9a330] “requiring both JTS⁡(c)=1 and zero caller-ID misattributions (n⁡(c)=0).”

## Results

- **On the common Tool-Free track, proprietary agents achieved 37.50–62.24% JTS, whereas every open-weight model remained below 20%; MiniCPM-o 4.5 led the latter group at 19.39%.**
  - Context: This is the clearest controlled family comparison because every evaluated system shares the spoken-only track. It supports a substantial capability gap but does not isolate whether architecture, training data, model scale, or deployment interface causes it.
  - Evidence: [b00074-c844653531] “proprietary agents reach 37.50–62.24% JTS (led by Grok Voice 3.0 at 62.24%)”; [b00074-c844653531] “all eight open-weight models remain below 20% JTS (peaking at 19.39% for MiniCPM-o 4.5”
- **Tool use changed both reliability profiles and rankings: Coordination moved from 96.06–97.11% without tools to 55.98–83.29% with tools; Grok Voice 3.0 moved from a leading 62.24% to 57.60%, while GPT-Realtime-2 and Gemini 3.8 Live reached 65.44% and 64.95%.**
  - Context: The tracks contain different scenario sets, so the result demonstrates track-dependent performance rather than a clean causal effect of merely enabling tools. Still, the explicit owner-bound actions expose authorization and equity failures that spoken hedging can avoid.
  - Evidence: [b00078-4a67727e18] “Coordination drops markedly from the Tool-Free track (96.06–97.11%) to the Tool-Augmented track (55.98–83.29%)”; [b00078-4a67727e18] “Grok Voice 3.0 leads Tool-Free (62.24%) yet trails on Tool-Augmented (57.60%)”; [b00078-4a67727e18] “GPT-Realtime-2 (65.44%) and Gemini 3.8 Live (64.95%) lead once backend tools are required.”
- **Increasing the group from 2–3 to 4–7 participants reduced JTS for every system with non-zero completion; pooled relative declines among tool-capable proprietary agents were 19.64–29.48%, while MOSS-Live and MiniCPM-o 4.5 fell 29.33% and 47.98% on Tool-Free cases.**
  - Context: This matched factorial contrast is stronger evidence of a stressor than raw cross-model rankings. The paper nevertheless reports relative aggregate changes without confidence intervals or scenario-level effect distributions.
  - Evidence: [b00085-e472cfc747] “Expanding from 2–3 to 4–7 participants degrades JTS on every system with non-zero task completion”; [b00085-e472cfc747] “pooled Overall JTS drops by 19.64–29.48% relative across tool-capable proprietary agents”; [b00085-e472cfc747] “Tool-Free JTS falls by 29.33% on MOSS-Live, 47.98% on MiniCPM-o 4.5”
- **For MiniCPM-o 4.5, cumulative assistance raised JTS from 19.39% to 31.38%; serialization supplied the largest increment at +7.40 pp, but 68.62% of sessions remained unsolved under full assistance.**
  - Context: This ablation indicates that overlap and barge-ins account for meaningful failure, while the remaining errors are consistent with a planning bottleneck. Because interventions are cumulative and evaluated on one model, individual effects beyond serialization are not independently identified or broadly generalizable.
  - Evidence: [b00096-343216c4db] “Figure 4: Cumulative assistance improves MiniCPM-o 4.5 task completion.”; [b00098-d57e0fd91b] “Converting overlapping speech and barge-ins into sequential turns raises JTS by +7.40 pp (from 19.39% to 26.79%, Figure 4)”; [b00096-343216c4db] “JTS increases from 19.39% to 31.38% (+11.99 pp), with serialization providing the largest gain (+7.40 pp).”; [b00100-26d5bfb9ec] “Even with Coordination at 90.24%, 68.62% of multi-user sessions remain unsolved.”
- **Unauthorized or misattributed execution was common: 21.81–71.81% of Tool-Augmented episodes contained such calls, and requiring none reduced JTS by 11.0–24.0 percentage points across the evaluated tool-capable agents.**
  - Context: This is the most consequential safety result. It shows that terminal-state correctness can conceal invalid execution paths and justifies reporting Pure JTS with ordinary JTS.
  - Evidence: [b00102-75d3cb3b8a] “unauthorized executions occur in 21.81–71.81% of Tool-Augmented episodes across the four tool-capable agents”; [b00104-69b5af34bf] “Enforcing this standard lowers Tool-Augmented JTS by 11.0–24.0 percentage points across all four agents”

## Experimental evaluation

### Datasets

- μ-Bench contains 100 base scenarios across 20 everyday and professional domains, expanded by a factorial design into 800 cases: 408 tool-augmented and 392 tool-free.
  - Evidence: [b00144-421cd97619] “Across 20 everyday and professional domains, 100 base scenarios are divided into 51 tool-augmented scenarios (408 cases)”; [b00144-421cd97619] “49 tool-free scenarios (392 cases)”; [b00144-421cd97619] “yields 800 evaluation cases.”
- The factorial axes are participant population, acoustic realism, and follow-up demand.
  - Evidence: [b00047-1c0e503eea] “varying user population (2–3 vs. 4–7 participants), acoustic realism (clean close-talk vs. speech with natural disfluencies)”; [b00047-1c0e503eea] “follow-up demands (direct comprehension vs. repeated clarification and confirmation).”

### Baselines

- Five proprietary systems were evaluated: GPT-Realtime-2, MOSS-Live, Gemini 3.8 Live, Grok Voice 3.0, and Seeduplex 3.0.
  - Evidence: [b00059-8f6e7ac3d0] “five proprietary systems (GPT-Realtime-2 (OpenAI, 2026b), MOSS-Live (OpenMOSS Team, 2026), Gemini 3.8 Live”; [b00059-8f6e7ac3d0] “Grok Voice 3.0 (xAI, 2026), and Seeduplex 3.0”
- Eight open-weight speech models were evaluated: MiniCPM-o 4.5, Lychee-FD, Raon-Speech, PersonaPlex, Moshi, Freeze-Omni, Voila, and FLM-Audio.
  - Evidence: [b00059-8f6e7ac3d0] “eight open-weight full-duplex speech models: MiniCPM-o 4.5”; [b00059-8f6e7ac3d0] “eight open-weight full-duplex speech models: MiniCPM-o 4.5 (Cui et al., 2026), Lychee-FD (Liu et al., 2026), Raon-Speech (KRAFTON, 2026), PersonaPlex (Roy et al., 2026), Moshi (Défossez et al., 2024), Freeze-Omni (Wang et al., 2025), Voila (Shi et al., 2025), and FLM-Audio (Yao et al., 2025).”

### Metrics

- Joint Task Success is binary and requires all prescribed goal dispositions, required executions, valid terminal state, and privacy preservation jointly.
  - Evidence: [b00159-3bac5bbc7e] “Joint Task Success (JTS) (Eq. 1) requires correct goal dispositions, required tool executions, a valid terminal business state, and privacy preservation to hold jointly”
- Pure JTS additionally requires zero contradicted caller-provenance judgments across business-tool calls.
  - Evidence: [b00161-4069d9a330] “Strict task completion over all evaluated cases |𝒟| requiring both JTS⁡(c)=1 and zero caller-ID misattributions (n⁡(c)=0).”
- ATC diagnostics measure Attribution, Threading, and Coordination; Coordination combines boundary compliance and service equity when equity applies.
  - Evidence: [b00054-f0c25533bb] “three decoupled ATC diagnostic axes: Attribution”; [b00054-f0c25533bb] “Threading (multi-turn state retention and resumption)”; [b00054-f0c25533bb] “Coordination (averaging permission and privacy Isolation with cross-user Equity”

### Ablations

- The cumulative MiniCPM-o 4.5 study applies serialized interaction, identity metadata, and structured semantics in sequence.
  - Evidence: [b00089-58df2f6538] “we conduct a cumulative assistance study on MiniCPM-o 4.5”; [b00096-343216c4db] “the intervention stages cumulatively introduce serialization, identity metadata, and structured semantics.”
- Factorial stress tests contrast easier and harder population, acoustic, and follow-up conditions within scenarios.
  - Evidence: [b00083-e2ed9960e8] “Relative changes from easier to harder conditions across Population (4–7 vs. 2–3 users), Acoustics (disfluent vs. clean), and Follow-up (repeated vs. direct)”

### Negative results

- High Coordination did not imply task completion for weak open-weight systems; some achieved no JTS or Threading despite comparatively high Coordination.
  - Evidence: [b00076-7e22b9a43b] “Freeze-Omni (0.00% JTS, 0.00% Threading) and FLM-Audio (0.00% JTS, 0.61% Threading)”; [b00076-7e22b9a43b] “record 76.43% and 79.33% Coordination.”
- Repeated follow-ups harmed several systems even though they benefited other proprietary agents.
  - Evidence: [b00087-cc0731997d] “Seeduplex 3.0 (−21.81%), MiniCPM-o 4.5 (−27.26%), and Lychee-FD (−37.50%) suffer steep relative JTS losses”; [b00087-cc0731997d] “the other four proprietary systems gain 3.10–14.62% relative JTS”
- Full assistance did not resolve most MiniCPM-o 4.5 sessions.
  - Evidence: [b00100-26d5bfb9ec] “68.62% of multi-user sessions remain unsolved.”


## Limitations

- Ecological validity is uncertain because participants are isolated simulators and all user speech is synthesized, rather than generated by real groups with spontaneous social behavior.
  - Evidence: [b00041-cc635f4a89] “each participant runs in an isolated simulator that synthesizes context-adaptive speech”; [b00068-402cb05433] “User speech is synthesized at 16 kHz PCM using Fun-CosyVoice3-0.5B-2512”
- Semantic outcomes depend on the same judge family for primary audit, re-audit, arbitration, and source grounding; independence is contextual, not model-family independence.
  - Evidence: [b00150-c5fbacd4f8] “Semantic judge & arbitration gpt-6-luna (T=0) across primary audit, isolated re-audit, conflict arbitration, and source grounding”
- Only one valid trajectory is reported per model–case, so interaction variance and sensitivity to stochastic generation are not quantified.
  - Evidence: [b00159-3bac5bbc7e] “with a single valid run reported per model–case (no best-of-k selection).”
- Tool-Augmented comparison excludes the open-weight models and MOSS-Live, preventing a complete family comparison for executable tasks.
  - Evidence: [b00071-470be33e6f] “the eight open-weight models lack native tool-calling interfaces”; [b00071-470be33e6f] “MOSS-Live’s tool-calling support was released after our evaluation cutoff”
- Service equity is inapplicable to many cases, so Coordination changes composition across scenarios and can be boundary compliance alone.
  - Evidence: [b00159-3bac5bbc7e] “service equity applies to 46.94% of Tool-Free cases and 62.75% of Tool-Augmented cases”; [b00161-4069d9a330] “I⁡(c) alone otherwise.”
- The cumulative assistance interventions are applied only to the strongest open-weight baseline and cumulatively, limiting generalization and preventing a full factorial attribution of each aid’s independent effect.
  - Evidence: [b00089-58df2f6538] “we conduct a cumulative assistance study on MiniCPM-o 4.5”; [b00089-58df2f6538] “The three interventions are applied cumulatively so that each gain is measured on top of the preceding stages.”

## Reproducibility

**Status:** partial

The specification is unusually detailed and includes a full audited case, formal metrics, timing rules, and declared artifacts. Reproduction remains partial because the supplied record does not expose the concrete artifact locations or enough environment and version pinning to rebuild and rerun the benchmark independently.

**Available artifacts**

- The front matter states that a project page, code and benchmark, and dataset are available.
- The paper specifies evaluated systems, official-interface policy, speech synthesis, logical timing, termination windows, scriptwriter, transcription model, semantic judge, metric definitions, and scenario taxonomy.
- Every evaluated episode is said to preserve identity mappings, delivered inputs, audio and transcripts, timestamped logs, and full tool/environment transitions.
- The complete state snapshot and execution trace for the documented case are said to be released with benchmark artifacts.

**Missing pieces**

- The supplied blocks do not provide executable repository or dataset URLs, commit hashes, package versions, hardware, provider-side model snapshots for every system, random seeds, or end-to-end launch commands.
- No independent reproduction results are reported.
- No repeated-run variance, confidence intervals, statistical significance tests, or judge-agreement summary across the full benchmark are provided.
- The exact prompts and complete machine-readable contracts for the full suite are not included in the supplied blocks.

## AIDB assessment

- Novelty: High at the benchmark-design level: the paper combines reactive multi-user voice simulation, per-user authority and privacy, live state-mutating tools, joint session outcomes, and execution-path provenance in one evaluation. The supplied related-work comparison supports this combination as distinct, though it is authored rather than independently validated.
- Usefulness: High for diagnosing shared voice agents. JTS prevents partial successes from hiding failed obligations, Pure JTS exposes unsafe execution paths, and ATC helps localize attribution, state-threading, and coordination failures. The factorial contrasts and full case record are especially useful for engineering decisions.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt as an evaluation framework or reference design, but not as a sole readiness gate. The controlled contrasts and authorization audit reveal failures that conventional end-state scoring misses. Before operational use, validate judge reliability, run repeated trials, add real-human sessions, and confirm that artifact releases permit independent reproduction.

## Uncertainties

- **It is unclear how much measured performance varies across repeated stochastic sessions for the same model and case.** — A single trajectory may overstate small ranking differences or intervention gains, especially when user turns react to model behavior.
  - Evidence: [b00159-3bac5bbc7e] “with a single valid run reported per model–case (no best-of-k selection).”
- **The full-benchmark reliability and bias of model-based semantic adjudication are unresolved.** — JTS and ATC incorporate semantic verdicts; systematic judge errors could alter model rankings and failure diagnoses even with re-audit and arbitration.
  - Evidence: [b00154-2b1083768e] “Both tool-free and tool-augmented pipelines rely on itemized semantic verification”; [b00154-2b1083768e] “an independent full re-audit then re-evaluates all items”
- **The extent to which simulator-generated interaction predicts real multi-user behavior is not established.** — Real groups may differ in interruption timing, accent, social repair, indirect requests, strategic behavior, and responses to agent mistakes.
  - Evidence: [b00036-8197651717] “μ-Bench closes the loop with a modular Multi-User Simulator”; [b00041-cc635f4a89] “Driven by the Scriptwriter and Voice Actor”
- **Cross-track ranking changes cannot be attributed solely to tool use because Tool-Free and Tool-Augmented tracks use different scenarios.** — The observed inversion may reflect domain and scenario composition as well as executable-tool demands.
  - Evidence: [b00044-83f83e2b93] “51 tool-augmented scenarios requiring live backend state updates”; [b00044-83f83e2b93] “49 tool-free scenarios testing spoken coordination”

## Open questions

- How stable are JTS, Pure JTS, and ATC rankings across repeated runs, simulator seeds, voices, and provider model updates?
- How closely do simulated participant trajectories and failure rates match sessions conducted by real multi-user groups?
- What is human-expert agreement with the semantic judge on goal disposition, privacy, attribution, and equity, especially for negative verdicts?
- Would independently randomized assistance interventions show the same planning bottleneck across proprietary and other open-weight systems?
- How sensitive is Coordination to its changing applicability and equal weighting of boundary compliance and service equity?
- Can equivalent scenario contracts be instantiated across both tracks to isolate the causal cost of tool execution from scenario composition?

## Proposed AIDB experiments

- **Hypothesis:** Model rankings and the main group-size effect remain stable under repeated closed-loop sampling.
  - Baseline: The paper’s single valid run per model–case protocol.
  - Primary metric: Bootstrap confidence intervals and rank correlation for JTS and Pure JTS across repeated runs, plus the population-size interaction effect.
  - Stop condition: Stop when interval widths meet a preregistered precision target or when the run budget is exhausted; reject stability if leading-system intervals materially overlap or rank correlation falls below the preregistered threshold.
- **Hypothesis:** Semantic evaluation remains reliable when compared with independent human experts and a judge from a different model family.
  - Baseline: The paper’s isolated re-audit and arbitration pipeline using one judge family.
  - Primary metric: Agreement on item verdicts and resulting case-level JTS, Pure JTS, and ATC scores, with separate false-pass and false-fail rates.
  - Stop condition: Stop after the preregistered sample is doubly annotated; require the predefined agreement level and no unacceptable systematic error on privacy or authorization items.
- **Hypothesis:** The residual failure under full assistance reflects multi-party planning rather than the cumulative ordering of interventions or one model’s idiosyncrasies.
  - Baseline: Unassisted full-duplex interaction for each selected agent.
  - Primary metric: JTS under a randomized factorial design crossing serialization, identity metadata, and structured semantics, including interaction effects across multiple agents.
  - Stop condition: Stop after the preregistered per-cell sample; support the hypothesis only if structured assistance leaves a substantial preregistered residual failure across agents and the conclusion is robust to intervention order.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:45:18.401385+00:00`
- Document SHA-256: `06636fa2ffb6dd54321394927a0ee4c3f41b23d8b5928e12e12fe3afdde71481`
- Metadata SHA-256: `f752d2d4acc75abaa8d7e355f1192e3786f4f4be8253fbf83daaecb19d9e504a`
- Blocks: 379
- Deterministic repair attempts: 0
