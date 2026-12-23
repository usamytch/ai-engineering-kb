# Learning What to Remember: Dedicated Memory Writers for Long-Term AI Agents

## Executive summary

The report proposes dedicated memory-writing models that convert interaction history into traceable five-field memories. Its main controlled comparison fixes the retrieval, answer, and judge components, isolating writer differences within a common harness. Quality Writer reaches the highest private-benchmark overall score, while Efficient Writer trades offline QA for substantially lower serialized storage. Quality Writer leads six of eight public benchmarks and Efficient Writer leads Travel and Shop. The evidence is promising but bounded: the benchmark is private, model weights and engineering components are unreleased, conclusions are system-level, and the add-only writer does not handle updates, conflicts, deduplication, or deletion. The single-model quality/efficiency unification is offline evidence rather than deployment validation.

## Problem

**Statement.** The paper studies how to train a dedicated memory writer that selects, structures, and traces information from long-running interactions while providing controllable quality-efficiency operating points under fixed downstream evaluation.

**Why it matters.** Memory writing determines what later retrieval and answering can use; indiscriminate retention increases storage and input cost, while omission makes information unrecoverable downstream.

**Scope.** The work covers a Qwen3.5-9B writer family, a five-field add-only protocol, multi-route supervised data construction, sequential SFT and GRPO training, a private development benchmark, eight public benchmarks, and offline quality-efficiency unification.

## Method

MemoraX W1 uses full-parameter supervised fine-tuning to establish structured writing, followed by two sequential GRPO phases with a shared reward combining downstream QA and a relative output-length penalty. Quality Writer emphasizes QA; Efficient Writer continues from it with stronger length control. Evaluation uses a common Add/Search harness and fixed downstream answer and judge models.

### Key components

- A unified five-field memory record containing bucket_type, subject_key, predicate_key, text, and source_ids.
- A content-driven multi-route corpus spanning finance, healthcare, companion interactions, office tasks, fiction, dialogues, documents, and narratives.
- History-aware context windows with source standardization, screening, segmentation, structured targets, empty targets, and quality checks.
- Full-parameter SFT followed by quality-oriented and efficiency-oriented GRPO phases.
- A controlled end-to-end pipeline: memory writing, evidence retrieval, answer generation, and judging.
- Directional DPO followed by dual-teacher offline distillation for prompt-based switching between Quality and Efficient modes.

### Assumptions

- Downstream QA, answer-model judgments, and output length are useful proxies for memory-writing utility and cost.
- Holding the retriever, answer model, judge, data splits, and task checkpoints fixed makes within-harness differences primarily attributable to the writer.
- The private benchmark is suitable for development and model selection, while public evaluation after selection provides external evidence.
- The reported offline and end-to-end metrics are interpreted within each benchmark; heterogeneous benchmark scores are not aggregated.

## Main claims

- **The paper frames memory writing as structured selection and representation for future retrieval, rather than simple summarization or reformatting.**
  - Evidence: [b00120-46859f1a4e] “Therefore, memory writing requires information selection and structured representation under a long-horizon downstream objective, rather than simple text compression or reformatting.”
- **The method uses a five-field protocol to encode semantic category, subject, relation, factual text, and provenance.**
  - Evidence: [b00147-6c8f647f08] “therefore organizes each memory with five fields: bucket\_type , subject\_key , predicate\_key , text , and source\_ids .”; [b00148-cc63bcac77] “source\_ids : Links the memory to its original evidence for traceability and verification.”
- **The training procedure is sequential: SFT establishes structured writing, Quality Writer is trained with a QA-emphasized GRPO phase, and Efficient Writer continues with stronger length emphasis.**
  - Evidence: [b00123-924558f1b5] “The quality-oriented Quality Writer ( ) is initialized from the resulting SFT checkpoint and trained using Group Relative Policy Optimization (GRPO).”; [b00123-924558f1b5] “The efficiency-oriented Efficient Writer ( ) is then initialized from the Quality Writer checkpoint and further trained using GRPO.”; [b00175-fd7c82645e] “In quality-oriented RL, the length penalty is relaxed so optimization prioritizes improving downstream QA utility”; [b00175-fd7c82645e] “in efficiency-oriented RL, the length penalty is strengthened to encourage concise memories”
