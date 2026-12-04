# Always-On, But Worth It? How Older Adults Use a Wearable AI Memory Agent in Daily Life

## Executive summary

This paper reports a 10-day, in-the-wild technology-probe deployment of Memoro 2 with 10 older adults. Across 144 hours of transcribed conversation, 464 memory interactions, and 60 interviews, adoption depended on context: recalls and reminders fit daily rhythms, but use was skipped where recording imposed legal or social costs. The system also became a shared social tool for reflection, relationship maintenance, and disagreement resolution. Participants wanted adjustable visibility, ongoing bystander-consent management, and selective retention. Offline validation shows useful but incomplete reliability: 74% overall recall accuracy, 14/15 correct refusals, 0.56 commitment precision, and 0.72 F1. The main contribution is a grounded account of the value–friction tradeoff, but generalizability is limited by the small, urban, technology-friendly, male-skewed sample and 10-day duration.

## Problem

**Statement.** The paper investigates how older adults adopt and integrate an always-on audio memory agent, how continuous recording affects social behavior, and what design requirements emerge from lived use. [b00009-ec0a6a702d: "RQ1. How do older adults take up and integrate an always-on, audio-based AI memory agent into their daily routines?"] [b00011-83bd721bb1: "RQ2. How does the continuous presence of the system shape the social behavior of users and bystanders during interpersonal interactions?"] [b00013-aee8f4914a: "RQ3. What design considerations for future always-on memory support emerge from older adults’ lived experience of using such a system?"]

**Why it matters.** The paper frames always-on memory support as a continuing tradeoff between recurring memory value and the social and behavioral costs of being recorded. [b00008-64e772ab71: "always-on support is not a one-time adoption decision but a continuing tradeoff between recurring memory value and the social and behavioral costs of being recorded."]

**Scope.** The evidence concerns Memoro 2, a 10-day field deployment with older adults in their own contexts, combining logs, interviews, privacy-preserving in-situ ratings, and offline validation. [b00016-4e772a0df7: "We deployed Memoro 2 in a 10-day free-living field study with 10 participants aged 60 to 86"]

## Method

The authors used Memoro 2 as a technology probe in a naturalistic deployment without scripted tasks, then triangulated system logs, semi-structured interviews, participant ratings, and offline component validation. [b00142-7f44c03aeb: "The study had no scripted tasks, allowing usage patterns and reflections to emerge naturally."] [b00176-09814a5257: "We used thematic analysis (Braun and Clarke, 2022) with a hybrid inductive–deductive approach."]

### Key components

- The system continuously captures speech through a bone-conduction headset, applies on-device voice-activity detection, and sends speech clips for processing. [b00071-6b7f2b5b85: "an on-device Voice Activity Detection (VAD) monitors the stream and periodically sends 2–3 minute clips to the server only when speech has been detected."]
- Memoro 2 provides retrospective recall, proactive commitment reminders, and hierarchical daily summaries. [b00002-9a26384bd8: "It supports human memory in three ways (left to right): (i) voice-based recall of past conversation details"] [b00002-9a26384bd8: "(ii) proactive reminders of commitments spoken in conversation"]
- Recall uses semantic retrieval and weighted ranking by recency, significance, and relevance; the agent is limited to five tool calls per query. [b00375-f9a1d836fb: "Candidate chunks are ranked by P=α⋅Recency+β⋅Significance+γ⋅Relevance"] [b00375-f9a1d836fb: "The recall agent is limited to five tool calls per query"]
- Privacy mechanisms include encryption, raw-audio deletion, zero-data-retention processing, and user-controlled deletion. [b00378-b97d99473f: "The deployment instantiated Cavoukian’s Privacy-by-Design principles"]
- Qualitative analysis integrated interviews with participant-level usage summaries through iterative coding and negotiated agreement. [b00176-09814a5257: "(3) iterative coding refinement through independent coding and negotiated agreement"]

### Assumptions

- The technology-probe framing treats observed use and reflection as evidence about needs and design directions rather than as a controlled efficacy estimate. [b00174-694d322e50: "A technology probe must work in real-world use before it can surface user needs and design ideas"]
- AMV ratings are interpreted as perceived helpfulness of returned outputs, not as complete accuracy because silent failures are unobserved. [b00167-f7652d2e2c: "AMV thus provides a privacy-preserving signal of perceived helpfulness on returned outputs."]

