# A Deconfounded Memory Mechanism for Machine Learning Engineer Agent Systems

## Executive summary

The paper proposes DEC-MEM, a memory mechanism for ML engineer agents that separates hypothesis validity from confounded negative episode outcomes. It combines log-based evidence, cost-aware counterfactual probes, cause-specific memory writing, and frontier-aware retrieval. In controlled evaluations, DEC-MEM reports lower false-negative lock-in and higher false-negative F1 and cumulative performance gain than the compared memory mechanisms across multiple backbones and matched conditions. Ablations indicate that frontier-aware retrieval is especially consequential. The main validity threat is the controlled, finite hypothesis environment: it enables exact ground truth but does not represent open-ended hypothesis generation. Attribution quality is also uneven because MSN has very low support and F1 0.000.

## Problem

**Statement.** The paper studies memory updates for ML engineer agents when a negative R&D outcome may reflect an invalid hypothesis, harness problem, insufficient compute, or unsuitable measurement rather than hypothesis invalidity. It names valid hypotheses incorrectly excluded after such outcomes “false-negative hypotheses” and the resulting exclusion “false-negative lock-in.”

**Why it matters.** The stated concern is that outcome-based memory can permanently remove valid hypotheses from later research. The paper argues that a memory mechanism should identify confounding causes and preserve opportunities for re-examination rather than equating every negative result with hypothesis failure.

**Scope.** The study evaluates DEC-MEM in controlled ML R&D streams, open-world AIDE streams, and one detailed case study. The controlled benchmark uses a finite candidate set and observable ground truth; the authors explicitly state that this “does not completely represent open-ended scientific discovery.”

## Method

DEC-MEM processes negative episodes by combining execution-log evidence with selectively chosen counterfactual probes. It stores hypotheses with cause distributions, evidence, and validity confidence, and retrieves both relevant high-confidence hypotheses and uncertain, underexplored hypotheses. Its optimization target is to reduce FNLR while increasing FNF1 and CPG under fixed memory and computational budgets.

### Key components

- Cause attribution starts with execution-log detectors and may run counterfactual probes that intervene on harness, compute, or measurement causes.
- Sequential evidence selection chooses the probe with the greatest expected risk reduction per unit computation and stops when the maximum ratio is at most γ.
- Cause-specific writing records harness evidence procedurally, scopes compute and measurement evidence to child claims, and lowers confidence when HYP is the dominant cause.
- Frontier-aware retrieval splits its budget between exploitation and exploration; exploration prioritizes uncertain and underexplored hypotheses.
- Hypotheses are discarded only after low confidence and repeated negative evidence under distinct settings, according to the stated threshold policy.

### Assumptions

- The paper assumes all possible negative-outcome causes belong to HYP, HNS, CPT, or MSN.
- The retention theorem assumes a conditional attribution error probability bounded by ϵ<1 for every qualifying examination.
- The controlled evaluation assumes finite candidate hypotheses and precomputed outcomes can provide ground-truth validity and causes without exposing them to the agents.
- The execution-log likelihoods and probe likelihoods are specified from prior knowledge and are not fitted from the evaluation episodes.

## Main claims

- **Outcome-based memory updates can create false-negative lock-in because negative outcomes may be caused by implementation, compute, or evaluation factors unrelated to the hypothesis.**
  - Evidence: [b00006-7d8aa4a380] “a negative episode outcome can be confounded: it may arise from an invalid hypothesis, but also from a semantically incorrect implementation, an insufficient compute budget, or an unsuitable evaluation protocol”
- **DEC-MEM addresses the problem with causal evidence attribution, evidence-aware writing, and uncertainty-aware retrieval.**
  - Evidence: [b00010-d7fa9d1057] “DEC-MEM performs causal evidence attribution after each R&D episode”; [b00010-d7fa9d1057] “DEC-MEM adopts an evidence-aware writing policy that stores each hypothesis with its attributed causes and evidence”; [b00010-d7fa9d1057] “DEC-MEM employs an uncertainty-aware retrieval policy”
