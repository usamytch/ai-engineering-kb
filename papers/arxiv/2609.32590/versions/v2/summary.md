# Retrieved but Not Delivered: Multimodal Memory Delivery for Long-Term Agents

## Executive summary

The paper isolates delivery—the information and modality passed from retrieved memory to the answering model—from retrieval. On MemLens, paired controls report +13.87 points for delivering pixels versus withholding them, compared with +2.31 for perfect retrieval; pooled evidence says the delivery advantage remains across five models. DeliverMem preserves original images, adds readable item tags and temporal notes, and optionally uses region retrieval. A fixed, training-free configuration leads published MemLens agents at all four context lengths and beats DualMem on DMV-Bench. The strongest evidence is controlled, but generalization is limited: all measurements use images, benchmark-specific prompting matters, Gemini’s DMV-Bench gain is chiefly retrieval-side, and tags plus dates harm knowledge-update questions.

## Problem

**Statement.** The paper argues that multimodal memory research usually distinguishes storage and retrieval but does not isolate the post-retrieval delivery step: which parts of retrieved memory reach the model and in what form.

**Why it matters.** If the relevant record is retrieved but its visual evidence, identity, binding, or temporal position is unavailable or unusable, retrieval success may not yield a correct answer. The paper frames this as an interface failure between retrieval and answer generation.

**Scope.** The experiments cover image-based multimodal memory on MemLens and DMV-Bench, with controlled comparisons of pixels, captions, item identity, temporal position, image-message binding, and region retrieval.

## Method

The authors define delivery as a separate stage D after retrieval R and evaluate it with paired controls that keep the answering model, prompt template, judge, and—where applicable—the retrieved set fixed. DeliverMem is a training-free interface that changes the delivered context and optionally changes retrieval through a region multi-vector adapter.

### Key components

- D1 preserves the original image as pixels next to its message.
- D2 stamps each delivered image with a readable unique tag and refers to the item by that tag.
- D3 adds temporal position: dates on MemLens and viewing-order notes on DMV-Bench.
- R1 replaces whole-image retrieval with whole-image plus overlapping 2×2 regional vectors scored by region MaxSim.
- Controls alter one delivery variable at a time, including image phase randomization, tag shuffling, constant tags, tag removal, date permutation, and image-message permutation.

### Assumptions

- The paired contrasts isolate the intended variable when the delivered item set and order are held fixed.
- The benchmark judges and exact task-success metrics are adequate for the reported comparisons.
- The image modality is representative enough to motivate a broader delivery framework, although the paper reports no non-image measurements.
- The dev-split configuration rule does not contaminate the headline result because the headline uses one unfitted configuration.

## Main claims

- **Delivery is a distinct stage whose effect can be separated from retrieval by fixing one quantity while varying the other.**
  - Evidence: [b00008-2e08cf62bc] “A controlled decomposition on MemLens measures delivery against retrieval: we feed the model the gold messages for each question, cut or padded to ten, and vary only whether their images are delivered.”; [b00032-b965d8f1b8] “each varying one argument and fixing the other.”
- **DeliverMem is a simple, training-free interface that preserves modality, adds identity and time, and can include a retrieval-side adapter.**
  - Evidence: [b00013-73b3756367] “it keeps the original modality, gives each item a readable identity, and states when it was seen, with a retrieval-side adapter for items that retrieval would otherwise miss.”; [b00045-2abd881e87] “Because (D1)–(D3) train nothing and touch only the outgoing delivered context”
- **The effect of a delivery decision depends on whether the question needs the information supplied and whether it is already present in context.**
  - Evidence: [b00009-727741997b] “a delivery decision helps only where (i) the information survives storage and reaches the model, (ii) the question needs the property the decision supplies, and (iii) the delivered context does not already carry it.”; [b00073-6893860608] “A DMV-Bench question asks which of several retrieved frames contains the cue. A name for each frame answers it, and (D3)’s ordinal adds nothing.”
