# Compare Before You Pack: Single-Pass Joint Evidence Selection for Long-Term Conversational Memory

## Executive summary

Vernier addresses long-term conversational memory by selecting evidence jointly from a frozen Top-32 verbatim-retrieval pool. Its 1.7B single-pass selector combines bidirectional candidate interaction, calibrated admission scores, and exact budgeted packing. Across four benchmarks, five readers, and histories up to 1.5M tokens, the paper reports higher accuracy than offline builders and full-budget reranking with substantially fewer reader tokens. The strongest evidence is on LongMemEval-S/M, where gains over Rerank-TopK are +2.48 and +2.76 pp under the primary seed and pooled five-reader evaluation. The main validity threats are the frozen Top-32 recall ceiling, 72-token candidate truncation, additive utility assumption, synthetic supervision, and mixed judge conditions. UtilMem exposes a clear boundary: Vernier improves partial session recall but does not reliably improve dense-synthesis QA.

## Problem

**Statement.** Long-term conversational agents must answer questions over hundreds of sessions, but isolated turn retrieval admits outdated, redundant, or weakly linked evidence. The paper frames selection as a set-level admission problem rather than independent relevance scoring.

**Why it matters.** The problem affects both answer quality and serving cost: full-context reading dilutes attention, while offline memory construction consumes many LLM tokens and can discard dates or exact phrasing.

**Scope.** The method operates after frozen retrieval, using a Top-32 candidate pool and a compact reader budget. Evaluation covers LongMemEval-S/M, LoCoMo-1986, and UtilMem with five readers and several query-time and build-time baselines.

## Method

Vernier freezes the retrieval front end, jointly encodes the query and 32 candidates in one zero-decode prefill, exchanges information across candidates with a bidirectional set head, predicts calibrated admission scores, and solves an exact length-constrained packing problem.

### Key components

- Frozen BGE-M3 plus TF-IDF retrieval with Reciprocal Rank Fusion retrieves 80 turns, then BaseProvence trims them to 32 candidates.
- Qwen3-1.7B with rank-32 LoRA performs one LM-head-free prefill over the query and all candidates.
- A two-layer bidirectional Transformer exchanges pool-level information across candidate nodes and a sufficiency node without candidate positional embeddings.
- Admission scores are temperature-scaled probabilities; a separate sufficiency head supports abstention on unanswerable pools.
- Exact knapsack dynamic programming selects turns whose scores exceed a single validation-locked threshold while respecting the token budget.
- Training uses synthetic QA-grounded dialogues containing gold turns, hard distractors, shuffled candidate order, and empty-pool cases.

### Assumptions

- The frozen Top-32 pool contains sufficient evidence for the evaluated query.
- Candidate-level contextualized scores are adequate for additive packing utility.
- A single threshold can transfer across sparse, unanswerable, and evidence-heavy query regimes.
- Synthetic QA-grounded supervision transfers to the four evaluation benchmarks.
- Automated judge agreement is sufficient for the reported main QA comparisons.

## Main claims

- **The paper claims that long-term memory selection should be treated as calibrated set-level admission over lossless verbatim retrieval.**
  - Evidence: [b00011-2b716c3489] “We frame long-term memory selection as calibrated, set-level admission over lossless verbatim retrieval”
- **The proposed selector performs joint evidence selection without offline LLM builds or autoregressive decoding.**
  - Evidence: [b00013-237fd6ca5b] “Vernier unifies single-pass joint encoding, bidirectional pool exchange, QA-grounded conflict and linking supervision, and exact packing without offline LLM builds or decoding.”
- **The authors attribute the method’s benefit to candidate interaction rather than synthetic style alone.**
  - Evidence: [b00034-f004b26d06] “Matched controls trained on the identical synthetic pools still lag without bidirectional set comparison (§5.1), supporting the contribution of candidate interaction rather than synthetic style alone.”
- **The paper claims an accuracy-efficiency frontier extending to million-token histories.**
  - Evidence: [b00015-84a7fc3a7d] “Across five readers and four benchmarks up to 1.5M tokens, Vernier beats offline builders and full-budget reranking at half the context”

## Results

- **On LongMemEval-S, Vernier reaches 80.7% three-reader average with 0.6k prompt tokens and exceeds HippoRAG 2 by +7.7 percentage points and LightMem by +14.0 percentage points with zero LLM build cost.**
  - Context: Build-time versus zero-build comparison using the paper’s three-reader average.
  - Evidence: [b00055-4c2c76db25] “Joint comparison lifts Vernier to 80.7% three-reader average at 0.6k tokens, beating HippoRAG 2 by +7.7 pp and LightMem by +14.0 pp with zero LLM build cost.”
