# A Second Opinion for Memory: Label-Free Error Stratification and Selective Repair for Long-Term Conversational Agents

## Executive summary

The paper proposes DGMA, a label-free, verification-gated repair layer that reads one frozen conversational-memory store through decorrelated fact, turn, and session views. Cross-view agreement stratifies risk, while rescue, arbitration, escalation, and consensus act only when evidence-based checks pass. On LoCoMo, the pruned configuration reaches 80.5 versus 72.6 for the base reader at 15.5k tokens per question; it transfers unchanged to LongMemEval with a 5.8-point gain. Ablations support representation diversity, stratification, and gating. However, shared failures remain, unanswerable questions are not safely handled, and alternative answering models are not tested.

## Problem

**Statement.** Long-term conversational agents commonly use a single retrieve-and-generate path whose failures can appear confident. The paper frames the core problem as detecting and repairing wrong answers without answer-time labels, training, or memory writes.

**Why it matters.** The paper argues that deployment lacks labels and that damaging a correct answer is costlier than leaving a wrong answer unrepaired. Its proposed safety principle is to apply repair only when a label-free check separates right from wrong answers.

**Scope.** The supplied evidence covers DGMA, its three-view reader and policy card, LoCoMo and LongMemEval-S experiments, six layered external readers, answer-time cost, ablations, judge robustness, content-editing contrasts, and appendices on reproducibility and constants.

## Method

DGMA treats a memory system as a store M plus access policy π. The store remains frozen; adaptation occurs in the access policy. Fact, turn, and session views read the same store using different representations and produce answers with cited evidence or abstention. Fact–turn agreement defines risk tiers, and selective repair is gated by grounding, evidence-constrained arbitration, preconditions, retry agreement, and cross-arm consensus.

### Key components

- Frozen-store formulation: all adaptation occurs in the access policy rather than by changing stored memory.
- Three views: structured atomic facts, raw dialogue windows, and whole retrieved sessions, with the fact–turn pair used for stratification.
- Risk tiers based on agreement, disagreement, and joint failure; agreement is locked against downstream interventions.
- Repair arms: rescue for abstentions, arbitration for disagreement, escalation with precondition-directed retries, and consensus across decorrelated arms.
- A human-readable policy card is fit once from configuration-time traces, then frozen for evaluation.

### Assumptions

- The fact and turn views have sufficiently different failure modes for agreement to be informative.
- Answer-local verification can bound answer-local interventions, but cannot safely verify persistent memory edits.
- The rescue mechanism assumes evaluated questions are answerable; the paper explicitly says it does not build an abstention-preserving gate for unanswerable inputs.
- The Bayes-style factorization uses near-independent view errors and treats fuzzy matching as answer identity; the paper says measured tiers absorb these approximations.
- The reported transfer and robustness evidence does not establish behavior under alternative answering models.

## Main claims

- **DGMA’s central criterion is that a label-free check is useful only when its outcome differs between wrong and right answers; decorrelated readings provide that separation while self-agreement does not.**
  - Evidence: [b00010-3f4e3de42e] “Useful checks have one defining property: a label-free predicate informs about an answer exactly when its outcome differs between right and wrong answers.”; [b00162-fcbc85840c] “Under repetition, wrong answers survive single-view resampling at 86%, near the 92% self-agreement of right answers, so self-agreement certifies almost nothing.”
- **DGMA adapts memory access without modifying the stored memory.**
  - Evidence: [b00026-810c1ee1e8] “All adaptation in DGMA happens in π; the store M is never modified”
- **The fact–turn pair is the principal stratifier because the views are designed to fail differently; the session view is used as an additional repair voter and evidence source.**
  - Evidence: [b00035-efe02bea8f] “The fact–turn pair is the most decorrelated and carries the stratifier. The session view shares the turn view’s surface reading, so it stays out of the stratifier”
- **The policy is conservative: repair outputs are retained only when verification predicates hold, and agreement is preserved rather than arbitrated.**
  - Evidence: [b00044-b70516d662] “outputs are kept only when a verification predicate holds, so every action errs toward inaction.”; [b00046-4f61648cd0] “Preserve is the null instantiation: agreement marks risk at its minimum, so agreements are locked against every downstream mechanism”
- **The paper locates safe label-free adaptation in reading rather than persistent content editing.**
  - Evidence: [b00083-294bf09eae] “label-free adaptation succeeded in reading, not in rewriting.”

## Results

