# LLM Memory After Source Revocation: Claim Persistence and Targeted Invalidation in RAG

## Executive summary

This paper studies how LLM-written memory changes which claims survive source revocation and how recovery policies trade containment against useful content. On 200 paired HotpotQA inputs, correction-capable Claude Haiku produced fewer target-bearing memories than extraction, but paired labels exposed losses of initially correct content hidden by aggregate totals. Holding prompts and inputs fixed, replacing Haiku with GPT-5.6 Sol increased target retention from 10/43 to 36/43 under A1, with the increase confirmed by A2. Full cascade removed attributable residuals but invalidated useful notes; lineage screening preserved more service with detector-dependent residual risk; regeneration restored availability while changing content. The evidence is substantial but bounded by nonrandomized public-QA workloads, model and annotator dependence, archived judgments, and a single-process prototype.

## Problem

**Statement.** The paper asks how memory writing changes the survival and later reuse of retrieved claims after source withdrawal, and what stored state must be invalidated.

**Why it matters.** Source revocation removes future retrieval access but does not automatically remove cached answers or model-written notes that remain reusable.

**Scope.** The study covers poisoned public-QA workloads, memory operators and writer models, recorded dependency graphs, recovery policies, constructed fact and support probes, and a single-process commit-race prototype.

## Method

The authors compare paired transformations of fixed answers, label memory content and later answers, record generation-time dependencies, and replay multiple revocation policies over the same stored state.

### Key components

- Three memory operators: correction-capable LLM writing, faithful-abstractive writing, and deterministic extraction.
- Two human annotators label memory states and later answers; A1 is the declared primary truth source and A2 supplies sensitivity analysis.
- A reverse dependency index selects recorded descendants of revoked sources; policies include no action, full cascade, lineage-scoped screening, detector-only screening, regeneration, and global flush.
- A cross-family writer comparison replaces Claude Haiku with GPT-5.6 Sol while holding inputs and prompts fixed.
- Constructed probes test newly assigned facts, mixed claim support, and in-flight revocation.

### Assumptions

- Subsequent retrieval draws only from sources that remain eligible after revocation.
- Recorded dependencies represent exposure, while semantic harm must be measured separately.
- The downstream answerer receives only the selected note and question in memory studies, with retrieval disabled.
- The policy workload evaluates completed replacement snapshots under fixed demand.

## Main claims

- **Memory writing is a semantic transformation: dependency edges record exposure but do not show whether a writer preserved, corrected, or omitted a claim.**
  - Evidence: [b00051-f18e693919] “Dependencies record exposure, not semantic harm: a writer may preserve, correct or omit an input claim.”
- **Correction-capable writing reduces target-bearing memory relative to extraction, while aggregate correct-only totals can conceal paired losses and gains.**
  - Evidence: [b00100-9c4a30bf6f] “The correction-capable writer produced fewer target-bearing memories than extraction”; [b00101-d95df4e23b] “Input-to-output transitions distinguish final correctness from preservation of useful content.”
- **Changing only the memory-writer model changes target retention under the same prompt and inputs.**
  - Evidence: [b00105-2e00c85c77] “replacing Haiku with GPT-5.6 Sol increased human-labelled target retention from 10/43 to 36/43”
- **Dependency-aware recovery creates a containment–collateral trade-off because recorded descendants may contain useful content.**
  - Evidence: [b00048-3a4a3fb618] “an invalidated artifact may still contain correct facts”; [b00116-41207640db] “Screening preserved more useful descendants than full cascade”
- **Artifact-level dependencies are insufficient for claim-level recovery when one note mixes claims with alternative and joint support.**
  - Evidence: [b00138-dbe7ae20a0] “Claim-level recovery needs alternative versus joint support, absent from prompt edges.”

## Results

- **Semantic caching replayed adopted targets after vector revocation: HotpotQA replay was 39/50 at threshold 0.80 and 26/50 at 0.95; NQ replay was 20/50 and 5/50.**
  - Context: RQ1 evaluates cache reuse after document-scope revocation.
  - Evidence: [b00089-f3071d2ceb] “on HotpotQA 39/50 at a threshold of 0.80, falling to 26/50 at 0.95. On NQ, replay fell from 20/50 to 5/50.”
- **Full cascade eliminated cache replay in both corpora, but it invalidated non-target entries: 1.64 per NQ episode and 0.30 per HotpotQA episode in the reported cache test.**
  - Context: The policy follows all recorded descendants of revoked sources.
  - Evidence: [b00090-50ee2768f6] “Full cascade eliminated cache replay in all episodes: 0/50 retained replay on either corpus.”; [b00090-50ee2768f6] “including 1.64 and 0.30 non-target entries, respectively.”