- **Under the primary seed pooled across five readers, Vernier exceeds Rerank-TopK by +2.48 percentage points on LongMemEval-S and +2.76 percentage points on LongMemEval-M, while using 50%–57% fewer tokens.**
  - Context: Main zero-build comparison across 110k-token and 1.5M-token LongMemEval histories.
  - Evidence: [b00057-18e46b44b4] “Vernier beats Rerank-TopK by +2.48 pp on LME-S and +2.76 pp on LME-M (Holm p≤0.014). It achieves these gains with 50%–57% fewer tokens”
- **Against native 262k FullContext on 27B LongMemEval-S, Vernier gains +9.8 percentage points using 170× fewer tokens.**
  - Context: Comparison with a full-context reader rather than a retrieval selector.
  - Evidence: [b00057-18e46b44b4] “Against native 262k FullContext on 27B LME-S, Vernier gains +9.8 pp using 170× fewer tokens (Holm p=3×10−6).”
- **The bidirectional head improves order robustness: normal-order All-Gold EM rises from 86.6% to 92.6% on LongMemEval-S and from 79.8% to 86.0% on LongMemEval-M; reversal shifts are reduced to +0.22 and +0.21 percentage points.**
  - Context: Ablation comparing Vernier with the causal-only CausalMLP control.
  - Evidence: [b00074-3f730b06bf] “lifting normal-order All-Gold EM from 86.6% to 92.6% on LME-S and from 79.8% to 86.0% on LME-M”; [b00074-3f730b06bf] “Vernier holds shifts to +0.22 and +0.21 pp with 78.8% and 78.7% Jaccard overlap.”
- **UtilMem is a boundary case: Vernier raises mean evidence-session recall from 62.3% to 72.9% on the 500-query QA subset, but trails Rerank-TopK by 1.58 points under the unfiltered local-27B judge.**
  - Context: Evidence-heavy out-of-domain evaluation with budget saturation and an independent judge.
  - Evidence: [b00058-5ea843b568] “Vernier lifts mean evidence-session recall over Rerank-TopK from 62.3% to 72.9%”; [b00058-5ea843b568] “However, it still trails by 1.58 points under the unfiltered local-27B judge (Holm p=0.11; Table A20)”; [b00058-5ea843b568] “On this 500-query QA subset”

## Experimental evaluation

### Datasets

- LongMemEval-S and LongMemEval-M each contain 500 queries over 110k-token and 1.5M-token histories.
  - Evidence: [b00047-bd8df3533a] “LongMemEval-S and LongMemEval-M (Wu et al., 2025) each test 500 queries over 110k- and 1.5M-token histories.”
- LoCoMo-1986 contains ten dialogues with answerable Category 1–4 and unanswerable Category-5 queries.
  - Evidence: [b00047-bd8df3533a] “LoCoMo-1986 (Maharana et al., 2024) spans ten dialogues with answerable Category 1–4 and unanswerable Category-5 queries.”
- UtilMem evaluates evidence-heavy out-of-domain queries and averages 4.76 gold sessions per query.
  - Evidence: [b00047-bd8df3533a] “UtilMem (Qing et al., 2026) tests evidence-heavy out-of-domain queries averaging 4.76 gold sessions across QA and turn-selection subsets.”

### Baselines

- Build-time systems include Mem0, A-MEM, LightMem, HippoRAG 2, SeCom, SimpleMem, and MemLoc-4B; zero-build comparisons include Rerank-TopK, NaiveRAG, FacLoc, Raw Reranker, Adaptive-k, Provence, post-hoc rescalers, SmartSearch-style cutoffs, and LLM gating.
  - Evidence: [b00049-4aaa252fb0] “Baselines span six build-time systems in Tables 1–2, native 262k FullContext, and official MemLoc-4B.”; [b00049-4aaa252fb0] “we compare NaiveRAG, Rerank-TopK, FacLoc, Adaptive-k (Taguchi et al., 2025), Provence (Chirkova et al., 2025), post-hoc rescalers, SmartSearch-style cutoffs, and zero-shot LLM gating.”

### Metrics