## Main claims

- **Adoption is context-dependent: participants used the system in routine-compatible situations but skipped it in high-stakes or sensitive contexts where recording imposed legal or social costs.**
  - Evidence: [b00004-68909ae8d6] “Adoption was a context-dependent tradeoff that followed daily rhythms”; [b00237-d894f5dd61] “Skips concentrate in high-stakes settings, even when the value could be high, due to legal constraints.”
- **Memoro 2 operated as more than an individual cognitive aid; it sometimes became a shared social utility for reflection, relationship maintenance, and disagreement resolution.**
  - Evidence: [b00019-c9fffe4397] “Evidence of always-on memory support functioning as a shared social tool”; [b00247-2b83f23466] “the shared record becomes a referee for settling disagreements.”
- **Participants preferred adaptively regulated always-on capture, including adjustable visibility, ongoing consent practices, and post-capture control over retention.**
  - Evidence: [b00255-469d61feb3] “Participants sought control over both how visible the system was and what it retained”; [b00253-a00ab43a11] “Bystander consent required ongoing negotiation”
- **The deployed pipeline was sufficiently functional for a technology probe, but its offline evaluation exposed omissions, duplication, and incomplete answers.**
  - Evidence: [b00174-694d322e50] “the system refused what it could not answer and erred mostly by omission”; [b00174-694d322e50] “low precision comes mainly from duplicates rather than invented commitments”

## Results

- **The deployment included 10 older adults, 144.2 hours of transcribed speech, 939 conversations, and 464 memory interactions; 235 were user-initiated recalls and 229 were proactive reminders.**
  - Context: Observed field-study usage over 10 days.
  - Evidence: [b00144-377eef1d6e] “The final sample comprised 10 older adults (2 female, 8 male)”; [b00190-422b3cf312] “Total in-conversation speech transcribed 144.2 hours”; [b00190-422b3cf312] “Total conversations 939”; [b00190-422b3cf312] “Total interactions 464 User-initiated recalls 235 Proactive reminders 229”
- **Reported helpfulness was high among rated returned outputs: recalls were rated helpful in 96% of ratings, and reminders in 92% of ratings.**
  - Context: Privacy-preserving in-app ratings; these figures do not measure silent failures.
  - Evidence: [b00190-422b3cf312] “Recalls rated helpful 96% (209 / 217 rated)”; [b00190-422b3cf312] “Reminders rated helpful 92% (136 / 148 rated)”; [b00383-093b055c39] “AMV produces a privacy-preserving signal of perceived helpfulness on returned outputs and cannot count silent failures.”
- **Use followed daily rhythms: reminders concentrated in the morning from 6–11 AM, while recalls peaked at night from 7–11 PM.**
  - Context: Temporal distribution of interactions.
  - Evidence: [b00194-e688edfacd] “reminders were concentrated in the mornings to cue daily actions and support planning (6–11 AM), while recalls peaked at night (7–11 PM)”
- **Offline validation achieved 74% overall accuracy across 50 recall questions, correctly refused 14 of 15 unanswerable questions, and extracted 44 of 45 commitments.**
  - Context: Validation on a constructed 14-conversation corpus using the deployed pipeline.
  - Evidence: [b00174-694d322e50] “overall accuracy was 74% (37 of 50)”; [b00174-694d322e50] “the system refused 14 of 15 unanswerable questions, captured 44 of 45 commitments”
- **Commitment extraction had precision 0.56, recall 0.98, and F1 0.72; exact scheduling was correct for 45% of cases and acceptable-window scheduling for 89%. Cross-conversation evolving commitments were correct in 3/5 cases.**
  - Context: Offline component validation.
  - Evidence: [b00173-ea06cf50b1] “Commitment extraction Precision / Recall / F1 0.56 / 0.98 / 0.72”; [b00173-ea06cf50b1] “Temporal grounding Scheduled time exact; within acceptable window 45%; 89%”; [b00173-ea06cf50b1] “Evolving commitments Final state correct after cross-conversation updates 3/5”

## Experimental evaluation

### Datasets

- Field data: 10 participants aged 60 to 86, recruited in an urban area, producing 144.2 hours of speech, 939 conversations, 464 interactions, logs, interviews, and in-situ ratings.
  - Evidence: [b00144-377eef1d6e] “The final sample comprised 10 older adults (2 female, 8 male)”; [b00190-422b3cf312] “Total in-conversation speech transcribed 144.2 hours”
