# IMPRINT: Rethinking Retrieval for Long-Term Conversational Agent Memory

## Executive summary

IMPRINT argues that dense cosine retrieval, rather than memory organization, limits long-term conversational recall because mean pooling dilutes rare user-specific identifiers. It replaces this bottleneck with IDF- and session-specificity-weighted exact token matching backed by an incremental Token Profile Table, plus optional online consolidation. The paper proves a length-independent sparse margin under its theoretical model and reports strong controlled results on LoCoMo and LongMemEval. IMPRINT leads the listed memory baselines on retrieval and nearly all generation metrics, but lexical mismatch, temporal/open-domain reasoning, fixed English tokenization, and reliance on a simplified dense model remain important validity threats.

## Problem

**Statement.** The paper studies retrieval for long-term conversational-agent memory, where a query must identify relevant sessions before answer generation. It frames the central problem as loss of rare, user-specific identifiers in mean-pooled dense embeddings.

**Why it matters.** The authors argue that personal memory quality increasingly determines user experience as interaction histories grow, and that dense retrieval dilutes the rare token signals needed for recall.

**Scope.** The method and experiments concern session retrieval and downstream answer generation on LoCoMo and LongMemEval, with nested LongMemEval subsets for scaling. The theoretical comparison is specifically between imprint scoring and mean-pooled dense scoring; the paper explicitly treats the BM25 granularity effect as empirical.

## Method

IMPRINT represents each token in an incremental Token Profile Table containing document frequency, session incidence, consolidation count, and co-occurrence neighborhood. It scores sessions by IDF- and session-specificity-weighted exact token overlap, optionally blends this score with turn-level dense retrieval, and uses the same table to drive online consolidation of repeated context for generation.

### Key components

- Token Profile Table: a single structure serves as the retrieval inverted index and the statistical driver of memory consolidation.
- Imprint-following score: query tokens contribute through rarity-weighted exact overlap with session term frequencies; common tokens receive zero IDF weight when present in every session.
- Optional dense complement: turn-level Contriever embeddings are max-pooled to sessions and blended with normalized imprint scores using a fixed coefficient.
- Online consolidation pool: near-duplicate entries are merged using IDF-weighted token states; pruning uses retrieval weight, consolidation count, and co-occurrence richness.
- Filter–generate pipeline: consolidated memory units are placed before raw retrieved sessions, while the generation prompt is shared with baselines apart from the exposed pool block.

### Assumptions

- The theoretical model uses blocks of independent background tokens and a planted rare identifier; it deliberately omits semantic structure and encoder anisotropy.
- Exact subword overlap is available because all reported results use the Contriever WordPiece tokenizer.
- The theoretical dense result concerns mean pooling; max or attention pooling is discussed as outside the main comparison.
- The evaluation uses fixed hyperparameters across datasets and reports no dataset-specific tuning.

## Main claims

- **The paper's central thesis is that the retrieval primitive, not the memory structure, is the main bottleneck for personal recall because dense embeddings average away rare identifiers.**
  - Evidence: [b00007-3fea1e62a9] “The unresolved issue is therefore not the structure of memory but its retrieval primitive: however elaborately memory is organized, the final ranking step dilutes the rare token signals on which recall depends.”
- **IMPRINT reframes recall as following rare-token imprints to their source sessions and implements this with an IDF-weighted exact-token score.**
  - Evidence: [b00008-e49ddb3218] “treat each rare token as an imprint, a distinctive trace that points to the original session”; [b00008-e49ddb3218] “scores sessions by IDF-weighted exact-token overlap with the query”
- **The Token Profile Table is incrementally updated and past sessions are not reprocessed.**
  - Evidence: [b00030-d2af283e08] “Construction is strictly incremental: past sessions are never reprocessed.”
- **The theorem states that imprint scoring retains a positive separation margin independent of retrieval-unit length, while the dense margin decreases with length under the stated model.**
  - Evidence: [b00077-92b9171d88] “sImp​(q,u+)−sImp​(q,u−)≥w⁡(t⋆)​log⁡2> 0for every ​L”; [b00079-1696d1e538] “𝔼[sdense(q,u+)−sdense(q,u−)]=1L(1+O(d−1/2))”; [b00080-baf06dedfc] “the margin-to-noise ratio of the dense rule is Θ⁡(d/L) and decreases with the unit length”
