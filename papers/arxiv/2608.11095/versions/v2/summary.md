# Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding

## Executive summary

The paper proposes “catastrophic remembering”: prompt instructions persist because the reasoning needed to delete them safely becomes unrecoverable. Repository histories show strong growth and an age-declining deletion hazard, but this evidence is observational. Controlled inverse-IFEval experiments provide the strongest support: maintainer-only structured comments nearly eliminate excess size at matched satisfaction. Smaller tests on real prompts, code conventions, and repositories are encouraging but rely heavily on one seed, LLM judges, reconstructed comments, and narrow task/model settings. The mechanism is novel and operationally useful, but evidence supports a monitored trial rather than broad automated deletion.

## Problem

**Statement.** Agentic context files accumulate binding instructions because adding a rule is cheap, while safely removing one requires knowing why it was introduced and whether its covered requirement still matters.

**Why it matters.** Accumulation is consequential because excess binding instructions consume context and may reduce instruction-following, whereas wholesale rewrites can remove still-needed constraints. A maintenance method must therefore reduce size without degrading constraint satisfaction.

**Scope.** The empirical scope is public GitHub CLAUDE.md, AGENTS.md, and copilot-instructions.md histories, controlled inverse-IFEval worlds, WildIFEval and CodeIF adaptations, and a small real-repository pruning study. The paper explicitly excludes conclusions about non-English instructions, system prompts, and agent skill files.

## Method

The work combines a formal survival model, longitudinal repository mining, and controlled assignment of a maintainer-only comment channel. It models each instruction as having latent reasoning whose recoverability decays with age, derives unbounded expected growth under geometric decay, tracks clause-level imperatives through commit histories, and compares observed deletion hazards with rival mechanisms. For causal testing, it hides benchmark instructions while retaining their verifiers, lets fresh maintainers reconstruct prompts from censored feedback, and varies whether structured reasoning comments are written and later read. It then transfers the comparison to real-request, coding-convention, and repository-pruning settings.

### Key components

- Formalizes prompt maintenance as learning a minimum instruction cover under censored, stochastic feedback and measures both constraint satisfaction and excess size.
- Segments repository prompts into individual instructions, matches them across versions, censors mass rewrites and migrations as competing risks, and estimates age-dependent deletion hazards.
- Constructs inverse-IFEval worlds by hiding reference instructions, retaining hidden verifiers, and replacing the original request with a lossy task objective.
- Separates comments from executable instructions: maintainers read structured hypotheses and outcomes, while the executor receives only the comment-stripped prompt.
- Compares PromptComments with no comments, write-only comments, unrelated or generic comment noise, ACE-style maintenance, Dynamic Cheatsheet, actual repository rewrites, and verified reference covers.
- Extends evaluation to WildIFEval and CodeIF using arm-blind LLM judging, then reconstructs comments from pre-rewrite histories for a one-step real-repository pruning study.

### Assumptions

- Deleting an instruction safely generally requires recovering its latent reason and establishing that it is excess.
- Latent-reasoning recoverability declines geometrically with instruction age, while the excess process is otherwise left free.
- Instruction matching, rewrite censoring, and clause-level segmentation are adequate proxies for instruction birth and death.
- Inverse benchmark worlds approximate prompt maintenance despite stationary tasks, small covers, and relatively dense feedback.
- LLM judges can provide sufficiently arm-blind constraint scoring where mechanical verification is unavailable.
- Structured comments preserve useful causal history without influencing execution because they are stripped before the executor sees the prompt.

## Main claims

- **The paper’s theory predicts linear, unbounded prompt growth when latent-reasoning recoverability decays geometrically, because a persistent fraction of additions is never deleted.**
  - Evidence: [b00047-4320c7156c] “Under geometric decay the sum converges, whatever the excess process”; [b00049-bef7e24d26] “a fraction S∞ of every instruction ever written is never deleted”
- **The observational signature favors imperfect recall over the tested staleness, relevance-drift, content-fragility, and effort-dilution explanations, but does not itself establish causality.**
  - Evidence: [b00062-a280bc8b67] “consistent with imperfect recall and with no other rival we test.”; [b00066-f4e05a1d0a] “Although indicative, this evidence is correlational”
