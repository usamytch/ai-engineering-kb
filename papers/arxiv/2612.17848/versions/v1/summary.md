# ReCaP: Resumable Code as Policy with On-Demand LLM Recovery

## Executive summary

ReCaP combines compiled Code-as-Policy with a zero-token coded monitor and an on-demand LLM recovery agent. Its central contribution is resumable execution: externalized state, phase contracts, fail-fast escalation, and level-triggered reconciliation let recovery repair a disturbance and return control without editing policy code. On roboSEUBench, ReCaP Hybrid reaches 62% upset success, versus 47% for task-tuned CaP with a warning and 83% for Direct Agent. It reduces nominal runtime output-token consumption 11.5× versus Direct Agent and reaches output-token break-even at roughly 2,470 episodes under 10% upset prevalence. The evidence supports a meaningful cost–resilience trade-off, but monitoring variance, incomplete reporting of experimental details, and limited physical validation constrain confidence in deployment-scale generality.

## Problem

**Statement.** The paper identifies a trade-off between Direct Agent control, which is more fault-resilient but incurs inference throughout execution, and compiled CaP, which has zero operational inference cost but is brittle under unexpected disturbances. Evidence: [b00007-6d0c836004] "Direct Agent incurs inference costs throughout execution, token consumption grows with execution length and scales linearly with task repetitions. In contrast, CaP pays a fixed upfront cost".

**Why it matters.** The problem matters because repeated robotic deployment combines routine execution cost with unpredictable faults. The paper argues that a useful system must both handle repetitive work efficiently and invoke an agent when needed. Evidence: [b00008-8c03857527] "handling repetitive tasks efficiently with code while invoking an agent only when a fault occurs or an unfamiliar situation arises".

**Scope.** The evaluation covers simulated single-event upsets across five simulators and a physical xArm7 testbed. Evidence: [b00047-af66ce907d] "38 physically plausible single-event upsets across 9 categories spanning 3 domains"; [b00049-0edcbc0b41] "across five simulators"; [b00078-b97271a0be] "using a 7-DoF xArm7".

## Method

ReCaP runs compiled CaP for nominal task execution, compiled CaM for zero-token monitoring, and an LLM recovery agent only after escalation. Recovery modifies the externalized physical or policy state, then a deterministic reconciler selects the highest valid phase for resumption. Evidence: [b00016-a178a6a5e6] "a compiled Code-as-Monitor (CaM) program observes tool calls and scene feedback, also at zero runtime token cost"; [b00025-e6379c33a1] "the runtime refreshes Ot and runs the deterministic reconciler".

### Key components

- ReCaP Coding Standard: re-entrant atomic phases with entry preconditions and physical postconditions. Evidence: [b00020-7e98ec01a1] "Every phase function fi must be re-entrant to support interruption and re-entry".
- Externalized program state containing task intent, ephemeral scene state, and policy parameters or calibration, exposed through checked policy seams. Evidence: [b00023-044cb5c1d0] "The runtime exposes checked interfaces, termed policy seams, for updating Θt".
- Fail-fast escalation that prohibits hidden retries and halts when preconditions, tools, or postconditions fail. Evidence: [b00024-b7a7c17bb8] "Hidden retry loops that mask hardware or perception faults are prohibited".
- Level-triggered reconciliation that skips completed phases and resumes at a valid unfinished phase. Evidence: [b00027-9b22dee500] "skipping completed phases 1–2 to resume directly at Lift".
- Offline multilevel skill discovery for execution, monitoring, and repair. Evidence: [b00033-21225edf33] "across three nested development environments (CaP world ⊂ Monitor world ⊂ Repair world".
- Explicit hand-back instruction to prevent full-episode takeover. Evidence: [b00017-25257f3aea] "an explicit runtime hand-back directive to the recovery agent to fix only what is needed and return control promptly to CaP".

### Assumptions

- The paired unassisted CaP run is an appropriate counterfactual for judging whether an alarm rescues a failure or harms a self-recovering episode. Evidence: [b00034-274726e774] "we judge alarms strictly against the paired unassisted CaP outcome on the same task, randomized initialization, and upset".
- Runtime recovery can act through checked tools and externalized state without editing the compiled code. Evidence: [b00044-1196a4ea3f] "the recovery agent acts through the same checked tools and externalized state Ot".
- The selected CaM and recovery configuration represents a practical deployment choice despite observed synthesis variance. Evidence: [b00069-af6a899ed2] "CaM exhibits substantial variance across independent code-generation runs".

## Main claims

- **ReCaP changes runtime inference from routine execution scaling toward fault-driven scaling.**
  - Evidence: [b00009-30e264be02] “inference cost no longer grows linearly with task repetitions, but instead scales with the real-world dynamics of the environment”
