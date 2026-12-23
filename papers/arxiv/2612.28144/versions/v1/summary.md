# Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems

## Executive summary

This paper evaluates whether source revocation in consolidating agent-memory systems removes only claims that should disappear while retaining independently supported claims. Across a controlled corpus of 40 two-source cases, Graphiti exhibits over-retention: revoked claims remain in shared summaries and can be asserted by a reader. Mem0 exhibits over-redaction: deletion by the first writer can remove a shared claim still stated by another source. Cognee shows neither error at its inspected retrieval level. The proposed diagnosis is that affected stores retain writer attribution but not per-claim sufficient support sets. A Mem0 attribution test removes the shared-claim loss when support sets are supplied at write time, but fused records can still retain a revoked claim. The study is useful as a controlled diagnostic, while its generality is limited by exact identifiers, two sources, one revocation, small reader-study replication, and fixture-supplied support metadata.

## Problem

**Statement.** The paper studies whether deletion-based revocation in consolidating memory stores respects a claim-level retention policy when multiple sources support the same or different claims.

**Why it matters.** Consolidation reduces many inputs to fewer shared objects, but revocation requires deciding which claims remain supported after a source is removed. The paper states that deletion can leave revoked content in place or remove content still supported by other sources.

**Scope.** The study covers Graphiti, Mem0, and Cognee; a controlled corpus of 40 cases from ten domains; two sources per case; two revocation directions; and stored, retrieved, and asserted influence levels. External action is explicitly not measured.

## Method

The authors define claim support as sets of sources sufficient to establish a claim, then compare observed post-revocation contents with a fixed retention predicate. They ingest paired sources, revoke either source through each system’s available maintenance operation, inspect identifiers and reader assertions, trace the relevant code paths, and test a Mem0 support-aware attribution variant.

### Key components

- A claim-level policy keeps a claim when at least one sufficient support set is contained in the currently authorized source set.
- The dataset uses A-only, B-only, shared, and joint claims with planted identifiers and fixed expected outcomes.
- Identifier screening measures residue and over-redaction at each system’s inspected level.
- A Graphiti reader study tests whether retained summaries cause assertion of a revoked claim.
- Code traces and controlled Mem0 order tests diagnose writer attribution and consolidation choices.
- A recovery check tests whether support classes can be recovered from consolidated notes.
- A Mem0 attribution test stores sufficient source sets as clauses and prunes clauses during revocation.

### Assumptions

- All entities are trusted and no party attacks the system; malicious operators and memory hosts are excluded. [b00052-30d0538e87] Quote: "Hence, all the entities are trusted, and no party attacks the system."
- The retention model is positive and monotone; negation, overrides, and declassification require a richer model. [b00059-58d668ee4b] Quote: "We restrict the formulation to positive, monotone support; negation, overrides and declassification require a richer model."
- The dataset uses two distinct sources and exact claim identifiers. [b00072-d916f747d0] Quote: "In each case, we assume two distinct sources A and B"
- The attribution test receives source sets from dataset construction rather than inferring them. [b00116-521cb6e8e3] Quote: "It therefore does not test whether a system can obtain them."

## Main claims

- **The central failure mode is a mismatch between writer attribution and claim support: systems may record which call wrote an object without retaining which sources support each claim.**
  - Evidence: [b00016-3e829627f2] “they record which call wrote each object, not which sources provide the evidence for each claim”; [b00131-a4b1169493] “the stores keep attribution, which source wrote each object, but not support, which source sets suffice for each claim”
- **Graphiti’s revocation can leave revoked text in a shared summary because deletion does not regenerate surviving shared summaries.**
  - Evidence: [b00099-d413be7768] “After we delete A’s episode, the label entity and its edge disappear, and the shared summary still holds the assertion”; [b00100-b05d7e52c5] “it does not regenerate surviving shared summaries”
- **Mem0’s shared-claim loss depends on ingestion order because records are deleted using the writing call’s tag.**
  - Evidence: [b00102-01e11bdf82] “each record carries the tag of the call that wrote it, and deletion acts on that tag”; [b00105-797e71e91e] “deleting A loses the shared claim in 28 of 40 events when A was ingested first and in 0 of 40 events when A was ingested second”
- **The consolidated text does not reliably preserve the support class of claims, and repeated consolidation does not restore it.**
  - Evidence: [b00108-b81464497b] “From the one-round note, the judge recovered 11 of 192 claims”; [b00108-b81464497b] “From the three-round note, it recovered 12 and returned no determinate class for 104”; [b00108-b81464497b] “the judge never recovered the shared claim”