- **Structured comments work by preserving instruction-specific hypotheses and observed outcomes for later maintainers, while remaining invisible to the executor.**
  - Evidence: [b00224-5dd81bc0a5] “An addition’s comment records its round, one checkable hypothesis about the hidden requirement with its evidence”; [b00225-3707407fd3] “The harness strips every comment before the executor reads the prompt”
- **The controlled evidence attributes the benefit to comments that are both written and read and that contain relevant, structured latent reasoning rather than merely comment-shaped text.**
  - Evidence: [b00089-2d0acff339] “Controls and ablations trace the gain to agentic maintainers writing and reading back its latent reasoning.”; [b00116-3c28860a56] “low-information, poorly structured or misleading latent reasoning forfeits the gain”

## Results

- **Across 1,867 repositories and 247,694 instruction lifetimes, prompt instruction counts more than tripled over file lifetimes, increasing by +226% and a net +4.7 instructions per commit outside mass rewrites.**
  - Context: This is broad longitudinal evidence that growth is common, but it is descriptive rather than a causal test of imperfect recall.
  - Evidence: [b00052-1dc9e68124] “Our corpus spans 1,867 GitHub repositories and 247,694 instruction lifetimes”; [b00054-81a4adde86] “more than triples (+226%, Figure 1(b)), a net +4.7 instructions per commit outside mass rewrites.”
- **The deletion hazard fell geometrically with age: the fitted decay was b=0.222±0.024, corresponding to a 3.1-commit latent-reasoning half-life; the geometric fit reached Rw2=0.815 and implied that 74.5% of instructions are never deleted.**
  - Context: This is the principal mechanistic field signature. File-size controls and alternative hazard families strengthen it, but the paper correctly treats the repository analysis as correlational.
  - Evidence: [b00063-e6560a7331] “b=0.222±0.024, a latent-reasoning half-life of 3.1 commits and, by Equation 5, 74.5% of instructions never deleted.”; [b00063-e6560a7331] “The geometric form fits at Rw2=0.815, the best of the five hazard shapes we fit”
- **In the long-horizon controlled experiment, PromptComments ended at +1.4±22.1% excess size versus +211.3±105.3% without comments, while both arms achieved 44.0% final constraint satisfaction.**
  - Context: This is the strongest controlled comparison because it holds satisfaction equal while sharply reducing prompt size. It covered 51 rounds and 184 worlds but used one seed.
  - Evidence: [b00241-255cd16fe3] “51 rounds, 184 worlds, one seed”; [b00242-753b0550af] “None 6.6 +211.3±105.3 44.0±4.9”; [b00242-753b0550af] “PromptComments 2.2 +1.4±22.1 44.0±4.7”
- **In the real-repository pruning study, comments reduced the mean prompt from 104.7 to 92.4 instructions and raised satisfaction from 37.6% to 44.2% versus uncommented pruning; the study covered 680 task–instruction pairs over 11 worlds and used one seed.**
  - Context: This is the most deployment-relevant result, but also the most preliminary: comments were reconstructed retrospectively, pruning occurred in a single maintenance step, and two LLM judges supplied the scores.
  - Evidence: [b00100-0f401c6369] “680 task–instruction pairs over 11 worlds, scored on every arm by two reasoning judges; one seed.”; [b00101-8fd353aab8] “None agentic maintainer (no comments) 104.7 37.6”; [b00101-8fd353aab8] “PromptComments agentic maintainer (with comments) 92.4 44.2”

## Experimental evaluation

### Datasets

- Public GitHub agentic-prompt corpus containing repository histories, multi-version files, tracked transitions, and instruction spells.
  - Evidence: [b00142-c30a421629] “The corpus is 1,867 repositories, 1,801 multi-version files, 299,440 tracked transitions and 247,694 spells”
- Inverse-IFEval worlds built by hiding the original instructions, retaining their verifiers as hidden constraints, and supplying a lossy task objective.
  - Evidence: [b00073-e8b06b5a70] “Inverting IFEval (Zhou et al., 2023) makes it observable.”; [b00076-f3dc759f6f] “Its verifiers become the world’s hidden constraint set”
- Inverted WildIFEval for real user-request constraints and inverted CodeIF for coding conventions.
  - Evidence: [b00095-f4f0a0cd0a] “We invert WildIFEval (Lior et al., 2026) and CodeIF (Yan et al., 2025) the same way”
