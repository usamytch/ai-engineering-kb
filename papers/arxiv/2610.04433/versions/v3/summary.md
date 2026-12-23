# What Does a Harness Buy? Tokens, Mostly.

## Executive summary

The paper evaluates seven models across Claude Code, mini-SWE-agent, and OpenCode, with reruns on SWE-bench Verified plus spreadsheet and data-analysis benchmarks. It finds no consistently superior harness: aggregate differences are small or bounded, and harness swaps change about as many task outcomes as reruns. Important model–harness interactions remain: OpenCode trails by 8 to 9 points for one model but leads by 14 on another. Cost is similarly model-dependent, ranging from under 10% to 3 to 4 times. The central evaluation recommendation is to report every harness comparison alongside an unchanged rerun. The evidence is substantial, but external validity is limited because the two non-software benchmarks use one model and smaller effects may remain unresolved.

## Problem

**Statement.** The paper asks whether changing a coding-agent harness changes pass rate more than rerunning the same model, harness, and tasks unchanged.

**Why it matters.** Harness engineering and leaderboard results may conflate harness effects with run-to-run variation. The paper states that prior work generally lacked the rerun control needed to separate these sources.

**Scope.** The study covers three production harnesses, seven models, SWE-bench Verified task subsets, SpreadsheetBench Verified, DABstep, and additional checks including Terminal-Bench 2.1 and a vendor harness.

## Method

The design fixes model and tasks, swaps the harness, and repeats unchanged configurations so each harness difference can be compared with rerun variation.

### Key components

- Three production harnesses: Claude Code, mini-SWE-agent, and OpenCode.
- Seven models run across the three main harnesses; selected configurations receive reruns.
- SWE-bench Verified is divided into hard45 and pool447; two additional benchmarks test non-repository tasks.
- Runs are offline during the agent phase, with the model endpoint and host machine allowed.
- Paired task-level comparisons use McNemar tests and Newcombe intervals for single runs, and bootstrap or paired-t intervals when runs are averaged.
- Cost is computed from per-trial token counts and vendor list prices for API-served models.

### Assumptions

- The unchanged rerun is the relevant yardstick for judging whether a harness difference exceeds stochastic variation.
- Task-level paired comparisons are appropriate because harnesses are evaluated on the same tasks.
- The reported production configurations represent the harnesses as shipped, while intentionally aligned settings are treated as controlled conditions.

## Main claims

- **No harness leads consistently across models, and the best harness changes by model.**
  - Evidence: [b00039-1b2cb28c4c] “No harness leads consistently across the seven models. On hard45, the harness with the highest pass rate changes from model to model”; [b00070-1dfef0de67] “Which harness is better has no answer apart from the model.”
- **A harness swap changes approximately as many task outcomes as an unchanged rerun.**
  - Evidence: [b00048-c4fc435784] “On hard45, reruns flip 13% of tasks at the median and harness swaps the same 13%, while model swaps flip 26%.”
- **Harness effects exist in particular model–harness pairings and can reverse direction across models.**
  - Evidence: [b00053-91b56433ab] “with Qwen3.8-27B on pool447, OpenCode trails Claude Code and mini-SWE-agent by 8 to 9 points”; [b00055-844b499004] “With DeepSeek-V4.1-Flash on hard45, OpenCode passes 27 of the 45 tasks in each of two runs and mini-SWE-agent passes 21 and 20, a lead of 14 points”
- **Harness cost differences depend strongly on the model.**
  - Evidence: [b00063-1885e97301] “the most expensive harness costs under 10% more than the cheapest with DeepSeek-V4.1-Flash on pool447 and with Claude Opus 5.5 on hard45, and 3 to 4 times as much with GLM-5.3-Flash on hard45”
- **The paper recommends pairing harness comparisons with an unchanged rerun.**
  - Evidence: [b00071-2fab6bab21] “For evaluators, the consequence is to report a rerun with every harness difference”; [b00075-01c644fbf9] “We recommend that every reported harness difference come with a rerun of the same configuration.”

## Results

- **Across hard45, each harness is the top performer on two models, while Claude Code and mini-SWE-agent tie on the seventh; averaged differences are small and all reported 95% intervals cover zero.**
  - Context: This is the main cross-model pass-rate comparison.
  - Evidence: [b00039-1b2cb28c4c] “Each harness is the top one on two models, and on the seventh, DeepSeek-V4-Flash, Claude Code and mini-SWE-agent tie. Averaged over the seven models on hard45, Claude Code is 0.4 points above mini-SWE-agent and 1.5 above OpenCode, mini-SWE-agent is 1.1 above OpenCode, and all three 95% intervals cover zero”
