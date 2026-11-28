# Composing Independently Distilled Memory and Retrieval Policies for Long-Term Agents

## Executive summary

The paper tests whether separately distilled memory-writing and retrieval specialists can compose without joint optimization. Two Qwen2.5-3B-Instruct copies imitate teacher actions from distinct environments, then operate with BM25 memory and a fixed GPT-6.1-sol reader. The unadapted distilled pair substantially exceeds evaluated RL-trained specialist compositions on both dialogue benchmarks; controlled replacements show that specialist quality is interaction-dependent. Retrieval-only RL and two-stage supervised adaptation add benchmark-specific gains. The evidence is promising but narrow: only two downstream benchmarks, one shared proprietary reader, model-judge scoring on LongMemEval, small user counts, and no reported uncertainty estimates. Released code and trajectory datasets are claimed, but links, exact configurations, seeds, and checkpoint details are absent from the supplied blocks.

## Problem

**Statement.** The paper asks whether memory-writing and sequential-retrieval policies trained independently in different environments can be composed effectively, without joint training or downstream optimization.

**Why it matters.** A reusable modular system could develop specialist capabilities separately and reduce downstream optimization costs, but retrieval depends on information selected and structured by the writer, so independently strong components may be incompatible.

**Scope.** The study covers independently distilled 3B writer and retriever policies, their zero-adaptation composition with a fixed answer generator, controlled component replacements, and subsequent supervised or reinforcement-learning adaptation on LongMemEval and PersonaMem-v2.

## Method

The authors independently distill memory writing and sequential retrieval into separate Qwen2.5-3B-Instruct models from GPT-6.1-sol action trajectories. The writer learns chronological memory-edit actions under the Mem-α interface; the retriever learns iterative Wikipedia search under a Search-R1-style interface. At composition time, the writer creates persistent BM25-indexed memory, the retriever searches it iteratively, and a fixed GPT-6.1-sol reader answers from retrieved records. Two downstream adaptations are studied: sequential SFT of writer then retriever on matched student-written stores, and GRPO of only the retriever using final-answer correctness.

### Key components

- Memory writer: processes source chunks chronologically and predicts memory-edit operations while retaining Mem-α memory types, prompts, and action interface.
- Sequential retriever: reasons over the question, prior queries, and retrieved documents, then issues another query or stops.
- Independent imitation: teacher trajectories become observation–response pairs for two separately fine-tuned Qwen2.5-3B-Instruct copies.
- Composition: persistent writer-produced memory is indexed by BM25; retrieval is iterative and bounded; the answer reader stays fixed.
- Task adaptation: supervised distillation updates writer then retriever, while GRPO updates only the retriever and holds writer-produced memory fixed.

### Assumptions

- Teacher action trajectories provide adequate supervision for specialist behavior across environments.
- A fixed reader makes system differences mainly attributable to memory writing and retrieval, although reader interaction can still affect absolute performance.
- BM25 indexing and the specified retrieval budget are suitable common infrastructure for comparing specialist compositions.
- User-averaged benchmark accuracy is an adequate primary measure of long-term-memory dialogue performance.
- The model judge used for LongMemEval is sufficiently reliable for comparing systems.

## Main claims

- **Independent specialist distillation can yield an effective modular composition without joint or downstream training.**
  - Evidence: [b00021-999dd3dd7b] “The distilled specialists are combined into a dialogue system without downstream training”; [b00035-fbb4536517] “The distilled specialists therefore form an effective composition even without downstream adaptation.”
- **Performance depends on compatibility between writer and retriever, not solely on standalone specialist quality.**
  - Evidence: [b00040-876493a8b9] “distilled retrieval reduces accuracy when paired with Mem-α”; [b00040-876493a8b9] “improves it substantially with distilled memory”; [b00045-382c3b197a] “downstream performance depends on cross-specialist compatibility, rather than individual policy quality alone.”
- **Learned query refinement, rather than merely executing multiple searches, explains the RL-adapted retriever's advantage in the reported controlled comparison.**
  - Evidence: [b00039-64f44d7ad6] “confirming that gains stem from learned query refinement rather than multiple search turns alone.”; [b00038-9389dec3d0] “All configurations use the same memory and reader.”
- **Matching the memory distribution used during retriever training to that encountered at inference improves supervised adaptation.**
  - Evidence: [b00042-b41721aa3a] “Using teacher-written stores instead reduces accuracy”; [b00042-b41721aa3a] “matching the memory distributions encountered during retriever training and inference is important for effective adaptation.”

