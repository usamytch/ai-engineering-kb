# Recoverable Context Compression for Long-Horizon LLM Agents

## Executive summary

The paper introduces Context Bookmarking (CB), a training-free context-management framework that stores removed content under deterministic typed pointers and restores it verbatim with a single load operation. In 32K-context experiments, CB achieved the best result on all four benchmarks and gained most on ephemeral tasks: it exceeded Observation Masking by 5.6 percentage points on TerminalBench 2 and Context-Folding by 3.9 points on BrowseComp-Plus. It also exceeded 200K ReAct on Verified, TerminalBench 2, and BrowseComp-Plus. The evidence supports recoverability as a useful mechanism for long-horizon agents, but the main results are single runs, summaries remain lossy, and performance depends on models following the branch/load protocol.

## Problem

**Statement.** Long-horizon agents accumulate tool-use histories until they exceed the available context window. Compression reduces the active history but can permanently remove observations, while approximate memory retrieval may fail to reproduce exact details needed for subsequent actions.

**Why it matters.** The paper argues that exact recovery matters for observations such as search results, build logs, file paths, line numbers, and error messages, especially when the environment cannot reproduce them after compression.

**Scope.** The study evaluates Context Bookmarking on SWE-bench Verified, SWE-bench Pro, TerminalBench 2, and BrowseComp-Plus, primarily with Claude Sonnet 4.5 at a 32K input-context budget.

## Method

Context Bookmarking compresses active context while writing every removed item to a bookmark store under a deterministic typed pointer. The active context retains the pointer, and the agent can call load to recover the stored content verbatim.

### Key components

- Branch isolation places self-contained subtasks in separate sub-contexts.
- A progressive four-stage cascade first masks branch observations, then summarizes branch transcripts, then masks main-context observations, and finally summarizes the main context.
- Typed pointers encode the source and output type, such as search, read, test, edit, or other command results.
- The load(id) interface supports observation-level, branch-level, and main-transcript recovery.
- Stage 0 is deterministic and requires no LLM call; later stages run only when additional space is needed.

### Assumptions

- The agent can follow the branch, return_branch, and load tool protocol.
- Pointers remain visible enough in active summaries for the agent to request the needed content.
- Exact recovery from the bookmark store is more reliable than approximate search or re-executing a tool call.
- The benchmark harnesses and model settings provide a meaningful comparison of context-management strategies.

## Main claims

- **The paper claims that CB combines bounded active context with exact recoverability through deterministic pointers.**
  - Evidence: [b00003-c5ba426bd6] “CB compresses in a progressive cascade that removes content in order of increasing semantic cost. Each removed observation remains accessible through a deterministic pointer that a single load call resolves.”
- **The paper defines recoverability as restoring removed content from the store without additional environment interaction.**
  - Evidence: [b00054-9d3f328d4a] “A compression function is recoverable when the agent can restore every removed piece from the store without additional environment interaction:”; [b00056-a2bbaea884] “The criterion requires recovery from the store, not from the environment.”
- **The cascade prioritizes cheaper-to-recover content before more lossy compression.**
  - Evidence: [b00040-07146137a2] “It removes the content that is cheapest to recover before resorting to lossier compression, and compresses finished branches before the still-evolving main context.”
- **The paper attributes the largest gains to benchmarks with ephemeral observations.**
  - Evidence: [b00013-89cba38871] “CB leads the strongest irrecoverable baseline on every benchmark, by 1.2 and 0.1 percentage points (pp) on Verified and Pro and by 5.6 and 3.9 pp on TB2 and BC-Plus, whose observations are ephemeral.”
- **The paper claims a cost advantage over the strongest irrecoverable baseline on every benchmark.**
  - Evidence: [b00019-1abaafb72d] “CB costs less than the strongest irrecoverable baseline on every benchmark, since it recovers removed content through pointers instead of re-exploring and does not rewrite its context at every step.”

## Results