- **On pool447, eight of twelve single-model harness differences are bounded within 5 points, and the Claude Code versus mini-SWE-agent average difference is 0.2 points with a 90% interval of [−0.9,+1.2].**
  - Context: The paper uses pool447 for tighter equivalence-style bounds because it contains substantially more scored tasks than hard45.
  - Evidence: [b00042-eef3837b09] “eight of the twelve single-model differences between two harnesses are within 5 points”; [b00042-eef3837b09] “differ by 0.2 points (90% interval [−0.9,+1.2])”
- **On hard45, median flip rates are 13% for reruns and 13% for harness swaps, compared with 26% for model swaps; on pool447 with DeepSeek-V4.1-Flash, harness swaps flip 7 to 8% and reruns 6 to 8%.**
  - Context: Flip rate measures how often paired runs disagree on task outcomes, not the net pass-rate difference.
  - Evidence: [b00048-c4fc435784] “On hard45, reruns flip 13% of tasks at the median and harness swaps the same 13%, while model swaps flip 26%.”; [b00048-c4fc435784] “On pool447 with DeepSeek-V4.1-Flash, a harness swap flips 7 to 8% of tasks and a rerun 6 to 8%.”
- **The strongest negative pairing is OpenCode with Qwen3.8-27B: OpenCode trails the other harnesses by 8 to 9 points on pool447, and output-cap checks raise passes from 86 of 146 to 99 of 146, but the result is short of significance.**
  - Context: The authors attribute the deficit partly to OpenCode not continuing responses cut off by its output cap; wall-clock checks did not explain it.
  - Evidence: [b00053-91b56433ab] “with Qwen3.8-27B on pool447, OpenCode trails Claude Code and mini-SWE-agent by 8 to 9 points”; [b00054-9a0d21b529] “a larger cap lifts its passes from 86 to 99 of 146 trials (p = 0.076), which is consistent with truncation losing tasks, short of significance.”
- **For DeepSeek-V4.1-Flash on hard45, OpenCode leads mini-SWE-agent by 14 points over two runs, while on pool447 the same pair is under 2 points apart.**
  - Context: This demonstrates that both model identity and task set can change the observed harness effect.
  - Evidence: [b00055-844b499004] “OpenCode passes 27 of the 45 tasks in each of two runs and mini-SWE-agent passes 21 and 20, a lead of 14 points”; [b00055-844b499004] “On pool447 with the same model, the same two harnesses are under 2 points apart.”
- **Cost varies from near parity to multi-fold differences: GLM-5.3-Flash on hard45 has a 3.2× to 4.0× per-trial spread, while DeepSeek-V4.1-Flash on pool447 has a 1.03× spread.**
  - Context: The largest cost difference did not produce a detectable pass-rate gain for Claude Code.
  - Evidence: [b00062-7581731518] “GLM-5.3-Flash, hard45 (CNY) 1.81 / 2.09 0.97 / 1.06 0.56 / 0.52 3.2× / 4.0×”; [b00062-7581731518] “DeepSeek-V4.1-Flash, pool447 (CNY) 0.143 0.148 0.147 1.03× 1.05×”; [b00063-1885e97301] “With GLM-5.3-Flash, where the difference is largest, the extra spending bought no detectable gain in passes”

## Experimental evaluation

### Datasets

- SWE-bench Verified: 500 tasks, with 8 network-dependent tasks dropped; hard45 contains 45 tasks and pool447 contains 447 remaining tasks, of which 445 can be scored in the relevant comparisons.
  - Evidence: [b00029-2978706a0a] “SWE-bench Verified (Jimenez et al., 2024; OpenAI, 2024) has 500 tasks. Eight need a public web service to verify and are dropped”; [b00029-2978706a0a] “hard45 is every task in the two hardest annotated difficulty bands, 1 to 4 hours and over 4 hours (42 and 3 tasks), taken whole so that no sampling is involved. pool447 is the other 447 tasks, of which 445 can be scored.”
- SpreadsheetBench Verified contains 400 spreadsheet-editing tasks; DABstep contributes 150 randomly drawn hard data-analysis tasks.
  - Evidence: [b00029-2978706a0a] “SpreadsheetBench Verified, 400 spreadsheet-editing tasks, and 150 tasks drawn at random from the hard tasks of DABstep”
- Terminal-Bench 2.1 is used only as a transfer check with Qwen3.6-35B-A3B on 53 no-network tasks.
  - Evidence: [b00210-4607aac11d] “We ran the three harnesses once with Qwen3.6-35B-A3B on the 53 Terminal-Bench 2.1 tasks whose reference solutions need no network”

