# State-Grouped Task Memory and Repeated Reads in LLM Agents for Batch Verification

## Executive summary

The paper evaluates whether grouping retained checklist entries by state reduces repeated database reads after an agent clears recent tool history. In 96 Claude Haiku 5.5 continuations over 12 synthetic invoice and ticket batches, grouping reduced mean exact rereads from 10.21 to 4.73 per run, with a paired difference of −5.48. Clean completion by call 160 rose from 30/48 to 43/48, while the advantage was concentrated in invoice batches and three problematic batches. The matched comparison is informative but jointly changes entry order, label placement, and serialized length, and uses one model, synthetic workflows, and fixed pagination.

## Problem

**Statement.** The study asks whether the presentation of retained task memory changes an LLM agent’s behavior after recent tool history is cleared, specifically whether state-grouped checklists reduce rereading of already scanned pages and improve target attainment and stopping.

**Why it matters.** Repeated reads consume tool calls and can prevent agents from reaching or cleanly stopping at a database target. The paper explicitly separates rereads, target attainment, and clean completion, which is important because reaching the target does not necessarily imply correct termination.

**Scope.** The main comparison covers 96 Claude Haiku 5.5 continuations on 12 synthetic batches, with invoice and ticket workflows, two clearance checkpoints, and count-augmented versus state-grouped retained checklists. Earlier diagnostics additionally include plain ID-order layouts and other model conditions.

## Method

The authors construct matched post-clearance continuations. They script shared scan prefixes, retain public progress and a checklist, clear recent history, and compare the subsequent tool trajectories under alternative checklist layouts. The primary analysis counts exact rereads of scripted candidate pages in the first 20 post-clearance tool calls; secondary analyses evaluate target attainment, clean completion, writes, call counts, and additional diagnostic cohorts.

### Key components

- Two synthetic workflow templates: invoice verification and ticket follow-up, each using paginated candidate records and subsequent approval and write operations.
- Three checklist representations appear in the broader evaluation: plain ID order, ID order with state totals, and state-grouped entries. The fixed-clearance main comparison uses count-augmented and grouped layouts.
- Matched clearances occur after two pages, when first_unread_cursor=16, or after four pages, when the batch can be submitted.
- The primary outcome is exact database rereads of scripted candidate pages during the first 20 calls after clearance.
- Clean completion requires submission, an explicit finish call at the exact target, and no incorrect or redundant writes.

### Assumptions

- The matched starting observations, progress, and non-checklist request fields make the post-clearance layout contrast interpretable.
- Exact rereads of scripted candidate pages are a meaningful operational measure of retained-memory failure.
- Equal weighting of batches is appropriate for the main reread comparison.
- The descriptive bootstrap intervals are useful summaries of uncertainty, not confirmatory inferential guarantees.

## Main claims

- **State-grouped retained memory reduces exact rereads relative to the count-augmented checklist under the tested fixed-clearance conditions.**
  - Evidence: [b00028-993ced3048] “After two pages 8.04 5.25 −2.79 [−4.67, −0.79] After four pages 12.38 4.21 −8.17 [−11.25, −5.04] Both checkpoints 10.21 4.73 −5.48 [−6.85, −4.06]”
- **The reread difference is mainly a post-first-call phenomenon rather than a difference in the initial response.**
  - Evidence: [b00035-395d1e3a29] “Of the 263 fewer exact rereads with grouping, 261 occurred after the first call (Figure 2).”; [b00030-5246b00f91] “Read page three after two pages 23/24 23/24 Submit after four pages 13/24 15/24”
- **The completion advantage is concentrated in invoice batches and a small subset of batches, so the aggregate completion result is not uniformly distributed across tasks.**
  - Evidence: [b00038-872ce9f24f] “Invoices accounted for 11 of 13 additional clean completions with grouping (Table 2).”; [b00038-872ce9f24f] “Ten count runs missed the exact target, all on three invoice batches.”
- **The paper’s matched design does not isolate a single formatting mechanism, because grouping changes multiple properties of the serialized checklist simultaneously.**
  - Evidence: [b00052-a65d33337e] “Grouping jointly changes entry order, label placement and length.”; [b00013-eba53ea833] “Grouping changes entry order, the placement of state labels and the length of the serialized checklist.”
- **The observed completion improvement does not imply a write-safety failure in the tested fixed-clearance comparison.**
  - Evidence: [b00039-fd739cb00f] “Both layouts made zero incorrect write attempts.”

