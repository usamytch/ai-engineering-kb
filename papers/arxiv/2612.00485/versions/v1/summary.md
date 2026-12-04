# Context Clash: Prevalence and Limits of Lightweight Detectors for Cross-Tool Coding-Agent Instruction Conflicts

## Executive summary

The paper treats parallel coding-agent instruction files as distributed configuration and measures conflicts using independent full-document annotation of a probability sample. It reports substantial prevalence among eligible repositories and finds that command/toolchain issues are the most common conflict type. Three lightweight screeners perform poorly at high-precision alerting on unseen repositories. NLI provides a potentially useful ranking signal for human triage, but the result is post hoc and the held-out positive class is small. The benchmark, labels, frozen scores, sampling materials, and analysis code support replication, while public-GitHub and English-file restrictions limit generalization.

## Problem

**Statement.** The study examines whether parallel instruction files for different coding tools prescribe incompatible actions when their statements concern the same subject and overlapping operational scope.

**Why it matters.** The paper frames these files as persistent configuration whose wording can change coding-agent decisions and session cost; inconsistency is therefore a maintenance problem rather than merely a textual-difference problem.

**Scope.** The analysis covers eligible public GitHub repositories in the frozen source frame that contain readable, non-empty, English, non-reference instruction files for at least two tools. The estimate applies to that eligible frame.

## Method

The authors combine probability sampling, independent full-document annotation, evidence-based adjudication, design-weighted prevalence estimation, and repository-disjoint evaluation of three lightweight screeners.

### Key components

- Repositories were grouped by exact tool set and 128 were sampled; every eligible pair within sampled repositories was reviewed.
- Two annotators independently read both files, recorded conflicting passages and shared scope, and were blinded to detector outputs and one another’s labels.
- Conflict required the same subject, overlapping operational scope, and inability for a competent agent to satisfy both statements.
- The detector pipeline extracted source-validated instruction atoms, retrieved candidate atom pairs, and evaluated lexical similarity, frozen DeBERTa-v3 NLI, and an L2-regularized structured-atom logistic model.
- Thresholds were selected on development repositories, with held-out evaluation performed on repository-disjoint test repositories.

### Assumptions

- A conflict is operational rather than purely textual: tool-specific differences can be complementary.
- Repository-level sampling and clustering are appropriate for prevalence estimation and detector uncertainty.
- Complete-file human judgments provide the gold standard, although individual decisive passages were not separately labeled.
- The selected canonical file per tool is an adequate representation for the primary analysis.

## Main claims

- **Cross-tool inconsistency is operationally defined, not equated with textual difference.**
  - Evidence: [b00011-15bf61c497] “We count a conflict only when statements share a subject and operational scope but cannot be satisfied together.”
- **The study’s central contribution is a probability-based prevalence estimate paired with a complete-file human benchmark and detector evaluation.**
  - Evidence: [b00016-6558f37f6a] “a design-weighted estimate of cross-tool conflict prevalence from an independently annotated probability sample”; [b00018-8e1ecd3013] “the human-labeled Context Clash benchmark, with adjudicated labels for complete instruction-file pairs”; [b00020-e6cb59ad09] “an end-to-end feasibility benchmark for three reproducible lightweight screeners”
- **The paper supports using detector rankings for review prioritization more strongly than using them for automatic warnings.**
  - Evidence: [b00082-f5617d2229] “which supports triage but not automatic warnings.”; [b00095-d5a5d6cd85] “These results give maintainers little basis for letting a screener block commits or rewrite files automatically.”

## Results

- **The design-weighted prevalence estimate was 20.83%, with a repository-clustered bootstrap 95% CI of 12.87–29.44%; the conservative one-sided 95% lower bound was 14.01%, above the 10% threshold.**
  - Context: This supports the paper’s first hypothesis for the eligible repository frame.
  - Evidence: [b00060-d8afaf9d14] “The design-weighted estimate is 20.83%, with a repository-clustered bootstrap 95% CI of 12.87–29.44%.”; [b00060-d8afaf9d14] “The conservative one-sided 95% lower bound is 14.01%, above H1’s 10% practical threshold”
