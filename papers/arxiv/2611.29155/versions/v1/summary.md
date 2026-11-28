# ContextFact: Remembering Facts in Context for Long-Term Conversational Agents

## Executive summary

ContextFact represents conversational history through two linked views: independently retrievable facts that retain interpretive context, and source-grounded entities that organize recurring referents across sessions. On LoCoMo and LongMemEval-S, the full system reports the best overall judged accuracy among evaluated methods while using far less reader evidence than Memora (P). Controlled tests support contextual fact boundaries, deterministic temporal annotation, source-dialogue entity reconstruction, and direct entity readout. The strongest causal evidence is the fixed-fact readout ablation, but entity readout also harms open-domain accuracy. Evidence is extensive and code is linked, yet stochastic variability, statistical significance, construction cost beyond LoCoMo, and independent reproduction are not reported in the supplied blocks.

## Problem

**Statement.** Long conversations distribute facts, qualifications, revisions, and references across turns and sessions. A useful memory must preserve enough local context to interpret facts while exposing only relevant evidence to the answering model.

**Why it matters.** Reading full histories can impede evidence use, while compressed memories can omit details or relations. The paper therefore treats memory construction, retrieval-unit boundaries, and reader utilization as distinct potential bottlenecks.

**Scope.** The work studies question answering over long-term conversational memory, diagnoses construction and retrieval effects, proposes a fact-and-entity memory architecture, and evaluates it primarily on LoCoMo and LongMemEval-S. It does not evaluate a deployed system on newly collected real-user conversations.

## Method

ContextFact constructs a fact bank, an entity bank, and provenance links between them. Within each session, an LLM builds memories around focal facts and gathers interpretive context even from nonadjacent turns. Deterministic rules annotate supported relative times before extraction. Session-level entity entries are matched across sessions by dense and BM25 candidates plus an LLM decision, then provisional entities are reviewed by revisiting linked source dialogue. At query time, hybrid retrieval independently seeds facts and entities; one provenance-link expansion exposes related items; a cross-encoder reranks each view separately; selected facts and complete entity representations are passed to the reader.

### Key components

- Context-preserving fact memories organized around focal facts rather than fixed windows, atomic propositions, or contiguous topic segments.
- Rule-guided temporal annotation that preserves original wording and granularity before LLM fact extraction.
- Incremental cross-session entity binding followed by topic-grouped reconstruction from linked source dialogue.
- Record-level provenance connecting entity records to fact memories and their source turns.
- Independent dense-plus-BM25 retrieval for fact and entity views, combined with reciprocal rank fusion.
- A single entity-linked expansion, separate cross-encoder reranking of both views, and direct readout of complete entity representations.

### Assumptions

- A focal fact and its necessary interpretive context can be identified reliably by an LLM from a complete session.
- Entity identity can be improved by reviewing provisional groupings against source dialogue.
- The benchmark’s annotated supporting turns are an adequate proxy for evidence access.
- LLM-judged accuracy with a shared judge prompt is an adequate primary measure of answer correctness.
- Reader-evidence token count is an informative efficiency measure even though it excludes prompts and retrieval computation.

## Main claims

- **The paper argues that memory construction can create answerability losses that retrieval improvements alone cannot repair.**
  - Evidence: [b00026-ace32f4c4e] “all seven evaluated baseline banks fall below Full Context on single-hop questions”; [b00026-ace32f4c4e] “retrieval failure alone cannot account for the observed answerability gaps.”
- **Contextual grouping improves evidence access at matched unique-turn budgets, but increasing window width is not uniformly beneficial.**
  - Evidence: [b00032-4965c40def] “Across all budgets, window-based retrieval improves single-hop accuracy over individual turns”; [b00032-4965c40def] “However, larger windows are not uniformly superior”
- **ContextFact’s central design contribution is to preserve fact-specific context locally while reconnecting cross-session evidence through source-grounded entity representations.**
  - Evidence: [b00034-c7b592ad01] “The fact view preserves facts together with the context needed to interpret them”; [b00034-c7b592ad01] “the entity view reconstructs related evidence about recurring referents across sessions.”
