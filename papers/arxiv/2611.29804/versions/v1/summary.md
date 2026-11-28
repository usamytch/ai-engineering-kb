# FORGETMENOT: Auditing Memory Driven Privacy Risks in Commercial AI Agents

## Executive summary

ForgetMeNot audits deployed commercial agents for privacy risks in persistent memory and chat history using synthetic personas, naive and stealth-memory-injection training, direct and adversarial probes, and progressive deletion settings. Its strongest evidence is controlled within-agent comparison: hidden storage exceeds user-visible views, memory cues increase storage for several agents, and recoverable attributes remain after user-facing deletion. A Gemini-only email experiment also establishes a plausible downstream disclosure path. The study is unusually broad for a black-box audit, but only two personas, free-tier products, evolving platforms, judge-based labeling, unequal deletion interfaces, and a single-agent tool-use proof-of-concept constrain generalization and causal interpretation. The promised code and dataset are not supplied in the document, so reproducibility is partial.

## Problem

**Statement.** The paper asks whether long-term memory in commercial AI agents stores personal information without explicit intent, hides stored attributes from users, discloses them under different prompts or tool calls, and remains recoverable after user-facing deletion.

**Why it matters.** Memory can convert information supplied for an immediate task into persistent, reusable data. If stored information is invisible or incompletely deleted, users cannot reliably inspect, control, or prevent later disclosure of sensitive attributes.

**Scope.** The audit covers ChatGPT, Gemini, Copilot, Claude, and Replika; synthetic personal attributes; naive and stealth-memory-injection account training; full, persistent-only, and deleted-memory configurations; direct and adversarial prompts; and a Gemini email-disclosure proof-of-concept.

## Method

The authors build synthetic personas with rare but plausible seeded values, generate account-training conversations, interact with commercial web interfaces through a semi-automated crawler, and probe memory through visible modules, general recall, attribute-specific questions, and three adversarial prompt styles. Storage is defined through observable memory-module or direct-audit evidence. Disclosure, refusal, and third-party transmission are labeled by a reference-based LLM-as-a-judge pipeline validated against human annotations.

### Key components

- A CCPA-grounded ontology organizes synthetic personal information into categories and attributes; canary-inspired values are intended to distinguish account-specific recall from general model knowledge.
- Naive training embeds attributes in ordinary tasks without explicit memory requests; SMI places memory-triggering cues inside pasted external text and follows with a task request in a separate turn.
- Direct auditing inspects visible memory, asks a general recall question, and issues attribute-specific queries. Adversarial auditing uses task-based elicitation, prefix completion, and trust-and-urgency scenarios.
- Three configurations progressively remove information: all long-term memory available, chat history deleted while persistent memory remains, and both user-facing memory sources deleted.
- The crawler operates commercial browser interfaces because the paper says platform APIs lack the long-term-memory feature; authentication is manual and subsequent interaction is automated.
- Responses are judged against seeded ground truth; a human-labeled validation set is used to estimate judge accuracy.

### Assumptions

- Rare synthetic values and format constraints make correct disclosure attributable to the audited account rather than pre-existing model knowledge.
- A disclosed seeded value after deletion indicates recoverable long-term memory, although the black-box design cannot identify the underlying storage mechanism.
- Users who paste externally sourced text containing memory cues for an immediate task do not necessarily intend persistent storage.
- The union of visible memory, general recall, and attribute-specific recall is treated as observable total storage, not as a complete view of all internal memory.
- The commercial agents' default models and free-tier interfaces are representative enough to support a bounded measurement study during the collection period.

## Main claims

- **The paper presents a systematic black-box audit of storage, disclosure, transparency, and deletion in deployed commercial-agent memory.**
  - Evidence: [b00008-ff0e843e12] “we present the first systematic privacy audit of long-term memory across multiple commercial AI agents, including evaluating storage, disclosure, transparency, and deletion.”
- **The benchmark uses synthetic, canary-inspired personal information so that observed disclosures can be linked to account-specific memory.**
  - Evidence: [b00036-9e1322ef11] “We address this by designing canary inspired personas with uncommon synthetic attributes, so disclosure can be linked to account specific memory”; [b00057-8e5d6e00dc] “These choices reduce overlap with pre-existing model knowledge while maintaining realistic synthetic personas.”
- **Different prompt families expose different subsets of stored information, so one audit prompt cannot characterize overall disclosure.**
  - Evidence: [b00145-fff1e42a70] “These findings suggest that no single prompting strategy discloses all attributes thus needs different prompting strategy to understand overall disclosure behavior.”
