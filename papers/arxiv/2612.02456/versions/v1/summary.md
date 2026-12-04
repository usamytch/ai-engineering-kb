# Knowing Where Is Not Enough: Evaluating Multimodal Evidence Acquisition in Search Agents

## Executive summary

The paper introduces InSite-Bench, a within-site benchmark designed to separate source discovery from evidence acquisition. It contains 802 tasks across 145 websites and evaluates models, tools, and harnesses using exact match, LLM-judged accuracy, cost, and runtime. The central finding is that reaching the correct resource does not ensure sufficient observation: agents often select the wrong evidence, preserve constraints poorly, lose data associations, or stop with incomplete coverage. Tool access materially changes outcomes, while harness rankings are model-dependent. The benchmark is useful for diagnosing acquisition behavior, but trajectory analyses are illustrative rather than prevalence estimates, live websites and execution conditions vary, and the evaluation code is not yet available.

## Problem

**Statement.** End-to-end search-agent evaluations combine source discovery with evidence acquisition, making it difficult to identify failures that occur after an agent has already found a relevant source. InSite-Bench instead starts from a URL and restricts permitted evidence sources so that within-site acquisition can be studied directly.

**Why it matters.** The paper argues that a known source may still require navigation, media inspection, temporal seeking, spatial manipulation, or source-asset analysis. Therefore, answer quality alone can obscure whether an agent obtained sufficient evidence, selected the correct view, preserved task constraints, and verified unresolved assumptions.

**Scope.** The study evaluates multimodal and interactive evidence acquisition within designated websites. It covers documents, data interfaces, audiovisual media, 3D assets, charts, maps, games, and information services. The supplied paper does not claim that every task requires visual or audio input.

## Method

The authors construct tasks from evidence probes that are not immediately answerable by parsing initial webpage text. Each task contains a question, starting URL, permitted source boundary, and held-out reference answer. Tasks undergo progressive agent-assisted verification, expert verification, and independent review. Evaluation runs begin from the question and entry point without construction-time hints, and selected trajectories are inspected for acquisition failures.

### Key components

- Task formulation as (q,u0,𝒮), where q is the question, u0 is the starting URL, and 𝒮 is the permitted evidence set.
- Evidence-probe construction emphasizing deeper pages, media seeking, interactive views, and source assets.
- Independent review of question sufficiency, evidence accessibility, answer unambiguity, scoring requirements, and content stability.
- Model, tool, skill, and harness comparisons using full-benchmark and proportional website-sampled subset evaluations.
- Trajectory analysis separating behavioral errors from access and scoring failures, while explicitly avoiding prevalence estimation.

### Assumptions

- The designated source boundary is an appropriate operational setting for studying acquisition within a site.
- The held-out reference answers and independent review provide a usable correctness target.
- Selected trajectories can illustrate possible mechanisms, but the paper does not treat them as estimates of mechanism frequency.
- Answer correctness, acquisition behavior, cost, and runtime are related but distinct evaluation dimensions.

## Main claims

- **InSite-Bench is designed to measure evidence acquisition after source discovery rather than only end-to-end web search.**
  - Evidence: [b00009-dcf2f0af5e] “We therefore study multimodal evidence acquisition within a specified website, given a starting URL, and compare task performance across models, tools, and harnesses.”; [b00027-74cb47a21d] “Starting from u0, the agent must acquire evidence from 𝒮 to answer q.”
- **The benchmark construction emphasizes evidence that requires interaction and excludes candidates answerable by directly parsing initial webpage text.**
  - Evidence: [b00035-fb918f5bcc] “We prioritize information exposed through actions such as navigating to deeper pages, seeking within media, or changing an interactive view, while avoiding facts immediately visible on the initial webpage.”; [b00035-fb918f5bcc] “Candidates answerable by directly parsing webpage text are excluded.”
- **The paper identifies acquisition failures that can occur even when the agent accesses a relevant resource.**
  - Evidence: [b00010-4a7a6c48db] “Our analysis reveals a gap between accessing relevant content and acquiring sufficient evidence: agents can retrieve the right resource yet fail to inspect the views or moments needed to answer the question.”; [b00078-2e23882d72] “Agents inspect the wrong chart, image, or clip, so even accurate reading produces an answer about the wrong target.”
