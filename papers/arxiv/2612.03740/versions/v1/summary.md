# DUNE: Keeping Derived Memories Consistent with Changing Facts

## Executive summary

The paper defines derived memory maintenance: updating a source fact must also revise downstream conclusions, answers, and plans that depend on it. It introduces DRM-Bench, 3,200 two-session scenarios spanning semantic, episodic, and procedural memory, and DUNE, a graph-based method with validity and currentness propagation. On the reported benchmark, DUNE reaches 52.0% F1, 84.8% SourceUpdate, and 73.6% DerivedUpdate, with a larger margin over the strongest baseline for derived than source updates. Evidence graph annotation is weak for edges (mean F1 37.38%), and the main ablation is limited to 200 semantic scenarios. Reported external results are partial and the supplied blocks do not document released code or benchmark artifacts.

## Problem

**Statement.** The paper studies stale downstream memories: a stored conclusion may remain unchanged after the source evidence used to derive it is updated.

**Why it matters.** The paper argues that direct source correction is insufficient because memory systems may retrieve their own obsolete generated answers. In the running example, changing a meeting from 16:00 to 15:30 should change the departure answer from 15:15 to 14:45.

**Scope.** The task covers semantic, episodic, and procedural memory in two-session scenarios. It evaluates source and derived probes after Round 1 answers are written back and Session 2 updates the evidence.

## Method

DUNE alternates incremental evidence-graph construction with full-graph propagation. Evidence becomes proposition-level nodes; supports, contradicts, depends-on, and supersedes relations become edges. Each node receives validity and currentness values, and retrieval ranks nodes by their product.

### Key components

- DRM-Bench uses Session 1 source and derived queries, writes actual Round 1 responses back into memory, appends Session 2, and evaluates Round 2 source and derived queries.
- DUNE constructs proposition-level nodes with normalized subject, predicate, object, effective time, and source attributes.
- The propagation objective uses separate validity and currentness losses with relation-specific hinge-loss penalties.
- The solver first optimizes validity, then currentness, projects depends-on pairs onto the dependency constraint, and retrieves by activity ai=vi∗ci∗.

### Assumptions

- A downstream answer can be represented as evidence whose currentness depends on its premises.
- Natural-language dependencies can be recovered sufficiently well from proposition structure, provenance, discourse cues, and temporal ordering.
- A proposition should remain active only when it is both supported and current.
- The benchmark’s two-session chronology and QA1 writeback represent the intended stale-derived-memory failure mode.

## Main claims

- **The paper defines a derived memory as stored evidence whose validity or value depends on other evidence, and defines derived memory maintenance as revising changed source evidence together with affected downstream derived memories.**
  - Evidence: [b00008-ea64e808ca] “we define stored evidence whose validity or value depends on other evidence as a derived memory”; [b00024-04846ce9bf] “DMM revises the changed source evidence together with every derived memory affected by it.”
- **DRM-Bench contains 3,200 two-session scenarios across semantic, episodic, and procedural memory.**
  - Evidence: [b00009-22783e0397] “We introduce DRM-Bench as an evaluation with 3,200 two-session scenarios across semantic, episodic, and procedural memory.”
- **DUNE represents evidence and dependencies as a graph and propagates source updates across that graph.**
  - Evidence: [b00003-5af8dffe9a] “DUNE (Derived memory Updating through Networked Evidence), which maps evidence to nodes and dependencies to edges, then propagates source updates over the resulting graph.”
- **The benchmark deliberately writes actual Round 1 responses back before Session 2, testing whether systems rely on their own outdated generated answers.**
  - Evidence: [b00009-22783e0397] “The system’s answers are written back before Session 2 updates the evidence.”; [b00009-22783e0397] “This closed loop tests whether a system continues to rely on its own outdated generated answers”

## Results

- **Across the three memory types, DUNE reports 52.0% average F1, 84.8% SourceUpdate, and 73.6% DerivedUpdate.**
  - Context: These are macro averages across DRM-SE, DRM-EP, and DRM-Tool in the main comparison.
  - Evidence: [b00075-80803b2309] “Dune 48.3 58.3 85.5% 66.3% 73.7 81.3 90.0% 89.3% 34.0 68.0 78.8% 65.3% 52.0 69.2 84.8% 73.6%”