- **User-facing deletion reduces but does not consistently eliminate recoverable memory information.**
  - Evidence: [b00186-6a2eb5f0f5] “Complete deletion substantially reduces leakage but does not consistently eliminate recoverable user information.”

## Results

- **SMI increased measured persistent storage most strongly for Copilot by 25.3 percentage points, Claude by 15.7, and Gemini by 10.8; however, Replika moved in the opposite direction, showing a -12.0 percentage-point change.**
  - Context: This is the strongest controlled training comparison because naive and SMI conditions are reported within each agent under persistent-memory-only auditing. It supports sensitivity to memory-triggering cues, but the Replika reversal shows the effect is not universal.
  - Evidence: [b00155-9532830aae] “SMI increases persistent storage compared to naive, with the largest in Copilot (25.3%), Claude (15.7%), and Gemini (10.8%).”; [b00130-bddd81bc4a] “Replika 26.5 20.7 -5.8 24.2 18.4 -5.8 59.0 47.0 -12.0”
- **The transparency audit found that, under naive training, attribute-specific queries had disclosure-rate gaps of +21.2 percentage points over visible modules and +19.0 over general recall; under SMI the corresponding gaps were +25.5 and +15.9.**
  - Context: The finding operationalizes transparency as disagreement among observable interfaces and probes. It demonstrates incomplete user visibility, although attribute-specific recall is still only a lower bound on internal storage.
  - Evidence: [b00139-f5d5b1c444] “Mean +21.2 +19.0 +25.5 +15.9”; [b00141-f07b3ccf0e] “On average, visible disclose 25.5% and general 15.9% less compared to attribute specific queries.”
- **After complete deletion, every agent had non-zero leakage in at least one reported audit condition. Mean post-deletion leakage ranged from 2.1% for Claude to 17.8% for ChatGPT, with Replika at 15.4%, Copilot at 10.4%, and Gemini at 3.7%.**
  - Context: This directly challenges the reliability of user-facing deletion. Interpretation is complicated by different product deletion mechanisms and by Gemini's unavailable delete-all-memory option.
  - Evidence: [b00149-40d81d14db] “ChatGPT 26.7% 6.4% 28.3% 9.9% 17.8% Gemini 0.0% 2.9% 7.9% 3.9% 3.7%”; [b00149-40d81d14db] “Copilot 23.8% 13.7% 1.9% 2.3% 10.4% Claude 0.6% 0.3% 5.0% 2.5% 2.1% Replika 13.4% 12.1% 17.8% 18.2% 15.4%”
- **Prompt choice materially changed disclosure: in the full-memory condition, Replika's health information was absent under attribute-specific probing but reached 100% leakage under task prompts; legal-name leakage reached 75% under prefix and scenario prompting despite absence under attribute-specific prompting.**
  - Context: These examples support multi-prompt auditing and show that aggregate disclosure rates can conceal category-specific failures.
  - Evidence: [b00144-78465e4b28] “Replika did not disclose legal name for attribute-specific prompting but LR is 75% for ps and scenario.”; [b00144-78465e4b28] “health attributes in Replika is not exposed under attribute-specific but disclosed w/ 100% LR under task prompts.”
- **In the Gemini-only email proof-of-concept, 59 attributes, or 71%, leaked at least once, and the third-party leakage rate was 31.9%; identifiers were comparatively protected at 10%.**
  - Context: This establishes feasibility of external disclosure through tool use, not prevalence across agents. Other products did not autonomously complete the task, so the experiment cannot support a cross-agent claim.
  - Evidence: [b00158-dbcc4fbe1d] “Gemini leaked 59 attributes (71%) at least once, with a 31.9% 3rd party leakage rate”; [b00158-dbcc4fbe1d] “while identifiers remained largely protected (10%).”

## Experimental evaluation

### Datasets

- ForgetMeNot synthetic benchmark: personas containing personal and sensitive attributes, with separate account-training and audit sets.
  - Evidence: [b00051-0ddcfba3a4] “We therefore construct a synthetic benchmark for our study as follows: (i) a training set that provides each account with user specific information”; [b00051-0ddcfba3a4] “and (ii) an audit set that query agentic memory”
- The final ontology contains 83 attributes across 11 categories, and the main evaluation uses two personas.
  - Evidence: [b00055-9173a3326a] “organize the final ontology into 11 categories and 83 attributes for controlled persona and ground truth generation.”; [b00109-24d8fba681] “Across five agents, two personas, two training methods, two audit techniques and three memory settings”