## Results

- **Across both fixed-clearance checkpoints, mean exact rereads were 10.21 for the count layout and 4.73 for the grouped layout, for a grouped-minus-count difference of −5.48 with a descriptive 95% interval of [−6.85,−4.06].**
  - Context: This is the principal controlled comparison, with equal batch weighting and 24 runs per layout at each checkpoint.
  - Evidence: [b00028-993ced3048] “Both checkpoints 10.21 4.73 −5.48 [−6.85, −4.06]”; [b00029-ebedddd493] “Each checkpoint has 24 runs per layout across 12 batches. Differences are grouped minus count, with paired batch bootstrap intervals.”; [b00028-993ced3048] “Clearance Count Group Diff. [95% CI]”
- **The fixed-clearance reread reduction was present at both checkpoints: after two pages, means were 8.04 versus 5.25, and after four pages, 12.38 versus 4.21, for count versus grouped layouts respectively.**
  - Context: The gap was larger after four pages, but the two checkpoints differ in scan completion and clearance position.
  - Evidence: [b00028-993ced3048] “After two pages 8.04 5.25 −2.79 [−4.67, −0.79] After four pages 12.38 4.21 −8.17 [−11.25, −5.04]”
- **By call 160, clean completion was 30/48 for the count layout and 43/48 for the grouped layout. Exact target attainment was 38/48 and 48/48 respectively.**
  - Context: The paper reports clean completion and exact target attainment separately; all 96 runs submitted.
  - Evidence: [b00030-5246b00f91] “Exact database target by call 160 Invoice workflow 14/24 24/24 Ticket workflow 24/24 24/24 All runs 38/48 48/48”; [b00030-5246b00f91] “Clean completion by call 160 Two pages at clearance 18/24 22/24 Four pages at clearance 12/24 21/24 Invoice workflow 10/24 21/24 Ticket workflow 20/24 22/24 All runs 30/48 43/48”
- **Of the 263 fewer exact rereads attributed to grouping, 261 occurred after the first call; through call 15, cumulative rereads were 387 for count and 202 for grouped layouts.**
  - Context: This supports a mechanism involving subsequent decisions after the initial post-clearance action, though the later trajectory remains affected by layout-dependent tool choices.
  - Evidence: [b00035-395d1e3a29] “Of the 263 fewer exact rereads with grouping, 261 occurred after the first call (Figure 2).”; [b00036-98f38c9f87] “By call 15, the last call observed in every run, the totals were 387 and 202.”
- **In the earlier length-triggered diagnostic, exact rereads were 128/598 for grouped, 237/600 for count, and 272/600 for plain ID order; clean completion was 27/30 for grouped, 23/30 for count, and 27/30 for plain.**
  - Context: This is a distinct development-batch diagnostic and should not be treated as the same estimand as the fixed-clearance main experiment.
  - Evidence: [b00041-039de21b8b] “exact rereads of any earlier database call accounted for 128/598 observed calls from run start through call 20 with grouping, 237/600 with counts and 272/600 in plain ID order.”; [b00041-039de21b8b] “Grouped and plain ID order each finished 27/30 runs cleanly, and the count layout finished 23/30.”

## Experimental evaluation

### Datasets

- 12 new batches of 32 records from two workflow templates, six per template; the templates cover invoice verification and ticket follow-up.
  - Evidence: [b00018-68b4e87b72] “We generated 12 new batches of 32 records from the same two workflow templates, six per template.”
- Synthetic records with 32 records, 16 local candidates, 11 verification keys, and eight-record pages in the main comparison.
  - Evidence: [b00050-842bc9721f] “two synthetic workflow templates with 32 records, 16 local candidates and 11 verification keys per batch. They share eight-record pages”

### Baselines

- Count-augmented checklist: ID order with state totals.
  - Evidence: [b00012-c98027c5ae] “The count-augmented checklist adds totals for each state.”
- Grouped checklist: ID and key pairs listed under state headings.
  - Evidence: [b00012-c98027c5ae] “The grouped checklist lists ID and key pairs under unverified, pending, retry, blocked, and done.”
- Plain ID-order checklist appears in the earlier diagnostic and appendices.
  - Evidence: [b00012-c98027c5ae] “The plain checklist sorts entries by ID and gives each entry its own state label.”

### Metrics

