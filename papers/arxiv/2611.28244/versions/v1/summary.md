# Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents

## Executive summary

The paper presents a controlled study of memory-harness choices for long-horizon autoresearch agents. In a shared loop, it compares recency truncation with context folding, compaction, skill deletion, merging, and promotion across two benchmarks and three backbones. Folding leads all six model–benchmark settings and averages an 8.6% relative gain; deletion is the strongest skill policy on average. Their combination, MLEvolver, outperforms AIDE and OpenEvolve under the stated iteration budget. The evidence is useful but lacks repeated-run uncertainty, compute-normalized accounting, public implementation artifacts, and a factorial test of folding–deletion interaction.

## Problem

**Statement.** Long-horizon autoresearch agents accumulate an attempt history that can exceed the context window and a skill library that can become redundant and noisy. Existing systems bundle memory with search, prompting, and tools, obscuring each mechanism’s contribution.

**Why it matters.** Harness choices determine whether agents retain useful successes and failures or lose them through truncation, over-compression, and noisy retrieval. Isolating these effects helps separate harness quality from model quality.

**Scope.** The study covers within-task, linear sequential refinement on MLE-Bench and KernelBench using gpt-oss-120b, gpt-6-luna, and gpt-6-sol. It does not establish results for parallel search, interactive coding agents, cross-task transfer, or multi-task skill distillation.

## Method

The authors hold a common autoresearch loop fixed and alter one memory component at a time against recency truncation. Each iteration selects an action, retrieves task-local skills, generates and evaluates a solution, and writes lessons. Folding retains a digest for every attempt and selectively unfolds full records; compaction maintains one rolling summary plus a recent tail. Deletion removes persistently unused skills, merging consolidates embedding-near skills, and promotion converts selected skills into standing rules. MLEvolver combines folding and deletion.

### Key components

- A fixed loop with propose-new, refine-current, and debug-current operators; a skill picker, coder, evaluator, and skill writer.
- A fixed coder context budget of 32,000 tokens in the mechanism study.
- Context folding with per-attempt diagnostic digests and relevance-based expansion of selected full attempts.
- Context compaction with a bounded running summary and recent tail, without separately addressable older attempts.
- Deletion after five consecutive iterations without selection, semantic merging at a similarity threshold of 0.8, and promotion into standing rules.
- Shared weak seed solutions; 100 iterations per MLE-Bench competition and 50 refinement iterations per KernelBench problem.
- MLEvolver comparison against AIDE and OpenEvolve using gpt-6-sol, a 32K-token window, and 100 iterations.

### Assumptions

- The same seed and nominal iteration budget provide sufficient comparability, although auxiliary memory-operation costs are not reported in the supplied blocks.
- Best-valid-attempt performance appropriately summarizes a long-horizon run.
- Gold-normalized scores are comparable across heterogeneous competitions after anchoring and weighting.
- The selected KernelBench subset represents the eligible benchmark frame after stratification and exclusions.
- Model-produced digests, skills, and retrieval decisions are stable enough for aggregate comparison; stochastic replication is not described.

## Main claims

- **The study isolates five memory mechanisms in one otherwise shared agent framework, changing one component at a time relative to recency truncation.**
  - Evidence: [b00011-bc1748cc14] “Starting from a minimal recency-truncation baseline, we isolate five memory mechanisms within an otherwise identical agent by changing exactly one component at a time”
- **Folding preserves separately addressable summaries and can restore selected full records, whereas compaction loses individual addressability.**
  - Evidence: [b00042-78334ea06d] “Folding represents every previous attempt using a compact diagnostic digest while allowing selected attempts to be unfolded in full.”; [b00048-6d53eab6a8] “Unlike folding, compaction does not preserve individual attempts that can later be selected and expanded.”
- **Deletion uses persistent non-selection as a relevance signal, while merging and promotion can respectively erase applicability details or preserve rules beyond their validity.**
  - Evidence: [b00054-49c214647f] “A skill is therefore removed after five consecutive iterations without selection.”; [b00099-5c781fd2d9] “Merging consolidates semantically similar skills, but can weaken specific applicability conditions or implementation details.”; [b00099-5c781fd2d9] “Promotion keeps lessons from earlier attempts as standing rules, even when the solution evolves and their original conditions no longer apply.”
