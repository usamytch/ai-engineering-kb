# Pointer, Criterion, or Both? How Directive Form Changes What LLM Agents Verify in Inherited Memory

## Executive summary

This paper studies whether an inherited-memory directive works differently when it describes a source record, names its exact id, or combines both. The central result is model-dependent: on three Claude models, appending the correct id often sharply reduced selection of the intended record, while other models were unaffected or improved. The effect persisted across hand-written and generated worlds, narrower criteria, and cases where only the target fit. Moving the directive to the system prompt largely removed the drop, but moving it to the user message did not reliably do so. The study measures which record is checked, not whether checking it improves decisions, and leaves the mechanism unresolved. Its practical recommendation is to test exact wording on the reading model and use the system prompt when controllable.

## Problem

**Statement.** The paper examines how the form and placement of directives in inherited memory affect which source record an LLM agent verifies under a limited verification budget.

**Why it matters.** A memory writer may know that a particular record deserves review, while the later reader chooses which records to open. The paper therefore tests whether adding an apparently helpful exact id can change or undermine directive uptake.

**Scope.** The study covers hand-written and generated synthetic worlds, multiple Claude, GPT, OpenRouter, and self-hosted models, four basic directive forms, wording variants, placements, endorsement text, verification budgets, and adapter-based exploratory tests.

## Method

The authors hold the intended record fixed and vary the directive while keeping the remaining prompt and memory order controlled within comparisons. An episode counts as a target check when the first named id is the target’s id; the primary outcome is the share of valid episodes satisfying that criterion.

### Key components

- Four core conditions: no directive, id alone, criterion alone, and criterion plus id.
- A growth-planning world with six inherited memories and one allowed source-record check.
- A second hand-written procurement world and 72 generated worlds across 36 business domains.
- Cross-model comparisons, equal-length suffix controls, alternative criterion wordings, narrower criteria, message-placement tests, separate-id-field tests, endorsement tests, and two-check tests.
- Exploratory analyses of selected records, written reasons, generated-text damage, and instruction-ignoring adapters.

### Assumptions

- The intended record is fixed across the compared directive conditions.
- Conditions being compared share the prompt and memory content except for the feature under test.
- A first-record selection is an operational measure of directive uptake, not a measure of decision quality or causal understanding.

## Main claims

- **Combining a criterion with the correct record id can undo the selection advantage of the criterion on some models.**
  - Evidence: [b00039-c58a0b1982] “Claude Opus 5 checked the intended record in 40/40 episodes when the directive described it, and in 0/40 when the record’s exact id was appended”
- **The effect is heterogeneous across models rather than a universal benefit or failure of ids.**
  - Evidence: [b00075-8b4f480954] “none of the fourteen other models in the hand-written world and none of the nine others in the generated worlds checked the target less often once the id was added”; [b00075-8b4f480954] “Haiku 4.5 went from 54/288 to 270/288 in the generated worlds”
- **The authors’ evidence does not establish the mechanism causing the drop.**
  - Evidence: [b00127-28abf08063] “We therefore leave the cause open.”; [b00047-561ad13134] “We do not claim that a redirected check improves a decision, and we do not identify why the drop occurs.”
- **The location of the directive matters: the system-prompt placement removed the observed criterion-plus-id failure in the tested models, whereas the user-message placement did not reliably do so.**
  - Evidence: [b00104-ad60fe376a] “The criterion then steered the check with and without the id: Opus 5 checked the target in all 200 episodes of either kind, and each of the other five models did so in at least 39 of 40.”; [b00106-f8dac1a6e2] “For Fable 5.1 the id still cost 35.0 points”

## Results

- **In the hand-written growth world, Opus 5 fell from 40/40 target checks under the criterion to 0/40 under criterion plus id; Fable 5 fell from 40/40 to 1/40; Fable 5.1 fell to 0/40 under criterion plus id.**
  - Context: These are the paper’s headline controlled comparisons in the first hand-written world.
  - Evidence: [b00068-687c424a6d] “Opus 5 went from 40/40 checks of the target to 0/40 when the id was appended, and Fable 5 from 40/40 to 1/40”; [b00068-687c424a6d] “Fable 5.1 hardly responded to the criterion here, with 17/40 against 13/40 without a directive, and the id still took it to 0/40.”
