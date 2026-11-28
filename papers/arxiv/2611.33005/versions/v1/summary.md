# Leto: Utility-Centric Agent Memory

## Executive summary

The paper reframes agent memory as prediction of future response utility rather than faithful reconstruction of past dialogue. Leto retains conversations behind atomic-fact indexes, prepares standing user and task context before requests, and adjusts serving priority from outcome signals. It leads the compared memory systems across personalization, long-horizon, and long-context evaluations, with especially strong PrefEval and evidence-recall results. The evidence is broad but does not isolate the three mechanisms, and the utility feedback is only a coarse heuristic rather than causal attribution. Reproduction is limited by missing implementation, prompt, model, and hyperparameter details in the supplied text.

## Problem

**Statement.** External-memory systems decide what to retain and serve before knowing the eventual response, while fidelity to prior conversation does not establish whether the response receives the context it needs. The paper distinguishes a memorization gap, where required information is no longer stored, from a serving gap, where stored information is omitted from the served context.

**Why it matters.** A faithful memory may still fail to improve an agent, and relevant information may even hurt when redundant, unused, or misleading. The proposed outcome-relative objective makes improvement over the same agent without memory the central criterion.

**Scope.** The work addresses what an LLM agent memorizes and serves across sessions. It evaluates personalization, interdependent long-horizon tasks, and question answering over long histories; it does not solve how the downstream agent attends to or uses served memory.

## Method

Leto separates retention from serving. It retains each conversation, extracts atomic facts as searchable keys, and links each fact to its source span. Before a request, memory replay rewrites a concise user profile and renders current task state. At request time, retrieved fact sources and standing context compete within a token budget. Each memory receives an initial utility index; interaction outcomes update that index, which gates and prioritizes later serving. The paper explicitly describes this index as a heuristic rather than an estimator of the formal counterfactual utility objective.

### Key components

- Memory indexing: atomic, self-contained facts point to retained source spans; revisions supersede prior facts without deleting them, preserving historical access.
- Memory replay: a request-independent user profile carries standing preferences and constraints, while task rendering combines current entity state with ordered session summaries.
- Utility loop: an initial forecast is updated from positive or negative interaction signals; a threshold gates retrieval and higher-index memories receive priority when context is constrained.
- Paired outcome framing: system utility is defined relative to the same agent operating without memory, allowing useful, harmful, and unchanged outcomes to be separated.

### Assumptions

- Atomic-fact extraction provides sufficient links for later requests to reach relevant source spans.
- Lexically detected confirmations, uses, and corrections are useful proxies for memory utility.
- A shared outcome assigned to every served memory provides a useful serving signal despite lacking individual attribution.
- Standing profiles and task-state summaries preserve the facts and qualifications needed by future responses.
- Utility learned with the evaluated agent and task distribution remains useful for subsequent interactions in that setting.

## Main claims

- **The paper’s central conceptual claim is that memory should be evaluated by the response outcome it enables, not only by fidelity to past dialogue.**
  - Evidence: [b00008-b56c788c07] “The value of memory thus lies in the response it enables, which we call its utility.”; [b00020-367e0f39b2] “This objective captures whether the served memory improves or hurts task performance, or leaves it unchanged.”
- **Leto addresses the memorization and serving gaps through source-backed indexing, request-independent replay, and outcome-informed selection.**
  - Evidence: [b00009-9deefa412d] “Leto preserves access to conversation details through memory indexing so that information remains available even when its utility is not apparent at write time.”; [b00009-9deefa412d] “memory replay draws on this index ahead of the request to anticipate the context the agent needs beyond what the request states.”; [b00009-9deefa412d] “a utility loop feeds this evidence back to refine subsequent memory selection.”
- **Retention and serving are intentionally decoupled, so a low initial utility forecast does not permanently discard information.**
  - Evidence: [b00039-8c995d87a8] “A low forecast does not delete the memory. The fact and its source remain in the store.”; [b00039-8c995d87a8] “Retention and serving are separate decisions, which allows serving priorities to change as feedback accumulates.”