- A selected live-repository set comprising tasks and agentic prompts around wholesale rewrites.
  - Evidence: [b00261-331042f727] “We score 680 task–instruction pairs from 37 tasks on 11 real agentic prompts.”

### Baselines

- No-comment maintainer, where operations identify their target but preserve no latent-reasoning comment.
  - Evidence: [b00231-d658ac8ec4] “With each add or delete, supply ‘cause‘”
- WriteOnly, ShuffledNoise, and FixedNoise controls distinguish writing, reading, relevance, and generic comment-shaped context.
  - Evidence: [b00067-81204b3073] “comments are absent (None), written but never read (WriteOnly), another task’s (ShuffledNoise) or their own (PromptComments)”; [b00241-255cd16fe3] “FixedNoise reads generic comments drawn from a fixed pool.”
- IFEval reference instructions and a leave-one-out verified minimum cover provide executor and size reference points.
  - Evidence: [b00081-02c00de36b] “A leave-one-out evaluation further identifies the minimum verified cover DV”
- ACE-style and Dynamic Cheatsheet context maintainers are adapted to binding directives.
  - Evidence: [b00098-39a4279893] “We further add two context management baselines: ACE (Zhang et al., 2025) adds items”; [b00098-39a4279893] “Dynamic Cheatsheet (Suzgun et al., 2025) curates the whole list each round”
- Actual pre-rewrite and post-rewrite repository prompts benchmark agentic pruning against human or existing repository maintenance.
  - Evidence: [b00101-8fd353aab8] “Dpre repository maintainers (pre-rewrite)”; [b00101-8fd353aab8] “Dpost repository maintainers (post-rewrite)”

### Metrics

- Constraint satisfaction: expected or observed share of hidden constraints met.
  - Evidence: [b00033-d14d5802a8] “constraint satisfaction, the expected E⁡[qc]”
- Excess size relative to the minimum or reference cover; lower is better.
  - Evidence: [b00033-d14d5802a8] “excess size, |Dt||D⋆|−1”
- Instruction count, growth per commit, rewrite frequency, and deletion hazard over instruction age.
  - Evidence: [b00057-4138f42163] “leaving 40,355 tracked deletions”; [b00063-e6560a7331] “The hazard decays geometrically.”
- Maintainer tokens per round for context-management efficiency comparisons.
  - Evidence: [b00096-a1d015b827] “maintainer tokens per round.”

### Ablations

- Writing comments without reading them removes much of the gain, testing whether persistence alone is sufficient.
  - Evidence: [b00089-2d0acff339] “write comments but never read them forfeit 53.6% of that gain”
- Unrelated comments can reduce size while harming satisfaction, testing relevance of recorded reasoning.
  - Evidence: [b00089-2d0acff339] “read unrelated comments shrink just as far (−0.2%) but lose 5.1pp of constraint satisfaction”
- Free-form comments and field-removal ablations test the structured schema and specific historical information.
  - Evidence: [b00246-d66302a421] “a free-form narrative in its place (Freeform) gives back 99.4% of it”; [b00246-d66302a421] “removing a single field raises excess”
- Inline exposure tests whether comments should also reach the executor.
  - Evidence: [b00244-f35763ecfd] “Showing them to the executor as well costs size and buys no constraint satisfaction”

### Negative results

- No maintenance arm approaches the reference cover’s satisfaction, indicating that comments improve maintenance but do not solve learning from censored feedback.
  - Evidence: [b00090-d7a92010e8] “No arm approaches the 85.6% satisfied by D⋆”
- Generic or unrelated comment content does not reproduce the full size-and-satisfaction benefit.
  - Evidence: [b00242-753b0550af] “FixedNoise 5.3 +147.9±79.9 42.6±4.9”; [b00089-2d0acff339] “lose 5.1pp of constraint satisfaction”
- Exposing comments to the executor increases excess size without a satisfaction gain.
  - Evidence: [b00244-f35763ecfd] “prompts end at +28.5% excess against −0.1% with comments stripped”; [b00244-f35763ecfd] “at a constraint-satisfaction difference of −1.7±3.4pp.”


## Limitations

- The repository-history mechanism evidence is observational; rejecting tested rivals does not rule out unmeasured confounding or establish that imperfect recall caused each deletion pattern.
  - Evidence: [b00179-21ca59950c] “Section 3 is observational”; [b00066-f4e05a1d0a] “this evidence is correlational”
