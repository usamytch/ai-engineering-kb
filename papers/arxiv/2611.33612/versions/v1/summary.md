# Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory

## Executive summary

DualPM converts local successes and failures in tool-use trajectories into separate bounded procedural-memory pools, periodically consolidates them, and injects the complete pools into later task blocks. In the main paired evaluation, failure memory improved coverage most, success memory improved precision and trajectory efficiency, and their combination delivered the best overall recall and answer accuracy. External results were competitive, but comparison fairness is limited by differing update schedules and result provenance. The method is promising and unusually well instrumented, yet evidence remains concentrated in synthetic replay environments, fixed stream compositions, one principal backbone, heuristic capacities, and no polarity-source disentanglement.

## Problem

**Statement.** The paper asks how procedural memories derived from local successes and failures independently and jointly affect a tool-using agent over heterogeneous cross-session task streams, without updating the agent model or exposing evaluation ground truth to the memory workflow.

**Why it matters.** Final episode success cannot reveal whether the two memory polarities serve different functions inside multi-step trajectories. Real deployments also lack clean outcome labels and may involve implicit requests, noisy tools, incomplete environment information, and domain-diverse streams.

**Scope.** The study covers blockwise continual learning with bounded memory, local trajectory reflection, multi-stage tool discovery and execution, mixed-domain TRAJECT-Bench streams, cross-user transfer, memory lineage, a memory-scope case study, and external evaluation on EvoMemBench.

## Method

DualPM divides an ordered task stream into blocks. Every task in a block uses the same frozen memory context. Afterward, one model call reflects on each full trajectory without gold answers, and a second drafts reusable success and failure lessons. Separate maintenance calls consolidate each polarity under a capacity bound; the resulting pools are combined and injected into the next block. The method performs no task-specific retrieval.

### Key components

- A blockwise task–reflection–maintenance cycle with a cold-start block and frozen within-block memory.
- Customizable reflection over instructions, request, actions, tool responses, and final answer; task ground truth is withheld.
- Separate success and failure drafts encoding type, title, actionable content, trajectory evidence, applicability, and qualitative confidence.
- Independent bounded maintenance of the two polarities through preservation, revision, merging, splitting, creation, or removal.
- Complete active-memory injection rather than task-aware retrieval.
- Stage-aware evaluation of discovery, selection, correct usage, precision, interaction length, and final-answer correctness.
- Online prequential evaluation: each block is tested before its trajectories enter memory generation and maintenance.

### Assumptions

- A reflection model can identify useful local successes and failures without access to benchmark ground truth.
- Procedural lessons remain useful across later tasks and sometimes across domain compositions.
- A bounded list injected in full is an adequate memory interface despite potentially irrelevant items.
- Recorded gold tool responses and a generic failure message provide a meaningful approximation of tool-use environments.
- Task-index pairing supports condition comparisons even though memory changes create sequential dependence across episodes.

## Main claims

- **The two memory polarities have complementary functions: failure memory mainly expands coverage, while success memory mainly improves execution efficiency.**
  - Evidence: [b00067-e7fe800800] “Failure memory primarily broadens coverage, success memory primarily streamlines execution, and their combination integrates both benefits.”; [b00067-e7fe800800] “Failure-only memory achieved significantly higher discovery and selection recall than success-only”; [b00067-e7fe800800] “Success-only memory instead produced the highest tool usage precision and completed the tasks in fewest turns”
- **Combining both polarities integrates their complementary advantages and gives the strongest overall coverage, but does not establish a significant final-answer advantage over either single-polarity condition.**
  - Evidence: [b00068-d84d84fee6] “Combining both polarities integrated these complementary effects and achieved the best performance overall.”; [b00068-d84d84fee6] “the differences among the memory-on settings were not statistically significant (all p≥.17).”
