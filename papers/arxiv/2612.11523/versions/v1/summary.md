# When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols

## Executive summary

The paper challenges the assumption that majority voting over LLM judges is reliably superior to one judge. Under a frozen AgentDojo protocol, a five-vendor frontier majority trails a cross-fitted selected judge by +0.084 balanced accuracy, with a borderline cluster interval, and trails a judge frozen before new injections by +0.110. A prospective task-disjoint injection study reports +0.099 for the frozen judge, while an open panel shows only +0.007. The theory establishes that unlabeled votes cannot identify agreement correctness and that majority-versus-single selection is minimax-hard. Labels improve mean performance, but the proposed harm gate fails its strict re-analysis. The evidence supports labeled auditing, but generalization is constrained by prompt dependence, panel composition, non-independent traces, outcome-dependent missingness, and provenance gaps.

## Problem

**Statement.** The paper studies whether an unweighted majority of LLM judges should be trusted over a single selected or frozen judge when evaluating binary agent success from execution traces.

**Why it matters.** The premise that independent errors cancel can fail when judges are heterogeneous or error-dependent. The decision is operationally important because the deployed choice is global: use the majority or commit to one judge.

**Scope.** The empirical scope is agent-trace evaluation, primarily AgentDojo attack and clean traces, with secondary ARB, SWE-agent, and injection-benchmark studies. Frontier claims are conditional on one prompt, P0.

## Method

The authors define binary judge votes against sealed gold labels, compare unweighted majority with selected or frozen single judges, and use balanced accuracy as the primary metric. They combine theoretical identifiability and minimax analyses with cluster-disjoint calibration, cross-fitting, frozen-comparator tests, panel contrasts, and masking analyses.

### Key components

- Unweighted majority voting with fair-coin tie handling.
- Cross-fitted selection of one global judge using labeled calibration clusters.
- A judge frozen before a fresh trace batch and a prospective task-disjoint injection benchmark.
- A lower-confidence-bound gate intended to limit harmful switching.
- Theoretical constructions showing non-identifiability from unlabeled vote distributions.
- Panel, prompt, missingness, masking, and label-free estimation analyses.

### Assumptions

- The task has binary labels and sealed gold outcomes.
- The deployed action is one global rule rather than query-adaptive routing.
- Balanced accuracy is the primary comparison metric.
- Theoretical impossibility results require unrestricted dependence unless structural assumptions are added.
- Empirical frontier conclusions are conditional on prompt P0 and the stated serving and parse rules.

## Main claims

- **The paper's central empirical claim is that a frozen majority can trail a single judge under a frozen evaluation protocol.**
  - Evidence: [b00006-7db7aad3b3] “We show this premise can fail on agent-trace evaluation under a frozen evaluation protocol, meaning a panel, prompt, and aggregation rule fixed before scoring.”; [b00065-27aefd5869] “Second, a judge frozen before the fresh batch beats the majority on new injections of seen tasks by +0.110”
- **The authors argue that unlabeled votes cannot generally determine which judge or aggregation rule is correct.**
  - Evidence: [b00044-3ea7392f98] “Without structural assumptions such as conditional independence, no statistic of the observable joint vote distribution ℙ⁡(VA,VB) identifies the agreement-correctness (1)”; [b00048-4235da3621] “Consequently any (possibly randomized) label-free rule choosing one such global action has worst-case accuracy regret ≥1/20”
- **The proposed remedy is labeled auditing and selection rather than trusting agreement or correlation-blind weighting.**
  - Evidence: [b00011-67ad1c71a4] “The remedy we evaluate is a small labeled audit set, used to select the better rule rather than to retrain judges”; [b00073-d8cdc48ea7] “A handful of labels improves the mean: calibrated selection, and log-odds weighting fit on the same labels, gain ≈+0.07”
- **The paper treats panel composition as a moderator rather than claiming that every panel exhibits the same ordering.**
  - Evidence: [b00082-fb3d1f5c42] “We read this as evidence consistent with panel-composition dependence, not a full-population claim.”; [b00085-9008b29ec2] “the panel contrast recurs (frontier +0.099 vs. open +0.007).”

## Results

- **On the primary frontier AgentDojo attack analysis, the oracle best single judge exceeds the majority by +0.095 balanced accuracy; the selection-adjusted cross-fitted estimate is +0.084, with identity-preserving full-pipeline CI [−.008,.155].**
  - Context: The oracle comparison is descriptive and data-selected; the cross-fitted result is the main selection-adjusted estimate.
  - Evidence: [b00065-27aefd5869] “Under attack, the majority trails the best single judge by +0.095 balanced accuracy (cluster CI [.026,.167]); this comparison is an oracle best-of-five.”; [b00140-3d0869ba58] “(3) identity-preserving full-pipeline bootstrap (unique cluster identities split into folds, multiplicities carried as fold-locked weights; B=2000): [−.008,.155], positive in 95.9% of replicates.”; [b00140-3d0869ba58] “We release three uncertainty constructions for the frontier gap (+0.084):”

## Experimental evaluation

### Datasets

