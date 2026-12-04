# Mem-$\infty$: Test-time Evolving Memory Embedding Models

## Executive summary

Mem-$\infty$ makes an embedding generator evolve at test time through a learned writer, associative state, and low-rank parameter coupling. The paper reports strong retrieval and QA results: 95.0% LoCoMo accuracy with naive RAG, 77.0% on BEAM-1M with agentic RAG, and 87.80% HaluMem-Medium correctness when Mem-$\infty$-1B reranks EverOS. Controlled ablations attribute gains to replay, answer-driven RL, learned coupling, and history-dependent state evolution. The central evidence is promising but largely benchmark-based, with several comparisons using different answer models and evaluation protocols.

## Problem

**Statement.** The paper addresses long-term agent memory when incoming experience must remain retrievable across sessions, tasks, changing information, and multiple future questions. It criticizes systems that rely on elaborate hand-designed external memory workflows and proposes learning memory formation and question-specific recall inside an evolving embedding generator. Evidence: [b00003-271a142af5] "Existing memory harnesses entrust memory formation, revision, retention, and recall to elaborate, hand-designed external scaffolds."

**Why it matters.** The problem matters because agent usefulness depends on preserving user preferences, accumulated knowledge, prior decisions, and lessons from experience. The paper frames memory as an operational foundation for personal assistance, deep research, and long-horizon work. Evidence: [b00008-7d73b2aaf7] "An agent’s usefulness depends on carrying forward user preferences, accumulated knowledge, prior decisions, and lessons from experience."

**Scope.** The paper primarily evaluates factual memory and retrieval-oriented downstream QA. It covers long-context retrieval and reasoning benchmarks, personal memory benchmarks, harness integration, efficiency, ablations, writer sensitivity, mechanism analysis, and case studies. Evidence: [b00025-2f28ceae6d] "We primarily evaluate Mem-∞ on factual memory scenarios."

## Method

Mem-$\infty$ maintains a history-specific associative state updated by a learned writer. That state modulates selected generator attention projections through low-rank coupling. At query time, the evolved generator emits a normalized recall cue, which is matched against precomputed evidence embeddings. Offline training combines evidence supervision with replay and embedding-space reinforcement learning from answer correctness. Evidence: [b00034-b254d40fcf] "Memory formation turns incoming contexts into a persistent associative state that modulates the generator’s attention projections." Evidence: [b00034-b254d40fcf] "Offline learning trains the updater and parameter coupling through evidence supervision with replay and reinforcement learning from answer correctness."

### Key components

- A learned writer produces keys, values, and gates for a gated delta update of the associative state. Evidence: [b00044-84cafad0b6] "the writer produces (𝒌t,𝒗t,αt,βt)=𝐅ϕ(𝐡t)"
- Low-rank coupling changes selected attention projections as 𝐖t(j)=𝐖0(j)+𝐀(j)𝐒t𝐁(j), while backbone weights remain frozen. Evidence: [b00049-3591773105] "We apply this coupling to selected attention query and value projections"
- The evolved generator creates query-specific recall cues and retrieves top-k records against fixed evidence embeddings. Evidence: [b00039-09e1ab7e41] "The retrieved set 𝐑t,q supplies evidence for answer generation."
- Training uses new-event evidence supervision, replay of earlier questions, and answer-driven embedding-space RL. Evidence: [b00057-d0b31801ba] "We train with ℓsup(ω)=ℓnew(ω)+ℓreplay(ω)" Evidence: [b00064-19f7528211] "ℓdown combines the downstream policy loss with evidence supervision."
- The reported models are Mem-$\infty$-1B and Mem-$\infty$-4B, with approximately 1.59M and 2.51M trainable parameters respectively while freezing the backbones. Evidence: [b00050-66b37fb30e] "with approximately 1.59M and 2.51M trainable parameters, respectively, while freezing the backbones."

### Assumptions

- The evidence archive uses fixed, precomputed evidence embeddings during state evolution and retrieval. Evidence: [b00053-a1e4905052] "the foundation parameters θ0 and existing evidence embeddings remain fixed."
- The downstream RL reward is binary answer correctness from a frozen reader-judge pipeline. Evidence: [b00080-e8c7210f67] "Binary answer-correctness rewards come from a frozen reader–judge pipeline."
- The reported efficiency comparison assumes the stated answer model, judge model, retrieval budgets, and hardware conditions for each configuration. Evidence: [b00103-b1551d8077] "We report average context and query encoding time (s), peak GPU memory (GB), and each model’s best LongMemEval-S accuracy (%) with its retrieval budget k."