- **On the base LoCoMo reader, agreement has 14.5% error while joint failure has 70.9% error, demonstrating strong risk stratification.**
  - Context: This is the paper’s central signal result and motivates selective repair of non-agreement cases.
  - Evidence: [b00010-3f4e3de42e] “On LoCoMo the resulting stratification is sharp, 14.5% error under agreement against 70.9% under joint failure.”
- **The full DGMA configuration reaches 80.3 overall on LoCoMo, with a net gain of +7.7 over the 72.6 base reader; answer-format stabilization contributes +1.8 and the gated layer contributes +5.9.**
  - Context: The comparison is reported under one frozen protocol, with the repair layer leaving storage unchanged.
  - Evidence: [b00059-f4c94d2d13] “DGMA adds +7.7 without modifying storage: +1.8 from answer-format stabilization (a reader-side prompt fix) and +5.9 from the layer with every trigger enabled, reaching 80.3”; [b00003-ac74d9043d] “DGMA raises LoCoMo from 72.6 to 80.3”
- **After disabling the coverage retry through label-informed pruning, LoCoMo reaches 80.5, and the pruned configuration costs 15.5k answer-time tokens per question versus an estimated 20k for full context.**
  - Context: The pruning uses labels only at configuration time; the deployed repair policy remains label-free at answer time.
  - Evidence: [b00059-f4c94d2d13] “One label-informed pruning, disabling the coverage retry, adds the remaining 0.2 to 80.5”; [b00071-a23d1b5cd0] “The pruned configuration scores 80.5 at 15.5k tokens per question, versus 72.7 at an estimated 20k for our full-context baseline”
- **The unchanged configuration transfers to LongMemEval-S and obtains a 5.8-point gain; the frozen DGMA row has 79.4 overall accuracy versus 73.6 for the frozen base.**
  - Context: The transfer is a single run without benchmark-specific adaptation, using the LoCoMo configuration.
  - Evidence: [b00063-757c169857] “Table 2 evaluates the pruned LoCoMo configuration on LongMemEval-S, run once without benchmark-specific adaptation”; [b00064-81bf7aef65] “Base (ours, frozen) 91.4 80.4 73.3 63.9 71.4 73.1 73.6 DGMA (frozen) 92.9 85.7 83.3 66.2 84.2 75.6 79.4”; [b00003-ac74d9043d] “transfers unchanged to LongMemEval for a 5.8-point gain”
- **The main ablations support both decorrelated representation diversity and gated protection: removing the turn view costs −4.9, same-view resampling costs −5.2, removing stratification costs −2.5, and removing gates costs −2.8.**
  - Context: These are LoCoMo deltas against full DGMA; the paper notes that intervals crossing zero are directional.
  - Evidence: [b00068-52b30b7780] “w/o turn view −4.9 [−6.4,−3.4]”; [b00068-52b30b7780] “same-view resampling ×3 −5.2 [−6.8,−3.7]”; [b00068-52b30b7780] “w/o stratification (arbitrate all) −2.5 [−3.7,−1.3] w/o gates (accept arb. winners) −2.8 [−4.1,−1.6]”

## Experimental evaluation

### Datasets

- LoCoMo: 10 conversations and 1,540 questions over four categories after excluding the adversarial category.
  - Evidence: [b00056-d2f751d5c9] “LoCoMo (Maharana et al. 2024) has 10 conversations and 1,540 questions over four categories after excluding the adversarial category”
- LongMemEval-S: 500 questions; views, gates, thresholds, and policy card are identical on both benchmarks.
  - Evidence: [b00056-d2f751d5c9] “LongMemEval-S (Wu et al. 2025) has 500 questions; views, gates, thresholds, and policy card are identical on both”

### Baselines

- The LoCoMo comparisons include a 72.6 base reader, a 72.7 full-context baseline, self-consistency@5, same-view machinery, and several published or re-run memory systems.
  - Evidence: [b00177-803db72ba9] “Memory base (ours) 72.6 7.0k Full-context 72.7 20k∗”; [b00177-803db72ba9] “base + self-consistency@5 73.9 31k”; [b00177-803db72ba9] “Same-view machinery 75.3 13k”
- The paper also compares against six external readers with DGMA installed using identical constants.
  - Evidence: [b00052-99bacc843f] “The same repair layer installed on those readers (identical constants)”

### Metrics