## Results

- **Without downstream adaptation, the distilled pair reaches 73.11% accuracy on LongMemEval versus 36.23% for Mem-α + Search-R1; on PersonaMem-v2 it reaches 40.31% versus 32.79%.**
  - Context: This is the central compositional-transfer comparison. All systems use a shared fixed reader, but the comparison changes both writer and retriever together and therefore establishes composition-level improvement rather than isolating a single component.
  - Evidence: [b00035-fbb4536517] “the distilled pair achieves 73.11% accuracy on LongMemEval, compared with 36.23% for Mem-α + Search-R1.”; [b00035-fbb4536517] “On PersonaMem-v2, the corresponding accuracies are 40.31% and 32.79%.”
- **Task-specific adaptation is benchmark-dependent: retriever-only RL reaches 75.17% on LongMemEval, while supervised adaptation of both specialists reaches 48.86% on PersonaMem-v2, the best reported non-frontier accuracies for those respective benchmarks.**
  - Context: The adaptation mechanisms are not symmetric: RL changes only retrieval, whereas SFT first adapts the writer and then trains retrieval over the resulting student memory. The result supports different adaptation choices by task, not one universally dominant method.
  - Evidence: [b00035-fbb4536517] “Distilled & Adapted (RL) achieves the highest LongMemEval accuracy”; [b00011-03664540ba] “improves accuracy to 75.17% on LongMemEval through RL”; [b00035-fbb4536517] “Distilled & Adapted (SFT) achieves the highest PersonaMem-v2 accuracy at 48.86%.”
- **In a same-memory, same-reader LongMemEval comparison, RL-adapted sequential retrieval achieves 75.17% accuracy with 3.35 searches, versus 64.92% with 2.12 searches for the unadapted retriever, 65.16% for BM25 top-12, and 59.22% for BM25 top-3.**
  - Context: This controlled experiment is stronger evidence for learned sequential retrieval because memory and reader are held constant. It also exposes a cost trade-off: the best accuracy uses more searches.
  - Evidence: [b00037-a4e0a08c39] “BM25 top-3 59.22 1.00 BM25 top-12 65.16 1.00 Qwen2.5-3B 64.92 2.12”; [b00037-a4e0a08c39] “Distilled & Adapted (RL) 75.17 3.35”; [b00038-9389dec3d0] “All configurations use the same memory and reader.”
- **Component replacement is non-additive: on LongMemEval, substituting distilled retrieval alongside Mem-α lowers accuracy from 36.23% to 35.23%, whereas adding it to distilled memory raises accuracy from 63.05% to 73.11%.**
  - Context: This is the most consequential negative result and directly supports the compatibility thesis. A better standalone or differently trained retriever does not guarantee improvement when attached to an independently chosen writer.
  - Evidence: [b00040-876493a8b9] “distilled retrieval reduces accuracy when paired with Mem-α (36.23% to 35.23%)”; [b00040-876493a8b9] “improves it substantially with distilled memory (63.05% to 73.11%).”
- **Training the SFT retriever on teacher-written rather than adapted-student memory lowers accuracy by 0.89 percentage points on LongMemEval and 2.82 percentage points on PersonaMem-v2.**
  - Context: Both variants are evaluated with the adapted student writer, so the experiment isolates a train–inference memory-distribution mismatch. Absolute scores and uncertainty estimates for this ablation are not supplied.
  - Evidence: [b00042-b41721aa3a] “reduces accuracy by 0.89 percentage points on LongMemEval and 2.82 percentage points on PersonaMem-v2”; [b00043-e3268402c2] “Both variants use the adapted student writer at evaluation.”

## Experimental evaluation

### Datasets

- Mem-α collection for writer training and standalone testing, using its original train/test split.
  - Evidence: [b00028-d37b26eb29] “Memory training uses the Mem-α collection”; [b00028-d37b26eb29] “original split of 445/150 train/test episodes.”
- Search-R1 retrieval data, balanced across Natural Questions, HotpotQA, 2WikiMultiHopQA, and MuSiQue.
  - Evidence: [b00028-d37b26eb29] “5,700 training questions and 400 held-out questions”; [b00028-d37b26eb29] “balanced across Natural Questions, HotpotQA, 2WikiMultiHopQA, and MuSiQue.”
- LongMemEval S conversational QA evaluation over three users.
  - Evidence: [b00031-8b0cf02626] “147 LongMemEval S questions covering three users”