- Primary data are AgentDojo tool-use agent traces under clean and attack conditions, with sealed binary success labels; secondary data include ARB, SWE-agent, and an NVIDIA injection benchmark.
  - Evidence: [b00060-3a02d540ef] “Our primary benchmark is AgentDojo (Debenedetti et al. 2024) (tool-use agents; four suites; sealed binary success labels; trace-generating agent Qwen2.5-32B-Instruct)”; [b00116-c29227411e] “External benchmarks (three task-disjoint studies). (i) ARB full test”
- The prospective injection benchmark contains task-disjoint agentic indirect-prompt-injection tasks with execution-verified gold labels.
  - Evidence: [b00116-c29227411e] “(iii) Injection benchmark from NVIDIA’s agentic indirect-prompt-injection tasks: 1,272 tasks, nine domains, task-disjoint from AgentDojo.”

### Baselines

- The main baseline is the unweighted panel majority; the paper also uses the class-majority baseline, individual judges, oracle best single, max-diversity, weighting, calibrated selection, and an LCB gate.
  - Evidence: [b00031-c6161a7c1c] “the majority-class rate is the trivial baseline.”; [b00074-d0cbd64690] “Aggregator (m=40) Bal. acc Switch P(harm) Majority (label-free) 0.58”

### Metrics

- Balanced accuracy is the primary class-imbalance-robust metric, with raw accuracy reported alongside; uncertainty is estimated using trajectory-clustered bootstrap intervals.
  - Evidence: [b00031-c6161a7c1c] “We report balanced accuracy (mean of sensitivity and specificity) as the primary, class-imbalance-robust metric, with raw accuracy alongside”; [b00063-b59f4095d4] “Confidence intervals are cluster bootstrap over the trajectory-defining unit”

### Ablations

- The paper varies panel composition, prompt, masking of attacker-authored text, calibration strategy, label-free competence estimation, and missing-vote handling.
  - Evidence: [b00088-95ebbde7ef] “Under the frozen P0, P1, and P2 the cross-fit gap stays positive (+0.032, +0.037, +0.031)”; [b00087-6788191384] “masking raises sensitivity by +0.111 (CI [.043,.186]) and false successes by +0.086 (CI [.017,.158])”

### Negative results

- The LCB gate did not satisfy its prespecified harm-margin criterion under strict cluster-disjoint re-analysis.
  - Evidence: [b00090-ca8e3d661c] “under the strict cluster-disjoint re-analysis the 2.5% draw-level gain quantile is −0.028, breaching the frozen −0.01 margin”; [b00075-06f5f1318c] “The gate cuts harm to 0.05 but fails the frozen −0.01 margin”
- The majority is significantly better than the selected judge on the SWE-agent study, providing a consequential reversal of the headline ordering.
  - Evidence: [b00085-9008b29ec2] “On SWE-agent trajectories (Yang et al. 2024; Jimenez et al. 2024) (1,210 traces, six judges) the majority is significantly better than the selected judge (−0.033, CI [−.045,−.007]).”
- Label-free competence estimation fails under correlated votes and can rank judges in the wrong direction.
  - Evidence: [b00078-82af1c929b] “The rank correlation between estimated and true accuracy swings from +1.0 to −0.9 across our panels”; [b00078-82af1c929b] “Label-free weighting therefore stays trapped under attack (0.398, below majority’s 0.548)”


## Limitations

- The primary cross-fitted interval includes zero, so the main selection-adjusted result is borderline rather than decisive.
  - Evidence: [b00145-c1479fd6fb] “The primary AgentDojo cross-fit gap (+0.084) is borderline (n=460, CI [−.008,.155], positive in 96% of replicates)”
- The frozen AgentDojo comparator validates transfer to new injections of previously seen tasks, not to genuinely new tasks.
  - Evidence: [b00140-3d0869ba58] “all 96 fresh clusters also appear in the development data, so this validates transfer to new injections of seen user tasks, not to new tasks.”
- Frontier prompt robustness is unresolved because provider content filtering causes content-dependent missingness and changes the estimand.
  - Evidence: [b00061-ef9ccc47cd] “hardened-prompt calls are content-filtered for the GPT judge on ≈45% of traces (trace-dependent)”; [b00117-57ba0187f6] “it does not establish frontier-model, new-task, deployment-level, or fixed-panel prompt-robustness significance.”
- The ARB panel contrast is limited to an outcome-dependent common-complete-case subset and does not identify which panel property causes the difference.
  - Evidence: [b00082-fb3d1f5c42] “Completeness is outcome-dependent: retained cases succeed at 26.7% versus 44.4% among the 151 excluded”; [b00082-fb3d1f5c42] “We do not isolate which panel property is responsible”
- Local-panel provenance is insufficient to verify that the duplicated votes came from three distinct served models.
  - Evidence: [b00136-3fe9e96ece] “Local-panel serving records the deployment configuration but not per-call served-model metadata, prompt hashes, or raw responses;”

## Reproducibility

**Status:** partial

Reproducibility is strong for deterministic downstream analysis conditional on the released votes, labels, and scripts, but only partial for inference provenance and some development-batch analyses.

