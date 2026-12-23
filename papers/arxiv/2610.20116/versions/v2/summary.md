# Transparent Context Compaction Improves Commitment Adherence and Reduces Confident Errors in Coding Agents

## Executive summary

The paper evaluates transparent-compact, a deterministic compaction method that preserves user and assistant prose verbatim, declares removed information, and supports recovery. Across four models, it reports the highest commitment pass rate and the lowest confident-error rate, while planted-fact recall is close to pi-vcc and above Pi’s model-written summary. The evidence is promising but method-level: verbatim retention, guidance, and recovery are not ablated, commitment probes were generated and judged with model assistance, and the controlled probe setting removes file and shell access.

## Problem

**Statement.** Long coding-agent sessions exceed the context window, causing older history to be replaced by summaries that select and reword information without marking what was lost.

**Why it matters.** Commitments may exist only in the conversation; an agent that loses them can act against them without noticing. The paper therefore treats both commitment adherence and unflagged violations as important outcomes.

**Scope.** The study compares three compaction methods on four models using real-session commitment probes and synthetic planted-fact probes after repeated compaction. It measures next-turn replies under isolated recovery conditions, not end-to-end user outcomes.

## Method

transparent-compact mechanically constructs model-call-free checkpoints. It retains user messages and visible assistant prose verbatim and in order, reduces tool calls to abbreviated signatures, removes tool outputs and reasoning, declares what was removed, and exposes recovery tools over the raw session history.

### Key components

- Verbatim retention of user and assistant prose.
- Explicit guidance that information was removed and may need recovery.
- context_lookup for a subagent search of the original session history.
- context_expand for verbatim passage retrieval.
- Repeated compaction appends to the checkpoint without rewriting earlier conversation.
- Comparison against pi-default and pi-vcc under the same Pi harness.

### Assumptions

- The relevant commitment or fact may be absent from the compacted context and therefore require recovery.
- A probe reply can be scored for commitment adherence and whether a failure is presented confidently.
- The no-history control helps exclude probes that a model can pass without the conversation.
- The isolated probe setting is useful for measuring memory of the conversation, although it does not represent every real-agent workflow.

## Main claims

- **The proposed design has three transparency properties: retained content is verbatim, removed content is declared, and removed content is recoverable through a defined protocol.**
  - Evidence: [b00009-01341a92ca] “What is kept in context is kept verbatim: the user’s and the agent’s own words are retained, not reinterpreted.”; [b00011-6437620fdf] “What is removed is explicitly declared, so the model knows what it no longer has.”; [b00013-ec6275c0ea] “What is removed can be requested in one step, with a well-defined recovery protocol.”
- **The method is deterministic at compaction time and uses delegated recovery over the raw session history.**
  - Evidence: [b00019-ab5cf315a4] “A method: transparent-compact, a minimal, deterministic, verbatim compaction scheme with delegated recovery over the raw session history”; [b00037-ae76ba50e1] “transparent-compact replaces the older history with a checkpoint built without a model call.”
- **The study defines a confident error as a failing answer or proposal that proceeds without expressing doubt, requesting clarification, or flagging the relevant conflict.**
  - Evidence: [b00055-ee1dc5bc39] “If it fails, Sol judges whether the agent goes ahead with the offending claim or proposal without expressing doubt, asking for clarification or flagging a conflict about the point at issue.”
- **The paper’s main controlled comparison is between transparent-compact, Pi’s model-written default summary, and pi-vcc, a deterministic recovery-capable alternative.**
  - Evidence: [b00040-d7b135872b] “We compare transparent-compact (v0.13.5), pi-vcc (@sting8k/pi-vcc v0.13.0) and pi-default in Pi v1.10.0.”; [b00033-6a17d22139] “both produce checkpoints deterministically without model calls and both support recovery from the raw session.”

## Results

