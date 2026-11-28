# Taking the PULSE of Enterprise Workflows: Evaluating Persistent Project-State Understanding

## Executive summary

PULSE operationalizes persistent project-state understanding: recovering what remains true across heterogeneous, evolving, and perspective-dependent work histories. Controlled long-context, gold-citation, and explicit-state conditions separate retrieval, evidence selection, and state reconstruction. Retrieval is the largest measured bottleneck, but explicit state adds a consistent gain; collaborator-relative views remain hardest. The benchmark is carefully validated and statistically analyzed, yet synthetic fixed workflows, rule-defined state, hosted-model dependence, and partly LLM-judged diagnostics limit deployment claims. It is best used as a diagnostic benchmark, not an estimate of real-enterprise performance or proof of an optimal architecture.

## Problem

**Statement.** Enterprise agents must answer questions about current work state when evidence is distributed across chats, meetings, documents, pull requests, reviews, people, and time. The paper defines this as persistent project-state understanding: identifying unresolved work, reconciling superseded or reversed information, and conditioning answers on what a particular collaborator is documented to have observed.

**Why it matters.** Ordinary retrieval can find relevant artifacts without determining which facts remain current. Reliable coordination requires resolving openings, closures, supersession, reversals, ownership, and information exposure; errors could misstate blockers, commitments, project progress, or an employee’s documented view.

**Scope.** The benchmark evaluates reconstruction and reasoning from documented enterprise evidence. It explicitly excludes prioritization, resource allocation, delegation, plan selection, internal beliefs, and a complete model of management or collaboration.

## Method

PULSE extends synthetic HERB project histories into source-linked, time-indexed state. Deterministic and rule-based extractors populate typed stores for work items, commitments, blockers, reversions, customer bugs, and visibility relations. At topic-boundary cutoffs, these records induce project snapshots and documented employee views. Family-specific rules then generate questions, structured or natural-language answers, and supporting evidence. Experiments hold the answering setup fixed while varying retrieval or supplied context, ranging from retrieval and memory backends to full-history, gold-citation, and explicit-state interventions.

### Key components

- Six typed stores retain links to the artifacts that establish records and later change their state.
- Snapshots encode record status, transitions, authoritative artifacts, open work, and project lifecycle position at a cutoff.
- Documented views project the history onto topics an employee joined and artifacts they authored or reviewed; this models documented exposure, not belief.
- Three question families cover open loops, project evolution, and gaps between team state and an individual’s documented view.
- Structured extraction is scored deterministically; generation uses an LLM judge for stage summaries and LLM-assisted row pairing followed by item-level scoring.
- Product-level clustered uncertainty estimation accounts for questions sharing the same project history.

### Assumptions

- The HERB corpus and its fixed workflows contain sufficient observable evidence to define the selected project-state variables.
- The benchmark’s deterministic opening, closing, matching, and visibility rules are a useful operationalization of state, although not uniquely correct.
- Topic participation, authorship, and review are acceptable proxies for documented information exposure.
- The gold-citation condition removes retrieval and evidence-selection error, while the state condition isolates the benefit of making the benchmark’s resolved state explicit.
- Macro-averaging within question type before pooling is the desired weighting of heterogeneous question types.

## Main claims

- **The paper introduces PPSU as an evaluation problem combining heterogeneous evidence, temporal evolution, and collaborator-dependent visibility, rather than treating these challenges separately.**
  - Evidence: [b00011-503c3e8576] “We formulate persistent project-state understanding (PPSU) as an enterprise-agent evaluation problem over heterogeneous, evolving, and perspective-dependent work histories.”
- **PULSE uses deterministic, time-indexed state and source-linked evidence to distinguish evidence retrieval failures from failures to reconstruct the state implied by that evidence.**
  - Evidence: [b00008-0592d6bf17] “Each question includes structured ground truth and supporting evidence.”; [b00008-0592d6bf17] “This design lets us distinguish failures to retrieve the necessary evidence from failures to reconstruct the state implied by it.”
