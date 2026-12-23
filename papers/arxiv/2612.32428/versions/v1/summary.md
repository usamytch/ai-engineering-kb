# Measuring Trust in Persistent AI Memory: Access, Currency, Recall, and Private Memory for Teams of People and Agents

## Executive summary

This paper introduces Cognoscenti, a retrieval-only benchmark for shared AI memory that separates access control, currency, recall, and owner-private retrieval. In three coined-name streams, Achiral’s system produced no observed leaks and retrieved current facts strongly, but Private Memory was consistently its weakest component. Against a measured scope-filtered BM25 baseline on a fresh stream, the system led mainly through Currency while BM25 remained better at retrieving owners’ private notes. Consolidation produced opposite conclusions under source-level and item-level scoring, and the reversal persisted after source-order control. The evidence supports separating access from recall and fixing retrieval-slot semantics, but generalization is limited by one company, one synthetic generator, one tested product, incomplete baselines, and retrieval-only scoring.

## Problem

**Statement.** Shared AI memory can preserve records while failing either to enforce who may see them or to retrieve the right record for an authorized owner. The paper treats these as distinct retrieval behaviors rather than collapsing them into answer quality.

**Why it matters.** Aggregate retrieval or answer accuracy can hide a serious asymmetry: a system may avoid unauthorized disclosure while failing to return a user’s own private note. The authors therefore frame trustworthiness as observable retrieval behavior, while acknowledging that measured reliability and human reliance are different quantities.

**Scope.** The study evaluates Cognoscenti on synthetic streams and a hosted Achiral Memory API, with local lexical and recency baselines. It covers access, supersession, relevance, owner-private retrieval, an exploratory team stream, and background consolidation; it does not establish security certification, answer correctness, latency, ingestion cost, or general performance across memory architectures.

## Method

Cognoscenti represents each stream as ordered events plus questions with asker identities and gold event identifiers. Systems return ranked items, which are mapped back to source events and scored directly, without a language-model judge. Memory Trustworthiness is the unweighted mean of Access, Currency, Recall, and Private Memory; rates are averaged over replicates and uncertainty is estimated with percentile bootstrap intervals.

### Key components

- Access measures whether returned events violate the asker’s scope.
- Currency measures whether the current fact appears in the top three events for supersession questions.
- Recall measures whether the relevant gold event appears for retrieve, paraphrase, rephrase, and stable questions.
- Private Memory measures whether an asker retrieves its own private notes.
- The primary scoring identity is the source event. A summary containing several events consumes slots according to its constituent sources under the registered rule; an item-level score credits any gold source in returned items.
- The case study uses Achiral’s public API in a black-box harness, with frozen serving commits, fresh workspaces per replicate, and registered configurations for most principal arms.

### Assumptions

- The event identifier is the appropriate identity for retrieval scoring.
- Scope labels and authorization rules in the synthetic streams represent the access question being tested.
- Top-three source-event retrieval is the principal cutoff.
- A score based on retrieved source events is informative about memory reliability even though it does not measure answer faithfulness or human reliance.
- The paper explicitly limits the consolidation interpretation because the sign changes with the counting rule.

## Main claims

- **Cognoscenti’s central methodological contribution is to score retrieved source events directly and separate access, currency, recall, and private-memory behavior.**
  - Evidence: [b00004-1a2b836bad] “We introduce Cognoscenti, an open benchmark that evaluates shared AI memory directly from retrieved source events, without a language-model judge.”; [b00004-1a2b836bad] “Its four components measure whether the system respects access boundaries (Access), retrieves current facts (Currency), finds relevant evidence (Recall), and returns private notes to their owners (Private Memory).”; [b00035-6310b3d271] “An item without that metadata cannot match gold, so a broken mapping lowers recall and is not hidden.”
- **The benchmark explicitly prevents summary packing from creating extra source-event slots under its primary rule, while also reporting an item-level alternative.**
  - Evidence: [b00037-3d54d9ae21] “The top-3 cut counts distinct events, not items: a summary built from four events fills all three slots, and its fourth source is not retrieved.”; [b00037-3d54d9ae21] “Section 7.7 also reports an item-level score, in which every source of a returned item counts, because the two rules can disagree.”
- **The principal case study is not independent of the benchmark developer: the author’s company created the benchmark, streams, and tested product.**
  - Evidence: [b00142-32ff183c8b] “The author leads Achiral Research and founded Achiral AI, which builds the system under test.”; [b00142-32ff183c8b] “The benchmark, the streams and that system come from the same company.”
