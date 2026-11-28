# Letting Models Manage Their Own Context: Where We Stand

## Executive summary

The paper compares harness-triggered compaction with model-controlled context editing in NOOA. Its strongest controlled result is GPT-6.1 Sol’s OfficeQA gain at a tight budget; Kimi also improves while processing fewer cumulative input tokens. Behavioral analysis shows large model differences in API use, compression, retrieval, and sensitivity to timing prompts. A suffix-KV-reuse prototype reduces prefill work without measurable accuracy loss, but only for one open model and one serving engine. The evidence supports further experimentation, not universal adoption: benchmarks are small, long-horizon pressure is simulated, several gains are model-dependent, and end-to-end latency and cost are unmeasured.

## Problem

**Statement.** Agent histories grow through tool calls, outputs, and model turns; conventional harnesses compact them using fixed heuristics. The paper asks whether current models can instead decide when and what to compact, whether this improves task performance, and whether serving systems can make such edits computationally cheaper.

**Why it matters.** Harness-driven summarization may discard task-relevant information, while retaining excessive history can make relevant evidence harder to use. A successful model-driven policy could jointly improve accuracy and token efficiency, but internal edits can invalidate cached computation and therefore need serving-system support.

**Scope.** The study covers document research and machine-learning engineering, compares two context-management strategies across several context budgets and four models, analyzes context-API behavior and prompt timing, and separately evaluates suffix KV reuse with one open model and one serving engine.

## Method

The authors expose NOOA’s context API to the model, allowing it to replace selected event ranges with summaries and later retrieve archived originals. They compare this model-driven policy with a harness policy that automatically summarizes earlier history near the budget limit. Context budgets are swept to induce different levels of pressure. Evaluation combines task scores, token consumption, API-use traces, compaction timing, compression, retrieval behavior, and a serving prototype that reuses cached states for unchanged suffix text.

### Key components

- NOOA context editing: the model inspects its event history, collapses a selected range into a summary, and may retrieve archived events by their original tags.
- Harness-driven control: automatic summarization begins at the stated budget threshold while preserving initial instructions and recent events.
- Model-driven treatment: models receive the context API, a live usage indicator, a timing instruction, and a warning as the context nears its limit.
- Budget intervention: hard request limits create controlled context pressure; an overflow fallback removes old events and eventually marks persistent failures wrong.
- Behavioral tracing: the analysis measures whether models compact, how much a call shrinks the request, whether archived content is reopened, and when the first compaction occurs.
- Serving intervention: a suffix-KV-reuse prototype in SGLang is compared with standard prefix caching after context edits.

### Assumptions

- Reduced context budgets are treated as a proxy for genuinely longer tasks, although the authors explicitly acknowledge that the proxy does not reproduce every property of long-horizon work.
- Task scores after the overflow fallback are treated as outcomes of the overall strategy, even though dropping the oldest events may itself change scores.
- Recorded cumulative input tokens are used as an efficiency measure, but they do not directly determine serving cost when cache reuse differs.
- The prompt timing instruction is part of the primary model-driven treatment; removing it changes both compaction behavior and, for some models, accuracy.
- The suffix-reuse approximation is judged by measured task reward and prefill work, rather than exact equivalence to full recomputation or end-to-end cost.

## Main claims

- **Model-driven context management can outperform fixed harness compaction at the same context budget, but the advantage is concentrated at tight budgets and depends strongly on the model.**
  - Evidence: [b00029-1e3c8d89b4] “models that understand and use NOOA’s context API effectively can reach substantially higher accuracy at the same context budget compared to harness-driven compaction”; [b00034-7645994e30] “The strongest gains are at tight budgets, where the agent has to manage its history repeatedly to make progress, and they shrink as the budget grows.”; [b00029-1e3c8d89b4] “However, we found that gains are not consistent across all models”
- **Current models exhibit materially different context-management policies even under the same interface and instructions.**
  - Evidence: [b00038-90151a7450] “All models receive the same context API and instructions, yet they use them very differently.”; [b00040-4cdfb83071] “The effect of each compaction varies as well.”; [b00052-1dd3338137] “Removing the instruction changes the behavior substantially for some of them”