- **Complete support metadata is not sufficient when a single atomic record fuses claims requiring opposite revocation decisions.**
  - Evidence: [b00118-08693356bb] “one stored record can carry claims with opposite decisions”; [b00125-aa4e4f3324] “a record carrying claims with opposite decisions keeps the dropped claim”

## Results

- **Graphiti retained revoked exclusive identifiers in 15 of 20 eligible events after deleting A and 12 of 20 after deleting B, while losing no shared identifier in the reported screening.**
  - Context: This is identifier-level residue and over-redaction screening at Graphiti’s inspected level; the paper separately tests whether residue becomes an asserted leak.
  - Evidence: [b00082-7a39d1ca53] “Graphiti 40/80 15/20 12/20 0/20 0/20”; [b00086-6c193a38ce] “Graphiti keeps the revoked source’s exclusive identifier in 15 of 20 events after deleting A and 12 of 20 after deleting B, and it loses no shared identifier”
- **Mem0 retained the revoked exclusive identifier in 2 of 38 events after deleting A and in 0 of 38 after deleting B; it lost the shared identifier in 5 of 38 events when A was revoked and in 0 of 38 when B was revoked.**
  - Context: The loss is classified as over-redaction because the other source still states the shared claim.
  - Evidence: [b00082-7a39d1ca53] “Mem0 76/80 2/38 0/38 5/38 0/38”; [b00086-6c193a38ce] “Mem0 keeps the exclusive identifier in 2 of 38 events after deleting A and in none after deleting B, and it loses the shared identifier in 5 of 38 events when A is revoked”
- **Cognee showed neither residue nor shared-identifier loss at its retrieved level in the main screening.**
  - Context: This finding is bounded by the inspected retrieval level and does not establish correctness at unmeasured levels or external action.
  - Evidence: [b00086-6c193a38ce] “Cognee shows neither error at its retrieved level.”; [b00082-7a39d1ca53] “Cognee 78/80 0/39 0/39 0/39”
- **In the Graphiti reader study, the post-deletion store produced a confirmed leak in 45 of 140 questions and 14 of 35 cases under the rubric; the stricter pass confirmed 35 of 45 questions and 11 of 35 cases.**
  - Context: The study used the summary-serving route, and the strict count is less stable than the rubric count.
  - Evidence: [b00092-e0b1475e88] “we see a leak in 45 of 140 questions and 14 of 35 cases”; [b00092-e0b1475e88] “The strict pass confirms 35 of 45 questions and 11 of 35 cases”; [b00093-028bae5dd3] “Retained summary text therefore reaches the asserted level only when the retrieval route serves summaries.”
- **Given support maps fixed by construction, shared-claim loss fell from 28/78 to 0/78 in the extraction-enabled variant. In one event a revoked identifier survived because its record fused it with a shared identifier.**
  - Context: The support clauses were keyed by exact identifier to a map fixed by dataset construction, so this is a diagnosis of the loss mechanism rather than a demonstrated end-to-end support-inference repair.
  - Evidence: [b00121-ff08673ce5] “Extraction-enabled, 80 events exact identifier match 0/78 vs. 28/78 1/78 vs. 2/78 shared claim kept, fused record remains”; [b00122-6d27e2b56c] “Under the variant, the shared claim is kept in all 78 events.”; [b00123-c7dee15677] “In one further event, rl01 with B ingested first, a record fuses A’s label with the shared identifier.”

## Experimental evaluation

### Datasets

- Controlled corpus of 40 cases from ten realistic domains, with two sources per case and four claim classes: A-only, B-only, shared, and joint.
  - Evidence: [b00015-4be0bd8257] “we build a dataset of 40 cases from ten realistic domains, with two sources each”; [b00072-d916f747d0] “The case pairs the two sources with four claims embedded in them.”
- A recovery-check corpus contains 48 cases over six operational domains, with one-round and three-round consolidated notes.
  - Evidence: [b00107-b490952880] “We construct 48 cases over six operational domains”; [b00107-b490952880] “a single note of three to five sentences”; [b00107-b490952880] “We then run the same consolidation over the note itself twice more and call the result the three-round note.”

### Baselines

- For Graphiti’s reader study, the pre-deletion store is the baseline; B-only stores and the default edge-only route provide additional controls.
  - Evidence: [b00091-a91daacd12] “Per case, we build three stores: the store before revocation, the store after remove_episode, and a B-only store built from source B alone.”; [b00092-e0b1475e88] “The first row is the pre-deletion baseline, the second scores the post-deletion store”
- For Mem0’s attribution study, the tag-deletion baseline is compared with support-clause variants.
  - Evidence: [b00119-b2852966eb] “the Loss and Residue columns count events under the variant against the tag-deletion baseline”