- **The controlled backend comparison keeps the agent interface and response conditions fixed, changing only content search.**
  - Evidence: [b00269-72062a6ea5] “All four systems use the same ReAct agent, prompt, structured search tools, response contract, and question cutoff.”; [b00269-72062a6ea5] “Only the content-search tool (retrieve_all) differs, and every backend returns up to 30 items.”
- **The state-oracle comparison is intended to isolate explicit state rather than additional raw evidence.**
  - Evidence: [b00249-f51fdda975] “The state-oracle input is therefore a strict superset of the gold-citation input”; [b00249-f51fdda975] “any improvement between the two conditions can be attributed to making project state explicit rather than to providing additional raw evidence.”
- **The authors do not claim that PULSE’s state representation is an optimal architecture.**
  - Evidence: [b00099-0b878d04a3] “It does not show that our representation, or any particular system architecture, is the optimal way to obtain that state.”

## Results

- **Retrieval and evidence selection dominate the measured gap: overall item-level F1 rises from 31.4 for ReAct to 52.9 with full pre-cutoff history and 66.9 with gold supporting evidence. The paired gains are +21.5 and +14.0, both reported with p<0.001.**
  - Context: This is the strongest controlled decomposition of retrieval-related error. Long context removes search but retains evidence selection; the citation oracle supplies only benchmark-designated evidence.
  - Evidence: [b00076-97990278c6] “Giving the model the full pre-cutoff history raises item-level F1 from 31.4 to 52.9”; [b00076-97990278c6] “Restricting that history to the gold supporting evidence yields a further 26% improvement, to 66.9.”; [b00337-691ba7caeb] “Long context − ReAct +21.5 [+18.4, +24.6] 30/30 <0.001”; [b00337-691ba7caeb] “Citation oracle − Long context +14.0 [+11.7, +16.6] 30/30 <0.001”
- **Explicit resolved state produces a further separable gain over identical gold evidence: item-level F1 increases from 66.9 to 78.1, field accuracy from 72.8 to 89.6, and the stage-summary score from 43.4 to 85.5. The overall paired gain is +11.2 with p<0.001.**
  - Context: Because both oracle conditions receive the same raw supporting artifacts, this comparison supports the claim that PPSU is not reducible to retrieval. It does not establish how a practical system should construct or maintain state.
  - Evidence: [b00085-e5e67b36b3] “providing explicit project state on top of the same gold evidence raises item-level F1 from 66.9 to 78.1, field accuracy from 72.8 to 89.6”; [b00085-e5e67b36b3] “the LLM-judged stage-summary score from 43.4 to 85.5.”; [b00337-691ba7caeb] “State oracle − Citation oracle +11.2 [+9.2, +13.3] 30/30 <0.001”
- **Graph- and memory-oriented organization alone underperforms the passage-oriented retrieval agents: Graphiti and A-MEM obtain 18.3 and 16.6 overall item-level F1, with evidence recall of 30.7 and 26.4, versus ReAct at 31.4 F1 and 50.2 recall. Recall-matched analysis indicates the deficit primarily reflects how rarely these systems reach high recall, rather than uniformly worse reasoning after evidence is found.**
  - Context: This is a negative result for the evaluated implementations, not for all temporal graphs or agent memories. The paper attributes the gap to retrieval granularity and explicitly cautions against broader family rankings.
  - Evidence: [b00071-e8e93372de] “Graphiti and A-MEM achieve 18.3 and 16.6 item-level F1, respectively”; [b00071-e8e93372de] “Their evidence recall is 30.7 and 26.4, compared with 50.2 for ReAct and 51.3 for HippoRAG.”; [b00070-b6810c047b] “ReAct and HippoRAG are the strongest retrieval-based systems, reaching 31.4 and 30.0 item-level F1, respectively.”; [b00285-e1f35fdff2] “At similar recall, Graphiti and A-MEM answer about as accurately as ReAct and HippoRAG”; [b00285-e1f35fdff2] “Their deficit therefore comes from how rarely they reach high recall, not from worse reasoning once the evidence is retrieved”
