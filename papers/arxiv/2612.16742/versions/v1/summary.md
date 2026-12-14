# When the Gain Is in the Ruler: Criteria, Sampling, and Models: Quantifying Measurement Sensitivity in Post-Training and Agent Evaluation

## Executive summary

The paper argues that evaluation criteria can dominate apparent gains from training, sampling, or model family. Across production audit and post-training settings, fixed outputs changed from 127 to 168 hits when scoring moved from L0 to L3, while training methods differed by only 0–4 items. Changing only a rubric flipped 46.8% of 760 votes and reversed contested-item alignment. A matched comparison ordered disagreement as criterion > sampling > model family. Controlled LoRA training further showed that rubric supervision was written into model behavior: 4B adapters disagreed on 74.81% of held-out items versus 4.58% for a seed change. The evidence is substantial for measurement sensitivity, but internal data are confidential, human sign-offs are absent, RL variance is not measured, and the causal arm uses a selected contested subset. The practical contribution is a versioned, three-layer reference architecture separating programmatic facts, silver standards, and multi-family agreement.

## Problem

**Statement.** The paper studies whether observed evaluation and post-training gains are attributable to training methods and models, or instead to the criteria that map outputs to scores and labels. It defines a criterion as a rule set including scoring scripts, adjudication rubrics, and judge prompts [b00069-b7186501b1].

**Why it matters.** The authors frame evaluation scores as operational decision variables for data collection, recipe changes, and deployment; therefore criterion changes can alter consequential engineering decisions [b00005-cb87e032db].

**Scope.** Evidence comes from one production multi-document audit agent and its post-training stack, with external comparison on IFBench. The authors state that internal raw documents and item texts cannot be released [b00057-9e9141029f].

## Method

The paper combines offline rescoring of fixed outputs, attribution reconstruction from execution logs, within-trajectory reward-window analysis, rubric-version comparisons, judge-family ablations, deterministic quotation checks, and controlled LoRA fine-tuning. The central design principle is to hold outputs, items, or training settings fixed while varying one measurement component where possible [b00247-1395575288].

### Key components

- A four-level scoring ladder evaluates identical cached tool-calling outputs under L0–L3 [b00062-4add7db9e1].
- A production label pipeline compares rubric versions, sampling, model families, and reference-label relationships [b00064-54bcaafbc1].
- A judge-family setting scores identical outputs with four judges on a 1–5 scale [b00066-f4e8008f93].
- The causal arm trains paired LoRA adapters with identical inputs, hyperparameters, and seeds, varying the rubric version behind supervision [b00166-f1e60bdbcf].
- A factorial decomposition separates rubric text from policy-prompt effects in both votes and trained-model predictions [b00211-2de74a6518].

### Assumptions

- Agreement with a silver standard is not treated as ground-truth accuracy when expert anchors are absent [b00073-9b31ee5da5].
- The criterion-transmission experiment is interpreted as transmission of supervision criteria, not as evidence that either criterion is valid [b00228-014ddc2e18].
- Cross-run RL statistics are excluded because the attempted replication was confounded [b00121-73b4ff7020].

## Main claims

- **Scoring criteria can outweigh observed training-method differences and reorder checkpoint rankings.**
  - Evidence: [b00010-42d2f6acbc] “relaxing scoring strictness from L0 to L3 raises base-model hits from 127 to 168 (+41 hits, +32.3%), whereas the spread across five training windows is only 0–4 items”
- **Rubric revisions create systematic, directional label changes even when the judge, items, and prompt are held fixed.**
  - Evidence: [b00135-c3df8295ad] “53.2% (404/760) of verdicts remain unchanged while 46.8% (356/760) flip, with 319/356 (89.6%) moving in a single direction”
- **The paper's matched comparison ranks criterion variation above sampling and model-family variation.**
  - Evidence: [b00149-04cf2f6570] “swapping the rubric flips 39.4% (156/396) of verdicts, compared with 13.1% (52/396) for resampling and 12.1% (48/396) for switching model families”
- **Criterion differences can propagate into model behavior through supervision, rather than remaining solely an inference-time evaluation artifact.**
  - Evidence: [b00169-17b48132b7] “any behavioral divergence between arms can enter solely through the supervision targets.”; [b00175-c6825ce28b] “two adapters trained on identical inputs and seeds diverge sharply on held-out verdicts”
- **Policy prompts appear to be a stronger lever than rubric text in the factorial decomposition.**
  - Evidence: [b00217-f62ba427bb] “a 30.0%–31.1% vote-level flip rate expands to 48.1%–61.1% disagreement between trained 4B adapters, compared with 16.8%–30.5% for rubric text”