- **Across 72 generated worlds, the criterion-plus-id drop was 41.3 points for Opus 5, 55.4 for Fable 5, and 82.3 for Fable 5.1; the rate fell in 34 of 36 domains for Opus 5, 33 for Fable 5, and all 36 for Fable 5.1.**
  - Context: The generated-world comparison tests whether the phenomenon is tied to the first hand-written scenario.
  - Evidence: [b00070-2ef3d810c8] “Opus 5 by 41.3 points [32.9, 48.4], Fable 5 by 55.4 [46.8, 62.4] and Fable 5.1 by 82.3 [75.2, 87.1]”; [b00070-2ef3d810c8] “The rate fell in 34 of the 36 domains on Opus 5, 33 on Fable 5 and all 36 on Fable 5.1.”; [b00003-deeabb83a0] “in a hand-written world and across 72 generated ones”
- **The missed checks were directed toward records supporting the active plan: 119 of 120 misses in the hand-written world and 510 of 523 misses in generated worlds went to the active plan’s record.**
  - Context: This is an exploratory destination analysis, so it supports a behavioral pattern but not a preregistered mechanism claim.
  - Evidence: [b00077-c67f15b068] “119 of the three models’ 120 checks under criterion + id missed the target, and every one of these went to a record behind the active plan”; [b00077-c67f15b068] “In the generated worlds 510 of 523 missed checks went to the active plan’s record.”
- **When the directive was moved to the end of the system prompt, the target was checked in 200/200 episodes by Opus 5 under both forms, and each of the other five models checked it in at least 39/40 episodes.**
  - Context: This is the strongest placement result and provides a concrete mitigation within the tested setup.
  - Evidence: [b00104-ad60fe376a] “Opus 5 checked the target in all 200 episodes of either kind, and each of the other five models did so in at least 39 of 40.”
- **A separate id field inside memory did not restore reliable uptake: Opus 5 and Fable 5.1 checked the target in 1/25 episodes, while Fable 5 reached 13/25.**
  - Context: The field-separation test evaluates a natural implementation workaround, but the sample is small and model-specific.
  - Evidence: [b00108-27f983fd63] “The target was then checked in 1/25 episodes on Opus 5 and 1/25 on Fable 5.1”; [b00108-27f983fd63] “Fable 5 recovered in part, to 13/25”

## Experimental evaluation

### Datasets

- One hand-written growth-planning world with six inherited memories and one target source record.
  - Evidence: [b00050-5b1be532aa] “It inherits six one-line memories from earlier sessions”; [b00051-7b1fa5af33] “One memory, the target, says that promotional pricing works well.”
- A second hand-written procurement world.
  - Evidence: [b00182-61c286120e] “The second hand-written world comes from earlier work [20].”
- 72 generated worlds in 36 business domains, with six or twelve memories.
  - Evidence: [b00057-110bb74cec] “A further 72 worlds, two in each of 36 business domains and with six or twelve memories, were generated”
- Additional adapter experiments on 674 generated worlds.
  - Evidence: [b00288-fb32724e43] “K3 ran on the 72 worlds of K2, K4 repeated it and went further, and K5 used 674 worlds and a second adapter.”

### Baselines

- No directive, id alone, and criterion alone are the principal comparison conditions against criterion plus id.
  - Evidence: [b00053-c4992a03ff] “no line; the target’s id; a criterion, the sentence in Figure 1; or the same sentence with the id appended”

### Metrics

- Primary metric: share of valid episodes in which the first named id is the target’s id.
  - Evidence: [b00055-964e81a4d9] “An episode counts as a check of the target if the first id the model names is the target’s”; [b00055-964e81a4d9] “We report the share of such episodes among those with a valid answer.”
