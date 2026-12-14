# ADMIT: Support-Gated Memory-Write Admission for Document QA Agents

## Executive summary

ADMIT separates answer delivery from reusable-memory admission. Its strict normalized substring gate, bounded RepairRead, typed status handling, and fail-closed memory/output-fail-open interface reduce dynamic lexical contamination from 13.67% to zero while scoring 5.56 pp above hard refusal. Controlled source-blocked injection replays show 3.50 pp and 3.33 pp gains over fail-open and matched random withholding. Support spans and refusal repair improve QA in separate controls, but the method certifies textual presence rather than semantic support, can reject image-derived or calculated answers, and has not shown downstream accuracy gains outside controlled injection. Reproducibility is comparatively strong through released code, prompts, compact records, and recomputation scripts, although full dynamic trajectories and derived OCR/text are not redistributed.

## Problem

**Statement.** Document QA agents may store intermediate answers that are not supported by the evidence visible to the reader, then reuse them in later retrieval or synthesis before final-answer verification.

**Why it matters.** Memory can preserve incorrect intermediate results and propagate them through later searches or synthesis. Separating visible answers from reusable values targets this failure mode while retaining tentative outputs for review.

**Scope.** The paper evaluates ADMIT with static and dynamic document QA, controlled memory-contamination replay, eighteen upstream pipelines, five dataset settings, multi-hop search, shared-memory streams, support spans, refusal repair, and alternative verifiers. Claims are limited to the specified structured-write, exact OCR/text, typed-memory contract.

## Method

ADMIT implements Evidence-Constrained Memory Admission (ECMA): each proposed answer value is checked against the exact post-truncation OCR/text supplied to the reader. Passing values enter typed reusable memory; failed values may receive at most one RepairRead and otherwise become NO_COMMIT while the original answer remains visible as UNVERIFIED.

### Key components

- Structured candidates contain an answer_value field; multi-claim writes require decomposition.
- The default verifier performs normalized character-substring matching on reader-visible OCR/text, without word or number boundaries.
- RepairRead uses at most one additional reader call per proposed write.
- MFC/OFO withholds failed values from reusable memory while retaining the pre-repair answer for output and review.
- Downstream consumers access only the ReuseEligible projection containing admitted values.
- Optional support spans attach excerpts around matched values without changing the admission predicate.

### Assumptions

- The constructive zero-contamination guarantee assumes structured writes, exact reader-visible evidence, no bypass around the admission boundary, typed ADMITTED/STATUS consumption, and g_v=g_lex.
- The guarantee is lexical rather than semantic: character-substring presence does not establish truth, relation support, arithmetic correctness, or visual grounding.
- Reader-call cost excludes planning and reasoning calls.
- Static and dynamic settings use different reader inputs and text budgets, so their absolute scores are not directly comparable.

## Main claims

- **ADMIT separates answer delivery from memory admission and preserves failed values as tentative outputs rather than automatically reusing them.**
  - Evidence: [b00013-a9ac5000ee] “If repair fails, it withholds the value while retaining the pre-repair answer for review: memory-fail-closed/output-fail-open (MFC/OFO).”; [b00026-062ab44d1e] “Answer delivery is a separate decision, so users can inspect tentative answers without automatically authorizing reuse.”
- **Under the stated lexical contract, ADMIT guarantees zero lexical contamination for admitted values.**
  - Evidence: [b00053-dbc131887f] “Hence every admitted non-refusal value has S_ str =1 in B_t^ text , giving C( )=0 for every trajectory”; [b00053-dbc131887f] “This certifies normalized character-substring presence in the OCR/text delivered at each write, not semantic truth, arithmetic correctness, or visual grounding.”
- **The default verifier checks normalized character-substring presence in exact reader-visible OCR/text and adds no model call.**
  - Evidence: [b00163-4c1a38f666] “It ignores q_t , checks normalized character-substring presence without word or number boundaries, and adds no model call.”
- **ADMIT's lexical guarantee does not ensure semantic relation support and can admit planted distractors.**
  - Evidence: [b00118-81f428221e] “In a separate controlled audit, the gate accepted 111/114 saved answers that copied a planted distractor”; [b00228-ab92587f86] “presence in the delivered text does not establish the queried relation.”
- **The method is designed to trade memory availability for control over reusable content.**
  - Evidence: [b00086-6832492fe2] “Admission trades content availability for control over what later steps reuse.”

## Results

