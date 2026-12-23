# Testing Context Compression for Long AI Agent Runs: An Evidence-Retention Benchmark

## Executive summary

This paper proposes evaluating context compressors by the decisive evidence they preserve, separately from answer quality, at matched material savings. Across 17 cases and 1,630 runs, retention varied from none to all at similar savings, and the best method depended on evidence structure. Positional truncation worked well on recurring identifiers in agent traces but failed on unique middle evidence; structured preservation helped nested records; no tested compressor retained more than about two thirds of dispersed prose facts. Model-written summaries introduced unsupported identifiers in traces. The protocol is unusually auditable and released, but external validity is limited by small, partly authored case groups, one trace source, single-turn answering, possible training-data exposure, and confounded model-tier settings.

## Problem

**Statement.** The paper addresses the mismatch between token savings and evidence preservation: “Task success is the right criterion in the end, but a success rate averaged over tasks does not say which evidence was lost” (b00010-67ef8d3418).

**Why it matters.** Evidence removed before an agent answers can make the answer incomplete or harder to audit: “a success rate averaged over tasks does not say which evidence was lost, on which material” (b00010-67ef8d3418).

**Scope.** The benchmark evaluates text-to-text context-input compression, with agents answering in one turn from compressed material; the paper explicitly distinguishes this from in-loop compaction and states that “our main experiment evaluates context-input compression” (b00011-756302ff0f).

## Method

Each case contains working material, a task, a gold set of evidence phrases and answer elements. A compressor shortens the material, an agent answers from the result, and the study scores evidence retention separately from answer coverage and combined quality. The design uses matched average savings, case-level analysis, blind judges, human review, and a frozen workload taxonomy.

### Key components

- The benchmark uses 17 cases: nine short cases and eight public coding-agent traces. The short cases contain 63 evidence phrases and the traces 32: “The nine short cases carry 63 evidence phrases and the eight traces 32” (b00039-578648b9c8).
- Conditions include full context, edge truncation, keyword filtering, selective filtering, structured preservation, LLMLingua-2, and model-written summaries; batch 2 adds a keyword-aware summary. The budget is described as “⌊0.35​T⌋ tokens” with a cap of 1,200 on traces (b00046-e2f932fbac).
- Batch 1 is a full matrix over nine cases, five conditions, two runners and three repetitions, totaling 270 runs; batch 2 uses 17 cases, eight conditions and five repetitions, totaling 1,360 runs (b00037-89d65278bf).
- Retention is phrase-level verbatim containment in compressed context; answer coverage is based on lexical overlap with answer elements; quality averages retention and answer coverage. The paper states “R is a property of the compressed context and A of the answer” (b00064-488c3c204e).
- Answers are rescored by blind language-model judges, with a calibration judge and two human raters reviewing a sample. The paper reports that the sample contained 80 answers and 327 elements (b00067-d9a11e7570).
- The statistical unit is the case, with bootstrap intervals, paired contrasts, Wilcoxon tests with Holm adjustment, mixed-effects models, a generalized estimating equation, and analyses correlating answer scores with retention (b00069-d4265b5a76).

### Assumptions

- The gold evidence phrases represent the decisive evidence needed by an answer; for trace cases, they are derived by a rule from changed files, a visible test, the first error line and a removed line (b00043-8e2f44be7e).
- Verbatim phrase survival is a meaningful primary retention construct, but the authors acknowledge that it undercounts rewritten phrases and therefore also report fuzzy retention (b00064-488c3c204e).
- The compressed context is the relevant experimental input because each runner answers in one turn; the paper calls this a worst-case design because removed evidence cannot be recovered during that step (b00112-c311567c29).

## Main claims

- **At matched savings, token reduction alone does not determine evidence retention.**
  - Evidence: [b00082-bcca5f5aa5] “At a matched budget savings did not predict retention: across the 102 compress-only cells”
