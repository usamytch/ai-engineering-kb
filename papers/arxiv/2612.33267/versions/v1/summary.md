# QMemBench: Benchmarking Query-Conditioned Agent Memory for Personalized E-Commerce

## Executive summary

QMemBench evaluates agent memory at the serving boundary rather than through downstream task outcomes. It pairs each query and history with a target containing historically supported, query-relevant information, then evaluates heterogeneous systems at parameter, semantic, slot, and preference-dimension levels. On the reported benchmark, Full Context leads parameter F1, semantic precision, and weighted slot score, while RAG leads slot F1; no method dominates all metrics. The benchmark contains 8,339 instances and 217,744 historical orders. A human audit reports 95.12% target accuracy on an audited subset, and an independent production protocol reports a 91.0% pass rate on sampled cases. Important validity threats remain: the dataset is not publicly released, target construction depends on observable orders, the human audit is not an inter-annotator agreement study, and structured scores depend partly on normalization.

## Problem

**Statement.** The paper addresses whether agent memory can directly serve information that is both supported by historical behavior and relevant to a current e-commerce query, rather than evaluating only downstream responses or task outcomes.

**Why it matters.** The authors argue that downstream outcomes combine memory with reasoning, search, recommendation, and execution, so success or failure does not isolate memory quality.

**Scope.** The study focuses on personalized instant-retail e-commerce using real-world order histories and queries, with heterogeneous memory systems compared at a common query-conditioned serving boundary.

## Method

For each user history and query, each system forms persistent memory with its native mechanism and retrieves query-conditioned memory. The served output is compared with a query-specific target containing the intersection of historically supported and query-relevant preferences.

### Key components

- Query-specific target memories restrict evaluation to information supported by history and relevant to the query. Evidence: “it contains only information that is supported by the user’s historical behavior and relevant to the current query.” [b00036-fe2f1a3ff0]
- A unified interface preserves native memory formation, storage, and retrieval while standardizing the final serving boundary. Evidence: “We preserve these native mechanisms and standardize only the evaluation boundary” [b00042-03831247ff]
- Evaluation combines parameter-level, raw-output semantic, slot-level, and preference-dimension analyses. Evidence: “Parameter-level metrics measure the recovery of fine-grained preference attributes” [b00045-dcde8abe8a]
- Target construction uses historical support and query relevance, with a default repeated-observation criterion and temporal decay. Evidence: “the default construction procedure requires a candidate preference to occur at least twice” [b00163-906b21c3ca]
- The study includes a human target audit and an independently developed production-side validation protocol. Evidence: “We therefore conduct a separate human audit” [b00089-346b5ad437] and “under an independently developed production-side protocol” [b00101-956f8f313b]

### Assumptions

- The target-memory construction procedure is an adequate operationalization of historically supported, query-relevant preference information; the paper reports a human audit but does not establish full agreement or universal validity. Evidence: “The audit is used as a target-quality assessment rather than an inter-annotator agreement study.” [b00237-266baad3c0]
- The final served memory is an appropriate common comparison boundary despite system differences. Evidence: “the benchmark evaluates the output of the complete memory system at its serving boundary.” [b00034-26aa322266]
- The shared normalizer is useful for structured diagnostics, but not error-free. Evidence: “we conduct a normalization fidelity audit” [b00283-d0024742c3]

## Main claims

- **The benchmark is designed to isolate memory-serving quality from downstream agent reasoning and execution.**
  - Evidence: [b00011-33b9f71176] “enabling memory quality to be assessed independently of subsequent agent reasoning and task execution.”; [b00007-c8cb3a976d] “Such outcomes jointly depend on memory, reasoning, search, recommendation, and execution”
- **QMemBench uses a real-world benchmark with query-specific target memories and preserves system-specific memory mechanisms.**
  - Evidence: [b00008-5c3a70e1e0] “It contains 8,339 benchmark instances covering 217,744 historical orders”; [b00008-5c3a70e1e0] “This formulation preserves system-specific memory formation, storage, and retrieval mechanisms”
- **The target memory is selective rather than a complete user profile.**
  - Evidence: [b00038-a31b1f6bde] “the target memory is conditioned on the current information need rather than intended to represent all persistent user attributes.”; [b00146-779723d513] “The target memory should therefore not be interpreted as a complete user profile.”