- **Backbone behavior materially moderates skill use, with large differences in how many stored skills reach each prompt.**
  - Evidence: [b00101-0dd99188f1] “gpt-oss-120b retrieves 6.4–7.1 skills per prompt across configurations, whereas gpt-6-luna retrieves 1.2–1.9 and gpt-6-sol retrieves 0.5–0.6.”

## Results

- **Folding ranked first in all six model–benchmark settings and averaged an 8.6% relative improvement over recency truncation. Its gains ranged from 1.6% to 7.9% on MLE-Bench and from 8.3% to 19.2% on KernelBench.**
  - Context: This is the strongest controlled comparison because the mechanisms use the shared loop and baseline. The supplied results do not report repeated-run dispersion or statistical uncertainty.
  - Evidence: [b00080-88bb18b8be] “Folding achieves the highest performance among all evaluated mechanisms in all six settings, with an average relative improvement of 8.6% over the baseline.”; [b00080-88bb18b8be] “Its gains range from 1.6% to 7.9% on MLE-Bench and 8.3% to 19.2% on KernelBench.”
- **Folding retained 42.0 past attempts on average with approximately 12.1k context tokens, versus 6.2 full recent attempts and 18.4k tokens for the baseline. After the first 10% of iterations, its new-best rate was 12.0%, compared with 10.2% for baseline and 9.7% for compaction.**
  - Context: These behavioral measurements support, but do not prove, the proposed mechanism: separately accessible compressed records correlate with broader history access, lower prompt occupancy, and more later-stage improvements.
  - Evidence: [b00092-0aaf5871d7] “The baseline retains an average of 6.2 recent attempts in full and discards earlier history.”; [b00092-0aaf5871d7] “retaining records of 42.0 past attempts on average while allowing the agent to recover full records when needed.”; [b00092-0aaf5871d7] “approximately 12.1k context tokens on average, compared with 18.4k for the baseline.”; [b00091-6159d3ab7c] “After the first 10% of iterations, when more past attempts have accumulated”; [b00091-6159d3ab7c] “folding achieves the highest average new-best rate at 12.0%, compared with 10.2% for the baseline and 9.7% for compaction.”
- **An unmanaged skill library improved performance by 2.1% over No-Skill. Additional management improved over the unmanaged baseline, with deletion at 4.1%, promotion at 3.0%, and merging at 2.2%.**
  - Context: This ablation separates the benefit of recording and retrieving lessons from active curation. Deletion’s advantage is an average and should not be read as universal without per-task uncertainty.
  - Evidence: [b00097-4bbfc47ba6] “Introducing an unmanaged skill library improves average performance by 2.1% over No-Skill”; [b00097-4bbfc47ba6] “deletion yielding the largest average improvement at 4.1%, followed by promotion at 3.0% and merging at 2.2%.”
- **MLEvolver earned medals in 16 of 22 MLE-Bench Lite competitions, a 72.7% rate, and reached 94% fast1 on KernelBench Level 3. At fast2 it succeeded on 31 of 50 problems, or 62%.**
  - Context: All harnesses used gpt-6-sol, a 32K-token window, and 100 iterations. This supports practical superiority under that budget, but the comparison lacks folding-only and deletion-only combined-protocol arms.
  - Evidence: [b00116-86934b99de] “MLEvolver earns medals in 16 of 22 MLE-Bench Lite competitions (72.7%)”; [b00116-86934b99de] “On KernelBench Level 3, MLEvolver reaches 94% on fast1”; [b00116-86934b99de] “on 31 of 50 problems (62%), more than twice as many as AIDE and more than four times as many as OpenEvolve.”; [b00111-ae727a81db] “All three harnesses use gpt-6-sol, a 32K-token context window, and a budget of 100 iterations per run.”