- Official PersonaMem-v2 multiple-choice evaluation over twenty users.
  - Evidence: [b00031-8b0cf02626] “370 official PersonaMem-v2 multiple-choice questions covering 20 users.”

### Baselines

- Untrained Qwen2.5-3B-Instruct used in both writer and retriever roles.
  - Evidence: [b00032-be6d57406f] “Qwen2.5-3B-Instruct in both roles”
- Released Mem-α writer paired separately with Search-R1 and CoRAG retrievers.
  - Evidence: [b00032-be6d57406f] “the released Mem-α writer paired with Search-R1 (Jin et al., 2025) or CoRAG”
- MemoChat and direct downstream SFT without prior specialist distillation.
  - Evidence: [b00032-be6d57406f] “MemoChat, direct SFT of Qwen2.5-3B-Instruct without prior distillation”
- Frontier pipelines using GLM-5.3-Flash or GPT-6.1-sol for writing and retrieval.
  - Evidence: [b00032-be6d57406f] “frontier pipelines using GLM-5.3-Flash or GPT-6.1-sol for both memory writing and retrieval”
- Single-query BM25 top-3 and top-12, plus an unadapted iterative Qwen2.5-3B retriever, in the controlled sequential-retrieval comparison.
  - Evidence: [b00039-64f44d7ad6] “single-query BM25 and an unadapted Qwen2.5-3B retriever”

### Metrics

- User-averaged answer accuracy.
  - Evidence: [b00034-1ed90a1cb4] “We report user-averaged accuracy”
- Mean number of search calls per question, averaged over users.
  - Evidence: [b00020-4c62207ad6] “Searches is the mean number of search calls per question, averaged over users.”
- Mean stored text per user in KB.
  - Evidence: [b00020-4c62207ad6] “Memory is the mean stored text per user in KB.”
- Mean total memory-construction and retrieval time per user, excluding the reader.
  - Evidence: [b00020-4c62207ad6] “Time is the mean total time per user for memory construction and retrieval, in minutes, excluding the reader.”
- LongMemEval uses a model judge, while PersonaMem-v2 uses its official answer key.
  - Evidence: [b00034-1ed90a1cb4] “LongMemEval answers are judged by GPT-6-luna with max reasoning effort”; [b00034-1ed90a1cb4] “PersonaMem-v2 uses its official answer key.”

### Ablations

- Single-specialist replacement tests writer–retriever compatibility while keeping the reader fixed.
  - Evidence: [b00040-876493a8b9] “Figure 4 isolates the effect of replacing each specialist while keeping the reader fixed.”
- Sequential retrieval is compared with single-query BM25 under the same memory and reader.
  - Evidence: [b00038-9389dec3d0] “Sequential retrieval versus single-query BM25 on LongMemEval.”; [b00038-9389dec3d0] “All configurations use the same memory and reader.”
- Retriever SFT compares teacher-written stores with adapted-student stores while evaluation uses the adapted student writer.
  - Evidence: [b00042-b41721aa3a] “Using teacher-written stores instead reduces accuracy”; [b00043-e3268402c2] “Both variants use the adapted student writer at evaluation.”

### Negative results

- The distilled retriever slightly harms LongMemEval accuracy when paired with the released Mem-α writer.
  - Evidence: [b00040-876493a8b9] “distilled retrieval reduces accuracy when paired with Mem-α (36.23% to 35.23%)”
- A controlled Mem-α training run on the same backbone was weak and excluded from later composition comparisons in favor of the released checkpoint.
  - Evidence: [b00029-b288813df2] “This configuration achieved 9.51% accuracy on the original Mem-α test set”; [b00029-b288813df2] “Since this configuration did not yield a competitive baseline”
- Iterative search alone does not provide the RL-adapted retriever's gain: the unadapted iterative retriever performs near single-query BM25 top-12.
  - Evidence: [b00039-64f44d7ad6] “it reaches only 64.92% accuracy—comparable to BM25 top-12 (65.16%)”
- A performance gap to frontier models remains, particularly for personalization.
  - Evidence: [b00045-382c3b197a] “a gap to frontier models remains, particularly in personalization.”


## Limitations

- External validity is narrow: downstream evidence comes from two benchmarks, and LongMemEval covers only three users while PersonaMem-v2 covers twenty.
  - Evidence: [b00031-8b0cf02626] “147 LongMemEval S questions covering three users”; [b00031-8b0cf02626] “370 official PersonaMem-v2 multiple-choice questions covering 20 users.”
