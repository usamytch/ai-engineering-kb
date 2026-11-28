# Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing

## Executive summary

The paper shows that reusing one confusion-matrix correction across agents can badly bias success estimates when judge errors vary with trajectories. It derives the transport bias, distinguishes point identification from bounds, and connects randomized human audits, cross-fitted AIPW, anytime-valid monitoring, and simultaneous rank sets. Semi-synthetic simulations strongly favor audited AIPW over scalar correction, including under sparse calibration support and judge dependence. The framework is practically useful and unusually explicit about assumptions, but evidence is mainly simulated: public-data analyses were not rerun, real live-judge validation is absent, and key implementation artifacts and simulation specifications are not supplied in the provided document.

## Problem

**Statement.** Agent leaderboards often estimate one judge sensitivity and specificity on a calibration sample and reuse them for every agent. This is unsafe when judge accuracy depends on trajectory covariates and agents induce different trajectory distributions, because the transported correction may be biased or even reverse an ordering.

**Why it matters.** Expert labels are expensive, so LLM judges are attractive at scale. A biased correction can turn measurement error into incorrect abilities, rankings, and confidence claims; repeated monitoring and task clustering add further routes to invalid inference.

**Scope.** The paper studies binary expert outcomes and binary judge verdicts, trajectory-dependent misclassification, one- and three-judge identification, randomized human auditing, adaptive monitoring, and rank inference. Its main empirical evidence consists of newly executed semi-synthetic simulations; causal effects of trajectory length, ordinal quality, multi-objective evaluation, and real live-judge deployment remain outside the demonstrated scope.

## Method

The paper first formalizes each agent’s ability as its expert-label success probability and allows judge sensitivity and specificity to vary with trajectory covariates. It derives the probability limit and exact bias of an oracle-calibrated scalar Rogan–Gladen correction. It then separates regimes: conditional point identification where calibration supports both outcome classes and the judge is informative; partial-identification sets where support fails; and model-based inversion using three conditionally independent judges. For dependable estimation, it proposes randomized audits with known inclusion probabilities and cross-fitted AIPW. A pilot estimates conditional label uncertainty, after which a positivity-constrained allocation assigns the second-wave audit budget. A predictable e-process yields confidence sequences under a stable target, while simultaneous intervals, directional familywise control, and cluster-aware procedures propagate uncertainty into rank sets.

### Key components

- Exact transport-bias decomposition linking agent-specific trajectory shift to trajectory-dependent judge sensitivity and specificity.
- Support diagnostics and bounds when calibration does not cover the target; dependence-envelope sensitivity sets for judge panels.
- Three-judge latent-class inversion under conditional independence, positive Youden indices, and nondegenerate conditional prevalence.
- Cross-fitted AIPW under randomized audit inclusion, plus bounded design-aware allocation learned from a pilot wave.
- Anytime-valid e-process monitoring under predictable audit rules and a stable target.
- Simultaneous, identification-robust, and cluster-aware rank inference rather than a single point ordering.

### Assumptions

- The judge is blind to agent identity conditional on trajectory covariates and the expert outcome.
- Conditional point correction requires calibration support for both outcome classes wherever the target has mass and a nonzero, practically bounded-away-from-zero Youden index.
- Three-judge point identification requires conditional independence given covariates and outcome, positive judge Youden indices, and conditional prevalence strictly between its endpoints.
- A dependence-envelope set is only meaningful relative to an externally justified bound; that bound is not identified by the same three-judge observations.
- AIPW requires independently randomized audits with known positive inclusion probabilities, valid human labels, and imputations that exclude the episode’s own label.
- Unbiased inference for an agent’s population ability assumes independently drawn episodes; anytime monitoring additionally requires predictable rules and a stable target.
- Leaderboard inference must account for the task-generating cluster and control directional familywise error.

## Main claims

- **A transported scalar correction is consistent for an agent only when its agent-specific changes in sensitivity and specificity cancel in the derived bias numerator; average judge accuracy alone is insufficient.**
  - Evidence: [b00022-3cddc68388] “The correction is consistent for agent a exactly when the numerator of eq:bias vanishes.”; [b00023-33d5237e76] “the bias couples trajectory shift with judge accuracy, not just a low average accuracy.”