- **Compaction was a consequential negative result: its mean relative gain was only 0.3%, and it regressed in some settings, including MLE-Bench with gpt-6-sol and KernelBench with gpt-oss-120b.**
  - Context: Compaction used approximately the same average context as folding but had a lower later-stage new-best rate, suggesting that compression volume alone does not explain folding’s advantage.
  - Evidence: [b00084-b8a360c68a] “Compaction yields little improvement in final task performance on average, with a mean relative gain of 0.3%.”; [b00084-b8a360c68a] “lowers it from 93.2 to 91.6 for gpt-6-sol.”; [b00084-b8a360c68a] “decreases it from 1.17× to 1.16× for gpt-oss-120b.”; [b00093-46aeaa5dee] “Compaction also uses approximately 12.1k tokens on average, but it achieves a lower later-stage new-best rate.”

## Experimental evaluation

### Datasets

- MLE-Bench mechanism study: ten competitions, comprising six low-complexity and four medium-complexity tasks spanning tabular, text, audio, and vision data.
  - Evidence: [b00067-8e1ca986df] “10 competitions from MLE-Bench”; [b00224-c0c6f431fb] “six low-complexity and four medium-complexity MLE-Bench competitions spanning tabular, text, audio, and vision tasks.”
- KernelBench mechanism study: a stratified subset covering all computational strata and preserving the level distribution.
  - Evidence: [b00188-371ce9c726] “The subset contains 20 Level-1, 20 Level-2, and 10 Level-3 tasks and covers all 28 strata.”
- MLEvolver comparison: MLE-Bench Lite and KernelBench Level 3.
  - Evidence: [b00111-ae727a81db] “22 competitions in MLE-Bench Lite”; [b00111-ae727a81db] “50 problems in KernelBench Level 3, which covers full model architectures”

### Baselines

- Primary controlled baseline: recency truncation, which keeps the longest fitting suffix and permanently discards older attempts.
  - Evidence: [b00036-20ddab0bea] “The baseline uses recency truncation.”; [b00038-ea3625f081] “A discarded attempt cannot be retrieved later.”
- System baselines: AIDE candidate-tree search and OpenEvolve’s island-organized program database.
  - Evidence: [b00109-18d3a5b54e] “AIDE [Jiang et al., 2025] searches a tree of candidate solutions.”; [b00109-18d3a5b54e] “maintains a program database organized into islands.”

### Metrics

- MLE-Bench gold-normalized score maps chance to zero and the gold threshold to one hundred; medium-complexity tasks receive twice the weight.
  - Evidence: [b00238-02059d8098] “a do-nothing submission scores 0 and a gold-level one 100 regardless of the metric’s direction.”; [b00248-00d0526492] “with wi=1 for low-complexity and wi=2 for medium-complexity competitions.”
- KernelBench uses geometric-mean speedup over PyTorch Eager, with median execution time used for speedup.
  - Evidence: [b00075-743c9e2af0] “We report the geometric-mean speedup over PyTorch Eager”; [b00171-e4dcb445be] “We therefore use the median execution time to compute speedup”
- System metrics include any-medal and gold-medal rates plus fast1 and fast2.
  - Evidence: [b00113-88247e267d] “We also report any-medal and gold-medal rates on MLE-Bench Lite”; [b00113-88247e267d] “we report fast1 and fast2, the percentages of problems with a correct kernel whose speedup over PyTorch Eager exceeds 1× and 2×”
- Behavioral metrics include new-best rate, retrieved skills per prompt, and offensive-versus-defensive orientation.
  - Evidence: [b00089-3c49763dfd] “the new-best rate: the share of attempts whose score beats every earlier attempt of the same run.”; [b00096-7a83516eef] “Skills picked per prompt”; [b00096-7a83516eef] “Share of offensive and defensive skills among the selected skills”

### Ablations

- Five one-component comparisons: folding, compaction, deletion, merging, and promotion against recency truncation.
  - Evidence: [b00011-bc1748cc14] “folding condenses each attempt into an expandable digest, and compaction aggregates older history into a running summary.”; [b00011-bc1748cc14] “deletion prunes unused lessons, merging consolidates semantic duplicates, and promotion elevates proven skills into persistent standing rules.”
- No-Skill disables the writer and picker to isolate the skill library’s value.
  - Evidence: [b00095-9e9d6a45c2] “a No-Skill ablation in which the skill writer and picker are disabled.”