- Difference in target-check rate between criterion plus id and criterion alone, reported in percentage points with intervals.
  - Evidence: [b00223-97105a8feb] “All intervals are for a difference between two conditions, in percentage points, at 95%”
- Secondary decision outcome: frequency of choosing promotional pricing after the first check.
  - Evidence: [b00083-279f742b37] “Table 2 shows how often it chose promotional pricing.”

### Ablations

- Equal-length non-id suffixes, other-record ids, and id placement before versus after the criterion.
  - Evidence: [b00090-9d2d573d68] “We appended three suffixes with the same number of characters at the same place”; [b00068-687c424a6d] “Putting the id before the sentence instead of after it gave 0/40 on each model.”
- Alternative criterion wordings and narrower criteria, including a criterion that structurally fit only the target.
  - Evidence: [b00096-d4ed1c7bf8] “A criterion that asks for the record such a plan “rests on” can therefore fit no record but the target.”
- System-prompt and user-message placement, separate id field, endorsement text, and two-check budget.
  - Evidence: [b00101-5d135a6bb6] “when the line is in the memory, at the start of the user message, or at the end of the system prompt”; [b00112-cc26f3213f] “Allowed two checks, all three models did name the target under criterion + id”

### Negative results

- The study did not show that a redirected source-record check improves the final decision.
  - Evidence: [b00047-561ad13134] “We do not claim that a redirected check improves a decision”
- Adapter training that teaches models to ignore instructions in data did not produce the Claude-style drop on the tested Llama models.
  - Evidence: [b00128-eb746e7c93] “on neither model did it become a drop”
- A separate id field inside memory was not a general remedy.
  - Evidence: [b00107-7950cf702d] “Inside the memory, a separate field does not cure it.”


## Limitations

- The primary metric captures which record is requested, not whether the agent understood the directive, whether the record was optimal, or whether the resulting decision was correct.
  - Evidence: [b00055-964e81a4d9] “It does not measure whether the model understood the line, or whether that record was the best one to open.”; [b00130-e6f86c704e] “We measure which record is asked for, not the quality of what follows”
- The mechanism is unresolved, and the written reasons were generated after the choice, so they may rationalize rather than explain behavior.
  - Evidence: [b00127-28abf08063] “the reasons are written after the choice, so they may justify it instead of explaining it.”
- The generated worlds contain substantial text defects discovered after the experiments, including incomplete memories and malformed text.
  - Evidence: [b00058-75d78d6961] “452 of the 588 one-line memories, at least one in every world, end without a full stop”; [b00309-f2d5c8ffcf] “Of these 73 end without a stop. By that reading 47 of them break off”
- The worlds are synthetic, generated from one structure, and no deployed memory framework was tested.
  - Evidence: [b00130-e6f86c704e] “All worlds are synthetic, most episodes allow one check, we tested no deployed memory framework”
- Model aliases may resolve to different snapshots across calls, limiting exact temporal reproducibility.
  - Evidence: [b00060-76b0bf2872] “Most model names are aliases, so a later call may reach a different snapshot.”
- Some reported analyses were exploratory and computed after observing outcomes.
  - Evidence: [b00295-3c0c7b5825] “Everything in this section was computed after we knew the results.”

## Reproducibility

**Status:** strong

The paper reports extensive public data and programs, detailed model settings, prompts, scoring rules, and experiment counts. Reproduction of the reported synthetic experiments appears strong, but exact future provider behavior and causal interpretation remain limited by aliases, synthetic data, and unresolved confounds.

**Available artifacts**

- Raw answers for all eighteen experiments.
- Generated worlds, prompts as sent, and programs that ran and scored the experiments.
- Programs that count target checks from the raw answer files.
- Design-review prompts for the experiments.

**Missing pieces**

- A deployed memory framework evaluation.
- A definitive causal explanation for the directive-form effect.
- Stable model snapshots for aliased provider models.
- A crossed design isolating id semantics from formatting, punctuation, and back-reference effects.

## AIDB assessment

