# Guarding Memory Validity: Learning Joint Schema and Content Maintenance for Trustworthy Self-Evolving Agents

## Executive summary

SOMem addresses memory self-pollution by jointly evolving a Directory–Attribute–Entry schema and versioned content under one policy. SCOPO adds intermediate-state rewards for semantic validity and schema health. On BEAM, SOMem leads Overall at 100K, 500K, and 1M scales, while ablations show that explicit versioning and periodic maintenance are consequential. LoCoMo results support cross-benchmark generalization, but evaluation uses single runs and LLM judging, and the study is limited to English textual dialogues and simulated trajectories.

## Problem

**Statement.** The paper studies long-horizon agents whose persistent memories accumulate outdated claims, mistaken overwrites, and unresolved contradictions. It frames the objective as preserving semantic validity and schema health while jointly adapting memory organization and content.

**Why it matters.** The stated failure mode is compounding memory self-pollution: flawed edits remain trusted across turns, while destructive overwrites erase provenance and hinder recovery. The paper argues that trustworthy continual agents therefore need coordinated maintenance of schemas and content.

**Scope.** The study evaluates English textual dialogue memory on BEAM at 100K, 500K, and 1M scales and on LoCoMo multi-session conversations. It does not evaluate multilingual, multimodal, non-conversational, multi-agent, online-feedback, or privacy-aware forgetting settings.

## Method

SOMem represents memory as a three-tier Directory–Attribute–Entry hierarchy. A single policy jointly decides schema and content updates; a deterministic executor applies them. SCOPO trains the policy with supervised initialization followed by GRPO using intermediate-state QA and shape rewards.

### Key components

- Dynamic directories and attributes rather than predefined categories.
- Versioned entries with active, history, and pending statuses.
- Five typed evolution relations: temporal supersession, retroactive correction, later rejection, unresolved conflict, and conditional coexistence.
- Three-stage processing: update decision, update execution, and periodic maintenance.
- Periodic maintenance every 4 chunks and at dialogue end, including cross-attribute conflict review and schema consolidation.
- SCOPO combines semantic QA reward with deterministic schema-shape reward; the paper specifies weights wqa=0.7 and wshape=0.3.

### Assumptions

- Semantic validity can be evaluated through benchmark questions and a frozen answer agent.
- Schema health can be represented by concentration, fragmentation, and empty-directory ratios.
- A deterministic executor can safely translate policy judgments into state transitions.
- Synthetic task specifications and simulated user trajectories are sufficiently representative for policy training.
- The supplied evaluation comparisons are interpreted under the paper's identical within-table judge and protocol conditions.

## Main claims

- **SOMem jointly maintains schemas and versioned content under a unified policy, using a three-tier Directory–Attribute–Entry hierarchy.**
  - Evidence: [b00009-37f2b81de1] “SOMem structures memory as a three-tier Directory–Attribute–Entry hierarchy, where directories and attributes are self-organized rather than predefined and entries are versioned rather than overwritten.”
- **SOMem preserves version lineage non-destructively and distinguishes temporal change from factual error.**
  - Evidence: [b00041-8a33be8948] “Unlike overwrite-based stores, this design separates temporal change (superseded) from factual error (corrected) and keeps unresolved conflicts pending until later evidence arrives.”
- **SCOPO supplies dense supervision over intermediate memory states for both semantic validity and schema health.**
  - Evidence: [b00055-76026ad340] “SCOPO evaluates each intermediate state Wt along two complementary dimensions, namely semantic validity and schema health.”; [b00064-3d0ce47a47] “Averaging over all intermediate states penalizes an erroneous edit across every subsequent step it persists, encouraging early correction”
- **Periodic maintenance operates on both content and schema structure.**
  - Evidence: [b00047-f354516642] “At the content layer, the policy applies the same evolution relations across existing entry pairs to resolve cross-attribute contradictions”; [b00047-f354516642] “At the schema layer, it merges near-synonymous directories and attributes and relocates misplaced attributes to preserve schema health.”

## Results

- **On BEAM, SOMem achieved the highest Overall score at all reported context scales: 62.84 at 100K, 59.55 at 500K, and 55.88 at 1M.**
  - Context: Main comparison using Qwen3-4B-Instruct and the paper's 0–100 BEAM scoring scale.
  - Evidence: [b00083-c2e20cf860] “SOMem attains the highest Overall score at every context scale (62.84, 59.55, and 55.88).”
