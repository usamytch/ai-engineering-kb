# Human-Grounded User Dynamics for Evaluating and Training Tool-Calling Agents

## Executive summary

The paper proposes a six-dimensional user interaction state and seven human-grounded dynamics for evaluating and training tool-calling agents. On identical τ3-bench tasks, dynamics reduce pass1 by 7.97–14.95 percentage points across five agents. Final success masks interaction failures: 71.0–91.8% of successful dynamics runs contain at least one local failure. Dynamics SFT improves dynamics pass1 by 6.49–8.80 points and reduces local failure breadth by 23.5–33.9% relative to base models, with gains also on ordinary tasks. The evidence is substantial but limited to seven single dynamics, three text domains, and LLM-based simulation and judging; test-based model selection is an additional validity concern.

## Problem

**Statement.** The paper addresses evaluation and training settings in which simulated users remain uniformly cooperative and benchmarks score mainly final task outcomes, despite users changing constraints, withholding approval, requesting verification, and reacting to mistakes during dialogue.

**Why it matters.** The stated concern is that cooperative simulation hides failures that occur during interaction, while final-state scoring can label a conversation successful despite intermediate errors affecting user experience.

**Scope.** The study covers text-based τ3-bench tasks in airline, retail, and telecom, seven fixed-goal user dynamics, five evaluated agents, and Qwen3.5 supervised fine-tuning at 4B, 9B, and 27B.

## Method

The authors derive a six-dimensional conversational user state from two human dialogue sources, formalize seven conditional dynamics, bind them to fixed-goal τ3-bench tasks, evaluate agents with nine turn-level checks, and train models on successful dynamics trajectories.

### Key components

- Human-grounded state S=(T,I,D,A,E,P), representing task, information, decision, authorization, engagement, and process state. Evidence: “We represent the user’s conversationally expressed interaction state across six set-valued components:” and “S=(T,I,D,A,E,P). (1)”
- Seven conditional dynamics: grounded concern before commitment, grounded negative reaction, provisional constraint revision, reverse-dependency disclosure, staged execution ordering, temporary comparison branch, and verification before fallback. Evidence: “finalizing seven recurring user dynamics.” and “Table 2 summarizes all seven dynamics”
- Task binding preserves the original task goal, policy, and final requirements while filling dynamic-specific placeholders. Evidence: “while keeping the original goal, policy, and final requirements unchanged.”
- Interactive simulation uses an LLM user simulator, mistake-priority rules, and an LLM reviewer that checks each proposed user reply. Evidence: “Mistake rules take priority” and “Before each reply is sent, an LLM reviewer checks and revises it if needed”
- Turn-level evaluation uses six state checks plus evidence grounding, tool validity, and policy compliance. Evidence: “We evaluate each conversation with nine binary local checks.”
- LFB measures the average share of failed local-check categories, while SZF measures task completion with no failed checks. Evidence: “LFB is the average share of the nine check categories that fail per conversation” and “SZF is the share completing the task with no failed checks”

### Assumptions

- The six dimensions sufficiently represent the user-state changes relevant to the selected fixed-goal tasks. Evidence: “we identify seven recurring user dynamics” and “we represent the user’s conversationally expressed interaction state across six set-valued components”
- The LLM simulator and local evaluator are usable proxies after blinded human validation. Evidence: “both user simulation and turn-level local evaluation rely on LLMs” and “which we audit through blinded human validation”
- Dynamic bindings preserve task comparability when added to ordinary τ3-bench tasks. Evidence: “without changing the underlying task” and “keeping the original goal, policy, and final requirements unchanged”

## Main claims

- **The paper’s central contribution is a shared human-grounded state that unifies simulation, evaluation, and training.**
  - Evidence: [b00010-f7e037973c] “One interaction state unifies simulation, evaluation, and training.”; [b00007-c9cee77d17] “a shared, human-grounded user interaction state unifies dynamic user simulation, turn-level agent evaluation, and trajectory training.”