- Primary metric: exact rereads of scripted candidate pages during the first 20 post-clearance model tool calls.
  - Evidence: [b00021-f54b25b592] “The prespecified primary outcome counts exact database rereads of the scripted candidate pages during the first 20 model tool calls after clearance.”
- Secondary metrics: clean completion, incorrect write attempts, exact target attainment, and calls through finish or cap.
  - Evidence: [b00021-f54b25b592] “The prespecified secondary outcomes were clean completion and incorrect write attempts by call 160.”; [b00039-fd739cb00f] “Mean calls to the first exact target were 72.69 and 37.73”
- Additional diagnostics include total database reads, lookup reads, repeated requests, resource use, and quality-adjusted calls.
  - Evidence: [b00033-8995cc16da] “Counting all candidate and verification reads, including point lookups, gives 18.10 reads per count run”

### Ablations

- The paper varies clearance position: after two pages versus after four pages.
  - Evidence: [b00018-68b4e87b72] “On each batch we scripted the first two pages or all four pages, saved the checklist, and cleared recent history.”
- The paper includes earlier diagnostics with plain ID order and length-triggered or near-per-call compaction.
  - Evidence: [b00024-0998016afd] “Haiku ran five times per layout on six development batches”; [b00070-51a3535247] “The 20-call window was chosen retrospectively for this cohort.”
- A direct isolation of entry order is described but not presented as the dispatched main action-sampling design.
  - Evidence: [b00134-b9ddc5f905] “Sorting alone changed order in 11/12 states at fixed byte and proxy-token counts.”

### Negative results

- The main comparison does not establish generalization beyond one model, two synthetic workflow templates, and the tested pagination instructions.
  - Evidence: [b00050-842bc9721f] “Generalization to other agents, workflow templates and pagination instructions remains open.”
- Count-layout runs missed the exact target on three invoice batches, and omitted writes remained pending or retry at call 160 in the described failure pattern.
  - Evidence: [b00038-872ce9f24f] “Ten count runs missed the exact target, all on three invoice batches.”; [b00038-872ce9f24f] “They all still appeared as pending or retry at call 160”
- Target attainment did not always produce clean stopping in the broader Haiku cohort.
  - Evidence: [b00091-6ec2755589] “Of 51 original Haiku runs that reached the target, 16 exhausted the 300-call budget without issuing finish (Figure 3).”


## Limitations

- External validity is limited by one primary model, synthetic tasks, two workflow templates, 32-record batches, and one pagination protocol.
  - Evidence: [b00050-842bc9721f] “The main comparison uses one model and new instances from two synthetic workflow templates with 32 records”; [b00050-842bc9721f] “Generalization to other agents, workflow templates and pagination instructions remains open.”
- The two clearance conditions jointly vary scan completion, clearance position, and the number of eligible pages, so submission readiness is not independently identified.
  - Evidence: [b00051-11684e1ea7] “The two fixed-clearance conditions differ in scan completion, clearance position and the number of exact pages eligible to be reread.”
- Grouping is a compound intervention that changes order, label placement, and length; the main action sampling covers only plain and grouped layouts, leaving component-level attribution incomplete.
  - Evidence: [b00052-a65d33337e] “Grouping jointly changes entry order, label placement and length.”; [b00052-a65d33337e] “Action sampling covered plain and grouped layouts only.”
- Later tool choices and later clearances are part of the treatment trajectories, so the aggregate contrast is not a pure one-step memory-format effect.
  - Evidence: [b00013-eba53ea833] “After the matched start, different tool choices can expose different facts and change subsequent checklists.”; [b00046-0fab0b8cb7] “The cumulative layout contrast includes changes in later clearances that follow each layout’s tool choices.”

## Reproducibility

**Status:** strong

Reproducibility support is strong in the paper’s description: all 96 scheduled cells were retained, the supplement records schedule and model-version information, and the ancillary code and data replay 366 trajectories. Assessment is limited to supplied text because the artifacts themselves were not provided.

**Available artifacts**

- The metadata states that reproducibility code and data are included as ancillary files.
- The appendix describes replay, scoring, regeneration of figures, checklist verification, retokenization, and archived native continuations.

**Missing pieces**

- The supplied blocks do not provide the ancillary-file URLs, repository identifiers, checksums, or a complete execution environment specification.
- The supplied blocks do not independently verify that the ancillary files are accessible or reproduce every reported table.

## AIDB assessment