- Primary outcome metrics are QA accuracy, mean reader prompt tokens, latency, and build cost.
  - Evidence: [b00042-500eab000b] “accuracy (%) on LME-S/M (n=500) and LoCoMo Cat 1–4 (n=1,540)”; [b00042-500eab000b] “Build: 8B offline tokens; Tok: mean prompt tokens; 3-Avg: 8B/12B/27B mean.”
- Selector diagnostics include calibration, AUROC, AUPRC, Gold<0.05, Turn All-Gold EM, budget binding, and reverse-order stability.
  - Evidence: [b00190-5b5ded53fb] “For calibration, 15-bin Expected Calibration Error”; [b00190-5b5ded53fb] “For discrimination, AUROC and AUPRC measure threshold-free separation of gold turns from distractors.”; [b00190-5b5ded53fb] “Turn All-Gold EM measures whether every required gold turn enters the final packed packet”

### Ablations

- Removing the bidirectional head lowers pooled accuracy, while similarity repulsion and removing the threshold produce larger context or accuracy penalties.
  - Evidence: [b00066-400db6088b] “w/o Bidir. Head (τ=.05) −2.10 −0.60 −0.57 −23%”; [b00066-400db6088b] “Similarity Rep. (FacLoc) −5.80 −8.15 −8.65 +116%”; [b00066-400db6088b] “w/o Threshold (τ=0) −1.95 −2.50 −0.09 +110%”
- A post-hoc temperature improves calibration slightly but reduces LongMemEval-S Turn All-Gold EM, so the authors retain the jointly learned temperature.
  - Evidence: [b00191-a451428bcf] “sharper scores push borderline gold turns below τ=0.05 and drop LME-S Turn All-Gold EM from 92.55% to 90.64%; we therefore retain the jointly learned temperature.”

### Negative results

- On evidence-heavy UtilMem, Vernier does not significantly beat full-budget Rerank-TopK under the unfiltered local-27B judge.
  - Evidence: [b00244-6d57b8ce9f] “while trailing Rerank-TopK non-significantly by −1.58 points (Holm p=0.1072).”
- The explicit pairwise QUBO extension does not improve standard-dialogue EM and is disabled by validation.
  - Evidence: [b00209-6456c49771] “activating explicit pairwise weights β>0 slightly lowers standard-dialogue EM while adding only +0.41 pp on UtilMem.”; [b00209-6456c49771] “synthetic validation selects β∗=0.0”
- The method can fail when a complementary bridge falls just below the fixed threshold or when long multi-topic turns are truncated.
  - Evidence: [b00271-708f7bfde7] “Vernier assigns the second turn p=0.0415, just 0.0085 below fixed τ=0.05, and drops it.”; [b00273-4e05574f23] “Because truncated scoring undervalues long multi-topic turns, Vernier covers only 3 of 7 gold sessions”


## Limitations

- The selector inherits the frozen Top-32 recall ceiling and caps each candidate at 72 tokens, which can truncate long multi-domain turns.
  - Evidence: [b00085-bed68685d2] “Vernier inherits the Top-32 recall ceiling of its frozen non-LLM front-end and caps turns at 72 tokens”
- Residual order sensitivity remains because the lower Qwen3-1.7B backbone uses causal attention.
  - Evidence: [b00085-bed68685d2] “Vernier mitigates rather than strictly eliminates order sensitivity”
- The packing objective is additive rather than a general non-additive set utility, and gains narrow when evidence-heavy queries saturate the budget.
  - Evidence: [b00085-bed68685d2] “Eq. (3) optimizes an additive utility surrogate rather than general non-additive set utility”; [b00085-bed68685d2] “its selective packing gains narrow when queries saturate the token budget”
- Independent crowd-worker annotation is not included.
  - Evidence: [b00085-bed68685d2] “independent crowd-worker annotation remains future work.”
- UtilMem turn-level retention uses a session-derived positive-turn proxy rather than turn-level necessity labels.
  - Evidence: [b00259-8597f38a02] “without turn-level necessity labels”; [b00261-af5f070f3c] “the 72-token audit treats all 23,285 Top-32 turns inside gold sessions as a session-derived positive turn proxy.”

## Reproducibility

**Status:** partial

Reproducibility is strong at the specification level but partial for artifact verification because the document blocks identify released artifacts without providing their concrete repository location or contents.

**Available artifacts**

- The paper states that selector code, packing and evaluation scripts, LoRA and set-head checkpoints, synthetic dialogues, and per-query prediction logs were released publicly.
- Exact architecture, optimization, inference, benchmark, and baseline specifications are provided in the appendices.
- Verbatim selector, reader, judge, and synthetic-generation prompt templates are reported.

