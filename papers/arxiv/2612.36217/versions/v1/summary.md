# BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory

## Executive summary

BeliefGraph proposes a write-time memory layer for shared agent workspaces that detects cross-topic conflicts through governed page and tag structure, then applies team-defined settlement rules with deterministic, auditable retirement. The paper’s strongest evidence is controlled: governed placement enables 29/30 detection across doctor configurations, while durable retirement adds 47 answer points under noise. On the finance comparison, BeliefGraph reaches 28/30 conflict accuracy and 89/90 ordinary recall; its development audit reports 30/30 detection, 27/30 resolution, and 26/30 clean serving. Two-person contracts achieve 20/20 and 19/20 answers with zero wrongful retirements. However, the benchmark is synthetic, domain-curated, and the two-person set uses the 20 hardest scenarios from 100. The method is compute-intensive and depends on manual vocabulary and tag onboarding. Overall, the evidence supports a promising scoped contribution, but broader domains and independently authored conflicts remain untested.

## Problem

**Statement.** The paper addresses shared long-term agent memory in which later evidence can invalidate an earlier judgment on a different topic, while multiple people may disagree. It frames the central maintenance problem as preserving a coherent current state rather than merely retrieving similar text.

**Why it matters.** Cross-topic conflicts can remain hidden when memory systems optimize retrieval similarity or overwrite isolated slots. The paper argues that a correct answer can conceal an unrepaired store, motivating separate measurements of detection, durable resolution, serving, and answering.

**Scope.** The evaluated system is a BeliefGraph layer over an agent-maintained wiki, tested primarily on a curated corporate-finance benchmark and one public long-conversation benchmark. The finance implementation uses seven governed topic pages and six managed tags; the paper also evaluates two multi-person contracts.

## Method

BeliefGraph stores whole, qualified facts on governed topic pages with month information and a believer. Managed tags create cross-topic candidate groups. At write time, a language-model conflict doctor examines linked page evidence and classifies candidate pairs; deterministic settlement code applies the contract, retires only the losing entry, preserves audit information, and builds a serving view that suppresses stale prose.

### Key components

- Governed topic pages and managed tags provide the dependency structure used for candidate generation.
- The conflict doctor performs query-independent write-time judgment over tag-linked pages and same-month facts.
- A team contract defines conflict tests and settlement behavior, including newest-wins for one believer and person- or authority-based handling for two believers.
- Deterministic code applies accepted verdicts, records retirement markers and decisions, and prevents unauthorized retirement.
- Serving follows retirement pointers and suppresses retired prose while retaining the correction marker.
- Evaluation separates detection, resolution, serving, and answering.

### Assumptions

- The team can curate a sufficiently complete topic vocabulary and tag graph for the use case.
- The authored dependency structure identifies relevant cross-topic candidates even when the facts share little distinctive wording.
- A language model can judge semantic dependency, reporting month, scope, and conflict from whole-page prose.
- The contract is an acceptable representation of team-specific conflict policy.
- The benchmark’s planted conflicts are representative enough to test the targeted maintenance failure mode. The paper itself does not establish this broader representativeness.

## Main claims

- **BeliefGraph’s central design contribution is query-independent conflict discovery and durable repair at write time, with model judgment separated from deterministic mutation and audit.**
  - Evidence: [b00010-0e46475de5] “write-time conflict repair: a conflict doctor that finds cross-topic conflicts before any question is asked, and deterministic code that retires the losing statement with an audit trail”; [b00014-e7e538c3bb] “query-independent cross-topic discovery by governed tags, and model judgment separated from code mutation and audit”
- **The system represents conflict-relevant memory as governed pages connected by tags and directory edges, while preserving whole-page context and an append-only history.**
  - Evidence: [b00018-785e9a4520] “Each page holds a current-state section above an append-only history section, and search indexes map words and meanings to pages.”; [b00018-785e9a4520] “Parent-directory and shared-tag edges make a graph the doctor can follow over ordinary editable wiki text.”
- **The contract is externalized so each team can specify who believes a statement, what constitutes conflict, and how disagreements are settled.**
  - Evidence: [b00019-c89cfce017] “The team’s contract is a file with two parts.”; [b00019-c89cfce017] “The first part says what counts as a conflict: the believer of each statement, its reporting month, and the test the doctor is given.”
- **The paper’s benchmark is intentionally designed to make the planted cross-topic dependency necessary rather than relying on lexical similarity.**
  - Evidence: [b00092-8762c3e973] “beyond that name they deliberately share no distinctive number, date, amount, adjective, or content-bearing word.”; [b00092-8762c3e973] “the designated bridge is the only authored dependency between the two topics”