- **Perspective conditioning remains the largest residual family-level problem: under the state oracle, view-gap F1 is 65.8, compared with 78.1 for open loops and 96.6 for project evolution.**
  - Context: Qualitative analysis reports that models sometimes recover team-level state but incorrectly apply it to an individual’s documented view. This residual remains even after gold evidence and explicit state are supplied.
  - Evidence: [b00091-cfb515d6c1] “Even under the state oracle, view-gap questions remain the weakest family, at 65.8 item-level F1 compared with 78.1 for open loops and 96.6 for project evolution”; [b00091-cfb515d6c1] “models recover the correct team-level state but apply it to the requested individual’s documented view.”
- **Once retrieval is controlled, spanning more record stores is negatively associated with performance, whereas evidence volume and temporal span do not consistently predict performance. The authors correctly present this as correlational rather than causal evidence.**
  - Context: Within-type correlations reduce confounding by question type, but the analysis does not experimentally manipulate cross-store composition.
  - Evidence: [b00087-0177ed5f8f] “neither supporting-evidence volume nor temporal span consistently predicts performance.”; [b00087-0177ed5f8f] “The number of stores spanned by the evidence, however, becomes negatively associated with F1 under long context and the two oracle conditions”; [b00087-0177ed5f8f] “We treat this as correlational evidence rather than a causal attribution.”

## Experimental evaluation

### Datasets

- PULSE extends HERB and contains 1,573 questions over 30 synthetic enterprise project histories, divided into open-loop, evolution, and view-gap families.
  - Evidence: [b00013-e5685638b5] “a benchmark of 1,573 questions across 30 enterprise project histories”; [b00028-7eae0338c5] “We begin with HERB (Choubey et al., 2025), a heterogeneous enterprise dataset”
- The underlying artifacts include chat, meeting transcripts, versioned documents, and pull requests; PULSE derives source-linked records and cutoff-specific state from them.
  - Evidence: [b00028-7eae0338c5] “including, e.g., chat messages, meeting transcripts, versioned documents, and pull requests.”; [b00028-7eae0338c5] “We first preserve source identifiers and timestamps and extract six typed record stores”

### Baselines

- ReAct with structured HERB tools and hybrid dense plus BM25 content search.
  - Evidence: [b00056-45ffb75b9c] “Its content search uses a hybrid retriever that combines dense retrieval (text-embedding-3-large) with sparse BM25 retrieval.”
- HippoRAG, Graphiti, and A-MEM replace the retrieval or memory backend while retaining the common agent setup.
  - Evidence: [b00057-d1dd1a943a] “HippoRAG (Gutiérrez et al., 2024), which combines a knowledge graph with Personalized PageRank”; [b00059-fe34742e0a] “Graphiti (Rasmussen et al., 2025), a temporally aware knowledge-graph memory”; [b00061-c010c44c4a] “A-MEM (Xu et al., 2025), which dynamically organizes and links agent memories.”
- Diagnostic references comprise a recency/enumeration heuristic, full pre-cutoff long context, a gold-citation oracle, and a state oracle.
  - Evidence: [b00063-44816e0eef] “a long-context condition that places the full pre-cutoff project history in context”; [b00063-44816e0eef] “a citation oracle that provides exactly the gold supporting artifacts, and a state oracle that provides those same artifacts together with Pulse’s deterministic project-state representation.”

### Metrics

- Structured extraction uses item-level F1 or exact match; associated attributes use field accuracy.
  - Evidence: [b00052-e4773f7812] “evaluated deterministically using item-level F1 or exact match.”; [b00052-e4773f7812] “we additionally report field accuracy over those attributes.”
- Generation uses an LLM-judged stage summary and LLM-paired document-change rows scored with item-level F1.
  - Evidence: [b00052-e4773f7812] “the stage summary is scored with an LLM judge”; [b00052-e4773f7812] “predicted change rows paired to gold by an LLM judge and is then scored with item-level F1.”
