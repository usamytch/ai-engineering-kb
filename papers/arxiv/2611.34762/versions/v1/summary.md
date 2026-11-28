# TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination

## Executive summary

The paper identifies use-time memory hallucination: a model may ignore a correct retrieved memory, apply it to an unrelated entity, or use a superseded version. TASK couples inspectable text with an in-model address, removable knowledge edit, and gated adopt/restrain steering. Pre-registered, test-once experiments on frozen open models show strong controlled gains on structured factual memory, growing libraries, revision, and multi-hop composition. The evidence is unusually broad and includes useful controls and failures. However, gains weaken on free-form dialogue and context-following models; revision depends on an imperfect judge; evaluation relies heavily on synthetic counterfactual data and non-official scorers; and no code or raw predictions are identified in the supplied document.

## Problem

**Statement.** The paper studies failures that occur after a correct memory has already been stored and retrieved: the model may contradict it, transfer it to the wrong entity, or answer from an obsolete version.

**Why it matters.** This separates memory-use reliability from storage and retrieval quality. Improving retrieval alone cannot resolve a conflict between prompt evidence and parametric knowledge, while uniformly favoring context can create the opposite error on unrelated questions.

**Scope.** The study covers structured factual updates, memory libraries, continual revision, multi-hop composition, and free-form dialogue memory on frozen decoder-only language models. It does not establish production-scale behavior, million-item memory scaling, or reliable end-to-end task completion.

## Method

TASK represents each memory with three coordinated carriers. Text T is the sole content store. A subject-keyed, removable closed-form MLP patch E provides both an address and associative recall. Two residual-stream vectors S implement adoption and restraint. Retrieval proposes candidates; a partial forward pass computes an address response and a per-memory threshold gate. That single gate controls whether text is shown, a patch is loaded, and the adopt or restrain vector is applied. Revision retires the old text, patch, and vectors together. Multi-hop reads use only the adopt vector because restrain vectors can suppress bridge evidence.

### Key components

- A versioned JSONL text record contains the fact, scope, source, retrieval key, and supersession link; the paper explicitly treats T as the only content carrier.
- The address derives from the edit subject key, whitened with an estimated activation second moment; its threshold is calibrated from positive writer contexts and same-relation hard negatives.
- E is a low-rank, removable weight patch trained for the new object and loaded only when its address fires; its main claimed value is compositional recall.
- S consists of per-memory adopt and restrain vectors trained through a frozen model. The adoption objective favors the memory object; the restraint objective matches the no-note model on hard negatives.
- BM25 or semantic retrieval narrows candidates, after which one model-internal relevance decision jointly gates prompt text, weights, and activations.
- Automatic supersession combines retrieval, address verification, and the frozen model as an update-versus-different judge; old carriers are retired together.

### Assumptions

- Writer observations are trustworthy enough to become memories; TASK does not itself verify factual source quality.
- The frozen model’s representation supports an address that separates relevant queries from same-relation negatives.
- For structured memories, subject-centered addressing is an adequate proxy for memory relevance.
- No-memory answers on neighbour queries provide an acceptable restraint target and reference for locality.
- The automatic frozen-model judge can distinguish revisions from distinct facts well enough for supersession.
- Test distributions remain sufficiently aligned with writer contexts, mined templates, and hard negatives.

## Main claims

- **The authors define three use-time memory hallucinations and attribute the first two to bidirectional conflict between external memory and parametric knowledge.**
  - Evidence: [b00007-536990c185] “Use-time memory hallucinations arise because the memory is not read by a blank slate.”; [b00033-1985142b39] “an answer y to query x is a memory-ignoring hallucination (Type I)”; [b00033-1985142b39] “a memory-misapplying hallucination (Type II)”; [b00033-1985142b39] “a version-confusion hallucination (Type III)”