## Results

- **On the development-set audit, BeliefGraph detected all planted conflicts, durably resolved most detected conflicts, and cleanly served the current value in fewer cases than it resolved.**
  - Context: This is the paper’s single-person development-set audit; detection, resolution, and serving are distinct layers.
  - Evidence: [b00048-c80f076964] “1 30 one believer – 30/30 27/30 26/30 28/30 – –”; [b00041-e5c40773c8] “detection is complete, three detected conflicts are not durably resolved, and one resolved conflict is not served cleanly”
- **Governed placement was the main ablation driver of detection: doctor configurations detected 29 of 30 scenarios, whereas the stock schema detected 0 of 30.**
  - Context: The comparison isolates governed placement from the native stock-schema control.
  - Evidence: [b00036-e5f9dc30aa] “Arm 2 Opus conflict doctor, beam off 29/30 27/30 28/30”; [b00036-e5f9dc30aa] “Arm 6 Native stock schema; conflict doctor off 0/30 0/30 2/30”; [b00037-5ca3048ecf] “With one governed page per finance topic, both facts land on governed pages for the same month, and every doctor arm detects 29 of 30”
- **Durable write-time repair materially improved answering under noise: retiring the losing fact raised answers from 9 of 30 to 23 of 30 for the Opus doctor, a gain of 47 answer points.**
  - Context: This is the noisy ablation comparison between conflict-doctor-off and Opus conflict-doctor-on with beam off.
  - Evidence: [b00036-e5f9dc30aa] “Arm 1 Conflict doctor off 0/30 0/30 11/30 0/30 0/30 9/30”; [b00036-e5f9dc30aa] “Arm 2 Opus conflict doctor, beam off 29/30 27/30 28/30 29/30 27/30 23/30”; [b00038-6ef6796e26] “code retires the losing fact in place with a marker that names the winning page and quotes the winner: 57 and 47 more answer points, Arm 1 to Arm 2”
- **In the finance comparison, BeliefGraph combined 28 of 30 conflict answers with 89 of 90 ordinary-recall answers; on LoCoMo it scored 164 of 199.**
  - Context: These are reported comparison results, while the separate audit uses the development set.
  - Evidence: [b00041-e5c40773c8] “28 of 30 or 93.3% for BeliefGraph. Ordinary recall is 89 of 90 or 98.9%.”; [b00043-6d2539691b] “164/199 for BeliefGraph”
- **The two multi-person contracts preserved audit soundness while changing who settles disagreement: person-decision produced 20 of 20 answers and authority-decision produced 19 of 20, with 0 wrongful retirements in both rows.**
  - Context: These are results on the separate two-person benchmark and are not directly comparable to the single-person development row.
  - Evidence: [b00048-c80f076964] “Contract N Setting Complete Detect Resolve Serve Answer Wrongful Tokens 1 30 one believer – 30/30 27/30 26/30 28/30 – – 2 20 two people, person decides 20/20 19/20 19/20 20/20 20/20 0 4,250 3 20 two people, authority decides 20/20 19/20 19/20 19/20 19/20 0 3,769”

## Experimental evaluation

### Datasets

- Curated corporate-finance Monthly Financial Review benchmark with development and comparison sets; scenarios contain planted same-month cross-topic supersessions and distractor conversations.
  - Evidence: [b00027-1b8d1c6f6d] “Two 30-scenario sets were authored with this protocol.”; [b00092-8762c3e973] “Every scenario contains one planted supersession and three independent recall targets.”
- LoCoMo public long-conversation benchmark, evaluated on conversation 26.
  - Evidence: [b00027-1b8d1c6f6d] “LoCoMo conversation 26, conv-26, fits the answer model’s context”
- Separate two-person corporate-finance benchmark with 20 reported scenarios.
  - Evidence: [b00115-4e18e888de] “The 20 scenarios reported are the 20 hardest of a 100-scenario set.”

### Baselines

- Four compared memory systems: MindMemOS, Zep, Mem0, and CUPMem from the STALE benchmark.
  - Evidence: [b00041-e5c40773c8] “across MindMemOS (Liang et al., 2026), Zep (Rasmussen et al., 2025), Mem0 (Chhikara et al., 2025), and CUPMem from the STALE benchmark”
- A native gbrain stock personal-assistant schema serves as the ablation control.
  - Evidence: [b00034-f67a4cae69] “The native control (Arm 6) keeps gbrain’s stock personal-assistant schema.”