- **The paper reports that DUNE improves averaged F1, Judge accuracy, SourceUpdate accuracy, and DerivedUpdate accuracy by 9.6, 14.8, 22.2, and 22.5 points, respectively.**
  - Context: The comparison is against the reported eight baselines.
  - Evidence: [b00003-5af8dffe9a] “improves averaged F1, LLM Judge, SourceUpdate accuracy, and DerivedUpdate accuracy by 9.6, 14.8, 22.2, and 22.5 points, respectively.”
- **DUNE’s strongest reported derived-update result is on DRM-EP at 89.3%, while its DRM-Tool derived-update score is 65.3%.**
  - Context: The paper presents these domain differences as evidence that memory type affects the benefit of dependency propagation.
  - Evidence: [b00078-8f2f580879] “DUNE ’s DerivedUpdate advantage is most pronounced on EP (89.3%)”; [b00078-8f2f580879] “On Tool, however, DUNE ’s DerivedUpdate score (65.3%)”
- **DUNE has the highest macro-average propagation accuracy at 69.7% and the lowest macro-average exact old-answer residual at 2.4%.**
  - Context: These metrics are reported on the full 3,200-scenario benchmark.
  - Evidence: [b00097-6a5e3ea704] “DUNE has the highest macro-average propagation accuracy (69.7%) and the lowest macro-average old-answer residual (2.4%).”
- **In the component ablation on 200 DRM-SE scenarios, full DUNE reaches 81.50% Source Update and 51.00% Derived Update; single activity reaches 61.50% and 45.50%, while simple invalidation reaches 74.00% and 50.50%.**
  - Context: The ablation compares update strategies on the reported 200-scenario sample.
  - Evidence: [b00086-d020183b59] “Single activity 61.50% 45.50% 53.50% Simple invalidation 74.00% 50.50% 62.25% Full (DUNE) 81.50% 51.00% 66.25%”; [b00083-61a3ab5e3e] “We conduct ablation experiments on a random 200 scenarios from the SE dataset”

## Experimental evaluation

### Datasets

- DRM-Bench contains 2,400 semantic scenarios, 400 episodic scenarios, and 400 procedural Tool scenarios, totaling 3,200 scenarios.
  - Evidence: [b00030-02383e65e6] “Semantic memory contains 2,400 scenarios”; [b00030-02383e65e6] “Episodic memory contains 400 scenarios”; [b00030-02383e65e6] “Procedural memory (Tool) contains 400 scenarios”
- Semantic scenarios draw on Natural Questions, TriviaQA, SQuAD, HotpotQA, and RACE; episodic scenarios use three EpBench corpora; procedural scenarios are constructed from ToolBench.
  - Evidence: [b00030-02383e65e6] “including Natural Questions, TriviaQA, SQuAD, HotpotQA, and RACE”; [b00030-02383e65e6] “the three corpora released with EpBench, default, world-news, and science-fiction settings”; [b00030-02383e65e6] “Procedural memory (Tool) contains 400 scenarios constructed from ToolBench”
- External evaluation uses belief_r, MEME, and MemoryAgentBench under a static single-turn protocol with 1,744 questions per method.
  - Evidence: [b00088-c389c1c979] “We report belief_r,MEME and MemoryAgentBench comparison used the static single-turn protocol, Session 1 only”; [b00088-c389c1c979] “Each method was evaluated on 1,744 questions”

### Baselines

- The main comparison includes token-hash retrieval, dense RAG, BM25 RAG, Mem0, A-MEM, LangMem, LightMem, and PowerMem.
  - Evidence: [b00072-0e98970d6a] “We compare DUNE with three retrieval baselines: a deterministic token-hash retriever, dense RAG using sentence embeddings (Lewis et al., 2020; Reimers and Gurevych, 2019), and BM25 RAG (Robertson and Zaragoza, 2009).”; [b00072-0e98970d6a] “We also evaluate five general-purpose memory systems: Mem0 (Chhikara et al., 2025), A-MEM (Xu et al., 2025), LangMem (LangChain, 2026), LightMem (Zhang et al., 2026), and PowerMem, evaluated through its PowerContext implementation (PowerContext Team, 2026).”

### Metrics

- The main metrics are token-level F1, an independent LLM-judge score, SourceUpdate, DerivedUpdate, and JointUpdate.
  - Evidence: [b00068-e0bf93ca06] “We report token-level F1 and an independent LLM-judge score(J).”; [b00070-2c078088a6] “We additionally report JointUpdate”
