# Remember Me, But Not Like That: Exploring User Expectations of Agent Memory in Design Collaboration Across Sessions

## Executive summary

This paper uses Memento, a technology probe, to study what visual-interface designers want an agent to remember across sessions and how retained memory diverges from those expectations. In a two-week, nine-session study with 20 experienced designers, participants reported incorrect, unnecessary, and missing memories. The central validity point is that accurate storage was insufficient: users cared about applicability conditions, priority, and whether memory shaped the work, but Memento did not expose memory use in responses or artifacts. Participants also found inspection burdensome and wanted richer, in-workflow intervention or delegated correction. The evidence is strong for the observed study setting, but generalization is limited by one architecture, a short study, repeated mandatory reviews, no comparison condition, and a probe designed for elicitation rather than system evaluation.

## Problem

**Statement.** The paper examines whether an agent’s accumulated memory matches what users want remembered during visual-interface design collaboration across sessions, including what should persist, under which conditions, and with what priority.

**Why it matters.** The paper argues that memory can be accurate yet still be unwanted or misapplied, potentially distorting later work. Users therefore need to judge not only whether a memory is true, but whether it should be applied.

**Scope.** The study concerns Memento, a web-based technology probe for visual interface design, used by participants experienced in that domain across repeated sessions with changing client contexts. It does not evaluate memory systems broadly or establish causal effects of memory on collaboration.

## Method

The authors developed Memento and observed participants’ design work, memory reviews, interventions, and post-study reflections. They combined interaction and memory-store descriptive statistics, linear mixed-effects models for session-level ratings, thematic analysis of review notes and interviews, and counts of information and mismatch types.

### Key components

- Memento has a Design Workspace UI and a Memory UI for inspecting and intervening in accumulated memory.
- Each interaction record becomes a unit memory containing the record, episodic memory, semantic memory, keywords, metadata, state, and retention value.
- The memory pipeline performs construction, clustering-based management, retention-based forgetting, duplicate deactivation, and embedding-based retrieval.
- Participants completed an optional pre-session note, a design task, a memory review, and a post-study interview.

### Assumptions

- The technology-probe framing is appropriate for eliciting judgments about memory mismatches rather than evaluating Memento as a product.
- Participant reports and coded review responses are suitable evidence for users’ memory expectations and mismatch experiences.
- Counts of thematic categories describe how widely findings were shared but are not treated as statistical inference.

## Main claims

- **Users wanted the agent to retain more than personal preferences: they also wanted work practices, vocabulary, directives, and failures to be remembered.**
  - Evidence: [b00113-b40f3bdc5c] “Participants wanted the agent to remember seven types of information”; [b00091-cc048134f5] “User design preferences (P: 12, S: 36)”; [b00093-ee68963558] “Design directives (P: 16, S: 58)”; [b00094-6744166f58] “Agent failures (P: 19, S: 61)”
- **Users evaluated memories by applicability conditions and priority, not only by content accuracy.**
  - Evidence: [b00115-458c22b762] “What mattered to all participants was not only what the agent remembered but also when and how that memory was applied.”; [b00116-e12344188c] “most participants (19/20) did not want everything they said to be given the same weight”
- **The paper identifies three broad mismatch classes: incorrect memories, unnecessary memories, and missing memories.**
  - Evidence: [b00103-036d311737] “grouped into incorrect, unnecessary, and missing memories”; [b00105-c62f18538d] “Incorrect memories (P: 19, S: 83)”; [b00107-3c7342d8eb] “Unnecessary memories (P: 18, S: 59)”; [b00109-30e32085a4] “Missing memories (P: 19, S: 62)”
- **The authors’ design implications prioritize visibility into memory use, application-oriented memory structure, and lower-burden intervention.**
  - Evidence: [b00015-c77293d6e8] “surfacing how memory shapes the work, structuring the unit of memory around what is applied, and supporting intervention against the burden of inspection.”; [b00164-725461762d] “make memory use, not just its storage, visible to users”

## Results

- **The study involved 20 participants completing nine main sessions over two weeks. Participants were experienced visual-interface designers and had prior experience using LLM-based agents in design workflows.**
  - Context: Study sample and procedure.
  - Evidence: [b00075-c784b88074] “We recruited 20 participants”; [b00077-a321c0a780] “the study spanned two weeks, consisting of an introductory session, nine main sessions”; [b00075-c784b88074] “All participants had prior experience using LLM-based agents in their design workflows.”
- **The agent accumulated 4,403 unit memories; 2,270 were active, 1,879 were forgotten by the agent, 197 were deactivated by participants, and 57 were deactivated as duplicates at study end.**
  - Context: Memory-store outcome across the study.
  - Evidence: [b00100-0c23274e84] “The agent stored 4,403 unit memories over the study”; [b00100-0c23274e84] “2,270 of these memories (51.6%) were active”; [b00100-0c23274e84] “the agent had forgotten 1,879 (42.7%) on its own”; [b00100-0c23274e84] “participants had deactivated 197 (4.5%) themselves, and 57 (1.3%) had been deactivated as duplicates”