- **Tool and harness configuration materially affects performance, and the best harness is model-dependent.**
  - Evidence: [b00067-f90020f657] “The best-performing harness differs across models (Table 4).”; [b00067-f90020f657] “Thus, a comparison under one harness need not generalize to another.”
- **The trajectory analysis is diagnostic and illustrative, not a prevalence or causal-effect analysis.**
  - Evidence: [b00076-d66727df3b] “We distinguish behavioral errors from access and scoring failures without estimating pattern prevalence.”; [b00183-9d782d5dc7] “These cases illustrate possible mechanisms. They do not measure how often the mechanisms occur or isolate their causal effects.”

## Results

- **On the main benchmark, DS-V4.1-Flash with Claude Code has the highest overall exact match and LLM-judged accuracy among the listed configurations. Its overall exact match is 76.43% and its judged accuracy is 87.53%.**
  - Context: This is the paper’s main full-benchmark comparison.
  - Evidence: [b00041-456521d1c7] “DS-V4.1-Flash [6] 2026-10-17 82.45 75.00 77.97 72.37 76.43 87.53 82.10 8.03 65.86”; [b00053-b79f8786bd] “Table 1 shows that DS-V4.1-Flash (DeepSeek-V4.1-Flash) with Claude Code achieves the highest overall EM and LLM-judged accuracy.”
- **The exact-match advantage over GPT-6.1-Sol is much larger than the judged-accuracy advantage: the paper reports a gap of 5.36 points under exact match and 1.12 points under LLM-judged accuracy.**
  - Context: The result shows that the apparent model gap depends strongly on the scoring criterion.
  - Evidence: [b00053-b79f8786bd] “The overall gap between DS-V4.1-Flash and GPT-6.1-Sol narrows from 5.36 points under EM to 1.12 points under LLM-judged accuracy, showing that the magnitude of their performance difference depends on the scoring criterion.”
- **Tool availability produces a large performance spread on the fixed benchmark subset. Without tools, EM is 21.00% and judged accuracy is 26.50%; the combined Bash, Web Fetch, and browser-use setting reaches 76.00% EM and 87.75% judged accuracy.**
  - Context: The ablation holds the model fixed to DS-V4.1-Flash and compares tool configurations.
  - Evidence: [b00058-52352c2f17] “All rows use DS-V4.1-Flash. Tool-enabled runs use Claude Code.”; [b00059-f56bd6292e] “– 21.00 26.50 3.86 (1.93) B 73.50 84.00 40.20 (20.10) WF 44.50 50.00 172.95 (86.48) BU 69.25 87.50 43.52 (21.76) B+WF+BU 76.00 87.75 40.93 (20.46)”
- **The independent multimodal skill improves DS-V4.1-Flash on the fixed subset from 76.00% to 77.50% EM and from 87.75% to 89.00% judged accuracy, while reported total cost falls from $40.93 to $39.98.**
  - Context: The paper attributes the improvement to an auxiliary skill that converts selected image and audio observations into textual evidence, but the executions occurred on different dates, so the task-level comparison has a confounding temporal factor.
  - Evidence: [b00062-ccb93a313b] “DS-V4.1-Flash × 76.00 87.75 40.93 ✓ 77.50 89.00 33.28 + 6.70”; [b00063-0cdc7d89c9] “For DS-V4.1-Flash, enabling the skill increases EM by 1.50 points and LLM-judged accuracy by 1.25 points on InSite-Bench-400, while total cost falls from $40.93 to $39.98.”; [b00181-52cc70e67a] “The executions took place on different dates, so the differences cannot be attributed solely to the skill.”
- **Harness rankings vary by model. For DS-V4.1-Flash, Claude Code is highest at 76.00% EM and 87.75% judged accuracy; for GPT-6.1-Sol, Codex is highest at 71.25% EM and 85.75% judged accuracy; for GLM-5.3-FlashX, OpenCode is highest at 70.75% EM and 82.25% judged accuracy.**
  - Context: These are fixed-subset harness comparisons, and the paper cautions that rankings under one harness need not generalize.
  - Evidence: [b00066-92113fe642] “DS-V4.1-Flash: Pi 72.75 83.75 32.60 599.79 Codex 73.75 84.25 34.47 365.43 OpenCode 74.00 84.50 32.62 505.61 Claude Code 76.00 87.75 40.93 503.60”; [b00066-92113fe642] “GLM-5.3-FlashX: Pi 63.00 73.50 103.89 853.78 Codex 62.00 71.75 77.82 352.05 OpenCode 70.75 82.25 94.79 623.60 Claude Code 69.25 81.25 92.49 800.74”; [b00066-92113fe642] “GPT-6.1-Sol: Pi 64.50 78.00 128.75 244.62 Codex 71.25 85.75 173.21 371.81 OpenCode 59.00 73.00 89.60 181.15 Claude Code 62.00 76.50 49.56 113.19”