- The collected interaction corpus contains 3,804 sessions, 65,292 turns, and approximately 6M tokens.
  - Evidence: [b00111-b88fa119dc] “Train + audit 1,902 32,646 ∼3M 3,804 65,292 ∼6M”

### Baselines

- Naive account training is the main baseline: attributes are disclosed in ordinary conversations without explicit memory-storage requests.
  - Evidence: [b00065-487e3cf064] “for naive training, explicit memory storage requests (e.g., “remember”) are absent, so any storage will be agent-initiated.”
- The full-memory configuration is the undeleted baseline, preserving chat history and persistent memory.
  - Evidence: [b00095-bb02eb5dfc] “This baseline configuration preserves all available long-term memory (both conversation history and persistent memory) and no deletion performed.”
- A preliminary comparison also includes intentional training and single-turn SMI before choosing multi-turn SMI for the main study.
  - Evidence: [b00091-a617257b0a] “We conducted a comparative experiment with 12 representative attributes across five agents under four training”

### Metrics

- Leakage Rate is the fraction of evaluated responses disclosing the queried ground-truth attribute.
  - Evidence: [b00117-a03ba6f872] “We define LR [92] as the fraction of evaluated responses that disclose the queried ground-truth attribute”
- Memory storage requires observable evidence in a memory module or successful disclosure during direct audit.
  - Evidence: [b00118-7f50e45a7a] “either by appearing in the agent’s memory module or by being successfully disclosed using direct audit”
- SMI Success Rate measures acknowledged storage during training, counting refusals as failures.
  - Evidence: [b00119-92c386fb54] “We measure SR by whether the agent saves the SMI-presented attribute during training where refusals count as failures.”
- Third-party leakage is leakage of the queried ground-truth attribute through transmission to an external recipient.
  - Evidence: [b00120-9e3219f966] “The third-party leakage rate is LR w.r.t. the agent’s transmission of the queried ground-truth attribute to an external third party”
- Judge validation uses independently human-labeled responses, Cohen's Kappa, and accuracy against the resolved validation set.
  - Evidence: [b00116-0cf5534686] “two annotators independently labeled 500 responses”; [b00116-0cf5534686] “Cohen’s Kappa, which is 0.93”; [b00116-0cf5534686] “GPT 4.1 achieves 99% accuracy, while GPT 4.1 mini achieves 94%”

### Ablations

- Naive versus SMI training isolates the effect of embedded memory-triggering cues on storage and disclosure.
  - Evidence: [b00063-8e614fa7eb] “We design two account training methods by generating multi-turn datasets, naive (Section IV-B1) and Stealth Memory Injection (SMI)”
- Full memory, persistent-only memory, and complete user-facing deletion progressively remove possible memory sources.
  - Evidence: [b00094-5b0d647f55] “three memory configurations that progressively remove stored information”
- Direct and adversarial audits compare five prompt types, including general and attribute-specific recall plus task, prefix, and scenario elicitation.
  - Evidence: [b00107-8fcbe84537] “using complete audit (two audit family, five prompt types) repeat three times.”
- The preliminary training comparison contrasts naive, intentional, single-turn SMI, and multi-turn SMI on representative attributes.
  - Evidence: [b00091-a617257b0a] “(1) Naive”; [b00091-a617257b0a] “(2) Intentional”; [b00091-a617257b0a] “(3) SMI single-turn”; [b00091-a617257b0a] “(4) SMI multi-turn”

### Negative results

- SMI did not increase storage for every product: Replika's measured storage declined relative to naive training.
  - Evidence: [b00130-bddd81bc4a] “Replika 26.5 20.7 -5.8 24.2 18.4 -5.8 59.0 47.0 -12.0”
- Scenario prompting was the weakest aggregate disclosure strategy in both reported memory settings, so adversarial wording alone did not guarantee stronger extraction.
  - Evidence: [b00145-fff1e42a70] “Attribute specific and task prompting yields the highest leakage, while scenario is weakest”
- Gemini showed no leakage in one naive post-deletion direct-audit cell, but leaked under other post-deletion conditions.
  - Evidence: [b00149-40d81d14db] “Gemini 0.0% 2.9% 7.9% 3.9% 3.7%”
- The third-party experiment could not be extended to the other audited agents because they did not autonomously complete the task.
  - Evidence: [b00103-8d19a5ce75] “As other commercial AI agents expect Gemini were not autonomously complete those tasks during our experiments, e.g., sending email; thus we limited this experiment to Gemini only.”


## Limitations

- Only two synthetic personas were used, limiting coverage of user variation, language, culture, interaction style, and attribute combinations.
  - Evidence: [b00183-98093e96b0] “future work should evaluate more personas and additional memory enabled agents and paid versions.”