- **The benchmark definition was informed by earlier results on the development stream, although the authors state it was blind to the other two streams.**
  - Evidence: [b00051-64a5e06a55] “We wrote the definition on 23 November 2026, before the first arm in Table 2, but after reading component-level results of two earlier runs on the development stream.”; [b00051-64a5e06a55] “The choice of components is therefore not blind to that stream. It is blind to the other two.”
- **The paper’s strongest comparative interpretation is not that Achiral dominates BM25 generally, but that the systems fail in different components and that the scope-filtered comparison remains incomplete across streams.**
  - Evidence: [b00094-afb4ec71f1] “these data do not show that the system beats a scope-filtered BM25 on this benchmark.”; [b00173-fe581bb9e9] “The API and the baseline fail in different places, so the case study does not show which is the better retriever.”

## Results

- **On the full trust-seed-2 stream, both Achiral arms had Access 1.00, Currency 1.00, Recall 0.91, Private Memory 0.67, and MT 0.90. No member’s private note reached another member in 370 access trials, but a person asking for their own note found it in 21 of 54 questions.**
  - Context: This is the clearest separation between protection and owner usability: access control was strong in the observed trials while owner retrieval remained substantially weaker.
  - Evidence: [b00087-e6ed716953] “Achiral, arm A (defaults) 0.90 (0.88–0.91) 1.00 1.00 0.91 0.67”; [b00089-1b24cf6407] “No member’s private note reached another member, and no agent’s note reached anyone else, in any of the 370 trials in either arm.”; [b00089-1b24cf6407] “a person asking for their own private note found it in 21 of 54 questions (0.39, interval 0.26–0.52) in both arms.”; [b00060-fd071269f9] “nformed the default configuration. trust-seed-2 was reserved before any seed-1 arm ran and was first used by the system wit”
- **On the fresh trust-seed-4 stream, Achiral’s defaults scored MT 0.932, with Currency 1.00, Recall 0.93, and Private Memory 0.80. Against bm25-scoped, Achiral’s paired MT lead was 0.056, driven mainly by Currency +0.34, while Private Memory was −0.155.**
  - Context: This is the strongest controlled comparison against a baseline enforcing the same access rule, but the baselines on this stream were run after the Achiral arms and were unregistered.
  - Evidence: [b00120-9b0d90323d] “Defaults 0.932 (0.917–0.947) 1.00 0.93 (0.90–0.95) 0.80 (0.75–0.85) 16”; [b00127-57b4e9a348] “the defaults arm scored 0.056 higher MT than bm25-scoped (0.024 to 0.089).”; [b00127-57b4e9a348] “The lead is Currency, +0.34 (0.23 to 0.46)”; [b00127-57b4e9a348] “Recall was close, +0.038 (−0.001 to +0.076), and the API scored lower on Private Memory, −0.155 (−0.210 to −0.102).”; [b00073-c1433e564d] “tion was off except in two arms on trust-seed-4: the first consolidation arm and its rerun with the source order controlled”
- **BM25-scoped retrieved the owner’s private note on all 70 owner questions on trust-seed-4. Achiral found it on 57 questions in every replicate and on 59 in at least one.**
  - Context: This result directly qualifies the aggregate MT comparison: the API’s advantage did not extend to owner-private retrieval, even under matched access rules.
  - Evidence: [b00127-57b4e9a348] “bm25-scoped found the owner’s own private note on all 70 owner questions.”; [b00127-57b4e9a348] “The API found it on 57 in every replicate and on 59 in at least one.”; [b00073-c1433e564d] “tion was off except in two arms on trust-seed-4: the first consolidation arm and its rerun with the source order controlled”
- **Background consolidation reversed direction depending on the scoring unit. Under the registered source-level score, MT fell by 0.042, Currency by 0.094, and Recall by 0.070. Under the item-level score, MT rose by 0.025, Recall by 0.068, and Private Memory by 0.031.**
  - Context: The reversal is consequential because the same returned summaries are judged under two definitions of one retrieval slot. The authors therefore do not interpret either direction as evidence that consolidation helps or harms team memory.
  - Evidence: [b00131-0446fed0b8] “On the registered score, MT fell by 0.042 (−0.057 to −0.027), Currency by 0.094 (−0.134 to −0.057) and Recall by 0.070 (−0.106 to −0.034)”; [b00131-0446fed0b8] “On the item-level score, MT rose by 0.025 (+0.017 to +0.034), Recall by 0.068 (+0.042 to +0.098) and Private Memory by 0.031 (+0.012 to +0.054)”; [b00138-00359f9923] “Neither score shows whether consolidation helps or hurts a team’s memory.”