- **SOMem's strongest BEAM advantages were on Contradiction Resolution and Summarization: three-scale averages were 47.2 versus 29.7 for the strongest baseline on CR, and 66.9 versus 50.6 on SUM.**
  - Context: The paper identifies evolving information as the area where SOMem's advantage is most pronounced.
  - Evidence: [b00085-cb41b57f3d] “Across all three scales, SOMem ranks first on both metrics, averaging 47.2 on CR versus 29.7 for the strongest baseline and 66.9 on SUM versus 50.6.”
- **SCOPO improves BEAM Overall over untrained SOMem-Base at every reported context scale.**
  - Context: This comparison isolates the trained policy from the same pipeline on the untrained backbone.
  - Evidence: [b00083-c2e20cf860] “Compared with the untrained SOMem-Base, SCOPO adds +8.01, +8.24, and +6.18 Overall points across the three scales”
- **On LoCoMo, SOMem reached a weighted average of 48.00, ahead of RAG at 47.04 and SOMem-Base at 46.30; it also ranked first on Multi Hop at 39.90 and Temporal at 38.10.**
  - Context: Cross-benchmark evaluation over LoCoMo's multi-session question-answer pairs.
  - Evidence: [b00087-a92db5c6a4] “SOMem attains the highest weighted average (48.00) over RAG (47.04), SOMem-Base (46.30)”; [b00087-a92db5c6a4] “It ranks first overall on Multi Hop (39.90) and Temporal (38.10)”
- **Removing explicit versioning reduced Overall from 53.24 to 51.23, while disabling periodic maintenance reduced it to 52.06 in the budgeted BEAM-100K ablation.**
  - Context: SOMem-Base with Top-30% progressive schema navigation and fixed weights.
  - Evidence: [b00095-1d3f5d1430] “Removing explicit versioning causes the steepest Overall drop (−2.01, to 51.23)”; [b00095-1d3f5d1430] “Disabling periodic maintenance lowers Overall by −1.18 (to 52.06)”; [b00100-eab6a24d7f] “SOMem-Base (Full) 97.50 45.00 49.58 40.00 28.75 53.24”

## Experimental evaluation

### Datasets

- BEAM tracks evolving facts across 100K, 500K, and 1M dialogue scales.
  - Evidence: [b00076-353262585f] “BEAM (Tavakoli et al., 2026), which tracks evolving facts across 100K, 500K, and 1M dialogue scales”
- LoCoMo tests multi-session temporal and causal reasoning.
  - Evidence: [b00076-353262585f] “LoCoMo (Maharana et al., 2024), which tests multi-session temporal and causal reasoning.”
- BEAM contains 20 conversations at 100K and 35 conversations at each of 500K and 1M, with 400, 700, and 700 questions respectively.
  - Evidence: [b00193-1d30692db0] “the 100K split contains 20 conversations while the 500K and 1M splits contain 35 conversations each”; [b00193-1d30692db0] “totaling 400, 700, and 700 questions across the three scales.”
- LoCoMo comprises 10 multi-session conversations and 1,986 question-answer pairs.
  - Evidence: [b00195-bf2c15f7cb] “LoCoMo comprises 10 multi-session conversations with 1,986 question-answer pairs”

### Baselines

- Vanilla, RAG, Mem0, A-Mem, and SOMem-Base are evaluated under a shared 4B backbone and million-token context scales.
  - Evidence: [b00078-f72bfeffd8] “we evaluate against open, reproducible systems spanning four paradigms: Vanilla feeds the entire conversation history directly into the context; RAG retrieves and concatenates relevant history segments”; [b00078-f72bfeffd8] “Mem0 (Chhikara et al., 2025) consolidates extracted facts into an editable store; and A-Mem (Xu et al., 2025) organizes notes into a dynamic evolving graph.”
- SOMem-Base uses the identical pipeline on the untrained backbone to isolate SCOPO training.
  - Evidence: [b00078-f72bfeffd8] “SOMem-Base, which runs the identical pipeline on the untrained backbone, to directly isolate the effect of SCOPO policy training.”

### Metrics

- BEAM reports ten ability scores and an Overall macro average on a 0–100 scale.
  - Evidence: [b00072-23c2262ac3] “Scores are reported on a 0–100 scale and Overall averages all ten abilities.”
- LoCoMo uses Single Hop, Multi Hop, Temporal, Open Domain, Adversarial, and a question-count weighted AVG.
  - Evidence: [b00093-39e9b1fa6e] “SH/MH/T/OD/Adv.: Single/Multi Hop, Temporal, Open Domain, Adversarial. AVG is the weighted average over 1,986 questions.”