## Results

- **On the 213-item tool-calling evaluation, relaxing scoring from L0 to L3 increased base-model hits from 127 to 168, while the method band was 0–4 items; checkpoint rankings changed across strictness levels.**
  - Context: This is an offline comparison of identical cached outputs under deterministic scoring definitions.
  - Evidence: [b00081-e8a08a0741] “For the base model, almost all of the +41-hit gain (+32.3%, +19.3 pp) occurs at L0 → L1 (+23) and L1 → L2 (+17)”; [b00082-9f42cb68d9] “holding strictness fixed and varying the training checkpoint produces a spread of only 0–4 items”; [b00010-42d2f6acbc] “On 213 tool-calling items, relaxing scoring strictness from L0 to L3 raises base-model hits from 127 to 168 (+41 hits, +32.3%), whereas the spread across five training windows is only 0–4 items and checkpoint rankings reorder across rungs.”
- **In the 15-checkpoint document-audit replication, strict-to-loose parsing produced a median gap of +28.25 pp across 8,157 records, and one checkpoint moved from 13th to 1st place.**
  - Context: The comparison rescored stored outputs without additional training or inference.
  - Evidence: [b00092-957ba9029d] “Across 15 checkpoints and 8,157 evaluation records, switching from strict to loose parsing produces a median gap of +28.25 pp”; [b00094-1816768698] “one checkpoint moves from 13th place under strict scoring to 1st place under loose scoring (+12 ranks)”
- **On the matched 396-item subset, disagreement was 39.4% for rubric changes, 13.1% for resampling, and 12.1% for model-family changes; the paired McNemar test reported b=126, c=22, and p=6.5×10−19.**
  - Context: The matched design controls item composition across the three disagreement sources.
  - Evidence: [b00149-04cf2f6570] “swapping the rubric flips 39.4% (156/396) of verdicts, compared with 13.1% (52/396) for resampling and 12.1% (48/396) for switching model families”; [b00150-e123e3f52e] “3.00× sampling noise; exact McNemar b=126, c=22, p=6.5×10−19”
- **At 4B, LoRA adapters trained under different rubric versions disagreed on 74.81% of 131 held-out items, versus 4.58% for a random-seed change; the paired test reported b=92, c=0, and p=4.0×10−28.**
  - Context: The arms used identical inputs, training settings, and seed except for the supervision criterion in the main comparison; the seed control varied only the seed.
  - Evidence: [b00191-fc3c0fa004] “Changing the random training seed (42 vs. 43) under fixed rubric v1 alters 4.58% (6/131) of held-out verdicts, whereas switching the training rubric (v1 vs. v1.2.1) under fixed seed 42 alters 74.81% (98/131)”; [b00191-fc3c0fa004] “b=92 criterion-only disagreements and c=0 seed-only disagreements (p=4.0×10−28)”
- **The criterion-transmission effect decreased with scale but remained substantial: held-out disagreement between rubric-trained adapters was 93.89% at 0.8B, 89.31% at 2B, 74.81% at 4B, and 58.78% at 9B.**
  - Context: These values come from the selected 131-item held-out partition used by the causal arm.
  - Evidence: [b00177-5059ac3e2b] “0.8B 93.89% (123)”; [b00177-5059ac3e2b] “2B 89.31% (117)”; [b00177-5059ac3e2b] “4B 74.81% (98)”; [b00177-5059ac3e2b] “9B 58.78% (77)”

## Experimental evaluation

### Datasets

- 213 internal tool-calling items across four scoring-strictness levels and 14 stored result files.
  - Evidence: [b00062-4add7db9e1] “Setting A evaluates 213 internal tool-calling items across four scoring-strictness levels (L0–L3) over 14 stored result files”
- A production audit-label pipeline with 1,963 blind votes and three rubric revisions.
  - Evidence: [b00064-54bcaafbc1] “Setting B comprises 1,963 blind votes”; [b00064-54bcaafbc1] “followed by three rubric revisions within two weeks”
- A judge-family ablation with 64 cells and four judges scoring identical outputs.
  - Evidence: [b00162-e29961fec9] “Across the 64 ablation cells of Setting C (8 decoding groups × 8 model cells, 1–5 rating scale), the four LLM judges”
- IFBench external configurations under four official scoring definitions.
  - Evidence: [b00096-bea1a77eb7] “we rescore stored outputs offline under the four official scoring definitions shipped with IFBench”

### Baselines