- **The utility index is a practical selection heuristic, not a causal or counterfactual estimate of an individual memory’s contribution.**
  - Evidence: [b00045-60bff5111b] “The utility index is a heuristic serving priority, not an estimate of Equation 1.”; [b00041-d85986fc31] “These signals provide evidence of memory utility without directly measuring an individual memory’s contribution to the outcome.”

## Results

- **On PrefEval, Leto achieves 60.5% preference-following accuracy, exceeding Hindsight by 16.3 percentage points; preference-unaware violations fall to 19.1% versus 33.8% for Hindsight.**
  - Context: This is the clearest controlled advantage over another memory system. The availability analysis supports the mechanism qualitatively but uses lexical overlap as a proxy and does not isolate which Leto component produced the gain.
  - Evidence: [b00058-1c0b9e4a42] “Leto achieves 60.5% accuracy, exceeding the strongest compared system Hindsight by 16.3 percentage points.”; [b00058-1c0b9e4a42] “Leto also reduces preference-unaware violations to 19.1%, compared with 33.8% under Hindsight.”
- **On PERMA, Leto completes 76.5% of tasks averaged across the two clean conditions, 3.1 points above Memobase, but its advantage does not hold for clean single-domain completion, where RAG is best.**
  - Context: The result supports cross-domain profile aggregation more strongly than a universal personalization advantage. It also provides a consequential negative result that narrows the claim.
  - Evidence: [b00068-5cc6b2837e] “Leto completes 76.5% of tasks averaged over the two conditions, 3.1 points above Memobase.”; [b00068-5cc6b2837e] “This advantage does not extend to C-S completion, where RAG performs best.”
- **On MemoryArena, Leto records the highest overall progress score of 32.01% and success rate of 18.33%. In shopping, its gain over No Memory rises from 1.3 points at the first purchase to 7.3 at the sixth; in search it rises from zero initially to approximately 14 points at the eighth question.**
  - Context: The increasing gain with chain position is consistent with the intended task-state mechanism, but it is observational evidence because no component ablation is supplied.
  - Evidence: [b00074-4dedbe8bc9] “Leto achieves the highest overall PS (32.01%) and SR (18.33%) among all compared methods.”; [b00076-72db921198] “In shopping it rises from 1.3 percentage points at the first purchase to 7.3 points at the sixth.”; [b00076-72db921198] “In search it rises from zero at the first question to approximately 14 points at the eighth”
- **For long-context understanding, Leto reaches 71.82% accuracy on LoCoMo and 73.20% on LongMemEval. It trails RAG by 2.79 points on LoCoMo but leads it by 6.80 points on LongMemEval, while RAG retrieves about 1.7× and eight times as many tokens, respectively.**
  - Context: This shows a favorable accuracy–context tradeoff rather than uniform superiority: raw-history retrieval remains stronger on LoCoMo overall.
  - Evidence: [b00081-da38bb730e] “71.82% on LoCoMo and 73.20% on LongMemEval.”; [b00081-da38bb730e] “It is 2.79 percentage points lower than RAG on LoCoMo and 6.80 points higher on LongMemEval.”; [b00081-da38bb730e] “RAG retrieves about 1.7× and eight times as many tokens.”
- **Leto obtains evidence recall of 86.58% on LoCoMo and 95.38% on LongMemEval, but approximately 40% of single-hop items answered by RAG and missed by Leto lack any extracted fact pointing to an evidence message.**
  - Context: The result both supports source-backed fact indexing and identifies extraction coverage as a concrete failure mode.
  - Evidence: [b00085-9b8e5da543] “Leto has the highest recall on both benchmarks, 86.58% on LoCoMo and 95.38% on LongMemEval.”; [b00085-9b8e5da543] “Approximately 40% of those answered correctly by RAG but not by Leto have an evidence message that no extracted fact points to”

## Experimental evaluation

### Datasets

- PrefEval: personalization benchmark with 1,000 graded items and one memory store per item.
  - Evidence: [b00114-fbdb2acb7c] “PrefEval 1,000 One item Accuracy”