- **The method deliberately treats incorrect demotion of a valid hypothesis as the most costly attribution error.**
  - Evidence: [b00037-c9bd9be175] “Incorrectly demoting the hypothesis incurs the greatest loss because it discards a potentially valid hypothesis.”
- **The authors' retention analysis is conditional on a bounded-error assumption, rather than an unconditional guarantee.**
  - Evidence: [b00168-dfc868a186] “There exists ϵ<1 such that, for every i and every history of earlier attribution decisions,”; [b00172-d9b783c4c7] “the probability of erroneously discarding a valid hypothesis is at most ϵν.”
- **The reported baselines are mechanism-level reproductions within a shared loop, not necessarily full reproductions of the original systems.**
  - Evidence: [b00231-e4bc7655dd] “We evaluate mechanism-level reproductions of the baselines within a common R&D loop”; [b00231-e4bc7655dd] “avoiding claims that the shared-loop implementations reproduce every detail of the original agent systems”

## Results

- **In the episode-count comparison, DEC-MEM is reported as having the lowest FNLR and highest FNF1 and CPG across almost all baselines and LLM backbones under the same episode-count condition.**
  - Context: The table caption states that results use 10 seeds and 30 R&D episodes per stream. The paper's aggregate interpretation is supported by the table values, but the supplied text does not provide a statistical significance test.
  - Evidence: [b00055-eba8777eb3] “R&D stream performance (10 seeds) with 30 R&D episodes per stream.”; [b00060-55fcae6a6c] “DEC-MEM achieves the lowest FNLR and the highest FNF1 and CPG across almost all baselines and LLM backbones under both conditions.”; [b00056-87eb8deeb8] “DEC-MEM (Ours) 0.392±0.190 0.375±0.148 0.396±0.230”
- **Under the same compute-budget condition, DEC-MEM reports FNLR 0.181±0.159, FNF1 0.393±0.085, and CPG 0.815±0.484 with DeepSeek-v4-pro; with GPT-OSS-120B it reports FNLR 0.281±0.178, FNF1 0.438±0.151, and CPG 0.756±0.354.**
  - Context: These are the DEC-MEM rows in Table 2. They are descriptive comparisons; the supplied blocks do not report significance tests or confidence intervals beyond mean ± standard deviation.
  - Evidence: [b00057-c4afd30723] “R&D stream performance (10 seeds) under the same compute budget”; [b00058-8d283f37b3] “DEC-MEM (Ours) 0.181±0.159 0.393±0.085 0.815±0.484 0.281±0.178 0.438±0.151 0.756±0.354”
- **Removing frontier-aware retrieval increased FNLR from 0.392 to 0.790 and reduced CPG from 0.396 to 0.131 in the reported ablation.**
  - Context: This is the strongest component-level degradation reported in the supplied blocks and supports the importance of retrieval, not merely memory retention.
  - Evidence: [b00062-23321a01db] “removing frontier-aware retrieval (FR in Fig. 4) causes significant R&D degradation, increasing FNLR from 0.392 to 0.790 and reducing CPG from 0.396 to 0.131.”; [b00284-6405af693f] “Removing frontier-aware retrieval produces the largest increase in FNLR, from 0.392 to 0.790, and lowers CPG from 0.396 to 0.131.”
- **The detailed case study reports macro-F1 0.9192 for a branch derived from DEC-MEM re-examination, compared with macro-F1 0.8842 for vanilla AIDE.**
  - Context: This is a single case study rather than an estimate of average improvement.
  - Evidence: [b00069-e0d24ae145] “finally one branch derived from a re-examination of e0 leads to substantially better performance (macro-F1 0.9192) compared to that of vanilla AIDE (macro-F1 0.8842).”; [b00291-b34a7bef0a] “reaching optimal performance at 0.9192”; [b00291-b34a7bef0a] “reaches its best score of 0.8842”