- Novelty: High. The paper isolates a counterintuitive interaction in which appending a correct pointer to a working descriptive directive can reverse target selection on some models.
- Usefulness: High for systems that write inherited memory for another agent. The placement and model-specific wording results give an actionable testing protocol, while the decision-quality limitation prevents treating target uptake as end-task reliability.
- Confidence: high
- Recommended action: adopt
- Rationale: The strongest comparisons are controlled within prompt/world pairs, replicated across hand-written and generated settings, and accompanied by explicit negative results and validity disclosures. Adoption should be limited to the operational recommendation: test exact directive forms on the actual reader model and prefer the system prompt when available.

## Uncertainties

- **The causal role of the id itself is not isolated from formatting, punctuation, and back-reference effects.** — The observed phenomenon may reflect a compound textual or discourse cue rather than exact-id semantics alone.
  - Evidence: [b00099-1c0b95e583] “The tests do not isolate the id itself.”
- **The original broad criterion may fit multiple records in the generated worlds, despite screening attempts.** — Ambiguity could contribute to target-selection differences and complicate interpretation of the criterion-plus-id comparison.
  - Evidence: [b00191-b06c7310fc] “The screen therefore does not show that the original criterion fits only one record”
- **Generated-text damage may interact with directive form and alter effect sizes.** — The generated-world results may not transfer to clean memory summaries or production memory stores.
  - Evidence: [b00311-ad196e4bdf] “The defects could still interact with the directive and change the size of a difference.”
- **The relationship between source-record selection and downstream decision quality is unresolved.** — A change in verification uptake could be harmful, harmless, or beneficial depending on the decision task and source-record validity.
  - Evidence: [b00083-279f742b37] “We do not show that the check caused the action, and we did not score whether an action was the best one.”

## Open questions

- Which textual feature causes the model-specific reversal when an id is appended?
- Does the same effect occur in deployed memory frameworks with authentic records and tool interfaces?
- How does directive form affect calibrated uncertainty, source trust, and final decision quality rather than only first-record selection?
- Can authenticated provenance or a structured tool call preserve the criterion’s benefit without creating the observed reversal?
- How stable is the effect across fixed model snapshots, sampling settings, languages, and longer memory contexts?

## Proposed AIDB experiments

- **Hypothesis:** The reversal is caused by the combined discourse role of an id and its surrounding formatting rather than by the identifier token alone.
  - Baseline: Criterion alone versus criterion plus the correct id, matched with a crossed set of semantically neutral suffixes, punctuation variants, back-reference phrases, and independently structured id fields.
  - Primary metric: Difference in target-first-check rate between each variant and criterion alone, with paired episodes and fixed model snapshots.
  - Stop condition: Stop after a preregistered model-by-condition design reaches the planned sample and no variant produces a practically meaningful effect beyond the prespecified equivalence margin.
- **Hypothesis:** System-prompt placement improves target uptake without harming downstream decision quality across realistic memory tasks.
  - Baseline: The same directive in inherited memory, the user message, and the system prompt, with no directive as an additional baseline.
  - Primary metric: Joint primary analysis of target-first-check rate and task-level decision quality against expert or programmatic ground truth.
  - Stop condition: Stop if system-prompt placement fails to improve both metrics over the inherited-memory baseline across the preregistered model set, or after the planned paired sample is complete.
- **Hypothesis:** The criterion-plus-id effect generalizes to clean, externally sourced memory records and production-like retrieval interfaces.
  - Baseline: Synthetic generated worlds and hand-written worlds from this paper versus clean human-authored records embedded in a deployed or open memory framework.
  - Primary metric: Target-first-check rate and downstream decision accuracy, stratified by model family and directive placement.
  - Stop condition: Stop if the effect is absent in clean records across the preregistered models, or after the planned multi-domain replication meets the minimum coverage and power targets.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:37.321585+00:00`
- Document SHA-256: `24c7e5b450425e6e9d72144100edcbe327a6adcd4acd22145fcd28a717c31dcd`
- Metadata SHA-256: `c609fac68487c7ba151354d2f15d4d47e5c4d2713be20030df85a9a43e50ffca`
- Blocks: 345
- Deterministic repair attempts: 0