- **The evaluation compares five agent memory systems and two reference baselines under a common configuration.**
  - Evidence: [b00066-3514a69a00] “We evaluate five representative agent memory systems”; [b00068-cc9a0e2bb6] “We include two reference baselines.”; [b00072-e0e7992ca3] “We use Kimi-K3(Kimi-K3_L20D_v1.1)”
- **The paper reports complementary production-side evidence rather than treating the benchmark metrics as the only validation.**
  - Evidence: [b00101-956f8f313b] “The protocol is separate from our benchmark evaluation”; [b00429-4386cf250d] “91 satisfy the production-side passing criterion, corresponding to a pass rate of 91.0%.”

## Results

- **No evaluated method consistently dominates across all reported metrics. Full Context has the highest parameter F1, semantic precision, and weighted slot score, while RAG has the highest slot F1.**
  - Context: Overall query-conditioned memory-serving results.
  - Evidence: [b00077-3ef6a10477] “Full Context obtains the highest parameter F1 (0.6087), semantic precision (0.9074), and weighted slot score (0.6512), whereas RAG achieves the highest slot F1 (0.6206).”; [b00009-f24231775f] “no single evaluated method consistently dominates across all metrics”
- **Dedicated memory systems show uneven structured performance. Mem0 approaches the reference baselines on parameter F1 and weighted slot score, while LangMem has high parameter precision but substantially lower recall.**
  - Context: Interpretation of Table 3.
  - Evidence: [b00077-3ef6a10477] “Mem0 achieves a parameter F1 of 0.5997 and a weighted slot score of 0.6385”; [b00077-3ef6a10477] “LangMem attains the highest parameter precision (0.6591) but substantially lower parameter recall (0.5058).”
- **Performance varies across preference dimensions, with stronger results generally reported for specification preferences than for ordering habits; system strengths also differ by dimension.**
  - Context: Dimension-level F1 analysis.
  - Evidence: [b00086-4d76722d48] “Performance is generally stronger on specification preferences than on behavioral dimensions such as ordering habits.”; [b00087-6acc03deb0] “Mem0 achieves the highest score on dietary taboo and allergen information.”
- **The target-memory human audit reports high accuracy on the audited subset, but the audit evaluates reference quality rather than system performance.**
  - Context: Human validation of target memories.
  - Evidence: [b00090-20701a4b97] “The human audit yields an overall target accuracy of 95.12%”; [b00320-229a716d27] “this audit evaluates the quality of the benchmark’s evaluation references rather than the performance of any evaluated memory system.”
- **The independent production-side protocol reports a 91.0% pass rate on sampled benchmark cases, with coverage and sufficiency identified as comparatively weaker dimensions.**
  - Context: Production-side validation.
  - Evidence: [b00429-4386cf250d] “91 satisfy the production-side passing criterion, corresponding to a pass rate of 91.0%.”; [b00430-5298bbde95] “relevance, coverage, and sufficiency exhibit comparatively greater room for improvement.”

## Experimental evaluation

### Datasets

- QMemBench: real-world instant-retail order histories and user queries; 8,339 benchmark instances and 217,744 historical orders.
  - Evidence: [b00008-5c3a70e1e0] “It contains 8,339 benchmark instances covering 217,744 historical orders”
- The benchmark includes 93 empty-target cases to test whether systems refrain from irrelevant or unsupported personalization.
  - Evidence: [b00048-3cfdb8941b] “The benchmark also includes 93 instances with empty target memories”
- The target-memory audit samples 287 benchmark instances.
  - Evidence: [b00304-3766977921] “The audit contains 287 benchmark instances sampled from the constructed benchmark.”
- Production-side validation samples 100 benchmark cases.
  - Evidence: [b00401-fa1b54b582] “We sample 100 cases from our benchmark for production-side evaluation.”

### Baselines

- RAG retrieves query-relevant evidence from historical context without an agent-memory-specific formation and update mechanism.
  - Evidence: [b00068-cc9a0e2bb6] “We include two reference baselines. RAG (Lewis et al., 2020) retrieves query-relevant evidence from historical user context without applying an agent-memory-specific formation and update mechanism.”
- Full Context supplies the complete available history and selects query-relevant information from a comprehensive representation.
  - Evidence: [b00068-cc9a0e2bb6] “Full Context provides the complete available user history to the language model”

### Metrics

- Parameter-level precision, recall, and F1 measure fine-grained preference recovery.
  - Evidence: [b00325-9df905388b] “We compute micro-averaged precision, recall, and F1”