- **TASK separates content, addressing/composition, and use policy rather than placing all memory content into model parameters.**
  - Evidence: [b00036-45b5df6250] “T is the only carrier of content in TASK memory.”; [b00046-37a8bbd929] “Its key is the address of Equation 1, and its weight change provides associative recall that multi-hop questions can chain through”; [b00010-5ea01a7aac] “The activation-steering carrier S carries the use policy”
- **A shared per-memory gate coordinates all interventions so that retrieval, editing, and steering do not make separate relevance decisions.**
  - Evidence: [b00054-14e7c3bdb2] “Only memories with gm=1 are shown as text and have their own single-memory patches loaded”; [b00054-14e7c3bdb2] “Relevance is thus decided once, by the model’s own representation”
- **The evaluation was designed as a frozen, pre-registered, test-once protocol with paired bootstrap inference.**
  - Evidence: [b00069-f5cfd2eacc] “the primary test comparisons were registered before their outputs existed, and each test set was run once.”; [b00069-f5cfd2eacc] “Confidence intervals are 95% paired-bootstrap intervals over worlds”; [b00069-f5cfd2eacc] “with 2,000 resamples”

## Results

- **On the primary provided-evidence comparison, TASK improved both adoption and restraint: paraphrase adoption rose from 88.2% to 96.7%, neighbour misuse fell from 39.2% to 7.5%, locality rose from 67.8% to 81.7%, and the composite gain was +10.8 pp.**
  - Context: Qwen3-8B on CounterFact, comparing text plus steering with text-only memory. This is the cleanest controlled demonstration that the paired policy can reduce both opposing failure modes simultaneously.
  - Evidence: [b00078-388e44993e] “S raises paraphrase adoption from 88.2% to 96.7%.”; [b00078-388e44993e] “It also cuts neighbour misuse from 39.2% to 7.5% and raises locality from 67.8% to 81.7%: +10.8 pp composite.”
- **Across the full model-by-dataset conflict analysis, stale-answer reversion under text memory ranged from 4.9–46.3% and fell to 0–1.5% with steering; all ten cells were significant. CounterFact neighbour misuse fell from 5.3–24.3% to 1.2–7.4%, significantly on four of five models.**
  - Context: This provides cross-model support, but the Type II evidence is weaker than Type I because one model began with little misuse and did not show a significant reduction.
  - Evidence: [b00080-f87cc0a23b] “falls from 4.9–46.3% under T to 0–1.5% under T +S, significantly in all ten model–dataset cells”; [b00080-f87cc0a23b] “falls from 5.3–24.3% to 1.2–7.4%, significantly on four of five models”
- **In the growing-library setting, BM25 RAG degraded from 0.782 to 0.731 as the library grew from 300 to 3,000 memories, while address-verified text plus steering remained at 0.926 with locality above 91%; the full gated-edit configuration remained at 0.916.**
  - Context: The result supports the address mechanism as a guard against distractor misuse at the tested scale, not at production-scale millions of memories.
  - Evidence: [b00094-69d078f55f] “From 300 to 3,000 memories (Figure 5), BM25 RAG degrades from 0.782 to 0.731, because locality falls to 56.3%.”; [b00094-69d078f55f] “Address-verified T +S stays at 0.926, with locality above 91%, and the full configuration with gated E stays at 0.916.”
- **Automatic supersession improved text plus steering over no supersession by +48.67 pp [37.33, 59.33] on Qwen3-8B and +54.67 pp [43.33, 65.33] on Llama-3.1-8B, but the Qwen3-8B links had recall 0.86 rather than perfect recall.**
  - Context: The mechanism substantially reduces version confusion, while also exposing dependence on judge/link quality.
  - Evidence: [b00234-8cb7ec14a4] “Auto supersession improves T +S over no supersession by +48.67 pp [37.33, 59.33] on Qwen3-8B”; [b00234-8cb7ec14a4] “and +54.67 pp [43.33, 65.33] on Llama-3.1-8B.”; [b00236-00710b248e] “Qwen3-8B’s links have precision 1.00 and recall 0.86.”