- **The evaluation design fixes downstream components and uses a shared writing and retrieval configuration for the internal writer comparison.**
  - Evidence: [b00079-48b78ec723] “All writers evaluated on , including the , the Quality Writer, the Efficient Writer, and the base model, share the same segmentation budget, writing protocol, transactional writes, and Search configuration”; [b00082-1d24c72a62] “within , fixing the Add and Search pipeline described in Section isolates differences among the , Quality Writer, Efficient Writer, and the base model to the writer itself.”
- **The paper presents quality-efficiency unification as a separate offline exploration, not as part of the main two-model end-to-end result.**
  - Evidence: [b00125-3b44ee0ac4] “We report these findings as internal offline exploration, separately from the main two-model training and end-to-end evaluation results.”

## Results

- **On the three internal monitoring sets, Efficient Writer uses 47.9% of Quality Writer's pooled storage, saving 52.1% of total storage, while average offline QA is 89.36 versus 92.49 for Quality Writer, a 3.13-point decrease.**
  - Context: This is the principal measured quality-cost trade-off in the fixed-set offline evaluation.
  - Evidence: [b00183-5948c89bbf] “Efficient Writer then reduces pooled storage across all chunks to 47.9\% of the Quality Writer baseline, saving 52.1\% of total storage while three-set QA declines by only 3.13 points”; [b00185-b58569b144] “Quality Writer (RL) & 91.37 / 100.0\% & 94.78 / 100.0\% & 91.31 / 100.0\% & 92.49 & 100.0\%”; [b00185-b58569b144] “Efficient Writer & 89.01 / 49.3\% & 89.43 / 44.7\% & 89.64 / 49.0\% & 89.36 & 47.9\% ( -52.1\% )”
- **On the private benchmark, Quality Writer scores 75.54 overall and Efficient Writer scores 71.78; both exceed the untrained base model and the external systems reported in the table.**
  - Context: The private benchmark is explicitly a development benchmark, so this result supports model selection rather than an unbiased final test.
  - Evidence: [b00094-2e139fc245] “Quality Writer and Efficient Writer obtain overall scores of 75.54 and 71.78, respectively, exceeding all other evaluated systems”; [b00094-2e139fc245] “Both variants improve over the base model by 19.00 and 15.24 points, respectively”; [b00065-3af6b87df8] “is a private development benchmark used for model development and selection.”
- **Quality Writer leads six of eight public benchmarks, while Efficient Writer leads Travel and Shop.**
  - Context: The public comparison uses each benchmark's own primary metric and does not combine the heterogeneous scores into a single aggregate.
  - Evidence: [b00099-834b4ddf6c] “Across these benchmarks, the highest score in each is achieved by either our Quality or Efficient model: Quality Writer leads on six, while Efficient Writer leads on Travel and Shop.”; [b00084-84f339dab6] “For the public benchmarks, rather than computing a single cross-benchmark aggregate score, we report each benchmark's corresponding metric separately”
- **The 0.8B writer preliminary experiment improves its base model's overall score by 22.87 points and reaches approximately 90.4% of the 9B Quality Writer's overall score.**
  - Context: This is a scaling-down result, but the supplied material gives no detailed setup or full comparative table for it.
  - Evidence: [b00105-cd34637f53] “the 0.8B writer achieves a 22.87-point improvement in overall score over its base model.”; [b00105-cd34637f53] “it achieves approximately 90.4\% of the overall score of the 9B Quality Writer.”
- **The unified model's held-out offline evaluation keeps both modes within 2% of their teachers' lengths, and 98.0% of chunks with valid outputs in both modes have a shorter Efficient output.**
  - Context: This supports feasibility of prompt-controlled switching, but it remains an offline held-out result against frozen teachers.
  - Evidence: [b00117-fd5119ac2a] “with both modes within 2\% of their teachers' lengths.”; [b00117-fd5119ac2a] “98.0\% of chunks with valid outputs in both modes have a strictly shorter Efficient output.”

## Experimental evaluation

### Datasets