- **The entity view contributes through both linked evidence discovery and organized evidence presented directly to the reader.**
  - Evidence: [b00053-ca21e12870] “its links expose facts beyond direct query matches”; [b00053-ca21e12870] “its complete representations provide organized cross-session evidence directly to the reader.”

## Results

- **With Qwen3.5-27B, ContextFact-E attains 86.49% overall judged accuracy on LoCoMo and 91.00% on LongMemEval-S. Relative to Memora (P), the reported gains are 2.20 and 1.80 percentage points, while average evidence is 2,907 and 2,854 tokens—approximately 79% less on both benchmarks.**
  - Context: These are native-pipeline comparisons, not shared-token-cap comparisons. Each method uses its evaluated retrieval pipeline, so the result reflects the complete system rather than an isolated representation change.
  - Evidence: [b00061-0f67c88220] “86.49% with Qwen3.5-27B, exceeding Memora (P), the strongest baseline, by 1.95 and 2.20 percentage points”; [b00061-0f67c88220] “On LongMemEval-S, it reaches 91.00%, a 1.80-point improvement.”; [b00061-0f67c88220] “2,907 tokens on LoCoMo and 2,854 on LongMemEval-S, approximately 79% fewer”
- **At matched LoCoMo evidence caps, the fact-only system has the highest overall judged accuracy at every tested budget from 0.5k through 4k tokens, despite using RRF retrieval without reranking or entity mechanisms.**
  - Context: This is the paper’s strongest controlled evidence that the fact representation itself helps before the full entity pipeline is introduced; competing systems retain their evaluated retrieval pipelines under the same cap.
  - Evidence: [b00068-ecf892a84e] “at every plotted budget from 0.5k to 4k tokens”; [b00068-ecf892a84e] “ContextFact-F uses RRF retrieval alone, without reranking or entity augmentation”
- **Holding selected facts fixed, complete entity readout improves multi-hop judged accuracy by 5.32 points without fact expansion and 5.67 points with expansion. Replacing entities with twenty additional facts instead lowers multi-hop accuracy by 2.83 points despite longer input and higher linked-turn recall.**
  - Context: This controlled ablation separates organized entity readout from merely increasing fact volume and supports the claimed mechanism on multi-hop questions.
  - Evidence: [b00083-9f32910999] “complete entity readout improves multi-hop J by 5.32 points without fact expansion and 5.67 points with fact expansion”; [b00083-9f32910999] “replacing the entities with twenty additional ContextFacts lowers multi-hop J by 2.83 points”
- **Source-grounded reconstruction improves overall judged accuracy over provisional entities by 1.17 points with both tested backbones, and over fact-memory-based reconstruction by 0.91 and 0.65 points for GPT-4.1-mini and Qwen3.5-27B.**
  - Context: All variants start from the same provisional entity bank and share the fact bank and downstream pipeline, making this a focused construction ablation.
  - Evidence: [b00076-5d1b210fa5] “improving over provisional entities by 1.17 points with both backbones”; [b00076-5d1b210fa5] “by 0.91 and 0.65 points with GPT-4.1-mini and Qwen3.5-27B, respectively.”
- **The entity view produces a consequential negative result on LoCoMo open-domain questions: accuracy falls from 64.58% to 59.38% with GPT-4.1-mini and from 54.17% to 51.04% with Qwen3.5-27B.**
  - Context: Controlled comparisons attribute the aggregate drop to entity readout rather than fact expansion alone. The audit suggests reader utilization is involved, but does not establish a single causal explanation for every regression.
  - Evidence: [b00349-dadc8fc057] “from 64.58% to 59.38% with GPT-4.1-mini”; [b00349-dadc8fc057] “from 54.17% to 51.04% with Qwen3.5-27B.”; [b00358-6209b65341] “entity readout can reduce aggregate open-domain accuracy even when the fact evidence is unchanged.”

## Experimental evaluation

### Datasets