- **Cause attribution is uneven: HNS has F1 0.829, CPT has F1 0.529, HYP has F1 0.472, and MSN has F1 0.000; the paper reports only one evaluated negative episode with MSN as ground truth.**
  - Context: The authors caution that the macro average should be interpreted with per-cause support and the confusion matrix because MSN is severely underrepresented.
  - Evidence: [b00277-ef3be8401a] “HYP 160 0.531 0.425 0.472 HNS 369 0.745 0.935 0.829 CPT 219 0.728 0.416 0.529 MSN 1 0.000 0.000 0.000”; [b00278-0816ea56c4] “only one evaluated negative episode has MSN as its ground-truth cause. Its reported F1 is zero.”

## Experimental evaluation

### Datasets

- Eight tasks selected from MLE-bench Lite and comparable task families: adult, telco_churn, bank_marketing, german_credit, imdb, agnews, sms_spam, and jigsaw_toxic.
  - Evidence: [b00052-c94b274f59] “we carefully select eight tasks drawn from the task families of MLE-bench Lite”; [b00186-ceaf792a3f] “adult Tabular 32,561 14 2 0.241”
- The controlled benchmark contains four tabular and four text classification datasets, with 12 candidate hypotheses per task, four compute allocations, and two evaluation metrics.
  - Evidence: [b00184-93ec837505] “eight public classification datasets: four tabular datasets and four text datasets”; [b00189-dcd59c3cec] “all eight tasks, 12 candidate hypotheses per task, four compute allocations, and two evaluation metrics”

### Baselines

- No-memory control; Reflexion, ExpeL, A-MEM, Mem0, ReasoningBank, and Memp; and memory mechanisms extracted from AIDE, AIRA, and MLEvolve.
  - Evidence: [b00052-c94b274f59] “AIDE (Jiang et al., 2025), AIRA (Hambardzumyan et al., 2026), and MLEvolve (Du et al., 2026).”; [b00052-c94b274f59] “Reflexion (Shinn et al., 2023), ExpeL (Zhao et al., 2024), A-MEM (Xu et al., 2026b), Mem0 (Chhikara et al., 2025), ReasoningBank (Ouyang et al., 2026), and Memp (Fang et al., 2026).”; [b00052-c94b274f59] “a baseline termed “no-memory””

### Metrics

- False-negative lock-in rate (FNLR), false-negative F1 (FNF1), cumulative performance gain (CPG), and normalized probe cost.
  - Evidence: [b00053-dcca4e06c6] “we utilize our proposed FNF1 and FNLR”; [b00053-dcca4e06c6] “we adopt cumulative performance gain (CPG, defined in Section 3) and probe cost.”
- For open-world streams, the paper uses a medal score derived from five runs.
  - Evidence: [b00060-55fcae6a6c] “We score completed streams using a medal score derived from Kaggle’s official performance metric”; [b00263-2d888c99fb] “we evaluate the performance of an R&D stream using its results across five runs”

### Ablations

- The paper ablates execution-log examination, causal-aware attribution, cause-specific writing, and frontier-aware retrieval; it also reports oracle attribution, log-only, probe-without-log, single-probe, and evidence-routing variants.
  - Evidence: [b00062-23321a01db] “we skip execution log examination (LE in Fig. 4) or replace the causal-aware evidence acquisition module”; [b00281-eaaea4e76f] “The oracle-attribution variant supplies the ground-truth failure cause”; [b00283-8c54021b0c] “Without frontier-aware retrieval 0.790±0.107 0.131±0.114 0.395±0.056 16.63±4.17”

### Negative results

- MSN attribution is a consequential weak spot: the reported MSN F1 is 0.000, with one ground-truth episode.
  - Evidence: [b00277-ef3be8401a] “MSN 1 0.000 0.000 0.000”; [b00278-0816ea56c4] “only one evaluated negative episode has MSN as its ground-truth cause. Its reported F1 is zero.”