- **The most prevalent incorrect-memory problem was misinterpreted intent or behavior patterns: 16 of 20 participants reported it, across 58 sessions. The paper describes task-specific instructions and corrective requests being stored as personal preferences or work practices.**
  - Context: Incorrect-memory findings.
  - Evidence: [b00121-883976e09a] “Most participants (16/20) reported misinferences of their intent”; [b00106-954d267eeb] “Misinterpreted intent or behavior patterns (P: 16, S: 58)”; [b00121-883976e09a] “storing task-specific instructions and corrective requests as personal preferences or work practices”
- **Missing specifics were reported by 16 of 20 participants across 36 sessions. Participants said semantic rewriting dropped details such as keywords, rules, numerical values, visual details, color combinations, and white-space proportions.**
  - Context: Loss of detail in memory construction.
  - Evidence: [b00131-5a776600ee] “Participants (16/20) found that the specifics they wanted to keep did not survive being rewritten into memory.”; [b00110-2c9457f071] “Lost specifics (P: 16, S: 36)”; [b00131-5a776600ee] “which drops the particulars”
- **Participants deactivated 197 memories: 138 were described as unnecessary and 59 as incorrect. Most participants wanted operations beyond whole-memory activation or deactivation, and many wanted intervention during the design workflow.**
  - Context: Intervention behavior and requested controls.
  - Evidence: [b00139-f9568e3dff] “Participants deactivated 197 memories in the memory reviews”; [b00139-f9568e3dff] “describing 138 as unnecessary and 59 as incorrect”; [b00145-00e02836d3] “most participants (17/20) wanted operations other than these”; [b00153-b4510450a1] “many participants (13/20) wanted to intervene within the workflow”

## Experimental evaluation

### Datasets

- Interaction logs, memory stores, memory-review notes, deactivation reasons, and post-study interview transcripts from the Memento study.
  - Evidence: [b00085-4ee638de94] “From the logs, we summarized messages exchanged with the agent”; [b00086-e4cf0ae2b4] “the memory review notes, the reasons participants gave when deactivating memories, and post-study interview transcripts”
- Nine visual-interface design missions: three task types paired with three clients each, assigned in random order per participant.
  - Evidence: [b00079-ca47b1d024] “The nine missions paired three common visual interface design task types”; [b00314-395b93a870] “Each of the three visual interface design task types was paired with three different clients”

### Baselines

- —

### Metrics

- Session-level 7-point ratings for understanding of work practices, understanding of design preferences, ease of collaboration, and perceived memory accuracy.
  - Evidence: [b00081-a0c04999d0] “7-point Likert”; [b00301-2264b9f3d1] “Session-level ratings (1–7) and their change across sessions”
- Descriptive counts of memory states, record types, information types, mismatch types, participants, and sessions.
  - Evidence: [b00085-4ee638de94] “we summarized unit memories by record type and cluster, and whether each remained active, was forgotten by the agent, or was deactivated by the participant”; [b00086-e4cf0ae2b4] “counted the participants and sessions in which each type appeared”
- Linear mixed-effects models with session order as a fixed effect and by-participant random intercepts and slopes, tested with Wald z tests.
  - Evidence: [b00085-4ee638de94] “we fitted a linear mixed-effects model (REML) to each of the four post-session ratings”; [b00085-4ee638de94] “tested the fixed effect with Wald z tests”

### Ablations

- —

### Negative results

- Memento did not provide direct visibility into which memories entered later responses or artifacts, leaving participants unable to determine whether a memory was absent, unused, or ineffective.
  - Evidence: [b00148-87feac8f1d] “Memento showed participants what had been stored and each memory’s retention value, but not which memories entered later responses or how they shaped the output”; [b00148-87feac8f1d] “P15 and P19 could not tell whether it had not been stored, had been stored but not drawn on, or was a request the agent could not manage regardless.”
- Whole-memory activation and deactivation could not address partial correctness, wording, conditions, or grouping mismatches.
  - Evidence: [b00145-00e02836d3] “Memento let participants activate or deactivate a memory only as a whole”; [b00145-00e02836d3] “Nor could participants rename a cluster, merge clusters, or move a memory between them”
- There was no comparison condition, so the observed increase in ratings across sessions cannot be attributed to memory.
  - Evidence: [b00175-bc071eb988] “Without a comparison condition, however, the rise in ratings across sessions cannot be attributed to memory.”


## Limitations

- The findings are tied to one memory architecture and one browsing interface, so mismatch locations, frequencies, and intervention patterns may be specific to Memento.
  - Evidence: [b00174-919b72c2d3] “Memento adopts one particular memory architecture”; [b00174-919b72c2d3] “findings such as where and how often participants found mismatches may be specific to Memento’s design”
- The study lasted nine sessions over two weeks, shorter than real-world memory accumulation, and mandatory reviews may have increased memory salience and inspection burden.
  - Evidence: [b00175-bc071eb988] “nine sessions over two weeks fall short of the months over which memory accumulates in practice”; [b00175-bc071eb988] “the required per-session review likely made memory more salient than in everyday use”