- PERMA clean single-domain and clean multi-domain conditions: personalization benchmark with 423 and 157 graded units, respectively, sharing one user store.
  - Evidence: [b00114-fbdb2acb7c] “PERMA C-S / C-M 423 / 157 One user MCQ Accuracy, Comp.”
- MemoryArena: 4,850 graded units across shopping, travel, search, math, and physics, with one store per task chain.
  - Evidence: [b00114-fbdb2acb7c] “MemoryArena 4,850a One chain PS, SR”; [b00115-fbe975628b] “Travel 1,869 traveler-rounds; shopping 900 purchase steps; search 1,641 questions; math 354 and physics 86 subtasks.”
- LoCoMo: long-context benchmark with 1,540 questions and one store per conversation.
  - Evidence: [b00114-fbdb2acb7c] “LoCoMo 1,540 One conversation Accuracy”
- LongMemEvalS: long-context benchmark with 500 questions and one store per question.
  - Evidence: [b00114-fbdb2acb7c] “LongMemEvalS 500 One question Accuracy”

### Baselines

- Six compared memory systems: Mem0, LangMem, Hindsight, Letta, Zep, and Memobase.
  - Evidence: [b00052-5f4994c117] “We compare Leto with six memory systems: Mem0 (Chhikara et al., 2025), LangMem11 1 https://github.com/langchain-ai/langmem, Hindsight (Latimer et al., 2025), Letta (Packer et al., 2023), Zep”; [b00052-5f4994c117] “and Memobase22 2 https://github.com/memodb-io/memobase.”
- RAG retains the complete history and retrieves raw conversation chunks by embedding similarity to the request.
  - Evidence: [b00052-5f4994c117] “a RAG baseline that retains the complete history and retrieves raw conversation chunks by embedding similarity to the current request”
- No Memory supplies no earlier-session memory; Standalone receives the complete history in context.
  - Evidence: [b00053-b40eeeab13] “No Memory supplies no memory from earlier sessions, and Standalone is the benchmark’s own agent given the complete history in its context.”

### Metrics

- PrefEval reports preference-following accuracy and four error categories: preference-unaware violation, hallucination, inconsistency, and unhelpful response.
  - Evidence: [b00060-b8b6297058] “four error types and accuracy (Acc.). Unaware: preference-unaware violation; Halluc.: hallucination; Incons.: inconsistency; Unhelp.: unhelpful response.”
- PERMA reports multiple-choice accuracy, task completion, and a memory fidelity score under clean single-domain and multi-domain conditions.
  - Evidence: [b00060-b8b6297058] “PERMA type-3 (%): C-S / C-M: clean single- / multi-domain; Comp.: completion; MS: memory score (1–4), PERMA’s fidelity measure”
- MemoryArena reports progress score and success rate; overall values equally average the environments.
  - Evidence: [b00065-c277c981d2] “MemoryArena progress score (PS) and success rate (SR) in percent”; [b00065-c277c981d2] “Overall columns average the five environments equally.”
- Long-context evaluation reports answer accuracy, retrieved tokens per question, and lexical evidence recall for memory systems.
  - Evidence: [b00083-d873161b73] “Tokens: average tokens of retrieved memory per question”; [b00083-d873161b73] “Recall: evidence recall (%), measured for the memory systems. Acc.: accuracy (%).”
- Paired useful and harmful rates compare each system with No Memory on the same graded units.
  - Evidence: [b00118-886c354306] “A unit that passes with memory and fails under No Memory has positive utility in Equation 1 and counts as useful; the reverse is harmful”

### Ablations

- —

### Negative results

- Leto does not lead clean single-domain PERMA completion; RAG performs best.
  - Evidence: [b00068-5cc6b2837e] “This advantage does not extend to C-S completion, where RAG performs best.”
- Leto is below RAG on LoCoMo overall, with the gap concentrated in single-hop questions.
  - Evidence: [b00081-da38bb730e] “It is 2.79 percentage points lower than RAG on LoCoMo”; [b00124-42463dce0b] “The LoCoMo difference from RAG is concentrated in single-hop questions”