- Semantic evaluation measures support and recovery of information while allowing different surface forms.
  - Evidence: [b00334-c20686e488] “while allowing different expressions of the same underlying preference.”
- Slot-level precision, recall, F1, and a weighted score capture graded correspondence and serving errors.
  - Evidence: [b00355-b7ec16b714] “These relations are aggregated into slot-level precision, recall, F1, and a weighted score.”
- Dimension-level F1 is reported for specification, taste, brand, category, ordering habit, and dietary-taboo/allergen preferences.
  - Evidence: [b00362-685655f53a] “performance separately across the six preference dimensions used in the benchmark”
- Production-side evaluation uses relevance, coverage, fidelity, hallucination, sufficiency, and privacy.
  - Evidence: [b00402-6f9ef5410e] “along six dimensions: relevance, coverage, fidelity, hallucination, sufficiency, and privacy.”

### Ablations

- —

### Negative results

- No single evaluated method consistently dominates every metric.
  - Evidence: [b00009-f24231775f] “no single evaluated method consistently dominates across all metrics”
- Aggregate scores can obscure variation across preference dimensions.
  - Evidence: [b00083-e3d242069d] “Aggregate F1 scores may obscure substantial differences across preference types.”
- The shared normalizer does not guarantee identical error rates across heterogeneous representations.
  - Evidence: [b00280-e9bf9e29c7] “it does not guarantee identical normalization error rates across heterogeneous representations.”
- Production-side degradation is concentrated more in missing or insufficiently retrieved information than in factual inconsistency, unsupported information, or privacy failures.
  - Evidence: [b00104-5d3e6c70a2] “Most failures are associated with missing or insufficiently retrieved user information”; [b00104-5d3e6c70a2] “factual inconsistency, unsupported information, and privacy-related failures are less prominent.”


## Limitations

- Domain and population generalizability are limited because the benchmark focuses on personalized instant-retail e-commerce.
  - Evidence: [b00110-5235306363] “QMemBench currently focuses on personalized e-commerce in an instant-retail setting, which may limit its generalizability to other domains.”
- Targets depend on observable historical orders and may miss latent preferences or changing intentions.
  - Evidence: [b00110-5235306363] “may not fully capture users’ underlying preferences or evolving intentions.”
- The dataset is not publicly released because of privacy concerns, restricting independent reproduction on the original data.
  - Evidence: [b00112-6c13f2bd8f] “The dataset is not publicly released due to privacy concerns”
- Structured metrics may contain system-dependent normalization artifacts.
  - Evidence: [b00099-772bc70d39] “the normalization procedure may omit or distort part of that information.”; [b00283-d0024742c3] “we conduct a normalization fidelity audit”
- The semantic evaluation is based on an LLM judge and the reported results come from a single evaluation run rather than multiple random seeds.
  - Evidence: [b00378-ce7ffcc82c] “an automatic judge may introduce evaluation bias”; [b00397-807f4408db] “All reported results are obtained from a single evaluation run rather than averaged across multiple random seeds.”
- The target audit does not report inter-annotator agreement.
  - Evidence: [b00237-266baad3c0] “The audit is used as a target-quality assessment rather than an inter-annotator agreement study.”

## Reproducibility

**Status:** partial

Reproduction of the conceptual protocol and much of the experimental configuration is supported, but exact reproduction of the benchmark and production results is blocked by unavailable data and confidential production parameters. Evidence: “The dataset is not publicly released due to privacy concerns” [b00112-6c13f2bd8f]; “Implementation-specific parameters are omitted for confidentiality.” [b00101-956f8f313b]; “All reported results are obtained from a single evaluation run rather than averaged across multiple random seeds.” [b00397-807f4408db].

**Available artifacts**

- The paper specifies evaluated systems, baselines, common model configuration, package versions, several key parameters, adapters, normalization procedure, metric definitions, and production evaluation structure.
- The paper reports that detailed system-specific adapters are provided in Appendix B and gives package/configuration information in Table 6.

**Missing pieces**

- The benchmark dataset is not publicly released.
- The production-side implementation parameters, judge configuration, weights, thresholds, and implementation details are omitted for confidentiality.
- The paper does not provide evidence of multiple random-seed runs for the reported main evaluation.
- The supplied blocks do not state that executable code or complete adapter implementations are publicly released.

## AIDB assessment