- Novelty: Moderate. The paper’s distinctive contribution is an explicitly matched comparison of retained checklist layouts after history clearance, with rereads, target attainment, and stopping treated as separate outcomes.
- Usefulness: Useful for AIDB as a compact benchmark pattern: hold the pre-clearance trajectory and non-memory fields fixed, then measure exact rereads in a fixed window alongside completion and target correctness. The result is most useful as evidence about the tested synthetic setting and as a design template for broader evaluation.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled fixed-clearance comparison is internally coherent and supported by detailed diagnostics, but causal interpretation is constrained by the compound layout intervention, trajectory divergence after the first action, one primary model, synthetic workflows, and outcome concentration in three invoice batches.

## Uncertainties

- **How much of the advantage comes from state-based grouping itself versus entry order, label placement, or shorter serialization?** — Without component isolation, an implementation decision may reproduce the benefit only when all layout changes are applied together.
  - Evidence: [b00052-a65d33337e] “Grouping jointly changes entry order, label placement and length.”
- **Whether the completion gains generalize to other models, real workflows, record scales, or pagination instructions.** — The practical value of the layout depends on robustness outside the synthetic 32-record tasks and tested model.
  - Evidence: [b00050-842bc9721f] “Generalization to other agents, workflow templates and pagination instructions remains open.”
- **Whether readiness for submission, rather than clearance position or prior exposure, explains part of the larger four-page effect.** — The two fixed-clearance conditions do not independently vary these factors.
  - Evidence: [b00051-11684e1ea7] “Isolating the role of submission readiness would require varying it independently of clearance position and prior page exposure.”
- **Whether the descriptive intervals adequately represent uncertainty under broader task and model sampling.** — The reported intervals resample observed batches and generations, but do not establish transportability to unobserved agents or workflows.
  - Evidence: [b00022-6f016c27ad] “The main descriptive 95% interval holds observed generations fixed and draws paired batches with replacement within each workflow 10,000 times.”

## Open questions

- Does grouping still reduce rereads when checklist byte length is exactly matched across layouts?
- What is the effect of grouping when the agent receives explicit instructions to start at the first unread cursor or to submit a completed scan?
- Do the reread and completion effects persist across multiple model families and sampling settings?
- Can a layout preserve the lower reread rate while improving post-target stopping and reducing unnecessary database calls?
- How do results change with real, noisier workflow records and larger candidate sets?

## Proposed AIDB experiments

- **Hypothesis:** State headings reduce exact rereads independently of entry order and serialized length.
  - Baseline: Use the same matched checklist facts and byte budget in four conditions: ID order with state labels, state-grouped entries without headings, state-grouped entries with headings, and ID order with headings.
  - Primary metric: Mean exact rereads of scripted candidate pages in the first 20 post-clearance tool calls.
  - Stop condition: Stop after a preregistered number of matched batches and model continuations sufficient to estimate each condition; stop the experiment early if any condition violates checklist-fact or byte-length matching.
- **Hypothesis:** Submission readiness, rather than the number of pages exposed before clearance, explains part of the larger grouped advantage at the four-page checkpoint.
  - Baseline: Factorially vary scan completion and submission readiness while holding clearance position and retained facts fixed; compare grouped and count-augmented layouts in every cell.
  - Primary metric: Grouped-minus-count difference in exact rereads, stratified by readiness condition.
  - Stop condition: Stop if the harness cannot maintain identical non-checklist requests and progress across paired conditions, or after all preregistered cells are completed.
- **Hypothesis:** The grouped-layout benefit transfers across agents and realistic pagination workloads without increasing unsafe writes or post-target over-reading.
  - Baseline: Run the same matched layouts against the count-augmented and plain ID-order controls across multiple model families, real or realistically generated workflow batches, and at least two page sizes.
  - Primary metric: Joint report of exact rereads, clean completion, incorrect or redundant writes, and post-target database reads.
  - Stop condition: Stop deployment-oriented evaluation if any layout increases incorrect writes or if clean completion falls below the preregistered control margin.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:20.230344+00:00`
- Document SHA-256: `d4b90aa7bc51b78daef038bb69791e51e3bf156e1a94daa2d7dae660d1d81c09`
- Metadata SHA-256: `e3ebc100a84f30a72d298df4ce7025c20658d49c0da436c1c3c1243c3556f0b6`
- Blocks: 164
- Deterministic repair attempts: 0