- **At 32K, CB had the highest resolve rate on all four reported benchmarks: 72.6 on Verified, 49.2 on Pro, 48.3 on TB2, and 73.4 on BC-Plus.**
  - Context: These are the primary 32K results in the paper’s comparison table.
  - Evidence: [b00068-6185a188bd] “Context Bookmarking 32K 72.6 49.2 48.3 73.4”
- **On TerminalBench 2, CB exceeded the strongest irrecoverable baseline by 5.6 percentage points and exceeded Summarization and Context-Folding by 13.5 and 18.0 percentage points.**
  - Context: The paper reports these paired comparisons and states that the latter comparisons had p≤0.008.
  - Evidence: [b00099-ee00cf64ed] “On TerminalBench 2 it leads the strongest irrecoverable baseline, Observation Masking, by 5.6 pp, and over Summarization and Context-Folding by 13.5 and 18.0 pp (p≤0.008).”
- **On BrowseComp-Plus, CB exceeded Context-Folding by 3.9 percentage points and Summarization by 4.0 percentage points, with both comparisons reported at p≤0.008.**
  - Context: BrowseComp-Plus is described as an ephemeral benchmark in which retrieved passages are observed once.
  - Evidence: [b00099-ee00cf64ed] “On BrowseComp-Plus, it outperforms the strongest baseline, Context-Folding, by 3.9 pp, and Summarization by 4.0 pp (both p≤0.008).”; [b00079-b7621c022c] “Each retrieved passage is observed once, and the only way to see it again is to issue a query that brings it back.”
- **With a 32K context, CB exceeded 200K ReAct by 1.4 percentage points on Verified, 4.5 on TB2, and 17.6 on BC-Plus, while remaining competitive on Pro.**
  - Context: The comparison is against the unmanaged ReAct reference at its native 200K window.
  - Evidence: [b00100-6bc7e70dcf] “At 32K, our method exceeds ReAct at 200K by 1.4, 4.5, and 17.6 pp on Verified, TB2, and BC-Plus and is competitive on Pro (Table 2).”
- **The component ablation on BC-Plus increased from 69.5 for the branch-only Context-Folding variant to 72.8 with branch plus load, and to 73.4 with the full branch, cascade, and load configuration.**
  - Context: The ablation is reported at 32K on Verified and BC-Plus.
  - Evidence: [b00114-9d44ec5078] “The “+ branch” row is our Context-Folding baseline, which scores 69.5 on BC-Plus”; [b00114-9d44ec5078] “In “+ branch + load”, each branch writes its own summary with item IDs that load resolves, without Stage 0 masking or the cascade. It reaches 72.8%, and the full CB 73.4%.”
- **Replacing deterministic load with embedding search, BM25 search, or re-running the stored tool call reduced BC-Plus resolve rate to 69.4, 71.9, and 71.7, respectively, versus 73.4 for CB.**
  - Context: The paper presents this as evidence that addressable deterministic recovery is important relative to approximate retrieval or re-execution.
  - Evidence: [b00117-1d4fe9ed38] “replacing load with embedding or BM25 search over the same store scores 69.4 and 71.9, and re-running the stored tool call scores 71.7, against 73.4 for CB.”

## Experimental evaluation

### Datasets

- SWE-bench Verified: 500 instances from 12 Python repositories; success requires previously failing tests to pass without breaking existing ones.
  - Evidence: [b00073-ebe74b51e8] “A human-validated set of real GitHub issues from 12 Python repositories, with 500 instances.”
- SWE-bench Pro: a 731-instance split requiring reasoning across multiple files.
  - Evidence: [b00075-8868dfe799] “evaluated on the 731-instance split”
- TerminalBench 2: 89 multi-step CLI tasks across software engineering, ML, security, and system administration.
  - Evidence: [b00077-2e64ef4536] “89 multi-step CLI tasks across software engineering, ML, security, and system administration.”
- BrowseComp-Plus: a fixed 100K-document corpus with 830 evaluation instances.
  - Evidence: [b00079-b7621c022c] “over a fixed 100K-document corpus, with 830 evaluation instances.”

### Baselines