- **When calibration lacks target support, an agent’s ability need not be point identified; the appropriate output is a bound or outer set rather than extrapolated point correction.**
  - Evidence: [b00027-191a01bb69] “_a is not nonparametrically point identified from the calibration law and agent a 's own records.”; [b00029-464c0554f5] “This set is sharp up to its endpoints, given the calibration law and agent a 's own records, when _a(X U_1)=0 ; otherwise, or when other agents' records are pooled through the shared curves, it is a valid outer set.”
- **Three judges can identify conditional prevalence and operating curves only under a restrictive conditional-independence model; two judges are generally insufficient, and dependence bounds require external justification.**
  - Evidence: [b00036-2d25b62990] “these moments identify (x) and all operating curves at x , hence _a= _a (X) . Two judges are generically insufficient.”; [b00039-daae259fb1] “The bound is not identified from the same three-judge law: it must come from external human calibration, held-out perturbations, or a preregistered range”
- **Randomized auditing supports design-based AIPW validity even with a wrong imputation model, provided the audit design and data-use restrictions hold.**
  - Evidence: [b00045-1b0d3b706e] “this estimator is exactly design-unbiased for the finite-population mean n^ -1 _iY_i”; [b00045-1b0d3b706e] “even when the imputation model is wrong”
- **The proposed confidence sequence remains valid under adaptive auditing and optional stopping only for a stable target and predictable design.**
  - Evidence: [b00055-3f4714cd40] “Assume design randomization as above, past-measurable audit rules and imputations, known _t _ >0 , binary outcomes, and a stable target”; [b00057-f904f60789] “The guarantee is finite-sample and holds under adaptive auditing, repeated inspection and arbitrary stopping.”

## Results

- **On the four-agent benchmark, oracle scalar transport performed poorly: MAE 0.168, maximum bias 0.245, mean pointwise coverage 0.016, and exact full-ranking recovery 0/250. Conditional oracle and the two audited procedures had MAE 0.018, 0.023, and 0.021, coverage 0.939, 0.939, and 0.950, while both audited estimators kept maximum bias below 0.003.**
  - Context: This is the strongest controlled comparison because all procedures used the same episodes. The scalar baseline had oracle calibration, isolating transport error rather than calibration-estimation noise. The conditional comparator is itself an oracle and therefore not a directly deployable baseline.
  - Evidence: [b00066-3f0a5d57a3] “Four-agent benchmark, 250 replications, same episodes for all procedures.”; [b00068-2d94cb16c2] “Scalar: MAE 0.168 (MC95 [0.163,0.173] ), maximum bias 0.245, mean pointwise coverage 0.016 [0.010,0.026] , exact full ranking 0/250.”; [b00068-2d94cb16c2] “Conditional oracle, uniform-audit AIPW, design-aware AIPW: MAE 0.018 [0.017,0.019] , 0.023 [0.022,0.024] , 0.021 [0.020,0.022] ; coverage 0.939, 0.939, 0.950;”; [b00068-2d94cb16c2] “maximum bias below 0.003 for both audited estimators; agent-wise bias intervals include zero.”
- **In the 48-cell support stress test, supported target mass increased from 0.209 to 0.805 as calibration size grew from 600 to 4,800. The cellwise plug-in’s MAE improved from 0.188 to 0.077, whereas AIPW with a 12% randomized audit remained at 0.018--0.020.**
  - Context: The result illustrates the data demand created by conditioning on richer trajectories. It supports auditing over cellwise extrapolation, but total target-episode counts are not reported, so calibration-label and audit-label costs cannot be compared directly.
  - Evidence: [b00031-cdbdc3fac7] “We take X=( length ,\ task family ,\ tool-call intensity ) with 4 4 3=48 cells and require at least five calibration labels per outcome class in a cell.”; [b00031-cdbdc3fac7] “The mean target mass with such support is only 0.209, 0.421, 0.643 and 0.805 for 600, 1,200, 2,400 and 4,800 calibration labels.”; [b00031-cdbdc3fac7] “A cellwise plug-in with pooled fallback has mean absolute error (MAE) 0.188, 0.158, 0.119 and 0.077, whereas AIPW with a 12\% uniform randomized audit stays at 0.018--0.020.”