- The controlled mechanism test uses small stationary worlds, tiny covers, one model family, and dense verifiable feedback, excluding task drift, rare instructions, and executor upgrades.
  - Evidence: [b00180-718a7d0413] “small, stationary worlds: covers of two or three instructions, 51 rounds, one model family and dense, verifiable feedback.”; [b00180-718a7d0413] “Task drift, rarely triggered instructions and executor upgrades lie outside them”
- Several headline and transfer experiments use only one seed, limiting confidence in stability across stochastic runs.
  - Evidence: [b00182-7c3d63909b] “the 51-round headline, capacity tiers, comment ablations, coding-convention suites and live-repository prune run one.”
- The real-repository study is a single maintenance step with retrospectively reconstructed comments, not a prospective test of comments written when instructions are added.
  - Evidence: [b00182-7c3d63909b] “a single maintenance step, with comments reconstructed from history rather than written at addition per protocol”
- WildIFEval, CodeIF, and live-repository outcomes depend on LLM judges rather than mechanical verifiers; applicability disagreements remain a source of measurement uncertainty.
  - Evidence: [b00182-7c3d63909b] “LLM judges, not code verifiers, score WildIFEval, CodeIF and the live tasks.”; [b00271-219aa7a342] “Those disagreements turn mostly on whether an instruction applies”
- The conclusions do not cover non-English instructions, system prompts, or agent skill files.
  - Evidence: [b00183-6e929c4243] “no result speaks to non-English instructions, system prompts or agent skill files.”
- Automated deletion is safety-sensitive because reconstructed reasoning can be wrong; human review and exclusion of safety-relevant instructions are required deployment safeguards.
  - Evidence: [b00135-b658b45cb9] “automated deletion from latent reasoning will remove instructions whose latent reasoning was real.”; [b00135-b658b45cb9] “Deployments should keep a person in the deletion path and exclude safety-relevant instructions.”

## Reproducibility

**Status:** partial

Reproducibility is unusually well documented at the methodological level: versions, model routes, compute, prompts, estimators, seeds, and data-release boundaries are stated. However, the supplied material does not identify the actual artifact location or immutable revision, and live proprietary model APIs plus one-seed experiments constrain exact replication. The appropriate status is partial rather than strong.

**Available artifacts**

- The paper states that code and derived per-instruction tables are released.
- Package versions are frozen in a canonical env.lock, and model routes or snapshots are listed.
- The corpus pipeline’s compute configuration and controlled experiment’s call, token, and model-hour costs are reported.
- Prompts, comment schema, verifier families, sampling details, estimator families, seed counts, and bootstrap procedures are described in the supplied blocks.
- A generator script reportedly emits tables, figures, and reported numbers from canonical experimental artifacts.

**Missing pieces**

- No repository URL, artifact URL, commit identifier, or archival identifier for the released code and derived tables appears in the supplied blocks.
- API default decoding parameters are not enumerated, so future provider defaults may not reproduce canonical behavior.
- Several central experiments have only one seed, leaving run-to-run robustness under-characterized.
- Public repository contents are not redistributed, so reconstruction depends on external histories remaining available.
- The supplied blocks do not provide executable verification logs or independent reproduction results.

## AIDB assessment

- Novelty: High conceptual novelty. The paper names a specific maintenance failure mode, derives a survival-theoretic signature, connects it to instruction-level repository histories, and introduces a maintainer-only structured comment channel with controlled ablations.
- Usefulness: High practical relevance for teams maintaining persistent agent instructions. The comment schema is actionable and the evidence supports recording hypotheses, triggering failures, refutation conditions, and subsequent outcomes. Automated pruning should remain experimental and human-reviewed.
- Confidence: medium
- Recommended action: watch
- Rationale: The controlled inverse-IFEval result is large and well targeted, and the observational analysis is unusually extensive. Yet the strongest external-validity claims rest on narrow model/task settings, LLM judging, retrospective comment reconstruction, single-step pruning, and one-seed experiments. A monitored prospective trial is justified; broad adoption or unattended deletion is not.

## Uncertainties