- **RCS and hand-back are jointly necessary for efficient mid-episode recovery.**
  - Evidence: [b00062-16f2bc6dd9] “Only when RCS is paired with an explicit hand-back instruction do the code structure and directive work together”
- **The monitor is a central cost–coverage trade-off, not merely an implementation detail.**
  - Evidence: [b00066-f5d9b26b44] “minimizing outcome-based FNR is the primary objective and lowering FPR is secondary”
- **The architecture supports physical recovery beyond simulation.**
  - Evidence: [b00078-b97271a0be] “we also replicate and test 12 SEUs from roboSEUBench on the physical testbed”

## Results

- **Under single-event upsets, ReCaP Hybrid reaches 62% task success, compared with 47% for CaP with a warning and 83% for Direct Agent.**
  - Context: This is the paper's main controlled comparison among compiled and online controllers.
  - Evidence: [b00058-cb1133b347] “This notice lifts upset success from 30% to 47%”; [b00059-84eddddb00] “ReCaP Hybrid, by contrast, lifts upset success to 62%”; [b00059-84eddddb00] “closing much of the gap to Direct Agent (83%)”
- **At nominal execution, ReCaP Hybrid reduces runtime consumption by 11.5× in output tokens and 15.7× in input tokens relative to Direct Agent.**
  - Context: The comparison is at λ=0, with CaM fixed as the zero-token monitor.
  - Evidence: [b00072-fcf13b2c5a] “At λ=0, corresponding to a nominal workspace with little to no faults, ReCaP Hybrid reduces runtime token consumption by 11.5× in output tokens and 15.7× in input tokens relative to Direct Agent”
- **At the modeled 30% upset rate, ReCaP Hybrid uses 0.49k output tokens per episode versus 2.49k for Direct Agent.**
  - Context: The result supports shallower runtime cost growth as upset prevalence rises.
  - Evidence: [b00072-fcf13b2c5a] “Even as upset prevalence rises to λ=30%, ReCaP Hybrid’s token cost grows much more slowly, reaching only 0.49k output tokens per episode compared to 2.49k for Direct Agent”
- **ReCaP Hybrid returns control to a named mid-episode phase in 80% of summonses and reduces overall episode token cost by 29% in output and 65% in input relative to Naive Hybrid.**
  - Context: This ablation isolates the interaction between RCS and explicit hand-back.
  - Evidence: [b00062-16f2bc6dd9] “ReCaP Hybrid returns control to a named mid-episode phase in 80% of summonses, cutting overall episode token cost by 29% in output and 65% in input relative to Naive Hybrid”
- **Increasing recovery reasoning from off to xhigh raises overall ReCaP Hybrid success from 62% to 69%, while output tokens rise from 0.53k to 16.6k.**
  - Context: The paper reports modest recovery gains against a large reasoning-token increase.
  - Evidence: [b00075-5bb552cdba] “lifting ReCaP Hybrid’s overall success rate from 62% to 69%”; [b00075-5bb552cdba] “from 0.53k to 16.6k for ReCaP Hybrid”

## Experimental evaluation

### Datasets

- roboSEUBench: 38 physically plausible single-event upsets across 9 categories and 3 domains, with paired clean and perturbed runs.
  - Evidence: [b00047-af66ce907d] “38 physically plausible single-event upsets across 9 categories spanning 3 domains”
- Five simulator environments: LIBERO-PRO, SimplerENV, ManiSkill3, RoboCasa365, and BEHAVIOR-1K.
  - Evidence: [b00049-0edcbc0b41] “roboSEUBench provides a common tool interface across five simulators: LIBERO-PRO, SimplerENV, ManiSkill3, RoboCasa365, and photorealistic BEHAVIOR-1K”
- Physical RoboNEST evaluation with a 7-DoF xArm7; the paper reports a grasp-loss demonstration and replication of 12 SEUs.
  - Evidence: [b00078-b97271a0be] “using a 7-DoF xArm7 equipped with wrist-mounted and external ego cameras”; [b00078-b97271a0be] “we also replicate and test 12 SEUs from roboSEUBench on the physical testbed”

### Baselines

- Direct Agent, three compiled CaP variants, and ReCaP Hybrid.
  - Evidence: [b00056-36915cbfb7] “we compare three compiled CaP baselines against Direct Agent and ReCaP Hybrid”
- CaP (gen), CaP (task tuned), and CaP (notice); the warning variant improves upset success but remains weak on far-OOD upsets.
  - Evidence: [b00057-7eb69334ab] “CaP (gen) runs a single debug-and-refine loop across all ID tasks”; [b00058-cb1133b347] “CaP (notice) also receives a general warning that the environment may change”; [b00058-cb1133b347] “its success drops to 20%”