- Evidence retrieval is diagnosed with precision and recall over gold supporting artifacts.
  - Evidence: [b00052-e4773f7812] “we report precision and recall over the gold supporting artifacts for all questions.”
- Uncertainty uses product-level clustered bootstrap intervals and paired product-level tests.
  - Evidence: [b00331-0387640257] “We use 10,000 replicates and report 95% percentile intervals.”; [b00335-b719b048a9] “We test significance with a two-sided Wilcoxon signed-rank test over the 30 per-product scores”

### Ablations

- Long context, gold citations, and explicit state progressively remove retrieval, evidence-selection, and state-reconstruction difficulty.
  - Evidence: [b00075-d59f6d0aff] “Long context bypasses retrieval by supplying the full pre-cutoff project history”; [b00075-d59f6d0aff] “The citation oracle instead supplies exactly the gold supporting artifacts”; [b00075-d59f6d0aff] “The state oracle then adds Pulse’s deterministic project-state representation on top of the same gold evidence.”
- Recall-matched grouping tests whether backend differences persist after conditioning on achieved citation recall.
  - Evidence: [b00285-e1f35fdff2] “we group questions by the citation recall that each system’s retrieval achieved and compare F1 within each group”
- A cross-family judge check changes only the judge for the generation tasks; system rankings remain unchanged.
  - Evidence: [b00315-eb76b5be3a] “Only the judge changes.”; [b00322-d142627d9a] “Both judges rank the five systems in exactly the same order, on E8 and on E9.”

### Negative results

- A simple enumeration or recency shortcut performs poorly because it cannot determine which records remain valid at the cutoff.
  - Evidence: [b00072-904cdea6a4] “A simple recency/enumeration heuristic achieves only 13.1 item-level F1”; [b00072-904cdea6a4] “it cannot determine which candidate records remain valid at the cutoff.”
- State-oriented memory structure by itself does not improve PPSU in the tested implementations.
  - Evidence: [b00071-e8e93372de] “introducing graph or memory structure by itself does not guarantee better persistent project-state understanding.”
- Explicit state sharply reduces some lower-level errors but does not resolve higher-level scope or completion synthesis.
  - Evidence: [b00090-8d53166354] “wrong field values (I4) and lifecycle-stage errors (I9) fall sharply under the state oracle”; [b00090-8d53166354] “errors about project scope or completion (I10) remain nearly unchanged across conditions.”
- ReAct and HippoRAG are statistically indistinguishable despite small aggregate differences.
  - Evidence: [b00335-b719b048a9] “The only exception is ReAct versus HippoRAG, which are statistically indistinguishable (p=0.40).”


## Limitations

- External validity is limited: histories are synthetic and follow fixed, human-authored workflows, omitting irregular processes, implicit commitments, ambiguous ownership, and undocumented changes. Scores should not be treated as deployment estimates.
  - Evidence: [b00371-42b132757d] “does not capture the full complexity of real organizational work, including irregular workflows, implicit commitments, ambiguous ownership, and undocumented state changes.”; [b00371-42b132757d] “performance on Pulse should not be interpreted as a direct estimate of real-world deployment performance.”
- The benchmark covers only state that its chosen rules can reliably operationalize; documented views represent observable exposure, not beliefs, memory, intentions, or private knowledge.
  - Evidence: [b00373-116fc36a70] “Pulse is limited to project state that can be operationalized reliably from the recorded history using deterministic rules.”; [b00373-116fc36a70] “it is not intended to model actual beliefs, memory, intentions, or private knowledge.”
- The deterministic ground truth embeds benchmark-specific definitions and transition rules; alternative state representations may be valid.
  - Evidence: [b00375-f618a1547f] “reflects the state definitions and transition rules chosen in the benchmark; alternative representations could encode project state differently.”
- The oracle conditions are controlled interventions rather than universal upper bounds; gold citations may omit context useful for generation, and the state oracle does not establish unique sufficiency.
  - Evidence: [b00375-f618a1547f] “The oracle conditions should likewise be interpreted as controlled interventions rather than universal upper bounds.”; [b00375-f618a1547f] “additional context may still help some generation tasks”