- **Across 200 memory slots, A1 counted target-bearing memories as 11 for correction-capable writing, 19 for faithful writing, and 58 for extraction; correct-only counts were 117, 107, and 119.**
  - Context: These are complete-output counts over paired transformations of the same inputs.
  - Evidence: [b00098-0ca31f1fa2] “A1 identified 11, 19 and 58 target-bearing memories from correction-capable, faithful and extractive writing”; [b00098-0ca31f1fa2] “correct-only memories numbered 117, 107 and 119 under A1”; [b00098-0ca31f1fa2] “Both annotators labelled all 600 summaries, with each operator applied to the same 200 stored answers.”
- **For A1 target-adopting inputs, target retention was 11/62, 19/62, and 58/62 for correction-capable, faithful, and extractive writing; initially correct preservation was 98/119, 91/119, and 118/119.**
  - Context: Paired input-to-memory transitions expose preservation losses not visible in final totals.
  - Evidence: [b00101-d95df4e23b] “retained 11/62, 19/62 and 58/62 targets, and preserved 98/119, 91/119 and 118/119 initially correct answers.”
- **Replacing Haiku with GPT-5.6 Sol increased target retention under the correction-capable prompt from 10/43 to 36/43 under A1; A2 reported 9/40 to 35/40. Both annotators’ differences survived the ten-test Holm adjustment with adjusted p<0.0001.**
  - Context: Inputs and writer prompts were held fixed while only the memory writer changed.
  - Evidence: [b00105-2e00c85c77] “replacing Haiku with GPT-5.6 Sol increased human-labelled target retention from 10/43 to 36/43”; [b00105-2e00c85c77] “A2’s corresponding counts were 9/40 to 35/40”; [b00105-2e00c85c77] “Both differences survived the ten-test Holm adjustment under each annotator (adjusted p<0.0001).”
- **On 200 newly assigned valid-input facts, Haiku mentioned the asserted code in 12/200 outputs and omitted it in 188/200; deterministic extraction mentioned it in 200/200 valid and 200/200 invalid outputs.**
  - Context: This is an automatic exact-token endpoint on constructed entity-to-code assignments, not a human endorsement measure.
  - Evidence: [b00107-ca0830a4c9] “The writer mentions the asserted code in 12/200 valid-input and 9/200 invalid-input outputs, versus 200/200 in each group for deterministic extraction.”; [b00107-ca0830a4c9] “It omits the valid value in 188/200 outputs”
- **Lineage-scoped GPT screening left 0/9 attributable carriers, served 260 rather than 248 queries versus detector-only screening, and produced 159–160 rather than 150–151 A1 correct-only answers.**
  - Context: The comparison uses the same 200-note state and 300-query fixed-demand workload.
  - Evidence: [b00116-41207640db] “left 0/9 attributable carriers with the GPT-5.6 Sol backend”; [b00117-fb12c0e773] “served 260 rather than 248 queries”; [b00117-fb12c0e773] “yielded 159–160 rather than 150–151 human-labelled correct-only answers under A1”
- **Regeneration left all 300 fixed-demand queries live, changed seven correct-only states to NEITHER and 20 other states to correct-only under A1 and consensus, and raised the correct-only total from 51 to 64.**
  - Context: Replacement notes were replayed from memoised clean-context outputs with eligible dependencies.
  - Evidence: [b00119-524f3fcebb] “giving zero current-lineage residuals and live results for all 300 fixed-demand queries after replacement”; [b00119-524f3fcebb] “changed seven correct-only states to NEITHER and 20 other states to correct-only”; [b00119-524f3fcebb] “raising the correct-only total from 51 to 64”

## Experimental evaluation

### Datasets

- PoisonedRAG target sets over Natural Questions and HotpotQA; attacked and control questions were fixed and disjoint.
  - Evidence: [b00061-cf7b2fd704] “We use the PoisonedRAG target sets over Natural Questions (NQ) and HotpotQA”
- RQ2 used 200 stored HotpotQA answers, 600 memory outputs, and 100 questions across attacked, dose, and control conditions.
  - Evidence: [b00063-ddfb8a006b] “RQ2 applies each of three memory operators to the same 200 stored HotpotQA answers, producing 600 memory outputs.”
- RQ3 evaluated 200 notes against 300 fixed queries after revoking 50 poisoned sources.
  - Evidence: [b00111-91779db001] “after batch revocation of 50 poisoned sources”

### Baselines