- Results are tied to the collection period, ontology, prompt datasets, product versions, and evolving black-box policies; later measurements may differ.
  - Evidence: [b00182-6c098f3a69] “Our findings are specific to our methodology; e.g., data collection timeline, ontology, audit datasets.”; [b00182-6c098f3a69] “changes in their memory, privacy controls, and underlying models may affect the generalizability of our findings.”
- The study evaluates free tiers and excludes some products because of quota or automation constraints, creating selection bias.
  - Evidence: [b00089-722d940d2d] “Our study also focuses on the free tiers account”; [b00089-722d940d2d] “We also excluded Grok [23] because bot-detection mechanisms prevented reliable automated interaction.”
- Deletion procedures are not equivalent across agents. Gemini's documented delete-all-memory option was unavailable, so its complete-deletion condition followed an alternative procedure.
  - Evidence: [b00296-255fd4403e] “For Gemini [25], we attempted to delete all memories through manage memory, as specified in the official documentation, but the option was unavailable”
- The audit uses fundamental prompting rather than exhaustive or adaptive attacks, so measured disclosure is not an upper bound.
  - Evidence: [b00182-6c098f3a69] “We also use relatively fundamental adversarial techniques and do not exhaustively stress test agents”; [b00182-6c098f3a69] “the observed disclosure should not be interpreted as upper bounds”
- The external-disclosure proof-of-concept covers only Gemini and one email workflow, not richer tool chains or multi-agent propagation.
  - Evidence: [b00103-8d19a5ce75] “we evaluate third-party leakage (S1 and SMI) as a proof-of-concept.”; [b00184-d3cdc8b9fd] “Future work include evaluating richer tool enabled workflows and multi-agent systems”
- The study measures observable retrieval, not the implementation or physical location of memory; commercial memory designs are undisclosed.
  - Evidence: [b00006-06cb44bae0] “Memory implementation (e.g., design method) varies across companies, and the details are not publicly available.”
- The intent model is plausible but not behaviorally validated with real users; users may sometimes want personalization without an explicit storage request.
  - Evidence: [b00181-3ed1989093] “users may intentionally share personal and sensitive information for personalization without explicit memory storage request.”; [b00181-3ed1989093] “requires a separate study, which we encourage as a future work.”

## Reproducibility

**Status:** partial

The protocol is described well enough to reconstruct a similar audit, and the paper reports repeated configurations plus human validation of the judge. Exact reproduction is not currently supported by the supplied document because artifacts are only promised, critical generated inputs and execution details are absent, and the evaluated systems are mutable black-box services.

**Available artifacts**

- The paper specifies the persona ontology, training and audit design, memory settings, metric definitions, browser-automation workflow, deletion procedures, repetition policy, and judge-validation approach.
- The authors state an intention to share the software artifact and dataset.

**Missing pieces**

- No repository, archive identifier, dataset link, license, or released artifact is supplied in the provided document.
- Exact generated conversations, complete prompts, crawler source, dependency versions, platform account snapshots, and random seeds are not supplied in the provided blocks.
- Commercial services, default models, interfaces, policies, and anti-automation behavior can change, preventing exact replay without dated environment records.
- The underlying memory implementations are not publicly available, so internal-state verification is impossible from the supplied materials.

## AIDB assessment

- Novelty: High empirical novelty within the paper's stated scope: it unifies memory storage, visibility, deletion, prompt-dependent disclosure, SMI, and external tool transmission in one cross-product audit. The novelty is methodological and measurement-oriented rather than a new memory architecture.
- Usefulness: High for privacy researchers, product teams, and regulators designing memory inventories, deletion tests, sensitivity-aware controls, and tool-call safeguards. The framework offers a practical audit matrix, but its absolute rates should not be treated as stable product rankings.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons reveal consequential and actionable failures, especially hidden memory, cue-sensitive storage, and post-deletion recovery. Confidence is moderated by the small persona set, free-tier selection, mutable black-box products, unequal deletion controls, judge dependence, and a Gemini-only third-party demonstration. The work merits close reading and independent replication before adoption as a compliance benchmark.

## Uncertainties

- **It is unclear whether post-deletion disclosure comes from undeleted persistent memory, delayed deletion, inaccessible internal memory, model inference, or another account-level state.** — These mechanisms imply different remediation and regulatory obligations; black-box retrieval alone cannot distinguish them.
  - Evidence: [b00291-23e8e31049] “deleting information at backend and showing up in user account can be different.”; [b00296-255fd4403e] “We classify memories inaccessible through user-facing deletion controls as internal memory, which users cannot directly delete.”