- SCOPO's QA reward scores answers as wrong, partially correct, or correct, while the shape reward penalizes the largest structural degeneration ratio.
  - Evidence: [b00058-b9aa0b95ec] “s∈{0,12,1} scores the answer as wrong, partially correct, or correct.”; [b00059-01b2b141f2] “rtshape is computed from structural ratios on Gt, penalizing the most severe degeneration”

### Ablations

- Top-30% progressive schema navigation reduces query context from approximately 17.3K to approximately 7.5K tokens while retaining 97% of full-memory accuracy.
  - Evidence: [b00092-aad091892e] “Selective reading cuts query context by 57% (∼7.5K versus 17.3K tokens) while retaining 97% of full-memory accuracy (53.24 versus 54.83 Overall)”
- The paper ablates periodic maintenance and explicit versioning under fixed weights.
  - Evidence: [b00095-1d3f5d1430] “we ablate w/o Periodic Maintenance (disabling periodic schema consolidation and cross-attribute conflict review) and w/o Explicit Version (replacing validity statuses and typed edges with overwrite updates).”
- Zero-shot scaling transfers untrained SOMem-Base from Qwen3-4B to Qwen3.5-9B.
  - Evidence: [b00098-0e18f7141d] “we transfer untrained SOMem-Base to Qwen3.5-9B without policy training”

### Negative results

- On Qwen3-4B, SOMem's Overall score attenuated as the BEAM context scale increased: 62.84 at 100K, 59.55 at 500K, and 55.88 at 1M.
  - Evidence: [b00083-c2e20cf860] “SOMem attains the highest Overall score at every context scale (62.84, 59.55, and 55.88).”
- SOMem did not lead every LoCoMo category: RAG obtained a higher Adversarial score of 79.37, while SOMem scored 67.70.
  - Evidence: [b00094-b6e8e7743c] “RAG 43.71 28.21 37.96 11.56 79.37 47.04”; [b00094-b6e8e7743c] “SOMem 47.40 39.90 38.10 18.40 67.70 48.00”
- Single evaluation runs limit evidence about variance and statistical stability.
  - Evidence: [b00199-bd5287acf3] “all reported numbers correspond to a single evaluation run under each benchmark’s official protocol.”
- Under the larger-backbone comparison, untrained SOMem-Base does not beat A-Mem on Overall; the trained small-backbone lead should not be generalized to every setting.
  - Evidence: [b00098-0e18f7141d] “Although A-Mem attains higher 9B Overall prior to training”


## Limitations

- The evaluation is restricted to English textual dialogues; multilingual, multimodal, and non-conversational workflows are future work.
  - Evidence: [b00106-8c530df32f] “Our study focuses on English textual dialogues, and extending SOMem to multilingual settings, multimodal observations such as images and audio, or non-conversational agent workflows remains future work.”
- The hierarchy targets tree-structured organization and does not establish performance for densely connected relational graphs or shared memory among multiple agents.
  - Evidence: [b00106-8c530df32f] “the current Directory–Attribute–Entry hierarchy targets tree-structured semantic organization, whereas supporting densely connected relational graphs or shared memory across multiple interacting agents is left for future exploration.”
- Training uses simulated interaction trajectories and does not incorporate online user feedback or explicit privacy-aware forgetting.
  - Evidence: [b00106-8c530df32f] “SCOPO optimizes memory maintenance over simulated interaction trajectories for semantic validity and schema health, while incorporating online user feedback or explicit privacy-aware forgetting policies represents a natural extension”
- The paper acknowledges unresolved memory-poisoning risk in deployment.
  - Evidence: [b00108-1610239df0] “defending against targeted memory poisoning remains an active safety problem.”
- BEAM results are judge-sensitive and should not be compared directly with scores from a different judge.
  - Evidence: [b00197-1368cb995a] “absolute scores on rubric-sensitive dimensions such as Contradiction Resolution are higher than the numbers reported in the original BEAM paper and should not be compared directly across different judges”

## Reproducibility

**Status:** partial

Reproducibility is partial. The experimental design is comparatively detailed, including Qwen3-4B-Instruct, Qwen3.5-9B scaling, 597 SFT and 60 RL trajectories, 4096-token inference chunks, maintenance every 4 chunks, and GRPO hyperparameters. However, executable artifacts and repeated-run uncertainty estimates are not available in the supplied material. Evidence: "Resources will be available upon acceptance." and "all reported numbers correspond to a single evaluation run" (b00003-dc59cc5a92; b00199-bd5287acf3).

**Available artifacts**

