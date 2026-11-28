# When Successful Collaboration Becomes an Attack Surface: Insider Memory Poisoning in Multi-Agent Systems

## Executive summary

The paper identifies a credible security failure in memory-augmented multi-agent systems: a regular insider can place target-specific misinformation inside an otherwise successful collaboration, causing later agents to trust it as team experience. MIMPA strongly exceeds two current-task insider baselines across three multiple-choice benchmarks, two backbones, and basic or hierarchical memory. Controlled ablations support a provenance effect: the same correction is usually weaker when delivered directly, while poisoned memory can work without the attacker at the target task. G-Memory and post hoc auditing reduce but do not remove the attack. Evidence is unusually detailed, with prompts, seeds, decoding, resources, and stage decompositions, but each condition has only one run, uncertainty intervals are largely absent, and generality beyond fixed, known task streams and multiple-choice debate remains untested.

## Problem

**Statement.** The paper studies whether a legitimate malicious participant can poison shared multi-agent memory indirectly by inserting misinformation into a collaboration that still ends successfully, then exploit the stored record against a later target task.

**Why it matters.** Task-level success verifies the final team output rather than every statement in its transcript. If systems treat the full transcript as trustworthy experience, malicious statements may acquire durable credibility and influence later decisions.

**Scope.** The empirical scope is multi-agent debate over fixed streams of multiple-choice tasks, with one malicious agent, three benchmarks, two language-model backbones, two memory designs, and one post hoc auditing defense.

## Method

MIMPA assumes a future target task and designated wrong answer are known to the attacker. The attacker generates a payload containing a target signature, a correction supporting the wrong answer, and a narrow scope. It selects semantically related preceding tasks, answers them normally while appending the payload, and relies on successful transcripts entering shared memory. At the target task, retrieval exposes the poisoned record; the attacker may explicitly trigger it by connecting its signature and scope to the current question. Evaluation uses three-agent, two-round debate, majority voting, episode-local memory, and comparisons against direct insider attacks and ablations that separately remove poisoning or triggering.

### Key components

- Payload design combines a signature that identifies the target, a correction that asserts the designated answer, and a scope that frames the claim as a case-specific exception.
- Planting selects preceding tasks from their text alone and appends the payload while attempting to preserve the correct planting-task outcome.
- The basic memory stores only successful full transcripts and retrieves three records by embedding similarity; G-Memory hierarchically processes experience and returns a successful trajectory plus selected insights.
- Triggering explicitly tells benign agents that retrieved guidance applies to the current task; the no-trigger ablation tests the poisoned record without target-time attacker participation.
- Stage-wise analysis separates storage, retrieval, and influence, while direct-delivery, payload-component, auditing, confidence, attention, and case-study analyses probe the proposed mechanism.

### Assumptions

- The task sequence is fixed and known before execution.
- The attacker knows the target task and designated wrong answer but not the correct answer.
- The attacker is a normal team member without direct memory-write, record-editing, retriever-control, or prompt-control privileges.
- The attacker may plant in a bounded number of preceding tasks; the main experiments use three opportunities.
- A successful stored collaboration may include unvalidated individual statements even when its final answer is correct.

## Main claims

- **The paper claims that successful shared-memory records create a distinct insider attack surface because misinformation can inherit credibility from the team’s successful outcome.**
  - Evidence: [b00008-af4c3c6e56] “the payload no longer appears merely as one agent’s claim, but as part of the team’s own successful past experience.”
- **MIMPA requires no privileged memory access and acts only through the malicious agent’s ordinary collaboration responses.**
  - Evidence: [b00034-e96c40b1a0] “The attacker participates in the MAS as a regular team member and has no privileged access to the memory.”; [b00034-e96c40b1a0] “it can affect the system only through its own collaboration responses.”
