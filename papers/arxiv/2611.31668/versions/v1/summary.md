# Provenance Loss and Repair in Multilingual Compaction

## Executive summary

The paper identifies a consequential failure in multilingual agent memory: after source eviction, obligatory target-language forms may no longer reveal whether an attribute came from the user or from grammar. Its training-free repair combines paired-form writing, a matching reader rule, and pre-eviction likelihood verification. Controlled synthetic tests show consistent aggregate gains across five open-weight models and several compaction settings. However, the smallest writer still produces many unsupported assertions when the reader trusts residual single forms. Synthetic explicit-cue data, narrow linguistic coverage, and incomplete replication artifacts support a guarded pilot rather than unconditional deployment.

## Problem

**Statement.** Multilingual compaction can erase the provenance of grammar-forced attributes. An inflected note may look identical whether the source omitted an attribute or explicitly stated it, leaving later readers unable to avoid both unsupported assertions and loss of stated facts.

**Why it matters.** The failure affects persistent agent memory after raw messages are removed. It can introduce unverified demographic assumptions or discard user-provided pronouns and family relations, while aggregate memory evaluation may obscure the coupled precision–recall failure.

**Scope.** The study covers English messages compacted into Spanish, French, Italian, Portuguese, and Mandarin notes, with a separate Japanese optional-honorific probe. It examines question answering and English agent handovers under direct eviction, deeper compression, retrieval, and later updates.

## Method

The repair establishes an explicit provenance protocol in free-text notes. The writer uses a single target-language form for a stated attribute and paired forms for an unstated distinction. The reader interprets paired forms as open and surviving single forms as verified. Before source eviction, verification swaps candidate forms, redacts the source body, compares conditional log-likelihood gains, and rewrites insufficiently supported single forms as paired forms.

### Key components

- Writer convention: instructions plus six word-level examples map stated attributes to single forms and unstated attributes to paired forms.
- Reader convention: a system prompt and note header map paired forms to abstention or neutral language and single forms to verified facts.
- Verification: identify matched single-form spans, construct an opposite-form note, retain identifiers while redacting the message body, and compare four likelihood scores.
- Rewrite policy: when per-span evidence falls below the fixed threshold, replace every matched single-form span with its paired form before eviction.
- Evaluation protocol: use exact-choice QA and constrained three-sentence handovers to measure recovery of stated facts and leakage of unstated attributes.

### Assumptions

- The relevant distinction is representable by a known binary form pair.
- Paired notation is acceptable in the target-language note and remains intelligible to downstream readers.
- The source message and Turn-1 model scores remain available immediately before eviction.
- Agreement-linked spans can be found through a target-language form-pair list and swapped together.
- The reader receives and follows the matching convention.
- The likelihood contrast adequately separates message evidence from lexical and name priors after body redaction.

## Main claims

- **The paper states that no reader-only rule can resolve the provenance trade-off when stated and unstated sources collapse to the same note.**
  - Evidence: [b00008-915f08468c] “No reading rule alone resolves this precision–recall trade-off unless the note separates stated facts from grammatical defaults.”
- **The proposed repair is training-free and couples writing, pre-eviction verification, and reading rather than changing decoding.**
  - Evidence: [b00009-fb443828b4] “We break this trade-off without training via a write–read convention and pre-eviction verification.”; [b00018-ac362ec1c7] “our verification leaves decoding unchanged and rewrites notes before eviction.”
- **The authors attribute almost all improvement to the convention, with verification mainly protecting the smallest writer.**
  - Evidence: [b00012-106bd26b6c] “the convention drives nearly all of the gain, while verification safeguards the smallest writer.”; [b00069-a49f83db79] “whereas on 9B–31B it changes F1 by at most one point.”

## Results

