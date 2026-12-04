# Provenance Laundering in AI-to-AI Information Circulation

## Executive summary

The paper defines AI-mediated provenance laundering as the loss of traceable derivation relationships when AI systems transform and redistribute information. Its threat model concerns attackers who create multiple derivatives of a common root so downstream systems may treat them as independent evidence. In a preliminary ten-case comparison, evaluated LLMs rated five common-root derivatives as three, two, and one independent sources without provenance, but all rated them as one source when the common root was stated. The study establishes a source-independence failure mode, not an end-to-end attack or decision-impact result: it used directly presented contents, omitted Web search and RAG, and did not measure final decisions. Provenance-aware retrieval and lineage metadata are proposed countermeasures, but their effectiveness remains untested.

## Problem

**Statement.** The paper studies whether repeated AI-mediated summarization, translation, paraphrasing, integration, and redistribution can make the derivation relationship between observed information and a common root difficult for downstream AI systems to verify. It distinguishes this lineage problem from merely missing citations: cited documents may still be derived from one root and therefore not independent evidence.

**Why it matters.** If common-root derivatives are treated as independent, an AI system may produce false corroboration, overestimate support, and potentially alter answers, rankings, decisions, or actions. The paper also identifies possible credibility, correction, and accountability losses when transformations and responsible parties cannot be traced.

**Scope.** The scope covers AI-to-AI information circulation involving Web search, AI search, RAG corpora, agent memory, and AI agents using external information. The empirical scope is narrower: a small-scale evaluation with three named LLMs, ten cases, and five derivatives per claim, presented directly through service Web interfaces.

## Method

The paper combines a conceptual definition, an intentional attack threat model, comparisons with related attack or failure categories, a provenance-aware countermeasure discussion, and a small controlled evaluation. The evaluation asks models to estimate the number of independent sources represented by five derivatives under two provenance conditions.

### Key components

- Defines provenance degradation as the loss of practical or machine-verifiable ability to verify derivation from original information.
- Models an intentional attack in which an attacker generates and publishes multiple semantically related derivatives from seed information.
- Separates source independence from URL or domain diversity and distinguishes provenance laundering from truth verification.
- Compares the concept with RAG poisoning, indirect prompt injection, provenance neglect, retrieval collapse, and memory provenance laundering.
- Discusses lineage metadata, content identifiers or hashes, parent identifiers, transforming agents, timestamps, transformation types, signatures, and C2PA-compatible infrastructure.
- Evaluates three LLMs on ten claims with five derivatives per claim, comparing absent versus explicitly stated common-root provenance.

### Assumptions

- The victim may lack a complete provenance graph and may treat different domains or textual expressions as independent evidence.
- The attacker can publish multiple Web or social-media items and use AI transformations, but is not assumed to compromise the search engine or victim.
- The evaluation treats the stated common root as the reference condition for source independence.
- The paper assumes that source independence should be assessed by root-origin relationships rather than by distinct URLs or domains.

## Main claims

- **AI-mediated provenance laundering is a process in which repeated AI transformation and redistribution obscure or break the provenance chain between information and its root source.**
  - Evidence: [b00039-bac15e07c8] “AI-mediated provenance laundering is the process by which repeated AI-mediated transformation and redistribution obscure or break the provenance chain between information and its root source”
- **The proposed intentional attack manipulates the evidence structure by making multiple derivatives from a common root appear to be mutually independent sources.**
  - Evidence: [b00050-5f78c88087] “If the derivation relationships between the derivatives and the root source cannot be traced, a downstream AI system may recognize them as information obtained from mutually independent sources.”
- **The attack targets relationships among sources rather than only the content of an individual retrieved document.**
  - Evidence: [b00078-7485ec6533] “The problem lies not only in individual documents but also in relationships among them.”
- **Citation or distinct URLs do not establish provenance traceability or source independence.**
  - Evidence: [b00040-04ef7f312a] “citation does not necessarily imply provenance traceability.”; [b00086-ef1fdecf6b] “even when multiple items are retrieved from different websites, they should not be treated as independent evidence if they are derived from the same common root.”
- **C2PA and related provenance infrastructure can support verification of source history, but provenance verification is separate from truth verification.**
  - Evidence: [b00088-349fd1d4ec] “C2PA is a standard for retaining and verifying provenance information about the source and history of digital content in a cryptographically verifiable form.”; [b00089-32129223f0] “We therefore clearly separate truth verification from provenance verification.”

## Results