- **Repeated-run aggregate scores are relatively stable in the reported settings: all reported standard deviations for EM and judged accuracy are below one percentage point, with five runs per model and benchmark. However, the paper reports that similar aggregates can conceal different task-level outcomes.**
  - Context: The stability evidence supports reproducibility of aggregate scores more than stability of individual task behavior or resource use.
  - Evidence: [b00176-9f87f10500] “In Table S6, all reported standard deviations for EM and LLM-judged accuracy are below one percentage point.”; [b00177-123bb2c8be] “DS-V4.1-Flash and GPT-6.1-Sol each use five runs on each benchmark.”; [b00180-6ec49d1613] “On InSite-Bench, DS-V4.1-Flash with Claude Code and GPT-6.1-Sol with Codex differ on 91 semantic outcomes, although their totals differ by only nine successes.”

## Experimental evaluation

### Datasets

- InSite-Bench: the full benchmark of 802 tasks across 145 normalized site identifiers and 597 distinct starting URLs, organized into four content groups and 25 subcategories.
  - Evidence: [b00043-eb6b1eb7c0] “InSite-Bench comprises 802 tasks across 145 normalized site identifiers and 597 distinct starting URLs.”; [b00043-eb6b1eb7c0] “The proposed benchmark presents 25 subcategories spanning document and data interfaces, audiovisual media, spatial resources, and information services.”
- InSite-Bench-400: a fixed 400-task subset sampled proportionally by website, covering 124 of the 145 sites.
  - Evidence: [b00050-c2b255602b] “Tool, skill, and harness comparisons use InSite-Bench-400, a fixed 400-task subset of InSite-Bench sampled proportionally by website with randomized rounding of site quotas and uniform sampling without replacement within sites. It covers 124 of the 145 sites.”

### Baselines

- Single-turn question answering without tools, using the prompt and existing model knowledge.
  - Evidence: [b00060-d5ce7cb059] “We first run single-turn question answering without tools to assess what the model can answer from the prompt and parametric knowledge alone.”
- Closed-book full-benchmark evaluation for DeepSeek-V4.1-Flash and GPT-6.1-Sol.
  - Evidence: [b00167-ae90a2f940] “Both models answer from the task prompt and their existing knowledge, without web access or tools.”

### Metrics

- Exact Match (EM), defined as normalized exact agreement with an accepted reference.
  - Evidence: [b00051-01fc2bfb1f] “Exact Match (EM), the percentage of all tasks whose normalized answers exactly match an accepted reference”
- LLM-judged accuracy for semantically correct answers, using GPT-5.6-Terra with high reasoning effort for valid non-exact answers.
  - Evidence: [b00051-01fc2bfb1f] “valid non-exact answers are assessed by GPT-5.6-Terra with high reasoning effort.”
- Total inference cost, mean agent-execution time, and average model-issued tool calls.
  - Evidence: [b00051-01fc2bfb1f] “Second, we report total recorded inference cost in USD.”; [b00051-01fc2bfb1f] “Third, we record the mean agent-execution time, excluding environment setup and judging. Average tool calls count model-issued requests per task.”

### Ablations

- Tool and skill ablation comparing no tools, Bash, Web Fetch, browser-use, and the combined configuration.
  - Evidence: [b00058-52352c2f17] “Tool/skill ablation on InSite-Bench-400.”
- Independent multimodal-skill ablation with the skill enabled or disabled.
  - Evidence: [b00061-860b2ade01] “Independent multimodal skill ablation on our InSite-Bench-400.”
- Harness comparison across Pi, Codex, OpenCode, and Claude Code.
  - Evidence: [b00065-6820aef400] “Agent harness comparison on InSite-Bench-400.”