- All system comparisons depend on the same proprietary reader, so results do not establish transfer across readers or fully open pipelines.
  - Evidence: [b00033-e68055ee14] “All systems share a GPT-6.1-sol reader with medium reasoning effort”
- LongMemEval accuracy relies on a model judge rather than an official deterministic key or reported human validation.
  - Evidence: [b00034-1ed90a1cb4] “LongMemEval answers are judged by GPT-6-luna with max reasoning effort”
- No confidence intervals, repeated-run variance, significance tests, or seed sensitivity are reported in the supplied experimental blocks; small differences therefore cannot be judged statistically.
  - Evidence: [b00034-1ed90a1cb4] “We report user-averaged accuracy, search counts, memory size, and runtime.”
- The strongest unadapted comparison changes both writer and retriever and also uses a different writer backbone from the released Mem-α baseline, limiting causal attribution to distillation alone.
  - Evidence: [b00017-952c63088a] “two separate copies of Qwen2.5-3B-Instruct are fine-tuned”; [b00029-b288813df2] “officially released Mem-α checkpoint based on Qwen3-4B.”
- Runtime comparisons exclude the reader and are hardware-specific, so they do not represent complete end-to-end latency or portability across deployment hardware.
  - Evidence: [b00020-4c62207ad6] “excluding the reader. Local runs use one A100, or eight for GLM.”

## Reproducibility

**Status:** partial

Reproduction appears feasible in principle because the system decomposition, principal backbones, datasets, benchmark sizes, interfaces, and evaluation metrics are described, and code plus trajectory datasets are claimed as released. The supplied record is nevertheless insufficient for an exact independent replication: it lacks artifact locations and revisions, full optimization and inference configurations, seeds, uncertainty reporting, and judge details. The proprietary teacher, reader, and judge further constrain fully open reproduction.

**Available artifacts**

- The paper states that source code is released.
- The paper states that datasets of teacher-generated memory-editing trajectories are released.
- The paper states that datasets of teacher-generated sequential-retrieval trajectories are released.
- Training-data sizes, benchmark sizes, model backbones, major action interfaces, retrieval limits, reader configuration, and the broad adaptation procedures are described.

**Missing pieces**

- Artifact URLs, repository revision, license, and integrity identifiers are absent from the supplied blocks.
- Exact hyperparameters for specialist distillation and supervised adaptation are not supplied.
- GRPO settings beyond the trajectory count, reward definition, and updated component are not supplied.
- Random seeds, number of runs, variance, confidence intervals, and significance-testing procedures are not reported.
- Exact prompts, decoding settings, stopping details, BM25 configuration, and checkpoint identifiers are not supplied in the blocks.
- Teacher-trajectory generation settings beyond teacher identity and reasoning effort are incomplete.
- The LongMemEval judge prompt, judge reproducibility protocol, and human agreement validation are not supplied.
- Detailed preprocessing, session construction, contamination checks beyond session overlap, and per-question outputs are not supplied.

## AIDB assessment

- Novelty: The main novelty is an empirical compositional-transfer result: memory writing and retrieval are distilled independently from different action environments, then combined without joint optimization. The compatibility ablations sharpen the contribution by showing that standalone improvement does not imply interchangeable composition. The architectural ingredients themselves—memory writing, sequential retrieval, distillation, SFT, and RL—are established components rather than individually new mechanisms.
- Usefulness: High for researchers building modular memory agents: the paper supplies a concrete training recipe, controlled evidence that matched component distributions matter, and practical comparisons among zero-adaptation composition, retriever-only RL, and two-stage SFT. Usefulness for deployment decisions is more limited because the study depends on proprietary frontier models and reports narrow benchmark coverage without statistical uncertainty.
- Confidence: medium
- Recommended action: read
- Rationale: The large composition-level gains, same-memory retrieval control, and negative compatibility result merit close reading. Adoption should wait for independent reproduction, artifact inspection, multi-seed estimates, open-reader evaluation, and broader user/task coverage. The evidence supports a promising design pattern, but not yet a general claim that independently distilled specialists will compose robustly across architectures and environments.

## Uncertainties

- **It is unclear how much of the unadapted gain comes from distillation quality, teacher strength, writer–retriever matching, backbone choice, or differences in training data.** — The principal baseline is not fully controlled across both component backbones and training procedures, so the causal mechanism behind the large system-level gain remains underidentified.
  - Evidence: [b00028-d37b26eb29] “distilled from GPT-6.1-sol trajectories with medium reasoning effort.”; [b00029-b288813df2] “officially released Mem-α checkpoint based on Qwen3-4B.”