- **The paper’s strongest causal evidence concerns fixed-set delivery controls, while the full benchmark gains combine delivery and retrieval.**
  - Evidence: [b00068-3f7998fa28] “Every delivery component below is paired with a control Dc that agrees with the delivery D on the delivered items and their order, and differs in the one variable that component sets.”; [b00066-8afc00b299] “This margin is the whole method, delivery and retrieval together”

## Results

- **On MemLens 32K, delivering pixels with the padded gold set improves accuracy by +13.87 points, while replacing the retriever with the gold set improves accuracy by +2.31 points.**
  - Context: This is the paper’s central delivery-versus-retrieval decomposition on 173 non-refusal questions, with paired conditions and the benchmark judge.
  - Evidence: [b00029-0bcdac622b] “Padded gold set (R⋆) 43.93 30.06 +13.87 31/7, 1.2×10−4”; [b00029-0bcdac622b] “ΔR +2.31 +2.89 interaction −0.58”
- **The delivery effect is concentrated in information extraction: correct pixels versus no image yield +40.98 points on 61 questions, while multi-session reasoning, temporal reasoning, and knowledge update yield +2.86, +0.00, and +0.00.**
  - Context: The paper interprets this as a large benefit on questions requiring a fact from a particular image, diluted by question types that require other forms of reasoning.
  - Evidence: [b00247-2cacec8429] “Information extraction 61 +40.98 28/3 4.6×10−6”; [b00247-2cacec8429] “Multi-session reasoning 35 +2.86 2/1 1.00 Temporal reasoning 48 +0.00 1/1 1.00 Knowledge update 29 +0.00 3/3 1.00”
- **A 235B write-time caption closes most of the delivery gap: captions score 12.7 to 20.8 points above no image, and pixels add only +1.27 points over the caption with the padded gold set and +2.31 with gold messages alone; at the deployed configuration pixels and captions are statistically level.**
  - Context: The comparison uses five answering models and captions written without the question. It establishes that pixels are not uniformly superior: the answer depends on whether the caption retains the needed content.
  - Evidence: [b00038-dda9295f8d] “On its own, a caption written by a 235B model closes most of the delivery term, scoring 12.7 to 20.8 points above no image.”; [b00273-9fc0a4a024] “Pixels − 235B caption +1.27 (0.47) +2.31 (0.18)”; [b00277-dfb097f878] “the pixels are level with both captions: −0.46 against the 235B caption (p=0.85) and −0.87 against the answering model’s own caption (p=0.67, four models).”
- **DeliverMem leads the best published MemLens agent at all four context lengths with scores of 51.28, 44.10, 42.05, and 38.97, while the input ratio ranges from 10.0× to 72.9×; on DMV-Bench it exceeds DualMem at every reported setting on both backbones.**
  - Context: These are headline benchmark results for one fixed configuration without training. The MemLens comparison uses the canonical 195 questions and Qwen3-VL-8B; DMV-Bench reports task success rates.
  - Evidence: [b00059-5884399c30] “DeliverMem 51.28 44.10 42.05 38.97”; [b00059-5884399c30] “Input ratio, full context to delivered 10.0× 19.2× 36.6× 72.9×”; [b00061-afc6ec4b73] “DeliverMem 88.2 89.7 88.9 85.0 93.3 90.3 89.5 88.6”; [b00061-afc6ec4b73] “Δ over previous best +7.0 +11.9 +14.3 +16.7 +10.6 +15.0 +18.2 +23.5”