- **Transferred procedural memory can provide some cross-domain benefit, while continued adaptation approaches performance from constructing memory on the target stream.**
  - Evidence: [b00074-e580a3ee32] “frozen procedural memory learned from different domains yielded moderate performance gains”; [b00074-e580a3ee32] “Enabling memory adaptation led to continual update of the transferred memory and yielded comparable performance to building memory from scratch.”
- **DualPM is portable across another tool environment and backbone model, although the evidence does not isolate which design element causes the gain.**
  - Evidence: [b00085-aad8799fa4] “we used DeepSeek-V3.2 (DeepSeek-AI et al., 2025) as the backbone model for both the task agent and memory workflow”; [b00086-0f02ff2836] “These results indicate that DualPM is a portable procedural memory method that works in different environments and with a different model.”

## Results

- **In the main factorial comparison, no memory scored 75.2 discovery recall, 68.0 selection recall, 66.0 usage recall, 50.5 usage precision, 6.1 turns, and 68.1 answer accuracy. Failure-only raised the three recalls to 81.0, 73.9, and 71.9 but reduced precision to 49.0 and increased turns to 6.3. Success-only reached 56.2 precision and 5.4 turns. Both-on produced the highest discovery, selection, usage, and answer scores at 81.1, 74.5, 72.4, and 73.2, with 53.7 precision and 5.5 turns.**
  - Context: This is the strongest controlled evidence: a paired 2×2 polarity design over four frozen mixed-domain streams. Recall improvements over no memory were significant, but the best answer score was not significantly different from other memory-on settings.
  - Evidence: [b00066-66e1a6cbc7] “No memory 75.2 68.0 66.0 50.5 6.1 68.1 Failure only 81.0 73.9 71.9 49.0 6.3 71.0”; [b00066-66e1a6cbc7] “Success only 78.7 72.2 70.5 56.2 5.4 72.2 Both on 81.1 74.5 72.4 53.7 5.5 73.2”; [b00067-e7fe800800] “all p≤.001”; [b00068-d84d84fee6] “all p≥.17”
- **The coverage gains carried substantial token cost. Weighted total usage was 70.4k with no memory, 153.6k for failure-only, 131.7k for success-only, and 162.3k for both-on. Thus the overall best-performing condition used more than twice the weighted tokens of no memory, while success-only was the least expensive memory condition.**
  - Context: The cost measure combines cached input, uncached input, and output tokens using stated pricing multipliers; it is an estimate rather than direct latency or monetary measurement.
  - Evidence: [b00141-71daccc67c] “No memory 2.4 19.3 7.7 70.4 0 70.4 Failure only 3.1 21.7 6.4 97.3 56.3 153.6”; [b00141-71daccc67c] “Success only 3.0 19.4 6.1 79.9 51.8 131.7 Both on 3.3 20.9 5.5 105.1 57.2 162.3”; [b00139-2b5be98114] “weighted sum=uncached input tokens+0.1×cached input tokens+6×output tokens”
- **Cross-user transfer showed limited value without adaptation and much stronger results with it. Frozen transfer scored 79.3/73.7/71.5 on discovery/selection/usage recall and 75.0 answer accuracy, versus 79.0/71.9/69.6 and 72.0 without memory. Adaptive transfer reached 82.1/75.3/73.5 and 78.5, close to own memory at 82.1/76.2/73.8 and 78.0.**
  - Context: These figures average only the two most domain-dissimilar directions. The paper characterizes this as a case study, not a broad transfer benchmark.
  - Evidence: [b00076-01a79811ba] “No memory 79.0 71.9 69.6 49.1 6.2 72.0 Own memory 82.1 76.2 73.8 50.6 5.6 78.0”; [b00076-01a79811ba] “Transferred, frozen 79.3 73.7 71.5 48.2 6.4 75.0 Transferred, adaptive 82.1 75.3 73.5 50.0 5.6 78.5”
