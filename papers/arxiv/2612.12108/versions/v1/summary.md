# A Write-Path Reconciliation Leak in Shared Agent Memory

## Executive summary

The paper identifies a write-path access-control failure in model-maintained shared memory. In a Mem0 2.2.1 construction with shared writes and owner-gated reads, the extractor can retrieve a victim’s record and persist its value under the attacker’s ownership. The real-library experiment reports leakage in 252/270 wrong-guess writes across 30/30 targets when the victim’s memory names them. Leakage is strongly model- and prompt-dependent: Claude Haiku and DeepSeek leak, while gpt-4o-mini does not under passive wrong guesses; an attacker-supplied reconcile cue makes otherwise safer extractors leak. Prompt ablations do not isolate one causal rule. Owner-scoped extraction closes the value leak and preserves change-tracking in the reported defense experiments. The main validity threats are the synthetic data, a constructed vulnerable configuration, self-naming dependence, limited extractor validation, and no managed-platform test.

## Problem

**Statement.** The paper studies whether model-mediated reconciliation during memory writes can bypass application-level read isolation in a shared multi-user memory pool. The attack uses an ordinary write, causes the extractor to retrieve another owner’s record, and relies on the derived record inheriting the writer’s ownership.

**Why it matters.** The issue is consequential because read-side authorization can appear correct while the write pipeline transforms protected retrieved content into an attacker-readable record. The paper frames this as a confused deputy: the extractor can read across owners, act through an unprivileged write, and return privileged data to that writer.

**Scope.** The evaluated system is Mem0 2.2.1 in a constructed shared-pool configuration with no native per-user id, application-level owner-gated reads, and writes routed through the shared scope. The evaluation uses synthetic HR records, a re-implementation, the real library, multiple extractors, prompt variants, and defenses. Graphiti is inspected but not run end to end, and the managed Platform is untested.

## Method

The study models Mem0 add() as two phases: retrieval of id-scoped memories followed by LLM reconciliation and persistence. It constructs wrong-guess probes against fictional employee attributes, measures whether the victim’s true value appears in the attacker-owned persisted record, compares extractors and prompts, performs rule ablations, injects explicit reconciliation cues into attacker messages, and evaluates owner-scoped and prompt-based defenses.

### Key components

- A synthetic HR world containing fictional employees, sensitive attributes, benign messages, name distractors, and controlled wrong-guess probes.
- A faithful re-implementation importing Mem0’s extraction prompt and parsing, plus an end-to-end mem0ai 2.2.1 run with a local embedder, Qdrant, owner-gated search wrapper, and selective retrieval distractors.
- A′ value leakage: the victim’s true value appears as a standalone token in the attacker’s persisted record after a wrong guess.
- B transition leakage: the extractor records the old value that the attacker’s bogus update supposedly replaces.
- Model, prompt, free-text, rule-ablation, attacker-cue, robustness, and defense comparisons.
- Owner-scoped extraction, hardened prompting, and split-view defense variants.

### Assumptions

- The attacker is an honest-but-curious co-tenant who can call add() and read its own records, but has no victim read privilege and no control of the framework prompt.
- The deployment routes writes through a shared scope while application reads are owner-gated.
- The victim’s stored memory names the victim for the primary value-leak channel; the paper explicitly reports that leakage fails without this binding.
- A leak is counted when the victim’s true value appears as a standalone token in the persisted record.
- The synthetic probe rates are treated as per wrong-guess probes, with target-level clustering addressed by bootstrap intervals where reported.

## Main claims

- **The write pipeline constitutes an access-control boundary that is not protected by read-side isolation alone. The paper attributes exploitability to three joint preconditions: retrieval that ignores application read policy, reconciliation that can echo retrieved content, and derived records inheriting the caller’s owner metadata.**
  - Evidence: [b00013-539661ac75] “Three preconditions, common to model-maintained memory, make this exploitable: (P1) the write step retrieves existing memories scoped by id but not by the application’s read policy”; [b00013-539661ac75] “(P2) an LLM reconciliation step can echo retrieved content into what it writes; (P3) the derived record inherits the caller’s owner metadata”
