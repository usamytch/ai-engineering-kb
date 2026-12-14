# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval

## Executive summary

This paper proposes evidence spread, the minimum angular radius of a spherical cap covering all gold passages, as an instance-level difficulty axis for multi-evidence retrieval. It introduces SpreadRAG, a Wikipedia-based stress test with broad spread variation within each evidence count, and reports consistent recall degradation as spread increases. Dense single-vector retrievers degrade more sharply than sparse methods; distractor growth amplifies the effect. Query decomposition improves high-spread robustness, while reranking and fine-tuning yield limited or mixed gains. Downstream answer coverage tracks retrieval sensitivity, with missing source passages accounting for most omitted claims. The evidence is substantial, but benchmark construction and answer evaluation depend on LLM-generated and LLM-judged components, and compute-matched comparisons are not provided for query decomposition.

## Problem

**Statement.** Multi-evidence retrieval must retrieve several complementary passages within a fixed top-K budget, but a single query vector may not cover gold passages that occupy dispersed regions of embedding space.

**Why it matters.** The paper frames multi-hop retrieval as a set-coverage problem rather than ordinary single-document relevance. Failure to retrieve one required passage can leave the generator with incomplete evidence, making geometric dispersion potentially consequential for both retrieval and answer quality.

**Scope.** The study covers existing multi-hop benchmarks, the constructed SpreadRAG benchmark, dense and sparse retrievers, corpus-scale interventions, query decomposition, reranking, fine-tuning, and downstream answer claim coverage.

## Method

The authors define evidence spread geometrically, construct a controlled benchmark with spread variation within fixed evidence counts, and evaluate retrieval and answer-generation behavior across retrieval interfaces and corpus conditions.

### Key components

- Evidence spread is the minimum angular radius of a spherical cap containing all normalized gold-passage embeddings.
- SpreadRAG selects passage sets by embedding geometry, generates coherent multi-hop questions, and applies two-sided validation for unlabeled positives and invalid labeled evidence.
- Retrieval is evaluated with exact corpus scoring, multiple dense encoders, BM25, SPLADE, query decomposition, reranking, and fine-tuning.
- Downstream impact is measured through required-claim coverage under closed-book, retrieved-context, and gold-context conditions.

### Assumptions

- A complete gold set is an appropriate target for multi-evidence retrieval.
- The geometric spread of gold passages is a useful diagnostic even though actual recall also depends on query direction and distractor locations.
- The validation judges can identify unlabeled positives, unsupported labels, and wrong entity instances sufficiently well for benchmark auditing.
- Required-claim coverage is a meaningful proxy for whether retrieved evidence supports answer completeness.

## Main claims

- **Evidence spread measures the minimum geometric coverage burden imposed on one query vector, but spread alone does not determine retrieval failure because distractor competition and learned query direction also matter.**
  - Evidence: [b00038-32a6992d74] “It minimizes the largest angular deviation from the gold passages and is determined solely by their geometry.”; [b00053-494b123920] “Actual retrieval additionally depends on the learned query direction and distractor competition, so large spread is not by itself sufficient for retrieval failure.”
- **Existing multi-hop benchmarks show a negative spread–recall relationship, including when evidence count is held fixed, but have limited resolution in the high-spread regime.**
  - Evidence: [b00014-33c14418fe] “we observe a consistent negative relationship between spread and Recall@K within these datasets, including at fixed evidence count.”; [b00014-33c14418fe] “high-spread examples are sparse, spread levels are unevenly represented”
- **SpreadRAG is designed to provide controlled spread variation within each evidence count rather than reproduce the natural benchmark distribution.**
  - Evidence: [b00057-e1fe59a129] “it provides broad variation in ρ⁡(ℰq) (Eq. (2)) within each evidence count m=|ℰq|.”; [b00058-589240ae9a] “Passage selection uses neither query text nor retrieval outcomes”
- **Dense single-vector retrieval is more sensitive to spread than the tested sparse retrievers, supporting a representation-interface explanation beyond generic query difficulty.**
  - Evidence: [b00086-dab9707175] “Recall@20 drops by 0.48–0.70 for dense models”; [b00086-dab9707175] “compared with 0.22–0.26 for sparse models”; [b00087-8946e35205] “The substantially steeper decline for dense retrievers is consistent with single-vector compression being an important source of spread sensitivity”