## Main claims

- **The paper’s main conceptual contribution is to treat memory as test-time evolution of an embedding generator, combining learned memory organization with question-specific recall.**
  - Evidence: [b00017-029e123bd1] “We formulate memory as the learned, test-time evolution of an embedding generator, bringing memory formation and question-specific recall into a common, end-to-end trainable process.”
- **Mem-$\infty$ stores experience in an associative state that modifies generator parameters through learned low-rank coupling, rather than only storing external records.**
  - Evidence: [b00014-86c80f818e] “a learned writer 𝐅ϕ accumulates incoming contexts into a compact associative state 𝐒t, which modulates the generator’s attention projections through learned low-rank parameter coupling.”
- **The training design explicitly couples recall supervision with downstream answer utility.**
  - Evidence: [b00055-f1003c191f] “We introduce two complementary optimization signals: (i) evidence supervision, which teaches recall cues to reach relevant records as the memory evolves, and (ii) downstream utility, which teaches those cues to support successful task outcomes.”
- **The paper claims that replay and answer-driven RL provide complementary benefits.**
  - Evidence: [b00123-5c63cfcfb1] “Adding replay raises LoCoMo N@10 from 68.67% to 72.07% and R@10 from 83.25% to 85.36%, while MEME Overall increases from 43.28% to 45.50%.”; [b00123-5c63cfcfb1] “Adding RL then raises LoCoMo accuracy from 91.79% to 94.25% (+2.46 points) and MEME Overall from 45.50% to 46.29% (+0.79 points).”
- **The paper argues that history-dependent state evolution, not only learned coupling, is responsible for additional retrieval gains.**
  - Evidence: [b00125-43d72d36ba] “With a fixed state, the learned coupling improves N@10 on LoCoMo by 3.4 and 4.0 points for Mem-∞-1B and Mem-∞-4B, respectively”; [b00125-43d72d36ba] “Updating the state from the current history adds a further 7.4 and 2.5 points on LoCoMo”

## Results

- **On the six-benchmark retrieval evaluation, Mem-$\infty$-1B reports 76.4 R@10 and 62.0 N@10 overall, while Mem-$\infty$-4B reports 79.1 R@10 and 64.2 N@10 overall. The paper states that Mem-$\infty$-1B exceeds the original Nemotron reference by 1.8 and 2.1 points.**
  - Context: Controlled retrieval comparison using the top-10 cutoff and macro-averaging across six benchmarks.
  - Evidence: [b00082-d4ee80374b] “Mem-∞-1B 1B R@10 84.8 91.2 65.2 78.6 42.9 95.6 76.4”; [b00082-d4ee80374b] “Mem-∞-4B 4B R@10 85.6 93.4 70.2 75.8 58.4 90.9 79.1”; [b00082-d4ee80374b] “Mem-∞-1B 1B N@10 71.0 71.8 52.6 55.8 38.4 82.1 62.0”; [b00082-d4ee80374b] “Mem-∞-4B 4B N@10 71.5 76.7 59.1 54.0 50.9 72.8 64.2”; [b00086-1fa7c52e48] “Mem-∞-1B reaches 76.4 R@10 and 62.0 N@10, exceeding the original Nemotron by 1.8 and 2.1 points.”
- **Under the controlled LoCoMo QA protocol, Mem-$\infty$-1B and Mem-$\infty$-4B achieve 86.2% and 87.9% overall accuracy with naive RAG. These exceed the listed EvoEmbedding-4B result of 74.3 by 11.9 and 13.6 points.**
  - Context: All methods use Qwen3-30B-A3B for answering and GPT-4o-mini for judging; naive RAG supplies the top-8 retrieved segments.
  - Evidence: [b00088-3affbce840] “EvoEmbedding-4B 86.6 71.6 49.8 56.3 74.3”; [b00088-3affbce840] “Mem-∞-1B (Ours) 93.1 83.3 77.6 63.5 86.2”; [b00088-3affbce840] “Mem-∞-4B (Ours) 94.1 82.6 82.2 68.8 87.9”; [b00092-924c211d65] “Mem-∞-1B and Mem-∞-4B reach 86.2% and 87.9% overall accuracy, improving over EvoEmbedding-4B by 11.9 and 13.6 points.”