- **The state separates six aspects of user interaction rather than collapsing them into a single cooperative behavior variable.**
  - Evidence: [b00031-140a1129c4] “Task (T) Active user goals and their current constraints. Information (I) Supplied facts, user beliefs, and open questions raised in dialogue. Decision (D) The option or plan the user has currently selected.”; [b00031-140a1129c4] “Authorization (A) Actions the user has approved, withheld, or refused. Engagement (E) Expressed emotion and willingness to cooperate. Process (P) Topic focus or step order requested by the user.”
- **The benchmark dynamics are human-grounded and conditional on agent behavior, including escalation after repeated mistakes.**
  - Evidence: [b00025-c4bd4315ff] “A second annotator independently reviewed supporting and borderline cases for each candidate”; [b00039-5d9cbc5ca6] “If the agent mishandles an expressed need, the dynamic instead updates engagement E and authorization A through corrections, withheld approval, or exit”
- **The local evaluator is designed to preserve earlier failures even if later recovery produces the correct final state.**
  - Evidence: [b00049-4c3c3d3504] “LLM judge inspects every agent message and tool call using only the dialogue, policy, tool definitions, and tool outputs available up to that turn, without seeing the user simulator’s hidden task instructions or final rewards. A check fails if any turn commits a substantive violation, and later recovery does not erase an earlier error (Appendix Table 5).”

## Results

- **Adding user dynamics lowered pass1 by 7.97–14.95 percentage points across all five evaluated agents on identical underlying tasks.**
  - Context: This is the principal controlled comparison between ordinary and dynamics simulation.
  - Evidence: [b00064-e2472ca045] “adding user dynamics lowers pass1 by 7.97–14.95 percentage points relative to ordinary simulation across all five models”; [b00064-e2472ca045] “On identical underlying tasks”
- **The degradation was especially large for verification before fallback and staged execution, while four other dynamics produced smaller reductions.**
  - Context: Dynamic-type sensitivity indicates that approval, ordering, and verification are particularly difficult interaction states.
  - Evidence: [b00066-8d28c3eeb4] “Four dynamics (negative reaction, constraint revision, reverse-dependency disclosure, and comparison branch) produce moderate reductions of 0.69 to 8.98 pp.”; [b00066-8d28c3eeb4] “The remaining three (concern before commitment, staged execution ordering, and verification before fallback) cause much larger drops of 13.18 to 28.38 pp.”
- **Among successful dynamics runs, 71.0–91.8% contained at least one local failure; for DeepSeek V4 Flash, dynamics task success was 40.75% while SZF was 11.83%, and for Qwen3.6-27B the corresponding values were 33.41% and 3.24%.**
  - Context: This result supports the paper’s claim that final task success is insufficient as an interaction-quality metric.
  - Evidence: [b00068-944fac1c77] “Across every model, 71.0–91.8% of successful dynamics runs contain at least one local failure”; [b00068-944fac1c77] “DeepSeek V4 Flash succeeds on 40.75% of dynamics tasks yet reaches only 11.83% SZF”; [b00068-944fac1c77] “Qwen3.6-27B drops from 33.41% to 3.24%”
- **Dynamics SFT increased dynamics pass1 by 6.49–8.80 percentage points over base models across 4B, 9B, and 27B, and it outperformed ordinary SFT on both ordinary and dynamics tests.**
  - Context: The selected dynamics-SFT configurations improved the target condition without sacrificing the ordinary benchmark.
  - Evidence: [b00073-4ba44201e3] “dynamics SFT increases dynamics pass1 by 6.49–8.80 pp over base models and outperforms ordinary SFT on both tests.”; [b00073-4ba44201e3] “At 9B, training only on homogenized ordinary dialogues increases ordinary pass1 (78.33% to 86.67%) while lowering dynamics pass1 (58.15% to 56.85%).”; [b00073-4ba44201e3] “dynamics SFT raises dynamics pass1 to 66.96% alongside ordinary pass1 (89.44%) and pass3 (83.33%).”
