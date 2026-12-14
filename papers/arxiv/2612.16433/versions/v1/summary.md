# Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter

## Executive summary

The paper argues that public GUI benchmarks rarely isolate pixel memory: in an audit of 5,152 tasks across 14 benchmarks, all five strict candidates were in MemU-Bench, and frontier task-blind captions removed the remaining pixel advantage. The paper’s paired unrecoverable suite provides a positive control: screenshots substantially outperform OCR and unrelated screens on drawn and photographic visual items, including live Android episodes. On AndroTMem, however, screenshot gains mostly reflect trajectory context rather than source pixels. The evidence supports delayed reveal, realistic screen density, neighbour controls, and paired text items as core benchmark-design requirements. The main review caveat is external validity: the positive-control suite is deliberately constructed and the public-benchmark audit depends partly on model-assisted annotation and released artifacts that are promised rather than supplied here.

## Problem

**Statement.** The paper asks when GUI agents genuinely need stored pixels rather than OCR, captions, or notes from earlier screens. It defines a pixel-memory task as one with a visual or mixed carried item, an unrecoverable source, and no fair text record sufficient for the decision.

**Why it matters.** The distinction matters because screenshots cost substantially more prompt tokens, while benchmark scores can reward screenshot memory for trajectory context or current-screen shortcuts rather than visual recall. The paper therefore treats benchmark validity—not merely leaderboard accuracy—as the central problem.

**Scope.** The study audits 5,152 tasks across 14 benchmarks, replays MemU-Bench and AndroTMem, evaluates four open models and two frontier models, and constructs paired drawn and real-photo controls with offline, episode, and live-emulator protocols.

## Method

The authors combine a formal pixel-necessity rule, a static benchmark audit, controlled replay protocols, and a paired positive-control suite. They compare screenshots with OCR, task-blind captions, task-aware notes, unrelated or neighbouring screens, retrieved memory, and no-history baselines.

### Key components

- The rule requires a visual or mixed carried item, an unrecoverable source, and insufficiency of every fair text record.
- The audit labels all benchmark tasks and uses independent model annotation, source-code adjudication, blind controls, and a human check.
- AndroTMem replays isolate source screens from neighbouring and other-trajectory screens, then vary DualMem retrieval pools.
- The paired suite matches text and visual versions of part, colour, chart, and map-pin items, with drawn and real-photo extensions.
- Fine-grained tests compare ordinary task-blind captions with attribute-listing and look-alike captions, including dense screens containing 12 products.

### Assumptions

- OCR and task-blind captions are fair records because they can be written without knowing the later task.
- Task-aware notes are fair only when the item is named or described before it appears.
- A neighbouring screen is a control for trajectory context rather than a replacement source.
- The reported replay margins and confidence-interval rules are appropriate for item-level sufficiency labels.

## Main claims

- **Strict pixel-memory candidates are extremely rare in the audited public benchmarks.**
  - Evidence: [b00032-65b6b6af3d] “Total†‡ 5,152 2,282∗ 424 18 5”; [b00038-cdba6add56] “Outside MemU-Bench, all 487 visual items, in 408 tasks, can be reopened”
- **AndroTMem’s screenshot advantage is mostly trajectory context, not memory of the carried item.**
  - Evidence: [b00062-905d0a7ecb] “The source adds nothing over a neighbour”; [b00070-73677b4e90] “the lead roughly halves, from 5.3 to 2.5 points”
- **The paired suite successfully creates conditions under which pixels matter.**
  - Evidence: [b00082-c6756423d3] “Source screenshots beat the filler for every open model and level, by 43 to 83 points on visual items”; [b00084-68f41a79a1] “OCR answers most text items yet nears chance on visual ones”
- **Caption quality, reveal timing, and screen density materially affect whether text memory can substitute for pixels.**
  - Evidence: [b00096-85a461b8a5] “task-blind captions trail screenshots by 41±12 points for Opus and 69±13 for GPT-6.2-astra”; [b00098-371ced171d] “Opus’s look-alike captions trail screenshots by 20.8±12.5 points at 685 words”

## Results