- **On high-performance LoCoMo evaluation with DeepSeek-V4.1-Flash and naive RAG, Mem-$\infty$-1B reaches 94.9% and Mem-$\infty$-4B reaches 95.0%, compared with Zep’s reported 94.7%.**
  - Context: This comparison retains source-specific answer models, judges, and evaluation protocols, so it is not the same controlled protocol as the previous result.
  - Evidence: [b00110-6ff6b5d880] “Zep (Zep Software, Inc., 2026) GPT-5.4 – – – – 94.7”; [b00110-6ff6b5d880] “Mem-∞-1B DeepSeek-V4.1-Flash 96.7 95.7 94.4 78.1 94.9”; [b00110-6ff6b5d880] “Mem-∞-4B DeepSeek-V4.1-Flash 96.7 95.0 95.6 78.1 95.0”; [b00112-9010fc68bf] “With naive RAG and DeepSeek-V4.1-Flash, Mem-∞-1B and Mem-∞-4B reach 94.9% and 95.0% LoCoMo accuracy, exceeding Zep’s reported 94.7%”
- **On BEAM-1M, Mem-$\infty$-4B reports 76.0% with naive RAG and 77.0% with agentic RAG; the cited Hindsight result is 73.9%. At 10M, Mem-$\infty$-4B agentic retrieval reports 61.2%, versus 59.4% for its naive configuration.**
  - Context: The supplied table reports configurations across 100K, 500K, 1M, and 10M history lengths.
  - Evidence: [b00114-3ab0ed591c] “Hindsight (Vectorize, n.d.) single-query Gemini 3.1-Pro-Preview Gemini-2.5-Flash 73.4 71.1 73.9 64.1”; [b00114-3ab0ed591c] “Mem-∞-4B (Naive RAG) - DeepSeek-V4-Flash GPT-4o-Mini 73.5 74.9 76.0 59.4”; [b00114-3ab0ed591c] “Mem-∞-4B (Agentic RAG) - DeepSeek-V4-Flash GPT-4o-Mini 77.4 74.9 77.0 61.2”; [b00112-9010fc68bf] “On BEAM-1M, Mem-∞-4B reaches 76.0% with naive RAG and 77.0% with agentic RAG, compared with Hindsight’s 73.9%; at 10M, agentic retrieval raises its score from 59.4% to 61.2%”
- **Integrating Mem-$\infty$-1B with EverOS raises HaluMem-Medium correctness from 81.31% for naive RAG to 87.80%, while hallucination decreases from 16.33% to 6.78%.**
  - Context: The paper evaluates reranking within EverOS under the table’s reported DeepSeek-V4-Flash, GPT-4o-Mini configuration.
  - Evidence: [b00116-4724b57a4e] “Mem-∞-1B (Naive RAG) DeepSeek-V4-Flash GPT-4o-Mini 81.31 16.33 2.37”; [b00116-4724b57a4e] “Mem-∞-1B + EverOS DeepSeek-V4-Flash GPT-4o-Mini 87.80 6.78 5.42”; [b00118-ab7c07e025] “Combining Mem-∞-1B with EverOS raises correctness to 87.80%, a further 6.49-point gain, while reducing hallucination from 16.33% to 6.78%.”

## Experimental evaluation

### Datasets

- Retrieval benchmarks: LoCoMo, LongMemEval-S, REALTALK, QASPER, PeerQA, and CovidQA are used for the main six-benchmark retrieval macro-average.
  - Evidence: [b00069-e624bef707] “Long-context retrieval and reasoning, comprising QASPER (Dasigi et al., 2021), PeerQA (Baumgärtner et al., 2025), CovidQA (Möller et al., 2020)”; [b00081-943d1cd9ed] “Overall is the macro-average across the six benchmarks.”
- Personal-memory and long-history evaluation includes LoCoMo, LongMemEval-S/M, HaluMem, MEME, SubtleMemory, DynamicMem, BEAM, and MemoryAgentBench.
  - Evidence: [b00069-e624bef707] “Personal memory benchmarks, comprising LoCoMo (Maharana et al., 2024), LongMemEval-S/M (Wu et al., 2025), REALTALK (Lee et al., 2025), HaluMem (Chen et al., 2026), MEME (Jung et al., 2026), SubtleMemory (Wang et al., 2026e), and DynamicMem (Xie et al., 2026).”; [b00093-0f510177f0] “MemoryAgentBench uses 2,071 questions from 14 sources”