- **At fixed retrieval on DMV-Bench with Qwen2.5-VL-7B, delivery adds +5.22, +6.71, and +5.65 points at J=5, J=10, and J=15 using DualMem’s retriever, and +8.25, +7.81, and +7.76 using R1; on Gemini 2.5 Flash the corresponding gains are below one point in the reported settings.**
  - Context: This separates the delivery-side tag and ordinal from the item-selection change. The backbone-dependent attribution is consequential: the Gemini margin is chiefly retrieval-side.
  - Evidence: [b00337-1e1ecaa17d] “Qwen2.5-VL-7B DualMem’s +5.22 (0.045) +6.71 (0.002) +5.65 (0.004)”; [b00337-1e1ecaa17d] “Qwen2.5-VL-7B (R1) +8.25 (0.035) +7.81 (0.012) +7.76 (0.008)”; [b00337-1e1ecaa17d] “Gemini 2.5 Flash DualMem’s — +0.05 (0.94) — +0.31 (0.44)”; [b00338-ed468a9ea8] “On Gemini 2.5 Flash it is under one point, and (R1) provides the margin.”; [b00337-1e1ecaa17d] “Backbone Retriever J=5 J=10 J=15 J=50”

## Experimental evaluation

### Datasets

- MemLens: canonical 195-question evaluation subset from 789 released questions, with 594 questions as dev split; five question types are reported.
  - Evidence: [b00025-75945cdcf7] “We use the canonical 195-question subset of the 789 released questions and keep the other 594 as a dev split.”
- DMV-Bench: interactive storefront visual-memory benchmark with memory loads J and exact product-page task success.
  - Evidence: [b00023-f32a021aa2] “One product photograph carries a small object that appears nowhere in the page text, and sessions later a probe names the object and asks the agent to return to that product.”; [b00154-050e2e89b3] “The metric is task success rate, an exact match of the product page.”

### Baselines

- MemLens published memory agents, direct long-context LVLMs, text-channel retrieval with images withheld, and retrieval with images delivered.
  - Evidence: [b00058-b557e389ab] “The two text-channel rows deliver the retrieved messages without and with their pixels”; [b00161-4f9bdb26c9] “the strongest of the seven published memory agents reaches 32.82”
- DMV-Bench includes NoMemory, TextOnly, Caption and DualMem.
  - Evidence: [b00060-2a89f7aac9] “NoMemory, TextOnly and Caption as its baselines”; [b00023-f32a021aa2] “We use both backbones the benchmark reports, Qwen2.5-VL-7B (Bai et al., 2025b) and Gemini 2.5 Flash (Gemini Team, Google, 2025), and run its dual-bank method, DualMem, from the original repository at the authors’ best reported setting.”

### Metrics

- MemLens uses benchmark-judge accuracy and also reports SubEM in selected analyses.
  - Evidence: [b00028-9ea12c3da7] “benchmark judge”; [b00033-f92563c7a5] “SubEM, substring exact match”
- DMV-Bench uses exact task success: whether the agent opens the correct product page.
  - Evidence: [b00093-af04c85625] “DMV-Bench is scored exactly, by whether the agent opens the correct product page.”
- Statistical tests are paired exact two-sided sign tests on MemLens and exact cluster permutations on DMV-Bench.
  - Evidence: [b00027-1f81be80bf] “We use an exact two-sided sign test on discordant pairs.”; [b00065-a5db5f81cb] “The test is an exact cluster permutation”

### Ablations

- Ablations vary pixels, captions, image content, tags, dates, binding, and region retrieval while controlling the relevant comparison.
  - Evidence: [b00239-77156a6c34] “Each counterfactual condition delivers an identical set of image slots and differs only in what the pixels carry.”; [b00192-ceee2c23cb] “The binding control fixes the stamps, dates, text, order and image set and permutes only which image follows which message.”
- The tag-in-pixels versus tag-in-text comparison reports a direct identity-channel ablation.
  - Evidence: [b00202-32c0c439f2] “Stamping wins by 7.89 points, nine of the ten chains agreeing in sign”

### Negative results

- Perfect retrieval provides only +2.31 points in the central MemLens decomposition, despite the retriever recovering only 20.2% of the gold messages needed on average.
  - Evidence: [b00033-f92563c7a5] “recovers on average only 20.2% of the gold messages a question needs”; [b00032-b965d8f1b8] “Table 1 gives ΔD=+13.87 and ΔR=+2.31.”