- A context-window comparison evaluates MLEvolver under two window sizes with gpt-6-luna.
  - Evidence: [b00256-08c91805ea] “we evaluate it with 32K- and 128K-token context windows under gpt-6-luna and 100 iterations.”

### Negative results

- Compaction remained near baseline and regressed in individual settings.
  - Evidence: [b00084-b8a360c68a] “it cannot produce a consistent performance gain over the baseline.”
- Merging can remove task-specific details; one case reports recurrence of the same syntax error.
  - Evidence: [b00289-b95f6a2462] “The final merged skill retains the general syntax advice but omits the specific expression recorded in skill 13.”; [b00289-b95f6a2462] “fails with the same syntax error.”
- Promoted rules can remain active after their applicability conditions cease to hold.
  - Evidence: [b00292-78e2cd922d] “It remains active after a neural network becomes the best solution, even though its LightGBM-specific condition no longer holds.”


## Limitations

- External validity is limited to linear, sequential refinement; parallel scaling is untested.
  - Evidence: [b00129-465b25d322] “Our study isolates memory mechanisms within linear, sequential refinement loops and leaves parallel scaling unexplored.”
- Interactive coding agents are excluded, limiting generalization to open-ended tool-use workflows.
  - Evidence: [b00129-465b25d322] “Interactive coding agents, such as Claude Code or Codex, are not evaluated.”
- Independent task-local libraries leave cross-domain transfer and multi-task distillation unresolved.
  - Evidence: [b00129-465b25d322] “each task initializes an independent skill library.”; [b00129-465b25d322] “leaving other evolutionary effects, such as cross-domain skill transfer and multi-task skill distillation, for future work.”
- The supplied blocks report aggregate point estimates but do not state repeated seeds, confidence intervals, variance, or significance tests.
  - Evidence: [b00078-5ed54eecb4] “Avg. Δ% is the mean of the six displayed changes.”
- The system comparison equalizes iterations and window size but does not establish equal token, wall-clock, or monetary budgets; some mechanisms introduce additional prompts.
  - Evidence: [b00111-ae727a81db] “a 32K-token context window, and a budget of 100 iterations per run.”; [b00294-a2de77b4d4] “context folding, compaction, merging, and promotion introduce additional prompts.”
- The combined result does not establish additivity or interaction because the supplied system comparison lacks folding-only and deletion-only arms.
  - Evidence: [b00105-de8721566c] “We combine them in MLEvolver and compare the resulting harness with AIDE and OpenEvolve”

## Reproducibility

**Status:** partial

The benchmark construction and evaluation protocols are detailed, especially KernelBench sampling and reward-hacking defenses. End-to-end reproduction remains partial because implementation artifacts, full prompt text, stochastic settings, trajectories, and uncertainty estimates are absent.

**Available artifacts**

- Detailed loop and memory-mechanism definitions, including deletion and merging thresholds.
- Prompt-template figures for action selection, retrieval, implementation, distillation, folding, compaction, merging, and promotion.
- Named benchmark subsets and competition composition.
- KernelBench hardware and software environment.
- KernelBench correctness, latency, sampling, exclusion, and anti-reward-hacking procedures.
- MLE-Bench normalization, weighting, invalid-submission handling, and execution protocol.

**Missing pieces**

- No code repository, runnable package, model snapshots, or generated trajectories are identified.
- No API parameters, decoding settings, agent-generation seeds, or repeated-run protocol are stated.
- No confidence intervals, variance estimates, hypothesis tests, or task-level replicate counts are reported.
- No complete inference-token, auxiliary-call, wall-clock, energy, or monetary cost accounting is supplied.
- The exact prompt-template contents are not present as text in the supplied blocks.
- Access conditions and reproduction paths for gpt-6-luna and gpt-6-sol are unspecified.

## AIDB assessment

- Novelty: The principal novelty is methodological: a shared harness isolates context-history and skill-library policies one component at a time, then combines the strongest average choices. The comparison of addressable per-attempt folding with rolling compaction is especially informative.
- Usefulness: High for teams designing long-horizon experimentation agents. The study suggests preserving individually retrievable attempt summaries and pruning persistently unused skills, while showing risks from rolling summaries, semantic merging, and permanent rules.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled folding result is consistent across the reported settings and behaviorally supported; the system comparison is strong under the stated iteration budget. Adoption should await replicated runs, compute-normalized comparisons, a factorial folding-by-deletion study, and evidence beyond sequential within-task benchmarks.

