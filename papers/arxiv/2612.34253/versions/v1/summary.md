# RepeatMem: Scope-Aware Retrieval for Scope-Complete Queries in Long-Horizon Agent Memory

## Executive summary

RepeatMem adds a materialized key-to-session index to existing agent-memory systems and resolves query-defined scopes through Boolean programs, posting-list expansion, logical-distance ranking, and rank fusion. Across three benchmarks and three memory systems, the paper reports consistent gains in Recall@10 and nDCG@10, with full-coverage gains in eight of nine settings. It also reports lower query-time cost than full-scan and improved downstream answer win rates. The strongest evidence is comparative, but the evaluation depends on LLM-generated keys and query programs, fixed output budgets, and an LLM-as-a-Judge outcome. The paper explicitly reports that fusion can displace native gold evidence and that the Boolean scope language cannot express ordering, numerical comparison, or relational constraints.

## Problem

**Statement.** The paper studies scope-complete queries: queries for which omitting any relevant session within the query-defined scope can change the valid answer. It identifies two retrieval challenges: relevant evidence may be omitted, and retrieved content may not reveal that omission.

**Why it matters.** The problem matters for aggregation and knowledge-update queries over long interaction histories, where evidence can be distributed across sessions and incomplete retrieval can produce an incorrect answer.

**Scope.** The work targets session-level retrieval for scope-complete queries in long-horizon agent memory. It excludes queries with no sufficient evidence and evaluates three benchmarks, three native agent-memory systems, and a full-scan reference.

## Method

RepeatMem is an attachable retrieval module that shifts scope resolution to write time. It builds a key-to-session index as sessions arrive, compiles each query into a restricted Boolean selection program over indexed keys, retrieves and ranks candidates from posting lists, and fuses the scope-aware ranking with the native memory ranking.

### Key components

- Memory update extracts short retrieval-anchor phrases from each incoming session and adds the session to the corresponding posting lists. Evidence: "RepeatMem then updates the corresponding session lists with st to produce ℐt."
- Query compilation uses a Python-like surface expression, parses it into a restricted AST, and maps permitted patterns to Boolean conjunction, disjunction, negation, or the empty set. Evidence: "RepeatMem then parses the expression into an AST and maps only predefined AST patterns to the corresponding constructs in Equation 1."
- Posting inference solves the Boolean program into truth cubes and expands candidates through the corresponding posting lists. Evidence: "posting inference consists of two stages. First, Solving πq identifies the conditions under which πq is satisfied and retrieves candidate sessions through the corresponding posting lists."
- Logic Ranking orders candidates by minimum Hamming distance to a satisfying assignment, with IDF over matched required keys as a tie-breaker. Evidence: "The distance d⁡(s,q) measures the minimum number of required or forbidden key conditions violated by a session."
- Denoising fuses the scope-aware ranking with the native ranking using rank fusion, allowing sessions absent from the native result to enter the final result. Evidence: "it promotes in-scope sessions and introduces sessions absent from the native result"

### Assumptions

- The indexed keys adequately represent query-relevant scope anchors. The paper states that the key generator extracts phrases that "may serve as retrieval anchors," so this is a design dependency rather than a guaranteed property.
- The LLM can compile natural-language queries into valid restricted expressions; invalid expressions are repaired once, but the supplied blocks do not report compilation-error rates or repair frequency.
- Session-level source mappings are an adequate evaluation unit even when AMLs consolidate information. The paper explicitly maps retrieved memory entries back to source sessions for evaluation.

## Main claims

- **RepeatMem is designed to avoid query-time full-history scanning by materializing reusable access paths over incoming sessions.**
  - Evidence: [b00033-863f0a1f68] “RepeatMem shifts scope resolution from query time to write time: it analyzes each session once as it arrives and materializes access paths”
- **The method is intended to recover evidence that cascading retrieval can irreversibly omit.**
  - Evidence: [b00010-69d33abbbc] “any session omitted from the initial candidate set becomes inaccessible to subsequent stages”; [b00042-dff02809bb] “every indexed session within the scope is reachable, including sessions that a cascading method might miss”
- **RepeatMem's retrieval signal is scope-aware rather than purely similarity-based.**
  - Evidence: [b00035-23ae7f4d9d] “a session is reachable by any query referencing one of its keys, regardless of its similarity rank”; [b00061-7624ad4643] “semantically similar sessions may rank highly without contributing to scope coverage”
- **The parser is designed to prevent generated expressions from executing arbitrary Python code.**
  - Evidence: [b00159-d7caca27fe] “The generated expression is never evaluated using Python eval or exec.”; [b00170-cd9397695c] “arbitrary attribute access, arithmetic expressions, comprehensions, imports, and arbitrary function calls have no corresponding parser rule”