- Novelty: The paper’s central contribution is a direct, query-conditioned memory-serving benchmark with a common output boundary for heterogeneous memory systems. The supplied text supports this as a distinct framing from downstream outcome evaluation.
- Usefulness: High for evaluating personalized agent memory because it separates historical support, query relevance, fine-grained recovery, graded slot correspondence, and dimension-specific behavior. The empty-target cases and independent production-side validation add practical coverage.
- Confidence: medium
- Recommended action: read
- Rationale: The empirical pattern is decision-relevant: reference baselines are competitive, no method dominates all metrics, and coverage/sufficiency remain production weaknesses. Confidence is medium because the dataset is unavailable, the target audit lacks inter-annotator agreement, the semantic judge may bias results, and one evaluation run is reported. Evidence: “no single evaluated method consistently dominates across all metrics” [b00009-f24231775f]; “The dataset is not publicly released due to privacy concerns” [b00112-6c13f2bd8f].

## Uncertainties

- **The extent to which the reported ranking is caused by memory mechanisms versus adapters, normalization, or other system-specific implementation choices is unresolved.** — The benchmark preserves native mechanisms but evaluates heterogeneous outputs through adapters and structured normalization; system-dependent measurement artifacts could affect comparisons.
  - Evidence: [b00081-226bf462ca] “without attributing errors to individual stages of memory formation, storage, or retrieval.”; [b00280-e9bf9e29c7] “it does not guarantee identical normalization error rates across heterogeneous representations.”
- **The reliability of the LLM-based semantic metric under alternative judges or repeated runs is not fully established by the supplied blocks.** — Semantic precision is a main reported metric, but the paper acknowledges possible automatic-judge bias and reports one run.
  - Evidence: [b00378-ce7ffcc82c] “an automatic judge may introduce evaluation bias”; [b00397-807f4408db] “All reported results are obtained from a single evaluation run rather than averaged across multiple random seeds.”
- **The benchmark’s validity outside instant-retail e-commerce is unresolved.** — Preference types, query patterns, order histories, and relevance judgments may differ in other domains and interaction modalities.
  - Evidence: [b00110-5235306363] “which may limit its generalizability to other domains.”
- **The sparse dietary-taboo/allergen dimension limits strong comparative conclusions for that category.** — Dimension-level rankings can be unstable when support counts are very small.
  - Evidence: [b00376-68f2e1b04f] “dietary-taboo-and-allergen instances are substantially sparser than the other dimensions.”

## Open questions

- How stable are the method rankings across independent samples, repeated runs, and alternative semantic judges?
- How much do adapter and normalization choices alter parameter- and slot-level rankings relative to raw semantic evaluation?
- Does QMemBench generalize to domains with richer temporal preference changes or non-purchase interactions?
- Can memory systems improve coverage and sufficiency without increasing unsupported or query-irrelevant personalization?

## Proposed AIDB experiments

- **Hypothesis:** The reported rankings are robust to evaluator randomness and semantic-judge choice.
  - Baseline: The paper’s current single-run evaluation with its common LLM judge.
  - Primary metric: Across-run standard deviation and rank correlation of parameter F1, semantic precision, slot F1, and weighted slot score.
  - Stop condition: Stop if repeated runs and judge variants produce materially different rankings or confidence intervals that overlap broadly enough to invalidate a stable ordering.
- **Hypothesis:** Normalization artifacts materially affect structured comparisons, while raw semantic rankings are more stable.
  - Baseline: The paper’s shared system-blind normalizer and current parameter/slot metrics.
  - Primary metric: Change in per-system rank and score after independently audited normalization, raw-output semantic evaluation, and manually verified structured subsets.
  - Stop condition: Stop if rank changes are negligible across all systems and metrics, supporting normalization robustness.
- **Hypothesis:** A retrieval strategy optimized for coverage and sufficiency can improve missing-information failures without increasing unsupported serving.
  - Baseline: The strongest reported reference baseline for each structured metric, plus the production-side service where available.
  - Primary metric: Joint change in slot recall, parameter recall, production-side coverage, sufficiency, hallucination, and privacy pass rates.
  - Stop condition: Stop if coverage or sufficiency gains are accompanied by a meaningful increase in unsupported, irrelevant, hallucinated, or privacy-violating outputs.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:44.947289+00:00`
- Document SHA-256: `c0dcab3a6f22b425537a5b10ecbd5b2fa315701952c7ba444bb48e9686a47432`
- Metadata SHA-256: `1626669a6f8aacd4e64649da982fd02c5fca568ded0e054a2694dec9329642ca`
- Blocks: 430
- Deterministic repair attempts: 0