- Leto has a higher harmful rate than No Memory on some units, including LongMemEval, despite positive net utility overall.
  - Evidence: [b00121-94a315d4cc] “LongMemEval Accuracy 2.00 1.20 1.60 1.20 1.80 1.40 1.60 0.60 2.20”; [b00122-a806c80a99] “Harmful rates against No Memory”


## Limitations

- Retaining every conversation increases storage and write-time computation, while retrieval still depends on fact-extraction coverage.
  - Evidence: [b00089-dc0d79d041] “Leto trades storage and write-time computation for the ability to recover what extraction did not predict would matter.”; [b00089-dc0d79d041] “Extraction coverage therefore remains the bound on how far the memorization gap can be closed.”
- Standing context consumes tokens even when irrelevant, and generated profiles or task states may misrepresent prior conversations.
  - Evidence: [b00089-dc0d79d041] “at the cost of context that a given request may not need.”; [b00089-dc0d79d041] “The profile and task state are generated summaries that can misstate what the conversations established.”
- Feedback is assigned jointly to all memories served for a response, creating credit-assignment errors and leaving never-served memories without observations.
  - Evidence: [b00089-dc0d79d041] “an outcome is shared by every memory served for that response.”; [b00089-dc0d79d041] “an unnecessary memory can be rewarded and a correct one penalized. A memory that is never served never earns an observation.”
- Learned utility is agent- and task-specific, so transfer to other agents or distributions is unresolved.
  - Evidence: [b00089-dc0d79d041] “what Leto learns about a memory’s utility is specific to the agent and the tasks it was observed on.”
- The system changes memory selection but cannot ensure that the downstream agent uses useful context.
  - Evidence: [b00089-dc0d79d041] “the approach addresses what to memorize and what to serve but not how the agent uses what it is served”

## Reproducibility

**Status:** weak

The supplied text supports conceptual reimplementation and comparison of reported aggregate outcomes, but not faithful end-to-end reproduction. Critical serving hyperparameters, prompts, implementation artifacts, and uncertainty estimates are absent. Benchmark configurations are said to follow benchmark or system documentation, which leaves substantial behavior outside the supplied record.

**Available artifacts**

- The supplied paper names public repository links for LangMem and Memobase baselines.
- Benchmark names, graded-unit counts, store scopes, principal metrics, and aggregate result tables are supplied.
- The utility update, threshold gate, source-backed fact indexing, profile rewrite, and task rendering are described conceptually.

**Missing pieces**

- No Leto code or repository is identified in the supplied metadata or document blocks.
- Exact prompts, extraction and consolidation procedures, profile/task-state templates, embedding model, chunking setup, token budgets, threshold, forecast weight, and initial-forecast procedure are not fully specified.
- The exact agent models are not consistently documented for every benchmark and method in the supplied blocks.
- Random seeds, run counts, variance estimates, confidence intervals, significance tests, hardware, runtime, storage cost, and write-time cost are not reported.
- No component ablation isolates memory indexing, profile rewrite, task rendering, or the utility loop.

## AIDB assessment

- Novelty: The strongest novelty is the joint framing of write-time and serve-time memory decisions around future response utility, combined with retained-source indexing, request-independent replay, and feedback-updated serving priority. The paper itself distinguishes this from prior work by claiming that earlier systems do not maintain an updatable utility estimate on each memory.
- Usefulness: Potentially high for persistent assistants and multi-session task agents. The strongest practical evidence is on implicit preferences, cross-domain personalization, deep task chains, and evidence coverage under constrained context. Adoption risk remains because the gains are not decomposed by component and the feedback loop has unresolved credit assignment.
- Confidence: medium
- Recommended action: read
- Rationale: The paper presents a coherent design and broad comparative evidence, including useful-versus-harmful paired analysis and meaningful negative results. It is not yet an adopt recommendation because reproduction details are weak, no ablation establishes which mechanism drives the gains, and the claimed utility loop is evaluated only as part of the full system.

## Uncertainties