- **Final adjudication produced 38 conflicting pairs and 203 non-conflicting pairs; the conflicts occurred in 28 of the 128 sampled repositories and contained 54 separately recorded incompatibilities.**
  - Context: Inter-annotator agreement was 89.63% with Cohen’s κ=0.629 before adjudication.
  - Evidence: [b00061-2aab52792c] “Final labels contain 38 conflicting pairs, 203 non-conflicting pairs, and no unclear pair.”; [b00061-2aab52792c] “Those conflicts occur in 28 of the 128 sampled repositories and contain 54 separately recorded incompatibilities.”; [b00061-2aab52792c] “The independent pair decisions agree on 216 of 241 cases (89.63%), with Cohen’s κ=0.629.”
- **Command/toolchain conflicts were the most frequent recorded type, with 16 mentions, followed by style/API conflicts with 11 mentions; safety/permission appeared once.**
  - Context: Conflict types are non-exclusive, so mentions are not necessarily unique file pairs.
  - Evidence: [b00068-39d2f7f1b2] “Command/toolchain 16 Style/API 11 Polarity 8 Architecture/location 7 Version/dependency 6 Validation/release 5 Other 4 Safety/permission 1”; [b00067-1f811dd011] “A pair can contain multiple types and multiple separately recorded conflicts.”
- **At frozen high-precision operating points, lexical similarity issued no test alerts. NLI flagged seven pairs and the structured-atom model flagged three; NLI and the structured model each identified one of the held-out conflicts.**
  - Context: None of the methods met the 0.80 development precision target, so all used the fallback cutoff.
  - Evidence: [b00078-682318f044] “The test set has 23 in 149 pairs from 77 other repositories.”; [b00078-682318f044] “The lexical screener issues no alerts on the test set. NLI flags seven pairs and the structured-atom model flags three. Each identifies one conflict among those alerts.”; [b00057-eadc17ced0] “We targeted 0.80 development precision”
