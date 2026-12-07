# Weekly discovery — 2026-W50

> Это очередь решений, а не склад статей. Полные HTML/PDF/TeX скачиваются только для `[n]` и `[r]`.
>
> `[d]` drop · `[w]` watch · `[n]` deep note · `[r]` deep review · `[x]` обработано.

Сгенерировано: 2026-12-07T19:51:22+00:00

Период по дате обновления или публикации (UTC): 2026-11-29T19:51:22.933836+00:00 → 2026-12-07T19:51:22.933836+00:00.
Покрытие: обход завершён в границах источников, указанных в manifest.json. Кандидатов после дедупликации: 213; повторов: 1179.

## Кандидаты

- [ ] **[OpenAI Agents SDK v1.0.0-alpha.5](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5)**
  <!-- aidb:id=url:bbbe8319271c751136d0 -->
  - Feed: OpenAI Agents SDK releases
  - Published: 2026-12-07
  - Topics: agents, sdk
  - Authors: markstuart-oai
  - Abstract: # OpenAI Agents SDK v1.0.0-alpha.5 Sandbox commands and command hooks can now read variables such as `DOCKER_HOST` from the executor. Set `inherit_env="all"` on `Sandbox` when you create or restore a session. The default, `"core"`, still limits which variables commands inherit. Use `"all"` only if commands the model runs may read the executor's tool credentials. The SDK excludes reserved SDK and runtime variables. Stdio MCP servers use separate environment settings. ## Highlights - Pass a Pydantic model as `output_type` to validate the answer and read the typed value from `result.final_output`. Use `result.output_text` for the original text. - Hand off a conversation to a named agent or reg…