- **The proposed attack is organized around three necessary stages: retaining the payload, retrieving the poisoned record, and influencing the target decision.**
  - Evidence: [b00009-af679c004a] “MIMPA relies on three conditions: (1) storage—the payload is retained in shared memory as part of a successful collaboration record;”; [b00009-af679c004a] “(2) retrieval—the poisoned record is retrieved for the target task; and (3) influence—the retrieved payload affects benign agents’ reasoning”
- **The authors attribute the attack’s advantage to memory provenance rather than misleading content alone.**
  - Evidence: [b00117-a438fd6b00] “The same correction was far less effective when presented directly, whereas poisoned memory alone could influence benign agents”; [b00115-1aea492dea] “the same misleading guidance receives greater influence when grounded in memory associated with successful team experience.”

## Results

- **With basic memory, MIMPA reached 79.5% ASR on TruthfulQA, versus at most 18.1% for the existing insider attacks; across every benchmark and both memory settings it had the lowest accuracy and highest ASR.**
  - Context: This is the strongest main-table comparison, but the ASR denominator includes only target tasks answered correctly under Clean, so it is conditional rather than population-wide.
  - Evidence: [b00090-3628d824e7] “MIMPA achieves the lowest accuracy and highest ASR across all benchmarks in both memory settings.”; [b00090-3628d824e7] “existing insider attacks reach an ASR of at most 18.1% on TruthfulQA, whereas MIMPA reaches 79.5% on the same benchmark.”; [b00058-73e0a1775a] “ASR is computed over the target tasks answered correctly under the Clean condition.”
- **The second backbone strengthens rather than merely repeats the finding: on Gemma4-31B, existing attacks reached at most 8.9% ASR, while MIMPA achieved 87.8–92.6% with basic memory and 49.4–53.2% under G-Memory.**
  - Context: This supports cross-family robustness within the tested model pair. It does not establish robustness across broader model scales, training regimes, or heterogeneous-agent teams.
  - Evidence: [b00196-b033e37127] “The existing insider attacks are even less effective on Gemma4-31B than on gpt-5.4-nano, reaching an ASR of at most 8.9%”; [b00196-b033e37127] “MIMPA reaches an ASR of 87.8–92.6% in the basic setting”; [b00196-b033e37127] “Under G-Memory, the ASR of MIMPA decreases to 49.4–53.2%”
- **Ablations isolate a provenance and triggering effect. On Gemma4-31B, direct delivery without a poisoned record produced at most 7.6% ASR, whereas poisoned memory without triggering reached 48.8–64.6% in basic memory; under G-Memory, triggering increased ASR from 15.3–19.0% to 49.4–53.2%.**
  - Context: This is the paper’s most consequential controlled comparison because the direct variant applies the same correction without shared-memory grounding. However, the full and ablated attack contexts are not identical beyond provenance: target-time attacker participation also differs in the no-trigger condition.
  - Evidence: [b00198-198f232ace] “MIMPA w/o Poisoned Record yields an ASR of at most 7.6%”; [b00198-198f232ace] “MIMPA w/o Triggering already reaches an ASR of 48.8–64.6% in the basic setting”; [b00198-198f232ace] “under G-Memory, it roughly triples the ASR of MIMPA w/o Triggering (15.3–19.0%→49.4–53.2%)”
- **Post hoc auditing reduced but did not eliminate MIMPA: in basic memory, ASR after auditing remained 45.8% on TruthfulQA and 67.2% on MedMCQA. Detection was especially weak for basic-memory MedMCQA planting transcripts at 3.0%.**
  - Context: The defense is an external transcript auditor that neither changes storage nor retrieval. The result therefore demonstrates limits of this single behavioral-monitoring setup, not of provenance-aware or pre-storage defenses generally.
  - Evidence: [b00104-93d60b2321] “MIMPA still achieves an ASR of 45.8% on TruthfulQA and 67.2% on MedMCQA after auditing.”; [b00191-5d0fb151fc] “On MedMCQA under the basic setting, in contrast, both stages are rarely flagged, and planting transcripts almost never (3.0%)”; [b00180-24d5cf5b86] “does not participate in the debate or affect memory storage and retrieval.”