- **Under increasing shared judge dependence, label-free MAE rose from 0.0085 to 0.0343 as conditional dependence reached 0.231, while AIPW using a 10% randomized human audit stayed between 0.0062 and 0.0096. In the worked shared-factor example, the independence estimate 0.502 missed the truth 0.525, while the reported sensitivity intervals contained it.**
  - Context: This is a consequential negative result for replacing human labels with judge panels. The dependence envelopes are sensitivity analyses, not data-identified confidence intervals, and one reported envelope is simulation-matched oracle information.
  - Evidence: [b00039-daae259fb1] “As conditional dependence grows to 0.231, label-free MAE rises from 0.0085 to 0.0343, while AIPW with a 10\% randomized human audit stays between 0.0062 and 0.0096.”; [b00039-daae259fb1] “the independence point 0.502 misses the truth 0.525; a half-envelope gives [0.457,0.547] and the simulation-matched oracle envelope [0.413,0.597] .”
- **Repeated nominal Wald monitoring jointly covered only 0.535 across 200 streams through the final look, whereas the confidence sequence covered 0.995; the confidence sequence was wider at the final look. Separately, ignoring repository clusters produced false splits at 0.188 and coverage 0.813, while repository-cluster Holm reduced false splits to 0.035 and restored coverage to 0.965.**
  - Context: These simulations demonstrate two distinct inference failures: optional repeated inspection and pseudo-replication across clustered tasks. The evidence also makes the confidence-sequence width cost explicit.
  - Evidence: [b00058-ff888b0e35] “Across 200 streams monitored after every episode up to t=3 , 000 , repeated nominal Wald intervals jointly cover only 0.535”; [b00058-ff888b0e35] “whereas the confidence sequence covers 0.995 ( [0.972,0.999] ). The price is width: at the final look, the confidence sequence was on average wider than the Wald interval.”; [b00063-88678f8899] “treating tasks as independent gives a familywise false split rate of 0.188 ( [0.152,0.229] ) and simultaneous coverage 0.813.”; [b00063-88678f8899] “Repository-cluster Holm reduces false splits to 0.035 ( [0.021,0.058] ) and restores coverage to 0.965”

## Experimental evaluation

### Datasets

- Four-agent semi-synthetic benchmark with shared episodes across procedures; all simulation studies were newly executed.
  - Evidence: [b00066-3f0a5d57a3] “Four-agent benchmark, 250 replications, same episodes for all procedures.”; [b00079-8db18b48bd] “Newly executed : all simulation studies, including the four-agent benchmark”
- A synthetic rich-trajectory design using length, task family, and tool-call intensity, discretized into 48 cells.
  - Evidence: [b00031-cdbdc3fac7] “We take X=( length ,\ task family ,\ tool-call intensity ) with 4 4 3=48 cells”
- A shared-factor three-judge simulation for dependence sensitivity and a clustered simulation with repositories as task-generating units.
  - Evidence: [b00039-daae259fb1] “In an executed shared-factor example”; [b00063-88678f8899] “with 40 independent repositories, 10 tasks each and eight truly tied systems”
- AgentRewardBench operating curves and a historical audit of SWE-bench Verified systems are source-preserved contextual evidence, not independently rerun results.
  - Evidence: [b00079-8db18b48bd] “Source-preserved : the AgentRewardBench operating curves and a historical rank audit of 134 SWE-bench Verified systems (not publicly released)”

### Baselines

- Uncorrected judge-positive rate (“Raw”).
  - Evidence: [b00066-3f0a5d57a3] “``Raw'' is the uncorrected judge rate”
- Oracle-calibrated scalar confusion-matrix plug-in, intended to isolate transport error.
  - Evidence: [b00016-b195d25bbf] “Our scalar baseline is the confusion-matrix plug-in with oracle calibration, so its remaining error is transport error.”
- Conditional oracle using trajectory-conditional operating curves.
  - Evidence: [b00066-3f0a5d57a3] “``conditional curve'' is the conditional oracle of Table”
