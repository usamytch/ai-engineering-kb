# Admitted Is Not Effective: Lessons from a Notary-Gated Retrospective Loop in an Agentic Pipeline

## Executive summary

The paper tests a governed mechanism for learning coding-agent instructions, not merely whether agents can edit their prompts. A Retrospective proposes bounded rule changes and a Notary checks evidence, conflicts, duplication, leakage, and budget while preserving an audit ledger. The mechanism operated reliably, but its accepted rules produced no measurable held-out improvement in review comments or hidden-test resolution. The strongest explanation is a broken signal-to-effect chain: review feedback was sparse, admission checked textual support rather than causal outcomes, compliance with admitted rules was largely unobservable, and retirement never occurred. The study is unusually transparent and decision-useful as a negative result, but generalization is limited by one model, two Python repositories, low-powered outcome variation, and exploratory post-freeze checks.

## Problem

**Statement.** Frozen agent prompts can repeat failures, while continually appending self-generated instructions risks unbounded, low-value policy growth. The paper asks whether an independently gated retrospective loop can safely evolve instructions and improve later software-engineering outcomes.

**Why it matters.** A live development pipeline generally lacks a direct validation score for prompt edits. Governance may establish provenance and reject unsupported changes, but that is not equivalent to showing that an admitted rule improves code or task completion.

**Scope.** The study covers a four-stage coding pipeline, one locally served language model, two Python repositories, editable rules for Planning, Implementation, and Fix, and a frozen Review stage. It evaluates governance mechanics, rule evolution, probe-rule uptake, review comments, hidden tests, visible-test regressions, process signals, cost, and runtime.

## Method

Every learning window contains ten pull requests. A Retrospective inspects pipeline artifacts and proposes bounded add, replace, delete, or merge operations. A Notary applies deterministic checks, an LLM judgment, and token-budget compaction, then records decisions in an append-only ledger. Ten windows produce a learned-rule version that is compared with the seed version on paired held-out tasks.

### Key components

- Four tool-using stages: Planning, Implementation, Review, and Fix; only the other three stages have mutable learned rules.
- A frozen and hidden Review prompt provides comparable comments while reducing direct leakage into rule-writing agents.
- Deterministic validation checks cited identifiers, overlap with the Review prompt, and per-window edit limits.
- The LLM judge checks contract conflicts, contradictions, duplicates, cross-change evidence, and specificity.
- A provenance ledger records proposal text, cited evidence, decision, rationale, stage, operation, and rule version.
- Hidden tests run outside the agent pipeline in fresh containers; separate planted rules probe whether instructions are followed.

### Assumptions

- Review comments are treated as a learning signal even though their density and relation to hidden correctness may be weak.
- Freezing Review is assumed to improve comparability, but the same reviewer is also an outcome measure.
- Static evidence across observed changes is treated as sufficient for admission in the first run, without candidate-versus-reference re-execution.
- The two repositories and one local model are treated as an initial test bed rather than representative coverage of coding-agent systems.

## Main claims

- **The architecture separates observation, proposal, and admission, while retaining an auditable history of rule changes.**
  - Evidence: [b00023-a66c9468d9] “The loop separates three roles: Review observes, Retrospective proposes, and Notary decides (Fig. 1).”; [b00032-66d15175b8] “An append-only ledger logs every proposal’s window, operation, rule ID, stage, before/after text, cited evidence, decision, and reason.”
- **The admission gate successfully filtered proposals with missing or insufficient evidence, but this governance success did not establish effectiveness.**
  - Evidence: [b00037-40696abeaf] “55/89 accepted (62%: 46 add, 5 merge, 4 replace, 0 delete); 34 rejected”; [b00051-08e1f2a04a] “yet admission on cited evidence left no measurable trace in held-out outcomes.”
- **The paper attributes the null downstream result primarily to sparse review evidence and outcome-blind admission.**
  - Evidence: [b00042-702ae1a3ff] “Retrospective had on average only 0.45 comments/PR to draw suggestions from.”; [b00044-de9141f7f3] “Checking provenance, contradiction, evidence, and specificity statically left Notary blind to effects on outcomes”
- **The authors advocate treating each learned rule as a measurable hypothesis that can later be retired.**
  - Evidence: [b00051-08e1f2a04a] “We envision governed self-learning agentic loops in which every learned rule is a testable hypothesis.”; [b00051-08e1f2a04a] “retire it when the effect fades.”