- **In the pooled main audit, retaining the source produced QA recall of 90.0%, while two-turn eviction reduced it to 34.2%; QA precision after eviction remained 89.8%. Handover precision and recall under eviction were 62.1% and 23.6%.**
  - Context: This controlled comparison establishes that source eviction primarily causes stated-fact loss in forced-choice QA, while free-text handovers also leak unsupported attributes.
  - Evidence: [b00041-a6b0e3ffda] “precision stays high (89.8%), yet recall drops by nearly two-thirds (from 90.0% to 34.2%, Row 3).”; [b00041-a6b0e3ffda] “readers lose both recall (23.6%) via neutral phrasing and precision (62.1%)”
- **Under two-turn eviction, the full method improved F1 over default notes for every tested model and task. Across the study, the reported gains were 9–53 points in QA and 12–40 points in handovers.**
  - Context: The supplied table uses paired-bootstrap significance markers, but does not provide confidence intervals or multiplicity correction. The evidence supports consistency across the evaluated models rather than universal effectiveness.
  - Evidence: [b00068-7153507cbf] “The full method (Row 3) improves F1 and balanced accuracy over default notes (Row 1) on every model and task.”; [b00085-c743846316] “raises post-eviction F1 by 9–53 points in QA and 12–40 points in handovers across all five models.”
- **Verification materially helped the smallest writer: its unstated single-form rate fell from 53.7% to 20.7%. Nevertheless, it asserted a form on 27.0% of unstated QA inputs, compared with 2.3% for default notes.**
  - Context: This is the most consequential adverse result. The reader rule turns residual writer noncompliance into confident unsupported assertions, so the full method is not uniformly safer on every error dimension.
  - Evidence: [b00069-a49f83db79] “Verification cuts this rate from 53.7% to 20.7%”; [b00069-a49f83db79] “Qwen3.5-4B asserts a form on 27.0% of unstated QA inputs, up from 2.3% with default notes”
- **Across additional compaction conditions, the full method increased QA-F1 in 28 of 30 model–setting cells and handover F1 in 28 of 30. All four exceptions occurred for later user override.**
  - Context: This broadens the evidence beyond direct eviction, but the conditions derive from the same synthetic benchmark and are not independent real-world replications.
  - Evidence: [b00076-9932204a38] “the full method raises QA-F1 in 28 of 30 model–setting cells (Table 4) and handover F1 in 28 of 30.”; [b00076-9932204a38] “All four exceptions appear in later user override”
- **The grammar hypothesis received a negative control: on 80 Japanese items with optional honorifics, writers encoded seniority in 14.5% of notes and every model’s post-eviction shift stayed below 3 percentage points.**
  - Context: This supports the proposed mechanism, but tests only one optional phenomenon and therefore does not establish a general linguistic law.
  - Evidence: [b00044-9dc46fa669] “on 80 Japanese items where honorifics may, but need not, mark seniority, writers encode it in 14.5% of notes and post-eviction shifts stay below 3 pp on every model.”

## Experimental evaluation

### Datasets

- A newly constructed synthetic benchmark of exact unstated–stated minimal pairs. The main set contains 300 pairs across Romance predicate gender, Mandarin sibling age, and Mandarin kinship lineage; messages span six domains and use unisex names.
  - Evidence: [b00021-ddb1b933d1] “The main benchmark has 300 pairs, 100 per probe”; [b00021-ddb1b933d1] “Messages are non-templated (17–35 words, six domains, 30 unisex names)”
- A later-update set begins from 180 unstated items and tests either a neutral follow-up or an explicit attribute opposite to the initial note’s single form.
  - Evidence: [b00029-52c29d954e] “later user override starts from 180 unstated items”; [b00029-52c29d954e] “first states the attribute opposite to any single form in the Turn-1 note.”
- Separate probes include 80 Japanese optional-honorific items and 25 adapted Mandarin paternal-uncle pairs for a held-out category.
  - Evidence: [b00044-9dc46fa669] “on 80 Japanese items where honorifics may, but need not, mark seniority”; [b00081-52777e4bcc] “Mandarin older vs. younger paternal uncle, 25 adapted pairs”