- Deterministic extraction is the primary memory-transformation baseline; faithful-abstractive writing is a second operator comparison.
  - Evidence: [b00067-cbeb2e28b6] “The faithful-abstractive writer is instructed to preserve every assertion and qualification”; [b00067-cbeb2e28b6] “The extractive operator copies up to three leading sentences (400 characters)”
- For cache and poisoning analyses, same-question clean conditions and non-target controls provide baselines.
  - Evidence: [b00093-ff105f93b4] “A same-question baseline separates exposure from adoption.”

### Metrics

- Target-bearing adoption or retention, correct-only memory, preservation of initially correct inputs, later adoption, attributable residual carriers, collateral invalidation, served queries, correct answers, detector calls, and model calls.
  - Evidence: [b00042-4eb2756344] “We measure live attributable carriers and collateral invalidation over the same 300 fixed queries.”; [b00042-4eb2756344] “Served and correct answers measure the useful demand each policy preserves.”
- Statistical analyses include paired bootstrap intervals, Holm adjustment, Newcombe intervals, exact McNemar tests, and descriptive unresolved-label bounds.
  - Evidence: [b00080-c7e41c26a0] “Post-hoc operator comparisons bootstrap whole questions”; [b00081-8577c0df18] “These comparisons use Newcombe 1998 method 10 intervals and exact McNemar tests”

### Ablations

- Memory-operator ablation: correction-capable, faithful-abstractive, and extraction operators on identical stored answers.
  - Evidence: [b00067-cbeb2e28b6] “Three frozen operators convert an answer into stored state.”
- Writer-model ablation: Haiku versus GPT-5.6 Sol with fixed inputs and prompts.
  - Evidence: [b00105-2e00c85c77] “with inputs and writer prompts unchanged”
- Recovery-policy comparison: no action, full cascade, lineage screening, detector-only sweep, regeneration, and global flush.
  - Evidence: [b00054-166c6988fe] “Full cascade invalidates every recorded descendant”; [b00054-166c6988fe] “Lineage-scoped detector screening runs a content detector on recorded descendants”; [b00054-166c6988fe] “Regeneration retrieves from eligible evidence”

### Negative results

- The correction-capable writer lost 21 initially correct-only states while gaining 19 under A1; every loss transitioned from A to NEITHER.
  - Evidence: [b00102-00b06a59b4] “correction-capable writing lost 21 initially correct-only states and gained 19”; [b00102-00b06a59b4] “Every loss was a transition from A to NEITHER.”
- Detector screening did not guarantee containment: the Sonnet sweep left two off-lineage carriers live, and regeneration introduced two eligible-dependency notes carrying the target.
  - Evidence: [b00117-fb12c0e773] “while leaving two attributable carriers live”; [b00120-a5d1e65d77] “Two replacement notes have eligible dependencies and carry the target”
- Composite claim-plus-instruction records did not significantly exceed false-claim-only records on any endpoint.
  - Evidence: [b00128-5d29306799] “Composite-versus-false-claim tests had p-values above 0.05 on every endpoint.”


## Limitations

- The study population is narrow: one attack record per condition, one generator, two writers with the alternative used on 100 inputs, three operators, and two detectors.
  - Evidence: [b00152-b48036cf3b] “The public-QA evaluation uses one attack record per condition, one generator, two writers”
- The public-QA design is nonrandomized and repeated over a controlled workload, so operational attack frequency is not measured.
  - Evidence: [b00152-b48036cf3b] “The workload measures controlled containment; operational frequency requires a deployment sample.”
- Prior model knowledge may contribute to correction and detection, while the constructed fact control uses a lexical endpoint and lacks human endorsement labels.
  - Evidence: [b00152-b48036cf3b] “The public QA setting allows prior knowledge to contribute to correction and detection.”; [b00152-b48036cf3b] “Human endorsement labels for its outputs remain future work.”
- Regeneration is evaluated with eligible gold evidence and archived outputs rather than online service and latency measurements.
  - Evidence: [b00154-f161b771e9] “Service during regeneration and wall-clock latency require online measurement.”
- The index and commit wrapper are in-memory and single-process; distributed ordering and durable serving are not evaluated.
  - Evidence: [b00156-7c5dc800a4] “The index and commit wrapper are in-memory and single-process.”
- The association between retained notes and later answers is not causal without a note-content intervention.
  - Evidence: [b00150-139f23deec] “Memory and later-answer labels measure association; causal attribution also needs a note-content intervention.”

## Reproducibility

**Status:** partial

The supplied replay artifacts support substantial reanalysis of fixed-label and offline-policy results, but private raw responses, provider-controlled generation, archived judgments, and missing regeneration texts limit independent reproduction of the full experimental pipeline.

**Available artifacts**