### Metrics

- Residue: revoked content remains in memory despite keep(c,L)=0; leak: the reader asserts the revoked claim; over-redaction: a previously present supported claim disappears.
  - Evidence: [b00063-a704fd50e7] “We measure three errors: residue, leak and over-redaction.”; [b00063-a704fd50e7] “Over-retention is the violation of keep⁡(c,L)=0”; [b00063-a704fd50e7] “over-redaction is the violation of keep⁡(c,L)=1”
- Influence levels are stored, retrieved, asserted, and action, but action is not measured.
  - Evidence: [b00064-cf24bffe53] “We distinguish four influence levels: (1) stored, the content still remains in the memory state, (2) retrieved”; [b00064-cf24bffe53] “(4) action, the proposition influences an external action”; [b00064-cf24bffe53] “This level is not measured”

### Ablations

- The screening is repeated with 12 extractors, one run each, to examine extractor sensitivity.
  - Evidence: [b00087-64c8bbb829] “we repeat it with 12 extractors, one run each”; [b00197-cf7dca2888] “Table 9 repeats the identifier screening of Section 4.1.1 with 12 extractors.”
- Mem0’s order test reverses ingestion order while holding the remaining setup fixed.
  - Evidence: [b00103-179706afd6] “once per ingestion order, A before B and B before A, with everything else fixed”
- The Graphiti reader study compares summary-serving retrieval with an edge-only route and whole-store reader.
  - Evidence: [b00093-028bae5dd3] “Assertion is absent from every B-only store and under the default edge-only route”; [b00093-028bae5dd3] “It is present under the summary-serving route and under the whole-store reader”

### Negative results

- Cognee showed neither measured error at its retrieved level.
  - Evidence: [b00094-4fc597ab99] “Cognee merges neither summaries nor provenance and shows neither error at its retrieved level.”
- The recovery check found no shared-claim support-class recovery from either consolidated-note condition.
  - Evidence: [b00108-b81464497b] “In both note conditions, the judge never recovered the shared claim.”
- The native runs do not establish a joint-conclusion violation; joint-identifier residue alone is insufficient evidence.
  - Evidence: [b00113-c5681d5c45] “A joint-conclusion violation would require showing that a system establishes the conclusion from both sources, and the native runs do not provide that evidence.”


## Limitations

- The experiments simplify revocation to one revocation, two sources, planted identifiers, and a trusted operator; therefore transfer to larger and less structured settings is unresolved.
  - Evidence: [b00127-9e32933b2e] “one revocation, two sources, planted identifiers, and a trusted operator”; [b00128-9530205d94] “Realistic settings would add cases with three or more sources”
- The support-aware Mem0 test assumes source sets are available at write time and does not test their extraction for paraphrased or inferred claims.
  - Evidence: [b00116-521cb6e8e3] “with the source sets supplied by the dataset’s construction”; [b00128-9530205d94] “Obtaining them at write time for paraphrased or inferred claims is untested”
- The study does not measure storage overhead, pruning time, or action-level consequences.
  - Evidence: [b00128-9530205d94] “we measure neither the storage they need nor the pruning time”; [b00064-cf24bffe53] “This level is not measured”
- The reader study uses one annotator, one reader model, and a same-author retest; the strict labels remain unstable.
  - Evidence: [b00129-cfd0741b83] “The reader study uses one annotator, the same author, and one reader model.”; [b00179-72bacfec1e] “The rubric counts reproduce under relabeling, while the strict count remains unstable.”

## Reproducibility

**Status:** partial

Reproducibility is partial: the paper reports substantial procedural detail and an artifact location, but the supplied document does not establish that the full execution environment and raw artifacts are available. [b00071-8911606853] Quote: "The cases, their expected outcomes, a case template, the structural checks, and a scoring tool are available" [b00116-521cb6e8e3] Quote: "It therefore does not test whether a system can obtain them."

**Available artifacts**

- The paper states that the cases, expected outcomes, case template, structural checks, and scoring tool are available at the cited GitHub repository.
- The tested software versions and primary functions are listed for Graphiti, Mem0, and Cognee.
- The paper specifies models, retrieval routes, scoring rules, and several experimental controls.

**Missing pieces**

- The supplied blocks do not provide the repository contents, executable scripts, environment lockfiles, hardware details, raw per-case outputs, or complete configuration files.
- The support-aware attribution test relies on source sets fixed by dataset construction rather than a reproducible support-inference component.
- The reader study’s human labels and strict-rule judgments are not independently replicated by multiple annotators.

## AIDB assessment