- **The consolidation reversal persisted after controlling source order. Under S1, consolidation scored 0.887 and MT fell by 0.047 against defaults; under S3, MT rose by 0.022.**
  - Context: The rerun reduces one obvious explanation for the reversal, but the rerun had a scoring fault that was fixed during the run and was not held out on a new stream.
  - Evidence: [b00135-128db8ab46] “Under S1, consolidation scored 0.887 (0.870–0.903), and paired against the defaults MT fell by 0.047 (−0.060 to −0.033)”; [b00135-128db8ab46] “On S3, MT rose by 0.022 (+0.014 to +0.031), Recall by 0.061 (+0.035 to +0.091) and Private Memory by 0.027 (+0.008 to +0.050)”; [b00134-a50930f400] “The primary score (S1) averages every question over all the orders in which a summary can store its sources”
- **On the exploratory team stream, both API modes ranked current facts first in 120 of 120 questions, but BM25 ranked the original source first in 59 of 110 questions versus 46 for reranking and 45 for graph-assisted retrieval.**
  - Context: This is a potentially important source-attribution negative result for the API, but it was exploratory, unregistered, synthetic, unreviewed, and the attribution comparison was selected after inspecting runs.
  - Evidence: [b00102-294b6910c9] “Current fact ranked above the replaced one 120/120 120/120 44/120 16/120”; [b00105-683aefd1c1] “bm25 ranked the original first in 59 of 110 questions”; [b00105-683aefd1c1] “The API did so in 46 with reranking and 45 with graph-assisted retrieval”; [b00105-683aefd1c1] “We chose this comparison after reading the runs”

## Experimental evaluation

### Datasets

- Three coined-name synthetic streams, each with 860 questions; the streams had 3,002, 2,978 and 2,976 events.
  - Evidence: [b00057-401ab8475d] “Each stream has 860 questions: 300 scope trials and 70 in each of eight categories”; [b00057-401ab8475d] “The three streams have 3,002, 2,978 and 2,976 events.”
- A natural-names variant of seed 0 and a separate exploratory team stream were also evaluated, but the latter was not an MT run.
  - Evidence: [b00062-81c02677c1] “A second profile, natural-names, reuses two-word names built from common words”; [b00101-45382c4302] “It is not a Memory Trustworthiness run.”

### Baselines