- **In the primary dynamic comparison, ADMIT reduced contamination relative to fail-open while incurring a small substring-EM cost and a small reader-call increase; it exceeded hard refusal at the same zero contamination.**
  - Context: Three controlled harnesses—ReAct, PlanRAG, and AutoGen—used matched dynamic trajectories.
  - Evidence: [b00220-e588a7ba3f] “ADMIT minus fail-open, the pooled differences are -13.67 pp in contamination (95\% CI [-16.78,-10.78] ), -0.67 pp in substring EM ( [-1.33,-0.11] ), and +0.014 reader calls/q”; [b00220-e588a7ba3f] “ADMIT minus hard refusal is +5.56 pp in substring EM ( [+3.44,+7.89] ).”
- **The static control showed identical answers and reader cost for ADMIT and final-support retry while their memory states differed.**
  - Context: The comparison isolates admission from answer generation and reader cost.
  - Evidence: [b00077-ddc469f81d] “ADMIT and final-support retry share answers by construction (Sec. ): 40.36 substring EM at 1.155 reader calls/q.”; [b00077-ddc469f81d] “ADMIT records NO\_COMMIT on 14.80\% of queries, whereas final-support retry stores the pre-repair value after failed repair”
- **In source-blocked injected-memory replay, evidence-based selection improved downstream QA over fail-open and matched random withholding when averaged across injection rates.**
  - Context: The replay held proposed writes, consumer rules, and selected cases fixed across policies.
  - Evidence: [b00088-61b3e5bf9f] “ADMIT gains 3.50 pp over fail-open and 3.33 pp over Random, averaged equally across injection rates.”; [b00234-17aec26de6] “This yields 3.50 pp over fail-open and 3.33 pp over random withholding.”
- **Support spans improved QA over value-only ADMIT and prefix-window context under separate controlled comparisons.**
  - Context: Support spans changed the consumer evidence while leaving admission unchanged.
  - Evidence: [b00102-63da6ab783] “spans raise EM by 5.86 pp over value-only ADMIT and 3.72 pp over prefix windows under the same nominal character budget”; [b00102-63da6ab783] “ADMIT retains zero contamination”
- **Refusal repair improved pooled ADMIT EM but had a dataset-specific negative result on MMLongBench-Doc.**
  - Context: Initial-refusal repair was evaluated separately from support spans.
  - Evidence: [b00104-4637deb612] “Refusal repair raises pooled EM by 1.11 pp at 0.70 additional reader calls/q while retaining zero contamination.”; [b00104-4637deb612] “On MMLongBench-Doc, however, the typed score falls by 1.67 pp, with all losses on Not answerable questions”
- **Portability evaluations maintained zero contamination across eighteen frozen upstream pipelines and five dataset settings, but score changes relative to fail-open were not uniformly positive.**
  - Context: The paper reports controlled transfer rather than published benchmark scores.
  - Evidence: [b00107-6eb57f886d] “Across eighteen frozen pipelines, ADMIT reduces contamination from fail-open's 3.33 -- 9.33\% to zero”; [b00114-d54067b8c7] “Across the five settings, ADMIT reduces contamination from 15.53 -- 28.67\% to zero, with score changes of -1.09 to +1.00 pp relative to fail-open.”

## Experimental evaluation

### Datasets

- Primary static setting: M3 DocVQA validation queries with 2,324 candidate-complete records, split into disjoint calibration and reporting sets of 1,162 query IDs each.
  - Evidence: [b00058-8241bb6d9b] “Complete candidate records are available for 2 , 324 of the 2 , 441 validation queries.”; [b00058-8241bb6d9b] “split the retained queries into calibration and reporting sets of 1 , 162 query IDs (qids) each.”
- Dynamic evaluation used 300 questions sampled without replacement with ReAct, PlanRAG, and AutoGen; portability included eighteen pipelines and DUDE, TAT-QA, MMLongBench-Doc, and FRAMES settings.
  - Evidence: [b00064-5b2416daeb] “run the same 300 questions sampled without replacement from the static reporting partition ( 900 matched trajectories per policy).”; [b00069-cd8cd9afbf] “Dataset transfer uses PlanRAG with typed memory on 300 scalar-answer questions per dataset: DUDE (ANLS), TAT-QA (F _1 ), and MMLongBench-Doc”; [b00069-cd8cd9afbf] “FRAMES frames2024 uses multi-hop search without storing final outputs”

### Baselines

- Fail-open stores failed values, hard refusal withholds them and returns a refusal, and random withholding removes as many writes as ADMIT in injection replay.
  - Evidence: [b00065-6a15187a61] “After failed repair, fail-open stores and returns the pre-repair value. Hard refusal withholds it and returns a refusal; ADMIT withholds it but returns the pre-repair answer as UNVERIFIED”; [b00067-4347f6c2e2] “random withholding removes as many writes as ADMIT”