- **On EvoMemBench-CrossEp-Tool, DualPM averaged 69.8 success, narrowly above ReasoningBank at 68.5. DualPM was higher in vehicle control (84.0 vs 82.0), travel booking (47.3 vs 42.0), and file system (67.3 vs 64.0), but lower in trading bots (80.7 vs 86.0); it exceeded no memory overall (69.8 vs 45.0).**
  - Context: DualPM is averaged over three independent runs, whereas other entries were imported from the benchmark table. Competing methods could update after every task, while DualPM used a memory-free first block and fixed within-block context.
  - Evidence: [b00084-959ebbb18e] “No memory 64.0 36.0 54.0 26.0 45.0”; [b00084-959ebbb18e] “ReasoningBank 64.0 82.0 86.0 42.0 68.5 DualPM (ours) 67.3 84.0 80.7 47.3 69.8”; [b00083-aba396f011] “DualPM results are averaged from three independent runs; other results are taken from Table 6 of EvoMemBench.”
- **The memory-scope case study suggests that discovery-only lessons are useful but weaker than unrestricted lessons. Discovery-only reached 80.3 discovery recall and 64.4 answer accuracy, compared with 66.6 and 56.7 without memory; unrestricted memory reached 82.8 and 69.4. Usage precision was 51.3 for discovery-only and 55.3 for unrestricted memory.**
  - Context: This ablation-style study uses only the U2 stream, selected because it offered the largest headroom, so it is vulnerable to selection effects and lacks reported inferential statistics.
  - Evidence: [b00146-9951fc99d7] “No memory 66.6 59.9 57.9 50.7 5.6 56.7 Discovery only 80.3 71.9 69.6 51.3 5.8 64.4”; [b00146-9951fc99d7] “Unrestricted 82.8 75.2 73.1 55.3 5.6 69.4”; [b00143-45ccc7ec8c] “we use the task sequence of U2 on which dual-polarity memory produced the largest headroom of performance gain”

## Experimental evaluation

### Datasets

- TRAJECT-Bench parallel-hard subset reorganized into four frozen mixed-domain streams. Each stream contains 200 unique tasks, two primary and three secondary domains, and ten blocks with stable domain proportions.
  - Evidence: [b00058-d142682499] “Each task sequence contains 200 unique tasks sampled from two primary domains and three secondary domains”; [b00058-d142682499] “ten 20-task blocks with a consistent domain distribution, i.e., 70% from primary domains and 30% from secondary domains.”
- EvoMemBench CrossEp-Tool, comprising ordered streams in file-system operation, vehicle control, trading bots, and travel booking.
  - Evidence: [b00081-4c274eda65] “providing multi-turn tasks in four new domains—file system operation, vehicle control, trading bots, and travel booking”; [b00082-eecba5569d] “Each domain in EvoMemBench-CrossEp-Tool comprises an ordered stream of 50 tasks.”

### Baselines

- Main polarity experiment: no memory, failure-only memory, success-only memory, and both polarities, forming a 2×2 factorial design.
  - Evidence: [b00063-3fe5693100] “We adopt a 2×2 factorial design involving four memory conditions: no memory, failure memory only, success memory only, and both on.”
- Transfer study: no memory, target-user memory from scratch, frozen transferred memory, and adaptively updated transferred memory.
  - Evidence: [b00074-e580a3ee32] “we compare four settings: (1) no memory; (2) standard DualPM memory from scratch”; [b00074-e580a3ee32] “the other user’s final dual-polarity memory applied to all target tasks but kept frozen”
- External baselines include no memory; general long-term methods Mem0, A-MEM, MemOS, and MemoryOS; and procedural methods AWM, SkillWeaver, AgentKB, ACE, and ReasoningBank.
  - Evidence: [b00084-959ebbb18e] “General long-term memory Mem0 76.0 58.0 48.0 30.0 53.0 A-MEM 68.0 62.0 70.0 26.0 56.5”; [b00084-959ebbb18e] “Procedural long-term memory AWM 64.0 56.0 74.0 24.0 54.5 SkillWeaver 66.0 48.0 44.0 28.0 46.5”