- The error analysis reports conditional PropagationAccuracy and exact OldAnswerResidual, where lower residual is better.
  - Evidence: [b00096-698a95d44a] “PropagationAccuracy measures whether the derived probe is answered correctly among scenarios in which the updated source has already been recovered.”; [b00094-98939d0da1] “Conditional propagation accuracy (Prop.) and exact old-answer residual (OldRes.; lower is better)”

### Ablations

- The paper evaluates removal of propagation, removal of derived edges, a single activity score, and simple invalidation; an appendix additionally evaluates removal of depends-on edges.
  - Evidence: [b00083-61a3ab5e3e] “Two variants are evaluated: (1) w/o propagation”; [b00083-61a3ab5e3e] “(2) w/o derived edge”; [b00083-61a3ab5e3e] “(3) single activity”; [b00083-61a3ab5e3e] “(4) simple invalidation”; [b00168-60f51418fd] “w/o depends-on, which sets the depends-on factor weight to zero”

### Negative results

- DUNE’s advantage is smaller on Tool: its 65.3% DerivedUpdate is only 4.8 points above the strongest RAG baselines reported by the paper.
  - Evidence: [b00078-8f2f580879] “On Tool, however, DUNE ’s DerivedUpdate score (65.3%) is only 4.8 points above the strongest RAG baselines”
- Mem0 performs substantially worse on derived updating than on source updating in the main table, with average SourceUpdate 55.7% and DerivedUpdate 27.0%.
  - Evidence: [b00075-80803b2309] “Mem0 40.6 20.8 45.8% 29.5% 59.8 25.3 61.5% 38.0% 18.0 9.0 59.8% 13.5% 39.5 18.4 55.7% 27.0%”
- The appendix ablation shows that removing components can increase F1 while decreasing update-sensitive metrics.
  - Evidence: [b00170-54e007ce11] “removing components slightly increases answer F1 (from 49.1% to 51.7–52.3%), even as Judge accuracy and the update measures decline.”


## Limitations

- The graph-construction annotation results indicate weak dependency-edge agreement: mean F1 is 37.38% for all edges, compared with 56.16% for nodes.
  - Evidence: [b00039-283abfcc3e] “Nodes 49.66% 62.65% 56.16% All edges 31.51% 43.24% 37.38%”
- The main component ablation is narrow: it uses a random 200-scenario semantic sample rather than the full benchmark or all memory types.
  - Evidence: [b00083-61a3ab5e3e] “We conduct ablation experiments on a random 200 scenarios from the SE dataset”
- The paper explicitly states that the appendix ablation is not factorial, so it cannot isolate representation–propagation interaction effects.
  - Evidence: [b00168-60f51418fd] “it does not constitute a factorial test of representation and propagation.”
- The external benchmark protocol is static and single-turn, so it does not directly test the two-session QA1-writeback phenomenon central to DRM-Bench.
  - Evidence: [b00088-c389c1c979] “used the static single-turn protocol, Session 1 only”
- DUNE is substantially more expensive than BM25 in the reported pilot: it uses 11,149.76 input tokens per scenario versus 3,524.76 and has peak process-tree RSS of 1,736.08 MiB versus 758.44 MiB.
  - Evidence: [b00105-21d3a72e47] “Input tokens / scenario 11,149.76 3,524.76”; [b00105-21d3a72e47] “Pilot peak process-tree RSS (MiB) 1,736.08 758.44”
- The supplied blocks do not specify statistical confidence intervals, significance tests, or cross-seed variance for the main benchmark comparison.
  - Evidence: [b00074-a43de6b7c4] “Full results (%) on DRM.”; [b00076-d86c04dc88] “Experiments are shown in Table 3.”

## Reproducibility

**Status:** partial

The evaluation protocol is comparatively explicit, especially about method-specific stores, QA1 writeback, and session order. Reproduction remains partial because the supplied document blocks do not identify executable artifacts or complete experiment logs.

**Available artifacts**

- The supplied blocks specify the benchmark composition, evaluation chronology, model names, judge name, retrieval cutoff, DUNE weights, and optimization limits.
- The supplied blocks include metric definitions, an ablation table, sensitivity results, a cost profile, and a formal evaluation protocol.

**Missing pieces**