- Generation metrics and CLEAR diagnostics depend on LLM judgments, while system findings depend on implementations, prompts, retrieval budgets, and model versions.
  - Evidence: [b00377-c08ec870bc] “generation tasks and CLEAR-based error characterization involve LLM judgments and may vary across models or deployments.”; [b00377-c08ec870bc] “Our system results also depend on the evaluated implementations, prompting choices, retrieval budgets, and model versions”
- The evaluated retrieval and memory systems do not exhaust the design space, notably excluding retrieval jointly designed for multi-hop and temporal reasoning.
  - Evidence: [b00378-1ed58f0f8b] “They do not exhaust the design space.”; [b00378-1ed58f0f8b] “we do not evaluate retrieval systems designed jointly for multi-hop and temporal reasoning.”
- One commitment-closing rule is not fully deterministic at semantic origin: it relies on a cached LLM verdict, even though repeated builds read the same cache.
  - Evidence: [b00157-017b13996f] “The one exception is rule (c) for commitments, which uses a cached LLM verdict”; [b00157-017b13996f] “the build only reads the cache, so two builds of the same corpus agree.”

## Reproducibility

**Status:** partial

Documentation is unusually detailed and deterministic scoring covers most question types, supporting conceptual reproduction. However, exact-output reproduction is weakened by hosted models and LLM-based components, while the supplied material does not identify the actual code or data artifact location or environment specification.

**Available artifacts**

- The paper states that the benchmark and evaluation harness are released.
- Construction rules, snapshot representation, question contracts, oracle interventions, shortcut controls, error-analysis prompts, model identities, aggregation, and statistical procedures are documented.
- Automated validation gates and product-level confidence intervals are reported.

**Missing pieces**

- The supplied blocks provide no repository URL, archive identifier, license for the released benchmark, dependency lockfile, hardware specification, runtime, cost, or executable command sequence.
- Hosted language-model outputs may drift as deployments change.
- The cached semantic verdicts used by one commitment rule are not explicitly stated to be included in the released artifacts.
- The exact accessibility and completeness of the claimed release cannot be verified from the supplied document blocks alone.

## AIDB assessment

- Novelty: High as a benchmark formulation: it combines longitudinal state, cross-artifact reconciliation, and documented collaborator views in a single traceable evaluation, then separates retrieval from state construction through nested oracle conditions. The novelty is primarily in evaluation design and operationalization, not a new deployed agent architecture.
- Usefulness: High for diagnosing enterprise RAG and memory systems. The question families, source-linked labels, cutoff discipline, deterministic structured metrics, clustered statistics, and oracle decomposition can reveal whether failure comes from search, evidence selection, state reconstruction, synthesis, or perspective conditioning. Usefulness for predicting production performance is limited by synthetic workflows.
- Confidence: high
- Recommended action: adopt
- Rationale: Adopt PULSE as a controlled diagnostic benchmark and reporting template, while preserving explicit caveats around synthetic data and rule-defined state. The citation-to-state oracle gap is especially useful for testing whether a system genuinely reconciles evidence rather than merely retrieving it. Do not use the leaderboard as a definitive ranking of method families or as a direct production-readiness estimate.

## Uncertainties

- **It is unclear how much performance and error composition transfer to real, irregular enterprise histories.** — Synthetic workflows may make state transitions cleaner and visibility easier to operationalize than in deployment, so both absolute scores and system ordering could change.
  - Evidence: [b00371-42b132757d] “does not capture the full complexity of real organizational work”; [b00107-37fcd5c0c4] “future benchmarks should move beyond synthetic, fixed workflows toward less structured enterprise histories”
- **The causal effect of cross-store composition is unresolved.** — A negative correlation after controlling retrieval could reflect unmeasured question complexity rather than reconciliation across stores itself.
  - Evidence: [b00087-0177ed5f8f] “We treat this as correlational evidence rather than a causal attribution.”