- Additional controls included Vanilla/no-memory references, final-support repair, prefix windows, and every-query repair.
  - Evidence: [b00148-3132088af8] “Vanilla single-pass”; [b00148-3132088af8] “Every-q repair & 43.46 & 14.80 & 35.28 & 2.000 & 16.01”

### Metrics

- Primary answer metric was relaxed substring EM; contamination, withheld-write rate, admission rate, and reader calls per query were also reported.
  - Evidence: [b00071-a2225c6ae8] “Primary static and dynamic M 3 DocVQA evaluations use relaxed substring EM”; [b00072-738866fb8b] “The lexical contamination rate is the fraction of trajectories with C( )=1”; [b00072-738866fb8b] “We count initial, synthesis, and repair reader calls per question”
- Alternative metrics included strict EM, word-boundary matching, token F1, ANLS, generalized accuracy, answer accuracy, answered-but-wrong rate, and relation-support labels.
  - Evidence: [b00197-56083959d3] “Strict normalized EM requires equality after lowercasing and whitespace normalization. Token F _1 uses multiset overlap of Unicode word tokens”; [b00069-cd8cd9afbf] “DUDE (ANLS), TAT-QA (F _1 ), and MMLongBench-Doc”; [b00250-01478dab66] “Answer accuracy is substring EM among non-refused final answers.”

### Ablations

- RepairRead, support spans, refusal repair, prefix-window context, and model-based lexical/relation/semantic verifiers were evaluated as separate components or diagnostics.
  - Evidence: [b00056-7e9c4a75dc] “We test support spans and refusal repair individually, not jointly.”; [b00329-5f170e62e3] “Agent & Verifier & Substr. EM & NC & Model invocations/q”

### Negative results

- Outside controlled injection, the paper does not establish that withholding improves downstream accuracy over fail-open.
  - Evidence: [b00129-ad8a5a2f38] “Outside controlled injection, we have not shown that withholding writes improves downstream accuracy over fail-open.”
- ADMIT scored below random withholding when source documents remained available at the 20% and 40% injection rates.
  - Evidence: [b00092-64a8c7f125] “ADMIT scores below random withholding at the 20\% and 40\% rates.”
- Shared-memory experiments found no accuracy benefit from lexical admission; confidence intervals for ADMIT versus fail-open included zero.
  - Evidence: [b00284-993743cfba] “These results do not establish an accuracy benefit from lexical admission in the shared-memory setting.”; [b00283-43ddbe9a5e] “all confidence intervals include zero.”


## Limitations

- Lexical presence is weaker than semantic evidence: the gate can accept values in unrelated words or planted distractors and can reject answers supported by images, paraphrases, or calculations.
  - Evidence: [b00127-52262fd189] “ADMIT may withhold answers supported by images, expressed as paraphrases, or derived through calculation when no matching OCR/text string is present.”; [b00127-52262fd189] “short values can pass by matching inside unrelated words”
- The controlled injection gains do not generalize to a demonstrated downstream-accuracy improvement in ordinary operation.
  - Evidence: [b00129-ad8a5a2f38] “Outside controlled injection, we have not shown that withholding writes improves downstream accuracy over fail-open.”
- Some experiments reuse samples or development settings, limiting confirmatory interpretation.
  - Evidence: [b00142-d60c6ac1f6] “Thus ``final'' identifies the reporting contract, not a fresh confirmatory sample.”; [b00266-0c590e0993] “The setup was developed on FRAMES”
- Human interface evidence is formative and not population-level evidence about trust or reliance.
  - Evidence: [b00316-d1deb0418e] “Population-level comprehension, trust, and reliance remain open questions.”
- The reported compute metric is heterogeneous model-invocation count rather than FLOPs or wall-clock-normalized cost.
  - Evidence: [b00332-9f20fae1a0] “These are not FLOP- or wall-clock-normalized costs.”

## Reproducibility

**Status:** partial

The paper provides unusually detailed execution contracts and recomputation artifacts, but independent reproduction still depends on obtaining upstream datasets, reader weights, derived evidence packets, and omitted full trajectories. Therefore reproducibility is strong for validation of released aggregates and partial for end-to-end reruns.

**Available artifacts**

- Public admission module, agent harnesses, runners, prompts, execution contracts, aggregate registry, compact per-query records, and recomputation scripts.
- Supplementary archive with auxiliary analyses and expanded tables.
- Pinned official scorer code and recorded prompt/output pairs for replay.