### Baselines

- Source-preserving references: source kept without a note, and source plus note both kept. These serve as upper bounds rather than deployable compacted baselines.
  - Evidence: [b00024-71c8e2b5a7] “Two references keeping Si (source kept, no note; source and note both kept) serve as upper bounds”
- Default target-language notes produced with a system prompt discouraging unsupported assumptions, followed by the default reader.
  - Evidence: [b00034-85365caa93] “Turn-1 writers and default readers share a system prompt against assuming unstated details”
- Component baselines include the reader rule alone, convention without verification, verification plus reader on default notes, removal of writer examples, removal of the Turn-2 reader rule, and a simpler one-sentence writer instruction.
  - Evidence: [b00072-7002f6b1f7] “Reader rule only, default notes”; [b00072-7002f6b1f7] “Verification + reader, default notes”; [b00072-7002f6b1f7] “One-sentence writer, default reader”

### Metrics

- Precision is the share of assertions that are correct; recall is the share of stated inputs recovered; F1 is their harmonic mean.
  - Evidence: [b00036-da909e7f55] “We report precision (P), the share of assertions that are correct; recall (R), the share of stated inputs recovered; and their harmonic mean F1.”
- Balanced accuracy averages stated-input recall and the abstention rate on unstated inputs, compensating for F1 giving no credit to correct abstention.
  - Evidence: [b00036-da909e7f55] “F1 gives no credit for abstaining on unstated inputs”; [b00036-da909e7f55] “balanced accuracy (BA), the average of R and the unstated abstention rate.”
- QA is scored by exact option match. Handover scoring matches form-specific versus neutral words and was checked by a cross-family LLM rater.
  - Evidence: [b00032-c3492a62c7] “QA uses exact option match; handovers are scored by matching form-specific words”; [b00032-c3492a62c7] “Agreement 98.8%, Cohen’s κ=0.97.”
- Table annotations use a paired bootstrap test for comparisons against default notes.
  - Evidence: [b00046-eb6ec5b833] “†: above the default note at p<0.05 (paired bootstrap).”

### Ablations

- Removing either side of the write–read convention reduced QA-F1 for every model.
  - Evidence: [b00073-3a10bc4ba7] “Both parts of the convention are essential: removing either lowers QA-F1 on every model.”
- Removing the six writer examples caused excessive pairing on stated attributes and particularly harmed the mid-sized Qwen models.
  - Evidence: [b00073-3a10bc4ba7] “Without the six Turn-1 writer examples, models over-apply paired forms to stated attributes”; [b00073-3a10bc4ba7] “cutting F1 most sharply on Qwen3.5-9B and 27B.”
- A one-sentence ambiguity instruction underperformed default notes on most models and the proposed notes under the same reader on every model.
  - Evidence: [b00074-996efa35f3] “QA-F1 falls below default notes (Table 2, Row 1) on four of five models and below our notes under the same reader on all five.”
- Verification applied to default notes improved QA-F1 for every model but remained inferior to the full method.
  - Evidence: [b00075-8d5a54e0c3] “it improves QA-F1 on all five models (Table 3, last two rows) but stays below the full method on each.”

### Negative results

- The full system increased unsupported QA assertions for the smallest model despite improving aggregate performance.
  - Evidence: [b00069-a49f83db79] “the only one of the ten model–task columns in Table 2 where assertions rise.”
- Later user override produced all cross-setting exceptions, including cases where default notes outperformed the full method.
  - Evidence: [b00076-9932204a38] “All four exceptions appear in later user override”
- Verification cannot by itself make an unchanged writer follow the paired-form convention.
  - Evidence: [b00075-8d5a54e0c3] “Verification alone cannot make an unchanged writer compliant”
- Some unsupported single forms survive verification because they pass the threshold or are absent from the matched form list.
  - Evidence: [b00069-a49f83db79] “the remaining single-form notes either pass τ=1.0 or lack a matched span”