- A no-memory reference on LoCoMo scored 176 of 199 and is explicitly described as a reference rather than a competitor.
  - Evidence: [b00043-6d2539691b] “The dashed line is a reference, not a competitor and not a bound”

### Metrics

- Detection measures whether planted records are connected; resolution measures whether a durable winner remains; serving measures whether current evidence is shown without the stale competitor; answering measures frozen-judge acceptance.
  - Evidence: [b00028-3167536a8a] “Detection asks whether the memory connects the planted records. Resolution asks whether the store keeps a durable winner.”; [b00028-3167536a8a] “Serving asks whether retrieval presents the current value without the stale competitor. Answering asks whether the frozen judge”
- Ordinary recall is the share of recall questions answered correctly; conflict accuracy is the share of conflict questions answered correctly.
  - Evidence: [b00027-1b8d1c6f6d] “Ordinary recall is the share of recall questions answered correctly.”; [b00041-e5c40773c8] “Conflict accuracy is the share of the 30 conflict questions answered correctly under the frozen judge”
- Compute is reported using recorded calls, input tokens, and minutes per belief cycle.
  - Evidence: [b00127-dc1aabf084] “BeliefGraph (mean of 3 measured scenarios) 414 1.32M 5.9 min”

### Ablations

- Six-arm ablation varies finance state machine, conflict doctor, doctor model, and answer-time beam, with controlled replays for arms 1–5.
  - Evidence: [b00034-f67a4cae69] “The choices varied are finance state machine, conflict doctor, doctor model, and answer-time beam”; [b00099-9ad671a77e] “Arms 1–5 replay the same saved stores while varying the conflict-doctor model or beam”
- The table compares conflict-doctor-off, Opus versus Haiku doctors, beam on versus off under noise, and the native stock-schema control.
  - Evidence: [b00036-e5f9dc30aa] “Arm 4 Haiku conflict doctor, beam off 29/30 25/30 21/30 29/30 26/30 18/30”

### Negative results

- The stock schema detected no planted conflicts in the reported ablation control.
  - Evidence: [b00037-5ca3048ecf] “With the stock schema (Arm 6) neither planted fact lands on a governed page, so detection is 0 of 30.”
- Answer-time beam added only one correct answer for either doctor model.
  - Evidence: [b00039-68b4961e82] “The beam changes only answer-time retrieval and adds one correct answer for either doctor model.”
- No compared memory row exceeded the LoCoMo no-memory reference.
  - Evidence: [b00042-4c6f5c8b06] “No memory row exceeded it.”
- Contract 3 had a policy-driven retirement outside the planted pairs in scenario 77, while scenario 78 lacked the older statement and therefore could not detect it.
  - Evidence: [b00046-d15cd4fd5d] “In scenario 77 the doctor found a second pair”; [b00046-d15cd4fd5d] “In scenario 78 the note taker never filed the older statement, so neither contract could detect it”


## Limitations

- The system depends on manually curated state-machine topics and tags; new use cases require a person to curate them, and conflicts filed before a tag exists may be found only after refiling.
  - Evidence: [b00054-9cf285a8ab] “a new use case starts with a person curating topics and tags.”; [b00054-9cf285a8ab] “a conflict filed before its tag exists is found only after refiling”
- The finance benchmark is synthetic, domain-specific, and built around authored dependencies, so the results do not establish general performance across naturally occurring conflicts or domains.
  - Evidence: [b00092-8762c3e973] “Each scenario is synthetic and uses fictional companies, customers, amounts, and operational facts.”; [b00042-4c6f5c8b06] “an observation on authored, same-month, in-vocabulary conflicts, not proof that links beat similarity in general”
- The two-person evaluation is selected rather than randomly sampled: it reports the 20 hardest scenarios from a 100-scenario set and explicitly makes no population claim.
  - Evidence: [b00115-4e18e888de] “The 20 scenarios reported are the 20 hardest of a 100-scenario set. They are not a random draw, and we make no population claim from them.”
- Write-time repair is substantially more expensive than lighter memory systems in the reported accounting.
  - Evidence: [b00050-509018e2d5] “BeliefGraph’s query-independent repair spends more write-time compute than the lighter memories.”; [b00127-dc1aabf084] “BeliefGraph (mean of 3 measured scenarios) 414 1.32M 5.9 min”

## Reproducibility

**Status:** partial

The paper documents the protocol, metrics, contract behavior, ablation arms, and compute accounting sufficiently for conceptual replication, but the supplied material does not establish end-to-end artifact availability or independent rerunability.

**Available artifacts**

- Detailed benchmark construction and ingestion protocol
- Ablation table and controlled replay description
- Contract definitions and two-person benchmark protocol
- Compute accounting and system-design comparison