- **Reusing cached states for unchanged suffix text can reduce recomputation after a context edit, although the evidence is limited to a prototype setting.**
  - Evidence: [b00069-b2d2758441] “it cut prefill compute by 4–15% per request compared with standard prefix caching, with no measurable impact on task accuracy”; [b00083-8169ec9747] “The suffix KV-reuse prototype was evaluated with one open model (Qwen3.6-27B) in one serving engine.”

## Results

- **On OfficeQA Pro v2, GPT-6.1 Sol’s score at a 32K budget rose from 21% under harness-driven management to 56% under model-driven management, described as nearly a threefold gain.**
  - Context: This is the paper’s strongest headline accuracy comparison. The supplied text does not provide confidence intervals or a significance test for this particular difference, so its magnitude should be interpreted alongside the small-benchmark caveat.
  - Evidence: [b00004-08217cc222] “GPT 6.1 nearly triples its score at a 32K budget on OfficeQA Pro v2 (21% → 56%)”; [b00077-868fc4c674] “OfficeQA Pro v2 has 90 questions and MLE-bench Lite has 22 competitions, so small differences between strategies or models may not be significant.”
- **For Kimi K3 at a 32K budget, the model-driven agent processed 41% fewer cumulative input tokens—36M rather than 62M—while its score increased from 41% to 43%.**
  - Context: This controlled same-budget comparison demonstrates that equal maximum window size does not imply equal cumulative processing. The score improvement is small, whereas the token reduction is substantial.
  - Evidence: [b00056-f8de83bc73] “At a 32K budget, both strategies have the same maximum context size, yet the model-driven agent processes 41% fewer cumulative input tokens (36M vs. 62M)”; [b00056-f8de83bc73] “and scores slightly higher (43% vs. 41%).”
- **API adoption varied sharply: GPT, Kimi, and DeepSeek used it in 42–53% of tasks, whereas Opus edited its context in only 4%. Per-call median shrinkage was 3.7× for GPT, 2.1× for Kimi, 1.8× for DeepSeek, and 1.5× for Opus.**
  - Context: The behavior traces indicate that exposing an identical capability is insufficient to produce a common policy. GPT’s more aggressive compression also led to more reopening of archived material, so compression strength alone is not a complete measure of quality.
  - Evidence: [b00038-90151a7450] “GPT, Kimi, and DeepSeek call it in 42–53% of tasks. Opus rarely reaches for it: it edits its context in only 4% of tasks”; [b00040-4cdfb83071] “the request shrinks by a median of 3.7×”; [b00040-4cdfb83071] “the median is 2.1× for Kimi, 1.8× for DeepSeek, and 1.5× for Opus.”
- **Removing the timing instruction induced early compaction: Kimi shifted from about 84% to 29% of its budget at 128K, DeepSeek from 83% to 40% at 256K, and Opus compacted at a median 16% at 128K. At budgets of 128K and above, the no-instruction Kimi and DeepSeek variants scored about 8 points below the harness baseline.**
  - Context: This ablation is consequential: prompt wording changes the learned operational policy, and excessive early compaction can trade away accuracy. GPT and Opus did not show a comparable accuracy change in the reported comparison.
  - Evidence: [b00055-700ec36c8b] “Kimi’s median first compaction drops from about 84% of the budget to 29% at 128K, and DeepSeek’s from 83% to 40% at 256K.”; [b00055-700ec36c8b] “at a median of 16% of the budget at 128K.”; [b00059-dbfe04cdaa] “At budgets of 128K and above, the variants without the timing instruction score about 8 points below the harness baseline for Kimi and DeepSeek.”
- **With Qwen3.6-27B at 32K context, suffix KV reuse reduced prefilled input work by 4–15% per request relative to standard prefix caching, with no measurable task-accuracy impact across the tested benchmarks.**
  - Context: This supports the systems-side premise that context edits can preserve more reusable computation. It does not establish a corresponding reduction in end-to-end latency or monetary cost.
  - Evidence: [b00069-b2d2758441] “using Qwen3.6-27B (Qwen Team, 2026).”; [b00069-b2d2758441] “it cut prefill compute by 4–15% per request compared with standard prefix caching, with no measurable impact on task accuracy”; [b00073-cf75f23d06] “Qwen3.6-27B at 32K context”

## Experimental evaluation

### Datasets

