# Always-On, But Worth It? How Older Adults Use a Wearable AI Memory Agent in Daily Life

## Executive summary

This paper reports a 10-day in-the-wild technology-probe deployment of Memoro 2 with 10 older adults. The system combines always-on audio capture, conversational recall, proactive reminders, and daily summaries. Usage followed daily rhythms: reminders clustered in the morning and recalls at night; rated recalls were helpful in 96% of cases. However, the system was often skipped where support could matter most because recording imposed legal and social costs. The paper’s strongest contribution is showing that a personal memory aid can become a shared social tool, while sustained use requires adjustable visibility, ongoing bystander-consent management, and selective retention. Evidence is promising but bounded by a small, urban, tech-fluent sample, a 10-day duration, voluntary ratings, absent bystander interviews, and offline rather than participant-level ground-truth evaluation.

## Problem

**Statement.** The paper investigates how older adults adopt and integrate an always-on, audio-based wearable AI memory agent, how continuous recording affects social behavior, and which design requirements emerge from lived use.

**Why it matters.** Always-on support may provide timely memory assistance, but its value must be weighed against recording-related privacy, legal, social, behavioral, and stigma costs. The paper frames adoption as an ongoing contextual tradeoff rather than a one-time decision.

**Scope.** The study evaluates Memoro 2 as a technology probe in older adults’ everyday contexts. It covers system design, a 10-day field deployment, interviews, usage logs, privacy-preserving in-situ ratings, and offline validation of recall and commitment extraction.

## Method

The authors built Memoro 2 by extending an earlier conversational recall system with proactive commitment extraction and daily summaries. They deployed it in a free-living field study, combined anonymized logs with interviews and Automated Memory Validation, and separately tested recall and reminder components on a constructed validation corpus.

### Key components

- Bone-conduction headset and smartphone processing pipeline with continuous capture and on-device voice-activity detection.
- Retrospective recall using conversational queries, semantic retrieval, hierarchical summaries, and GPT-4o Realtime API.
- Prospective support through commitment extraction, temporal grounding, scheduled audio prompts, and mobile notifications.
- End-of-day and hierarchical summaries for reviewing conversations across temporal levels.
- Privacy-by-Design mechanisms including encryption, raw-audio deletion, zero-data-retention processing, and user deletion controls.
- Hybrid inductive–deductive thematic analysis of 60 interviews and system logs.

### Assumptions

- The technology-probe framing treats successful real-world operation as sufficient to surface adoption and design needs rather than to establish clinical efficacy.
- In-situ helpfulness ratings are treated as a privacy-preserving signal, while offline validation supplies ground-truth performance estimates for selected components.
- The constructed validation corpus is intended to approximate deployment conditions, not to serve as a general benchmark.
- The qualitative synthesis assumes that participant reports and observed usage patterns can characterize social adaptation, while recognizing that bystanders were not directly interviewed.

## Main claims

- **Memoro 2 was deployed as a multi-day, in-the-wild technology probe with older adults and integrated retrospective and prospective memory support.**
  - Evidence: [b00016-4e177a0df7] “We deployed Memoro 2 in a 10-day free-living field study with 10 participants aged 60 to 86”; [b00017-82cbd57fd9] “The first multi-day, in-the-wild deployment of an always-on wearable AI memory agent with older adults”
- **The system was designed around privacy-preserving capture, processing, and deletion controls, but audio still transited commercial APIs.**
  - Evidence: [b00073-7c5cab0e1c] “the architecture instantiates Cavoukian’s foundational Privacy-By-Design principles”; [b00082-84e3884e33] “they do not eliminate off-device processing, since raw audio transits commercial APIs under zero-retention contracts before deletion.”
- **The paper interprets adoption as context-dependent, with use shaped by routine value and the social cost of recording.**
  - Evidence: [b00018-7127785f43] “showing adoption as a context-dependent tradeoff between memory value and the social costs of recording.”; [b00238-1ba9e0b370] “Skips concentrate in high-stakes settings, even when the value could be high, due to legal constraints.”
- **Memoro 2 functioned beyond an individual aid as a shared social utility.**
  - Evidence: [b00019-c9fffe4397] “Evidence of always-on memory support functioning as a shared social tool”; [b00248-e8ef8b8630] “the shared record becomes a referee for settling disagreements.”
- **The proposed design direction is adaptively-on use: always-on capture combined with moment-to-moment control over visibility, consent, and retention.**
  - Evidence: [b00021-4a9f1e9047] “adjustable visibility, post-capture controls, and ongoing consent management features.”; [b00254-a00ab43a11] “Systems should treat consent as an ongoing practice”

## Results