### Metrics

- Discovery recall, selection recall, usage recall, and usage precision quantify successive tool-use stages.
  - Evidence: [b00045-c7564c21e3] “Discovery recall: The proportion of ground-truth tool APIs discovered through tool_search.”; [b00049-5a74463502] “Usage recall: The proportion of ground-truth tool calls matched by tool calls invoked by the agent.”; [b00051-81591c7228] “Usage precision: The proportion of the agent’s task-relevant tool calls that match ground-truth calls.”
- Total turns measures trajectory efficiency; final-answer accuracy is binary and LLM-judged against a reference, with partial answers counted as incorrect.
  - Evidence: [b00053-e074ee84f1] “Total turns: The number of agent interaction turns until it produces the final answer.”; [b00055-dfa2580a66] “Only answers successfully addressing all subtasks in the user requests would be considered correct; partially correct answers are considered incorrect.”
- Pairwise inference uses exact sign tests for numeric outcomes and exact McNemar tests for binary final-answer accuracy.
  - Evidence: [b00130-0585bc01d1] “Two-sided exact sign tests excluding ties are used for numeric outcomes”; [b00130-0585bc01d1] “two-sided exact McNemar tests are used for the binary final answer accuracy.”

### Ablations

- Polarity ablation independently enables success and failure memory in a factorial design.
  - Evidence: [b00063-3fe5693100] “The main experiment examines the independent and joint effects of success- and failure-derived procedural memory.”
- Memory-scope case study compares no memory, discovery-only drafting, and unrestricted drafting on U2.
  - Evidence: [b00143-45ccc7ec8c] “compare the following settings: (1) U2 without memory; (2) U2 with standard, unrestricted dual-polarity memory”; [b00143-45ccc7ec8c] “the scope of memory drafting is restricted to tool discovery”

### Negative results

- The combined condition had the highest final-answer accuracy, but did not significantly outperform either single-polarity memory condition on that endpoint.
  - Evidence: [b00068-d84d84fee6] “the differences among the memory-on settings were not statistically significant (all p≥.17).”
- Failure-only memory worsened usage precision and interaction length relative to no memory in the aggregate table.
  - Evidence: [b00066-66e1a6cbc7] “No memory 75.2 68.0 66.0 50.5 6.1 68.1 Failure only 81.0 73.9 71.9 49.0 6.3 71.0”
- Frozen transferred memory slightly reduced usage precision and increased turns versus no memory, despite recall and answer gains.
  - Evidence: [b00076-01a79811ba] “No memory 79.0 71.9 69.6 49.1 6.2 72.0”; [b00076-01a79811ba] “Transferred, frozen 79.3 73.7 71.5 48.2 6.4 75.0”
- DualPM did not beat ReasoningBank in the trading-bots domain.
  - Evidence: [b00084-959ebbb18e] “ReasoningBank 64.0 82.0 86.0 42.0 68.5 DualPM (ours) 67.3 84.0 80.7 47.3 69.8”


## Limitations

- TRAJECT-Bench recognizes only one gold trajectory and can penalize valid alternative tool-use strategies, threatening construct validity for recall and precision.
  - Evidence: [b00094-59f0f10b54] “TRAJECT-Bench provides only one as the ground truth, penalizing valid alternative strategies.”
- The mixed-domain streams preserve a fixed composition across blocks, so the principal experiment does not test realistic temporal distribution shifts.
  - Evidence: [b00094-59f0f10b54] “our TRAJECT-Bench task sequences maintain a consistent domain composition across blocks”; [b00094-59f0f10b54] “real-world task streams may undergo temporal distribution shifts.”