- Training data include MedMemoryBench, MemArena, Dyna-bAbI, StreamingQA, HotpotQA, RULER, and additional synthesized data.
  - Evidence: [b00079-3f536b03af] “Our training data come from MedMemoryBench (Wang et al., 2026f), MemArena (Zhang and Ma, 2026), Dyna-bAbI (Tamari et al., 2022), StreamingQA (Liška et al., 2022), HotpotQA (Yang et al., 2018), and RULER (Hsieh et al., 2024), along with additional data that we synthesize.”

### Baselines

- Embedding baselines include Jina-v5-text-small, Multilingual-e5-large, BGE-M3, KaLM-Embedding-Gemma3, Qwen3-Embedding, Nemotron-3-Embed-1B, WeMM-Embedding-4B, EvoEmbedding, and Raw-RAG.
  - Evidence: [b00073-ba09846dd7] “retrieval embedding models and pipelines: All-MiniLM-L6-v2”
- Memory-harness baselines include Mem0, A-MEM, MemoryOS, LightMem, EverOS/EverMemOS, MemOS, Hindsight, Zep/Graphiti, Supermemory, Memobase, MemU, MemMachine, Memora, SimpleMem, EMem, RecMem, Nemori, and MOSAIC.
  - Evidence: [b00073-ba09846dd7] “memory harnesses, including Mem0 (Chhikara et al., 2025), A-MEM (Xu et al., 2025), MemoryOS (Kang et al., 2025a), LightMem (Fang et al., 2026a), EverOS/EverMemOS (Hu et al., 2026a)”
- High-performance comparisons cite Zep, Hindsight, and other reported systems under their original answer models, judges, and protocols.
  - Evidence: [b00108-56fd5845f8] “we now compare against memory systems’ strongest reported results, retaining their original answer models, judges, and evaluation protocols.”

### Metrics

- Retrieval metrics are Recall@10 and normalized discounted cumulative gain at rank 10, reported as percentages with a macro-average across six main retrieval benchmarks.
  - Evidence: [b00071-4cf9452e1e] “We report Recall@10 (R@10) and normalized discounted cumulative gain at rank 10 (N@10), expressed as percentages, with a macro-average across the six main retrieval benchmarks.”
- QA metrics are category-wise and overall accuracy; HaluMem additionally reports correctness, hallucination, and omission.
  - Evidence: [b00071-4cf9452e1e] “Question-answering results report category-wise and overall accuracy.”; [b00115-0f4b2329a7] “C, H, and O denote correctness, hallucination, and omission (%)”
- Efficiency metrics separate context encoding time, query encoding time, peak GPU memory, state-update cost, and retrieval budget.
  - Evidence: [b00071-4cf9452e1e] “Efficiency measurements separate context and query encoding time, peak GPU memory, and the retrieval budget associated with the best answer accuracy.”

### Ablations

- Training-loss ablation compares new-question supervision, replay, and replay plus answer-driven RL.
  - Evidence: [b00120-d742634d1b] “ℓnew 65.95 68.67 70.72 71.40”; [b00120-d742634d1b] “+ℓreplay 69.56 72.07 73.83 74.44”; [b00120-d742634d1b] “+ RL (full) 68.36 70.97 72.79 73.46”
- Mechanism ablation compares Vanilla, Fixed state, and Updated state to separate learned coupling from history-dependent state evolution.
  - Evidence: [b00125-43d72d36ba] “Vanilla uses the original frozen embedding backbone”; [b00125-43d72d36ba] “Fixed 𝐒 retains the learned matrices 𝐀(j) and 𝐁(j) but holds a nonzero state formed from another history constant”; [b00125-43d72d36ba] “Updated 𝐒 retains the same coupling matrices and lets 𝐅ϕ update 𝐒t from the current history”
- Writer-input ablations substitute a wrong history, restrict the writer to recent windows, and shuffle turns or sessions.
  - Evidence: [b00127-8bb3e7e49a] “Wrong history replaces that input with another history; Recent 16/64/256 supplies only the indicated number of latest writes; Turn shuffle permutes completed context units”