- Offline validation corpus: 14 constructed conversations, 45 ground-truth commitments, 15 distractors, and 50 recall questions.
  - Evidence: [b00171-459800ccc0] “A corpus of 14 conversations”; [b00171-459800ccc0] “The corpus seeds 45 ground-truth commitments”; [b00171-459800ccc0] “Fifty recall questions matched how participants could use the probe”

### Baselines

- —

### Metrics

- In-situ perceived helpfulness ratings for recalls and reminders.
  - Evidence: [b00167-f7652d2e2c] “participants rated each recall and reminder directly in the mobile application”
- Offline recall accuracy, answer rate, abstention, commitment precision/recall/F1, temporal grounding, and evolving-commitment correctness.
  - Evidence: [b00173-ea06cf50b1] “Component Metric Result Recall QA Accuracy: single-hop / multi-hop / temporal”

### Ablations

- —

### Negative results

- AMV cannot measure answers the system never produced, missed commitments, or fabricated content; participant ground-truth annotation was unavailable by design.
  - Evidence: [b00169-3155b8c8da] “AMV rates only the outputs the system returned; it cannot count answers it never produced, commitments it missed, or content it fabricated.”
- Exact-time scheduling lagged acceptable-window scheduling, and commitment extraction showed low precision driven mainly by duplicate commitments.
  - Evidence: [b00174-694d322e50] “Exact-time agreement trails window agreement”; [b00174-694d322e50] “low precision comes mainly from duplicates rather than invented commitments”
- An adversarial stress corpus reduced recall accuracy and refusal performance relative to the main validation condition.
  - Evidence: [b00514-6a3a848115] “yields lower recall accuracy (51% answerable, 87% refusal)”


## Limitations

- The sample is small, urban, male-skewed, and selected for openness to everyday technology; findings may not transfer to less technology-exposed, rural, or more diverse populations.
  - Evidence: [b00260-2274aac36b] “The sample skewed male (8 of 10)”; [b00259-5f425be8d3] “Our recruitment was restricted to urban settings”
- The 10-day deployment cannot establish how value, retention, or social adaptation evolve over months or years.
  - Evidence: [b00259-5f425be8d3] “Longer deployments are necessary to examine how captured memories provide value over months or years.”
- Voluntary in-situ ratings may be positively biased, and bystander or partner reactions were reported by participants rather than directly collected.
  - Evidence: [b00260-2274aac36b] “in-situ helpfulness ratings are voluntary self-reports that may skew positive”; [b00260-2274aac36b] “bystanders were not directly interviewed.”
- The system required a separate phone and Bluetooth headset, had limited speaker identification, and supported time-based but not event-based reminders.
  - Evidence: [b00258-3d65cf3514] “carrying a separate phone and Bluetooth headset”; [b00258-3d65cf3514] “Reminders were also limited to time-based scheduling and did not support event-based triggers”
- The offline corpus was constructed to match deployment speech and is explicitly not presented as a general benchmark.
  - Evidence: [b00171-459800ccc0] “This corpus is a validation instrument matched to our deployment, not a proposed benchmark.”

## Reproducibility

**Status:** partial

Reproduction of the offline pipeline and study protocol appears substantially specified, but end-to-end replication is incomplete until the code and supplementary materials are released.

**Available artifacts**

- Hardware and software stack, model identifiers, pipeline parameters, recruitment/deployment protocol, evaluation protocol, coding procedure, survey instruments, interview scripts, and interaction counts are documented. [b00369-f414bbb480: "This appendix consolidates the implementation, deployment, and analysis details required to repeat or replicate the study."]
- The appendix states that verbatim prompts, the design-rationale table, and the qualitative codebook are supplementary materials. [b00388-bb4ccd139b: "Supplementary materials (separate file, not part of the manuscript): verbatim LLM prompts"]
- The mobile application is planned for open-source release upon publication, but its repository link is withheld for review anonymity. [b00388-bb4ccd139b: "The MemHelp mobile application code will be released as open source upon publication (repository link withheld for review anonymity);"]

**Missing pieces**

- The supplied blocks do not provide the application repository or executable deployment package.
- The supplied blocks do not include the separate supplementary prompt file, design-rationale table, or qualitative codebook contents.
- Participant conversational content remains unavailable to researchers by design, preventing direct reproduction of participant-data ground-truth benchmarking. [b00167-f7652d2e2c: "we could not access the ground truth data needed for traditional performance metrics"]