- Private development benchmark: 31 sources, seven capability families, and 25 primary subcategories.
  - Evidence: [b00066-c0bc80ea6f] “comprises seven primary capability families and 25 primary subcategories”; [b00124-2feb38aa19] “a private development benchmark covering 31 sources and 7 capability families”
- Public benchmarks: LoCoMo, LoCoMo-Refined, PersonaMem-32K, PersonaMem-v2-32K, ScriptMem, BEAM-1M, Travel, and Shop.
  - Evidence: [b00068-374a64c9d9] “The public benchmarks cover long-term conversational memory (LoCoMo locomo_2024 , LoCoMo-Refined locomo_refined_2026 ), persona memory (PersonaMem-32K personamem_2025 , PersonaMem-v2-32K personamem_v2_2025 ), scenario and agent tasks (ScriptMem scriptmem_2026 , Travel, and Shop memoryarena_2026 ), and ultra-long context (BEAM-1M beam_2026 ).”
- Public testing specifications include 1,986 LoCoMo questions, 1,382 LoCoMo-Refined questions, 589 PersonaMem-32K questions, 5,000 PersonaMem-v2-32K questions, 457 ScriptMem questions, 700 BEAM-1M questions, 270 Travel tasks, and 150 Shop tasks.
  - Evidence: [b00023-67397ba3bc] “LoCoMo Original & All 10 conversations and all questions & 1,986 questions”; [b00023-67397ba3bc] “LoCoMo-Refined & All questions in the full public release & 1,382 questions”; [b00023-67397ba3bc] “PersonaMem-v2-32K & All questions in the 32K version & 5,000 questions”; [b00023-67397ba3bc] “BEAM-1M & Full 1M split of BEAM & 35 conversations; 700 questions”; [b00023-67397ba3bc] “Travel & Full Group Travel Planning set in MemoryArena & 270 tasks”; [b00023-67397ba3bc] “Shop & Full Bundled Web Shopping set in MemoryArena & 150 tasks”
- Offline RL monitoring uses three disjoint internal sets totaling 298 chunks and 600 questions.
  - Evidence: [b00170-72266f60f4] “three disjoint 200-question internal monitoring sets totaling 298 chunks and 600 questions”

### Baselines

- Within the fixed harness: the SFT checkpoint, the untrained base model, Quality Writer, and Efficient Writer.
  - Evidence: [b00070-788e80c2f7] “we evaluate three model variants---the obtained by supervised fine-tuning, the quality-oriented Quality Writer, and the efficiency-oriented Efficient Writer---and include the untrained base model”
- External systems: Hy-Memory, MemOS, EverMemOS, Supermemory, Mem0, and OpenBear AI.
  - Evidence: [b00071-e80731675a] “The compared external baselines include Hy-Memory hymemory_2026 , MemOS memos_2025 , EverMemOS evermemos_2026 , Supermemory supermemory_2026 , Mem0 mem0_2025 , and OpenBear AI openbear_2026 .”
- For unification, Quality Writer and Efficient Writer are frozen teachers.
  - Evidence: [b00110-0cb6623727] “Quality Writer is the Quality teacher, and Efficient Writer is the Efficient teacher.”

### Metrics

- Private benchmark: question-weighted overall and seven capability-family scores on a 0--100 scale.
  - Evidence: [b00088-309f4139da] “Scores are question-weighted and reported on a 0--100 scale.”
- Public metrics are benchmark-specific: LoCoMo official overall score, LoCoMo-Refined question-level accuracy, exact-match accuracy for PersonaMem-32K, PersonaMem-v2-32K, and ScriptMem, BEAM-1M mean LLM-judge score, and MemoryArena sPS or PS.
  - Evidence: [b00084-84f339dab6] “LoCoMo-Refined reports question-level accuracy judged by an LLM judge; PersonaMem-32K, PersonaMem-v2-32K, and ScriptMem all report exact-match accuracy”; [b00084-84f339dab6] “BEAM-1M reports the mean LLM-judge score in nugget evaluation; and MemoryArena Travel and Shop report soft Progress Score (sPS) and Task Progress Score (PS), respectively.”