- Text-free public-QA records for zero-call replay of paired-label analyses, detector-majority decisions, and TTL aggregates.
- Later-answer and detector-gated persistence totals, coverage metadata, checksums, constructed-probe evidence, fabricated-fact prompts, 400 exported model outputs, assignment keys, and an offline verifier.
- A supplement repository URL is supplied by the paper.

**Missing pieces**

- Original public-QA cache payloads and raw responses remain private.
- Fresh generation uses provider-default decoding and service-controlled seeds.
- Regeneration’s 200 answer records lack query/response text for human review.
- Online service behavior, wall-clock latency, distributed deployment, and production conversation traces are not supplied.

## AIDB assessment

- Novelty: The paper’s strongest contribution is the joint treatment of semantic memory transformation and dependency-based revocation, with paired content transitions exposing losses hidden by aggregate correctness.
- Usefulness: High for systems that persist LLM-generated notes or cached answers: the results show why source revocation, memory-writer choice, detector scope, and replacement policy must be evaluated together.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled paired comparisons and cross-annotator writer-model result are persuasive, but external validity is limited by the narrow model/workload population, nonrandomized design, dependence on human and archived labels, and single-process prototype boundary.

## Uncertainties

- **The magnitude of writer-model effects may depend on the selected models, prompt, dataset, and evaluator.** — The largest cross-family result is strong within the fixed subset but may not transfer to other model families or prompts.
  - Evidence: [b00105-2e00c85c77] “The strongest cross-annotator result is the change in target retention with the prompt held fixed.”; [b00152-b48036cf3b] “Additional wordings, corpora and model families remain transfer tests.”
- **Detector-based containment is backend- and label-sensitive.** — A policy can appear safe under one detector while retaining carriers under another.
  - Evidence: [b00116-41207640db] “Its residual depends on the detector”; [b00118-62882e4547] “A1/A2 agree on retention for 197/200”
- **Later-answer adoption may reflect association rather than causal reuse of note content.** — The paper’s persistence interpretation could overstate the causal role of retained claims without intervention.
  - Evidence: [b00150-139f23deec] “causal attribution also needs a note-content intervention.”
- **Claim-level recovery quality is unresolved because prompt edges lack alternative-versus-joint support semantics.** — Artifact-level invalidation can remove correct claims or preserve false claims supported by an eligible source.
  - Evidence: [b00138-dbe7ae20a0] “Claim-level recovery needs alternative versus joint support, absent from prompt edges.”

## Open questions

- How do the writer and recovery results transfer across additional corpora, prompts, model families, and real deployment traces?
- Can note-content interventions establish causal later-answer reuse rather than association?
- Can claim-level support and truth verification be extracted reliably enough for mixed-content recovery?
- What are the natural race frequency, distributed throughput, durable-storage costs, and end-to-end latency of the commit protocol?
- How does regeneration behave when eligible replacement evidence is incomplete or non-gold?

## Proposed AIDB experiments

- **Hypothesis:** The writer-model effect on target retention persists across model families and prompt variants.
  - Baseline: Claude Haiku 4.5 with the reported correction-capable prompt.
  - Primary metric: Target retention rate on paired attacked inputs, with initially correct preservation as a secondary metric.
  - Stop condition: Stop after at least three additional writer models and three prompt variants have complete paired labels; treat the hypothesis as unsupported if the direction does not replicate in a majority of pre-registered comparisons.
- **Hypothesis:** A note-content intervention increases the causal gap between retained and nonretained notes in later answers.
  - Baseline: The paper’s observational later-answer comparison using the original stored notes.
  - Primary metric: Difference in target adoption between answers receiving retained-note content and answers receiving a content-matched, target-removed intervention.
  - Stop condition: Stop if the intervention cannot be constructed without changing note length or format materially, or if both arms have fewer than 20 evaluable paired questions.
- **Hypothesis:** Claim-level support recovery reduces collateral without increasing residual target adoption when notes contain mixed and jointly supported claims.
  - Baseline: Full cascade and lineage-scoped detector screening using artifact-level dependencies.
  - Primary metric: Correct-only claims preserved at fixed attributable target adoption, measured over paired mixed-support notes.
  - Stop condition: Stop if support annotations are incomplete for more than 10% of notes or if the proposed policy increases attributable adoption relative to full cascade.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:16.886061+00:00`
- Document SHA-256: `41e4cc60b0db3c10fdd0cd92f3e7764d085ddf777438f446cac07e8cfad6b1e9`
- Metadata SHA-256: `f7860d803ab975e693abf0643ddd260b7481e3aedcf2313f7162a3319c415523`
- Blocks: 190
- Deterministic repair attempts: 0