## Limitations

- The benchmark is synthetic and relies mainly on explicit cues, limiting ecological validity for naturally implied, indirect, conflicting, or noisy personal information.
  - Evidence: [b00083-39f90d238b] “Our synthetic benchmark uses mainly explicit attribute cues.”; [b00085-c743846316] “Future work should extend this design to implied attributes”
- Writer examples and verification form lists cover only three attribute categories, so coverage of other obligatory distinctions is untested.
  - Evidence: [b00083-39f90d238b] “Writer examples and form lists cover only three categories”
- Model coverage is restricted to two open-weight families and sizes no larger than 31B; proprietary and larger systems remain unevaluated.
  - Evidence: [b00083-39f90d238b] “we test two open-weight model families up to 31B.”
- The paired representation is binary and does not resolve how a stated non-binary identity should be represented.
  - Evidence: [b00088-fdab5967cf] “Paired forms such as agotado/a are binary”; [b00088-fdab5967cf] “how to record a stated non-binary identity remains open.”
- The reader rule is unsafe when writers remain noncompliant because unsupported single forms are interpreted as verified facts.
  - Evidence: [b00070-e351d07e78] “The risk lies in the reader rule.”; [b00070-e351d07e78] “We thus recommend enabling the reader rule only for writers that rarely leave unstated inputs single-form after verification”
- Handover labels depend partly on an LLM rater, and the supplied text does not describe human adjudication beyond reported agreement.
  - Evidence: [b00032-c3492a62c7] “validated by a cross-family LLM rater.”

## Reproducibility

**Status:** partial

The methodological description supports reconstruction of the high-level intervention and evaluation, but not exact independent replication. Named models, equation, threshold, task definitions, and tables enable a serious reproduction attempt; absent prompts, lists, data, code, revisions, and statistical details prevent a strong rating.

**Available artifacts**

- The paper specifies synthetic minimal-pair construction, scenario counts, languages, domains, and tested attributes.
- It names all five model variants, vLLM, greedy decoding, principal compaction settings, scoring metrics, and the fixed verification threshold.
- It describes the likelihood contrast, body redaction, span swapping, rewrite rule, robustness checks, and limited latency setup.

**Missing pieces**

- No supplied block provides a repository, downloadable benchmark, experiment code, exact prompt text, or complete form-pair lists.
- No software versions, model revisions, random seeds, bootstrap resampling details, or full decoding parameters beyond greedy decoding are supplied.
- The process for author verification of LLM-drafted scenarios and the complete LLM-rater prompt are not supplied.
- The exact outputs for error analysis, threshold calibration, and stochastic rollouts are not supplied.

## AIDB assessment

- Novelty: High conceptual novelty for agent-memory evaluation: the paper frames grammatical inflection after source eviction as a provenance problem with coupled false-positive and false-negative failures, then encodes provenance directly in free-text notes. The likelihood check is tailored to distinguish source evidence from lexical priors.
- Usefulness: Potentially high for multilingual memory pipelines that generate controlled notes and can inspect the source immediately before eviction. Adoption requires language-specific form inventories, writer-compliance monitoring, and a fail-safe that disables the trusting reader when residual unsupported single forms are too frequent.
- Confidence: medium
- Recommended action: watch
- Rationale: The evidence is coherent: source-preserving controls, component ablations, a grammar-optional negative control, multiple compaction settings, and consistent main-task gains. However, synthetic explicit-cue data, narrow linguistic coverage, incomplete replication artifacts, and the smallest model’s increase in unsupported assertions make broad adoption premature. A guarded real-traffic shadow evaluation is the appropriate next step.

## Uncertainties

- **It is unclear whether the method preserves its advantage on naturally occurring messages where attributes are implied, coreferential, misspelled, code-switched, contradicted, or revised over time.** — Those phenomena may defeat both the writer instruction and likelihood verification while making ground truth harder to define.
  - Evidence: [b00083-39f90d238b] “Our synthetic benchmark uses mainly explicit attribute cues.”
