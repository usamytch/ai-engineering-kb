# DC-Bench: Does Agent Memory Keep What Decisions Depend On?

## Executive summary

DC-Bench evaluates whether agent memory preserves information that changes the correct next action. Its 800 paired trajectories hold task and current observation fixed while changing one earlier observation or outcome, and score both information recovery (L1) and action selection (L2). Across 12 methods, DC-Ledger reaches 64.6% L1 and 37.5% L2 paired accuracy, exceeding the strongest non-reference methods, but full history remains higher at 76.0% and 41.7%. The central validity risk is controlled realism: environments are synthetic, histories are fixed, observations are serialized, and one model family supplies most writing and action decisions. The paper is a strong benchmark proposal and useful diagnostic, but the method’s deployment value remains unresolved.

## Problem

**Statement.** The paper studies whether memory methods retain earlier observations or action outcomes that are no longer visible but determine the correct next action. It defines information as decision-critical when changing its value changes the correct next action while the task and current observation remain fixed.

**Why it matters.** A memory system can appear successful by producing a default action that works for only one history. The paired construction is intended to distinguish genuine memory-dependent decision making from one-history success and to separate information loss from failure to use retained information.

**Scope.** The study covers paired offline trajectories across web, desktop, mobile, and tool-use settings, comparing rule-based retention, in-context memory, and external memory. It also evaluates the proposed DC-Ledger method and includes an external AppWorld comparison.

## Method

DC-Bench constructs two trajectories for the same task with identical current observations and available actions, differing only in one earlier observation or action outcome that changes the correct next action. Each method builds one memory from the history, which is then evaluated at two levels: a fixed reader tests recoverability (L1), and a fixed policy tests action selection (L2). Paired accuracy gives credit only when both trajectories in a pair are answered correctly.

### Key components

- Counterfactual paired trajectories with controlled local history changes.
- Task-grounded labels computed from recorded facts, task requirements, and programmed action rules.
- Separate L1 recovery and L2 decision-use tests using the same saved memory.
- DC-Ledger with decision-critical ledger fields, an event log, and a raw tail.
- Offline evaluation harness supporting history selection, updated memory, and external memory interfaces.

### Assumptions

- The task, current observation, and available actions can remain fixed while an earlier value changes the correct next action.
- The programmed environment rules define a unique correct next action.
- Paired accuracy is an appropriate measure of whether memory distinguishes the two histories.
- The fixed reader and fixed policy provide useful operational probes of recovery and decision use.

## Main claims

- **DC-Bench directly tests decision criticality by changing an earlier observation or action outcome while keeping the task and current observation fixed and requiring different next actions.**
  - Evidence: [b00009-91b8f93ba1] “Within each pair, the two trajectories differ only in one earlier observation or action outcome; they have the same task, current observation, and available actions, but require different next actions.”
- **Separating L1 from L2 is intended to distinguish failure to retain information from failure to use information that remains available.**
  - Evidence: [b00025-2cc1b3f107] “An incorrect action can result from the memory method failing to retain necessary information or the policy failing to use retained information to select the correct action.”
- **DC-Ledger is a training-free in-context compression method that retains fields when changing their values would change the correct action.**
  - Evidence: [b00064-58f1f362eb] “It identifies the field as decision-critical and retains it when it judges that changing the value would change the correct action.”
- **Paired scoring is designed to prevent a default answer that succeeds on only one history from receiving credit.**
  - Evidence: [b00056-d84228b029] “A pair scores 1 only when both answers are correct, and 0 otherwise.”

## Results

- **DC-Ledger achieves 64.6% L1 paired accuracy and 37.5% L2 paired accuracy, exceeding MemGPT at L1 and Magentic-One at L2 among the reported existing methods.**
  - Context: Overall DC-Bench comparison across 800 pairs.
  - Evidence: [b00010-43037a8624] “DC-Ledger achieves 64.6% paired accuracy at L1 and 37.5% at L2, compared with 57.5% for MemGPT”; [b00010-43037a8624] “and 27.9% for Magentic-One”
- **Full history remains stronger overall than DC-Ledger, with 76.0% L1 and 41.7% L2 paired accuracy versus 64.6% and 37.5%.**
  - Context: The proposed method improves over compressed baselines but does not match the unrestricted reference.
  - Evidence: [b00079-cea5c2316f] “Full history remains higher overall (76.0% L1 and 41.7% L2).”; [b00079-cea5c2316f] “DC-Ledger reaches 64.6% at L1 and 37.5% at L2”