- **The authors state that consolidation affects generation context rather than retrieval ranking.**
  - Evidence: [b00056-81d6976daf] “consolidation never changes the ranking: κ enters only the retention weight”

## Results

- **On LoCoMo, IMPRINT reports 74.42 Recall@3 and 21.60 QA-F1, exceeding the strongest listed memory baseline by +13.90 Recall@3 and +3.92 QA-F1.**
  - Context: Main Table 1 comparison under the unified evaluation pipeline.
  - Evidence: [b00084-5a8fc6cd40] “IMPRINT 74.42 76.97 80.77 79.98 87.76 82.22 21.60”; [b00084-5a8fc6cd40] “Δ +13.90 +14.64 +10.08 +12.99 +5.74 +11.33 +3.92”; [b00084-5a8fc6cd40] “Retrieval Generation Method R@3 N@3 R@5 N@5 R@10 N@10 F1”
- **On LongMemEval, IMPRINT reports 66.81 Recall@3 and 18.68 QA-F1, with a +15.75 Recall@3 and +1.83 QA-F1 gain over the strongest listed memory baseline.**
  - Context: Main Table 1 comparison on the longer-haystack benchmark.
  - Evidence: [b00084-5a8fc6cd40] “IMPRINT 66.81 74.66 77.02 77.96 84.04 80.08 18.68”; [b00084-5a8fc6cd40] “Δ +15.75 +13.30 +13.40 +11.89 +7.02 +10.62 +1.83”; [b00084-5a8fc6cd40] “Retrieval Generation Method R@3 N@3 R@5 N@5 R@10 N@10 F1”
- **Against turn-level Contriever under the identical pipeline, IMPRINT gains +21.94 Recall@3 and +5.07 QA-F1 on LoCoMo, but only +1.92 Recall@3 and +0.15 QA-F1 on LongMemEval.**
  - Context: Controlled comparison with the strongest training-free dense alternative listed by the paper.
  - Evidence: [b00316-7c36ba2d16] “IMPRINT 74.42 21.60 66.81 18.68 Δ +21.94 +5.07 +1.92 +0.15”; [b00084-5a8fc6cd40] “Retrieval Generation Method R@3 N@3 R@5 N@5 R@10 N@10 F1”
- **The granularity study supports the paper's proposed mechanism: imprint scoring changes by +1.1 on LoCoMo and −3.2 on LongMemEval when moving from session to turn units, while dense scoring gains +4.0 and +29.6 Recall@3.**
  - Context: Same-tokenizer comparison crossing scoring rule with session-versus-turn segmentation.
  - Evidence: [b00095-adffc745ae] “Imprint weighting alone reaches 72.4 / 60.2 R@3 from a session-level index”; [b00095-adffc745ae] “moves by only +1.1 / −3.2 when the unit shrinks to a turn”; [b00095-adffc745ae] “turn-level units gain dense scoring +4.0 / +29.6”; [b00084-5a8fc6cd40] “Retrieval Generation Method R@3 N@3 R@5 N@5 R@10 N@10 F1”
- **Removing all weighting reduces LoCoMo R@1 from 57.05 to 31.92, while removing only session specificity costs 1.0; pure imprint scoring reaches 72.2 Recall@3 on LoCoMo and dense-dominant mixing at α=0.7 drops 6.5 points.**
  - Context: Ablations of weighting and sparse–dense mixing.
  - Evidence: [b00099-d9874891d8] “Removing all weighting (uniform) collapses R@1 by 25.1 (57.05→31.92); removing only session specificity costs 1.0”; [b00100-fadec9c73b] “Pure imprint-following (α=0) already achieves R@3 =72.2 on LoCoMo”; [b00100-fadec9c73b] “dense-dominant mixing (α=0.7) drops 6.5 points”; [b00084-5a8fc6cd40] “Retrieval Generation Method R@3 N@3 R@5 N@5 R@10 N@10 F1”

## Experimental evaluation

### Datasets