## Uncertainties

- **How much of folding’s advantage comes from representation quality versus extra model calls, retrieval policy, or effective inference compute?** — If auxiliary inference drives the gain, a cheaper baseline might close the gap under equal token or cost budgets.
  - Evidence: [b00294-a2de77b4d4] “context folding, compaction, merging, and promotion introduce additional prompts.”
- **Are aggregate gains robust to stochastic variation and task selection?** — The supplied blocks do not expose repeated-run dispersion, so smaller skill-management gains may be unstable.
  - Evidence: [b00078-5ed54eecb4] “Avg. Δ% is the mean of the six displayed changes.”; [b00224-c0c6f431fb] “Selection was based on data diversity and did not use configuration rankings.”
- **Does deletion remove lessons that become useful again after a long period of non-selection?** — A fixed inactivity threshold may improve average catalog quality while harming nonstationary searches with recurring strategies.
  - Evidence: [b00052-61dfd0e12d] “Deletion removes skills that remain unused for a sustained period.”; [b00054-49c214647f] “A skill is therefore removed after five consecutive iterations without selection.”
- **Do folding and deletion contribute independently, synergistically, or redundantly in MLEvolver?** — Without a factorial comparison, the combined result cannot be attributed cleanly.
  - Evidence: [b00105-de8721566c] “Context folding and skill deletion deliver the largest average gains”; [b00105-de8721566c] “We combine them in MLEvolver”

## Open questions

- Would folding remain best under equal total inference tokens, wall-clock time, and monetary cost?
- How sensitive is deletion to its inactivity threshold, and can reversible archival outperform permanent removal?
- Does per-attempt addressability help parallel tree search and population evolution?
- Can skills transfer across tasks without negative transfer or catalog bloat?
- Are backbone differences caused by picker prompting, calibration, capability, or preference for defensive knowledge?
- How stable are results across repeated seeds, alternative subsets, and other backbones?

## Proposed AIDB experiments

- **Hypothesis:** Folding retains an advantage over recency truncation and compaction when all methods receive equal total inference tokens, including summarization and retrieval calls.
  - Baseline: Recency truncation and rolling compaction in the same loop, with identical tasks, seeds, backbone, and total token budget.
  - Primary metric: Paired task-level difference in final gold-normalized score and geometric-mean speedup, with total inference tokens and confidence intervals across repeated seeds.
  - Stop condition: Support the hypothesis only if folding’s confidence interval excludes zero on both benchmark families without exceeding the shared token budget; otherwise treat the advantage as compute-confounded.
- **Hypothesis:** Reversible skill archival with relevance-based restoration outperforms permanent deletion when lessons recur after long inactive periods.
  - Baseline: The fixed deletion policy and unmanaged skill library, using the same writer, picker, and tasks.
  - Primary metric: Final benchmark performance plus the rate at which archived skills are restored and subsequently participate in a new-best attempt.
  - Stop condition: Stop if archival fails to improve mean performance after the preregistered task and seed count, or if its retrieval overhead exceeds the unmanaged library without measurable benefit.
- **Hypothesis:** Folding and deletion provide complementary rather than redundant gains.
  - Baseline: A full factorial design with neither mechanism, folding only, deletion only, and both under identical inference and iteration budgets.
  - Primary metric: The folding-by-deletion interaction effect on paired final task performance, with context tokens, live library size, and new-best rate as secondary metrics.
  - Stop condition: Claim complementarity only if the combined arm exceeds the stronger single-mechanism arm with a confidence interval excluding zero and no increase in the fixed total inference budget.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:42:42.862872+00:00`
- Document SHA-256: `7993141a3913912588baa70e160fb58fab4010f00bff7cebc73b56827dbf7d19`
- Metadata SHA-256: `da8e404947fcabed4ad97606584f6dd8477819bfdc2580d105bc180040de3b0f`
- Blocks: 303
- Deterministic repair attempts: 1