- Summarization, Observation Masking, Context-Folding, and unmanaged ReAct at 200K and 32K.
  - Evidence: [b00081-2fddb611df] “We compare CB against three irrecoverable strategies and one unmanaged reference.”; [b00088-bc057536ba] “We run it at the model’s native 200K window and at 32K”
- Additional BC-Plus recovery comparisons used embedding search, BM25 search, re-running the stored call, and revisitable references.
  - Evidence: [b00090-b238e85af0] “with embedding search as in A-MEM (Xu et al. 2025), BM25 search, re-running the stored call, and a store of references that Summarization can revisit.”

### Metrics

- Primary metric: resolve rate (%) against each benchmark’s official denominator, with missing evaluations counted as failures.
  - Evidence: [b00097-23b6859428] “Evaluation uses the resolve rate (%) against each benchmark’s official denominator, with missing evaluations counted as failures.”
- Efficiency metrics: mean USD per instance, successful load calls, and tool calls.
  - Evidence: [b00103-4cc548cfb8] “$ is mean USD per instance, Ld is the mean number of successful load calls in the main context, and Ops is the mean number of tool calls”
- Statistical comparison: exact paired McNemar tests.
  - Evidence: [b00206-052758b8b6] “We therefore compare methods with paired exact McNemar tests.”

### Ablations

- Component ablation removes or adds branch isolation, the cascade, and load.
  - Evidence: [b00116-fa94168064] “Component ablation on Verified (Ver) and BC-Plus (BC+) at 32K.”
- Recovery-mechanism ablation replaces load with embedding search, BM25 search, and re-execution.
  - Evidence: [b00117-1d4fe9ed38] “replacing load with embedding or BM25 search over the same store scores 69.4 and 71.9, and re-running the stored tool call scores 71.7”

### Negative results

- CB did not dominate every comparison: on persistent benchmarks the gaps were narrower, and a baseline could be cheaper per solved task on benchmarks other than Verified.
  - Evidence: [b00110-4dc57450ad] “On the persistent benchmarks, CB, Summarization, and Context-Folding stay within 1.8 pp”; [b00105-79e6f9d0dc] “on the other benchmarks a baseline costs less per solved task.”
- Recovery is not sufficient when the model fails to call load or loads an item but still answers incorrectly.
  - Evidence: [b00106-de1f8beead] “Of the 221 tasks that CB failed, 19% opened such a page but never loaded it, and 44% loaded one but still answered wrongly.”
- Long-context performance can decline at larger budgets; both CB and baselines drop on BC-Plus at long budgets.
  - Evidence: [b00112-75318a7acc] “Both drop at long budgets, consistent with recall degradation at very long context”


## Limitations

- The active summaries remain lossy, so successful recovery depends on summaries exposing useful pointers and the model choosing to load them.
  - Evidence: [b00213-f4463b61c8] “The bookmark store makes removed observations recoverable, but the summaries that remain in active context are still LLM-generated and lossy.”
- The method depends on tool-following behavior and may provide little benefit when the model does not follow the branch and load protocol.
  - Evidence: [b00215-dc005dccdd] “A model that does not follow the branch and load tool protocol gains little from it”
- The persistent code benchmarks may understate the value of recoverability because files can often be re-read.
  - Evidence: [b00217-18c2478653] “In coding benchmarks, files remain on disk and can often be re-read even if an old observation was compressed.”
- Some load semantics are not fully lossless in the reported implementation: long outputs may be cut and file-read IDs may re-read the current workspace file.
  - Evidence: [b00195-a4843cd18a] “a long output is returned cut to at most 2,000 characters and 50 lines, and a file-read ID re-reads the file from the workspace.”
- Main results are single runs, so residual run-to-run variance remains.
  - Evidence: [b00097-23b6859428] “Main results are single runs at temperature 0, which reduces but does not eliminate run-to-run variance.”

## Reproducibility

**Status:** partial

The procedural description is unusually detailed and likely sufficient to reconstruct the framework conceptually, but exact reproduction remains incomplete because implementation artifacts, raw outputs, and repeated-run results are not stated.

**Available artifacts**