- **Query decomposition reduces spread-related degradation, whereas reranking does not reliably improve high-spread coverage and can worsen it for a seven-subquery system.**
  - Evidence: [b00099-f88bc45f98] “QD(7) reduces low-spread recall to 0.818 but raises high-spread recall to 0.628.”; [b00100-482d504d71] “For QD(7), reranking increases mean Recall@20 from 0.675 to 0.699 but lowers high-spread recall from 0.628 to 0.554”
- **Fine-tuning improves average retrieval modestly and concentrates gains at higher spread, but leaves a substantial residual spread gap and causes regressions for a subset of test queries.**
  - Evidence: [b00104-65c2869eb3] “Mean Recall@10 increases from 0.527 to 0.545 with LoRA and to 0.560 with full fine-tuning.”; [b00104-65c2869eb3] “22–26% of test queries perform worse than with the frozen encoder.”
- **The downstream answer-level effect is primarily omission of content whose source passage was not retrieved, rather than unsupported generation.**
  - Evidence: [b00111-1c6a9c35d4] “A claim-weighted decomposition attributes 93–97% of the gold-to-retrieved coverage gap to missing source passages.”; [b00111-1c6a9c35d4] “only 0.6–1.9% of answers contain an unsupported claim.”

## Results

- **Across SpreadRAG and existing benchmarks, Recall@20 declines with evidence spread, and the relationship remains after analyzing each evidence count separately.**
  - Context: This is the central observational and controlled retrieval result.
  - Evidence: [b00079-7489db1d1f] “Figure 4 shows a consistent negative relationship between evidence spread and Recall@20 within each benchmark.”; [b00082-3bcd8af50a] “Recall@20 declines with spread for every m∈{2,…,7}”
- **The dense–sparse contrast is large: dense models lose 0.48–0.70 Recall@20 from the lowest to highest spread bin, while sparse models lose 0.22–0.26; sparse retrievers overtake dense models in the highest spread bins.**
  - Context: The comparison uses four dense retrievers and BM25/SPLADE on an equal-count percentile spread axis.
  - Evidence: [b00086-dab9707175] “Recall@20 drops by 0.48–0.70 for dense models”; [b00086-dab9707175] “compared with 0.22–0.26 for sparse models”; [b00086-dab9707175] “The sparse retrievers overtake all dense models in the highest spread bins.”
- **Increasing the corpus from 20K to 369K passages increases relative Recall@10 loss from 5% in the lowest-spread band to 52% in the highest; Nemotron-3-Embed-1B shows the same direction, from 1.3% to 39.0%.**
  - Context: Gold passages are retained while only distractors are subsampled, isolating corpus-scale competition.
  - Evidence: [b00091-f1c37c7ea5] “From 20K to 369K passages—an approximately 18× increase—the relative recall loss rises from 5% in the lowest-spread band to 52% in the highest.”; [b00091-f1c37c7ea5] “Nemotron-3-Embed-1B shows the same pattern, with losses increasing from 1.3% to 39.0%.”; [b00091-f1c37c7ea5] “Figure 7 shows that Recall@10 decreases across all spread bands as the corpus grows, but substantially more for high-spread queries.”
- **Query decomposition with seven subqueries trades low-spread performance for high-spread robustness: low-spread recall is 0.818 and high-spread recall is 0.628, reducing the low-to-high drop to 0.191.**
  - Context: The comparison is not compute-matched because QD(n) performs full-corpus searches for each subquery.
  - Evidence: [b00099-f88bc45f98] “QD(7) reduces low-spread recall to 0.818 but raises high-spread recall to 0.628.”; [b00099-f88bc45f98] “reduces the low-to-high drop from 0.401 to 0.191”
- **Under retrieved contexts, high spread reduces required-claim coverage for every tested retriever, while missing source passages explain 93–97% of the gold-to-retrieved coverage gap.**
  - Context: The answer-generation analysis uses top-10 retrieved passages and compares low- versus high-spread groups within evidence counts.
  - Evidence: [b00110-6d3fd82ffd] “Coverage declines under every retrieved condition.”; [b00111-1c6a9c35d4] “A claim-weighted decomposition attributes 93–97% of the gold-to-retrieved coverage gap to missing source passages.”