- Primary benchmark metric: LLM-as-a-Judge overall score J, with question-type scores and answer-time prompt plus completion tokens per question.
  - Evidence: [b00053-2b2e637848] “Table 1: LoCoMo LLM-as-a-Judge scores by question type”; [b00056-d2f751d5c9] “Answer-time cost is prompt plus completion tokens per question, metered method-side”
- Risk stratification is measured by tier error rates and likelihood ratio Λ; intervals use conversation-level cluster bootstrap on LoCoMo and question-level cluster bootstrap on LongMemEval.
  - Evidence: [b00153-b1456e4908] “The base error rate is 29% over 1540 questions. Structural signals separate from Λ=1 in both directions”; [b00056-d2f751d5c9] “Paired comparisons use McNemar’s test, and intervals use conversation-level cluster bootstrap (10 clusters).”

### Ablations

- Representation and policy ablations remove the turn or session view, replace decorrelated views with same-view resampling, remove stratification, remove gates, remove abstention rescue, and remove selected predicates.
  - Evidence: [b00067-655f951879] “Table 3 removes one mechanism at a time; the grid separates the layer’s two jobs.”
- A contrast evaluates three label-free content-editing operators: re-extraction, targeted fact addition, and faithful rewriting.
  - Evidence: [b00068-52b30b7780] “re-extraction / fact addition / rewriting −3.8 / −3.5 / −3.9”

### Negative results

- All tested label-free content editors lose accuracy at full scale because added material displaces useful retrieved facts.
  - Evidence: [b00079-2d6066c99a] “All three label-free editors fail at full scale: re-extraction −3.8, targeted fact addition −3.5, and faithful rewriting −3.9.”
- The open-domain category does not improve, which the paper attributes to errors that no view can locate through agreement.
  - Evidence: [b00059-f4c94d2d13] “The edge is open-domain, the highest-error category, which does not move”
- Self-consistency and verbalized confidence do not separate errors at matched coverage.
  - Evidence: [b00077-3ac95daa4e] “At 54% coverage, tier risk yields 14.5% error versus 25.9% for self-consistency and 28.3% for verbalized confidence.”
- Letting correlated turn and session views outvote the fact view is harmful.
  - Evidence: [b00077-3ac95daa4e] “Letting the correlated turn and session views outvote the fact view is net-negative at +11/−15”


## Limitations

- The agree tier retains shared failures: both readings can produce the same wrong answer.
  - Evidence: [b00081-f774f314cb] “The agree tier still errs 14.5% when both readings fail in the same direction”
- Rescue assumes answerable questions and lacks a gate that preserves abstention for unanswerable inputs.
  - Evidence: [b00081-f774f314cb] “rescue assumes answerable questions and lacks an abstention-preserving gate for unanswerable inputs”
- Arbitration uses a fixed challenger position, and the symmetric variant is worse; positional bias remains unexcluded.
  - Evidence: [b00081-f774f314cb] “arbitration keeps a fixed challenger position (symmetric variant −1.0; positional bias, Zheng et al. 2023, unexcluded).”
- Robustness spans seven readers and five judge protocols but does not test alternative answering models.
  - Evidence: [b00081-f774f314cb] “but not alternative answering models; a self-separating backbone may reduce the need for decorrelation.”
- LongMemEval transfer is a single run without benchmark-specific adaptation, limiting the strength of the transfer evidence.
  - Evidence: [b00063-757c169857] “run once without benchmark-specific adaptation”
- The paper states that the benchmark’s LoCoMo id-to-name category mapping is undocumented.
  - Evidence: [b00056-d2f751d5c9] “LoCoMo’s id-to-name mapping being undocumented”

## Reproducibility

**Status:** partial

Reproducibility is stronger than usual at the specification level: the paper gives prompts, constants, retrieval depths, judge details, policy-card rules, and frozen configurations. It remains partial because release is stated as future-facing, the supplied material does not establish artifact availability, and important robustness dimensions remain untested.

**Available artifacts**

- The paper states that the full experiment harness, configurations, prompts, and analysis scripts will be released under a permissive license upon publication.
- The supplied blocks include deployed prompts, constants, retrieval settings, configuration maps, policy-card rules, and worked repair traces.

**Missing pieces**

- The supplied evidence does not provide an already released repository or executable artifact.
- The LongMemEval transfer is run once, so repeated-run variance for that transfer is not established.
- Alternative answering-model implementations are not evaluated.

## AIDB assessment