- A real but wrong photograph performs the same as no photograph in the counterfactual ladder.
  - Evidence: [b00241-9fae0ad5c4] “decoy − noimg a real photograph versus none +0.00 6/6 1.00”
- The tag and date together cost knowledge-update questions by 8.62 points over the full released question set; adding an instruction not to answer with a tag reduces the cost to 3.45 points and the paper marks it non-significant.
  - Evidence: [b00083-34ad8d2c45] “the tag and the date together cost knowledge-update questions 8.62 points”; [b00319-ee7088d098] “The knowledge-update difference then shrinks to −3.45 (5/9, p=0.42)”


## Limitations

- The study does not measure delivery granularity such as crops versus whole frames, and the authors say separating it from region retrieval requires a benchmark with region annotations.
  - Evidence: [b00083-34ad8d2c45] “Delivery granularity, whether to send a crop, the whole frame, or both, is a degree of freedom we do not measure.”
- All measurements use images as the original modality, so transfer to audio, video, or other modalities is argued conceptually rather than tested.
  - Evidence: [b00194-5fed334982] “Every number in this paper is measured with images as the original modality.”
- The knowledge-update penalty is based on a small subset in the headline MemLens evaluation and is mostly caused by answers that are only a tag.
  - Evidence: [b00083-34ad8d2c45] “The 195-question subset holds only 29 knowledge-update questions”; [b00319-ee7088d098] “it answers “M2” instead of naming the item, on 30 of the 116 knowledge-update questions”
- DMV-Bench probes are nested within chains, and residual variance remains substantial as probe counts increase, limiting the independence and precision of some comparisons.
  - Evidence: [b00065-a5db5f81cb] “The benchmark’s probes are nested inside chains”; [b00346-8cbe705ab4] “The residual adds 3 to 5.5 points and shrinks far more slowly than the binomial term as J grows”
- Some absolute comparisons come from different runs or estimators; the paper explicitly notes that paired differences, rather than rounded absolute scores, are the comparable quantities across runs.
  - Evidence: [b00341-b8138304b0] “Across runs only paired differences are comparable”; [b00341-b8138304b0] “Differences are computed before rounding and can differ in the last digit from the difference of the rounded values shown.”

## Reproducibility

**Status:** partial

The experimental protocol is unusually explicit and the claimed released outputs would allow table-level recomputation without rerunning models. However, the supplied document does not establish that the code and outputs have already been released, and full end-to-end reproduction depends on external benchmark assets and hosted models.

**Available artifacts**

- The authors state that code will be released on publication.
- Per-question MemLens judge scores, per-probe DMV-Bench outcomes, and agent traces behind worked failure cases are intended to be released.
- The paper specifies paired tests, cluster permutations, condition definitions, software versions, model-serving arrangements, and encoder choices.

**Missing pieces**

- The benchmark data and harness are not redistributed.
- The stated code release is prospective rather than confirmed in the supplied document.
- End-to-end reproduction requires hosted APIs for several models and judges.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper makes post-retrieval multimodal delivery an explicit evaluation stage and uses fixed-set, delivery-matched controls to separate it from retrieval.
- Usefulness: High for multimodal memory systems. The results identify actionable interface failures—missing visual content, weak item addressability, missing temporal position, and image-message binding—and show that their importance varies by benchmark and backbone.
- Confidence: medium
- Recommended action: read
- Rationale: The central MemLens decomposition and delivery-matched controls are strong and consequential, while benchmark scope, image-only evaluation, nested DMV-Bench probes, run differences, and unresolved granularity limit broad adoption claims. The work merits close technical review and reproduction before treating DeliverMem as a general memory-system default.

## Uncertainties

- **The extent to which the delivery findings transfer beyond image memory is unresolved.** — The framework discusses other modalities, but the evidence base contains no non-image measurements.
  - Evidence: [b00194-5fed334982] “Every number in this paper is measured with images as the original modality.”