- **The audit found five strict candidate tasks among 5,152 audited tasks, all in MemU-Bench. Only the dress-photo task retained a pixel advantage in the open-model replay; GPT-6.2-astra’s task-blind gallery captions made the three open models answer all 96 samples, eliminating a remaining strict pixel advantage under that test.**
  - Context: Public-benchmark audit and MemU-Bench replay.
  - Evidence: [b00038-cdba6add56] “Table 1 yields only five candidates, all in MemU-Bench”; [b00050-3f049c975d] “with them the three 8B–9B models answer all 96 samples, so no task in any of the 14 audited benchmarks keeps a pixel advantage”; [b00011-b69130b51b] “Pixel-necessity rule and 5,152-task audit: Section 3 defines when a task tests pixel memory and audits 14 public benchmarks. Every visual item outside MemU-Bench (Liu et al., 2026c) can be reopened; inside it, only one photo task keeps a pixel advantage, which GPT-6.2-astra’s task-blind captions of the gallery close.”
- **On AndroTMem, source screenshots were statistically equivalent to neighbouring screens in the main open-model replay, while own-trajectory DualMem screenshots led captions by 5.3±1.1 points. Replacing the retrieval pool with another trajectory reduced the lead to 2.5 points, indicating that much of the gain is trajectory context.**
  - Context: AndroTMem single-reference and published-memory-method analyses.
  - Evidence: [b00062-905d0a7ecb] “all eight source-minus-neighbour contrasts for screenshots and OCR pass ±2.5-point equivalence”; [b00067-1de281b589] “DualMem-img leads DualMem-cap by 5.3±1.1 points”; [b00500-75b44bbed9] “the three-model lead of DualMem-img over DualMem-cap falls from 3.7±1.4 points with own-trajectory retrieval to 1.0±1.2 with other-trajectory retrieval”
- **The paired suite produced large modality gaps on unrecoverable visual items. In episode replay, the screenshot lead over OCR was 68±10 points larger on visual than text items at coarse difficulty, 36±10 at medium, and 10±12 at fine difficulty. The same pattern held for real photographs and live Android-emulator episodes.**
  - Context: Paired suite positive-control experiments.
  - Evidence: [b00084-68f41a79a1] “the screenshot lead over OCR is 68±10 points larger on visual than on text items at coarse, 36±10 at medium and 10±12 at fine”; [b00086-6e92756615] “the screenshot lead over OCR is 73±8 points larger on visual than on text items at coarse, 59±13 at medium and 48±12 at fine”; [b00088-2a1bbb7103] “the screenshot lead over OCR is 67±17 points larger on visual than on text items at coarse and 19±17 at medium”
- **Task-blind frontier captions were weak on fine visual differences but improved sharply when prompted to preserve measurable or discriminative details. On 96 finer drawn items, Opus task-blind captions scored 54%, compared with 95% from screenshots, while look-alike captions scored 100%. On dense screens with the answer beside 11 other products, look-alike captions still trailed screenshots by 20.8±12.5 points despite using 685 words.**
  - Context: Frontier captioning and dense-gallery experiments.
  - Evidence: [b00263-72ed54b694] “All 96 items 95 54 100 98 90”; [b00257-b3dbf2aa48] “they average 102 words, score 100%, and screenshots trail them by 5.2±4.2 points”; [b00098-371ced171d] “Opus’s look-alike captions trail screenshots by 20.8±12.5 points at 685 words”; [b00098-371ced171d] “with 11 other products beside the answer on the source screen”
- **The live-emulator result preserved a visual-memory effect under the study’s scoring protocol: re-running the first decision with the source item greyed out reduced coarse visual accuracy from 85% to 14%.**
  - Context: Live Android emulator episodes.
  - Evidence: [b00088-2a1bbb7103] “Re-running the first decision with the source item greyed out cuts coarse visual accuracy from 85% to 14%”

## Experimental evaluation

### Datasets

- 5,152 tasks from 14 public GUI benchmarks, including memory and mainstream benchmarks.
  - Evidence: [b00032-65b6b6af3d] “Total†‡ 5,152 2,282∗ 424 18 5”
- MemU-Bench delayed unrecoverable tasks and AndroTMem trajectory decisions.
  - Evidence: [b00369-f371e6dbb3] “We replay MemU-Bench’s ten delayed, unrecoverable tasks”; [b00057-7cc79a6a97] “Dropping those with the answer string in the instruction or last three actions leaves 4,378 decisions”
- A paired suite of drawn items, real photographs, and live Android-emulator episodes.
  - Evidence: [b00080-233336712a] “Four templates pair text and visual versions: part, colour, chart and map pin.”; [b00086-6e92756615] “Two templates carry the suite to real photographs”; [b00297-39fc816dd7] “Live episodes run in the MobileWorld emulator image”

### Baselines