- OfficeQA Pro v2: a document-research benchmark whose questions concern U.S. federal receipts and expenditures; agents search a large pre-parsed corpus, creating evidence-retention pressure.
  - Evidence: [b00019-fd7d3ca283] “OfficeQA Pro v2 (Databricks AI Research Team, 2026) contains 90 questions about U.S. federal receipts and expenditures.”; [b00019-fd7d3ca283] “The agent answers them by searching and reading a large pre-parsed document corpus.”
- MLE-bench Lite: machine-learning engineering tasks requiring dataset inspection, coding, debugging, evaluation, and prediction submission.
  - Evidence: [b00020-806c0fb69b] “MLE-bench Lite (Chan et al., 2024; OpenAI, ) contains 22 Kaggle competitions”; [b00020-806c0fb69b] “the agent has to inspect datasets, write and debug code, evaluate results, and submit predictions.”
- DeepSWE is included only in the suffix-KV-reuse serving evaluation described in the supplied blocks.
  - Evidence: [b00069-b2d2758441] “On MLE-bench Lite, OfficeQA Pro and the agentic coding benchmark DeepSWE (Datacurve, 2026)”

### Baselines

- Harness-driven compaction summarizes earlier history when usage reaches the configured threshold while retaining the initial instructions and recent events.
  - Evidence: [b00022-1d4af5768c] “at 80% of the context budget, the harness summarizes the earlier history, preserving the initial instructions and the 10 most recent events.”
- The serving comparison uses standard prefix caching as the baseline for suffix KV reuse.
  - Evidence: [b00073-cf75f23d06] “Suffix KV reuse versus standard prefix caching”

### Metrics

- OfficeQA score is the share of passed tasks over all trials, with errors included.
  - Evidence: [b00031-e9c17c496a] “Score is passed tasks over all 90 trials, including errors.”
- MLE-bench Lite uses mean leaderboard percentile, with absent scores treated as zero.
  - Evidence: [b00033-319f529df7] “Scores are leaderboard percentile (missing scores count as zero).”
- Efficiency is measured using cumulative input tokens for OfficeQA and total recorded input plus output tokens for MLE-bench Lite.
  - Evidence: [b00064-3d38be539d] “Cumulative input counts all input tokens, cached or not, at every turn.”; [b00066-e4a1751e11] “Token usage is the total recorded input and output tokens per run, including repeated prompts.”
- Behavioral metrics include the fraction of tasks with a compaction call, compression factor, later retrieval of archived events, and context usage at first compaction.
  - Evidence: [b00039-5d0f0448ea] “Share of tasks with at least one compaction call”; [b00043-0a86d58c44] “compression factor per compaction call”; [b00054-7b1d94d625] “Context in use at the first compaction: median % of the context budget”
- The serving experiment measures reduction in prefilled input tokens and benchmark-specific reward change.
  - Evidence: [b00073-cf75f23d06] “Left: reduction in prefilled input tokens per request. Right: change in reward, measured in each benchmark’s own metric”

### Ablations

- The principal behavioral ablation removes the instruction telling models when to consider compaction and compares first-compaction timing.
  - Evidence: [b00052-1dd3338137] “With the instruction to consider compacting only at 85% usage, most models wait until they are close to that point.”; [b00052-1dd3338137] “Removing the instruction changes the behavior substantially for some of them”
- Suffix KV reuse is evaluated against ordinary prefix caching under both model-driven and harness-driven context management.
  - Evidence: [b00073-cf75f23d06] “under model-driven (NOOA’s context API) and harness-driven (summarize, keep the last 10 events) context management.”

### Negative results

- Model-driven gains do not generalize uniformly: DeepSeek improves less, and Opus seldom invokes the API.
  - Evidence: [b00029-1e3c8d89b4] “DeepSeek V4 Pro shows less improvement, and Opus 5.5 rarely uses the context API.”
- On MLE-bench Lite, the effect is smaller and restricted to the tightest budgets.
  - Evidence: [b00034-7645994e30] “On MLE-bench Lite the effect is much smaller and limited to the tightest budgets”
- GPT does not show the cumulative-input-token saving reported for Kimi, while other models lie between them.
  - Evidence: [b00062-e92231de2f] “The effect varies by model: GPT shows no comparable saving, and the other models fall in between”
