# GoldiBench: Right Tools, Wrong Amount -- Benchmarking Agents on Effect Judgement in Professional Editing

## Executive summary

GoldiBench isolates effect judgement from software operation by posing each known-target edit at three information levels and scoring a re-rendered project state rather than a VLM verdict. Across program and GUI channels, capable agents nearly solve explicit-value tasks but collapse when values or tools are withheld. Controlled interventions indicate two separable failures: reading the visual difference and voluntarily checking a first attempt. Measured TARGET−START statistics and forced iteration yield large gains for strong models, while manuals, visual difference maps, and scale help little. The benchmark is unusually well controlled, but generated global edits, a color-distance metric, only two closed models, and a single non-professional human rater constrain generalization.

## Problem

**Statement.** Professional editing requests typically specify a desired look rather than tools and parameter values. The paper asks whether agents can infer which operations and, especially, how much of each operation is required, rather than merely execute an explicit recipe.

**Why it matters.** Existing evaluations can confound effect judgement with operation or accept incorrect effect strength. This matters because agents may appear competent while producing visibly under- or over-applied edits.

**Scope.** The study covers visual, global, single-image editing in darktable, RawTherapee, GIMP, Inkscape, and Blender, using both program generation and GUI interaction. It does not establish performance for local edits, multi-image projects, audio, or other non-visual software.

## Method

GoldiBench constructs a fixed START and TARGET for each task by rendering a hidden editing program. The same task appears as L1, with tools and values; L2, with TARGET and tools but no values; and L3, with TARGET but no selected tools. Agents either write tool settings or operate the GUI. Their saved edit state is re-rendered by the application and compared with TARGET, subject to legality checks.

### Key components

- A benchmark of generated tasks spanning five open-source applications and four visual domains, supplemented by separately reported real PlayRaw edits.
- A generation pipeline in which two LLMs propose intents and programs, followed by fixed rendering checks for exactness, visibility, necessity, non-triviality, strength sensitivity, and plausibility.
- Matched L1/L2/L3 presentations that keep the program, target, scoring, and templated instructions fixed while withholding values and then tools.
- Two interaction channels: up to four program-render rounds or GUI operation with a fixed step budget, both terminating in the same project-state evaluator.
- Reference-based scoring using CIEDE2000 and normalized closeness, plus a legality gate against disallowed tools, geometry changes, and imported pixels.
- Validation through strength rescaling, wrong-program controls, comparison with VLM judges, a human study, generated-versus-real tasks, seed stability, and alternative thresholds.

### Assumptions

- Rendered similarity to one known TARGET is an adequate operationalization of reaching the requested effect.
- CIEDE2000 averaged over the render and the chosen closeness threshold capture consequential errors across photographs, vector art, and 3D renders.
- The hidden program and allowed operation library define a meaningful legal action space, even when another professional edit might satisfy the same natural-language intent.
- Matched information levels isolate withheld information sufficiently; exposure to TARGET at L2/L3 does not introduce a different task beyond effect judgement.
- Generated global edits that survive the filtering pipeline are informative about real professional-editing requests.

## Main claims

- **The benchmark separates software operation from effect judgement by varying only the information supplied for the same underlying task.**
  - Evidence: [b00047-55986f2aed] “Program, target and scoring are identical across levels, and the instructions are generated from the program by a template”; [b00047-55986f2aed] “a drop from L1 to L2 or L3 is caused by the withheld information alone.”
- **The evaluator checks the rendered magnitude against a determinate target rather than delegating the verdict to a VLM judge.**
  - Evidence: [b00051-8b4cc3b505] “The evaluator reads the edit state from the project, re-renders it with the application’s own renderer”; [b00053-dd2e3882d4] “A task passes if closeness ≥0.75 and Δ​E​(R,T)≤4”