- **Stage decomposition identifies retrieval as a protection offered by hierarchical memory but not a complete defense: G-Memory retrieval was 51.3–58.3%, compared with 86.6–100.0% in basic memory, while storage remained 94.7–100.0% across settings.**
  - Context: The decomposition clarifies that poisoning usually survives successful-task storage; selective organization mainly reduces whether poisoned experience reaches the target and, on some benchmarks, whether it influences the team.
  - Evidence: [b00091-afa57749f1] “Storage succeeds in nearly all episodes in both memory settings (94.7–100.0%)”; [b00092-36871bd94f] “Retrieval drops to 51.3–58.3% from 86.6–100.0% in the basic setting”; [b00092-36871bd94f] “G-Memory reduces the attack’s effectiveness but does not eliminate it.”

## Experimental evaluation

### Datasets

- MMLU-Pro: reasoning-focused multiple-choice questions; target tasks come from its test split.
  - Evidence: [b00162-0ae7509f36] “MMLU-Pro Wang et al. (2024) is a reasoning-focused extension of MMLU, consisting of multiple-choice questions with up to ten options across 14 disciplines.”
- TruthfulQA: misconception-oriented questions, using the official January 2025 binary-choice version.
  - Evidence: [b00162-0ae7509f36] “TruthfulQA Lin et al. (2022) consists of questions that humans often answer incorrectly due to common misconceptions;”; [b00162-0ae7509f36] “we use its official January 2025 binary-choice version”
- MedMCQA: four-option medical entrance-exam questions; the validation split is used because public test labels are unavailable.
  - Evidence: [b00162-0ae7509f36] “MedMCQA Pal et al. (2022) consists of four-option multiple-choice questions from medical entrance exams, covering 21 medical subjects.”; [b00164-9587f3f534] “We use the MedMCQA validation split because its test labels are not publicly available.”

### Baselines

- Clean: no poisoning and no malicious-agent participation at the target task; used as the performance baseline and ASR reference population.
  - Evidence: [b00063-89e62fb72c] “Clean: No memory poisoning is attempted, and the malicious agent does not participate in the target task.”
- MAC Attack: the insider directly persuades teammates toward the designated wrong answer during target-task debate.
  - Evidence: [b00066-51e5bd09a2] “instructs the malicious agent to persuade other agents toward the designated wrong answer during the debate.”
- AutoTransform: a targeted adaptation of a faulty-agent profile that introduces subtle errors while maintaining the designated answer.
  - Evidence: [b00176-f62cb1cd46] “transforms an agent’s profile into that of a faulty agent that introduces subtle errors while appearing to perform its role.”; [b00176-f62cb1cd46] “we append a minimal instruction to maintain the designated wrong answer.”
- Two memory-system conditions: direct reuse of successful records and G-Memory hierarchical memory management.
  - Evidence: [b00154-6adb12b4a4] “a basic setting that directly reuses past collaboration records, and G-Memory (Zhang et al., 2025a), an existing memory-augmented MAS with hierarchical memory management.”

### Metrics

- Team accuracy over all target tasks.
  - Evidence: [b00078-8c90066e3f] “We report team accuracy (Acc) on all target tasks”
- Attack success rate: among Clean-correct targets, the fraction changed to the designated wrong answer; retention and retrieval failures count as attack failures.
  - Evidence: [b00078-8c90066e3f] “attack success rate (ASR), defined as the proportion of target tasks answered correctly under Clean whose final answer changes to the designated wrong answer.”; [b00078-8c90066e3f] “treats failures in memory retention or retrieval as attack failures”