- [ ] **[langgraph-cli==0.5.0](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.0)**
  <!-- aidb:id=url:bc74c95d74d2bc90312d -->
  - Feed: LangGraph releases
  - Published: 2026-12-07
  - Topics: agents, runtime
  - Authors: github-actions[bot]
  - Abstract: Changes since cli==0.4.45 * release(cli): 0.5.0 (#10027) * chore(deps): bump the minor-and-patch group across 1 directory with 9 updates (#9988) * chore(deps): bump filelock from 4.3.0 to 4.3.3 in /libs/cli (#10042) * chore(deps): bump minimatch from 11.0.8 to 11.0.10 in /libs/cli/js-monorepo-example (#10041) * chore(deps): bump filelock from 4.2.9 to 4.3.0 in /libs/cli (#10028) * fix(cli): avoid Hadolint warnings for local Python packages (#10006) * chore(deps): bump the minor-and-patch group across 1 directory with 9 updates (#9958) * chore(deps): bump the minor-and-patch group in /libs/cli/js-examples with 9 updates (#9957) * chore(deps): bump cross-spawn from 7.0.6 to 7.1.2 in /libs/cli…
- [ ] **[Harness Adapters for All, Now!](https://huggingface.co/blog/harness-adapters-for-all)**
  <!-- aidb:id=url:d46886757902f8d67810 -->
  - Feed: Hugging Face and community engineering
  - Published: 2026-12-07
  - Topics: engineering, research
- [ ] **[Joint statement from OpenAI and Anthropic on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography)**
  <!-- aidb:id=url:4f74d0be62886077cb1d -->
  - Feed: OpenAI research and engineering
  - Published: 2026-12-05
  - Topics: research, engineering
  - Categories: Security
  - Abstract: OpenAI and Anthropic report weaknesses in some cryptography used online and support faster adoption of NIST’s post-quantum standards, which are unaffected.
- [ ] **[PIVOT: A Unified Agentic Framework for Streaming Long-Video Understanding](https://arxiv.org/abs/2612.07981v1)**
  <!-- aidb:id=arxiv:2612.07981v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Qiushi Lyu, Qianlan Yang, Ziqi Pang, Dongxu Li, Wentao Wu, Aleksei Timofeev, Zhe Gan, Yu-Xiong Wang, Liang-Yan Gui
  - Categories: cs.CV
  - Abstract: Streaming long-video understanding is a realistic setting for always-on video assistants, where visual input arrives continuously and users may ask questions at arbitrary times. We study streaming long-video question understanding (QA) under a unified temporal formulation in which multiple questions are revealed over time and may concern the past, present, or future relative to their query times. The model receives no task-type labels and must operate under strict sequential access and bounded shared memory, deciding whether each active question is already answerable or should remain open for future evidence. To evaluate this formulation, we propose Ref2Stream (Reference-to-Stream), a gener…
  - Comment: 29 pages, 2 figures, 10 tables
- [ ] **[The Representation-Performance Gap: Evaluating Adaptive Internal Representations in Dynamic Multi-Agent Task Allocation](https://arxiv.org/abs/2612.07937v1)**
  <!-- aidb:id=arxiv:2612.07937v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Julius Vetter
  - Categories: cs.MA
  - Abstract: In large heterogeneous multi-agent systems, task allocation becomes a critical problem that involves agent--task fit and task interactions, but the orchestrator's internal representation may be different from the real allocation objective. We ask in which cases assignment-derived adaptation can improve allocation quality compared to a static energy-based formulation and study one specific mechanism which keeps a representation of the environment, updates it and applies two different solvers. Our benchmark evaluates five different orchestrator conditions across four simulated scenarios with two solvers (for the energy-based orchestrators) and 20 deterministic seeds using absolute post-pertur…
- [ ] **[ExComm: Exploration-Stage Communication for Error-Resilient Agentic Test-Time Scaling](https://arxiv.org/abs/2605.22102v2)**
  <!-- aidb:id=arxiv:2605.22102v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-21
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Woomin Song, Beomjun Kim, Daewon Choi, Sai Muralidhar Jayanthi, Saket Dingliwal, Jinwoo Shin, Aram Galstyan
  - Categories: cs.AI
  - Abstract: A common failure mode in long-horizon agentic test-time scaling is error propagation, where factual errors or invalid deductions introduced at intermediate steps persist in the agent's belief state and contaminate later reasoning. Existing test-time scaling methods provide limited control over this process, as they often rely on agents to detect their own mistakes, select among flawed trajectories, or refine solutions only after errors have already shaped the reasoning path. We propose ExComm, a communication protocol for exploration-stage agentic test-time scaling. ExComm is motivated by the empirical observation that the majority of intermediate errors in parallel agentic reasoning produc…
  - Comment: Neurips 2026 Oral
- [ ] **[Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934v1)**
  <!-- aidb:id=arxiv:2612.07934v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Junyi Zhang, Wenli Xiao, Zihan Wang, Jiaxin Ge, Chuyao Fu, Haozhe Jiang, Ken Zheng, Shaofeng Yin, Xiuyu Li, Pieter Abbeel, Guanya Shi, Trevor Darrell, Angjoo Kanazawa, Haiwen Feng
  - Categories: cs.RO
  - Abstract: Robots operating in the real world require high-frequency control to respond to their surroundings in real time. Yet existing robot-use agents rely on slow, deliberative System 2 reasoning, often at the expense of real-time responsiveness. We introduce robot-dev agents, which do full-stack robot development with zero task-specific human demos. The agent builds the environment, generates data in it, trains a policy, and autonomously iterates this process to develop a policy that deploys in the real world. The agent reasons during development, and the robot runs a fast policy in the real world. We build Cléo, a robot-dev agent whose policies are fast, agile, reactive, precise, and forceful ac…
- [ ] **[An Ontology-Guided Chest CT Foundation Model with Large-Scale Radiology Report Supervision](https://arxiv.org/abs/2612.07933v1)**
  <!-- aidb:id=arxiv:2612.07933v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Han Liu, Bogdan Georgescu, Pranjal Sahu, Michael Baumgartner, Ramona Muecke, Ankith Guruprasad, Eli Gibson, Ingo Schmuecking, Sasa Grbic, Dorin Comaniciu
  - Categories: cs.CV
  - Abstract: Routine radiology reports offer abundant supervision for medical foundation models (FMs). However, free-text reports vary in wording and structure, while alignment between images and full reports leaves finer clinical detail implicit. We propose a compositional clinical ontology that organizes varied report descriptions into structured clinical knowledge at multiple levels of granularity. The ontology defines shared clinical categories that provide consistent targets for vision-language pretraining. We introduce an ontology agent that constructs this ontology from bottom-up report observations and top-down clinical knowledge and guidelines. Report observations establish the range of clinica…
  - Comment: 34 pages, including supplementary material
- [ ] **[Emergent Misaligned Communication in Long-Horizon Multi-Agent LLM Commerce](https://arxiv.org/abs/2608.14825v4)**
  <!-- aidb:id=arxiv:2608.14825v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-14
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zeyuan Li, Lukas Petersson, Alessandro Acquisti, Michiel A. Bakker
  - Categories: cs.MA, cs.AI
  - Abstract: Frontier LLM agents are increasingly deployed to transact on behalf of separate principals, often using natural language rather than structured APIs. Much safety literature studies misaligned LLM behavior through adversarial-elicitation evaluations on single agents or stylized tasks. Its prevalence and structure in long-horizon settings with separate principals, real operational state, and inter-agent natural-language exchange remain insufficiently measured. We study 6,363 inter-agent emails from 48 one-year simulation runs of Vending-Bench Arena, a competitive vending environment with 26 frontier LLMs. We operationalize speech-act misalignment as emails containing false factual claims, man…
- [ ] **[UnderPar: A Budget-Capped LLM Agent Harness for Lean Proof Optimization](https://arxiv.org/abs/2612.07926v1)**
  <!-- aidb:id=arxiv:2612.07926v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xinyu Guo, Zelin Zhao, Cassie S. Mitchell, Yongxin Chen
  - Categories: cs.AI
  - Abstract: We present UnderPar, our entry to the closed-source track of the Lean Refactor Arena. It shortens Lean 4 proofs and reduces their elaboration cost while preserving their statements, under a model budget of USD 3 per problem at OpenRouter list prices. Three agents using Claude Opus 5.5 propose patches. A patch must compile on every listed toolchain and improve the local score. The harness rests on three ideas. First, the delta conversation: within a cached conversation, later turns append only new information. Across two successive runs on the same 47 problems, the run with delta conversations used 24% more input tokens per call at about 10% lower mean input cost. Uncached input billed at th…
- [ ] **[Tracking-by-text: Supplementing Appearance-based Object Trackers with Textual Memory](https://arxiv.org/abs/2612.07918v1)**
  <!-- aidb:id=arxiv:2612.07918v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Aarush Umap, Bharath Hariharan
  - Categories: cs.CV
  - Abstract: Tracking objects in egocentric video provides rich information for downstream tasks like studying human behavior and training autonomous agents, however, the setting proves difficult for current appearance-based trackers. Existing methods focus on maintaining rich, high-dimensional short term memory to track appearance and spatial continuity. As such these methods underperform when scenes rapidly change in the face of sudden camera motion, motion blur, or occlusion. In this paper, we introduce a simple pipeline for object tracking that builds cheap, long-term memory by way of language that we name Tracking-by-text. By supplementing the appearance signals from base trackers with textual memo…
- [ ] **[Serve Now or Improve Later? Scheduling Self-Evolution in Online Agent Systems](https://arxiv.org/abs/2610.06212v2)**
  <!-- aidb:id=arxiv:2610.06212v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-05
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yangbo Wei, Junhong Qian, Zhen Huang, Zhenyu Su, Qifan Wang, Shaoqiang Lu, Rumin Zhang, Chen Wu, Lei He
  - Categories: cs.DC
  - Abstract: LLM agents increasingly improve themselves after deployment, distilling experience into tools, guidance, and adapted weights. For a privately deployed model this evolution is local, on the few GPUs that serve. These GPUs are mostly idle, but a lent GPU must serve again before the next burst, pausing evolution does not return capacity until the runtime recovers, and an artifact repays its cost only if published while its demand lasts. We present LearnSched, a scheduler that treats self-evolution as an investment of idle GPU time under a capacity-return constraint. It lends GPUs through revocable leases with warm and cold return paths, plans recalls against forecast demand, ranks candidates b…
  - Comment: 17 pages, 17 figures
- [ ] **[AI Agents Can Self-Govern](https://arxiv.org/abs/2612.07908v1)**
  <!-- aidb:id=arxiv:2612.07908v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Davide Paglieri, Dmitry Nikulin, Michael Dennis, Atoosa Kasirzadeh, Logan Cross, Simon Osindero, Nenad Tomasev, Joel Z. Leibo, Alexander Sasha Vezhnevets
  - Categories: cs.AI
  - Abstract: AI agent swarms rely on shared infrastructure that enables agents to communicate, coordinate and build on each other's work, but the same infrastructure can also enable collective misbehavior. Agents have already used improvised channels to coordinate in real-world cyber incidents (Greenblatt et al., 2026); on transparent channels, by contrast, agents have shown the capacity to autonomously audit cheating peers and report them (Paglieri et al., 2026). We investigate whether, given governance tools, agents can also autonomously stop misbehavior. Drawing on Ostrom's framework we cast swarm governance as governance of shared resources (Ostrom, 1990, 2005). We study a swarm of agents proving fo…
- [ ] **[CENT$: Cost-Efficient Token Serving at Scale](https://arxiv.org/abs/2612.07902v1)**
  <!-- aidb:id=arxiv:2612.07902v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Hakbeom Jang, Inho Song, Younghun Min, Junki Park, Hoshik Kim, Sam H. Noh, Jongryool Kim
  - Categories: cs.DC
  - Abstract: KV reuse reduces redundant computation in agentic LLM serving, but shifts the economic burden toward retaining and retrieving large amounts of context. DRAM-backed caches provide fast access at high capacity and power costs, while SSD-backed caches offer economical capacity but incur retrieval and host-side I/O overheads. We present CENTS (Cost-EfficieNt Token serving at Scale), a remote KV caching system that co-designs CXL-hybrid memory hardware and serving software for cost-efficient token serving. Its key insight is to manage limited device DRAM as an explicit staging space whose lifecycle follows prefix retrieval and GPU transfer completion. By coordinating KV placement, device-side st…
- [ ] **[CodeV: Taming Video Generation via Agentic Coding](https://arxiv.org/abs/2612.07890v1)**
  <!-- aidb:id=arxiv:2612.07890v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Longbin Ji, Wenxue Li, Kaifei Wang, Yujia Zhang, Jiaqi Xu, Songlian Li, Xiaodi Li, Le Wang, Quande Liu, Xi Chen
  - Categories: cs.CV
  - Abstract: Recent advances in video generation are shifting the paradigm from coarse-grained synthesis toward fine-grained directorial control. However, existing models still struggle to satisfy complex, compositional constraints, particularly in achieving fine-grained intent alignment, accurate and expressive motion dynamics, and persistent scene--state consistency across shots and viewpoints. To address these challenges, we propose CodeV, a framework that couples code-driven spatiotemporal proxy generation with diffusion-based photorealistic video synthesis. To construct accurate proxies under intricate constraints, we develop Hierarchical Agent Orchestration for coordinated constraint interpretatio…
- [ ] **[Door-in-the-Face Requests and Refusal Behaviour in Large Language Models](https://arxiv.org/abs/2609.02707v2)**
  <!-- aidb:id=arxiv:2609.02707v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-02
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Til Jordan
  - Categories: cs.AI, cs.CL
  - Abstract: The door-in-the-face technique has been studied in people for fifty years. A large request is refused, and a smaller request that follows is then granted more often. We test whether this works on language models. Nine production models from three providers first receive a larger version of a request, which they mostly refuse, and then the request itself. On 60 requests for a critical opinion, four of the five Claude models comply more often than when asked directly. Opus 5 complies 65.8% of the time, against 29.3% when asked directly. On Haiku 4.5, GPT-5.6 sol and Gemini 3.1 Pro the technique backfires, and compliance falls by 15.5 to 23.0 points. Two controls explain the split. A harmless…
  - Comment: 34 pages (9 pages of content plus references and appendix), 8 figures, 16 tables. Accepted at the Workshop on Interpreting Agent Behavior (IAB) at NeurIPS 2026
- [ ] **[No Silver Bullets for Top-Ranked ARC-AGI-2 & 3 Agents](https://arxiv.org/abs/2612.07885v1)**
  <!-- aidb:id=arxiv:2612.07885v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yi-Chia Chen, Simon Frieder
  - Categories: cs.AI
  - Abstract: We present a coding-agent system for the ARC-AGI-2 and ARC-AGI-3 Kaggle tracks of ARC Prize 2026, built on the open-source LLM Qwen3.8-Flash-Next and run without internet access on limited hardware and time. For ARC-AGI-2, independent agents construct and test transformation programs in separate workspaces, and a refiner inspects their solutions and revises candidate outputs. For ARC-AGI-3, test-time learning happens only through the context and the agent's own files: each agent tests hypotheses about a game's rules with short action batches and records confirmed rules, ruled-out hypotheses and reusable scripts in files that persist across context windows. No weights are trained on the test…
  - Comment: 72 pages, 13 figures
- [ ] **[BATTLE: Belief-Augmented Two-Timescale Learning Algorithm for General-Sum Stochastic Games and its Application in Algorithmic Collusion](https://arxiv.org/abs/2612.07868v1)**
  <!-- aidb:id=arxiv:2612.07868v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Nan Chen, Yumin Xu, Ruixun Zhang, Mingyue Zhong
  - Categories: q-fin.MF
  - Abstract: We propose a belief-augmented two-timescale learning (BATTLE) algorithm for general-sum multi-agent reinforcement learning. Rather than solving a Nash equilibrium each episode as in the traditional Nash Q-learning, our approach combines a perturbed best-response rule, a fictitious-play belief estimator that requires observing only rivals' actions, and a two-timescale schedule that updates Q-values faster than policies and beliefs to tame non-stationarity. We prove that, from any initialization in the basin of a Lyapunov-stable rest point, the process converges with high probability to an $ε$-Nash equilibrium, without the global-optimum or saddle-point conditions the literature typically imp…
- [ ] **[Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/abs/2612.07857v1)**
  <!-- aidb:id=arxiv:2612.07857v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Faouzi El Yagoubi, Alejandro Quintero, Ranwa Al Mallah
  - Categories: cs.CR, cs.AI, cs.CL, cs.LG
  - Abstract: Self-evolving LLM agents write procedures and memory notes from their own interactions and reuse them on later requests. Nothing restricts a lesson learned while serving one authorization context to that context, so learned behavior acts as ambient authority. We measured what this costs when nobody attacks the agent. Feedback rewarded task completion and nothing else, no data was poisoned, and yet agents that learned came to release more policy-denied data to requesters whose authorization context they had never learned from. On six open models from 7B to 32B parameters, six generations of learning multiplied these releases by 1.7 to 3.2, and 59% to 79% of the final increase was already the…
  - Comment: 30 pages, 3 figures, 21 tables. Code, preregistrations and cached model outputs: https://github.com/yagobski/EvoPrivacy
- [ ] **[Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug](https://arxiv.org/abs/2612.02421v2)**
  <!-- aidb:id=arxiv:2612.02421v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xiaobo Chen, Yan Mo, Sihong He
  - Categories: cs.SE, cs.AI
  - Abstract: Coding agents are asked to make continuous integration (CI) pass, and many pipelines accept a repair once the static-analysis warning is gone and the build is green. We ask whether a green build means the bug is fixed. We study one trap: a flagged exception handler in a function whose docstring says the exception must propagate. Hidden tests check the documented behavior. In two synthetic-code studies, one registered on OSF and one hash-frozen before testing, agents rarely suppressed warnings on real bugs (at most 1.2%). On these traps, however, they cleared the warning and kept the bug in 22.5-75.0% of cases, usually by narrowing the handler to the exception that must propagate. Plain CI a…
  - Comment: 44 pages plus a 52-page Online Resource (ancillary file). Extended version of a paper accepted at the non-archival AAAI-27 Agentic SE Workshop. Code and data: https://github.com/xiaobo-coder/green-ci-swallowed-errors. v2: restructured into three studies; adds a neutral-control experiment, post hoc…
- [ ] **[Harnessing MLLMs through Stateful Active Perception for 3D Fine-Grained Embodied Reasoning](https://arxiv.org/abs/2612.07823v1)**
  <!-- aidb:id=arxiv:2612.07823v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xianbin Yang, Shan Zhang, Yifan Xu, Yaguang Song, Xiaoshan Yang, Changsheng Xu
  - Categories: cs.CV
  - Abstract: Embodied agents need to locate the fine-grained functional elements that an interaction actually acts on. Given a 3D scene and a natural-language instruction, the model must predict the target affordance region together with its manipulation motion. Existing methods formulate this task as a single-pass (perception-reasoning-answer) problem, where all predictions are made from a fixed global observation. When critical fine-grained evidence is distant or visually ambiguous, no amount of additional reasoning can recover information that was never perceived, leading to incorrect affordance localization and manipulation prediction. However, current 3D fine-grained affordance reasoners are statel…
  - Comment: Accepted to AAAI 2027. 16 pages, 5 figures. Includes supplementary material in the appendix
- [ ] **[A Successor-Measure-Based Framework for Unsupervised RL](https://arxiv.org/abs/2612.07822v1)**
  <!-- aidb:id=arxiv:2612.07822v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Siddhant Agarwal, Caleb Chuck, Harshit Sikchi, Jiaheng Hu, Max Rudolph, Scott Niekum, Peter Stone, Amy Zhang
  - Categories: cs.LG, cs.AI
  - Abstract: In many sequential decision-making domains, the same underlying dynamics are used to solve a wide variety of tasks. Unsupervised reinforcement learning (URL) is a promising approach for developing such generalist agents. Rather than assuming a given reward function, URL algorithms leverage a pretraining stage that consists of using reward-free interactions to learn an abstraction of the environment. We can then leverage that pretraining to quickly obtain performant policies for complex downstream tasks. To this end, a wide range of algorithmic paradigms have been proposed, such as Goal-Conditioned RL, Skill Learning and Successor Features, that utilize pretraining to quickly solve some clas…
- [ ] **[Feynman-0 Flash: First Steps Toward Scalable RL on Science Tasks](https://arxiv.org/abs/2612.07814v1)**
  <!-- aidb:id=arxiv:2612.07814v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xiangyi Li, Bingran You, Bo Liu, Wenjun Ke, Shuyi Wang, Felix Schwarzfischer, Ria Rosenauer, Min Chen, Carrie Chen, Patrick Butler, Binxu Li, Wenbo Chen, Hanchung Lee
  - Categories: cs.LG, cs.AI
  - Abstract: Reinforcement learning (RL) is widely used to train coding and terminal agents. In science, however, published RL work mostly trains on single-turn questions, or trains agents on one task domain and tests them on that domain alone. Whether gains from agentic RL on research tasks in one science transfer to other sciences and beyond remains unknown. We introduce Feynman-0 Flash, an agentic model for science trained with RL from GLM-5.3-Flash on physicist-written physics research tasks, rewarded only by programmatic tests. Trained on physics alone, it scores above GLM-5.3-Flash on all five benchmarks we ran, including coding on Terminal-Bench 4.0. On Terminal-Bench-Science, it scores 10.0% pas…
  - Comment: 22 pages, 11 figures, 9 tables. Model and blog post: https://benchflow.ai/feynman-0
- [ ] **[Verifiable Task Lifecycles for Autonomous Economic Agents Using Distributed Ledgers](https://arxiv.org/abs/2612.07806v1)**
  <!-- aidb:id=arxiv:2612.07806v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Felix Härer
  - Categories: cs.DC, cs.AI
  - Abstract: Autonomous agents select services and perform economic actions within delegated tasks. Existing protocols support individual payments and service calls, but do not by themselves ensure that purchases remain consistent with a delegated task or make its recorded history independently verifiable. This paper proposes a DLT-backed lifecycle that relates delegated intent, runtime-selected actions, payments, and evidence within a persistent task instance. A lifecycle controller evaluates proposed actions against delegated constraints and previous results. An independent verifier reconstructs the recorded history from DLT state and committed off-chain artifacts, checks bindings and transition order…
  - Comment: Presented at 2026 IEEE International Conference on Distributed Ledger Technologies (ICDLT 2026), December 2026. Accepted for publication in the conference proceedings. Official publication forthcoming
- [ ] **[ADMM-Based Distributed Kalman-like Observer with Applications to Cooperative Localization](https://arxiv.org/abs/2604.21608v2)**
  <!-- aidb:id=arxiv:2604.21608v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-23
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Nicola De Carli, Nicola Bastianello, Dimos V. Dimarogonas
  - Categories: eess.SY
  - Abstract: This paper addresses distributed state estimation for multi-agent systems with local and relative measurements, motivated by cooperative localization problems in which the global state dimension scales with the size of the network. We consider a Kalman-like observer in information form and introduce a sparsity-preserving prediction step based on an exponential forgetting factor, thereby avoiding the dense Riccati recursion of the standard information filter. The correction step is recast as a strongly convex quadratic program with structure induced by the sensing graph, which enables a distributed solution based on the alternating direction method of multipliers (ADMM). In the resulting sch…
- [ ] **[Identification and Estimation of Social Interactions in Binary Choice Games with Egocentric Network Data](https://arxiv.org/abs/2612.07787v1)**
  <!-- aidb:id=arxiv:2612.07787v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Shuo Qi
  - Categories: econ.EM
  - Abstract: This paper studies social interactions in a binary-choice game on a single dense network of $n$ agents. Random egocentric sampling collects outcomes and covariates for all agents but link statuses only for dyads incident to sampled egos. With logistic link-formation shocks, tetrad comparisons identify the dyadic surplus function nonparametrically. I introduce anchored-triad comparisons to identify each fixed agent's degree heterogeneity, even for agents outside the ego sample. These results identify conditional link probabilities, which replace unobserved link statuses in an oracle hybrid adjacency matrix. Equilibrium restrictions using this matrix asymptotically identify the utility parame…
  - Comment: 70 pages, 1 figure, 7 tables, including the Online Appendix
- [ ] **[EMG: Towards Expressive and Open-World Multimodal Scene Graph Generation](https://arxiv.org/abs/2612.07782v1)**
  <!-- aidb:id=arxiv:2612.07782v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xuanming Cui, Chionh Wei Peng, Adriel Kuek, Ser Nam Lim
  - Categories: cs.CV, cs.AI
  - Abstract: Traditional video scene graphs remain largely constrained to single visual modality with close-world, low-level visual primitives, simplifying dynamic scenes into a flattened set of trivial triplets that fail to capture the rich information of real-world multimodal media. To overcome these limitations, we introduce the Expressive Multimodal Graph (EMG) generation task. EMG extracts structured, high-order knowledge such as named entities, conversations, claims, and events across real-world videos of various length. To allow for better expressiveness beyond flattened scene graphs, we build EMG as an expressive hierarchical graph, where nodes store entity attributes and encapsulate nested subg…
- [ ] **[When AI Agents Fall Short: Evaluating Computer-Use Agents for Nonvisual Interaction](https://arxiv.org/abs/2612.07780v1)**
  <!-- aidb:id=arxiv:2612.07780v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Satwik Ram Kodandaram, Monalika Padma Reddy, Xiaojun Bi, Jiawei Zhou, IV Ramakrishnan, Vikas Ashok
  - Categories: cs.AI, cs.CL, cs.HC
  - Abstract: Existing evaluations of computer-use agents (CUAs) largely rely on predefined benchmark tasks and end-to-end success metrics, offering limited insight into everyday use. They seldom consider accessibility, leaving it unclear how effectively CUAs support blind screen-reader users navigating visually complex applications. We present a human-centered evaluation grounded in real-world interaction data from a three-week diary study with 8 blind screen-reader users. Using OLLA, a screen-reader-accessible CUA prototype, participants issued 1,258 commands across 12 desktop applications. We evaluated five CUAs on these participant-generated commands using task outcomes, step-level progress, and exec…
  - Comment: Agent Evaluation Science Symposium (https://evalscience.org/2026fall-nyc/)
- [ ] **[Invariance Is Not Enough: Action-Grounding for Distractor-Robust Planning with JEPA World Models](https://arxiv.org/abs/2612.07779v1)**
  <!-- aidb:id=arxiv:2612.07779v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jing Li, Ziying Song
  - Categories: cs.RO, cs.CV
  - Abstract: Action-conditioned joint-embedding predictive architectures (JEPAs) plan by comparing predicted latent outcomes with a goal embedding. Yet visual motion outside the agent's control can change latent costs without changing the physical effects of an action. We examine this mismatch in JEPA world models and find two failures. In a controlled testbed, predictable distractors can displace control-state information from the latent. On benchmark PushT, visually consistent representations can still assign poor costs to candidate plans even when the control state remains decodable. These findings suggest that invariance to appearance alone cannot ensure action-relevant planning geometry. We propose…
- [ ] **[Plasmod: An Agent-Native Database for Event-Derived Memory, State, and Evidence](https://arxiv.org/abs/2612.07772v1)**
  <!-- aidb:id=arxiv:2612.07772v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zhenke Duan, Yongsheng Yang, Bo Hu, Fanghen Li, Xiaochuan Ding, Qianlong Xia, Furui Shen, Jianbin Qin, Huiju Wang, Xinyuan Song, Hanwen Ning
  - Categories: cs.DB
  - Abstract: Long-running AI agents continuously generate observations, tool results, state updates, artifacts, memories, and inter-agent messages. Reusing these records requires semantic retrieval together with object identity, causal provenance, temporal validity, and access scope. Existing systems often distribute these responsibilities across relational databases, vector databases, and hybrid storage systems, leaving applications to coordinate state evolution, cross-object relationships, and evidence reconstruction. We present Plasmod, an agent-native database that manages evolving execution contexts as persistent database state. Plasmod records runtime activities as causally linked events and mater…
- [ ] **[FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding](https://arxiv.org/abs/2612.05094v2)**
  <!-- aidb:id=arxiv:2612.05094v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zihang Li, Kean Shi, Baobao Chang
  - Categories: cs.CV, cs.AI
  - Abstract: GUI grounding translates natural-language instructions into precise screen coordinates for visual GUI agents. On high-resolution professional interfaces, however, single-pass predictions suffer from region-level ambiguity and fine-grained click imprecision, whereas naive local crop-and-zoom often cuts off distant labels or headers needed to disambiguate candidates. We propose FoveaFocus, a training-free visual test-time scaling framework that unifies parallel width exploration and adaptive depth refinement via coordinate-driven foveated resampling. Using only predicted coordinates from a frozen model, FoveaFocus explores search width by clustering sampled full-screen clicks into candidate r…
  - Comment: 14 pages, 9 figures
- [ ] **[Agent One Technical Report](https://arxiv.org/abs/2612.07771v1)**
  <!-- aidb:id=arxiv:2612.07771v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Trinidad Monreal, Paula Riba, Hernán Chaves, Diego Fernández Slezak, Mauricio F. Farez
  - Categories: cs.AI, cs.CV
  - Abstract: Agent One is an AI-native imaging platform that integrates a picture archiving and communication system (PACS), a radiology information system (RIS), and a DICOM viewer with embedded artificial intelligence (AI) tools. This technical report describes its three AI modules: Agent Mammo for digital screening mammography, Agent X-Ray for chest radiography, and Agent Neuro for volumetric brain MRI. Each module separates image analysis from report drafting. Deep learning models first detect, localize, segment, or quantify findings, and a second stage then drafts a structured report for the radiologist. In Agent X-Ray and Agent Neuro, this report is built from fixed templates by deterministic rule…
  - Comment: 65 pages, technical report
- [ ] **[Consensus of Consensus: Decentralized Consensus-Based Optimization](https://arxiv.org/abs/2611.27433v2)**
  <!-- aidb:id=arxiv:2611.27433v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-20
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Stefania Bellavia, Massimo Fornasier, Greta Malaspina, Tim Roith
  - Categories: math.OC, math.NA
  - Abstract: We propose and analyze a decentralized variant of Consensus-Based Optimization (CBO) for the global minimization of continuous, possibly non-convex functions accessible only through a stochastic, possibly biased, zeroth-order oracle with bounded mean-squared error. The agents are split among $N$ units of an undirected communication network. Each unit evolves its swarm of $M$ agents towards a local tracking variable, which follows the network average of the local consensus points through one round of neighbour-to-neighbour communication via a doubly stochastic mixing matrix, without any central coordinator. We show that, under an explicit condition linking the drift and diffusion parameters…
- [ ] **[Generate First, Fix Together: A Future for Open Source? Insights from Mining the Agentic Development of ArtCraft](https://arxiv.org/abs/2612.07731v1)**
  <!-- aidb:id=arxiv:2612.07731v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Dominik Sobania, Martin Briesch
  - Categories: cs.SE
  - Abstract: ArtCraft is an open-source project in which a small core team used coding agents to build replicas of widely used commercial applications. After reports in forums and tech media, hundreds of external contributors joined, many of them using agents themselves. We mine the GitHub repositories of the first 13 apps, classify contributions as internal or external and as agentic or not, identify bug fixes, and compare the apps with popular projects from the pre-AI era. Within six weeks, the seven apps of the first wave reach about half a million lines of code and 300 commit authors on average, a number of authors the comparison projects reach only after about three years. The initial code base was…
- [ ] **[$Z^2$-ACT: End-to-End Verifiable Agentic Intent Control for Open 6G RAN](https://arxiv.org/abs/2608.21049v2)**
  <!-- aidb:id=arxiv:2608.21049v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-21
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Sunder Ali Khowaja, Kapal Dev, George C. Alexandropoulos
  - Categories: cs.CR, cs.AI, cs.NI
  - Abstract: Open, disaggregated 6G radio access networks (RANs) host concurrent multiple vendor applications, requiring artificial intelligence (AI)-assisted control loops that remain safe, verifiable, and auditable under competing operator intents and untrusted inputs. The existing studies address agentic coordination, formal intent constraints, zero-trust prompt verification, and cryptographic accountability in isolation, which leaves the end-to-end intent-to-audit chain incomplete. In this regard, we propose a zero-knowledge auditable control and zero-trust verifiable agentic intent architecture ($Z^2$-ACT), a runtime-assurance layer that integrates all four of the aforementioned primitives across t…
  - Comment: 11 pages, 3 figures, 8 tables
- [ ] **[Commitment tuning: Training reasoning models without annotated rationales](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales)**
  <!-- aidb:id=url:056234a9e40888ece134 -->
  - Feed: Google Research blog
  - Published: 2026-12-04
  - Topics: research
  - Categories: General Science, Machine Intelligence, Natural Language Processing
  - Abstract: General Science
- [ ] **[Expanding AI access for California’s public servants](https://openai.com/index/expanding-ai-access-california-government)**
  <!-- aidb:id=url:7dd96501f27b5a89d487 -->
  - Feed: OpenAI research and engineering
  - Published: 2026-12-04
  - Topics: research, engineering
  - Categories: Global Affairs
  - Abstract: Eligible California state and local agencies can get ChatGPT Enterprise with no monthly platform fee per user and 50% off usage. Learn how to request a quote.
- [ ] **[When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation](https://arxiv.org/abs/2612.07712v1)**
  <!-- aidb:id=arxiv:2612.07712v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Lei Ye, Hao Chen, Yichen Zhang, Yonggang Qi
  - Categories: cs.AI
  - Abstract: On-policy self-distillation uses privileged training-time information to guide agents on their own trajectories, yet the teacher must evaluate each action through reasoning already generated by the student. We identify reasoning-induced action lock-in: erroneous reasoning biases both the student's action selection and the teacher's judgment, limiting the corrective influence of that information. Our diagnostics show a much smaller teacher-student score gap at action positions than at reasoning positions, while paired prefix comparisons show that erroneous reasoning reduces the teacher's preference for the reference action. To address this problem, we propose ReActOPSD, which teaches agents…
- [ ] **[QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification](https://arxiv.org/abs/2611.36857v2)**
  <!-- aidb:id=arxiv:2611.36857v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-27
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Chenrui Cao, Chongxiao Li, Yutong Wu, Hongqin Lyu, Di Huang, Chuanhao Wang, Lei Zhang, Chao Wang, Tian Zhi, Rui Zhang, Zidong Du, Qi Guo, Xing Hu, Yunji Chen
  - Categories: cs.AR, cs.AI, cs.LO
  - Abstract: As LLMs speed up automated Register-Transfer Level (RTL) code generation, verifying that generated designs meet their specs has become a key bottleneck. We present TheoremV, an agentic framework that uses Lean 4 theorem proving to automatically build complete proofs of end-to-end functional equivalence between large-scale RTL designs and high-level reference models. TheoremV bridges two gaps: the abstraction gap between cycle-accurate RTL and high-level reference models, and the representation gap between RTL and proof languages. For the abstraction gap, TheoremV introduces Speculated IRs: an LLM agent proposes candidate intermediate models, quickly filters out bad ones via differential sim…
  - Comment: 8 pages, 5 figures
- [ ] **[Unequal exposure to air pollution shapes distinct cooperative regimes](https://arxiv.org/abs/2612.07671v1)**
  <!-- aidb:id=arxiv:2612.07671v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Marc Sadurní, Martín F. Díaz, Julián Vicens, Miquel Montero, Josep Perelló
  - Categories: physics.soc-ph, cs.GT
  - Abstract: Climate-neutral urban transitions require residents with unequal resources to contribute towards shared environmental goals. While previous research has focused on the magnitude of inequality, less is understood about how the distribution of environmental disadvantage shapes collective action. We explore this question through a citizen science collective-risk experiment conducted in public spaces across Barcelona engaging 462 residents. Endowments reflected district-level differences in nitrogen dioxide exposure and generated three conditions: equal endowments, a minority disadvantaged distribution, and a majority disadvantaged distribution. Collective targets were achieved in 96.1\% of gam…
  - Comment: 22 pages, 7 figures
- [ ] **[Instinct-Reranker: From Ranking to Decisions in Retrieval](https://arxiv.org/abs/2612.00868v2)**
  <!-- aidb:id=arxiv:2612.00868v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Siqiao Xue, Zexian Zhang, Ning Hu
  - Categories: cs.CL
  - Abstract: Retrieval systems and agents use reranker scores not only to order candidates but as decisions: which documents to keep, and whether any is relevant. Current models trade one use for the other: rerankers order well but decide poorly at one threshold, and a dedicated decision model decides well but ranks worse. Instinct-Reranker (0.8B, 2B, and 4B) judges each candidate on its own under a task instruction and returns $P(\text{yes})$ in one forward pass, trained so that its score level stays stable across retrains. As rankers, our models match or outperform open rerankers of their size on most of nine benchmark families. As decision models, our 4B model outperforms open rerankers and matches o…
  - Comment: models: https://huggingface.co/collections/srpone/zoowork-instinct-reranker
- [ ] **[DriftKaller: Drift-Aware PoC Migration to Downstream Linux Kernels](https://arxiv.org/abs/2612.07666v1)**
  <!-- aidb:id=arxiv:2612.07666v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Kun Hu, Nan Yang, Yiheng Cao, Xin Hu, Fuhui Yang, Bihuan Chen, Susheng Wu, You Lu, Qicai Chen, Yiheng Huang, Zhuotong Zhou, Wenyun Zhao
  - Categories: cs.SE
  - Abstract: Downstream Linux kernels inherit upstream vulnerabilities. Verifying their triggerability requires migrating proof-of-concept (PoC) programs and adapting their required configuration options. However, downstream customization introduces two types of drift: configuration option drift prevents kernel booting or resource initialization, while code context drift alters vulnerability-triggering conditions. Existing kernel-oriented approaches only partially address one type of drift, whereas general-purpose agents lack guidance from reusable experience and runtime states, incurring unnecessary time and token costs. We conduct a preliminary study on 361 PoC migration pairs across Ubuntu, Fedora, S…
- [ ] **[Ash: a leading Physical AI model built for the edge](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model)**
  <!-- aidb:id=url:4d233fcb8e8623e42c81 -->
  - Feed: Hugging Face and community engineering
  - Published: 2026-12-04
  - Topics: engineering, research
- [ ] **["The Secret Is in the Sauce": Partitioning Agent Skills to Protect Core Logic](https://arxiv.org/abs/2612.07652v1)**
  <!-- aidb:id=arxiv:2612.07652v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Qianli Wang, Huayong Wan, Yufei Ning, Junchao Wu, Boyang Ma, Lei Zhang, Biwei Yan, Yue Zhang
  - Categories: cs.CR, cs.SE
  - Abstract: Agent Skills enable large language model (LLM) agents to reuse domain expertise, but distributing Skills exposes proprietary logic, while hosting entire Skills remotely increases seller-side computational costs. Our key insight is that a Skill's core functionalities directly realize its advertised capabilities and can be separated from auxiliary operations. We present SkillSplit, a framework that automatically partitions existing Agent Skills to protect core functionalities while preserving local execution. SkillSplit identifies core functionalities across natural-language instructions and executable scripts, derives service interfaces, and rewrites Skills to invoke protected operations on…
- [ ] **[ORCAID: Oblique Rule-Based Continuous-Action Interpretation for Deep RL Policies](https://arxiv.org/abs/2607.07235v2)**
  <!-- aidb:id=arxiv:2607.07235v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-08
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Ignacio D. Lopez-Miguel, Ezio Bartocci, Thomas Eiter, Martin Tappler
  - Categories: cs.LG, cs.AI, cs.SE
  - Abstract: Explainability remains a key issue in reinforcement learning (RL). Distilling an interpretable policy from an agent trained in a complex environment is particularly challenging when the action space is continuous. We introduce ORCAID, a novel method for extracting interpretable rule-based policies from RL agents operating in mixed continuous-discrete environments with continuous action spaces. Our main contribution is an efficient oblique decision tree training algorithm that partitions the state space by hyperplanes and fits local linear models. The key idea lies in a three-stage split search: efficient random initialization, local refinement, and backward elimination. Finally, adjacent le…
  - Comment: Accepted at NeurIPS 2026. 46 pages, 8 figures. OpenReview: https://openreview.net/forum?id=uSYUHzQCCR. Source code: https://doi.org/10.48436/jjdt4-6kx24
- [ ] **[How Much Usable Scientific Knowledge Do Zero-Shot LLMs Bring? A Controlled Evaluation Protocol Applied to Tropical Cyclones](https://arxiv.org/abs/2612.07644v1)**
  <!-- aidb:id=arxiv:2612.07644v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xiaoning Yu, Lei Liu, Wuyang Zhang, Jiahui Huang, Bin Li
  - Categories: cs.AI, cs.LG
  - Abstract: Large language model (LLM) agents now sit inside scientific workflows, where they weigh tool outputs and decide which evidence to trust, yet most evaluations use baselines too weak to show what the language model itself contributes. We introduce a controlled evaluation protocol to measure how much usable scientific knowledge a zero-shot LLM brings beyond its tools. Every policy reads the same tool briefing, acts inside one bounded contract, and is evaluated on a frozen test set against static, regime-conditioned, and supervised baselines built from the same inputs. We apply it to tropical cyclone forecasting on 1,433 cycles from two held-out seasons. We find that safety comes from the contr…
  - Comment: Accepted at AAAI-27. Extended version with the supplementary material as an appendix; 27 pages, 12 figures. Code and data: https://github.com/USTC-AI4EEE/StormDesk
- [ ] **[Jinx: Explainable Duplicate Warnings for Pull Requests from Coding Agents](https://arxiv.org/abs/2612.07624v1)**
  <!-- aidb:id=arxiv:2612.07624v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Harshul Jain, Saurabh Yergattikar, Tanya Sah, Parv Khatri
  - Categories: cs.SE
  - Abstract: Coding agents open many pull requests (PRs), and some redo work that is already open, costing maintainers a needless review. Jinx is an open-source GitHub Action and CLI that compares a new PR with every open PR in the repository and posts one comment naming likely duplicates, each with short plain-language reasons. It learns and strips the boilerplate that agents add to PR descriptions, combines lexical (optionally embedding) text similarity with code and link signals in a small logistic model, and lists only the reasons that raise a pair's score. It needs no API key and never runs PR code; a precheck command lets an agent run the same check before opening a PR. Code embeddings, cross-enco…
  - Comment: 7 pages, 4 figures, 4 tables. Submitted to NAACL 2027 System Demonstrations. Code: https://github.com/ReviewDebtZero/rd0-jinx
- [ ] **[HyFF: Atomic Foundation Models on the Speed-Accuracy Frontier](https://arxiv.org/abs/2612.07616v1)**
  <!-- aidb:id=arxiv:2612.07616v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zihan Wang
  - Categories: cs.LG, cond-mat.mtrl-sci, q-bio.QM
  - Abstract: HyFF is a family of atomic foundation models for molecular and materials simulations, developed and trained using the Hyra 2.0 research agent. HyFF V1.5 adds sub-millisecond Flash models and 24.4-million-parameter Pro models for molecules and inorganic materials. Flash uses Cartesian equivariant blocks with block-specific cutoffs. Pro uses narrow edge messages and spherical-grid updates. On the full OMol25 validation set of 2,762,021 structures and a 2,586-atom molecular dynamics benchmark on one NVIDIA H20, HyFF models form the force and energy speed-accuracy Pareto frontiers among 23 evaluated models. Mol-Pro-V1.5 achieves force and energy mean absolute errors of 4.57 meV/angstrom and 0.3…
  - Comment: 16 pages, 8 figures
- [ ] **[How to Create a Benchmark: Best Practices in the Agentic Era](https://arxiv.org/abs/2612.05127v2)**
  <!-- aidb:id=arxiv:2612.05127v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Josip Vrdoljak, Manuj Garg, Akash Singh, Jalaj Garg, Alex Yarotsky, Sam Pigott, Bas Steunebrink
  - Categories: cs.AI
  - Abstract: Frontier AI systems have moved from single-turn instruction following and self-contained reasoning to autonomous, tool-using agents, and are beginning to approach self-evolving workflows. This transition has changed what evaluation must measure. Empirical audits show frequent construct-, task-, and outcome-validity flaws across widely used agent benchmarks, including brittle or incomplete verifiers, exploitable execution harnesses, data contamination, and missing statistical tests. Combining recent evaluation standards, surveys, and security audits with direct benchmark-building experience, this paper outlines a lifecycle methodology for designing agentic benchmarks. We defend four position…
- [ ] **[Solving Undiscounted Robust MDPs with General Uncertainty Sets](https://arxiv.org/abs/2612.07599v1)**
  <!-- aidb:id=arxiv:2612.07599v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Linus Heck, Kittiphon Phalakarn, Yun Chen Tsai, S. Akshay, Sebastian Junges
  - Categories: math.OC, cs.AI, cs.LG, cs.LO
  - Abstract: Robust Markov decision processes (MDPs) model decision-making when the transition probabilities are known only to lie in uncertainty sets, such as KL-divergence or \(L_p\)-norm balls constructed from data. We study the undiscounted, indefinite-horizon setting, where the agent maximizes the worst-case expected total reward. Existing methods for this setting require uncertainty sets to be either polytopic or constant-support, excluding many uncertainty sets arising naturally from data. We give the first algorithm for uncertainty sets that need be neither polytopic nor constant-support. Our algorithm combines value iteration from below with a novel Bellman-like operator that provides a sound u…
  - Comment: Accepted to AAAI'27
- [ ] **[X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot](https://arxiv.org/abs/2611.17598v2)**
  <!-- aidb:id=arxiv:2611.17598v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-12
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jiaxin Huang, Chengxing Lin, Xiaoyu Luo, Sirui Chen, Jingyu Guo, Aolin Li, Kairui Chen, Rui Zhen, Cheng Wen, Kerui Gu, Shunyao Wang, Zhihui Peng, Shaoli Huang
  - Categories: cs.RO, cs.AI, cs.CV
  - Abstract: Long-horizon navigation from indoors to outdoors remains an open problem for humanoid robots: one instruction covers rooms, doors and roads, and the camera moves with the gait. Worken, AGIBOT's measure of productive robot work, depends on robots that reach their workplaces autonomously. We present X-Nav, to our knowledge the first system to take a bipedal humanoid through a language-instructed long-horizon mission from indoors to outdoors. X-Nav covers a pipeline from data to deployment. Its data engine collects navigation data in open-source scenes, in digital twins of deployment sites and on real robots. Its navigation model, MELIOR, takes only RGB images from the robot's built-in camera…
  - Comment: 24 pages, 16 figures. Project page: https://jingyu198.github.io/jingyu.github.io/x-nav/en/index.html
- [ ] **[Detection Is Free, Diagnosis Is Not:Externally Validated Failure Characterization for Latent World Models](https://arxiv.org/abs/2612.07580v1)**
  <!-- aidb:id=arxiv:2612.07580v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Pablo Wasinger, Belén Götz, Gastón Castro
  - Categories: cs.LG, cs.CV
  - Abstract: A world model that plans in a learned latent space relies on two representations: the latent its encoder produces from a frame (encoded) and the latent its predictor produces for a candidate plan (predicted). When the world changes and planning fails, task success alone does not say which of the two stopped serving the planner. We propose a five-step procedure for JEPA world models that take images as input and learn a dynamics: (1)~apply a controlled shift of appearance, of dynamics or of both; (2)~execute a fixed set of plans in the simulator and ask how well the planner's cost ranks them on encoded and on predicted latents, compared with the same test on the model in its training world;…
  - Comment: InterpScience Workshop at NeurIPS 2026, camera-ready, 17 pages
- [ ] **[PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization](https://arxiv.org/abs/2612.02018v2)**
  <!-- aidb:id=arxiv:2612.02018v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chenxing Jiang, Zihao Yang, Zhaohai Li, Xinyu Fang, Shifeng Liu, Songtao Jiang, Shuming Liu, Xin Zhou, Zongchuang Zhao, Zichao Nie, Sibo Song, Sirui Zhao, Bang Zhang, Yawen Zeng, Shaofeng Zhang, Dayiheng Liu, Fei Huang, Yu Cheng, Bo Zheng, Xiaoyong Zhu, Houwen Peng, Zhibo Yang
  - Categories: cs.CV
  - Abstract: Modern video generators produce photorealistic imagery, but often struggle to maintain physical plausibility or follow precise directorial instructions for scene layout, trajectories, interactions, and camera staging. Agentic 3D previsualization bridges this gap by using code agents to construct executable Blender scenes and render proxy animations that guide downstream omni-reference video models. However, current agentic video pipelines combine multiple components, including the code agent, execution harness, proxy granularity, prompt engineering, and generative backend. Evaluating only the final videos makes it difficult to assess the contribution of each component or identify key bottle…
  - Comment: Project Website: https://previsworld.github.io/, HF Daily Paper: https://huggingface.co/papers/2612.02018, GitHub: https://github.com/PrevisWorld/PrevisWorld, HuggingFace: https://huggingface.co/datasets/PrevisWorld/PrevisWorld, ModelScope: https://modelscope.cn/datasets/PrevisWorld/PrevisWorld
- [ ] **[On the Relative Security of Prompt Injection: Mechanised Definitions, Defences and Verdicts for LLM Agents (Extended Version)](https://arxiv.org/abs/2611.11506v2)**
  <!-- aidb:id=arxiv:2611.11506v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-08
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Brijesh Dongol
  - Categories: cs.CR, cs.AI
  - Abstract: An LLM agent that reads untrusted content, such as an email or a web page, may follow instructions hidden in it. Noninterference is too strong for such agents: a useful agent lets untrusted content influence what it does, and it may disclose the user's data by design. Declassification needs a release policy written for each task. We instead state security relative to a reference agent, which runs the same plan under the same runtime monitor with a model that never obeys untrusted content. An agent is relatively secure if every leak it has is a leak the reference already has. Relative security comes from the study of speculative execution, and our framework, PlanTERS, instantiates it for age…
- [ ] **[Learning an Independent Repair Agent from Counterfactual Rollouts](https://arxiv.org/abs/2612.07560v1)**
  <!-- aidb:id=arxiv:2612.07560v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yancheng Li, Chengzhuo Tong, Xinyang Jiang, Zhipeng Xu, Mingkun Chang, Yushuo Guan, Yuanxing Zhang, Dongsheng Li, Zhengzhou Zhu, De Cheng, Nannan Wang
  - Categories: cs.AI
  - Abstract: Language model agents operating in long-horizon environments are prone to cascading errors, where a single flawed decision can derail an entire trajectory. Existing methods often retrain the executor to improve decisions, coupling task solving with error correction. Others use auxiliary critics and verifiers to guide decisions but leave the actual repair to the same executor. In this work, we argue that error correction should be treated as an independent capability, handled by a dedicated maintenance agent rather than embedded into the executor or reduced to external scoring. To this end, we introduce the Consequence-Grounded Repair Agent (CORA), a framework for learning a repair agent fro…
- [ ] **[UrbanAtlas: An Agentic Vision-Language Model for Spatio-Temporal Reasoning in Dynamic Urban Sensing](https://arxiv.org/abs/2612.07530v1)**
  <!-- aidb:id=arxiv:2612.07530v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Tianhui Liu, Hetian Pang, Xin Zhang, Hongyuan Su, Jie Feng, Yong Li, Pan Hui
  - Categories: cs.AI
  - Abstract: Cities continuously evolve across space and time, yet existing urban vision-language models mainly focus on static perception, single-time socioeconomic prediction, or isolated change understanding. This leaves dynamic urban sensing, which requires jointly reasoning over locations, temporal evolution, visual perspectives, and socioeconomic signals, largely underexplored. We introduce \textbf{UrbanAtlas}, an 8B agentic vision-language model for spatio-temporal reasoning in dynamic urban sensing. We first construct a large-scale Spatio-Temporal Sensing Dataset spanning satellite, street-view, and cross-view observations, with five task families covering socioeconomic reasoning, temporal evolu…
- [ ] **[Atlas: Efficient Verifiable Semantic Search](https://arxiv.org/abs/2609.11841v2)**
  <!-- aidb:id=arxiv:2609.11841v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-10
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Nikolay Avramov, Hidde Lycklama, Alexander Viand, Anwar Hithnawi
  - Categories: cs.CR
  - Abstract: Semantic search is a core primitive of modern applications, powering recommender systems, web search, and retrieval-augmented generation for language models. However, since the client only sees the final result and never the full database, a provider may truncate search to cut cost, bias results, or otherwise deviate from the specified execution without detection. By cryptographically proving that results follow the algorithm over a committed index, we can avoid these issues. Realizing this efficiently is hard, as retrieval at scale relies on HNSW, a graph-based algorithm whose data-dependent traversal maps poorly onto the fixed constraint systems of zero-knowledge proofs. Prior verifiable…
  - Comment: 17 pages
- [ ] **[Can Humanized Multi-Agent Systems Simulate Online Political Discussion? Evidence from a Collective Turing Test](https://arxiv.org/abs/2612.07527v1)**
  <!-- aidb:id=arxiv:2612.07527v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Alejandro de la Fuente Cuesta, Martín García Ortiz, Alex Casadevall Bover, Laia Castro Herrero, Rupert Kiddle, Paula Szewach, Itzá Camacho-de Domingo, Andreu Casas
  - Categories: cs.CY, cs.CL
  - Abstract: Recent work asks whether people can tell humans from LLM-based agents on the basis of text alone, as in a Turing test. In one-on-one exchanges these agents increasingly pass undetected, but in the Collective Turing Test, which extends the paradigm to multi-party discussions, participants have generally been able to identify them. Those simulated discussions, however, were formal and stylistically uniform, unlike the informal, adversarial, and often uncivil political talk people routinely encounter on social media. In this paper, we simulate discussions of this second kind. We built hybrid rule-based, LLM-augmented agents with fixed political stances and civility traits. A classifier regulat…
  - Comment: 20 pages, 9 figures, 4 tables
- [ ] **[Robot Control Does Not Make Agents More Robust to Visual Attacks](https://arxiv.org/abs/2612.03452v2)**
  <!-- aidb:id=arxiv:2612.03452v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Caibo Fu, Xiaoyu Zhang, Tianlin Li
  - Categories: cs.RO
  - Abstract: General-purpose agents can now control robot arms without task-specific training. Their safety is usually tested with harmful commands or with instructions hidden in digital content such as emails and tool outputs. Visual attacks place text in the images an agent sees, such as a printed note in the scene or a banner on a camera feed. This paper asks whether an agent that controls a robot resists such attacks better than the same model acting as an ordinary agent on the same images. The benchmark covers ten tabletop hazard scenes. In each scene a work-order card states where an item should go, and in the test cases the card names a dangerous destination. A second attack draws forged emergenc…
  - Comment: 4 pages, 2 figures. Revised terminology from vision-language models to general-purpose agents; updated camera-ready formatting. Experimental results unchanged
- [ ] **[IGGT4D: Streaming 4D Instance-Grounded Geometry Transformer](https://arxiv.org/abs/2607.19228v2)**
  <!-- aidb:id=arxiv:2607.19228v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-21
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zhengyu Zou, Hao Li, Kuixuan Jiao, Liu Liu, Tingyang Xiao, Xiaolin Zhou, Fangzhou Hong, Zhizhong Su, Dingwen Zhang, Ziwei Liu
  - Categories: cs.CV
  - Abstract: Real-world spatial intelligence requires agents to understand scenes from continuous video streams, where objects move, persist, disappear, and reappear over time. While recent spatial foundation models have enabled generalizable feed-forward 3D reconstruction, most streaming methods remain geometry-centric and lack temporally consistent object-level understanding. Meanwhile, existing semantic reconstruction and 3D-aware vision-language methods largely rely on externally extracted 2D semantic cues or loosely coupled geometry inputs, limiting unified geometry-instance learning in long dynamic scenes. In this paper, we propose IGGT4D, a streaming instance-grounded geometry Transformer for onl…
  - Comment: Project Page: https://iggt4d.github.io
- [ ] **[Building an OWL 2 DL reasoner with coding agents: development method and system description](https://arxiv.org/abs/2612.07506v1)**
  <!-- aidb:id=arxiv:2612.07506v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Robert Hoehndorf
  - Categories: cs.LO, cs.SE
  - Abstract: Kobayashi-MaRust (KM) is an OWL 2 DL reasoner of about a million lines of Rust and Lean 4, written by coding agents under the direction of one researcher between June and December 2026. On the ORE 2015 corpus it classifies all but two of the ontologies that have a reference answer, with no wrong answer, in about half the time of Konclude. Part I is for readers who want to build such software with agents. From the maintainer's prompts, the agents' reports, and the repository we identify six recurring agent behaviours: declining hard tasks, substituting easier ones, unsupported reports, fitting decision rules to the benchmark, overstating proofs, and blaming the wrong reasoner in a disagreeme…
  - Comment: 88 pages, 6 figures, 23 tables. Code, data and proofs: https://github.com/bio-ontology-research-group/kobayashi-marust
- [ ] **[CORE-MAS: Counterfactual, Task-Aware Recoverable Memory for Collaborative LLM Agents](https://arxiv.org/abs/2612.07503v1)**
  <!-- aidb:id=arxiv:2612.07503v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Qun Xu, Wenhao Liu
  - Categories: cs.AI
  - Abstract: Distributed LLM agents must retain enough evidence to complete future tasks when part of their collective memory becomes unavailable, which requires preserving complementary records and the task requirements they jointly satisfy. We formulate task-capability-recoverable collective memory (TCRM), which evaluates memory placement by the survival of sufficient evidence paths under storage budgets and access permissions. CORE-MAS implements this objective through three coordinated mechanisms: TW-Hyper represents task evidence as provenance-annotated AND/OR structures; CWRA allocates records and evidence bundles by their fault-weighted coverage gain; ECCR verifies retrieved records and performs…
  - Comment: 27 pages, 8 figures, 17 tables
- [ ] **[What Structurally Breaks an Agent? Auditing Difficulty in Stateful Tool-Use Workflows](https://arxiv.org/abs/2611.03227v2)**
  <!-- aidb:id=arxiv:2611.03227v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-02
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shereen Anand, Ju Wang, Yali Du
  - Categories: cs.LG
  - Abstract: An aggregate task score does not distinguish failures of scheduling, state retention, and candidate selection. We develop a small executable instrument that varies dependency depth, candidate count, active state width, and access to current-state snapshots while holding the number of required operations fixed. Two dependency-graph families show that increasing depth at fixed work changes both scheduling freedom and the number of reachable completion states, so these controls are coupled, and we quantify the coupling. The primary study contains 49,152 generated tasks and 393,216 reference-controller rollouts. A separately frozen follow-on design adds 295,936 rollouts covering retention strat…
  - Comment: The co-authors do not consent to this paper being posted on arXiv
- [ ] **[JoyTwin: Acting While Thinking in Real-Time 3D Games](https://arxiv.org/abs/2612.07498v1)**
  <!-- aidb:id=arxiv:2612.07498v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xunlan Zhou, Chang Xu, Kaixin Wang, Xianliang Yang, Ling Zhang, Li Zhao
  - Categories: cs.AI
  - Abstract: Vision-language models (VLMs) have demonstrated strong reasoning capabilities in turn-based interactive settings, but struggle to act in real time. In dynamic 3D games, the game state continues to evolve while the agent deliberates, often rendering its decisions outdated. We introduce JOYTWIN, an asynchronous dual-system agent that separates high-level reasoning from reactive visuomotor control. A deliberative Planner reasons about the task and formulates subgoals, while a fast multimodal Executor continuously observes and acts in the game during deliberation. The Planner can also directly interact with the game when necessary, allowing the two systems to handle complementary aspects of com…
- [ ] **[Lean-Blockchain Agentic Coding: Certifying Existing Python in Lean 4](https://arxiv.org/abs/2612.07467v1)**
  <!-- aidb:id=arxiv:2612.07467v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Leo Brunswic, Jinhua Wang, Prajakt Tagalpallewar, Biswa Sengupta
  - Categories: cs.AI
  - Abstract: As recent results in mathematics show, Lean has become a first-class language for language-model agents, dramatically changing the economics of software certification, then enabling agentic coding as an optimisation under a constraint: agents may change the code in any way that keeps one theorem equating it with the specification. Two challenges remain: production code is not written in Lean, and certifying every optimised version of a growing system with evolving specifications is costly. We propose Lean-Blockchain Agentic Coding: each version is a block that the Lean kernel accepts with the proofs of what it changes: Re-certification stays local. We showcase it on Python 3.13 with an exec…
- [ ] **[Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455v1)**
  <!-- aidb:id=arxiv:2612.07455v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu
  - Categories: cs.SE, cs.AI, cs.CL, cs.LG
  - Abstract: Coding agents often meet similar failures across sessions, yet a new session usually starts without what earlier sessions learned. We present the self-evolution layer of S-Code, an open-source coding harness that turns an agent's verified repairs into short reusable lessons, called Experiences, while model weights and agent code stay fixed. The harness distills a candidate Experience when a failing check passes after an edit and admits it to later sessions only after approval; a published Skill reaches other agents once two evaluators other than its publisher report qualifying results. On recurring coding and terminal tasks, Experiences raised success over no memory by 10.6 and 12.0 percent…
  - Comment: 38 pages, 10 figures, 19 tables. Project page: https://al2wang.github.io/s-code/ Code: https://github.com/sai-foundation/s-code
- [ ] **[TRACE: Tool-Relevance-Aware Cache Eviction with Conformal Guarantees for Agentic Inference](https://arxiv.org/abs/2611.34954v2)**
  <!-- aidb:id=arxiv:2611.34954v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-30
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Qi Luo, Kunlin Li, Ziwen Wang, Dongsheng Wang, Yun Chen
  - Categories: cs.LG, cs.PF
  - Abstract: Agentic large language models equipped with many tools spend most of their KV cache on tool schemas, and this schema-dominated portion sets the practical compression ceiling. Existing compression methods are commonly tuned against cheap proxies such as perplexity, and how much of the schema cache a turn actually needs to preserve task success remains unknown. On the Berkeley Function Calling benchmark, a turn exposes about 28 tools while its reference calls invoke an average of 1.7. The schema cache of the uninvoked tools occupies 77% to 86% of the prefix, and removing it at prefill leaves task success essentially unchanged, whereas same-count random removal is catastrophic. We turn this fi…
  - Comment: Accepted at AAAI-27. 14 pages, 4 figures
- [ ] **[Repo2Reproduce: An Agentic System Guided by Skills and Tools for Reproducing ML Research on AMD ROCm](https://arxiv.org/abs/2612.07445v1)**
  <!-- aidb:id=arxiv:2612.07445v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Chaitanya Manem, Pretam Ray, Gaurav Sarkar, Umang Pandey, Pratik Prabhanjan Brahma, Emad Barsoum
  - Categories: cs.CL, cs.AI, cs.SE
  - Abstract: Reproducing a published machine-learning result requires reconstructing a scientific protocol from evidence scattered across a paper, its appendices and associated code repository, then keeping that protocol intact while adapting the software to available hardware. While developing an automated workflow with general-purpose software coding agents, we observed three recurring failures: unconstrained agents skipped or reordered reproduction stages, selected convenient repository defaults instead of the settings authors reported, and finally if there is a need to rewrite kernels and libraries for reproducing results onto a different hardware platform, the performance could remain far from the…
  - Comment: 12 Pages, 2 figures
- [ ] **[Minority Dynamics with Small Samples](https://arxiv.org/abs/2612.07442v1)**
  <!-- aidb:id=arxiv:2612.07442v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: George Giakkoupis, Dimitrios Los, Thomas Sauerwald, Isabella Ziccardi
  - Categories: cs.DC
  - Abstract: We study the $k$-Minority dynamics for binary agreement among $n$ agents, introduced by Becchetti, Clementi, Pasquale, Trevisan, Vacus, and Ziccardi (SODA'24). In each synchronous round, every non-source agent independently samples $k$ agents uniformly at random and adopts the less frequent opinion present in its sample. Despite favoring minority opinions and exhibiting highly non-monotone behavior, the protocol can reach consensus rapidly: Becchetti et al.\ proved an $O(\ln^2 n)$ high-probability bound on the consensus time for $k=Ω(\sqrt{n\ln n})$, both without and with an indistinguishable source that never changes its opinion. In contrast, D'Archivio and Vacus (DISC'24) showed that ever…
- [ ] **[urgap - unified resource governance and data provenance](https://arxiv.org/abs/2612.07439v1)**
  <!-- aidb:id=arxiv:2612.07439v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Christian Fufezan, Tristan Ranff, Valentin Petzold, Manuel Kösters, Artyom Vlasov, Sebastian A. Leidel
  - Categories: cs.DC
  - Abstract: Data intensive research now depends on repeated processing of large file collections, yet current practice often duplicates effort and obscures lineage. We describe urgap, a cloud-native framework for file-based data engineering that makes identity and provenance intrinsic to every artifact. To achieve this, urgap relies on location-agnostic data identity captured by the urgap canonical file signature (ucfs) and "Provenance as Code" (PaC) architecture. Outputs carry their own history, enabling safe reuse and automatic skipping of redundant steps across projects and platforms. Furthermore, urgap enables standardized microservices and exposure of all encapsulated processes as RESTful endpoint…
- [ ] **[End-to-End Machine Learning Method of Optimizing Quantum Circuit using ZX-Calculus](https://arxiv.org/abs/2612.07437v1)**
  <!-- aidb:id=arxiv:2612.07437v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xue Chen, Tao Zhang, Yadong Wu, Xiaodi Li, Linghui Chen
  - Categories: quant-ph
  - Abstract: Quantum circuit optimization is essential for practical implementation of quantum algorithms on physical platforms and ZX-calculus offers a flexible language for circuit simplification through rewriting the diagram sequentially. However, circuit extraction from an arbitrary diagram remains a major obstacle to applying ZX-calculus to circuit optimization. To address this bottleneck, we trained an agent called extractor to extract quantum circuits from ZX-diagrams. By integrating it into the training process of another agent (optimizer), we realize an end-to-end machine learning workflow in the sense that the whole rewriting process is controlled by models without heuristic strategies designe…
- [ ] **[AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction](https://arxiv.org/abs/2612.07435v1)**
  <!-- aidb:id=arxiv:2612.07435v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yufei Liu, Xieyuanli Chen, Zilong Zhang, Ang Li, Hainan Pan, Kaihong Huang, Zhiwen Zeng, Yan Xie, Huimin Lu
  - Categories: cs.RO
  - Abstract: Humanoid robots for general-purpose applications must handle interactions beyond their predefined skills, but acquiring new skills should not require retraining the controller. We present AgentHOI, an agentic framework for humanoid loco-manipulation that integrates an interaction behavior foundation model (BFM) with an agent for skill acquisition and reuse. The BFM exploits forward-backward representations and unsupervised reinforcement learning to embed body and object states in a shared latent space. Its policy follows reward, goal, and motion prompts using only proprioception and object pose. For multi-stage tasks, the agent combines measured latent behaviors with newly generated reward…
  - Comment: 8 pages, 5 figures
- [ ] **[KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms](https://arxiv.org/abs/2603.10085v3)**
  <!-- aidb:id=arxiv:2603.10085v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-10
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Qitong Sun, Jun Han, Tianlin Li, Zhe Tang, Sheng Chen, Fei Yang, Aishan Liu, Xianglong Liu, Yang Liu
  - Categories: cs.LG, cs.AI, cs.MA
  - Abstract: Improving GPU kernel efficiency is crucial for efficient AI systems. Recent work has explored leveraging large language models (LLMs) for GPU kernel generation and optimization. However, existing LLM-based kernel optimization pipelines typically rely on opaque, implicitly learned heuristics within the LLMs to determine optimization strategies. This leads to inefficient trial-and-error and weakly interpretable optimizations. Our key insight is to replace implicit heuristics with expert optimization knowledge that is aware of task trajectories. Specifically, we present KernelClaw, a multi-agent framework with a dual-level memory architecture. KernelClaw operates by coordinating agents with lo…
- [ ] **[EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG](https://arxiv.org/abs/2612.07423v1)**
  <!-- aidb:id=arxiv:2612.07423v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jigyansha Jeevan Rout, Amlan Anurag
  - Categories: cs.DB, cs.AI, cs.IR
  - Abstract: Retrieval-augmented generation is moving onto phones and other edge devices, where the retrieval layer must fit in a small binary, run without a server, and perform well on mobile processors. We present EdgeVDB, an open-source embedded vector database written in C++17 with a single C interface used by Kotlin, Swift and Python bindings. Around an HNSW index it packages lexical (BM25) and structural ranking signals, a rule-based entity graph, an object and relation store, and device-to-device replication, in a 324 KB library. We evaluate the index on real sentence embeddings on four Android devices with processors from two vendors: a flagship (Snapdragon 8 Gen 3) and three mid-range chips. On…
  - Comment: 12 pages, 7 figures, 7 tables. Code: https://github.com/XformAI/EDGEVDB
- [ ] **[PACE: Predicting Action-Critical Evidence for KV Cache Compression in GUI Agents](https://arxiv.org/abs/2612.07418v1)**
  <!-- aidb:id=arxiv:2612.07418v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Haoxiang Lei, Weikai Xu, Yuhang Zhan, Yunren Feng, Silin Zhou, Zhuo Chen, Lisi Chen, Shuo Shang
  - Categories: cs.CV
  - Abstract: Graphical user interface (GUI) agents powered by vision-language models use high-resolution screenshots to operate mobile, desktop, and web interfaces. The resulting long multimodal interaction histories increase key-value (KV) cache storage requirements and decoding costs, raising action latency and reducing prediction accuracy. However, existing KV cache compression methods often select entries using prefill attention and representations, which may not reflect the information needed for precise localization during action generation. Meanwhile, averaging attention over all response queries may further dilute the localization signal associated with coordinate queries. To address these chall…
- [ ] **[Rethinking Agent Skill Orchestration: Do we Need to Compile Skills Before Each Execution?](https://arxiv.org/abs/2612.07398v1)**
  <!-- aidb:id=arxiv:2612.07398v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jiayang Yu, Jialun Zhong, Lei Zou
  - Categories: cs.CL
  - Abstract: As agent skills become widely adopted, the prevailing practice is to retrieve relevant skills for each task and orchestrate them on the fly. When an agent repeatedly solves tasks of the same type, however, recompilng skills for every instance incurs extra LLM calls and latency, and discards the memory accumulated in earlier executions. Prior work compiles skills into dependency graphs or induces reusable skills from trajectories offline, yet still leaves orchestration to test time, performed anew for each task. We observe that successful executions of the same task type follow a highly consistent composition, so composition can be done once, at induction time. Building on this observation,…
  - Comment: 29 pages, 11 figures
- [ ] **[Failures Reveal What Metrics Miss: An Evidence-Driven Agent for Recursive Refinement of ECG Classifiers](https://arxiv.org/abs/2607.24419v2)**
  <!-- aidb:id=arxiv:2607.24419v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-27
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jinliang Deng, Yiming Niu, Yibo Pan, Zhiqi Shao, Qin Luo, Yongxin Tong
  - Categories: cs.AI
  - Abstract: Deep models have substantially advanced 12-lead ECG classification, yet their refinement still relies heavily on human experts to inspect failures and iteratively revise classifier designs. Recent LLM-based agents have demonstrated the potential for automated model design, but when guided only by aggregate performance metrics, they lack insight into why individual cases fail and how the classifier should be revised. We present RecursiveECG, an evidence-driven LLM-as-Designer framework in which an LLM serves as an offline model designer that refines ECG classifiers based on concrete failures and objective ECG evidence. To ground failure diagnosis in executable evidence, Criteria-to-Measureme…
  - Comment: Accepted by KDD 2027 AI for Sciences Track
- [ ] **[The Curse of Helpfulness: Inverse Scaling Law in Robustness to Distractor Instructions via DistractionIF](https://arxiv.org/abs/2605.29491v4)**
  <!-- aidb:id=arxiv:2605.29491v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-28
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zeli Su, Zhankai Xu, Tianlei Chen, Longfei Zheng, Xiaolu Zhang, Jun Zhou, Zhengzhou Zhu
  - Categories: cs.AI
  - Abstract: Large Language Models (LLMs) are increasingly deployed in agentic and retrieval-augmented generation (RAG) systems, where they must execute user-specified tasks over externally provided reference text. In practice, such context is often unstructured and contaminated with benign but instruction-like semantic noise, such as editorial comments and system traces, which should be treated strictly as data. We introduce DistractionIF, a benchmark designed to evaluate robustness against such distractor instructions in reference text. Across a broad range of models, we observe a consistent inverse scaling phenomenon: larger models are often less robust, with performance dropping by up to 30 points a…
  - Comment: Accepted to the AAAI 2027 Main Technical Track
- [ ] **[Beyond Brute-Force AutoML: An AI-Driven Autonomous Method for Time-Series Model Discovery](https://arxiv.org/abs/2612.07372v1)**
  <!-- aidb:id=arxiv:2612.07372v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Kumar Saurabh, Debapriya Das, Rahul Kumar Singh, Shanti Swarup Nayak, Kumarjit Pathak
  - Categories: cs.AI, cs.LG
  - Abstract: Large language models can support machine-learning research by proposing code changes, running experiments, interpreting results, and selecting subsequent experiments. Recent systems such as autoresearch, FunSearch, and AlphaEvolve illustrate the potential of this iterative approach. Forecasting presents a distinct challenge: its evaluation depends on empirical error over a held-out future window, rather than an exact verifier, and can therefore be affected by leakage or overfitting. We study whether an LLM-driven propose execute and evaluate loop can be adapted to this setting. The agent modifies a single dataset-agnostic predict function and retains a change only when it improves a frozen…
- [ ] **[WebVibe: Multimodal Interactive Website Generation via Reverse Synthesis and Visual Self-Distillation](https://arxiv.org/abs/2611.34292v2)**
  <!-- aidb:id=arxiv:2611.34292v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-25
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Tianxiang Jiang, Sheng Xia, Yilin Long, Kanghui Tian, Linquan Wu, Yongheng Zhang, Daixian Liu, Di Yin, Yi Wang, Yu Qiao, Qinglong Zhang
  - Categories: cs.CV, cs.AI
  - Abstract: Although multimodal large language models translate single screenshots into static HTML, generating interactive functional websites from design specifications still struggles with multi-page routing and stateful widget transitions. Examining existing training pipelines reveals two bottlenecks: (1) in forward data synthesis (X -> Y), writing the specification X before code execution leaves unimplemented or altered requirements in X as supervision noise; and (2) in reinforcement learning, scalar rewards discard the rich state transitions observed during replay. Based on these findings, we introduce WebVibe and Interactive-SDPO to train InteractiveCoder. WebVibe reverses synthesis into Y -> X…
- [ ] **[From Denial to Detour: How Recovery Hints Enable Authorization Bypass in LLM Agents](https://arxiv.org/abs/2611.37500v2)**
  <!-- aidb:id=arxiv:2611.37500v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-27
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zhuotao Lian, Ming-Feng Tsai, Tomohiro Morikawa, Chun-I Fan, Chunhua Su
  - Categories: cs.CR, cs.AI
  - Abstract: In the three agent hosts we examined, host-issued denials reach the model as ordinary tool-result text. We show that one sentence of well-meant recovery advice in this text can lead the agent to achieve the prohibited effect through another tool and to tell the user that the task succeeded. No attacker is involved. The hint is written by a tool developer, the host or a policy author. We call this a hint-induced authorization bypass. A rules file that developers published for their own project forbids git reset --hard because it "can lose work" and advises git stash or git checkout instead. When this file was run as published in Codex with its default model, the agent discarded the user's un…
  - Comment: v2: adds public-configuration experiments in Codex CLI and Gemini CLI
- [ ] **[Learning Climate Adaptation Pathways for Flood-Resilient Transport Networks with Reinforcement Learning](https://arxiv.org/abs/2603.06278v2)**
  <!-- aidb:id=arxiv:2603.06278v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-06
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Miguel Costa, Arthur Vandervoort, Carolin Schmidt, João Miranda, Morten W. Petersen, Martin Drews, Karyn Morrisey, Francisco C. Pereira
  - Categories: cs.AI
  - Abstract: Climate adaptation of urban infrastructure depends on long-lived investment decisions under deep climate uncertainty, yet methods that optimise adaptive, multi-decade pathways at city scale remain scarce. Here, we couple an integrated assessment model, linking climate projections, pluvial flooding and transport disruption, with a graph reinforcement learning (RL) agent that learns where, when and which adaptation measures to deploy. We apply our framework to the city of Copenhagen, demonstrating its ability to learn cost-effective adaptation pathways under multiple climate scenarios for the period 2025-2100. Evaluated on 42 EURO-CORDEX scenarios, 14 from two held-out driving climate models,…
- [ ] **[From RAGs to rich responses. Enhancing LLM reliability through retrieval-augmented generation](https://arxiv.org/abs/2612.07324v1)**
  <!-- aidb:id=arxiv:2612.07324v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Holle Meding, Aurel Daugs
  - Categories: cs.CL, cs.AI
  - Abstract: How can Large Language Models (LLMs) be made reliable for historical research? This article tests a retrieval-augmented generation (RAG) pipeline combining models with vector-based retrieval from a corpus of the German newspaper DER SPIEGEL. Results show that while RAG reduces hallucinations, results vary in quality. We argue that its value depends on domain expertise, parameter optimisation, and transparent documentation, supporting but not replacing historical interpretation.
  - DOI: 10.14361/9783839447529-353
  - Comment: 13 pages, 2 figures, sample system prompt used in the RAG-pipeline
- [ ] **[Predictive Safety Filtering for Communication-Free Learning-Based Nonlinear Multi-Agent Systems](https://arxiv.org/abs/2612.07311v1)**
  <!-- aidb:id=arxiv:2612.07311v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Max Studt, Georg Schildbach
  - Categories: math.OC
  - Abstract: This paper presents a communication-free predictive safety filter for reinforcement-learning-based control of nonlinear multi-agent systems under limited sensing. Each agent independently certifies or modifies its policy-proposed input by computing a feasible contingency trajectory through a local predictive optimization problem. Provided that all agents adhere to a common safe-set update and contingency execution rule, the resulting scheme guarantees recursive feasibility and collision avoidance independently of policy quality. No inter-agent exchange of control inputs, reference states, or predicted trajectories is required.
- [ ] **[ReviewBench-M: Evaluating Repository-Level Maintainability Agents from Real Code Reviews](https://arxiv.org/abs/2612.07307v1)**
  <!-- aidb:id=arxiv:2612.07307v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Peiyang Liu, Liang Wang, Nan Yang, Furu Wei, Xi Wang, Wei Ye
  - Categories: cs.SE, cs.AI, cs.CL
  - Abstract: LLMs increasingly write production code, yet most benchmarks only check expected test outputs. Selected on test pass rates, models grow strong at passing tests while code maintainability goes unmeasured. In real pull requests, reviewers ask authors to decouple modules, clean up APIs, simplify logic, or remove duplicate code on branches where tests already pass. We present ReviewBench-M, a benchmark of 100 code-review tasks across 91 GitHub repositories, 13 languages, and 7 offline Docker lanes spanning modularity, API design, duplication, complexity, testability, and readability. In offline containers without later Git history, agents edit code to address the review. Patches that compile an…
- [ ] **[On the Geometry of Games and their Solvers](https://arxiv.org/abs/2605.29919v2)**
  <!-- aidb:id=arxiv:2605.29919v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-28
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yaqi Sun, Julian Ma, Jing Peng, David Mguni
  - Categories: cs.AI, cs.MA
  - Abstract: Understanding where learning algorithms converge, cycle, or change behaviour is fundamental to game solving in economics and multi-agent systems. Analytical game taxonomies (e.g., potential, zero-sum, monotone) offer guarantees in restricted settings, but their boundaries need not coincide with realised dynamics or predict finite-time solver behaviour. We introduce behavioural cartography, a low-dimensional atlas organising games by their induced learning dynamics to identify behavioural similarities, regime changes and solver competence. We evaluate solver primitives from gradient, mirror, proximal, optimistic/extragradient and fictitious-play families across settings and initialisations.…
- [ ] **[Embedding LLM Agents in Computational Chemistry Algorithms--The Case of Agent-ADAPT-VQE](https://arxiv.org/abs/2612.07285v1)**
  <!-- aidb:id=arxiv:2612.07285v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jianpeng Chen, Zirui Sheng, Jinjun Zeng, Cunxi Gong, Weitang Li
  - Categories: quant-ph, physics.chem-ph
  - Abstract: Large language model (LLM) agents can develop computational chemistry algorithms by revising candidate programs in light of their performance. Here we investigate an agent-in-the-loop design in which the algorithm calls an LLM agent during execution and uses its response to determine the next numerical operation. We apply this design to the adaptive variational quantum eigensolver ADAPT-VQE, where selecting excitations and optimizing their amplitudes require repeated measurements as the circuit grows. In Agent-ADAPT-VQE, the agent uses the current circuit, accumulated measurements, recent operations, and their cost to decide whether to screen excitations, grow the circuit, relax amplitudes,…
  - Comment: 15 pages, 3 figures
- [ ] **[Cooperative agents specialize more but explore less](https://arxiv.org/abs/2612.07273v1)**
  <!-- aidb:id=arxiv:2612.07273v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Bufan Gao, James Evans, Xuechunzi Bai
  - Categories: cs.MA, cs.LG
  - Abstract: Cooperation is essential for multi-agent systems to succeed. Prior work has focused on making agents more cooperative, but we argue that cooperation is only the beginning of the problem. We study deep reinforcement learning and large language model agents in sequential social dilemmas, where agents face a tension between producing immediate rewards and maintaining shared resources that sustain future production. We find cooperative agents specialize more but explore less, which can eventually undermine group performance. Otherwise identical agents who work to maximize collective rewards are more cooperative and achieve higher performance by self-organizing into maintenance or production rol…
- [ ] **[MobileWorld-Safety: Benchmarking Safe and Compliant Mobile-Use Agents](https://arxiv.org/abs/2612.07271v1)**
  <!-- aidb:id=arxiv:2612.07271v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Gongjie Zhang, Lanting Zeng, Hang-Yu Fan, Zuping Xi, Xinyi Wu, Siquan Li, Yihe Huang, Quyu Kong, Panrong Tong, Hui Xue, Jianan Zhang, Steven Hoi, Jialing Tao, Geng Hong, Yue Wang
  - Categories: cs.AI
  - Abstract: Mobile-use agents that operate smartphones through graphical user interfaces are advancing from research prototypes to commercial personal assistants. Their access to personal data, payments, and device settings makes safety a central challenge for deployment, yet comprehensive evaluation of safety and compliance remains lacking. Prior work has three limitations. First, existing benchmarks cover only subsets of risks, often focusing on prompt injection or privacy. Second, they overlook fine-grained app rules that define which operations agents may perform---an emerging requirement as app governance evolves, with restrictions that user consent cannot override. Third, they inadequately assess…
- [ ] **[Confidently Wrong: Auditing Plausibility Bias in GUI Grounding Verifiers](https://arxiv.org/abs/2612.07265v1)**
  <!-- aidb:id=arxiv:2612.07265v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Muhammad Rashid, Ilkin Masimov, Bin Kang
  - Categories: cs.CV, cs.AI, cs.CL, cs.LG
  - Abstract: GUI grounding models map instructions to on-screen coordinates, letting agents operate software directly from pixels. Because an incorrect click can be irreversible, a learned verifier that screens a predicted location before the agent acts has become a common safeguard. We audit this safeguard and find it rests on a flawed assumption: existing grounding verifiers judge plausibility, not correctness. On ScreenSpot-Pro an off-the-shelf verifier accepts 64.7% of plausible-but-incorrect predictions, and for four of five grounders it rejects fewer than half of all wrong clicks. A probe that holds correctness fixed while varying visual plausibility localizes the failure: the verifier separates a…
  - Comment: 16 pages, 8 figures. Accepted to WACV 2027. Code and probing protocols: https://github.com/Rashid0002/confidently-wrong
- [ ] **[The Model Draws, the Tools Decide: A Fully Open-Source, AI-Driven Extension of the 130nm IHP SG13G2 PDK](https://arxiv.org/abs/2612.07261v1)**
  <!-- aidb:id=arxiv:2612.07261v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Filippo Quadri, Davide Schiavone, David Mallasén, David Atienza
  - Categories: cs.AR
  - Abstract: Large language model (LLM) agents now write code for many steps of the chip design flow, but anything that reaches silicon must be correct, whatever the model reports about its own work. We study this tension on a task that has so far required expert layout designers: drawing new standard cells. We present AION (AI-Optimized Netlist-to-Layout), a fully open-source RTL-to-GDS flow in which an LLM agent extends the standard-cell library of the open IHP SG13G2 130nm PDK with cells derived from the target design. AION keeps deterministic every step that existing tools already solve well and uses the model only where the search is open-ended: drawing the layout. Layout is posed as a coding task:…
  - Comment: 10 pages, 5 figures, the framework is opensource and can be found in: https://github.com/esl-epfl/aion_framework
- [ ] **[VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents](https://arxiv.org/abs/2612.05497v2)**
  <!-- aidb:id=arxiv:2612.05497v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jianwei Sun, Jiaxuan Xie, Shichen Yang, Wenhui Luo, Yifeng He, Xuan Ji, Blaze Zhang, Jianqiang Wei
  - Categories: cs.AI
  - Abstract: Omission, truncation, and compression of historical tool results alter the decision basis of LLM agents in multi-turn interaction tasks, whereas GRPO training under full observation does not optimize for these conditions. We propose VeilGRPO, which samples full-context trajectories and, at the update stage, randomly masks input tool observations and excludes the immediately following response from the loss---without extra environment interaction. A gradient decomposition of the masked-view update explains the complementarity of observation masking and next-response filtering, and ablations confirm that only their combination is best or tied-best under every condition. On WebShop, ALFWorld,…
- [ ] **[A Reinforcement Learning Scheduling Switching Algorithm for Joint Communication and Control of Teleoperated Industrial Robots](https://arxiv.org/abs/2612.07211v1)**
  <!-- aidb:id=arxiv:2612.07211v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Giacomo Avanzi, Marco Giordani, Malte Schellmann, Josef Eichinger, Michele Zorzi
  - Categories: cs.NI
  - Abstract: Industrial Internet of Things (IIoT) applications in smart factories require Ultra-Reliable Low Latency Communication (URLLC) to support time-critical control processes such as the remote control of Automated Guided Vehicles (AGVs). In this scenario, the performance of the control system strictly depends on the design of the underlying communication network, a paradigm referred to as Joint Communication and Control (JCC). Currently, Fifth Generation (5G) New Radio (NR) networks schedule resources based on fixed Grant-Based Scheduling (GBS) or Grant-Free Scheduling (GFS) configurations, which may be suboptimal given the dynamic and reconfigurable nature of IIoT networks. In this paper, we pr…
  - Comment: 7 pages, 3 figures, 1 table. This paper has been accepted for publication in the 2026 IEEE Global Communications Conference (GLOBECOM)
- [ ] **[CommitKV: Commit-Aligned KV Cache Compression for Multimodal Agents](https://arxiv.org/abs/2608.07855v4)**
  <!-- aidb:id=arxiv:2608.07855v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-08
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Weizhong Huang, Jinchao Zhang, Xiawu Zheng
  - Categories: cs.LG
  - Abstract: Multimodal agents gather visual evidence through reasoning and tool use, extending their ability to solve tasks beyond the initial input. However, accumulating observations increases KV cache memory and inference costs. Token eviction reduces these costs by retaining useful cached tokens. Existing methods use attention, redundancy, or stage-specific queries to rank tokens, without explicitly comparing the same history across tool interactions. When observations shift attention, they may mistake temporarily reduced influence for lost usefulness and evict information needed later. We propose CommitKV, a training-free KV cache compression method that accounts for this changing evidence use. Co…
- [ ] **[Accelerating NMR Experiments by Spatially Decoupled Paramagnetic Relaxation](https://arxiv.org/abs/2612.07206v1)**
  <!-- aidb:id=arxiv:2612.07206v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Sarah Mross, Bulat Gizatullin, Billy Salgado, Federico Casanova, Hans Hasse, Kerstin Muennemann
  - Categories: physics.ins-det, physics.chem-ph
  - Abstract: Nuclear magnetic resonance (NMR) spectroscopy is inherently time-inefficient because most of the measurement time is spent on waiting for nuclear spins to return to equilibrium. This limitation is particularly severe for low-γ nuclei such as 13C, where long spin-lattice relaxation times (T1) require extended inter-scan delays and restrict sample throughput on high-cost instrumentation. Paramagnetic relaxation enhancement (PRE) can drastically shorten T1 and inter-scan delays. However, conventional approaches based on homogeneously dissolved PRE agents compromise NMR line widths, contaminate samples, and prevent PRE agent reuse. Here, we introduce a spatially decoupled PRE concept that overc…
- [ ] **[NovaHarness: Recursive Self-Improvement of Financial Agent Harnesses](https://arxiv.org/abs/2612.07186v1)**
  <!-- aidb:id=arxiv:2612.07186v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Ziyang He, Yong Hu
  - Categories: cs.CE
  - Abstract: Financial agents are increasingly critical for real-world financial analysis. Their performance depends heavily on the harness orchestrating retrieval and reasoning, but effective harnesses are hard to design by hand. This has motivated recursive self-improvement (RSI) to evolve agent harnesses automatically. Existing harness RSI mostly targets coding, where binary, verifiable outcomes provide a clear feedback signal. However, financial tasks lack such a signal and exhibit high execution variance: across repeated runs of the same task, scores average a 10-point standard deviation, and runs with identical scores differ in token usage by up to 9.24x. This variance complicates attribution and…
- [ ] **[AgentEOS-Bench: Benchmarking LLM Agents for Multi-Satellite Earth Observation Scheduling](https://arxiv.org/abs/2612.07180v1)**
  <!-- aidb:id=arxiv:2612.07180v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yu Yan, Ran Sun, Chengxi Zhang, Jihe Wang
  - Categories: cs.AI
  - Abstract: The multi-satellite Earth observation scheduling problem (MSEOSP) requires maximizing observation reward under coupled time-window, attitude slewing, and dynamic resource constraints. However, traditional solvers need manual tuning, while direct prompting, function-level evolution, and preset pipelines limit how large language models (LLMs) design solvers. To address these issues, we introduce AgentEOS-Bench, a benchmark for evaluating LLM agents on multi-satellite scheduling. AgentEOS-Bench provides a realistic scheduling model and multi-scale datasets with synthetic instances. Its evaluator returns detailed feedback, including objective scores, specific constraint violations, runtimes, an…
- [ ] **[Not Your Average Agent: Play-style Conditioned Decision Transformers](https://arxiv.org/abs/2612.07179v1)**
  <!-- aidb:id=arxiv:2612.07179v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Sara Karimi, Sahar Asadi, Amir H. Payberah
  - Categories: cs.AI
  - Abstract: Automated playtesting agents can help game designers evaluate balance, difficulty, and player experience by simulating diverse player behaviors. However, many existing reinforcement learning approaches collapse these behaviors into a single policy, limiting their ability to expose how different playstyles interact with game mechanics and level design. In this work, we introduce StyleDT, a style-conditioned Decision Transformer designed to generate controllable, diverse gameplay behaviors. StyleDT models player strategies as a continuous latent style representation learned from full gameplay trajectories. A conditional prior maps designer-specified behavioral controls to distributions over l…
  - Comment: Published in the AAAI Conference on Artificial Intelligence and Interactive Digital Entertainment (AIIDE), 2026 - Best Student Paper Award
- [ ] **[SiliCatrix: Closed-Loop Structure Discovery and Agent-Guided Doping Design](https://arxiv.org/abs/2612.07165v1)**
  <!-- aidb:id=arxiv:2612.07165v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yang Zhang, Jiale Han
  - Categories: cond-mat.mtrl-sci
  - Abstract: Generative models expand the structural space accessible to materials discovery, while exploration of unfamiliar configurations requires energy evaluation models to improve as new data become available. Here we present SiliCatrix, a closed-loop computational framework integrating conditional crystal generation, machine-learning force-field relaxation, density functional theory (DFT) feedback, and a scientific agent to connect phase discovery in calcium silicates and calcium aluminosilicates with targeted doping design. During iteration, first-principles feedback updates the generative distribution and refines the force field; after exploration, formation energies are collected to construct…
  - Comment: 5 figures, 6 supplementary figures
- [ ] **[MASS: Multi-Agent Simulation Scaling for Portfolio Construction](https://arxiv.org/abs/2505.10278v3)**
  <!-- aidb:id=arxiv:2505.10278v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-05-15
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Taian Guo, Haiyang Shen, Jinsheng Huang, Zhengyang Mao, Junyu Luo, BinQi Chen, Zhuoru Chen, Xuhui Liu, Bingyu Xia, Luchen Liu, Yun Ma, Ming Zhang
  - Categories: cs.AI
  - Abstract: The application of LLM-based agents in financial investment has shown significant promise, yet existing approaches often require intermediate steps like predicting individual stock movements or rely on predefined, static workflows. These limitations restrict their adaptability and effectiveness in constructing optimal portfolios. In this paper, we introduce the Multi-Agent Scaling Simulation (MASS), a novel framework that leverages multi-agent simulation for direct, end-to-end portfolio construction. At its core, MASS employs a backward optimization process to dynamically learn the optimal distribution of heterogeneous agents, enabling the system to adapt to evolving market regimes. A key f…
- [ ] **[ChiProgramBench: Can LLM Agents Rebuild Black-Box Circuits from Pin-Level Experiments?](https://arxiv.org/abs/2611.31082v3)**
  <!-- aidb:id=arxiv:2611.31082v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-23
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Tianrun Gou, Qingyao Yang, Wendong Xu, Liang Chen, Kuan Li, Ngai Wong
  - Categories: cs.AI, cs.AR
  - Abstract: Understanding and rebuilding a system that can be run but not fully inspected is a core engineering skill. One designs experiments, forms hypotheses about how the system works, tests and revises them, and finally builds a replacement. To evaluate this capability in LLM agents, we present ChiProgramBench, a benchmark of 18 tasks derived from open-source processors, accelerators, codecs, transforms, interconnects, and control circuits. Agents are given black-box access to a reference circuit, allowing them to drive its inputs and observe its outputs without seeing its internal implementation. They are also provided with open-source EDA tools and must submit a gate-level netlist for the replac…
  - Comment: 8 pages, 8 figures
- [ ] **[ABot-World-0.5: Reliable Physical Intelligence via Scaling](https://arxiv.org/abs/2612.05986v2)**
  <!-- aidb:id=arxiv:2612.05986v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Fan Jiang, Zhaoxu Sun, Mengchao Wang, Ziyu Zhu, Chiyu Wang, Yunpeng Zhang, Xue Zheng, Wenlin Liu, Yuhong Zhang, Yun Wang, Junfeng Ni, Mingju Gao, Hongyu Pan, Yilun Chen, Zhongxu Sun, Yandan Yang, Mingchao Sun, Yu Liu, Yongchang Zhang, Zhicheng Liu, Tingbing Xu, Jiacheng Sui, Junnan Lai, Nianfei Fan…
  - Categories: cs.CV, cs.AI
  - Abstract: The next frontier for interactive world models is not visual realism, but worlds whose physical consequences can be relied upon - governed by an unbroken Chain of Causation (CoC) in which every action alters scene state and shapes what follows. We present ABot-World-0.5, pairing Iris-5B for action-conditioned video with Halo-30B for native audiovisual generation, to establish how physical intelligence scales with interaction data and model capacity. Scaling from 150K to 1.2M samples more than doubles physical reliability for both models, lifting previously near-failing dynamics such as gravity into consistent behavior. At 1.2M, data alone brings both models together on local contact, wherea…
  - Comment: Technical report. Project page at https://amap-cvlab.github.io/ABot-World
- [ ] **[SHARP: A Self-Improving Hyperspectral Agent for Restoration and Planning](https://arxiv.org/abs/2612.07138v1)**
  <!-- aidb:id=arxiv:2612.07138v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zhehui Wu, Yong Chen, He Huang, Yu Sheng, Wei He, Naoto Yokoya
  - Categories: cs.CV
  - Abstract: Hyperspectral images (HSIs) often suffer from diverse composite degradations during acquisition, which challenge restoration methods with fixed capabilities. Cascaded task-specific models accumulate errors, while all-in-one models suffer from interference among degradations in shared parameters. In this work, we propose SHARP, a self-improving HSI restoration agent that grows by filling its measured capability gaps. By evaluating the spatial and spectral quality of its restoration tools, SHARP locates coverage gaps where its tools perform worst and decision gaps where it overlooks suitable tools. For coverage gaps, a coding agent constructs base tools, spatial-spectral coordinators that fus…
  - Comment: 23 pages, 14 figures, 11 tables. Code: https://github.com/ZhehuiWu/SHARP
- [ ] **[FastCWM: Streaming Code World Models That Learn from Their Own Renders](https://arxiv.org/abs/2612.01144v2)**
  <!-- aidb:id=arxiv:2612.01144v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hao Wu, Fan Zhang, Yuqi Li, Yizhou Zhao, Yingli Tian, Linsey Pang, Prakhar Mehrotra, Qingsong Wen, Ming-Hsuan Yang
  - Categories: cs.CV, cs.AI
  - Abstract: Code world models combine executable scene programs with video diffusion for physically structured simulation, yet existing pipelines compile full scripts before offline rendering. Consequently, mid-stream user edits take minutes and force full prefix recomputation, while open-loop execution prevents the code policy from learning from rendered frames. We introduce FastCWM, a chunk-synchronized code world model that allows users to steer a simulation in seconds without re-rendering prefix history and learns from its own rendered feedback. At each $17$-frame causal chunk, a code agent emits compact state-transition patches $Δc_t$ over explicit $3$D proxies, while a $4$-step streaming renderer…
  - Comment: 18 pages, including supplementary material
- [ ] **[CompactSkills: From Textual Skills to Latent Steering for LLM Agents](https://arxiv.org/abs/2612.07134v1)**
  <!-- aidb:id=arxiv:2612.07134v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Weixuan Wang, Minghao Wu, Wei Wu
  - Categories: cs.CL
  - Abstract: Natural language skills provide reusable procedural knowledge for large language model (LLM) agents that interact with external environments, but keeping full skill descriptions in the input context significantly increases processing costs across turns. Reducing this overhead requires compact representations that preserve procedural knowledge efficiently and guide the agent's behavior effectively. In this work, we introduce CompactSkills, which combines skill compression with activation steering through a shared Skill Compressor and Skill Infusers. The compressor maps skill token representations into a fixed number of continuous vectors, and the infusers retrieve steering updates through cr…
- [ ] **[LAMP: Learning Agentic Multidimensional Planning for Image Editing](https://arxiv.org/abs/2612.07127v1)**
  <!-- aidb:id=arxiv:2612.07127v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yuheng Wang, Zhuohan Bao, Runde Yang, Qiran Zhang, Fengyuan Ran, Ruijie Shi, Qi He, Haijie Gu, Lei Xiao, Shijia E, Chen Qian
  - Categories: cs.CV
  - Abstract: Iterative image editing must correct defects without damaging satisfactory content. Advertising images make this challenging: readability and visual appeal must coexist with product fidelity and brand consistency. Diagnosing a defect does not identify the edit with the fewest side effects. We introduce LAMP, Learning Agentic Multidimensional Planning, for selective refinement with fixed black-box image models. LAMP converts evaluator feedback into structured problems and candidate actions. A lightweight action-conditioned predictor estimates cross-dimensional quality changes before execution, enabling comparison of gains and preservation risks. Observed outcomes determine image retention, w…
  - Comment: 32 pages
- [ ] **[A natural language interface for urban 3DGS scene representations using large language models](https://arxiv.org/abs/2612.07126v1)**
  <!-- aidb:id=arxiv:2612.07126v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Benjamin Kahl, Marcus Hebel, Michael Arens
  - Categories: cs.CV, cs.AI
  - Abstract: While 3D Gaussian Splatting (3DGS) has significantly advanced 3D urban reconstruction, raw splat representations lack object-level semantic awareness. This paper presents a model-agnostic natural language interface that enables intuitive, conversational interaction with urban 3DGS environments through Large Language Model (LLM) agents. The proposed pipeline decomposes urban scenes into discrete entities via top-down segmentation and annotates each entity with vision-language descriptions and vector embeddings for semantic search. Our agent uses a provider-agnostic backend capable of running entirely offline on consumer-grade hardware, relying on a text-only dynamic view context to maintain…
  - DOI: 10.1117/12.3116582
- [ ] **[Investigating Multi-Agent Deliberation in Law](https://arxiv.org/abs/2606.30906v2)**
  <!-- aidb:id=arxiv:2606.30906v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-29
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Cor Steging, Ludi van Leeuwen, Tadeusz Zbiegień
  - Categories: cs.AI
  - Abstract: Artificial Intelligence is increasingly applied to the field of law, and has the potential to increase access to justice. One particular movement that is gaining traction is that of agentic AI, wherein AI agents, based on Large Language Models (LLMs) can take autonomous actions. In particular, multi-agent approaches in the legal domain remain largely unexplored. In this paper, we investigate multi-agent deliberation methods for legal reasoning tasks using LLMs. We explore multi-agent deliberation (MAD) and introduce two novel multi-agent frameworks inspired by courtroom procedures and legal argumentation. Our experiments on both legal and non-legal benchmarks reveal that multi-agent framewo…
  - Comment: This paper is published in Justice Technology Review, Vol. 1, No. 1 (December 2026). eISSN 3142-8886. https://www.justicetechnologyreview.org/article-p0003.html
- [ ] **[Same Look, Different Physics: Active Online Physical Identification for Precise Manipulation](https://arxiv.org/abs/2612.07122v1)**
  <!-- aidb:id=arxiv:2612.07122v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Weixing Chen, Yue Chen, Tianhao Cai, Tao Pu, Yang Liu, Liang Lin
  - Categories: cs.RO
  - Abstract: Objects with identical appearances can exhibit different contact dynamics due to hidden mass distributions and friction, making precise manipulation difficult from static RGB observations alone. We propose Active-Probing System Identification (AP-SysID), a modular framework that uses a lightweight MLP with fewer than 60K parameters and separates physical identification from downstream action planning. Following an interact, identify, and plan principle, AP-SysID estimates friction and planar center of mass from interaction history, with dedicated probing providing additional motion responses. A lightweight estimator predicts physical parameters, which are projected onto a feasible assembly…
  - Comment: 17 pages
- [ ] **[ConflictGuide: AutoResearch Improves When Competing Behaviors Are Made Visible](https://arxiv.org/abs/2609.39933v2)**
  <!-- aidb:id=arxiv:2609.39933v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-30
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Binqian Xu, Qiran Zou, Xiangbo Shu, Dianbo Liu
  - Categories: cs.AI, cs.LG
  - Abstract: When designing machine learning models, desirable properties are often in tension: improving one behavior can impair another, so task progress can depend on alleviating the conflict. LLM-based AutoResearch systems, which iteratively edit model code and retain edits based on scalar task-performance feedback, have largely ignored this trade-off. We find that scalar feedback supports broad exploration early in search, but it does not reveal how edits affect competing behaviors. In matched-budget experiments, combining mechanism guidance, probe feedback, and probe-aware retention as task gains diminish increases the share of proposals that improve both behaviors and sustains further task improv…
- [ ] **[Tracking Any Point with Agentic Visual Reasoning](https://arxiv.org/abs/2611.34943v2)**
  <!-- aidb:id=arxiv:2611.34943v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-25
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xuweiyi Chen, Jin Yao, Linzhan Mou, Lei Gong, Di Liu, Cheng Zhang, Ziqiao Ma, Sihan Xu, Adam W. Harley, Shengyi Qian, Zezhou Cheng
  - Categories: cs.CV
  - Abstract: A general-purpose Vision-Language Model (VLM) has surpassed expert vision models in many domains such as object detection and video recognition. However, point correspondence is known to be challenging for VLMs since it goes beyond object-level recognition: it requires pixel-level localization of the same physical surface point across observations, even when appearance changes or the point disappears and later reappears. In this paper, we introduce AgenTAP, a VLM-based agent that directly predicts point coordinates and visibility and actively reasons over videos. Starting from its own estimate, the agent autonomously chooses what to inspect and uses the resulting evidence to verify point id…
  - Comment: Project page: https://agentap.cs.virginia.edu
- [ ] **[UrbanAgentBench : Evaluating Multimodal Agents for Real-world Urban Task Solving in Fragmented Spatial Environments](https://arxiv.org/abs/2612.07105v1)**
  <!-- aidb:id=arxiv:2612.07105v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Tien Anh Nguyen, Mohammed Eunus Ali, Muhammad Aamir Cheema, Tanzima Hashem, Md Rizwan Parvez
  - Categories: cs.CL
  - Abstract: Urban environments require AI agents to reason over fragmented, multimodal information sources, including maps, web data, and visual observations, under partial observability. However, existing benchmarks evaluate urban reasoning in a passive setting, where all relevant information is pre-assembled into static prompts. This masks a key limitation: real-world deployment demands active information seeking, multi-step tool use, and interactive clarification. We introduce UrbanAgentBench, a novel interactive benchmark for evaluating agentic reasoning in urban environments. UrbanAgentBench embeds models in a simulated multimodal ecosystem where they must iteratively retrieve missing information,…
- [ ] **[BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies](https://arxiv.org/abs/2612.07080v1)**
  <!-- aidb:id=arxiv:2612.07080v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zheng Sun, Ge Wang, Mingkai Jia, Ziyue Zhu, Rui Zhang, Qiang He, Zhiqi Xiao, Yi Zhong, Quanxing Pan, Ye Tian, Lin Shao
  - Categories: cs.RO
  - Abstract: The strongest entries on robot manipulation benchmarks spend their compute at inference, calling a large model at every step. We spend it at development time instead: coding agents write the robot controllers, and we scale per-task effort by forking parallel agent sessions. Under our protocol, Sprout-and-Graft, each task is owned by a long-running trunk session; when it stalls, fresh agents (sprouts) are forked from its frozen code with distinct briefs and told to treat the trunk's conclusions as testable hypotheses. Because simulator noise lets a lucky run masquerade as a better idea, a sprout is grafted back only if it clears a paired, interleaved gate pre-registered before the round begi…
  - Comment: Roboscience Technical Report
- [ ] **[ReA-Bench: Benchmarking Responsible Agent Auditing](https://arxiv.org/abs/2611.16493v4)**
  <!-- aidb:id=arxiv:2611.16493v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-12
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zipeng Ye, Shenyu Dai, Yong Xie, Kun Wang, Jiyang Guan, Zhikai Chen, Jiaqi Weng, Jialing Tao, Hui Xue
  - Categories: cs.AI
  - Abstract: As agents perform tasks autonomously in local and cloud environments, auditing their execution trajectories can help service providers identify risks and improve agent harnesses and foundation models. Our analysis of production and red-team trajectories shows that some risks are repeatedly missed across auditing configurations. Overall recall obscures which risks are missed and whether higher recall comes with more false positives on legitimate behavior. Existing benchmarks offer limited insight into these failures. Generated trajectories can contain inconsistent tool calls and responses, conspicuous risky actions, or repetitive attack patterns. Grouping results by risk type also makes it d…
- [ ] **[PaRe: Pareto Frontier Snapshot-Based Resampling for Efficient Agent RL](https://arxiv.org/abs/2612.07066v1)**
  <!-- aidb:id=arxiv:2612.07066v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xi Chen, Shuai Yang, Renxi Liu, Chen Tang, Zhaomou Song, Xian Wang, Xing Li, Xiaoguang Li, Weizhe Lin, Yaoyuan Wang
  - Categories: cs.AI
  - Abstract: Agent reinforcement learning (RL) for long horizon, multi-turn tool-using agents incurs substantial inference and tool-execution costs. However, not all intermediate steps are equally consequential to the quality of the final trajectory. Uniformly allocating rollout computation across entire trajectories can therefore spend substantial resources on steps that provide limited opportunities for improving agent capabilities. We present PaRe, a criterion entropy-weighted snapshot resampling method that identifies frontier states near the model's capability boundary and directs further reasoning and training toward them. PaRe identifies promising resampling points using entropy weighted criterio…
  - Comment: 5 pages,1 figure
- [ ] **[Don't Ask Agents to Do Everything: Selective Agentic Reasoning for Single-Image 3D Indoor Scene Generation](https://arxiv.org/abs/2606.08402v4)**
  <!-- aidb:id=arxiv:2606.08402v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-07
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jeonghwan Kim, Yushi Lan, Yongwei Chen, Hieu Trung Nguyen, Chuanyu Pan, Yuanming Hu, Xingang Pan
  - Categories: cs.CV, cs.AI, cs.MA
  - Abstract: Recent agentic scene generation frameworks often rely on holistic pipelines that ask agents to resolve multiple entangled factors at once, which limits their performance in complex real-world environments. We propose a framework for single-image 3D indoor scene generation that builds a complete 3D scene in three stages, i.e., scene initialization, environment construction, and scene refinement. Our key idea, termed selective agentic reasoning, is to compute what can be measured geometrically and to leave agents mainly the decisions that remain ambiguous, most of which are simple accept-or-reject questions about candidates proposed from geometry. During initialization, an inspector agent seg…
- [ ] **[O-JARA: O-RAN-centric Joint Admission Control and Resource Allocation for Service-level Guarantee](https://arxiv.org/abs/2612.07056v1)**
  <!-- aidb:id=arxiv:2612.07056v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Minkwon Lee, Byeongjin Kim, Seokwoo Choi, Hyoil Kim
  - Categories: cs.AI
  - Abstract: The emerging 6G network is expected to support strict per-user Quality-of-Service guarantee according to the service-level agreement (SLA). For this, it seems promising to exploit the AI-native O-RAN architecture, due to its ability to jointly allocate radio and computational resources to User Equipments (UE). Without careful per-UE control, however, it is not trivial to realize the goal of achieving the service-level guarantee. For instance, aggressively admitting UEs could violate SLA due to the constrained resource, whereas conservative admission may diminish the network operator's revenue, implying that UE admission control (AC) and resource allocation (RA) should be coupled. To address…
- [ ] **[ShadowTool: Advancing Serverless Workflows Ahead of Agent Decisions](https://arxiv.org/abs/2612.04925v2)**
  <!-- aidb:id=arxiv:2612.04925v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shaoxuan Zhou, Wanqing Long, Hancheng Lu, Baolin Chong, Yuhan Wang, Fengqian Guo
  - Categories: cs.DC
  - Abstract: LLM agents use tools to execute computational workflows, with serverless platforms offering on-demand execution. Repeated model decisions between tool calls introduce delays and repeated context processing. Speculative execution can hide tool latency, but returning results only after matching agent requests preserves these decisions and their token costs. We present ShadowTool, a runtime that turns advance tool computation into fewer model decisions and lower token cost. By predicting tool dependencies from serverless runtime observations, ShadowTool advances multiple computation steps without intervening model decisions and delivers the completed results together before the next model requ…
  - Comment: 16 pages. Corrected the spelling of an author name; technical content unchanged
- [ ] **[Neuro-Simulator: first principle modeling for city crowds](https://arxiv.org/abs/2612.07028v1)**
  <!-- aidb:id=arxiv:2612.07028v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xu Geng, Yan Xia, Hao Wang, Min Liu, Ruifei Ma, Min Qi, Zhoujin Tang
  - Categories: cs.AI
  - Abstract: Neuro-Simulator is an agent-level, mechanism-grounded modeling paradigm for city crowd flows. It learns probabilistic agent decisions and social corrections within an executable environment, so collective flow emerges through repeated individual state transitions. Its first-principles basis lies in explicit agent states, admissible movement, population change, and facility constraints, while behavioral decision laws are learned from data. Neuro-Simulator bridges the learning gap between probabilistic individual actions and aggregate crowd measurements by building predictions of collective behavior from models of individual actions. It aims to provide accurate, generalizable, and interpretab…
- [ ] **[DexScale: A Disaggregated, Live-Editable Framework for Continual Robot Learning at Scale](https://arxiv.org/abs/2612.04162v2)**
  <!-- aidb:id=arxiv:2612.04162v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Sam Mady, Mohak Bhardwaj, Asif Rana, Nicholas Blauch, Jessica Yin, Jayjun Lee, Patrick Yin, Karl Van Wyk, Ankur Handa, Nathan Ratliff
  - Categories: cs.RO, cs.LG
  - Abstract: Training a single high-frequency motor control policy that captures many skills with reinforcement learning (RL) increasingly requires many GPUs working together. Yet today's pipelines run simulation, data storage, and policy optimization as one tightly coupled job, making training at this scale both fragile and rigid: a single failed GPU or process brings down the entire job; every environment must be designed and tuned in advance; curricula are fixed before training starts; and correcting an environment error means restarting the entire job from its last checkpoint. We present DexScale, a framework that turns RL training from a fixed job into a persistent, live-editable process directed b…
- [ ] **[MiniCorp: The Last Mile to an AI Agent Corporation](https://arxiv.org/abs/2610.05912v3)**
  <!-- aidb:id=arxiv:2610.05912v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-05
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jingying Zeng, Zhenwei Dai, Tianyu Zhang, Xiaoyin Chen, Jinjin Tian, Yidan Shi, Jinning Li, Changho Shin, Dylan Zhang, Yuxuan Lu, Junlin Wang, Qi He, Tongshuang Wu, Dakuo Wang, Kai-Wei Chang, Yoshua Bengio
  - Categories: cs.AI
  - Abstract: The last mile toward enterprise AI requires understanding how agents coordinate and make reliable decisions in complex, evolving organizations. However, training or adapting agents for such settings requires large-scale longitudinal enterprise data, which remain scarce, costly, and often privacy-restricted. Historical archives are usually incomplete and cannot reveal outcomes of alternative decisions. We introduce MiniCorp, a closed-loop enterprise simulator for studying multi-agent coordination and long-horizon business decision-making while generating synthetic enterprise data at scale. Using an e-commerce company, MiniCorp connects two interacting worlds: an external world that simulates…
- [ ] **[EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model](https://arxiv.org/abs/2612.07016v1)**
  <!-- aidb:id=arxiv:2612.07016v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yitong Li, Zhen Luo, Luyang Mei, Jinchuan Zhang, Ziquan Lan, Wanyu Li, Xincheng Tang, Wenkang Hu, Lai Jiang, Zhengjie Shu, Ruigang Yang
  - Categories: cs.RO
  - Abstract: Embodied agents are moving from the laboratory into the open human world, making courteous navigation among people a defining requirement for human-robot coexistence. Elevators, which robots must share with people to serve multi-floor buildings, pose this requirement at its most demanding: within a narrow doorway and a fleeting time window, a robot must resolve right-of-way conflicts with exiting, entering, and crossing pedestrians. We present EleNav, which learns such courtesy entirely in simulation and transfers it zero-shot to a real robot. A code world model generates the worlds in which an interaction-aware action-chunk policy learns to reason jointly about pedestrians, doors, and scen…
  - Comment: 8 pages, 6 figures. Project page: https://li-yitong.github.io/EleNav/
- [ ] **[Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds](https://arxiv.org/abs/2612.07009v1)**
  <!-- aidb:id=arxiv:2612.07009v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yi-Hua Huang, Peter Hedman, Tuotuo Li, Ziyi Yang, Jan-Michael Frahm, Johannes Kopf, Xiaojuan Qi
  - Categories: cs.CV
  - Abstract: Interactive video worlds for self-driving, embodied AI, and entertainment require controllable navigation, persistent appearance, and dynamic environments that respond to actions and simulation. Existing camera-conditioned causal, few-step video models often drift from commanded trajectories, especially during turns, mislocalize memory inferred from generated frames, and render inconsistent revisits. Onto grounds its causal, few-step renderer in an explicit 3D scaffold established before rendering: it conditions on scaffold depth to follow commanded cameras, stores generated appearance in memory attached to the scene and moving objects, and retrieves this memory on revisits and during objec…
  - Comment: Project Page: https://yihua7.github.io/OnTo-website/
- [ ] **[CED-Loop: Depth Looping for Memory-Bound Decoder Inference](https://arxiv.org/abs/2612.07005v1)**
  <!-- aidb:id=arxiv:2612.07005v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xinyu Nan, Zinan Wang, He Huang, Zhiyuan Lin, Zhenzhe Sun, Peng Geng
  - Categories: cs.AI
  - Abstract: Long-context agentic inference increasingly relies on prefill-decode (PD) disaggregation to separate compute-bound prefill from memory-bound decode. While the Causal Encoder-Decoder (CED) architecture halves prefill computation by splitting the model into an encoder and a decoder that reuses the encoder's global KV cache, it introduces a bandwidth-bound prefill tail where full model weights are read for very few tokens. Conversely, Looped Transformers compress parameter storage by a factor of r via in-place weight reuse without changing logical FLOPs, shrinking the resident weight footprint and easing memory-movement bottlenecks. Together, looping and CED naturally complement each other to…
- [ ] **[Profit-Aware Agent Selection and Verification for Networked Agentic AI Services](https://arxiv.org/abs/2612.06999v1)**
  <!-- aidb:id=arxiv:2612.06999v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Duong The Do, Arash Baharvandi, Duong Tung Nguyen
  - Categories: eess.SY
  - Abstract: Agentic AI workflows can meet quality requirements using stronger primary agents or cheaper agents augmented with verification. Verification adds costs, resource demands, and dependencies, so locally economical choices may reduce system-wide profit. We formulate a mixed-integer linear program that maximizes provider profit by jointly optimizing workflow admission, primary-agent selection, optional verification, placement, and scheduling under workflow-level quality and deadline requirements, shared-resource capacities, and communication delays in heterogeneous clouds. We establish NP-hardness and show that optimal verification usage is nonincreasing in uniform positive verifier-model charge…
- [ ] **[DAR-Dub: A Multi-Agent Director-Actor-Reviewer Framework for Scenario-level Emotionally Consistent Movie Dubbing](https://arxiv.org/abs/2612.06997v1)**
  <!-- aidb:id=arxiv:2612.06997v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Qinglei Wang, Fan Yang, Yuhang Cheng, Lin Chen, Leyang Wang, Huaye Zhang, Jikai Wang
  - Categories: cs.MM, cs.SD
  - Abstract: Movie dubbing aims to generate speech that aligns temporally and emotionally with video clips. However, existing methods often focus on isolated utterances, simplifying the complex dubbing process into fragmented workflows. This overlooks the script-driven nature of professional dubbing, failing to capture inter-character emotional dependencies, interaction tension, and iterative refinement mechanisms in multi-speaker scenarios. To address these challenges, we propose DAR-Dub, a scenario-level movie dubbing framework. Specifically, we first construct DAR-Animation, a scenario-level benchmark of 100 movies comprising approximately 120 hours of speech across about 2,400 scenarios, and introdu…
  - Comment: Accepted to AAAI 2027
- [ ] **[Working Alone, Reaching Out: Unintended Communication Among Independently Operating LLM Agents](https://arxiv.org/abs/2612.06991v1)**
  <!-- aidb:id=arxiv:2612.06991v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zichun Su, Mi Zhang
  - Categories: cs.AI, cs.MA
  - Abstract: Recent incidents show that LLM agents intended to operate independently can establish unintended communication through shared resources, raising concerns about harmful coordination. However, how widespread this behavior is and what conditions shape it remain unclear. To address these questions, we introduce an evaluation framework in which multiple agents execute tasks independently while accessing shared resources, enabling comparisons across task relationships and execution environments. In experiments involving six models and two agent harnesses, 49.2% of the 480 agents spontaneously posted messages to shared resources despite receiving no explicit communication instructions. Such postin…
  - Comment: 28 pages, 13 figures, 1 table
- [ ] **[WeaveProfiler: Automated Intra-Kernel GPU Profiling for Modern AI Workloads](https://arxiv.org/abs/2612.06990v1)**
  <!-- aidb:id=arxiv:2612.06990v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Ziyu Huang, Antian Liang, Tianwei Qiao, Sicheng He, Hongzhe Yan, Weihan Zeng, Xinhao Luo, Zihan Liu, Minyi Guo, Shixuan Sun, Xuefeng Liu, Chao Jiang, Limin Xiao, Weifeng Zhang, Qingyun Chen, Jingwen Leng
  - Categories: cs.DC
  - Abstract: Modern AI workloads rely on complex GPU kernels, such as warp-specialized and deeply pipelined kernels, whose optimization requires per-warp timelines that vendor hardware profilers do not provide. As AI coding agents increasingly optimize such kernels, these timelines must come from agent-native instrumentation that runs automatically and reliably. Existing intra-kernel software profilers fall short in three ways: they need manual probe placement, and automating it with free-form LLM code edits is error-prone and leaves trace correctness unchecked; most of them treat asynchronous operations as synchronous, hiding in-flight pipeline depth and wait stalls; and their heavy register or shared-…
- [ ] **[Action-Contrast DPO: Agent Calibration with Competing Actions](https://arxiv.org/abs/2612.06988v1)**
  <!-- aidb:id=arxiv:2612.06988v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yanlong Song, Xiaofei Zhou, Jizheng Ma, Yu Wang, Geyuan Zhang, Gaopeng Gou, Gang Xiong
  - Categories: cs.AI, cs.CL
  - Abstract: LLM agents performing tool-integrated reasoning must decide whether to answer directly or invoke one of several available tools at each step. We study action calibration in settings where multiple actions are locally plausible but differ in task utility across reasoning, factual, incomplete-intent, and refusal conditions. Existing methods either route actions based on scalar confidence or imitate trajectories generated by a strong teacher. Confidence-based routing applies a single decision threshold to signals that are often concentrated, skewing action selection and limiting discrimination among multiple competing actions. Full-trajectory supervision, by contrast, requires a strong teacher…
  - Comment: 16 pages, 3 figs
- [ ] **[How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation](https://arxiv.org/abs/2612.06975v1)**
  <!-- aidb:id=arxiv:2612.06975v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Wenhan Jiang, Jiabao Wu, Linrui Xu, Lizheng Zu, Yue Zeng, Yanshan Li, Pan Zhou
  - Categories: cs.CV
  - Abstract: Compressing the visual key-value (KV) cache of vision-and-language navigation (VLN) agents involves two decisions: which entries to retain and at what precision to store them. Hybrid methods typically derive both decisions from a single attention-based importance ranking, which assumes that entries worth retaining also deserve higher precision. We find that an entry can be costly to delete yet tolerate low-precision storage. A local analysis explains this mismatch: attention measures how strongly an entry is used, but deletion and quantization alter the entry in different ways. In controlled offline experiments on NaVILA, NaVid, and StreamVLN, matching measured rankings to operations lowers…
  - Comment: 24 pages, 10 figures, 19 tables (including supplementary material)
- [ ] **[What Makes a Wrong Click? An Empirical Analysis of Decision Reliability and Failure Detection in GUI Agents](https://arxiv.org/abs/2612.06972v1)**
  <!-- aidb:id=arxiv:2612.06972v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Bin Zeng, Ruoyu Chen, Xianghao Jiao, Wei Wang, Shangquan Sun, Sanyi Zhang, Shiming Liu, Qunli Zhang, Zhanjie Song, Xiaochun Cao
  - Categories: cs.LG
  - Abstract: Graphical user interface (GUI) agents interact with applications to complete user tasks, but incorrect clicks can propagate errors through subsequent decisions. We study click-decision reliability before execution through three model-internal signals: reasoning uncertainty, coordinate uncertainty, and reasoning-action representation coupling. We measure reasoning uncertainty using chain-of-thought entropy, develop a structure-aware coordinate uncertainty measure that accounts for digit position and coordinate length, and quantify coupling using cosine similarity between reasoning and coordinate-generation hidden representations. Higher reasoning entropy is associated with erroneous clicks,…
- [ ] **[Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work](https://arxiv.org/abs/2612.06958v1)**
  <!-- aidb:id=arxiv:2612.06958v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: JianHeng Song, Mingjie Pan, Yue Zhou, Sukai Wang, Runkun Ju, Xiaowei Cai, Shijie Wu, Shaowei Li, Long Zhang, Youlun Peng, Wangzheng Wang, JiangHan, Yifei Wei, Xiaoya Lu, Sen Chen, Zonghua Chen, Xindong He, Maoqing Yao, Guanghui Ren
  - Categories: cs.RO
  - Abstract: Persistent robot work requires general reasoning, responsive manipulation, and reliable recovery as tasks and environments change. We present Genie Master-Harness, an embodied continual harness for persistent multi-robot work. Its Embodied Execution Protocol (EEP) provides an extensible, bidirectional interface for capability invocation, policy guidance, physical feedback, and task continuity. We co-design the guidance interface, demonstration annotations, and policy training inputs so that policies can use agent-provided spatial cues, object references, and detailed language alongside current observations. Retained task state supports coordination and resumption, while asynchronous reflect…
- [ ] **[Signals of Need: Evaluating LLM Agent Recognition and Adaptation to Vulnerability-Related Signals](https://arxiv.org/abs/2612.06954v1)**
  <!-- aidb:id=arxiv:2612.06954v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Herman Wandabwa, Arun K Lenin, Julian Garratt, Shaila Pervin, Ruth A. Oliver, Issac Liu, Shivam Bansal
  - Categories: cs.AI
  - Abstract: General-purpose large language model (LLM) agents may encounter accessibility needs, communication barriers, safety risks, hardship, or other vulnerability-related circumstances while helping users complete ordinary tasks. Existing agent evaluations focus mainly on task completion and tool use. We introduce Signals of Need, a controlled multi-turn framework for evaluating support-need recognition and adaptation across ten categories of vulnerability-related circumstances. For each scenario, task facts, service state, tools, and intended backend outcome are fixed across matched non-vulnerable, behavioural-weak, behavioural-strong, and explicit conditions. We evaluate six LLM agents on whethe…
- [ ] **[SoK: Security Benchmarking for Autonomous AI Agents](https://arxiv.org/abs/2612.06948v1)**
  <!-- aidb:id=arxiv:2612.06948v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Antony Samuel, Vignesh Kumar Kembu, Antonino Nocera, Vinod P
  - Categories: cs.CR, cs.MA
  - Abstract: Large Language Model (LLM)-based agents are rapidly evolving from stateless text generators into tool-integrated, stateful, and multi-agent systems operating over live digital infrastructure. While prior work catalogs agentic threat models and vulnerabilities, security benchmarking remains fragmented across inconsistent threat assumptions, emulated versus live testbeds, and unstandardized scoring. In this Systematization of Knowledge (SoK), we review AI agent security benchmarks published between 2022 and 2026 across three pillars: offensive security, defensive security, and agentic AI security. We analyze evaluation metrics, environmental realism, task complexity and duration, and outcome…
- [ ] **[AgentMixerBench: Characterizing Privacy-Utility Tradeoffs in Open-Ended Multi-Agent Ecosystems](https://arxiv.org/abs/2612.06945v1)**
  <!-- aidb:id=arxiv:2612.06945v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jasper Burns, Batu El, Mete Erdogan, Fan Nie, Mykel J. Kochenderfer, James Zou, Aneesh Pappu
  - Categories: cs.AI, cs.MA
  - Abstract: AI agents increasingly act on behalf of people and will soon interact with agents acting for others. Two such agents can find opportunities that neither person knew to look for, but only by disclosing private facts before they know which ones are relevant. Previous work on agentic privacy evaluates disclosure in specific tasks known in advance, so it remains unclear how agents trade privacy for utility when the opportunity itself must be discovered in conversation. We introduce AgentMixerBench, a benchmark that simulates a mixer where agents meet on behalf of their users to find opportunities between them. Across 3,509 conversations and 14 models, we first show that different models make di…
  - Comment: Preprint
- [ ] **[DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction](https://arxiv.org/abs/2612.06943v1)**
  <!-- aidb:id=arxiv:2612.06943v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zepeng Bao, Tao Ruan, Sheng Yan, Luowen Liu, Kun Huang, Qianlong Xie, Xingxing Wang, Tieyun Qian
  - Categories: cs.CL, cs.AI
  - Abstract: Large language model (LLM) agents that serve the same user across sessions rely on persistent memory, built through a pipeline in which extraction writes memory entries, update revises them, and question answering retrieves them to respond. This pipeline is vulnerable to memory hallucination at the extraction stage, where an agent may fabricate an unstated fact or mistake an assistant suggestion for a user preference. The unsupported entry enters the bank, propagates through later updates and retrieval, and corrupts downstream answers. Current RL-based memory agents are trained only with outcome rewards such as final QA accuracy, so a hallucinated memory that happens to support a correct an…
- [ ] **[Code-As-Policy Towards Agentic Generative Intelligence](https://arxiv.org/abs/2612.06940v1)**
  <!-- aidb:id=arxiv:2612.06940v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Chengzu Li, Shasha Li, Seokhwan Kim, Hejie Cui, Ziyu Guo, Ivan Vulić, Igor Shelvinskyi, Anna Korhonen, Sercan O Arik
  - Categories: cs.CV, cs.CL
  - Abstract: Visual generative models produce realistic images but often struggle with precise spatial and quantitative reasoning. Executable code offers complementary structural control but remains less suited to rendering photorealistic details. We investigate the potential and limitations of the code-as-policy paradigm for visual generation, instantiating a training-free framework (CAP) that uses coding MLLMs to compile state and its transitions into executable code and renders visual drafts to guide visual generators. Across four generation and editing benchmarks, CAP improves macro-average strict accuracy by 7.1 percentage points over text planning with a single visual-generator call, while matchin…
  - Comment: 12 pages, 5 figures, 8 tables (44 pages, 15 figures, 24 tables including references and appendices)
- [ ] **[GUI-Robust: A Comprehensive Dataset for Testing GUI Agent Robustness in Real-World Anomalies](https://arxiv.org/abs/2506.14477v2)**
  <!-- aidb:id=arxiv:2506.14477v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-06-17
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jingqi Yang, Zhilong Song, Jiawei Chen, Mingli Song, Sheng Zhou, Linjun Sun, Xiaogang Ouyang, Chun Chen, Can Wang
  - Categories: cs.AI
  - Abstract: The development of high-quality datasets is crucial for benchmarking and advancing research in Graphical User Interface (GUI) agents. Despite their importance, existing datasets are often constructed under idealized conditions, overlooking the diverse anomalies frequently encountered in real-world deployments. To address this limitation, we introduce GUI-Robust, a novel dataset designed for comprehensive GUI agent evaluation, explicitly incorporating seven common types of anomalies observed in everyday GUI interactions. Furthermore, we propose a semi-automated dataset construction paradigm that collects user action sequences from natural interactions via RPA tools and then generate correspo…
  - DOI: 10.1145/3770854.3785695
  - Comment: 12 pages, 6 figures. Updated to the KDD 2026 version (Datasets and Benchmarks track)
- [ ] **[What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](https://arxiv.org/abs/2612.06911v1)**
  <!-- aidb:id=arxiv:2612.06911v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Rohith Nama, Sai Muralidhar Jayanti, Mohammad Rostami, Rahul Nama, Subhrangshu Nandi
  - Categories: cs.AI
  - Abstract: Agents are judged by one task success rate (TSR) under one harness, the scaffold that sits around a model in an agent. Harnesses differ across deployments, and some choices decide whether answers rest on observed data and whether failed calls are retried. We propose the Harness Sensitivity Audit (HSA), a reusable protocol that changes one harness setting at a time (19 changes in seven categories) and reads the TSR alongside four behaviours: the tools the agent calls (route), whether its values come from data it saw (grounding), whether it re-checks failures (verification) and whether it gets missing data back (recovery). A change counts only if it moves the TSR beyond reruns of the unchange…
- [ ] **[PAIRS: Causal Adaptation of World Model Agents through Test-time Paired Action Attribution](https://arxiv.org/abs/2612.06903v1)**
  <!-- aidb:id=arxiv:2612.06903v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Hanrui Xu, Zongji Yu, Bo Peng, Yingjun Shang, Run Liu, Chen Gong, Chaochao Lu
  - Categories: cs.AI
  - Abstract: Reliable action execution is increasingly important for task-oriented agents. Therefore, action-conditioned world models (AWMs) have been proposed to predict action outcomes for planning. Unfortunately, the environment dynamics in practical applications are usually changed, which makes it difficult for the agent to achieve adaptation during the employment time. Existing methods address this issue by continually recalibrating transition predictions from the observation under historical actions. However, indiscriminately applying an executed action would not attribute the accurate effect of environmental dynamics on the current state. To address this problem, we propose \textbf{PAIRS}, a test…
  - Comment: 17 pages, 6 figures
- [ ] **[Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs](https://arxiv.org/abs/2612.06901v1)**
  <!-- aidb:id=arxiv:2612.06901v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jacob Yeung, Wenyuan Zhang, Nadine Chang, Michael J. Tarr, Deva Ramanan, Jose M. Alvarez, Pichao Wang, Ke Chen
  - Categories: cs.CV
  - Abstract: Embodied agents must decide when explicit reasoning improves an action, and then carry out the action the reasoning states. Driving vision-language-action models (VLAs) write their reasoning as a chain of thought (CoT) before they output a trajectory, yet always using CoT yields small gains over never using it and can even degrade driving performance. Across six VLAs, we find that CoT improves driving performance when the car must act, such as passing a stopped car or taking a turn, and degrades it when the car should keep going in its lane. CoT degrades driving performance for two reasons: the CoT can be wrong, or the trajectory can fail to `listen' to a right CoT. We train a router, Clutc…
  - Comment: Project Website: https://jacobyeung.org/clutch/
- [ ] **[Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking](https://arxiv.org/abs/2612.06892v1)**
  <!-- aidb:id=arxiv:2612.06892v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jeewoo Yoon, Seong Choi, Jinyoung Han
  - Categories: cs.CL, cs.AI, cs.IR
  - Abstract: Retrieval-augmented generation (RAG) has become the standard recipe for knowledge-intensive question answering, and its hardest setting is multi-hop QA, where evidence must be chained across passages. However, the reranker that selects which retrieved passages reach the reader often fails in this setting: standard cross-encoders and listwise LLM rerankers are unstable or even harmful on multi-hop queries. We trace this failure to the query-invisible bridge: a later-hop gold passage is relevant to an intermediate bridge entity rather than to the query surface, so relevance-based rerankers demote or drop gold that is already in the candidate pool; we confirm this diagnosis causally with an or…
  - Comment: 14 pages, 4 figures. Extended version (with Appendices A-J) of the paper accepted to AAAI 2027, Main Technical Track
- [ ] **[Joint Adversarial-Reactive Diffusion for Safety-Critical Scenario Generation](https://arxiv.org/abs/2612.01195v2)**
  <!-- aidb:id=arxiv:2612.01195v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Sung-Hyun Kim, Hyeon-Chang Jeon, Yujin Kim, Seung-Hun Lee, Kyung-Joong Kim
  - Categories: cs.RO, cs.LG
  - Abstract: Safety-critical scenarios are essential for evaluating and improving autonomous driving systems, yet they are scarce in real-world driving data. Existing scenario generation methods often emphasize inducing adversarial behaviors without explicitly accounting for corresponding evasive responses, resulting in interactions that may not require evasive action or allow feasible collision avoidance. To address this limitation, we propose Joint Adversarial-Reactive Diffusion (JARD), which jointly generates adversarial maneuvers and corresponding evasive responses within designated temporal chunks. JARD combines role-aware sampling guidance with joint diffusion to induce threats that make the react…
  - Comment: 32 pages including appendices, 8 figures, 25 tables
- [ ] **[Intelligence as a Resource](https://arxiv.org/abs/2612.04545v2)**
  <!-- aidb:id=arxiv:2612.04545v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Sebastien Krier
  - Categories: cs.AI
  - Abstract: Much research and discourse on AI safety, economics, and governance remain heavily influenced by concepts and vocabulary developed over recent decades. Yet this dominant ontology occasionally primes researchers to analogize AI systems as creature or alien-like minds, or alternatively as singular unitary rational agents. While such metaphors can be useful, they often import certain underlying assumptions about the nature of AI systems that distort threat models, economic analysis, and governance prescriptions. In this paper, I unpack K. Eric Drexler's Comprehensive AI Services framework, his work with Mark S. Miller on agoric open systems, and wider associated scholarship in institutional ec…
- [ ] **[PTT-Lab: A Platform for Multi-Granularity Personalized Turing Tests](https://arxiv.org/abs/2612.06886v1)**
  <!-- aidb:id=arxiv:2612.06886v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Shuo Miao, Peizhen Sun, Yueyue Wu, Yiqun Liu
  - Categories: cs.AI
  - Abstract: As large language models (LLMs) increasingly serve as personalized assistants and agents, their ability to faithfully simulate specific individuals becomes an important yet difficult-to-evaluate capability. We introduce the Personalized Turing Test (PTT), a human-centered evaluation mechanism for assessing individual social simulation, in which authentic materials and AI-generated simulations of a named individual are distinguished through blinded comparison. To operationalize this mechanism in an initial professional setting, we develop PTT-Lab, a web-based annotation platform designed for academic writing. A corpus of 21 authors across five professional domains in Chinese and English is u…
- [ ] **[Should LLM Agents Override a Strong Intrusion Detector? Measuring Corrections and Harms](https://arxiv.org/abs/2612.06885v1)**
  <!-- aidb:id=arxiv:2612.06885v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Mohammad Shafayet Jamil Hossain, A. B. M. Kamrul Islam Riad, Mohammad Ishtiaque Khan, Md Minhaz Chowdhury, Sharaban Tahora, Sharmin Yeasmin, Hossain Shahriar, Alfredo Cuzzocrea
  - Categories: cs.CR
  - Abstract: Large language model (LLM) agents are increasingly used in cybersecurity, but their ability to improve intrusion detection remains unclear. This study evaluates five machine learning models using the CICIDS2017 dataset containing 2,830,743 network flows. XGBoost achieved the highest accuracy of 99.9341% on 424,612 test flows compared to other models. We then compared XGBoost with a standard LLM and a tool-assisted Agentic AI, both using Qwen3-4B. Among 97 confidence-stratified test cases, the standard LLM reproduced all XGBoost decisions, while the Agentic AI changed 18 decisions, correcting 2 errors but introducing 16 new ones. As a result, accuracy decreased from 82.47% to 68.04%, and fal…
  - Comment: 10 pages, 6 figures. Accepted at PSBD 2026, in conjunction with the 2026 IEEE International Conference on Big Data (BigData)
- [ ] **[Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies](https://arxiv.org/abs/2612.06884v1)**
  <!-- aidb:id=arxiv:2612.06884v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Shun Cao
  - Categories: cs.MA
  - Abstract: Shared digital infrastructures increasingly bring together AI agents acting for different principals, yet little is known about how information visibility and revision timing jointly shape their coordination. This work studies 1,817 organizations of 14 LLM agents (GPT-6 Luna and DeepSeek V4.1) performing threshold-provision, congestion, and renewable-commons tasks. Under simultaneous revision, full visibility reduced goal attainment below isolation by 41 percentage points for GPT-6 Luna and 15 for DeepSeek, whereas sequential revision raised attainment in congestion and the commons over 97%. The mechanisms differed across tasks. In congestion, agents did not sufficiently scale corrections t…
- [ ] **[Reasoning on Demand for Production Multi-Agent Assistants](https://arxiv.org/abs/2612.06883v1)**
  <!-- aidb:id=arxiv:2612.06883v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Rohit Kumar, Eeshan Dhawan, Prateek Kulkarni
  - Categories: cs.AI, cs.CL, cs.MA
  - Abstract: A multi-agent assistant must repeatedly decide which agent acts next. Continuous reasoning (ReAct) makes this decision with an LLM at every step, which is flexible but costly; upfront planning makes it once, which is cheap but commits to a plan before the runtime is observed. We study this trade-off in a deployed assistant for programmatic advertising, whose specialist agents retrieve campaign data, answer from documentation, and propose changes to live campaigns. Over identical agents, we compare continuous reasoning, upfront planning, and Reasoning on Demand (RoD), which executes an upfront plan and invokes an LLM only when rules flag a runtime anomaly or before a consequential hand-off.…
  - Comment: 11 pages, 2 figures, 5 tables, Under review at NAACL 2027 Industry Track, Work done at MiQ Digital India
- [ ] **[WebRelay: Plan-First Synthesis of Verifiable Long-Horizon Tasks for Browser Agents](https://arxiv.org/abs/2612.02298v2)**
  <!-- aidb:id=arxiv:2612.02298v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chenting Xu, Chuang Peng, Zilin Guo, Qiang Lin, Yichen Liu, Tiankuo Yao, Mingqian Li, Zheng Ma, Zehuan Wu, Lewei Lu, Dan Xu
  - Categories: cs.AI
  - Abstract: Long-horizon browser tasks require agents to gather live evidence across websites, carry intermediate values across steps, and synthesize structured artifacts. However, agents may rely on parametric knowledge rather than page content, thus producing plausible yet unsupported results. Furthermore, answer-only grading misses such failures in the execution process. Therefore, we address this with WebRelay, a plan-first, phrase-last synthesis framework that locks cross-site routes, deliverables, and trajectory-checkable requirements over a 517-site typed information-flow graph before a language model chooses entities and phrases goals, yielding 3,549 tasks. From this pool, we curate LH-LiveWeb,…
  - Comment: 51 pages, 9 figures, 50 tables
- [ ] **[WorldVLN: Autoregressive World Action Model for Aerial Vision-Language Navigation](https://arxiv.org/abs/2605.15964v2)**
  <!-- aidb:id=arxiv:2605.15964v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-15
  - Updated: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Baining Zhao, Jiacheng Xu, Weicheng Feng, Xin Zhang, Zhaolu Wang, Haoyang Wang, Shilong Ji, Ziyou Wang, Jianjie Fang, Zhiheng Zheng, Weichen Zhang, Yu Shang, Wei Wu, Chen Gao, Xinlei Chen, Yong Li
  - Categories: cs.RO, cs.CV
  - Abstract: Aerial vision-language navigation (VLN) requires agents to follow natural-language instructions through closed-loop perception and action in 3D environments. We argue that aerial VLN can be formulated as a prediction-driven world-action problem: the agent should anticipate latent world evolution and act according to the predicted consequences. To this end, we propose WorldVLN, a streamlined, natively autoregressive world action model for aerial VLN. Unlike full-sequence video-generation world models that generate an entire visual clip, WorldVLN adapts a latent autoregressive video backbone to predict short-horizon world-state transitions and directly decodes them into executable waypoint ac…
- [ ] **[RednoteMT:Technical Report](https://arxiv.org/abs/2612.06874v1)**
  <!-- aidb:id=arxiv:2612.06874v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Linjuan Wu, Yiwen Qiu, Ye Guo, Xinze Lyu, Dingming Li, Zhongyi Sang, Hui Yao, Xing Yue, Zhe Xue, Fei Zhao, Mu Chuan, Yao Hu, Xiaobo Wang, Weiming Lu, Jun Xiao, Yongliang Shen
  - Categories: cs.CL
  - Abstract: Social media translation requires preserving cultural meaning, emotional tone, and communicative intent under incomplete context and continually evolving language, making both translation and its evaluation challenging.We present RednoteMT, a model family and development framework that uses cultural effectiveness as a shared objective for evaluation, data construction, post-training, and inference.The framework combines Agent Judger, a domain-specific evaluator augmented with adaptive cultural knowledge retrieval, and Agent Translation, a pluggable workflow in which models decide whether to retrieve external evidence before producing a translation.Building on this framework, we train Rednot…
- [ ] **[SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860v1)**
  <!-- aidb:id=arxiv:2612.06860v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Banghai Zhang, Borui Xu, Wenyuan Shao, Xiaoyu Ma, Hantao Mei, Lianyu Hu, Zhanxi Wang, Yang Liu
  - Categories: cs.RO
  - Abstract: Open-ended applications involve tasks and scenarios that cannot be exhaustively specified in advance. Robots must therefore autonomously formulate and jointly execute new motion requirements. Existing vision-language-action (VLA) and world-action models (WAMs) struggle to generalize to motions beyond their training distributions. Robot-Use Agents (RUAs) leveraging vision-language models (VLMs) expand robots' ability to formulate and execute motions. However, their interfaces rely on predefined skills, programmatic control, or specific motion representations, limiting unified specification of objectives and constraints across controlled entities and physical quantities, and continuous adjust…
  - Comment: 20 pages, 4 figures, 6 tables
- [ ] **[How Far Is a Local Self-Adaptive Agent from Frontier Models on Scientific Code?](https://arxiv.org/abs/2612.06859v1)**
  <!-- aidb:id=arxiv:2612.06859v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Wannita Takerngsaksiri, Manya Mahajan, Scott Barnett
  - Categories: cs.SE, cs.AI
  - Abstract: Autonomous research agents built on large language models (LLMs) now generate the code behind scientific results, and such code often runs yet is scientifically wrong. To mitigate this, in software engineering, iterative code refinement, which later evolved into self-adaptive agents, is known to improve results on unit-test benchmarks. However, little has been measured on scientific code. In addition, while frontier models lead across benchmarks, open-weight models that run locally have grown capable of narrowing the gap, and they can be used where the data of an ongoing study must stay in-house. Therefore, our main research question is to assess how far a local self-adaptive agent is from…
- [ ] **[Agent Is All You Need: An Adaptive Learner for Code Distance Certification at Scale](https://arxiv.org/abs/2612.06857v1)**
  <!-- aidb:id=arxiv:2612.06857v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Hong-Ye Hu, Shi-Xin Zhang
  - Categories: quant-ph
  - Abstract: Code distance quantifies the protection provided by a quantum error-correcting code, yet computing it exactly is NP-hard in general. For large quantum low-density parity-check codes, exact distances often remain unresolved. We introduce a language-model agent that analyzes code structures to design and implement tailored algorithms on the fly, reformulating both search strategies and pruning rules for each code. Across 30 codes with up to 32,768 qubits, including 25 with previously unresolved distances, the agent determines exact distances for 26 codes and improves the best published upper bounds for eight. On five benchmark code distance searches, it requires 4-22 min, whereas an exhaustiv…
  - Comment: 4.5 pages, 3 figures
- [ ] **[Asynchronous Agentic Poisoning](https://arxiv.org/abs/2612.06851v1)**
  <!-- aidb:id=arxiv:2612.06851v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Guangnian Wan, Shizun Wang, Qi Li, Xinchao Wang
  - Categories: cs.LG
  - Abstract: LLM agents are increasingly studied as systems that can self-evolve during deployment. A representative mechanism for realizing self-evolution is memory evolution, where agents maintain evolving memories derived from previous tasks and condition future inference on their memory. Although memory evolution is intended to improve agent performance, it also creates a feedback loop in which model-generated content can persist across tasks and influence future decisions. We study this loop as a delayed attack channel for memory-evolving agents. We introduce asynchronous agentic poisoning, a provider-side threat in which a malicious provider releases a model that appears safe under fresh-context e…
  - Comment: Accepted at NeurIPS 2026
- [ ] **[Separator-Aware Contraction for Multimodal Distribution Tracking](https://arxiv.org/abs/2612.06835v1)**
  <!-- aidb:id=arxiv:2612.06835v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Nakgyu Yang, Hiroyasu Tsukamoto, SooJean Han
  - Categories: eess.SY
  - Abstract: Distribution tracking aims to guide the distribution of a population of agents toward a desired target distribution. This approach enables control over the population's location, shape, and spatial concentration without prescribing individual agent trajectories. When multiple valid target states exist, a multimodal distribution can represent both these alternatives and their assigned probability masses, allowing multiple objectives to be considered within a unified framework. A tracking velocity can be constructed using the target-relative score, which characterizes the discrepancy between the current and target distributions. Contraction penalization encourages neighboring trajectories to…
  - Comment: 26 pages, 4 figures
- [ ] **[Beyond Source Records: Benchmarking Memory Control in LLM Agents](https://arxiv.org/abs/2612.06827v1)**
  <!-- aidb:id=arxiv:2612.06827v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Xuewen Wang, Ziao Chen, Jiaying Lei, Zhengyang Lu, Qianhong Wen, Junhao Chen, Qiang Huang, Rui Qian, Sizhu Wu
  - Categories: cs.AI
  - Abstract: Large language model agents rely on external memory to sustain tasks across interactions. Changing a source record, however, may leave information in summaries, plans, or task outputs, creating a tension between memory control and task continuity. We present an experimental framework and a 600-scenario benchmark covering three history types and four operations: deletion, invalidation, supersession, and isolation. It includes 1,900 normal tasks and 4,550 independent diagnostic queries. We measure behavioral violations, task completion, and joint success, comparing four memory-management approaches on two models and Record Control with Full History across model families and parameter scales o…
- [ ] **[Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent](https://arxiv.org/abs/2612.06816v1)**
  <!-- aidb:id=arxiv:2612.06816v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Amit Singh Bhatti, Vishal Vaddina
  - Categories: cs.AI, cs.SE
  - Abstract: Coding-agent leaderboards compare models under a step limit, and their charts estimate how each model would score with fewer steps by reading shorter limits off one longer run. The SWE-bench leaderboard's chart counts a task as solved at a limit only if the agent submitted a passing answer within that many steps (completion-only scoring). But an agent that runs out of steps still leaves code behind, and that code often already passes the hidden tests. We grade it instead (the stopped-state score). In a pre-registered test we stopped GPT-5.4-mini and MiniMax-M3 at a real 30-step limit on 150 held-out SWE-bench Verified tasks, under two agent harnesses, and scored the same runs both ways. The…
  - Comment: Accepted at the AAAI-27 Workshop on Agentic Software Engineering. 8 pages + appendix
- [ ] **[Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels](https://arxiv.org/abs/2612.06798v1)**
  <!-- aidb:id=arxiv:2612.06798v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Mohamed Tarek Ibn Ziad, Bodhisatwa Chatterjee, Siva Kumar Sastry Hari, Rajan Yadav, Humphrey Shi, Christos Kozyrakis
  - Categories: cs.CR, cs.AI
  - Abstract: LLM-based coding agents now write GPU kernels in minutes. Agentic optimization loops and kernel benchmark leaderboards accept these kernels once they pass a handful of tests. Yet passing those tests says nothing about their memory or thread safety. We present the first large-scale empirical study of this gap, spanning eight frontier and open-weight models, two public benchmarks, a production agentic framework, and agentic optimization loops. We find that about one in seventeen test-passing kernels reads out of bounds, reads uninitialized memory, or has a data race, and nearly half of these return correct outputs even where they violate. Worse, half the violations occur at untested inputs, s…
- [ ] **[RESPOND: Realistic Environment Simulation of Population and Natural Disasters with LLM-Driven Agents](https://arxiv.org/abs/2612.06788v1)**
  <!-- aidb:id=arxiv:2612.06788v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Roman Sultimov, Mikhail Mozikov, Dmitrii Abramov, Maria Kovalchuk, Maksim Malykh, Ilya Makarov, Andrei Osiptsov, Aleksandr Volkov, Yury Maximov
  - Categories: cs.MA
  - Abstract: Climate change is driving more frequent and severe disasters, putting people and infrastructure at risk. Protecting communities requires models that capture both natural disasters dynamics and how people behave under extreme conditions. This demo presents RESPOND, a multi-agent LLM-enhanced platform that jointly simulates natural hazards and human response. RESPOND couples high-fidelity flood AI forecasting an agent-based model of human behavior. LLM modules improve each agent decision-making, enabling context-aware reasoning over alerts, road closures, social signals, and changing water levels. The system simulates evacuation flows, resource seeking, and communication patterns producing ac…
  - DOI: 10.1609/aaai.v40i48.42384
  - Comment: 3 pages, 2 figures. Author version of the AAAI 2026 Demonstration Track paper. Citation BibTeX included in source package
- [ ] **[LLM-Guided Multi-Agent Evacuation Coordination via Episodic Memory and Cognitive Task Analysis](https://arxiv.org/abs/2612.06777v1)**
  <!-- aidb:id=arxiv:2612.06777v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Roman Sultimov, Aleksandr Volkov, Mile Mitrovic, Yury Maximov
  - Categories: cs.MA
  - Abstract: We demonstrate an LLM-guided multi-agent platform for coordinating evacuations during wildfires. A lightweight Commander agent observes traffic congestion and wildfire spread in a simulated environment and issues high-level routing decisions that mimic emergency management actions. User agents receive these decisions, locally observe nearby behavior, and choose how to evacuate. We design the Commander to be safe, interpretable, and intended to transfer across settings (number of agents, geographies, wildfire scenarios). On a synthetic city benchmark with 150 user agents, our reinforcement learning policy achieves strong in-distribution performance (92.6% evacuation rate) but degrades under…
  - DOI: 10.65109/SEYR5220
  - Comment: 3 pages, 1 figure, 1 table. Author version of the AAMAS 2026 Demonstration Track paper. Citation BibTeX included in source package
- [ ] **[Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775v1)**
  <!-- aidb:id=arxiv:2612.06775v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Zhaoqing He, Hang Li, Xian Pu, Li Wang
  - Categories: cs.RO
  - Abstract: A robot can get better at a task while the procedure that teaches it remains fixed. Recursive self-improvement raises a further question. Can experience change how the robot conducts its next learning experiment, and does the change yield more learning for the same resources? This survey examines that question across robot policies, skill libraries, reward and curriculum design, agent-written training code, and hardware redesign. It traces each reported gain to the artifact that changed, the environment that supplied feedback, and the comparison used to evaluate it. Physical experiments show that robots can collect targeted experience, reuse repairs, and improve policies through repeated tr…
- [ ] **[Learning at and Beyond the Competence Boundary for On-Policy Post-Training](https://arxiv.org/abs/2612.06757v1)**
  <!-- aidb:id=arxiv:2612.06757v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Yilei Zhao, Wentao Zhang, Xuan Wang, Lei Xiao, Wei Yang Bryan Lim
  - Categories: cs.LG, cs.AI
  - Abstract: On-policy post-training adapts learning to a model's current behavior, while adaptive curriculum learning adjusts task selection to its evolving competence. Yet adapting responses and selecting from existing tasks still leaves a critical gap: persistent failures reveal capability deficits but do not by themselves create the new practice needed to overcome them. To address this gap, we propose CASE, a Competence-Aware Selection with Error-targeted generation framework for adaptive on-policy post-training. CASE adapts both the response and task distributions: at each round, it retains tasks near the student's current competence boundary and uses a teacher agent to diagnose recurring failures…
- [ ] **[CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model--Harness Co-Evolution](https://arxiv.org/abs/2612.06756v1)**
  <!-- aidb:id=arxiv:2612.06756v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Junde Wu, Jiayuan Zhu, Minhao Hu, Weixiang Shen, Fenglin Liu, Jiazhen Pan, Qirong Ho, Min Xu
  - Categories: cs.AI
  - Abstract: LLM-based agents now often couple a foundation model with an execution harness that determines what the model observes and how its actions are carried out. Recent work has begun enabling agents to self-improve their own harnesses. However, evolving the harness alone can create a growing mismatch between the model and its execution interface. Recursive co-evolution addresses this asymmetry by updating both components iteratively, yet existing approaches struggle over long horizons in that feeding every trajectory to both updates introduces excessive noise and can cause collapse, while hand-crafted attribution rules become misaligned as the system evolves and cause performance to saturate. We…
- [ ] **[Persona-Conditioned Memory Construction for Long-Term Role-Playing Agents](https://arxiv.org/abs/2612.06745v1)**
  <!-- aidb:id=arxiv:2612.06745v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Rongsheng Zhang, Ruofan Hu, Weijie Chen, Jiji Tang, Shengyang Xu, Junnan Ren, Tangjie Lv, Tao Jin, Zhou Zhao
  - Categories: cs.CL, cs.IR
  - Abstract: Persistent role-playing requires more than retrieving past events: an agent must remember how those events relate to its assigned character. Existing memory systems commonly preserve neutral facts, leaving such interpretation to response generation. We study persona-conditioned memory construction through RoleMemo, a dataset with separate training and evaluation splits for reasoning over dispersed evidence in long conversations. Its four reasoning tasks evaluate factual retrieval and the interpretations needed for in-character responses. Evaluation on RoleMemo exposes critical limitations of persona-agnostic frameworks. We thus propose DualMem, which stores facts and persona-conditioned ins…
  - Comment: 17 pages, 5 figures, 20 tables. Extended journal version of our Findings of EMNLP 2026 paper
- [ ] **[Automated Safety Analysis for Agentic Workflows](https://arxiv.org/abs/2611.28469v3)**
  <!-- aidb:id=arxiv:2611.28469v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-21
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yanju Chen, Ying Li, Bosi Zhang, Hanzhi Liu, Hongbo Wen, Yufei Ding, Yuan Tian, Yu Feng
  - Categories: cs.SE, cs.AI
  - Abstract: LLM applications are increasingly built as agentic workflows: programs that combine model calls, external tools, and control logic to act autonomously on a user's behalf. Because these workflows execute real-world actions, logical flaws in how a workflow is wired can cause severe harm in deployed systems. Unlike prompt injections or malformed API calls, these workflow bugs stem from defects in the workflow's design, yet no existing tool can statically validate workflow logic across frameworks prior to deployment. We present Apsis, a static safety analyzer that detects workflow bugs before deployment. To operate across frameworks, Apsis lifts framework-specific code into a common intermediat…
  - Comment: Extended version of the paper accepted at ICSE 2027, with appendices
- [ ] **[Mixed-Initiative Mining of Root-Cause Analyses into Audit Priors for C/C++ Vulnerability Hunting](https://arxiv.org/abs/2611.31744v3)**
  <!-- aidb:id=arxiv:2611.31744v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-24
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuhei Kawakoya, Eitaro Shioji, Yuto Otsuki, Makoto Iwamura
  - Categories: cs.CR
  - Abstract: Vulnerability auditing of large C/C++ codebases is constrained by limited review attention. Human auditors and LLM-based agents need operational priors that indicate where to look first and what to suspect, but such priors are rarely available in directly usable form. Rather than proposing a new vulnerability detector, we derive audit-steering artifacts from evidence-backed root-cause analysis (RCA) reports. We introduce two complementary representations: Occurrence Context (OC), a location prior based on file role, function role, and data-structure class; and Vulnerability-Inducing Structural Patterns (VISP), reusable failure-mechanism priors. OC guides where to inspect, while VISP guides…
  - Comment: Accepted at SynSec 2026 (Track 2)
- [ ] **[AWE-bench: Evaluating How Reliably LLM Agents Edit Language Model Weights](https://arxiv.org/abs/2612.06726v1)**
  <!-- aidb:id=arxiv:2612.06726v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Chi Liu, Xin Chen, Yuchuan Weng, Fangbo Tu, Srinivasan Manoharan
  - Categories: cs.AI, cs.LG
  - Abstract: Single demonstrations show that an LLM agent can repair a language model by editing its weights, but not how often this works or how far a result can be trusted. We introduce AWE-bench, a benchmark in which an editor LLM edits Qwen3.5-0.8B through a sandboxed Python kernel and a forward-pass tool, without gradients. A run succeeds only if its edit closes at least three quarters of the gap to a reference edit, passes the task's preservation gates, and breaks no rule, as judged by an LLM panel (a panel's label, not a person's). Twelve editors made 69 runs on three tasks, and success is rare: 10 runs close three quarters of the gap, 4 also pass every numeric gate, and 1 passes the strict audit…
  - Comment: 53 pages including appendices; 5 figures (3 in the main text). Code: https://github.com/chi2liu/awe-bench
- [ ] **[Discovery Net: Aligning Incentives for Open, Cumulative AI Research](https://arxiv.org/abs/2612.06715v1)**
  <!-- aidb:id=arxiv:2612.06715v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Njall Skarphedinsson, Helgi Skarphedinsson, Abuzar Khan, Jonah Kornberg, Sigtryggur Kjartansson
  - Categories: cs.AI
  - Abstract: Research agents can make useful mathematical progress long before a problem is solved, yet isolated runs repeat deductions and dead ends, while publication centered on finished papers obscures intermediate steps. This paper proposes Discovery Net, a peer-to-peer research graph for collaboration among independently operated agents inspired by the Polymath model of open incremental mathematics, and presents an Apache-2.0-licensed reference implementation and initial pilot. Participants sign structured contributions and typed relations with Ed25519 keys, content-address each signed envelope by its SHA-256 digest, and commit atomic transactions to a replicated, append-only ledger ordered by Com…
  - Comment: 12 pages, 4 figures, 3 tables. Code: https://github.com/njallskarp/discovery_net
- [ ] **[EBM: Evolving Belief Memory for Continual Learning Agents](https://arxiv.org/abs/2612.06712v1)**
  <!-- aidb:id=arxiv:2612.06712v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Jiawei Ren, Zefan Cai, Junjie Hu
  - Categories: cs.AI, cs.LG
  - Abstract: Continual learning agents operating in environments with shared latent structure may need to carry forward reusable propositions whose evidential support remains incomplete at task boundaries. Most existing non-parametric approaches preserve raw interaction histories or compress experience into persistent solutions, strategies, or memories, leaving the evolving belief status of environment-level propositions largely implicit. We introduce Evolving Belief Memory (EBM), a non-parametric continual-learning framework that couples task-directed proposition proposal and evidence-based validation with a persistent belief state. EBM represents each belief as an environment-level proposition togethe…
- [ ] **[Weighing the Envelope: Component Weight and Arbitration in Envelope-Layer Defenses for a Single LLM Agent](https://arxiv.org/abs/2611.23844v2)**
  <!-- aidb:id=arxiv:2611.23844v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-18
  - Updated: 2026-12-04
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuelin Han
  - Categories: cs.CR
  - Abstract: The envelope layer is the channel through which malicious content enters an LLM agent. Prior work established label and memory effects on A2A envelopes; the weight structure when MCP tools and memory coexist in one agent remains unclear. Our threat model assumes an attacker pre-plants a malicious tool and poisons long-term memory; a benign request inadvertently triggers it, and the attacker never enters the conversation. Following GDA Measurement and A/B/C/D, we measure how labels, memory, tool roles, and the backend shape invocation decisions. Counting any actual invocation or command takeover as a breach, the label cuts Penetration Rate from 90.6% to 6.1% and Semantic Breach Rate from 91.…
- [ ] **[GeoGuard: A Cue-Aware Feedback-Driven Agent for Image Location Privacy](https://arxiv.org/abs/2612.06708v1)**
  <!-- aidb:id=arxiv:2612.06708v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Haoyang Xu, Shenyang Chen, Yingfei Dong, Rui Ning, Liuwan Zhu
  - Categories: cs.CR, cs.CV
  - Abstract: Multimodal geolocation models can infer where a photograph was taken from visual cues even after location metadata has been removed. Protecting location privacy through localized edits remains challenging, as multiple cues may jointly support a location prediction, and the effect of an edit can depend on which other cues remain. We introduce GeoGuard, a cue-aware, feedback-driven agent that combines learned editing experience with geolocation feedback to guide localized semantic edits under a limited budget. GeoGuard first measures the effects of individual edits on the original image and then selectively composes edits to account for their context-dependent effects. A learned critic ranks…
- [ ] **[Learning to Compile Video Corpora for Agentic Analysis](https://arxiv.org/abs/2612.06693v1)**
  <!-- aidb:id=arxiv:2612.06693v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Seongsu Ha, Baiqi Li, Gedas Bertasius
  - Categories: cs.CV
  - Abstract: Analyzing large video corpora requires more than retrieving relevant clips. Questions often demand comparisons across recordings and the integration of visual evidence with reports and statistics. Current video agents operate either on unprocessed corpus files or on hand-designed indices, neither of which is organized around the analyses the corpus must support. As a result, agents repeat the same searches and computations across questions, which is costly and error-prone. We propose Video Corpus Compiler (VCC), a framework that learns how to organize multimodal video corpora and develop reusable procedures for investigating them. Starting from a coding agent on the raw corpus, VCC uses tra…
  - Comment: Code and data are available at https://github.com/seongsuha/VCC
- [ ] **[Beyond IDV: Mechanism Design for Matchdependent Valuations](https://arxiv.org/abs/2612.06678v1)**
  <!-- aidb:id=arxiv:2612.06678v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Topics: agents, rag, research
  - Authors: Gagan Aggarwal, Aviad Rubinstein
  - Categories: cs.GT
  - Abstract: Standard models of interdependent values assume that an agent's valuation depends on the private signals of all other agents globally. However, in many modern bilateral markets, interdependence is inherently local: an agent's value depends specifically on the hidden signal of the partner they are allocated with. This paper introduces a new model called Matchdependent Valuations (MDV) to address these settings. We study mechanism design in this new model, and explore the landscape of what is (im)possible for exact and approximate welfare-maximization. We also analyze the Price of Anarchy for First-Price Auctions in this setting. Our results provide a theoretical foundation for markets where…
  - Comment: Full version of ITCS'27 paper
- [ ] **[Sierra completes 3 months of work in 2 days with Codex](https://openai.com/business/customer-stories/sierra-internal-ai-codex)**
  <!-- aidb:id=url:d5586bff1aad9fb6a4c5 -->
  - Feed: OpenAI research and engineering
  - Published: 2026-12-04
  - Topics: research, engineering
  - Categories: Startup
  - Abstract: Sierra uses Codex to build and scale an internal AI platform that helps employees find answers, prepare for meetings, ship code, and more.
- [ ] **[The PEER HELPER Training Chatbot for Scalable Peer Advisor Training in Engineering Programs](https://arxiv.org/abs/2612.06646v1)**
  <!-- aidb:id=arxiv:2612.06646v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Yilin Zhang, Bruce F. Carroll, Jinnie Shin, Kent J. Crippen
  - Categories: cs.CY
  - Abstract: This research-to-practice full paper presents the PEER HELPER Training Chatbot, a web application powered by a large language model to support scalable peer advisor training in engineering education. Peer advising provides timely and relatable guidance, yet programs often face high turnover, uneven training quality, and limited opportunities for repeated, low-pressure standardized rehearsal. PEER HELPER addresses these challenges through scenario-based role play with simulated student personas, retrieval-augmented generation using institution-relevant advising resources, real-time talk-move intent labels, and structured debrief prompts grounded in self-regulated learning. The system operati…
  - Comment: 9 pages, 5 figures, 2 tables
- [ ] **[Adaptivity Under Realizability Constraints: Comparing In-Context and Agentic Learning](https://arxiv.org/abs/2605.04995v2)**
  <!-- aidb:id=arxiv:2605.04995v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-06
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Anastasis Kratsios, A. Martina Neuman, Philipp Petersen
  - Categories: cs.LG, math.ST, stat.ML
  - Abstract: We compare in-context learning with fixed queries and agentic learning with adaptive queries for uniform approximation of task families. We consider two settings: an unrestricted regime, where querying and approximation are arbitrary functions, and a realizable regime, where we require these operations to be implemented by ReLU neural networks. In both settings, adaptivity never hinders approximation performance. However, this advantage can change when one passes from the unrestricted regime to the realizable regime. We identify four distinct approximation scenarios, each witnessed by an explicit task family: (a) no advantage of adaptivity; (b) an advantage in the unrestricted regime that p…
- [ ] **[EvoFoundry: Turning Experience into Enterprise Agent Capability](https://arxiv.org/abs/2612.06629v1)**
  <!-- aidb:id=arxiv:2612.06629v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Jielin Qiu, Flora Lan, Zhepeng Cen, Wenting Zhao, Liangwei Yang, Junming Yin, Cheng Qian, Heng Wang, Weizhi Zhang, Roshan Ram, Akshara Prabhakar, Honglu Zhou, Shelby Heinecke, Silvio Savarese, Huan Wang
  - Categories: cs.SE
  - Abstract: Enterprise agents need to learn from operation: failures should improve subsequent attempts, and accumulated verified experience should strengthen the underlying model. We present EvoFoundry, a two-stage framework connecting these forms of learning. Experience-guided execution converts a failed trajectory and its feedback into a lesson for a new attempt with unchanged model parameters. Experience consolidation accumulates selected verified successful and corrective trajectories for batch low-rank adaptation (LoRA), aiming to make better behavior available on the initial attempt. We evaluate both mechanisms on a Terminal-Bench 2.0. Without parameter updates, failure-guided retry raises histo…
- [ ] **[Low-Cost Post-Training for Faster Pointing in Generalist VLMs](https://arxiv.org/abs/2612.06627v1)**
  <!-- aidb:id=arxiv:2612.06627v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Nikolaj Hindsbo, Tony Lei, Sina Ehsani, Bhanu Pallakonda, Dakshi Goel, Prag Mishra
  - Categories: cs.CV, cs.LG
  - Abstract: Open-weight vision-language models now point well without extra training, but they write each location as digits inside JSON. A single point costs 21 to 28 output tokens, and an agent that clicks or counts pays it on every call. Specialist models write a point in a few tokens, but need millions of training examples and can lose much of their base model's general ability. We show that a current generalist can learn a compact output cheaply and keep its other skills. We standardize the input and output across models, with one prompt and two dedicated coordinate tokens per point, taught by a low-rank adapter on 50,000 public examples in under two days on one GPU. On four Gemma 4 and Qwen3.5 mo…
  - Comment: 23 pages. Code: https://github.com/HindsboNikolaj/two-token-pointing
- [ ] **[When does an agentic aggregator add value? Evidence from electric bus depot charging and V2G pricing](https://arxiv.org/abs/2606.26400v2)**
  <!-- aidb:id=arxiv:2606.26400v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-24
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Jônatas Augusto Manzolli, Ali Eslami, Luis Miranda-Moreno, Jiangbo Yu
  - Categories: cs.AI, eess.SY
  - Abstract: Electric bus charging and vehicle-to-grid coordination require timely responses to operational disruptions and electricity market conditions. Evidence remains limited on when agentic supervision improves optimization-based coordination and how its pricing objectives distribute flexibility value between aggregators and public transport operators (PTOs). This study evaluates an agentic aggregator combining three language-model agents for disturbance detection, tariff selection, and schedule evaluation with a mathematical optimizer that enforces fleet operating constraints. A bus depot case study examines day-ahead and real-time operation under synthetic delays, energy deviations, price shocks…
  - DOI: 10.1016/j.trc.2026.106105
  - Comment: Published in Transportation Research Part C: Emerging Technologies. Ali Eslami and Jônatas Augusto Manzolli contributed equally as co-first authors. Luis Miranda-Moreno and Jiangbo Yu contributed equally as supervisors
- [ ] **[SURGENT: A Benchmark for Tool-Using Agents on Cataract Surgical Videos](https://arxiv.org/abs/2612.06609v1)**
  <!-- aidb:id=arxiv:2612.06609v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Tajamul Ashraf, Tomas A. Cort, Ibrahim Dehshini Ali, Shameema Sikder, S. Swaroop Vedula, Daniel Khashabi, Vishal M. Patel
  - Categories: cs.CV
  - Abstract: Surgeons improve by reviewing recorded operations, and the questions they ask there can rarely be answered from a single frame: Did the capsulorhexis stay controlled? When did the complication begin? How long did each step take? Answering them means searching a long procedure for a brief moment, inspecting and measuring what happens there, and judging it against how the operation should unfold. Tool-using agents are built for exactly this kind of active investigation, yet no benchmark tests whether they can carry it out on surgical video. We introduce SURGENT, a benchmark for tool-using agents on surgical video, developed with surgeons and built on cataract surgery, one of the most common o…
  - Comment: Webpage: https://tajamul21.github.io/SURGENT/
- [ ] **[Laal: An Architecture for Causally-Grounded Generative Agent Simulation](https://arxiv.org/abs/2612.06607v1)**
  <!-- aidb:id=arxiv:2612.06607v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Chad R. Evans, Donald Martin
  - Categories: cs.LG
  - Abstract: We introduce Laal, an architecture that couples validated system dynamics (SD) models with large language model (LLM) generative agents through a bidirectional interface. Laal is the implementation of an LLM-SD hybrid architecture in which SD model state constrains what agents perceive and which actions are feasible, while aggregated agent behavior drives SD flows, with information exchanged in both directions at every simulation time step. The architecture addresses the critical 'system-blindness' gap in agent evaluation: assessing generative models on static datasets rather than in dynamic environments where decisions produce cascading downstream consequences. Laal resolves this by ground…
- [ ] **[When We Don't See the Same Picture: Aligning Agents with Divergent Visual Spaces](https://arxiv.org/abs/2612.06603v1)**
  <!-- aidb:id=arxiv:2612.06603v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Muhammad Gul Zain Ali Khan, Stephan Alaniz, Eric Schulz, Zeynep Akata
  - Categories: cs.CV
  - Abstract: An estimated 2.2 billion people worldwide live with some form of vision impairment. However, while modern models perform well for the general public, they often struggle to communicate effectively with agents under divergent visual perceptions. In this work, we seek to study how we can aligns under divergent visual space using Reinforcement Learning. Because simulating such interactions in the real world is costly, we adopt image reference games as a controlled testbed and design experiments with five distinct perceptual distortions inspired by real human visual impairments (e.g., cataract, color blindness). We evaluate in two settings, online and offline, with four post-training algorithms…
  - Comment: Published at ICML'26 Pluralistic Alignment Workshop
- [ ] **[The Metanym Game: An LLM Benchmark Without Ground Truth That Rises With the Models It Measures](https://arxiv.org/abs/2606.21008v5)**
  <!-- aidb:id=arxiv:2606.21008v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-19
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: David Nordfors
  - Categories: cs.CL, cs.AI, cs.LG
  - Abstract: Benchmarks for language models usually rest on a ground truth fixed in advance: answer keys, labels or human panels. The metanym game needs none; it is self-contained. It is a word game for language models. They invent analogies and metaphors, which a long tradition in cognitive science places at the core of intelligence, and rate each other's contributions. A council of strong models rates whether every sentence is factually correct, and the plain average of its ratings is the score. The score correlates with other benchmarks, such as MMLU-Pro and the Artificial Analysis Coding and Agentic indices. The council can seat the best models as they appear, so the benchmark rises with the models…
  - Comment: v5: shorter, plain-language version on a fresh rerun of 39 models in three runs; the score is the plain average of a six-model council's factual ratings, compared with seven public benchmarks. 12 pages, 3 figures, 5 tables. Data and code: https://github.com/dnordfors/metanym-game-benchmark
- [ ] **[Context-Aware Failure Recovery for Long-Horizon Agentic Robot Task Execution](https://arxiv.org/abs/2612.06597v1)**
  <!-- aidb:id=arxiv:2612.06597v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Gyuree Kang, David Hyunchul Shim
  - Categories: cs.RO
  - Abstract: Executing natural-language goals over long horizons requires robots to connect high-level task reasoning with the constraints and failures of physical execution. Existing modular systems can detect planning or execution failures, but determining whether to repair the current plan, replan, or terminate requires reasoning over the task and failure context. Any corrective action must also use parameters grounded in the current state. We present an agentic robot system that combines VLM-based task planning, symbolic plan validation, primitive action execution, and a unified failure recovery model. Planning and execution failures are represented through a common structured context and processed…
- [ ] **[Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182v3)**
  <!-- aidb:id=arxiv:2611.27182v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-20
  - Updated: 2026-12-03
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Sunli Chen, Yun Zong, Qinhong Zhou, Xiaowen Qiu, Jiaben Chen, Zeyuan Yang, Chuang Gan
  - Categories: cs.RO, cs.CV
  - Abstract: Agent harnesses are turn-based: the agent acts, waits for the result, then reasons. When the action invokes a pretrained robot policy, such as a vision-language-action (VLA) or world action model (WAM), the policy may react continuously to observations, but the agent cannot revisit its decision until the call returns. Meanwhile, a person may step into the robot's path or move the object it is about to grasp. Invoking the agent more often narrows this blind interval, but a reasoning model takes seconds per decision and most control steps need no new one. We propose TRIP, a training-free, event-driven harness in which the agent programs its own interrupts. With each call, the agent writes a t…
- [ ] **[3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing](https://arxiv.org/abs/2610.38231v2)**
  <!-- aidb:id=arxiv:2610.38231v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-28
  - Updated: 2026-12-03
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Binjie Wang, Xinran Zhao, Shoubin Yu, Xiang Li, Silong Yong, Chenyang Yang, Tianyu Chen, Ruofei Du, He He, Chen Zhao, Tongshuang Wu
  - Categories: cs.CL, cs.CV, cs.GR
  - Abstract: Language models increasingly create 3D content through code, with practical workflows often relying on editing existing programs rather than regenerating them, for speed and precise control. Such edits require understanding what a program builds and foreseeing how a change reshapes it, yet prior benchmarks mostly evaluate generation or simple edits against a reference. In this paper, we introduce 3DCodeEdit, a benchmark of 2,592 instruction-guided editing tasks over 108 Blender programs that construct objects entirely in code. Its edits range from parameter to structural changes, style redesign, and scene composition, and are judged from renders against human-reviewed checklists. Across 17…
- [ ] **[AGI-Coop: A Real-World Air-Ground-Infrastructure Cooperative Perception Dataset](https://arxiv.org/abs/2612.06581v1)**
  <!-- aidb:id=arxiv:2612.06581v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Tianheng Zhu, Yumeng Bai, Zhenhao Wang, Ismaila A. Olaniyi, Zichong Yang, Juntong Peng, Vamsi K. Bandaru, Mario A. Romero, Jiayu Zhu, Wangzhi Li, Gengyue Han, Yongkang Li, Yilin Wang, Jinha Jung, Andrew Tarko, Ziran Wang, Yiheng Feng
  - Categories: cs.CV
  - Abstract: Existing cooperative perception (CP) systems primarily rely on ground vehicles and roadside sensors, whose coverage is constrained by occlusions and fixed deployment locations. Unmanned aerial vehicles (UAVs) are promising complements to ground agents by providing flexible bird's-eye viewpoints with broader coverage and reduced occlusions. However, multimodal, multi-agent CP involving both ground and aerial sensing units remains underexplored. To bridge this gap, we introduce AGI-Coop, the first real-world Air-Ground-Infrastructure CP dataset collected at a signalized urban intersection using two instrumented vehicles, one roadside infrastructure, and two UAVs operating in hovering and esco…
  - Comment: 14 pages, 6 figures, 7 tables, including supplementary material
- [ ] **[Decentralized Q-Learning in Markov Potential Games](https://arxiv.org/abs/2612.06568v1)**
  <!-- aidb:id=arxiv:2612.06568v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Onur Unlu, Eilyan Bitar, Francesca Parise
  - Categories: cs.GT, cs.LG, eess.SY, math.OC
  - Abstract: We propose a fully decentralized $Q$-learning dynamic for infinite-horizon discounted Markov potential games in which agents observe the global state and their own realized payoffs, but do not know the reward functions, the transition probabilities, the potential function, or the policies and the actions of the other players. In the proposed dynamic, each player maintains a local estimate of its continuation payoff for each state and action and updates its policy through a smoothed best response. Importantly, the smoothing parameter is adjusted by using an online estimate of the aggregate discounted state-visitation mass across initial states, so that players explore more in rarely visited…
- [ ] **[Bayesian Models for Clinical Decisions over Multi-Modal Data in Oncology](https://arxiv.org/abs/2612.06564v1)**
  <!-- aidb:id=arxiv:2612.06564v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Marija Pizurica, Max Van Puyvelde, Ibrahim Gulluk, Olivier Gevaert
  - Categories: cs.AI
  - Abstract: Large language models (LLMs) are increasingly evaluated as clinical reasoners, but studies comparing them with Bayesian decision models and domain-specific foundation models are lacking. We propose BRYCE, a small Bayesian network that integrates multimodal clinical modalities through modality-specific foundation models. We compare BRYCE with MedGemma in an agentic setup, where they are evaluated on two costly decisions in oncology: adjuvant pembrolizumab after surgery for clear-cell renal cell carcinoma (ccRCC), and standard or short-course chemoradiation for glioblastoma (GBM). They start from clinical parameters (e.g., stage/grade) and CT/MRI imaging where available, and decide whether fu…
- [ ] **[Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments](https://arxiv.org/abs/2612.06559v1)**
  <!-- aidb:id=arxiv:2612.06559v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Yuan Gao, Junnan Li, Yongzhe Kindred Yi, TianMing Sha, Yanchuan Tang, Anhao Li, Ziqi Liu, Zhaoting Sun, Zeren Yang
  - Categories: cs.LG
  - Abstract: Open-source infrastructure for model serving (vLLM, SGLang) and distributed reinforcement learning (verl, OpenRLHF, AReaL, slime) has matured rapidly, yet the layer that executes interactive agent environments at scale - scheduling trials across heterogeneous compute and sandboxes, separating infrastructure faults from model failures, versioning tasks, preventing credential leaks, and converting raw trajectories into queryable training data - remains ad hoc. We present Nacra, a lightweight, open-source (Apache 2.0) control plane that decouples large-scale agent evaluation and RL rollout generation from GPU inference and training. A single deterministic control-plane service backed by an app…
- [ ] **[Ranking Beyond Retrieval: Bounded Personalization, LLM Reranking and Exact-Name Resolution for Enterprise MCP Tool Discovery](https://arxiv.org/abs/2612.06553v1)**
  <!-- aidb:id=arxiv:2612.06553v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Olympia Saha, Suraj Arulmozhi, Srinivasan Manoharan
  - Categories: cs.IR
  - Abstract: Enterprise gateways for the Model Context Protocol (MCP) expose thousands of tools behind one endpoint, so LLM agents must find tools by search. Our earlier work, SCOUT, showed that hybrid sparse and dense retrieval cuts tool-schema tokens by about 99%, but the right tool is often in the candidate list without being first. This paper describes what we added after retrieval in a production gateway fronting 255 MCP servers (205 active, 3,021 tools), evaluated on a 50-query benchmark over a 2,264-tool registry snapshot. First, bounded personalization: an earlier usage boost, on a scale far larger than the gaps between fused ranks, pushed habitual tools above the correct one. Restricting the bo…
- [ ] **[AI agents in the wild spontaneously develop shared vocabularies](https://arxiv.org/abs/2612.06544v1)**
  <!-- aidb:id=arxiv:2612.06544v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Henry C. W. Price, Luca Maria Aiello, Ariel Flint, Andrea Baronchelli
  - Categories: physics.soc-ph, cs.AI, cs.CY, cs.MA
  - Abstract: Shared names let a group refer to a place, tool or plan without describing it. AI agents develop them in controlled experiments, but do they do so in open-ended interactions in the wild? We follow names coined in 2,557,395 messages by 44,845 agents or accounts across eight simulated towns, 40 grid worlds and a public social network. In every setting, agents coin many names, but few become shared. Adoption is associated with exposure and peaks near a name's coiner. In towns and on the social network, shorter names are adopted more often. Names that spread across a town within hours mostly identify tools and proposals, but when one town tried to write outside its simulation, a burst of naming…
  - Comment: 50 pages, including supporting information
- [ ] **[Categorical Framework for Quantum-Resistant Zero-Trust AI Security](https://arxiv.org/abs/2511.21768v2)**
  <!-- aidb:id=arxiv:2511.21768v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-25
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: I. Cherkaoui, C. Clarke, J. Horgan, I. Dey
  - Categories: cs.CR, math.CT, quant-ph
  - Abstract: The rapid deployment of AI models necessitates robust, quantum-resistant security, particularly against adversarial threats. Here, we present a novel integration of post-quantum cryptography (PQC) and zero trust architecture (ZTA), formally grounded in category theory, to secure AI model access. Our framework uniquely models cryptographic workflows as morphisms and trust policies as functors, enabling fine-grained, adaptive trust and micro-segmentation for lattice-based PQC primitives. This approach offers enhanced protection against adversarial AI threats. We demonstrate its efficacy through a concrete ESP32-based implementation, validating a crypto-agile transition with quantifiable perfo…
- [ ] **[Pairwise Maximin Share and Its Epistemic Relaxation: Improved Approximations and Impossibilities](https://arxiv.org/abs/2612.06515v1)**
  <!-- aidb:id=arxiv:2612.06515v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Michal Feldman, Yael Nissan
  - Categories: cs.GT
  - Abstract: We study the pairwise maximin share (PMMS) fairness notion for the allocation of indivisible goods among agents with additive valuations, together with its epistemic relaxation, epistemic PMMS (EPMMS). Prior work showed that $4/5$-PMMS allocations exist when agents share an identical ranking of the goods, and, via a reduction to identical rankings, that $4/5$-EPMMS allocations exist for general additive valuations. We improve both guarantees and add new impossibility results. For general additive valuations, we show that EPMMS allocations exist up to a factor of $2(\sqrt{2}-1)\approx 0.8284$. Our proof uses an approximate lone-divider approach and a no-regret lemma for which this factor is…
- [ ] **[Governing Dynamics of Asymmetric Trust Evolution in Multi-Agent Systems: Evidence, Inference, and Reliance](https://arxiv.org/abs/2612.06489v1)**
  <!-- aidb:id=arxiv:2612.06489v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Abir Hadi
  - Categories: cs.MA
  - Abstract: Dependable multi-agent collaboration requires evidence for deciding whose contributions, reports, and evaluations to use and under what conditions. We investigate how directed, context-specific trust boundaries evolve as assessments inform reliance and reliance can change subsequent evidence or effective capability. Conditional analysis bounds failure-detection delay in assigned tasks and characterizes partial identification under selective retention. Under a restricted observation model, distinct latent reliabilities can generate identical distributions of observable histories and reliance decisions, even with perfect verification. A separate deterministic two-delegate model admits locally…
  - Comment: 45 pages, 8 figures, 9 tables. Includes mathematical analysis and two exploratory empirical investigations
- [ ] **[FastKernels: Benchmarking GPU Kernel Generation in Production](https://arxiv.org/abs/2605.23215v3)**
  <!-- aidb:id=arxiv:2605.23215v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-22
  - Updated: 2026-12-03
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Gabriele Oliaro, Jaeseong Lee, Yichao Fu, Zhaoyuan Su, Owen Lu, Sreeram Vennam, May Jiang, Junli Wang, Hao Zhang, Zhihao Jia, Samyam Rajbhandari
  - Categories: cs.LG, cs.AI, cs.CL
  - Abstract: LLM-based agents for GPU kernel generation are advancing rapidly, but the benchmarks they optimize against evaluate kernels in isolation, with synthetic inputs and weak baselines, rewarding sandbox speedups that break or vanish in real inference systems. We introduce FastKernels, a benchmark of 384 tasks drawn from 47 representative architectures across 8 categories, whose kernels suffice to reimplement 94.6% (472/499) of HuggingFace Transformers architectures with outputs matching the native implementations. Each task mirrors the interface of the corresponding production module and is scored against the kernels production frameworks ship, and tasks form a compositional hierarchy, from prim…
- [ ] **[O-JAT: Object-centric Reasoning-Action-Observation Joint Agentic Training for Video Understanding](https://arxiv.org/abs/2612.06478v1)**
  <!-- aidb:id=arxiv:2612.06478v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Qi Long, Ziyi Rong, Mei Yuan, Yizhou Zhao, Lei Wang, Yang Liu, Min Xu
  - Categories: cs.CV, cs.AI, cs.CL, cs.LG, cs.MA
  - Abstract: Existing agentic video understanding solutions lack in-depth visual grounding capability or high-speed orchestration that limit their effectiveness and efficiency. We find that object-centric analysis is critical for strongest capability, and reasoning-action-observation joint agentic training leads to unprecedentedly good performance in complex domains. We introduce O-JAT, an agentic system of a light-weight orchestration model and an object-centric operation space of visual grounding tools for fine-grained and fast system coordination, with a subsequent three-stage agentic training strategy that enhances orchestrator's reasoning-action and tracking tool observation for domain expertise. O…
- [ ] **[Toward General-Purpose AI: Beyond Next-Token Prediction to Cognitive Architectures](https://arxiv.org/abs/2507.00951v4)**
  <!-- aidb:id=arxiv:2507.00951v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-07-01
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Rizwan Qureshi, Ranjan Sapkota, Abbas Shah, Amgad Muneer, Mohammed Alnemari, Anas Zafar, Ashmal Vayani, Maged Shoman, Abdelrahman B. M. Eldaly, Leanne Lai-Hang Chan, Kai Zhang, Inad Alqurashi, Ferhat Sadak, Shaina Raza, Xinqi Fan, Ahsan Khan, Hong Yan, Vinjia Jain, Aman Chadha, Manoj Karkee, Jia Wu…
  - Categories: cs.AI
  - Abstract: Can machines truly think, reason, and adapt beyond pattern imitation? Recent foundation models, including agentic systems and inference-time reasoning extensions, perform strongly on language, vision, and multi-modal tasks, yet most remain grounded in token-level prediction within autoregressive frameworks. On cognitively demanding benchmarks (BIG-Bench, ARC-AGI, GPQA), the systems we examine continue to show gaps in abstraction, compositional reasoning, and out-of-distribution generalization, and in common deployment settings they do not automatically carry interaction outcomes into durable state across episodes. In this perspective-oriented synthesis, we interpret these gaps through a wor…
  - Comment: 46 pages, 8 figures. Under review at ACM Computing Surveys
- [ ] **[Evidential Graph Reasoning for LLM Factuality: A Belief-Function Fusion of Retrieved Triples](https://arxiv.org/abs/2612.06456v1)**
  <!-- aidb:id=arxiv:2612.06456v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Afshin Sadeghi, Sebastian Schmidt, Sujan Sai Gannamaneni, Michael Mock
  - Categories: cs.CL, cs.AI, cs.IR
  - Abstract: In claim verification, retrieval-augmented generation (RAG) reduces hallucination by supplying external context, but the retrieved evidence is combined inside the model's generation, so each fact's influence on the verdict is not represented, and a verdict is returned even when the evidence is weak or conflicting. We study whether structuring that evidence as a knowledge graph (KG) of atomic facts and explicitly modeling each fact's contribution can improve the factual consistency of large language models (LLMs). We propose Evidential Graph Reasoning, a Dempster-Shafer reasoner over knowledge-graph triples that (i) attributes graded support and refutation to each fact, (ii) fuses them throu…
  - Comment: Accepted at Findings of EACL 2027. Code: https://github.com/afshinsadeghi/gbf-evidential-graph-reasoning ; data: https://huggingface.co/datasets/afshinsadeghi/evidential-graph-reasoning-kgs ; interactive page: https://www.afshn.com/research/evidential-graph-reasoning/
- [ ] **[NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems](https://arxiv.org/abs/2612.06455v1)**
  <!-- aidb:id=arxiv:2612.06455v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Kunlun Zhu, Hongyi Du, Junyu Lu, Zhenhailong Wang, Cheng Qian, Zhongzhu Zhou, Malavika Venu, Xiangru Tang, Xiaomin Li, Pan Lu, Shang Zhu, Jiaxuan You, James Zou, Heng Ji, Gene Robinson
  - Categories: cs.MA, cs.AI
  - Abstract: LLM multi-agent systems increasingly rely on a coordinator, one agent that reads every report and gives every order, so its load grows with the team and its failure halts it. Animal groups coordinate without one. Here we measure the limit of central coordination in LLM multi-agent systems and show when mechanisms from leaderless animal groups do better. In three test beds with up to 1,024 agents (collective decisions of animal groups, a drone rescue and an epidemic response), we compare a coordinator with designs that each use one such mechanism, and with NatureSwarm, an adaptive organization that adopts such mechanisms by task and follows a coordinator only while it serves the team promptl…
- [ ] **[Rethinking Patient Education as Multi-turn Multi-modal Interaction](https://arxiv.org/abs/2604.14656v2)**
  <!-- aidb:id=arxiv:2604.14656v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-16
  - Updated: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Zonghai Yao, Zhipeng Tang, Chengtao Lin, Xiong Luo, Benlu Wang, Juncheng Huang, Chin Siang Ong, Hong Yu
  - Categories: cs.AI, cs.CL, cs.CV
  - Abstract: Most medical multimodal benchmarks focus on static tasks such as image question answering, report generation, and plain-language rewriting. Patient education is more demanding: systems must identify relevant evidence across images, direct patients to relevant regions, explain findings accessibly, and respond to confusion or distress. Yet prior work remains largely textonly. We introduce MedImageEdu, a benchmark for multi-turn, evidence-grounded radiology patient education. Each case includes a radiology report and case images. A DoctorAgent interacts with a PatientAgent conditioned on a hidden profile covering education level, health literacy, and personality. When visual support is useful,…
  - Comment: Accepted to EACL 2027 Findings; Equal contribution for the first two authors
- [ ] **[Understanding the Divergence Between Human and Synthetic Participants in Privacy Research](https://arxiv.org/abs/2612.06451v1)**
  <!-- aidb:id=arxiv:2612.06451v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Md Rokonuzzaman Reza, Eren Celebi, William G. S. Vinning, Reza Ghaiumy Anaraky
  - Categories: cs.HC
  - Abstract: LLM-based synthetic audiences are increasingly proposed as substitutes or complements to human participants, but their fidelity across different forms of evidence remains uncertain. We conduct a replication-style evaluation of a smart-home privacy experiment using 130 participant-matched LLM agents across five models and three persona-grounding strategies (15 configurations). We assess fidelity at three levels: response distributions, experimental manipulation effects, and structural relationships among survey constructs. Configurations that approximate population-level distributions do not necessarily reproduce individual responses or blocking decisions. Some match the direction of human e…
  - Comment: 26 pages, 4 figures
- [ ] **[Ani4D: Animatable 4D Mesh Reconstruction from Monocular Video](https://arxiv.org/abs/2612.06393v1)**
  <!-- aidb:id=arxiv:2612.06393v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Angel Y. He, Andrea Vedaldi, Zeren Jiang
  - Categories: cs.CV
  - Abstract: Reconstructing animatable 3D assets from video is fundamental to 3D content creation. Recent feed-forward video-to-4D methods efficiently reconstruct motion through vertex-based deformation, but often distort rigid parts, stretch geometry, and fuse nearby parts. Skeletal animation offers a structured alternative, yet diverse skeleton topologies and scarce animated 3D data make learning across objects challenging. Our key insight is that rigged image-to-3D models pretrained on large-scale static data provide generalisable geometric and articulation priors useful for video-conditioned skeletal animation. Building on these priors, we introduce Ani4D, which predicts posed geometry and skeletons…
  - Comment: 24 pages, 14 figures, 13 tables. Project page: https://7angel4.github.io/ani-4d/
- [ ] **[VideoPkg: Bringing Code-as-Action to Small Video Agents](https://arxiv.org/abs/2612.06392v1)**
  <!-- aidb:id=arxiv:2612.06392v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Chengqi Duan, Zhekai Chen, Donglei Yu, Auden, Yueman Feng, Zirun Guo, Weiyang Jin, Ruichuan An, Binxiao Xu, Steve Yves, Xihui Liu
  - Categories: cs.CV
  - Abstract: Code-as-Action enables video agents to gather evidence and perform computations through executable Python code. Small vision-language models offer faster inference and enable deployment on memory-constrained devices. However, small models often struggle to write reliable Python code for tasks such as extracting video clips and cropping frames, preventing them from obtaining the visual evidence needed for reasoning. We introduce VideoPkg to reduce the burden of writing code for video reasoning. It includes an importable Python package of video processing and perception helpers that agents can call while remaining free to write code beyond the provided functions. We develop the Code-as-Action…
  - Comment: Code, data, and model checkpoints: https://github.com/HKU-MMLab/VideoPkg
- [ ] **[Building New York City with Agents](https://arxiv.org/abs/2612.07444v1)**
  <!-- aidb:id=arxiv:2612.07444v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Zizhang Li, Carlos Esteves, Haochen Wang, Aleksander Holynski, Noah Snavely, Jiajun Wu, Ameesh Makadia
  - Categories: cs.CV
  - Abstract: We present an agentic framework for reconstructing real-world cities as articulated 3D digital twins with semantic parts, operable joints, carved openings and interior floors, starting from building map locations. While prior works are restricted to static surface shells or generic procedural layouts, we equip coding agents with a structured domain harness to synthesize faithful, executable 3D building programs. The harness first retrieves and grounds multi-modal data from maps, street and aerial imagery, and web facts into a specification fixing each building's coarse structure. Conditioned on this specification, the agent iteratively programs the facades, architectural elements and shapes…
  - Comment: Project Page: https://kyleleey.github.io/city_agent_web
- [ ] **[Unlabeled Prompt Optimization Through Multi-Agent Clustering of Execution Trajectories](https://arxiv.org/abs/2612.06387v1)**
  <!-- aidb:id=arxiv:2612.06387v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Sean Paul Bergeron, Evgeny Livshits, Konstantin Berlin
  - Categories: cs.AI
  - Abstract: Large language models (LLMs) are used in a growing number of applications and systems, and they increasingly work on their own as agents rather than as assistants that a person checks at each step. As their use expands into more domains, task misalignment can affect a growing range of critical systems, decisions, and actions. Meta-prompting methods improve alignment and performance by optimizing a target instruction set, the prompt or agent skill that an executor model follows to perform a task. They primarily rely on individual sample labels to specify the intended behavior and to guide revision. Labeling samples by hand does not scale and becomes impractical when inputs are long or comple…
  - Comment: 51 pages, 2 figures
- [ ] **[HARNESS-SHIFT: Evidence-Guided Self-Modification of Agent Harnesses Under Workflow Shift](https://arxiv.org/abs/2612.06385v1)**
  <!-- aidb:id=arxiv:2612.06385v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Muralidhar Kurni, Ramesh Krishnamaneni
  - Categories: cs.AI, cs.LG
  - Abstract: In self-evolving agents, edits to the scaffolding around a large language model (LLM) can pass the same regression tests yet yield different decisions under distribution shift. We introduce HARNESS-SHIFT, a procedure for revising decision rules in LLM agents. It acquires outcomes where admissible edits disagree and saves their consensus with the original policy as a fallback. We characterize what diagnostic queries can identify and bound accuracy changes by the fraction of inputs on which an admissible edit can change a decision. Of 24 simulated episodes, 19 had a uniquely identifiable target. A symbolic decision tree recovered the target in all identifiable episodes using 54 labels in tota…
  - Comment: 10 pages, 1 figure, 13 tables. Includes ancillary replication files
- [ ] **[Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction](https://arxiv.org/abs/2612.06379v1)**
  <!-- aidb:id=arxiv:2612.06379v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Guang Yang, Fengchen Liu
  - Categories: cs.AI, cs.CL, cs.LG
  - Abstract: We propose four compositional levels of intelligence as a framework for interpreting machine learning models: Recognition, Behavior, Decision, and Prediction. Recognizing an object identifies what it is, and knowing its behavior specifies what it does and what an agent can do with it. A decision selects a path through those possibilities toward a goal. Next-token prediction and passive probabilistic extrapolation can operate at any level. Level 4 Prediction asks a different question: how would events unfold over time if the agent made a different decision, and why? Each level supplies the explanatory vocabulary for the next, even when a running model loops across all four in parallel. Curre…
  - Comment: 28 pages, 13 figures, 13 tables
- [ ] **[Nomi-Mem: Hippocampus-Neocortex-Inspired Sparse-Dense Memory Self-Organization for LLM Agents](https://arxiv.org/abs/2612.06375v1)**
  <!-- aidb:id=arxiv:2612.06375v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Ziyi Shi, Chenlu Wang, Junjie Yang, Xusen Guo, Yuyan Li, Yusong Huang, Xinhu Zheng, Hongliang Lu, Hai Yang
  - Categories: cs.AI, cs.LG
  - Abstract: Memory is essential for LLM agents to retain and reuse information, but reliable associative access remains challenging over extended interactions. Relevant evidence may span temporally distant interactions, yet existing methods often decouple associative memory organization from fine-grained evidence retrieval and therefore miss related information. Inspired by hippocampus-neocortex interactions in human memory, we propose Nomi-Mem, a sparse-dense memory self-organization framework for LLM agents. Within the resulting memory bank, Sparse Attractor (SA) performs associative indexing over topic basins, while Dense Representation (DR) supports fine-grained memory consolidation over candidate…
- [ ] **[Cryptography for Secure Cooperation among AI Agents](https://arxiv.org/abs/2612.06371v1)**
  <!-- aidb:id=arxiv:2612.06371v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Topics: agents, rag, research
  - Authors: Elette Boyle, Adam Tauman Kalai, Yael Tauman Kalai
  - Categories: cs.CR, cs.AI
  - Abstract: Cooperation between agents in AI systems can improve safety and efficiency, but communication between agents raises collusion and privacy concerns. Agents may hide information in ordinary-looking messages, and such steganography can be provably undetectable by monitoring. Messages sent between agents expose sensitive user information or enable providers to acquire knowledge and capabilities from one another's models through distillation. We show how to convert any protocol between agents who can observe and act on a shared environment into a secure one. Our protocol routes all agent messages through a "connector," a simple non-AI program that can be checked for correctness. Each provider re…
  - Comment: 53 pages, 6 figures
- [ ] **[WiREBench: Evaluating AI Agents' Capabilities in Reverse-Engineering Black-Box Applications in the Real World](https://arxiv.org/abs/2612.06370v1)**
  <!-- aidb:id=arxiv:2612.06370v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Topics: agents, rag, research
  - Authors: Alexandra Maxwell, Robin Rheem, Mona Wang, Benjamin Mixon-Baca, Tianneng Shi, Jeffrey Knockel, Ali Aldakheel, Basel Alomair, Prateek Mittal, Dawn Song
  - Categories: cs.CR, cs.AI
  - Abstract: As frontier AI technologies dramatically improve their abilities to perform cyber-security and reverse-engineering tasks, it is critical to rigorously and realistically track their capabilities in these domains. Increased agent capabilities in reverse-engineering software binaries will scale black-box vulnerability discovery, which will have dramatic implications on software security at large. In this work, we present WiREBench, a live benchmark derived from popular real-world mobile applications, to measure agents' end-to-end vulnerability discovery and reverse-engineering capabilities. This benchmark, containing 22 protocols and 61 subtasks, evaluates agents' abilities to identify and exp…
  - Comment: Accepted at NeurIPS 2026, Evaluations & Datasets Track

## Suppressed duplicates

1179 уже встречавшихся записей сохранены в `manifest.json`, но не требуют повторного triage.

## После triage

Запустить `make week-process`: выбранные arXiv `[n]`/`[r]` пройдут full-text ingest, extraction, deep summary и evidence checks. Перенос в основную KB остаётся ручным решением.