- **The authors attribute the principal failure to perceiving and checking effect strength, not merely lacking tool knowledge.**
  - Evidence: [b00104-6b9e6c2842] “Knowledge about the tools helps little”; [b00106-70edfddd06] “The models can map a measured difference onto the tools, if imperfectly”; [b00108-9c2a9256fe] “Allowed four renders, Opus 5.5 and GPT-6.1 stop after the first in 99.8% and 100% of the L2 episodes”
- **Reference-free or VLM-based judging is unreliable for determining effect magnitude.**
  - Evidence: [b00030-5d9c23e1dc] “It passes 55% of half-strength and 58% of triple-strength results, against 84% of correct ones”; [b00299-174177fef4] “On real agent outputs with Δ​E>6 to the target the open judges still accept 11–43%”

## Results

- **There is a large operation-to-judgement gap: program models from 4B upward pass 99–100% at L1, whereas the best program result is 19% at L2 and 13% at L3; the corresponding best GUI results are 33% and 18%.**
  - Context: This is the central controlled comparison. Because each level reuses the same underlying task and evaluator, the drop is stronger evidence than comparisons among differently phrased benchmark tasks.
  - Evidence: [b00012-f0d34cc83d] “every program model from 4B up passes 99–100%; given only the tools, the best passes 19%; given only the goal, 13% (GUI: 33% and 18%).”