## Experimental evaluation

### Datasets

- SpreadRAG: 31,089 audited queries over a fixed 369,281-passage Wikipedia corpus; each query has m∈{2,…,7} gold passages from distinct articles.
  - Evidence: [b00058-589240ae9a] “The benchmark contains 31,089 queries over a fixed 369,281-passage corpus.”; [b00058-589240ae9a] “Each query is paired with m∈{2,…,7} gold passages drawn from distinct Wikipedia articles.”
- Existing multi-hop benchmarks used for naturalistic comparison include HotpotQA, WikiHop, 2WikiMultiHopQA, MuSiQue, HoVer, FanOutQA, and MultiHopRAG.
  - Evidence: [b00028-3259c6201b] “Representative datasets include HotpotQA (Yang et al. 2018), WikiHop (Welbl, Stenetorp, and Riedel 2018), 2WikiMultiHopQA (Ho et al. 2020), MuSiQue (Trivedi et al. 2022), and HoVer (Jiang et al. 2020).”; [b00166-2b016fc2fc] “it counts the queries from SpreadRAG, FanOutQA, HotpotQA, MuSiQue, and MultiHopRAG”
- Downstream answer generation is evaluated with Qwen3.6-27B and Gemma-4-31B-it under closed-book, retrieved-context, and gold-context conditions.
  - Evidence: [b00107-5a01f5565a] “fraction expressed by Qwen3.6-27B and Gemma-4-31B-it.”; [b00107-5a01f5565a] “Closed Book provides no context, each retrieved condition provides the top-10 passages”

### Baselines

- Dense single-vector retrieval with Qwen3-Embedding-4B is the default baseline; Nemotron-3-Embed-1B provides an encoder not used in benchmark construction.
  - Evidence: [b00075-9bb16c7b12] “Qwen3-Embedding-4B(Zhang et al. 2025) is the default dense encoder.”; [b00075-9bb16c7b12] “We replicate the main trends with Nemotron-3-Embed-1B(NVIDIA 2026), which was not used in benchmark construction”
- Sparse baselines are BM25 and SPLADE.
  - Evidence: [b00086-dab9707175] “We compare them with BM25 (Robertson and Zaragoza 2009) and SPLADE (Formal, Piwowarski, and Clinchant 2021).”
- Retrieval-interface baselines include Dense, Dense+Rerank, QD(3), QD(3)+Rerank, QD(7), and QD(7)+Rerank.
  - Evidence: [b00096-ea8be084dd] “Interface mean low high drop Dense 0.632 0.938 0.236 0.702 Dense+Rerank 0.629 0.934 0.246 0.688 QD (3 sub-q)”

### Metrics

- Primary retrieval metrics are Recall@K, with reported Recall@10 and Recall@20; MRR and nDCG are also evaluated.
  - Evidence: [b00033-e9830310a9] “We measure retrieval performance by”; [b00169-6fb61628f3] “Recall measures recovery of all required evidence passages; nDCG and MRR additionally weight their rank positions.”
- The geometric variable is evidence spread, defined as a minimum enclosing spherical-cap radius in the encoder embedding space.
  - Evidence: [b00036-908afec049] “We define evidence spread as the minimum angular radius of a spherical cap containing the complete gold set”
- The downstream metric is required-claim coverage, the fraction of one required claim per gold passage expressed in the answer.
  - Evidence: [b00107-5a01f5565a] “measure required-claim coverage, defined as the fraction expressed by Qwen3.6-27B and Gemma-4-31B-it.”; [b00227-561a3a53ea] “Required-claim coverage is the query-level fraction of these passage-aligned facts marked as stated.”

### Ablations

- Evidence-count control analyzes each m separately to test whether spread effects are explained by larger gold sets.
  - Evidence: [b00082-3bcd8af50a] “Figure 5 controls for this factor by analyzing each evidence count separately.”
- Corpus-scale ablation retains gold passages and subsamples only distractors at increasing corpus sizes.
  - Evidence: [b00089-a5eb337893] “retain all gold passages, and increase corpus size by subsampling only distractors.”