- The sensitivity analysis shows that increasing the fault-injection rate to 0.60 reduces CPG to 0.170±0.132, compared with 0.396±0.230 at the default rate 0.30.
  - Evidence: [b00288-886389dccc] “Fault-injection rate 0.15 0.445±0.216 0.415±0.254 0.30 0.392±0.190 0.396±0.230 0.60 0.377±0.140 0.170±0.132”
- The oracle-attribution ablation outperforms DEC-MEM on FNLR, FNF1, and CPG, indicating remaining headroom in learned or rule-based attribution.
  - Evidence: [b00283-8c54021b0c] “DEC-MEM 0.392±0.190 0.396±0.230 0.375±0.148”; [b00283-8c54021b0c] “Oracle attribution 0.232±0.138 0.520±0.303 0.712±0.027”
- Under the matched-compute DeepSeek condition, Mem0 has slightly higher CPG than DEC-MEM, despite much worse false-negative lock-in. The method is not best on every metric in every condition.
  - Evidence: [b00058-8d283f37b3] “DEC-MEM (Ours) 0.181±0.159 0.393±0.085 0.815±0.484”; [b00058-8d283f37b3] “Mem0 0.994±0.014 0.124±0.022 0.821±0.154”


## Limitations

- The four-cause taxonomy may be too coarse, and multiple causes may contribute to a single failure.
  - Evidence: [b00116-3985d8e149] “the granularity of the taxonomy may be limited. Moreover, multiple causes may contribute to the same failure.”
- Exact FNLR evaluation requires ground-truth validity, so the study uses pre-executed experiments and a broad but finite candidate set rather than open-ended discovery.
  - Evidence: [b00116-3985d8e149] “This design makes hypothesis validity and failure causes observable for evaluation, but it does not completely represent open-ended scientific discovery”; [b00182-d59d414ec3] “the candidate hypotheses are fixed and their outcomes are measured in advance”
- The MSN metric is poorly supported in the controlled evaluation, making the four-cause macro average unstable as a general attribution estimate.
  - Evidence: [b00278-0816ea56c4] “only one evaluated negative episode has MSN as its ground-truth cause”; [b00278-0816ea56c4] “we interpret the macro average together with the per-cause support and confusion matrix rather than as a stable estimate”
- Baseline comparisons adapt methods to a shared loop and therefore may not measure each original system in its complete native form.
  - Evidence: [b00231-e4bc7655dd] “avoiding claims that the shared-loop implementations reproduce every detail of the original agent systems”
- The method uses predefined likelihoods for detectors and probes, which encode prior knowledge and may affect attribution behavior.
  - Evidence: [b00307-631d03f26b] “These likelihoods are specified in advance, rather than fitted from the evaluation episodes.”

## Reproducibility

**Status:** partial

Reproduction is well specified procedurally and the authors report multiple seeds and detailed controlled settings, but artifact availability is stated as a future release and cannot be verified from the supplied document blocks.

**Available artifacts**

- The paper states that it will release implementation, prompts, configurations, predetermined hypothesis sets, cached experimental outcomes, and evaluation scripts.
- The supplied blocks specify datasets, splits, candidate hypotheses, allocations, metrics, injected faults, seeds, hyperparameters, software versions, and hardware details.

**Missing pieces**

- The supplied material does not verify that the promised release is available or complete.
- The supplied material does not provide the actual implementation, prompts, configurations, cached outcomes, or evaluation scripts for inspection.
- Statistical significance testing and uncertainty quantification beyond mean ± standard deviation are not reported in the supplied blocks.

## AIDB assessment

- Novelty: The paper presents a coherent combination of cause attribution, evidence-preserving memory writes, and uncertainty-aware retrieval targeted specifically at false-negative lock-in in ML engineer agents. The supplied blocks support methodological novelty claims, but do not establish priority against all external work.
- Usefulness: The problem is practically relevant for long-horizon agent research because it targets irreversible memory errors. The strongest evidence is the controlled comparison, the frontier-retrieval ablation, and the qualitative rescue case. Usefulness for open-ended research remains uncertain because the main benchmark fixes the candidate set.
- Confidence: medium
- Recommended action: read
- Rationale: The paper offers a clearly defined problem, measurable metrics, detailed mechanism, and broad controlled evaluation. However, the evidence is limited by the finite controlled environment, mechanism-level baseline adaptations, lack of verified artifacts in the supplied material, and near-absence of MSN ground-truth support.