- No history, last four screenshots, unrelated or neighbouring screens, OCR, task-blind captions, task-aware notes, and retrieved screenshots.
  - Evidence: [b00074-710bfdc4be] “No history 25 33 23 29 27 19 21 26 4 1 6 Last 4 screenshots”; [b00399-e944513823] “source formats: the source screenshot, its OCR text or a task-blind caption”; [b00403-f2b43a2bbd] “controls: a neighbouring step’s screenshot”
- DualMem-img, DualMem-cap, and DualMem-OCR under own-, other-, and cross-app retrieval pools.
  - Evidence: [b00474-32eba32a7d] “DualMem-img, DualMem-cap and caption retrieval, and add DualMem-OCR”; [b00474-32eba32a7d] “Each method keeps up to the first five distinct screens”

### Metrics

- Accuracy and accuracy differences in percentage points, with 95% confidence intervals and specified non-inferiority/equivalence margins.
  - Evidence: [b00043-32c95efc0f] “Unless noted, we report 95% confidence intervals (CIs)”; [b00044-46199e62ed] “pixel advantage: screenshots beat every fair record, with lower bounds above 5 points”
- Prompt-token cost for screenshot and text memory.
  - Evidence: [b00478-5583a05c1d] “A DualMem-img prompt on AndroTMem averages 17.7 thousand tokens, against 5.0 thousand for DualMem-OCR and DualMem-cap”
- Intervention contrasts such as screenshot minus OCR, screenshot minus neighbour, and visual-minus-text interaction.
  - Evidence: [b00280-5d29f413af] “Interaction is visual minus text”

### Ablations

- Neighbour, other-trajectory, cross-app, grey-image, pixelated-screenshot, rendered-OCR, box-centre OCR, masked-screen, and fixed-trajectory controls.
  - Evidence: [b00070-73677b4e90] “An other-trajectory pool”; [b00515-08b37ed0da] “Grey images test whether content-free image tokens explain the lead”; [b00305-ff76a6e20f] “changing only the memory, separates the two”

### Negative results

- The annotated AndroTMem source did not outperform the neighbouring screen.
  - Evidence: [b00062-905d0a7ecb] “The source adds nothing over a neighbour”
- Content-free grey images matched captions, and cross-app screenshots added nothing over grey images.
  - Evidence: [b00069-d218ad7984] “content-free image tokens add nothing: grey images match own-pool captions”; [b00515-08b37ed0da] “cross-app screens add nothing over uniform grey”
- Task-blind captions failed on fine visual distinctions and dense product galleries.
  - Evidence: [b00096-85a461b8a5] “task-blind captions trail screenshots by 41±12 points”; [b00098-371ced171d] “they still trail by 15”


## Limitations

- The audit’s candidate labels are not exclusively human-generated: GPT-6.2-astra labels all tasks, Claude Opus 5.5 independently labels a 1,069-task sample, and disagreements are adjudicated against source code. This creates possible model- and rubric-dependent validity risk.
  - Evidence: [b00325-9c54fc399b] “GPT-6.2-astra”; [b00325-9c54fc399b] “labels all tasks. Claude Opus 5.5 independently labels a 1,069-task sample”; [b00346-2bc6e2c79c] “Disagreements on unrecoverability and static candidates were resolved against the task source code”
- The strict audit depends on operational definitions of recoverability and fair text records. A relaxed revisit-cost analysis changes the candidate count substantially, showing sensitivity to the recoverability threshold.
  - Evidence: [b00360-59f192d147] “298 candidates when revisits beyond one extra action count, under 6% of tasks”; [b00361-af6d114bbd] “in the remaining 281, the instruction names or describes the item before it appears”
- The paired suite is a constructed positive control with procedural drawings, selected photographs, calibrated difficulty, and restricted task formats. Its strong effect establishes detectability, but does not by itself estimate prevalence in deployed GUI workflows.
  - Evidence: [b00080-233336712a] “Visual items meet Section 3.1’s conditions (1) and (2) by construction”; [b00213-498d05b20e] “Difference sizes are set with only the source screen as memory”
- Several operational and model details are stated only in appendices or promised release artifacts, and the supplied blocks do not include the actual code, raw labels, or result files.
  - Evidence: [b00193-17d1d418e6] “We will release the final labels of all 5,152 audited tasks”; [b00193-17d1d418e6] “The release omits third-party benchmark content and the three gated benchmarks’ item descriptions”

## Reproducibility

**Status:** partial

The methodological description is unusually detailed and the planned artifact release is broad, but reproducibility is partial because the artifacts are described as future releases rather than supplied evidence, and some benchmark content is unavailable by design.

**Available artifacts**