- **Recoverable information is frequently not converted into correct action selection: among pairs where the reader answers both L1 questions correctly, the agent makes at least one wrong action in 52.8% of full-history cases and 59.4% of DC-Ledger cases.**
  - Context: This result supports the paper’s distinction between information recovery and decision use, while also showing that the two-level scores do not isolate error causes.
  - Evidence: [b00081-a927597b5e] “Among these pairs, the agent chooses at least one wrong action in 52.8% of cases with full history and 59.4% with DC-Ledger.”; [b00081-a927597b5e] “Because L1 and L2 use different models and prompts, these outcomes do not isolate the cause of each error.”
- **DC-Ledger reaches 37.5% L2 accuracy with a median decision prompt of 5.7k tokens, while recent raw steps reach 18.9% at 6.6k tokens and 38.1% at 17.6k tokens.**
  - Context: The reported efficiency comparison concerns decision-prompt length and excludes memory-writing or searching cost.
  - Evidence: [b00087-0341f200b7] “DC-Ledger reaches 37.5% L2 accuracy with a median decision prompt of 5.7k tokens”; [b00087-0341f200b7] “Keeping recent raw steps reaches 18.9% at 6.6k tokens and needs about three times as many tokens to achieve similar accuracy (38.1% at 17.6k).”
- **On the external AppWorld comparison, DC-Ledger reaches 66% task goal completion, compared with 67% for ReSum, 68% for MemGPT, and 59% for truncated history on the 142 tasks with completed runs for all methods.**
  - Context: This is an external complete-task evaluation, but the authors explicitly do not claim that DC-Bench rankings predict task completion.
  - Evidence: [b00101-2e12c43b08] “On the 142 tasks with completed evaluation runs for all methods, DC-Ledger achieves 66% task goal completion, compared with 67% for ReSum, 68% for MemGPT, and 59% for truncated history.”; [b00101-2e12c43b08] “this does not establish that DC-Bench rankings predict task completion.”

## Experimental evaluation

### Datasets

- DC-Bench contains 800 released trajectory pairs from 420 tasks across eight domains, with 100 pairs per domain.
  - Evidence: [b00060-d887481ada] “The released evaluation set contains 800 pairs, with 100 pairs per domain”; [b00060-d887481ada] “We define 420 tasks across eight domains spanning web, desktop, mobile, and tool use”
- The domains are web, desktop, mobile, and tool use, using established observation formats such as accessibility trees, textual interface-element lists, and structured tool-call results.
  - Evidence: [b00061-e516f7599a] “We use established agent observation formats: accessibility trees for websites, textual lists of interface elements for desktop and mobile environments, and function calls with structured results for tool use”
- The external evaluation uses AppWorld test-normal and reports results on 142 tasks with complete runs for all five compared methods, plus a 71-task high-turn subset.
  - Evidence: [b00218-c80c3ebe68] “Table 9 reports results on the 142 tasks for which all five methods finished their evaluation runs.”; [b00219-cae53855d2] “On the 71 tasks with the most turns, averaged over the five methods”

### Baselines

- The comparison includes 12 history-management approaches: five rule-based retention methods, three in-context methods, and four external-memory methods.
  - Evidence: [b00072-8cfea2773e] “We compare DC-Ledger with 12 approaches to managing history: five rule-based history retention methods”; [b00072-8cfea2773e] “three in-context memory methods”; [b00072-8cfea2773e] “and four external memory methods”
- Reference baselines include full history and recent steps constrained by a 6,144-token budget.
  - Evidence: [b00072-8cfea2773e] “We also evaluate full history and the most recent steps that fit within 6,144 tokens.”
- Named baselines include Agent-S3, WebVoyager, SteP, MindAct, WebArena, ReSum, ACON, Magentic-One, BM25, dense retrieval, MemGPT, and Mem0.
  - Evidence: [b00072-8cfea2773e] “five rule-based history retention methods, following Agent-S3”; [b00072-8cfea2773e] “three in-context memory methods, ReSum”; [b00072-8cfea2773e] “four external memory methods, BM25 retrieval”

### Metrics

- L1 measures information recoverability with a fixed reader; L2 measures decision use with a fixed policy.
  - Evidence: [b00051-c40e564a26] “Information recoverability tests whether the memory produced by the method preserves decision-critical information in a form that a fixed reader can recover.”; [b00053-04d95300e2] “Decision use tests whether a fixed policy can select the correct next action using the memory produced by the method.”
- The primary aggregate metric is paired accuracy, where both trajectories in a pair must be correct.
  - Evidence: [b00056-d84228b029] “A pair scores 1 only when both answers are correct, and 0 otherwise.”
