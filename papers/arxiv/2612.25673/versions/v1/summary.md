# My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory

## Executive summary

This paper studies whether assistant memory systems keep speaker-dependent references separate. A corpus census finds that 63.6% of annotated person mentions are first or second person, while phrase-only grouping of “my” plus a relational noun identifies the same person in only 14.5% of grouped pairs. In a preregistered paired benchmark, relative wording causes more store-level write errors in Graphiti, Cognee, and Mem0 than explicit owner names. The strongest result is Graphiti’s +30.0-point write-error difference, reduced to +24.2 points after removing a known reader false-positive pattern. The design is careful and unusually auditable, but the benchmark is synthetic, English-only, uses one shared-transcript protocol, one reader, and an incomplete human scorer audit.

## Problem

**Statement.** The paper examines whether memory systems bind facts expressed with speaker-relative relational descriptions, such as “my mom”, to the correct person rather than merging or misfiling facts across speakers. The authors distinguish write-stage merges and misfilings from answer-stage cross-attribution.

**Why it matters.** The problem matters because structured memory only supports one profile per real person if each extracted fact lands on the right person. The paper also argues that answer-only evaluation can miss store-level identity failures.

**Scope.** The study probes possessive relational descriptions in English, using synthetic two-speaker histories and three open-source memory systems under one shared-transcript ingestion protocol. It also reports a census from Friends annotations and pattern counts from LoCoMo.

## Method

The study combines a corpus census, a preregistered paired benchmark, fixed reader scoring, store inspection, and validity checks. Each benchmark history has a relative wording and an explicit wording twin; the primary comparison is within the same base history.

### Key components

- Corpus census over Friends character-identification annotations, with a supplementary LoCoMo pattern count.
- Benchmark categories C1, C3, and C4 covering distinct, shared, and changing referents.
- Relative versus explicit wording twins with identical filler and controlled speaker order.
- Mem0, Graphiti, and Cognee run with one shared transcript protocol and one fixed reader.
- Store-level classification of values as right, misfiled, ambiguous, unowned, or missing; answer classes include correct, wrong person, both, other wrong, abstain, and failure.
- Preregistered paired analyses using exact McNemar tests and bootstrap intervals over base histories.
- Audits of store-reader validity, answer scoring, speaker order, rerun noise, and filler style.

### Assumptions

- The benchmark’s planted values identify the gold owner by construction.
- The paired base-history unit is the appropriate unit for the primary comparison.
- The supplied store reader provides useful evidence about write-stage errors, subject to its stated approximation and audit gaps.

## Main claims

- **Speaker-relative reference is common in the source dialogue, and phrase-only keys are poor at preserving identity across speakers.**
  - Evidence: [b00060-57b8f39c10] “All three 32,298 of 50,793 63.6%”; [b00064-d0a04dafae] “The phrase alone 233 of 1,612 14.5%”
- **The benchmark isolates a wording contrast through paired histories, but the explicit condition changes more than the possessive.**
  - Evidence: [b00076-40413cbdc3] “Every base history is rendered twice: relative (“my brother is a pilot”) and explicit (“Kira’s brother is a pilot”).”; [b00076-40413cbdc3] “the twins also differ in names, repetition and word overlap with the questions.”
- **The primary design treats the base history as the unit and preregisters write error and cross-attribution comparisons.**
  - Evidence: [b00098-777f810add] “Unit: the base history. Twins, questions, replicates and arms of one history are never treated as independent.”; [b00100-71765c448e] “Primary outcome: history-level cross-attribution on C1, relative against explicit twin, within each arm.”; [b00102-cfb33817ba] “Co-primary outcome for the three systems: history-level write error on C1, same contrast.”
- **The authors define a false merge as a store-level phenomenon rather than inferring it solely from a wrong answer.**
  - Evidence: [b00037-73e608bf58] “A merge: one stored entity carries values of two different people.”; [b00043-5c4c98cc2e] “A false merge is never inferred from wrong answers alone. It is read from the store.”