- The paper states that it will release pinned task labels, raw annotator labels, the suite generator, replay and live-emulator code, frontier-model records, result files, and regeneration scripts.
- The appendices describe benchmark revisions, prompts, model roles, compute, replay protocols, and scoring procedures.
- The paper reports approximately 108 GPU-hours and identifies model/runtime configurations.

**Missing pieces**

- The supplied material does not provide the promised repository, code, raw labels, result files, or model-access details beyond descriptions.
- Third-party benchmark content and three gated benchmarks’ item descriptions are explicitly omitted from the planned release.
- Exact frontier-model versioning, endpoint behavior, and complete prompt text are not available in the supplied blocks.

## AIDB assessment

- Novelty: High. The paper frames screenshot-versus-text GUI memory as a benchmark-validity question and operationalizes it with a pixel-necessity rule plus neighbour, OCR, caption, and paired-text controls.
- Usefulness: High for benchmark designers and memory-system evaluators. The controlled comparisons show how to distinguish item pixels from trajectory context and how delayed reveal and dense screens expose caption weaknesses.
- Confidence: medium
- Recommended action: adopt
- Rationale: The central conclusion is supported by convergent audit, replay, ablation, frontier, photographic, and live-emulator evidence. Confidence is medium rather than high because the positive control is constructed, strict labels rely partly on model annotation, and the promised artifacts are not included in the supplied material.

## Uncertainties

- **How often genuine pixel-memory tasks occur in production GUI traces remains unresolved.** — The audit establishes rarity in selected public benchmarks, not prevalence in real deployments.
  - Evidence: [b00323-9297a5652c] “Eight benchmarks qualify, and we audit all of them”
- **The amount of screenshot benefit attributable to source-item pixels versus general visual trajectory context varies by benchmark and retrieval method.** — A memory system may appear visually superior while gaining from contextual cues unrelated to the carried item.
  - Evidence: [b00069-d218ad7984] “Most of the lead is not memory of the carried item”; [b00508-c338b43d02] “The cross-app lead is 1.6±1.2 points when own-trajectory retrieval misses every source”
- **The best captioning prompt and writer-reader pairing for natural GUI tasks is not established by the reported suite.** — Attribute-listing and look-alike prompts substantially change conclusions, so benchmark results depend on the chosen text-record protocol.
  - Evidence: [b00259-dfc47e5247] “Asking for captions that tell look-alikes apart thus closes the 41-point gap”

## Open questions

- What fraction of naturally occurring GUI tasks satisfy the strict pixel-necessity rule when tasks span more applications and longer horizons?
- How do learned memory selectors perform when they can choose screenshot, OCR, caption, or hybrid records under a fixed token budget?
- Do the reported source-pixel gains persist with independent human-written tasks and unseen visual domains?
- How should privacy cost be incorporated into memory-format evaluation?

## Proposed AIDB experiments

- **Hypothesis:** A benchmark built with delayed reveal, dense screens, and paired text controls will show a positive visual-minus-text interaction across independent applications.
  - Baseline: The same tasks with immediate reveal or a single isolated source item.
  - Primary metric: Difference in screenshot-minus-OCR accuracy between visual and paired text items, with a 95% confidence interval.
  - Stop condition: Stop if the interaction interval includes zero across the prespecified application strata.
- **Hypothesis:** Neighbour and cross-trajectory controls will separate true source-item pixel memory from trajectory-context gains in a new benchmark.
  - Baseline: Own-trajectory screenshot retrieval without neighbour or cross-trajectory controls.
  - Primary metric: Source-minus-neighbour and own-pool-minus-other-pool accuracy differences.
  - Stop condition: Stop if source-minus-neighbour remains indistinguishable from zero while own-pool-minus-other-pool is also indistinguishable from zero.
- **Hypothesis:** A modality-selection policy can reduce prompt cost while preserving screenshot performance on tasks that genuinely require pixels.
  - Baseline: Always-screenshot memory and always-caption memory at matched task coverage.
  - Primary metric: Accuracy at a fixed prompt-token budget, reported separately for text and visual items.
  - Stop condition: Stop if the selector does not improve the accuracy-cost frontier over both fixed-modality baselines.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:20.684678+00:00`
- Document SHA-256: `4a120587c598a44c459f475b44e1b1248aa99fa01107480c8be3cb72d8de0a67`
- Metadata SHA-256: `b54c32f267c0995a095fc6143edfe266a9b234f0f3c3c256724167204f36c403`
- Blocks: 521
- Deterministic repair attempts: 0