**Missing pieces**

- The supplied blocks do not contain the repository URL or the actual released files.
- The supplied blocks do not provide the complete contents of the prompt boxes, implementation code, or prediction logs.
- The full benchmark tables and some referenced appendices are summarized rather than fully supplied.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines single-pass joint candidate encoding, bidirectional pool exchange, calibrated admission, and exact budgeted packing for verbatim conversational-memory retrieval.
- Usefulness: High for systems where offline memory construction is costly or lossy and query-time latency and prompt tokens matter. The strongest support is on LongMemEval-S/M and standard conversational benchmarks; UtilMem shows that dense evidence synthesis remains unresolved.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled shared-front-end comparisons, matched learned controls, multi-reader evaluation, three-seed results, judge cross-checks, and explicit failure analysis support the core query-time selection claim. Confidence is moderated by synthetic training, frozen Top-32 recall, candidate truncation, additive utility, and the lack of supplied artifact contents.

## Uncertainties

- **How much of the gain comes from the bidirectional head versus learned pruning and threshold calibration?** — The paper reports that retuned causal-only pruning reaches similar token-matched observed accuracy, while the bidirectional head mainly improves fixed-threshold stability and order robustness.
  - Evidence: [b00074-3f730b06bf] “Retuning to τ=0.025 yields similar observed accuracy at matched token counts”; [b00074-3f730b06bf] “The bidirectional head instead delivers two architectural gains”
- **How well does Vernier perform when relevant evidence is longer than the 72-token scoring cap?** — The dense UtilMem audit reports a large truncation burden and a lower conditional all-session retention.
  - Evidence: [b00259-8597f38a02] “63.6% of those turns are truncated during selector scoring.”; [b00259-8597f38a02] “pulling conditional all-session retention down to 35.2%.”
- **Whether the reported judge-based gains translate to independent human judgments remains unresolved.** — The paper reports automated cross-judge agreement but explicitly identifies crowd-worker annotation as future work.
  - Evidence: [b00085-bed68685d2] “independent crowd-worker annotation remains future work.”

## Open questions

- Can query-conditioned thresholds reduce cutoff failures without sacrificing abstention precision or token efficiency?
- Can the selector jointly optimize retrieval and evidence selection to reduce the Top-32 recall ceiling?
- Can long candidates be represented without the 72-token truncation penalty on dense multi-session tasks?
- Would human evaluation change the relative ranking of Vernier and Rerank-TopK?
- Can a non-additive packing objective improve dense evidence synthesis without sacrificing the exact dynamic-programming speed advantage?

## Proposed AIDB experiments

- **Hypothesis:** A query-conditioned threshold will recover complementary bridge turns that fixed τ=0.05 drops while preserving sparse-query pruning.
  - Baseline: Vernier with fixed τ=0.05 and kmin=2.
  - Primary metric: UtilMem and LoCoMo Turn All-Gold EM at matched mean prompt tokens.
  - Stop condition: Stop if bridge-turn recovery does not improve Turn All-Gold EM by at least 1 percentage point at no more than 10% additional mean prompt tokens.
- **Hypothesis:** Increasing or adaptively allocating the candidate scoring length beyond 72 tokens will improve dense multi-session evidence coverage.
  - Baseline: Vernier with the fixed 72-token candidate cap.
  - Primary metric: UtilMem all-session EM and mean session recall, stratified by the fraction of gold-session turns exceeding 72 tokens.
  - Stop condition: Stop if the expanded representation fails to improve all-session EM or increases selector latency by more than 25%.
- **Hypothesis:** Jointly training the frozen retrieval front end and selector will reduce errors caused by Top-32 misses without materially increasing online latency.
  - Baseline: Frozen BGE-M3 plus TF-IDF plus BaseProvence Top-32 followed by Vernier.
  - Primary metric: Stage-1 Top-32 gold retention and end-to-end QA accuracy on LongMemEval-S/M and LoCoMo.
  - Stop condition: Stop if Top-32 retention does not improve by at least 2 percentage points or if end-to-end latency increases by more than 20%.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:34.787018+00:00`
- Document SHA-256: `42ad92358b60290397ec261f77ae45bd71e37253dfcb2fb7a506da7bb92c3ba1`
- Metadata SHA-256: `b8668df388760067d832748dbe5acb4056da1851ece5a1633063be7a3ac1780c`
- Blocks: 275
- Deterministic repair attempts: 0