- LoCoMo: 27 sessions per conversation in the main description; the appendix reports 10 conversations, 27.2 sessions per conversation, and 1,986 QA pairs.
  - Evidence: [b00088-e5f2c661ae] “LoCoMo (Maharana et al., 2024) (27 sessions per conversation)”; [b00332-5d66ca75ff] “LoCoMo 10 27.2 11.1 ∼806 0.22M 1,986”
- LongMemEval: about 500 sessions per question, with 500 conversations/questions in the corpus summary; 30 abstention questions are excluded from retrieval metrics.
  - Evidence: [b00088-e5f2c661ae] “LongMemEval (Wu et al., 2025a) (about 500 sessions per question)”; [b00088-e5f2c661ae] “its 30 abstention questions are excluded from retrieval metrics”; [b00332-5d66ca75ff] “LongMemEval 500 502 5.2 ∼2,214 114M (1.1M per question) 500”

### Baselines

- The unified memory-system comparison includes Contriever, RecurSum, MPC, SeCom, MemGAS, HippoRAG 2, RAPTOR, and A-Mem; session-level BM25 and turn-level retrievers are also evaluated.
  - Evidence: [b00089-00fe5bfe1c] “session-level Contriever”; [b00089-00fe5bfe1c] “HippoRAG 2”; [b00089-00fe5bfe1c] “session-level BM25”
- Turn-level Contriever, turn-level BM25, and a BM25 + Contriever hybrid are compared under the same tokenizer, units, top-3 protocol, and generation pipeline.
  - Evidence: [b00320-f0616756f8] “turn-level Contriever 52.48 / 16.53 and 64.89 / 18.53; turn-level BM25 72.21 / 20.00 and 58.51 / 18.00; the BM25 + Contriever hybrid”
- SPLADE v2 and ColBERTv2 are reported as reference points rather than baselines because they are trained specifically for retrieval.
  - Evidence: [b00320-f0616756f8] “We do not treat them as baselines, since they are trained specifically for retrieval”

### Metrics

- Retrieval metrics are Recall@k and NDCG@k for k in {3,5,10}; generation metrics are QA-F1, BLEU-4, ROUGE-1, ROUGE-L, and BERTScore.
  - Evidence: [b00090-bcd592f929] “Retrieval: Recall@k and NDCG@k for k∈{3,5,10}. Generation: QA-F1 (F1), BLEU-4 (B-4), ROUGE-1 (R-1), ROUGE-L (R-L), BERTScore (BS).”
- The evaluation protocol reports Recall@k (all) as the primary retrieval metric and derives generation scores from the same answer strings using documented implementations.
  - Evidence: [b00262-beea6dd9d4] “We report Recall@k (all) as the primary retrieval metric”; [b00264-f658a749b4] “All generation scores are computed by generation.py from the same answer strings”

### Ablations

- Weight-formula ablations remove all weighting, remove session specificity, or use the four-factor relational weight at retrieval.
  - Evidence: [b00098-4fde69ac2b] “We isolate three design choices: the weight formula, the dense–sparse mixing α, and per-category retrieval patterns.”; [b00099-d9874891d8] “Removing all weighting (uniform) collapses R@1”
- Mixing ablations compare pure imprint scoring, the fixed α=0.3 configuration, and dense-dominant α=0.7.
  - Evidence: [b00100-fadec9c73b] “Pure imprint-following (α=0) already achieves R@3 =72.2 on LoCoMo”; [b00100-fadec9c73b] “dense-dominant mixing (α=0.7) drops 6.5 points”
- Context-assembly ablations hold retrieval, raw session context, prompts, and generator fixed while varying the Memory Units block.
  - Evidence: [b00304-476b06f0dc] “with the retrieval ranking, the raw session context, the prompts, and the generator held fixed”

### Negative results

- IMPRINT is less effective under lexical mismatch: its Recall@3 falls from 74.47 to 52.11 with aliases/abbreviations and to 58.61 with paraphrases.
  - Evidence: [b00296-6b936f35c9] “Original 74.47”; [b00296-6b936f35c9] “Alias / abbreviation 52.11 (-22.36)”; [b00296-6b936f35c9] “Paraphrase 58.61 (-15.86)”