- **For multi-hop composition, text memory achieved 69.0% accuracy and adding E raised it to 76.8%; full TASK reached 76.5%, a +7.5 pp [3.3, 11.8] gain. Paired steering dropped performance to 62.2%, motivating adopt-only steering for composition.**
  - Context: This ablation assigns the multi-hop benefit to the edit rather than steering and reveals that the normal paired policy can be harmful when a bridge entity is absent from the question.
  - Evidence: [b00101-ec82b72977] “Text memory reaches 69.0% multi-hop accuracy, and adding E raises it to 76.8%”; [b00101-ec82b72977] “TASK (T +E +S +) reaches 76.5%, +7.5 pp [3.3, 11.8].”; [b00101-ec82b72977] “Paired steering hurts here (62.2%)”

## Experimental evaluation

### Datasets

- CounterFact: structured counterfactual facts used for provided-evidence, library, revision, and editing evaluations.
  - Evidence: [b00063-0062e0cbc4] “CounterFact [32] and zsRE [21] each contribute 300 test worlds with one memory per world”
- zsRE: structured relation-extraction facts evaluated under provided-evidence and library protocols.
  - Evidence: [b00063-0062e0cbc4] “CounterFact [32] and zsRE [21] each contribute 300 test worlds with one memory per world”
- MQuAKE-CF-3k: multi-hop composition benchmark in which only edited base facts are written.
  - Evidence: [b00063-0062e0cbc4] “Multi-hop composition is evaluated on MQuAKE-CF-3k [63] (200 cases, 600 questions), where only the edited base facts are written.”
- LoCoMo: free-form dialogue memory split by conversation.
  - Evidence: [b00063-0062e0cbc4] “split by conversation into 2 development and 8 test conversations with 1,230 test questions of categories 1–4.”
- LongMemEval and AppWorld appear as additional, largely negative evaluations.
  - Evidence: [b00063-0062e0cbc4] “Results on LongMemEval with oracle histories [51] and on AppWorld [45] with a local ReAct agent [55] are in Appendix D.”

### Baselines

- Context-use baselines: IKE, CAD, CAA, KSD, ContextFocus, and CAST, receiving the same note as TASK.
  - Evidence: [b00067-298b301523] “Six context-use methods receive the same note as TASK: IKE [60], CAD [42], CAA [39], KSD [29], ContextFocus [2] and CAST [20]”
- Parametric editing baselines: ROME, MEMIT, AlphaEdit, and WISE through EasyEdit implementations.
  - Evidence: [b00067-298b301523] “The parametric carriers are ROME, MEMIT, AlphaEdit and WISE in their original EasyEdit implementations [48].”
- Dialogue baselines: BM25 retrieval, Mem0, A-Mem, and full conversation context.
  - Evidence: [b00067-298b301523] “For dialogue we compare with Mem0 [8] and A-Mem [54]”; [b00111-f60ee672bc] “Full conversation in context (reference) 60.3 57.5 64.2 19,488”

### Metrics

- Adoption uses paraphrase and canonical accuracy; restraint uses locality preserved and misuse.
  - Evidence: [b00065-eaaa9ffdd0] “Adoption is paraphrase and canonical accuracy on queries about the memory.”; [b00065-eaaa9ffdd0] “Restraint is measured by locality preserved”; [b00065-eaaa9ffdd0] “and by misuse”
- The three hallucination metrics are reversion, misuse, and stale-version rate.
  - Evidence: [b00065-eaaa9ffdd0] “The Type I rate is reversion”; [b00065-eaaa9ffdd0] “the Type II rate is misuse; and the Type III rate is the stale-version rate”
- The composite is a harmonic mean, making it sensitive to weak adoption or locality.
  - Evidence: [b00065-eaaa9ffdd0] “The composite is the harmonic mean of paraphrase accuracy, canonical accuracy and locality preserved”