- **The dynamics-SFT Qwen3.5-4B model surpassed the base Qwen3.5-27B model on every reported dynamics metric.**
  - Context: This is the paper’s strongest efficiency-oriented comparison between training and scale.
  - Evidence: [b00074-3b75a2ede3] “dynamics-SFT Qwen3.5-4B surpasses base Qwen3.5-27B on every dynamics metric”; [b00074-3b75a2ede3] “pass1 (62.48% vs. 61.62%), pass3 (47.62% vs. 45.89%), LFB (17.04% vs. 19.22%), and SZF (12.99% vs. 7.65%)”
- **Dynamics SFT reduced dynamics LFB by 23.5–33.9% relative to base models and also improved ordinary-dialogue local quality at 27B.**
  - Context: The result suggests the training signal affected local execution rather than only dynamic-task success.
  - Evidence: [b00077-6b655298f2] “reducing dynamics LFB by 23.5–33.9% (relative) over base models”; [b00077-6b655298f2] “at 27B, dynamics SFT lowers ordinary LFB from 16.67% (13.33% under ordinary SFT) to 11.17%”; [b00077-6b655298f2] “more than doubles ordinary SZF from 14.44% to 30.00%”

## Experimental evaluation

### Datasets

- Text-based τ3-bench airline, retail, and telecom domains; the five-agent benchmark contains 1,367 task–dynamics bindings.
  - Evidence: [b00054-7fb63d7476] “the airline, retail, and telecom domains of text-based τ3-bench”; [b00058-bcd9104be0] “across 1,367 task–dynamics bindings spanning airline, retail, and telecom”
- The fine-tuning data uses official airline and retail training splits, with successful teacher trajectories and 1,000-dialogue mixtures.
  - Evidence: [b00060-bcc4ad9b12] “the official airline and retail training splits”; [b00060-bcc4ad9b12] “We form 1,000-dialogue mixtures with 0%, 60%, 80%, or 100% dynamics dialogues”
- Fine-tuning evaluation uses held-out airline and retail test splits with 60 ordinary tasks and 231 dynamics bindings.
  - Evidence: [b00061-8b93c319aa] “held-out airline and retail test splits (60 ordinary tasks, 231 dynamics bindings, three trials each)”

### Baselines

- Ordinary simulation uses the original task instructions without added dynamics; untreated base models and ordinary-SFT models are compared with dynamics-SFT models.
  - Evidence: [b00058-bcd9104be0] “three paired trials under ordinary simulation (the original task instructions with no added dynamic)”; [b00060-bcc4ad9b12] “comparing base (untreated), ordinary-SFT, and dynamics-SFT models at each size”
- The scale comparison includes Qwen3.5 base models at 4B, 9B, and 27B.
  - Evidence: [b00060-bcc4ad9b12] “We fine-tune Qwen3.5-4B, 9B, and 27B”; [b00074-3b75a2ede3] “scaling base Qwen3.5 nearly 7× from 4B to 27B”

### Metrics

- pass1, pass2, and pass3 measure repeated-trial task success; LFB measures local failure breadth; SZF measures success without failed local checks.
  - Evidence: [b00058-bcd9104be0] “we report passk (k∈{1,2,3}, all-k-trial success) alongside LFB and SZF”; [b00052-805ca0bf8e] “LFB is the average share of the nine check categories that fail per conversation”; [b00052-805ca0bf8e] “SZF is the share completing the task with no failed checks”
- Human validation reports plausibility, goal alignment, agreement, Cohen’s kappa, and Pearson correlation for LFB.
  - Evidence: [b00081-a2649caf50] “simulated users plausible in 96.00% (96.00% agreement) and goal-aligned in 93.33% (94.00% agreement)”; [b00081-a2649caf50] “annotators reach Cohen’s κ=0.630 (Cohen, 1960) (92.59% agreement) and Pearson LFB correlation r=0.720”