- LoCoMo: the ten-conversation subset, excluding adversarial questions, with 1,540 questions divided into single-hop, temporal, multi-hop, and open-domain categories.
  - Evidence: [b00199-31a38ee008] “We evaluate the ten-conversation subset, excluding adversarial questions, for a total of 1,540 questions”
- LongMemEval-S: all 500 questions, covering single-user, single-assistant, multi-session, temporal, knowledge-update, and single-preference cases.
  - Evidence: [b00201-c0652de129] “We evaluate all 500 questions in LongMemEval-S”

### Baselines

- Full Context and RAG references plus SeCom, Mem0, A-Mem, MemoryOS, LightMem, AtomMem, SimpleMem, EMem, Nemori, and Memora.
  - Evidence: [b00057-b999368660] “We compare against Full Context and RAG”; [b00057-b999368660] “① SeCom”; [b00057-b999368660] “⑩ Memora”
- Memora’s higher-performing policy variant is used in the main native-pipeline comparison; AtomMem uses released pre-extracted facts.
  - Evidence: [b00064-542efd4115] “Memora uses its higher-performing policy variant (P).”; [b00064-542efd4115] “AtomMem uses the authors’ released pre-extracted facts.”

### Metrics

- Primary metric: LLM-judged answer accuracy using GPT-4o-mini. LoCoMo additionally reports token-set F1 and unigram BLEU.
  - Evidence: [b00232-b8a79f89bd] “Our primary metric is LLM-judged answer accuracy (J), with GPT-4o-mini as the judge.”; [b00232-b8a79f89bd] “token-set F1 and unigram BLEU (B1).”
- Efficiency measures include memory text tokens supplied to the reader, construction-token use, search latency, and end-to-end latency; evidence-token accounting excludes full prompts and retrieval computation.
  - Evidence: [b00232-b8a79f89bd] “include only the memory text supplied to the answering model”; [b00298-6ba65375e5] “Search and end-to-end (E2E) times are measured per query in seconds.”

### Ablations

- Fact-unit boundaries: complete ContextFacts versus sentence splits and rewritten atomic facts derived from the same bank under fixed budgets and Dense/RRF retrieval.
  - Evidence: [b00265-4a2d31a3b2] “verbatim sentence splits and atomic facts produced by rewriting the content of each fact independently.”
- Temporal construction: no guidance, joint LLM normalization, and deterministic rule-guided normalization.
  - Evidence: [b00271-433bc1b6b6] “We compare three ways of handling time during memory construction.”
- Entity construction: provisional entities, reconstruction from stored ContextFacts, and reconstruction from linked source dialogue.
  - Evidence: [b00282-6702127f85] “Recon. (CF) uses stored ContextFacts for reconstruction, while Recon. (Source) revisits the linked source dialogue.”
- Query-time mechanisms: fact-seeded and entity-seeded expansion, complete-entity readout, removal of either mechanism, and additional-fact controls.
  - Evidence: [b00286-5bd947a6cc] “The two fact-only controls test whether the gains can be obtained by reading more ContextFacts”
- Transfer studies apply the entity pipeline to SeCom, SimpleMem, and EMem banks and vary five construction models and five reader models.
  - Evidence: [b00303-fcfdd523e4] “we augment EMem’s event units”; [b00313-756c780fe8] “all combinations of five construction models and five reader models”

### Negative results

- Wider retrieval windows do not consistently outperform smaller windows; optimal QA window width changes with the budget.
  - Evidence: [b00032-4965c40def] “larger windows are not uniformly superior”; [b00032-4965c40def] “the optimal window width for QA accuracy varies with the allocated budget.”
- Atomic facts can outperform complete ContextFacts on some multi-hop settings, so contextual grouping is not uniformly best across question types.
  - Evidence: [b00266-6361cd67e4] “atomic facts can perform better on multi-hop questions.”
- Entity readout reduces open-domain accuracy even with unchanged selected fact evidence.
  - Evidence: [b00358-6209b65341] “entity readout can reduce aggregate open-domain accuracy even when the fact evidence is unchanged.”


## Limitations