## AIDB assessment

- Novelty: The strongest novelty is empirical and sociotechnical: a first claimed multi-day, in-the-wild deployment of an always-on wearable AI memory agent with older adults, linking adoption, social adaptation, and adaptive control requirements. [b00027-b30abff4fe: "this is the first multi-day in-the-wild deployment of an always-on, wearable AI memory agent for older adults"]
- Usefulness: Useful for AIDB as a field-study reference on context-sensitive adoption, bystander consent, shared use, and privacy-preserving evaluation. The system-level validation is informative but not a general benchmark.
- Confidence: medium
- Recommended action: read
- Rationale: The paper offers rich evidence from logs, interviews, and offline validation, but causal claims are limited by the uncontrolled probe design, short duration, self-report exposure, selective sample, and incomplete observability of silent failures.

## Uncertainties

- **The relationship between perceived helpfulness and factual correctness is unresolved because in-situ ratings and offline accuracy use different question sets and AMV cannot observe silent failures.** — High helpfulness could coexist with missed or incorrect outputs that participants did not detect.
  - Evidence: [b00239-30c987744b] “the contrast between in-situ helpfulness (94%) and offline accuracy when answering (72%), though measured on different question sets”; [b00169-3155b8c8da] “it cannot count answers it never produced”
- **It is unclear whether reduced discomfort and partner self-editing persist beyond the 10-day deployment.** — Long-term normalization is central to adoption and social acceptability.
  - Evidence: [b00218-be7691c393] “Some expressed concern that recording might cause conversation partners to self-edit, though several noted that this effect decreased over time.”; [b00259-5f425be8d3] “Longer deployments are necessary”
- **The article does not establish how directly the findings apply to older adults with cognitive impairment, lower technology familiarity, or fewer social encounters.** — These groups may have different needs, risks, and adoption barriers.
  - Evidence: [b00260-2274aac36b] “less-exposed or older populations may engage differently”; [b00260-2274aac36b] “caregiving participants noted the potential value for those with dementia”

## Open questions

- How do adoption, trust, and social normalization change over months or years?
- Can adaptive visibility and consent-management controls reduce skips in high-value but high-friction contexts without increasing social disruption?
- How often do silent failures, missed commitments, and false memories occur in naturalistic participant data?
- How would results differ for rural participants, people with cognitive impairment, people living alone, and people without prior voice-assistant experience?

## Proposed AIDB experiments

- **Hypothesis:** A longer deployment with adaptive visibility and post-capture deletion controls will reduce high-friction skips while preserving perceived helpfulness.
  - Baseline: Memoro 2 with the fixed visibility and deletion interaction used in the reported deployment.
  - Primary metric: Within-participant rate of skipped high-value contexts, paired with helpfulness and privacy-friction ratings.
  - Stop condition: Stop if the adaptive condition increases reported privacy or social friction without reducing skipped high-value contexts after the prespecified evaluation period.
- **Hypothesis:** Direct bystander-consent workflows will improve consent compliance and reduce partner self-editing compared with wearer-only disclosure.
  - Baseline: The reported protocol of verbal disclosure plus an optional “I’m recording” badge.
  - Primary metric: Bystander-reported consent understanding and observed partner self-editing across repeated interactions.
  - Stop condition: Stop if direct consent workflows produce lower consent understanding or materially higher interaction disruption than the baseline.
- **Hypothesis:** Cross-session commitment deduplication will improve extraction precision without reducing recall or reminder helpfulness.
  - Baseline: The deployed commitment extractor without cross-session deduplication.
  - Primary metric: Commitment precision, recall, F1, duplicate rate, and acceptable-window scheduling accuracy on a held-out corpus and privacy-approved field subset.
  - Stop condition: Stop if precision does not improve while recall or acceptable-window scheduling accuracy declines beyond a prespecified tolerance.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-12-04T11:13:09.044530+00:00`
- Document SHA-256: `041f3b7be2515bb765ab6903d7d7aa83d2da490baa9eafe2e21f52cd93e66bb8`
- Metadata SHA-256: `b0d4a162abccc0d7923c2f94d809a2c829a0439ca17ac9a3387f27e072c71467`
- Blocks: 514
- Deterministic repair attempts: 1