- **The generality of compatibility effects beyond the evaluated writer–retriever pairs is unresolved.** — A modularity claim is strongest when components transfer across many independently trained partners; the supplied ablation covers only four unadapted combinations.
  - Evidence: [b00040-876493a8b9] “the highest accuracy among the four unadapted combinations on both benchmarks”
- **The reliability and sensitivity of LongMemEval conclusions to the model judge are unknown.** — Judge bias or instability could affect rankings, especially small adaptation differences, and no human agreement or alternative judge result is supplied.
  - Evidence: [b00034-1ed90a1cb4] “LongMemEval answers are judged by GPT-6-luna with max reasoning effort”
- **Whether improvements persist with different answer readers is not established.** — The common fixed reader improves comparison consistency but may interact differently with record formatting, retrieval depth, and evidence quality across systems.
  - Evidence: [b00033-e68055ee14] “All systems share a GPT-6.1-sol reader with medium reasoning effort”
- **The magnitude and stability of efficiency gains are uncertain outside the reported hardware and reader-excluded timing convention.** — Deployment value depends on end-to-end latency and cost, while reported time omits answering and uses unequal GPU counts for some systems.
  - Evidence: [b00020-4c62207ad6] “excluding the reader. Local runs use one A100, or eight for GLM.”

## Open questions

- Do independently distilled specialists retain their advantage across open readers, alternative memory indexes, larger retrieval budgets, and different writer or retriever backbones?
- How stable are the reported rankings across random seeds, trajectory samples, decoding settings, and alternative or human LongMemEval judges?
- Can compatibility be predicted before expensive end-to-end evaluation using measurable properties of memory schema, query behavior, or train–inference distribution distance?
- Does joint optimization outperform independent distillation when compute and data budgets are matched, and does it sacrifice component reuse?
- How do the systems perform on unseen domains, longer histories, noisy or contradictory memories, privacy-sensitive edits, and users beyond the small benchmark populations?
- What are the full end-to-end latency, monetary cost, and memory-growth curves when the reader and repeated updates are included?

## Proposed AIDB experiments

- **Hypothesis:** The distilled pair's advantage persists across answer readers and is therefore attributable primarily to writer–retriever composition rather than reader-specific interaction.
  - Baseline: Evaluate the existing unadapted pair and Mem-α + Search-R1 with the current fixed reader, then repeat unchanged retrieval outputs with at least two alternative readers, including an openly reproducible reader.
  - Primary metric: User-averaged answer-accuracy difference between the distilled pair and Mem-α + Search-R1, with paired confidence intervals per reader; also report ranking consistency.
  - Stop condition: Stop and reject reader-invariant transfer if the distilled pair loses its accuracy advantage for any preregistered reader or if the paired interval includes a practically negligible effect threshold chosen before evaluation.
- **Hypothesis:** Writer–retriever distribution matching, rather than teacher-memory quality alone, drives the supervised retriever's improvement.
  - Baseline: Train retrievers on teacher-written stores, adapted-student stores, original distilled-student stores, and controlled mixtures while keeping trajectory count, optimizer, writer at evaluation, reader, and seeds fixed.
  - Primary metric: User-averaged accuracy on both dialogue benchmarks, supplemented by retrieval recall and a preregistered distance measure between training and inference memory distributions.
  - Stop condition: Stop supporting the hypothesis if matched adapted-student stores fail to outperform every mismatched condition across multiple seeds on both benchmarks, or if improvement does not track the preregistered distribution-distance measure.
- **Hypothesis:** Learned query refinement provides a robust accuracy gain beyond additional retrieval calls and retrieved-record volume.
  - Baseline: Compare the RL-adapted retriever with unadapted iterative retrieval and single-query BM25 under identical memory and reader, matching each system for search-call budget and total returned records.
  - Primary metric: Accuracy at matched retrieval cost, summarized as area under the accuracy-versus-search-call curve with paired uncertainty estimates.
  - Stop condition: Stop supporting the hypothesis if the RL-adapted system does not exceed both matched-cost baselines by a preregistered minimum margin across multiple seeds and both benchmarks.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:25:46.855645+00:00`
- Document SHA-256: `9c5767d02e2e1a7d63fb1ecb6746b9dfa57f86562a915919623b6800f0a3c317`
- Metadata SHA-256: `6fb84eddf30b826b7433c66e60bc9515defd34d163018b0d1477b14aad869bf2`
- Blocks: 58
- Deterministic repair attempts: 1