## Results

- **Across all nine benchmark–baseline combinations, RepeatMem improved Recall@10 and nDCG@10, according to the paper's aggregate analysis.**
  - Context: This is the paper's main retrieval-quality claim across the three benchmarks and three native AML baselines.
  - Evidence: [b00081-99babdf079] “Recall@10 and nDCG@10 increase in all nine benchmark–baseline combinations, with average gains of 16.0 and 14.2 percentage points, respectively.”; [b00078-523741f28c] “Method LongMemEval BEAM MemBench R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10”
- **RepeatMem improved FC@10 in eight of nine benchmark–baseline combinations, with an average gain of 13.4 percentage points across the three benchmarks.**
  - Context: FC@10 measures whether all oracle documents are retrieved and is the most direct metric for scope completeness.
  - Evidence: [b00080-45e5489d3d] “RepeatMem improves FC@10 in eight of the nine benchmark–baseline combinations. Specifically, it improves FC@10 across LongMemEval, BEAM, and MemBench by an average of 13.4 percentage points.”; [b00078-523741f28c] “Method LongMemEval BEAM MemBench R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10”
- **The strongest table-level example is LightMem augmented with RepeatMem on MemBench: Recall@10 increased from 62.0 to 66.9, nDCG@10 from 65.0 to 70.9, and FC@10 from 21.7 to 27.1.**
  - Context: These values come from the MemBench columns of Table 2 for LightMem and LightMem plus RepeatMem.
  - Evidence: [b00078-523741f28c] “LightMem Fang et al. (2026) 96.4 91.0 93.4 62.7 50.9 50.1 62.0 65.0 21.7 + RepeatMem (ours) 98.4 95.6 96.8 63.7 51.5 52.1 66.9 70.9 27.1”; [b00078-523741f28c] “Method LongMemEval BEAM MemBench R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10 R@10 nDCG@10 FC@10”
- **RepeatMem inference took 1.2 seconds per query versus 13.1 seconds for full-scan, and the paper reports a 10.9× speedup; RepeatMem construction took 8.0 seconds per corpus.**
  - Context: The efficiency comparison uses a separate computation-time setup described in the paper.
  - Evidence: [b00086-fd71e4c8c9] “Full-Scan 0.0 sec 13.1 sec”; [b00086-fd71e4c8c9] “RepeatMem (ours) 8.0 sec 1.2 sec”; [b00088-45fce1a6ad] “RepeatMem reduces this cost to 1.2 seconds per query, providing a 10.9× speedup over full-scan.”
- **RepeatMem-attached systems achieved downstream win rates from 50.4% to 65.7%, and the paper reports an average win rate of 54.8%.**
  - Context: The outcome uses LLM-as-a-Judge with positional swapping of the baseline and RepeatMem-attached answer.
  - Evidence: [b00095-f2515127e2] “achieving win rate greater than 50% with an average of 54.8%”; [b00096-56e6d4f79a] “Mem0 65.7% 56.5% 51.2% A-Mem 57.0% 56.9% 50.5% LightMem 53.7% 51.3% 50.4%”

## Experimental evaluation

### Datasets

- LongMemEval: all 500 questions from the cleaned LongMemEval-S split; each original session is a retrieval document and each query has one to six oracle documents.
  - Evidence: [b00068-fd33eaccd3] “we use all 500 questions from the cleaned LongMemEval-S split, treating each original session as a retrieval document; each query has one to six oracle documents.”
- BEAM: a 100K-scale benchmark with 20 conversations and 400 questions; 45 queries without predefined oracle sessions were excluded from retrieval evaluation.
  - Evidence: [b00068-fd33eaccd3] “the 100K-scale benchmark containing 20 conversations and 400 questions”; [b00068-fd33eaccd3] “45 queries without predefined oracle sessions are excluded from retrieval evaluation.”
- MemBench: the aggregative slice of the FirstAgent view covering roles and events, yielding 1,000 questions.
  - Evidence: [b00068-fd33eaccd3] “the aggregative slice of the FirstAgent view in MemBench Tan et al. (2025), covering the roles and events branches (yielding 1,000 questions).”

### Baselines

- Native retrieval from Mem0, A-Mem, and LightMem, each compared with the same AML augmented by RepeatMem.
  - Evidence: [b00064-a5e798725d] “For each memory, we compare its native retrieval against the same AML augmented with RepeatMem.”
- Full-scan retrieval is used as a reference that examines all sessions.
  - Evidence: [b00077-17ce59051a] “full-scan retrieval as a reference that removes candidate omission by examining the entire sessions”