- Uniform-audit EIF/PPI AIPW and design-aware uncertainty-allocated AIPW.
  - Evidence: [b00066-3f0a5d57a3] “``AIPW uniform'' is the uniform-audit EIF/PPI baseline ; ``AIPW uncertainty'' is design-aware AIPW.”
- Three-judge moment inversion under independence versus randomized human auditing under dependence.
  - Evidence: [b00068-2d94cb16c2] “Three-judge moments under shared dependence vs.\ 10\% randomized audit”
- Repeated fixed-time Wald intervals versus the e-process confidence sequence; independent-task inference versus cluster-aware Holm and wild-bootstrap Romano–Wolf.
  - Evidence: [b00058-ff888b0e35] “repeated nominal Wald intervals jointly cover only 0.535”; [b00063-88678f8899] “a cluster wild-bootstrap Romano--Wolf stepdown keeps null coverage at 0.980.”

### Metrics

- Mean absolute error, maximum absolute agent bias, mean pointwise coverage, exact-ranking recovery, and probability of exact ranking.
  - Evidence: [b00066-3f0a5d57a3] “Left: maximum absolute agent bias. Right: probability of the exact ranking.”; [b00068-2d94cb16c2] “Scalar: MAE 0.168”; [b00068-2d94cb16c2] “mean pointwise coverage 0.016”
- Effective target support: target probability mass in cells meeting the calibration-support threshold.
  - Evidence: [b00031-cdbdc3fac7] “require at least five calibration labels per outcome class in a cell. The mean target mass with such support is only 0.209”
- Variance ratio to oracle allocation for design-aware auditing.
  - Evidence: [b00049-7f5c7219f2] “the variance ratio to the oracle falls from 1.076 at 20,000 episodes to 1.038 at 10^5 and 1.018 at 5 10^5”
- Joint or simultaneous coverage, familywise false-split rate, and null coverage for rank inference.
  - Evidence: [b00063-88678f8899] “familywise false split rate of 0.188”; [b00063-88678f8899] “simultaneous coverage 0.813”

### Ablations

- Calibration-size stress test across progressively larger labeled calibration samples while comparing cellwise plug-in and fixed-rate audit AIPW.
  - Evidence: [b00031-cdbdc3fac7] “for 600, 1,200, 2,400 and 4,800 calibration labels.”
- Conditional-dependence sweep comparing label-free three-judge estimation with randomized-audit AIPW.
  - Evidence: [b00039-daae259fb1] “As conditional dependence grows to 0.231, label-free MAE rises from 0.0085 to 0.0343”
- Episode-count scaling study for learned two-wave allocation against oracle and uniform auditing.
  - Evidence: [b00049-7f5c7219f2] “Over 500 replications, the variance ratio to the oracle falls from 1.076 at 20,000 episodes to 1.038 at 10^5 and 1.018 at 5 10^5 , while uniform auditing stays at 1.077.”

### Negative results

- Oracle scalar calibration never recovered the complete four-agent ranking in the reported replications.
  - Evidence: [b00068-2d94cb16c2] “exact full ranking 0/250.”
- Even a large calibration sample left incomplete support and substantial cellwise plug-in error in the rich-covariate setting.
  - Evidence: [b00080-38a9c9338c] “with 4,800 labels it is still 0.077.”
- Three-judge independence inversion missed the truth under shared dependence; the dependence bound cannot be learned from the same judge panel.
  - Evidence: [b00039-daae259fb1] “the independence point 0.502 misses the truth 0.525”; [b00039-daae259fb1] “The bound is not identified from the same three-judge law”
- Repeated Wald intervals lost joint coverage, while the valid confidence sequence paid a width penalty.
  - Evidence: [b00058-ff888b0e35] “repeated nominal Wald intervals jointly cover only 0.535”; [b00058-ff888b0e35] “The price is width: at the final look, the confidence sequence was on average wider than the Wald interval.”
- Ranking interval midpoints were severely invalid under partial identification.
  - Evidence: [b00062-fb720ac4f1] “only 0.037 ( [0.027,0.051] ) for rankings built from interval midpoints, whose exact recovery is 0/1,000.”