- **The method that works best depends on where decisive evidence occurs.**
  - Evidence: [b00082-bcca5f5aa5] “High savings kept the evidence when the method’s selection rule matched the form of the evidence”; [b00083-9652c44d01] “Where the evidence is dispersed through prose without markers, no compressor kept more than about two thirds”
- **Evidence retention is strongly associated with the agent’s answer score, especially when identifiers survive.**
  - Evidence: [b00098-376e44889f] “the judged answer score rises with R (Spearman’s ρ 0.871 [0.662, 0.960]”; [b00098-376e44889f] “judges credited 0.929 of the elements whose identifier survived compression and 0.014 of those whose identifier was removed”
- **A model-written summary can introduce identifiers absent from the source trace.**
  - Evidence: [b00084-09e5b773ba] “137 of the 870 distinct identifier-like tokens in the eight summaries”; [b00084-09e5b773ba] “a constant, MIN_NUM_FORMS, that the trace of T1 never contains”
- **The benchmark’s practical recommendation is workload-dependent rather than a universal compressor ranking.**
  - Evidence: [b00103-4c5fd042ed] “No compressor was best in general.”; [b00103-4c5fd042ed] “Which method kept the evidence depended on where it sat and what marked it”

## Results

- **Across the short cases, compressing methods removed roughly two thirds of material, but retention differed widely by method and evidence group. The table reports 0.000 for edge truncation on marked material and 1.000 for keyword filtering and structured preservation; on dispersed facts, the best listed retention was 0.658 for keyword filtering and structured preservation, while traces favored edge truncation at 0.875 under the proportional budget.**
  - Context: This is the central controlled comparison at approximately matched material savings.
  - Evidence: [b00077-473d9f6a30] “Edge truncation 67 [63, 72] 0.000 0.500 0.270 0.875”; [b00077-473d9f6a30] “Keyword filter 68 [54, 92] 1.000 0.500 0.658 0.819”; [b00077-473d9f6a30] “Structured preservation 68 [54, 92] 1.000 1.000 0.658 0.819”
- **The positional baseline performed well on recurring identifiers in coding-agent traces: it kept seven of every eight evidence phrases under the proportional budget. Under the fixed cap of 1,200 tokens, however, no method retained half of the trace phrases; the best was the selective filter at 0.475.**
  - Context: The trace result is specific to eight public trajectories from one source and to the budget regime used.
  - Evidence: [b00084-09e5b773ba] “edge truncation kept seven of every eight evidence phrases under the proportional budget”; [b00078-4d108281a4] “Under the fixed cap of 1,200 tokens no method kept half of the trace phrases (best 0.475, selective filter)”
- **Answer quality tracked retention, but lexical scoring could over-credit generic wording. The batch-1 judged score had Spearman correlation 0.871 with retention; contexts retaining no evidence phrase produced an average score of 0.07 and never exceeded 0.44, while 123 of 138 answers from contexts retaining every phrase received full judge credit.**
  - Context: The evidence supports retention as a useful predictor while also motivating judge-based validation.
  - Evidence: [b00098-376e44889f] “Over the 270 batch-1 runs the judged answer score rises with R (Spearman’s ρ 0.871 [0.662, 0.960]”; [b00085-0ab8c601f1] “the 30 answers given from a context that kept no evidence phrase scored 0.07 on average and never above 0.44”; [b00085-0ab8c601f1] “123 of the 138 given from a context that kept every phrase received full credit from the judges”
- **The two batches reproduced the method order on shared cases under all four answering configurations, while changing the method shifted quality more than changing the answering configuration. The paper reports configuration shifts of at most 0.06 overall and method shifts of 0.16 to 0.62.**
  - Context: This supports robustness of relative method ordering on the overlap, but not complete separation of batch and configuration effects.
  - Evidence: [b00088-067c1002f2] “All four configurations ordered the five common methods identically”; [b00088-067c1002f2] “changing the tool and model shifted the overall quality by at most 0.06”; [b00088-067c1002f2] “changing the method moved it by 0.16 to 0.62”
- **Native compaction was measurable for Claude Code and retained 0.78 of gold phrases verbatim across 85 runs; answer coverage was 0.94 after compaction versus 0.99 without it. Automatic compaction retained 0.83 of phrases versus 0.68 for manual compaction, but the modes covered different cases.**
  - Context: This supporting arm is not directly comparable with the main Table 3 results because its modes cover different cases.
  - Evidence: [b00100-6ecd75498b] “Over all 17 cases, the summaries of 85 compaction runs kept about four fifths of the gold phrases verbatim (0.78)”; [b00100-6ecd75498b] “the answers after compaction were almost as complete as the 17 answers without it (0.94 against 0.99 of the answer elements)”; [b00100-6ecd75498b] “Automatic compaction kept more than the manual command (0.83 against 0.68 of the phrases verbatim)”

## Experimental evaluation

### Datasets

- Nine short cases: six authored fixtures and three frozen public excerpts from an incident feed, procurement registry and code-review platform. “The nine short cases carry 63 evidence phrases” (b00039-578648b9c8).
  - Evidence: [b00039-578648b9c8] “Six short cases are fixtures we wrote; three are frozen excerpts”
- Eight public trajectories of a coding agent on SWE-bench Verified, totaling 32 gold evidence phrases. “They are public trajectories of SWE-agent on SWE-bench Verified instances” (b00043-8e2f44be7e).
  - Evidence: [b00043-8e2f44be7e] “They are public trajectories of SWE-agent on SWE-bench Verified instances”

### Baselines

- Full context as the no-compression control and edge truncation as the positional baseline.
  - Evidence: [b00046-e2f932fbac] “Full context is the control. Edge truncation keeps the beginning and the end”
- Keyword filter, selective filter and structured preservation as deterministic rule-based methods; LLMLingua-2 and LLM summaries as model-based compressors.
  - Evidence: [b00046-e2f932fbac] “The keyword filter, the selective filter and structured preservation are deterministic rule-based methods”; [b00046-e2f932fbac] “LLMLingua-2 (34) and the two LLM summaries are model-based”
- Native compaction arm for Claude Code and Codex CLI, with Codex’s summary unavailable for inspection because it was encrypted.
  - Evidence: [b00054-29b11d814c] “its compaction summary is server-encrypted”

### Metrics

- Material savings, defined from token counts of original and compressed contexts.
  - Evidence: [b00058-cad8385f24] “Savings is distinct from the runner’s token accounting”
- Verbatim evidence retention R, fuzzy retention Rf, lexical answer coverage A, judge answer score, and combined quality Q=(R+A)/2.
  - Evidence: [b00059-a4468289f6] “R=|{g∈Ge:fold⁡(g)⊑fold⁡(C′)}|/|Ge|”; [b00064-488c3c204e] “we also report fuzzy retention Rf”; [b00061-5a817d7ea3] “A=|{a∈Ga:cov⁡(a,y)≥0.55}|/|Ga|”; [b00063-1a19147a19] “Q=(R+A)/2”
- Blind-judge reliability and agreement metrics, including Krippendorff’s alpha, weighted kappa, Spearman correlation and Bland–Altman limits.
  - Evidence: [b00067-d9a11e7570] “We report the judges’ agreement with each other and with the lexical score (Krippendorff’s α”

### Ablations

- The lexical rule was rerun across 24 threshold variants; the method order remained stable, although score levels and over-credit changed.
  - Evidence: [b00097-2b9a170adb] “across 24 variants of the rule, full context ranked first and edge truncation last in every one”
- Gold-blind filter sensitivity checks used task-statement keywords and random lines at the same budget.
  - Evidence: [b00044-ae7faed6a3] “Section S9 reruns both filters with keywords taken from the task statement alone and against random lines at the same budget”
- The study compared proportional and fixed-cap budgets on traces, and compared automatic with manual native compaction.
  - Evidence: [b00078-4d108281a4] “Under the fixed cap of 1,200 tokens no method kept half of the trace phrases”; [b00100-6ecd75498b] “Automatic compaction kept more than the manual command”

### Negative results

- No tested compressor retained more than about two thirds of dispersed prose facts.
  - Evidence: [b00083-9652c44d01] “no compressor kept more than about two thirds”
- The model-written-summary prediction for dispersed facts failed, with or without the keyword list.
  - Evidence: [b00108-849d689ac6] “the prediction that a model-written summary would do best on dispersed facts failed”
- Of six frozen predictions, one held as written, two held only for answer quality, one was inconclusive and two did not hold.
  - Evidence: [b00090-205d4db269] “one held as written, two held for answer quality but not for retention, one was inconclusive and two did not hold”
- The model’s own account of lost evidence matched measured loss in only 35 of 85 native-compaction runs.
  - Evidence: [b00100-6ecd75498b] “matched the measured loss in only 35 of the 85 runs”


## Limitations

- The case set is small and partly authored; the trace cases come from one source, one agent and one model, limiting generalization to other workloads.
  - Evidence: [b00117-3da30567f3] “The eight trace cases add real agent output, but they come from one source, SWE-bench Verified, one agent and one model”
- The main runner answers in a single turn, so the study does not measure recovery, subsequent tool calls, or multi-turn compaction effects.
  - Evidence: [b00112-c311567c29] “Each runner answered in one turn, so evidence that compression removed was gone”; [b00112-c311567c29] “The design does not measure what compression does to the rest of an agent’s run”
- Public traces and excerpts may have appeared in model training data; no no-context baseline was run.
  - Evidence: [b00117-3da30567f3] “the runner and judge models may have seen in training”; [b00117-3da30567f3] “we ran no no-context baseline and state the exposure as a limit”
- The two model tiers differ in extended-thinking configuration, so the comparison is not purely a weight-tier comparison.
  - Evidence: [b00092-e429d3bc0e] “the smaller model used extended thinking in every one of its runs and the larger in none”
- Human validation is not independent because raters saw the panel verdicts, and one rater’s first pass was discarded and repeated.
  - Evidence: [b00115-e52a48b56b] “The two raters saw the panel’s verdict on each element”; [b00115-e52a48b56b] “the first pass of one rater, which matched every shown verdict, was set aside and repeated against the protocol”
- Batch and answering configuration cannot be fully separated because no configuration ran in both batches.
  - Evidence: [b00118-f2bd9bcdf4] “The joint model of both batches cannot separate a batch from its answering configuration”

## Reproducibility

**Status:** strong

The released packet and run-level records make the main analyses rescorable and strongly support auditability. Deterministic cells reproduced byte for byte, but model-generated summaries remain draw-dependent: “the summaries not reproducible bit for bit” (b00072-37d540f695).

**Available artifacts**

- View-only data and code packet with all 17 cases, gold files, prompts, compressed contexts, answers, run records, judge materials, human-review materials, analysis scripts, figures and checksums.
- Per-run records containing hashes, prompts, compressed contexts, raw outputs, final answers, measurements and scores.
- Frozen taxonomy note with predictions and SHA-256; batch harness and supplementary sections S1–S13.

**Missing pieces**

- The LLM-summary endpoint was not byte-deterministic at temperature 0, so summaries are not reproducible bit for bit.
- Raw logs containing account details, credentials, local paths, host identifiers and user identifiers are withheld or sanitized.
- Codex CLI compaction summaries were encrypted and could not be checked.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines matched-savings compression comparisons, phrase-level evidence retention before model inference, separate answer scoring, agent runners and an auditable per-run record. The authors state that prior work did not annotate several evidence items per case at matched savings with an agent answering from the result (b00028-f87221e9a6).
- Usefulness: High for evaluating compressors used in long agent contexts. The results show why a single savings or task-success number can hide different evidence losses, and the released protocol supports testing new compressors on new material (b00126-e939d7a256).
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the evidence-retention framing and run-record requirements as an evaluation layer, while treating workload-specific rankings as provisional. Confidence is medium because the central patterns are replicated on shared cases and supported by blinded judges, but the benchmark has small groups, one trace source, single-turn answering, possible contamination, and confounded model-tier settings.

## Uncertainties

- **The extent to which results transfer beyond SWE-bench coding traces is unresolved.** — The apparent advantage of positional truncation depends on recurring identifiers, which may be less common in web navigation or data-analysis traces.
  - Evidence: [b00117-3da30567f3] “traces of other kinds of work, such as web navigation or data analysis, carry fewer recurring identifiers”
- **The effect of compression on full multi-turn agent trajectories is not measured.** — Recovery actions, repeated compaction and tool selection could reduce or amplify the one-turn evidence loss.
  - Evidence: [b00112-c311567c29] “they do not bound multi-step effects, where repeated compaction or an invented identifier can make the loss larger”
- **The absolute validity of lexical and model-judge scores remains uncertain.** — Lexical scoring misses paraphrase and over-credits generic wording, while human review was conditioned on panel verdicts.
  - Evidence: [b00110-a9dfb18ca6] “the lexical rule credits generic wording”; [b00115-e52a48b56b] “the judges are themselves models”
- **The non-deterministic summary results may vary across draws beyond what the reported single draw reveals.** — A single frozen summary draw per cell can understate variation in model-written compression.
  - Evidence: [b00118-f2bd9bcdf4] “The LLM summary was not deterministic at temperature 0”; [b00118-f2bd9bcdf4] “batch 2 rests on one frozen draw per cell”

## Open questions

- Do the retention patterns hold for web-navigation, data-analysis and other agent traces with fewer recurring identifiers?
- How does evidence retention affect multi-turn recovery, tool selection, cost, latency and task completion?
- Can semantic or identifier-aware retention measures better capture useful paraphrases without rewarding unsupported content?
- How stable are compressor rankings across independently sampled model-written summaries and additional model families?
- Does a no-context baseline reveal training-data or task-text leakage in public cases?

## Proposed AIDB experiments

- **Hypothesis:** The workload-dependent ranking will generalize to unseen agent domains, but positional truncation will lose more unique middle evidence outside coding traces.
  - Baseline: Run full context, edge truncation, keyword filtering, selective filtering, structured preservation, LLMLingua-2 and model summaries on new web-navigation and data-analysis trajectories at matched proportional savings.
  - Primary metric: Case-level verbatim and fuzzy evidence retention, with blinded judge answer score as a secondary metric.
  - Stop condition: Stop after at least three new domains and 20 cases per domain, or stop early if the 95% case-level interval for the difference between edge truncation and the best non-positional method excludes zero in every domain.
- **Hypothesis:** A multi-turn agent can recover some evidence removed by input compression, but repeated compaction and unsupported identifiers can create additional downstream failures.
  - Baseline: Compare full-context, single-turn compressed, and multi-turn recovery conditions using the same cases and compressor budgets.
  - Primary metric: End-to-end task success together with cumulative evidence-loss events, tool-call recovery count and total token cost.
  - Stop condition: Stop after 100 trajectories per condition, or stop early if the compressed condition’s task-success difference from full context exceeds 0.10 with a 95% confidence interval excluding zero.
- **Hypothesis:** Independent summary draws produce materially different retention and hallucinated-identifier rates, especially on traces.
  - Baseline: For each case and summary prompt, sample multiple independent model-written summaries and compare them with the paper’s frozen single-draw protocol.
  - Primary metric: Variance of evidence retention and rate of unsupported identifiers per summary.
  - Stop condition: Stop after 10 independent draws per case, or stop early if the upper 95% confidence bound on retention standard deviation is below 0.02 and unsupported-identifier rate is zero across all cases.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:39.912289+00:00`
- Document SHA-256: `17a3a87827d75bb5551682367480ffa905b1a900608cc9af2884a1978b0f91d4`
- Metadata SHA-256: `cf58fda29c70fb05c4adc5d6724771ea9ed7cfe9154ec24e5057bb5d65b12830`
- Blocks: 190
- Deterministic repair attempts: 0