- External validity is limited to two public benchmarks; the paper does not test live longitudinal use, newly collected conversations, user correction behavior, or production retention policies.
  - Evidence: [b00099-878bf2facd] “without recruiting participants or collecting new conversations.”; [b00099-878bf2facd] “These safeguards are beyond the scope of our benchmark evaluation.”
- The primary metric depends on one LLM judge, so judge calibration, disagreement with humans, and sensitivity to prompt or judge model remain validity threats in the supplied evidence.
  - Evidence: [b00232-b8a79f89bd] “Our primary metric is LLM-judged answer accuracy (J), with GPT-4o-mini as the judge.”
- Main leaderboard comparisons use native retrieval pipelines rather than a common evidence cap; although separate budget-controlled studies exist, the headline comparison combines representation and pipeline differences.
  - Evidence: [b00196-dda9806fd5] “use each method’s evaluated retrieval pipeline without a shared evidence-token cap.”
- Evidence efficiency counts only reader memory text, excluding full prompts and retrieval computation; it is therefore not a complete compute or cost measure.
  - Evidence: [b00232-b8a79f89bd] “rather than the full prompt or retrieval computation.”
- The entity view can distract weaker readers on open-domain questions even when relevant clues remain available, showing that additional organization is not reliably beneficial.
  - Evidence: [b00360-c17ab81c50] “In seven of the nine cases, relevant clues remain in the augmented input”; [b00360-c17ab81c50] “Qwen-E does not complete the inference or synthesis expected by the reference answer.”
- Real-conversation deployment raises privacy, staleness, and deletion risks that the benchmark study does not solve.
  - Evidence: [b00099-878bf2facd] “could expose sensitive details or preserve outdated information.”; [b00099-878bf2facd] “consent, access controls, retention limits, and mechanisms to correct or delete memories.”

## Reproducibility

**Status:** partial

The paper provides unusually extensive algorithms, prompts, configurations, hardware details, tables, and a code link, which should support reconstruction. Reproducibility is still partial because the supplied evidence lacks immutable code/version identifiers, complete environment specifications, run-to-run uncertainty, and an independent replication.

**Available artifacts**

- The abstract supplies a public code repository URL.
- The paper states that appendices contain formal construction and retrieval pseudocode.
- Construction, reader, and judge prompt templates are reported.
- Implementation settings, evidence accounting, hardware, diagnostic setups, controlled ablations, and category-level results are described.

**Missing pieces**

- No commit hash, release tag, software environment lockfile, dependency versions, or artifact checksum is stated in the supplied blocks.
- No random seeds, repeated-run variance, confidence intervals, or significance tests are reported in the supplied blocks.
- No exact API snapshot, decoding parameters, or availability guarantees for hosted models are evident in the supplied blocks.
- No independent reproduction is reported.
- The supplied blocks do not establish that all baseline memory banks and preprocessing artifacts are downloadable.

## AIDB assessment

- Novelty: The main novelty is architectural and diagnostic: fact boundaries follow interpretive dependencies rather than fixed windows or atomic propositions, while a separately reconstructed, source-grounded entity view connects cross-session evidence and is used both for expansion and direct readout. The controlled full-bank and matched-turn diagnostics strengthen the design rationale.
- Usefulness: High for designers of long-term conversational agents. The paper offers a concrete construction/retrieval pipeline, extensive implementation detail, controlled evidence-budget studies, focused mechanism ablations, transfer tests to other memory banks, efficiency accounting, and an unusually explicit failure analysis. Applicability to private, mutable real-user memory remains unproven.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence supports serious consideration and targeted replication, especially the contextual fact units and source-grounded entity reconstruction. Adoption would be premature because headline gains rely on an LLM judge and native pipelines, entity readout harms open-domain performance, statistical uncertainty is absent, and privacy/correction requirements are outside the evaluation.

## Uncertainties

- **It is unclear how much headline performance would survive human evaluation or a different judge model.** — A single LLM judge determines the primary outcome, including reported gains and regressions; systematic judge preferences could change method rankings.
  - Evidence: [b00236-abef506a6f] “We use GPT-4o-mini as the judge across all experiments”