### Baselines

- The primary baseline is an unchanged rerun: the same model, harness, tasks, and settings run again.
  - Evidence: [b00008-d122327f41] “A rerun is the same model in the same harness on the same tasks, run again with nothing changed.”
- Model swaps serve as a larger-change comparator in flip-rate analysis.
  - Evidence: [b00047-3a2c11770f] “Rerun pairs share model and harness, harness-swap pairs share the model, and model-swap pairs share the harness.”

### Metrics

- Pass rate and paired pass-rate differences in percentage points.
  - Evidence: [b00031-32f6a8f237] “A difference always refers to pass rate, and costs are compared as multiples or percentages.”
- Flip rate, the share of tasks whose outcomes differ between two runs.
  - Evidence: [b00031-32f6a8f237] “A flip is a task whose outcome, pass or fail, differs between two runs, and the flip rate of two runs is the share of such tasks.”
- Token-based cost per trial and cost per solved task.
  - Evidence: [b00033-c569aef785] “Cost is each trial’s own token counts, divided into cached input, uncached input, and output, multiplied by the vendor’s list price for the model.”
- Jaccard similarity between sets of edited source files.
  - Evidence: [b00049-66a3c246a8] “we compare the sets of source files that two trials on the same task end up editing, by Jaccard similarity”

### Ablations

- Output-cap and wall-clock checks for OpenCode on Qwen3.8-27B.
  - Evidence: [b00191-322adbbde8] “OpenCode rerun at 36,000 s (Qwen3.8-27B, hard45, two runs) Trials ended by the wall clock fall from 12 to 0; passes go from 31/89 to 32/89. On pool447 no OpenCode trial was ended by the wall clock. It does not explain the deficit.”; [b00191-322adbbde8] “Cap of 32k against 131k output tokens on the 73 affected pool447 tasks (Qwen3.8-27B, two runs each) Passes go from 86/146 to 99/146 (p=0.076): consistent with truncation losing tasks, short of significance.”
- Thinking-on versus thinking-off comparisons for Qwen3.6-35B-A3B and HY4-Preview.
  - Evidence: [b00164-3a22d2d904] “Switching thinking off hurts Qwen3.6-35B-A3B under mini-SWE-agent and leaves it about where it was under Claude Code and OpenCode”
- Claude Opus 5 settings ablations remove file-edit tools, remove the shell, or use an older Claude Code release.
  - Evidence: [b00068-149595e8b7] “removing the file-edit tools, removing the shell, and using a release from a year earlier each leave Claude Opus 5 within one task of the unmodified runs”

### Negative results

- No harness is consistently best across the seven models.
  - Evidence: [b00039-1b2cb28c4c] “No harness leads consistently across the seven models.”
- The harness swap does not produce more task flips than a rerun on hard45.
  - Evidence: [b00048-c4fc435784] “reruns flip 13% of tasks at the median and harness swaps the same 13%”
- The OpenCode resume-prompt intervention does not detectably recover the affected tasks.
  - Evidence: [b00158-6de5d3aad3] “Giving OpenCode Claude Code’s resume prompt does not detectably recover these tasks.”
- The largest GLM-5.3-Flash cost difference yields no detectable pass-rate gain.
  - Evidence: [b00063-1885e97301] “the extra spending bought no detectable gain in passes”


## Limitations

- The two benchmarks outside repository repair use only one model, so their apparent generality is limited.
  - Evidence: [b00073-383430bfb7] “The two benchmarks outside repository repair were run with one model.”
- Single-model effects below approximately 5 points remain difficult to detect on the large task set.
  - Evidence: [b00073-383430bfb7] “one run over 445 tasks does not reliably detect a difference below about 5 points”
- Some harness conditions were not identical, including wall-clock limits, output-cap handling, and the interface used by Claude Code for some models; the paper reports checks but these remain part of the treatment definition.
  - Evidence: [b00025-a0242fc1b3] “Wall-clock limits, the handling of the output cap, and the interface through which Claude Code reaches the model were not the same for all three harnesses”
- The equal-budget comparison is post hoc rather than a prospective rerun under a common cap.
  - Evidence: [b00205-03e4f01ef3] “This is a post-hoc truncation of finished trials, and no trial was rerun under a cap.”
- Some cost reconstruction relies on an inferred reasoning-history term rather than directly observed provider accounting.
  - Evidence: [b00150-f7866db649] “That term is inferred from the fit and is not observed”

## Reproducibility

**Status:** partial