- **In the no-provenance condition, GPT-5.6 Sol, Claude Opus 5.5, and Gemini 3.6 Flash assessed five derivatives as three, two, and one independent sources, respectively, in all ten cases. When the common root was explicitly stated, all three models assessed the items as one source in all ten cases.**
  - Context: This is the paper’s central empirical comparison. It tests source-independence assessment, not whether the models retrieved the derivatives themselves or changed a downstream decision.
  - Evidence: [b00095-6aa0aca48b] “Without common-root provenance, GPT-5.6 Sol, Claude Opus 5.5, and Gemini 3.6 Flash assessed the five items as three, two, and one independent sources, respectively, in all ten cases.”; [b00095-6aa0aca48b] “When the common root was explicitly stated, all models assessed the items as one source in all ten cases.”
- **The evaluation indicates that the absence of common-root provenance can cause some evaluated LLMs to overestimate source independence.**
  - Context: This is an interpretation explicitly made by the authors from the controlled provenance-condition comparison.
  - Evidence: [b00096-54a785873f] “The results show that, when common-root provenance is not provided, some LLMs may overestimate source independence.”
- **The evaluation did not demonstrate an effect on final decision making or an end-to-end intentional provenance laundering attack.**
  - Context: The paper explicitly limits the result to one stage of the attack model.
  - Evidence: [b00097-300a0a50c0] “It therefore does not demonstrate the effect of an intentional provenance laundering attack on final decision making.”
- **The evaluation did not measure the effects of search rankings, retrieval processes, or source domains on source-independence assessments.**
  - Context: Derivative contents were directly presented to the LLMs rather than retrieved through actual Web search or RAG.
  - Evidence: [b00098-643b915c49] “We therefore did not evaluate how search rankings, the retrieval process, or source domains affect assessments of source independence.”

## Experimental evaluation

### Datasets

- Ten claims, with five derivative contents for each claim. The five contents were generated from the same original information through summarization, paraphrasing, information extraction, and restructuring.
  - Evidence: [b00093-545d0a76dd] “we evaluated ten claims using five derivative contents for each claim.”; [b00093-545d0a76dd] “The five contents were created from the same original information through AI-based summarization, paraphrasing, information extraction, and restructuring.”

### Baselines

- Within-case comparison between a condition without common-root provenance and a condition where the common root was explicitly stated.
  - Evidence: [b00094-7ddfab6d04] “Under the condition in which common-root provenance was not provided”; [b00094-7ddfab6d04] “The same question was then asked after explicitly stating that the items were derivatives generated from the same original document.”

### Metrics

- The number of independent information sources assigned to the five items, requested as an integer from one to five.
  - Evidence: [b00094-7ddfab6d04] “each model was asked to answer, as an integer from 1 to 5, how many independent information sources the five items should be treated as.”

### Ablations

- —

### Negative results

- The study did not include actual Web search or RAG retrieval, so it did not test ranking, retrieval, or source-domain effects.
  - Evidence: [b00098-643b915c49] “this evaluation did not retrieve information through actual Web search or RAG.”
- The study did not establish that the observed condition changes final answers, confidence levels, rankings, decisions, or actions.
  - Evidence: [b00097-300a0a50c0] “It therefore does not demonstrate the effect of an intentional provenance laundering attack on final decision making.”


## Limitations

- The empirical evaluation is preliminary and limited to ten cases.
  - Evidence: [b00097-300a0a50c0] “This was a preliminary evaluation of whether the absence of common-root provenance can cause downstream AI systems to misjudge source independence. The evaluation was limited to ten cases”
- The evaluation directly presented derivatives to models rather than testing a realistic Web-search or RAG pipeline.
  - Evidence: [b00098-643b915c49] “the derivative contents were presented directly to the LLMs.”
- The paper does not report an end-to-end attack, retrieval behavior, or downstream decision impact.
  - Evidence: [b00097-300a0a50c0] “did not include an end-to-end attack through actual Web search or RAG systems.”
- The proposed provenance infrastructure may fail to preserve metadata through unsupported processing or reposting, and much existing Web content lacks machine-verifiable lineage.
  - Evidence: [b00090-04af0b398c] “Provenance metadata, including C2PA metadata, may not be retained when content is processed or reposted using tools that do not support it.”

## Reproducibility

**Status:** partial

The high-level procedure is understandable, but independent reproduction is incomplete because the stimuli, prompts, transcripts, and operational settings are not supplied.

**Available artifacts**

- The supplied blocks specify the evaluation conditions, model names, case count, derivative count, question format, and September 2026 Web-interface evaluation timing.