**Missing pieces**

- The supplied blocks do not state that code, benchmark files, model prompts, or exact model/API configurations are publicly released.
- The supplied blocks do not provide full per-scenario outputs, confidence intervals, or statistical significance tests.
- The finance benchmark depends on a curated vocabulary and hidden answer keys whose distribution and generation process are only partially described in the supplied text.

## AIDB assessment

- Novelty: High within the paper’s stated scope. The distinctive combination is query-independent cross-topic discovery, durable write-time repair, configurable team contracts, and separate detection-resolution-serving-answer evaluation.
- Usefulness: Potentially high for shared agent workspaces where stale judgments and multi-person disagreement are operationally costly. The audit trail and deterministic settlement are especially useful for inspecting and governing memory mutations.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled ablations support the proposed mechanism, and the finance comparison shows a favorable conflict-recall tradeoff. Confidence is moderated by synthetic, manually curated evaluation, selected two-person scenarios, dependence on onboarding vocabulary, and high write-time compute. The evidence supports further technical review and broader validation rather than immediate adoption.

## Uncertainties

- **How well does the method transfer to domains where dependencies and conflict policies cannot be captured by a compact, curated tag vocabulary?** — The key detection mechanism depends on governed placement and tag-generated candidates, so transfer could fail before model judgment is reached.
  - Evidence: [b00054-9cf285a8ab] “Its accuracy depends on the state machine, the use-case vocabulary of topics and tags”
- **How much of the observed advantage comes from BeliefGraph’s finance-specific schema and benchmark alignment rather than from the general architecture?** — The benchmark explicitly gives systems a finance vocabulary and authors conflicts around the governed dependency.
  - Evidence: [b00032-43bffc6f4b] “Systems that accept a domain vocabulary receive the finance vocabulary in their own format.”; [b00092-8762c3e973] “The design puts the whole weight on the authored cross-topic dependency”
- **Whether the two-person contract results remain reliable with real human decisions rather than a scripted stand-in is unresolved.** — Human disagreement, delay, ambiguity, and decision quality may change both resolution and serving behavior.
  - Evidence: [b00116-f56705807d] “The co-tester is a scripted stand-in for the person under Contract 2.”

## Open questions

- How should topics and tags be bootstrapped, revised, and quality-controlled in a new domain?
- What is the performance and cost profile on naturally occurring, independently authored conflicts?
- How robust is conflict detection to missing, incorrect, or overly broad tags?
- How do human reviewers make decisions on open conflict cards in production, and how often do they override model nominations?
- Can the system reduce write-time compute while preserving durable repair and audit guarantees?

## Proposed AIDB experiments

- **Hypothesis:** BeliefGraph’s detection advantage persists when conflicts are authored independently by domain experts without access to the system’s tag vocabulary.
  - Baseline: The current curated finance benchmark and the stock-schema ablation control.
  - Primary metric: Detection accuracy on a blinded, independently authored cross-topic conflict set, with resolution and clean-serving accuracy reported separately.
  - Stop condition: Stop if detection is not higher than the stock-schema baseline by a pre-registered margin on two independent domains.
- **Hypothesis:** Explicit governed dependencies improve conflict maintenance beyond lexical similarity when the dependency graph is incomplete or noisy.
  - Baseline: BeliefGraph with the full curated tag graph, compared with systematically removed, corrupted, and over-broad tag subsets.
  - Primary metric: Detection, durable resolution, clean serving, ordinary recall, and false-retirement rate as functions of tag coverage and noise.
  - Stop condition: Stop if any tested tag condition causes wrongful retirement above a pre-registered safety threshold or if gains disappear under modest graph noise.
- **Hypothesis:** Human-in-the-loop settlement produces comparable or better correctness than the scripted co-tester while exposing realistic latency and disagreement costs.
  - Baseline: Contract 2 with the scripted co-tester and Contract 3 authority-based settlement.
  - Primary metric: Answer accuracy, durable resolution, wrongful-retirement rate, reviewer agreement, and time-to-decision on real review cards.
  - Stop condition: Stop if human settlement materially increases wrongful retirements or fails to improve correctness enough to justify its added review cost.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:46.559603+00:00`
- Document SHA-256: `e849acb083c5580b7d36ff2f49d2949b2670d203bdacf5558c9d873aafea9578`
- Metadata SHA-256: `7c9f7bf37678d4eb5dcbfbd5682a25d76293935ced0e90af8d294145418bca39`
- Blocks: 127
- Deterministic repair attempts: 0