- Temporal and open-domain questions remain difficult; the paper states that open-domain questions require reasoning beyond entity matching.
  - Evidence: [b00101-36a17d34e9] “Temporal questions reach 16.1 F1, while open-domain questions remain challenging because they require reasoning over retrieved evidence beyond entity matching.”
- Every retriever loses 18–21 Recall@3 from 50 to 500 sessions, so scaling remains difficult even though IMPRINT retains the reported ordering advantage.
  - Evidence: [b00104-509f9c7eae] “Every retriever we run loses 18–21 Recall@3 from 50 to 500 sessions”
- Consolidated context hurts LongMemEval in one context-assembly comparison, where the chosen consolidated-only rule reports 18.41 QA-F1 versus 18.63 for sessions only.
  - Evidence: [b00306-272cd656eb] “None (sessions only) 20.77 18.63”; [b00306-272cd656eb] “Consolidated only (de≥1), depth order, cap 60 (ours) 21.57 18.41”


## Limitations

- The theoretical dense analysis uses a bag-of-random-vectors model without semantic structure or encoder anisotropy, and the paper says its constants are not predictive.
  - Evidence: [b00086-6099317bb2] “The model deliberately omits semantic structure and encoder anisotropy”; [b00201-280c71fabb] “the model’s constants are not predictive”
- The reported method depends on exact subword overlap and makes no robustness claim across tokenizers; all results use the Contriever WordPiece tokenizer.
  - Evidence: [b00199-26617d4a2f] “We make no robustness claim across tokenizers.”; [b00199-26617d4a2f] “All results use the Contriever WordPiece tokenizer”
- Training-based retrievers may retain a recall advantage, and the paper reports a 1.5–4 point Recall@3 edge for SPLADE v2 and ColBERTv2 reference runs.
  - Evidence: [b00114-474d06264f] “retrievers trained for retrieval (SPLADE, ColBERTv2) may keep a recall edge”; [b00320-f0616756f8] “they retain a 1.5–4 point Recall@3 edge”
- The Token Profile Table preserves rare identifiers verbatim, creating personally identifying-data and surveillance risks in deployment.
  - Evidence: [b00120-63c3654481] “a deployed Token Profile Table is personally identifying data”; [b00351-efe6967ee9] “an adversary who exfiltrates the table can recover identifying details with high fidelity”