## Limitations

- The principal evidence is semi-synthetic rather than a deployment on real agents with live judges, limiting external-validity conclusions.
  - Evidence: [b00082-b21c66bc9e] “The main results are semi-synthetic; real agent data with live LLM judges is still needed.”
- The public-data analyses were not independently rerun, and judge-generation settings are only as complete as upstream documentation.
  - Evidence: [b00082-b21c66bc9e] “The public-data analyses are not rerun; their judge settings (temperature, top-p, seed) are available only to the extent documented upstream.”
- The paper does not establish a causal effect of trajectory length because its preregistered paired intervention was not run.
  - Evidence: [b00082-b21c66bc9e] “A paired intervention on trajectory renderings is preregistered and powered but not run, so no causal effect of length is claimed.”
- Human expert labels are assumed to be the reference rather than modeled as noisy or disputed measurements.
  - Evidence: [b00082-b21c66bc9e] “Expert labels are treated as the reference.”
- The rich-covariate study uses discretized cells and does not validate continuous high-dimensional nuisance learning, ordinal judgments, or multi-objective quality.
  - Evidence: [b00082-b21c66bc9e] “The rich- X study is discretized; continuous high-dimensional nuisance learning and ordinal or multi-objective quality remain open.”
- Dependence-envelope conclusions require a defensible external bound, while simulation intervals quantify Monte Carlo precision rather than external validity.
  - Evidence: [b00082-b21c66bc9e] “Envelope sets need a defensible external envelope, and Monte-Carlo intervals measure simulation precision, not external validity.”
- Anytime validity excludes important settings such as clustered tasks, small benchmarks sampled without replacement, agent updates, and mixed agents unless the target and dependence structure are reformulated.
  - Evidence: [b00058-ff888b0e35] “not for clustered tasks, sampling without replacement from a small benchmark, agent updates, or mixed agents.”

## Reproducibility

**Status:** weak

Conceptual reproducibility is partial because the estimands, assumptions, and main inferential constructions are described, but computational reproducibility is weak from the supplied material. Exact replication of the headline simulations would require code, data-generating specifications, seeds, and raw outputs. The unreleased historical audit and non-rerun public-data analyses further limit independent verification.

**Available artifacts**

- The supplied paper states that all simulation studies were newly executed.
- The paper provides mathematical definitions, proof sketches, procedural assumptions, and aggregate simulation results.
- AI assistance is disclosed, and the authors state that they checked the sources, statements, and numbers.

**Missing pieces**

- No code repository, executable scripts, data files, random seeds, or environment specification is provided in the supplied metadata or document blocks.
- The semi-synthetic data-generating processes and full parameter settings are not sufficiently specified in the supplied blocks for exact reconstruction.
- The historical rank audit is described as not publicly released.
- Target-episode counts are absent from the rich-trajectory cost comparison, preventing a direct comparison of label counts.
- The preregistered paired intervention is mentioned but neither its registration artifact nor results are supplied.

## AIDB assessment

- Novelty: The individual ingredients are acknowledged as established; the novelty is the integrated, assumption-explicit chain from trajectory-dependent transport bias through identification, randomized auditing, anytime monitoring, and rank propagation. The exact bias characterization and the operational decision protocol are the most distinctive contributions.
- Usefulness: High for teams building judge-based agent leaderboards. The work supplies a practical diagnostic hierarchy: check support and informativeness, prefer randomized audits when feasible, use sensitivity sets when dependence is not justified away, and report simultaneous rank sets. Adoption should initially focus on the framework and audit design rather than treating the simulation magnitudes as externally validated performance guarantees.
- Confidence: medium
- Recommended action: read
- Rationale: The theoretical framing is coherent and the controlled simulations reveal large, consequential failures of common scalar corrections, repeated Wald monitoring, midpoint rankings, and independence-based judge panels. Confidence is moderated by semi-synthetic evidence, missing computational artifacts, non-rerun public evidence, and the absence of a completed live-judge study. AIDB should track and test the protocol on a real benchmark before recommending broad adoption.

## Uncertainties