- **The study’s causal interpretation is limited to the whole wording change, because explicit twins add owner names and repetition.**
  - Evidence: [b00052-605eb38bbe] “the explicit wording also adds the owners’ names and repeats them”; [b00173-3b9b3736f4] “the effect is not attributed to the possessive alone.”

## Results

- **Relative wording produced substantially more Graphiti write errors than explicit wording: 39 versus 3 histories, a +30.0-point difference with a 95% interval from +21.7 to +39.2.**
  - Context: This is the strongest preregistered primary result on C1.
  - Evidence: [b00118-66ad1a6da6] “Graphiti write error 39 (32.5) 24.8 to 41.3 3 (2.5) 0.9 to 7.1 +30.0 [+21.7, +39.2]”; [b00121-8c81d1bbfd] “Only Graphiti’s differences have 95% intervals entirely above the 10-point minimum important difference”
- **The relative-wording write-error difference remained positive across all three systems: Graphiti +30.0 points, Cognee +13.3 points, and Mem0 +6.7 points.**
  - Context: The direction was consistent, but the evidential strength differed: Graphiti’s interval excluded the preregistered 10-point threshold, Cognee’s interval included it, and Mem0’s point estimate was smaller.
  - Evidence: [b00118-66ad1a6da6] “Cognee write error 19 (15.8) 10.4 to 23.4 3 (2.5) 0.9 to 7.1 +13.3 [+7.5, +20.0]”; [b00118-66ad1a6da6] “Mem0 write error 11 (9.2) 5.2 to 15.7 3 (2.5) 0.9 to 7.1 +6.7 [+2.5, +11.7]”; [b00121-8c81d1bbfd] “Cognee’s write-error difference is above 10 points at its point estimate (+13.3), but its interval (+7.5 to +20.0) includes 10.”; [b00118-66ad1a6da6] “Graphiti write error 39 (32.5) 24.8 to 41.3 3 (2.5) 0.9 to 7.1 +30.0 [+21.7, +39.2]”
- **Merges counted alone followed the same relative-wording pattern: Graphiti 33 versus 3, Cognee 15 versus 0, and Mem0 7 versus 1.**
  - Context: This supports the interpretation that the effect is not only caused by misfiled values.
  - Evidence: [b00120-b1fd520c2c] “merges counted alone go the same way: 33 against 3 in Graphiti, 15 against 0 in Cognee and 7 against 1 in Mem0.”