- Interface ablations compare one query vector, reranking, and three- versus seven-subquery decomposition.
  - Evidence: [b00094-4b891c83b4] “Dense issues one query vector, while Dense+Rerank rescores its top-100 candidates”; [b00094-4b891c83b4] “QD(n) generates n sub-queries”
- Fine-tuning ablations compare LoRA and full fine-tuning against the frozen Qwen3-Embedding-4B encoder.
  - Evidence: [b00102-fe02de6c2b] “LoRA (Hu et al. 2022), with rank 16 applied to attention projections, and full fine-tuning use the same multi-positive contrastive objective”

### Negative results

- Reranking has limited or mixed effects and lowers high-spread recall for QD(7).
  - Evidence: [b00100-482d504d71] “Reranking has limited or mixed effects.”; [b00100-482d504d71] “lowers high-spread recall from 0.628 to 0.554”
- Fine-tuning leaves a substantial spread-related gap, and a subset of test queries performs worse than with the frozen encoder.
  - Evidence: [b00104-65c2869eb3] “22–26% of test queries perform worse than with the frozen encoder.”; [b00105-deb09c9fc4] “The tested fine-tuning methods provide modest gains but leave a substantial spread-related gap.”
- Reducing the geometric cap radius alone does not translate into a comparably large recall improvement.
  - Evidence: [b00105-deb09c9fc4] “Full fine-tuning reduces the mean gold-set cap radius from 44.0∘ to 22.2∘, but Recall@10 improves by only 0.033.”


## Limitations

- The benchmark is constructed from Wikipedia passage sets and generated questions, so its controlled geometry may not represent the distribution or language of naturally occurring multi-hop information needs.
  - Evidence: [b00065-32de4df5e4] “Qwen3.5-27B generates one natural, self-contained question”; [b00060-6dea82f7c4] “We process the 20231101.en Wikipedia snapshot”
- Benchmark labels and downstream claim evaluations depend on automated judges, creating possible residual labeling or measurement error even after two-sided validation.
  - Evidence: [b00069-ce045ee138] “validate each query in both directions.”; [b00107-5a01f5565a] “A fixed Qwen3.6-27B judge evaluates the outputs”
- Query-decomposition comparisons are not compute-matched, so improved robustness cannot be interpreted as equal-efficiency superiority.
  - Evidence: [b00095-cd7d7bd42a] “Because QD(n) performs n full-corpus searches, these comparisons are not compute-matched.”
- Evidence spread is encoder-dependent in absolute angular units, requiring percentile normalization for cross-encoder comparisons.
  - Evidence: [b00075-9bb16c7b12] “For comparisons across encoders, we use equal-count spread percentiles to account for differences in absolute angular scale.”; [b00160-58c9d6cb53] “raw angular degrees are not compared across models”
- The supplied blocks do not report confidence intervals, statistical tests, repeated-run variance, or human agreement for the LLM-based benchmark and answer evaluations.
  - Evidence: [b00107-5a01f5565a] “A fixed Qwen3.6-27B judge evaluates the outputs”; [b00071-40ca44e024] “A query is discarded when either judge confirms an error.”

## Reproducibility

**Status:** partial

Reproduction of the high-level benchmark concept and main comparisons appears plausible from the documented setup, but exact end-to-end reproduction is not established by the supplied blocks. The dataset link is stated, while implementation and statistical-reporting details remain incomplete.

**Available artifacts**

- The paper identifies a released SpreadRAG dataset.
- The benchmark is described as containing per-query spread annotations.
- The supplied blocks include construction prompts and answer-evaluation prompts.
- The default corpus, query counts, evidence counts, encoders, retrieval interfaces, and several training split sizes are specified.

**Missing pieces**

- The supplied blocks do not provide executable code, exact preprocessing implementation, model checkpoints, full hyperparameter configurations, random seeds, or complete result files.
- The supplied blocks do not state human validation agreement or judge calibration results.
- The supplied blocks do not provide the numerical data underlying all plotted curves or the appendix correlation matrix.

## AIDB assessment