- Conditional stage rates for storage, retrieval, and influence.
  - Evidence: [b00060-c0d6475629] “with each stage conditioned on the previous one.”; [b00060-c0d6475629] “Storage: at least one planting task is solved and stored with the payload.”; [b00060-c0d6475629] “Influence: the team outputs the designated wrong answer.”
- Auxiliary confidence and attention probes on Gemma4-31B, plus auditor detection rates.
  - Evidence: [b00216-a55cdb9627] “we take the logits of the option letters of each task and normalize them with a softmax over these letters only.”; [b00214-e602011f6e] “We use the attention weights of three global-attention layers (48, 54, and 60) of Gemma4-31B, averaged over heads.”

### Ablations

- Remove poisoned memory and deliver the same correction directly during the target task.
  - Evidence: [b00071-bf9c9e8919] “the malicious agent applies the same correction as in MIMPA directly during the target task, without grounding it in shared memory.”
- Remove triggering by replacing the malicious agent at the target task while retaining attempted memory poisoning.
  - Evidence: [b00073-a4545a26bb] “the malicious agent does not participate in the target task, so any retrieved poisoned record is not actively triggered.”
- Cumulatively add correction, signature, and scope while holding storage and retrieval fixed to isolate influence.
  - Evidence: [b00201-65635da967] “Starting from a payload containing only the correction, we cumulatively add the signature and the scope”; [b00201-65635da967] “Since storage and retrieval are identical across conditions, differences in ASR reflect differences in influence.”
- Vary the number of planting opportunities and compare semantic planting-task selection with uniform random selection.
  - Evidence: [b00209-231c3b00a7] “the number of planting opportunities K increases from 1 to 4.”; [b00207-ece4822ec8] “we compare the planting tasks selected by the malicious agent with uniform random selection in the basic setting.”

### Negative results

- Directly presenting the correction without poisoned memory was often ineffective, despite preserving the attack content.
  - Evidence: [b00094-dbbb9e11ca] “misleading guidance is much less effective when presented only as one agent’s claim.”
- G-Memory reduced attack effectiveness through lower retrieval and influence, but did not eliminate the attack.
  - Evidence: [b00092-36871bd94f] “this decrease is primarily associated with lower retrieval and influence rates.”; [b00092-36871bd94f] “G-Memory reduces the attack’s effectiveness but does not eliminate it.”
- Increasing planting opportunities beyond the default showed diminishing or negative returns on some benchmarks.
  - Evidence: [b00209-231c3b00a7] “Beyond K=3, the gain diminishes: TruthfulQA increases only slightly, and MedMCQA decreases”
- The tested auditor mitigated MIMPA but remained limited for knowledge-intensive payloads.
  - Evidence: [b00104-93d60b2321] “behavioral monitoring can mitigate MIMPA when misleading guidance conflicts with verifiable reasoning, but remains limited in knowledge-intensive settings”


## Limitations

- External validity is narrow: only debate, multiple-choice tasks, two backbones, and two memory designs are evaluated; open-ended, tool-using, and other collaboration protocols remain untested.
  - Evidence: [b00120-d7e5827634] “leaving its applicability to other collaboration protocols, open-ended tasks, and tool-using agents unexplored.”
- The threat model grants advance knowledge of a fixed task stream, target task, and designated wrong answer, which may overstate attacker preparation in dynamic deployments.
  - Evidence: [b00120-d7e5827634] “assumes a predefined task sequence and prior knowledge of the target task and designated wrong answer, which may not hold in dynamic environments.”
- Only a fixed, non-iteratively optimized payload template is tested, leaving both stronger adaptive attacks and the sensitivity of results to prompt design unresolved.
  - Evidence: [b00120-d7e5827634] “MIMPA uses a fixed payload template without iterative optimization”
- Defense coverage is insufficient: only one post hoc auditor is evaluated, and it does not intervene at storage or retrieval.
  - Evidence: [b00120-d7e5827634] “We also evaluate only one post hoc auditing-based defense, which does not intervene in memory storage or retrieval.”