- Removing timing guidance harms the reported Kimi and DeepSeek variants at larger budgets, while GPT and Opus do not show a comparable accuracy change.
  - Evidence: [b00059-dbfe04cdaa] “the variants without the timing instruction score about 8 points below the harness baseline for Kimi and DeepSeek.”; [b00059-dbfe04cdaa] “GPT and Opus show no comparable change in accuracy.”


## Limitations

- The task samples are small, making modest differences potentially indistinguishable from sampling variation.
  - Evidence: [b00077-868fc4c674] “Small benchmarks.”; [b00077-868fc4c674] “small differences between strategies or models may not be significant.”
- Budget restriction simulates context pressure rather than evaluating genuinely long-horizon work, and the overflow fallback is a possible confounder.
  - Evidence: [b00079-5297b1acc8] “This is a proxy: it does not capture every property of genuinely long-horizon work”; [b00079-5297b1acc8] “the fallback that drops the oldest events at the limit can itself affect scores.”
- Only four primary models are evaluated, their training histories are unknown, and the proposed training-based explanation for GPT’s behavior is untested.
  - Evidence: [b00081-adc064955d] “We evaluate four models and do not know how they were trained.”; [b00081-adc064955d] “Our explanation for GPT’s stronger results is a conjecture, not a tested claim.”
- The KV-reuse study uses one open model and one serving engine; it measures prefill compute rather than operational latency or cost and relies on an approximation.
  - Evidence: [b00083-8169ec9747] “The suffix KV-reuse prototype was evaluated with one open model (Qwen3.6-27B) in one serving engine.”; [b00083-8169ec9747] “It is an approximation to full recomputation, and we measured prefill compute, not end-to-end latency or cost.”
- Token totals alone are an incomplete cost proxy because internal edits can invalidate cached computation after the edit point.
  - Evidence: [b00067-e047aa9b98] “input-token counts tell only part of the story.”; [b00067-e047aa9b98] “a shorter context isn’t automatically cheaper.”

## Reproducibility

**Status:** weak

The paper provides enough design detail to understand the intervention and reproduce an approximate study, but not enough supplied artifact and configuration detail for an independent exact replication. Reproducibility is therefore weak despite clear descriptions of the main policies and benchmarks.

**Available artifacts**

- The paper names NOOA as an open-source agent harness.
- The evaluated benchmarks, model names, context-budget range, primary strategy prompts, overflow behavior, and headline metrics are described.
- The serving prototype is identified as an SGLang implementation using Qwen3.6-27B.

**Missing pieces**

- No repository URL, commit hash, experiment configuration bundle, or executable reproduction instructions are supplied in the provided blocks.
- Exact prompts and context-pressure warning text are not reproduced.
- Sampling parameters, model endpoints or checkpoints, replicate counts by condition, random seeds, and complete per-run outputs are not supplied.
- The suffix-KV-reuse implementation or patch is not linked in the supplied material.
- The figures’ underlying numeric tables, uncertainty estimates for most comparisons, and formal significance tests are absent.
- Hardware, serving configuration, latency measurements, and cost measurements are not reported in the supplied blocks.

## AIDB assessment

- Novelty: Moderate to high empirical novelty. The context API and suffix-cache idea are placed alongside related work rather than presented as wholly unprecedented; the distinctive contribution is a shared empirical comparison of current models, their behavioral policies under pressure, prompt sensitivity, and serving-side cache reuse.
- Usefulness: High for agent-harness and inference teams deciding whether to expose context editing. The paper identifies when the approach is promising, which traces should be monitored, and why token savings must be separated from actual compute savings. Its direct deployment guidance remains provisional because behavior varies substantially by model.
- Confidence: medium
- Recommended action: read
- Rationale: The strongest comparisons justify serious prototyping, especially for document-heavy agents under tight context limits. Adoption should wait for replication on the intended model, workload, prompts, and serving stack, with end-to-end latency and cost rather than cumulative tokens alone.

## Uncertainties

- **It is unresolved whether GPT’s stronger behavior reflects specific training for context management, broader tool-use competence, interface familiarity, or another model property.** — The answer determines whether better prompting is sufficient or whether reliable context editing requires dedicated training.
  - Evidence: [b00048-ce05086b45] “We conjecture that training for model-driven context management may contribute to GPT’s stronger results.”; [b00048-ce05086b45] “The feature’s existence does not tell us how the evaluated model was trained”