- **Usage was substantial and mixed: the study recorded 144.2 hours of in-conversation speech, 464 total interactions, 235 user-initiated recalls, and 229 proactive reminders.**
  - Context: These are descriptive field-study logs from the 10-day deployment; the reported speech duration is post-VAD retained speech.
  - Evidence: [b00190-422b3cf312] “Total in-conversation speech transcribed 144.2 hours Mean audio recorded per participant 9.8 hours (σ=14.8) Total conversations 939 Mean conversation length 9.2 minutes (σ=36.2) Total interactions 464 User-initiated recalls 235 Proactive reminders 229”
- **Among rated outputs, 96% of recalls were rated helpful, based on 209 of 217 rated recalls; reminders were rated helpful in 92% of 148 ratings.**
  - Context: These are participant in-situ ratings, not complete accuracy estimates, because the protocol could not observe silent failures or unreturned outputs.
  - Evidence: [b00190-422b3cf312] “Recalls rated helpful 96% (209 / 217 rated) Reminders rated helpful 92% (136 / 148 rated)”; [b00384-093b055c39] “AMV produces a privacy-preserving signal of perceived helpfulness on returned outputs and cannot count silent failures.”
- **The two interaction modes followed different daily rhythms: reminders concentrated from 6–11 AM, while recalls peaked from 7–11 PM and were interpreted as end-of-day review.**
  - Context: The authors link these temporal patterns to integration with existing routines.
  - Evidence: [b00194-e688edfacd] “reminders were concentrated in the mornings to cue daily actions and support planning (6–11 AM), while recalls peaked at night (7–11 PM), suggesting it as a form of end-of-day review”
- **Everyday task management dominated logged categories: Tasks and Chores accounted for 26% of recalls and 47.6% of reminders; Names and Relationships accounted for 17.4% of recalls, while Appointments and Schedules comprised 24% of reminders.**
  - Context: The category distributions indicate different emphases for retrospective and prospective support.
  - Evidence: [b00182-a3c166a8f0] “Tasks and Chores accounted for the largest share of both recalls (26%) and reminders (47.6%).”; [b00182-a3c166a8f0] “Names and Relationships (17.4%)”; [b00182-a3c166a8f0] “Appointments and Schedules comprising a quarter of all reminder requests (24%).”
- **Offline validation found 74% overall accuracy across 50 recall questions when correct refusals were counted as correct; the system correctly refused 14 of 15 unanswerable questions, captured 44 of 45 commitments, and scheduled 88.6% of reminders within acceptable windows.**
  - Context: This validation used a constructed corpus and the deployed pipeline, not participants’ private recordings.
  - Evidence: [b00174-694d322e50] “overall accuracy was 74% (37 of 50).”; [b00174-694d322e50] “the system refused 14 of 15 unanswerable questions, captured 44 of 45 commitments, and scheduled 88.6% of reminders within their acceptable windows.”

## Experimental evaluation

### Datasets

- 10-day field deployment with 10 older adults aged 60 to 86; the study retained 144 hours of transcribed conversation, 464 memory interactions, and 60 interviews.
  - Evidence: [b00016-4e177a0df7] “10-day free-living field study with 10 participants aged 60 to 86, capturing 144 hours of transcribed conversation”
- Offline validation corpus of 14 constructed conversations containing 45 ground-truth commitments, 15 distractors, and 50 recall questions, including 15 unanswerable questions.
  - Evidence: [b00171-459800ccc0] “A corpus of 14 conversations”; [b00171-459800ccc0] “The corpus seeds 45 ground-truth commitments”; [b00171-459800ccc0] “plus 15 distractors”; [b00171-459800ccc0] “Fifty recall questions”; [b00171-459800ccc0] “including 15 about content never discussed”

### Baselines

- The paper compares the system conceptually with manual note-taking, calendars, and existing memory aids, but it does not report a controlled field-study baseline condition.
  - Evidence: [b00209-adab8e3883] “Compared to manual note-taking or dictation, system-generated synthesis was easier to integrate”; [b00208-de8b1b6867] “These functions often replace or augment more effortful practices like manual note-taking or using a calendar.”

### Metrics

- In-situ perceived helpfulness/accuracy ratings for recalls and reminders.
  - Evidence: [b00167-f7652d2e2c] “participants rated each recall and reminder directly in the mobile application: thumbs-up for helpful/accurate responses, thumbs-down for inaccurate ones”
- Offline recall accuracy, answer rate, abstention, commitment extraction precision/recall/F1, temporal grounding, and evolving-commitment correctness.
  - Evidence: [b00173-ea06cf50b1] “Recall QA Accuracy: single-hop / multi-hop / temporal 60% / 80% / 60%”; [b00173-ea06cf50b1] “Commitment extraction Precision / Recall / F1 0.56 / 0.98 / 0.72”