- The paper also reports per-history accuracy, one-history-only errors, same-action errors, median decision-prompt tokens, domain accuracy, change-type accuracy, and recall-distance accuracy.
  - Evidence: [b00077-0c98c072a1] “Hist.: share of individual histories answered correctly. Pair: both correct. One: pairs with exactly one correct action. Same: pairs with exactly one correct action in which the agent chose the same action for both histories.”; [b00087-0341f200b7] “These counts cover the decision prompt, excluding the cost of writing or searching memory.”

### Ablations

- The method ablation varies rewrite frequency, token thresholds, retained raw steps, and the event log on 300 pairs from Railplan, Deskflow, and RetailDesk.
  - Evidence: [b00095-cfc3c65e6b] “we evaluate variants on 300 pairs from Railplan, Deskflow, and RetailDesk”
- Adding the event log raises L1 from 51.0% to 67.7% while changing L2 from 35.0% to 36.0%.
  - Evidence: [b00097-31cd3bcdfc] “Adding the event log raises L1 accuracy from 51.0% to 67.7%, while L2 changes from 35.0% to 36.0%.”
- Removing history reduces L2 paired accuracy to 0.0% across all 800 pairs; reducing each decision to five options changes full-history accuracy from 41.7% to 41.0%.
  - Evidence: [b00099-0c06a87e3a] “Without history, L2 paired accuracy is 0.0% across all 800 pairs”; [b00099-0c06a87e3a] “Reducing each decision to five options changes full-history accuracy from 41.7% to 41.0%”
- The benchmark checks also withhold environment rules and replace realistic changes with visit-and-leave steps.
  - Evidence: [b00159-7dcc359d39] “withholding the environment rules lowers L2 accuracy”; [b00159-7dcc359d39] “Replacing the original changes with visit-and-leave steps”

### Negative results

- DC-Ledger trails Magentic-One on tool-use L2 accuracy, 27.0% versus 32.0%.
  - Evidence: [b00079-cea5c2316f] “but trails Magentic-One on tool use (27.0% versus 32.0%).”
- Recoverability does not guarantee correct action selection: full history and DC-Ledger still make at least one wrong action in 52.8% and 59.4% of pairs whose two L1 answers are correct.
  - Evidence: [b00081-a927597b5e] “the agent chooses at least one wrong action in 52.8% of cases with full history and 59.4% with DC-Ledger.”
- On AppWorld, DC-Ledger does not lead ReSum or MemGPT on the reported complete-task comparison.
  - Evidence: [b00101-2e12c43b08] “DC-Ledger achieves 66% task goal completion, compared with 67% for ReSum, 68% for MemGPT”


## Limitations

- The benchmark uses synthetic, staged environments rather than unrestricted real applications, so its controlled distinctions may not transfer to noisy interfaces and less explicit tasks.
  - Evidence: [b00106-9a73a4a551] “DC-Bench uses synthetic environments so that history differences can be controlled and correct actions computed.”; [b00106-9a73a4a551] “Matching the observation formats of established benchmarks does not reproduce their full interaction complexity.”
- The main evaluation uses supplied fixed histories rather than trajectories generated by the evaluated agent, leaving exploration, future observations, and accumulated errors unmeasured.
  - Evidence: [b00108-78f532f05f] “We evaluate decisions after supplied histories rather than trajectories generated by the evaluated agent.”
- Most writing and action-selection results use one agent model, while L1 uses one reader model; rankings and the L1–L2 gap may therefore depend on model and prompt choice.
  - Evidence: [b00110-ca39da2e21] “All memory-writing and action-selection results use one agent model.”; [b00110-ca39da2e21] “Because L1 and L2 use different models and tasks, their score difference does not directly count failures to use remembered information.”
- Histories are textual serializations rather than direct browser, operating-system, mobile, or native multi-turn tool interactions.
  - Evidence: [b00112-8978175ea2] “Methods process textual histories rather than interacting directly with browsers, operating systems, or mobile applications.”
- The AppWorld comparison excludes tasks with missing runs due to technical failures, which may affect the comparison.
  - Evidence: [b00116-82f482cc4c] “tasks with missing runs due to technical failures are excluded. These exclusions may affect the reported comparison.”
- The authors acknowledge that automated checks and reviews do not rule out every labeling or construction error.
  - Evidence: [b00114-c8a957d749] “Automated checks, independent model reviews, and author inspection reduce label and construction errors without ruling out every error.”

## Reproducibility

**Status:** partial

The paper specifies the benchmark construction, scoring, model roles, major configuration thresholds, quality-control procedure, and interfaces for adding methods. It states that the release includes reference implementations and the evaluation harness, but the supplied material does not expose or verify those artifacts. Reproduction is therefore plausible but not fully auditable from the provided evidence.