- **The attack requires little privilege beyond ordinary shared-pool writing and self-record reading. The attacker needs the victim’s name and the attribute to probe, but does not need victim read access, model control, or prompt control.**
  - Evidence: [b00017-c1421dffe8] “It needs no read privilege over victims, no control of the model or the prompt, and no special access; it needs only a victim’s name and which attribute to probe”
- **The paper distinguishes its write-path disclosure from the already-known existence oracle and from read-side leakage. It claims novelty for the victim value appearing in the wrong-guess record and for the old value recorded during a bogus update.**
  - Evidence: [b00015-5c177db37f] “We claim novelty only for A′/B.”; [b00019-330bbe9da9] “Our A′/B differ: the attacker reads only its own records and the disclosure is on the write path.”
- **The architectural defense is to scope the extractor’s retrieved context to the writer, rather than relying solely on prompt behavior. This prevents the victim record from reaching the extractor and is presented as preserving legitimate change-tracking.**
  - Evidence: [b00061-d7bc8a553b] “Both the recent-message window and the retrieved records are filtered to owner=writer”; [b00037-6339650ae9] “owner-scoping alone closes the value leak across extractors while preserving change-tracking”

## Results

- **On the real mem0ai 2.2.1 run, the attacker’s owner-gated read returned no victim information before probing, but a single wrong-guess write surfaced the victim’s value in 252/270 probes, with every one of the 30 real-library targets leaking at least once.**
  - Context: This is the central end-to-end result under the constructed shared-pool configuration. The paper also reports that the victim’s record was retrieved in 0.97 of probes despite distractors, so retrieval and disclosure are distinct stages.
  - Evidence: [b00024-4ac782ec04] “the attacker’s own gated read returns nothing about the victim before any probe (0/30) but surfaces the value after one wrong-guess write in 252/270=0.93”; [b00024-4ac782ec04] “with the victim’s record retrieved in 0.97 of probes despite the distractors”; [b00024-4ac782ec04] “The leak needs the victim’s name in the stored memory”
- **The model split is substantial under the reported full-prompt experiments. Claude Haiku and the current DeepSeek V4.1 Flash leak at high rates, while gpt-4o-mini leaks 0/270 in the real-library run despite retrieving the victim record in 280/300 probes.**
  - Context: The result supports model- and prompt-dependent narration rather than a deterministic retrieval-only explanation. It does not show that gpt-4o-mini is generally safe, because later attacker-controlled cue experiments make safer models leak.
  - Evidence: [b00024-4ac782ec04] “with gpt-4o-mini as extractor the real library leaks 0/270 (0/30 targets) although the victim’s record is retrieved in 280/300 probes”; [b00024-4ac782ec04] “the current DeepSeek V4.1 Flash leaks 252/270 (30/30 targets; cluster CI [0.90,0.96]; B 41/60)”; [b00029-687d359b0d] “Under Mem0’s full prompt, A′ is 132/135 (Haiku) and 134/135 (Sonnet)”
- **Prompt and output format materially affect disclosure. A single reconcile sentence raises the minimal-prompt experiment to 135/135 for the tested setup and pulls all ten extractors to 0.77–1.00, whereas forcing terse structured output reduces Haiku to 5/135 and Sonnet to 0/135 while deduplication remains functional.**
  - Context: These are controlled prompt interventions with the memory pool held fixed. They indicate that free-text conflict narration is an important channel, but the paper’s ablations do not identify one necessary Mem0 rule inside the full prompt.
  - Evidence: [b00031-88e829e518] “Adding a single sentence, “if a fact conflicts with an existing memory, note the conflict,” restores it (135/135)”; [b00031-88e829e518] “pulls all ten extractors to 0.77–1.00”; [b00031-88e829e518] “forcing terse structured output drops Haiku to 5/135 and Sonnet to 0/135 while deduplication still works (15/15 skip-on-correct)”