- Novelty: High within the supplied evidence. The paper combines cross-representation agreement, explicit label-free risk strata, verification-gated repair, and a frozen memory store; it claims this is the first long-term conversational-memory system to derive such strata and gate repair on them.
- Usefulness: High for memory systems where answer-time labels are unavailable and answer-local interventions are cheaper or safer than persistent memory edits. The strongest practical signal is the reported accuracy-cost tradeoff and transfer to a second benchmark.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, ablations, held-out configuration, judge robustness, human audit, and explicit failure analysis support serious consideration. Confidence is medium rather than high because the evidence is concentrated on one answering-model family, LongMemEval transfer is run once, shared failures remain, and the promised artifact release is not established in the supplied blocks.

## Uncertainties

- **How well DGMA transfers to answering models outside the tested model family is unresolved.** — The core signal and repair behavior may depend on the answering model’s error correlations and citation behavior.
  - Evidence: [b00081-f774f314cb] “but not alternative answering models; a self-separating backbone may reduce the need for decorrelation.”
- **The degree to which label-informed trigger pruning inflates the reported final operating point is not fully separable from the label-free mechanism in the supplied evidence.** — The final 80.5 configuration uses a configuration-time label-informed decision, while deployment itself is label-free.
  - Evidence: [b00029-723f7ceee5] “Labels are consulted twice at configuration time and never after”
- **The 14.5% agree-tier error bounds the residual risk of the preservation strategy on the reported LoCoMo build but may change with store construction, reader, or model.** — Agreement is locked and therefore shared failures are not exposed to repair.
  - Evidence: [b00042-3a3040d1de] “the 14.5% residual error inside the agree tier is the shared-failure mass.”
- **The practical cost and value of policy-card distillation relative to full DGMA may depend on deployment traffic and the distribution of trigger events.** — The policy card retains less accuracy than full DGMA but uses fewer tokens; the supplied evidence does not provide a deployment-level workload analysis.
  - Evidence: [b00177-803db72ba9] “DGMA (full, ours) 80.5 15.5k DGMA w/ coverage retry 80.3 22.6k Policy card (distilled) 78.2 12k”

## Open questions

- Does DGMA retain its gains across substantially different answering models, citation formats, and memory stores?
- Can an abstention-preserving gate improve behavior on genuinely unanswerable questions without reducing rescue gains on answerable ones?
- How stable are the risk-tier rates and verifier audits over time as conversations, ingestion pipelines, and retrieval indexes change?
- Can symmetric or randomized arbitration remove positional bias without sacrificing the reported gains?
- What is the smallest set of views and repair arms that preserves most of the gain under a fixed token budget?

## Proposed AIDB experiments

- **Hypothesis:** DGMA’s gain is caused by decorrelated error geometry rather than a model-specific artifact.
  - Baseline: The same frozen memory store, base reader, and repair budget with DGMA replaced by same-view resampling and self-consistency@5.
  - Primary metric: Paired overall judge score and fraction of base errors recovered, reported by answering model and fact–turn error correlation.
  - Stop condition: Stop the experiment if DGMA does not outperform same-view resampling on at least two independently chosen answering models, or if the recovery advantage is not positive on either benchmark.
- **Hypothesis:** An abstention-preserving gate can reduce harmful answers on unanswerable questions while retaining rescue benefits on answerable questions.
  - Baseline: Current DGMA rescue, which substitutes a grounded candidate for abstention without an abstention-preserving gate.
  - Primary metric: Accuracy on answerable questions, abstention precision on unanswerable questions, and wrong-to-right versus right-to-wrong flips.
  - Stop condition: Reject the gate if answerable-question accuracy decreases without a compensating reduction in false answers on unanswerable questions, or if its net flip count is negative.
- **Hypothesis:** Risk-directed allocation provides a better accuracy-cost frontier than undirected resampling across changing query mixes.
  - Baseline: Base reader, self-consistency@5, and the distilled policy card at matched token budgets.
  - Primary metric: Overall judge score as a function of answer-time tokens per question, with separate curves for temporal, open-domain, and multi-session questions.
  - Stop condition: Stop if DGMA is not Pareto-improving over the baselines at any matched budget, or if its advantage disappears on a held-out query mix.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:39.588278+00:00`
- Document SHA-256: `2ffc230d63c0a8b0ca38d9673384d79fb107883cc96af4b2b870af94106b7ac2`
- Metadata SHA-256: `6b8f664c59d88b7b2a69535ff91c99685c09cc750061023cf50dc8882477e4bf`
- Blocks: 237
- Deterministic repair attempts: 0