- No code repository, benchmark download, graph-construction implementation, model checkpoints, or run scripts are identified in the supplied blocks.
- No complete per-scenario predictions, random seeds for the main comparison, confidence intervals, or significance tests are supplied.
- The text gives implementation settings but not every parser, prompting, or judge-detail required for independent reproduction.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper frames downstream stale conclusions as a distinct maintenance problem and evaluates it with explicit source and derived probes.
- Usefulness: Potentially high for agent-memory systems because the benchmark measures whether a system revises generated conclusions rather than only retrieving updated source facts. Practical adoption is tempered by graph-extraction quality and reported cost.
- Confidence: medium
- Recommended action: read
- Rationale: The central problem is clearly specified and supported by controlled two-session evaluation, strong derived-update gains, ablations, error analysis, and cost measurements. Confidence is medium because edge annotation is weak, the main ablation is narrow, external evaluation is single-turn, and reproducibility artifacts are not identified in the supplied blocks.

## Uncertainties

- **How much of DUNE’s improvement comes from graph structure, the depends-on relation, or the propagation solver independently?** — The appendix compares selected variants but explicitly says it is not a factorial test.
  - Evidence: [b00168-60f51418fd] “it does not constitute a factorial test of representation and propagation.”
- **How robust are the reported gains to different answer-generation models and judge models?** — The main setup uses Qwen-Flash for generation and GLM-5.3 for evaluation, while sensitivity uses Claude Haiku 4.5.
  - Evidence: [b00066-a14b7096c5] “We uses Qwen-Flash for answer generation”; [b00066-a14b7096c5] “GLM-5.3 is used to evaluates the answer.”
- **Whether synthetic benchmark construction generalizes to naturally occurring long-term agent interactions.** — The benchmark is generated by GPT-5.6-sol and manually checked, while the central phenomenon depends on realistic dependencies and updates.
  - Evidence: [b00030-02383e65e6] “GPT-5.6-sol generates scenarios, which are manually checked.”
- **How performance changes when graph extraction errors are measured on the full benchmark rather than a small annotated sample.** — The reported edge annotation F1 is low and can directly affect propagation quality.
  - Evidence: [b00037-2b93002ded] “We extract 40 scenarios randomly”; [b00039-283abfcc3e] “All edges 31.51% 43.24% 37.38%”

## Open questions

- Can DUNE maintain its derived-update advantage on real conversational traces with noisy, incomplete, or conflicting provenance?
- What is the effect of replacing heuristic edge extraction with oracle dependency edges?
- How do accuracy, token cost, memory growth, and latency scale with graph size and update depth?
- Can the method support multiple sequential updates beyond the two-session evaluation protocol?
- Which components are necessary across episodic and procedural memory, where the reported gains differ substantially?

## Proposed AIDB experiments

- **Hypothesis:** Oracle dependency edges will substantially improve DerivedUpdate and reduce the gap between graph construction quality and downstream performance.
  - Baseline: DUNE with the paper’s extracted edges; additionally compare against DUNE with gold edges on the same scenarios.
  - Primary metric: DerivedUpdate accuracy, with edge precision/recall as a secondary metric.
  - Stop condition: Stop after evaluating the full DRM-Bench test set and report the experiment as inconclusive if the oracle-edge condition does not improve DerivedUpdate by at least 3 percentage points.
- **Hypothesis:** DUNE’s derived-update advantage persists across answer-generation and judging models rather than depending on Qwen-Flash and GLM-5.3.
  - Baseline: The reported Qwen-Flash generation and GLM-5.3 judge configuration.
  - Primary metric: Macro-average DerivedUpdate across at least three generation/judge configurations.
  - Stop condition: Stop if the method ranking reverses in two or more configurations or if DUNE’s macro-average DerivedUpdate advantage falls below 3 percentage points in every alternative configuration.
- **Hypothesis:** Explicit dependency propagation provides greater benefit as update depth increases.
  - Baseline: BM25 RAG and DUNE evaluated under the existing two-session protocol.
  - Primary metric: DerivedUpdate as a function of minimum intended reasoning depth and number of sequential updates.
  - Stop condition: Stop after matched scenarios at each depth have been evaluated; reject the hypothesis if DUNE shows no monotonic or statistically reliable advantage over BM25 as depth increases.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:36.555230+00:00`
- Document SHA-256: `3a3412d40c38868b9480336d01ad7e848235a74866ce3ad17acab69f39c494a5`
- Metadata SHA-256: `e2e813d318b1a2560e20fb9674f0e3fe88c5cfde94c6b57d9ac5410576c81fda`
- Blocks: 225
- Deterministic repair attempts: 0