- The paper provides method details, pointer formats, tool interfaces, numerical settings, evaluation harness descriptions, and reusable prompt templates.
- The appendices specify temperature, budgets, branch limits, compression thresholds, and benchmark-level evaluation rules.

**Missing pieces**

- No code repository, executable implementation, model weights, or raw per-instance predictions are supplied in the provided blocks.
- The main experiment uses a proprietary model accessed through Amazon Bedrock.
- The paper does not provide repeated-seed aggregates for the primary results.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines progressive context compression with deterministic pointer-based restoration and explicitly frames recoverability as a criterion.
- Usefulness: High for long-horizon tool-use agents whose observations are ephemeral or expensive to reproduce. The strongest gains occur on TerminalBench 2 and BrowseComp-Plus, while persistent coding tasks show smaller differences.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, component ablations, and alternative-recovery tests support the central mechanism. Confidence is moderated by single-run primary results, dependence on tool-following behavior, incomplete implementation artifacts, and load semantics that can truncate or re-read content in some settings.

## Uncertainties

- **The contribution of deterministic pointers versus improved prompting or branch organization is not fully isolated across all benchmarks.** — The full method changes several interacting components, and the ablation shows incremental effects but does not establish a complete causal decomposition.
  - Evidence: [b00114-9d44ec5078] “Table 5 decomposes our framework into branch isolation, load, and the progressive cascade.”
- **The magnitude and stability of gains across random seeds and model temperatures are unresolved.** — The main results are single runs, and temperature 0 does not eliminate variance.
  - Evidence: [b00097-23b6859428] “Main results are single runs at temperature 0, which reduces but does not eliminate run-to-run variance.”
- **It is unclear how performance changes for models that are weaker at planning branches or selecting pointer IDs.** — The method’s benefit depends on protocol adherence and pointer selection.
  - Evidence: [b00215-dc005dccdd] “CB relies on the model to open branches and to name the pointers it needs.”

## Open questions

- How robust are the reported gains over repeated runs and across additional model families?
- How should load behave when stored observations are longer than the remaining context budget?
- Can pointer exposure or automatic load selection reduce failures where the model opens a relevant page but does not load it?
- What are the memory-storage and latency trade-offs when the bookmark store grows substantially?
- Does CB retain its advantage when compared with fully implemented trained policies rather than a training-free Context-Folding reimplementation?

## Proposed AIDB experiments

- **Hypothesis:** CB’s advantage on ephemeral observations persists across repeated runs and models, while its advantage is smaller on persistent tasks.
  - Baseline: Summarization, Observation Masking, Context-Folding, and 200K ReAct evaluated on the same instances and models.
  - Primary metric: Mean resolve rate with confidence intervals across repeated runs.
  - Stop condition: Stop if CB fails to exceed the strongest irrecoverable baseline on ephemeral benchmarks or if its confidence interval overlaps the baseline by a practically negligible margin defined before testing.
- **Hypothesis:** Deterministic pointer addressing is more important than branch organization or generic retrieval.
  - Baseline: Full CB, CB with embedding search, CB with BM25, CB with re-execution, and CB with branch-only summaries.
  - Primary metric: Resolve rate and exact-recovery accuracy on deliberately ephemeral observations.
  - Stop condition: Stop if deterministic load does not outperform every non-addressable recovery mechanism on the preregistered primary metric.
- **Hypothesis:** Improved pointer-selection assistance reduces failures caused by not loading relevant observations without materially increasing cost.
  - Baseline: Original CB prompting and tool interface.
  - Primary metric: Resolve rate, relevant-page load rate, and USD per solved task.
  - Stop condition: Stop if the intervention does not increase resolve rate or if cost per solved task rises beyond a preregistered threshold.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:16.618191+00:00`
- Document SHA-256: `b95f1f525ab08e659c1b2ebfb2e25ebd491bf339c1e7bcf862d1217f6ba31e84`
- Metadata SHA-256: `0379504f9942389db814821ff089b7b48579eb16fd35ba80b5c8546604cc77b2`
- Blocks: 237
- Deterministic repair attempts: 0