- **The causal contribution of the tag may partly reflect agreement between the stamped image and the instruction text, rather than the visual tag alone.** — The 2×2 shows interaction, and the paper itself concludes that identity is carried by agreement between pixels and text.
  - Evidence: [b00207-3f54721ad6] “The identity is carried neither by the pixels nor by the text but by their agreement”
- **The Gemini DMV-Bench result may not support a general delivery claim because the fixed-retrieval delivery effect is below one point in the reported settings.** — A full-system improvement can be driven by R1 rather than by delivery, so attribution depends strongly on the answering backbone.
  - Evidence: [b00298-531070c1d9] “(R1) alone moves accuracy by +22.01 and delivery alone by +0.31”; [b00299-0feb9285fe] “Which stage pays depends on what the backbone fails at rather than on the benchmark alone.”
- **The knowledge-update cost may be substantially prompt-induced rather than intrinsic to tags and dates.** — A single instruction reduces the cost from 8.62 to −3.45, changing the practical trade-off.
  - Evidence: [b00319-ee7088d098] “One sentence added to the instruction, “Use the tags to keep track of the items, but never answer with a tag: answer with what the item is.”, cuts answers that are only a tag from 36 to 8”; [b00319-ee7088d098] “The knowledge-update difference then shrinks to −3.45 (5/9, p=0.42)”

## Open questions

- Do the delivery controls transfer to audio, video, and mixed-modality memories when temporal alignment and granularity become first-class decisions?
- How should a system choose between pixels, captions, crops, or combinations when the future question is unknown?
- Are the gains robust across independent multimodal-memory benchmarks with non-nested evaluation units?
- What prompt or output constraints eliminate tag-only answers without reducing the addressability benefit?
- Can delivery-aware methods improve weaker backbones without relying on benchmark-specific item formatting?

## Proposed AIDB experiments

- **Hypothesis:** The delivery-versus-retrieval separation generalizes to audio memories when raw audio, transcript, speaker identity, and temporal span are independently controlled.
  - Baseline: A transcript-only memory pipeline with the same retrieved turns and answering model; compare against raw-audio delivery, aligned timestamps, and speaker labels one variable at a time.
  - Primary metric: Paired answer accuracy on questions requiring speaker identity, prosody, or local temporal context, with exact sign-test effects for each delivery component.
  - Stop condition: Stop if raw-audio delivery does not exceed transcript-only delivery on the predefined speaker/prosody subset, or if controls cannot keep retrieved items and temporal spans fixed.
- **Hypothesis:** A query-time adaptive choice among pixels, captions, and crops improves accuracy at lower delivered-token cost than always delivering pixels.
  - Baseline: The fixed DeliverMem configuration and the question-blind 235B-caption condition, evaluated with the same retriever and answering model.
  - Primary metric: Accuracy-cost frontier: answer accuracy, delivered input tokens, and per-question visual-processing cost, reported separately for image-fact and non-image-fact questions.
  - Stop condition: Stop if the adaptive policy fails to beat both baselines on accuracy at matched median delivered-token cost across held-out question types.
- **Hypothesis:** A tag-specific instruction or structured answer constraint removes the knowledge-update penalty while preserving DMV-Bench addressability gains.
  - Baseline: The deployed tag-and-date configuration without the added instruction, plus the no-tag baseline.
  - Primary metric: Knowledge-update accuracy and tag-only answer rate, jointly with DMV-Bench task success and the fixed-retrieval tag effect.
  - Stop condition: Stop if tag-only answers are not reduced while the fixed-retrieval DMV-Bench gain remains statistically non-inferior to the deployed configuration.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:37.758343+00:00`
- Document SHA-256: `9c83c6fd339cf04c3bc504302bf63ed92c4f3ee2db18366912b1bfc6dc3c36b1`
- Metadata SHA-256: `92839db550356f574e2cbe424b160e625b562888fb4ee1d7cd60b34349755cc5`
- Blocks: 357
- Deterministic repair attempts: 0