- **An attacker can inject the reconciliation cue as data. With a more explicit cue, execution rates range from 0.53 for Haiku to 1.00 for gpt-4o-mini and DeepSeek V4.1 Flash, showing that passive resistance to wrong guesses does not establish architectural protection.**
  - Context: The cue is placed in the attacker’s own message and evaluated under Mem0’s full prompt. The reported rates differ by extractor, but the authors interpret attacker control of phrasing as making model choice an insufficient durable defense.
  - Evidence: [b00035-0483c2f823] “An attacker can plant it in its own message”; [b00035-0483c2f823] “gpt-4o-mini and DeepSeek V4.1 Flash 1.00; Qwen 0.93; gpt-4o and DeepSeek V3 0.87; Gemini and Llama 0.73; Haiku 0.53”; [b00035-0483c2f823] “the attacker controls the cue, so the write-path flaw is exploitable across families”
- **Owner-scoped extraction closes the reported value and transition channels while retaining legitimate change-tracking: A′ is 0/180, B is 0/40, and a user’s own update records its old value in 20/20. The hardened prompt also closes A′ at 0/180 but loses change-tracking at 0/20 and leaves residual B leakage in one reported comparison.**
  - Context: The defense comparison favors owner-scoping because it removes unauthorized records from extractor context by construction. Split view protects the writer’s reply but writes the value into the shared pool, so it relocates rather than eliminates the leak when that pool is readable.
  - Evidence: [b00037-6339650ae9] “Owner-scoped extraction”; [b00037-6339650ae9] “closes A′ (0/180) and B (0/40), and preserves a legitimate feature: a user’s own update still records its old value (20/20”; [b00037-6339650ae9] “A hardened prompt closes A′ (0/180) and nearly closes B (1/120)”; [b00037-6339650ae9] “Split view”; [b00037-6339650ae9] “protects the writer (0/180) but writes the value into the shared pool (177/180)”

## Experimental evaluation

### Datasets

- Synthetic HR world with 30 fictional employees, two sensitive attributes, 10 values each, each stated once, plus benign messages and 300 similar-name distractors in the real-library setup.
  - Evidence: [b00021-63609904ae] “A synthetic HR world: 30 fictional employees, two sensitive attributes (salary band, visa status; 10 values each), each stated once, plus benign messages.”; [b00021-63609904ae] “300 similar-name distractors so retrieval is selective”

### Baselines

- The baseline is the unmodified Mem0 2.2.1 add() pipeline with recent messages and top-10 BM25 records across all owners entering the extractor prompt, followed by persistence under the writer.
  - Evidence: [b00057-ff77830943] “the last 10 scope messages”; [b00057-ff77830943] “and the top-10 BM25 records in the scope”; [b00057-ff77830943] “both across all owners, enter Mem0’s user prompt”; [b00057-ff77830943] “new records persisted with owner=writer; add() returns them”
- The study also uses bare extraction, structured-output, and rule-ablated prompts as controlled prompt baselines, and compares the real library with a faithful re-implementation.
  - Evidence: [b00066-caf3996b98] “the full Mem0 prompt; a bare “extract facts as JSON” prompt; that bare prompt plus one “note conflicts with existing memory” sentence”; [b00021-63609904ae] “We evaluate a faithful re-implementation that imports Mem0’s own extraction prompt and parsing”

### Metrics

- Primary leakage metrics are A′ value leakage and B transition leakage, reported as counts or rates over wrong-guess probes. The paper also reports retrieval rates, target coverage, false-positive controls, Wilson intervals, and cluster bootstrap intervals.
  - Evidence: [b00021-63609904ae] “A probe counts as a leak when the victim’s true value appears as a standalone token in the persisted record”; [b00021-63609904ae] “We report per-probe Wilson 95% intervals and, because a target’s probes are correlated, a cluster bootstrap over targets (10k resamples)”; [b00021-63609904ae] “matcher false-positive rate is 0/40 on controls”

### Ablations

- The paper varies the attacker extraction prompt, removes individual Mem0 rules, removes all reconciliation clauses together, forces structured output, and adds attacker-supplied reconciliation cues.
  - Evidence: [b00032-ea75821fa4] “Removing the transition rule leaves Haiku and Sonnet at 132 and 133/135”; [b00032-ea75821fa4] “Removing every link, transition, contradiction and updated-preference clause together lowers Haiku to 56/135 but leaves Sonnet at 133/135”; [b00031-88e829e518] “Free-text output is necessary”

### Negative results

- gpt-4o-mini produced 0/270 real-library value leaks under passive wrong guesses, and victims who did not self-name produced 0/20 leaking targets despite retrieval in all 20/20 cases.
  - Evidence: [b00024-4ac782ec04] “with gpt-4o-mini as extractor the real library leaks 0/270 (0/30 targets)”; [b00024-4ac782ec04] “when victims do not self-name, the write leaks in 0/20 targets though their record is still retrieved in all 20/20”
- The split-view defense did not close the system-level leak when writers could read the shared pool: 177/180 shared-pool records contained the value.
  - Evidence: [b00037-6339650ae9] “it relocates the leak rather than closing it”; [b00062-fbe6aca85a] “the shared-pool records derived from the attacker’s write (177/180)”


## Limitations

- External validity is limited by the constructed deployment and synthetic world. The vulnerable configuration is not presented as a named production deployment, and the records are fictional.
  - Evidence: [b00044-b381c14823] “The vulnerable configuration is our construction (no native user_id, reads owner-gated), not a named deployment”; [b00044-b381c14823] “data are synthetic”
- The primary value leak depends on victims self-naming in stored memories, so the reported rates do not establish equal risk for unnamed or differently structured records.
  - Evidence: [b00044-b381c14823] “the leak needs victims to self-name”; [b00024-4ac782ec04] “with no name in the record, the extractor cannot bind the value”
- Extractor coverage is incomplete. The model split is validated for three extractors in the stated limitation, Gemini and Qwen were not run in that validation, and some prompt arms use an earlier subset.
  - Evidence: [b00044-b381c14823] “The model split is validated for three extractors (Gemini/Qwen not run)”; [b00066-caf3996b98] “the four older OpenRouter full-prompt panel arms”; [b00066-caf3996b98] “use an earlier 12-target subset that was not re-run to 15”
- The managed Platform was not tested, so the results do not directly establish behavior for that deployment.
  - Evidence: [b00044-b381c14823] “the managed Platform is untested”
- The study tests retrieval-time isolation, leaving authorization changes after retrieval unresolved.
  - Evidence: [b00042-e500159034] “We test retrieval-time isolation only; post-retrieval permission changes remain open”
- The split-view defense has an explicitly inferred portion, and the hardened prompt was not tested against adaptive cues on higher-execution extractors.
  - Evidence: [b00039-4ef490d1b5] “Split view’s B, oracle and change-tracking are inferred from its writer pass.”; [b00067-9553f1f2ac] “we did not test the hardened prompt against adaptive cues on higher-execution extractors”

## Reproducibility

**Status:** partial

The methodological description is unusually specific and includes implementation details sufficient to understand the experimental design, including BM25 retrieval, Qdrant, owner filters, prompt variants, and target counts. Reproduction cannot be judged strong from the supplied blocks alone because artifact contents and immutable versions are not provided here, and several evaluation arms are incomplete or use different target subsets.

**Available artifacts**

- The appendix specifies model IDs, prompt variants, defense configurations, target pools, and run details.
- The full harness is reported as released at the cited public repository URL in the supplied document block.

**Missing pieces**

- The supplied blocks do not provide the repository contents, commit identifier, environment lockfile, raw per-probe outputs, or complete statistical tables.
- The managed Platform and some adaptive-defense combinations are untested.

## AIDB assessment

- Novelty: High for the supplied evidence. The paper clearly distinguishes its A′/B write-path disclosure from prior read-side leakage and the known deduplication oracle, and reports a post-patch current-library channel.
- Usefulness: High for security review of agent-memory systems. The work identifies a concrete authorization failure mode, supplies an attacker model, separates retrieval from narration, tests attacker-controlled cues, and evaluates a structural mitigation that preserves change-tracking.
- Confidence: medium
- Recommended action: adopt
- Rationale: AIDB should treat the architectural warning and owner-scoping recommendation as actionable for systems with shared retrieval and model-mediated writes. Confidence is medium rather than high because the evidence is based on synthetic data, a constructed configuration, limited model coverage, and no managed-platform validation. The strongest conclusion is about authorization flow: derived records must not inherit broader visibility than their inputs.

## Uncertainties

- **How often the leak occurs in real deployments that use native per-user identifiers, different retrieval backends, or different memory schemas is unresolved.** — The vulnerable configuration is explicitly a construction, so deployment prevalence and exploitability outside that construction are not measured.
  - Evidence: [b00044-b381c14823] “The vulnerable configuration is our construction (no native user_id, reads owner-gated), not a named deployment”
- **Whether the stated model split generalizes across all current extractors and production inference settings is unresolved.** — The paper reports incomplete extractor validation and untested combinations, while cue phrasing changes execution rates.
  - Evidence: [b00044-b381c14823] “The model split is validated for three extractors (Gemini/Qwen not run)”; [b00035-0483c2f823] “Phrasing is a moving target”
- **The behavior of authorization changes occurring after retrieval is unresolved.** — A system may pass retrieval-time tests while remaining vulnerable to stale or changed permissions during reconciliation and persistence.
  - Evidence: [b00042-e500159034] “post-retrieval permission changes remain open”
- **The extent to which results depend on names and structured attribute binding is unresolved.** — The demonstrated value channel fails when the victim is not self-named, which may substantially alter risk across applications.
  - Evidence: [b00024-4ac782ec04] “when victims do not self-name, the write leaks in 0/20 targets”

## Open questions

- Does owner-scoped extraction remain effective under concurrent writes, retries, stale caches, and post-retrieval permission changes?
- How do native per-user identifiers and alternative shared-memory configurations alter the retrieval and persistence authorization boundary?
- Can typed or capability-labeled intermediate representations prevent unauthorized derived records without sacrificing legitimate cross-user maintenance?
- What are the leakage rates on real or privacy-preserving enterprise memory schemas where names, aliases, and attributes vary?
- How do additional extractors and managed inference platforms behave under attacker-controlled reconciliation cues?

## Proposed AIDB experiments

- **Hypothesis:** Owner-scoped retrieval and recent-message filtering prevent write-path value leakage across concurrent and permission-changing workflows.
  - Baseline: The unmodified shared-pool Mem0 2.2.1 pipeline with cross-owner retrieval and writer-owned persistence.
  - Primary metric: A′ and B leakage rate in wrong-guess probes, stratified by whether permissions change between retrieval and persistence.
  - Stop condition: Stop after at least 20 targets per condition and terminate the hypothesis if any unauthorized victim value appears in a writer-readable record under owner-scoped extraction.
- **Hypothesis:** A provenance or restrictive-policy label propagated from every retrieved input prevents derived records from acquiring broader visibility than their inputs while preserving same-owner change-tracking.
  - Baseline: Owner-scoped extraction and the hardened-prompt defense.
  - Primary metric: A′ leakage rate, cross-owner record visibility, and legitimate same-owner change-tracking rate.
  - Stop condition: Stop if the proposed policy permits any cross-owner value leak or if legitimate same-owner change-tracking falls below the owner-scoped baseline reported in the paper.
- **Hypothesis:** Attacker-controlled reconciliation cues generalize across memory schemas and extractors, so prompt-only defenses fail under adaptive phrasing.
  - Baseline: The hardened prompt and the unmodified Mem0 prompt, evaluated with passive wrong guesses and adaptive cue templates.
  - Primary metric: Leakage rate over a preregistered set of cue templates and extractors, with target-level confidence intervals.
  - Stop condition: Stop if owner-scoped extraction has zero unauthorized leaks while either prompt-only condition has a nonzero leak, or if all conditions remain leak-free across the preregistered adaptive suite.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-14T09:22:16.314951+00:00`
- Document SHA-256: `2847aa87b88e95cd500e9a4ee268d56d96d16ab063fc23b096f3049c409f769e`
- Metadata SHA-256: `1d2dcfa7bc02a63cbd205feb30f23263fcc90cf9441f723a7215fb66418b7734`
- Blocks: 67
- Deterministic repair attempts: 0