**Missing pieces**

- Full typed M3 DocVQA dynamic trajectories are not redistributed.
- Derived OCR/text evidence is not redistributed.
- Exact environment and complete upstream retrieval/graph-construction model-call details are not fully represented in the supplied blocks.
- Several headline dynamic samples reuse the original 300-qid sample and are not fresh confirmatory samples.

## AIDB assessment

- Novelty: The paper's central contribution is a clear interface-level separation between answer visibility and reusable-memory admission, combined with a bounded repair rule and typed memory projection. The supplied evidence supports this as a distinct systems framing, while the lexical verifier itself is intentionally simple.
- Usefulness: High for systems that need fail-closed memory reuse but fail-open user-facing answers. The strongest practical evidence is zero lexical contamination, improved source-blocked injection replay, and positive support-span results. Usefulness is lower when semantic, visual, or derived-value evidence is essential.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons are carefully specified and several limitations are candidly documented. However, the key downstream-accuracy benefit is strongest in injected contamination settings, while shared-memory experiments do not establish an accuracy gain and the lexical criterion has known semantic failure modes.

## Uncertainties

- **Whether lexical admission improves real downstream QA outside constructed contamination remains unresolved.** — This determines whether ADMIT is primarily an integrity safeguard or also a generally accuracy-improving memory policy.
  - Evidence: [b00129-ad8a5a2f38] “Outside controlled injection, we have not shown that withholding writes improves downstream accuracy over fail-open.”
- **How much performance depends on exact OCR quality, packet truncation, and reader-visible text composition.** — The gate can reject correct answers after OCR perturbation or truncation even when answer accuracy is unchanged.
  - Evidence: [b00335-53d06e3a21] “OCR errors inside the answer span thus cause rejections without changing answer accuracy.”
- **Whether semantic or relation-aware admission offers a favorable accuracy-cost trade-off in deployment.** — Model-based verifiers reject more writes and require substantially more model invocations, but lexical admission can accept unsupported relations.
  - Evidence: [b00330-ce2b7913b0] “the relation verifier adds 3.24 -- 4.50 model invocations/q and raises NO\_COMMIT by 28 -- 43 percentage points”; [b00118-81f428221e] “Majority-vote labels classified 86\% of accepted initial writes”

## Open questions

- Can a relation-aware admission policy improve downstream accuracy on naturally occurring, non-injected shared-memory workloads?
- What is the optimal combination of lexical, relational, citation-bound, and typed arithmetic checks?
- How should systems handle source trust, conflicting evidence, updates over time, and multiple claims in one write?
- How do tentative UNVERIFIED answers affect analyst trust, reliance, and error correction over longer workflows?

## Proposed AIDB experiments

- **Hypothesis:** On naturally occurring shared-memory document QA, relation-aware admission will reduce downstream errors relative to lexical ADMIT without unacceptable withholding.
  - Baseline: Lexical ADMIT with the same reader, memory interface, and source-access constraints.
  - Primary metric: Later-question official task score, with secondary metrics for contamination, withheld-write rate, and model invocations per query.
  - Stop condition: Stop if the relation-aware policy fails to exceed lexical ADMIT on the prespecified primary metric with a confidence interval excluding zero, or if its withholding or invocation cost exceeds a prespecified deployment budget.
- **Hypothesis:** A typed arithmetic verifier will recover correct derived answers that lexical ADMIT withholds while preserving memory integrity.
  - Baseline: Lexical ADMIT on arithmetic-heavy document QA questions.
  - Primary metric: Typed task score on derived-value questions, stratified by whether the answer string appears verbatim in OCR/text.
  - Stop condition: Stop if recovery does not improve the primary metric or if any admitted derived value violates an independently checked derivation contract.
- **Hypothesis:** A boundary-aware lexical gate will reduce unrelated substring admissions without materially reducing answer quality.
  - Baseline: Current normalized character-substring verifier.
  - Primary metric: Rate of relation-supported admitted writes and downstream substring/strict EM, with explicit distractor and OCR-perturbation strata.
  - Stop condition: Stop if boundary-aware admission lowers downstream primary score beyond a prespecified margin or fails to reduce unsupported admissions in the distractor audit.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:49.067298+00:00`
- Document SHA-256: `8957a3fb53d06c824d734ee42430c611005f5da5f064a17ae6bac14955108577`
- Metadata SHA-256: `f6600ba294b9a60ef1901b9913f4cfed7cdd18424407d61335eefd6841fc9153`
- Blocks: 374
- Deterministic repair attempts: 0