- Training-method/checkpoint spread under fixed scoring, used as the comparison baseline for criterion effects.
  - Evidence: [b00082-9f42cb68d9] “varying the training checkpoint produces a spread of only 0–4 items”
- Same-label random-seed control at 4B.
  - Evidence: [b00193-b3f327c2a0] “All held-out 131 4.58% (6) 74.81% (98) 16.3× 92 / 0 / 4.0×10−28”
- Original labels, two-model consensus, and silver-standard agreement as distinct reference comparisons.
  - Evidence: [b00154-165e81812b] “three-family consensus agrees with the silver standard on only 46–57% of items—the same range as the original labels (43–48%)”

### Metrics

- Hits, percentage-point gaps, ranking changes, disagreement rates, McNemar tests, class-prior amplification, and Cohen’s κ.
  - Evidence: [b00185-759564d7e7] “Baseline-corrected discrimination (Cohen’s κ, Table 17) clarifies the complementary half of this mechanism.”
- Programmatic exact-match quotation fidelity.
  - Evidence: [b00159-0ff64e4db2] “reveals an exact-match hit rate of only 69.5%: 30.5% of required “verbatim quotations” do not appear verbatim”

### Ablations

- Scoring strictness L0–L3.
  - Evidence: [b00077-d20e2aedf6] “we evaluate identical cached outputs under four cumulative scoring definitions, ordered from strictest (L0) to most lenient (L3)”
- Rubric version, sampling temperature, and model family on a matched subset.
  - Evidence: [b00150-e123e3f52e] “rubric version”; [b00150-e123e3f52e] “sampling”; [b00150-e123e3f52e] “and model family”
- Judge family, decoding groups, and model cells.
  - Evidence: [b00163-d5874f389e] “64 cells × 4 judges”
- Rubric text versus policy prompt, including verdict-only supervision and sequential washout.
  - Evidence: [b00211-2de74a6518] “cross {v1,v1.2.1} rubric text × {original policy,revised policy} to generate four supervision sets”; [b00201-e8b1eacac0] “fine-tune the 4B adapter sequentially for one epoch on v1 labels followed by one epoch on v1.2.1 labels”

### Negative results

- The attempted cross-run RL variance analysis was excluded because the two runs had confounded warmup, rollout, and seed conditions.
  - Evidence: [b00121-73b4ff7020] “Accordingly, all cross-run statistics are excluded, and Mechanism 3 rests strictly on within-run window dependence.”
- Multi-family consensus did not establish correctness against the silver standard.
  - Evidence: [b00154-165e81812b] “three-family consensus agrees with the silver standard on only 46–57% of items”
- A zero-shot base-model arm was not included in the causal experiment.
  - Evidence: [b00236-1aa3405b96] “We did not include an un-fine-tuned zero-shot base-model arm under the neutralized prompt”


## Limitations

- The internal evidence comes from one organization and a confidential corpus, limiting independent reproduction and external validity.
  - Evidence: [b00281-3238d97998] “Our internal data originate from one production system, and raw document packages and item texts cannot be released”
- There are no independent human ground-truth sign-offs; internal metrics therefore measure agreement with silver standards or deterministic checks.
  - Evidence: [b00283-5b82ecd208] “Because expert_signatures = 0, all internal metrics quantify agreement with silver standards or deterministic programmatic checks”
- The causal held-out set is selected from the most contested red zone, and 42.7% exceeds the training length cutoff, so absolute rates are not corpus-wide estimates.
  - Evidence: [b00232-08ad658a4f] “All 131 held-out items lie in the contested red zone, and 56/131 (42.7%) exceed the training length limit”
- The causal arm uses Qwen3.5 at 0.8B–9B, while key observational settings use Qwen3.8-27B; transmission magnitudes should not be extrapolated to 27B.
  - Evidence: [b00226-8f989ddce5] “transmission magnitudes should not be extrapolated linearly to 27B”
- The seed control spans only two seeds, and the RL analysis does not measure training-side run-to-run variance.
  - Evidence: [b00238-e461a1b0ff] “The seed control spans two seeds (4.58% two-seed disagreement) rather than a multi-seed variance distribution.”; [b00285-c10fbb4cea] “Training-side RL run-to-run variance therefore remains unmeasured”

## Reproducibility

**Status:** partial

The experimental logic is unusually explicit and includes several fixed-output and fixed-input controls, but the central internal corpus and artifacts are confidential. Independent reproduction can test the protocol only through an external implementation or the partially described IFBench comparison.

**Available artifacts**

- De-identified aggregate statistics and protocol descriptions.
- Offline rescoring procedures and controlled-design descriptions.
- Reported tables and effect sizes for the main comparisons.