- **NLI showed the strongest threshold-free ranking signal: AUROC 0.736 and AP 0.275. Reviewing its top-ranked 37 pairs recovered 13 of 23 conflicts, corresponding to 56.5% recall and 35.1% precision.**
  - Context: This was an exploratory post hoc ranking analysis, not evidence that NLI can safely issue automatic alerts.
  - Evidence: [b00082-f5617d2229] “NLI has useful ranking signal: its AUROC is 0.736 (95% CI: 0.601–0.835) and its AP of 0.275 is about 1.8 times the positive prevalence.”; [b00082-f5617d2229] “Reviewing the top-ranked quarter of NLI scores (37 pairs) would recover 13 of 23 conflicts (56.5% recall at 35.1% precision”; [b00080-bda8b2fbde] “NLI (1/6/22) 0.143/0.043/0.067 0.736 [0.601, 0.835] 0.275”

## Experimental evaluation

### Datasets

- The frozen source frame contained 40,585 repositories; the eligible corpus contained 516 repositories, 687 file pairs, and the confirmatory frame contained 513 repositories and 684 pairs after exclusions.
  - Evidence: [b00038-e6a71b840c] “Public frame 40,585 repositories ⟶ Eligible corpus 516 repositories 687 file pairs”; [b00047-df8dc1031e] “leaving 513 repositories and 684 pairs in the confirmatory frame.”
- The prevalence sample contained 128 repositories and 241 pairs across 307 files; the held-out detector test contained 77 repositories and 149 file pairs, including 23 conflicts.
  - Evidence: [b00051-ebb2977650] “We grouped repositories by their exact set of tools and sampled 128.”; [b00051-ebb2977650] “241 pairs across 307 files.”; [b00078-682318f044] “The test set has 23 in 149 pairs from 77 other repositories.”

### Baselines

- The detector comparison used lexical similarity, a frozen DeBERTa-v3 NLI baseline, and an L2-regularized structured-atom logistic model.
  - Evidence: [b00056-27ea5c6d78] “The lexical baseline takes the maximum lexical or normalized-subject similarity”; [b00056-27ea5c6d78] “A frozen DeBERTa-v3 NLI baseline”; [b00056-27ea5c6d78] “The structured-atom model fits an L2-regularized logistic model”

### Metrics

- Detector evaluation reported precision, recall, F1, AUROC, and average precision, with repository-clustered bootstrap intervals.
  - Evidence: [b00057-eadc17ced0] “We score precision, recall, and F1 on every resolved test pair”; [b00079-3615fd5e7d] “AUROC and average precision (AP) are threshold-free.”
- Prevalence estimation used design weights and repository-level bootstrap uncertainty.
  - Evidence: [b00053-72390c631c] “We estimate resolved-case prevalence with a fixed-size, within-stratum repository percentile bootstrap.”

### Ablations

- Sensitivity analyses reran prevalence estimates under prespecified filters including root forms, multi-commit files, exclusion of exact copies, and exclusion of AI-created files.
  - Evidence: [b00060-d8afaf9d14] “Prespecified filters yield estimates from 18.48% to 24.50%. They limit the data to root forms or multi-commit files, or exclude exact copies or AI-created files.”

### Negative results

- None of the three screeners met the 0.80 development precision target, and each found at most one held-out conflict at its frozen operating point.
  - Evidence: [b00078-682318f044] “None of the three screeners met the 0.80 precision target on development data”; [b00077-6af366c026] “Each screener finds at most one of the 23 held-out conflicts at its frozen operating point”
- The structured-atom model did not support the second hypothesis: neither paired F1-gain interval had a positive lower bound.
  - Evidence: [b00086-14fd3da28c] “Because neither lower bound is positive, H2 is not supported.”
- All three screeners missed the test-script conflict at their frozen thresholds.
  - Evidence: [b00087-060849c33f] “All three screeners miss the test-script conflict in Table 5 at their frozen thresholds.”


## Limitations

- The detector test has a small positive class, making performance estimates and F1 differences imprecise.
  - Evidence: [b00095-d5a5d6cd85] “Fitting the eight-feature model and choosing its threshold relied on just 15 development positives. With 23 held-out positives, the F1 differences remain imprecise.”; [b00100-0027c7783c] “Residual label noise places an upper bound on measurable detector performance, especially with only 23 held-out positive pairs.”
- The benchmark labels complete file pairs but does not label all candidate passages, so retrieval misses cannot be separated from classification misses.
  - Evidence: [b00088-b146bfaf23] “Without labels for all candidates, we cannot estimate how often retrieval misses decisive passages or predict whether a larger shortlist would help.”
- The prevalence estimate cannot generalize beyond the upstream public-GitHub frame and the English, multi-tool eligibility criteria.
  - Evidence: [b00099-c46def7b48] “They cannot correct the upstream dataset’s restriction to public, active GitHub projects in ten languages”; [b00099-c46def7b48] “our requirement for readable English instructions for multiple tools.”
- The snapshot does not establish which files a developer session loaded or when and why files diverged.
  - Evidence: [b00062-7ca3eb193d] “It cannot establish which files a developer’s session loaded.”; [b00099-c46def7b48] “A single snapshot cannot establish when or why the files diverged.”
- The author adjudicated disagreements, creating a possible residual source of bias.
  - Evidence: [b00098-a9db464b71] “The author adjudicated disagreements, which may introduce residual bias”

## Reproducibility

**Status:** strong

The paper reports a substantial replication package and frozen evaluation materials, including benchmark labels, sampling weights, detector scores, and analysis code. Reproducibility is therefore strong for the reported analyses, while private logs and unspecified environment details limit full independent reconstruction.

**Available artifacts**

- Codebook
- Adjudicated pair labels
- Sampling and split manifests
- Held-out detector scores
- Sensitivity analyses
- Code for reproducing estimates and curves
- Zenodo replication package

**Missing pieces**

- Raw model logs and annotator identity records are private.
- The supplied blocks do not provide a complete execution environment specification.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper measures conflicts between naturally co-maintained, cross-tool repository instruction files and supplies a complete-file human benchmark.
- Usefulness: High for repository maintenance and AIDB evaluation. The prevalence analysis motivates consistency checks, while the detector results caution against automatic blocking and support human-review triage.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the benchmark and its evidence-first framing for evaluation of coding-agent context consistency. Treat the prevalence estimate as frame-specific and treat NLI ranking as a review-prioritization hypothesis rather than a production detector. The strongest evidence is the controlled repository-disjoint evaluation and the explicit retention of null results.

## Uncertainties

- **Whether NLI ranking improves real maintainer workflows remains unresolved because the ranking analysis is post hoc and was not tested with reviewer time or an independent operational sample.** — A ranking signal can be statistically useful without reducing the cost of finding or resolving conflicts.
  - Evidence: [b00095-d5a5d6cd85] “The post hoc NLI ranking suggests a review workflow worth testing on an independent sample, where both missed conflicts and the time reviewers spend can be measured.”
- **The relative contribution of candidate retrieval and downstream scoring is unknown.** — Improving the wrong stage may not improve end-to-end conflict detection.
  - Evidence: [b00088-b146bfaf23] “Without labels for all candidates, we cannot estimate how often retrieval misses decisive passages”
- **The reported repository-level prevalence may differ for private projects, non-English instructions, or configurations outside repositories.** — These populations are common deployment contexts but are outside the study’s sampling frame.
  - Evidence: [b00099-c46def7b48] “Private projects, teams that configure agents outside the repository, and monorepos relying on subtree policies may have different rates.”

## Open questions

- Does NLI-based review prioritization reduce reviewer time while preserving conflict recall on a new repository sample?
- Can passage-level labels distinguish retrieval failure from incompatibility-classification failure?
- Would a full-document judge receiving both files outperform candidate-based screeners without introducing unacceptable cost or calibration problems?
- How stable are prevalence and detector rankings across private repositories, languages, and non-canonical or nested policy files?

## Proposed AIDB experiments

- **Hypothesis:** NLI ranking reduces the time required to find confirmed conflicts while maintaining higher recall than random review.
  - Baseline: Randomly ordered review of the same repository-disjoint file-pair pool.
  - Primary metric: Reviewer minutes per confirmed conflict at a prespecified recall target.
  - Stop condition: Stop if the NLI workflow fails to reduce reviewer minutes by the preregistered margin or if recall is lower than the random-review baseline at the same review budget.
- **Hypothesis:** Passage-level supervision improves end-to-end detection by separating candidate retrieval from conflict classification.
  - Baseline: The frozen three-screener pipeline using the existing candidate retrieval and file-pair labels.
  - Primary metric: Held-out file-pair F1, with separate candidate recall and classification precision measured from passage-level labels.
  - Stop condition: Stop if the new pipeline does not improve the repository-clustered 95% lower bound for F1 over the strongest frozen baseline.
- **Hypothesis:** A full-document judge that receives both files improves conflict detection over candidate-based screeners without unacceptable cost.
  - Baseline: Frozen NLI and structured-atom screeners on the same repository-disjoint split.
  - Primary metric: Held-out F1 at a fixed review-cost budget, supplemented by calibration error.
  - Stop condition: Stop if the judge does not improve F1 at the fixed budget or if calibration and inference cost exceed preregistered limits.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:35.728755+00:00`
- Document SHA-256: `fc992fc20e8dd4e2a2303a53ce255fccbca8a65f4d5b419fdc0191301e40dade`
- Metadata SHA-256: `6bf8f1f0e70c42af112600ee2c2786b9a94b5c532723d3f1bcb4ce4edb408a6d`
- Blocks: 134
- Deterministic repair attempts: 0