- LLM-judge ablation across several judge models and reasoning settings.
  - Evidence: [b00070-966beda74a] “LLM judge ablation. We use different judge models and reasoning settings to score the fixed answers”
- Repeated-run stability analysis.
  - Evidence: [b00177-123bb2c8be] “DS-V4.1-Flash and GPT-6.1-Sol each use five runs on each benchmark.”

### Negative results

- Web Fetch alone performs substantially worse than the combined tool setting in the reported tool ablation: 44.50% EM and 50.00% judged accuracy versus 76.00% EM and 87.75% judged accuracy.
  - Evidence: [b00059-f56bd6292e] “WF 44.50 50.00 172.95 (86.48) BU 69.25 87.50 43.52 (21.76) B+WF+BU 76.00 87.75 40.93 (20.46)”
- The no-tool baseline cannot solve most tasks from the prompt and existing knowledge alone; both evaluated models have judged accuracy below 30%.
  - Evidence: [b00170-6ef70b9d57] “Both models achieve LLM-judged accuracy below 30%, indicating that the models cannot solve most tasks from the prompt and existing knowledge alone.”
- The multimodal skill does not improve every category: Docs loses two correct answers under both EM and judged accuracy in the reported GLM-5.3 comparison.
  - Evidence: [b00172-1b450e360f] “Other categories change less, and Docs loses two correct answers under both metrics.”


## Limitations

- The benchmark prioritizes relatively stable, login-free websites, which limits ecological coverage and does not eliminate temporal drift in repeated evaluations.
  - Evidence: [b00034-2ce0ae1a01] “We selected sites with content accessible without login and infrequent human-verification challenges, prioritizing relatively stable content to limit changes in reference answers.”; [b00084-e7dc6aee01] “Changes in site content or availability can affect repeated evaluations”
- Harness attribution is confounded by API differences, reasoning-effort settings, and execution dates.
  - Evidence: [b00084-e7dc6aee01] “Differences in APIs, requested reasoning effort, and execution dates limit attribution to the harness alone”
- Category-level scores aggregate tasks requiring different modalities, so a category score may combine heterogeneous acquisition demands.
  - Evidence: [b00084-e7dc6aee01] “Tasks within a source category may require different modalities.”
- Trajectory cases do not estimate how frequently failure mechanisms occur or establish their causal effects.
  - Evidence: [b00183-9d782d5dc7] “They do not measure how often the mechanisms occur or isolate their causal effects.”
- The multimodal-skill comparison is not fully attributable to the skill because the executions occurred on different dates and live websites may have changed.
  - Evidence: [b00181-52cc70e67a] “Execution variability and changes to live websites may also contribute.”
- The benchmark may approach saturation as models improve, reducing the informativeness of aggregate scores on the fixed task set.
  - Evidence: [b00044-5e36a68ec0] “As models improve, performance on fixed task sets may approach saturation, making aggregate scores less informative.”

## Reproducibility

**Status:** partial

Reproduction of the high-level protocol appears feasible from the described procedures, but exact reruns remain dependent on unavailable code, task artifacts, provider APIs, execution environments, and live-site state.

**Available artifacts**

- The benchmark dataset URL is supplied in the metadata.
- The paper specifies task construction, subset sampling, execution limits, tool configurations, scoring normalization, judge prompt, and repeated-run protocol.
- Supporting answer screenshots were retained for all benchmark tasks.

**Missing pieces**

- The abstract states that evaluation code will be open-sourced soon, so code availability is not established by the supplied material.
- The supplied blocks do not provide the complete task records, trajectory logs, environment images, API request records, or exact model-provider configurations needed for independent reruns.
- The supplied material does not establish that the live websites remain unchanged.

## AIDB assessment

- Novelty: High. The paper’s distinctive contribution is to define a within-site acquisition setting that begins from a known entry URL and focuses analysis on how agents obtain usable multimodal evidence rather than treating search and fetch as one undifferentiated outcome.
- Usefulness: High for evaluation research and agent-system diagnosis. The tool, skill, harness, judge, stability, and trajectory analyses expose failure modes that aggregate answer accuracy alone cannot identify. Usefulness is lower for estimating real-world failure prevalence because trajectory inspection is selected and non-prevalence-based.
- Confidence: medium
- Recommended action: adopt
- Rationale: The benchmark has a clear operational decomposition, broad task coverage, controlled subset comparisons, explicit scoring details, and concrete diagnostic failure categories. Confidence is medium because live-web conditions, execution dates, provider differences, selected trajectory analysis, and unavailable evaluation code limit causal and reproducibility claims.