- **How large trajectory-conditioned judge error shifts are in current, live agent evaluations is unresolved.** — The practical value of conditional correction or auditing depends on the prevalence and magnitude of transport bias outside the simulations.
  - Evidence: [b00082-b21c66bc9e] “real agent data with live LLM judges is still needed.”
- **The causal role of trajectory length versus correlated task or failure characteristics remains unknown.** — Interventions based only on shortening or normalizing trajectories could fail if length is merely a proxy.
  - Evidence: [b00010-5db316ff67] “they are not new evidence and do not show that length alone causes the drop.”
- **A defensible magnitude for judge-dependence envelopes is not learned from panel outputs.** — Without external calibration, sensitivity sets may be either implausibly narrow or too broad to certify rankings.
  - Evidence: [b00039-daae259fb1] “otherwise only the independence point and a sensitivity curve should be reported.”
- **The relative human-label cost of large external calibration and target auditing cannot be determined from the reported rich-trajectory example.** — Operational adoption requires a budget comparison in absolute labels, not only rates and error.
  - Evidence: [b00080-38a9c9338c] “Label counts are not compared, as the number of target episodes is not reported here.”

## Open questions

- Will randomized-audit AIPW preserve its bias and coverage advantages with live, nondeterministic judges and genuinely heterogeneous agents?
- How sensitive are results to human-label disagreement or systematic expert error?
- What audit fraction and positivity floor minimize total evaluation cost at a required ranking precision?
- Can dependence-envelope bounds be calibrated prospectively from held-out human labels and remain valid after judge or prompt updates?
- How should the confidence-sequence construction be extended to clustered, finite-benchmark, drifting-agent, or mixed-agent targets?
- Does continuous high-dimensional nuisance learning preserve design validity while materially improving efficiency over coarse cells?

## Proposed AIDB experiments

- **Hypothesis:** On a frozen real-agent benchmark with live LLM judges, oracle scalar transport will show larger absolute bias and lower simultaneous rank coverage than cross-fitted AIPW using a preregistered randomized target audit.
  - Baseline: Oracle-calibrated scalar confusion-matrix correction using an independently labeled calibration sample; also report the uncorrected judge rate.
  - Primary metric: Maximum absolute agent bias against blinded expert labels, with simultaneous rank-set coverage as a co-primary safety metric.
  - Stop condition: Stop for success when the preregistered confidence interval for the paired reduction in maximum absolute bias excludes zero and rank-set coverage meets its nominal target; stop for futility when the interval excludes the prespecified minimum useful improvement.
- **Hypothesis:** Holding task content and outcome fixed, increasing rendered trajectory length causes a measurable decline in judge sensitivity or specificity rather than merely correlating with harder tasks.
  - Baseline: Original trajectory rendering for the same episode, judged under identical model, prompt, and decoding settings.
  - Primary metric: Paired change in judge correctness between original and length-modified renderings, stratified by expert outcome.
  - Stop condition: Stop after the preregistered paired sample size is reached, or under a prespecified sequential design when the confidence sequence either excludes zero in the predicted direction or excludes the minimum practically important effect.
- **Hypothesis:** An externally calibrated dependence envelope from held-out audited episodes yields valid but narrower ability and rank sets than an unrestricted sensitivity analysis, while avoiding the undercoverage of conditional-independence inversion.
  - Baseline: Three-judge conditional-independence point inversion and randomized-audit AIPW on the same target episodes.
  - Primary metric: Simultaneous coverage and average width of agent ability sets, followed by average size of the induced rank sets.
  - Stop condition: Stop after the held-out audit budget is exhausted; reject the envelope procedure if simultaneous coverage falls below its preregistered target, and accept practical utility only if coverage is maintained while average set width improves over the unrestricted sensitivity range.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:45:17.662903+00:00`
- Document SHA-256: `3bae17d62cb9add818a8111bfd364896c484a59ea2f676d8d0b8fef1f774c562`
- Metadata SHA-256: `233e044cedb02a1fc8c1f62ca72aff721090b81185a1f2abb23f20874b3ed603`
- Blocks: 85
- Deterministic repair attempts: 0