- The intervention counts describe behavior when participants were asked to review, not unprompted intervention in everyday use.
  - Evidence: [b00175-bc071eb988] “the deactivations we counted describe what participants did when asked to review, rather than how often users intervened unprompted”
- The study was not designed as a usability or causal evaluation of Memento.
  - Evidence: [b00067-51e68ed280] “The purpose of the study was not to evaluate the usability of the system, but to use Memento as a technology probe”

## Reproducibility

**Status:** partial

The paper supplies enough methodological detail to understand the probe, study design, measures, and major memory mechanisms, including implementation components and retention parameters. Reproduction of the full system and analyses cannot be verified from the supplied blocks because code, raw data, prompts, and scripts are not stated.

**Available artifacts**

- Detailed description of the Memento interfaces and memory architecture.
- Implementation stack and model components.
- Study procedure, survey questions, coding approach, and quantitative analysis description.
- Appendix formulas and parameter values for retention-based forgetting and duplicate deactivation.

**Missing pieces**

- No supplied block provides source code, a public dataset, analysis scripts, participant-level data, or model prompts.
- No supplied block specifies a public reproduction package or exact deployment configuration beyond the implementation description.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper shifts attention from whether memory is factually accurate to whether it matches users’ intended scope, priority, and later application, using memory accumulated from participants’ own repeated work.
- Usefulness: High for research on agent memory interfaces and human control. The mismatch taxonomy and the distinction between storage visibility and use visibility provide concrete targets for system evaluation.
- Confidence: medium
- Recommended action: read
- Rationale: The empirical study is well aligned with its probe-based research questions and reports detailed qualitative and descriptive evidence. Confidence is moderated by the single architecture, specialized participant population and tasks, short duration, mandatory review procedure, and absence of a comparison condition.

## Uncertainties

- **It is unclear how well the mismatch taxonomy transfers beyond visual-interface design and experienced designers.** — The paper’s participants, tasks, and interface constraints may shape which memory problems become visible.
  - Evidence: [b00174-919b72c2d3] “Future work should examine other memory architectures and interfaces to see which of these findings hold beyond Memento.”
- **The observed rating improvements may reflect familiarization, changing trust, or repeated review rather than memory effects.** — Without a comparison condition, the study cannot isolate memory as the cause of longitudinal improvement.
  - Evidence: [b00175-bc071eb988] “Without a comparison condition, however, the rise in ratings across sessions cannot be attributed to memory.”
- **Participants’ judgments of clusters may depend on the embedding-based grouping and generated summaries used by Memento.** — A different memory representation could change both what users notice and how they classify mismatches.
  - Evidence: [b00174-919b72c2d3] “Participants’ judgments of clusters may thus have depended on how memories were grouped.”

## Open questions

- Do the reported mismatch types persist over months of unconstrained collaboration in users’ own projects?
- Does exposing memory provenance and use improve users’ ability to decide whether memories should remain?
- Which intervention granularity best balances correction quality with inspection effort?
- Can automated correction reduce burden without introducing new unwanted generalizations or silent scope changes?

## Proposed AIDB experiments

- **Hypothesis:** Showing the memories used for each response, with provenance and a controlled with-memory versus without-memory comparison, improves users’ ability to judge whether a memory should remain.
  - Baseline: Memento’s current Memory UI, which shows stored memories and retention but not which memories shaped responses or artifacts.
  - Primary metric: Accuracy of user judgments about whether a target memory was applied and whether it should remain, measured against a predefined task-specific adjudication.
  - Stop condition: Stop if the transparency condition does not improve the primary metric over the baseline after a preregistered sample and analysis plan.
- **Hypothesis:** Application-oriented memory units containing conditions, provenance, and user-assigned priority reduce incorrect generalization and loss of specifics.
  - Baseline: Memento’s one-record-to-one-unit representation with episodic and semantic summaries, embedding clusters, and automatic retrieval.
  - Primary metric: Per-session rate of user-reported incorrect or missing memories, separated into misinterpreted intent, condition-specific information, and lost specifics.
  - Stop condition: Stop if the application-oriented representation fails to reduce the primary mismatch rate or increases review burden beyond a preregistered threshold.
- **Hypothesis:** In-workflow intervention with delegated correction and concise change confirmation reduces inspection burden while preserving users’ control over memory scope.
  - Baseline: Post-session Memory UI review with whole-memory activation or deactivation only.
  - Primary metric: Mismatch-resolution success per minute of user effort, with secondary measures for unintended memory changes and perceived control.
  - Stop condition: Stop if the intervention does not improve resolution efficiency without worsening unintended-change or control measures.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:43.868021+00:00`
- Document SHA-256: `099dc12dc8ed48229d76ec4f13bccef590396dfd27fb1aaab83eb55d10d58b83`
- Metadata SHA-256: `2d57703330eddd1bb3546c3b741826fd0a4f240e16ca6d54da9fcd48ab8f6f95`
- Blocks: 315
- Deterministic repair attempts: 0