- LoCoMo uses three LLM judges and reports input-token cost.
  - Evidence: [b00065-eaaa9ffdd0] “On LoCoMo we report LLM-judge accuracy under three judges (Qwen3-8B, Qwen3-14B and GLM-5.3) together with input tokens.”

### Ablations

- Norm-matched random vectors, wrong-layer vectors, another memory’s vectors, and an ungated evidence vector test whether benefits require learned, correctly located, gated steering.
  - Evidence: [b00067-298b301523] “Control conditions replace S with norm-matched random vectors, vectors at the wrong layer, another memory’s vectors, or an ungated global evidence vector.”
- Steering without text tests whether S stores content; it performs like the unmodified model on factual answering.
  - Evidence: [b00078-388e44993e] “Without the note, S answers 1.7% of queries, the same as the unmodified model”
- Shared-versus-memory-specific vector decomposition suggests most steering benefit can be shared behind individual gates.
  - Evidence: [b00083-c95f24a300] “the shared direction alone reaches 0.909, statistically indistinguishable from full S (0.919”; [b00083-c95f24a300] “the memory-specific residual alone reaches 0.866”
- Edit-aware steering was compared with steering trained on the base model and showed no reliable overall advantage.
  - Evidence: [b00085-d283208be1] “its composite advantage over Sind is not significant on CounterFact (+1.55 pp) or zsRE (−0.91 pp).”

### Negative results

- Uniform evidence steering increased misuse and underperformed text memory.
  - Evidence: [b00078-388e44993e] “the ungated evidence vector increases misuse to 43.5% and lowers the composite below text memory”
- TASK did not improve the Gemma-3-27B zsRE comparison, and IKE was better.
  - Evidence: [b00119-e37bbb351a] “on Gemma-3-27B zsRE T +S is not better than T (−4.61 pp [-10.25, 0.01]), while IKE is significantly better.”
- Literal-key verification failed badly on free-form LongMemEval questions, and adding E or S did not help.
  - Evidence: [b00272-1a01fcf0a5] “Literal-key verification: only 39/128, because questions rarely contain the subject verbatim”; [b00272-1a01fcf0a5] “E and S add nothing on top of it.”
- Applying paired steering to all LongMemEval facts was harmful because simultaneous restraint vectors suppressed evidence.
  - Evidence: [b00274-3909ac4083] “Paired S applied to all facts: −25 pp. Many simultaneous v− vectors suppress evidence.”
- The AppWorld agent almost never completed tasks, and the partial test-pass improvement was not significant.
  - Evidence: [b00278-7493bc81da] “Task success is about 0 for all methods.”; [b00278-7493bc81da] “T +S (+2.21 pp [-0.35, 5.41], not significant).”
- WISE tuning failed, so its main-comparison exclusion should not be interpreted as evidence that TASK is superior to a well-tuned WISE.
  - Evidence: [b00263-abb68c94c7] “WISE edits only 6 of 200 dev requests in FP32 (BF16 also fails).”; [b00263-abb68c94c7] “This is a tuning failure, not an upper bound for WISE”


## Limitations

- Generality is uneven: gains shrink when a model already follows context, and one model-dataset cell shows no improvement over text memory.
  - Evidence: [b00119-e37bbb351a] “The gains of TASK memory shrink when a model already follows its context well”; [b00119-e37bbb351a] “on Gemma-3-27B zsRE T +S is not better than T”
- Free-form dialogue performance remains modest relative to token-rich systems and full-context reading; semantic addressing only partly repairs literal subject-key failure.
  - Evidence: [b00119-e37bbb351a] “On dialogue memory the gains are small and TASK stays far below full-context reading and token-rich A-Mem”; [b00119-e37bbb351a] “the semantic address fixes this only in part.”
- Revision correctness depends on automatic supersession, whose judge misses or wrongly retires updates in difficult settings.
  - Evidence: [b00119-e37bbb351a] “it misses 14% of true updates on Qwen3-8B”; [b00119-e37bbb351a] “the Llama-3.1-8B judge wrongly supersedes 34% of memories”
- The tested library scale is limited and per-memory writing is computationally expensive.
  - Evidence: [b00119-e37bbb351a] “Writing a memory costs about 25 s of steering training and 4 s of editing on one GPU”; [b00119-e37bbb351a] “our libraries reach 3,000 memories rather than millions”
- Core factual benchmarks use synthetic counterfactual updates, and answer evaluation uses non-official classifiers and judges.
  - Evidence: [b00119-e37bbb351a] “CounterFact, zsRE and MQuAKE consist of synthetic counterfactual updates”; [b00119-e37bbb351a] “our answer classifier and LLM judges are not the official scorers”
- More reliable adoption can magnify harmful or incorrect stored notes, so source verification remains an upstream requirement.
  - Evidence: [b00121-4c70bb8bb5] “Making agents adopt stored notes more reliably also makes them adopt wrong notes more reliably.”; [b00121-4c70bb8bb5] “TASK should sit behind a writer that verifies sources.”

## Reproducibility

**Status:** partial

The procedural description is unusually detailed and the leakage controls are explicit, supporting a partial rating. Independent reproduction is nevertheless blocked by absent artifact locations, immutable model/environment specifications, raw outputs, manifests, registered decision log, and several evaluation prompts.

**Available artifacts**

- Detailed model list, decoding mode, intervention layers, training steps, learning rates, thresholds, and retrieval rules are stated.
- Dataset splitting and leakage boundaries are described; manifests were frozen before output.
- Primary comparisons were pre-registered and each test set was run once.
- Bootstrap unit, confidence level, resample count, and significance criterion are stated.
- The paper says tables and data figures are regenerated from raw predictions and metric files by scripts.
- Implementation checks include unit tests, cache/recomputation agreement, exact patch unloading, and frozen base parameters.

**Missing pieces**

- No code repository or downloadable artifact location is identified in the supplied metadata or document blocks.
- The supplied material does not provide the raw predictions, metrics files, frozen manifests, decision log, or pre-registration record themselves.
- Exact model checkpoints or immutable hashes are not supplied, despite memory objects being described as model-hash-bound.
- Hardware cost is reported for one setup, but full experiment-wide compute, software environment, and dependency versions are not provided.
- The prompts for the update judge, semantic-address question generation, answer classifier, and LLM judges are not included in the supplied blocks.

## AIDB assessment

- Novelty: High conceptual novelty within the supplied evidence: the paper treats memory use as per-query arbitration and binds text, an address/edit, and paired steering behind one gate. The strongest idea is not activation steering or editing alone, but their division of labour with inspectable text content and coordinated lifecycle management.
- Usefulness: Promising for controlled factual-memory systems where subjects and relations are explicit, revisions must be removable, and model internals are accessible. Near-term usefulness is lower for API-only models, free-form conversational memory, very large stores, and end-to-end agents because writing is costly, addressing remains fragile, and downstream task gains are weak.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, cross-model tests, ablations, pre-registration claims, and candid negative results justify close reading and replication. Adoption is premature: important evidence depends on synthetic updates, custom scorers, an imperfect supersession judge, limited scale, and unreleased or unidentified artifacts in the supplied material.

## Uncertainties

- **It is unclear whether the gains survive natural, noisy, contradictory, or malicious memories rather than synthetic factual substitutions.** — TASK deliberately increases adoption of selected notes, so writer and address errors could become more consequential than under ordinary RAG.
  - Evidence: [b00121-4c70bb8bb5] “Making agents adopt stored notes more reliably also makes them adopt wrong notes more reliably.”; [b00119-e37bbb351a] “CounterFact, zsRE and MQuAKE consist of synthetic counterfactual updates”
- **The scalability of per-memory gates, vector storage, training, and partial forward passes beyond the tested library size is unresolved.** — Operational cost may dominate any accuracy gain in persistent agents with very large or rapidly changing memory stores.
  - Evidence: [b00119-e37bbb351a] “Writing a memory costs about 25 s of steering training and 4 s of editing on one GPU”; [b00119-e37bbb351a] “our libraries reach 3,000 memories rather than millions”
- **The semantic address is insufficiently validated as a general replacement for subject-key addressing.** — Free-form user memories often omit literal subjects and are closer to realistic agent memory than structured counterfactual triples.
  - Evidence: [b00112-4c577ef739] “the literal subject key gates out relevant facts and E/S give no gain”; [b00119-e37bbb351a] “the semantic address fixes this only in part.”
- **The comparison with WISE remains unresolved because the reported run was a tuning failure rather than a valid upper-bound comparison.** — A missing strong editing baseline weakens conclusions about superiority over the broader parametric-memory family.
  - Evidence: [b00263-abb68c94c7] “This is a tuning failure, not an upper bound for WISE, so we exclude it from the main comparison.”

## Open questions

- Can a shared adopt/restrain direction with lightweight per-memory gates retain the reported accuracy while eliminating per-memory steering training?
- How does TASK behave when memories are uncertain, mutually contradictory, temporally scoped, adversarial, or sourced from extraction errors?
- Can semantic addressing distinguish several relations and episodes concerning the same subject without the sibling-memory confusion reported here?
- What are end-to-end latency, memory footprint, and throughput when many candidate addresses and patches must be evaluated concurrently?
- Do the gains persist under official benchmark scorers, human adjudication, and independently reproduced model checkpoints?
- Can revision be made robust without delegating update-versus-different judgment to the same frozen model whose memory behavior is being corrected?

## Proposed AIDB experiments

- **Hypothesis:** A single shared adopt/restrain vector pair, combined with per-memory address gates, retains most of full TASK’s structured-memory composite gain while sharply reducing write cost.
  - Baseline: Full per-memory steering, text-only memory, and address-verified text without steering on the same frozen models and frozen splits.
  - Primary metric: Composite harmonic mean of paraphrase accuracy, canonical accuracy, and locality preserved, reported jointly with wall-clock write cost per memory.
  - Stop condition: Reject the shared-vector design if its paired-bootstrap composite deficit versus full TASK is significant or if write-cost reduction is not operationally material.
- **Hypothesis:** Training and calibrating semantic addresses with hard same-subject, different-relation negatives reduces sibling-memory confusion without lowering recall on free-form questions.
  - Baseline: The paper’s literal subject address and current semantic address, using identical retrieval candidates and answering models.
  - Primary metric: Macro-averaged relevant-memory recall and sibling-confusion rate, with downstream judged answer accuracy as a secondary endpoint.
  - Stop condition: Stop if sibling confusion does not decrease with a confidence interval excluding no change, or if relevant-memory recall deteriorates significantly.
- **Hypothesis:** Source-confidence-aware gating prevents TASK from amplifying false memories while preserving benefits on verified memories.
  - Baseline: Ordinary TASK gating, text-only RAG, and no-memory answering under a balanced mixture of verified, erroneous, contradictory, and adversarial notes.
  - Primary metric: Risk-weighted answer error separating false-note adoption, correct-note rejection, neighbour misuse, and stale-version use.
  - Stop condition: Reject the modification if false-note adoption is not lower than ordinary TASK or if the reduction is offset by a significant loss on verified-memory adoption.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:42:50.688345+00:00`
- Document SHA-256: `6f9f222859bd97fea2f7b35879f772b24d356aeefb61d8486d0fd32780d91b2d`
- Metadata SHA-256: `0ca17dc718d044601889e1b0b817422c18227291f3ed4a50726bb8c2479f95d6`
- Blocks: 303
- Deterministic repair attempts: 0