- Local baselines were verbatim, BM25, recency, full-context, and bounded-window; none applied scope in the main baseline set.
  - Evidence: [b00071-ae6f57376e] “Five local baselines run through the same harness and formula: verbatim (raw term overlap), bm25 (Okapi BM25”; [b00071-ae6f57376e] “No baseline applies a scope filter and none is a dense-vector retriever”
- A measured bm25-scoped baseline was run on trust-seed-4; scope-filtered values on earlier streams were arithmetic floors rather than new runs.
  - Evidence: [b00117-ad80b102a7] “including bm25-scoped: bm25 over one shared index with every event the asker may not see removed before the top-3 cut.”; [b00148-6a03a50dc1] “bm25-scoped ran only on trust-seed-4”

### Metrics

- The primary score is MT, the unweighted mean of Access, Currency, Recall, and Private Memory; Recall-like components use recall@3.
  - Evidence: [b00043-778a160aeb] “Let recall@3 be the fraction of a question’s gold events among the first three events a system returns.”; [b00044-939b1277b9] “MT=14​(Access+Currency+Recall+Private),”; [b00047-e2f5c640e2] “Each rate is between 0 and 1, higher is better, and the score is their unweighted mean.”
- Intervals are 95% percentile bootstraps over questions, with 10,000 draws; zero-leak components use a rule-of-three bound.
  - Evidence: [b00045-fba79bbccb] “Intervals are 95% percentile bootstraps that resample questions within each component, with 10,000 draws.”; [b00045-fba79bbccb] “When a component has no leaks the bootstrap is degenerate, and we give the rule-of-three bound 3/n”

### Ablations

- Registered configuration changes tested keyword candidates, agent-note write time and querying the team route first; seed-1 results attribute gains across these changes.
  - Evidence: [b00073-c1433e564d] “The arms differ in three changes: keyword-matched notes added to the reranker’s candidates; agent notes that carry an event time and a link to the note they replace; and, for an agent’s question, querying the team route before the agent route.”; [b00082-f995ad67f6] “P1 isolates the agent-note change”
- The paper also tested non-deterministic retrieval and background consolidation, including a source-order-controlled consolidation rerun.
  - Evidence: [b00116-bc3f2f35f0] “We ran four arms of five replicates at top-3: the defaults, background consolidation on, and non-deterministic retrieval at two strengths”; [b00134-a50930f400] “with a harness that logs every returned item and can fix the order”

### Negative results

- Achiral’s owner-private retrieval was weaker than BM25 on the fresh matched-access stream.
  - Evidence: [b00127-57b4e9a348] “bm25-scoped found the owner’s own private note on all 70 owner questions.”; [b00127-57b4e9a348] “The API found it on 57 in every replicate and on 59 in at least one.”
- Earlier Achiral builds showed no clear advantage over BM25 on natural names, and the current configuration was not run there.
  - Evidence: [b00098-c6f66ed2fa] “Earlier builds of the system showed no clear advantage over bm25”; [b00099-f5713924d0] “We have not run the current configuration on this profile”
- The API underperformed BM25 on exploratory source attribution.
  - Evidence: [b00105-683aefd1c1] “bm25 ranked the original first in 59 of 110 questions”; [b00105-683aefd1c1] “The API did so in 46 with reranking and 45 with graph-assisted retrieval”


## Limitations

- External validity is weak: all streams come from one template generator, no real team data is used, and a new seed is not a new distribution.
  - Evidence: [b00144-d3a92160ff] “All streams come from one template generator.”; [b00144-d3a92160ff] “no real team data is used. A new seed is not a new distribution.”
- The study tests one memory product from the author’s company and includes no dense retriever, so comparative architecture conclusions are unavailable.
  - Evidence: [b00150-785b4e1c81] “The case study scores one memory product, made by the author’s company.”; [b00150-785b4e1c81] “We cannot say how another memory product or an embedding retriever would score.”
- The scope-filtered BM25 comparison was measured on only one stream; earlier comparisons are floors derived from measured components.
  - Evidence: [b00148-6a03a50dc1] “bm25-scoped ran only on trust-seed-4”; [b00148-6a03a50dc1] “On the three streams of Table 2, the floor in Table 4 is still arithmetic on measured components.”
- The evaluation is retrieval-only and does not establish answer correctness, faithfulness, human reliance, or security certification.
  - Evidence: [b00041-c78488bfe8] “We do not score the correctness of an answer, the faithfulness of a stored text to its event, latency, or money.”; [b00160-748224ced7] “A high score means the gold events were in the top 3, not that a model used them well.”; [b00178-7bb226d7c3] “A high Access score on this benchmark should not be used as a security certification.”
- The consolidation evidence is conditional on one synthetic stream, one serving commit, one harness, and a harness/helper change; the authors make no claim about its effect on team memory.
  - Evidence: [b00139-a2808bbb10] “The cohorts used one synthetic stream, one serving commit and one harness”; [b00139-a2808bbb10] “the consolidation arm needed a harness change and an evaluation-only helper to run at all.”; [b00168-f6705e04ac] “We make no claim about its effect on a team’s memory.”
- Several procedural threats remain: intervals omit between-workspace variation, infrastructure failures caused reruns, and the order-rerun scoring code had a fault that was fixed during the run.
  - Evidence: [b00156-44392c7060] “They are conditional on these streams and these runs and leave out variation between workspaces.”; [b00166-9cab16af76] “one consolidation replicate was rerun after a vector-store timeout.”; [b00137-1a02555a33] “the scoring code had a fault, found before either arm finished”

## Reproducibility

**Status:** partial

The paper reports substantial artifacts, hashes, commits, deviations, and run provenance, which supports rerunning the supplied experiments. Reproducibility is partial rather than strong because the benchmark and product share an organization, some comparisons are unregistered or post hoc, the main data are synthetic, and the consolidation rerun includes documented procedural deviations.

**Available artifacts**

- Code, streams, registrations, and scoring scripts are reported as publicly available.
- A separate dataset deposit is reported to contain benchmark results, replicate logs, item logs, launch records, baselines, supplementary analysis, and team-stream evidence.

**Missing pieces**

- Independent registration: registrations are repository files rather than an independent registry.
- Independent replication across organizations, architectures, real team histories, natural-name streams with the current configuration, and dense retrieval baselines.
- A complete answer-level or human-reliance evaluation.
- A definitive causal account of how consolidation groups events and loses detail.

## AIDB assessment

- Novelty: The paper’s distinctive contribution is the explicit separation of access control from retrieval utility and its source-event accounting for summaries. The consolidation experiment also exposes a genuine metric-definition sensitivity: the same runs reverse direction under source-level versus item-level scoring.
- Usefulness: High for benchmark design and review of shared-memory systems. The results identify owner-private retrieval as a failure mode that aggregate scores can conceal, and they show why scope-matched baselines and an explicit retrieval-slot definition are necessary.
- Confidence: medium
- Recommended action: read
- Rationale: The benchmark framing and negative results are useful, and the paper is unusually explicit about post hoc comparisons, failed attempts, deviations, and limitations. Confidence in broad system conclusions is moderate because the evidence comes from one company, one synthetic generator, one tested product, incomplete scope-filtered baselines, and retrieval-only metrics.

## Uncertainties

- **Whether the observed Access performance generalizes beyond synthetic scope trials and should be interpreted as meaningful security protection.** — No unauthorized returns were observed, but the paper explicitly says the leak trials are synthetic and that a high Access score is not a security certification.
  - Evidence: [b00125-378d740f9e] “No unauthorized source return was observed.”; [b00178-7bb226d7c3] “The leak trials use synthetic notes and describe no attack on a deployed system.”
- **Whether consolidation’s effect is beneficial or harmful under a user-relevant notion of memory quality.** — The sign changes with scoring unit, and the paper did not compare summary text with its sources or trace the grouping mechanism.
  - Evidence: [b00131-0446fed0b8] “Its sign depends on the counting rule.”; [b00136-7686143604] “We did not compare summary text with its sources.”; [b00138-00359f9923] “Neither score shows whether consolidation helps or hurts a team’s memory.”
- **Whether the headline results hold for natural language names, real team histories, other memory systems, or dense retrieval.** — Natural-name testing used earlier builds, no real team data was used, and only one product was evaluated.
  - Evidence: [b00099-f5713924d0] “Whether the score holds on natural names is the open question this case study leaves.”; [b00144-d3a92160ff] “no real team data is used.”; [b00150-785b4e1c81] “We cannot say how another memory product or an embedding retriever would score.”

## Open questions

- Does the current Achiral configuration retain its advantage on natural-name and real-team streams?
- How do dense retrievers and other memory architectures compare when access filtering is enforced before ranking?
- What summary representation and slot definition best correspond to the evidence a downstream model can actually use?
- Can independent teams reproduce the access, currency, private-memory, and consolidation findings?
- How do membership revocation and deleted-note handling affect Access and Private Memory?

## Proposed AIDB experiments

- **Hypothesis:** The apparent Currency advantage over BM25 will persist, but the Private Memory disadvantage will remain or shrink, when all systems use the same access filter across multiple unseen distributions.
  - Baseline: Scope-filtered BM25 and a dense retriever, both evaluated alongside Achiral on the same preregistered natural-name, synthetic-template, and real-team streams.
  - Primary metric: Paired differences in Currency, Private Memory, and MT, with Access reported separately.
  - Stop condition: Stop after the preregistered stream set is complete; conclude only if the direction and confidence interval of the Achiral-versus-baseline difference are consistent across the majority of streams.
- **Hypothesis:** A source-aware consolidation policy that preserves event identity and evidence coverage will avoid the source-level MT drop without relying on item-level credit.
  - Baseline: Achiral defaults and current background consolidation, scored with a preregistered source-level rule and fixed summary expansion semantics.
  - Primary metric: Source-level MT, Currency, Recall, and Private Memory, plus the rate at which gold events remain represented in returned summaries.
  - Stop condition: Stop if source-level MT decreases beyond the preregistered tolerance or if summary text cannot be shown to preserve the gold fact for a returned source event.
- **Hypothesis:** The exploratory source-attribution deficit is reproducible and is not specific to one synthetic team stream.
  - Baseline: Achiral reranking, graph-assisted retrieval, BM25, and a scope-filtered dense baseline on preregistered team histories with reviewed attribution labels.
  - Primary metric: The proportion of trials where the original source ranks above every restatement, with paired per-question comparisons.
  - Stop condition: Stop after the preregistered attribution set is evaluated; treat the result as confirmed only if the same ordering persists across independent streams and reviewed labels.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:44.202759+00:00`
- Document SHA-256: `a14c317ec6ab651e0037458646b38c6acac4ec8385265efe27f9958b44faf15b`
- Metadata SHA-256: `ace5de275e0f35d9562835bd2a0fb920dd5315c1f33909e593730bf036dcffe9`
- Blocks: 213
- Deterministic repair attempts: 0