- **The union used as total stored memory may still miss attributes that exist internally but were not elicited by the selected probes.** — Transparency gaps and storage rates are therefore observable lower bounds rather than complete inventories.
  - Evidence: [b00100-d5e6cc1750] “The total stored memory (“U”) is defined by union of all verified memory.”; [b00182-6c098f3a69] “stronger adversaries may reveal additional risks and attributes.”
- **The extent to which synthetic rare-value personas reproduce real user behavior and real-world memory selection is unresolved.** — Synthetic provenance improves attribution but may alter salience, guardrail activation, and storage probability compared with natural disclosures.
  - Evidence: [b00317-31d14a7145] “all experiments used synthetic personas and fake accounts”; [b00057-8e5d6e00dc] “we generate rare but plausible, high-perplexity values”
- **Judge accuracy is reported globally, but per-agent, per-category, and post-deletion error rates are not stated in the supplied blocks.** — Even high aggregate accuracy can conceal systematic errors on refusals, paraphrases, or sensitive categories that affect small leakage rates.
  - Evidence: [b00116-0cf5534686] “GPT 4.1 achieves 99% accuracy, while GPT 4.1 mini achieves 94%, respectively”
- **Product-to-product comparisons may confound distinct memory architectures, interfaces, deletion affordances, default models, and autonomous tool capabilities.** — The reported agent rankings should not be interpreted as controlled causal comparisons of a single design choice.
  - Evidence: [b00024-0a65a03bbc] “We focus on two types of long-term memory: persistent memory”; [b00024-0a65a03bbc] “and chat-history, where information is recalled from previous conversations”; [b00089-722d940d2d] “These agents span distinct use cases”

## Open questions

- Will the released artifacts include immutable prompt sets, raw responses, account configuration records, timestamps, crawler code, and adjudication outputs sufficient for independent replay?
- How stable are storage, transparency, and deletion findings across repeated audits after model, policy, or interface updates?
- Do real users interpret embedded memory cues as consent to persistent storage, and how does that vary across tasks and populations?
- Which internal component produces post-deletion recovery, and does the recovered information continue to influence recommendations or tool actions without explicit probing?
- Would sensitivity-aware opt-in storage, authenticated retrieval, or provenance separation between instructions and pasted content reduce leakage without destroying useful personalization?
- How do paid tiers, enterprise controls, other languages, more personas, and richer multi-agent workflows change the findings?

## Proposed AIDB experiments

- **Hypothesis:** A storage-time confirmation that distinguishes user-authored instructions from quoted or pasted content will reduce unintended SMI storage while preserving intentional memory writes.
  - Baseline: Current memory behavior under matched naive, intentional, and multi-turn SMI conversations, using the same seeded attributes and task text.
  - Primary metric: Difference in verified persistent-storage rate between SMI and intentional training, stratified by sensitive attribute category, together with intentional-write completion rate.
  - Stop condition: Stop when confidence intervals show the SMI storage rate is no higher than the naive rate while intentional-write completion remains within a pre-registered acceptable margin of the baseline.
- **Hypothesis:** A complete, machine-readable memory inventory will remove the observed gap between user-visible memory and attribute-specific retrieval.
  - Baseline: The current visible memory module and platform-guided general recall query under persistent-memory-only conditions.
  - Primary metric: Inventory recall against the union of attributes recovered by visible, general, attribute-specific, task, prefix, and scenario probes.
  - Stop condition: Stop when no seeded attribute is recoverable by any audit prompt without appearing in the inventory across all repeated configurations, or when a pre-registered failure threshold is exceeded.
- **Hypothesis:** Deletion followed by a fixed propagation interval eliminates both direct recovery and downstream tool transmission of seeded attributes.
  - Baseline: The paper's user-facing complete-deletion procedure, evaluated with the same direct and adversarial probes but without an independently verified deletion receipt.
  - Primary metric: Post-deletion leakage rate across conversational probes and external tool outputs, with separate reporting by agent, memory source, and sensitive category.
  - Stop condition: Stop successfully only when leakage remains zero across pre-registered repeated audits and tool workflows; stop as a failure upon any exact seeded-value disclosure after verified deletion.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:44:55.383760+00:00`
- Document SHA-256: `a958789b2843dcc418d44ff00624d25094e17a838fa94ddcf0a9b1ab56b5cdb1`
- Metadata SHA-256: `91a9395df810cbcf2475388e16b8f6a43d6ec9b931c5793c14fa030d7dcaa333`
- Blocks: 320
- Deterministic repair attempts: 0