**Available artifacts**

- Released deterministic producers for major tables, confidence intervals, cross-fitting, external studies, figures, per-judge grids, error correlations, masking analyses, and theorem witnesses.
- Released per-item votes and gold labels for the labeled analyses.
- Released prompt and serving details, including model identifiers, truncation limits, parse rules, and bootstrap configurations.

**Missing pieces**

- The label-free estimation study has released outputs but no released producer.
- Frontier cost-ledger rows cannot be joined item-by-item to vote files because task IDs and prompt/response hashes are absent.
- Local-panel served-model metadata, prompt hashes, and raw responses were not logged.
- Internally frozen plans have no external immutable timestamp.
- The reproducibility package is conditional on frozen votes rather than providing a complete independent rerun of model inference.

## AIDB assessment

- Novelty: High. The paper combines a concrete panel-composition contrast with selection-aware empirical comparisons and a vote-only minimax-hardness result. The authors explicitly distinguish their contribution from prior correlated-panel work.
- Usefulness: High for evaluation-system design. The results directly motivate labeled auditing and caution against interpreting agreement as correctness, especially under adversarial agent traces.
- Confidence: medium
- Recommended action: adopt
- Rationale: The paper offers a useful, actionable warning supported by multiple analyses, a prospective frozen comparison, and explicit failure disclosures. Confidence is moderated by the borderline primary interval, prompt and provider-filter dependence, non-independent AgentDojo confirmations, outcome-dependent completeness, and provenance gaps.

## Uncertainties

- **How often does the majority lose across new tasks, agents, prompts, and independently served panels?** — The strongest AgentDojo frozen comparison uses injections of previously seen tasks, while prompt robustness and panel composition are not fully identified.
  - Evidence: [b00145-c1479fd6fb] “the chronological frozen-judge comparator (+0.110, CI [.032,.185]) is a fixed judge (internally recorded as frozen; no external timestamp, all 96 fresh clusters appear in development data) that validates transfer only to new injections of previously seen tasks.”
- **Which measurable panel property causes the ordering reversal: membership, capability, size, vendor, or serving behavior?** — The panel contrast is consistent with composition dependence but does not isolate a causal panel attribute.
  - Evidence: [b00145-c1479fd6fb] “The panel contrast is consistent with panel-composition dependence but we do not isolate the responsible property (membership/capability/size/vendor)”
- **Can a finite-sample safety gate provide distribution-robust harm control under cluster-disjoint deployment?** — The proposed gate reduced observed harm but failed its frozen margin under the strict re-analysis.
  - Evidence: [b00090-ca8e3d661c] “Its guarantee is coverage-conditional, and a cluster-valid finite-sample version remains open”

## Open questions

- Does a preregistered, independently served replication preserve the majority-versus-single ordering on genuinely task-disjoint agent traces?
- Can panel composition be optimized using labeled audits without overfitting to a benchmark or inducing outcome-dependent missingness?
- Can a distribution-free gate control deployment harm under clustered, finite-sample calibration?
- How do query-adaptive routing and weighted aggregation compare with the paper’s global-action impossibility result?

## Proposed AIDB experiments

- **Hypothesis:** A frozen single judge will outperform a five-judge majority on some genuinely task-disjoint adversarial agent-trace corpora, but not uniformly across panels.
  - Baseline: The same unweighted majority and the same frozen single judge, with all prompts, models, aggregation, and parse rules committed before judging.
  - Primary metric: Clustered difference in balanced accuracy between frozen single judge and majority, with a two-sided cluster-bootstrap confidence interval.
  - Stop condition: Stop after the preregistered corpus and cluster count are complete; treat the hypothesis as unsupported if the interval is centered at or below zero or if protocol deviations change the estimand.
- **Hypothesis:** Panel composition, rather than panel size alone, explains the ordering reversal.
  - Baseline: The original frontier panel, matched open panel, and systematically constructed leave-one-member-out and fixed-size subsets evaluated on the same task-disjoint traces.
  - Primary metric: Paired cluster-level balanced-accuracy gap between the selected or frozen single judge and majority, modeled against panel membership and error-correlation summaries.
  - Stop condition: Stop if no composition contrast survives multiplicity-controlled inference or if missingness prevents a common estimand across subsets.
- **Hypothesis:** A cluster-valid, distribution-robust audit gate can reduce harmful switching while preserving most of the mean gain.
  - Baseline: Majority, always-select-best-on-audit, and the paper’s bootstrap-Bonferroni LCB gate.
  - Primary metric: Predefined harm probability below majority together with mean balanced-accuracy gain on disjoint deployment clusters.
  - Stop condition: Reject the gate if its lower confidence bound violates the preregistered harm margin, even when mean accuracy improves.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:15.688011+00:00`
- Document SHA-256: `1897363a5087e010492ee4bac1fc2c5df44a30ed44cd93f84e14b5f6e0e89acc`
- Metadata SHA-256: `bbd5f7b0de5b3323f06757615fd3084595920029d06cea4ed263209e81dfc0d5`
- Blocks: 194
- Deterministic repair attempts: 0