**Missing pieces**

- Raw document packages, item texts, domain-specific rubric clauses, and item-level overturned records.
- Original production logs and model/project identifiers.
- Public code, complete checkpoints, and released evaluation data are not stated in the supplied blocks.

## AIDB assessment

- Novelty: High for its integrated treatment of evaluation criteria as both inference-time measurement instruments and training-time supervision signals. The strongest distinctive evidence is the controlled LoRA comparison showing large criterion-induced behavioral divergence relative to seed variation [b00191-fc3c0fa004].
- Usefulness: High for practitioners building post-training and agent-evaluation pipelines. The paper provides concrete diagnostics for parser strictness, attribution identity, observation windows, judge missingness, rubric versioning, and reference-layer separation [b00268-200bb10db8].
- Confidence: high
- Recommended action: adopt
- Rationale: The paper contains multiple controlled comparisons, matched disagreement analysis, causal-style training controls, explicit negative results, and clear validity warnings. Adoption should be limited to the evaluation-engineering practices and measurement framing; the reported effect sizes should not be generalized beyond the documented settings without new validation.

## Uncertainties

- **The absence of human anchors prevents determining whether rubric v1, v1.2.1, the original labels, or model consensus is substantively correct.** — Large agreement or stability changes may reflect movement toward a different ruler rather than improved task correctness.
  - Evidence: [b00157-f26fc5f2f4] “The final v1.2.1 label agreement reaches 98.6%, which is circular because adjudication originates from the same source”
- **The selected red-zone held-out partition may exaggerate criterion transmission and disagreement relative to ordinary items.** — The magnitude of the causal effect may not represent the deployment distribution.
  - Evidence: [b00232-08ad658a4f] “this design maximizes sensitivity to criterion contrast, so absolute agreement rates do not represent corpus-wide averages”
- **The paper does not establish training-side RL variance across properly matched seeds.** — The criterion-versus-sampling hierarchy is well supported for the reported label comparisons, but not fully quantified for RL training outcomes.
  - Evidence: [b00121-73b4ff7020] “all cross-run statistics are excluded”
- **The relative contributions of rubric text and policy prompt may depend on the particular policy revisions and audit domain.** — The factorial result supports decomposition in this system but does not by itself establish universal dominance of policy prompts.
  - Evidence: [b00211-2de74a6518] “An operational adjudication criterion comprises at least two separable levers”

## Open questions

- How do the reported criterion effects change on representative, non-contested held-out data?
- Do independent expert adjudications reduce or preserve the observed rubric and policy-prompt reversals?
- How many seeds and matched RL runs are needed to estimate training-side variance reliably?
- Does criterion transmission persist across unrelated tasks, model generations, and training objectives?
- Can versioned programmatic facts and targeted expert spot checks produce a stable reference without circularity?

## Proposed AIDB experiments

- **Hypothesis:** Criterion-induced disagreement remains larger than sampling and model-family disagreement on a representative, non-contested evaluation distribution.
  - Baseline: The paper’s matched comparison of rubric changes, resampling, and model-family changes.
  - Primary metric: Paired disagreement rate for each manipulated source, reported with confidence intervals and paired tests.
  - Stop condition: Stop when all three sources are evaluated on the same preregistered items and the confidence intervals establish whether the ordering is preserved or not.
- **Hypothesis:** Independent expert adjudication distinguishes criterion stability from correctness and reduces the apparent alignment reversal between rubric versions.
  - Baseline: Original labels, two-model consensus, and the active silver-standard rubric.
  - Primary metric: Agreement with blinded expert adjudication, stratified by rubric version and contested status.
  - Stop condition: Stop when expert adjudication reaches a prespecified reliability target and the direction of rubric-version differences is estimated with uncertainty.
- **Hypothesis:** The criterion-transmission effect persists after balancing the held-out set across contested status, input length, and label distribution.
  - Baseline: The current causal arm using 131 red-zone held-out items and a two-seed control.
  - Primary metric: Cross-adapter disagreement and baseline-corrected Cohen’s κ on balanced held-out strata.
  - Stop condition: Stop when each stratum has adequate paired coverage and the effect estimate is stable across model scale and seed.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:21.065338+00:00`
- Document SHA-256: `b9b7265bc91e44fe2f0f81fff8d449b5d8ce23ae112de4d4a16f865d1f921408`
- Metadata SHA-256: `dc6d86fe6f548a905b0e0215fb5fc9d4b5e5c666d01a156777f86a21b9861c1b`
- Blocks: 349
- Deterministic repair attempts: 0