- Offline quality-efficiency metrics are three-set equal-weighted QA and relative pooled serialized memory storage.
  - Evidence: [b00184-b1c76130ab] “Avg QA averages equally across the three sets, and Rel.\ Storage sums valid serialized memory tokens across all 298 chunks”

### Ablations

- —

### Negative results

- Prompting Quality Writer with a mode instruction barely changes output length; prompting alone therefore fails to control output length.
  - Evidence: [b00114-985be74dad] “Appending a mode instruction to Quality Writer without further training barely changes output length on the diagnostic split. Prompting alone therefore cannot control output length.”
- Efficient Writer sacrifices offline QA relative to Quality Writer while reducing storage.
  - Evidence: [b00183-5948c89bbf] “saving 52.1\% of total storage while three-set QA declines by only 3.13 points”
- Efficient Writer is substantially lower than Quality Writer on some capabilities and public tasks.
  - Evidence: [b00096-76bca21204] “scores 5.19 and 6.85 points lower than Quality Writer in Multi-hop Reasoning and Temporal Sequence”; [b00103-19efd3f35e] “Efficient Writer scores 9.62 points lower than Quality Writer on ScriptMem”
- Writer-only optimization yields smaller marginal gains on BEAM-1M and Shop because the base model already approaches or exceeds external baselines there.
  - Evidence: [b00103-19efd3f35e] “Because the base model already approaches or exceeds external baselines on BEAM-1M and Shop, optimizing the writer alone yields smaller marginal gains on these tasks.”


## Limitations

- The writer is add-only and does not read existing memories or directly perform deduplication, conflict resolution, version updates, or deletion.
  - Evidence: [b00132-98c1786c1f] “It does not directly read existing memories or perform deduplication, conflict resolution, version updates, or deletion.”
- Annotation errors and domain or protocol shift may reduce generalization.
  - Evidence: [b00134-83a3d779dd] “Sampled reviews cannot rule out these errors.”; [b00134-83a3d779dd] “Coverage of the current domains, material forms, and task instructions does not guarantee consistent effectiveness in unseen domains or under different writing protocols.”
- Fixed downstream components make the comparisons controlled but limit the scope of conclusions; the scores remain system-level measurements.
  - Evidence: [b00136-09cf684243] “the resulting scores remain system-level measurements of writing, retrieval, answering, and judging rather than isolated measurements of writer-generated text.”; [b00136-09cf684243] “Differences between models may change when retrieval strategies, answer models, or scoring models are replaced.”
- The two-model deployment requires additional weight management and request routing.
  - Evidence: [b00138-6c5598458d] “two independent checkpoints require additional weight management and request routing in real services.”
- The private benchmark is used for model development and selection, and public evaluation occurs afterward, creating a model-selection scope concern.
  - Evidence: [b00065-3af6b87df8] “Its scores should be interpreted as development-benchmark results. Public-benchmark evaluation is conducted after model selection.”

## Reproducibility

**Status:** weak

The report documents the conceptual pipeline, schemas, benchmark composition, and several aggregate results, but independent reproduction is not currently practical from the supplied material because core models, private data, framework code, and engineering components are unavailable.

**Available artifacts**

- Technical report with described methods and evaluation protocols
- Public benchmark testing specification
- Illustrative memory-record examples
- Project, GitHub, and Hugging Face destinations named in the report

**Missing pieces**

- Model weights are not released.
- The MemoraX-MemBench private benchmark is not available in the supplied material.
- The EvalFramework and related engineering components are not released.
- Training data, annotation details, reward coefficients, and complete implementation configurations are not supplied.
- The unified model's detailed held-out QA values are not supplied.

## AIDB assessment

- Novelty: The strongest contribution is the explicit separation of a dedicated structured memory writer from the rest of the memory system, combined with sequential QA-oriented and length-oriented RL checkpoints and an offline prompt-controlled unification study.
- Usefulness: Potentially high for systems that need controllable memory cost and traceable records. The fixed downstream evaluation and explicit storage-quality trade-off are useful for deployment-oriented decision making, but usefulness outside the reported harness remains unverified.
- Confidence: medium
- Recommended action: watch
- Rationale: The paper reports coherent controlled comparisons, public-benchmark transfer, and a measurable storage-quality trade-off. Confidence is limited by unreleased artifacts, private development data, system-level metrics, post-selection public evaluation, and incomplete evidence for deployment robustness.