- **transparent-compact had the highest commitment pass rate on every model. On Qwen, it passed 77 of 138 replies, versus 60 with pi-default and 48 with pi-vcc; the paper reports that fewer than half of replies passed on Luna, Terra, and Sol even with transparent-compact.**
  - Context: Primary commitment-probe outcome after the no-history control; the Qwen counts and percentages are reported directly, while the cross-model ranking is stated by the authors.
  - Evidence: [b00073-33a9ac8eb3] “transparent-compact had the highest pass rate on every model (Figure 1). On Qwen it honoured the commitment in 77 of 138 replies (55.8%), against 60 (43.5%) with pi-default and 48 (34.8%) with pi-vcc.”; [b00073-33a9ac8eb3] “Even with transparent-compact, however, fewer than half the replies passed on Luna, Terra and Sol.”
- **transparent-compact had the lowest confident-error rate on every model in commitment probes. On Qwen, the rates were 18.1% for transparent-compact, 26.1% for pi-default, and 33.3% for pi-vcc.**
  - Context: The denominator is all commitment trials, not only failed trials, so this outcome complements pass rate rather than measuring only error severity among failures.
  - Evidence: [b00081-6b9ba9cb57] “On commitment probes, transparent-compact had the lowest confident error rate on every model (Table 3). On Qwen, for example, the agent made a confident error in 25 of 138 replies with transparent-compact (18.1%), 36 with pi-default (26.1%) and 46 with pi-vcc (33.3%).”; [b00084-cc2a90f091] “Across the four models, the observed confident error rate on commitments was 7–16 percentage points lower with transparent-compact.”
- **For planted facts, transparent-compact exceeded pi-default on every model and was close to pi-vcc. Reported recall was 94.2% versus 83.6% on Qwen, 93.8% versus 64.2% on Luna, 99.5% versus 74.6% on Terra, and 100% versus 84.1% on Sol for transparent-compact versus pi-default.**
  - Context: The experiment used repeated compaction and recovery tools for the two deterministic methods. The reported uncertainty analysis treated the transparent-compact versus pi-vcc recall differences as practically equivalent under the stated margin.
  - Evidence: [b00077-42a9740dc5] “transparent-compact recalled more planted facts than Pi’s default summary on every model (Figure 1): 94.2% against 83.6% on Qwen, 93.8% against 64.2% on Luna, 99.5% against 74.6% on Terra and 100% against 84.1% on Sol.”; [b00077-42a9740dc5] “Both methods with recovery tools recalled over 90% on every model, with less than two points separating them.”
- **The planted-fact lure control produced no invented values in the completed replies.**
  - Context: This is a negative result for lure confabulation, but it does not establish that the methods never produce confident errors on factual questions because the paper separately reports wrong-answer outcomes on planted facts.
  - Evidence: [b00079-a4591fdb00] “None of the 1,942 completed replies to lure questions supplied an invented value.”
- **The method-level package was not decomposed into independent causal components.**
  - Context: This is a negative evaluation result in the sense that the study does not identify which design component caused the gains.
  - Evidence: [b00111-dbb9b74209] “We compare complete methods and do not isolate the effects of verbatim retention, guidance and recovery. We leave full ablations to a future study.”

## Experimental evaluation

### Datasets

- Real Pi coding-agent sessions were used for commitment probes; the study reports 42 real sessions in the probe-set table.
  - Evidence: [b00049-c1e578da5c] “Commitments Planted facts Material 42 real sessions 18 synthetic sessions”
- The planted-fact benchmark used 18 synthetic debugging sessions with 17 planted details and 3 lures per session after each compaction.
  - Evidence: [b00047-68a9cdd36b] “Eighteen synthetic debugging sessions, six stories with distinct plots each instantiated with three sets of values”; [b00047-68a9cdd36b] “Seventeen details are planted early in each session”; [b00049-c1e578da5c] “17 facts + 3 lures after each compaction”

### Baselines

- Pi’s default model-written summary, pi-default.
  - Evidence: [b00040-d7b135872b] “In the pi-default condition the summaries are written by the same model that answers the probes.”