- Descriptive usage metrics including interaction counts, conversation duration, category distributions, and time-of-day patterns.
  - Evidence: [b00165-8598c47df9] “The system logs captured anonymized usage metadata, including conversation metadata”; [b00194-e688edfacd] “Across participants, interactions followed daily rhythms.”

### Ablations

- —

### Negative results

- The study did not provide participant-level ground-truth benchmarking because conversational content remained on-device; AMV could not count missed commitments, unreturned answers, or fabricated content.
  - Evidence: [b00169-3155b8c8da] “AMV rates only the outputs the system returned; it cannot count answers it never produced, commitments it missed, or content it fabricated.”; [b00167-f7652d2e2c] “we could not access the ground truth data needed for traditional performance metrics”
- Commitment extraction had low precision relative to recall, with duplicates identified as the main source of error; cross-session deduplication remained a design gap.
  - Evidence: [b00174-694d322e50] “Commitment extraction errs on the side of extracting too much”; [b00174-694d322e50] “counting duplicates once raises precision to 0.79, pointing to cross-session deduplication as a design gap”
- Exact-time agreement was weaker than acceptable-window agreement because the deadline rule was extended to informal time references.
  - Evidence: [b00174-694d322e50] “Exact-time agreement trails window agreement because the agent extends the 30-minutes-early deadline rule”
- The system had restricted speaker identification, lacked event-based reminders, and required a separate phone and Bluetooth headset.
  - Evidence: [b00259-3d65cf3514] “speaker identification was a limitation that restricted speaker-based queries.”; [b00259-3d65cf3514] “Reminders were also limited to time-based scheduling and did not support event-based triggers”; [b00259-3d65cf3514] “carrying a separate phone and Bluetooth headset”


## Limitations

- The field sample is small and selective: it contains 10 older adults, is male-skewed, urban, English-speaking, and screened for openness to everyday technology; 6 participants had prior AI-assistant experience.
  - Evidence: [b00144-a7af9b6674] “The final sample comprised 10 older adults (2 female, 8 male)”; [b00261-a7e7602f41] “The sample skewed male (8 of 10), and 6 participants had prior exposure to voice assistants.”; [b00260-5f425be8d3] “Our recruitment was restricted to urban settings”
- The 10-day duration limits conclusions about long-term memory value, habit formation, and delayed social effects.
  - Evidence: [b00260-5f425be8d3] “Longer deployments are necessary to examine how captured memories provide value over months or years.”
- Voluntary in-situ ratings may be positively biased, and AMV cannot measure silent failures or missed support.
  - Evidence: [b00261-a7e7602f41] “in-situ helpfulness ratings are voluntary self-reports that may skew positive.”; [b00384-093b055c39] “AMV produces a privacy-preserving signal of perceived helpfulness on returned outputs and cannot count silent failures.”
- Bystander and partner reactions were reported by participants rather than collected directly from bystanders.
  - Evidence: [b00261-a7e7602f41] “Accounts of bystander and partner reactions come from participants’ own reports; bystanders were not directly interviewed.”
- Offline validation uses a constructed corpus and therefore does not establish performance on participants’ private recordings or broad deployment conditions.
  - Evidence: [b00171-459800ccc0] “This corpus is a validation instrument matched to our deployment, not a proposed benchmark.”; [b00169-3155b8c8da] “the privacy architecture (Section 3.2.2) keeps all conversational content on-device, precluding ground-truth annotation of participants’ recordings.”
- The architecture reduces retention but still depends on off-device commercial processing and therefore does not eliminate all privacy exposure.
  - Evidence: [b00082-84e3884e33] “they do not eliminate off-device processing, since raw audio transits commercial APIs under zero-retention contracts before deletion.”

## Reproducibility

**Status:** partial

Reproducibility is supported for the described pipeline and validation protocol because concrete models, parameters, instruments, and corpus conditions are documented. It remains partial because core implementation and supplementary artifacts are unavailable in the supplied material, the real-world corpus is private, and the field study has no controlled baseline.

**Available artifacts**

- The paper specifies hardware, software models, pipeline parameters, storage/privacy mechanisms, recruitment and deployment protocol, interview scripts, interaction categories, and offline validation conditions.
- The MemHelp application code is stated to be intended for open-source release upon publication.
- Supplementary materials are reported to contain prompts, a design-rationale table, and the qualitative codebook.

**Missing pieces**