- The supplied blocks specify the memory representation, typed relations, deterministic execution, chunking cadence, training stages, major hyperparameters, evaluation protocols, and reproduced prompt-template descriptions.
- The paper reports code and resource details in the manuscript, but the supplied metadata states: "Resources will be available upon acceptance."

**Missing pieces**

- No released code, checkpoint, or dataset package is supplied in the input blocks.
- No random seeds, per-run variance, or repeated evaluation results are reported; the protocol states that all reported numbers come from a single evaluation run.
- The full prompt listings and some appendix tables are referenced, but their complete contents are not included in the supplied blocks.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines mutable schema organization, explicit non-destructive version relations, periodic maintenance, and intermediate-state policy optimization in one memory framework.
- Usefulness: Potentially high for long-horizon memory systems where contradiction handling, provenance, and selective retrieval are central. The strongest evidence is the controlled SOMem versus SOMem-Base comparison and the explicit-versioning and maintenance ablations.
- Confidence: medium
- Recommended action: read
- Rationale: The reported gains are broad across BEAM and LoCoMo, and the ablations support the proposed mechanisms. Confidence is moderated by single-run evaluation, LLM-judge dependence, synthetic training trajectories, limited language/domain coverage, and the absence of released artifacts in the supplied input.

## Uncertainties

- **The stability of the reported improvements across random seeds and evaluation reruns is unknown.** — Single-run LLM-judge measurements cannot establish variance or statistical significance.
  - Evidence: [b00199-bd5287acf3] “all reported numbers correspond to a single evaluation run under each benchmark’s official protocol.”
- **The relative contribution of the schema design, typed version relations, deterministic executor, reward shaping, and supervised initialization is not fully isolated.** — The reported ablations remove broad components, so causal attribution among subcomponents remains incomplete.
  - Evidence: [b00095-1d3f5d1430] “we ablate w/o Periodic Maintenance (disabling periodic schema consolidation and cross-attribute conflict review) and w/o Explicit Version (replacing validity statuses and typed edges with overwrite updates).”
- **Generalization beyond English textual dialogue and simulated trajectories is untested.** — Real deployments may involve multilingual, multimodal, interactive, privacy-sensitive, and adversarial inputs.
  - Evidence: [b00106-8c530df32f] “extending SOMem to multilingual settings, multimodal observations such as images and audio, or non-conversational agent workflows remains future work.”

## Open questions

- How much of SOMem's gain comes from typed versioning versus schema navigation when both are held under equal context and compute budgets?
- Do the results persist across multiple random seeds and independent LLM judges?
- How does SOMem behave under targeted memory poisoning, privacy deletion requests, and user-provided corrections?
- Can the framework extend from tree-structured memory to shared, densely connected multi-agent memory?
- What are the latency and storage costs of deterministic re-adjudication as the number of entries grows?

## Proposed AIDB experiments

- **Hypothesis:** Explicit versioning provides most of the contradiction-resolution gain independently of periodic maintenance.
  - Baseline: SOMem-Base with full versioning; compare against w/o Explicit Version, w/o Periodic Maintenance, and a factorial combination of both removals.
  - Primary metric: BEAM Contradiction Resolution and Overall on 100K, 500K, and 1M.
  - Stop condition: Stop if the 95% confidence intervals for the factorial contrasts overlap zero across all three scales or if versioning does not improve Contradiction Resolution over overwrite updates.
- **Hypothesis:** SCOPO's intermediate-state rewards improve early correction and reduce error persistence beyond terminal-outcome training.
  - Baseline: Identical SOMem pipeline trained with terminal-only reward and identical compute, data, and backbone.
  - Primary metric: Area under the trajectory-level semantic-validity curve, plus final BEAM Contradiction Resolution and Overall.
  - Stop condition: Stop if intermediate-state rewards do not improve the primary trajectory metric and final Contradiction Resolution in at least two of three BEAM scales.
- **Hypothesis:** SOMem's selective schema navigation preserves answer quality under stricter context budgets than Top-30% reading.
  - Baseline: Full-memory reading and Top-30% progressive navigation.
  - Primary metric: Overall score versus query-context tokens at Top-10%, Top-20%, Top-30%, and Top-50% budgets.
  - Stop condition: Stop if no reduced-budget setting achieves at least 95% of full-memory Overall while reducing query-context tokens by at least 40%.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:17.268355+00:00`
- Document SHA-256: `f5b74535e2605e605f4d20f6fc897d7ecd1db42403d767a64d852f0d8cb360ae`
- Metadata SHA-256: `67a96cb49a2300954bdd84febc50540d2727ca119a55de8ca38de4dd8db04a42`
- Blocks: 223
- Deterministic repair attempts: 0