## Results

- **The full study completed 880 pull-request runs with no infrastructure losses, and all 40 retrospectives executed through the final learned-rule version.**
  - Context: This establishes operational feasibility of the loop, not downstream benefit.
  - Evidence: [b00037-40696abeaf] “880 PRs completed (0 dropped); 40 retrospectives (v0→v10); 1 unparsed review (dvc-b v0).”
- **The Notary accepted 55 of 89 proposals and rejected 34; the rejected set included 8 references to nonexistent comments, 25 cases of unsupported or single-instance evidence, and 1 contradiction.**
  - Context: The gate enforced provenance and evidence checks, although acceptance remained based on static evidence rather than measured effects.
  - Evidence: [b00037-40696abeaf] “55/89 accepted (62%: 46 add, 5 merge, 4 replace, 0 delete); 34 rejected”; [b00037-40696abeaf] “8 nonexistent comment IDs in pre-check, 25 unsupported/single-instance evidence, 1 contradiction”
- **Held-out review comments changed from 114 to 100, but the paired Hodges–Lehmann shift was 0.00; same-prompt replicates differed by 15 comments, supporting the authors’ conclusion that the observed change was within replicate noise.**
  - Context: Review comments were both a key learning signal and one held-out outcome; the replicate discrepancy weakens interpretation of raw count changes.
  - Evidence: [b00037-40696abeaf] “114 (v0) → 100 (v10) across 240 runs/arm; paired HL Δ=0.00”; [b00037-40696abeaf] “same-prompt sqlglot v0 replicates differed by 15 (24 vs. 39).”; [b00037-40696abeaf] “Inside replicate noise; no measurable effect.”
- **Hidden-test resolution worsened numerically from 62 to 56 of 240; the exact test gave p=0.21, with discordant pairs favoring the seed rules by 11 to 5.**
  - Context: This is the most consequential external-quality comparison. It does not establish harm statistically, but it provides no evidence of improvement and its direction disfavors the learned rules.
  - Evidence: [b00037-40696abeaf] “Hidden-test resolved 62 (v0) → 56 (v10) of 240”; [b00037-40696abeaf] “exact p=0.21, discordant-pair odds ratio 11/5=2.20”; [b00037-40696abeaf] “Bimodal benchmark; no detectable change (discordant pairs favor v0).”
- **Instruction uptake depended strongly on rule shape: the file-level probe was followed in 65% of files, whereas the function-level probe appeared in 16% of functions; uptake of the actual admitted rules remained unknown.**
  - Context: The probes show that a rule can be visible to the agent yet inconsistently enacted. Because most admitted rules asked agents to verify something without a diff trace, the experiment cannot connect their admission to compliance.
  - Evidence: [b00047-263e0cd759] “agents followed a once-per-file comment rule in 65% of files (42% of PRs fully)”; [b00047-263e0cd759] “but a per-function docstring rule in only 16% of functions (2% of PRs)”; [b00047-263e0cd759] “The uptake of the admitted rules themselves is unknown”

## Experimental evaluation

### Datasets

- Chronological SWE-rebench tasks from tobymao/sqlglot and iterative/dvc, with issue descriptions, repository base commits, and tests from the corresponding fixing pull requests.
  - Evidence: [b00034-5129f2e46b] “Chronological SWE-rebench tasks ran in validated arm64 containers on tobymao/sqlglot and iterative/dvc”; [b00034-5129f2e46b] “Each SWE-rebench task pairs a GitHub issue description and the repository at the issue’s base commit with the tests from the PR that fixed it”

### Baselines