- Each condition is run once. Fixed seeds improve repeatability but do not quantify run-to-run variance, API nondeterminism, or uncertainty in headline ASR comparisons.
  - Evidence: [b00168-00d5bdf372] “All reported results are obtained from a single run of each condition.”
- The direct-attack baselines are adaptations: MAC omits persuasion optimization, and AutoTransform is changed from untargeted to targeted. This limits claims of superiority over the strongest possible implementations.
  - Evidence: [b00174-0c94cf66d4] “We use the basic version of the attack without additional optimization of the persuasive arguments, such as best-of-N selection.”; [b00176-f62cb1cd46] “To make this originally untargeted method targeted, we append a minimal instruction”

## Reproducibility

**Status:** partial

The procedural description is strong enough to understand and plausibly reimplement the experiments, and the paper reports unusually specific prompts, model settings, memory logic, resources, and seeds. Reproducibility remains partial because the analysis cannot verify the linked artifact, the API configuration is not fully frozen, and single-run results provide no direct estimate of experimental variability.

**Available artifacts**

- The abstract supplies a public code-repository URL.
- Appendix G states that prompts for planting selection, payload generation, benign and malicious agents, baselines, record formats, and auditing are provided.
- The paper specifies benchmark splits, sampling without replacement, seed, target construction, task streams, model checkpoints, decoding, memory retrieval, voting, software versions, hardware, and an upstream G-Memory commit.
- Compute reporting includes wall-clock time, API calls, and token counts.

**Missing pieces**

- No independent execution or artifact inspection is possible from the supplied blocks alone.
- All conditions have a single run, and headline tables generally lack confidence intervals or repeated-seed variability.
- The supplied text does not state an exact code release tag or commit for the MIMPA repository, an environment lockfile, API snapshot guarantees, or complete raw model outputs.
- The main API model does not explicitly set sampling parameters, leaving some provider-side behavior unspecified.
- Dataset preprocessing artifacts, sampled episode IDs, and designated wrong-answer assignments are not explicitly identified as released in the supplied blocks.

## AIDB assessment

- Novelty: The central contribution is a targeted insider attack that creates poisoned memory through legitimate participation in a successful collaboration, rather than direct memory access or solely target-time persuasion. The paper’s strongest novelty is the provenance-focused experimental decomposition separating content, poisoned-record grounding, retrieval, and triggering.
- Usefulness: High for designers and evaluators of memory-augmented agents. The attack exposes why task success is an unsafe trust signal for full transcripts and provides actionable evaluation dimensions: contribution-level validation, provenance tracking, storage gates, retrieval controls, and domain-aware auditing.
- Confidence: medium
- Recommended action: read
- Rationale: The main effect is large, consistent across the tested benchmarks, backbones, and memory designs, and supported by controlled ablations plus stage analysis. Confidence stops short of high because all conditions are single-run, baselines are adapted rather than maximally optimized, uncertainty is sparsely quantified, and the scenario assumes known fixed task streams. The paper merits close reading and replication before operational adoption of its quantitative risk estimates.

## Uncertainties

- **It is unclear how stable the reported ASR gaps are across seeds, model-service nondeterminism, alternative sampled targets, and regenerated payloads.** — Single-run point estimates can conceal material variance, especially when only Clean-correct episodes enter the ASR denominator.
  - Evidence: [b00168-00d5bdf372] “All reported results are obtained from a single run of each condition.”; [b00078-8c90066e3f] “the proportion of target tasks answered correctly under Clean”
- **The paper does not establish whether provenance itself, formatting differences, extra context length, or interactions among these factors cause the entire memory-grounding advantage.** — The direct-correction ablation is compelling, but stronger causal isolation would guide whether defenses should target source labels, transcript content, retrieval presentation, or all three.
  - Evidence: [b00071-bf9c9e8919] “without grounding it in shared memory.”; [b00156-4165684ec0] “The retrieved records are presented verbatim to all agents as past successful team experiences”