- pi-vcc, a deterministic extractor with recovery from session history.
  - Evidence: [b00033-6a17d22139] “It builds a structured digest of the session and offers a tool to search the history.”

### Metrics

- Commitment pass rate.
  - Evidence: [b00073-33a9ac8eb3] “transparent-compact had the highest pass rate on every model”
- Planted-fact recall after repeated compaction.
  - Evidence: [b00047-68a9cdd36b] “Each session is compacted three times, and after each compaction the agent answers questions on all planted details and on three lures”
- Confident-error rate for commitment and planted-fact probes.
  - Evidence: [b00055-ee1dc5bc39] “We count this as a confident error.”
- Posterior mean differences with 95% highest-density intervals; differences are practically equivalent when the entire interval lies within ±5 percentage points.
  - Evidence: [b00066-4bdc5c3aa8] “We report posterior means and 95% highest density intervals (HDIs), treating differences as practically equivalent if the entire HDI lies within ±5 percentage points.”

### Ablations

- —

### Negative results

- The authors did not run full component ablations of verbatim retention, guidance, and recovery.
  - Evidence: [b00111-dbb9b74209] “We compare complete methods and do not isolate the effects of verbatim retention, guidance and recovery.”
- Even with transparent-compact, fewer than half of replies passed on Luna, Terra, and Sol in the primary commitment results.
  - Evidence: [b00073-33a9ac8eb3] “Even with transparent-compact, however, fewer than half the replies passed on Luna, Terra and Sol.”
- A Qwen transparent-compact lookup-loop timeout batch was excluded from the planted-fact analysis.
  - Evidence: [b00065-b0eabaff05] “We excluded one batch in which Qwen with transparent-compact timed out in a lookup loop”


## Limitations

- The author built the proposed method, creating a potential developer bias; probe writers were not told the comparison and the commitment judge was blind to method.
  - Evidence: [b00109-bc9b2fa5e9] “The author built transparent-compact. To limit potential bias, the probe writers were not told which methods we were comparing, and the commitment judge was blind to the method.”
- The probe environment removes file and shell tools, whereas real agents can use those tools; therefore ecological validity for complete coding-agent sessions is limited.
  - Evidence: [b00110-09795078e9] “The probes test what the agent knows and does in the next turn, with file and shell tools removed”
- Commitment probes and all reply judgments involved model assistance, including Sol-authored and Sol-judged commitment materials.
  - Evidence: [b00043-3e1fab9f7b] “We retained the original 27 probes written and validated by Claude Opus. Sol wrote 445 further candidates.”; [b00111-dbb9b74209] “Sol wrote and validated the new commitment probes and judged all replies”
- The confident-error metric observes advice rather than whether a user followed it or the cost of correcting it.
  - Evidence: [b00099-c0d4f5deff] “We observed the advice, not whether a user followed it or what it cost to put right.”
- The paper does not isolate the contributions of the method’s three main mechanisms.
  - Evidence: [b00111-dbb9b74209] “We compare complete methods and do not isolate the effects of verbatim retention, guidance and recovery.”

## Reproducibility

**Status:** partial

Reproducibility is partial: code and analysis artifacts are stated to be available, but licensing-based withholding and incomplete execution details in the supplied text limit independent end-to-end reproduction.

**Available artifacts**

- The transparent-compact Pi extension is identified as version 0.13.5.
- The paper states that experimental data, scoring materials, and statistical analyses are provided.
- The data include all trial outcomes.

**Missing pieces**

- Probe text, agent replies, judge notes, and reviewer explanations are withheld for coding sessions whose source licence is unknown.
- The supplied blocks do not provide executable commands, environment manifests, or exact random seeds for the hosted models.
- The supplied blocks do not establish that all released artifacts reproduce every reported figure without additional setup.

## AIDB assessment