- **Measured TARGET−START statistics substantially improve L2: Opus 5.5 rises from 13% to 34%, GPT-6.1 from 17% to 47%, and open models from 5.7% to 14.9%; presenting the difference as an image changes open-model performance only from 5.7% to 6.9% and is non-significant.**
  - Context: This intervention supports a perceptual-comparison bottleneck, but it does not show that perception is the sole cause: numerical statistics also alter representation and may simplify the mapping problem.
  - Evidence: [b00106-70edfddd06] “Opus 5.5 13% → 34%, GPT-6.1 17% → 47%”; [b00106-70edfddd06] “and so do the open models (5.7% → 14.9%”; [b00106-70edfddd06] “the open models gain nothing (5.7% → 6.9%, n.s.).”
- **Forced iteration more than doubles strong-model L2 pass rates: Opus 5.5 moves from 13% to 30% and GPT-6.1 from 19% to 50%, while open models move from 5.6% to 8.2%; adding target distance yields 13%, 38%, and 62%, respectively.**
  - Context: The result demonstrates unused corrective capacity in strong models. The smaller open-model gain suggests that merely enforcing more rounds is insufficient without competent visual comparison or optimization.
  - Evidence: [b00110-5c8bd44574] “Opus 5.5 13% → 30%, GPT-6.1 19% → 50%”; [b00110-5c8bd44574] “while the open models gain little (5.6% → 8.2%).”; [b00110-5c8bd44574] “Adding the distance after each round helps further (open 13%, Opus 5.5 38%, GPT-6.1 62%)”
- **The metric is strength-sensitive: the rescaled hidden program passes at ×0.9–1.1, passes only 26–48% at ×0.75 and ×1.25, and never passes at ×0.5, ×1.5, or beyond.**
  - Context: This validates the benchmark’s intended discrimination between directionally correct and quantitatively correct edits, though boundary cases remain perceptually ambiguous.
  - Evidence: [b00063-1a7fe05aa8] “passes at ×0.9–1.1, on 26–48% of the tasks at ×0.75 and ×1.25, and never at ×0.5, ×1.5 or beyond”
- **Generated darktable tasks track real PlayRaw edits in aggregate: L2 pass rates are 2.3% versus 2.5%, and the L2 model ordering by mean closeness has Spearman correlation 0.78; however, ordering by pass rate is at most 0.07.**
  - Context: The closeness agreement supports limited realism, but the unstable pass-rate ranking cautions against claiming full external validity from this single application and source.
  - Evidence: [b00306-39c622edf0] “L2 2.3% vs. 2.5%”; [b00306-39c622edf0] “by mean closeness 0.78 (L2)”; [b00306-39c622edf0] “by pass rate ≤0.07.”

## Experimental evaluation

### Datasets

- GoldiBench generated set: 500 tasks, with 101 development and 399 test tasks, derived from 417 distinct assets across five applications.
  - Evidence: [b00055-74c259d958] “500 generated tasks (dev 101, test 399) from 417 distinct assets”
- Real-task validation set: 160 PlayRaw darktable edits with recoverable programs, reported separately because public assets may have appeared in pre-training.
  - Evidence: [b00277-0e321814c8] “The PlayRaw edits (discuss.pixls.us) are replayed in our action space”; [b00277-0e321814c8] “since their assets are public they may appear in pre-training data, so we report them separately.”
- Human-evaluation set: 913 candidate pairs spanning exact programs, strength rescalings, omitted-step programs, and agent outputs.
  - Evidence: [b00301-ea3bbb1ef2] “The 913 pairs (about 180 per application) consist of the hidden program (15), its rescalings to ×0.5–1.5 (598), programs with a step left out (59) and agent outputs (241)”

### Baselines

- Twenty-five evaluated models: twelve open VLMs, eleven GUI agents, and two closed models.
  - Evidence: [b00011-584e566fb9] “We evaluate 25 models: twelve open VLMs (0.8B to 397B), eleven GUI agents and two closed ones.”
- VLM-judge baselines include open and closed judges given START, TARGET, and candidate renders.
  - Evidence: [b00299-174177fef4] “Each judge sees START, TARGET and the candidate and answers whether the candidate reaches the target’s effect”
- Wrong-answer and search controls include reversed programs, look-alikes using non-hidden tools, and random search over supplied tools.
  - Evidence: [b00297-3c60063d3c] “the reversed program (k=−1, 0 passes), and a searched look-alike”; [b00072-0eb18459d1] “a random search over the given tools with the same four renders passes only 3–6%.”

### Metrics

- Normalized closeness based on CIEDE2000, with exact match mapped to one and no change mapped to zero.
  - Evidence: [b00052-e54d57c3b6] “closeness=1−Δ​E​(R,T)Δ​E​(S,T).”; [b00053-dd2e3882d4] “Closeness is 1 for an exact match, 0 for doing nothing”
- Primary pass rate requires both closeness and absolute-error conditions, with legality gates retained.
  - Evidence: [b00053-dd2e3882d4] “A task passes if closeness ≥0.75 and Δ​E​(R,T)≤4”; [b00053-dd2e3882d4] “A legality gate fails results that use tools outside those given”
- Reliability analyses use bootstrap intervals and rank correlations across seeds and external scores.
  - Evidence: [b00076-5fa78a8430] “rankings are stable across three seeds (Kendall τ≥0.95 at L1, ≥0.78 by closeness at L2).”

### Ablations

- Tool-knowledge additions: full manuals, tool reference cards, example images, and measured effects of individual settings.
  - Evidence: [b00104-6b9e6c2842] “the application manual changes no model’s pass rate, and reference cards, example images or the measured effect of each setting help only GPT-6.1”
- Difference representation: numerical TARGET−START statistics versus a rendered Lab-channel difference map.
  - Evidence: [b00106-70edfddd06] “Given the statistics of TARGET − START”; [b00106-70edfddd06] “Shown the same difference as an image instead”
- Self-correction: optional stopping versus four forced rounds, with and without measured target distance after every round.
  - Evidence: [b00110-5c8bd44574] “Made to use all four rounds”; [b00110-5c8bd44574] “Adding the distance after each round helps further”
- Threshold sensitivity: all episodes are rescored under looser and stricter pass rules.
  - Evidence: [b00337-f0ded90da3] “Tab. S12 rescores every episode under looser and stricter rules”

### Negative results

- Manuals do not improve pass rate, and several tool-knowledge aids reduce open-model closeness.
  - Evidence: [b00104-6b9e6c2842] “the application manual changes no model’s pass rate”; [b00104-6b9e6c2842] “while they lower the open models’ closeness.”
- A visual TARGET−START map does not materially help open models.
  - Evidence: [b00106-70edfddd06] “the open models gain nothing (5.7% → 6.9%, n.s.).”
- Scaling strongly improves explicit operation but leaves GUI effect judgement nearly flat in the studied open families.
  - Evidence: [b00096-851e13e626] “GUI L1 rises with size, while L2 stays at most 1% and L3 at most 0.2%”
- Even with distance feedback, L3 remains unsolved.
  - Evidence: [b00110-5c8bd44574] “At L3 every model stays far from solved, even with the distance (at most 37%).”


## Limitations

- The benchmark covers only software whose output can be evaluated as an image or render; conclusions do not directly extend to non-visual effects.
  - Evidence: [b00346-618066d67e] “GoldiBench applies to software whose output is an image or a render.”; [b00346-618066d67e] “The findings concern visual effects”
- Generated tasks use global operations on one image and exclude local edits, masks, and multi-image projects.
  - Evidence: [b00348-9e5873e290] “The generated tasks use global operations on one image; local edits, masks and multi-image projects are not covered.”
- Only two closed models are evaluated, limiting conclusions about proprietary systems as a class.
  - Evidence: [b00350-b797549eb5] “The closed models are the two available to us.”
- Human validation is preliminary: it currently uses one rater who is not a professional colorist, and judgements near the threshold are highly ambiguous.
  - Evidence: [b00352-c02e2b6419] “the study has a single rater so far, who is not a professional colorist.”; [b00352-c02e2b6419] “are near chance at the boundary (×0.75, ×1.25), where no scorer exceeds 58%”
- The target is generated from one hidden program and scoring privileges rendered similarity to that target; the supplied blocks do not establish whether multiple professionally acceptable outcomes are adequately represented.
  - Evidence: [b00047-55986f2aed] “A task is a start asset, a hidden program of the application’s own operations with exact values”; [b00047-55986f2aed] “any legal edit (below) close enough to it passes, whatever its settings.”
- Real-task validation is confined to darktable PlayRaw edits, whose public assets may occur in pre-training data.
  - Evidence: [b00277-0e321814c8] “since their assets are public they may appear in pre-training data”

## Reproducibility

**Status:** partial

The design is substantially more reproducible than a typical GUI-agent evaluation: versions, task construction, scoring, seeds, and many controls are described, and artifacts are claimed. Reproducibility remains partial because the supplied document does not establish immutable artifact versions or complete runtime specifications, and commercial models may not remain behaviorally stable.

**Available artifacts**

- The paper identifies a project page, code repository, and Hugging Face data location.
- Application versions are pinned for all five editors.
- The paper states that attempts, rejection reasons, per-application closeness, per-seed values, and result files are released.
- Reported numbers are said to be computed by scripts from stored episodes.

**Missing pieces**

- The supplied blocks do not provide repository commit hashes, artifact version identifiers, licenses, or checksums.
- The supplied blocks do not fully specify hardware, operating-system image, commercial API snapshots, costs, or all decoding parameters.
- Closed-model results use one run, preventing independent variance estimation from the reported experiment alone.
- The human study has not yet completed multi-rater collection.

## AIDB assessment

- Novelty: High methodological novelty: a determinate, reference-rendered benchmark varies information on identical tasks to isolate operation, value judgement, and tool selection, while evaluating saved project state rather than screenshots or judge opinions.
- Usefulness: High for diagnosing professional visual agents and training self-correction. The intervention results identify concrete engineering targets: quantitative image comparison, calibrated parameter selection, and mandatory iterative verification.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt GoldiBench as a diagnostic benchmark, especially its matched L1/L2/L3 design and forced-refinement conditions, but do not treat its pass rate as a complete measure of professional editing quality. External validity is bounded by synthetic global edits, one reference appearance, preliminary human validation, and uneven application difficulty.

## Uncertainties

- **How much the central cliff reflects low-level visual comparison versus converting a perceived difference into coupled tool parameters remains unresolved.** — Numerical difference statistics simplify both perception and representation. Training only a visual comparator may not reproduce the observed gain if parameter inversion is also limiting.
  - Evidence: [b00106-70edfddd06] “The models can map a measured difference onto the tools, if imperfectly”; [b00106-70edfddd06] “fail to read it from a single look at the images”
- **The perceptual validity of the fixed threshold is uncertain near its boundary.** — Small changes in threshold or application-specific perception could alter verdicts on borderline outputs, even though the broad performance cliff survives alternative rules.
  - Evidence: [b00352-c02e2b6419] “the threshold matches the human boundary (0.71, CI 0.60–0.83) only on average”; [b00301-ea3bbb1ef2] “at ×0.75 and ×1.25 every scorer is near chance (48–58%).”
- **The reason Inkscape is much easier is interpretive rather than experimentally isolated.** — Aggregate averages may conceal that the benchmark mixes qualitatively different inverse-editing problems; future systems could improve by specializing in one application family.
  - Evidence: [b00319-f83582800b] “Inkscape is the easiest application”; [b00319-f83582800b] “have a more direct visual reading than the parameters of a raw developer or a 3D renderer”
- **Potential contamination cannot be excluded for the real PlayRaw validation set.** — If models saw assets or edits during pre-training, agreement between generated and real tasks may overstate external validity.
  - Evidence: [b00277-0e321814c8] “their assets are public they may appear in pre-training data”

## Open questions

- Will multi-rater evaluation, including professional colorists and editors, preserve the chosen threshold and cross-application ranking?
- Can an agent trained with explicit image-difference estimation learn to obtain the same gains without privileged numerical TARGET−START statistics?
- Do the operation-versus-judgement findings hold for local masks, spatially selective edits, layer structures, and multi-image projects?
- How much performance changes when success permits several human-approved target appearances rather than proximity to one rendered target?
- Can adaptive optimization use the allowed render budget efficiently without direct target-distance feedback?
- Why does pass-rate ranking transfer poorly between generated and real tasks when mean-closeness ranking transfers substantially better?

## Proposed AIDB experiments

- **Hypothesis:** Training an explicit visual-difference estimator jointly with parameter selection will close much of the gap between raw-image L2 and privileged numerical-difference L2 without exposing target-distance statistics at test time.
  - Baseline: The same agent under standard L2, plus the paper’s privileged TARGET−START-statistics condition as an upper reference.
  - Primary metric: L2 pass rate on held-out tasks, reported overall and per application, with mean closeness and the fraction of the privileged-condition gain recovered.
  - Stop condition: Stop if the trained system fails to recover at least half of the pass-rate improvement produced by privileged statistics on two independent held-out splits, or if gains vanish under asset-disjoint evaluation.
- **Hypothesis:** A learned stopping policy that must justify convergence from START, TARGET, and successive RESULT renders can retain most of forced-four-round gains while using fewer renders.
  - Baseline: Voluntary stopping after any round and unconditional forced use of all four rounds.
  - Primary metric: Pass rate per expected render, accompanied by total pass rate and mean renders used.
  - Stop condition: Stop if the policy does not exceed voluntary stopping in pass rate and does not reach within ten percent relative of forced-round pass rate while using fewer average renders.
- **Hypothesis:** Professional, multi-rater judgements will support the broad operation-to-judgement cliff but require application-specific or uncertainty-aware thresholds near the pass boundary.
  - Baseline: The fixed closeness and absolute-error rule compared with the current single-rater judgements.
  - Primary metric: Agreement with majority professional judgement, inter-rater reliability, and model-ranking stability under globally fixed versus application-specific thresholds.
  - Stop condition: Stop once confidence intervals for threshold estimates are sufficiently narrow to distinguish a shared threshold from application-specific thresholds, or after a preregistered maximum sample if inter-rater reliability remains too low for a stable ground truth.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:37:42.350272+00:00`
- Document SHA-256: `3c22453d99eacf4f7a829f1a15ab08156e8069e05c24110e324258d8d8191c82`
- Metadata SHA-256: `ab0bf6114015ad31ee1bed3b381def9f4a03edb76bf66e71a81d406841df75be`
- Blocks: 352
- Deterministic repair attempts: 0