- The principal baseline is the author-written seed-rule version compared on the same held-out issues against the version after the retrospective windows.
  - Evidence: [b00034-5129f2e46b] “60 held-out issues per repository run under both v0 and v10 per trajectory (paired, 480 PRs”
- Matched learned-rule runs without a planted probe serve as uptake baselines.
  - Evidence: [b00038-a6094407d0] “vs. matched no-probe v10 runs.”

### Metrics

- Hidden-test issue resolution requires all target failing tests to pass while previously passing tests remain passing.
  - Evidence: [b00034-5129f2e46b] “a PR resolved its issue when all tests that the original fix made pass (FAIL_TO_PASS) passed and all previously passing tests (PASS_TO_PASS) still passed.”
- Other reported measures include review-comment counts and depth, visible-test failures, planning stops, token use, wall-clock time, rule growth, admission decisions, and probe compliance.
  - Evidence: [b00036-5cbe949400] “held-out review, test, and cost metrics showed no downstream improvement from v0 to v10.”; [b00038-a6094407d0] “an external LLM classifier”; [b00038-a6094407d0] “assigned each comment a depth class”

### Ablations

- Paired seed-versus-learned prompt comparison on held-out issues isolates the aggregate effect of accumulated learned rules, subject to stochastic run variation.
  - Evidence: [b00034-5129f2e46b] “run under both v0 and v10 per trajectory (paired, 480 PRs”
- Start/end placement and file-level/function-level planted probes compare instruction position and action granularity, but parts of this analysis were added after the preregistration freeze.
  - Evidence: [b00038-a6094407d0] “planted one probe rule at the start or end of the v10 Implementation rules”; [b00049-1d04581bb9] “The function-level probe, the replicate-B probe runs, and the guard-stop contrast were added after the freeze and are exploratory.”

### Negative results

- No held-out measure changed measurably between the seed and learned-rule versions.
  - Evidence: [b00039-7d685003c7] “no held-out measure changed measurably between v0 and v10.”
- The rule budget did not cause retirement, and no rules were deleted.
  - Evidence: [b00045-277e45a6ff] “A 3,000-token per-stage ceiling never bound”; [b00045-277e45a6ff] “and no deletions”
- The apparent reduction in planning spiral stops did not survive multiple-comparison correction.
  - Evidence: [b00043-a26b232ff3] “unadjusted p=0.03, Holm-adjusted p=0.27”; [b00043-a26b232ff3] “The drop is exploratory and does not survive correction”


## Limitations

- External validity is narrow because the experiment uses one local model and two Python repositories.
  - Evidence: [b00049-1d04581bb9] “Using one local LLM and two Python repositories limits generalization to frontier LLMs and other codebases.”
- Review is simultaneously the learning sensor and an outcome, creating coupling despite freezing, hidden tests, and leakage checks.
  - Evidence: [b00049-1d04581bb9] “The frozen Review agent served as both sensor and outcome measure”
- The same model proposes and judges edits, leaving self-judgment unmitigated.
  - Evidence: [b00032-66d15175b8] “The design leaves the fifth risk, self-judgment, unmitigated, since one LLM both proposes and judges”
- The held-out tasks provide little outcome variation and substantial comment-count noise, limiting power to detect effects.
  - Evidence: [b00049-1d04581bb9] “103 of 120 issues gave the same test outcome in all four runs, and same-prompt v0 replicates differed by 15 comments.”
- Several uptake and process analyses are exploratory because they were added after the preregistration freeze.
  - Evidence: [b00049-1d04581bb9] “were added after the freeze and are exploratory.”
- Comment-depth classification has only moderate agreement, while thematic rule coding lacks a measured inter-rater agreement statistic.
  - Evidence: [b00049-1d04581bb9] “Depth classes come from an external classifier with moderate agreement (κ=0.45)”; [b00049-1d04581bb9] “rule codes rest on consensus between two authors rather than a measured agreement statistic.”

## Reproducibility

**Status:** strong

Reproducibility support is strong for a short empirical paper: it provides preregistration, source code, data, model identity, task construction, execution architecture, and detailed accounting of exclusions and post-freeze analyses. The rating concerns artifact availability and methodological specificity, not independent replication.

**Available artifacts**

- Pre-registration package: DOI:10.5281/zenodo.23978257.
- Source code and data: DOI:10.5281/zenodo.24338056.
- Named model and quantization: nvidia/Qwen3.6-35B-A3B-NVFP4.
- Validated arm64 containers, paired task design, explicit hidden-test criterion, and verbatim logging of LLM and tool calls.

**Missing pieces**

- The supplied blocks do not state random seeds, decoding parameters, exact software/container versions, or step-by-step reproduction commands.
- The supplied blocks do not state an artifact license.
- The supplied blocks do not establish that an independent party reproduced the reported results.

## AIDB assessment

- Novelty: The principal novelty is an end-to-end, provenance-preserving admission gate evaluated as a complete learning loop, together with evidence that successful governance mechanics do not imply downstream effectiveness. The paper’s most useful conceptual move is to require admission and retirement on measured effects rather than textual support alone.
- Usefulness: High for researchers and platform teams designing self-editing coding agents. It supplies concrete failure modes, controlled null results, an auditable architecture, and actionable design changes. It does not justify deployment of automatic rule learning as an effectiveness improvement.
- Confidence: high
- Recommended action: read
- Rationale: Read as a rigorous negative-result and system-design paper. The conclusions are appropriately restrained and supported by paired held-out comparisons, operational traces, preregistration, and available artifacts. Adoption of the first-run mechanism should be limited to auditability and filtering; evidence does not support expecting better task success.

## Uncertainties

- **It is unresolved whether the learned rules were ineffective or simply not followed often enough to affect outcomes.** — Without observable compliance for admitted rules, a null intention-to-treat result cannot distinguish weak rules from weak uptake.
  - Evidence: [b00047-263e0cd759] “The uptake of the admitted rules themselves is unknown”
- **The study cannot determine whether richer review feedback would make static evidence-based admission effective.** — Signal starvation is a plausible mechanism, but the proposed additional design reviewer and larger learning windows were not tested in this run.
  - Evidence: [b00042-702ae1a3ff] “Future studies should evaluate adding a separate design reviewer and using a dataset with more PRs”
- **The apparent process improvement may be real, stochastic, or unrelated to useful task behavior.** — Planning stops declined, but the effect was exploratory, correction removed statistical support, and the Retrospective could not observe this signal.
  - Evidence: [b00043-a26b232ff3] “The drop is exploratory and does not survive correction”; [b00043-a26b232ff3] “Retrospective never saw stop reasons or cost.”

## Open questions

- Would outcome-gated candidate-versus-reference re-execution admit fewer but more effective rules?
- Can rules be written so that compliance is automatically observable without encouraging superficial metric gaming?
- How much review-signal density is required before retrospective learning becomes statistically and practically useful?
- Would contributor-guide, textbook, and placebo-loop controls show that learned rules outperform simpler static guidance?
- Can explicit effect tracking and tighter budgets produce evidence-based retirement rather than monotonic accumulation?
- Do the findings hold for frontier models, non-Python repositories, larger changes, and pipelines with independent proposer and judge models?

## Proposed AIDB experiments

- **Hypothesis:** Outcome-gated admission improves hidden-test resolution relative to static evidence-gated admission by rejecting edits that do not help on targeted re-runs.
  - Baseline: The paper’s first-run Notary using provenance, contradiction, evidence, specificity, and budget checks without candidate-versus-reference execution.
  - Primary metric: Paired difference in hidden-test resolution on untouched held-out issues, accompanied by the discordant-pair count and exact confidence interval.
  - Stop condition: Stop for futility if a preregistered interim analysis shows that the maximum attainable effect cannot exceed the smallest practically important improvement; stop for success only when the held-out interval excludes no improvement and visible-test failures and cost remain within preregistered non-inferiority margins.
- **Hypothesis:** Adding an independent design reviewer yields denser, higher-level learning evidence and produces rules with larger held-out effects than the frozen single-reviewer sensor.
  - Baseline: The original single frozen Review agent with otherwise identical tasks, model, prompts, windows, and Notary.
  - Primary metric: Paired held-out hidden-test resolution, with design-comment density and admitted-rule effect validation as secondary mechanism measures.
  - Stop condition: Stop if the design-review arm fails to increase usable cross-change evidence or if its preregistered cost-adjusted hidden-test benefit is below the minimum practical threshold.
- **Hypothesis:** Observable rules with explicit predicted effects and retirement criteria outperform unconstrained “verify” rules while keeping instruction size bounded.
  - Baseline: The original learned-rule format and loose token ceiling, with no required compliance trace or observed-effect record.
  - Primary metric: Held-out hidden-test resolution per instruction token, reported together with rule-level compliance and retirement precision.
  - Stop condition: Stop if observable-rule compliance cannot be measured reliably, or if the arm fails both to improve the primary metric and to reduce retained ineffective rules under preregistered thresholds.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:38:53.725055+00:00`
- Document SHA-256: `c4879210b79f4f72860604dd5784c8132bd43ba1b51ae01d1aaef20ec2ba619e`
- Metadata SHA-256: `2dc3af7096d925369dcb354df130033e7f2e06083a6b42d17ffdb0b508e3207e`
- Blocks: 80
- Deterministic repair attempts: 0