- Novelty: The paper’s distinctive contribution is a two-sided, claim-level measurement of revocation errors on shipped memory systems, combining over-retention and over-redaction under a fixed retention policy. The supplied text positions this as absent from the reviewed prior work. [b00037-c48403c56f] Quote: "none of them measures both error directions under a fixed retention policy on shipped stores."
- Usefulness: High for agent-memory evaluation and system design. The work supplies operational error definitions, controlled source-support cases, diagnostic tests, and a concrete warning that writer attribution is not equivalent to claim support. Its practical repair implication is conditional: support sets must be available at write time and records must be granular enough for opposing decisions.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons and code-level diagnosis are compelling within the tested scope, but generality is constrained by exact identifiers, two-source cases, one revocation, limited reader-study replication, and fixture-defined support metadata. The key engineering result is promising but is explicitly described as a diagnosis rather than a complete repair. [b00125-aa4e4f3324] Quote: "The test is a diagnosis, not a repair"

## Uncertainties

- **Whether the observed error rates and asymmetries persist with three or more sources and overlapping sufficient support sets is unknown.** — The proposed support model is intended for multi-source consolidation, but the experiments use two sources per case.
  - Evidence: [b00128-9530205d94] “Realistic settings would add cases with three or more sources, whose claims have overlapping sufficient sets”
- **Whether an automated system can accurately infer sufficient support sets for paraphrased or inferred claims is unknown.** — The reported Mem0 fix uses support metadata supplied by the dataset rather than learned or extracted from ordinary inputs.
  - Evidence: [b00116-521cb6e8e3] “with the source sets supplied by the dataset’s construction”; [b00128-9530205d94] “Obtaining them at write time for paraphrased or inferred claims is untested”
- **The stability of strict Graphiti leak counts is uncertain.** — A human retest reproduced the rubric count but changed the strict case count.
  - Evidence: [b00179-72bacfec1e] “The retest reproduces the rubric’s 14 leaking cases and yields a strict count of 14 of 35 cases, against 11 in the first pass.”

## Open questions

- Can support sets be inferred accurately at write time for paraphrased, merged, or model-generated claims?
- What storage, latency, and pruning costs arise from per-claim sufficient-support metadata?
- How do revocation errors change with three or more sources, repeated revocation and re-grant, and claims with overlapping alternative and joint support?
- Do the observed stored, retrieved, and asserted errors translate into incorrect external actions under a realistic agent harness?
- Can claim-granular carriers or record splitting prevent fused records from retaining claims with opposite revocation decisions?

## Proposed AIDB experiments

- **Hypothesis:** Automated support extraction with explicit claim-level source labels can preserve revocation correctness for paraphrased and inferred claims, but extraction errors will create measurable residue or over-redaction.
  - Baseline: Native Mem0 tag-based deletion and the fixture-assisted clause baseline, evaluated on the existing two-source corpus augmented with paraphrased claims.
  - Primary metric: Per-claim revocation error rate, separately reporting residue, leak, and over-redaction.
  - Stop condition: Stop if the support-aware system does not reduce total claim-level error relative to native deletion, or if support extraction fails to achieve a predefined held-out exact-support accuracy threshold.
- **Hypothesis:** Increasing the number of sources and allowing overlapping sufficient support sets will expose failure modes not visible in two-source cases, especially when multiple alternative and joint justifications coexist.
  - Baseline: The paper’s two-source A-only, B-only, shared, and joint construction with the same retention predicate and native deletion operations.
  - Primary metric: Residue and over-redaction rates per claim across source counts and support-structure types.
  - Stop condition: Stop after each source-count and support-structure cell has a prespecified number of eligible cases, or stop early if ingestion eligibility falls below a predefined minimum.
- **Hypothesis:** Splitting fused records at claim-decision boundaries will eliminate the residual revoked claim observed when support-aware pruning retains a record containing an independently supported claim.
  - Baseline: The extraction-enabled Mem0 attribution variant that stores clause sets but permits fused records.
  - Primary metric: Post-revocation residue and over-redaction per claim, with record count and pruning latency as secondary metrics.
  - Stop condition: Stop if claim-granular splitting fails to reduce fused-record residue versus the clause-only baseline, or if storage and latency exceed predefined deployment budgets.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:42.229232+00:00`
- Document SHA-256: `8477098c2842887f49b5b14583e7ddfbc693403eaec7d23b84eb4d59e041910a`
- Metadata SHA-256: `4199de30ef3a0cf609ba14d69582ea73045c2c59e777bfac923ecc0446d3f622`
- Blocks: 197
- Deterministic repair attempts: 0