### Ablations

- The training sweep varies dynamics proportion across 0%, 60%, 80%, and 100%, and compares balanced with unbalanced sampling across seven dynamics.
  - Evidence: [b00159-df8ea2e9cb] “1,000-dialogue mixture (0%, 60%, 80%, or 100% dynamics”; [b00159-df8ea2e9cb] “balanced sampling repeats round-robin selection equally across the seven dynamic types”
- The paper reports all 21 trained models and three untreated base models, providing a broader mixture and sampling sensitivity analysis than the selected main-table runs.
  - Evidence: [b00176-7eb62f8b15] “all 21 trained models and the three base (untreated) models”; [b00061-8b93c319aa] “Table 4 reports one selected dynamics-SFT run per size”

### Negative results

- Ordinary SFT did not reliably improve dynamics performance and reduced Qwen3.5-9B dynamics pass1 from 58.15% to 56.85%.
  - Evidence: [b00010-f7e037973c] “ordinary SFT does not reliably improve dynamic performance”; [b00010-f7e037973c] “lowering single-trial dynamics success (pass1) from 58.15% to 56.85% at Qwen3.5-9B”
- The largest evaluated model experienced the steepest drop under user dynamics.
  - Evidence: [b00010-f7e037973c] “the largest evaluated model suffers the steepest drop under user dynamics (14.95 points)”
- The benchmark remains vulnerable to local failures even when final task completion succeeds.
  - Evidence: [b00068-944fac1c77] “Because models can still succeed after intermediate errors”; [b00068-944fac1c77] “final outcomes mask poor user experience”


## Limitations

- Coverage is restricted to seven dynamics, three text-based τ3-bench domains, and one dynamic at a time; combined dynamics and other domains remain untested.
  - Evidence: [b00085-36e4c3d8a5] “our evaluation covers seven user dynamics in three text-based τ3-bench domains, tested one dynamic at a time.”; [b00085-36e4c3d8a5] “Real conversations may combine multiple dynamics or unfold in domains with different norms.”
- Text-only simulation omits nonverbal and paralinguistic cues that may signal changing concern or cooperation.
  - Evidence: [b00085-36e4c3d8a5] “text-only simulation omits spoken cues such as tone, pauses, and interruptions”
- Both user simulation and local evaluation rely on LLMs, so human validation does not eliminate all edge-case divergence.
  - Evidence: [b00085-36e4c3d8a5] “both user simulation and turn-level local evaluation rely on LLMs”; [b00085-36e4c3d8a5] “both user simulation and turn-level local evaluation rely on LLMs, which we audit through blinded human validation (Section 7) but which may still diverge from human users in edge cases”
- The selected dynamics-SFT configurations were chosen using test scores, which can bias the main comparison upward.
  - Evidence: [b00061-8b93c319aa] “Table 4 reports one selected dynamics-SFT run per size (highest dynamics pass1 among runs surpassing ordinary SFT on both splits).”; [b00061-8b93c319aa] “Because selection uses test scores”

## Reproducibility

**Status:** partial

The methodological description is unusually detailed, including QLoRA settings, software versions, seeds, and evaluation roles, but independent reproduction remains incomplete without released implementation, dynamic bindings, prompts, and model artifacts.

**Available artifacts**

- The document specifies benchmark domains, task counts, trial counts, model roles, mixture ratios, sampling strategies, seeds, training settings, and inference settings.
- The document reports a complete 21-run training comparison in Appendix Table 10 and detailed human-validation protocols.

**Missing pieces**

- The supplied blocks do not state that code, generated bindings, simulator prompts, reviewer prompts, model checkpoints, or the anonymized enterprise corpus are released.
- The internal enterprise corpus is explicitly not released.
- The selected-run protocol uses test scores, complicating unbiased replication of the headline SFT comparison.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines human-grounded conditional user dynamics, a shared six-dimensional state, and state-coupled local evaluation with trajectory training.
- Usefulness: High for agent evaluation and training because the reported controlled comparisons show substantial degradation under dynamic users and expose failures hidden by final task success.
- Confidence: medium
- Recommended action: read
- Rationale: The paper presents strong paired benchmark evidence, multiple model sizes, negative results for ordinary SFT, detailed local metrics, and blinded human validation. Confidence is moderated by LLM-based simulation and judging, limited domain and dynamic coverage, and selection of main SFT runs using test scores.

## Uncertainties

- **It is unclear how well the seven dynamics transfer to domains beyond airline, retail, and telecom or to conversations containing multiple simultaneous dynamics.** — The paper’s principal conclusions may depend on the selected domains and isolated-dynamic setup.
  - Evidence: [b00085-36e4c3d8a5] “Real conversations may combine multiple dynamics or unfold in domains with different norms.”
- **The degree to which LLM-generated user behavior and LLM local judging match real users in rare or adversarial cases remains unresolved.** — Both the measured degradation and the reported local failures depend on these components.
  - Evidence: [b00085-36e4c3d8a5] “may still diverge from human users in edge cases”; [b00081-a2649caf50] “GPT-5.5 reaches κ=0.601 (88.22% agreement) and r=0.704”
- **The headline SFT gains may be sensitive to selecting one run per size using test performance.** — Test-based selection can make the reported comparison less representative of an independently chosen training configuration.
  - Evidence: [b00061-8b93c319aa] “highest dynamics pass1 among runs surpassing ordinary SFT on both splits”; [b00061-8b93c319aa] “Because selection uses test scores”

## Open questions

- Do combined user dynamics produce additive, interacting, or qualitatively different failures?
- How do the nine local checks perform when evaluated by a larger and more diverse pool of human annotators across domains?
- Do dynamics-SFT gains persist under unseen domains, unseen dynamics, and independently selected checkpoints?
- Which individual state dimensions contribute most to the training gains?

## Proposed AIDB experiments

- **Hypothesis:** Training on mixed multi-dynamic trajectories improves robustness to interaction compositions beyond training on isolated dynamics.
  - Baseline: The selected dynamics-SFT models trained on isolated single-dynamic trajectories, evaluated against untreated and ordinary-SFT models.
  - Primary metric: Dynamics pass1 and SZF on held-out tasks containing two or more simultaneous dynamics, with LFB as a secondary metric.
  - Stop condition: Stop if mixed-dynamics training does not improve SZF or pass1 over the isolated-dynamics baseline on the held-out composite set.
- **Hypothesis:** The reported dynamics-SFT gains remain when checkpoint selection is performed without using test scores.
  - Baseline: A prespecified validation-selected dynamics-SFT checkpoint compared with untreated and ordinary-SFT checkpoints at 4B, 9B, and 27B.
  - Primary metric: Held-out test dynamics pass1, SZF, and LFB, with selection made only on a separate validation split.
  - Stop condition: Stop if the dynamics-SFT advantage over ordinary SFT disappears on the untouched test split.
- **Hypothesis:** Human-rated local correctness and user experience improve in proportion to automated SZF and LFB gains across unseen domains.
  - Baseline: Untreated, ordinary-SFT, and dynamics-SFT models evaluated on an unseen tool-use domain with blinded human labels.
  - Primary metric: Human–model agreement for the nine checks, human-rated user plausibility, and correlation between human LFB and automated LFB.
  - Stop condition: Stop if automated improvements are not accompanied by improved human-rated local correctness or if evaluator agreement materially falls below the reported validation levels.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:46.249800+00:00`
- Document SHA-256: `fd4d98737d9221650bd20a1078d1a6d1d959b85185cb9b1c5d8e7a62e1949d8d`
- Metadata SHA-256: `14326bde680894575f758e7cea0a4e5c863b0167cd4d3d18f70e779f67b90705`
- Blocks: 190
- Deterministic repair attempts: 0