## Uncertainties

- **How much of the reported gain comes from the writer versus the fixed retrieval, answer, and judge configuration?** — The system-level score includes writing, retrieval, answering, and judging, and may change under replacement downstream components.
  - Evidence: [b00136-09cf684243] “the resulting scores remain system-level measurements of writing, retrieval, answering, and judging rather than isolated measurements of writer-generated text.”
- **Whether the storage-quality trade-off generalizes to real serving costs and diverse request distributions.** — The main efficiency evidence is offline serialized-token storage, while deployment cost, latency, stability, and complete-pipeline behavior remain future work.
  - Evidence: [b00138-6c5598458d] “while evaluating their effectiveness, cost, stability, and suitability for different deployment requirements through the complete retrieval pipeline.”
- **Whether annotation quality and coverage are sufficient for unseen domains, languages, and protocol changes.** — The paper explicitly states that sampled audits cannot rule out annotation errors and that current coverage does not guarantee effectiveness under distribution or protocol shift.
  - Evidence: [b00134-83a3d779dd] “Sampled reviews cannot rule out these errors.”; [b00134-83a3d779dd] “Further data work should expand coverage of real interactions and low-resource scenarios”
- **Whether the single-model unification reproduces both teachers on end-to-end tasks rather than only offline chunk-level evaluation.** — The unification study is explicitly separated from the main end-to-end evaluation and reports offline held-out evidence.
  - Evidence: [b00125-3b44ee0ac4] “We report these findings as internal offline exploration, separately from the main two-model training and end-to-end evaluation results.”

## Open questions

- How do Quality Writer and Efficient Writer compare under alternative retrievers, answer models, judges, and real serving constraints?
- Does a writer with explicit update, conflict-resolution, deduplication, and deletion interfaces outperform the current add-only protocol on evolving memory states?
- How robust are the models on unseen domains, languages, and writing protocols?
- Can the unified model match both teachers on public and end-to-end benchmarks while preserving the storage reduction?
- What are the latency, monetary cost, failure-rate, and privacy effects of local, cloud, and hybrid deployment?

## Proposed AIDB experiments

- **Hypothesis:** The reported writer ranking and Quality-Efficient trade-off will persist when downstream components change.
  - Baseline: Quality Writer and Efficient Writer under the reported fixed answer model, judge model, retriever, and harness.
  - Primary metric: Per-benchmark end-to-end primary metric, with relative serialized memory tokens and latency reported alongside it.
  - Stop condition: Stop if the preferred writer changes on at least one capability family or if the storage reduction disappears under any pre-registered downstream configuration.
- **Hypothesis:** Adding explicit memory-state operations will improve long-horizon utility over the current add-only writer.
  - Baseline: Current add-only Quality Writer and Efficient Writer.
  - Primary metric: End-to-end QA score on evolving conversations plus rates of duplicate, stale, contradictory, and deleted records.
  - Stop condition: Stop if lifecycle-aware writing does not improve QA or reduces factual consistency on a held-out state-change set.
- **Hypothesis:** Directional DPO plus dual-teacher distillation can reproduce both operating points in end-to-end evaluation, not only offline chunk scoring.
  - Baseline: Two separate Quality Writer and Efficient Writer checkpoints, plus prompting-only Quality Writer.
  - Primary metric: Teacher-relative QA, relative serialized storage, and mode-switch accuracy on held-out end-to-end tasks.
  - Stop condition: Stop if either unified mode exceeds a pre-registered teacher-relative QA tolerance or fails to achieve a pre-registered storage reduction.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:47.067231+00:00`
- Document SHA-256: `8f740f16246eed32f7dacfc78f15636fe74440623b36e59c030f3ea6a015feaa`
- Metadata SHA-256: `6ba1a6e9362a5ba76cad128556e310f62ea4fe0772f0e274e5d61315e0e5fc8f`
- Blocks: 205
- Deterministic repair attempts: 0