### Negative results

- The paper reports sensitivity to order perturbations: turn shuffling reduces DynamicMem N@10 by 4.4 points for Mem-$\infty$-1B and 2.1 for Mem-$\infty$-4B; session shuffling reduces HaluMem by 1.0 and 0.5 points.
  - Evidence: [b00134-dfa5ab4651] “Turn shuffle reduces DynamicMem N@10 by 4.4 points for Mem-∞-1B and 2.1 for Mem-∞-4B; Session shuffle reduces HaluMem by 1.0 and 0.5 points, respectively.”
- The state-evolution benefit is not uniformly larger at the 4B scale: on LoCoMo, updating the state adds 7.4 points for Mem-$\infty$-1B but 2.5 points for Mem-$\infty$-4B.
  - Evidence: [b00125-43d72d36ba] “Updating the state from the current history adds a further 7.4 and 2.5 points on LoCoMo”


## Limitations

- The strongest headline comparisons are not fully controlled across systems because the high-performance section retains original answer models, judges, prompts, and protocols.
  - Evidence: [b00108-56fd5845f8] “retaining their original answer models, judges, and evaluation protocols.”
- The controlled QA evidence is concentrated on LoCoMo and LongMemEval-S, while broader datasets are often presented through separate configurations or tables.
  - Evidence: [b00092-924c211d65] “We evaluate this downstream utility on LoCoMo and LongMemEval-S (Tables 3 and 4).”
- The supplied blocks do not report confidence intervals or repeated-run variance for the main LoCoMo, LongMemEval-S, retrieval, or HaluMem headline results.
  - Evidence: [b00071-4cf9452e1e] “Paired diagnostic differences are expressed in percentage points (pp).”
- The approach depends on annotated positive evidence for supervised training, and questions without positive evidence are excluded from the supervised loss.
  - Evidence: [b00057-d0b31801ba] “Questions without positive evidence are excluded from the supervised loss and its averaging.”
- The method uses fixed precomputed evidence embeddings, so the supplied evidence does not establish robustness to changing document encoders, online re-indexing, or mutable archive representations.
  - Evidence: [b00053-a1e4905052] “the foundation parameters θ0 and existing evidence embeddings remain fixed.”
- The paper evaluates factual memory scenarios primarily; the evidence is insufficient to establish comparable performance for experiential or working memory.
  - Evidence: [b00025-2f28ceae6d] “We primarily evaluate Mem-∞ on factual memory scenarios.”

## Reproducibility

**Status:** partial

Reproducibility is partial: the method and many major hyperparameters are described, but the supplied evidence does not establish that the released artifacts contain all code, data processing, prompts, seeds, and evaluation scripts needed for full reproduction.

**Available artifacts**

- The supplied blocks identify a project website and GitHub repository: "Website: bingreeky.github.io/mem-infinity GitHub: bingreeky/mem-infinity".
- The paper specifies backbone models, training datasets, replay probability, RL sampling, optimization hyperparameters, model parameter counts, and evaluation configurations.

**Missing pieces**

- No supplied block provides the repository contents, commit or release identifier, complete preprocessing code, full train/validation/test splits, random seeds, hardware for all experiments, or exact prompts for every reported system.
- The supplied blocks do not provide raw predictions, per-example outputs, or scripts sufficient to independently recompute every table.
- The reported high-performance comparisons preserve source-specific protocols, which may complicate exact apples-to-apples reproduction.

## AIDB assessment

- Novelty: High. The paper’s distinctive proposal is to make the embedding generator itself an evolving memory carrier, with a learned writer and low-rank parameter coupling. Evidence: [b00029-1b82dec7d3] "Mem-∞ uses generator parameter as its memory carrier and latent tokens as memory vehicle, evolves their generator rather than the tokens themselves".
- Usefulness: Potentially high for retrieval-heavy agent memory. The strongest evidence is a combination of controlled QA improvements, high-performance benchmark results, harness integration gains, and low reported state-update cost. Evidence: [b00106-9362756438] "Updating 𝐒t costs only 0.0762 and 0.0599 seconds".
- Confidence: medium
- Recommended action: read
- Rationale: The method is technically specific and supported by multiple controlled comparisons and mechanism analyses. However, confidence should remain medium because the headline results mix evaluation protocols, the evidence is benchmark-centric, and the supplied blocks do not establish complete reproducibility or broad robustness beyond factual memory. Evidence: [b00084-dfbf4bd580] "We compare retrieval and question answering, examine integration into existing harnesses, and measure the cost of memory evolution."