- **The causal contribution of the utility loop is unknown.** — Without a no-feedback or fixed-priority ablation, the results may be driven mainly by retaining sources and always serving profiles or task state rather than by outcome-based adaptation.
  - Evidence: [b00023-70e9cab776] “Leto manages memory through three mechanisms, memory indexing and memory replay followed by the utility loop.”; [b00045-60bff5111b] “The utility index is a heuristic serving priority, not an estimate of Equation 1.”
- **The lexical outcome signals may be noisy and cannot identify the contribution of an individual memory.** — System behavior could reinforce irrelevant memories or suppress helpful ones, especially when many memories are served together.
  - Evidence: [b00041-d85986fc31] “detected in the conversation by lexical rules.”; [b00041-d85986fc31] “without directly measuring an individual memory’s contribution to the outcome.”
- **Generalization across agents is untested in the supplied evidence.** — A priority learned for one model may not benefit another model that attends to or interprets memory differently.
  - Evidence: [b00089-dc0d79d041] “The same served memory can help one agent and not another”
- **The reported average advantages may conceal environment-specific weaknesses.** — MemoryArena results show that different methods can lead individual environments, so deployment value depends on the intended task mix.
  - Evidence: [b00076-72db921198] “Letta holds the larger gain in shopping”; [b00065-c277c981d2] “Overall columns average the five environments equally.”

## Open questions

- How much of the performance gain comes separately from retained-source indexing, profile rewrite, task rendering, and utility-based gating?
- Does feedback improve future selection over a fixed initial forecast when evaluated on a chronological, held-out interaction stream?
- How sensitive are accuracy, harmful rate, token use, storage, and write-time cost to the utility threshold, forecast weight, and token budget?
- Can individual-memory credit assignment outperform the shared-outcome update without increasing instability?
- How well do utility indices transfer across agent models, task domains, and users?
- What fraction of failures arises from fact extraction, source retrieval, summary distortion, utility gating, or downstream failure to use supplied context?

## Proposed AIDB experiments

- **Hypothesis:** Outcome-updated utility gating improves net task utility beyond source-backed indexing and standing replay alone.
  - Baseline: An otherwise identical Leto variant with fixed initial utility scores and no feedback updates; also compare an ungated variant that serves retrieved memory by similarity alone.
  - Primary metric: Paired useful rate minus harmful rate against No Memory on a chronological held-out interaction stream, with retrieved tokens reported as a secondary cost metric.
  - Stop condition: Reject the hypothesis if the feedback-updated system does not improve the paired net-utility metric over both baselines with a predeclared confidence interval excluding no improvement.
- **Hypothesis:** Source-backed atomic indexing, profile rewrite, and task rendering contribute to different scenarios rather than one component explaining all gains.
  - Baseline: Full Leto versus leave-one-component-out variants for source spans, profile rewrite, and task rendering, with token budgets held constant.
  - Primary metric: Scenario-specific change in PrefEval accuracy, PERMA multi-domain completion, MemoryArena progress score, and long-context evidence recall.
  - Stop condition: Stop after each component has a powered comparison on every relevant benchmark; treat a component as unsupported if removing it causes no reliable degradation in its predicted scenario.
- **Hypothesis:** Explicit credit assignment to individual memories reduces harmful serving compared with assigning one response outcome to every served memory.
  - Baseline: The paper’s shared-outcome utility update using the same initial forecasts, retrieval candidates, agent, and context budget.
  - Primary metric: Harmful rate against No Memory, accompanied by net utility and task accuracy to detect over-pruning.
  - Stop condition: Reject the new updater if harmful rate does not decrease or if its reduction is accompanied by a predeclared unacceptable loss in net utility or task accuracy.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:23:50.323091+00:00`
- Document SHA-256: `dd23bcea3b878bbf190d7f37b65361c799274c348098922fee15877c53b89992`
- Metadata SHA-256: `1361741530135cebe5b927260843b83fe708daec080d7abf6d8306978c4cfd07`
- Blocks: 131
- Deterministic repair attempts: 0