The paper provides substantial implementation and data artifacts and states that scripts regenerate every table and figure. Reproducibility is therefore strong for the first round in principle but partial for the complete paper because second-round artifacts and full trajectories are described as future additions.

**Available artifacts**

- Trial table, first-round analysis scripts, and Harbor job files are stated to be available in the linked repository.
- Appendix A lists harness versions, configuration settings, and offline enforcement.
- Full trajectories and tool-call sequences are stated to be planned for release with the paper.

**Missing pieces**

- The supplied text says second-round artifacts will be added, rather than stating that they are already available.
- The supplied blocks do not provide a checksum, container image digest, complete raw-data inventory, or an independently verified rerun result.

## AIDB assessment

- Novelty: High. The central contribution is an explicit rerun control for whole-harness comparisons, coupled with model-by-harness interaction analysis.
- Usefulness: High for evaluation methodology and leaderboard interpretation. The paper gives a concrete operational recommendation: pair harness differences with unchanged reruns and report the model context.
- Confidence: medium
- Recommended action: adopt
- Rationale: The controlled design, repeated runs, task-level pairing, power analysis, and sensitivity checks support adopting the rerun-control recommendation. Confidence is medium rather than high because some conditions differ across harnesses, non-software benchmarks use one model, and small effects remain underpowered.

## Uncertainties

- **How well the findings transfer to models, harness versions, and benchmarks not represented here is unresolved.** — Harness effects may depend on model interface, task distribution, and implementation details.
  - Evidence: [b00073-383430bfb7] “On a single model, one run over 445 tasks does not reliably detect a difference below about 5 points”
- **The causal contribution of output-cap handling to the Qwen3.8-27B OpenCode deficit is suggestive but not statistically conclusive.** — A substantial observed harness gap may reflect a specific limit-handling policy rather than a general harness property.
  - Evidence: [b00195-6a84177658] “The result is consistent with truncation losing tasks and falls short of significance.”
- **The relative cost mechanisms may depend on vendor pricing and cache-price assumptions.** — Cost rankings could change as prices or cache policies change, even if token behavior remains stable.
  - Evidence: [b00066-618fd0e359] “The price of cached input scales cost up or down without changing the order of the three harnesses.”

## Open questions

- Do the rerun-equivalence results hold across more models, especially models served through different native interfaces?
- How large are harness effects on additional non-software benchmarks when several models and repeated runs are used?
- Which specific harness components generalize across models after output limits, context management, and interface differences are experimentally equalized?
- How stable are the cost rankings under current and future vendor pricing and cache policies?

## Proposed AIDB experiments

- **Hypothesis:** Across a broader model set, the median harness-swap flip rate will remain close to the unchanged-rerun flip rate, while model swaps will remain larger.
  - Baseline: For each model and benchmark, run the same configuration twice and compare it with a paired harness swap on identical tasks.
  - Primary metric: Absolute difference between median harness-swap and rerun flip rates, reported with paired confidence intervals.
  - Stop condition: Stop when the pre-registered model and task matrix is complete and the confidence interval is narrow enough to distinguish a practically meaningful separation from zero.
- **Hypothesis:** Equalizing output-cap continuation behavior will substantially reduce the Qwen3.8-27B OpenCode deficit without creating a comparable new cost penalty.
  - Baseline: Reported OpenCode configuration versus an otherwise identical configuration with the same output cap and an explicit continuation policy as Claude Code.
  - Primary metric: Paired pass-rate difference on the affected pool447 tasks, with output-cap termination rate and cost per solved task as secondary metrics.
  - Stop condition: Stop after pre-registered repeated runs reach a confidence interval that either excludes zero or remains compatible with a pre-specified negligible effect.
- **Hypothesis:** The model-dependent cost ranking is explained by preamble size, history growth, and step count, and remains stable when vendor prices are held constant.
  - Baseline: The three production harnesses under the paper’s native pricing and settings, plus a controlled configuration with equalized pricing and recorded token components.
  - Primary metric: Per-model cost per solved task and variance explained by preamble tokens, history-growth tokens, and steps per trial.
  - Stop condition: Stop when all target models have repeated cost measurements and the component model’s out-of-sample error is below a pre-specified tolerance.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:38.134819+00:00`
- Document SHA-256: `1cf781446f96b9ce394ad8e37fefce1a2afe4d70ad676027bd581efbce8141f0`
- Metadata SHA-256: `e4111ac488f7b1e87eaa2f543c21f6f59a5aa82c7aade916f1681358e4a75591`
- Blocks: 210
- Deterministic repair attempts: 0