- Naive Hybrid, RCS without hand-back, hand-back without RCS, Watcher variants, Multi-CaM, and CaM.
  - Evidence: [b00061-f4207ffb0d] “we compare Flat and RCS-structured code with and without an explicit hand-back instruction”; [b00067-5ef9837824] “we evaluate an LLM-based monitor baseline called the Watcher”

### Metrics

- Task success rate on clean, perturbed, ID, near-OOD, and far-OOD conditions.
  - Evidence: [b00048-586a7d1349] “score task completion over the resulting trajectory”; [b00052-c5bfbefcb3] “unseen out-of-distribution (OOD) tasks excluded from development better reflect realistic performance”
- Runtime input and output token consumption, including nominal cost, upset-rate scaling, and break-even behavior.
  - Evidence: [b00072-fcf13b2c5a] “Fig. 6 examines how runtime token cost scales with upset intensity under a Poisson arrival rate λ”
- Outcome-based FNR and FPR for monitors, plus fault rescue and false-alarm harm for interventions.
  - Evidence: [b00036-515649fb2e] “the false-positive rate (FPR) is the fraction of unassisted successes flagged”; [b00043-63aa52143d] “Fault rescue captures the share of otherwise failing episodes recovered through intervention, whereas harm captures how often an unnecessary summons disrupts an episode”

### Ablations

- RCS, specialized skills, and explicit hand-back are varied individually and in combination.
  - Evidence: [b00046-792339ec59] “Configurations progress from unstructured Naive (Flat) code to ReCaP Hybrid, which combines RCS, specialized skills (+Sk.), and an explicit hand-back instruction (+hb)”
- Monitor ablation compares coded CaM, Multi-CaM, and LLM Watcher history and thinking-effort variants.
  - Evidence: [b00069-451c2bb74d] “Multi-CaM cuts median FNR from 14.3% to 2.9% while raising FPR to 54.5%”
- Recovery thinking-effort ablation compares off, low, and xhigh.
  - Evidence: [b00075-5bb552cdba] “Fig. 7 varies test-time thinking effort (off, low, xhigh)”

### Negative results

- Flat code with recovery tends toward full-task takeover or runtime rewrite, and hand-back without resumable phase contracts restarts from phase zero in 64% of summonses.
  - Evidence: [b00061-f4207ffb0d] “takes over full task execution in 83% of summonses or attempts to debug and rewrite the policy at runtime”; [b00062-16f2bc6dd9] “restarts the task from phase zero in 64% of summonses”
- RCS alone still leaves full takeover in 79% of summonses.
  - Evidence: [b00062-16f2bc6dd9] “using RCS alone without a hand-back instruction still leaves the agent defaulting to full takeover in 79% of summonses”
- LLM Watchers improve detection but reintroduce recurring token cost, including on clean runs.
  - Evidence: [b00068-58e2021db8] “Watchers consume 1.0k–2.4k output tokens per episode even on clean runs”; [b00068-58e2021db8] “reintroducing linear token scaling with task execution”
- Higher recovery reasoning has diminishing returns relative to token cost.
  - Evidence: [b00075-5bb552cdba] “Given these diminishing returns on reasoning tokens, we adopt low thinking effort for ReCaP Hybrid”


## Limitations

- The paper reports substantial variance across independently synthesized CaMs, so a single deployed monitor may not represent the distribution of possible generated monitors.
  - Evidence: [b00069-451c2bb74d] “CaM exhibits substantial variance across independent code-generation runs”
- ID performance is development-contaminated and therefore may overstate generalization.
  - Evidence: [b00052-c5bfbefcb3] “ID scores naturally overstate generalization”
- The simulated fault protocol focuses on one upset per episode, limiting direct evidence about interacting or repeated disturbances.
  - Evidence: [b00048-586a7d1349] “We inject a single upset during an applicable phase”
- The physical evidence is a transfer demonstration and a reported replication of 12 SEUs; the supplied blocks do not provide physical success rates, repetitions, variance, or statistical uncertainty.
  - Evidence: [b00078-b97271a0be] “we also replicate and test 12 SEUs from roboSEUBench on the physical testbed”
- The reported cost advantage depends on the monitor avoiding frequent false summonses and on recovery staying bounded.
  - Evidence: [b00081-4421fefb43] “Frequent false summonses can erode runtime savings even under zero-token checks”

## Reproducibility

**Status:** partial

Reproduction of the headline comparisons is conceptually specified but not operationally complete from the supplied material. The status is therefore partial rather than strong.

**Available artifacts**

- The supplied text specifies the benchmark structure, simulator names, controller variants, model families, tool-call budgets, and several evaluation metrics.
- The supplied text identifies development and runtime models.

**Missing pieces**