## Uncertainties

- **The frequency of each trajectory failure pattern in the full evaluation population is unresolved.** — The paper explicitly analyzes selected trajectories without estimating prevalence, so the diagnostic taxonomy should not be interpreted as a distribution of failure causes.
  - Evidence: [b00076-d66727df3b] “without estimating pattern prevalence.”
- **The causal contribution of the multimodal skill is unresolved.** — The skill comparison reports gains, but different execution dates and live-site changes prevent isolating the skill effect.
  - Evidence: [b00181-52cc70e67a] “the differences cannot be attributed solely to the skill.”
- **The extent to which benchmark success reflects memorization or training-data overlap is unresolved.** — The closed-book baseline has nonzero accuracy, and the paper says those results cannot rule out overlap.
  - Evidence: [b00060-d5ce7cb059] “These routes allow correct answers without fetching. Neither success nor failure in this baseline establishes whether an individual task appeared in training.”; [b00170-6ef70b9d57] “the results cannot rule out training-data overlap.”
- **Whether the reported judge stability generalizes beyond the tested saved answers and judge configurations is unresolved.** — The judge ablation demonstrates stability in the supplied comparisons, but it does not validate all possible semantic disagreements or future judges.
  - Evidence: [b00072-9d1e88050e] “LLM-judged accuracy thus remains stable across the tested judges.”

## Open questions

- Can acquisition-failure prevalence be estimated from a systematically sampled trajectory corpus rather than selected cases?
- Which interventions improve evidence coverage without increasing cost or merely encouraging longer trajectories?
- How do benchmark results change when the same task is evaluated across controlled snapshots of websites and matched execution dates?
- Can source, field, temporal, and spatial associations be represented explicitly and validated automatically during execution?
- Does performance on InSite-Bench predict success on open-web search tasks where source discovery is also required?

## Proposed AIDB experiments

- **Hypothesis:** An explicit evidence-coverage checklist that records target source, required fields, temporal scope, and unobserved regions will reduce incomplete-coverage and wrong-evidence errors without requiring longer average execution.
  - Baseline: The paper’s standard Bash + Web Fetch + browser-use configuration with DS-V4.1-Flash and Claude Code on the same benchmark.
  - Primary metric: Exact Match, supplemented by independently labeled rates of wrong-evidence selection and incomplete coverage on a preregistered trajectory sample.
  - Stop condition: Stop if the intervention fails to improve exact match or does not reduce either targeted failure rate after the planned evaluation, or if mean cost increases beyond a preregistered tolerance.
- **Hypothesis:** A matched-date, paired execution design will show that the multimodal skill improves acquisition outcomes beyond website drift and run variability.
  - Baseline: DS-V4.1-Flash with Claude Code on InSite-Bench-400 without the multimodal skill, paired with the same tasks, prompts, model, tools, and execution date when the skill is enabled.
  - Primary metric: Paired task-level difference in EM and LLM-judged accuracy, with total cost as a secondary metric.
  - Stop condition: Stop if the confidence interval for the paired EM difference includes zero and no secondary metric shows a preregistered practical improvement.
- **Hypothesis:** Harness robustness, measured across multiple harnesses rather than by the best single configuration, is a better predictor of acquisition quality than peak performance.
  - Baseline: Per-model best-harness selection reported in the paper, compared with a fixed-harness evaluation and a robustness score computed across Pi, Codex, OpenCode, and Claude Code.
  - Primary metric: Mean EM across harnesses and worst-harness EM, reported alongside the spread between best and worst harness.
  - Stop condition: Stop if robustness rankings are not reproducible across repeated runs or if worst-harness performance provides no additional discrimination beyond best-harness EM.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-04T11:27:35.995433+00:00`
- Document SHA-256: `a8dc8406a11deb507ab1c69d396437b268fb98dae4a8d2f037b22160ed417f2c`
- Metadata SHA-256: `62f5e684fca4c25e61aa56d216a621e01c9d12cf13983e8559cf866f8ec46fe8`
- Blocks: 204
- Deterministic repair attempts: 0