- The design couples source-trajectory polarity with guidance polarity, preventing causal attribution to the source experience versus the wording or type of generated lesson.
  - Evidence: [b00094-59f0f10b54] “the polarity of a source trajectory and the procedural guidance derived from it are coupled in our design”
- Block size, draft limit, pool size, and evidence limit were fixed heuristically rather than systematically varied.
  - Evidence: [b00064-e602ca1734] “We heuristically set memory capacity parameters to d=2, m=10, and e=3”; [b00094-59f0f10b54] “we fixed DualPM’s design parameters in the experiments and did not systematically study their effects.”
- Injecting entire memory pools can introduce irrelevant guidance, and retrieval or lazy loading was discussed but not evaluated.
  - Evidence: [b00092-a603818b9a] “some memories may be inapplicable for a newly encountered task and therefore carry uncertain utility.”
- The main experiment uses the same backbone for task execution and memory generation, limiting separation of agent capability from memory-workflow capability.
  - Evidence: [b00063-3fe5693100] “We use GPT-5.5 as the backbone model for both the task agent and the DualPM memory workflow”
- The external leaderboard comparison mixes newly averaged DualPM runs with results copied from another table, and competing methods have different memory-update opportunities.
  - Evidence: [b00083-aba396f011] “DualPM results are averaged from three independent runs; other results are taken from Table 6 of EvoMemBench.”; [b00086-0f02ff2836] “other memory methods could update memory after each task”

## Reproducibility

**Status:** partial

The description is detailed enough to understand and approximately reimplement DualPM, but not enough to reproduce exact runs or audit sequential memory evolution. Reproducibility is therefore partial rather than strong.

**Available artifacts**

- The supplied document includes the workflow, memory schema, task-agent environment, metric definitions, model/API settings, capacity values, statistical tests, and prompt-template appendices.
- TRAJECT-Bench task sequences are described as frozen, and EvoMemBench prompts are described as frozen before evaluation.
- The external evaluation reports reuse of the official agent loop, tool environment, task order, and result checker.

**Missing pieces**

- No code repository, executable implementation, frozen task-sequence files, random seeds, raw trajectories, generated memory pools, per-task outcomes, or dependency versions are identified in the supplied blocks.
- The supplied blocks do not expose complete prompt text despite describing prompt appendices, so exact reconstruction from this input is impossible.
- The main polarity conditions do not report independent-run replication; external competitors were not rerun under one unified experimental procedure.
- No confidence intervals or effect sizes are reported alongside the hypothesis tests in the supplied results.

## AIDB assessment

- Novelty: The key novelty is not merely learning from both outcomes, which prior methods already do, but explicitly separating local success and failure memories, maintaining bounded polarity-specific pools, and measuring their distinct effects across intermediate stages of tool use.
- Usefulness: High for teams designing persistent tool agents: the polarity comparison, bounded maintenance scheme, and stage-aware metrics yield actionable design guidance. Practical adoption should account for the large token overhead and test retrieval, shift robustness, and human-valid alternative trajectories.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled polarity experiment supports the headline functional distinction, and the external benchmark adds encouraging portability evidence. Confidence stops short of high because the main setting is synthetic replay, capacities are untuned, causal factors are coupled, cross-domain analysis is narrow, and external comparisons are not fully harmonized. This merits careful reading and replication before adoption.

## Uncertainties

- **It is unclear whether gains come from memory polarity itself, from different quantities or styles of generated text, or from increased inference-time computation and context.** — Without token- and content-matched controls, the causal interpretation “failure broadens, success sharpens” may partly reflect prompt length, lesson specificity, or compute allocation.
  - Evidence: [b00094-59f0f10b54] “we did not isolate their respective contributions.”; [b00141-71daccc67c] “Failure only 3.1 21.7 6.4 97.3 56.3 153.6 Success only 3.0 19.4 6.1 79.9 51.8 131.7”