- The paper's strongest significance analysis is reported on LoCoMo, while the supplied blocks do not provide an equivalent paired significance analysis for LongMemEval.
  - Evidence: [b00310-ab1567b21e] “We report this analysis on LoCoMo (n=1,974 distinct questions”; [b00093-fad3e6d439] “every LoCoMo gain over MemGAS re-run under our pipeline is significant at p<10−4”

## Reproducibility

**Status:** strong

The paper provides unusually complete procedural documentation: deterministic retrieval, fixed hyperparameters, algorithms, prompts, evaluation definitions, dataset processing, software versions, and named scripts are stated. Reproducibility is therefore strong at the documentation level, but artifact availability cannot be independently verified from the supplied blocks.

**Available artifacts**

- Supplementary code including retrieval.py and generation.py.
- Baseline runner for sparse and late-interaction comparisons.
- Algorithms 1 and 2, complete hyperparameter table, prompts, evaluation protocol, and dataset-processing documentation.
- Reported software versions and compute-budget details.

**Missing pieces**

- The supplied blocks do not include the repository contents, dataset files, model checkpoints, or run logs.
- The supplied blocks do not expose the exact scripts or commit/version identifiers needed to independently verify the implementation artifact.

## AIDB assessment

- Novelty: High. The paper combines a clear imprint-following framing, rarity- and session-specificity-weighted exact matching, and a shared Token Profile Table for retrieval and consolidation.
- Usefulness: High for conversational memory workloads dominated by repeated rare identifiers, especially where CPU-only query-time retrieval and incremental indexing matter. Usefulness is lower for lexical mismatch, temporal reasoning, and open-domain evidence synthesis.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence supports a substantial and controlled retrieval improvement over listed memory systems, including matched-pipeline comparisons and ablations. Confidence is moderated by the simplified theoretical model, dependence on a fixed English tokenizer, limited significance reporting outside LoCoMo, and the lack of independently inspectable artifacts in the supplied material.

## Uncertainties

- **How well does imprint-following transfer to multilingual or adaptive-tokenizer settings?** — The method's signal depends on exact subword overlap, and the paper explicitly makes no cross-tokenizer robustness claim.
  - Evidence: [b00199-26617d4a2f] “Changing the tokenizer changes which strings are imprints.”; [b00199-26617d4a2f] “We make no robustness claim across tokenizers.”
- **How much of the observed advantage persists against retrieval-trained systems under the same memory-specific protocol?** — The paper reports trained retrievers only as reference points and says they retain a Recall@3 edge.
  - Evidence: [b00320-f0616756f8] “We do not treat them as baselines, since they are trained specifically for retrieval”; [b00320-f0616756f8] “they retain a 1.5–4 point Recall@3 edge”
- **Whether the consolidation pool is broadly beneficial on realistic long-horizon assistant data remains unresolved.** — The pool improves LoCoMo but has limited or negative effect in LongMemEval, where merges are rarer and duplication is more common.
  - Evidence: [b00304-476b06f0dc] “but hurts on LongMemEval, where merging is rarer”; [b00304-476b06f0dc] “where consolidation is essentially inactive”
- **Whether the theorem's length dependence predicts real dense retrievers beyond mean pooling is uncertain.** — The analysis omits semantic structure and anisotropy and states that its constants are not predictive.
  - Evidence: [b00201-280c71fabb] “The bag-of-random-vectors model isolates one mechanism, dilution by mean pooling”; [b00201-280c71fabb] “the model’s constants are not predictive”

## Open questions

- Can adaptive, multilingual, or normalization-aware tokenization preserve rare identifiers without sacrificing exact-match precision?
- How does IMPRINT compare with SPLADE, ColBERTv2, or other trained retrievers when all systems use the same memory units, prompts, generator, and evaluation harness?
- Can query expansion or entity linking recover aliases and paraphrases without substantially increasing false positives?
- What privacy guarantees, deletion semantics, and access controls are required when the Token Profile Table stores identifiers verbatim?
- How should retrieval combine rare-entity matching with temporal and open-domain reasoning?

## Proposed AIDB experiments

- **Hypothesis:** IMPRINT's advantage over trained retrievers will shrink but remain positive when all methods use the identical turn-level units, top-3 protocol, generator, and prompts.
  - Baseline: Turn-level SPLADE v2 and ColBERTv2 under the same pipeline as IMPRINT and turn-level Contriever.
  - Primary metric: Recall@3 and QA-F1 on LoCoMo and LongMemEval, with paired per-question confidence intervals.
  - Stop condition: Stop if IMPRINT's Recall@3 lead is below 1 point on both benchmarks or if the comparison cannot reproduce identical pipeline conditions.
- **Hypothesis:** A multilingual or adaptive tokenizer can improve lexical-mismatch robustness without reducing original-query retrieval.
  - Baseline: Contriever WordPiece IMPRINT with α=0.3.
  - Primary metric: Recall@3 on original, alias, abbreviation, paraphrase, typo, and multilingual query sets, plus QA-F1.
  - Stop condition: Stop if the candidate tokenizer improves perturbed-query Recall@3 by less than 5 points while reducing original-query Recall@3 by more than 1 point.
- **Hypothesis:** A query-time hybrid that adds controlled alias/paraphrase expansion will recover lexical-mismatch losses while preserving rare-token precision.
  - Baseline: Current IMPRINT α=0.3 and pure turn-level Contriever.
  - Primary metric: Recall@3, precision of retrieved gold sessions, and QA-F1 under the perturbations reported in the paper.
  - Stop condition: Stop if perturbed-query Recall@3 does not improve by at least 5 points or if gold-session precision decreases by more than 3 points.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:43.098132+00:00`
- Document SHA-256: `dff3a1439792186226bfcc28c10ff6fbf65c66829a270a542e258288ed40a8c3`
- Metadata SHA-256: `aba8935c2d2e7e7e785cbc3aa2c630c4a53725c8055787ec3c7b751fc3940cf6`
- Blocks: 355
- Deterministic repair attempts: 0