- No code, prompts, generated CaP/CaM programs, skill libraries, seeds, exact task lists, sample counts, confidence intervals, or per-category result tables are supplied.
- The supplied blocks do not state release locations or artifact identifiers for benchmark implementations or physical-test procedures.
- The supplied text does not fully specify the Poisson-rate experiment, token accounting implementation, or statistical aggregation beyond selected reported values.

## AIDB assessment

- Novelty: High relative to the supplied paper description: the contribution combines compiled execution, coded monitoring, externalized state, resumable phase contracts, and on-demand recovery with explicit hand-back.
- Usefulness: Potentially high for repeated robotic deployments where routine inference cost matters and faults are sparse enough for bounded recovery to amortize synthesis.
- Confidence: medium
- Recommended action: read
- Rationale: The main simulated comparisons are strong enough to justify close technical review: ReCaP Hybrid reaches 62% upset success and shows lower nominal token cost, while ablations support the claimed role of RCS plus hand-back. Confidence remains medium because CaM variance, development-contaminated ID data, limited physical reporting, and incomplete reproducibility details leave important deployment questions unresolved.

## Uncertainties

- **How sensitive are the headline success and cost results to task composition, upset-category balance, random seeds, and the particular synthesized CaM?** — The paper reports CaM generation variance and development exposure, so aggregate results may not transfer uniformly across tasks or synthesis runs.
  - Evidence: [b00069-451c2bb74d] “CaM exhibits substantial variance across independent code-generation runs”; [b00052-c5bfbefcb3] “ID scores naturally overstate generalization”
- **What is the physical-test success rate and variability across the reported 12 replicated SEUs?** — Simulation-to-real transfer is central to the deployment argument, but the supplied text reports replication without outcome detail.
  - Evidence: [b00078-b97271a0be] “we also replicate and test 12 SEUs from roboSEUBench on the physical testbed”
- **At what upset frequency, persistence, or repair complexity does Direct Agent control become preferable?** — The discussion explicitly says sustained Direct Agent control may be justified when repeated diagnosis or continuous replanning is required.
  - Evidence: [b00080-323228655f] “sustained Direct Agent control can justify the additional inference cost”

## Open questions

- How do results change under multiple interacting upsets within one episode?
- What are the per-category and per-severity rescue, harm, FNR, and FPR distributions?
- How many independent CaP, CaM, and recovery generations were evaluated, and how were seeds and confidence intervals handled?
- What exact prompts, tool interfaces, code templates, and policy-seam safety checks are required for an independent implementation?
- How does ReCaP behave when a persistent fault cannot be corrected through exposed policy parameters?
- What physical success, latency, and token-cost distributions arise across the 12 reported real-world SEUs?

## Proposed AIDB experiments

- **Hypothesis:** ReCaP Hybrid retains a success and cost advantage over Direct Agent when episodes contain multiple independent disturbances, provided the recovery agent can hand back after each local repair.
  - Baseline: Direct Agent and compiled CaP with warning under the same multi-upset episodes.
  - Primary metric: Task success rate, with runtime output tokens per episode as a co-primary efficiency measure.
  - Stop condition: Stop if ReCaP Hybrid does not exceed compiled CaP success while using fewer runtime output tokens than Direct Agent across three consecutive upset-rate settings.
- **Hypothesis:** The reported aggregate result is robust to CaM synthesis variance and task resampling.
  - Baseline: The reported median CaM and ReCaP Hybrid configuration, compared with at least 20 independently synthesized CaMs evaluated on held-out tasks and upsets.
  - Primary metric: Median and interquartile range of task success, outcome-based FNR, FPR, fault rescue, and output tokens per episode.
  - Stop condition: Stop if the interquartile success range spans more than 20 percentage points or if the median no longer exceeds the compiled warning baseline.
- **Hypothesis:** Physical recovery generalizes beyond grasp loss and matches the simulated recovery ordering across upset categories.
  - Baseline: Physical Direct Agent, compiled CaP, and ReCaP Hybrid on the 12 replicated SEUs plus additional held-out physical upsets.
  - Primary metric: Physical task success rate with 95% confidence intervals, recovery latency, and output tokens per episode.
  - Stop condition: Stop if ReCaP Hybrid fails to improve success over compiled CaP on two or more upset categories or if physical recovery latency exceeds the Direct Agent baseline without a compensating success gain.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:21.989624+00:00`
- Document SHA-256: `faf3c1ffb1147adbc311da50aa9fad0a907b23c6c7339c2a7cbcf5ada8ca8462`
- Metadata SHA-256: `f4ad068aca9ab1c625c51942c1273d066701f54054702a203361bad9a15ab81f`
- Blocks: 115
- Deterministic repair attempts: 0