- **The robustness of the main findings across random runs and alternative task orders is unresolved.** — Online memory creates path dependence; one frozen order per user can confound method quality with the particular sequence of evidence entering maintenance.
  - Evidence: [b00058-d142682499] “Task sequences are frozen for the experiments.”; [b00085-aad8799fa4] “we report average results of DualPM from three independent runs for each task domain.”
- **External benchmark comparability is incomplete because DualPM and prior methods do not share identical update schedules or reported-run provenance.** — The small overall margin over the strongest baseline cannot be cleanly assigned to method quality under heterogeneous evaluation opportunities.
  - Evidence: [b00083-aba396f011] “other results are taken from Table 6 of EvoMemBench.”; [b00086-0f02ff2836] “other memory methods could update memory after each task”
- **The behavior of full-pool injection under larger capacities or longer, shifting streams is unknown.** — Irrelevant or contradictory memories may accumulate, increasing cost and interference beyond the evaluated horizon.
  - Evidence: [b00092-a603818b9a] “This work also applies memories in their entirety by injecting the complete memory pools as memory context.”; [b00092-a603818b9a] “some memories may be inapplicable for a newly encountered task”

## Open questions

- Does the polarity effect survive when lesson count, token budget, drafting temperature, and context length are matched across conditions?
- How does DualPM behave under abrupt and recurring domain shifts, adversarial failures, contradictory evidence, or changing tool schemas?
- Would task-aware retrieval or agent-controlled lazy loading preserve coverage while reducing the observed token overhead?
- How sensitive are results to block size, pool capacity, evidence limit, reflection frequency, and maintenance model quality?
- Do human judges still observe the same gains when valid alternative trajectories are accepted and final answers are scored beyond a single binary reference?
- Can success-derived failure lessons and failure-derived success lessons be crossed experimentally to disentangle trajectory source from guidance polarity?

## Proposed AIDB experiments

- **Hypothesis:** The distinct coverage and efficiency effects persist after equalizing memory length, lesson count, and total inference budget, indicating that polarity rather than extra text or compute drives the difference.
  - Baseline: Re-run no-memory, failure-only, success-only, both-on, and polarity-shuffled controls with identical memory-token budgets and matched lesson counts across multiple task-order seeds.
  - Primary metric: Paired difference in discovery recall for failure versus success memory and paired difference in usage precision and total turns for success versus failure memory, with confidence intervals across seeds.
  - Stop condition: Reject the polarity-specific hypothesis if the pre-registered directional contrasts fail to replicate across a majority of task-order seeds or their confidence intervals include no practically meaningful effect.
- **Hypothesis:** Task-aware lazy loading retains DualPM’s answer accuracy and usage recall while materially reducing weighted token usage.
  - Baseline: Full-pool DualPM with the reported fixed block schedule and capacities.
  - Primary metric: Weighted token usage subject to non-inferiority bounds on usage recall and final-answer accuracy.
  - Stop condition: Stop pursuing lazy loading if it fails the pre-registered non-inferiority bounds or reduces weighted token usage by less than the pre-registered operational threshold.
- **Hypothesis:** Adaptive dual-polarity maintenance is more robust than frozen memory and memory-from-scratch under abrupt and recurring domain shifts.
  - Baseline: No memory, frozen transferred memory, memory from scratch, and adaptive transferred memory on randomized streams with controlled shift points.
  - Primary metric: Post-shift recovery area under the curve for usage recall, with answer accuracy and weighted token usage as secondary metrics.
  - Stop condition: Reject the robustness claim if adaptive transfer does not improve recovery over both frozen transfer and from-scratch memory across repeated shift schedules.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-11-28T17:45:18.713747+00:00`
- Document SHA-256: `bccad1c47c834827caafadd67e29b5505450a87642fb06d5c01c5d36b5dca86d`
- Metadata SHA-256: `382ad8825ab52ba111ce968244f93316df5edcca7dad73cef3f1a372fe80b15b`
- Blocks: 146
- Deterministic repair attempts: 0