## Uncertainties

- **Whether the reported gains transfer to settings where agents generate previously unseen hypotheses rather than selecting from a fixed candidate set.** — This determines whether DEC-MEM addresses open-ended scientific discovery or primarily improves memory management in a controlled search space.
  - Evidence: [b00116-3985d8e149] “it does not completely represent open-ended scientific discovery”; [b00205-37ae64de52] “Ground-truth validity, ground-truth failure causes, and validity indicators are retained only for metric computation”
- **How reliable DEC-MEM is for measurement-related failures when MSN examples are scarce.** — MSN is one of the four modeled causes, but its reported F1 is zero on one supported ground-truth episode.
  - Evidence: [b00277-ef3be8401a] “MSN 1 0.000 0.000 0.000”
- **How much of the improvement comes from the specific hand-designed likelihoods, thresholds, and shared-loop adaptations.** — These design choices may influence both attribution and comparisons with baselines.
  - Evidence: [b00307-631d03f26b] “These likelihoods are specified in advance, rather than fitted from the evaluation episodes.”; [b00231-e4bc7655dd] “changes required by the shared loop are stated below”

## Open questions

- How does DEC-MEM perform when the hypothesis space is open-ended and validity ground truth is unavailable?
- Can attribution quality, especially MSN recall, be improved with richer probes or learned likelihood calibration?
- How sensitive are the results to alternative causal taxonomies in which multiple causes can be active simultaneously?
- Do the reported gains persist with native implementations of each baseline rather than shared-loop mechanism-level adaptations?
- What is the performance-cost frontier when real wall-clock, monetary, or energy costs replace normalized probe costs?

## Proposed AIDB experiments

- **Hypothesis:** DEC-MEM reduces false-negative lock-in in open-ended hypothesis generation, not only in fixed candidate selection.
  - Baseline: AIDE with its native memory mechanism and DEC-MEM integrated into the same native agent loop.
  - Primary metric: Fraction of initially confounded negative hypotheses that are re-examined and subsequently produce a positive validated outcome within a fixed compute budget.
  - Stop condition: Stop after a preregistered number of tasks and streams if DEC-MEM does not improve the primary metric over the baseline or if artifact and annotation quality prevents reliable ground-truth adjudication.
- **Hypothesis:** Calibrating cause likelihoods on held-out streams improves attribution without increasing normalized probe cost.
  - Baseline: The reported fixed-prior, hand-specified DEC-MEM configuration.
  - Primary metric: Macro FNF1 across HYP, HNS, CPT, and MSN at matched probe cost.
  - Stop condition: Stop if calibrated likelihoods fail to improve macro FNF1 on held-out streams or exceed the baseline probe cost by a preregistered tolerance.
- **Hypothesis:** Richer coverage of measurement failures changes the conclusion about MSN attribution quality and overall memory benefit.
  - Baseline: The current controlled benchmark and DEC-MEM configuration.
  - Primary metric: MSN precision, recall, and F1 together with overall FNLR and CPG on a benchmark with balanced, independently validated cause frequencies.
  - Stop condition: Stop if the benchmark cannot provide independently validated MSN cases or if the added cases do not yield sufficient support for a stable per-cause estimate.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:18.391336+00:00`
- Document SHA-256: `7b2898ae55b84506131278f9ad1c384019fd2273faa0d1e9bb405b275fc99f2d`
- Metadata SHA-256: `f1a02359f2b0eac7b92fa526bbbf13b9a2f4c1d5b5360cc60c6468ecd4b1e742`
- Blocks: 353
- Deterministic repair attempts: 0