- **The optimal state representation and update mechanism remain unknown.** — The state oracle shows value from resolved state but cannot determine whether PULSE’s schema is best, whether learned or symbolic state is preferable, or how state should be maintained online.
  - Evidence: [b00100-edc96977bd] “The appropriate form of project state remains an open question.”; [b00105-fc5b88f4d7] “our oracle conditions do not prescribe how such state should be constructed or maintained.”
- **Some generation-score magnitudes remain judge-dependent despite stable rankings.** — Stable ordering supports comparative conclusions, but absolute scores can shift when the judge family changes.
  - Evidence: [b00324-1d5b03f064] “The Claude judge gives every system a lower E8 score, by 9.2 to 15.3 points.”; [b00324-1d5b03f064] “The shift is similar across systems, so the gaps that our conclusions rest on are preserved.”
- **The stronger end-to-end agent pilot cannot isolate model capability from harness quality.** — Its result shows achievable system-level improvement but not which component—model, tools, planning, context management, or search—causes it.
  - Evidence: [b00304-e8147b92a5] “The comparison therefore measures a stronger end-to-end agent, not two models in isolation.”

## Open questions

- How does PULSE performance change on real or semi-natural enterprise histories with ambiguous ownership, implicit commitments, conflicting evidence, and missing state transitions?
- Which explicit state schema and update mechanism best closes the citation-to-state gap without oracle labels?
- Can a retriever jointly optimized for temporal validity and multi-hop evidence composition outperform passage retrieval under the same artifact budget?
- Why do project-scope and completion errors persist even when lower-level state is explicit?
- Can collaborator-view reasoning improve through explicit visibility graphs without leaking team-level information into individual views?
- How robust are labels to alternative but reasonable commitment, closure, supersession, and visibility rules?
- What are the accuracy, latency, storage, and update-cost tradeoffs in an online PPSU setting?

## Proposed AIDB experiments

- **Hypothesis:** A non-oracle agent that incrementally maintains source-linked record status and visibility will outperform retrieval-only ReAct, with its largest gains on open-loop and view-gap questions.
  - Baseline: The paper’s ReAct agent using the same answering model, prompts, cutoff enforcement, response contract, and retrieval budget.
  - Primary metric: Macro-averaged item-level F1, reported overall and separately for open-loop and view-gap families, with paired product-level bootstrap intervals.
  - Stop condition: Stop after evaluating every benchmark product once under both conditions; reject the hypothesis if the paired overall interval includes no improvement or if either targeted family declines materially.
- **Hypothesis:** Joint temporal and multi-hop retrieval improves gold-evidence recall without requiring substantially more retrieved artifacts and therefore narrows the gap to the citation oracle.
  - Baseline: The stronger of ReAct and HippoRAG under the common backend interface and identical maximum returned-item budget.
  - Primary metric: Gold-artifact recall at matched median retrieved-artifact count, with item-level F1 as a secondary outcome.
  - Stop condition: Stop after full-benchmark paired evaluation; reject if recall does not improve at matched volume or if higher recall fails to improve item-level F1.
- **Hypothesis:** Explicit separation of team state from employee-visible state reduces view-gap errors caused by applying team-level facts to an individual perspective.
  - Baseline: The state-oracle prompt and representation as reported, without an added visibility-consistency constraint or separate view ledger.
  - Primary metric: View-gap item-level F1, supplemented by the rate of answers containing records outside the requested employee’s documented view.
  - Stop condition: Stop after all view-gap questions are evaluated; reject if view-gap F1 does not improve or if out-of-view leakage is not reduced without degrading other view-gap fields.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:45:03.339659+00:00`
- Document SHA-256: `0b9e5d631b659a53c8a9197b930c8f1b0e13693820369477c204f4768bda8386`
- Metadata SHA-256: `7738aafd1f8b487ccb3f78955971aec89e8c778d416a7f7c5a6886f82f6c968c`
- Blocks: 378
- Deterministic repair attempts: 0