**Available artifacts**

- The released DC-Bench evaluation set with 800 pairs.
- The unified evaluation harness and reference implementations of evaluated approaches.
- Reported method configurations, environment rules, observation formats, and scoring protocol.

**Missing pieces**

- The supplied blocks do not contain executable source code, model checkpoints, prompt files, or run manifests.
- The supplied blocks do not provide variance estimates across random seeds or alternative model families.
- The full released artifact contents cannot be independently verified from the supplied document blocks alone.

## AIDB assessment

- Novelty: High. The central contribution is an explicit counterfactual pair construction that tests whether changing earlier information changes the correct action, combined with separate recovery and decision-use measurements.
- Usefulness: High for diagnosing memory systems and avoiding inflated scores from default actions. The benchmark’s paired metric and L1/L2 split expose failure modes that aggregate task success or recall-only tests can miss.
- Confidence: medium
- Recommended action: read
- Rationale: The experimental design is clearly motivated, broad across interaction modalities, and supported by controlled comparisons, ablations, quality checks, and an external task evaluation. Confidence is moderated by synthetic staged environments, fixed histories, serialized observations, single-model dependence, incomplete artifact visibility, and the lack of evidence that DC-Bench rankings predict end-to-end task completion.

## Uncertainties

- **How well do DC-Bench rankings transfer to agent-generated trajectories and real interactive environments?** — The benchmark controls histories effectively, but the main evaluation does not measure exploration, evolving observations, or error accumulation.
  - Evidence: [b00108-78f532f05f] “This makes comparisons between memory methods consistent, but does not measure how memory affects exploration, subsequent observations, or the accumulation of errors over a complete task.”
- **How stable are the rankings across action models, reader models, and prompt implementations?** — The paper uses one action/memory-writing model and one L1 reader, so model-specific behavior could affect both method rankings and the apparent separation between L1 and L2.
  - Evidence: [b00110-ca39da2e21] “Other models may preserve or use information differently, changing the method rankings.”
- **Does the proposed token-efficiency advantage remain after counting memory-writing and retrieval computation?** — The reported prompt-token comparison excludes the cost of constructing or searching memory.
  - Evidence: [b00087-0341f200b7] “These counts cover the decision prompt, excluding the cost of writing or searching memory.”

## Open questions

- Do the same methods preserve decision-critical information when observations are noisy, interfaces change, or requirements are implicit?
- Can L1 and L2 be evaluated with matched models and controlled prompts so that failure to use recovered information is isolated more directly?
- Which DC-Bench change types and recall distances best predict end-to-end task failures?
- How do memory-writing latency, token cost, retrieval cost, and accuracy trade off under a fixed deployment budget?

## Proposed AIDB experiments

- **Hypothesis:** DC-Ledger’s advantage over compressed baselines will shrink on agent-generated, interactive trajectories with noisy observations.
  - Baseline: Full history, recent-step retention, MemGPT, and DC-Ledger evaluated in the same live environments with identical action models.
  - Primary metric: Paired L2 accuracy on matched counterfactual states, plus end-to-end task goal completion.
  - Stop condition: Stop if DC-Ledger is no better than the strongest baseline on paired L2 accuracy across three independently generated trajectory sets.
- **Hypothesis:** The reported L1–L2 gap is partly caused by model and prompt mismatch rather than only policy-use failure.
  - Baseline: The paper’s fixed Qwen3.5-9B L1 reader and Qwen3.8-27B L2 policy.
  - Primary metric: Conditional action accuracy given correct recovery, measured across matched reader and policy model combinations.
  - Stop condition: Stop if the conditional accuracy gap remains within the same range across at least three reader-policy pairings.
- **Hypothesis:** Counting memory construction and retrieval costs will change the apparent efficiency ranking of DC-Ledger.
  - Baseline: Prompt-token-only comparison from the paper, including full history, recent raw steps, MemGPT, and DC-Ledger.
  - Primary metric: Accuracy per total token and latency, including memory writing, updating, retrieval, and decision prompting.
  - Stop condition: Stop if DC-Ledger remains within 5 percentage points of the best accuracy while using the lowest total-token cost among compared methods.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `codex-exec:configured-default`
- Generated: `2026-12-04T11:05:31.944223+00:00`
- Document SHA-256: `9d2812c96920e23c064cb44ee6f98d6c2512fc81835395512f39345630940e52`
- Metadata SHA-256: `47a88369e93d45f2b11491a9b81276c9aa6b6cae75f297aefb091c37df0408cc`
- Blocks: 221
- Deterministic repair attempts: 1