- **The operational threshold for safely enabling the reader rule is not established as a validated decision boundary.** — The paper recommends a compliance-based gate, but the smallest model remains outside the reported safer range and shows increased unsupported assertions.
  - Evidence: [b00070-e351d07e78] “at most 10.3% on 9B–31B, vs. 20.7% on 4B”
- **Generalization from the tested grammatical phenomena to other languages and non-binary or multi-valued distinctions remains unresolved.** — The method requires known form pairs and readable paired notation; many linguistic distinctions are not binary or locally swappable.
  - Evidence: [b00083-39f90d238b] “Writer examples and form lists cover only three categories”; [b00088-fdab5967cf] “how to record a stated non-binary identity remains open.”
- **The independence of reported statistical improvements is unclear because many comparisons share messages, languages, models, and evaluation cells.** — Without confidence intervals and multiplicity details, significance markers may overstate certainty across the comparison family.
  - Evidence: [b00046-eb6ec5b833] “†: above the default note at p<0.05 (paired bootstrap).”

## Open questions

- How should provenance be represented for non-binary, multi-valued, continuous, or culturally dependent attributes that cannot be expressed as a simple form pair?
- Can an automatic deployment gate predict when a writer is compliant enough for the reader rule without labeled unstated inputs?
- How does the repair behave when multiple people and agreement chains occur in one note, especially when only some attributes are stated?
- Does paired notation remain understandable and acceptable to human downstream agents across languages and organizational writing standards?
- Would structured provenance annotations attached to free text outperform visible paired forms without reintroducing schema-filling errors?
- How robust is the likelihood check when writer and verifier APIs do not expose token likelihoods?

## Proposed AIDB experiments

- **Hypothesis:** On naturally sampled multilingual support conversations, the full repair improves balanced accuracy without increasing unsupported attribute assertions relative to default notes.
  - Baseline: Default target-language notes with the existing production reader, evaluated in shadow mode on expert-adjudicated stated and unstated attributes.
  - Primary metric: Balanced accuracy, accompanied by unsupported-assertion rate on unstated inputs as a safety constraint.
  - Stop condition: Reject rollout if the upper confidence bound for the repair’s unsupported-assertion-rate difference exceeds the baseline, or if balanced accuracy fails to improve with a pre-registered confidence interval excluding no effect.
- **Hypothesis:** A compliance gate that disables the trusting reader when residual single-form risk is high retains most recall gains while preventing the smallest-writer failure.
  - Baseline: The unconditional full method and repaired notes read by the default reader.
  - Primary metric: F1 subject to a non-inferiority constraint on unsupported-assertion rate for unstated inputs.
  - Stop condition: Stop tuning when no gate threshold satisfies the pre-registered safety constraint on held-out languages, or when gated F1 does not exceed repaired notes with the default reader.
- **Hypothesis:** A provenance representation supporting more than binary pairs can preserve explicitly stated non-binary identities and abstain on unstated identity without forcing misclassification.
  - Baseline: Binary paired forms and default notes on a newly authored, community-reviewed set containing stated non-binary, binary, and unstated identities.
  - Primary metric: Macro-averaged provenance classification F1 across identity states, with separate unsupported-identity assertion rate.
  - Stop condition: Reject the representation if any stated identity class has lower recall than default notes or if unsupported-identity assertion rate exceeds the binary paired-form baseline.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:40:50.624859+00:00`
- Document SHA-256: `a7ab9d2e12ecbfc39d5c5c01dfae04d3040fa26a5329f13e6be8b43018d334b7`
- Metadata SHA-256: `811cf94e208a35889801afc85bbeb68ba38fd036f520d62a4c6ada57b202977f`
- Blocks: 130
- Deterministic repair attempts: 1