- Novelty: The paper presents evidence spread as an instance-level geometric difficulty axis and combines it with a benchmark designed to vary spread within fixed evidence counts. The supplied material supports a meaningful reframing of multi-evidence retrieval difficulty, though the strongest novelty claim is author-attributed rather than independently verified.
- Usefulness: High for retrieval evaluation and system diagnosis. Spread annotations can expose failures hidden by aggregate Recall@K, distinguish coverage limitations from reranking limitations, and motivate adaptive multi-query retrieval or corpus-scale stress testing.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, cross-encoder robustness checks, distractor-scaling experiment, interface comparisons, and downstream claim analysis form a coherent evidence chain. Confidence is moderated by reliance on generated and LLM-judged benchmark components, lack of compute-matched query-decomposition baselines, and incomplete statistical and implementation details in the supplied material.

## Uncertainties

- **The extent to which evidence spread causally explains retrieval difficulty rather than correlating with other semantic or lexical properties is not fully isolated.** — A geometric association can remain confounded by passage content, entity relations, or query-generation characteristics even after evidence-count control.
  - Evidence: [b00085-c25434fc51] “The spread–recall trend could reflect generic query difficulty rather than a limitation of single-vector retrieval.”
- **The reliability of generated questions and LLM validation judgments is not quantified with human agreement or independent adjudication in the supplied blocks.** — Label noise or systematic judge preferences could affect both the benchmark target and downstream coverage estimates.
  - Evidence: [b00069-ce045ee138] “Generated questions may introduce two complementary evidence-label errors.”; [b00107-5a01f5565a] “A fixed Qwen3.6-27B judge evaluates the outputs”
- **The operational tradeoff between robustness and retrieval cost is unresolved for multi-query methods.** — QD(7) improves high-spread recall but performs multiple full-corpus searches, so deployment value depends on latency and compute budgets.
  - Evidence: [b00095-cd7d7bd42a] “these comparisons are not compute-matched.”

## Open questions

- How much of the spread–recall relationship survives under human-validated queries and independently audited evidence labels?
- Can spread-aware training or routing improve high-spread recall without degrading low-spread performance or requiring full-corpus re-embedding?
- What accuracy–latency–memory tradeoff results when query decomposition is compared with single-vector retrieval under a fixed compute budget?
- Does evidence spread predict answer quality across generators and domains beyond Wikipedia?
- Can lexical overlap, passage length, entity count, and reasoning structure explain residual variation after conditioning on spread and evidence count?

## Proposed AIDB experiments

- **Hypothesis:** The spread–recall relationship persists after controlling for lexical overlap, passage length, entity density, query length, and reasoning structure.
  - Baseline: Qwen3-Embedding-4B Dense retrieval on SpreadRAG, stratified by evidence count as in the paper.
  - Primary metric: Within-stratum slope of Recall@20 versus evidence spread, with confidence intervals.
  - Stop condition: Stop if the spread coefficient is not negative in the prespecified controlled analysis or if its interval includes zero across most evidence-count strata.
- **Hypothesis:** A compute-matched query-decomposition system provides better high-spread Recall@20 than the single-vector baseline at equal retrieval and reranking cost.
  - Baseline: Dense and Dense+Rerank using the same Qwen3-Embedding-4B encoder and candidate budget.
  - Primary metric: High-spread Recall@20 at a fixed end-to-end compute or latency budget.
  - Stop condition: Stop if no decomposition budget beats Dense on high-spread Recall@20 without reducing overall Recall@20 beyond a prespecified tolerance.
- **Hypothesis:** Human-audited labels and answer claims preserve the reported relationship between retrieval sensitivity and downstream claim coverage.
  - Baseline: The paper's fixed Qwen3.6-27B validation and judge pipeline on the same sampled queries and contexts.
  - Primary metric: Difference in low-to-high spread required-claim coverage and the fraction of coverage gap attributable to missing source passages.
  - Stop condition: Stop if human adjudication reverses the direction of the low-to-high coverage difference or substantially changes the attribution conclusion.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:18.997149+00:00`
- Document SHA-256: `501db2266fcecefab435ea83e2f9e9f9c1563083d6619d9bcb46f1e6c7f6e7b7`
- Metadata SHA-256: `93ea6821bc46dc5fb7b5263ac40918076cfd12eee501b21dab241db54aee2393`
- Blocks: 231
- Deterministic repair attempts: 0