- Index-only, strict versus Hamming execution, and BM25-based retrieval/fusion are additional component or alternative comparisons.
  - Evidence: [b00100-6134c0124e] “we evaluate an additional baseline, Index-only”; [b00104-86b2307149] “Strict execution retrieves only sessions satisfying a truth cube, while Hamming-based execution also considers partial matches.”; [b00108-b5fd8abf84] “We compare RepeatMem with BM25”

### Metrics

- Retrieval metrics are Recall@10, nDCG@10, and full coverage FC@k, where full coverage tests whether all oracle documents are in the top-k set.
  - Evidence: [b00072-7b490ecf3e] “We evaluate retrieval using Recall@10 and nDCG@10. We additionally report full coverage”; [b00072-7b490ecf3e] “FC@k(q)=𝟙[Sq⊆Topk(S^q)].”
- The final retrieval budget is capped at ten or the native result size, whichever is smaller.
  - Evidence: [b00073-c97cb40fc7] “Bq=min⁡(10,|S^qnative|)”
- Downstream generation is evaluated with LLM-as-a-Judge using gpt-5-mini, with position swapping to reduce positional bias.
  - Evidence: [b00074-6667b334e6] “we employ LLM-as-a-Judge using OpenAI’s gpt-5-mini model”; [b00074-6667b334e6] “we run the baseline and the RepeatMem-attached baseline twice by swapping their positions”

### Ablations

- Index-only separates the contribution of the materialized index from LLM-based key selection.
  - Evidence: [b00100-6134c0124e] “This baseline uses the same index as RepeatMem but selects the same number of keys using an embedding model and ranks sessions by IDF.”
- The compiled-query execution ablation compares strict and Hamming-based execution, with and without IDF.
  - Evidence: [b00104-86b2307149] “Strict execution retrieves only sessions satisfying a truth cube, while Hamming-based execution also considers partial matches.”; [b00105-0d559761a5] “Strict w/o IDF 50.0 51.1 28.1 Strict w/ IDF 51.4 53.9 28.2 Hamming w/o IDF 58.2 58.6 35.4 Hamming w/ IDF (ours) 59.4 61.4 35.4”
- Fusion robustness compares RRF, CombSUM, and RBC against no fusion.
  - Evidence: [b00155-6bf3b38bb6] “We test the robustness of our denoising method to the fusion choice by comparing the default RRF with representative alternatives”

### Negative results

- FC@10 did not improve in all nine settings; the reported improvement occurred in eight of nine benchmark–baseline combinations.
  - Evidence: [b00080-45e5489d3d] “RepeatMem improves FC@10 in eight of the nine benchmark–baseline combinations.”
- The paper reports a fusion failure mode: fixed-budget RRF can displace native gold evidence, and in one BEAM example A-Mem retained only one of two gold documents after fusion.
  - Evidence: [b00189-4a202ae6f4] “A-Mem retrieves both gold documents natively but retains only one after fixed-budget RRF fusion”
- RepeatMem was not uniformly superior to BM25 on every benchmark in the reported average nDCG@10 comparison: BM25 was higher on BEAM, while RepeatMem was higher on MemBench.
  - Evidence: [b00109-7d09e5cc3d] “BM25 84.3 47.1 31.2 RepeatMem 86.2 39.5 58.5”


## Limitations

- The Boolean scope language cannot directly express ordering, numerical comparison, or relational constraints, limiting the class of scopes represented by the method.
  - Evidence: [b00119-fa0410797e] “does not directly express richer predicates such as ordering, numerical comparison, or relational constraints.”
- Fusion is not guaranteed to preserve all native evidence under a fixed output budget.
  - Evidence: [b00189-4a202ae6f4] “The current denoising stage also does not guarantee monotonic preservation of native evidence.”
- The method creates privacy risks by materializing key-to-session associations that can link fragmented sensitive information.
  - Evidence: [b00121-01673199df] “it may make sensitive information easier to identify or infer by linking otherwise fragmented memory contents.”
- The supplied blocks do not report statistical uncertainty, confidence intervals, significance tests, or repeated-seed variability for the main retrieval tables.
  - Evidence: [b00079-852a8665ec] “Table 2: Retrieval performance (%) on three agent memory datasets.”

## Reproducibility

**Status:** partial

Reproducibility is partial: the paper identifies a code artifact and describes the experimental setup at a useful level, but the supplied material lacks versioned execution details and uncertainty reporting needed for an independently auditable reproduction.

**Available artifacts**

- The paper states that code is available at github.com/asmath472/RepeatMem.
- The paper provides prompts for key generation, query compilation, full-scan, generation, and judging in the appendix.
- The paper specifies principal models, embedding models, fusion method, datasets, and evaluation metrics.

**Missing pieces**