- **The reliability and stochastic variability of LLM-based fact extraction, entity binding, reconstruction, and answering are not quantified.** — Multiple generative stages can produce run-dependent banks and answers; without repeated runs or uncertainty intervals, small improvements may not be stable.
  - Evidence: [b00169-83d7bedc87] “four LLM-based construction operators”; [b00042-fc435c203c] “a LLM determines whether a new entry refers to an existing entity”
- **The open-domain degradation has only a partial causal account.** — The audit identifies recurring patterns and reader dependence, but ambiguity and competing evidence remain; deployment queries may not have benchmark-style categories for selectively disabling entity readout.
  - Evidence: [b00371-d614f5f1d8] “These reported categories provide a partial account of the flips.”
- **Construction and operating costs outside LoCoMo are unresolved.** — Source-grounded reconstruction revisits dialogue and adds substantial construction work; scalability to longer, continuously changing histories is not demonstrated by the supplied evidence.
  - Evidence: [b00296-dcf3910ee1] “the entity view introduces additional construction and query-time cost”

## Open questions

- Can the reported rankings be reproduced with human adjudication, alternative judges, and confidence intervals over repeated construction and answering runs?
- How does ContextFact behave under incremental corrections, deletions, contradictory updates, entity splits, and retention expiry in a continuously evolving memory?
- Can a query-dependent gate retain entity-view multi-hop gains while avoiding open-domain regressions?
- How do construction latency, token cost, and entity-bank growth scale with substantially more sessions and entities than the evaluated conversations?
- How accurately do record-level provenance links support each reconstructed detail, especially when a record contains information absent from the linked fact text?
- Would fixed-budget, shared-retriever comparisons against every baseline preserve the headline advantage?
- What privacy and access-control design is required when entity records consolidate sensitive details across sessions?

## Proposed AIDB experiments

- **Hypothesis:** A query-type or confidence gate can selectively suppress entity readout on inference-heavy open-domain questions while retaining its multi-hop benefit.
  - Baseline: Full ContextFact-E and ContextFact-F under identical construction, candidates, reranking, readers, and judge protocol.
  - Primary metric: Paired judged accuracy by question type, with special attention to open-domain accuracy and multi-hop accuracy; also report entity-readout activation rate and reader-evidence tokens.
  - Stop condition: Stop and reject the gate if it fails to improve open-domain accuracy over ContextFact-E or reduces multi-hop accuracy below ContextFact-E; otherwise require the improvement to persist across at least two readers and repeated runs.
- **Hypothesis:** Source-grounded entity reconstruction yields more accurate identity resolution and record provenance than reconstruction from generated fact memories, not merely better downstream judged answers.
  - Baseline: Provisional entities and ContextFact-based reconstruction initialized from the same provisional bank.
  - Primary metric: Human-annotated entity merge/split precision and recall, unsupported-record rate, record-to-source entailment accuracy, and downstream judged accuracy.
  - Stop condition: Stop if source-grounded reconstruction does not reduce unsupported records and identity errors relative to both baselines, or if its downstream gain disappears under human-audited entity labels.
- **Hypothesis:** Context-preserving fact units remain superior under evaluator and run perturbations rather than benefiting from a particular judge or one stochastic memory construction.
  - Baseline: Sentence splits and rewritten atomic facts derived from the same underlying content, using identical Dense and RRF retrieval and matched evidence caps.
  - Primary metric: Mean paired answer accuracy across human evaluation and multiple independent LLM judges, with confidence intervals over repeated construction and answering runs.
  - Stop condition: Stop if complete ContextFacts fail to outperform both decompositions in overall accuracy at most tested evidence caps, or if confidence intervals consistently include no difference.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:23:45.494609+00:00`
- Document SHA-256: `f328537ac11b8cf6d77f51f5c317b54990b049a1933fe978a4520f12f6b46ff2`
- Metadata SHA-256: `7d25288500e039fd96787a978d8756a52d9a6c2f45b75dd915f0b25fecd23f0b`
- Blocks: 376
- Deterministic repair attempts: 0