## Uncertainties

- **How much of the reported advantage comes from the evolving memory mechanism versus the chosen backbone, training mixture, answer model, judge, and prompt configuration?** — Attribution is central to deciding whether the method is a generally useful memory mechanism or a strong end-to-end configuration.
  - Evidence: [b00108-56fd5845f8] “retaining their original answer models, judges, and evaluation protocols.”; [b00079-3f536b03af] “Training combines sequential memory supervision and static retrieval examples”
- **How stable are the headline scores across random seeds and benchmark resamples?** — The supplied blocks provide one main score per configuration and do not report variance for most headline results.
  - Evidence: [b00113-784bbab28a] “Tablet 2 averages five runs over 700 questions at 1M, with a 95% question-bootstrap interval of [64.8,70.2].”
- **How does performance change when evidence embeddings or the archive evolve after deployment?** — The reported setup fixes the encoder and existing evidence embeddings, leaving dynamic-index robustness unresolved.
  - Evidence: [b00053-a1e4905052] “the foundation parameters θ0 and existing evidence embeddings remain fixed.”
- **Whether the method scales reliably to histories much longer than the tested settings and maintains retention without interference.** — The mechanism is intended for long-running agents, but writer sensitivity shows measurable degradation when history is truncated or perturbed.
  - Evidence: [b00132-78b4a2bf5b] “extending the window from 16 to 256 writes reduces the N@10 gap to Full history from 56.9 to 33.6 points”

## Open questions

- Does Mem-$\infty$ retain its advantage under a single shared answer model, judge, prompt, retrieval budget, and compute budget for every baseline?
- What is the performance and cost trade-off when the evidence encoder is updated or the archive is re-indexed online?
- How do state size, coupling rank, writer capacity, and adapted transformer-block selection affect accuracy, interference, and latency?
- Can the method support non-factual experiential memory and working memory at comparable quality?
- What are the failure modes for contradictory, deleted, privacy-sensitive, or adversarial memories?

## Proposed AIDB experiments

- **Hypothesis:** Mem-$\infty$ retains a measurable advantage when all systems use the same answer model, judge, prompts, retrieval budget, and evaluation protocol.
  - Baseline: EvoEmbedding-4B, Nemotron-3-Embed-1B, and at least two memory harnesses evaluated under one common QA pipeline.
  - Primary metric: Overall accuracy and paired per-question accuracy difference on LoCoMo, LongMemEval-S, BEAM-1M, and HaluMem-Medium.
  - Stop condition: Stop if Mem-$\infty$ does not exceed the strongest baseline by at least 2 percentage points on at least 3 of 4 datasets, or if confidence intervals overlap substantially across repeated runs.
- **Hypothesis:** The learned state remains useful when the evidence encoder and archive are updated after deployment.
  - Baseline: The reported fixed-encoder, fixed-archive Mem-$\infty$ configuration and a frozen standard embedding retriever.
  - Primary metric: Recall@10, N@10, QA accuracy, and state-update latency after scheduled encoder refreshes, document additions, deletions, and re-indexing.
  - Stop condition: Stop if any archive-update condition causes more than a 5-point drop in N@10 or accuracy relative to the fixed-archive reference, or if latency exceeds the stated deployment budget.
- **Hypothesis:** Replay and answer-driven RL improve robustness to contradictory and deleted memories rather than only improving aggregate benchmark scores.
  - Baseline: Mem-$\infty$ trained with new-event evidence supervision only, compared with replay-only and replay-plus-RL variants.
  - Primary metric: Accuracy on temporal, deletion, conflict-resolution, and contradiction subsets, plus hallucination and omission rates.
  - Stop condition: Stop if replay-plus-RL fails to improve the aggregate robustness metric over new-event supervision in at least 3 of 4 stress-test categories.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:37.914765+00:00`
- Document SHA-256: `7173d7baa75181c69193782b27ef715ff3078d410738d6403f754abcc594f5d6`
- Metadata SHA-256: `e5773691f150dba07932439d9fab882e5666a01f6e5b685fd7f26d4f016fff6c`
- Blocks: 285
- Deterministic repair attempts: 0