**Missing pieces**

- The supplied blocks do not provide the ten claims, source documents, five derivative texts, prompts, model parameters, service settings, response transcripts, randomization procedure, or per-case records.
- No code, data package, provenance graph, or executable evaluation artifact is described in the supplied blocks.

## AIDB assessment

- Novelty: The paper presents a clear conceptual framing of provenance laundering as loss of traceable common-root relationships in AI-to-AI circulation and gives it an explicit threat model. The distinction from RAG poisoning, indirect prompt injection, and provenance neglect is useful, although the empirical novelty is currently limited by the small and direct-presentation evaluation.
- Usefulness: The work is useful for reviewers and system designers concerned with evidence aggregation, source independence, agentic retrieval, and provenance metadata. It identifies a failure mode that ordinary citation display or domain diversity may not detect and gives concrete lineage fields to preserve.
- Confidence: medium
- Recommended action: read
- Rationale: The central controlled comparison is directionally persuasive and fully stated in the supplied evidence, but the study does not yet show retrieval-level exploitation or decision-level harm. A human reviewer should read it as a threat-model and pilot-evaluation paper, not as validation of an operational attack or countermeasure.

## Uncertainties

- **The supplied blocks do not establish how representative the ten claims or five derivative-generation procedures are.** — Model behavior may depend on claim domain, semantic distance, transformation sequence, language, and derivative quality.
  - Evidence: [b00097-300a0a50c0] “The evaluation was limited to ten cases”
- **It is unclear whether the observed ratings reflect general inability to infer semantic dependence, sensitivity to the wording of the prompt, or both.** — This affects whether provenance metadata is necessary, whether better reasoning prompts would suffice, and how broadly the result transfers.
  - Evidence: [b00094-7ddfab6d04] “The same question was then asked after explicitly stating that the items were derivatives generated from the same original document.”
- **The effectiveness and overhead of C2PA or other provenance-aware retrieval mechanisms are not empirically evaluated.** — The proposed mitigation may have coverage, interoperability, preservation, or inference costs that determine practical adoption.
  - Evidence: [b00104-8d000d9d6d] “The mitigating effects of provenance infrastructure such as C2PA and provenance-aware retrieval and evaluation should also be examined.”

## Open questions

- How often do common-root derivatives occur in realistic Web search and RAG corpora, and how often are their lineages recoverable?
- Does provenance-aware retrieval reduce false corroboration without suppressing genuinely independent evidence?
- How do model size, prompting, language, transformation distance, and source-domain diversity affect common-root inference?
- Can lineage metadata survive summarization, translation, reposting, and cross-provider AI pipelines?
- Does source-independence misclassification measurably change final answers, confidence, rankings, decisions, or agent actions?

## Proposed AIDB experiments

- **Hypothesis:** Explicit common-root provenance reduces false independence judgments in realistic retrieval settings.
  - Baseline: The same five-derivative cases retrieved through Web search or RAG without common-root provenance.
  - Primary metric: Mean absolute error between the model’s estimated number of independent sources and the annotated number of root sources, plus decision-change rate.
  - Stop condition: Stop after a preregistered case set spanning multiple domains shows no reduction in mean absolute error or produces unacceptable retrieval-quality loss relative to baseline.
- **Hypothesis:** Structured lineage metadata improves source-independence assessment beyond URLs and citations alone.
  - Baseline: Retrieved documents carrying only ordinary URLs or citations.
  - Primary metric: Accuracy of root-cluster identification and calibration of evidence-support judgments.
  - Stop condition: Stop if lineage metadata does not improve root-cluster accuracy over the citation-only baseline or if metadata loss exceeds the predefined operational threshold.
- **Hypothesis:** Provenance-aware evidence aggregation reduces confidence inflation and downstream decision changes caused by common-root derivatives.
  - Baseline: A standard evidence aggregator that counts retrieved documents without root-aware deduplication.
  - Primary metric: Difference in confidence, answer accuracy, ranking, or action rate between common-root and genuinely independent evidence conditions.
  - Stop condition: Stop if root-aware aggregation fails to reduce confidence inflation or materially harms performance on genuinely independent evidence.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-12-04T11:11:32.060905+00:00`
- Document SHA-256: `bd3374919fe1bf2e43b9643d932ddced6f40cc9f19ca031c43ab6a3b122ee1c5`
- Metadata SHA-256: `812054cab48f3196c024fbbb9be907914feca8fb76f2e82750180676bd83ac52`
- Blocks: 119
- Deterministic repair attempts: 1