- The application repository link is withheld for review anonymity in the supplied text.
- The supplementary materials themselves are not included in the supplied document blocks.
- The participant-level private recordings and transcripts cannot be shared under the stated privacy architecture.
- The paper does not provide a controlled comparison against a non-agent or alternative memory-support condition.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper reports what it describes as the first multi-day, in-the-wild deployment of an always-on wearable AI memory agent with older adults, and its distinctive contribution is the analysis of contextual adoption, shared social use, and adaptively-on controls.
- Usefulness: High for human-centered AI, wearable memory support, privacy-sensitive interaction design, and evaluation methodology. The strongest practical value is the linkage between usage rhythms, skipped high-stakes contexts, social normalization, and concrete control requirements.
- Confidence: medium
- Recommended action: read
- Rationale: The evidence is unusually detailed for a technology-probe study and includes both field observations and component validation. However, causal claims about benefit, general adoption, long-term effects, and accuracy in natural participant data remain limited by the small selective sample, short duration, voluntary ratings, absent bystander data, and lack of a controlled baseline.

## Uncertainties

- **The 96% helpfulness figure may overstate overall system reliability because it covers rated returned recalls rather than all attempted or needed recalls.** — The paper explicitly states that AMV cannot count silent failures, missed commitments, or fabricated content.
  - Evidence: [b00167-f7652d2e2c] “AMV thus provides a privacy-preserving signal of perceived helpfulness on returned outputs.”; [b00169-3155b8c8da] “it cannot count answers it never produced, commitments it missed, or content it fabricated.”
- **The relationship between system use and social adaptation is based primarily on participant reports and qualitative interpretation rather than direct measurement of conversational behavior or bystander responses.** — Reported changes in speech, normalization, and shared use may not generalize to unobserved partners or longer deployments.
  - Evidence: [b00218-be7691c393] “Some expressed concern that recording might cause conversation partners to self-edit”; [b00261-a7e7602f41] “bystanders were not directly interviewed.”
- **The paper’s contextual adoption threshold is interpretive rather than empirically estimated.** — The figure should not be read as a validated predictive model of when users will adopt or skip support.
  - Evidence: [b00231-bc62417bad] “Positions and the dashed “adoption threshold” are approximate and reflect our interpretation of interview data, not measurements.”
- **Offline validation performance may not transfer to naturalistic speech, real acoustic conditions, or broader user populations.** — The validation corpus was authored to resemble deployment speech but is not a benchmark and does not contain participant recordings.
  - Evidence: [b00171-459800ccc0] “The conversations were constructed matching the kind of speech the system could encounter in deployment”; [b00171-459800ccc0] “This corpus is a validation instrument matched to our deployment, not a proposed benchmark.”

## Open questions

- How do helpfulness, trust, and selective use change over months or years rather than 10 days?
- What are the rates and consequences of silent failures, missed commitments, and unrequested capture in natural participant data?
- How do bystanders themselves evaluate consent, disclosure, self-editing, and shared-record use?
- Does cross-session commitment deduplication improve precision without reducing recall?
- How do less technology-experienced, rural, cognitively impaired, multilingual, or more diverse older adults use the system?
- Can event-based reminders, improved speaker identification, and integration with existing calendars increase value without increasing social friction?
- Does AI-supported recall change users’ confidence, memory behavior, or susceptibility to false memories over time?

## Proposed AIDB experiments

- **Hypothesis:** Adding cross-session commitment deduplication will improve reminder precision while preserving commitment recall.
  - Baseline: The deployed commitment-extraction pipeline without cross-session deduplication.
  - Primary metric: Commitment extraction precision, with recall as a non-inferiority metric.
  - Stop condition: Stop if precision does not improve after a preregistered evaluation set, or if recall decreases beyond a predefined acceptable margin.
- **Hypothesis:** Adjustable visibility and immediate post-capture deletion will increase support use in sensitive or high-stakes contexts without reducing bystander-reported consent comfort.
  - Baseline: Current always-on capture with optional badge and participant-managed disclosure.
  - Primary metric: Context-stratified use-versus-skip rate in high-stakes and sensitive interactions, paired with bystander consent-comfort ratings.
  - Stop condition: Stop if sensitive-context use does not increase or if bystander comfort decreases relative to baseline.
- **Hypothesis:** A longer deployment with calendar integration and event-based reminders will produce more sustained routine use and broader prospective-memory value than the current time-based system.
  - Baseline: The current Memoro 2 configuration over the paper’s 10-day deployment protocol.
  - Primary metric: Weekly active-use rate and reminder follow-through over a multi-month deployment.
  - Stop condition: Stop if use declines to near-zero, reminder follow-through does not improve over baseline, or participants report unacceptable privacy or social costs.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:13.515470+00:00`
- Document SHA-256: `af4796cf78b7e928f4b8b0eb55e947d5840252990c6ff4a856133d8dd4d25d46`
- Metadata SHA-256: `4822bd1d74acb4cb071940850c9716e5c40375c422bd2b305f33ea8ff7afd676`
- Blocks: 515
- Deterministic repair attempts: 0