- **The generalization from compressed-window experiments to naturally long, multi-stage agent work is unknown.** — Real long-horizon tasks may have different dependency structures, failure recovery patterns, and evidence-retention needs than short tasks placed under artificial pressure.
  - Evidence: [b00079-5297b1acc8] “We shrink the context budget to emulate longer tasks.”; [b00079-5297b1acc8] “it does not capture every property of genuinely long-horizon work”
- **The operational value of suffix KV reuse is uncertain because prefill reduction has not been translated into end-to-end latency, throughput, memory, or cost.** — A serving optimization can reduce one compute component without materially improving user-visible or economic performance.
  - Evidence: [b00083-8169ec9747] “we measured prefill compute, not end-to-end latency or cost.”
- **The reported absence of measurable accuracy loss under suffix reuse may reflect limited statistical power rather than exact behavioral equivalence.** — Approximate cache reuse could introduce small or workload-specific quality changes that the current evaluation cannot detect.
  - Evidence: [b00069-b2d2758441] “with no measurable impact on task accuracy”; [b00077-868fc4c674] “small differences between strategies or models may not be significant.”

## Open questions

- Does model-driven compaction remain beneficial on naturally long tasks without artificial context-budget restriction or event-dropping fallback?
- Which component drives gains: control of compaction timing, selection of event ranges, summary quality, or the ability to retrieve archived originals?
- Can explicit training produce reliable API use across model families without causing premature compaction or excessive retrieval?
- How sensitive are outcomes to the exact timing instruction, warning text, compaction threshold, and number of preserved recent events?
- Do suffix-reuse gains persist across model architectures, quantization schemes, serving engines, concurrency levels, and edit locations?
- What are the effects on end-to-end latency, throughput, peak KV memory, energy, and monetary cost?
- Are archived-event retrievals correcting useful aggressive compression, or revealing avoidable information loss from poor summaries?
- Would significance testing and per-task paired analysis confirm that the smaller reported score differences are robust?

## Proposed AIDB experiments

- **Hypothesis:** On genuinely long, multi-stage document-research tasks, model-driven context editing preserves final-answer quality better than fixed-threshold harness compaction without increasing end-to-end serving cost.
  - Baseline: The paper’s harness-driven policy, using identical models, tools, task instances, and serving infrastructure; include a no-compaction condition wherever the native window permits it.
  - Primary metric: Paired task success at matched end-to-end monetary cost, with latency and context-overflow failure rate as required secondary measures.
  - Stop condition: Stop after the preregistered sample provides sufficient power for the smallest operationally relevant paired success-rate difference, or earlier if the model-driven arm exceeds the baseline’s overflow-failure safety bound.
- **Hypothesis:** Dedicated context-management training improves range selection and summary quality rather than merely increasing API-call frequency.
  - Baseline: The same base model with the paper’s prompting-only model-driven policy and an API-disabled harness-driven control.
  - Primary metric: Task success per unit of serving cost, stratified by compaction precision, archived-event retrieval rate, and information-recovery failures on instrumented evidence dependencies.
  - Stop condition: Reject the hypothesis if training raises API usage but does not improve preregistered task success per cost, or if evidence-loss failures exceed the prompting-only baseline’s bound.
- **Hypothesis:** Suffix KV reuse yields a meaningful end-to-end benefit without detectable quality degradation across multiple models and serving engines.
  - Baseline: Standard prefix caching under identical requests, edit positions, batching, hardware, and context-management policies.
  - Primary metric: End-to-end request latency at matched task reward; also record throughput, prefill work, peak KV memory, and cost.
  - Stop condition: Stop expansion if the confidence interval excludes the minimum useful latency improvement or if any benchmark crosses the preregistered non-inferiority margin for task reward.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:35:50.432466+00:00`
- Document SHA-256: `8751f3854f9b85f97c8f8589976b9a60421306f9097c6c3eddd3520af34a8c20`
- Metadata SHA-256: `106dcdf183baa2fac899e569551caefb21e7a7c092c625bce3a739762b9b45a5`
- Blocks: 123
- Deterministic repair attempts: 0