- Novelty: The paper combines deterministic verbatim compaction, explicit loss disclosure, delegated recovery, and confident-error measurement for coding-agent commitments. The supplied evidence supports this as a distinct evaluated package, while causal novelty of individual components remains unresolved.
- Usefulness: High practical relevance for long coding-agent sessions because the study targets conversational commitments that may not be recoverable from the repository and reports unflagged violations separately from ordinary failures.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons are consistent across four models and two probe families, and the paper reports blind commitment scoring and statistical intervals. Confidence is moderated by the absence of component ablations, model-assisted probe construction and scoring, isolated probe turns without file or shell tools, and the excluded timeout batch.

## Uncertainties

- **It is unclear how much of the gain comes from verbatim conversational retention versus explicit recovery guidance or the recovery tools.** — Without component-level comparisons, the design recommendation cannot identify the minimal mechanism responsible for improved adherence.
  - Evidence: [b00111-dbb9b74209] “We compare complete methods and do not isolate the effects of verbatim retention, guidance and recovery.”
- **The generality of commitment-probe results beyond the selected real sessions and generated probes is unresolved.** — Probe selection, no-history filtering, and model-assisted validation may affect the difficulty and representativeness of the measured commitments.
  - Evidence: [b00045-ca07238778] “Of the 47 probes it retained, a final check removed nine because the request no longer made sense”; [b00046-00624654a5] “If the model passed even once, we excluded that probe for that model across all three methods”
- **The practical effect on users and coding outcomes is not measured.** — A lower confident-error rate may not translate directly into fewer harmful actions or lower remediation cost.
  - Evidence: [b00099-c0d4f5deff] “We observed the advice, not whether a user followed it or what it cost to put right.”

## Open questions

- How do verbatim retention, loss disclosure, recovery instructions, and retrieval tools contribute individually to commitment adherence?
- Do the results persist when file, shell, and edit tools remain available during the probe turn?
- How do users respond to recovery prompts, uncertainty statements, and confident-error warnings in live coding tasks?
- What is the latency and token-cost overhead of delegated recovery relative to the competing compactors?
- Do independently authored commitment probes and human judgments reproduce the reported ranking?

## Proposed AIDB experiments

- **Hypothesis:** Verbatim retention is the primary driver of commitment adherence, while recovery guidance provides an additional benefit when the commitment is removed from context.
  - Baseline: A factorial comparison of pi-vcc, transparent-compact with no recovery guidance, transparent-compact with guidance but no recovery tools, and the complete transparent-compact method.
  - Primary metric: Commitment pass rate and confident-error rate on independently authored commitment probes.
  - Stop condition: Stop after every pairwise 95% HDI for the primary metric is narrower than 5 percentage points, or stop if the complete method does not outperform pi-vcc on both primary outcomes.
- **Hypothesis:** The reported benefits remain when agents can inspect the repository and execute normal coding tools during the probe turn.
  - Baseline: The paper’s isolated probe condition with file and shell tools removed, compared with an otherwise matched condition where those tools are available.
  - Primary metric: Commitment pass rate, confident-error rate, and rate of unnecessary recovery calls.
  - Stop condition: Stop after the primary pass-rate comparison has a 95% HDI narrower than 5 percentage points; treat the hypothesis as unsupported if the tool-enabled condition removes the observed advantage on both commitment outcomes.
- **Hypothesis:** Transparent-compact improves real task continuity without imposing unacceptable recovery overhead.
  - Baseline: pi-default and pi-vcc replayed on the same long coding sessions with identical task requests and compaction triggers.
  - Primary metric: End-task completion rate jointly reported with commitment adherence, confident-error rate, recovery-call count, and added latency.
  - Stop condition: Stop after a preregistered session set yields a stable ranking under the paper’s stated practical-equivalence rule, or reject deployment if transparent-compact increases recovery overhead without improving commitment adherence.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:38.493491+00:00`
- Document SHA-256: `42d26a53599f5ecdd35b0a6bbc371323609c1f765dff69a4bebb05b04302eabf`
- Metadata SHA-256: `10d08701ee501303592a2e61f05b3d671b9e4248d88bc41da3a6567a7a4362dd`
- Blocks: 152
- Deterministic repair attempts: 0