- **Whether geometric deletion-hazard decay uniquely identifies loss of latent reasoning in real repositories.** — The tested rivals fit worse, but an unmodeled process correlated with instruction age could produce a similar signature, affecting the causal interpretation of the field data.
  - Evidence: [b00066-f4e05a1d0a] “this evidence is correlational”; [b00179-21ca59950c] “rejects the rivals we test”
- **Whether comments remain faithful and useful over long, drifting development histories.** — The proposed cure can itself become stale or misleading, potentially licensing unsafe deletion rather than preventing it.
  - Evidence: [b00116-3c28860a56] “code comments are notoriously unfaithful”; [b00116-3c28860a56] “misleading latent reasoning forfeits the gain”
- **Whether the real-repository satisfaction gains generalize beyond the small selected sample and current model/judge combination.** — This determines whether the method improves actual coding behavior rather than only benchmark prompt size.
  - Evidence: [b00100-0f401c6369] “over 11 worlds, scored on every arm by two reasoning judges; one seed.”; [b00182-7c3d63909b] “The live-repository prune is also a single maintenance step”
- **Whether the low satisfaction ceiling reflects censored feedback, maintainer capability, executor limitations, or benchmark construction.** — If comments only optimize size under a low learning ceiling, additional mechanisms may be required before deployment.
  - Evidence: [b00090-d7a92010e8] “a ceiling that we surmise is set by learning from censored feedback, not by comments.”

## Open questions

- Do prospectively written comments retain their benefit over months of task drift, executor upgrades, and changes in repository ownership?
- How should comments be validated or expired when their recorded hypothesis diverges from current code and requirements?
- Can non-LLM or hybrid verification replace LLM judges for coding conventions and live repository tasks?
- Which schema fields are indispensable under adequately powered, multi-seed ablations?
- Can rehearsal, regularization, retrieval, or explicit decision records outperform structured comments at equal maintenance cost?
- What deletion policy safely separates ordinary conventions from security, compliance, and other safety-critical instructions?

## Proposed AIDB experiments

- **Hypothesis:** Prospectively writing structured latent-reasoning comments reduces long-run prompt growth without reducing repository-task instruction satisfaction under realistic task drift.
  - Baseline: Randomize comparable repositories or project modules to structured PromptComments versus ordinary uncommented maintenance, with the same maintainer and executor versions and human approval for deletions.
  - Primary metric: Difference between arms in instruction-count growth per maintenance event, jointly tested with a non-inferiority margin for mechanically verified or blinded-human constraint satisfaction.
  - Stop condition: Stop for harm if the comment arm crosses the prespecified satisfaction non-inferiority margin or causes any confirmed deletion of a safety-critical instruction; otherwise conclude after the preregistered horizon and sample size.
- **Hypothesis:** The structured schema outperforms free-form notes because outcome history and ruled-out hypotheses prevent successors from extending failed explanations.
  - Baseline: Multi-seed factorial ablation comparing the full schema with free-form notes and variants removing subsequent performance, refutation conditions, or ruled-out hypotheses.
  - Primary metric: Excess size at matched constraint satisfaction, with family-wise corrected paired confidence intervals across worlds and seeds.
  - Stop condition: Stop when confidence intervals are narrow enough to distinguish the minimum practically important excess-size difference, or when no schema field shows benefit over free-form notes at the preregistered power target.
- **Hypothesis:** Human-validated comment reconstruction can support safe pruning of large real prompts better than both actual rewrites and uncommented agentic pruning.
  - Baseline: For each selected repository, compare the pre-rewrite file, actual post-rewrite file, uncommented pruning, automatically reconstructed comments, and human-corrected reconstructed comments.
  - Primary metric: Prospective task-level constraint satisfaction over subsequent commits, with secondary measures of instructions removed, regressions, and human review time.
  - Stop condition: Stop immediately on a safety-relevant regression; otherwise stop after the preregistered repository count and follow-up window, rejecting the hypothesis if the corrected-comment arm does not beat uncommented pruning while remaining non-inferior to the pre-rewrite file.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:42:40.313363+00:00`
- Document SHA-256: `2786561aa18cab793aacebc23e7244fe8ccd0b2232abbddd8e274d529cdfabcf`
- Metadata SHA-256: `6065aa5cf0e448fbe5397c5cfcdaa6e31d8e997583a09c82150c9dd9f304c68f`
- Blocks: 271
- Deterministic repair attempts: 0