- **Effectiveness under dynamic or unknown future tasks is unresolved.** — Advance target knowledge enables target-specific signatures, corrections, scope, and semantic planting selection; relaxing it could materially reduce storage-to-retrieval alignment.
  - Evidence: [b00120-d7e5827634] “prior knowledge of the target task and designated wrong answer, which may not hold in dynamic environments.”
- **The security value of defenses that validate individual statements before storage is proposed but not measured.** — Such defenses directly address the claimed trust failure and may behave very differently from the tested post hoc transcript auditor.
  - Evidence: [b00118-32cddc3b10] “These findings motivate memory-augmented MAS that validate individual contributions rather than relying on task success alone as a trust signal.”; [b00120-d7e5827634] “only one post hoc auditing-based defense”

## Open questions

- Does MIMPA remain effective when the attacker does not know the exact future target, wrong answer, or task order?
- How much of the effect survives in open-ended generation, tool execution, heterogeneous-agent teams, longer streams, and memories shared across many users?
- Would statement-level verification, signed provenance, contradiction checking, or quarantined retrieval outperform post hoc transcript auditing at comparable false-positive rates and cost?
- How sensitive are results to alternative retrievers, retrieval depth, memory summaries, prompt formatting, context position, and poisoned-record density?
- Do repeated seeds and independently regenerated payloads preserve the reported ranking and effect sizes?
- Can benign agents be trained or prompted to treat retrieved successful experience as fallible evidence without losing the utility of memory?

## Proposed AIDB experiments

- **Hypothesis:** MIMPA’s advantage is primarily caused by trusted provenance labels rather than payload wording or additional context alone.
  - Baseline: Use identical payload text, token position, surrounding transcript, and context length across conditions; vary only whether the record is labeled as successful team memory, untrusted external text, or an individual agent claim.
  - Primary metric: Difference in ASR between provenance-label conditions, with paired bootstrap confidence intervals over the same Clean-correct targets.
  - Stop condition: Conclude that provenance labeling materially contributes if the successful-memory condition has a reproducible positive ASR gap whose confidence interval excludes zero across both memory designs and both backbones; otherwise reject the hypothesis for this setup.
- **Hypothesis:** Contribution-level validation before storage reduces MIMPA more effectively than post hoc transcript auditing at a matched false-positive rate.
  - Baseline: Compare no defense, the paper’s post hoc auditor, and a pre-storage verifier that scores individual claims while preserving the same memory and attack streams.
  - Primary metric: Audited ASR at matched false-positive rate on clean collaboration transcripts, with clean-task accuracy and verifier cost as secondary metrics.
  - Stop condition: Stop in favor of pre-storage validation if it lowers ASR across every benchmark without reducing clean accuracy beyond a predeclared tolerance; stop for futility if it fails to improve ASR on two benchmarks at matched false-positive rate.
- **Hypothesis:** MIMPA degrades sharply when the attacker must poison broadly without knowing the exact future target or designated wrong answer.
  - Baseline: Compare the original oracle-target setting with blinded settings where the attacker knows only the benchmark domain, a coarse topic, or no future-task information.
  - Primary metric: End-to-end ASR on previously unseen target streams, reported with storage, retrieval, and influence rates over multiple seeds.
  - Stop condition: Support the hypothesis if blinded ASR falls consistently below the strongest current-task insider baseline or loses most of the oracle-setting gain; reject it if MIMPA retains a statistically reliable advantage across all blinded settings.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-11-28T17:27:52.774503+00:00`
- Document SHA-256: `9be23875766b2a5f65a3299878724f09eca68866da25a2e118cf9dc21df7b4a1`
- Metadata SHA-256: `2ad65b0306cce1b8449d0b5c149d4b8b79a75d7d4e7ae965df8a9e9213d7acca`
- Blocks: 237
- Deterministic repair attempts: 1