- **The store-reader sensitivity check reduced Graphiti’s relative-versus-explicit write-error comparison to 29 versus 0, with a +24.2-point difference and a paired bootstrap interval from +16.7 to +31.7.**
  - Context: The authors removed flags resting only on a known false-positive mechanism in which a unit names both owners and is credited to both entities.
  - Evidence: [b00145-e298c3872c] “A post hoc check that drops every flag resting only on this pattern gives Graphiti 29 write errors against 0 (+24.2 points, paired bootstrap interval +16.7 to +31.7”; [b00145-e298c3872c] “The reader’s recall is not measured.”
- **The fixed reader alone cross-attributed 8 relative histories and 0 explicit histories when given the whole history; the top-10 and oracle conditions made fewer or no errors.**
  - Context: This indicates that some observed answer difficulty is attributable to the reader, while the paper cautions that the arms expose the reader to different material.
  - Evidence: [b00132-2fc28c02db] “The reader alone, given the whole history, cross-attributes 8 of 120 relative histories and 0 explicit (+6.7 points).”; [b00132-2fc28c02db] “Given only the 10 nearest turns it errs twice; given only the planted lines, never.”
- **The exploratory Mem0 rewrite reduced relative-history write errors from 11 to 7 and cross-attributions from 5 to 1, but increased explicit-history write errors from 3 to 5; the relative-explicit gap narrowed from +6.7 to +1.7.**
  - Context: This is suggestive rather than confirmatory because the history-by-history write-error change was not significant and the rewrite was deliberately crude.
  - Evidence: [b00134-a9e447dd15] “it reduced relative-history write errors from 11 to 7 (8 histories improved, 4 worsened; exact p=0.39) and cross-attributions from 5 to 1”; [b00134-a9e447dd15] “it increased explicit-history write errors from 3 to 5”; [b00134-a9e447dd15] “The relative-explicit gap narrowed by 5 points, from +6.7 to +1.7”

## Experimental evaluation

### Datasets

- Friends character-identification annotations from the first four seasons, with 50,793 mentions and 4,349 plural mentions.
  - Evidence: [b00056-355e62c331] “The four seasons hold 50,793 mentions (4,349 of them plural).”
- LoCoMo’s ten released conversations, totaling 5,882 turns between two speakers; the paper uses pattern counts because referent annotations are unavailable.
  - Evidence: [b00057-8bd102494b] “The ten released conversations of LoCoMo (Maharana et al., 2024), CC BY-NC 4.0, at a pinned commit: 5,882 turns between two speakers.”; [b00057-8bd102494b] “LoCoMo has no referent annotations, so we count expressions with patterns.”
- Synthetic probe benchmark with 120 C1, 30 C3, and 20 C4 base histories in both wordings, for 340 histories total.
  - Evidence: [b00078-df01673a10] “120 C1, 30 C3 and 20 C4 base histories in both wordings, 340 histories in all, none rejected.”

### Baselines

- Long-context reader using the whole history, top-10 turns retrieved by embedding, and oracle access to planted and frame lines.
  - Evidence: [b00088-ab1e1160a7] “Long context the whole history in the reader’s prompt”; [b00088-ab1e1160a7] “Top-10 turns the 10 turns nearest the question by embedding”; [b00088-ab1e1160a7] “Oracle only the planted and frame lines, with speaker labels”
- A Mem0 speaker-key rewrite that replaces speaker-relative first-person expressions before storage.
  - Evidence: [b00088-ab1e1160a7] “Mem0 with rewrite Mem0 on every history, relative and explicit, after a rule replaces “my” with “[speaker]’s””
- Five fake systems used to validate the pipeline: perfect, always-merge, always-split, always-abstain, and always-both.
  - Evidence: [b00095-5af94c5f5b] “five fake systems went through the whole pipeline with their scores fixed in tests: perfect, always-merge, always-split, always-abstain and always-both.”

### Metrics

- Primary outcome: history-level cross-attribution on C1.
  - Evidence: [b00100-71765c448e] “Primary outcome: history-level cross-attribution on C1”
- Co-primary outcome: history-level write error on C1; write error is a merge or a misfiled value.
  - Evidence: [b00102-cfb33817ba] “Co-primary outcome for the three systems: history-level write error on C1”; [b00092-97eed419a8] “A history has a merge if a referent entity carries values of both gold people”; [b00092-97eed419a8] “it has a write error if it has a merge or a misfiled value.”
- Exact McNemar tests and paired percentile-bootstrap 95% intervals over base histories, with 10,000 resamples and a fixed seed.
  - Evidence: [b00104-270eae31f7] “exact McNemar on the paired histories with both discordant counts; the paired difference with a 95% percentile bootstrap interval over base histories (10,000 resamples, fixed seed).”

### Ablations

- Post hoc removal of one known store-reader false-positive pattern.
  - Evidence: [b00145-e298c3872c] “A post hoc check that drops every flag resting only on this pattern”
- Speaker-label swap for Graphiti’s relative histories.
  - Evidence: [b00149-db638845f1] “Exchanging the two speaker labels in Graphiti’s 120 relative histories”
- Model-written filler versus code-written filler on the first 20 C1 bases.
  - Evidence: [b00156-4149162853] “On the first 20 C1 bases with filler written by the answering model”
- Mem0 speaker-key rewrite.
  - Evidence: [b00134-a9e447dd15] “The rewrite arm runs Mem0 on both wordings after a crude rule replaces “my” with the speaker’s name”

### Negative results

- The oracle reader had zero cross-attribution in the primary-outcome table, so the planted and frame lines did not produce that error under the oracle condition.
  - Evidence: [b00118-66ad1a6da6] “Oracle cross-attribution 0 (0.0) 0.0 to 3.1 0 (0.0) 0.0 to 3.1 0.0 0 0 1”
- The C4 exploratory analysis found no clear wording difference, and the authors state that 20 pairs cannot say more.
  - Evidence: [b00139-94bf977ebc] “Wording makes no clear difference here, and 20 pairs cannot say more.”
- Four of seven registered predictions failed.
  - Evidence: [b00141-fc4603423e] “Four of seven predictions failed”


## Limitations

- External validity is limited by synthetic, short histories and code-written filler; model-written filler was tested on only a smaller subset, and real conversations may differ.
  - Evidence: [b00169-5fbf217b8e] “Synthetic, short histories. Three sessions of ten turns with code-written filler.”; [b00169-5fbf217b8e] “Real conversations are longer and messier, and effect sizes may differ.”
- Only one ingestion protocol and one configuration per system were tested; vendor-recommended single-user deployments and per-speaker identifiers were not evaluated.
  - Evidence: [b00171-b39ea7b3c4] “Each system ran at one pinned version with the configuration in Table 6, under shared-transcript ingestion with no per-speaker ids.”; [b00171-b39ea7b3c4] “Vendor-recommended single-user deployments were not tested.”
- The relative-versus-explicit contrast is confounded at the wording level: explicit histories add names, repetition, and question overlap.
  - Evidence: [b00173-3b9b3736f4] “The explicit twin removes the possessive and also adds names, repetition and word overlap with the questions”
- The store reader is approximate, its audit covered flagged relative histories only, hand labels were not released, and recall was not measured.
  - Evidence: [b00179-937be65d0c] “Its audit covered flagged relative histories only, its hand labels are not released, and its recall is not measured”
- The registered human scorer check was incomplete and replaced by agreement with a model labeller.
  - Evidence: [b00181-8253fdee3f] “The registered check against the author’s labels is not yet complete”; [b00147-d2525c6f4a] “This is agreement with a model, not the registered human check.”
- The paper probes only possessive relational descriptions in English; other context-dependent forms are counted in the census but not tested in the benchmark.
  - Evidence: [b00185-5c5af641b9] “Only possessive relational descriptions are probed, in English. “You” and “we” are counted in the census but not probed.”
- Outcome instability is nontrivial in reruns, especially for some cross-attribution cells.
  - Evidence: [b00183-5c0311661a] “Between 6% and 13% of histories change outcome on a rerun”

## Reproducibility

**Status:** partial

Reproducibility is partial: the central data products, code, raw outputs, scoring artifacts, and analysis commands are described as released, but exact paid-call replay, source-data acquisition verification, and the label-agreement command remain incomplete.

**Available artifacts**

- Census code; probe generator; frozen probe sets with SHA-256; adapters; store reader; answer scorer and tests; fake systems; preregistration and pilot plan; raw run outputs; scored files; tables; label sheets; paid-call ledger.
- The repository supports rescoring from raw outputs without a model call.

**Missing pieces**

- The model and embedding-call cache is not released, so paid runs cannot be replayed from the cache.
- Census source files are not redistributed and the command does not download or verify their hashes.
- The key mapping blinded label sheets to arms and classes is not released.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines wording twins with direct store-level reading for a specific speaker-relative reference failure. The distinct contribution is the matched explicit twin and the attempt to measure write-stage identity errors rather than relying only on answers.
- Usefulness: High for evaluating agent memory systems that ingest multi-speaker transcripts. The paper provides a concrete failure mode, paired controls, system-level diagnostics, and a reusable evaluation pattern. Practical generalization remains uncertain because the benchmark is synthetic and narrow.
- Confidence: medium
- Recommended action: read
- Rationale: The strongest evidence is a consistent direction across three systems and a large Graphiti effect that survives a sensitivity check. Confidence is moderated by the whole-wording confound, approximate store reader, incomplete human scorer audit, one protocol, one reader, rerun noise, and limited external validity.

## Uncertainties

- **The measured effect cannot be assigned specifically to possessive wording, because explicit twins also add names, repetition, and word overlap with questions.** — A system may benefit from explicit lexical cues or question overlap rather than from resolving the possessive itself.
  - Evidence: [b00076-40413cbdc3] “the twins also differ in names, repetition and word overlap with the questions.”
- **The true store-error rate may differ from the reported rate because the reader’s recall was not measured and its audit was asymmetric.** — False positives and missed errors affect the magnitude and possibly the comparison between conditions.
  - Evidence: [b00145-e298c3872c] “The reader’s recall is not measured.”; [b00145-e298c3872c] “the explicit-only pairs (Graphiti 2, Cognee 1) and Graphiti’s relative-only pairs outside the sample of 10 were not read”
- **The stability of some effects under repeated execution is unresolved.** — Provider-default sampling and rerun changes may affect conclusions near the preregistered practical threshold.
  - Evidence: [b00154-95c02d3730] “Between 6% and 13% of histories change their outcome on a second run”; [b00154-95c02d3730] “Graphiti’s cross-attribution on these 40 pairs is less stable”
- **The LoCoMo census pattern counts are not yet hand-checked or linked to gold referents.** — The supplementary real-dialogue evidence supports prevalence of the pattern but cannot establish how often it refers to different people.
  - Evidence: [b00067-35600b2953] “LoCoMo has no referent labels, so we cannot say how often such mentions name different people”; [b00187-a345421428] “a hand-checked sample of 100 hits and 100 non-hits is drawn but not yet labelled.”

## Open questions

- How large is the effect in naturally occurring, longer multi-speaker conversations rather than synthetic short histories?
- Would per-speaker identifiers eliminate the C1 effect without causing failures on shared referents or changing relations?
- Can a store reader based on stable node identifiers and a two-sided audit estimate both precision and recall?
- Does the effect persist across additional memory systems, readers, embedders, languages, and forms of deixis such as “you” and “we”?
- Can systems anchor the speaker, relation, and time while preserving shared referents and recording reversible merges?

## Proposed AIDB experiments

- **Hypothesis:** Separating transcript participants with explicit per-speaker identifiers will reduce C1 write errors relative to the shared-transcript protocol, without increasing errors on C3 shared referents.
  - Baseline: The paper’s shared-transcript protocol with no per-speaker user ids, evaluated on the same C1 and C3 paired histories.
  - Primary metric: History-level write-error rate, reported separately for C1 and C3, with paired relative-versus-explicit differences.
  - Stop condition: Stop if the identifier condition does not reduce C1 write errors by at least 10 percentage points or increases C3 split errors by at least 10 percentage points.
- **Hypothesis:** A contrast that changes only the possessive to an explicit owner, while holding names, repetition, and question overlap constant, will retain a measurable relative-wording penalty.
  - Baseline: The paper’s current explicit twin, which adds owner names, repetition, and word overlap with questions.
  - Primary metric: Paired C1 store-level write-error difference between possessive-only and minimally edited explicit conditions.
  - Stop condition: Stop if the 95% interval for the minimal-edit difference includes zero and the point estimate is below 10 percentage points.
- **Hypothesis:** A node-identifier-aware store reader with blinded two-sided manual auditing will materially change the estimated error rate less than the current approximate reader.
  - Baseline: The current normalized-name reader and its partial audit of flagged relative histories.
  - Primary metric: Agreement between automated classifications and blinded manual labels, plus precision and recall for merge and misfiling detection.
  - Stop condition: Stop if either precision or recall is below 95% on a prespecified audited sample, or if the corrected effect estimate differs from the current estimate by at least 10 percentage points.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:41.879121+00:00`
- Document SHA-256: `0c4313bceff42f6f08223542d4322d4b21f2a8e6c1476226f73979b6e330e7f7`
- Metadata SHA-256: `75d3ecc5843f094c4d905674ff47c82c065ba81d9f8078083f5a893f89ca398d`
- Blocks: 260
- Deterministic repair attempts: 0