- The supplied blocks do not provide the repository contents, commit or release identifier, environment specification, dependency versions, or exact command lines.
- The supplied blocks do not report key-generation failure rates, query-compilation repair rates, or the number of rejected expressions.
- The supplied blocks do not provide per-query results, variance estimates, or statistical tests.
- The supplied blocks do not fully expose the prompt text; they only state that prompts are provided in appendix sections A.6 and A.7.

## AIDB assessment

- Novelty: The central design contribution is a clear shift from query-time scope discovery to write-time materialized key-to-session access paths, combined with Boolean scope compilation and partial-match ranking. The supplied evidence supports this as a distinct systems design, but does not establish novelty against literature beyond the comparisons included in the paper.
- Usefulness: High for agent-memory workloads requiring complete retrieval across distributed sessions. The paper reports improvements in conventional retrieval, full coverage, downstream judged answers, and query-time efficiency, while also exposing a concrete fusion failure mode.
- Confidence: medium
- Recommended action: read
- Rationale: The empirical pattern is broad and includes baselines, ablations, efficiency, storage, downstream evaluation, and qualitative cases. Confidence is tempered by dependence on LLM-generated indexing/query programs, fixed-budget fusion that can remove native gold evidence, incomplete uncertainty reporting, and a scope language that excludes richer predicates.

## Uncertainties

- **How often does LLM key generation fail to expose an anchor needed for a scope-complete query?** — The method's candidate reachability depends on indexed keys, but the supplied blocks do not quantify key recall or key-generation errors.
  - Evidence: [b00036-3f3e6c1fc5] “a key generator G⁡(st) extracts short phrases that may serve as retrieval anchors”
- **How reliable is query compilation across unseen query formulations and larger indexes?** — Compilation examines indexed keys and invalid expressions receive one repair attempt, but compilation success and repair statistics are not reported.
  - Evidence: [b00046-b998db7d15] “the LLM is prompted once to repair invalid expressions”
- **Does the fixed output budget systematically trade newly recovered scope evidence against already retrieved native evidence?** — The paper documents a concrete non-monotonic fusion failure, so aggregate gains may conceal per-query regressions.
  - Evidence: [b00189-4a202ae6f4] “fusion can occasionally displace already retrieved evidence when the output budget is fixed.”
- **How well does the approach generalize to scopes requiring ordering, arithmetic, or relations?** — These are explicitly outside the current representation and may be common in temporal or analytical queries.
  - Evidence: [b00119-fa0410797e] “does not directly express richer predicates such as ordering, numerical comparison, or relational constraints.”

## Open questions

- What is the end-to-end effect of key-generation precision and recall on full coverage?
- Can fusion preserve high-confidence native evidence while still adding missing scope evidence under the same budget?
- How does performance change when queries contain ordering, numerical comparison, or relational constraints?
- What are the latency and storage curves as corpus size and index-key vocabulary grow?
- How sensitive are the reported gains to model choice, prompt wording, and random seeds?

## Proposed AIDB experiments

- **Hypothesis:** A monotonic fusion policy that reserves high-confidence native evidence will reduce regressions without materially lowering full coverage.
  - Baseline: Current fixed-budget RRF fusion between native retrieval and RepeatMem candidates.
  - Primary metric: Per-query FC@10 and native-gold retention rate, reported with paired win/loss counts.
  - Stop condition: Stop if the proposed policy does not improve native-gold retention while preserving or improving mean FC@10 across all three benchmarks.
- **Hypothesis:** Key-generation recall is a principal bottleneck, and adding controlled key-generation supervision or a larger candidate-key budget will improve scope completeness.
  - Baseline: The paper's default gpt-5-mini key generator and current key-selection configuration.
  - Primary metric: FC@10, plus oracle-key recall measured against gold-session scope anchors.
  - Stop condition: Stop if FC@10 does not improve over the baseline or if index storage and update latency exceed predefined deployment budgets.
- **Hypothesis:** Extending the selection language with ordering and numerical predicates will improve retrieval for queries whose scope cannot currently be represented as Boolean key combinations.
  - Baseline: Current Boolean-only RepeatMem on a curated evaluation set containing ordering, numerical-comparison, and relational queries.
  - Primary metric: Full coverage and answer accuracy on the extended-query subset.
  - Stop condition: Stop if the extended language fails to improve full coverage or introduces unacceptable compilation-error or unsafe-expression rates.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:45.872335+00:00`
- Document SHA-256: `8c5d3bb3083ffb3e557d9651de4bc8b1e2e4389cd04308c9bf2a9e6412336e33`
- Metadata SHA-256: `e9f08038bfd19bb37b536a3a214b0828b2deda53e1ed98ad351ccc74cf466b1c`
- Blocks: 193
- Deterministic repair attempts: 0
