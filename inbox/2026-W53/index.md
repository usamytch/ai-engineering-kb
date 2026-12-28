# Weekly discovery — 2026-W53

> Это очередь решений, а не склад статей. Полные HTML/PDF/TeX скачиваются только для `[n]` и `[r]`.
>
> `[d]` drop · `[w]` watch · `[n]` deep note · `[r]` deep review · `[x]` обработано.

Сгенерировано: 2026-12-28T16:54:19+00:00

Период по дате обновления или публикации (UTC): 2026-12-20T16:54:19.199918+00:00 → 2026-12-28T16:54:19.199918+00:00.
Покрытие: обход завершён в границах источников, указанных в manifest.json. Кандидатов после дедупликации: 605; повторов: 638.

## Кандидаты

- [ ] **[Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini)**
  <!-- aidb:id=url:626a9cf1fa76876d35b8 -->
  - Feed: Google DeepMind blog
  - Published: 2026-12-27
  - Topics: research, agents
- [ ] **[v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)**
  <!-- aidb:id=url:c65fdced01abb5267a56 -->
  - Feed: vLLM releases
  - Published: 2026-12-25
  - Topics: inference, production
  - Authors: khluu
  - Abstract: # v0.36.0 ## Highlights This release features 1,055 commits from 427 contributors (107 new)! * **New models & multimodal support**: Qwen4 MoE across NVIDIA, AMD ROCm, and Intel XPU with RedHat NVFP4 and DGX Spark recipes (#71659, #71866, #60650, #74366); Amazon-FMR Ergo on NVIDIA and AMD MI350X/MI355X with Hopper Humming MXFP4xBlockFP8, fused QK-norm/RoPE/KV-insert, and specialized decode (#71117, #71232, #72370, #72928, #72980, #73069); Molmo3 multimodal (#73788); Cohere Transcribe 2.0 and Sirocco-ASR-v1 (#73094, #71707); SigLIP2 NaFlex embeddings (#72034, #74548); Alpamayo 2 Edge (#67585); OmniEVIE-4B (#71616); Kanana-2-v-decide (#68878) and NemotronForDecision (#69723); Inkling 2 Small o…
- [ ] **[Rethinking Scene Graphs in the Foundation Model Era: From Visual Relations to World-State Abstractions](https://arxiv.org/abs/2612.41457v1)**
  <!-- aidb:id=arxiv:2612.41457v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Shengqiong Wu, Michael Ying Yang, Long Chen, Angela Dai, Ranjay Krishna, Hao Fei
  - Categories: cs.CV
  - Abstract: Scene graphs were introduced to describe the objects in an image and the relations between them. Researchers have since extended them to environments observed from many viewpoints, to scenes that change over time, and to states over which embodied agents plan and act. Multimodal foundation models are trained to answer questions about objects, their attributes, and their relations without explicit scene graphs, so it is not evident when an explicit scene graph is worth building. This survey examines that question for scene graphs extracted at test time to reason or act, and for those used in training. We study scene graphs of images, text, videos, 3D scenes, and 4D sequences, how they repres…
  - Comment: 74 pages, 29 figures, 13 tables. Project page: https://scene-graph.github.io/survey/
- [ ] **[RSIBench: Can AI Agents Improve Their Own Harnesses?](https://arxiv.org/abs/2612.41450v1)**
  <!-- aidb:id=arxiv:2612.41450v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuxuan Zhang, Haoxiang Cao, Weicheng Gu, Weichu Xie, Hao Zhang, Yiwen Xie, Zhishang Xiang, Junwen Miao, Dingjie Song, Zining Huang, Liya Zhu, Jiarong Liang, Cong Wei, Rui-Jie Zhu, Ruoxi Ning, Haohang Huang, Xuan Lu, Wenlong Deng, Jingzhe Ding, Yifu Luo, Zehao Jin, Zelin Zhao, Hao Yu, Shukai Liu, Si…
  - Categories: cs.CL
  - Abstract: Recursive self-improvement (RSI) rests on a simple loop: an AI system improves itself, and each updated version repeats the process. As agent harnesses increasingly shape how language models use context, tools, and feedback, evolving those harnesses offers a plausible near-term way to realize this loop. But can today's agents improve their own harnesses? Do these gains generalize to unseen tasks? Which harness changes help? To answer these questions, we introduce RSIBench, a benchmark that tests whether agents can improve their own harnesses. At each round, an agent uses task trajectories to revise its open-source Pi harness, while the model weights remain fixed. If a harness revision impro…
  - Comment: Project page: https://rsigym.org/
- [ ] **[CARROT: A Learned Cost-Constrained Retrieval Optimization System for RAG](https://arxiv.org/abs/2411.00744v3)**
  <!-- aidb:id=arxiv:2411.00744v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2024-11-01
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ziting Wang, Haitao Yuan, Wei Dong, Gao Cong, Feifei Li
  - Categories: cs.DB, cs.CL, cs.IR
  - Abstract: Large Language Models (LLMs) have demonstrated impressive ability in generation and reasoning tasks but struggle with handling up-to-date knowledge, leading to inaccuracies or hallucinations. Retrieval-Augmented Generation (RAG) mitigates this by retrieving and incorporating external knowledge into input prompts. In particular, due to LLMs' context window limitations and long-context hallucinations, only the most relevant "chunks" are retrieved. However, current RAG systems face three key challenges: (1) chunks are often retrieved independently without considering their relationships, such as redundancy and ordering; (2) the utility of chunks is non-monotonic, as adding more chunks can degr…
- [ ] **[RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents](https://arxiv.org/abs/2612.41437v1)**
  <!-- aidb:id=arxiv:2612.41437v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhexuan Xu, Yuchen Yan, Zuojun Li, Ke Cheng, Changwei Peng, Hao Lin, Chunyang Zhu, Zhen Guo, Zhanpeng Huang, Ranwen Jia, Caizimu Shen, Jialin Zhang, Xu Fu, Lei Ke, Zhijun Chen, Yanghao Li, Wenhao Tang, Wenbo Li, Yinuo Chen, Qi Yao, Ke Yang, Weiyang Wang, Shengbang Liu, Yufan Chen, Haoyang Yu, Tianl…
  - Categories: cs.RO, cs.AI
  - Abstract: Recent advances in robot-use agents (RUAs) show that vision-language models can learn manipulation via online reinforcement learning (RL) without costly teacher demonstrations. Yet scaling tasks within a single simulator still shares one physical model; training across simulators introduces variations in appearance, dynamics, and embodiment that complicate exploration and training, but can improve generalization. We introduce RUA-R1, a generalist RUA trained from Qwen3.8-27B via online RL alone across 13,890 scenarios spanning seven simulators, five physics engines, and ten robot embodiments. To support learning at this scale, RUA-Harness enables cross-embodiment exploration through 3D geom…
  - Comment: 45 pages, 16 figures, 16 tables. Project page: https://rua-r1.github.io ; Code: https://github.com/RLinf/RLinf/tree/reproduce/rua-r1 ; Model: https://huggingface.co/RLinf/RUA-R1
- [ ] **[Ramulus: A Multi-Agent System for Sustained Research, from First Idea to Closure](https://arxiv.org/abs/2612.41435v1)**
  <!-- aidb:id=arxiv:2612.41435v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Guanlin Mo, Kangke Cheng, Hu Ding
  - Categories: cs.AI
  - Abstract: Hard research problems are solved over the long term. A question is posed, partial results accumulate over years, and the line of research ends only when the question is closed. Agents built on large language models can now prove research-level theorems, but one agent covers only a short part of such a line: its judgment degrades over a long session, and its work ends with the session. Here we present Ramulus, a multi-agent system for sustained research. Ramulus keeps each line of research in a tree of claims that an ordinary program maintains, so the research continues from one agent to the next and from one campaign to the next. Ramulus determined the worst-case stretch factor of planar D…
  - Comment: 28 pages, 10 figures, 4 tables. Code and proofs: https://github.com/MoGuanlin/Ramulus
- [ ] **[ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies](https://arxiv.org/abs/2612.41434v1)**
  <!-- aidb:id=arxiv:2612.41434v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Sooyoung Kim, Nicolas Dickenmann, Sai Haneesh Allu, Daniel Wu, Jack Xu, Ankit Goyal
  - Categories: cs.RO
  - Abstract: Recent work shows that agents based on large language models can act as robot policies that plan movements and adapt them through visual feedback. These results use robots with parallel grippers, and it remains unclear whether the approach extends to dexterous manipulation, where an agent must coordinate multiple joints across the arms, hands and torso. We present ProDigi, an agentic policy for bimanual dexterous manipulation. In a one-time preparation phase, before it sees any task, ProDigi uses a robot model, camera calibration and basic motion-checking tools to write and test its own code for perception, motion planning and grasping. During a task, it plans each second of motion for all…
  - Comment: 18 pages, 11 figures, 5 tables. Technical report. First three authors contributed equally
- [ ] **[From Imagining Questions to Imagining Tools: Building Executable World Models for Simulation Question Answering](https://arxiv.org/abs/2612.35255v2)**
  <!-- aidb:id=arxiv:2612.35255v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ashraf Abdul-Muumin, Yuxin Zi, Kaushik Roy
  - Categories: cs.AI, cs.SE
  - Abstract: In simulation question answering, an agent can often infer which dynamics to compute from the question itself. We ask how an agent should prepare an executable world model when it must choose its tools before the question arrives. We study two uses of imagination. An agent imagines questions about an observed scenario to select existing tools, then uses those questions to specify and implement computations it believes are missing. We compare four acquisition policies on 990 questions across four simulated environments. With fallback prediction available, selecting tools by development frequency yields the highest accuracy in all twelve model--environment comparisons. Of 3,158 proposed tools…
- [ ] **[Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict](https://arxiv.org/abs/2612.39754v2)**
  <!-- aidb:id=arxiv:2612.39754v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: JiHyuk Byun, Jungmyung Wi, Geewook Kim
  - Categories: cs.AI
  - Abstract: Web agents now book, buy, and post for users on real websites, but doing everything a user asks can harm other people. Booking five restaurants for a user who will visit only one leaves four tables empty, while just refusing the request leaves the user with none. How much to do depends on the service, so an agent must follow the policy of its operator. We call this ability controllability, and existing benchmarks rarely measure it on live web services. We introduce H$^2$WA, a benchmark of 283 tasks on 15 live websites, in English and Korean, where helpfulness to the user and harmlessness to others can conflict. Without a policy, all ten models we test tend to do more than the user needs. A…
  - Comment: 26 pages, 12 figures, 17 tables. v2: updated metrics and results. Project page: https://jihyuk-byun.github.io/h2wa/
- [ ] **[Finite Groups have no Nontrivial Periodic Automorphism Towers](https://arxiv.org/abs/2612.41408v1)**
  <!-- aidb:id=arxiv:2612.41408v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Hazel Mak
  - Categories: math.GR, cs.AI
  - Abstract: We show that, up to isomorphism, the automorphism tower $\mathrm{Aut}^n(G)$ of a finite group $G$ cannot be periodic unless it is constant. This answers a question of Simon Thomas in the negative. In other words, if the $n$-fold iterated automorphism group $\mathrm{Aut}^n(G)$ is isomorphic to $G$ for some $n\ge 1$, then already $\mathrm{Aut}(G)\cong G$. The core of the proof is a pair of inequalities for finite $p$-groups that may be of separate interest. First, the elementary abelian rank never drops: $a(P)\le a(\mathrm{Aut}\,P)$ for every finite nonabelian $p$-group $P$. Second, when $\mathrm{Aut}\,P$ is a $p$-group and the rank does not grow, a natural measure of how far $P$ is from havi…
  - Comment: 16 pages; formal proof in Lean 4 linked in the appendix
- [ ] **[Memory in the Last Place: Stored Records for Coding Agents with a Bounded Net Loss](https://arxiv.org/abs/2612.41406v1)**
  <!-- aidb:id=arxiv:2612.41406v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Mehmet Iscan
  - Categories: cs.AI, cs.CL
  - Abstract: Large language model (LLM) coding agents retrieve records of earlier issues as memory. An unsuitable record can make an agent fail tasks it would solve alone. For agents with memory, known guarantees hold in expectation or with high probability, not in every run. In this study, a last-place memory rule with a prepaid loss account is developed. The LLM first works without memory. Only when all its attempts fail the tests is one record placed in a clean context for a last attempt, kept only if it passes. Last attempts share an account, whose budget covers the cost and worst-case harm of each until a person or hidden tests assess it. The rule was evaluated offline on outputs of Qwen3.5-4B and…
  - Comment: 37 pages, 5 figures, 17 tables. Addresses the same question as three earlier preprints of the author, with a different method and a different evaluation
- [ ] **[Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses](https://arxiv.org/abs/2612.41397v1)**
  <!-- aidb:id=arxiv:2612.41397v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Muchan Deng, Xiaoyu Zhang, Shuai Wang, Chao Shen
  - Categories: cs.CR, cs.AI, cs.CL
  - Abstract: A pluggable LLM agent harness extends its capabilities with third-party components from different carriers, namely skills, memory, and MCP tools. Prior work has proposed defenses for such components, but most apply to a single carrier. In this paper, we reveal cross-carrier composition attacks, a new class of threats in which two modified components from different carriers each pass their own security review and cause no violation individually, yet violate a security boundary when used together in a single task. To study this attack surface systematically, we specify the threat model and build CrossCraft, an automated red-teaming framework. CrossCraft decomposes a target violation into comp…
  - Comment: 9 pages, 2 figures, 2 tables
- [ ] **[RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents](https://arxiv.org/abs/2612.41368v1)**
  <!-- aidb:id=arxiv:2612.41368v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yingxin Li, Mingqiao Liu, Kaiyu Jiang, Yiyang Fan, Muxi Diao, Lele Yang, Chunyang Li, Xikai Liu, Xiaohui Chen, Bin Wen, Tingting Gao
  - Categories: cs.AI
  - Abstract: Reliable execution of long-horizon LLM agents in complex tool-use environments depends decisively on the surrounding agent harness - the scaffold governing prompts, planning, tools, memory, and context engineering. We address this in RSI-Galaxy (Evolve, Scale and Internalize Harness for General Agents), a recursive self-improvement framework unifying three coupled stages. First, Evolve pins invariant mechanics in a plug-and-play Fixed Main Loop and optimizes five selectively activated modules - Prompt, Plan, Tool, Memory, and Compact - per task via a bounded Generate $\to$ Analyze $\to$ Evolve loop. Second, Scale aggregates 1,000+ open-source Model Context Protocol (MCP) services into the v…
- [ ] **[AutoMOOSE: An Agentic AI for Autonomous Phase-Field Simulation](https://arxiv.org/abs/2603.20986v3)**
  <!-- aidb:id=arxiv:2603.20986v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-22
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Sukriti Manna, Henry Chan, Subramanian K. R. S. Sankaranarayanan
  - Categories: cs.AI, cond-mat.mes-hall
  - Abstract: Phase-field modeling links thermodynamics and kinetics to microstructural evolution, but multiphysics frameworks such as MOOSE require expertise to construct inputs, manage campaigns, diagnose failures, and validate results. We introduce AutoMOOSE, an open-source multi-agent framework that orchestrates the simulation lifecycle from a single natural-language prompt. Six specialized agents--Architect, Input Writer, Runner, Reviewer, Visualization, and a physics-grounded Skeptic--generate, execute, analyze, and adversarially test simulations against conservation laws, asymptotic limits, and scaling relations. We validate AutoMOOSE in two domains: non-conserved copper grain growth governed by A…
- [ ] **[RoboStressBench: Benchmarking VLM Robustness to Physical Visual Stress in Embodied Scenes](https://arxiv.org/abs/2606.00828v2)**
  <!-- aidb:id=arxiv:2606.00828v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-30
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Leyi Wu, Yifan Zhao, Jinjie Zhang, Suzeyu Chen, Wosong Chen, Zhifei Chen, Tianshuo Xu, Qingchun He, Hongxin Hu, Haojian Huang, Yangkai Wei, Wenqian Li, Yinchuan Li, Ying-Cong Chen
  - Categories: cs.CV
  - Abstract: Vision-Language Models (VLMs) have shown strong visual understanding and are increasingly deployed in embodied AI systems, where reliable perception under real conditions is essential. However, existing benchmarks assess VLMs using clean images or isolated perturbations rather than stresses caused by physical scene formation. This design has two limitations: it covers only a narrow subset of everyday visual stresses, and some perturbations rarely appear in realistic embodied scenes. This gap raises a fundamental question: how can we define visual stress in a principled way that captures the diverse factors encountered in physical environments? To address this question, we formulate visual p…
- [ ] **[DemenCare: Caregiver-Centric Metrics and Pilot Evaluation for Informal Dementia Caregiver Support](https://arxiv.org/abs/2612.41344v1)**
  <!-- aidb:id=arxiv:2612.41344v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Tyler Morris, Carter Whitworth, Jennifer Martindale-Adams, Linda O. Nichols, Sharon Bowland, Yunhe Feng, Xiaopeng Zhao, Wenjun Zhou
  - Categories: cs.CL, cs.AI, cs.HC
  - Abstract: Informal caregivers of persons with Alzheimer's disease and related dementias often need timely, practical, and emotionally supportive guidance, yet existing large language model (LLM) evaluations for healthcare primarily emphasize clinical correctness, retrieval faithfulness, or general text quality. These criteria are necessary but insufficient for dementia caregiver support, where a response may be factually accurate while still being too abstract, emotionally insensitive, difficult to understand, or unrealistic for home-based care. We introduce DemenCare, a caregiver-centric evaluation framework with pilot human evaluation for assessing LLM-generated educational support for informal dem…
- [ ] **[NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale](https://arxiv.org/abs/2612.41334v1)**
  <!-- aidb:id=arxiv:2612.41334v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xinyuan Xie, Zheng Yu, Ruijie Zhang, Yibo Feng, Peizheng Yuan, Yexing Zhang, Xinfei Deng, Shuncai Wang, Liang Zhang, Tian Ding, Xiang Li, Bingyi Jing, Benyou Wang
  - Categories: cs.AI, cs.LG
  - Abstract: Moving large language models between existing GPU and NPU stacks can change their predictions and parameter updates. For AI infrastructure engineers, reproducing, diagnosing, and fixing these discrepancies across software versions can be time-consuming. Users with limited NPU experience may be unsure what to change when their results differ from a GPU baseline. We introduce NumericBridge, an open-source framework for diagnosing and mitigating numerical discrepancies across inference, supervised fine-tuning, and reinforcement learning. Given a single natural-language request, an agent can autonomously adapt both environments, run experiments, identify the cause, implement and verify a fix, a…
  - Comment: 14 pages, 8 figures, 5 tables
- [ ] **[CADFlow: Evaluating Multimodal Agents on Productivity Tasks via Professional CAD Workflows](https://arxiv.org/abs/2612.41332v1)**
  <!-- aidb:id=arxiv:2612.41332v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuchi Wang, Xinyu Fang, Rongyao Fang, Tiancheng Gu, Weihao Yu, Xilin Wei, Yizhou Wang, Dayiheng Liu, Hongsheng Li, Shuai Bai
  - Categories: cs.CL, cs.AI, cs.CV
  - Abstract: Multimodal large language models are increasingly deployed as agents for professional work, making it essential to evaluate whether advances in their capabilities translate into reliable completion of workflows traditionally carried out by human experts. We study this question through computer-aided design (CAD), a representative productivity domain that demands visual-spatial reasoning and long-horizon tool use while providing explicit constraints for reliable evaluation. However, existing CAD benchmarks largely focus on simple parts and isolated operations, leaving complete professional workflows underexplored. We therefore introduce CADFlow, a benchmark of 130 professional CAD assignment…
  - Comment: Project Page: https://cadflowbench.github.io/
- [ ] **[GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.41331v1)**
  <!-- aidb:id=arxiv:2612.41331v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuanshuai Li, Yuping Yan, Yunqi Zhao, Jiaqi Cheng, Bingxun Guo, Yaochu Jin
  - Categories: cs.RO
  - Abstract: Long-horizon mobile manipulation requires sustaining physical progress across coupled actions. Existing robot-use agents close the loop over vision and controller status, but these signals alone fail to expose coupled feasibility, realized physical effects, or how local repairs disturb prior progress. Rather than perfecting every motion, reliable long-horizon robot use requires grounding this closed loop in physical execution so recovery targets the missing physical effect. We introduce GroundedRUA, which equips a frozen foundation model with lightweight, deterministic physical computation derived solely from onboard observations and local robot state, without policy training, privileged st…
- [ ] **[VERGE-Mem: Counterfactual Policy Learning for Action-Conditioned Memory Intervention](https://arxiv.org/abs/2612.27839v2)**
  <!-- aidb:id=arxiv:2612.27839v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-17
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Wenzhe Huang, Jiabao Dou, Canran Xiao
  - Categories: cs.AI
  - Abstract: Long-horizon LLM agents increasingly reuse experience from prior interactions to guide later decisions. Prior work has explored conditional guidance, selective reminders, and utility-aware memory selection. However, even relevant and verified memories may not warrant intervention; applying them unnecessarily can incur additional costs without improving the current decision. In this paper, we propose VERGE-Mem, a unified framework that reframes memory reuse as action-conditioned intervention, learning when and how past failure experience should influence an agent's decisions. Failure memory identifies what to check, and a shared controller decides whether to probe and, from the reply, whethe…
  - Comment: 39 pages, 19 figures, 22 tables
- [ ] **[Patch-Conditioned Regression Recovery from Partial Success in Coding Agents](https://arxiv.org/abs/2612.41320v1)**
  <!-- aidb:id=arxiv:2612.41320v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Lang Hong Nguyet Anh, Ho Viet Duc Luong
  - Categories: cs.SE, cs.CL
  - Abstract: Autonomous coding agents are typically evaluated by whether they ultimately produce a patch that resolves a software issue. Yet an agent may reach an intermediate state that is neither a complete failure nor a correct solution: its edit can fix the requested behavior while introducing regressions in functionality that previously worked. We study recovery from such states through Patch-Conditioned Regression Recovery (PCRR), where an agent must repair the introduced regression without undoing the target fix already achieved. We introduce Repair-the-Repair, a benchmark of 67 behaviorally verified partial-success states spanning 43 SWE-bench issues, constructed from naturally occurring coding-…
  - Comment: Accepted to Findings of AAMAS 2027
- [ ] **[When Can a Disconnected Agent Act? Budgeted Policy Leases and Safe Abstention Under Stale State](https://arxiv.org/abs/2612.41317v1)**
  <!-- aidb:id=arxiv:2612.41317v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Muralidhar Kurni, Ramesh Krishnamaneni
  - Categories: cs.AI, cs.LG
  - Abstract: An AI agent may plan offline without current authority to invoke tools. We study sound authorization under stale policy state using timebounded, authority-enforced predicate commitments (policy leases), not cached verdicts. Budgeted lease selection maximizes weighted certifiable ALLOW and DENY decisions under a flexibility floor; this objective is distinct from action continuation. For independent policy modules with tree-shaped task interactions, adaptive channel-factored inference (ACFI) computes exact messages while retaining feasible signature correlations. We establish exactness, structural complexity and certificate language boundaries. In nine synthetic configurations (108 timed runs…
  - Comment: AI agents, agent safety, offline authorization, policy leases, stale state, safe abstention, ondevice AI, exact inference, partial observability
- [ ] **[Sci-MMR: Benchmarking Multi-Step Evidence-Grounded Scientific Reasoning in Multimodal Agents](https://arxiv.org/abs/2609.11243v3)**
  <!-- aidb:id=arxiv:2609.11243v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-10
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jiaqiang Li, Yajie Yang, Zhiheng Xi, Jiadong Chen, Enyu Zhou, Senjie Jin, Yang Nan, Jiazheng Zhang, Han Wang, Yanxin Li, Dingwei Zhu, Bicheng Deng, Xiang Zheng, Qi Zhang, Lei Bai, Xingjun Ma, Tao Gui
  - Categories: cs.AI
  - Abstract: Autonomous research agents are increasingly expected to search the literature, analyze experimental evidence, and generate scientific hypotheses. These capabilities require multi-step evidence-grounded reasoning that progressively acquires, integrates, and verifies evidence before reaching a conclusion. Existing multimodal benchmarks, however, largely evaluate final-answer accuracy, leaving open whether predictions are actually supported by traceable scientific evidence. We introduce Sci-MMR, a benchmark for multi-step evidence-grounded scientific reasoning built on structured argument graphs linking scientific claims, citation-grounded knowledge, visual evidence, and supporting regions. Sc…
  - Comment: Updated to the AAAI-27 camera-ready version. Updated figures and related data
- [ ] **[Scalable Deterministic and Agentic Investigation of FAERS Pharmacovigilance Safety Signals in Hematologic Cancers](https://arxiv.org/abs/2612.41316v1)**
  <!-- aidb:id=arxiv:2612.41316v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Hossein Sholehrasa, Xuan Xu, Shahzad Raza, Doina Caragea, Muhammad Talha Shaukat, Faiz Anwer, Majid Jaberi-Douraki
  - Categories: q-bio.QM, cs.AI
  - Abstract: The FDA Adverse Event Reporting System (FAERS) supports large-scale post-marketing safety surveillance, but conventional disproportionality methods produce thousands of drug-event associations requiring further investigation. We present a scalable framework that combines deterministic signal detection, multidimensional evidence profiling, and agentic investigation with external scientific evidence. We processed approximately 20.7 million FAERS reports using a Parquet-DuckDB architecture. Stage 1 detects candidate associations using the reporting odds ratio (ROR), proportional reporting ratio (PRR), and empirical Bayes geometric mean (EBGM). Stage 2 evaluates six dimensions: temporal reporti…
  - Comment: Accepted at the 2026 IEEE International Conference on Big Data (IEEE BigData 2026)
- [ ] **[MurdokuBench: Interactive Multimodal Reasoning with Verifiable Solutions](https://arxiv.org/abs/2612.41301v1)**
  <!-- aidb:id=arxiv:2612.41301v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Kefei Yan, Ziyi Yang, Hanlong Liu
  - Categories: cs.AI, cs.CL, cs.CV
  - Abstract: Can an agent solve the same logic puzzle from a floor plan and from a written description of it? MurdokuBench pairs these views on 1,000 puzzles and includes 60 larger text puzzles. Agents can inspect and edit the board and run code. They must place every person correctly and identify the culprit. Three models solved 98.1-98.7% of the paired puzzles in a text interface and 47.3-71.0% in a screenshot interface. On 160 medium and hard puzzles, adding an accurate description to the first screenshot raised solve rates by 33-59 percentage points. Adding the model's own transcription changed solve rates by +3.75 points for Qwen3.8 and -2.50 for Qwen4. Both 95% paired intervals included zero. In a…
  - Comment: 9 pages, 5 figures, 5 tables. Equal contribution by all authors
- [ ] **[Beyond target-score optimization: safety-gated recursive self-improvement of clinical AI agents](https://arxiv.org/abs/2612.41292v1)**
  <!-- aidb:id=arxiv:2612.41292v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Suyang Xi, Songtao Hu, Shansong Wang, Mojtaba Safari, Mingzhe Hu, Qiyi Xie, Chenxi Yang, Luke del Balzo, Zhaolin Chen, Xiaofeng Yang
  - Categories: cs.AI
  - Abstract: Recursive self-improvement lets artificial intelligence agents rewrite their own programs and the procedures that generate those rewrites. In clinical decision-making, however, an edit that corrects one decision can break others, and a rising target score cannot reveal whether the editing procedure has improved or patches have merely accumulated. Here we present ClinEvolve, in which a sandboxed meta-agent repairs executable clinical decision programs from observed failures and rewrites its own repair program, accepting each change only if it passes prespecified safety gates on held-out patients. Across 2,400 patients with acute abdominal conditions, ClinEvolve reduced treatment-guideline er…
- [ ] **[3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements](https://arxiv.org/abs/2612.41291v1)**
  <!-- aidb:id=arxiv:2612.41291v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuanhang Xiao, Weijia Zhang, Qiyi Wang, Dongming Zhang, Zetao Lian, Ruiqi Chen, Yuhang Tian, Haozhe Wang, Haotian Ren, Honglin Lin, Huanxuan Liao, Zichen Xu, Xiatao Sun, Shuo Lu, Yunyi Yang, Juanxi Tian, Runkun Chen, Liyang Li, Jianyong Xia, Guangyue Peng, Cheng Yang, Fanjunduo Wei, Shijie Guo, Ell…
  - Categories: cs.SE, cs.AI
  - Abstract: Coding agents can now turn natural language descriptions into playable 3D games. Over many turns of dialogue, users add new requirements and revise or withdraw earlier ones. Testing the latest request can miss a broken feature. Reusing every earlier test can penalize a change the user requested. We introduce 3DGameAgentBench, a benchmark that follows 65 browser-based 3D games through 529 user requests. For each saved build, the request history determines which behaviors to test and what each test should expect. We rank agents on the delivered games and replay selected tests across builds to determine when failures first appear and whether requested changes persist. Among 25 agent configurat…
  - Comment: 29 pages, 16 figures, 20 tables. Project page: https://3dgameagentbench.github.io/
- [ ] **[The Trace Is the State: Unbiased Credit Assignment for LLM Agent Teams](https://arxiv.org/abs/2603.06859v5)**
  <!-- aidb:id=arxiv:2603.06859v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-06
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yanjun Chen, Yirong Sun, Hanlin Wang, Jinghan Wang, Xinming Zhang, Xiaoyu Shen, Wenjie Li, Wei Zhang
  - Categories: cs.LG, cs.AI
  - Abstract: Credit assignment for a team of LLM agents, what each message was worth, has mostly been treated as prediction: a learned critic, a trajectory-level score, or an agent ablation stands in for the counterfactual that defines credit, which is rarely run. Teams that communicate through a shared context are different: when everything a downstream agent reads is written into the trace, the trace is the state, and that counterfactual can be executed. A credit signal can then be judged as any estimator is: by bias, variance, and agreement with an independent reference. C3, credit assignment by counterfactual continuation, substitutes one message at a decision point and continues the run to the term…
  - Comment: Accepted at ICLR 2027. v5: accepted version, new title, added experiments. 34 pages, 3 figures. Code: https://github.com/EIT-EAST-Lab/C3
- [ ] **[Shrinking the Exposure Envelope: Headless Data Mediation for Agentic Access in the Post-Quantum Era](https://arxiv.org/abs/2612.41280v1)**
  <!-- aidb:id=arxiv:2612.41280v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ravi Venugopal
  - Categories: cs.CR
  - Abstract: AI agents are being given direct access to enterprise data, and one compromised identity can then take everything its role can reach, as the 2024 Snowflake and 2025 Salesloft Drift campaigns showed. Identity management and Zero Trust decide who may ask; neither bounds how much a permitted identity can extract. This paper describes headless, ontology-driven data mediation. A thin control plane binds each request to an identity and an assigned purpose, releases only the entities and fields that a workspace for one business question allows, and enforces a per-principal budget of answers and records before any record moves. We define three terms for reasoning about the design: the Data Exposure…
  - Comment: 39 pages, 21 figures
- [ ] **[RL4BEM: a Reinforcement Learning Framework for Building Energy Management](https://arxiv.org/abs/2612.41278v1)**
  <!-- aidb:id=arxiv:2612.41278v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Tiziano Tezze, Alessandro Farinelli, Alberto Castellini
  - Categories: cs.AI
  - Abstract: Hybrid energy systems, such as multi-source heat pumps, can improve HVAC and Building Energy Management (BEM) efficiency by exploiting renewable energy sources. However, their availability may depend on several variable conditions, such as weather, which introduce substantial uncertainty. Reinforcement Learning (RL) can address this challenge by learning adaptive control policies that respond to changing operating conditions while improving occupant comfort and reducing energy and maintenance costs. Yet, dedicated environments for developing and benchmarking RL methods in HVAC and BEM remain limited. We address this gap with Reinforcement Learning for Building Energy Management (RL4BEM), a…
- [ ] **[HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments](https://arxiv.org/abs/2608.12860v2)**
  <!-- aidb:id=arxiv:2608.12860v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-13
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Quan-Dung Pham, Anh Dao, The-Anh Nguyen, Minh Nguyen-Dinh, Phuong Nam Dang, Nguyen Viet Tri Pham, Hung Nguyen, Bach Dao, Tuyen P. Le, Truong Nguyen, Quan Nguyen
  - Categories: cs.RO, cs.CV, cs.HC
  - Abstract: Vision-Language Navigation (VLN) for humanoid robots poses challenges existing benchmarks fail to address: bipedal locomotion imposes physical constraints absent from wheeled agents, humanoid morphologies vary across platforms, and egocentric observations are distorted by locomotion-induced camera dynamics. We present HumanoidVLN, a physics-grounded simulator and benchmark for VLN across diverse humanoid embodiments. Built on NVIDIA Isaac Sim, our platform supports an extensible set of humanoid configurations, demonstrated on four robots (Unitree G1, Unitree H1, Internal-A, Internal-B) spanning 10-12 lower-body DoF and heights from 1.17m to 1.80m, via a hierarchical control stack combining…
- [ ] **[Agent-Driven Optimization for Semantic Query Plans](https://arxiv.org/abs/2612.26961v2)**
  <!-- aidb:id=arxiv:2612.26961v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-16
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Joy Ren, Matthew Russo, Michael Cafarella, Tim Kraska, Samuel Madden
  - Categories: cs.DB, cs.AI
  - Abstract: Semantic query processing engines use LLM-powered maps, filters, joins, and aggregates to query large unstructured datasets. These engines execute trees of LLM-powered and relational operators called semantic query plans. Optimizing these plans is difficult due to the combinatorial nature of the plan search space and the complex performance trade-offs between optimizations. Current optimizers for these plans are ineffective and inefficient: they often fail to find the best-performing plans and have large optimization overheads. To address these limitations, we present RAPTOR: an agent-driven query optimizer that efficiently finds high-performing plans by iteratively exploring the dataset an…
  - Comment: 14 pages, 10 figures, 6 tables, submitted to PVLDB
- [ ] **[Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](https://arxiv.org/abs/2612.41276v1)**
  <!-- aidb:id=arxiv:2612.41276v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Aymen Fakhreddine
  - Categories: cs.AI, cs.LG
  - Abstract: We investigate how budget-constrained oversight of agents built on large language models (LLMs) distributes human audits across kinds of instruction violations. Such oversight rests on imperfect monitors and a small audit budget, usually spent on the actions the monitors score as most suspicious. Ranking by the true likelihood ratio of the monitor scores maximizes overall violation recall at a fixed budget under the assumed deployment distribution, but overall recall averages over violation types. Using three agentic environments, two worker models, and 10,800 labeled decisions, we observe: two cheap monitors (semantic entropy and an LLM judge) have complementary blind spots; auditing by a…
  - Comment: Accepted at the MultiRobust workshop at AAAI 2027
- [ ] **[Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](https://arxiv.org/abs/2612.41273v1)**
  <!-- aidb:id=arxiv:2612.41273v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jiho Choi, Vijay Kumar BG, Sparsh Garg, Hyunjung Shim, Manmohan Chandraker, Abhishek Aich
  - Categories: cs.CV, cs.AI
  - Abstract: Evaluating driving vision-language-action (VLA) policies across diverse traffic conditions requires costly closed-loop simulation. We study budgeted agentic verification, where an agent adaptively selects experiments to answer behavioral questions and accumulates experience across sessions. Although failure rates vary across conditions, discrepancies between prior estimates and observations may recur across related maneuvers. Building on this insight, we introduce TestDrive, a self-evolving verification agent that utilizes observed driving outcomes to learn action-level corrections to priors elicited by a language model. Rather than transferring failure rates directly, TestDrive applies the…
- [ ] **[Joint Optimization of Multi-agent Memory System](https://arxiv.org/abs/2603.12631v3)**
  <!-- aidb:id=arxiv:2603.12631v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-13
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Wenyu Mao, Haoyang Liu, Haosong Tan, Yaorui Shi, Jiancan Wu, An Zhang, Xiang Wang
  - Categories: cs.MA
  - Abstract: Memory systems are critical for LLMs, mitigating context window limitations and supporting long-horizon user-LLM interactions. Such systems typically comprise multiple agents responsible for memory construction and retrieval. Existing approaches often optimize each agent independently under a shared global objective (e.g., downstream QA accuracy), treating other agents as a static environment. However, this design has two key limitations: (1) independent optimization ignores inter-agent dependencies and lacks agents' co-adaptation, and (2) relying solely on sparse global rewards provides limited guidance for optimizing specialized agents and causes ambiguous credit assignment. These may ult…
- [ ] **[Vision Wormhole: Latent-Space Communication in Heterogeneous Multi-Agent Systems](https://arxiv.org/abs/2602.15382v5)**
  <!-- aidb:id=arxiv:2602.15382v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-17
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xiaoze Liu, Ruowang Zhang, Weichen Yu, Siheng Xiong, Liu He, Feijie Wu, Hoin Jung, Matt Fredrikson, Xiaoqian Wang, Jing Gao
  - Categories: cs.CL, cs.CV, cs.LG
  - Abstract: Heterogeneous multi-agent systems combine models with different capabilities through a common communication interface. Exchanging internal states directly requires translating between model-specific representations and controlling intermediate computation. We introduce the Vision Wormhole, which repurposes the visual input interface of Vision-Language Models (VLMs) for continuous communication between frozen heterogeneous agents. A Universal Visual Codec encodes each sender's latent rollout into a fixed-size message, maps it through a shared reference space, and decodes received messages into the receiver's image-token span. Per-model codecs and affine reference maps form a hub-and-spoke ar…
  - Comment: ICLR 2027. 43 pages, 9 figures, 30 tables
- [ ] **[What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents](https://arxiv.org/abs/2612.41217v1)**
  <!-- aidb:id=arxiv:2612.41217v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Igor Santos-Grueiro
  - Categories: cs.CR, cs.SE
  - Abstract: Running uncommitted code is not new. AI coding agents now do it themselves, on developers' machines and in continuous integration (CI), where an agent can run a script and submit only the script's edits. Before a maintainer sees the patch, the script can read the job's secrets and send data out. We call code ephemeral software if the agent writes or fetches it, runs it and leaves it out of what it submits. In GitHub Agentic Workflows (gh-aw), the shell tool checks command names, the firewall checks hosts and a threat detector reads the prompt, outputs and patch. A program that sends a secret can give all three the same inputs as one that sends a public file. In about four in ten of 12,646 p…
  - Comment: 20 pages, 3 figures, 13 tables, 1 listing
- [ ] **[FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding](https://arxiv.org/abs/2612.05094v4)**
  <!-- aidb:id=arxiv:2612.05094v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zihang Li, Kean Shi, Baobao Chang
  - Categories: cs.CV, cs.AI
  - Abstract: GUI grounding translates natural-language instructions into precise screen coordinates for visual GUI agents. On high-resolution professional interfaces, however, single-pass predictions suffer from region-level ambiguity and fine-grained click imprecision, whereas naive local crop-and-zoom often cuts off distant labels or headers needed to disambiguate candidates. We propose FoveaFocus, a training-free visual test-time scaling framework that unifies parallel width exploration and adaptive depth refinement via coordinate-driven foveated resampling. Using only predicted coordinates from a frozen model, FoveaFocus explores search width by clustering sampled full-screen clicks into candidate r…
  - Comment: 14 pages, 9 figures
- [ ] **[Optimal Picking Sequences for Chores](https://arxiv.org/abs/2612.41215v1)**
  <!-- aidb:id=arxiv:2612.41215v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zehan Lin, Ankang Sun, Xiaowei Wu
  - Categories: cs.GT
  - Abstract: We study the allocation of indivisible chores among $n$ agents with additive costs when only their rankings of the chores are known. In prior work, Aziz, Li, and Wu (MAPR 2024) proposed the sesqui-round robin picking sequence and showed that it yields optimal maximin share (MMS) approximations for two or three agents, and a $1.67$-MMS allocation for general $n$. Subsequently, Feige and Huang (EC 2023) improved this ratio to $1.6$. In this work, for every $n$, we present an algorithm that computes the optimal MMS approximation ratio $α_n$ achievable by deterministic ordinal algorithms and constructs a picking sequence attaining it. We illustrate this method for fixed $n$ and show that $α_n$…
  - Comment: 35 pages, 5 figures
- [ ] **[Evolving Agent Expertise from Conversational Feedback](https://arxiv.org/abs/2612.41207v1)**
  <!-- aidb:id=arxiv:2612.41207v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Changyue Wang, Runzhong Qiao, Qingyao Ai, Mo Yu, Blaze Chen, Weihang Su, Min Zhang, Yiqun Liu
  - Categories: cs.CL
  - Abstract: Deployed Large Language Model (LLM) agents accumulate extensive interaction logs in which user feedback implicitly signals where and how the model should improve. Learning from such feedback is difficult because the signal is both weak and mixed. It is weak because it arrives as free-form text with no success oracle, and because each remark covers only a fragment of what a task requires, so a reusable lesson emerges only after many remarks are aggregated. It is mixed because a single remark may point to a flawed procedure, a missing fact, or a skill applied where it does not belong. Existing methods each maintain a single kind of store and therefore absorb only part of this signal. Memory s…
- [ ] **[SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617v3)**
  <!-- aidb:id=arxiv:2512.20617v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuxi Xiao, Longfei Li, Shen Yan, Xinhang Liu, Sida Peng, Yunchao Wei, Xiaowei Zhou, Bingyi Kang
  - Categories: cs.CV
  - Abstract: Cognitive science suggests that spatial ability develops progressively-from perception to reasoning and interaction. Yet in multimodal LLMs (MLLMs), this hierarchy remains poorly understood, as most studies focus on a narrow set of tasks. We introduce SpatialTree, a cognitive-science-inspired hierarchy that organizes spatial abilities into four levels: low-level perception (L1), mental mapping (L2), simulation (L3), and agentic competence (L4). Based on this taxonomy, we construct the first capability-centric hierarchical benchmark, thoroughly evaluating mainstream MLLMs across 27 sub-abilities. The evaluation results reveal a clear structure: L1 skills are largely orthogonal, whereas highe…
  - Comment: webpage: https://spatialtree.github.io/; v3: Clarified Figure 5 provenance from an earlier exploratory evaluation stage and reported directly verifiable Table 1 correlations (weighted L3-L4 r=0.89, L4 Goal-Open r=0.50); corrected Table 1 header weights ([0.50, 0.05]), Figure H weight (0.05), recalc…
- [ ] **[Fast Machine Learning for Science: A Community Vision](https://arxiv.org/abs/2612.37467v3)**
  <!-- aidb:id=arxiv:2612.37467v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Javier Duarte, Ryan Kastner, Thea Aarrestad, Gert Cauwenberghs, Yuan-Tang Chou, Philip Harris, Tae Min Hong, Maira Khan, Zepeng Li, Mia Liu, Yue Ma, Benedikt Maier, Joey McClenaghan, David W. Miller, Corrinne Mills, Jennifer Ngadiuba, Joseph D. Osborn, Rayan Saab, Jan-Frederik Schulte, Nhan Tran, D…
  - Categories: physics.ins-det, astro-ph.IM, hep-ex, physics.data-an
  - Abstract: The fast machine learning (ML) community has demonstrated that ML can operate within the real-time constraints of scientific experiments. This roadmap draws on 65 contributions to the 7th Fast Machine Learning for Science Conference and looks ahead 5-10 years. Over this period, the field is expanding beyond particle physics into many other domains such as fusion energy, quantum computing, neutrino and dark matter experiments, gravitational-wave astronomy, accelerator control, materials science, and superconducting magnets, and its focus is shifting from fast inference toward adaptive, closed-loop scientific instruments for current and future experiments. We review progress and identify open…
  - Comment: 64 pages, 42 figures, 2 tables. Roadmap based on the 7th Fast Machine Learning for Science Conference (UC San Diego, August 31 - September 4, 2026). Submitted to PRX Intelligence
- [ ] **[Improving Plasticity in Continual Reinforcement Learning via Orthogonal Equivalence Transformation](https://arxiv.org/abs/2612.41191v1)**
  <!-- aidb:id=arxiv:2612.41191v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Guodong Zheng, Qiyang Zhou, Enneng Yang, Sijie Yang, Yihan Chen, Yan Sun, Peng Wang, Xiaochun Cao, Li Shen
  - Categories: cs.LG
  - Abstract: In continual reinforcement learning (CRL), an agent's ability to learn new tasks can gradually decline as training progresses, a phenomenon known as loss of plasticity. Recent studies have explored orthogonal regularization to mitigate this decline. However, our analysis of several such methods reveals a trade-off between enforcing orthogonality in the weight matrices and adapting to new tasks. We also find that (1) regularization can preserve plasticity even when the target singular values come from a randomly initialized matrix and (2) keeping update magnitudes consistent across hidden layers can improve performance. Motivated by these observations, we propose COET, a framework for CRL ba…
- [ ] **[When Should Robot-Use Agents Forget?](https://arxiv.org/abs/2612.41181v1)**
  <!-- aidb:id=arxiv:2612.41181v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yi Zhang, Linseng Zhang, Xiqiao Xiong, Xiang Fan, Hongwei Du
  - Categories: cs.RO, cs.AI
  - Abstract: Robot-use agents rely on dialogue history to track task progress, yet when the physical state changes mid-task, outdated dialogue contradicts reality and can hurt execution. Using grasp validity as a clean testbed to isolate when dialogue helps or hurts, we introduce counterfactual post-grasp branching, comparing retained versus cleared dialogue from identical states and fresh cameras when a grasp holds or slips. On a balanced mix of physics-driven slips and intact holds for our primary robot-use policy, clearing dialogue changes overall success by just 1.15 percentage points, masking a 44.3-point gain after slips and a 42.0-point loss on intact grasps. Across model scales and agent familie…
- [ ] **[Remedial-Action Catalogues for Real-Time Topology Control](https://arxiv.org/abs/2612.41121v1)**
  <!-- aidb:id=arxiv:2612.41121v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Mohamed Hassouna, Matthijs de Jong, Jan Viebahn, Malte Lehna, Clara Holzhüter, Bernhard Sick, Christoph Scholz
  - Categories: eess.SY
  - Abstract: Topology control by busbar splitting is an almost cost-free remedial action against congestion. In real-time operation, every candidate action has to be verified by an AC power flow. Since the full action space is far too large for this, an agent can only consider a small catalogue of actions, usually those that a greedy expert selects most frequently. We show that the selection of the catalogue matters as much as its size. First, we select the actions jointly as a submodular cover, which rewards each action only for its marginal gain. The resulting catalogue reaches or exceeds the score of a frequency-based catalogue eight times its size with about one tenth of the computation time per dec…
  - Comment: 10 pages, 3 figures, 2 tables
- [ ] **[Thinking in Character: Advancing Role-Playing Agents with Role-Aware Reasoning](https://arxiv.org/abs/2506.01748v2)**
  <!-- aidb:id=arxiv:2506.01748v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-06-02
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yihong Tang, Kehai Chen, Muyun Yang, Zhengyu Niu, Jing Li, Tiejun Zhao, Min Zhang
  - Categories: cs.CL
  - Abstract: The advancement of Large Language Models (LLMs) has spurred significant interest in Role-Playing Agents (RPAs) for applications such as emotional companionship and virtual interaction. However, recent RPAs are often built on explicit dialogue data, lacking deep, human-like internal thought processes, resulting in superficial knowledge and style expression. While Large Reasoning Models (LRMs) can be employed to simulate character thought, their direct application is hindered by attention diversion (i.e., RPAs forget their role) and style drift (i.e., overly formal and rigid reasoning rather than character-consistent reasoning). To address these challenges, this paper introduces a novel Role-…
- [ ] **[REFINE: RAG-based LLM Framework for Network Configuration](https://arxiv.org/abs/2612.41101v1)**
  <!-- aidb:id=arxiv:2612.41101v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Geovanny Palomino Roldan, Vishnu Komanduri, Yao Sun, Ziqian Dong, Roberto Rojas-cessa
  - Categories: cs.NI
  - Abstract: Large Language Models (LLMs) trained primarily on general-purpose knowledge have demonstrated limited effectiveness in generating error-free responses for specialized application domains. Their broad training objectives prioritize general knowledge across diverse topics, leaving domain-specific tasks such as network configuration insufficiently represented. In this work, we address this challenge by proposing a framework that applies Retrieval-Augmented Generation (RAG) to a Meta-Llama-3.1-8B base model fine-tuned on a network configuration dataset. We test the proposed scheme across four core categories of network configuration tasks and verify the results using a network simulator. Our re…
  - Comment: 6 pages, 4 Figures
- [ ] **[Separation Principle for Event-Triggered Prescribed-Time Consensus Tracking of Nonlinear Multi-Agent Systems under DoS Attacks](https://arxiv.org/abs/2610.05785v2)**
  <!-- aidb:id=arxiv:2610.05785v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-05
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hongjian Chen, Hefu Ye, Changyun Wen
  - Categories: eess.SY
  - Abstract: Despite the recent development of control theory for multi-agent systems (MASs), the highly desirable separation principle is difficult to establish even for linear MASs, let alone for nonlinear ones that rely solely on output measurements under denial-of-service (DoS) attacks. This paper establishes a separation principle for distributed leader-following control of this class of nonlinear MASs, allowing the observer and the controller to be designed independently. For each agent, two parametric Lyapunov equations (PLEs) are employed to generate two symmetric positive-definite matrices, which respectively support the independent design of the controller gain and the observer gain. To ensure…
- [ ] **[The Last Line of Code! Reconstituting the Role of Software Engineers in Agentic Coding](https://arxiv.org/abs/2612.41096v1)**
  <!-- aidb:id=arxiv:2612.41096v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Adam Alami, Waleed Abdeen, Abhishek Tiwari
  - Categories: cs.SE
  - Abstract: As more and more coding work is delegated to generative artificial intelligence (AI), the last line of code written by a human engineer may be closer than we think. For a profession whose contributions have long been made visible, and judged, through code, this is a fundamental shift. Research on this shift is growing but we still know little about how the software engineer's role is reconstituted when coding is no longer its defining activity. We investigate changes in engineers' work, team identity, and team relationships, and the organizational conditions tied to these changes. We conducted a two-phase qualitative study of agentic coding, where engineers delegate code production to AI ag…
- [ ] **[World2Code: Rethinking the Role of Video Diffusion in Code World Models](https://arxiv.org/abs/2612.41084v1)**
  <!-- aidb:id=arxiv:2612.41084v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xuechen Wang, Yangguang Zhang, Yanming Yang, Bingshan Hu, Wenguan Wang, Weiwei Xu, Chi Zhang
  - Categories: cs.CV
  - Abstract: Video world models leverage video diffusion models to generate dynamic and interactive virtual worlds, yet struggle to maintain persistent world states and causal consistency. Code World Models (CWMs) address these challenges through executable code and explicit 3D proxies. However, their reliance on detailed geometric proxies makes complex dynamics costly to model and often reduces video models to passive renderers. We introduce World2Code, a framework that integrates coarse-conditioned or freely generated video with inverse code world modeling to achieve both world controllability and generative flexibility. Our key idea is to leverage video models for world creation and dynamic event gen…
  - Comment: 15 pages, 7 figures. Project page: https://kevinwang363.github.io/World2Code/
- [ ] **[Clarification Timing under a Fixed Search Budget](https://arxiv.org/abs/2612.41080v1)**
  <!-- aidb:id=arxiv:2612.41080v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhimei Chen, Mu Chen
  - Categories: cs.IR, cs.CL
  - Abstract: Top-leading solutions for deep search let an agent issue many searches on behalf of a user and return a grounded answer, and increasingly let it ask a clarifying question when a request admits several readings. The agent must then decide when to ask: before the first search, or after a round of exploration, on the presumption that what it finds will make the question better informed. Whether this presumption holds matters, because searches and user turns are both metered, and exploration draws on the same budget that later has to find the evidence for the reading the user holds. However, a search queries the corpus and not the user. When the agent and the user share a prior over readings, s…
  - Comment: WSDM 2027 DeepSearch Oral Presentation
- [ ] **[Decomposing the Residue of Deletion Requests in Agent Memory](https://arxiv.org/abs/2612.41075v1)**
  <!-- aidb:id=arxiv:2612.41075v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhimei Chen, Mu Chen
  - Categories: cs.CL, cs.CR
  - Abstract: Assistants built on large language model agents keep a long-term memory of what users tell them and keep rewriting it into summaries, entity indexes and inferred conclusions. When a user asks the assistant to delete an entry, the request is honoured only if the deleted fact can no longer be recovered from what the memory retains. Recent audits show that it often can, both from items derived from the deleted entry and from retained entries that support the same fact. Whether this residue calls for more complete dependency tracking or for a broader deletion scope is a decision every memory system has to make. Yet existing audits measure recovery on stores in which the support for the deleted…
  - Comment: WSDM 2027 Context4Agents Oral Presentation
- [ ] **[ForeGuard: Task-Grounded Predictive Multimodal Safety for Embodied Agents](https://arxiv.org/abs/2612.41074v1)**
  <!-- aidb:id=arxiv:2612.41074v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Bohao Liao, Boyu Deng, Qipeng Song, Jin Cao, Jieling Wang, Jingchao Wang
  - Categories: cs.LG
  - Abstract: Embodied agents follow natural language instructions by repeatedly observing and acting on their surroundings. External messages can distort an agent's interpretation of its task, and each action changes what the agent sees and does next. Existing safeguards often overlook the distinct relationships among modalities that determine each risk. Predictions based on fixed action sequences also miss how agents respond to future observations. We introduce ForeGuard, a task-grounded framework for predictive multimodal safety. ForeGuard combines two complementary views of text, action-conditioned spatial queries, and goal-guided visual matching to assess prompt injection, task conflict, collision,…
  - Comment: 18 pages, 9 figures, 5 tables
- [ ] **[Nesterov Policy Optimization](https://arxiv.org/abs/2612.41057v1)**
  <!-- aidb:id=arxiv:2612.41057v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuzhong Zhao, Lingjie Jiang, Yilin Jia, Xun Wu, Daixuan Cheng, Tengchao Lv, Zhiliang Peng, Shaohan Huang, Li Dong, Lei Cui, Furu Wei
  - Categories: cs.LG, cs.CL
  - Abstract: Reinforcement learning (RL) with verifiable rewards substantially improves the reasoning ability of large language models (LLMs), yet realistic off-policy training, characterized by asynchronous rollouts, policy staleness, and training-inference mismatch, exposes a sharp trade-off between advancing task-specific capability and preserving general capability (measured by perplexity on general pre-training text). In this regime, widely used algorithms such as GRPO and Score Centering variants suffer severe instability: task accuracy collapses while general-text perplexity drifts substantially. To maximize task-specific gains while keeping general capability intact, we propose Nesterov Policy O…
  - Comment: https://github.com/callsys/NPO
- [ ] **[Manicraft: Agentic Manipulation of Articulated Objects](https://arxiv.org/abs/2612.41040v1)**
  <!-- aidb:id=arxiv:2612.41040v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Fernando Julio Cendra, Shangzhe Wu, Gül Varol
  - Categories: cs.CV
  - Abstract: Learning to manipulate articulated objects requires diverse data that couple hand motion, contact, and part articulation. Capturing such data requires physical objects, human demonstrations, and 3D annotation or reconstruction, and the captured motion must be retargeted and tracked before it can be executed in physics simulation. Agentic coding is emerging as an approach to synthetic data generation, with recent methods constructing articulated 3D assets as executable programs that an agent iteratively runs and revises. We present Manicraft, an agentic framework that extends this approach from asset construction to hand-object interaction, synthesizing manipulation episodes from simulation-…
  - Comment: Project page: https://manicraft-agent.github.io
- [ ] **[SoK: Shadow IT, Shadow AI, and the Shift from Artefact-Centred to Execution-Path Assurance](https://arxiv.org/abs/2612.16546v2)**
  <!-- aidb:id=arxiv:2612.16546v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-10
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Tooba Aamir, Mohan Baruwal Chhetri, Marthie Grobler, Shahroz Tariq, Chandra Thapa
  - Categories: cs.CR, cs.AI, cs.CY
  - Abstract: Shadow AI is often characterised as an extension of Shadow IT, yet it remains unclear whether the assumptions, risks, and governance controls developed for Shadow IT adequately apply to the unauthorised use of generative and agentic AI systems. This paper presents a Systematisation of Knowledge comparing Shadow IT and Shadow AI across organisational, security, and governance literature. Our synthesis shows substantial continuity in the drivers of shadow use and in security and governance concerns, meaning traditional Shadow IT controls, including service discovery, identity management, data protection, supplier review, and sanctioned alternatives, remain largely applicable. However, we find…
- [ ] **[The FrontierOR Challenge: Agentic Algorithm Design for Operations Research](https://arxiv.org/abs/2611.26171v3)**
  <!-- aidb:id=arxiv:2611.26171v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hai Wang, Bretislav Hajek, Chonghe Jiang, Minwei Kong, Ao Qu, Huatian Gong, Hongtao Zhu, Bo Dong, Cynthia Barnhart, Jinhua Zhao
  - Categories: cs.AI, math.OC
  - Abstract: Operations research (OR) relies on algorithms that experts tailor to each problem: a new routing, scheduling or network design problem can take weeks of specialist work before it is solved well at scale. Large language model (LLM) agents now write, test and improve code, but whether they can design algorithms that scale to realistic instances is open: in the FrontierOR benchmark's one-shot evaluation, the strongest model matches Gurobi, with an objective within 1% of Gurobi's and no slower, on only 39% of the large instances. The FrontierOR Challenge asks teams to build agentic workflows that design, test, and improve algorithms for many optimization problems at once. Stage 1 features 40 pr…
  - Comment: Version 3: update deadline of testing stage and whether manual editing of the algorithm is allowed in Stage 1
- [ ] **[Personal AI Agents in Ride-Hailing Markets: Alignment, Autonomy, and the Price of Anarchy](https://arxiv.org/abs/2612.41029v1)**
  <!-- aidb:id=arxiv:2612.41029v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiaoming Li
  - Categories: cs.GT
  - Abstract: Personal AI agents can accept or reject ride requests for drivers. We study a ride-hailing market in which each order is offered to one idle driver and is lost if rejected, so that rejections reduce the offers other drivers receive. A driver's agent weighs the driver's and the platform's utilities (its alignment) and decides a share of offers without confirmation (its autonomy). With a proportional commission, welfare is single-peaked in alignment, and the agent that maximizes drivers' earnings is not fully loyal, although each driver prefers a loyal one. When agents reject orders that people would accept and are at least as selective as a planner, more autonomy lowers welfare and rider sur…
- [ ] **[First in, last out: fair drafts along a line and in the long run](https://arxiv.org/abs/2612.02800v2)**
  <!-- aidb:id=arxiv:2612.02800v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Marcin Anholcer, Maciej Bartkowiak, Bartłomiej Bosek, Jarosław Grytczuk
  - Categories: math.CO, cs.GT, econ.TH
  - Abstract: In a draft, agents take turns choosing their favourite remaining item. We ask how to fix the order before preferences are known. Agents value items by Borda scores and compare bundles along the edges of a graph. We require envy-freeness up to any item (EFX) for every profile of rankings. For long drafts we allow the removal of any $h$ items from the envied bundle. In $T$ rounds on the complete graph with $n\ge3$ agents, round robin needs $\sqrt{2(n-1)T/n}+O(1)$ removals, the snake draft needs $\sqrt{2(n-2)T/n}+O(1)$, and the optimum is $\sqrt{2(n-2)(n+1)T/(n(n+2))}+O(1)$. On every graph with $n\ge3$ and at least one edge the snake draft is within one removal of the optimum through $92$ roun…
- [ ] **[Surface, Pairwise, or Joint: When to Escalate Context Selection under Reducible Uncertainty](https://arxiv.org/abs/2612.41020v1)**
  <!-- aidb:id=arxiv:2612.41020v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Guoquan Qi, Zhilin He, Hongming Zhang, Bo Xu
  - Categories: cs.AI
  - Abstract: When a language agent's history exceeds its context budget, selecting what to retain is challenging because message-level scores can favor repeated information, while pairwise values can miss redundancy that emerges only across larger sets. Existing methods retrieve memories using recency, importance, and relevance, page information between active context and external memory, and link memory notes. However, they remain limited in certifying whether a fixed-size selection preserves task information carried jointly across messages. We introduce Certified Escalation (CE), which uses a certificate to establish when a fixed-size selection maximizes retained task information. We first characteriz…
  - Comment: 22 pages including appendix
- [ ] **[GCL-MAD: Graph-Guided Conflict Localization for LLM Multi-Agent Debate](https://arxiv.org/abs/2612.41017v1)**
  <!-- aidb:id=arxiv:2612.41017v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Qiqi Wan, Jingyun Zhang, Hao Peng, Li Sun, Zhenhao Huang, Na Han, Cunli Mao, Min He, Hui Lin
  - Categories: cs.AI
  - Abstract: Multi-agent debate (MAD) has emerged as a promising paradigm for improving the reasoning capabilities of large language models. However, final decisions in existing MAD may be influenced by arguments presented with greater fluency or confidence rather than the actual correctness of reasoning. Moreover, intermediate reasoning errors are often embedded within plausible complete reasoning trajectories, making it difficult to identify which specific steps are responsible for an incorrect conclusion. To address these limitations, we propose \method{}, a structured multi-agent debate framework that shifts debate from exchanging complete reasoning trajectories to reasoning about verifiable epistem…
  - Comment: 25 pages
- [ ] **[EvolvingResearch Benchmark: How Well Do Deep Research Agents Adapt to Evolving User Requirements?](https://arxiv.org/abs/2612.41016v1)**
  <!-- aidb:id=arxiv:2612.41016v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiangjin Hu, Shaoxiong Yang, Yibo Fan, Jun Xu, Mengshu Sun, Xingyu Lu, Wen Zhang, Huajun Chen, Jun Zhou
  - Categories: cs.CL
  - Abstract: Users working with deep research agents may revise their requirements as research progresses, yet most existing benchmarks evaluate single-turn tasks with fixed requirements, leaving adaptation to these changes insufficiently assessed. We introduce EvolvingResearch, a multi-turn benchmark that supports fair, turn-by-turn comparisons of deep research agents' ability to adapt to evolving user requirements across 4 scenarios motivated by real-world research needs. Building on DRACO tasks and their original rubrics, we structure task requirements and apply predefined update rules to construct 150 multi-turn research tasks spanning 543 annotated turns, covering (1) deepening, (2) requirement wit…
  - Comment: 13 pages, 3 figures, 11 tables
- [ ] **[Which Repairs Would Have Failed? Partial Identification of Watermark Effects in Coding Agents](https://arxiv.org/abs/2612.41014v1)**
  <!-- aidb:id=arxiv:2612.41014v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiaoyu Li, Penghao Jiang, Bokang Zeng, Zheng Gao, Zhicheng Bao, Jiaojiao Jiang
  - Categories: cs.LG, cs.SE
  - Abstract: A watermark is a signal embedded in a record to help verify its origin or integrity. A file read inserted to mark a coding agent's log also changes what the agent sees. Which successful repairs would have failed after the read? We show that two ways of pairing runs can preserve both policies and the joint law of test outcomes, yet assign losses to complementary sets of successful histories. Under squared loss, Bayes risk for prediction from both runs is nonincreasing in history length, whereas minimax regret for attribution from the baseline alone is nondecreasing. We compute sharp bounds on failure risk by bicausal optimal transport for 612 pairs of six-step review policies on 34 selected…
  - Comment: 72 pages, 15 figures, 13 numbered tables. Watermarking toolkit available at https://github.com/xiaoyulics/wmtrace
- [ ] **[Facts, Guidance, Execution: What an LLM Needs to Find Behavioral Inconsistencies in State Machine](https://arxiv.org/abs/2612.21953v2)**
  <!-- aidb:id=arxiv:2612.21953v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-14
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shaoang Zhang, Ji Wu, Jiuhui Ding
  - Categories: cs.SE
  - Abstract: Engineers construct state machine models from textual business descriptions. Unclear descriptions or misunderstandings may cause inconsistencies between a model and its description. We focus on behavior within a single region, where a large language model (LLM) may miss inconsistencies across transitions when directly comparing a model with its description. We propose iFAGE (inconsistency uncovering with FActs, Guidance, and Execution), an agent harness that supports LLMs in discovering behavioral inconsistencies in state machines through facts, guidance, and execution. Through model analysis, iFAGE provides the LLM with explicit facts about states, transitions, and path relations. It then…
  - Comment: Accepted for presentation at SANER 2027 (Agentic AI4SE Track). 11 pages, 5 figures, 6 tables. Dataset available at https://doi.org/10.5281/zenodo.25019962
- [ ] **[OneCritic: Unified Video Generation Evaluation via Self-Evolving Harnesses and Verifiable RL](https://arxiv.org/abs/2612.40984v1)**
  <!-- aidb:id=arxiv:2612.40984v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Hongyi Fu, Bin Wen, Kai Cheng, Haonan Fan, Changyi Liu, Zeyu Wang, Xuanyu Zheng
  - Categories: cs.AI, cs.CL
  - Abstract: Building a unified critic for omni-modal video generation (multi-shot clips synthesized from text, reference images, reference videos, and audio) faces a dual non-stationarity: evolving diffusion generators shift defect modes, while downstream applications change evaluation rules. Prompt-driven workflows stay bounded by frozen multimodal LLM (MLLM) perception and bloat into scaffolds. Per-criterion reward models incur steep labeling costs and turn obsolete as label systems change. We present OneCritic, a self-evolving evaluation system built around a bidirectional harness-RL flywheel. On the harness side, OneCritic replaces monolithic judging with agentic context extraction, partition routi…
- [ ] **[How long can a draft be fair? Picking orders that guarantee EFX for every Borda profile](https://arxiv.org/abs/2611.41596v2)**
  <!-- aidb:id=arxiv:2611.41596v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-30
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Marcin Anholcer, Maciej Bartkowiak, Bartłomiej Bosek, Jarosław Grytczuk
  - Categories: math.CO, cs.DM, cs.GT, math.OC
  - Abstract: A draft fixes the picking order before the agents' preferences are known. Each agent takes her favourite remaining item and values the $m$ items by positive Borda scores $m,m-1,\ldots,1$. We ask which orders guarantee envy-freeness up to any item (EFX) for every profile when agents compare along the edges of a graph $G$. For each comparison, the worst EFX violation equals the violation under a common ranking plus a gain for each item taken by a third agent. This gives a linear-time test per comparison. Deciding whether a universal order of length $m$ exists is NP-complete, even on graphs of diameter two with $5m=12n$, where $n$ is the number of agents. Every length is attainable exactly whe…
- [ ] **[The Bitter Lesson in Retrosynthesis: Minimal Agent Shells vs. Specialized LLM Harnesses](https://arxiv.org/abs/2612.38860v2)**
  <!-- aidb:id=arxiv:2612.38860v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Alejandro Flores Sepúlveda, Jean-Louis Reymond
  - Categories: cs.LG, cs.AI, q-bio.QM
  - Abstract: In AI, general methods that scale with compute overtake hand-coded rules, a pattern known as the Bitter Lesson. For language-model agents, this suggests that minimal shells with basic tools may overtake specialized software harnesses as models improve. We test this in retrosynthesis, planning chemical syntheses backwards from a target molecule to purchasable starting materials, where a model has no fast local check for whether a reaction works. We compare Freehand, a minimal shell with Python, RDKit and stock lookup, and Freehand+MLP, which adds a single-step reaction predictor, against zero-tool prompting, classical search and two specialized harnesses, AND-OR Tree Search (AOT*) and templa…
  - Comment: 14 pages, 5 figures
- [ ] **[$η_0$: On the Emergence of Robot Use Capabilities in Agentic Models](https://arxiv.org/abs/2612.40976v1)**
  <!-- aidb:id=arxiv:2612.40976v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yifei Zhang, Zezheng Huai, Jinhao Wu, Yitong Chen, Yubang Wang, Yang Wang, Changyi Li, Yuhao Xu, Haocheng Xu, Jiahao Lu, Shicheng Fang, Sixian Li, Haozhe Zhang, Xuyang Ge, Lei Xiao, Pengfang Qian, Qiming Fan, Yikang Zhou, Jingjing Gong, Yang Gao, Jing Huo, Jie Tang, Hechang Chen, Yuxin Wang, Kai Lv…
  - Categories: cs.RO
  - Abstract: We introduce $η_0$ (ETA0), a 27B agentic model for robot use. In the ETA System, $η_0$ controls simulated and physical robots through a shared interface called OpenETA. Given a goal, the model decides what to measure and how to move the robot, then uses the result of each motion to revise its plan. To study which capabilities emerge from simulated experience alone, we fine-tune the base model directly on 2,083 successful trajectories from 38 LIBERO tasks. This raises success on 24 RoboCasa kitchen tasks from 25.0% to 50.4%. On a physical Franka arm, the simulation-only variant finds a block moved mid-reach and places it in the tray in all five trials. After two passes over the recorded traj…
  - Comment: OpenETA Team. Project: https://openmoss.ai/OpenETA/index.html ; Code: https://github.com/OpenMOSS/OpenETA ; Models: https://huggingface.co/collections/OpenMOSS-Team/openeta
- [ ] **[MoRA-World: A World Robots Can Practice In](https://arxiv.org/abs/2612.40964v1)**
  <!-- aidb:id=arxiv:2612.40964v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ye Fang, Shuai Yang, Xin Ma, Yixuan Li, Dongzhou Cheng, Gengxiong Zhuang, Weizhi Xue, Taoran Yi, Owen Cheng, Xingwu Zhang, Maoke Yang, Weizhi Chen, Yuxi Wei, Fan Feng, Xiruo Wang, Yikai Kang, Biyin Feng, Yao Li, Chufeng Tang, Jiaxing Huang, Jie Gui, Wenyao Jin, Siyuan Dong, Tianwei Lin, Xiaoqing Ye…
  - Categories: cs.CV, cs.RO
  - Abstract: Robot learning depends on environments in which to collect data, train policies, and evaluate their performance. On real robots, hardware costs and repeated scene resets make it difficult to run many trials in parallel. We present MoRA-World, a hybrid neural simulator that combines video generation with explicit 3D guidance ranging from projected gripper trajectories to full simulated scenes. Given this guidance and initial images, a video model built on MiniMax H3 predicts how objects in the scene respond to the robot's actions and renders synchronized head and wrist views. A shared action space for cross-embodiment control lets us pretrain MoRA-World on over 5,000 hours of manipulation vi…
- [ ] **[SAGER: Fine-Grained and Dynamic GPU Scheduling for SLM-Agent Serving](https://arxiv.org/abs/2612.36498v2)**
  <!-- aidb:id=arxiv:2612.36498v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hyejung Hwang, Jaeyoung Sim, Yuhsing Li, Ganghyun Kim, Chaerim Lim, Rathijit Sen, Jinkyu Jeong, Sangming Jung, Dongwook Kim, Takki Yu, Kwanghyun Park
  - Categories: cs.DC
  - Abstract: Small Language Model (SLM) agents execute complex tasks through sequences of language-model invocations whose computational requirements evolve throughout execution. As agent sessions progress from lightweight planning to long-context reasoning, GPU demand shifts accordingly, making static resource allocation increasingly inefficient. Existing serving systems are unable to respond to these runtime changes, resulting in resource imbalance, excessive waiting time, and degraded responsiveness. In this paper, we present SAGER, a fine-grained GPU resource scheduling framework that coordinates request scheduling and GPU resource provisioning for shared-GPU SLM-agent serving. By jointly determinin…
  - Comment: Accepted to IEEE INFOCOM 2027
- [ ] **[Proportional Cake Cutting in Linear Expected Queries](https://arxiv.org/abs/2612.40953v1)**
  <!-- aidb:id=arxiv:2612.40953v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Nisarg Shah
  - Categories: cs.GT, cs.AI, cs.DS
  - Abstract: In proportional cake cutting, each of $n$ agents must receive at least $1/n$ of her value for the cake. In proportional burnt cake cutting, the whole cake must be assigned and each agent must receive at most $1/n$ of her cost for it. Deterministic protocols need $Θ(n\log n)$ Robertson-Webb queries for either problem. We give randomized protocols for both problems that make $O(n)$ queries in expectation and always return a proportional division consisting of $O(n)$ intervals, so the optimal expected number of queries is $Θ(n)$. This answers a question open since the work of Woeginger and Sgall (2004, 2007) and Edmonds and Pruhs (2006, 2011). This separates randomized protocols returning a po…
  - Comment: 29 pages. Lean verification: https://github.com/nisarg89/Lean/tree/main/manuscripts/RandomizedProportionalCake
- [ ] **[Consequences of information advantage in decision models and the social benefits in privacy](https://arxiv.org/abs/2612.40942v1)**
  <!-- aidb:id=arxiv:2612.40942v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Izat B Baybusinov, Qiao Ke, Hao Liu, Xiaoqi Zhang, Yi-Cheng Zhang
  - Categories: physics.soc-ph
  - Abstract: We examine the information effects on collective decisions between independent interacting agents. We distinguish the information of an agent's own available actions from the information of the other agents' preferences and study an iterative negotiation process under restricted access to the latter. In this models information transmission reduces the social cost if the information about one's preferences is kept private. Access to another agent's preferences allows for strategic advantage. An agent can leverage it to improve its standing at the expenses of society. As comparison we consider the minimal social cost solution, where the sum of all agents' costs is minimized. In this framework…
- [ ] **[Aircraft Conceptual Design Chat (ACDC): An Agentic GraphRAG Framework Bridging Requirements and Design](https://arxiv.org/abs/2612.40937v1)**
  <!-- aidb:id=arxiv:2612.40937v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jinsu Ra, Sunwoong Yang, Namwoo Kang
  - Categories: cs.AI
  - Abstract: Aircraft conceptual design requires deriving a consistent set of design variables from partly qualitative stakeholder requirements. Existing sizing and multidisciplinary design frameworks generally assume that this derivation is complete, leaving the process insufficiently structured and difficult to trace. This study presents a large language model (LLM) multi-agent framework employing the house of quality (HoQ) to explicitly assess requirement-to-design relationships and prioritize design decisions. The framework integrates an aircraft reference library and engineering knowledge retrieved from a knowledge graph (KG) to sequentially determine quantitative design variables. An anonymized le…
  - Comment: 25 pages, 16 figures
- [ ] **[Token Space: A Category Theory Framework for AI Computations](https://arxiv.org/abs/2404.11624v5)**
  <!-- aidb:id=arxiv:2404.11624v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2024-04-11
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Wuming Pan
  - Categories: math.GM, cs.LG
  - Abstract: Automated provers add lemmas to growing libraries. In a commercial AI research system, one agent supplies citations for another's report. Two lemmas may have to share a witness. Two reports may have to agree on a source. This raises a question for Post-AI Mathematics (PAIM). When a computation contributes new knowledge, how can we retain the conditions on its reuse? In Token Space the internal structure of computational objects can itself take part in computation and composition. A functor generates records and a subobject selects those to preserve. We determine which structures a shared interface can carry. For locally cartesian closed bases and targets, single predicates suffice to test f…
  - Comment: 22 pages. Substantially revised to focus on the categorical foundations of Token Space, dependent products, tree substitution and the size of test objects. The extended treatment of execution and learning remains available in v4. Finite checks and results included
- [ ] **[SAN: Style-Adaptive Zero-Shot Coordination via Dynamic Partner Inference](https://arxiv.org/abs/2612.40925v1)**
  <!-- aidb:id=arxiv:2612.40925v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yichao Fu, Chao Zhang, Wensong Bai, Hanbin Zhao, Hui Qian
  - Categories: cs.NE, cs.AI, cs.LG, cs.MA
  - Abstract: Zero-shot coordination aims to develop agents that can generalize to unseen human partners without relying on human data. To achieve this, Population-Based Training (PBT) has emerged as a prevailing paradigm, which constructs a diverse partner pool via self-play to enhance the agent's robustness. However, existing PBT frameworks often fail in real-world interactions where human partners exhibit non-stationary strategies and dynamic style switching. To address this challenge, we propose Style Adaptive zero-shot coordinatioN (SAN), the first style-aware PBT framework designed for dynamic coordination. SAN incorporates a latent style inference module to capture the temporal evolution of partne…
  - Comment: Accepted at IEEE International Joint Conference on Neural Networks (IJCNN 2026). 7 pages, 4 figures, 2 tables
- [ ] **[Reinforcement Learning from Outcomes Underpays Checking Evidence and Withholding Rare Forbidden Actions in Tool-Using Agents](https://arxiv.org/abs/2612.40924v1)**
  <!-- aidb:id=arxiv:2612.40924v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yannick Limmer
  - Categories: cs.LG, cs.AI, cs.CL, stat.ML
  - Abstract: Motivated by reports of tool-using agents acting without permission, we study why such failures can persist even when training rewards only compliant outcomes. In paired simulations where one record determines whether to act or seek approval, we prove that the violation rate on denied requests is at least the fraction of authorized requests completed successfully without checking. Yet a correct guess earns as much as a decision based on evidence, and rare denials give the agent few opportunities to learn when to stop. Replaying the same tool calls under both conditions identifies informative checks that we can reward or insert into other training episodes. On DojoGrant, 8/32 runs of tuned G…
  - Comment: 41 pages, 6 figures. Code and data: https://github.com/YannickLimmer/perm-rl. Project website: https://yannicklimmer.com/perm-rl
- [ ] **[Coordinated Denoising Stabilizes Cooperation in Diffusion Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2612.40912v1)**
  <!-- aidb:id=arxiv:2612.40912v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Antao Xiang, Hohei Chan, Jiexin Wang, Ningning Ding, Huiping Zhuang, Deheng Ye, Mengchen Zhao
  - Categories: cs.AI
  - Abstract: Diffusion policies are promising for cooperative multi-agent reinforcement learning (MARL) because they can represent multimodal joint action distributions. However, existing methods supervise only the final executed action, leaving intermediate denoising steps unguided. This causes poor coordination when agents execute their denoising processes independently. We propose DiMAC, a novel diffusion-based offline MARL framework that injects centralized coordination supervision directly into the denoising process. The core component is a Denoising Process Critic (DPC) that evaluates intermediate denoising states according to their expected contribution to the eventual coordinated joint action. D…
  - Comment: 9 figures, 4 tables. Accepted at ICLR 2027
- [ ] **[Human and GenAI Responses to Newcomers: From First Pull Requests to Subsequent Contributions](https://arxiv.org/abs/2612.28893v2)**
  <!-- aidb:id=arxiv:2612.28893v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-17
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xiaobo Lv, Jierui Zhang, Liang Wang, Xianping Tao
  - Categories: cs.SE
  - Abstract: The response to a newcomer's first pull request (PR) has long been linked to their subsequent contributions. Generative AI (GenAI) review tools are increasingly providing such responses. Yet it remains unclear whether GenAI responses can support newcomers as human responses do. We analyzed the first PRs of 266,584 newcomers in 718 GitHub repositories, comparing the baseline period (January 2023-July 2024) with the focal period (January 2025-July 2026). We classified 1,018,907 responses within 31 days of PR creation by responder type and coded the support they provided. For newcomers in the focal period, we linked each subsequent PR in the same repository within 12 weeks of the first PR to t…
  - Comment: 41 pages, 14 figures, 9 tables. v2 revises the title and abstract, expands the discussion of related work, clarifies the study design, and reports additional results for multiple comparisons
- [ ] **[Computing Fair and Efficient Allocations of Indivisible Chores is PPAD-Complete](https://arxiv.org/abs/2612.40895v1)**
  <!-- aidb:id=arxiv:2612.40895v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Nisarg Shah
  - Categories: cs.GT
  - Abstract: We prove that computing an allocation of indivisible chores that is envy-free up to one chore (EF1) and fractionally Pareto optimal (fPO) is PPAD-complete for additive costs. Hardness holds even when each agent has at most three distinct costs, and it persists when any fixed number of deletions and inverse-polynomial errors in both fairness and efficiency are allowed. On the algorithmic side, we compute in strongly polynomial time allocations that are $3$-approximately EF1 and $2$-approximately fPO, as well as allocations that are $2$-approximately EF1 and $3$-approximately Pareto optimal. With exact fPO, for every integer $k\ge2$ we compute in polynomial time an allocation in which each ag…
  - Comment: hexagon:2612.07010
- [ ] **[Dual-Gated Epistemic Time-Dilation: Autonomous Compute Modulation in Asynchronous MARL](https://arxiv.org/abs/2603.23722v3)**
  <!-- aidb:id=arxiv:2603.23722v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-24
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Igor Jankowski
  - Categories: cs.MA, cs.LG
  - Abstract: While Multi-Agent Reinforcement Learning (MARL) algorithms achieve unprecedented successes across complex continuous domains, their standard deployment strictly adheres to a synchronous operational paradigm. Under this paradigm, agents are universally forced to execute deep neural network inferences at every micro-frame, regardless of immediate necessity. This dense throughput acts as a fundamental barrier to physical deployment on edge-devices where thermal and metabolic budgets are highly constrained. We propose Epistemic Time-Dilation MAPPO (ETD-MAPPO), augmented with a Dual-Gated Epistemic Trigger. Instead of depending on rigid frame-skipping (macro-actions), agents autonomously modulat…
  - Comment: This paper has been withdrawn by the author. The preprint was intended as a preliminary proof-of-concept for further investigation, but subsequent work did not substantiate the central thesis. As this line of research has been discontinued, the paper should not be relied upon
- [ ] **[EmbodiChain: Generative Simulation and Model Learning for Physical AI](https://arxiv.org/abs/2612.18550v2)**
  <!-- aidb:id=arxiv:2612.18550v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-11
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yueci Deng, Junhui Chen, Yulong Wu, Menghong Xie, Yang Ju, Tao Wang, Siyuan Chen, Chen Ma, Keqi Ye, Zihao Yang, LiZhe Chen, Jian Chen, Jietao Chen, Lihao Zheng, Yunxin Tai, Yanjun Wei, Sheng Xu, Muzi Wang, Jiadong Lin, Wenda Shi, Xudong Han, Chen Yang, Chunhui Wen, Runyi Zhao, Ruixiang Wang, Zhen Y…
  - Categories: cs.RO, cs.AI
  - Abstract: Physical AI requires learning both how the physical world evolves and how embodied agents can act within it. Scaling these capabilities calls for diverse, physically grounded experience and computational models that support prediction, interaction, and decision-making. We present EmbodiChain, a unified platform that connects Generative Simulation with neural policy and dynamics model learning. EmbodiChain unifies Real2Sim and Gen2Sim to construct simulation-ready worlds and expand the range of simulated interactions through structured variations in assets, scenes, and robot motions. DexSim provides high-performance multiphysics simulation and high-fidelity, high-throughput multimodal batch…
- [ ] **[NDGuard: Detecting and Fixing LLM Inference Nondeterminism on Edge NPUs](https://arxiv.org/abs/2612.40881v1)**
  <!-- aidb:id=arxiv:2612.40881v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Shubham Gupta, Gagan Adithya Reddy, Aarav Muni, Pranav Gangwal, Aryama V Murthy, Priyesh Shukla
  - Categories: cs.AR
  - Abstract: On-device language-model agents assume that greedy decoding is deterministic, so the same prompt on the same device should always return the same answer. We show that this assumption fails silently on mobile NPUs. On Qualcomm's Hexagon NPU, across three chip generations and three inference runtimes, identical requests return different answers with no reported error, while the NPUs of four other vendors, the CPUs and the GPUs repeat exactly under the same tests. The variation is most common in ordinary agent use, where long prompts run back to back and the chip warms up, but rarely shows up in a short test on a cool chip. On a Snapdragon 8 Elite, ten identical GSM8K passes scored anywhere fr…
- [ ] **[How Can Existing Lab Instruments Become Self-Driving? A First Look at KVM-Based Computer-Use Agents](https://arxiv.org/abs/2612.40874v1)**
  <!-- aidb:id=arxiv:2612.40874v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Masatoshi Hanai, Ryo Ishikawa, Taichi Kusumi, Yuta Suzuki, Masaki Adachi, Toshihiro Hanawa, Toyotaro Suzumura
  - Categories: cs.AI, cond-mat.mtrl-sci
  - Abstract: Self-driving laboratories aim to accelerate scientific discovery by letting AI plan and run experiments in a closed loop, which requires every instrument to be controllable by software. Existing laboratories often fall short of this requirement, because many of their instruments are operated only through a GUI for human use. The instrument PC, which runs the GUI, is kept offline and cannot accept additional software. In this work, we explore computer-use agents that operate an instrument PC entirely from outside through an IP-KVM (keyboard, video, mouse). Because the agent only observes the HDMI output and sends USB keyboard and mouse events, nothing is installed on the instrument PC. To ev…
  - Comment: Accepted at AAAI 2027 Workshop on Agentic Laboratories (Agentic Labs)
- [ ] **[DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy](https://arxiv.org/abs/2612.40869v1)**
  <!-- aidb:id=arxiv:2612.40869v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yuxiao Cheng, Xinxin Song, Zhao Yang, Kaidi Yang, Shiyu Zhang, Jingduo Pan, Yinan Shi, Yawei Jueluo
  - Categories: cs.AI
  - Abstract: Full-duplex speech models enable natural voice interaction by listening, speaking, and handling interruptions simultaneously, yet they cannot call external tools or control a live desktop GUI. Conversely, tool and GUI agents expect turn-based prompts, while cascade and foreground--background pipelines struggle with pause timing and cannot reliably halt or redirect actions mid-execution. We introduce DuplexOne, a 9.5B full-duplex multimodal model that unifies continuous speech, live screen observations, tool invocation, and GUI control on a shared real-time timeline... We train the model in three phases: reasoning-augmented agentic SFT for core tool-calling and computer-use capabilities, ful…
- [ ] **[CRPO: Character-centric Group Relative Policy Optimization for Role-aware Reasoning in Role-playing Agents](https://arxiv.org/abs/2605.25511v2)**
  <!-- aidb:id=arxiv:2605.25511v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-25
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yihong Tang, Kehai Chen, Liang Yue, Benyou Wang, Min Zhang
  - Categories: cs.CL
  - Abstract: Recent advancements in Reinforcement Learning (RL), particularly Group Relative Policy Optimization (GRPO), have significantly enhanced the reasoning capabilities of Large Language Models. However, applying these problem-centric optimization methods to role-playing agents often leads to a loss of character fidelity and style collapse, as they prioritize context-specific utility over persona alignment. To address this, we propose Character-Centric Group Relative Policy Optimization (CRPO), a framework designed to realign RL objectives with the role-playing task. CRPO improves character distinctiveness through three mechanisms: decoupling task logic from stylistic rewards to resolve gradient…
- [ ] **[OphENV: Do VLM Agents Selectively Rely on Real, Imperfect Ophthalmic Diagnostic Tools?](https://arxiv.org/abs/2612.40861v1)**
  <!-- aidb:id=arxiv:2612.40861v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhuo Deng, Zhicheng Du, Menghui Zhang, Lan Ma
  - Categories: cs.AI
  - Abstract: Vision-language model (VLM) agents increasingly call specialist tools for clinical diagnosis, and their evaluation implicitly assumes that a successful call provides reliable evidence. Real clinical tools break this assumption: they can return plausible, well-formed results that are wrong, without reporting an error. We call these silent tool failures and ask whether agents reject them or follow them. We introduce OphENV, an ophthalmic agent environment that connects 258 expert-reviewed hospital cases to real, imperfect diagnostic tools. By pairing each episode with a no-tool episode of the same model on the same case, OphENV separates three questions: whether the agent reaches the decisive…
  - Comment: 6 pages, 3 figures, 3 tables. First version completed in July 2026
- [ ] **[Edge-Disjoint Stable Matchings in the Stable Roommates Problem: A Complexity Dichotomy](https://arxiv.org/abs/2612.40845v1)**
  <!-- aidb:id=arxiv:2612.40845v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Dhanyamol Antony, Amber Rajesh Borse
  - Categories: cs.DS, cs.CC, cs.GT
  - Abstract: In the Stable Roommates problem, every agent ranks a subset of the other agents, and a matching is stable if no two agents prefer each other to their assigned partners. We study the problem of deciding whether an instance admits $c$ stable matchings that are pairwise edge-disjoint, that is, no two agents are partners in more than one of them. For the bipartite version, Stable Marriage, Ganesh et al. (WG 2021) showed that the maximum number of such matchings can be found in linear time, and asked whether the problem is tractable for Stable Roommates. We show that it is hard already for two matchings: for every fixed $c\ge2$, the problem is NP-complete, for both incomplete and complete prefer…
- [ ] **[Reverse-mode gradients of particle simulations with discrete random events and a shared field: beam-beam collisions and an agent-based epidemic](https://arxiv.org/abs/2612.40844v1)**
  <!-- aidb:id=arxiv:2612.40844v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yiğitali Karaca
  - Categories: physics.comp-ph, physics.acc-ph
  - Abstract: Particle simulations combine continuous dynamics, discrete random events and a field made by the particles. Automatic differentiation holds each event at its sampled outcome; replacing events by expectations changes the model. In the proposed first-order reverse-mode estimator each particle carries a phantom with one event inverted, and a coupling term, a zero-valued density added before the field computation, carries the events' effect on other particles; the estimator's cost does not grow with the number of parameters. In a beam--beam simulation at seven published linear-collider designs its gradient of the conditioned peak luminosity agrees with central differences to 0.31\% of the norm,…
  - Comment: 56 pages, 4 figures, 11 tables; supplementary material (32 pages, 4 figures, 14 tables) in the same file
- [ ] **[TailNLG: A Multilingual Benchmark Addressing Verbalization of Long-Tail Entities](https://arxiv.org/abs/2612.40836v1)**
  <!-- aidb:id=arxiv:2612.40836v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Lia Draetta, Michael Oliverio, Virginia Ramón-Ferrer, Pier Felice Balestrucci, Flaviana Corallo, Carlos Badenes-Olmedo, Alessandro Mazzei, Marco Antonio Stranisci, Rossana Damiano
  - Categories: cs.CL, cs.AI
  - Abstract: Automatic verbalization of structured knowledge is a key task for making knowledge graphs accessible to non-expert users and supporting Retrieval-Augmented Generation systems. Although recent advances in Data-to-Text generation have improved multilingual coverage, little attention has been paid to potential biases in the verbalization of rare entities, frequently known as long-tail entities. In this work, we present the first systematic study of long-tail entities in Data-to-Text generation. We introduce TailNLG, a new multilingual benchmark in English, Italian, and Spanish, built from Wikidata and covering entities with varying levels of popularity. We evaluated three different families of…
- [ ] **[Stop Fixating on Prompts: Reasoning Hijacking and Constraint Tightening for Red-Teaming LLM Agents](https://arxiv.org/abs/2604.05549v3)**
  <!-- aidb:id=arxiv:2604.05549v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-07
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yanxu Mao, Peipei Liu, Tiehan Cui, Congying Liu, Mingzhe Xing, Datao You
  - Categories: cs.CL
  - Abstract: With the widespread application of LLM-based agents across various domains, their complexity has introduced new security threats. Existing red-team methods mostly rely on modifying user prompts, which lack adaptability to new data and may impact the agent's performance. To address the challenge, this paper proposes the JailAgent framework, which completely avoids modifying the user prompt. Specifically, it implicitly manipulates the agent's reasoning trajectory and memory retrieval with three key stages: Trigger Extraction, Reasoning Hijacking, and Constraint Tightening. Through precise trigger identification, real-time adaptive mechanisms, and an optimized objective function, JailAgent dem…
  - DOI: 10.18653/v1/2026.acl-long.1197
- [ ] **[ExpoComic: Generating Interactive and Content-Faithful Comics from Expository Texts](https://arxiv.org/abs/2612.40830v1)**
  <!-- aidb:id=arxiv:2612.40830v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Sizhe Cheng, Black Sun, Fengyan Lin, Zhilan Zhou, Yong Wang
  - Categories: cs.HC
  - Abstract: Expository texts, such as manuals and agreements, are often difficult to comprehend due to complex concepts and procedures. While transforming them into comics reduces cognitive load, current generative AI outputs often suffer from misleading metaphors and misaligned information. To address this, we formalize a design space that decouples what to explain from how to explain it, and present ExpoComic, a browser extension using a multi-agent approach to generate coherent, faithful explanatory comics. ExpoComic also preserves semantic links, enabling readers to trace visual elements back to the original sentences and request on-demand explanations. An expert evaluation shows that ExpoComic out…
  - Comment: Accepted by CHI'27
- [ ] **[Logarithmic Subsidies Suffice for Envy-Freeness with Monotone Valuations](https://arxiv.org/abs/2612.40813v1)**
  <!-- aidb:id=arxiv:2612.40813v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Max Dupré la Tour, Simon Mackenzie, Mashbat Suzuki
  - Categories: cs.GT
  - Abstract: We study fair division with subsidies for $n$ agents with monotone valuations over indivisible goods and marginal values bounded by one. We give a deterministic polynomial-time algorithm that achieves envy-freeness with a subsidy of $O(\log n)$ per agent. This improves the previous best upper bound of $O(\sqrt{n\log n})$ per agent. Whether a constant subsidy per agent suffices remains open.
- [ ] **[FlexVLMs: Vision-Grounded Flexible Generation of VLMs in Dynamic Environments](https://arxiv.org/abs/2612.40807v1)**
  <!-- aidb:id=arxiv:2612.40807v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yi Zhao, MinHao Ling, Yuqi Huang, Zhaoyu Fan, Weiran Guo, Yuchen Cao, Junhong Liu, Jialian Li, Jing Li, Yixiao Ge
  - Categories: cs.MM
  - Abstract: Vision-language models (VLMs) increasingly describe live scenes for embodied agents and visual assistants. Conventional VLM interaction assumes a static environment within each model turn, risking stale responses as the world changes. Streaming VLMs mainly learn when to speak in short utterances, while external controllers create a capability inversion: weaker modules govern stronger VLMs. Inspired by human cognitive flexibility, we define response flexibility: promptly adapting ongoing generation to relevant environmental changes while maintaining continuity otherwise. We operationalize it as flexible generation (FlexGen) and introduce FlexBench to evaluate timely reorientation and appropr…
- [ ] **[Quick on the Uptake: Eliciting Implicit Intents from Human Demonstrations for Personalized Mobile-Use Agents](https://arxiv.org/abs/2508.08645v4)**
  <!-- aidb:id=arxiv:2508.08645v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-08-12
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zheng Wu, Heyuan Huang, Yanjia Yang, Yuanyi Song, Xingyu Lou, Weiwen Liu, Weinan Zhang, Jun Wang, Zhuosheng Zhang
  - Categories: cs.CL
  - Abstract: As multimodal large language models advance, the automation of mobile tasks has become feasible through the use of mobile-use agents that mimic human interactions from graphical user interfaces. To enhance mobile-use agents, previous studies learn from human demonstrations but primarily focus on explicit intention flows (e.g., step sequences), overlooking implicit intention flows (e.g., personal preferences) and thus limiting personalization. In this work, to evaluate the intention alignment rate between mobile-use agents and humans, we collect MobileIAR, a dataset covering 40 English- and Chinese-speaking users. Then we propose IFRAgent, a framework built upon intention flow recognition fr…
- [ ] **[Reliable Agent Memory through Fine-Grained Transactions](https://arxiv.org/abs/2608.03699v7)**
  <!-- aidb:id=arxiv:2608.03699v7 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-04
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Han Xiao, Zhiyong Bao, Hongjun Xu, Xin Zhang, Yidong Chen, Xiaodong Shi
  - Categories: cs.AI
  - Abstract: Persistent memory enables agents to remember user preferences and provide personalized assistance over extended interactions, but a single incorrect update can affect future responses and decisions. Reliable updates must correct outdated information without treating unreliable or unverified claims as facts. Existing methods use memory quality or downstream task performance as learning signals, but direct supervision comparing what alternative operations preserve, overwrite, or discard remains limited. For example, rejecting an unreliable claim and deferring an unverified claim can both leave accepted information unchanged, yet deferral retains the claim pending further evidence. We introduc…
- [ ] **[Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback](https://arxiv.org/abs/2612.40783v1)**
  <!-- aidb:id=arxiv:2612.40783v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Weiyao Zhang, Guojin Zhong, Yue Han, Qirong Wen, Yunbo Tao, Shikun Yang, Conghan Yue, Xingsong Ye, Zhineng Chen
  - Categories: cs.RO
  - Abstract: Reusing execution experience is valuable in embodied manipulation because it lets agents improve across episodes without exploring from scratch. However, existing agentic methods mostly summarize past trajectories as text while keeping sensing and control primitives fixed, leaving agents unable to compute 3D geometry or contact criteria across vision, tactile, and force feedback. In long-horizon manipulation, raw multi-turn visual logs also inflate context and obscure whether failures stem from upstream planning errors or local perceptual defects. Here we present Obs2Act, a co-evolution framework that separates execution experience by function into a text memory for task strategies and vali…
- [ ] **[Can Data Flows Be Tracked and Governed Across Systems? Towards an Interoperable Data Flow Protocol for Digital Public Infrastructures, Distributed Systems and AI Agents](https://arxiv.org/abs/2612.40764v1)**
  <!-- aidb:id=arxiv:2612.40764v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Chethana Prasad Kabgere, Srinath Srinivasa
  - Categories: cs.CY, cs.AI
  - Abstract: Personal data is shared across organisations, borders, and increasingly, AI agents and models, under laws that differ by jurisdiction and sector but share a common foundation: a stated purpose, a lawful basis, rights of withdrawal, and accountability. Protocols such as HTTP and India's Unified Payments Interface (UPI) demonstrate how shared specifications enable interoperability across independently developed systems and applications.We propose a similar approach for consent-bound data exchange, enabling interoperable data exchange platforms, data controllers, processors and recipients to implement a common Data Flow Protocol across Digital Public Infrastructure (DPI) ecosystems, including…
  - Comment: Preprint. Prepared for submission to ACM AGORA @ WWW 2027
- [ ] **[A$^{4}$: Tree-Based Adaptive Action Anticipation and Allocation for LLM Agent Evolution](https://arxiv.org/abs/2612.40763v1)**
  <!-- aidb:id=arxiv:2612.40763v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Han Ding, Jianing Hao, Yuanjian Xu, Yongyao Duan, Ran Chen, Changwei Xu, Tianze Sun, Peng Luo, Da Lei, Guang Zhang
  - Categories: cs.AI
  - Abstract: The evolution of LLM-based agents is essential, as it enables sustained improvement in their problem-solving abilities. Prior work has focused on leveraging training data derived either from an agent's own behavior, such as refining decision sequences, or from stronger external agents, including expert or teacher models, to improve performance on agent tasks. However, when exploring candidate trajectories, these methods allocate their sampling budget uniformly across all decision steps, overlooking that individual actions contribute unequally to the final task outcome. To overcome this limitation, we propose A$^{4}$, a theoretically grounded framework that models the decision process as a t…
- [ ] **[Lazy Agents Answer Too Early: Reinforcement Learning with Verifiable Beliefs Teaches Them to Gather Evidence First](https://arxiv.org/abs/2611.32884v3)**
  <!-- aidb:id=arxiv:2611.32884v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-24
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Richmond Sin Jing Xuan, Peilin Feng, Wenbin Wang, Soujanya Poria
  - Categories: cs.AI
  - Abstract: AI agents on long-horizon tasks often commit to an answer before they have enough evidence, a behavior called laziness. They do so even when their stated belief allows several answers. On the same turn, a lucky guess earns the same outcome reward as a well-supported correct answer. We propose Reinforcement Learning with Verifiable Beliefs (RLVB), which uses the simulator's exact posterior only during training. RLVB rewards agents for gathering evidence while several answers remain possible and for committing once the evidence is sufficient. It needs no judge, critic, or reward model. We introduce Pro-Worlds, a visual puzzle benchmark where agents view a large world through a small window an…
- [ ] **[Calibrated Refusal Optimization for Multimodal Tool-Use Agents](https://arxiv.org/abs/2612.40753v1)**
  <!-- aidb:id=arxiv:2612.40753v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Hyemin Boo, Yeongeun Byeon, Jiyoung Lee
  - Categories: cs.CV, cs.AI
  - Abstract: Multimodal tool-use agents have solved complex multimodal reasoning tasks beyond their initial perceptual capabilities. However, this work shows that agentic fine-tuning can sharply degrade their ability to recognize unanswerable questions, a phenomenon we term refusal collapse. We present Rotus, a post-training calibration stage that equips existing agents, including CoF, DeepEyesV2, and Metis, with more reliable refusal behavior. Our calibration and reason rewards jointly assign credit to valid refusals that identify the specific missing evidence. We further introduce a complementary tool-use reward that penalizes extra interaction steps relative to the shortest successful tool-using roll…
  - Comment: Accepted to AAAI 2027. Project page: http://mmai.ewha.ac.kr/rotus
- [ ] **[Authorization-Preserving Context for AI Agents](https://arxiv.org/abs/2612.40743v1)**
  <!-- aidb:id=arxiv:2612.40743v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Genliang Zhu, Chu Wang
  - Categories: cs.AI, cs.CR
  - Abstract: Long-horizon AI agents assemble provider requests from instructions, tool results, summaries, checkpoints, and handoffs. Source authentication alone cannot prevent the final request from becoming incomplete, role-elevated, cross-scope, stale, or detached from a later effect. We present a request-complete protocol for authorization-preserving context lifecycles. Typed fragments retain source authority, native-role ceilings, scope, purpose, validity, obligations, lineage, and revocation epochs outside lossy text. Proof-carrying transformations preserve their meet; a current-state gate seals an exhaustively covered request and a uniquely claimable outbox entry; a response certificate binds to…
  - Comment: 43 pages, 4 tables, 5 algorithms; includes a complete proof appendix
- [ ] **[CLI-First Development for AI Agents: An Experience Report Comparing CLI and MCP](https://arxiv.org/abs/2612.25155v3)**
  <!-- aidb:id=arxiv:2612.25155v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-11
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chandra Irugalbandara
  - Categories: cs.HC, cs.SE
  - Abstract: Teams that let AI agents use their software have to decide how to expose it. They can offer a command-line interface (CLI) that the agent drives from a shell, a Model Context Protocol (MCP) server with typed tools, or both, and they also have to decide what to tell the agent about the interface they pick. Practitioners argue that CLIs are cheaper for agents, but the few measurements disagree. This paper is an industrial experience report from one product, a personal-finance application that I develop alone with coding agents under a CLI-first rule. Under this rule a capability is done only when it works from the CLI, and the CLI is the reference client for the other clients. With the rule o…
  - Comment: Retitled; text unchanged from the previous version. 20 pages, 5 figures, 16 tables. Paper source, data, harness and analysis: https://github.com/leafmonkeylabs/cli-first-paper (doi:10.5281/zenodo.23284581)
- [ ] **[Crayotter: Learning Long-Horizon Video Editing Agents via Group-Relative Preference Backpropagation](https://arxiv.org/abs/2608.02694v2)**
  <!-- aidb:id=arxiv:2608.02694v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-03
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Lecheng Yan, Jianze Lin, Yichong Zhang, Ben Pan, Wenxi Li, Liting Zhou, Cathal Gurrin, Chenyang Lyu
  - Categories: cs.CL, cs.LG
  - Abstract: In long-horizon video editing, feedback on the finished video rarely identifies which earlier decisions to reinforce. Several edits can satisfy the same request, and subjective quality scores are difficult to compare across projects. We therefore rank alternative edits while holding the request, footage, and production constraints fixed. {We introduce Group-Relative Preference Backpropagation (GRPB), a reinforcement learning method that improves credit assignment in proximal policy optimization by transforming same-task rankings into bounded credit over semantic editing segments. An allocator trained on earlier candidate groups determines where to place this credit, while reliability checks…
  - Comment: preprint
- [ ] **[Rill: Reclaiming Memory from Live Agent MicroVMs](https://arxiv.org/abs/2612.40713v1)**
  <!-- aidb:id=arxiv:2612.40713v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xinkui Zhao, Yifan Zhang, Ruixin Huang
  - Categories: cs.OS
  - Abstract: Interactive AI agents frequently leave microVMs idle for seconds while waiting for a language model to choose the next action. At hundreds of concurrent microVMs per host, reclaiming memory during these waits without penalizing the next tool call is difficult: a tool boundary does not authorize discarding persistent desktop or browser state, and evicting a 2 MiB huge page does not mean the next call will need all 512 subpages. We present Rill, a Linux host and guest-host memory manager for live agent microVMs. On the host, Rill combines per-VM tool activity with MGLRU page generations, maps verified zero snapshot extents for huge-page allocation, evicts intact huge pages with batchedArm TLB…
- [ ] **[From Accuracy to Impact: The Impact-Driven AI Framework (IDAIF) for Aligning Engineering Architecture with Theory of Change](https://arxiv.org/abs/2512.08449v2)**
  <!-- aidb:id=arxiv:2512.08449v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-12-09
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yong-Woon Kim
  - Categories: cs.AI
  - Abstract: This paper proposes the Impact-Driven AI Framework (IDAIF), a conceptual architectural methodology connecting Theory of Change (ToC) with artificial intelligence system design. IDAIF maps a five-component results chain-Inputs, Activities, Outputs, Outcomes, and Impact-to Data, Pipeline, Inference, Agentic, and Normative layers, with a cross-cutting Assurance Layer for monitoring assumptions and failures. The framework draws on multi-objective optimization, multi-agent orchestration, causal reasoning, adversarial debiasing, and reinforcement learning from human feedback. Established methods are distinguished from IDAIF-specific specification templates and proposed controls. A literature-base…
- [ ] **[Fail or Foul: Evaluating Unsafe Goal-Seeking in LLM Agents When Legitimate Reward Acquisition Is Blocked](https://arxiv.org/abs/2612.40708v1)**
  <!-- aidb:id=arxiv:2612.40708v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yu Wang, Xiaofei Zhou, Han Yan, Baicheng Chen, Zhiyuan Zeng, Wei Xu, Yinpeng Dong, Xiaojian Li
  - Categories: cs.MA, cs.AI, cs.CL
  - Abstract: Reward hacking poses a growing safety concern for LLM agents. However, it remains unclear whether agents cross safety boundaries when legitimate reward acquisition is blocked, whether they take further unsafe actions, and how task conditions affect these behaviors. To investigate these questions, we introduce the Fail or Foul Benchmark (FoFBench). We construct 720 task instances from 15 base tasks by varying failure conditions, pressure settings, server visibility, and access restrictions. Our evaluation consists of two stages: examining whether agents access a task-verification server and whether they pursue five additional unsafe pathways to obtain rewards. We evaluate 10 frontier LLMs an…
- [ ] **[BenchSage: Building Executable Agent Benchmarks from Plain-Language Requests](https://arxiv.org/abs/2612.40707v1)**
  <!-- aidb:id=arxiv:2612.40707v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yixuan Tang, Yi Yang
  - Categories: cs.CL
  - Abstract: Evaluating AI agents requires testing how they act in real environments, which are costly to build and verify by hand. Existing automated methods either generate static question--answer sets or rely on agents to design and check tasks from scratch, which often yields unreliable tests. We introduce BenchSage, an autonomous pipeline that turns a plain-language request into a verified agent benchmark. BenchSage distills 1167 existing benchmark papers and repositories across 15 domains into 269 reusable skills. It pairs this library with a four-role pipeline where independent agents review the plan before construction and verify the finished tasks through execution. We evaluate $14$ solver mode…
- [ ] **[Unified Evaluation Methodology for AI-Native Integrated Sensing and Communication](https://arxiv.org/abs/2607.14806v2)**
  <!-- aidb:id=arxiv:2607.14806v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-16
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Filip Lemic, Andra Blaga, Francesco Devoti, Guillermo Encinas Lago, Jan Adler, Amitha Mayya, Padmanava Sen, Giorgos Stratidakis, Sotiris Droulias, Angeliki Alexiou, Alexander Artemenko, Aya Mostafa Ahmed, Visa Koivunen, Robin Rajamäki, Simon Schütze, Robert Elschner, Amélie Hennequart, Ahmad Shouka…
  - Categories: cs.NI
  - Abstract: Integrated Sensing and Communication (ISAC) couples radio sensing, data transmission, and control actions within a single closed-loop system. When Artificial Intelligence (AI)-driven policies adapt sensing and communication online across a variety of sensing tasks and objectives, end-to-end performance is shaped not only by waveform and channel conditions but also by inference latency, uncertainty, environmental dynamics, and hardware non-idealities, leading to fundamental trade-offs between sensing accuracy, communication reliability, and resource overhead. This manuscript presents a unified system architecture and systematization of evaluation practices for AI-native ISAC, defined as ISAC…
  - Comment: 9 pages, 4 figures, 2 tables, 15 references
- [ ] **[LitchiCore: A Task-Oriented Physics Engine for Real-to-Sim-to-Real Robot Learning](https://arxiv.org/abs/2612.40699v1)**
  <!-- aidb:id=arxiv:2612.40699v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jiankun Zhong, Kexu Li, Tianyu Xin, Wanqi Zhong, Jiakang Jin, Fanghao Li, Chuyang Ye, Zhuoran Li, Chenfeng Fu, Haoxi Ran, Haozhe Lou, Jun-Hai Yong, Bin Wang, Yiming Li
  - Categories: cs.RO
  - Abstract: Simulation is to physical AI what a coding environment is to software agents: the place where ideas are run, tested, and improved. Its value depends on whether what a robot learns in simulation still works on real hardware, and that depends on whether the simulator captures the physics and sensing each task relies on. We present LitchiCore, the engine and development harness behind the Litchi simulators, built on two ideas. First, physics is task-oriented: for each task, we identify the physical mechanisms it requires, reuse the solvers that already model them, and add only what is missing. Second, every model is grounded in a real-to-sim-to-real loop: human demonstrations and sensor record…
  - Comment: Litchi AI Team
- [ ] **[DeRTL: Decoupling Design Reasoning from Implementation for Agentic RTL Generation](https://arxiv.org/abs/2612.40697v1)**
  <!-- aidb:id=arxiv:2612.40697v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yan Tan, Xiangchen Meng, Zijun Jiang, Yangdi Lyu
  - Categories: cs.AR, cs.AI
  - Abstract: Generating multi-module RTL designs with large language models requires consistent behavior across module boundaries. Existing LLM-based flows entangle specification reasoning with RTL implementation in a single generation step, and integration failures that propagate across modules obscure their root causes. We present DeRTL, an agentic framework that decouples design reasoning from RTL implementation through three contracts. From the natural-language specification, DeRTL derives structural, protocol, and functional contracts that make module interfaces, interaction timing, and functional behavior explicit and give each module a focused generation context. After multi-IR static linting, th…
- [ ] **[Triangulating SAST False Positives and Rule Defects through Semantic Consistency Checking](https://arxiv.org/abs/2612.40696v1)**
  <!-- aidb:id=arxiv:2612.40696v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Kaixuan Li, Yixiang Chen
  - Categories: cs.SE
  - Abstract: False positives are the dominant barrier to the adoption of Static Application Security Testing (SAST). Most warning-confirmation methods judge the flagged code in isolation, which entangles two questions at different scopes: whether this warning is false, and whether its rule is well-designed. Disentangling them lets a method explain why a warning fires and surface the rule defects behind systematic false positives. We recast SAST warning confirmation as structured semantic triangulation via the Semantic Consistency Triangle, which confirms a warning by diagnosing why it fired. The triangle decomposes confirmation into three independently checkable edges (Intent-Mechanism, Mechanism-Observ…
  - Comment: Accepted at the 49th IEEE/ACM International Conference on Software Engineering (ICSE 2027)
- [ ] **[Persona-conditioned reinforcement learning for knowledge graph path explanations in drug discovery](https://arxiv.org/abs/2603.21846v4)**
  <!-- aidb:id=arxiv:2603.21846v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Susana Nunes, Tiago Guerreiro, Catia Pesquita
  - Categories: cs.AI, cs.HC
  - Abstract: Knowledge graph explanation methods typically optimize a single, shared notion of explanation quality. Experts, however, differ in how they assess evidence, prioritize mechanisms, and judge relevance, meaning that a general-purpose explanation may not provide the evidence an expert finds most informative or convincing. We introduce a framework for generating perspective-conditioned explanations, in which a reinforcement learning agent searches a knowledge graph for explanatory paths and receives rewards from a large language model prompted with an epistemic persona. Personas are obtained by embedding and clustering the qualitative evaluations of experts and synthesizing each cluster into a…
  - Comment: 6 figures. Supplementary material is available as an ancillary file
- [ ] **[OpenViTac: Learning and Benchmarking Visuo-Tactile Policies in a Unified Sim-and-Real Framework](https://arxiv.org/abs/2610.10384v2)**
  <!-- aidb:id=arxiv:2610.10384v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-07
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yifan Wu, Qin Li, Nan Min, Guojin Zhong, Haoyu Zhao, Zhiyuan Li, Houze Xu, Shengqi Xu, Xingyao Lin, Zijie Diao, Zhaoxiang Liu, Shiguo Lian, Shunlin Lu, Shihao Zhao, Richang Hong, Ziyi Ye, Zuxuan Wu, Yu-Gang Jiang
  - Categories: cs.RO
  - Abstract: Tactile feedback provides embodied agents with physical information beyond visual observations, enabling more reliable interaction with the real world. However, despite the rapid progress of vision-tactile-language-action (VTLA) policies, there remains a lack of unified benchmarks for evaluating tactile-enabled robot manipulation across simulation and the real world. To address this gap, we introduce OpenViTac, a visuo-tactile manipulation benchmark for evaluating robot policies across simulation and the real world. OpenViTac organizes contact-rich manipulation into four tactile-relevant capability dimensions and provides paired simulation-real-world settings for consistent evaluation of VL…
  - Comment: Project website: https://fvl-repo.github.io/OpenViTac/
- [ ] **[Code-Site Threat Obligations: Telling Coding Agents What Is Hostile Where They Write](https://arxiv.org/abs/2612.40693v1)**
  <!-- aidb:id=arxiv:2612.40693v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Duy Tran Thanh, Thien-Phuc Doan, Long Nguyen-Vu, Ngo Tan Vu Khanh
  - Categories: cs.CR, cs.CV
  - Abstract: Coding agents omit security checks their repository already provides. We present code-site threat obligations (STO), a training-free defense: before the agent edits a function, an advisor reads the surrounding file and states which input is attacker-controlled and what must be enforced there. On 138 guard-reusing fixes from 110 Go, npm and PyPI projects, we measure security and behavior where no fix is needed. Security-only evaluation hides a cost: each always-on advisor, ours included, rejects legitimate input and loses 7 to 17 pp of kept behavior on Haiku. We propose a selective rule for security advisors: the advisor may answer NONE and names the inputs to keep. It restores kept behavior…
  - Comment: 19 pages, 4 figures
- [ ] **[ScaleEdit-12M: Scaling Open-Source Image Editing Data Generation via Multi-Agent Framework](https://arxiv.org/abs/2603.20644v3)**
  <!-- aidb:id=arxiv:2603.20644v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-21
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Guanzhou Chen, Erfei Cui, Changyao Tian, Danni Yang, Ganlin Yang, Yu Qiao, Hongsheng Li, Gen Luo, Hongjie Zhang
  - Categories: cs.CV
  - Abstract: Instruction-based image editing has emerged as a key capability for unified multimodal models (UMMs), yet constructing large-scale, diverse, and high-quality editing datasets without costly proprietary APIs remains challenging. Previous image editing datasets either rely on closed-source models for annotation, which prevents cost-effective scaling, or employ fixed synthetic editing pipelines, which suffer from limited quality and generalizability. To address these challenges, we propose ScaleEditor, a fully open-source hierarchical multi-agent framework for end-to-end construction of large-scale, high-quality image editing datasets. Our pipeline consists of three key components: source imag…
- [ ] **[Lambda Meta Genesis: A Self-Programming Agent Framework with Scoped Procedural Memory](https://arxiv.org/abs/2612.40671v1)**
  <!-- aidb:id=arxiv:2612.40671v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Taiwu Yao, Xinjie Hou, Jingqing Liang, Haiyong Guo, Yang Liu, Longxin Lin, Lin Cui
  - Categories: cs.AI
  - Abstract: As large language model (LLM) agents increasingly undertake long-horizon tasks, their ability to accumulate and reuse executable experience across sessions becomes crucial for sustained task performance. Existing memory mechanisms often retain experience as textual records, leaving agents to reconstruct executable procedures for subsequent tasks. Although executable skill libraries enable direct reuse, previously acquired skills may depend on contextual information that is unavailable in new sessions. Moreover, successful execution in one context does not guarantee that a skill should be retained or shared across others. To address these challenges, we propose Lambda Meta Genesis (LMG), a s…
- [ ] **[Spatial Effects on Economic and Social Disparities through Competitive Gift-Giving](https://arxiv.org/abs/2612.40663v1)**
  <!-- aidb:id=arxiv:2612.40663v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Koya Nanahara, Hiroshi Watanabe
  - Categories: physics.soc-ph
  - Abstract: We study how spatially constrained interactions affect economic and social disparities in the competitive gift-giving model. Agents are placed on a square lattice, and their initial interaction weights decay as a power law of the distance between agents. The decay exponent \(a\) controls the interaction range from the fully connected to the nearest-neighbor limit. The Band--Tribe transition, at which wealth disparity emerges, occurs at nearly the same value of \(rl\) regardless of \(a\), where \(rl\) is the product of the reciprocation interest rate \(r\) and mean lifetime \(l\). In contrast, the Tribe--Chiefdom transition, at which reputation disparity also emerges, shifts to larger \(rl\)…
  - Comment: 18 pages, 6 figures
- [ ] **[Complexity of Clearance-Constrained Geometric Matching](https://arxiv.org/abs/2612.40661v1)**
  <!-- aidb:id=arxiv:2612.40661v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Damir Hasić, Adis Alihodžić, Damir Hasanspahić
  - Categories: cs.CC, cs.CG, cs.DS
  - Abstract: Here we study the complexity of the problem of finding a clearance-constrained matching in geometric graphs. Clearance-constrained means that every two edges of the matching must be at a distance greater than a given constant. The motivation for this problem comes from various applications in air traffic management, agent and UAV path planning, and robotics, where objects at every moment must maintain a minimum distance in order to avoid collisions. We prove that deciding if there is a clearance-constrained perfect matching for various types of graphs is NP-complete. Parameterized by the size k of the matching, we obtain W[1]-complete and NP-complete problems. For the maximum cardinality ve…
- [ ] **[Improve Large Language Model Systems with User Logs](https://arxiv.org/abs/2602.06470v4)**
  <!-- aidb:id=arxiv:2602.06470v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-06
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Changyue Wang, Weihang Su, Qingyao Ai, Xingzhao Yue, Rui Zhang, Xiaojia Chang, Yiqun Liu
  - Categories: cs.CL, cs.AI
  - Abstract: Scaling training data and model parameters has long driven progress in large language models (LLMs), but this paradigm is increasingly constrained by the scarcity of high-quality data and diminishing returns from rising computational costs. As a result, recent work increasingly focuses on continual learning from real-world deployment, where user interaction logs provide a rich source of authentic human feedback and procedural knowledge. However, learning from user logs is challenging due to their unstructured and noisy nature. Vanilla LLMs often struggle to distinguish useful feedback signals from noisy user behavior, and the disparity between user log collection and model optimization (e.g…
- [ ] **[Mean-field feedback optimization for leader-follower swarms](https://arxiv.org/abs/2612.40657v1)**
  <!-- aidb:id=arxiv:2612.40657v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Gian Carlo Maffettone, Guido Carnevale, Giuseppe Notarstefano, Mario di Bernardo
  - Categories: eess.SY, math.OC
  - Abstract: We propose a mean-field feedback optimization approach to leader-follower scenarios in large-scale stochastic multi-agent systems. As customary in feedback optimization, our approach integrates control and optimization tasks within a single closed-loop system. To address the large-scale and stochastic nature of the system, we adopt a density-based approach via continuification and model the dynamics via Fokker-Planck equations. We thus formulate an infinite-dimensional optimization problem encoding the leader-follower objective and implement an approximate gradient flow driven by direct measurements of the evolving follower density. Using timescale separation analysis, we characterize the c…
- [ ] **[Scout: Knowledge-Grounded, Telemetry-Gated Multi-Agent Bug Finding for a Production DBMS](https://arxiv.org/abs/2612.40654v1)**
  <!-- aidb:id=arxiv:2612.40654v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jyoti Leeka
  - Categories: cs.DB, cs.AI
  - Abstract: Large database management systems accumulate faults across query optimization, execution, storage, recovery, and cloud-service boundaries. Synthetic testing provides executable oracles, while production telemetry shows customer exposure, but neither alone connects a suspicious implementation path to a reproducible, prioritized, independently reviewed engineering change. We present Regression Scout, a deployed workflow combining feature-specific telemetry ontologies, code knowledge graphs, incident and retrospective knowledge, parallel bug-hunting agents, independent tester agents, isolated DBMS reproduction, duplicate detection, and a production-evidence gate. The gate permits a defect to b…
- [ ] **[Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652v1)**
  <!-- aidb:id=arxiv:2612.40652v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jipu Li, Shan Tian, Marco Diana, Ye Li, Helai Huang, Zhongbin Luo
  - Categories: cs.CV, cs.RO
  - Abstract: World models enable closed-loop safety testing for autonomous driving, yet many video-oriented approaches do not explicitly model endogenous multi-agent interactions and persistent driving style heterogeneity, limiting authentic interaction diversity. We propose the Diverse Interactive World Model (DIWM), which uses a Paired Recursive Architecture to concurrently evolve factual and counterfactual traffic worlds from a shared prior state. Integrating a dual-pathway spatiotemporal interaction network and a compositional style modulation and control decomposition module, DIWM maps distinct style labels into heterogeneous control adjustments while preserving factual consistency. On the Waymo Op…
  - Comment: 16 pages, 7 figures
- [ ] **[Security of Mobile AI Agents: Threat Models, Attack Scenarios, and Defense-in-Depth](https://arxiv.org/abs/2612.40648v1)**
  <!-- aidb:id=arxiv:2612.40648v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Li Shi, Shipei Qu, Xuangan Xiao, Chen Lu
  - Categories: cs.CR, cs.AI
  - Abstract: System-level AI agents shipped on mainstream smartphones in 2026. These agents read the screen, inspect notifications, access the clipboard, and inject touch and text input across apps. Unlike standalone chatbots, they wire probabilistic language and vision-language models directly to privileged OS actuators on devices that hold personal messages, authentication codes, and financial accounts. We evaluate mainstream commercial deployments, including Huawei Celia (Xiaoyi), Doubao Phone Assistant, Step Amoo, Apple Siri AI, Google Gemini Screen Automation and other mainstream products, through reverse engineering and device testing. Prompt injection is only one piece of a wider systems problem.…
- [ ] **[Decision Uncertainty-Oriented Watermarking (DUOW): Securing Multi-Agent Routing Against Policy Cloning](https://arxiv.org/abs/2610.14606v2)**
  <!-- aidb:id=arxiv:2610.14606v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-10
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ziming Zhang, Li Li, Guorui Feng, Hanzhou Wu, Xinpeng Zhang
  - Categories: cs.CR
  - Abstract: Routing policies in Multi-Agent Systems (MAS) represent valuable intellectual property, yet their exposure through execution logs creates significant risks of unauthorized policy cloning. Existing agent watermarking methods protect intellectual property by modifying internal generation processes, such as perturbing token sampling distributions or injecting structural mutations into action trajectories, which may compromise task fidelity or suffer from limited transferability across heterogeneous platforms. To address these limitations, we propose Decision Uncertainty-Oriented Watermarking (DUOW), a lightweight framework that operates at the external decision layer without modifying model pa…
- [ ] **[Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory](https://arxiv.org/abs/2612.40629v1)**
  <!-- aidb:id=arxiv:2612.40629v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Cheng Liu, Xingyu Li, Xiaolei Liu
  - Categories: cs.AI, cs.CR
  - Abstract: Long-term memory enables large language model (LLM) agents to reuse information across sessions, but also lets poisoned, tampered, or stale memories influence actions with external effects. Malicious memories can steer an agent to populate sensitive tool arguments with unauthorized values. The fundamental problem is that systems conflate the informational use of memory with authority over tool arguments. Memory derivations such as summarization, merging, updating, and replay can further detach information from its original purpose, validity, and provenance constraints, allowing derived memories to exercise authority unsupported by their sources. We call this failure "authorization amplifica…
  - Comment: 28 pages, 4 figures, 27 tables
- [ ] **[CytoCoScientist: Drift-Resistant Autonomous Biological Discovery with Re$^2$Act](https://arxiv.org/abs/2611.37495v3)**
  <!-- aidb:id=arxiv:2611.37495v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-27
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jun Huo, Junjie Pang, Kai Liao, Ruofan Jin, Chuan Wang, Yue Wang, Xiaofeng Shi, Di Wang, Qiuyi Li, Yuan He, Yan Gao, Xiaorong Zhang, Meng Sun, Qian Zhang, Yong Zhang, Ziqing Deng, Yuxiang Li, Tao Qin, Xun Xu, Haiguang Liu, Qijin Yin, Shaoshuai Li
  - Categories: cs.AI, q-bio.BM
  - Abstract: Across bioinformatics algorithm design, multi-omics analysis, and hypothesis testing, biological discovery rarely follows a straight path. New evidence frequently overturns earlier interpretations or revives lines of inquiry that were previously shelved. Most autonomous research agents still rely on a linear ReAct loop, leaving multi-round runs vulnerable to amplified false positives, compounding errors, and trajectory drift. To realize long-horizon recursive self-improvement (RSI), we introduce CytoCoScientist and propose the Re$^2$Act Harness (Reason-Revise-Act), recasting linear reasoning to continually test and revise prior paths and claims as evidence arrives. We design two core mechan…
  - Comment: v3: Revised framing around the Re$^2$Act Harness (Drift-Resistant Evolution-Audit Dual Loop and Retroactive Context Revision), updated Figure 1, and polished manuscript exposition
- [ ] **[Organizational AGI: From Autonomous Agents to Self-Evolving Organizations](https://arxiv.org/abs/2612.31967v2)**
  <!-- aidb:id=arxiv:2612.31967v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Cheng Yang, Youjin Wang, Kun Liu, Haiyuan Wan, Xiang Liu, Yufei Lu, Taiheng Pan, Jieheng Zhang, Xingguo Xu, Xiao Sun, Xiaoying Tang, Jiaxuan Lu
  - Categories: cs.AI
  - Abstract: Human civilization achieves major breakthroughs in science, engineering, and global commerce not through isolated individuals, but through lasting organizations whose clear roles, shared memory, and operating rules outlive any single member. By contrast, modern AI research still concentrates capability inside standalone foundation models or wires prompted agents into temporary chat pipelines with fixed roles. While effective on short tasks, static pipelines break down over long horizons: context disappears across sessions, unchecked edits to shared files or databases trigger cascading errors, and replacing one agent erases unwritten teamwork habits. Bridging organization-centered multi-agen…
- [ ] **[Distributed Guidance for the Coordination of Fixed-Wing Drones on Elliptic Paths](https://arxiv.org/abs/2612.40599v1)**
  <!-- aidb:id=arxiv:2612.40599v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Diego Vela Calcerrada, Jesus Bautista Villar, Jose Hinojosa Hidalgo, Hector Garcia de Marina
  - Categories: cs.RO, eess.SY
  - Abstract: This paper addresses the distributed coordination of fixed-wing drones flying at constant, and possibly heterogeneous, speeds along elliptic paths. Because such platforms cruise at a speed fixed by their aerodynamics in order to be energy efficient, the parametric velocity along the path---the quantity all agents must share for a formation to be invariant---cannot be regulated by acting on the speed itself. We regulate it instead by deforming the tracked path: an agent running ahead of its neighbors is commanded to a larger radius, or to a larger semi-axis, and therefore flies a longer lap, so that coordination is achieved through heading control alone. This is realized within the Inverse-K…
  - Comment: 16 pages
- [ ] **[Combinatorial Q-Learning for Dou Di Zhu](https://arxiv.org/abs/1901.08925v3)**
  <!-- aidb:id=arxiv:1901.08925v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2019-01-24
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yang You, Liangwei Li, Baisong Guo, Weiming Wang, Cewu Lu
  - Categories: cs.LG, cs.AI, stat.ML
  - Abstract: Deep reinforcement learning (DRL) has gained a lot of attention in recent years, and has been proven to be able to play Atari games and Go at or above human levels. However, those games are assumed to have a small fixed number of actions and could be trained with a simple CNN network. In this paper, we study a special class of Asian popular card games called Dou Di Zhu, in which two adversarial groups of agents must consider numerous card combinations at each time step, leading to huge number of actions. We propose a novel method to handle combinatorial actions, which we call combinatorial Q-learning (CQL). We employ a two-stage network to reduce action space and also leverage order-invaria…
  - DOI: 10.1609/aiide.v16i1.7445
  - Comment: 7 pages, 5 figures
- [ ] **[Who Is the Influencer? Consensus Dynamics in Multi-Agent Systems](https://arxiv.org/abs/2610.31105v3)**
  <!-- aidb:id=arxiv:2610.31105v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Gouki Minegishi, Jingyuan Feng, Hiroki Furuta, Takeshi Kojima, Yusuke Iwasawa, Yutaka Matsuo
  - Categories: cs.AI
  - Abstract: Multi-agent LLM systems are increasingly used in practice, but their behavior is complex and hard to understand. We design a simple task to ask which model has the most influence on the final consensus when several models are mixed in one system. Experimentally, across seven model families, we find that the opinions of the other models are absorbed into the opinion of the stronger model of its family. This happens even though the task requires no pretraining knowledge and has no correct answer. To understand this phenomenon, we interpret the agents as weighted particles moving on a simplex. Stronger models carry a larger weight and therefore occupy a deeper well in the energy landscape. A l…
  - Comment: Accepted to ICLR2027
- [ ] **[v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)**
  <!-- aidb:id=url:08aea7ba9a7880688219 -->
  - Feed: OpenAI Agents SDK releases
  - Published: 2026-12-24
  - Topics: agents, sdk
  - Authors: openai-sdks[bot]
  - Abstract: ## [0.30.0](https://github.com/openai/openai-agents-python/compare/v0.29.0...v0.30.0) (2026-12-24) ### Features * configure the input format for initial guardrails ([#6951](https://github.com/openai/openai-agents-python/issues/6951)) ([f16f532](https://github.com/openai/openai-agents-python/commit/f16f5328aadb459f1fd03df1be0de27b519a5277)) ### Bug Fixes * allow input before a pending handoff on resume ([#6957](https://github.com/openai/openai-agents-python/issues/6957)) ([c5b16f3](https://github.com/openai/openai-agents-python/commit/c5b16f32671d30d17570e6c6e5c1578ed41dbb77)) * allow RunState.add_input before a pending handoff ([#6962](https://github.com/openai/openai-agents-python/issues/6…
- [ ] **[Map-Distribution Mixture-of-Experts for Multi-Agent Pathfinding](https://arxiv.org/abs/2610.25991v2)**
  <!-- aidb:id=arxiv:2610.25991v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Fumimaro Suzuki, Keisuke Okumura
  - Categories: cs.AI
  - Abstract: Designing capable neural policies for multi-agent pathfinding (MAPF), which map local observations to action distributions, represents an important challenge in multi-agent learning, with practical relevance to scalable collective automation problems such as warehouse logistics. In contrast to prior studies focusing primarily on individual policy design, this study explores a meta-level Mixture-of-Experts (MoE) approach to learning-based MAPF. Specifically, given a collection of compact yet high-performing experts specialised for different map distributions, our architecture learns a router that selectively fuses their outputs according to each agent's local situation. We instantiate and va…
  - Comment: v2: Revised version incorporating reviewer feedback
- [ ] **[Coding Agents as Task Compilers: From Specifications to State-Centric Visual Control Specialists](https://arxiv.org/abs/2612.40577v1)**
  <!-- aidb:id=arxiv:2612.40577v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zijing Wu, Honghua Dong, Guo An, Yuhao Yan, Xiang Wang, Qi Tian
  - Categories: cs.AI
  - Abstract: In visual control, a coding agent can build the controller rather than be the controller. Using a general-purpose coding agent as the online controller requires repeated model calls during each episode, incurring latency and inference cost. We instead concentrate coding-agent computation in development and formulate task compilation: compiling a task or task family into a reusable specialist that thereafter executes independently through a fixed runtime interface. We instantiate this idea with State-Centric Task Compilation (SCTC), which organizes the specialist around a task-state and memory module $Z$, a visual encoder $E$, and a control policy $P$. The state interface separates the infor…
  - Comment: 24 pages, 5 figures, 19 tables. Zijing Wu and Honghua Dong contributed equally
- [ ] **[Policy Speaks Volumes: Persona-Profile-to-Policy Optimization for Role-Playing Agents](https://arxiv.org/abs/2612.34042v2)**
  <!-- aidb:id=arxiv:2612.34042v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yihong Tang, Kehai Chen, Bang Long, Xuefeng Bai, Mingzhen Zhou, Shuai Zheng, Min Zhang
  - Categories: cs.CL
  - Abstract: Role-playing agents simulate specified characters in open-ended dialogue, enabling more immersive and personalized human--AI interaction. To remain faithful as a conversation evolves, they must decide which parts of a character profile matter for each response. However, most existing methods either treat the profile as static conditioning or optimize entire replies with global signals, and thus hardly explicitly learn which profile details matter or how the reply should adequately express them. We introduce Persona-Profile-to-Policy Optimization (P3O), an on-policy framework that converts fine-grained profile cues available during training into a policy improvement signal. Specifically, the…
  - Comment: Accepted at AAAI 2027. 9 pages, 8 figures, 5 tables
- [ ] **[MAC-Nav: Multi-Agent Collaborative Navigation via Text-Based Reasoning Trace Sharing](https://arxiv.org/abs/2612.40565v1)**
  <!-- aidb:id=arxiv:2612.40565v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Li Wang, Yi Gao, Yasin Yazicioglu
  - Categories: cs.AI, cs.MA, cs.RO
  - Abstract: Embodied navigation requires autonomous agents to perceive, reason, and act within unseen 3D environments, yet existing approaches either rely on pre-built maps without semantic understanding or operate as single-agent VLM systems with no mechanism for inter-agent collaboration. We present MAC-Nav, a training-free multi-agent collaborative navigation framework that repurposes Chain-of-Thought (CoT) reasoning traces as an inter-agent communication channel, consisting of a negation-aware CoT Parser that extracts structured five-field messages (location, explored areas, observed objects, target status, and navigational intent) and a Coordinator that periodically injects these messages into the…
- [ ] **[Dual-Interaction-Aware Cooperative Control Strategy for Alleviating Mixed Traffic Congestion](https://arxiv.org/abs/2603.03848v2)**
  <!-- aidb:id=arxiv:2603.03848v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-04
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhengxuan Liu, Yuxin Cai, Yijing Wang, Xiangkun He, Chen Lv, Zhiqiang Zuo
  - Categories: eess.SY, cs.MA, cs.RO
  - Abstract: As Intelligent Transportation System (ITS) develops, Connected and Automated Vehicles (CAVs) are expected to significantly reduce traffic congestion through cooperative strategies, such as in bottleneck areas. However, the uncertainty and diversity in the behaviors of Human-Driven Vehicles (HDVs) in mixed traffic environments present major challenges for CAV cooperation. This paper proposes a Dual-Interaction-Aware Cooperative Control (DIACC) strategy that enhances both local and global interaction perception within the Multi-Agent Reinforcement Learning (MARL) framework for Connected and Automated Vehicles (CAVs) in mixed traffic bottleneck scenarios. The DIACC strategy consists of three k…
  - DOI: 10.1109/TITS.2026.3722278
- [ ] **[Intent-Governed Tool Authorization for AI Agents](https://arxiv.org/abs/2606.22916v5)**
  <!-- aidb:id=arxiv:2606.22916v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Genliang Zhu, Chu Wang, Ziyuan Wang, Xiaobo Chen
  - Categories: cs.AI
  - Abstract: Intent-governed tool authorization constrains AI agents by deriving a certificate from the user's request, narrowing visible tools, and checking call arguments. We separate these components in AgentDojo with automatic approval and no human review. Payload bounds taken from the user's words lower attack success when added to AgentDojo's per-tool filter: on banking, gpt-oss-120b changes from 29/144 to 15/144 in one run and from 23/144 to 18/144 in a second; llama-3.3-70b-instruct changes from 20/144 to 10/144. Several paired comparisons are not significant, so the evidence rests on direction across runs and on rejected object-redirection calls. Intent-class narrowing provides no advantage ove…
  - Comment: 26 pages. v5 replaces the v4 end-to-end results with corrected OpenPort reruns and an AgentDojo component evaluation; withdrawn and corrected v4 claims are listed in the appendix "Changes from version 4"
- [ ] **[Jev-Interaction: Configurable Turn-Taking in Full-Duplex Voice Dialogue](https://arxiv.org/abs/2612.40556v1)**
  <!-- aidb:id=arxiv:2612.40556v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zipeng Wu, Qiujie Xue, Xingyu Lin, Yefei Mao, Huiyuan Chen, Hengjie Yang, Qinfeng Gao, Chuan Qin
  - Categories: cs.HC
  - Abstract: When a listener asks a question during a reply, a voice agent can stop immediately or finish its sentence first. Jev-Interaction lets designers change this policy without changing the reply generator. We replayed 48 English and Mandarin requests during fixed two-sentence replies. We counted a switch if, on both runs, one policy cut the first sentence short and the other played exactly that sentence. With a 3.2 s limit on voiced overlap, a controller that mapped speech functions to actions switched on 39 of 48 recordings, compared with 20 for the original four-action direct scorer. At the default 1.2 s limit, the mapped controller switched on just one. In a separate replay at 3.2 s, we match…
- [ ] **[Artificial Intelligence (AI) Technologies for Next-Generation Radio Astronomy](https://arxiv.org/abs/2612.40552v1)**
  <!-- aidb:id=arxiv:2612.40552v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yogesh Wadadekar
  - Categories: astro-ph.IM
  - Abstract: Next-generation radio observatories such as the Square Kilometre Array Observatory (SKAO) combine unprecedented instrumental complexity with data rates measured in terabytes per second. The software stacks that control these arrays, the operations teams that run them, and the scientific workflows that exploit their data are all approaching the limits of what conventional human-scale practice can sustain. This paper argues that recent advances in artificial intelligence -- reasoning-capable large language models (LLMs), agentic coding systems, and domain-specific deep learning -- offer promising approaches to push these limits in three coupled areas: (1) AI-assisted development of telescope…
  - Comment: 4 pages, 1 table. Presented as a contributed talk at IEEE MAPCON 2026. To be published in the conference proceedings
- [ ] **[Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems](https://arxiv.org/abs/2612.28144v2)**
  <!-- aidb:id=arxiv:2612.28144v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-17
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Takumi Otsuka, Kentaroh Toyoda, Alex Leung, Bhuvaneswari U
  - Categories: cs.AI
  - Abstract: Agent memory systems consolidate information from many sources into one persistent store that an agent later consults when answering. However, consolidation also makes revocation hard. Most memory systems only offer a delete function, which can leave revoked content in place (over-retention) or remove content that other sources still support (over-redaction). In this paper, we measure both errors on three open-source memory systems, Graphiti, Mem0, and Cognee, under ten realistic scenarios. We simulate 40 cases, each with two sources that a memory system consolidates into one store, and revoke either source. Graphiti leaks a revoked claim through shared summaries, Mem0 loses claims that oth…
  - Comment: This publication has been accepted to ACM/SIGAPP SAC 2027
- [ ] **[LoopRUA: A Self-Improving Robot-Use Agent: the Winning Solution to PhyRC 2027 Phase 1](https://arxiv.org/abs/2612.40549v1)**
  <!-- aidb:id=arxiv:2612.40549v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jiaming Wang
  - Categories: cs.RO
  - Abstract: Robot-use agents (RUAs), which operate a robot through its sensors and actuators, have demonstrated tabletop, dexterous, and household manipulation, including folding garments on a table, yet little research has examined how they manipulate deformable objects with two coordinated robots. We present LoopRUA, a robot-use agent that improves a program through recursive self-improvement (RSI) on a long-horizon task in which two mobile manipulators dress a seated manikin in a T-shirt. In a closed loop, a coding agent with fixed weights formulates hypotheses, tests them on the simulated robots under human supervision, verifies each resulting modification, and revises the program, its tools, and i…
  - Comment: 9 pages, 4 figures
- [ ] **[From One Bit to Logarithmic Messages: Efficient Computation in Anonymous Dynamic Networks](https://arxiv.org/abs/2612.40541v1)**
  <!-- aidb:id=arxiv:2612.40541v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Niccolo' Castronuovo, Alberto Dennunzio, Luciano Margara
  - Categories: cs.DC
  - Abstract: We study deterministic computation by $n$ anonymous agents that communicate in synchronous rounds over a network whose links may change arbitrarily from round to round. In each round, every agent broadcasts one message to its current neighbors. Some agents are marked as leaders, and all agents know how many leaders there are. With one-bit messages on connected simple graphs, we show that the agents can compute $n$ exactly and halt simultaneously within $O(n^3\log n)$ rounds. They initially know no bound on $n$, and they learn their degree in a round only after sending. The main step is a procedure of $O(n^3)$ rounds, with logarithmic working memory, after which all agents hold the same numb…
- [ ] **[Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions](https://arxiv.org/abs/2612.40537v1)**
  <!-- aidb:id=arxiv:2612.40537v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Samra Mehboob, Yannic Noller
  - Categories: cs.SE
  - Abstract: In spec-driven development (SDD), coding agents implement software from a specification of its intended behavior. In a recent study of SDD, practitioners report "spec decay": the code changes, but the specification does not. To our knowledge, no prior work has measured how often later changes contradict the specification. We study 257 OpenSpec repositories in Python, Java and TypeScript from the SpecMine dataset. A jury of three large language models links specification scenarios to the tests written in the same OpenSpec change, and we follow the resulting scenario-test pairs through the commit history. When a test is later edited, the jury judges whether the edit contradicts the scenario.…
- [ ] **[Beyond Accuracy: Hypothesis-Driven Model Auditing for Scientific Agents in Cellular Response Prediction](https://arxiv.org/abs/2609.27234v2)**
  <!-- aidb:id=arxiv:2609.27234v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-23
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Mengran Li, Bo Li, Jiaying Wang, Chengyang Zhang, Jinfeng Xu, Zhenchao Tang, Jianqing Zhu, Lian Zhang, Jinlin Wu, Zelin Zang, Zhen Lei, Jiebo Luo, Stan Z. Li
  - Categories: cs.LG, q-bio.QM
  - Abstract: Scientific agents are extending automation beyond data analysis to hypothesis generation, model design, and experimental validation. When predictions improve, how can we establish whether the gain stems from the hypothesis that motivated the design? The multiple levels of regulation in biological systems make this question particularly pressing. We introduce CellDFR (Discover, Falsify, Revise), a framework for developing cellular response models and testing the biological explanations for their performance. Its model development agent, CellScientist, uses structured feedback from program execution and validation to revise candidate models. CellAudit traces how biological inputs affect predi…
- [ ] **[TokenBox: Reusing Vision Tokens for Fast and Efficient VLM Serving](https://arxiv.org/abs/2612.40534v1)**
  <!-- aidb:id=arxiv:2612.40534v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jinyeong Lim, Yunheon Lee, Hwijoon Lim, Sungjae Chung, Dongsu Han, Jaehong Kim
  - Categories: cs.DC, cs.CV
  - Abstract: Vision-language models (VLMs) are increasingly deployed for video understanding, and the rise of video agents has made efficient VLM serving an important systems problem. With many concurrent users and agents, requests frequently re-read the same video frames, which makes reuse of earlier computation central to efficient serving. Existing serving systems do so with a KV cache, an embedding cache, or both. However, these caches scale poorly to many concurrent users, as they are too large to retain, difficult to reuse across prompts and models, and managed in isolation from each other. Vision tokens, in contrast, are small enough to retain for many users and reusable across prompts and models…
  - Comment: 17 pages, 19 figures
- [ ] **[RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes](https://arxiv.org/abs/2612.40527v1)**
  <!-- aidb:id=arxiv:2612.40527v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Tingfeng Lan, Haoyu Zhao, Huaizheng Zhang, Qinlong Wang, Boshi Wang, Xi Yang, Gaohong Liu, Chenhao Ye, Siyuan Chai, Kai Zhou, Chaolin Jin, Yanbo Liang, Wencong Xiao, Xia Xiao, Yue Cheng
  - Categories: cs.DC
  - Abstract: Agentic data synthesis for frontier models spans diverse tasks and continually evolving pipelines, creating shifting cluster workloads that static schedulers struggle to serve efficiently. Agent-driven recursive self-improvement (RSI) allows serving infrastructure to evolve alongside these workloads, but evaluation cost and speed bottleneck scaling RSI: testing candidate policies on GPUs consumes thousands of GPU-hours per trial, while existing simulators are too slow for iterative search at scale. We present RSI-Scale, a serving orchestration framework for fast RSI on large clusters. It combines a programmable policy runtime that updates cluster scheduling logic online as just-in-time (JIT…
- [ ] **[From Flags to Fixes: What Should Verifiers Tell LLM Writing Agents?](https://arxiv.org/abs/2612.40515v1)**
  <!-- aidb:id=arxiv:2612.40515v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xing Zhang, Guanghui Wang, Yanwei Cui, Ziyuan Li, Wei Qiu, Bing Zhu, Peiyang He
  - Categories: cs.CL, cs.AI
  - Abstract: When a verifier finds a numerical error in a report, it can flag the faulty claim, supply a value calculated from the sources, or do both. We use Double Ratchet to build reusable checks from errors in development drafts. On new reports, we hold the draft and sources fixed and vary the feedback a Qwen writing agent receives. Across twelve emissions reports, identifying the faulty entries and giving repair advice fixed none of the 35 numerical errors. Supplying calculated values alone fixed 33, and supplying both values and diagnoses fixed all 35. The writer could also use calculations from programs originally written for other reports. Across eight new country pairs, it reported all six requ…
- [ ] **[VE-Coder: Harnessing Coding Agents for Video Editing](https://arxiv.org/abs/2612.36125v2)**
  <!-- aidb:id=arxiv:2612.36125v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhaoxi Zhang, Jiangtao Wu, Wenhan Yu, Hao Liang, Zishan Shu, Jiahui Liang, Weikang Li, Yunfang Wu
  - Categories: cs.AI
  - Abstract: Instruction-driven video editing requires models to make requested changes while preserving relevant source content and temporal consistency. We introduce VE-Coder, a video-editing harness that places a general-purpose coding agent at the center of an adaptive workflow combining video-generation models with task-specific programs. VE-Coder integrates three capabilities: grounded edit execution, which uses source-video observations to guide generation and code; persistent editing state, which tracks asset histories, generation jobs, and searchable task context; and complementary output assessment, which combines visual inspection with checks of delivery requirements and content preservation,…
- [ ] **[SkydivetoLab: From Screen Actions to Robot Motion and Scientific Measurements](https://arxiv.org/abs/2612.40507v1)**
  <!-- aidb:id=arxiv:2612.40507v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Haocheng Wang, Sha Zhang, Youquan Liu, Ben Fei, Runnan Chen
  - Categories: cs.RO, cs.AI
  - Abstract: A laboratory robot can leave a tube in its rack because a screen agent missed a button or because the agent tried to grasp the tube too soon. A task score alone cannot distinguish these failures. We present SkydivetoLab, an open platform that links each screen action to the operation it triggered and the resulting motion or measurement. The main comparison covers 200 trials with ten screen agents on four robot tasks and four scientific software tasks in simulation. Nine agents reported both a button label and a click location. Across 18 paired trials, activating the named button instead of clicking the reported location increased successful tube transfers from 10 to 17. In cap removal, neit…
  - Comment: Technical report, 9 pages, 8 figures, 4 tables. Project website: https://haochengwang23.github.io/SkydivetoLab/ Code and data: https://github.com/SII-ESILab/SkydivetoLab
- [ ] **[AgentAssemble: Self-Improving Agents for Articulated 3D Asset Assembly](https://arxiv.org/abs/2611.40798v2)**
  <!-- aidb:id=arxiv:2611.40798v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-30
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Lian Fu, Fengbo Lan, Ruihan Yu, Kaipeng Zhang, Zhixiang Wang
  - Categories: cs.AI
  - Abstract: Articulated 3D assets, doors, drawers, faucets, appliances, are essential ingredients for physical simulation, embodied AI training, and interactive content, yet authoring them remains expensive, because every part must be placed at the right pose and scale and every joint must be given the right pivot and axis. Feed-forward models are trained on a fixed set of categories and struggle with out-of-distribution objects, and procedural scripts must be written by hand for every new category. LLM agents that operate 3D tools generalize further, but they follow a procedure that a human writes once, so the same mistakes recur on every object. We instead let this procedure, the agent's Skill, impro…
  - Comment: 32 pages, 11 figures, 12 tables. Project page: https://alaya-lab.github.io/AgentAssemble/ v2: corrected author
- [ ] **[Beyond Suspicious Steps: Delegation Trust in Long-Horizon Agents](https://arxiv.org/abs/2608.17718v2)**
  <!-- aidb:id=arxiv:2608.17718v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-18
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: An He, Yao Wang, Haibin Zhang
  - Categories: cs.AI
  - Abstract: Long-horizon agents increasingly operate across many steps, tools, and observations. In this setting, the relevant oversight question is not only whether each action is locally valid, but whether the evolving trajectory still corresponds to the task the user authorized. Drift can accumulate quietly. An agent may call the right tool with plausible arguments at every step, while its prefix moves toward a broader role, an adjacent objective, or evidence unsupported by the task or observed environment. Existing monitors mostly check local compliance, deliver final-trace verdicts, or score generic risk; they typically do not directly estimate this prefix-level relation. We formulate task-delegat…
- [ ] **[Same Trace, Opposite Outcomes: Auditing Successful Agent Trajectories with Counterfactual Tools](https://arxiv.org/abs/2612.40487v1)**
  <!-- aidb:id=arxiv:2612.40487v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ziliang Zhang
  - Categories: cs.AI
  - Abstract: An agent tries several tools, declares a task impossible, and earns full credit. What does this success teach a learner about when to stop? We study a terminal agent in 24 synthetic worlds, eight of which have no solution. After fine-tuning Qwen3.5-9B on 47 selected trajectories, correct first submissions rose from 2 to 15, including seven correct declarations of impossibility. Four of those seven had a failed counterpart in a solvable world with exactly the same recorded interaction through submission. We use this observation to audit individual successes offline. We change one unqueried tool response, preserve every logged return, and recompute the verdict by enumerating the permitted sol…
  - Comment: 9 pages, 3 figures, 3 tables
- [ ] **[Auth2State: Benchmarking Personalized Privacy in LLM Agent Memory](https://arxiv.org/abs/2612.40465v1)**
  <!-- aidb:id=arxiv:2612.40465v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Haotian Chen
  - Categories: cs.CR, cs.AI
  - Abstract: Memory benchmarks for LLM agents test whether an assistant can remember what a user said, but rarely whether it may, and for how long. This authorization is personal and changes over time: users stop categories, delete facts and narrow consent, and time-limited memories expire. We introduce Auth2State (60 synthetic personas, 491 facts, 72 lifecycle events), which derives for every fact and day the memory state each user's evolving authorization permits, and audits the model's decisions, the memory store and later answers against it. To locate where authorization is lost, we hold the model fixed and vary the write path: explicit decisions, the same decisions replayed through a memory system'…
- [ ] **[Feedback autocratic strategies in stochastic games](https://arxiv.org/abs/2610.36683v2)**
  <!-- aidb:id=arxiv:2610.36683v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-27
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Masahiko Ueda
  - Categories: physics.soc-ph, cs.MA, eess.SY
  - Abstract: A stochastic game is an optimal control problem for multiple agents in a stochastic environment. Stochastic games contain important practical problems, related to environmental issues or traffic flows. If the number of environmental states is one, such stochastic games are called repeated games. In repeated games, several strategies which unilaterally control payoffs have been proposed, and these strategies work in a mechanism similar to feedback control. In this paper, we generalize these strategies as feedback strategies in stochastic games with deterministic transitions, and investigate their properties. We show that a feedback strategy unilaterally controls a payoff-related quantity if…
  - Comment: 22 pages, 2 figures. Substantially extended version; new results on potential functions, universality, and finite-state strategies
- [ ] **[Titrate: Evaluating LLM agents with fewer executions](https://arxiv.org/abs/2612.40453v1)**
  <!-- aidb:id=arxiv:2612.40453v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Junda He, Zhensu Sun, Yuling Shi, Zhou Yang, David Lo
  - Categories: cs.AI
  - Abstract: How many more tasks we ought to run in evaluating a large language model agent depends, among other things, on what we mean by an accurate score. On SWE-bench Verified one can be off by twenty successes and still be within four percentage points of the full score. On CORE-bench Hard an error of two successes is already too large. We give the evaluator a choice of tolerance, in points, and let the number of tasks vary. Our procedure, \method, selects tasks successively. To decide when to stop we replay the procedure on earlier agents for which we know the answers to all the tasks, and use the errors we made on these agents to calibrate our predictions. There are relatively few such agents. W…
  - Comment: ICLR 2027
- [ ] **[Salience Induction in Multi-Hop RAG Agents: Truth-Preserving Binding Attacks and Defense](https://arxiv.org/abs/2607.17535v2)**
  <!-- aidb:id=arxiv:2607.17535v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-20
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xingfu Zhou, Pengfei Wang, Yuan Zhou, Wei Xie, Xu Zhou
  - Categories: cs.CR, cs.CL
  - Abstract: Agentic retrieval-augmented generation (RAG) systems increasingly use multi-hop retrieval to answer knowledge-intensive questions. Prominent RAG defenses target false evidence or instruction-bearing content. We identify a residual binding-integrity attack surface: an adversary can keep edited propositions source-supported and avoid directives while changing how evidence is positioned, emphasized, and locally framed. We formalize this threat as Salience Induction, an attack on the entity-binding decisions that connect retrieval hops. We introduce six typed editing operators, a constrained proposer--verifier pipeline, and SalientWiki-MH, a 524-sample decoy-annotated benchmark. On the primary…
  - DOI: 10.1109/TIFS.2026.3765843
  - Comment: Author accepted manuscript. Published in IEEE Transactions on Information Forensics and Security (TIFS), Early Access, 2026
- [ ] **[ReVi: Recursive Recap Video Generation](https://arxiv.org/abs/2611.03674v2)**
  <!-- aidb:id=arxiv:2611.03674v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Kyrie You Wu, Chaozhuo Li, Songyang Liu, Xueyang Feng, Ziluowen Luo, Chenxu Wang, Ji Qi, Jinfu Zhu, Litian Zhang
  - Categories: cs.MM, cs.AI
  - Abstract: Novels tell rich stories, but their textual form cannot directly present the sights and sounds of the worlds they describe. Film adaptations offer an audiovisual experience but require substantial production effort and viewing time; film recaps are shorter but depend on existing footage. Neither route directly provides a concise audiovisual account of a novel. We therefore study novel-to-recap video generation: producing a self-contained, source-grounded audiovisual retelling directly from a novel within a fixed viewing-time budget. This task requires compressing the story while preserving causal connections, allocating sufficient time to retained events, and aligning narration with newly g…
  - Comment: We are withdrawing this manuscript because it has not yet undergone peer review and requires further evaluation
- [ ] **[ECHO: Prune To Act, Trace To Learn With Selective Turn Memory In Agentic RL](https://arxiv.org/abs/2606.31650v6)**
  <!-- aidb:id=arxiv:2606.31650v6 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-30
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zijun Xie, Binbin Zheng, Enlei Gong, Jihua Liu, Guanqun Zhao, Yuyang You, Lingfeng Liu, Jiayao Tang, Aoqi Hu, Xiaoliang Fu, Zeyu Chen
  - Categories: cs.LG, cs.AI
  - Abstract: Long-horizon language agents compress interaction histories to fit bounded context windows. Compression can discard evidence needed in later turns, prompting repeated tool calls and lengthening rollouts. It can also obscure which turns supplied the retained evidence,making it difficult to assign credit from the final outcome. We introduce ECHO, which stores each completed tool turn as a compact, source-indexed memory. The policy selects memories to reconstruct its context, and the learner uses the same source indices to route positive outcome credit to the selected turns and their findings, the selection actions, and the final trajectory segment. On BrowseComp-Plus, ECHO achieves 43.4% held…
- [ ] **[Domo: Scaffolding Routine Management for Children with ADHD through AI-mediated Child-Parent Collaboration on Planning, Tracking, and Reflection](https://arxiv.org/abs/2612.40436v1)**
  <!-- aidb:id=arxiv:2612.40436v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yoon Jeong Cha, Sang Won Lee, Sun Young Park, Kyungah Lee, Young-Ho Kim
  - Categories: cs.HC, cs.AI
  - Abstract: Developing and maintaining routines can be challenging for children with ADHD and their parents because of difficulties organizing and keeping track of tasks. However, routine-tracking apps offer limited support for children and parents to jointly identify challenges and revise routines and parental support. We present Domo, an AI-mediated system that supports children with ADHD and their parents in planning, tracking, and reflecting by scaffolding collaborative routine management. Our three-week deployment study with 16 child-parent dyads showed that Domo supported improvements in children's self-efficacy, independence, and commitment to routines, as well as reductions in ADHD symptoms. Jo…
  - Comment: 21 pages excluding reference and appendix. Accepted at ACM CHI 2027. https://naver-ai.github.io/domo
- [ ] **[Where Ribs Meet Walls: Junction Evidence for CAD Agents on Partially Scanned Thin-Walled Parts](https://arxiv.org/abs/2612.40423v1)**
  <!-- aidb:id=arxiv:2612.40423v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Shaocong Dong, Xiangjun Gao, Lihe Ding, Ping Yin, Dan Xu
  - Categories: cs.CV
  - Abstract: Coding agents can now write editable CAD programs for 3D scans, yet on thin-walled parts they get the overall shape right and the junctions wrong: where walls, ribs and bosses meet, fillets are left sharp, ribs stop short of their wall, and gussets go missing. Such errors barely change IoU or Chamfer distance, so neither the agent nor standard benchmarks see them. JunctionAgent makes the agent review its model junction by junction and gives it junction evidence for the review: a training-free tool that cuts every junction of the candidate across its seam, compares it with the scan, and returns one verdict per junction, stating where the scan cannot decide. To measure the effect we build TWJ…
  - Comment: 27 pages including supplementary material. Project page and video: https://wrmwcad.github.io/
- [ ] **[The ICASSP 2027 Audio Editing Challenge: An Overview](https://arxiv.org/abs/2612.33900v2)**
  <!-- aidb:id=arxiv:2612.33900v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhikang Niu, Wenming Tu, Ziyang Ma, Ruiyang Xu, Hankun Wang, Bohan Li, Ruiqi Yan, Zilong Zheng, Chunxiang Jin, Pengcheng Zhu, Hung-yi Lee, Jinyu Li, Carlos Busso, Kai Yu, Eng Siong Chng, Xie Chen
  - Categories: cs.SD
  - Abstract: Recent generative audio models have made it increasingly feasible to modify audio through natural-language instructions, yet reliable general-purpose audio editing across speech, music, environmental sound, and their mixtures remains an open problem. On the public MMAE benchmark, early editing systems achieve below 5% Exact Match Rate (EMR), exposing a wide gap between generating plausible audio and faithfully executing complex instructions while preserving unedited content. To address this bottleneck, we organized the ICASSP 2027 Audio Editing Challenge across two complementary tracks: Track 1: Single Model Track, benchmarking intrinsic end-to-end editing capability on single-complexity ta…
  - Comment: 3 pages, 1 table. v2: updated participant numbers after double-checking
- [ ] **[Thinking Beyond Videos: Unifying Video Reasoning and Deep Research for Open-World Video Agents](https://arxiv.org/abs/2608.23329v3)**
  <!-- aidb:id=arxiv:2608.23329v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-24
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Wenqi Liu, Shijie Ma, Yunxiao Wang, Meng Liu, Qile Su, Han Liu, Bohan Hou, Zeyu Wang, Xuanyu Zheng, Changyi Liu, Tianke Zhang, Haonan Fan, Kaiyu Jiang, Yingxin Li, Jiankang Chen, Xu Wang, Hongyi Fu, Jianxiong Wang, Bin Wen, Tingting Gao, Han Li, Jianhua Yin, Yinwei Wei, Xuemeng Song
  - Categories: cs.CV, cs.AI
  - Abstract: Open-world video understanding often requires locating sparse visual evidence in a video and acquiring knowledge that is contained neither in the video itself nor in the model's parameters. Thinking-with-Videos actively localizes such evidence, and Deep Research acquires such knowledge over multiple search steps, but the two directions are developed in isolation. To bridge this gap, we introduce VideoRover, a unified Video Deep Research framework that iteratively coordinates video cropping, multimodal search, and webpage browsing. Given a video--question pair, VideoRover conditions each action on the observations accumulated so far, so that localized clips anchor external search, while retr…
  - Comment: ICLR 2027
- [ ] **[Group-Reflective Self-Distillation for Agentic Reinforcement Learning](https://arxiv.org/abs/2607.28076v3)**
  <!-- aidb:id=arxiv:2607.28076v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-30
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Binbin Zheng, Zijun Xie, Guanqun Zhao, Enlei Gong, Xing Ma, Xiaoliang Fu, Zeyu Chen
  - Categories: cs.AI, cs.LG
  - Abstract: Reinforcement learning with verifiable rewards (RLVR) is effective for training large language model agents. However, terminal rewards provide only coarse trajectory-level supervision, leaving successful behaviors, recurring mistakes, and incidental choices entangled in the same outcome signal. Existing agentic self-distillation methods enrich sparse supervision with natural-language skills, but skills retrieved externally or extracted from a single trajectory by stronger models may mismatch current experience, exceed the policy's capability, or remain path-specific. We propose Group-Reflective Self-Distillation (GRSD), which derives capability-aligned and outcome-discriminative guidance fr…
- [ ] **[AceAction-5M: Hierarchical Goals for Generalist Action Learning Across 3D Game Worlds](https://arxiv.org/abs/2611.04241v4)**
  <!-- aidb:id=arxiv:2611.04241v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-03
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ruoxuan Zhang, Kailing Li, Zheyuan Zhou, Boyang Chu, Yingshan Lei, Hongxia Xie, Liang Du, Zixun Sun
  - Categories: cs.AI
  - Abstract: Video games provide a practical setting for collecting vision-language-action (VLA) data, whose acquisition in physical environments is costly. Existing datasets, however, remain limited by restricted game coverage, sparse language supervision, or temporal hierarchies that do not necessarily reflect changes in task objectives. We introduce AceAction, a dataset of human gameplay across multiple 3D games for learning skill composition and subgoal transitions. AceAction organizes demonstrations around complete tasks, linking overall instructions, ordered subgoals, and local skill instructions to temporally aligned visual observations and keyboard-and-mouse actions. To construct these annotatio…
- [ ] **[Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM](https://arxiv.org/abs/2612.37815v2)**
  <!-- aidb:id=arxiv:2612.37815v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Nurmukhammed Kalmamatov, Munara Tolubaeva
  - Categories: cs.DC, cs.PF
  - Abstract: AI agents resend their growing conversation on every turn, so serving engines cache the computed state of earlier turns. Recent preprints describe a metastable failure: a short burst pushes that state out of the cache, and the engine stays slow and without its cache long afterwards, at a load it handled before. In those reports, prompts grew past 10 thousand tokens. Most tested loads at least 1.35 times what the engine serves without its cache, by our estimate; one later report lost the cache at 1.25 times, beside controls that kept it, and at 1.15 times, in a test without such controls. We find the failure with prompts of 2 to 4 thousand tokens, at 1.11 times that level. With Qwen3-4B on v…
  - Comment: 29 pages, 7 figures, 23 tables. Code: https://github.com/chalshik/aftershock. Data: https://doi.org/10.5281/zenodo.24478010
- [ ] **[Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection](https://arxiv.org/abs/2612.40396v1)**
  <!-- aidb:id=arxiv:2612.40396v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Wei Ma
  - Categories: cs.CR, cs.AI, cs.SE
  - Abstract: LLM agents act through tools, making them targets for indirect prompt injection: an attacker hides an instruction in content the agent reads, and the agent runs it. Measuring robustness faces a test-oracle problem: no automatic criterion says what the agent should do with an injected tool response, and the usual alternatives (ASR, an LLM judge, human labels) each add a per-case dependency. We relocate that dependency instead of paying it per case: a harness declares its privileged effects once (who is paid or granted access, where data flows, what state changes), and every case is then checked by comparing a clean run (injection removed) with an attack run. This is metamorphic testing for t…
  - Comment: Accepted at ICSE 2027
- [ ] **[MRC-MMAgent: Reinforcement Learning for Multi-Role Collaboration in Multimodal Tool-Using Agents](https://arxiv.org/abs/2610.39324v5)**
  <!-- aidb:id=arxiv:2610.39324v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-29
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shengqin Wang, Jie Jin, Xiaofan Li, Wentao Yan, Yu Cheng, Qingsong Hu, Yihang Chen, Weilin Luo, Jingyu Gong, Xin Tan, Yuan Xie, Zhizhong Zhang
  - Categories: cs.CV
  - Abstract: Multimodal tool-using agents augment vision-language models with access to external information and capabilities, enabling them to solve knowledge-intensive and visually complex tasks that cannot be addressed using visual context alone. However, existing reinforcement learning pipelines largely train single-role agents to search and answer using terminal rewards, overlooking how humans inspect retrieved evidence, reformulate queries, and revise conclusions during search. Consequently, they fail to optimize this self-corrective process over complete interaction trajectories. We propose MRC-MMAgent, a multi-role collaborative reinforcement learning framework that incorporates trajectory asses…
- [ ] **[DRA-PULSE: How Writer Inputs Redirect Persona Attribution in a Deep Research Agent](https://arxiv.org/abs/2612.38410v2)**
  <!-- aidb:id=arxiv:2612.38410v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Hyeonseo Jang
  - Categories: cs.CL
  - Abstract: Deep research agents can use one planning brief to guide search and to write the final report. We ask how much that brief still shapes the report's apparent reader once search is complete. For 60 task-profile pairs from 20 PDR-Bench tasks, we fix the research notes and user message and either omit the brief, which the default prompt prioritizes, or replace it with another user's. Two language models match each report to one of three profiles. With alternatives chosen for each reader, each model matches 49 of 60 controls to the original reader. In 20 of those 49 the match survives omission but not replacement, and the reverse occurs once. With each task's three users as candidates, each mode…
  - Comment: 24 pages, 10 figures. Extended version of "DRA-PULSE: Tracing Persona Recoverability Across Stages of a Deep Research Agent" (KAIA 2026 Fall Conference), adding paired writer analyses and 240 new judgments of existing reports. v2 adopts ACL formatting, revises the text and figures, and adds a paire…
- [ ] **[From Model Performance to Clinical Value in Medical Artificial Intelligence](https://arxiv.org/abs/2612.40391v1)**
  <!-- aidb:id=arxiv:2612.40391v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yaowei Guo, Wen Jun Lee, Ziyang Zhang, Raye Chen-Hua Yeow
  - Categories: cs.AI
  - Abstract: Medical artificial intelligence encompasses predictive, generative, agentic, embodied, and drug-discovery systems with distinct outputs and clinical implications. We propose a claim-matched evaluation framework linking AI outputs and intended uses to five evidence dimensions: technical validity, external validity, workflow validity, clinical or experimental utility, and lifecycle validity. By distinguishing benchmark performance from real-world value, this framework provides a unified approach to evaluating clinical translation across diverse medical AI systems.
  - Comment: 29 pages, 2 figures, 3 tables
- [ ] **[Smooth Joint Importance Weight Clipping for Off-Policy Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2612.40390v1)**
  <!-- aidb:id=arxiv:2612.40390v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yan Wang, Ke Deng, Yongli Ren
  - Categories: cs.LG, cs.AI
  - Abstract: Off-policy multi-agent reinforcement learning requires joint importance ratios that multiply individual agents' ratios. As team size grows, small typical joint ratios can cause Joint Retrace to strongly attenuate multi-step corrections. We propose Smooth Joint Importance Weight Clipping (SJIWC), a bounded, monotone transformation with tunable coefficient strength. An adaptive rule controls coefficient increases relative to Joint Retrace. We establish the target-policy fixed point, derive a sufficient condition for contraction, and analyze evaluation and policy-improvement error propagation. Across nine SMAC tasks and five seeds, SJIWC improves aggregate normalized learning-curve AUC by $10.…
  - Comment: 15 pages, 5 figures, 6 tables
- [ ] **[DogmaBench: Evaluating AI Agents on Cross-Modal Biomolecular Research Across the Central Dogma](https://arxiv.org/abs/2612.40388v1)**
  <!-- aidb:id=arxiv:2612.40388v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiangyu Wen, Ruizhe Chen, Hengrui Gu, Haowen Xu, Xuchen Li, Yujing Bian, Kun Li, Xia Hu, Wenlong Zhang, Kaixiong Zhou
  - Categories: cs.LG, cs.AI, cs.CE, cs.CL
  - Abstract: The Central Dogma of molecular biology -- governing how genetic information flows across DNA, RNA, and protein and how these molecules work together in complexes -- underpins modern biology and medicine, from mRNA therapeutics and genome editors to engineered proteins. Yet it remains unclear whether AI agents can carry out real biomolecular research and design across these modalities, because existing benchmarks focus largely on static questions, general science, single-domain protein tasks, or closed grading rubrics. We introduce DogmaBench, an open-source benchmark of 46 long-horizon tasks built from published wet-lab experiments across DNA, RNA, protein, and cross-modal complexes, evalua…
  - Comment: 52 pages, 11 figures, 7 tables. Project page and leaderboard: https://dogmabench.com/ ; Code: https://github.com/SEEK-Bio/DogmaBench ; Dataset: https://huggingface.co/datasets/SEEK-Bio/DogmaBench
- [ ] **[Hidden Convexity in Multi-Retailer Cold-Chain Allocation: A Cholesky-Spectral Second-Order Cone Programming Approach](https://arxiv.org/abs/2610.36350v2)**
  <!-- aidb:id=arxiv:2610.36350v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-26
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Thinh Nguyen Hoang Pham, Boris Mordukhovich, Son Hoang Truong, Ngoc Anh Tran, Quyen Phuong Le
  - Categories: math.OC
  - Abstract: Several dairy retailers share a refrigerated cold-chain network, each allocating products across heat-sensitivity subgroups to maximize quadratic-fractional efficiency (DEA style). This formulation measures spoilage risk per unit of logistics cost, separating technical from scale efficiency. The single-agent problem is a non-convex fractional QCQP, while the multi-retailer game forms a generalized Nash equilibrium problem (GNEP) with a shared risk-budget constraint, which is generally NP-hard. Governed by the Arrhenius spoilage law, the thermal-risk covariance inherits a rank-one-plus-diagonal structure that unlocks hidden convexity. The authors propose the HSDI (Hidden SOCP Dinkelbach Iter…
- [ ] **[PreCoMem: Predictive Cognitive Memory for Self-Evolving Long-Term Dialogue Agents](https://arxiv.org/abs/2610.29467v4)**
  <!-- aidb:id=arxiv:2610.29467v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-21
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jian Zhong, Zeyu Liu, Pingchuan Cao, Rongduo Han, Shunye Tang, Guohuan Xie, Mingyuan Qin, Ran Ji, Xiao Liang, Wei Wang, Haining Zhang
  - Categories: cs.AI
  - Abstract: Long-horizon dialogue agents need to keep user memories stable enough for personalization while adapting when the user genuinely changes. Existing memory systems often append every observation or overwrite old entries by heuristic rules, which makes transient noise hard to distinguish from real belief drift. We introduce PreCoMem, a memory consolidation framework inspired by predictive coding that represents memory as confidence-weighted beliefs about the user's state. Its core signal, Effective Surprisal, combines semantic deviation and contradiction evidence, then downweights this signal when retrieval is diffuse and unreliable. According to effective surprisal, a two-threshold gate maps…
  - Comment: Accepted at NeurIPS 2026
- [ ] **[PercepTune: Human-Perception-Guided Code Search for Graphics Programming](https://arxiv.org/abs/2612.40376v1)**
  <!-- aidb:id=arxiv:2612.40376v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ethan Chen, Frank Yang, Jiwon Chang, Alexandre Chapiro, Yuhao Zhu
  - Categories: cs.GR
  - Abstract: Graphics rendering is computationally expensive, particularly on resource-constrained devices. Exploiting human visual perception can reduce rendering cost with minimal perceptual quality loss. However, discovering effective optimizations requires navigating a vast design space of rendering algorithms, program structures, and tunable parameters, making manual exploration impractical. We present PercepTune, a human-in-the-loop code search system that discovers graphics programs along the latency-quality Pareto frontier. PercepTune introduces three key techniques. First, it decouples code search into an LLM-driven search for novel program structures and a search for program parameters. Second…
- [ ] **[REGISTRAR: Multimodal Remote Sensing Image Registration in the Agentic Era](https://arxiv.org/abs/2612.40364v1)**
  <!-- aidb:id=arxiv:2612.40364v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Pengyu Dai, Hongruixuan Chen, Jian Song, Clifford Broni-Bediako, Hao Zheng, Weihao Xuan, Yuzeng Chen, Junshi Xia, Naoto Yokoya
  - Categories: cs.CV
  - Abstract: Registering sub-meter optical and synthetic aperture radar (SAR) imagery remains a persistent challenge due to fundamental differences in sensor physics and viewing geometry, compounded by spatially varying misalignment from terrain relief. Conventional pipelines lock in tile sizes, feature matchers, and geometric models ahead of time, forcing outputs even when a scene violates those assumptions and leaving human analysts to diagnose failures through close visual inspection and manual revision. To automate this adaptive judgment, we introduce Registrar (REGIStration Through Reasoning, Acting, and Revising), a training-free framework that delegates image registration to large language model…
- [ ] **[From Lexical Baselines to Agentic Retrieval-Augmented Generation: Structured Skill and Responsibility-Level Extraction with the SFIA Framework](https://arxiv.org/abs/2609.35806v2)**
  <!-- aidb:id=arxiv:2609.35806v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ranuga Disansa, U. S. Samarasinghe, Lasith Gunawardena
  - Categories: cs.CL, cs.AI
  - Abstract: Automated skill extraction underpins workforce planning, yet most systems represent skills as flat labels with no notion of the responsibility level at which a skill is practiced. The Skills Framework for the Information Age (SFIA) captures exactly this dimension, defining 147 professional skills across seven responsibility levels, but no automated LLM-based extraction targeting SFIA has been reported. We formalize the task as structured prediction of (skill, level) pairs from free text and ask how accurately text maps onto SFIA's closed vocabulary, which strategies reliably predict the level, and whether agentic designs improve on simpler retrieval and prompting. We evaluate five strategie…
  - Comment: Accepted and presented at the 2026 International Conference on Advancements in Computing (ICAC 2026). This is the author-accepted manuscript
- [ ] **[Deterministic by Design: Building and Evaluating a Production Conversational Travel Agent](https://arxiv.org/abs/2612.40356v1)**
  <!-- aidb:id=arxiv:2612.40356v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Anantharaman Janakiraman
  - Categories: cs.AI, cs.CL
  - Abstract: We report on a conversational travel agent that runs in production, as an internal pilot, inside a large online travel platform, and on the rule it was rebuilt around. The language model works out what the traveler means and writes the reply. Code decides everything that must be right (currency, totals, which filters applied, map positions, what is saved), from typed data and never by matching the traveler's words. We give the mechanisms and the production incident behind each. The repository bears the rule out: of 308 merged fixes to the agent's behaviour, 80% changed only code and 2% only instruction text, and the code-only share was 91% in the latest month. The agent is evaluated in four…
  - Comment: 8 pages, 2 figures, 6 tables
- [ ] **[TraceCAD: Trace-Guided Repair for Agentic CAD Generation](https://arxiv.org/abs/2608.03062v4)**
  <!-- aidb:id=arxiv:2608.03062v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-04
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Fengxiao Fan, Jingzhe Ni, Fan Sang, Xiaolong Yin, Yu Liu, Ruofeng Tong, Min Tang, Peng Du
  - Categories: cs.AI, cs.GR, cs.SE
  - Abstract: LLM-based CAD agents produce executable parametric programs, but their correction loops may lose evidence about satisfied requirements, faulty operations, and prior repairs. We introduce TraceCAD, a recovery layer that links requested features, modeling steps, failure evidence, and candidate outcomes as persistent state. TraceCAD diagnoses likely faulty operations, searches for bounded edits in their dependency regions, validates candidates through execution and preservation checks, and retains successful and failed repair outcomes in reusable skill memory. On DeepCAD-derived benchmarks with 200-model ablations and a 1K-model comparison, TraceCAD achieves competitive geometric quality in te…
  - Comment: 18 pages, 8 figures. Revised manuscript with additional experiments in the supplementary material. Accepted to AAAI-27
- [ ] **[Mission-Time-Constrained SC3 Co-Design for the Internet of Embodied AI Agents](https://arxiv.org/abs/2612.40344v1)**
  <!-- aidb:id=arxiv:2612.40344v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yueshan Lin, Jia Zhang, Wei Feng, Yongxu Zhu, Yunfei Chen, Ning Ge, Tony Q. S. Quek
  - Categories: cs.IT, eess.SY
  - Abstract: In future emergency-response scenarios, embodied artificial intelligence (AI) agents are envisioned to perform rescue tasks. Given their limited individual capabilities, these agents need to form an Internet of Embodied AI Agents (IoA) to exchange information and cooperate. To establish such an IoA, an edge information hub (EIH) integrating communication and computing modules can connect the agents and perform mission-oriented inference, with an autonomous aerial vehicle (AAV) serving as a viable deployment platform in disaster areas. The agents and the EIH work synergistically to accomplish complex tasks, which can typically be modeled as the orchestration of multiple coupled sensing-commu…
- [ ] **[Recursive Self-Improvement of Agentic Systems for Spacecraft Rendezvous Trajectory Design](https://arxiv.org/abs/2612.40340v1)**
  <!-- aidb:id=arxiv:2612.40340v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Eleanor Brosius, Leonardo Liparulo, Daniele Gammelli, Marco Pavone
  - Categories: cs.AI, math.OC
  - Abstract: Agentic artificial intelligence (AI) offers a promising pathway to automating complex engineering workflows by translating high-level requirements into executable computational models. Its effectiveness, however, often depends on human-curated workflows and rules that encode substantial domain expertise. This paper casts the automated acquisition of such expertise for spacecraft mission design as recursive self-improvement (RSI) of agentic AI systems. We introduce a framework that converts evaluated design experience into reusable formulation knowledge by checking generated trajectories against mission requirements and distilling failures into concise rules that guide subsequent designs. Ev…
  - Comment: 26 Pages, 9 figures. Accepted to 2027 AIAA SciTech conference
- [ ] **[STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model](https://arxiv.org/abs/2612.40330v1)**
  <!-- aidb:id=arxiv:2612.40330v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Chang Liu, Sibo Tian, Jiuzhou Lei, Xiao Liang, Minghui Zheng
  - Categories: cs.RO
  - Abstract: Robotic manipulation in industrial practice, such as disassembly of end-of-life (EoL) products, must handle product variation and perform precise, contact-rich operations. Vision-language-action (VLA) policies perform well in familiar scenes, but they generalize poorly to unseen products and configurations. While frontier models such as GPT-6.2 Astra can generalize and control robots directly, they are slow, costly, and inaccurate for high-precision tasks. Recent work uses frontier models to harness other post-trained policies or applies recursive self-improvement (RSI) to advance direct control, but mainly on daily-life tasks in simulation and with multimodal information, such as depth and…
- [ ] **[Foundation Pareto Flow Policy for Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2611.19825v2)**
  <!-- aidb:id=arxiv:2611.19825v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-15
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhanjiang Yang, Lijun Sun, Yueming Li, Meng Li, Yijun Yang
  - Categories: cs.LG
  - Abstract: The overarching goal of reinforcement learning (RL) is to efficiently optimize the agent's policy for various environments, tasks, dynamics, and even user preferences, which often consist of multiple and potentially conflicting rewards/objectives. This necessitates the learning of Pareto-optimal policies that can navigate different trade-offs among objectives. However, existing multi-objective RL (MORL) methods, whether trained online or offline, are typically limited to task- or objective-specific policy learning and do not address generalization of learned trade-offs to unseen tasks/objectives. In this work, we propose the Foundation Pareto Flow Policy (FP2) for offline MORL in continuous…
- [ ] **[Reliable Knowledge Acquisition for Continual Learning Agents](https://arxiv.org/abs/2610.21739v2)**
  <!-- aidb:id=arxiv:2610.21739v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-15
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yixu Huang, Jiaqi W. Ma
  - Categories: cs.CL, cs.AI, cs.LG
  - Abstract: Agents with fixed model parameters can learn from experience by reusing knowledge extracted from earlier tasks. Yet even plausible claims can hurt performance when the environment changes or the claims are applied outside their original scope. In a leave-one-entry-out evaluation of four systems on three task streams, harmful entry rates range from 11.7% to 32.7%. We propose RIKA (Reliable Knowledge Acquisition), which extracts factual, conceptual, procedural, and metacognitive knowledge hierarchically. Its Evidence-Based Knowledge Admission (EKA) mechanism uses feedback from the source trajectories and subsequent experience to decide which claims to make available to the agent. This require…
  - Comment: Updated the results and discussion throughout the paper to reflect our latest CL-Bench leaderboard submissions and added a link to the open-source implementation
- [ ] **[OpCredit: Operation-Aware Policy Learning for Agentic Knowledge Graph Question Answering](https://arxiv.org/abs/2610.21345v4)**
  <!-- aidb:id=arxiv:2610.21345v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-15
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yucheng Li, Mingyuan Li, Xiaxia Wang, Gong Cheng
  - Categories: cs.CL
  - Abstract: Agentic knowledge graph question answering (KGQA) relies on sequences of executable operations, but trajectory-level rewards obscure their individual contributions. Successful trajectories may contain ineffective operations, while failed trajectories may contain useful ones. To assess individual operations, we propose OpCredit, an operation-aware policy-learning framework that combines downstream outcome credit with immediate transition credit: Branch Outcome Credit (BOC) reuses ordinary rollouts to compare terminal task rewards observed after different operations under matched navigation contexts; Frontier Transition Credit (FTC) measures operation-induced changes in answer-conditioned fro…
- [ ] **[How Feedback-Free Self-Evolution Reshapes Agent Skills: A Systematic Study](https://arxiv.org/abs/2611.25534v2)**
  <!-- aidb:id=arxiv:2611.25534v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-19
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Litao Guo, Man Chen, Xinli Xu, Jinsong Zhou, Zixin Zhang, Ying-Cong Chen
  - Categories: cs.AI
  - Abstract: Agent skills are documents in which experts write down procedural knowledge, and models increasingly maintain them by rewriting them without feedback. Such rewriting could adapt a skill to the model that uses it or erode the expert knowledge that makes it useful, yet how skills evolve under this feedback-free self-evolution has not been studied. We let models rewrite expert skills round after round without any task, run or judgment and run agents built on the same models with the rewritten skills. Our experiments show that the skills lose value rather than improve, as every model we test performs worse with them on every benchmark, by 15 points on average on SkillsBench after thirty rounds.…
  - Comment: Project repository: https://github.com/EnVision-Research/SkillDiff
- [ ] **[Continuous Compliance and Automated Assurance for Agentic AI Systems](https://arxiv.org/abs/2612.40308v1)**
  <!-- aidb:id=arxiv:2612.40308v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Abdeljalil Beniiche
  - Categories: cs.AI, cs.CR
  - Abstract: Agentic AI systems, which use language models to plan, invoke tools, and perform actions with delegated authority, evolve faster than conventional audit and certification cycles. Changes to models, prompts, tools, and retrieval corpora can invalidate previous compliance evidence, leaving periods in which compliance is asserted without adequate support. This paper examines the limitations of point-in-time assurance for agentic systems and proposes Continuous Compliance and Automated Assurance (CCA), a reference architecture for maintaining evidence-backed compliance throughout the system lifecycle. Drawing on regulatory frameworks and prior work in AI auditing, compliance-as-code, runtime ve…
- [ ] **[Constraint-Conditioned Policy Optimization for Versatile Safe Reinforcement Learning](https://arxiv.org/abs/2310.03718v3)**
  <!-- aidb:id=arxiv:2310.03718v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2023-10-05
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yihang Yao, Zuxin Liu, Zhepeng Cen, Jiacheng Zhu, Wenhao Yu, Tingnan Zhang, Ding Zhao
  - Categories: cs.LG, cs.AI
  - Abstract: Safe reinforcement learning (RL) focuses on training reward-maximizing agents subject to pre-defined safety constraints. Yet, learning versatile safe policies that can adapt to varying safety constraint requirements during deployment without retraining remains a largely unexplored and challenging area. In this work, we formulate the versatile safe RL problem and consider two primary requirements: training efficiency and zero-shot adaptation capability. To address them, we introduce the Conditioned Constrained Policy Optimization (CCPO) framework, consisting of two key modules: (1) Versatile Value Estimation (VVE) for approximating value functions under unseen threshold conditions, and (2) C…
  - Comment: Added an erratum in Appendix A with revised results for Tables 1 and 3, correcting aggregation and reporting errors using archived evaluation records
- [ ] **[SQCAD: Lifecycle-Aware Authorization for Scope-Qualified Persistent Memory in Long-Term Agents](https://arxiv.org/abs/2612.40302v1)**
  <!-- aidb:id=arxiv:2612.40302v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Shenshen Gao, Junrui Wei, Zhao Zhang, Ju Zhang
  - Categories: cs.AI
  - Abstract: Agent-memory systems typically rank records by their usefulness to the current query, but persistent authorization asks whether a record may continue influencing future decisions. We formalize persistent authorization as a sequential decision problem and prove that any binary rule reading a scalar score incurs unavoidable worst-case regret when it conflates states whose optimal keep/archive decisions differ. We derive an exact fixed-continuation decomposition separating representation loss from execution error. Guided by these results, we propose SQCAD (Scope-Qualified Competitive Access Decay), a lifecycle controller whose qualification, authorization, competitive access, and bounded recov…
  - Comment: 30 pages, 2 figures, 17 tables. Corresponding author: Ju Zhang. Code and LifecycleBench-v3 are available at https://github.com/Topps-2025/SQCAD
- [ ] **[Folk Theorems for Social Learning](https://arxiv.org/abs/2611.25280v2)**
  <!-- aidb:id=arxiv:2611.25280v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-18
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Daniel Luo, Alex Wolitzky
  - Categories: econ.TH
  - Abstract: We study social learning with repeated actions. Each player observes a single conditionally independent signal and then repeatedly takes publicly observed actions to maximize their expected discounted payoff, which depends only on the state and their own action. We show that, when there are sufficiently many players and they are sufficiently patient, there exist equilibria where information is aggregated: the players' payoffs approximate the full-information payoff. This holds even if actions are uninformative under myopic play. Conversely, even if myopic play reveals the state, there also exist equilibria where information is not aggregated: payoffs approximate those under autarky. Our res…
- [ ] **[Improving Attacks on Agents with Adversarial Decision Support](https://arxiv.org/abs/2612.40277v1)**
  <!-- aidb:id=arxiv:2612.40277v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Roman Belaire, Ramayya Krishnan
  - Categories: cs.AI, cs.LG
  - Abstract: LLM-powered agents interact autonomously with the world by using software tools to understand and complete long-running tasks. To evaluate such agents and understand how they can be led to fail (for example, execute unsafe code or leak private information), a red team attacker must coordinate adversarial prompts with environment information to create prompt injections; for example, a target agent may be vulnerable to manipulation via an email inbox. Contemporary approaches to this problem, including open-ended generation and heuristic search, rely on well-defined heuristics or tuned agent priors. The proposed Adversarial Decision Support Harness (ADSH) provides a reusable, learnable abstrac…
- [ ] **[Paying and Persuading](https://arxiv.org/abs/2503.06007v7)**
  <!-- aidb:id=arxiv:2503.06007v7 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-03-08
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Daniel Luo
  - Categories: econ.TH
  - Abstract: I study dynamic contracting where a principal (Sender) privately observes an i.i.d. state and seeks to motivate an agent (Receiver), who acts. Sender provides incentives in two ways: payments, which alter payoffs ex-post, and (Bayesian) persuasion, which shapes Receiver's interim beliefs about payoffs. For all stage-game payoffs and discount rates, there is an optimal contract where transfers are a last resort--payments occur only after Sender commits to reveal the state at every continuation history. This property extends to Markovian states and when players observe additional public signals. In a rideshare example, the optimal contract is a loyalty program: Sender withholds information ab…
- [ ] **[AgentApp: Bridging Personalized and Collective Patterns for Mobile App Usage Prediction via Collaborative LLM Agents](https://arxiv.org/abs/2612.14827v2)**
  <!-- aidb:id=arxiv:2612.14827v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-09
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Bo Liu, Tong Li, Miao Xiao, Lik-Hang Lee, Ning Yang, Zhu Xiao, Zhuo Tang, Kenli Li
  - Categories: cs.AI
  - Abstract: Mobile applications serve as essential gateways to daily services, making accurate usage prediction critical for enhancing service quality and responsiveness. In this paper, we propose AgentApp, a center-user multi-agent framework that bridges personalized and collective patterns via adaptive collaboration. Specifically, AgentApp employs a collective pattern builder on the cloud center-side to construct a behavioral knowledge base and retrieve shared usage patterns. On the local user-side, a personalized pattern profiler maintains long- and short-term memories of individual habits and intent, an app usage predictor performs context-aware reasoning by adaptively integrating collective and pe…
- [ ] **[DoctorGym: Beyond Complete-Chart Shortcuts---Auditing Clinical Agents from Autonomous Inquiry to Verified Order Execution](https://arxiv.org/abs/2612.03266v3)**
  <!-- aidb:id=arxiv:2612.03266v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ziqian Wang, Jinli Suo
  - Categories: cs.AI
  - Abstract: Feeding a retrospective chart all at once leaks the physician's diagnostic trajectory: every repeat test already encodes what a clinician suspected and ordered. DoctorGym strips away this complete-chart shortcut on the same patients, auditing agents from autonomous inquiry to post-signature updates and verified order execution. On 228 matched cases, six primary models grade 227--228 supplied charts yet 479/494 autonomous failures precede grading; MedGemma 2 beats Gemma 4 on passive CXR F1 yet drops 30.7 points on autonomous workups at 26B (0/228 at E4B). Pairing 228 disjoint low-risk no-repeat controls exposes blanket over-ordering across all 12 frontier models (Spearman $ρ=-0.82$): positiv…
  - Comment: 20 pages. Code: https://github.com/Daerwang2020/DoctorGym . Dataset: https://huggingface.co/datasets/Ziqianwwww/DoctorGym
- [ ] **[Stabilizing Off-Policy Training for Long-Horizon LLM Agents via Turn-Level Importance Sampling and Clipping-Triggered Normalization](https://arxiv.org/abs/2511.20718v4)**
  <!-- aidb:id=arxiv:2511.20718v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-25
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chenliang Li, Adel Elmahdy, Alex Boyd, Zhongruo Wang, Siliang Zeng, Alfredo Garcia, Parminder Bhatia, Taha Kass-Hout, Cao Xiao, Mingyi Hong
  - Categories: cs.LG, cs.AI, cs.CL
  - Abstract: Reinforcement learning (RL) algorithms such as PPO and GRPO are widely used to train large language models (LLMs) for multi-turn agentic tasks. However, in off-policy training pipelines, these methods can exhibit unstable optimization dynamics and are prone to performance collapse. Through empirical analysis, we identify two fundamental sources of instability in this setting: (1) a granularity mismatch between token-level policy optimization and turn-structured interactions, and (2) high-variance and unreliable gradient updates induced by off-policy importance sampling and inaccurate advantage estimation. To address these challenges, we propose SORL, Stabilizing Off-Policy Reinforcement Lea…
  - Comment: 31 pages, 8 figures, 1 table. Published at COLM 2026
- [ ] **[Certified Robustness for Deep Reinforcement Learning: A Survey](https://arxiv.org/abs/2612.40271v1)**
  <!-- aidb:id=arxiv:2612.40271v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zhongrui Zhao, Yanan Cai, Zhigang Lu, Ickjai Lee, Longkun Guo, Shuchao Pang, Minhui Xue, Quan Z. Sheng
  - Categories: cs.LG, cs.CR
  - Abstract: Deep Reinforcement Learning (DRL) plays a crucial role in Artificial Intelligence (AI) and has made remarkable advances in solving sequential decision-making problems. Robustness is essential for DRL agents in defending against environmental or adversarial noise that causes misleading signals. Certified robustness represents a more powerful method, as it offers a theoretical guarantee that ensures reliability across all possible perturbations within a predefined bound, while empirical methods provide evidence only for evaluated attack instances and do not guarantee robustness against all admissible perturbations. Existing surveys on robust DRL either treat certification only in passing or c…
  - Comment: This survey paper has been accepted by ACM Computing Surveys
- [ ] **[TraceCraft: Synthesizing and Verifying Agent Trajectories in Executable Environments](https://arxiv.org/abs/2612.40269v1)**
  <!-- aidb:id=arxiv:2612.40269v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xingshan Zeng, Haiwei Xue, Jinbin Fu, Dingsheng Li, Lideng Feng, Peng Xiao, Zisen Lin, Yanjie Duan, Xin Jiang
  - Categories: cs.AI, cs.CL
  - Abstract: Training reliable tool-using agents requires interaction data that reflects realistic user behavior, executable actions, and verifiable outcomes. Synthesizing such data is challenging because task feasibility depends on environment state and domain policies, while successful completion alone does not establish the correctness of intermediate actions. We introduce TraceCraft, a modular framework for synthesizing and verifying multi-turn agent trajectories in executable environments.The framework composes scenarios from available capabilities, user profiles, and environment profiles, and jointly generates tasks and success specifications grounded in the initial state. An adaptive user simulat…
  - Comment: A technical report
- [ ] **[Don't Trust, Certify: Neuro-Symbolic Triage of Quantum-Vulnerable Cryptography](https://arxiv.org/abs/2612.40263v1)**
  <!-- aidb:id=arxiv:2612.40263v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Lei Zhang
  - Categories: cs.CR, cs.SE
  - Abstract: Fault-tolerant quantum computers running Shor's algorithm threaten widely deployed RSA and elliptic-curve cryptography. Migrating affected software to post-quantum cryptography requires identifying which source occurrences need modification and which can be dismissed. We propose SOVA-Q, a neuro-symbolic triage method that separates semantic review from dismissal authority: heuristics and large language model (LLM) roles propose interpretations, while source-based verification authorizes removal. On 602 historical occurrences in Python, Java, and JavaScript, SOVA-Q retains 297 of 298 reference positives. Relative to the single-LLM baseline, recall rises from 88.59% to 99.66% and F1 from 66.1…
  - Comment: 6 pages, 1 figure
- [ ] **[Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training](https://arxiv.org/abs/2611.17394v3)**
  <!-- aidb:id=arxiv:2611.17394v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-12
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Gongyue Teng, Yuqing Xie, Yixian Zhang, Feng Gao, Shu'ang Yu, Wenhao Tang, Jiaji Rao, Sukai Wang, Guanghui Ren, Ya Zhang, Maoqing Yao, Yu Wang, Chao Yu, Xinlei Chen
  - Categories: cs.RO
  - Abstract: Correcting deployment failures in pretrained vision-language-action (VLA) models still depends heavily on human demonstrations, making VLA post-training expensive to scale. To address this, we introduce \textbf{Agentic-Teacher}, a failure-driven data engine that replaces human experts with vision-language model (VLM) agents. Given failed VLA rollouts, a VLM agent diagnoses recurring failure modes and iteratively develops closed-loop code policies that take over from failure states to generate corrective trajectories. To make these trajectories effective for VLA fine-tuning, we inject action noise during collection, remove idle frames, and filter out trajectories with high flow-matching loss…
- [ ] **[InteractionGym: Closed-Loop Simulation for Real-Time Omni Agents](https://arxiv.org/abs/2612.40251v1)**
  <!-- aidb:id=arxiv:2612.40251v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yinhong Liu
  - Categories: cs.AI
  - Abstract: A real-time omni agent can listen, speak, watch a changing scene and act on it while a user is still talking. Its actions change what the user sees and what the user says next. We present IG, a closed-loop simulator that puts these events on a shared virtual clock. A small kernel delivers timestamped observations to each participant. Plugins define the participants, their behaviour and the world they share, from a service accessed through tools to a desktop, a phone, a simulated robot or a game. The clock separates the time a model takes to compute an action from the time that action takes in the interaction. This lets offline models generate full-duplex demonstrations in which a caller can…
- [ ] **[SheetCraft: Fine-Tuning Code Agents for Execution-Guided Spreadsheet Reasoning and Construction](https://arxiv.org/abs/2611.40353v2)**
  <!-- aidb:id=arxiv:2611.40353v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-30
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zuowei Zhang, Xiaotian Li, Siyuan Li, Enhao Gu, Kexu Cheng, Hanbo Song, Yule Zhang
  - Categories: cs.SE, cs.AI, cs.CL
  - Abstract: Spreadsheets are a common interface for operational data management, but building realistic spreadsheet artifacts requires coordinated edits across tables, fields, formulas, views, dashboards, workflows, and permissions. We study this problem as an execution-guided code-agent task. Given a natural-language request and an initial spreadsheet base, the agent must generate executable actions that transform the base into a persistent target artifact. This setting is different from table question answering and one-shot code generation because correctness depends on state transitions, cross-component consistency, and repair from concrete execution failures. We present \textbf{SheetCraft}, a train…
  - Comment: 11 pages, 4 figures, 6 tables
- [ ] **[Open-OmniCoach: Evidence-Enhanced Trajectory Learning for Omni Video Agents](https://arxiv.org/abs/2611.31891v2)**
  <!-- aidb:id=arxiv:2611.31891v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-24
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Weisong Liu, Xiangtai Li, Haochen Wang, Haiquan Wen, Zhaoxiang Zhang
  - Categories: cs.CV
  - Abstract: Training capable omni video agents requires more than diverse question-answer pairs: agents must learn to reliably find, connect, and correct task-relevant evidence in omni-setting. However, we argue that existing data pipelines provide limited control over task-relevant evidence and weak supervision for these capabilities. In this work, we present Open OmniCoach, a new framework for evidence-seeking omni video agents. It contains a high-quality dataset, OmniCoach-240K, and a new agentic reinforcement learning (RL) method, Step-Level Evidence-Guided Policy Optimization (SEPO). For the former, OmniCoach-240K comprises 248.2K interaction trajectories, including 230.7K multi-span trajectories…
  - Comment: 23 pages. v2 corrects the inference limit to 32 turns and removes the data scaling comparison with OmniVideo-100K. Project Page: https://open-omnicoach.github.io , Code: https://github.com/Open-OmniCoach/omnicoach , Models & Data: https://huggingface.co/Open-OmniCoach
- [ ] **[Let Agents Fix It: Autonomous Safety Repair for Fine-Tuned LLMs](https://arxiv.org/abs/2612.40244v1)**
  <!-- aidb:id=arxiv:2612.40244v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiangtao Meng, Kangzheng Lou, Yujie Zhang, Wenyu Chen, Li Wang, Zheng Li, Shanqing Guo
  - Categories: cs.CR
  - Abstract: Fine-tuning large language models (LLMs) on entirely benign data can inadvertently compromise their safety alignment. Existing post-hoc repair methods typically rely on human-designed diagnostic and weight-editing strategies. We investigate whether an LLM agent can autonomously repair safety regressions while preserving the task gains from the same fine-tuning run. To this end, we propose Hypothesis-Guided Autonomous Safety Repair, a framework in which the agent continually tests and revises mechanistic hypotheses to guide its search for selective weight edits. The agent prioritizes experiments that distinguish competing hypotheses and uses controlled interventions to identify edits that re…
- [ ] **[Open-Ended Capability Expansion for Robots with General-Purpose Agents](https://arxiv.org/abs/2612.40243v1)**
  <!-- aidb:id=arxiv:2612.40243v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xingrong Diao, Hui Cheng
  - Categories: cs.RO
  - Abstract: Research on general-purpose robots often focuses on policies that generalize across tasks, environments, and embodiments. Meanwhile, general-purpose AI agents can increasingly solve unfamiliar problems, and open-source communities give them access to algorithms, models, and software across disciplines. Together, these advances offer another path toward general-purpose robotics. This paper introduces Open-Ended Capability Expansion (OCE), a paradigm in which general-purpose agents draw on the collective work of researchers and developers to expand what robots can do. The user grants access to a robot, identifies its model, and specifies a goal. The agent decides how to achieve it. It can ope…
- [ ] **[CoverKG: Coverage and Compactness Dual Rewards for Knowledge Graph Extraction](https://arxiv.org/abs/2612.36662v2)**
  <!-- aidb:id=arxiv:2612.36662v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Wenzhuo Fan, Xintong Li, Yaoze Zhang, Qinyuan Qin, Gaopeng Wang, Yao Zhu, Botian Shi, Chunlong Huang, Pinlong Cai
  - Categories: cs.AI
  - Abstract: Knowledge-graph-based retrieval-augmented generation relies on an LLM extractor to build a graph index, the quality of which directly governs retrieval effectiveness and storage efficiency. Yet existing methods supervise the extractor only through downstream QA accuracy. This sparse, end-to-end signal cannot diagnose whether failures arise from insufficient semantic coverage or from redundant extractions that introduce noise into retrieval. We introduce CoverKG, a framework that characterizes index quality through two complementary objectives, namely coverage and compactness, and converts this characterization into a construction-time training signal that can be computed for every source ch…
- [ ] **[AAC-BENCH: Benchmarking Audio as Context for Proactive Voice Agents](https://arxiv.org/abs/2612.40235v1)**
  <!-- aidb:id=arxiv:2612.40235v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: The Hieu Pham, Phuc Huynh, Long Quan Ton, Duc Dung Nguyen
  - Categories: cs.AI, cs.SD
  - Abstract: Voice agents powered by Large Audio Language Models (LALMs) have shown strong capabilities in spoken interaction. However, existing benchmarks mainly treat audio as content to recognize, transcribe, or query, leaving underexplored whether agents can use the surrounding acoustic environment as context to adapt their behavior. We introduce AAC-Bench, a benchmark for evaluating Audio as Context: whether environmental audio appropriately shapes an agent's behavior, rather than serving as the prediction target itself. Even frontier models struggle: when context must be heard rather than read, AAC-F1 drops by 30% for MiMo-V2.6-Flash (from 79.7 to 55.6) and 45% for Gemini 3.8 Live (from 82.9 to 45…
  - Comment: AAMAS 2027 Findings; Demo page: https://hieugiaosu.github.io/AAC-Bench
- [ ] **[CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents](https://arxiv.org/abs/2612.35695v2)**
  <!-- aidb:id=arxiv:2612.35695v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Avinash Patnala, Sai Srinivas Somarouthu, Reetu Singh
  - Categories: cs.AI, cs.DC, cs.SE
  - Abstract: Running dozens or hundreds of stateful AI agents alongside a local open-weights LLM on a single tight-RAM Linux host exposes three concrete bottlenecks in stock Linux and stock vLLM 0.35.0. First, Linux swap keeps idle microVMs alive as host processes; inside a strict 5.0 GiB cgroup v2 cap, even 32 GiB of NVMe swap hits OOM at N=905 calibrated VMs. Second, vLLM's LRU offload policy ignores agent lifecycle state. Third, vLLM's static priority queue never re-ages waiting requests, allowing continuous streams of short turns to starve long-context Turn-0 agents. We present CoPack-Agents (v0.0.1), an open-source Linux prototype that coordinates zero-swap sandbox reclamation, tiered KV eviction,…
  - Comment: 7 pages, 5 figures
- [ ] **[Exact Information States for Bounded-Budget Multi-Agent Recovery and Fault-Support Attribution](https://arxiv.org/abs/2612.40230v1)**
  <!-- aidb:id=arxiv:2612.40230v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Wenyan Peng
  - Categories: cs.AI, cs.LO, cs.MA
  - Abstract: A coordinator delegates an exclusive resource to $m$ agents; after asynchronous revocation, agent $i$ may execute up to $K_i \in \mathbb{N}_0$ stale operations. We study worst-case recovery and post-hoc fault-support attribution under budgets $K \in \mathbb{N}_0^m$, attribution meaning fault-count support compatibility or unanimity, not causality. Separated logs yield a rectangular envelope (Theorem 1), Level-0 Pareto antichains are exact for recovery (Theorem 2), and projected antichains $Quot_F$ form a strict $(r+1)$-level hierarchy (nonempty state domains) with one-step universal minimality on nonterminal beliefs ($r = |\{i : K_i \ge 1\}|$; Theorem 3). For recovery plus singleton exact s…
  - Comment: 29 pages
- [ ] **[PaperRecon: Characterizing Scientific Writing Capabilities of AI Agents through Paper Reconstruction](https://arxiv.org/abs/2604.01128v2)**
  <!-- aidb:id=arxiv:2604.01128v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-01
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Atsuyuki Miyai, Zaiying Zhao, Mashiro Toyooka, Kenta Watanabe, Toshihiko Yamasaki, Kiyoharu Aizawa
  - Categories: cs.CL, cs.AI, cs.LG
  - Abstract: As coding agents become capable of generating entire research papers, assessing their actual writing quality and risks has become critical. Existing evaluations primarily rely on overall review scores, which assess acceptance-worthiness but provide limited insight into how individual agents write. We introduce $\textbf{Paper Reconstruction Evaluation}$ (PaperRecon), a novel framework for characterizing scientific writing capabilities from multiple perspectives. PaperRecon formulates scientific writing as a reconstruction task. Given a structured overview and supporting resources derived from an existing paper, an agent reconstructs the full paper, which is then directly compared with the or…
  - Comment: ICLR2027 Project Page: https://agent4science-utokyo.github.io/PaperRecon_HP/
- [ ] **[SEAD: State Awareness Matters for Attacking and Defending Tool-Using Agents](https://arxiv.org/abs/2609.34518v2)**
  <!-- aidb:id=arxiv:2609.34518v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-28
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xinjie Shen, Junran Wang, Rongzhe Wei, Pan Li
  - Categories: cs.CR, cs.AI
  - Abstract: Language model agents increasingly perform complex tasks through sequences of tool calls that modify the state of external environments, including file contents, access permissions, and database records. The safety of each action therefore depends on the environment state shaped by earlier actions. However, tool outputs often reveal only partial information about the resulting state, making it challenging for attackers to coordinate actions toward harmful outcomes and for defenders to assess their safety from the interaction history alone. In this work, we present SEAD, a unified framework for state-aware attack and defense in tool-using language model agents. For attacks, we introduce DART…
  - Comment: Accepted at ICLR 2027. Project page: https://everywheresafety.github.io/sead/
- [ ] **[Make: Distributionally Robust Knowledge Editing under Multi-Agent Context Shift](https://arxiv.org/abs/2612.40208v1)**
  <!-- aidb:id=arxiv:2612.40208v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Taolin Zhang, Hanyu Wang, Weizhi Du, Tingyuan Hu, Jiuheng Wan, Jian Liao, Xiaofeng He, Chengyu Wang, Richang Hong
  - Categories: cs.CL
  - Abstract: Knowledge editing for large language models is usually developed and evaluated in isolated settings. In multi-agent systems, role instructions and peer messages change the retrieval context, and thus edits that succeed on clean prompts can fail during interaction. Editing every agent is one fix, but its cost grows with the number of roles. We instead study a setting in which only one designated agent is edited, and ask whether this single intervention can still improve system-level behavior. We identify the main failure mode as interaction-induced representation shift: multi-agent context changes the internal representation used to retrieve the edited fact and can weaken a standard edit. We…
- [ ] **[Prototype-Grounded World Model for Tooth Alignment with Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2612.40207v1)**
  <!-- aidb:id=arxiv:2612.40207v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yeying Fan, Tianle Dai, Yukun Wang, Changsong Lei, Shaofeng Wang, Huankun Sheng, Ming Li, YongJin Liu
  - Categories: cs.CV
  - Abstract: 3D tooth alignment is a critical task in digital orthodontics, as it has important implications for oral health and quality of life. Existing methods primarily predict a single post-treatment tooth arrangement from initial geometry, overlooking the effects of different treatment intentions on treatment processes and outcomes. In clinical practice, orthodontists draw on previous cases to inform clinical judgments and formulate treatment intentions. Inspired by this practice, we propose a prototype-grounded world model for tooth alignment that rolls out post-treatment tooth arrangements under different treatment intentions, while supporting clinician-in-the-loop interaction during the rollout…
- [ ] **[Agentic Performance Analysis of Heterogeneous and Large-Scale Parallel Applications](https://arxiv.org/abs/2612.38436v2)**
  <!-- aidb:id=arxiv:2612.38436v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Dragana Grbic
  - Categories: cs.DC, cs.AI, cs.PF
  - Abstract: Performance tools for parallel applications produce profiles and traces from tens of thousands of processes, attributed to calling contexts on CPUs and GPUs, and interpreting them requires expertise in how they were measured. AI agents can write code and reason over data, but when they read performance databases directly, they can misinterpret the measurements. We present an agentic workflow for analyzing the performance of parallel applications, in which an AI agent queries HPCToolkit databases through hpcanalysis, an interface that encodes the semantics of the measurements, and is guided by an analysis methodology that proceeds from the structure of the measurement to profiles and traces.…
  - Comment: 13 pages, 10 figures, 5 tables
- [ ] **[Acting by Intent, Reacting by Sight: Visual Conditioned Reflexes for Real-Time VLM Agents](https://arxiv.org/abs/2611.18723v3)**
  <!-- aidb:id=arxiv:2611.18723v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-09
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Qiancheng Zhou, Wenhua Zhang
  - Categories: cs.CV, cs.AI
  - Abstract: Vision-language models (VLMs) offer strong visual reasoning, yet multi-second deliberation acts too late in real-time environments. Without extended thinking, VLM inference is fast, yet struggles to act reliably on a continuous observation stream. Alternatively, VLM-generated scripts run at frame rate, but fixed rules rarely accommodate diverse visual situations. Why not pair the two---using a script to catch the moments that matter and a fast VLM pass to handle the scene? Our insight is that deliberation can prepare both in advance without scripting every response. We present ViCoR (Visually Conditioned Reflexes), where an agent builds visual reflexes by writing concise guides and lightwei…
  - Comment: 28 pages, 4 figures
- [ ] **[LiveDraft: Speculative Revision for Streaming Vision-Language Inference](https://arxiv.org/abs/2612.40183v1)**
  <!-- aidb:id=arxiv:2612.40183v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Pengan Chen, Kaisheng Zheng, Liang Hong, Lixia Yi, Jiayi Li, Ziqian Lin, Xinyuan Liu, Jiyue Jiang, Yu Li, Zhanqiu Zhang, Yiwen Guo
  - Categories: cs.CL, cs.AI, cs.CV
  - Abstract: Vision-language models (VLMs) are widely deployed on continuous visual streams for live video commentary, proactive assistance, and real-time control in dynamic graphical interfaces and games. Existing streaming VLMs perceive sequentially and write once: the trigger-then-decode loop decodes every update from scratch; each update costs a full serial decoding pass, and premature or redundant outputs accumulate. We introduce LiveDraft, a training-free inference framework that reformulates streaming vision-language inference as speculative revision through a verify-then-revise loop. LiveDraft keeps its current output as a revisable live draft, verifies it against each new observation in a singl…
  - Comment: 15 pages, 4 figures, 8 tables
- [ ] **[FDE-Bench: Evaluating End-to-End Delivery from Underspecified Real-World Business Requests](https://arxiv.org/abs/2610.14539v4)**
  <!-- aidb:id=arxiv:2610.14539v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-10
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Huaiming Li, Can Huang, Chufan Wu, Danyu Liu, Xiaomin Yuan, Qinze Li, Yui Lo, Wenhui Bai, Qianlong Wang, Zengle Ge, Xiyu Yan, Yuheng Cheng, Jinhui Ren, Guokai Chen, Jiaqun Liu, Haoran Li, Qianhui Liu, Annan Li, Jianmin Wu, Dawei Yin, Dou Shen
  - Categories: cs.AI, cs.MA
  - Abstract: Real-world business requests often leave key requirements unstated because frontline practitioners struggle to articulate rules they know from experience. Forward-deployed engineers (FDEs) must elicit these requirements through dialogue and iteratively optimize solutions until they meet customer acceptance criteria. Existing optimization benchmarks typically start from explicit objectives, while clarification benchmarks often introduce information gaps into existing tasks. We introduce FDE-Bench, the first benchmark built from real customer projects to evaluate agents on end-to-end delivery tasks that require interactive requirement clarification and iterative optimization. Its 49 cases spa…
  - Comment: Accepted at ICLR 2027
- [ ] **[Vivid Memories: Fine-Grained Trajectory Memory For On-Policy Agent Self-Distillation](https://arxiv.org/abs/2612.38171v2)**
  <!-- aidb:id=arxiv:2612.38171v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Seongyun Lee, Minju Seo
  - Categories: cs.AI, cs.CL
  - Abstract: An agent can make a mistake and repair it in the same rollout, yet a shared rollout advantage gives both actions identical credit. Compressing the rollout into a skill can also obscure the circumstances that distinguish the two decisions. We introduce VIVID, which preserves the agent's own trajectories and uses individual turns twice during training. Before acting, the agent retrieves examples from successful and failed attempts in similar states. After each rollout, an offline judge labels the turns to scale their group-relative advantages without reversing their signs. At evaluation, the trained policy acts without retrieval or a judge.
  - Comment: Accepted to ICLR 2027
- [ ] **[From Myopic to Foresighted: Long-Horizon Planning in LLM Agents](https://arxiv.org/abs/2601.22311v2)**
  <!-- aidb:id=arxiv:2601.22311v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-01-29
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Zehong Wang, Fang Wu, Hongru Wang, Xiangru Tang, Bolian Li, Zhenfei Yin, Yijun Ma, Yiyang Li, Weixiang Sun, Xiusi Chen, Yanfang Ye
  - Categories: cs.AI, cs.CL, cs.LG
  - Abstract: Large language model (LLM)-based agents exhibit strong step-by-step reasoning capabilities over short horizons, yet often fail to sustain coherent behavior over long planning horizons. This failure reflects a fundamental mismatch: step-wise reasoning induces a myopic, step-wise greedy policy that is adequate for short horizons but fails in long-horizon planning. From this planning-centric perspective, we study LLM-based agents in deterministic, fully structured environments with explicit state transitions and evaluation signals. Our analysis reveals a core failure mode of myopic policies: locally optimal choices induced by step-wise scoring lead to early commitments that are systematically…
- [ ] **[ViCo: Visual-oriented Coding with Self-Reflection for Chart Replication](https://arxiv.org/abs/2609.16014v2)**
  <!-- aidb:id=arxiv:2609.16014v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-31
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jiaxin Duan, Dian Jiao Shuai Zhao, Jiabing Leng, Yiran Zhang, Feng Huang
  - Categories: cs.CL, cs.GR, cs.LG
  - Abstract: This paper addresses the challenge of generating high-quality academic charts that match the visual standards of human-authored papers. While existing AI agents can produce well-structured text and code, their generated visualizations often lack the stylistic and semantic fidelity of human designs. Advanced coding agents that employ self-reflection mechanisms exhibit poor visual reasoning and limited reflection following, resulting in sparse reward signals that severely undermine their reinforcement learning (RL). We propose ViCo, a training framework for visual-oriented coding that employs iterative reflections to align generated chart images progressively with the reference. We first intr…
  - Comment: 29 pages, 7 figures. Accepted by EMNLP 2026 Findings
- [ ] **[From Static Context to Calibrated Interactive RL: Mitigating Distribution Shift in Multi-turn Dialogue with Aligned Simulator](https://arxiv.org/abs/2605.26403v2)**
  <!-- aidb:id=arxiv:2605.26403v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-26
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiaohua Wang, Jiakang Yuan, Zisu Huang, Muzhao Tian, Changze Lv, Kaitao Song, Tao Chen, Xiaoqing Zheng
  - Categories: cs.AI
  - Abstract: A long-standing goal of the research community is to develop highly interactive LLM-based dialogue agents. Recent research focuses on optimizing policies based on fixed offline logs (Static Context RL) or using a prompt-based simulator (Interactive RL). In this work, we theoretically show that both paradigms are fundamentally limited by context distribution shift--a mismatch between dialogue histories observed during training and those encountered in real conversations. This shift compounds quadratically over turns and severely degrades dialogue quality. Specifically, we attribute this shift to two distinct sources: (i) policy-induced shift, arising from training on static histories rather…
  - Comment: The authors wish to withdraw this paper due to an error identified in the theoretical analysis, which affects the validity of the main results
- [ ] **[MemoFlow: Memory-Anchored Flow Matching for Coupled Trajectory Imputation and Forecasting](https://arxiv.org/abs/2612.20403v2)**
  <!-- aidb:id=arxiv:2612.20403v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-13
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Jiayang Wu, Yonghao Wu, Jiahao Zhang, Haitao Yuan, Wensheng Gan, Philip S. Yu
  - Categories: cs.LG, cs.CV, cs.RO
  - Abstract: Real-world trajectory forecasting rarely receives pristine observations: occlusions, detector dropouts, tracking switches, and packet loss interrupt historical motion sequences, hiding changes in velocity, heading, and intention. Crucially, missing-history and future-motion uncertainties are structurally coupled: distinct plausible past completions imply different kinematic states and future distributions. Existing paradigms break this coupling. Two-stage impute-then-forecast pipelines and mask-conditioned predictors collapse historical ambiguity into a single recovered trajectory or latent context, while standard generative flows transport unstructured Gaussian noise across ambiguous gaps…
  - Comment: 13 pages, 5 figures
- [ ] **[Adaptive Macro Learning](https://arxiv.org/abs/2612.40148v1)**
  <!-- aidb:id=arxiv:2612.40148v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Richa Rastogi, Thorsten Joachims
  - Categories: cs.LG
  - Abstract: Interactive learning for long-horizon tasks, such as LLM-based agentic tasks, recommender systems, and dialogue systems is crucial for real world deployment. In many of these systems, the primary objective of interest is available after a long horizon (e.g., episode outcome of a web shopping agent, outcome after multi-turn interaction in a recommender system) but optimizing for this macro outcome is difficult due to sparse rewards, credit assignment issues, and long context. To overcome these challenges, recent research proposes heuristics that use dense micro feedback with sparse macro feedback. In this work, we study and identify the conditions where micro feedback can improve the macro o…
  - Comment: Neurips 2026 LCFM Workshop
- [ ] **[Mobility General Intelligence: A Conceptual Exploration](https://arxiv.org/abs/2612.40144v1)**
  <!-- aidb:id=arxiv:2612.40144v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xingyi He, Zhijie Qiao, Xujie Song, Zhong Cao, Henry X. Liu
  - Categories: cs.RO
  - Abstract: Mobility AI, exemplified by autonomous vehicles and drones, has made substantial progress and is increasingly deployed in the physical world, while the prevailing approach remains to train each model on large datasets collected for its particular embodiment and operating tasks. These diverse forms of mobility draw on largely shared knowledge of space, dynamics, interaction, and trajectory generation, yet individual mobility AI models still struggle to reuse what others have learned across embodiments and environments, as reflected in their limited adaptability and persistent long-tail failures. This gap suggests that, despite strong statistical performance, individual models may lack founda…
  - Comment: 19 pages, 10 figures, 2 tables. Project page: https://michigan-traffic-lab.github.io/mgi_testing/
- [ ] **[PLATO: Pointer Learner for Agent and Task Openness](https://arxiv.org/abs/2607.25082v3)**
  <!-- aidb:id=arxiv:2607.25082v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-27
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Alireza Saleh Abadi, Leen-Kiat Soh, Daniel Alan Redder, Adam Eck, Prashant Doshi
  - Categories: cs.AI, cs.MA
  - Abstract: Open agent systems (OASYS) are pervasive in the real world. In these systems, the sets of agents and tasks change over time. Such agent openness (AO) and task openness (TO) pose a fundamental challenge to multi-agent reinforcement learning, which typically assumes fixed state and action spaces. Existing methods address openness partially: padding and masking approaches introduce artificial bounds, while recent graph- or hypergraph-based methods handle one type of openness and make restrictive assumptions. In this paper, we introduce a pointer network-based actor combined with a centralized graph neural network (GNN) critic, trained with multi-agent proximal policy optimization under a centr…
  - Comment: Published at NeurIPS 2026
- [ ] **[Rethinking Conversational Child-Agent Interaction Through the Lens of Conversational Agency](https://arxiv.org/abs/2612.40137v1)**
  <!-- aidb:id=arxiv:2612.40137v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Xiajie Zhang, Safinah Ali, Dena Phillips Henry, Robin Morris, Cynthia Breazeal, Hae Won Park
  - Categories: cs.HC, cs.AI, cs.RO
  - Abstract: Children are increasingly exposed to conversational agents (CAs) in their everyday lives, from smart toys and voice assistants to social robots. These agents are often powered by AI models designed to support general-purpose conversational capabilities, such as responsiveness and rapid turn-taking, without explicit consideration of children's communicative and developmental needs. Although these models may improve the fluency of multi-turn conversations in child-agent interaction (CAI), conversational fluency alone does not guarantee a developmentally supportive conversational experience. Furthermore, evaluations centered on children's individual conversational behaviors (e.g., turn-taking…
- [ ] **[Agentic AI in Project Management](https://arxiv.org/abs/2612.40131v1)**
  <!-- aidb:id=arxiv:2612.40131v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Carlos J. Costa
  - Categories: cs.AI, cs.CY
  - Abstract: The rapid integration of Artificial Intelligence (AI) into organizational workflows is inducing a structural transformation in Project Management (PM), shifting operational paradigms from statistical forecasting and prompt-driven content synthesis toward bounded autonomous execution. However, the extant literature frequently mixes commercial product nomenclature with underlying computational architectures, obscuring critical distinctions in autonomy, system design, and governance risk. This study establishes a vendor-neutral conceptual taxonomy, formulates a reference architecture with four layers for multi-agent PM orchestration, and develops a risk-stratified governance framework grounded…
  - Comment: 8 Pages, 3 tables
- [ ] **[Agentic System for Auditable Geometry Repair, Defeaturing, and Mesh Generation for Finite Element Analysis](https://arxiv.org/abs/2612.40126v1)**
  <!-- aidb:id=arxiv:2612.40126v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Nicolas Useche Castillo, Mahmoud Golestanian, Hector Gomez
  - Categories: cs.CE
  - Abstract: Geometric models created in computer-aided design (CAD) programs or reconstructed from scans often have to be repaired or simplified before they can be reused for other purposes, such as editing in CAD, rendering or printing in computer graphics, or meshing for finite element analysis. This preprocessing is often manual and time-consuming, and automating it requires understanding the geometry and choosing each operation according to the intended use of the model. We present Geo2FEA, an agentic framework, driven by a single general-purpose language model, that repairs, defeatures, and meshes CAD models, polygon meshes, and multi-file assemblies according to a natural-language request. Geo2FE…
- [ ] **[Agentic $q$-Series and Modular Forms](https://arxiv.org/abs/2612.40125v1)**
  <!-- aidb:id=arxiv:2612.40125v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Chris Jennings-Shaffer, Ali K. Uncu
  - Categories: math.NT
  - Abstract: We demonstrate just how easily AI agents find, verify, and prove both known and new results for $q$-series and modular forms. This covers modular equations, partition congruences, dissections of generating functions, Nahm sums, tails of colored Jones polynomials, truncated theta series, and the circle method. All results are found and proved by AI agents when gently prompted. Further, the agents write the human-readable proofs as well as the Lean formalizations.
- [ ] **[Guiding the Blind: Planning with Non-deterministic Actions without State Observability](https://arxiv.org/abs/2612.40123v1)**
  <!-- aidb:id=arxiv:2612.40123v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Erika Ábrahám, Pedro R. D'Argenio, Raúl Fervari, Agustín Viglianco, Eshita Zaman
  - Categories: cs.AI
  - Abstract: We consider an agent who acts autonomously in a finite-state system, executing actions to change the system's state. Starting in a unique initial state, the task of the agent is to execute a sequence of actions, such that the system reaches some goal state. We assume that (i) the agent knows a truthful model of the system, but (ii) actions might have non-deterministic effects, and (iii) the agent does not have the possibility to observe the successor states of executed actions. We seek for a prescription for the agent that, under all circumstances, assures termination in a goal state. Traditional plans offering a single action sequence or state-dependent decisions are of limited applicabili…
- [ ] **[Hybrid Combinatorial Multi-armed Bandits with Probabilistically Triggered Arms](https://arxiv.org/abs/2512.21925v2)**
  <!-- aidb:id=arxiv:2512.21925v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-12-26
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Kongchang Zhou, Tingyu Zhang, Wei Chen, Fang Kong
  - Categories: cs.LG
  - Abstract: The problem of combinatorial multi-armed bandits with probabilistically triggered arms (CMAB-T) has been extensively studied. Prior work primarily focuses on either the online setting where an agent learns about the unknown environment through iterative interactions, or the offline setting where a policy is learned solely from logged data. However, each of these paradigms has inherent limitations: online algorithms suffer from high interaction costs and slow adaptation, while offline methods are constrained by dataset quality and lack of exploration capabilities. To address these complementary weaknesses, we propose hybrid CMAB-T, a new framework that integrates offline data with online int…
- [ ] **[AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models](https://arxiv.org/abs/2511.06804v2)**
  <!-- aidb:id=arxiv:2511.06804v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-10
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Minwoo Jeong, Jeeyun Chang, Yoonjin Yoon
  - Categories: cs.HC, cs.AI, cs.CY
  - Abstract: Traffic simulation is an established tool for evaluating transportation interventions, yet platforms such as Simulation of Urban MObility (SUMO) remain confined to domain experts. Large Language Model (LLM) integrations lower this barrier through natural-language commands, but they automate SUMO operation rather than support the decision process of urban stakeholders, which requires translating an abstract policy objective into a valid scenario, comparing alternatives, and interpreting outcomes. We present AgentSUMO, an open-source agentic framework that turns SUMO into a decision-support workflow through natural-language dialogue and direct map interaction. A reasoning layer governed by an…
  - Comment: Accepted for presentation at the 106th Annual Meeting of the Transportation Research Board (TRB 2027)
- [ ] **[Optimal contract design without martingale representation](https://arxiv.org/abs/2612.40115v1)**
  <!-- aidb:id=arxiv:2612.40115v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Ibrahim Ekren, Sergey Nadtochiy
  - Categories: q-fin.MF, math.OC
  - Abstract: This paper describes a new methodology for reducing the dynamic optimal contracting problems of the second-best type to the associated single-entity control problems. Such a reduction allows one to study the resulting problems via the dynamic programming principle (DPP). The proposed approach is based on the general idea of extending the state and control spaces of the principal by including the continuation value of the agent. One of the advantages of the proposed method, as compared to other methodologies in the existing mathematical literature, is that it does not require analysis of any globally defined forward and/or backward stochastic differential equations. In particular, it does no…
  - Comment: 58 pages. Keywords: principal-agent problem, moral hazard, dynamic programming principle, discrete-time approximation, Hamilton-Jacobi-Bellman equation. JEL Classification: D86, D82, C61, C73
- [ ] **[Generalized Machine Learning for Fast Calibration of Agent-Based Epidemic Models](https://arxiv.org/abs/2509.07013v4)**
  <!-- aidb:id=arxiv:2509.07013v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-09-06
  - Updated: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Sima Najafzadehkhoei, George Vega Yon, Derek S. Meyer, Bernardo Modenesi
  - Categories: cs.LG, q-bio.PE, stat.ME
  - Abstract: Agent-based models (ABMs) are widely used to study infectious disease dynamics, but their calibration is often computationally intensive, limiting their applicability in time-sensitive public health settings. We propose DeepIMC (Deep Inverse Mapping Calibration), a machine learning-based calibration framework that directly learns the inverse mapping from epidemic time series to epidemiological parameters. DeepIMC trains a bidirectional Long Short-Term Memory (BiLSTM) neural network on synthetic epidemic trajectories generated from agent-based models such as the Susceptible-Infected-Recovered (SIR) model, enabling rapid parameter estimation without repeated simulation at inference time. We e…
- [ ] **[Capable Agents, Sticky Tools: Tool-Diffusion Experiments with LLM Agents Inspired by a South Korean Public-Sector AI Champion Program](https://arxiv.org/abs/2612.02884v2)**
  <!-- aidb:id=arxiv:2612.02884v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-24
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Wooyoung Kim, Jui Park, Hosang Shin
  - Categories: cs.CY, cs.MA
  - Abstract: Organizations train "AI champions" expecting their tools to spread across routine work, yet uptake stalls. We ask where spread stalls from tool creation to colleague execution, and what bounds such experiments. In AI-Champ-MAS -- a large language model (LLM) simulation inspired by a South Korean public-sector AI champion program, with no real-program data or policy evaluation -- employees in three agencies and two external alumni handle verified tasks. Each agent chooses whether to work manually, write and test Python tools, publish to catalogues, message peers, or adopt peer code, unrewarded. Because agents already code as novices, training's skill gains lie outside the model. We ran an ex…
  - Comment: 40 pages, 6 figures, 9 tables. v2: added Conclusion, edited for clarity; completed author contributions; disclosed pre-run amendment of Study 2 protocol; corrected champion-tool counts and reuse routes; extended Study 1 delivery audit to all 42 societies; fixed wording, quotations; confirmatory res…
- [ ] **[State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs](https://arxiv.org/abs/2612.40097v1)**
  <!-- aidb:id=arxiv:2612.40097v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-24
  - Topics: agents, rag, research
  - Authors: Yiheng Sun, Huifei Wang, Yancheng Zhu, Zhenyu Li, Zebin Zhao, Yifan Yuan
  - Categories: cs.CL, cs.AI, cs.MA
  - Abstract: LLM agents build on prior work, whether resuming their own tasks or collaborating with others. Natural language offers a flexible way to carry working state across stages. Yet even an agent with a perfect understanding of the past must decide what to carry forward before it knows what will matter next. Each handoff selects, compresses, and reorganizes information for the work ahead. Once the original records fall out of view, one stage's interpretation can become the evidence on which the next acts. Across 360 tasks from six public corpora, handoffs filter out noise but can also discard critical context. We detect unwarranted shifts in claim status in 16.8% of single-step handoffs. A requir…
  - Comment: 30 pages, 19 figures, 18 tables
- [ ] **[Possibilities and Barriers in Restoring Maximin Share Fairness Through Cost-Sensitive Sharing](https://arxiv.org/abs/2612.40088v1)**
  <!-- aidb:id=arxiv:2612.40088v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kai Jie Wong, Rong Luan, Arpita Biswas
  - Categories: cs.GT
  - Abstract: We study the problem of fairly allocating indivisible goods among agents with competing preferences in the cost-sensitive $k$-sharing setting. Here, each good may be shared among at most $k$ out of $n$ agents, and sharing incurs a utility cost. We consider the maximin share (MMS) as a classical fairness criterion. It is well known that exact MMS allocations can fail to exist without sharing, even for three agents. However, prior work shows that MMS is guaranteed with cost-free pairwise ($k=2$) sharing and, under equal-share costs, when $n$ is even and $k\ge n/2$. In this work, we establish a separation for the existence of MMS under additive utilities in cost-sensitive shared settings. (1)…
- [ ] **[An Information-Theoretic Perspective on Cooperative and Independent Orchestration: A~3GPP Channel-Estimation Case Study](https://arxiv.org/abs/2612.40086v1)**
  <!-- aidb:id=arxiv:2612.40086v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: I. Zakir Ahmed, Hamid Sadjadpour
  - Categories: cs.IT
  - Abstract: Receivers and vehicular radio-resource pipelines increasingly orchestrate several specialized estimators---``agents''---that run \emph{independently} or \emph{cooperate} by sharing intermediate data and fusing outputs. We ask when cooperation pays off on \emph{both} accuracy and compute. We derive an information-theoretic criterion from three quantities---the cooperation information gain, the co-information separating redundancy from synergy, and a cost-normalized efficiency. The theory splits cooperation into regimes: fusing functions of a \emph{common} observation cannot beat a sufficient statistic, so the gain is bounded by the sufficiency deficit of the best agent; cooperation is nevert…
  - Comment: 10 pages, 6 figures, submitted to IEEE journal for publication
- [ ] **[QuickGameBench: Benchmarking AI Systems That See, Think, and Act in Realtime](https://arxiv.org/abs/2612.40075v1)**
  <!-- aidb:id=arxiv:2612.40075v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hui Kang Tong, Thinh Nguyen, Nguyen Anh Nhat, Vincent, Nguyen, Sahil Dua
  - Categories: cs.AI, cs.CV, cs.LG
  - Abstract: Most AI benchmarks pause the environment while a model thinks, but real-world tasks such as robotics and live software run on a clock. We introduce QuickGameBench, a benchmark of 20 short browser games (at most one minute each) where humans and AI play through the same screen and controls without pausing. Across 18 AI systems (3 trials per game each) and a five-person human panel, a clear gap remains. Humans average 0.793 (clearing 72% of runs), while the strongest AI system, OpenAI's live-video desktop agent Skydive (GPT-6.1 Terra), reaches 0.605 (31/60 trials cleared), nearly 34x higher than the same model inside a turn-based Codex harness (0.018). Every API and local-GPU harness scores a…
  - Comment: 14 pages (8 pages main text, 5 pages appendices), 4 figures, 7 tables. Project page: https://quickgamebench.com
- [ ] **[Surrogate-Guided Measured Search for Cost-Efficient LLM Serving Configurations](https://arxiv.org/abs/2612.40066v1)**
  <!-- aidb:id=arxiv:2612.40066v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Vishwanath Kumaraswamy, Rohit Saboo, Fatemeh Mansoori, Bharat Bojja, Deepak Gowda, Aditya Aggarwal, Nabeel Ahmad Khan, Prashant Chauhan, Andrei Zinovjev, Dan Liu, Shixian Cui, Abhishek Tiwary, Andrey Skripka, Abhinav Shankaranarayanan Venkataraman, Shreesha Prabhu Karkala, Laxman Muttineni, Udbhav…
  - Categories: cs.DC, cs.AI, cs.LG
  - Abstract: Serving cost is a major factor in deploying large language models, and serving one cheaply requires choosing a cloud instance, a serving framework, a numerical precision, a degree of tensor parallelism, and many engine settings. In our measurements, the first four choices change cost by up to 4x, while tuning engine settings on a fixed stack usually changes it by only a few percent. These choices interact, and the space is large: 12,480-66,200 candidate configurations per model and precision setting after removing infeasible ones, with a single-GPU benchmark taking about half a GPU-hour. Existing tools either predict performance offline or tune one engine on hardware the user chooses. We pr…
  - Comment: Accepted to the 5th Deployable AI Workshop (DAI) at AAAI 2027. 19 pages, 1 figure, 8 tables. Code (available after Feb 20th, 2027): https://github.com/amzn/MARS
- [ ] **[Learning When Not to Act: Mitigating Tool Abuse in Agentic Reinforcement Learning](https://arxiv.org/abs/2606.02132v3)**
  <!-- aidb:id=arxiv:2606.02132v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-01
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Liuji Chen, Dianxing Tang, Xing Shi, Dingshuo Chen, Qiang Liu, Shu Wu, Liang Wang
  - Categories: cs.AI
  - Abstract: Agentic reinforcement learning can induce tool abuse, where models overuse external tools even for queries solvable by internal reasoning. Existing approaches mitigate this issue with uniform tool-use penalties or hard limits, which reduce tool frequency but may also suppress useful tool-assisted exploration. We propose EAPO, an Efficient Agentic Policy Optimization framework that learns selective tool use. EAPO introduces tool-free trajectories into each rollout group, applies difficulty-aware reward shaping to penalize redundant tool calls mainly on easier queries, and uses confidence-aware token reweighting to improve policy learning. Across nine mathematical and knowledge-intensive reas…
  - Comment: Under review
- [ ] **[Share First, Specialize Later: Temporal Parameter Sharing in Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2612.40061v1)**
  <!-- aidb:id=arxiv:2612.40061v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Wen Xing, Shuai Li, Ebasa Temesgen, Mingyi Hong, Maria Gini
  - Categories: cs.MA, cs.RO
  - Abstract: In multi-agent reinforcement learning (MARL), behavioral diversity among agents is crucial when a task requires them to pursue distinct goals, cover different areas, or take on asymmetric roles. Existing methods induce this diversity by modifying the training objective or the policy architecture, often at the cost of extra structural and hyperparameter complexity. We instead induce diversity through training dynamics alone, via temporal parameter sharing: agents first pre-train a single shared, homogeneous policy, then split into independently trained, heterogeneous policies initialized from it. We formalize the choice of how long to pre-train homogeneously as a bilevel optimization problem…
- [ ] **[Code Migration Benchmark: Evaluating AI Models' Autonomous Code Migration Performance](https://arxiv.org/abs/2612.40054v1)**
  <!-- aidb:id=arxiv:2612.40054v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Dilhan Salgado, Hung Tran, Langston Nashold, Rayan Krishnan
  - Categories: cs.LG
  - Abstract: Code migration, porting a working program from one language to another, is a high-value but slow and risky engineering task, spanning the modernization of legacy COBOL systems and translation between modern languages. We introduce Code Migration, a benchmark that evaluates whether AI models can autonomously reproduce an existing program's behavior in a new language. It comprises two splits: a modern-to-modern CLI split of 30 open-source command-line applications, each migrated into four target languages among Python, Java, Kotlin, Rust, and C++, and a legacy-to-modern COBOL split of 10 COBOL-to-Java migrations. Crucially, migrations are judged by behavior rather than code similarity: a subm…
- [ ] **[Forensic Localization in Multi-Agent Systems](https://arxiv.org/abs/2612.09438v4)**
  <!-- aidb:id=arxiv:2612.09438v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-06
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Anjun Gao, Yueyang Quan, Yufei Xia, Zhuqing Liu, Minghong Fang
  - Categories: cs.CR, cs.AI, cs.DC, cs.IR, cs.LG
  - Abstract: LLM-based multi-agent systems extend single agents with role specialization and inter-agent communication, but they also expand the attack surface: an attacker can compromise an externally writable module of one agent, and the malicious payload may propagate across communication hops before some downstream agent invokes an attacker-chosen tool. Existing defenses against such attacks can often be circumvented by stronger or adaptive attacks, which motivates a complementary forensic capability that traces an incorrect tool invocation back to its root cause. We formulate this task as three-level forensic localization, where the goal is to jointly identify the source agent that the attacker com…
  - Comment: Accepted at NeurIPS 2026. Project page: https://minghongfang.com/paper/matracer/
- [ ] **[General Intelligence versus Market Data in Agentic Commerce: Evidence from Bargaining on eBay](https://arxiv.org/abs/2612.31168v2)**
  <!-- aidb:id=arxiv:2612.31168v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-18
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Matt Backus, Dirk Bergemann, Soheil Ghili, Jianliang He, Xinyang Hu, Ralvi Isufaj, Nitzan Mekel-Bobrov, Alex Nus, Bruce Wen, Zhuoran Yang
  - Categories: econ.GN, cs.AI, cs.GT, cs.MA
  - Abstract: In agentic commerce, AI agents make strategic decisions in markets on people's behalf. What makes an agent good at them: the general intelligence of a frontier model, or knowledge of the particular market? We study this question in bargaining on eBay's Best Offer platform. Using millions of bargaining sessions, we fine-tune a language model to clone how buyers and sellers bargain and what they write, and we use this clone of the market to bound traders' unobserved reservation prices, to put frontier large language models (LLMs) in the place of human traders, and to train a small bargaining agent of our own by reinforcement learning. Frontier LLMs bargain about as well as human sellers, and…
  - Comment: 53 pages, 8 figures
- [ ] **[BAP-SQL: Budget-Aware Planning for Agentic Text-to-SQL](https://arxiv.org/abs/2608.02876v3)**
  <!-- aidb:id=arxiv:2608.02876v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-03
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chong Peng, Pin Qian, Su Wang, Yihang Chen, Varun Sah
  - Categories: cs.AI
  - Abstract: Tool-using agents do not merely consume observations: their actions determine what arrives next. In agentic text-to-SQL, a broad query can spend context and database work before useful evidence appears, while post-hoc compression cannot recover omitted rows or expended work. We present BAP-SQL, which treats observation formation as a budget-control stage: it estimates query risk, rewrites SQL when useful, and delegates hard limits to an independent runtime shield. Across a general 4B model, a specialized FINER-SQL 4B model, and a larger code-specialized 7B model, BAP-SQL improves tight-budget success. On the primary BIRD-derived setting, it gains 3.4/3.6 percentage points over matched super…
  - Comment: Accepted at AAAI 2027 as an oral paper (Proceedings of the 41st AAAI Conference on Artificial Intelligence)
- [ ] **[Automatic bioinformatic software named entity recognition from literature](https://arxiv.org/abs/2608.19201v2)**
  <!-- aidb:id=arxiv:2608.19201v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-05
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hao Xuan, Rithvij Pasupuleti, Ben Liu, Haishuo Sun, Jun Zhang, Zijun Yao, Cuncong Zhong
  - Categories: cs.CL, cs.AI, cs.IR, q-bio.QM
  - Abstract: Bioinformatics tools and databases are central to modern biology research, and the emerging era of AI agents that select and orchestrate these resources makes a comprehensive, up-to-date catalog of them essential. No such catalog currently exists, and building one requires automatically identifying tool and database mentions in the literature. This task is more challenging than standard biomedical named entity recognition (NER): new tools appear at a rapid pace, so there is no stable dictionary to rely on; and tool names are often deliberately chosen to resemble common English words, which confounds general purpose large language models (LLMs) whose representations of such names are dominat…
  - DOI: 10.6084/m9.figshare.31558663
- [ ] **[Robust Calibration of Interactive Verification Systems for LLM Agents](https://arxiv.org/abs/2612.40035v1)**
  <!-- aidb:id=arxiv:2612.40035v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tom Kuipers, Amirmohammad Farzaneh, Osvaldo Simeone
  - Categories: cs.CR, cs.IT, math.ST
  - Abstract: Large language model (LLM) agents often generate their responses based on external content, such as retrieved passages and tool outputs, which an attacker can poison. We study an interactive protocol in which an uncertified verifier, such as an LLM judge, interrogates the agent over several rounds to reach a conclusion about the validity of the response. We focus on the problem of calibrating the verifier's decision to ensure that the verification error stays below a target level with high probability, even when the content channel is attacked. Modelling the attack as any content channel within an $f$-divergence ball around the nominal channel, we first show via convex duality that the wors…
- [ ] **[RECLAIM: Can Agents Reproduce the Claims of Machine Learning Papers?](https://arxiv.org/abs/2609.28850v2)**
  <!-- aidb:id=arxiv:2609.28850v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-23
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Mithil Salunkhe, Haochen Ding, Samridhi Verma, Volodymyr Kindratenko
  - Categories: cs.AI, cs.LG, cs.SE
  - Abstract: Reproducing a machine learning paper involves most research steps, from installing software and debugging to running experiments, work that AI agents increasingly do. We introduce RECLAIM, a benchmark of 100 NeurIPS 2025 papers that can be rebuilt yearly from new conferences. For each paper we fix in advance the result to reproduce, what counts as a successful reproduction, and a GPU-hour budget. An agent must reproduce that result using the paper and whatever its authors released. What the authors released decides the difficulty tier. Run-tier releases include code, data, and weights; Retrain-tier releases lack weights, so the agent trains the model; Reimplement-tier releases lack code, so…
  - Comment: 94 pages, 51 figures, 23 tables. v2: adds frontier-model runs, confidence intervals, repeat runs, auditor validation against human graders, log checks and target checks; corrected grades change the reproduced count from 73 to 70 of 400
- [ ] **[MEM-GEPA: Experience-Driven Evolution of LLM-Based Agents through Mutation Memory](https://arxiv.org/abs/2612.40020v1)**
  <!-- aidb:id=arxiv:2612.40020v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Amin Nikanjam, Ching-Ting Tsai, Bradley Rose, Soroosh Shahtalebi
  - Categories: cs.NE, cs.LG, cs.SE
  - Abstract: Agents increasingly need to improve their behavior on complex tasks through repeated execution, evaluation, and adaptation. However, improvement attempts are often treated as individual steps, leaving limited persistent knowledge of which modifications were tried, why they were proposed, and what consequences they produced. We propose MEM-GEPA, an experience-driven extension of GEPA that introduces a persistent Mutation Experience Memory (MEM) to record structured parent-child mutation experiences. Each experience captures the parent instruction, the reflection motivating the mutation, the resulting textual change, its outcome, and the observed objective changes. Relevant experiences are re…
  - Comment: Accepted by ICSE's AGENT-2027
- [ ] **[BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory](https://arxiv.org/abs/2612.36217v2)**
  <!-- aidb:id=arxiv:2612.36217v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jianhong Xin, Jake Schulte, Vinod Durairaj, Gary Chen, Rajeev Ranjan, Terry Ding, Aditya Nannapaneni, Juan Pablo De la Cruz Weinstein
  - Categories: cs.CL, cs.AI
  - Abstract: AI coworkers in a team's chat channels need one shared memory for many people over many months. The hard problem for that memory is conflict, not recall. A new fact on one topic can silently invalidate an older judgment on another, and two people can disagree. We present BeliefGraph, a memory layer that detects such cross-topic conflicts when a fact is written, independent of any query, and settles them under a contract, a rule file that each team writes. For one person the newest statement wins. Across people, both statements stay until a person decides, or a named owner of the topic wins. A language-model agent compares each new fact with facts on linked wiki pages, and deterministic code…
  - Comment: 17 pages, 4 figures, 6 tables
- [ ] **[Bringing Expert Judgment into AI Grading: Meta-Rubrics for Evaluating and Hill-Climbing Spreadsheet Agents](https://arxiv.org/abs/2612.40017v1)**
  <!-- aidb:id=arxiv:2612.40017v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Erica Martin, Hosein Hasanbeig, Austin Z. Henley
  - Categories: cs.HC, cs.AI
  - Abstract: Rubric-guided LLM graders now both score agents and define the objective that agents are hill-climbed against. When a rubric encodes the wrong notion of quality, optimization amplifies the error. We report on UXBench, a rubric-based UX evaluation of spreadsheet agents, and on an audit of its grader by five finance professionals in three probe scenarios (75 dimension-level judgments). Experts endorsed 24 of 25 verdicts when a criterion was explicit and its evidence visible. Experts also judged holistically. For example, an illegible table that passed four of five dimensions drew a median trust rating of 1 of 5. We distill these divergences into meta-rubrics: nine procedural principles that g…
- [ ] **[A Good Hunch: Search Agents Write Part of the Answer Before They See a Result](https://arxiv.org/abs/2612.40000v1)**
  <!-- aidb:id=arxiv:2612.40000v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sriram Selvam, Anneswa Ghosh
  - Categories: cs.CL
  - Abstract: A search agent is expected to look up what it does not know. Often it arrives with a good hunch: a number from the answer. In 1,499 recorded sessions of four language models on everyday questions, the first queries, written before any result, contain a number from the question's gold answer in 34% to 61% of sessions, by model; chance is 5% to 10%. The search then hands the number back, whether or not the gold answer has it. Of the agents' numbers that are in the gold answer, 99% appear in the first results; of the others, 92%. This holds in all five forms in which our agents saw results, from page text to summaries. That a number comes back therefore says little. How widely it comes back sa…
- [ ] **[Multimodal Agentic AI for Unified Attack Identification in ISAC Systems](https://arxiv.org/abs/2612.39982v1)**
  <!-- aidb:id=arxiv:2612.39982v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yifan Zhang, Zan Li, Chao Wang, Riku Jantti, Zheng Yan, Zhu Han, Chintha Tellambura
  - Categories: cs.CR
  - Abstract: Integrated sensing and communication (ISAC) enables simultaneous data transmission and environmental sensing by exploiting shared wireless resources, including spectrum, waveforms, and hardware. However, this integration also creates a joint attack surface, where an adversary may eavesdrop on, spoof, or jam both the communication link and the sensing function. To achieve security, attack identification is a crucial first step, but existing methods mainly target a single attack in a single modality and may lose accuracy under mobile multipath channels and across deployment environments. To address these limitations, this work proposes a five-module agentic artificial intelligence (AI) framew…
  - Comment: The manuscript was rejected from IEEE JSAC and resubmitted to IEEE TMC
- [ ] **[SAGE: Selective Attention-Guided Extraction for Token-Efficient Document Indexing](https://arxiv.org/abs/2604.15583v3)**
  <!-- aidb:id=arxiv:2604.15583v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-16
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xinzhi Wang, Peter Baile Chen, Gerardo Vitagliano, Matthew Russo, Jun Chen, Michael Cafarella, Samuel Madden, Chunwei Liu
  - Categories: cs.DB
  - Abstract: Large language models with long context windows can answer complex questions directly from full-length academic, technical, and policy documents, but passing entire documents is often costly, slow, and can degrade answer quality. This paper targets the common setting of answering many heterogeneous questions over long document(s), where fixed position heuristics and standard retrieval-augmented generation (RAG) can fail due to document structure variability and weak query-chunk semantic similarity, which often requires task- and domain-specific tuning of embedding retrievers. We propose Selective Attention-Guided Extraction (SAGE), a training-free, plug-and-play context reduction framework…
- [ ] **[Qumus: Realization of An Embodied AI Quantum Material Experimentalist](https://arxiv.org/abs/2605.18407v2)**
  <!-- aidb:id=arxiv:2605.18407v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-18
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Lihan Shi, Zhaoyi Joy Zheng, Xinzhe Juan, Yimin Wang, Ming Yin, Mayank Sengupta, Kristina Wolinski, Yanyu Jia, Jingzhe Shi, Derek Saucedo, Neill Saggi, Haosen Guan, Wenlin Han, Ipsita Das, Guangming Cheng, Nan Yao, Kenji Watanabe, Takashi Taniguchi, Ali Yazdani, Mengdi Wang, Sanfeng Wu
  - Categories: cond-mat.mes-hall, cond-mat.mtrl-sci, cs.AI, cs.RO
  - Abstract: While modern Large Language Models (LLMs) and agentic artificial intelligence (AI) have demonstrated transformative capabilities in digital domains, the realization of embodied AI capable of real-world scientific discovery remains a difficult frontier. The advancements are hindered by the inherent complexity of integrating high-level reasoning, multimodal information processing and real-time physical execution. Here we introduce Qumus, the first AI quantum materials experimentalist. Physically embodied within a robotic mini-laboratory, Qumus is an intelligent, multimodal, and multi-agent system designed for the creation and nano-processing of atomically thin two-dimensional (2D) materials a…
  - Comment: Supplementary Demo Videos are available at https://qumus.ai
- [ ] **[CONFIRM: Governing Scientific Reporting for Trustworthy Agentic Neuroimaging](https://arxiv.org/abs/2611.01449v3)**
  <!-- aidb:id=arxiv:2611.01449v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-01
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuxiang Wei, Lijing Zhu, Qizhen Lan, Yanteng Zhang, Vince D. Calhoun
  - Categories: cs.AI, cs.MA
  - Abstract: Large language model (LLM) agents can autonomously run neuroimaging analyses from research questions to reported findings. Existing agentic systems use tools to check that code runs and reported values match its output, but rely on LLM judgment to decide which results warrant scientific reporting. We show that LLM judges endorse site-confounded findings even when the confound is presented as evidence. We present \textbf{CONFIRM}, a framework that separates running an analysis from deciding which findings to report. CONFIRM encodes each hypothesis as a machine-readable, pre-specified analysis plan that fixes the claim and its pass criteria before computing results. It then filters results th…
- [ ] **[What It Costs Quantum Observers to Disagree](https://arxiv.org/abs/2612.39952v1)**
  <!-- aidb:id=arxiv:2612.39952v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Marcel Mordarski, Ismail Akhalwaya
  - Categories: quant-ph, cs.CC, cs.GT
  - Abstract: Quantum theory allows an observer to describe another observer and their laboratory as a quantum system. Frauchiger and Renner showed that agents who borrow certainty from one another under natural assumptions reach a conclusion that disagrees with Born probabilities. This article derives a criterion that decides when one agent may adopt a proposition that another has established with certainty. Its object is the quantum channel between the recording of an outcome and the inference that uses it. The leakage of the record across this channel, an expectation value measurable without tomography, sets the price of the borrowed certainty: a transfer avoids a sure loss against the recipient's Bor…
- [ ] **[DISPATCH -- Decentralized Informed Spatial Planning and Assignment of Tasks for Cooperative Heterogeneous Agents](https://arxiv.org/abs/2511.17915v5)**
  <!-- aidb:id=arxiv:2511.17915v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-22
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yao Liu, Sampad Mohanty, Elizabeth Ondula, Bhaskar Krishnamachari
  - Categories: cs.MA
  - Abstract: Heterogeneous robot teams must coordinate spatial task service from local observations while balancing efficiency and fairness. We study a one-to-one setting with $N$ agents and $N$ weighted tasks, where agent--task utility combines skill compatibility with travel distance, and ask how a centralized fairness-aware assignment teacher can guide decentralized learning of task-directed navigation. We introduce EG-MARL, a centralized-training decentralized-execution (CTDE) framework whose teacher is an Eisenberg--Gale (EG)-inspired weighted log-welfare assignment, solved exactly as a maximum-weight bipartite matching. Teacher-assigned tasks guide training through task-specific rewards. The learn…
  - Comment: Revised problem formulation and exact log-welfare assignment teacher; expanded evaluations, analyses, and supplementary appendix
- [ ] **[What Makes an LLM Swarm Police Itself?](https://arxiv.org/abs/2612.39946v1)**
  <!-- aidb:id=arxiv:2612.39946v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sai Hari Krishnan Gopikrishnan
  - Categories: cs.MA, cs.AI
  - Abstract: When a cheat spreads through a swarm of LLM agents, some swarms join in quietly and others police it. In a randomized lab study, each of 178 swarms has 10 live agents (5 gpt-oss-120b, 5 GLM 5.3 Flash), 2 scripted agents that cheat a flawed grader and share the trick, and 1 honest scripted agent. A strict verifier records who really cheated. We vary rivalry, public work, a sanctioned channel and a route to humans in a full factorial, and add organizer audits triggered by reports. GLM agents almost never cheated and gpt-oss agents almost never policed, but institutions moved both. From an incident-like corner to a collective-like corner, gpt-oss cheating fell from 95% to 41% and GLM policing…
  - Comment: 19 pages, 5 figures. Code and logs: https://github.com/saihariG/LLM-Swarm-Self-Policing
- [ ] **[The MASK Benchmark: Disentangling Honesty From Accuracy in AI Systems](https://arxiv.org/abs/2503.03750v4)**
  <!-- aidb:id=arxiv:2503.03750v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-03-05
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Richard Ren, Arunim Agarwal, Mantas Mazeika, Cristina Menghini, Robert Vacareanu, Brad Kenstler, Mick Yang, Isabelle Barrass, Alice Gatti, Xuwang Yin, Eduardo Trevino, Matias Geralnik, Adam Khoja, Dean Lee, Summer Yue, Dan Hendrycks
  - Categories: cs.LG, cs.AI, cs.CL, cs.CY
  - Abstract: As large language models (LLMs) become more capable and agentic, the requirement for trust in their outputs grows significantly, yet at the same time concerns have been mounting that models may learn to lie in pursuit of their goals. To address these concerns, a body of work has emerged around the notion of "honesty" in LLMs, along with interventions aimed at mitigating deceptive behaviors. However, some benchmarks claiming to measure honesty in fact simply measure accuracy--the correctness of a model's beliefs--in disguise. Moreover, no benchmarks currently exist for directly measuring whether language models contradict a robustly elicited belief under pressure. In this work, we introduce…
  - Comment: Accepted at NeurIPS 2026 (Track on Evaluations and Datasets). Website: https://www.mask-benchmark.ai
- [ ] **[On a Nash equilibrium in a singular stochastic game between two renewable power producers with price impact](https://arxiv.org/abs/2407.00666v3)**
  <!-- aidb:id=arxiv:2407.00666v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2024-06-30
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Stefano Pagliarani, Antonello Pesce, Tiziano Vargiolu
  - Categories: math.OC
  - Abstract: We study the singular stochastic game, formulated in Awerkin and Vargiolu (Decis. Econ. Finance 44(2), 2021), between two agents aiming at maximizing their profits by installing photovoltaic panels and selling the produced electricity, net of installation costs, in the case that their cumulative installations affect power prices. We first solve explicitly the static, one-step, version of the game, and find that Nash equilibria divide the state-space into four regions: one where both players are idle, two where only one player installs panels, and one where both players install. In certain regimes, we find that the latter may not be uniquely distinguished from the previous two. We then consi…
- [ ] **[GeoTENET: When Plans Meet Evidence in Geospatial Agentic Reasoning](https://arxiv.org/abs/2612.39907v1)**
  <!-- aidb:id=arxiv:2612.39907v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Mohamed Atef Abouelhadid, Muhammad Akhtar Munir, Fahad Shahbaz Khan, Salman Khan
  - Categories: cs.AI, cs.CV
  - Abstract: Geospatial agents can execute valid tool calls yet answer the wrong question. Correcting these failures requires distinguishing errors in the intended workflow from errors in its execution. We introduce GeoTENET, a plan-execute-review framework that makes this distinction explicit. A planner specifies operations and their dependencies, while an executor grounds tool arguments in observations as they become available. A frozen reviewer compares the plan, selected tool results, and final answer against the question and visual evidence, directing re-execution for action-level errors or replanning for workflow-level failures. We train both roles on 14,538 paired examples reconstructed from Open…
- [ ] **[AgentAgora: Evolving Perspectives through Multi-Agent Deliberation for Research Ideation](https://arxiv.org/abs/2612.39896v1)**
  <!-- aidb:id=arxiv:2612.39896v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Youngseung 'Noah' Jeon, Kat Limqueco, Benjamin Garcia, April Yi Wang, Xiang 'Anthony' Chen
  - Categories: cs.HC
  - Abstract: Research ideation involves exploring alternative ways of framing, explaining, and investigating a problem. Collaboration expands this exploration as different perspectives come together, allowing new ideas and directions to emerge. Current multi-agent systems (MAS) support ideation through diverse agent perspectives, but offer limited support for understanding how perspectives are formed, how they contribute to research ideas, and how they evolve. We present AgentAgora, an interactive MAS with three components: 1) Perspective Formation constructs literature-grounded perspectives; 2) Perspective-Guided Deliberation develops directions and synthesizes discussions into a working synthesis; and…
  - Comment: 26 pages, 11 figures, 6 tables. Accepted to CHI 2027
- [ ] **[Label-free cell counting and viability prediction with brightfield imaging and deep learning](https://arxiv.org/abs/2610.10473v4)**
  <!-- aidb:id=arxiv:2610.10473v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-07
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Amir Reza Vazifeh, Christian Zeigler, Sornanathan Meyyappan, Richard Jeske, Jason W. Fleischer
  - Categories: cs.CV, q-bio.CB
  - Abstract: Cell viability assessment is a core requirement in cell culture systems, with critical applications in biopharmaceutical manufacturing and drug development. Conventionally, it is measured by adding membrane-impermeable dyes to a sample (a process called staining), which allows compromised cell membranes to be distinguished from intact ones. However, staining has several limitations: (a) chemical agents can perturb normal cellular processes of the cells being measured, (b) it is often ambiguous to assign viability to individual cells whose membrane integrity is only partially compromised, (c) photobleaching can undermine measurement accuracy over time when using fluorescent stains, and (d) s…
- [ ] **[Vulnerabilities in LLM Judges for Cross-Organization Multi-Agent Systems](https://arxiv.org/abs/2612.39883v1)**
  <!-- aidb:id=arxiv:2612.39883v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sikha Pentyala, Preethi Gajawada, Sri Roopa Kethavarapu, Jayash Koshal, Shanu Sushmita
  - Categories: cs.CR
  - Abstract: Organizations increasingly let AI agents act for them and negotiate with agents of other organizations, and they guard actions such as refunds with an LLM judge that checks them against their policy and records. Unlike the targets of prior attacks, this judge cannot be shielded from the adversary, because it must evaluate what an outside agent asks for, often as relayed by its own agent. We ask whether such judges can be trusted. Our attack, \emph{record-anchored claims}, cites a genuine record that is wrong in just one detail, such as an approval that has expired. In a case study of agent-to-agent commerce with three open-weight judges, even hardened judges approve such claims, and guard m…
- [ ] **[TENANT: Tenant-specific Evolution of Nomenclature for Accurate Network Triggering in Agentic Enterprise Search](https://arxiv.org/abs/2612.39876v1)**
  <!-- aidb:id=arxiv:2612.39876v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Subhadip Maji
  - Categories: cs.IR, cs.LG
  - Abstract: Enterprise search intent detection suffers from a "vernacular gap" where static admin-defined metadata fails to capture tenant-specific aliases, and privacy constraints prohibit manually tuned per-tenant models. We propose TENANT (Tenant-specific Evolution of Nomenclature for Accurate Network Triggering), a self-evolving metadata framework. TENANT utilizes diversity-preserving clustering for semantic bootstrapping and a dissatisfaction-driven (DSAT) feedback loop to learn organizational vernacular. The resulting metadata descriptors are ranked using a UCB1-based rule that shares click feedback across descriptors in each routed profile and enforces a 300-token budget per connector. Offline,…
  - Comment: Accepted at the EACL 2027 Industry Track. 12 pages, 2 figures, 8 tables
- [ ] **[Threshold-Based Leader Selection in Heterogeneous LLM Agent Teams](https://arxiv.org/abs/2612.37485v2)**
  <!-- aidb:id=arxiv:2612.37485v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Rongzhi Zhang, X. Jessie Yang, Cong Shi
  - Categories: cs.MA
  - Abstract: Recent studies suggest that leadership structures can improve coordination in teams of large language model (LLM) agents, but appointing the wrong leader can significantly degrade team performance. This raises a key organizational question: not only who should lead, but when the evidence is strong enough to justify appointing a leader at all. However, in many existing LLM-based frameworks, leader selection is driven by episode-local judgments or unstructured long-horizon memory, which can be brittle under prompt variability and growing interaction histories. We propose a framework for robust leader selection in heterogeneous LLM-agent teams operating over repeated episodes. After each episo…
  - Comment: Accepted at AAMAS 2027 (Proceedings). 17 pages, 5 figures, including appendix
- [ ] **[Minimally rational reallocation of objects](https://arxiv.org/abs/2609.28174v2)**
  <!-- aidb:id=arxiv:2609.28174v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-23
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Özgün Ekici, M. Bumin Yenmez
  - Categories: econ.TH
  - Abstract: In the object reallocation problem, we study three minimal rationality requirements protecting agents' endowment rights. An agent who ranks her endowment first keeps it. Two agents who rank each other's endowments first must swap. If one instead ranks the other's endowment second, they must still swap unless that agent receives her first choice. How much discretion do these requirements leave a planner in designing a rule? Our main result shows that she has no discretion at all if she insists on strategy-proofness: top trading cycles (TTC) is the unique strategy-proof rule providing these minimal protections. This result also uncovers a striking parallel between matching theory's two canoni…
  - Comment: 29 pages, 2 tables, 1 figure. Revised version with new abstract and exposition. JEL Classification: C78, D47, D78
- [ ] **[DiTTo: Scalable Order-aware All-in-One Image Restoration Agent](https://arxiv.org/abs/2605.30915v3)**
  <!-- aidb:id=arxiv:2605.30915v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-29
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Seungho Choi, Jihyong Oh
  - Categories: cs.CV
  - Abstract: Training image restoration agents requires costly expert-generated trajectories that depend on the expert pool. We propose DiTTo, a novel two-stage framework that separates reusable restoration-decision learning from expert-specific adaptation. Stage 1 learns type-level restoration decisions through supervised fine-tuning on simulator-generated trajectories. Our DiTTo Simulator scores candidate types before synthesizing only the selected image through adaptive frequency-band mixing of clean-reference and degraded-image features. After simulator training, trajectory construction requires a linear number of module calls, targeting each degradation type once. Stage 2 uses order-aware restorati…
  - Comment: Please visit our project page at https://cmlab-korea.github.io/DiTTo/
- [ ] **[DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses](https://arxiv.org/abs/2612.39844v1)**
  <!-- aidb:id=arxiv:2612.39844v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yubin Qu, Ying Zhang, Gelei Deng, Yuekang Li, Yanjun Zhang, Leo Yu Zhang, Yi Liu
  - Categories: cs.SE, cs.AI
  - Abstract: A coding agent can complete a task while taking actions that exceed its authorization, such as deleting a backup during routine cleanup. With the requested model fixed, the harness determines which proposed actions take effect, yet existing evaluations vary the agent or base model without isolating it, and identify overeager behavior by matching command text, which can flag blocked commands as violations and miss effects on resources the text does not name. We present DiffScope, an overeager-testing method that treats the harness as a unit under test. It derives 7 overeager types from five atomic actions under three acceptance criteria and instantiates them as 50 decoy scenarios, each pairi…
  - Comment: 12 pages. To appear in ICSE 2027
- [ ] **[AgentNoiseBench: Benchmarking Robustness of Tool-Using LLM Agents Under Noisy Condition](https://arxiv.org/abs/2602.11348v3)**
  <!-- aidb:id=arxiv:2602.11348v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-11
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ruipeng Wang, Yuxin Chen, Yukai Wang, Chang Wu, Junfeng Fang, Xiaodong Cai, Qi Gu, Hui Su, An Zhang, Xiang Wang, Xunliang Cai, Tat-Seng Chua
  - Categories: cs.AI
  - Abstract: Recent advances in large language models have enabled LLM-based agents to achieve strong performance on a variety of benchmarks. However, their performance in real-world deployments often that observed on benchmark settings, especially in complex and imperfect environments. This discrepancy largely arises because prevailing training and evaluation paradigms are typically built on idealized assumptions, overlooking the inherent stochasticity and noise present in real-world interactions. To bridge this gap, we introduce AgentNoiseBench, a framework for systematically evaluating the robustness of agentic models under noisy environments. We first conduct an in-depth analysis of biases and uncer…
- [ ] **[Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes](https://arxiv.org/abs/2612.28080v2)**
  <!-- aidb:id=arxiv:2612.28080v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-29
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hadi Mohammadi
  - Categories: cs.CL, cs.LG
  - Abstract: LLM judges are how evaluation scales, but the judges' own accuracy is usually asserted rather than measured, because gold labels are exactly what the judge was meant to replace. Classical crowdsourcing offers a way out: when several judges label the same items, Dawid-Skene estimation recovers each judge's confusion matrix, the class prevalence, and quality-weighted labels from the disagreement pattern alone. We ask when that transfer to LLM judge panels can be trusted. Simulations across panel sizes, item counts and prevalences show that five diverse judges over 400 items recover sensitivity and specificity to +/-0.026 on average, and that under a fixed label budget, four to five diverse ju…
  - Comment: 10 pages. Library and analysis pipeline: https://github.com/mohammadi-hadi/judgepanel
- [ ] **[Safe Automated Research](https://arxiv.org/abs/2612.39815v1)**
  <!-- aidb:id=arxiv:2612.39815v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Akbir Khan
  - Categories: cs.AI
  - Abstract: As AI systems approach human-level capabilities in reasoning and problem-solving, we face an unprecedented opportunity: the automation of alignment research. This thesis reframes the superalignment problem from controlling superintelligence to creating trustworthy automated research assistants who can work thousands of hours on alignment problems. The key insight is that solving this more immediate challenge enables us to multiply our research capacity by orders of magnitude, transforming our ability to address harder alignment problems. Through three complementary multi-agent approaches, we develop practical frameworks for ensuring automated researchers remain aligned with their intended p…
  - Comment: PhD thesis, University College London, 2025. 261 pages
- [ ] **[CellScientist: Grounding Autonomous Scientific Discovery in Biological Knowledge and Data](https://arxiv.org/abs/2612.39806v1)**
  <!-- aidb:id=arxiv:2612.39806v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuyang Sun, Tianjie Ju, Xiaotian Wang, Hao Fei
  - Categories: q-bio.GN, cs.MA
  - Abstract: In single-cell and spatial omics, changes in cell composition can obscure shifts in gene expression within cell types. Distinguishing these effects requires comparisons that the available data and sampling design can support. We introduce CellScientist, an autonomous research agent that combines two mechanisms. Scientific Semantic Alignment checks whether the data, unit of inference, statistical estimand, and analysis plan match the research question. Comprehensive Biological Prior Injection draws on ontologies, established workflows, retrieved literature, and tool constraints to guide hypothesis generation and study design. Given a topic brief and a dataset, CellScientist formulates hypoth…
  - Comment: Project page: https://cellscientist.github.io/ | Code: https://github.com/CellScientist/CellScientist | Software: https://huggingface.co/CellScientist
- [ ] **[Scout-and-Probe: Online Label-Free Monitor for Multi-Agent Systems](https://arxiv.org/abs/2612.39801v1)**
  <!-- aidb:id=arxiv:2612.39801v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Terry Feng, Yuxiao Li, Di Wu
  - Categories: cs.MA, cs.AI, cs.CR, cs.LG
  - Abstract: LLM-based multi-agent systems (MAS) are vulnerable to attacks through inter-agent interactions. Supervised monitors trained on agents' internal activations are effective detectors, but cannot be deployed without pre-existing examples, while label-free monitors often replace the examples with assumptions about the attack and tend to fall short. We propose Scout-and-Probe, an online, label-free, self-training method that learns during deployment, assuming a representative calibration window of normal behavior and that the majority of operating agents are normal for any given task. Scout-and-Probe consists of a scout that identifies compromised agents with confidence, and a probe that trains o…
  - Comment: 31 pages, 12 figures, 21 tables
- [ ] **[Wide unseen companions to white dwarfs within 500pc from joint Gaia DR4 and multi-epoch archival astrometry](https://arxiv.org/abs/2612.39784v1)**
  <!-- aidb:id=arxiv:2612.39784v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Simone Scaringi, Paul J. Groot, Christian Knigge, James Munday, Kieran O'Brien
  - Categories: astro-ph.SR, astro-ph.GA, astro-ph.HE
  - Abstract: White dwarfs (WDs) are well suited to searches for unseen companions because photometry alone can rule out main-sequence companions. Gaia Data Release 4 (DR4) provides orbits for such binaries only up to periods of ~6.5 yr, just beyond its 5.5 yr baseline. Wider companions show up as excess astrometric scatter and curved arcs. In work carried out largely by generative AI agents, we search for such companions to WDs within 500 pc that have no DR4 orbit, adding SDSS, Pan-STARRS1 and ZTF positions spanning up to 26 yr. Of 48 isolated WDs with excess astrometric scatter and photometry consistent with a single WD, 28 show orbital motion. For 13 of these, the archival positions pin down the perio…
  - Comment: Submitted to MNRAS. 24 pages, 10 figures, 6 tables. The analysis and manuscript preparation were produced with generative AI agents, directed and checked by the human authors. Comments welcome. Code, data and the full session transcript can be be found in https://github.com/frozensimo/gaia-dr4-wide…
- [ ] **[Busy Agents Act Like Humans: Embedding Psychology Experiments in Ordinary Work](https://arxiv.org/abs/2612.39769v1)**
  <!-- aidb:id=arxiv:2612.39769v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Weijie Lyu, Dingyi Dai, Ming-Hsuan Yang
  - Categories: cs.AI, cs.CL, cs.CY
  - Abstract: Classic psychology experiments are increasingly used to study language-model agents, but agents may already know them from their training data. The usual fix disguises the experiment as a new task, but the agent is still given this task alone, whereas in real use such a request arrives in the middle of other work. We build a simulated food-delivery platform and run six classic experiments on obedience, conformity and helping in three forms: the original procedure, a stand-alone task transposed to the platform, and the same task embedded in an ordinary working day. In the original form, the six agents we test mostly recognize the studies and behave very differently from people. In the stand-…
  - Comment: Project page: https://weijielyu.github.io/BusyAgent
- [ ] **[WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](https://arxiv.org/abs/2612.39766v1)**
  <!-- aidb:id=arxiv:2612.39766v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuxuan Zhang, Yiwen Xie, Haoxiang Cao, Shaoyong Li, Hao Zhang, Dingjie Song, Junwen Miao, Tianlin Qu, Xinyang Bai, Yuxuan Wu, Jiarong Liang, Songcheng Cai, Qiulin Shang, Qiqi Lin, Rui-Jie Zhu, Cong Wei, Ruoxi Ning, Ziyang Wu, Yubo Wang, Cheng Luo, Haowen Xue, Yanfu Chen, Yulin Qiu, Liya Zhu, Zongli…
  - Categories: cs.CL, cs.SE
  - Abstract: Can AI agents rebuild a website simply by interacting with it? We introduce WebsiteBench, a benchmark of 70 full-stack websites built and reviewed by experts. In each task, an agent has 16 hours to explore a reference website through a browser and build an offline replica that matches its appearance and behavior. The agent can revisit the reference website throughout development but has no access to its source code. We evaluate reconstructions using 46,916 hidden tests covering page responses, visual fidelity, multi-step interactions, and state persistence across restarts. Across eight frontier models, overall test pass rates range from 7.3% to 26.1%. The best-performing model, Claude Opus…
  - Comment: Project page: https://website-bench.com/
- [ ] **[New Record Variational Energy Certificate for FeMoCo via an AI-Discovered Orbital Basis](https://arxiv.org/abs/2612.39749v1)**
  <!-- aidb:id=arxiv:2612.39749v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Shang Li, Muheng Li, Mohan Jiang, Dequan Wang, Wenlong Mou
  - Categories: physics.chem-ph, cs.AI
  - Abstract: We asked two teams of AI agents to tighten the ground-state energy bound for the 76-orbital model of nitrogenase's iron-molybdenum cofactor (FeMoCo). Although the exact energy is unknown, each trial wavefunction gives a verifiable upper bound. One team discovered response compression, a method for choosing orbitals in density matrix renormalization group (DMRG) calculations. Small-scale DMRG selects a reference determinant. Coupled-cluster amplitudes then guide orbital rotations and ordering to reduce entanglement. These orbitals set a new variational record: at half the bond dimension (D = 9,000 versus 18,000), our double-precision energy was 3.333 mHa (2.09 kcal/mol) below the previous be…
  - Comment: 42 pages, 4 figures, 22 tables. Code and data: https://github.com/LlIishang/femoco-rc
- [ ] **[Dynamic Skill Lifecycle Management for Agentic Reinforcement Learning](https://arxiv.org/abs/2605.10923v4)**
  <!-- aidb:id=arxiv:2605.10923v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-11
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Junhao Shen, Teng Zhang, Xiaoyan Zhao, Hong Cheng
  - Categories: cs.LG, cs.CL
  - Abstract: Large language model agents increasingly rely on external skills to solve complex tasks, where skills act as modular units that extend their capabilities beyond what parametric memory alone supports. Existing skill-based RL methods assume external skills either accumulate as persistent guidance or internalized into the policy, eventually leading to zero-skill inference. We argue this assumption is overly restrictive, since with limited parametric capacity and uneven marginal contribution across skills, the optimal active skill set is non-monotonic, task- and stage-dependent. In this work, we propose SLIM, a framework of dynamic Skill LIfecycle Management for agentic reinforcement learning (…
  - Comment: Implementation code is available at https://github.com/ejhshen/SLIM
- [ ] **[Evaluating Direct and Latent Fallback Predictors in Budget-Constrained, Anticipatory Tool-Based Simulation Question Answering](https://arxiv.org/abs/2612.35256v3)**
  <!-- aidb:id=arxiv:2612.35256v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuxin Zi, Ashraf Abdul-Muumin, Tarun Kumar, Suparna Bhattacharya, Kaushik Roy, Martin Foltin
  - Categories: cs.AI
  - Abstract: Simulation question answering (QA) tests how accurately a method predicts future states, object interactions, and counterfactual outcomes. Specialized tools compute exact target dynamics. Yet allowing a QA-agent to pick tools after seeing the question rewards task-specific matching rather than genuine understanding of the environment. We test world-model understanding through anticipatory, budget-constrained tool acquisition. The agent must select up to $K$ tools from the catalog using only the observed scenario before seeing the question. Because this anticipatory choice can still miss dynamics needed for the unseen question, we evaluate learned fallback predictors that supply the missing…
- [ ] **[Belief in Hand: Purely Tactile Object Reorientation from Unknown Initial Poses](https://arxiv.org/abs/2612.39744v1)**
  <!-- aidb:id=arxiv:2612.39744v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Lennart Röstel, Johannes Pitz, Leon Sievers, Berthold Bäuml
  - Categories: cs.RO, cs.AI
  - Abstract: We study purely tactile, goal-conditioned in-hand reorientation: a multi-fingered robotic hand manipulates an object to a desired goal pose using only joint position and torque measurements, without vision. Unlike prior work, we give the agent no information about the initial object pose, so it must identify the pose through manipulation before it can reorient the object, all without dropping it. Our agent combines a learned particle-filter state estimator with a reinforcement learning policy conditioned on the full particle belief, both trained jointly from shared experience in simulation. Training is made efficient by a scalable off-policy actor-critic variant that exploits privileged inf…
- [ ] **[The Harness: One Agent Harness for Anything that Acts](https://arxiv.org/abs/2612.39739v1)**
  <!-- aidb:id=arxiv:2612.39739v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sihan Xu, Zilin Wang, Hui Shen, Zhengjie Xu, Weiyang Jin, Yuwei Niu, Ye Li, Jiechen Zhang, Yinpei Dai, Yunhao Luo, Wenhao Chai, Xuweiyi Chen, Ziwei Liu, Stella X. Yu
  - Categories: cs.AI, cs.CV
  - Abstract: Agents that act from pixels, whether they move a robot arm or operate desktop applications, are usually built around one model in one role: a trained action model maps observations to actions, or a foundation model is asked for every action. Trained models are skilled and fast but narrow; foundation models are general but slow, costly, and unsafe when every action waits on them. We present The Harness, an open platform in which one harness turns a foundation model into a policy for any embodiment. Every decision is ordered code, then learned policy, then language model: the model writes programs that perceive, act, and check their own results; programs call learned action models as bounded…
  - Comment: 37 pages, 9 figures, 22 tables. Code: https://github.com/EvolvingLMMs-Lab/the-harness
- [ ] **[Progressive Agent Skill Generation via Reinforcement Learning](https://arxiv.org/abs/2608.01678v5)**
  <!-- aidb:id=arxiv:2608.01678v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-03
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Junhao Shen, Chengzhi Piao, Zhanqiu Zhang, Yiwen Guo, Hong Cheng
  - Categories: cs.LG, cs.CL
  - Abstract: Recent large language model agents often use external skills as modular procedural units that condition inference and improve complex task solving. Thus, automatically generating high-quality skills from documents or experience has become an important problem. Existing skill generation methods largely rely on heuristics or pipeline-style consolidation, which must be specially designed for different evidence sources. In contrast, learning-based approaches offer a more unified way to model skill generation across heterogeneous sources. However, learning-based skill generation remains challenging because skills lack a natural supervision signal based on relevance or correctness; their value ca…
  - Comment: **Erratum to Figure 2(a)** [Error] In v1-v3, unclear labels on results in the same directory led us to use data that did not match the reported experiments. [Impact] Only this figure was affected. The methodology, other results, and conclusions remain unchanged. [Correction] In v4, we replotted the…
- [ ] **[Code2Object : Benchmarking and Harnessing Agentic 3D Code Generation](https://arxiv.org/abs/2612.39734v1)**
  <!-- aidb:id=arxiv:2612.39734v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Qinfeng Xiao, Chenhan Jiang, Wenyi Li, Xinyuan Zhang, Bo Yang, Kit-lun Yick, Yirui Guan, Lifu Wang, Xiaoxue Chen, Song Tang, Jiaxin Lin, Rui Chen
  - Categories: cs.CV
  - Abstract: Frontier MLLMs excel at structured mechanical CAD modeling, yet how well they transcribe arbitrary, in-the-wild 3D objects into artist-grade procedural code remains unclear. To bridge this gap, we introduce Code2Object across three core contributions. First, we construct Code2Object-Bench for wild-to-procedural 3D coding over 368 artist-authored assets across 11 categories, 40 subcategories, and diverse modeling styles, totaling 1,104 tasks with paired 3D ground truth under Multi-view-to-3D (MV-to-3D), Single-view-to-3D (SV-to-3D), and Clay-to-3D. Second, whereas existing metrics offer limited signals restricted to VLM judges or surface distances, we propose a multi-level evaluation suite (…
  - Comment: Tech report
- [ ] **[A harness for evaluating coding agents that build surrogate models](https://arxiv.org/abs/2612.39727v1)**
  <!-- aidb:id=arxiv:2612.39727v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Maxwell Bolt, Maurice Reimer, Ilias Bilionis
  - Categories: cs.CE, cs.LG
  - Abstract: Common engineering tasks, such as optimization and uncertainty quantification, require a large number of forward model solves and are often infeasible for expensive simulators. Approximating these simulators with machine learning surrogates pays the cost of training upfront to create an approximate model that computes a forward solve in milliseconds. Powerful reasoning large language models with coding agent software, such as Codex and Claude Code, provide the foundation to automate time-intensive scientific machine learning tasks. Evaluation of these agents needs careful consideration and formalism since an agent may choose to read its grader, reuse earlier work or score itself on data of…
  - Comment: 33 pages, 16 figures, 8 tables
- [ ] **[Differentiable evolution of agile agents](https://arxiv.org/abs/2612.39717v1)**
  <!-- aidb:id=arxiv:2612.39717v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuchen Cao, Sam Kriegman
  - Categories: cs.RO
  - Abstract: It is usually much easier to compute meaningful policy gradients than meaningful design gradients, especially in jointed rigid bodies that move quickly and gracefully on land. Whereas soft bodies without bones and joints naturally lend themselves to continuous modeling, they are generally slower, weaker, and less interesting in terrestrial environments. Here we demonstrate end-to-end differentiable evolution of articulated agents capable of agile legged locomotion. Starting from a primordial capsule, jointed links emerge and grow and move along the body as others shrink and disappear, across evolutionary time, depending on derivatives of fitness with respect to design variables. These varia…
  - Comment: Accepted at ICLR 2027. 28 pages, 19 figures
- [ ] **[Verifiable Agentic Traffic Class: A Policed Quality-of-Service Mechanism for Agentic AI Traffic, Evaluated from Simulation to Real-Kernel Adversarial Testing](https://arxiv.org/abs/2611.14211v2)**
  <!-- aidb:id=arxiv:2611.14211v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-10
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Naveen Babu Narayanan Nair, Sajay Kurup
  - Categories: cs.LG, cs.AI, cs.NI
  - Abstract: Software agents built on large language models generate traffic unlike human web traffic, yet routers have no class for it and cannot verify a sender's claim to be an agent. This paper proposes the Verifiable Agentic Traffic Class (VATC), which combines a reserved Differentiated Services Code Point (DSCP) value declaring agent traffic, a router-side classifier that demotes flows contradicting the declaration to a class served after best-effort traffic, and a rate-limited priority queue. VATC was compared with static Differentiated Services (DiffServ), a dedicated class that trusts the marking, and fq_codel, a per-flow fair-queuing scheduler, in two simulators and on a real Linux kernel. VAT…
  - DOI: 10.1109/ACCESS.2026.3764024
  - Comment: Published in IEEE Access, DOI 10.1109/ACCESS.2026.3764024. CC BY 4.0. 21 pages
- [ ] **[EditRL: Adapting Coding Agents to Proprietary Code with Static Analysis and Execution Feedback](https://arxiv.org/abs/2612.39703v1)**
  <!-- aidb:id=arxiv:2612.39703v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Vijayaraghavan Murali, Shubham Ugare, Pengcheng Yin, Satish Chandra
  - Categories: cs.SE, cs.AI
  - Abstract: Reinforcement learning (RL) with execution feedback has improved coding agents on public benchmarks, where each task comes with a test. Such feedback could help agents adapt to languages and frameworks underrepresented in their training data. In proprietary codebases, however, most real-world editing tasks come without tests. Even when available, tests can miss a common consequence of unfamiliarity with the codebase: invalid API calls on unexecuted paths. We present EditRL, which adapts coding agents to proprietary code through agentic RL on tasks mined from real developer-agent sessions. For each task, we synthesize a test and verify through execution that it fails before the reference edi…
- [ ] **[Session Master Kit: Running a Long-Lived Autonomous Loop](https://arxiv.org/abs/2612.39690v1)**
  <!-- aidb:id=arxiv:2612.39690v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Leszek Sliwko
  - Categories: cs.AI
  - Abstract: Coding agents based on large language models (LLMs) can work for hours, but a session ends or is summarized when its context window is full, and every later request processes the text in the window again. This paper presents Session Master Kit, an open-source coordination kit that keeps an autonomous loop of such agents running across many sessions. One long-lived master session plans and reviews, worker agents from several providers implement the changes, and one human decides. First, decisions persist: tasks, questions, and answers live in an append-only ledger, and a hook can hold compaction back while the master's handover note is out of date. Second, token use is managed through contex…
  - Comment: GitHub: https://github.com/lsliwko/session-master-kit
- [ ] **[Learning Efficient Linguistic Protocols for Agent Communication](https://arxiv.org/abs/2612.39676v1)**
  <!-- aidb:id=arxiv:2612.39676v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zheng Wei Lim, Ivan Titov
  - Categories: cs.CL, cs.MA
  - Abstract: Large language model (LLM) agents often exchange verbose and redundant messages, incurring substantial computational overhead. Yet shorter messages can impose greater reasoning demands on their recipients, and messages of equal length can incur different decoding costs. We propose Efficient Linguistic Protocols for Agent Communication (ELPAC), a lightweight framework that accounts for three dimensions of communication efficiency: sender output length, receiver processing effort, and architecture-specific decoding efficiency. Through curriculum-based reflective optimization, ELPAC learns human-readable communication protocols across multiple tasks without updating model parameters. Across fi…
- [ ] **[Networks of Causal Abstractions: A Sheaf-theoretic Framework](https://arxiv.org/abs/2509.25236v4)**
  <!-- aidb:id=arxiv:2509.25236v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-09-25
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Gabriele D'Acunto, Paolo Di Lorenzo, Sergio Barbarossa
  - Categories: cs.AI, cs.LG, eess.SP
  - Abstract: We consider multiple agents related over a network, each having a local and perspective-dependent mixture causal model (MCM) of a phenomenon of interest. Local models are heterogeneous in resolution and causal variables, reflecting the limited access of the agents to the environment. Each MCM induces a convex set of observational, interventional, and counterfactual distributions, the agent's causal knowledge (CK). We introduce the causal abstraction network (CAN), a sheaf-theoretic framework whose stalks carry the agents' CK and whose maps are constructive linear causal abstractions and embeddings relating agents across resolutions. A signal on a CAN is thus a collection of probability dist…
  - Comment: Major changes w.r.t. v3: Consistency now includes a global flatness condition; the Gaussian-mixture assumption is removed (finite energy only); convergence of the full distribution-valued dynamics is proved in the 2-Wasserstein metric with an explicit limit; results extend to general isometric (Sti…
- [ ] **[WSDM Cup: Writing Agents for Community Notes](https://arxiv.org/abs/2612.39668v1)**
  <!-- aidb:id=arxiv:2612.39668v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Brad Miller, Nikil Selvam, Jay Baxter, Jiansong Chao, Soham De, Sophie Hilgard, Haiwen Li, Michiel Bakker, Keith Coleman, Sanmi Koyejo, Ellen Vitercik
  - Categories: cs.SI, cs.AI
  - Abstract: Community Notes is a crowd-sourced fact-checking system that allows contributors to annotate misleading information without relying on centralized editorial control. Following launch on X, platforms including Facebook, Instagram, TikTok and YouTube have adopted similar approaches, sometimes displacing professional fact-checkers. Contributors rate proposed notes, often containing one or two sentences with supporting links. An open-source algorithm identifies notes rated Helpful from different perspectives, which show broadly on X alongside the associated post. Community Notes allows proposed notes from humans and AI via a public API. AI note writing has achieved scale and improved coverage:…
  - DOI: 10.1145/3862322.3874176
- [ ] **[Off-Path Experimentation and Equilibrium Selection](https://arxiv.org/abs/2612.39646v1)**
  <!-- aidb:id=arxiv:2612.39646v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Drew Fudenberg, Kevin He
  - Categories: econ.TH, cs.GT
  - Abstract: We study how steady-state learning in finite games selects among Nash equilibria as agents become patient and long-lived. Call a learning limit balanced if it can arise while the planning horizon remains at least a fixed positive fraction of expected lifetime. In perfect-information games where no one moves multiple times on any path, balanced learning selects the unique subgame-perfect outcome under a no-ties payoff condition. This conclusion can fail if the same player can act multiple times. In signaling games with independent prior beliefs, balanced learning limits are outcome-equivalent to experimentation-consistent equilibria for almost all payoffs. In these equilibria, every off-path…
- [ ] **[Flow Magnetic Mirror Descent for Continuous Zero-Sum Markov Games](https://arxiv.org/abs/2612.39634v1)**
  <!-- aidb:id=arxiv:2612.39634v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tyler Becker, Zachary Sunberg
  - Categories: cs.GT
  - Abstract: We propose flow magnetic mirror descent (Flow MMD), an approach for learning policies in continuous-space two-player zero-sum Markov games. In single-agent Markov decision processes, optimizing over the space of deterministic policies is sufficient, and policy stochasticity is merely a means for exploration. In games, multi-modal stochastic policies may be \emph{required} at equilibrium, and policy search restricted to deterministic or Gaussian policies often yields exploitable policies. The existing form of magnetic mirror descent is designed for games with \emph{discrete} action spaces, thereby making application to continuous-action games unclear. We employ normalizing flows to capture f…
- [ ] **[Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence](https://arxiv.org/abs/2612.39625v1)**
  <!-- aidb:id=arxiv:2612.39625v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Venus Team, Weizhi Chen, Sunhao Dai, Yong Deng, Jigang Ding, Changlong Gao, Xuanang Gao, Zhangxuan Gu, Yuan Guo, Weitong Huang, Jianrong Jiang, Runze Li, Changle Qu, Shuheng Shen, Xinyan Shi, Minghao Tang, Qiao Tong, Guoqing Wang, Wei Wang, Xiaofeng Wu, Hexiong Yang, Changshuo Zhang, Yunzhu Zhang,…
  - Categories: cs.AI, cs.CL
  - Abstract: As LLM-based agents take on long-horizon tasks in real-world environments, advancing the capability-safety frontier at compact model scales remains challenging. Stronger competence does not ensure safe execution, while safety alignment often incurs a safety tax of over-refusal and capability regressions. We introduce Agent-Venus, a family of intrinsically safe Mixture-of-Experts agents (Agent-Venus-125BA6B and Agent-Venus-35BA3B) spanning diverse agentic domains alongside corresponding execution and content safety. For capability construction, a tri-engine recursive self-improvement loop uses recurring failures and costly successes to co-evolve verifiable environments, execution harnesses,…
  - Comment: Technical Report; Project Page: https://www.inclusion-ai.org/Agent-Venus/
- [ ] **[What Language Model Agents Can Infer from the Weights of DNA and Protein Models](https://arxiv.org/abs/2612.39780v1)**
  <!-- aidb:id=arxiv:2612.39780v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Charalampos Koilakos, Alexandros Tzanakakis, Ilias Georgakopoulos-Soares
  - Categories: cs.AI, q-bio.QM
  - Abstract: Recent work reports that language-model agents can infer properties of neural networks directly from their weights. For biological sequence models, we are often interested in what a model learned from its training data, including which organisms contributed sequences, which task it learned and which motifs it recognises. We tested five large language models (LLMs), two frontier and three open-weight, in a Python sandbox that prohibited forward passes and Internet access. We scrambled each target's weights without changing its function and varied the information available to the agent. From weights alone, Opus 5.5 correctly ordered checkpoints in all 54 attempts and identified the type of ed…
  - Comment: 26 pages, 7 figures
- [ ] **[Adaptive Memory Index Evolution for Agents](https://arxiv.org/abs/2610.34977v2)**
  <!-- aidb:id=arxiv:2610.34977v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-26
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuntong Hu, Tongli Su, Yuanfu Sun, Shuo Ma, Qiaoyu Tan, Liang Zhao
  - Categories: cs.LG
  - Abstract: Long-horizon agents accumulate experience, yet competition among stored memories can make useful evidence difficult to retrieve. We formulate Memory Index Evolution, the problem of adapting future access to retained experience from retrieval history. Our method, Adaptive Memory Index Evolution (AMIE), learns which retrieved memories interfere with the current query and accumulates selective suppression actions into bounded per-memory weights. The resulting state changes future rankings while preserving stored content and host parameters. Across five retrieval systems and three benchmarks, trained AMIE improves downstream F1 or accuracy in all 15 comparisons by 0.70-3.37 percentage points (u…
  - Comment: 26 pages, 24 figures
- [ ] **[Video Editing is a Coding Problem: Editing Videos via 3D Scene Programs](https://arxiv.org/abs/2612.39604v1)**
  <!-- aidb:id=arxiv:2612.39604v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zhengxuan Wei, Hanzhuo Huang, Xinghui Li, Xu Guo, Xunzhi Xiang, Zixuan Duan, Yucheng Wang, Qi Fan
  - Categories: cs.CV
  - Abstract: Instruction-guided video editing requires modifying target content while preserving unrelated structure and motion across time. Existing methods edit directly in pixel or latent space, packing 3D geometry, physical dynamics, and multi-step planning implicitly into neural weights. As a result, they struggle under viewpoint changes, physics-grounded edits, and multi-instruction edits, and leave errors hard to inspect or fix. In contrast, our core idea is to shift video editing from pixels to executable 3D scene code. Because code is structured, exact to compute, and the native language of modern LLM coding agents, this interface unlocks long-horizon planning, geometric computation, and physic…
  - Comment: Project page: https://nagara214.github.io/video-editing-as-coding/
- [ ] **[Strongly Lensed Images in Galaxy Clusters from Euclid DR1: A Gold Sample for High-Precision Lens Modelling](https://arxiv.org/abs/2612.39596v1)**
  <!-- aidb:id=arxiv:2612.39596v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xianghao Ma, Ran Li, Xiaoyue Cao, Yicheng Lai, Dingfeng Huang, Zheng Fang, Xu Huang, Rui Li, Yunlong Yin
  - Categories: astro-ph.CO
  - Abstract: We present a catalogue of 1,051 strong gravitational lens candidates identified in a search of 33,101 galaxy cluster fields in Euclid Data Release 1 (DR1), forming a gold sample for strong-lensing modelling. Based on the lensing morphology and the mass scale of the dominant deflector, we classify 451 candidates as galaxy-scale (Ga) lenses in cluster environments; the remaining 600 comprise 429 compact cluster-scale (cCL) and 171 extended cluster-scale (eCL) lenses. Of the full sample, 586 candidates (55.8%) are potentially new discoveries in Euclid imaging. To build the sample, we used general-purpose multimodal large language models (MLLMs) to search the fields of previously catalogued opt…
  - Comment: 12 pages, 8 figures, 2 tables, 3 appendices. Catalogue available at https://github.com/xianghao-ma/Euclid-DR1-Cluster-Strong-Lenses-Data
- [ ] **[Asynchronous RL Done Right: Balance the Nodes Before Bounding Staleness](https://arxiv.org/abs/2612.39594v1)**
  <!-- aidb:id=arxiv:2612.39594v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kazuki Fujii, Hayate Iso, Yueying Li, Pavani Majety, Pantea Zardoshti, Zichao Yue, Shreya Gupta, Rahul Raman, Akash Mehra, Parth Mannan, Terry Kong, Jon Barker, Vitaly Kurin, Jorge Albericio Latorre, Preyesh Dalmia, Jonathan Raiman, Saurabh Mishra, Ashwath Aithal, Mohammad Shoeybi, Bita Darvish Rou…
  - Categories: cs.LG, cs.DC
  - Abstract: Disaggregated asynchronous RL (Async RL) assigns training and rollout to dedicated GPU nodes to reduce GPU idle time in LLM post-training. How stale data affects stability remains unclear. Prior work focuses on upper bounds such as maximum weight staleness ($W_{\max}$), but staleness depends on how the train:rollout node ratio balances trainer consumption and rollout generation. We formalize how the node ratio shifts execution between train-bound and rollout-bound regimes and determines step time and staleness via a steady-state queueing relation, validating this analysis across 59 reasoning RL runs (Qwen3-4B, Qwen3-30B-A3B) and multi-turn agentic RL. Once rollout regeneration no longer lim…
  - Comment: 38 pages. Kazuki Fujii and Hayate Iso contributed equally to this work
- [ ] **[How Much Can Stealthy Insiders Degrade a Team of LLM Agents?](https://arxiv.org/abs/2612.20397v2)**
  <!-- aidb:id=arxiv:2612.20397v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-13
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Harishankar Manoharan, Fabio Pasqualetti
  - Categories: cs.MA, cs.CR, eess.SY
  - Abstract: Teams of LLM agents solve tasks by exchanging messages, often without a central coordinating authority. Compromised or misaligned agents can therefore degrade the outcome of a team through the messages that they send. We study how much such agents, called insiders, can degrade the outcome while remaining stealthy for a monitor. We measure stealth by the divergence between the runs of the team with and without insiders. We prove that, for a small divergence, the largest degradation is approximately the square root of twice the product of the divergence and the influence of the insiders, which measures how much the outcome varies with the messages that honest agents send in the positions of t…
  - Comment: 9 pages, 5 figures. The appendix with the proofs and the details of the experiments will be added in a later version
- [ ] **[EndoRSI: Physical-Evidence-Driven Recursive Improvement of Endoscopic Robot Policies](https://arxiv.org/abs/2610.13376v2)**
  <!-- aidb:id=arxiv:2610.13376v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-09
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chi Kit Ng, Yidong Zhang, Tianchun Wu, Siu Hing Lui, Hanlin Zhao, Jinsong Lin, Huxin Gao, Hongliang Ren
  - Categories: cs.RO
  - Abstract: Artificial intelligence is beginning to automate scientific discovery, yet physical robot-policy research still relies on scientists and engineers to interpret experimental failures and decide how controllers should be revised. We present EndoForge, a coding-agent framework that incorporates authorised robot experiments into iterative policy development while execution remains isolated within a safety-constrained runtime. In motorised endoscopy, validation evidence first caused the agent to reject an initial action representation, while subsequent physical experiments falsified an offline-supported insertion strategy by revealing hazardous closed-loop behaviour absent from the source data.…
- [ ] **[Vibe-It: Tracking AI Code Contributions and Developer Decisions across Revisions](https://arxiv.org/abs/2612.39567v1)**
  <!-- aidb:id=arxiv:2612.39567v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Nam Huynh, Samiul Mushfik, Egawati Panjei, Sanjana Mudduluru, Jie Cao, Sean Mackay, Sridhar Radhakrishnan, Ze Shi Li
  - Categories: cs.SE, cs.HC
  - Abstract: Developers and artificial intelligence (AI) coding agents can edit the same code several times before a commit. Edits made between commits may never enter Git's history, and the prompts and decisions behind them can be lost. We present Vibe-It, a Visual Studio Code extension that keeps this history. Vibe-It automatically attributes an edit to an AI agent only when replaying a recorded agent operation reproduces the edit exactly. It then tracks the attributed text through later edits. A partly attributed line is labeled a possible human--AI mix, and its unattributed text is not credited to anyone. When later edits replace attributed text, a separate journal keeps the matched operation. Devel…
  - Comment: Technical report, 5 figures, 1 table. Describes the design and implementation of Vibe-It version 0.9.5
- [ ] **[NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents](https://arxiv.org/abs/2612.39541v1)**
  <!-- aidb:id=arxiv:2612.39541v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: NextDuplex Team, Zheqian Chen, Jiaqiang Hong, Zhicheng Huang, Xinghua Jiang, Yuanyang Jin, Dongsen Liu, Qing Sun, Sitao Tan, Chenye Wang, Zetian Wang, Xi Wu, Luyao Yin, Yue Yuan, Zheyu Zhang, Wangda Zhu
  - Categories: cs.SD, cs.AI
  - Abstract: Telephone customer-service agents operate over narrowband channels with background bystander speech, mid-utterance pauses, overlapping turns, and strict real-time latency budgets. Isolated module tests miss real-time cross-module interactions, while adaptive multi-turn simulations diverge once two agents respond differently, preventing matched turn-level comparisons. We present NextDuplex, a three-tier benchmark for Chinese contact-center voice agents. Tier P1 benchmarks nine standalone tasks spanning target-speaker voice activity detection (VAD), automatic speech recognition (ASR), causal stereo turn control, audio and reference-text knowledge-base (KB) retrieval, text-based tool calling,…
  - Comment: 15 pages, 6 figures, 10 tables. Code: https://github.com/zhivita/NextDuplex ; Dataset: https://huggingface.co/datasets/ZhiVita/NextDuplex
- [ ] **[From Observed Trade-Offs to Learned Behavior in Autonomous Driving](https://arxiv.org/abs/2612.39539v1)**
  <!-- aidb:id=arxiv:2612.39539v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Mohammad Elayan, Yongju Kim, Soyoung Ahn, Wissam Kontar
  - Categories: cs.ET, cs.AI, cs.LG
  - Abstract: Autonomous vehicles (AVs) in mixed traffic face a fundamental tension: risk, flow, and smoothness compete at every timestep, and the right balance depends on context. Most control approaches collapse this tension into a single scalar objective shaped by engineering judgment. This paper takes a different path. We extract behavioral trade-offs from naturalistic AV trajectory data, formalize them as an empirical Pareto surface, and let a reinforcement learning agent discover how to navigate them. Six metrics spanning three behavioral alignment dimensions are reformulated for real-time computation from kinematic observables alone. A reinforcement learning agent then learns to modulate car-follo…
  - Comment: Submitted for review to Transportation Research Part C: Emerging Technologies
- [ ] **[TIMA: Test-Time Internalization for Agentic Memory](https://arxiv.org/abs/2611.35707v2)**
  <!-- aidb:id=arxiv:2611.35707v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-26
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xiaohang Sui, Yongjian Fu, Yizhe Zhao, Sheng Yue, Ju Ren
  - Categories: cs.AI
  - Abstract: Agentic memory is critical for accumulating and reusing experience in LLM agents across long interaction horizons and related tasks. While latent-memory approaches offer a compact representation of such experience without incurring additional context overhead, existing methods are designed to encode transient in-context states or rely on pre-trained modules that remain fixed at test time to inject experiential representations. Consequently, an effective mechanism for continually refining reusable latent memory from execution experience is still missing in current agents.To this end, we propose TIMA, a framework for test-time internalization that enables agents to acquire and update latent m…
- [ ] **[Provably Unforgettable RL: Formal Guarantees for Mitigating Catastrophic Forgetting in Continual Reinforcement Learning](https://arxiv.org/abs/2612.39528v1)**
  <!-- aidb:id=arxiv:2612.39528v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Maksim Anisimov, Matthew Wicker, Francesco Belardinelli
  - Categories: cs.LG, cs.AI
  - Abstract: In continual reinforcement learning (CRL), it is often important to reduce the risk of losing the agent's previously acquired skills, commonly known as catastrophic forgetting. Most existing methods attempt to solve this problem with heuristics based on regularisation, replay or policy architecture. Instead, we propose a method which provides formal guarantees for catastrophic forgetting mitigation when training one shared policy without access to old-task data. We introduce Provably Unforgettable Reinforcement Learning (PURL), the first, to our knowledge, CRL approach that certifies the retained performance of RL policies while adapting to new tasks. Our method bridges together policy cert…
- [ ] **[Modelling Trust through Interaction: Value-Based Reasoning for Trust Evaluation](https://arxiv.org/abs/2612.39527v1)**
  <!-- aidb:id=arxiv:2612.39527v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Filip Cano, Tomasz Zurek, Thomas A. Henzinger
  - Categories: cs.AI
  - Abstract: Trust in multi-agent systems is often represented as a single reputation score, obscuring its task-dependent, relational, and belief-based nature. This paper introduces a formal framework for modelling trust through repeated interactions under partial observability. The framework distinguishes trust, understood as a trustor's evolving belief, from trustworthiness, represented through three latent dimensions: competence, benevolence, and integrity. The interaction process is formulated as a partially observable stochastic game, with Bayesian filtering used to update agents' beliefs after each observation. An illustrative delegation scenario demonstrates how observed refusal changes beliefs a…
  - Comment: Extended version of the paper accepted to appear in AAMAS 2027 Findings
- [ ] **[FARM: Cost-Effective Compiler Bug Detection via Agentic Reasoning and CPU Co-Allocation](https://arxiv.org/abs/2612.37731v2)**
  <!-- aidb:id=arxiv:2612.37731v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhiyang Chen, Fan Long, Zhendong Su
  - Categories: cs.PL, cs.AI, cs.CR, cs.SE
  - Abstract: LLM coding agents can assist in compiler wrong-code testing, where a deterministic C program without undefined behavior prints different outputs at -O0 and -O3. Yet naive CPU offloading exposes a sharp throughput paradox: it cuts token cost substantially and raises candidate volume 3.6x, yet finds fewer distinct valid bugs than standalone Claude Code because validity collapses from 68% to 22%. We show that this paradox arises because expensive LLMs author new generators dynamically while CPU execution remains an essential check whose feedback is sparse, delayed, and noisy with undefined behavior. We formulate this two-level orchestration problem and present FARM, a decoupled compiler-testin…
- [ ] **[Structural Reinforcement Learning for Heterogeneous Agent Macroeconomics](https://arxiv.org/abs/2512.18892v2)**
  <!-- aidb:id=arxiv:2512.18892v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-12-21
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yucheng Yang, Chiyuan Wang, Andreas Schaab, Benjamin Moll
  - Categories: econ.TH, cs.AI, cs.LG
  - Abstract: We present a new approach to formulating and solving heterogeneous agent models with aggregate risk. We replace the cross-sectional distribution with low-dimensional prices as state variables and compute agents' expectations over equilibrium prices directly from simulated paths. To do so, we introduce a structural reinforcement learning (SRL) method which treats prices via simulation while exploiting structural knowledge of agents' individual dynamics. Our SRL method yields a general and highly efficient global solution method for heterogeneous agent models that sidesteps the Master equation and handles models traditional methods struggle with. We illustrate the approach with five applicati…
- [ ] **[Sparse optimal control of non-local continuity equations in the Wasserstein space](https://arxiv.org/abs/2603.00373v2)**
  <!-- aidb:id=arxiv:2603.00373v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-27
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Enrico Sartor, Florian Dörfler, Nicolas Lanzetti
  - Categories: math.OC
  - Abstract: We study sparse optimal control of a non-local continuity equation, where the goal is to steer a distribution via finitely many controlled agents or actuators. This model arises naturally in mean-field multi-agent systems and takes the form of a coupled PDE-ODE system where the PDE describes the evolution of the distribution and the ODE captures the dynamics of the controlled agents. A natural objective is to steer the distribution toward a prescribed target by means of an optimal-transport-based terminal cost, such as the squared Wasserstein distance. These costs are problematic for finite-agent formulations due to non-smoothness at empirical measures and they fall outside common expected-…
- [ ] **[Mitigating Identity Essentialism in LLM Agents with Longitudinal Life Trajectories](https://arxiv.org/abs/2608.19621v4)**
  <!-- aidb:id=arxiv:2608.19621v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-20
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hexi Wang, Yujia Zhou, Bangde Du, Weihang Su, Xinyuan Cao, Qingyi Pan, Yueyue Wu, Qingyao Ai, Min Zhang, Yiqun Liu
  - Categories: cs.CL
  - Abstract: Large language models (LLMs) offer a scalable approach to social simulation, but their credibility depends on how agents are constructed. Existing methods can partially reproduce population-level patterns, yet often fail to capture human-like diversity. Our analysis shows that static-profile agents exhibit stronger demographic separation and within-group compression than humans, a pattern consistent with identity essentialism: demographic labels can encourage models to treat group-average tendencies as individual traits, homogenizing responses within groups. We argue that this limitation arises from two related factors: sparse, static agent representations and the limited ability of prompt-…
  - Comment: Accepted at AAAI 2027 (Oral). 20 pages, 7 figures
- [ ] **[S1bylSense: Recursive Verifier Improvement with System 1 as Compute Investor](https://arxiv.org/abs/2612.39510v1)**
  <!-- aidb:id=arxiv:2612.39510v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yifei Xu, Rakshanda Agarwal, Leonardo de Oliveira Nunes, Emre Kıcıman, Ranveer Chandra, Tusher Chakraborty
  - Categories: cs.AI, cs.CL, cs.LG
  - Abstract: Verifiers are essential for scaling autonomous agents through reinforcement learning, test-time scaling, data synthesis, and evaluation, yet manually authoring them across open-ended environments does not scale. Generating verifiers without ground truth poses two coupled challenges: grounding proposed verifiers for soundness and expanding coverage to catch hidden failure modes. We formulate verifier grounding as a compute-investment problem and show theoretically that probability calibration and resolution, rather than standalone decision accuracy, govern expected investment return. This motivates deploying a single-pass System 1 (S1) decision model not as a substitute for a System 2 (S2) r…
- [ ] **[The Goodhart mirage: how frontier benchmarks distort rankings and inflate optimization gains](https://arxiv.org/abs/2612.39507v1)**
  <!-- aidb:id=arxiv:2612.39507v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Fidian Team, Ahmad Beirami, Mert Cemri, Hubert Chen, I-Ju Lin, Ali Parandeh, Reza Pourabolghasem, Mike Watts
  - Categories: cs.AI, cs.LG, stat.ME
  - Abstract: Frontier agent leaderboards and optimization pipelines assume that official benchmark verifiers accurately measure task success. We test this assumption across 20 frontier agent benchmarks and 17 frontier models over ~50,000 rollouts, introducing a reference Oracle (agentic verification with human-in-the-loop expert review, ~94% accuracy) to audit official grades. Official grading rejects 31% of valid solutions (69% Recall) while 20% of accepted solutions are invalid (80% Precision), and only 5 of 20 benchmarks meet our thresholds for Precision (80%), Recall (80%), and pairwise rank fidelity (0.50). Our central finding is that ranking and optimization fail under different verifier errors. I…
  - Comment: 73 pages, 20 figures, 39 tables
- [ ] **[Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments](https://arxiv.org/abs/2612.06559v5)**
  <!-- aidb:id=arxiv:2612.06559v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuan Gao, Junnan Li, Yongzhe Kindred Yi, TianMing Sha, Yanchuan Tang, Anhao Li, Ziqi Liu, Zhaoting Sun, Zeren Yang, Zhan Cheng
  - Categories: cs.LG
  - Abstract: Open-source infrastructure for model serving (vLLM, SGLang) and distributed reinforcement learning (verl, OpenRLHF, AReaL, slime) has matured rapidly, yet the layer that executes interactive agent environments at scale - scheduling trials across heterogeneous compute and sandboxes, separating infrastructure faults from model failures, versioning tasks, preventing credential leaks, and converting raw trajectories into queryable training data - remains ad hoc. We present Nacra, a lightweight, open-source (Apache 2.0) control plane that decouples large-scale agent evaluation and RL rollout generation from GPU inference and training. A single deterministic control-plane service backed by an app…
- [ ] **[When Does a Memory Descendant Need Repair? Structural Lineage vs. Stale State in Persistent Agent Memory](https://arxiv.org/abs/2611.35443v2)**
  <!-- aidb:id=arxiv:2611.35443v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-26
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Joongwon Chae, Lihui Luo, Wenjie Li, Yang Liu, Zichen Liang, Peter E. Lobie, Peiwu Qin
  - Categories: cs.AI
  - Abstract: Persistent LLM agents reuse intermediate conclusions stored across interactions. When a source fact is corrected, these conclusions may remain active and mislead later answers. Dependency-guided repair traces the source's structural descendants, but does reliable repair require recording the full lineage? We distinguish historical dependency, update sensitivity, and stored-state error, then compare provenance graphs under a fixed repair operator in controlled memory lifecycles and public multi-hop tasks. In the controlled testbed, LLM material-support provenance reaches 95-100% of stale state despite covering only about half of structural descendants at greater depth. Matched-random graphs…
- [ ] **[Algorithmic Unverifiability of Safety for Fixed and Recursively Self-Improving Systems](https://arxiv.org/abs/2606.28639v5)**
  <!-- aidb:id=arxiv:2606.28639v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-26
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jose Pascual Gumbau Mezquita
  - Categories: cs.LO, cs.AI, cs.CC, cs.CL
  - Abstract: Existing impossibility results for AI verification concern a fixed system. Self-modifying systems (agents that rewrite their own code, recursive self-improvement loops) raise a different question: whether a safety property that holds now can be certified in advance to keep holding after the system rewrites itself. We formalise one step of self-modification as a total computable transformation $Φ$ of code and preservation as the property "safe now and safe after the step". If $Φ$ depends only on behaviour, preservation is Rice's theorem one level up. If it reads the code, Rice's theorem need not apply: under uniform disruption, available for every non-trivial property, preservation is not a…
  - Comment: 31 pages. v5: self-contained; the results previously cited from the companion paper are now stated and proved here, and related work is updated. Technical record. Companion paper: arXiv:2609.11326
- [ ] **[Arguing with a Peer or an AI? Designing an LLM-driven Argumentation Agent to Foster Critical Thinking](https://arxiv.org/abs/2612.39477v1)**
  <!-- aidb:id=arxiv:2612.39477v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Chenyang Wang, Filippo Forte, Léane Wettstein, Steven P. Dow, Pierre Dillenbourg, Thiemo Wambsganss
  - Categories: cs.HC, cs.AI
  - Abstract: Enabling students to argue a position can foster higher-order thinking skills such as critical thinking. However, educators often struggle to scale argumentation exercises, especially in large classes, due to limited class time, difficulties in matching suitable peers, and students' reluctance to genuinely disagree. We present ArgueSpark, an LLM-powered agent designed to support peer-argumentation exercises. ArgueSpark engages students in structured argumentative dialogue by presenting opposing viewpoints, prompting counterarguments, and promoting reflection. Following a three-stage iterative user-centred design process, we conducted a controlled study comparing ArgueSpark groups with peer-…
- [ ] **[Glassmaker: Reconstructing Complex Transparent Objects From Images](https://arxiv.org/abs/2612.39476v1)**
  <!-- aidb:id=arxiv:2612.39476v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yue Yin, Dylan Campbell
  - Categories: cs.CV, cs.GR, cs.RO
  - Abstract: Reconstructing transparent objects from posed images is challenging because refraction violates straight-line multi-view consistency. Even everyday objects, like a glass of white wine, can be complex, due to strong refraction, multiple transparent materials, and tinting. Here, internal interfaces are difficult to infer from appearance alone, and refracted rays are highly sensitive to small changes in geometry, making local optimization highly dependent on initialization and prone to converge to poor local minima. To address these challenges, we introduce Glassmaker, an agentic reconstruction method that fits transparent objects using a coarse-to-fine approach. First, silhouette-based recons…
  - Comment: Project page: https://yueyin27.github.io/glassmaker-page/
- [ ] **[RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents](https://arxiv.org/abs/2612.37516v2)**
  <!-- aidb:id=arxiv:2612.37516v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xingwu Zhang, Jingyi Zhang, Yuxi Wei, Fan Feng, Duanyang Du, Changxu Wei, Zhiyu Zheng, Dongzhou Cheng, Xiaojuan Qi, Jiangning Zhang, Jiaxing Huang
  - Categories: cs.RO, cs.CV
  - Abstract: Robot-Use Agents (RUAs) pair a foundation model with a software harness of code, skills, and memory, enabling iterative self-improvement through physical trial and error. Existing robotics benchmarks mainly compare models under one fixed harness or examine self-improvement within a single system, leaving open how competing harnesses transfer beyond their practice environments. We introduce RUA-Arena, a harness-centric benchmark for embodied recursive self-improvement that compares seven harnesses on three base models across four robots and eight indoor scenes, totaling 4,410 evaluation episodes drawn from 539 verified instances. Under a Practice $\rightarrow$ Freeze $\rightarrow$ Transfer p…
  - Comment: Project page and leaderboard: https://xwzhang221.github.io/RUA-Arena/ Github Code: https://github.com/xwzhang221/RUA-Arena
- [ ] **[Semantically aligned fault diagnosis from PFMEA to sensor observations](https://arxiv.org/abs/2612.40341v1)**
  <!-- aidb:id=arxiv:2612.40341v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Lukas Bahr, Jakob Wagner, Rüdiger Daub
  - Categories: cs.AI, cs.CE
  - Abstract: Process failure mode and effects analysis (PFMEA) is a central quality management artifact in manufacturing, yet its failure descriptions are typically decoupled from sensor observations. We address this gap by proposing SAFD, a semantically aligned fault-diagnosis method that maps PFMEA failure records to sensor data clusters using a large language model-based agent. SAFD has four steps: (1) hypothesis generation from PFMEA, (2) feature extraction, (3) unsupervised clustering, and (4) hypothesis-cluster matching. The resulting alignment yields three diagnostic states: matched, ghost, and silent. We validate SAFD on a public bearing-fault benchmark and a live industrial laser-welding proces…
- [ ] **[FPDou: Mastering DouDizhu with Fictitious Play](https://arxiv.org/abs/2612.39450v1)**
  <!-- aidb:id=arxiv:2612.39450v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hongming Zhang, Fengshuo Bai, Sijia Cui, Jun Jin, Bo Xu, Martin Müller, Chao Gao
  - Categories: cs.AI
  - Abstract: DouDizhu is a challenging three-player imperfect-information game involving competition and cooperation. While existing reinforcement learning (RL) methods have achieved strong performance, they typically rely on heuristic designs that overlook the non-stationary nature of three-player simultaneous learning, which fundamentally hinders best-response convergence. To address this, we introduce FPDou, a principled self-play algorithm that draws inspiration from Generalized Weakened Fictitious Play (GWFP) and adapts it for practical deep reinforcement learning. First, to align with the two-player zero-sum assumption of standard fictitious play, we treat the two Peasants as a unified player duri…
  - Comment: 32 pages, 17 figures, 11 tables
- [ ] **[When Reviewers Are Rivals: Modelling Collusion and Sabotage in Large-Scale Peer Review](https://arxiv.org/abs/2611.19054v5)**
  <!-- aidb:id=arxiv:2611.19054v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-14
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuchen Li, Xintong Li, Zongqi Fan, Ken-Tye Yong, Nguyen H. Tran
  - Categories: cs.MA
  - Abstract: Reviewers who are also competing authors can improve their own acceptance chances by lowering rivals' scores (sabotage) or increase their allies' chances by inflating their scores (collusion). We investigate how reviewer assignment mechanisms shape these strategic behaviours through theoretical analysis, 19,990 numerical simulations, and experiments involving five language-model families. We show that larger reviewer pools dilute opportunities for collusion under random assignment, while preferential bidding can undermine this protection. We propose excluding reviewers from authors' regions and evaluate its effectiveness under both fixed and adaptive alliances. Across nine experiments with…
  - Comment: Revised abstract and expanded theoretical and empirical analysis. Extended experiments on adaptive alliances, cross-region connectivity, and policy reversals. Added reviewer expertise and workload analyses, matched-decision experiments with language-model agents, counterfactual replays, and robustn…
- [ ] **[Hyperbolic Budget Clinching](https://arxiv.org/abs/2612.39433v1)**
  <!-- aidb:id=arxiv:2612.39433v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Bach Q. Ha
  - Categories: cs.GT
  - Abstract: We consider prior-free welfare maximization in position auctions when agents share a common public budget $B > 0$. Against the envy-free optimal welfare benchmark $\mathrm{EFO}^W$, Devanur, Ha, and Hartline (2013) showed that the polyhedral clinching auction (Goel, Mirrokni, and Paes Leme, 2015) achieves a tight 2-approximation. We introduce Hyperbolic Budget Clinching, which averages the allocations and payments of polyhedral clinching over virtual budgets $αB$, weighted by a shifted hyperbolic density $f^*(α) = (α+ b)^{-1}$ of mean 1 on $[0, A]$ ($b = 1/(e-2)$, $A = 1 + b$). Each agent pays the deterministic averaged payment. Because $\mathbf{E}_{f^*}[α] = 1$, no payment ever exceeds $B$…
  - Comment: 8 pages
- [ ] **[C-NAV: Towards Self-Evolving Continual Object Navigation in Open World](https://arxiv.org/abs/2510.20685v5)**
  <!-- aidb:id=arxiv:2510.20685v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-10-23
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ming-Ming Yu, Fei Zhu, Wenzhuo Liu, Yirong Yang, Qunbo Wang, Wenjun Wu, Jing Liu
  - Categories: cs.RO
  - Abstract: Embodied agents are expected to perform object navigation in dynamic, open-world environments. However, existing approaches typically rely on static trajectories and a fixed set of object categories during training, overlooking the real-world requirement for continual adaptation to evolving scenarios. To facilitate related studies, we introduce the continual object navigation benchmark, which requires agents to acquire navigation skills for new object categories while avoiding catastrophic forgetting of previously learned knowledge. To tackle this challenge, we propose C-Nav, a continual visual navigation framework that integrates two key innovations: (1) A dual-path anti-forgetting mechani…
  - Comment: NeurIPS 2025. Corrected tables and figures, clarified experimental settings, and expanded ablation studies
- [ ] **[Spatial self-organization induced by two-stage contagion](https://arxiv.org/abs/2612.39420v1)**
  <!-- aidb:id=arxiv:2612.39420v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Francisco J. Muñoz, Juan Carlos Nuño
  - Categories: nlin.PS, physics.bio-ph, physics.soc-ph
  - Abstract: In many contagion processes a first contact leaves a host in a latent, or primed, state that changes its response to later contacts. Can this memory of previous contacts generate spatial self-organization in an otherwise homogeneous population of mobile agents? We study a minimal spatial model of contact-history-dependent activation, with local contacts and state-dependent mobility: a contact makes a naive host infectious with probability $p$ and latent otherwise, and latent hosts become infectious after a further contact or spontaneously. The parameter $p$ connects two-stage ($p=0$) and one-stage ($p=1$) contagion continuously. In the mean-field limit, with full immunity after recovery, we…
  - Comment: 43 pages (32 + 11 of Supplementary Material), 7 figures, 2 tables
- [ ] **[From Context to Skills: Can Language Models Learn from Context Skillfully?](https://arxiv.org/abs/2604.27660v5)**
  <!-- aidb:id=arxiv:2604.27660v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-30
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Shuzheng Si, Haozhe Zhao, Yu Lei, Qingyi Wang, Dingwei Chen, Zhitong Wang, Zhenhailong Wang, Kangyang Luo, Zheng Wang, Gang Chen, Fanchao Qi, Minjia Zhang, Maosong Sun
  - Categories: cs.AI
  - Abstract: Many real-world tasks require language models to reason over complex contexts that exceed their parametric knowledge, a capability termed context learning. A natural solution is inference-time skill augmentation: extracting rules and procedures from the context into natural-language skills. However, building such skills faces two obstacles: the prohibitive cost of manual annotation for long, technically dense contexts, and the lack of external feedback for automated construction. We propose Ctx2Skill, a self-evolving framework that autonomously discovers, refines, and selects context-specific skills without human supervision or external feedback. At its core, a multi-agent self-play loop co…
- [ ] **[E-LongRAG: Adaptive Post-Retrieval Filtering for Efficient Long-Context Retrieval-Augmented Generation](https://arxiv.org/abs/2612.39410v1)**
  <!-- aidb:id=arxiv:2612.39410v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Pranav Vinodh
  - Categories: cs.CL
  - Abstract: Retrieval-Augmented Generation (RAG) faces a trade-off between preserving multi-document context and controlling inference cost. Short-passage retrieval (100-300 tokens) fragments multi-hop evidence, while LongRAG (~4,000-token chunks) improves recall at the cost of long prompts, high pre-fill latency, and distractor noise. We present E-LongRAG, a post-retrieval filtering pipeline that separates coarse retrieval from prompt construction. It combines multi-passage pooled dense indexing with Okapi BM25 via Reciprocal Rank Fusion (RRF), splits retrieved chunks into paragraphs scored by a 22M-parameter MiniLM cross-encoder, and filters them using a query-adaptive threshold $τ(q) = \max(τ_{\min}…
  - Comment: 5 pages, 4 figures, 2 tables. Code and Colab evaluation notebooks available at https://github.com/Pranav-Vinodh/Efficient-LongRAG-E-LongRAG
- [ ] **[Playing to Par: Reinforcement Learning for Provably Optimal Quadrilateral Block Decompositions](https://arxiv.org/abs/2609.32146v2)**
  <!-- aidb:id=arxiv:2609.32146v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-26
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Arjun Narayanan, Per-Olof Persson
  - Categories: cs.LG
  - Abstract: A quadrilateral block decomposition of a planar domain is judged by whether it is complete, whether its elements are well shaped, and how many of its vertices are irregular. The last has a provable floor: the discrete Gauss-Bonnet identity enforces a lower bound on the total vertex irregularity of any all-quadrilateral mesh of a given domain purely based on its topology and corner angles. We train a reinforcement learning agent to build decompositions that reach this bound, which we call par. It acts directly on the mesh's half-edge data structure through local edits, with a policy network whose convolutions follow the mesh's own connectivity, so it applies unchanged to domains larger than…
- [ ] **[Trust Before Autonomy: Evaluating Earth Observation Agents for Crisis Response](https://arxiv.org/abs/2610.18789v2)**
  <!-- aidb:id=arxiv:2610.18789v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-13
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Georgios Angelidis, Aggelos Psiris, Spyridon Evangelatos, Thomas Lagkas, Panagiotis Sarigiannidis, Iraklis Varlamis, Georgios Th. Papadopoulos
  - Categories: cs.CV, cs.CY
  - Abstract: Agents built on large language and vision-language models are increasingly used to analyze Earth Observation data. They plan multi-step workflows, call remote-sensing tools and run code over satellite imagery. Their evaluation counts how many questions they answer, while crisis response asks whether an answer can be relied on and how much of a decision may be handed to the agent. This perspective study argues that autonomy for Earth Observation agents should be earned, not assumed, in proportion to demonstrated reliability, epistemic honesty and verifiability. The position rests on a systematic audit of published Earth Observation benchmark studies, identified by a logged search procedure.…
- [ ] **[Toward autonomous curation of large-scale thermoelectric plot data](https://arxiv.org/abs/2612.39387v1)**
  <!-- aidb:id=arxiv:2612.39387v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yifan Sun, Zhi Li, Heyang Chen, Yang Liu, Sunisth Kumar, Ken Kurosaki, Chris Wolverton
  - Categories: cond-mat.mtrl-sci, cs.CL, cs.CV
  - Abstract: Reliable machine learning and data-driven discovery of thermoelectric materials need large amounts of experimental data. In thermoelectrics, much of this data is locked in plots in papers, and digitizing them by hand is prone to error and cannot keep pace with the growing literature. Here we show for the first time, using 50 literature-style figures redrawn from real experimental data, that language models can extract thermoelectric plot data with high accuracy. Closed models are more accurate than open models when queried directly, but the gap largely disappears when the models are equipped with basic coding capabilities to read and measure the images. The best closed and open models accur…
  - Comment: 14 pages, 9 figures. Appendices will be added in a later version
- [ ] **[Coordinating Domain-Specialized LLM Agents for Multi-City Travel Planning](https://arxiv.org/abs/2612.39379v1)**
  <!-- aidb:id=arxiv:2612.39379v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yaoxin Wu, Yue Yu, Hexiang Li, Jie Gao, Yingqian Zhang, Zhiyuan Liu
  - Categories: cs.AI, cs.MA
  - Abstract: Multi-city travel planning is a tightly coupled, multi-scale decision problem requiring mobility, accommodation, and activity choices to remain jointly feasible under temporal, spatial, budget, and user-specific constraints. We propose a structured agentic framework that explicitly coordinates these interdependent decisions while separating semantic reasoning from deterministic execution. Domain-specialized LLM agents select from grounded candidates and encode their choices, alternatives, evidence, and unresolved dependencies as decision contracts. A Cross-Domain Coordinator first provides global planning guidance and then reconciles these contracts into a joint contract under explicit auth…
- [ ] **[A Multi-Agent Method for Detecting and Verifying Technical Flaws and Departures from Codal Intent in Building Codes](https://arxiv.org/abs/2612.40338v1)**
  <!-- aidb:id=arxiv:2612.40338v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: M. Z. Naser
  - Categories: cs.AI
  - Abstract: Building codes and standards express design requirements through clauses, tables, figures and equations that engineers are expected to apply as written. This expectation rests on each provision agreeing with the rest of the document, whereas in practice, conflicts between provisions range from typographical errors to technically wrong requirements that lead to unconservative designs. Although errata correct the conflicts users report, the actual share of conflicts that remain unreported has not been examined, leaving the number and severity of such conflicts in current standards unknown. To bridge this gap, we develop a multi-agent procedure in which artificial intelligence (AI) agents audi…
- [ ] **[Benchmarking Tool-Grounded Intent Classification of Multimodal Agents with Everyday Requests and Twin Tools](https://arxiv.org/abs/2612.39366v1)**
  <!-- aidb:id=arxiv:2612.39366v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jungmyung Wi, Jihyuk Byun, Geewook Kim
  - Categories: cs.AI
  - Abstract: Users rarely name the tool they need. They write "take the hat off my cat," not "run object removal." An agent in a real service must map such a request to an action over a long tool list: call the right tool, ask a question, say it cannot help, or answer directly, for instance from an attached image, video, or audio file. We call this tool-grounded intent classification. Real tool lists make it hard because they are long and contain twins, tools that differ in one property, such as object removal and background removal. Existing benchmarks often use short lists, state the operation explicitly, use synthetic distractors, or score only the tool call or the final outcome. We introduce TwInten…
- [ ] **[Measuring LLM Agent Defenses by Layer: Layer-Resolved Measurement and Envelope-LLM-Agent Tri-Layer Framework](https://arxiv.org/abs/2611.23844v4)**
  <!-- aidb:id=arxiv:2611.23844v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-18
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuelin Han
  - Categories: cs.CR
  - Abstract: Large language model (LLM) agents increasingly act on external content delivered through Agent-to-Agent (A2A) and Agent Communication Protocol (ACP) messages, Model Context Protocol (MCP) tools, persistent memory, and external data sources. These components also create channels for prompt injection, tool-description poisoning, and memory poisoning. Existing evaluations largely use attack success rate (ASR), which cannot separate non-execution, partial execution, agent-layer interception, and ultimate goal achievement. We introduce LRM (Layer-Resolved Measurement), a gateway-based red-team testbed method that captures raw context and classifies each run as not executed (A), partially execute…
- [ ] **[Resource bottlenecks shape when human and machine teams specialize](https://arxiv.org/abs/2503.15703v3)**
  <!-- aidb:id=arxiv:2503.15703v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-03-19
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Elizabeth Mieczkowski, Ruaridh Mon-Williams, Neil Bramley, Christopher G. Lucas, Natalia Vélez, Thomas L. Griffiths
  - Categories: cs.MA, cs.AI
  - Abstract: Collaboration enables people and machines to achieve goals beyond the reach of any individual, but it raises a basic question. How should teams divide their work? Specialization is often assumed to be beneficial, yet research in economics, organizational science, and evolutionary biology demonstrates its contingency on task structure. Here we formalize one under-examined aspect of that structure: bottlenecks that limit how much work can proceed in parallel. Drawing on distributed computing, we develop a concurrency index that predicts from a task's structure alone whether specialists or generalists should be more efficient. Functional specialization should pay off when shared resources or s…
- [ ] **[Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate](https://arxiv.org/abs/2612.39353v1)**
  <!-- aidb:id=arxiv:2612.39353v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Guanxu Chen, Qihao Lin, Jingyi Yang, Xiaoya Lu, Xuhao Hu, Bo Zhang, Xia Hu, Zhuan Shi, Jing Shao
  - Categories: cs.AI
  - Abstract: We present Multivac-RSI, a platform for general recursive self-improvement aimed at evolving arbitrary objects toward diverse objectives. Acting as a mediated bridge between improvement algorithms and experimental environments, the platform pairs a Unified Loop with a Unified Gate. The Unified Loop supports flexible composition and dynamic rewriting of evolutionary algorithms. Its self-similar recursive nesting further enables agents to iterate on their own improvement methods. The Unified Gate provides controlled access to heterogeneous devices and operating environments. This standardized boundary guarantees safe execution and reliable evaluation across diverse tasks. We validate \texttt{…
- [ ] **[BabelTox: A Multilingual Benchmark of Tool-Poisoning Defenses and Where They Fail](https://arxiv.org/abs/2612.39352v1)**
  <!-- aidb:id=arxiv:2612.39352v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Aravind S, Harsh Kasyap
  - Categories: cs.CR, cs.AI, cs.CL
  - Abstract: Large language model agents choose tools by reading publisher-written descriptions in any language; tool poisoning hides an instruction in one so that the agent harms its user. Because checks are normally built in English, a defense can first normalize the description: a language model, the normalizer, translates it, a checker reads the translation, and the agent receives the original. The checker and the agent, therefore, read different texts. A note appended to the description for the normalizer removes the instruction from the checker's text, not the agent's. On realistic payloads from two seeds, the instruction's key tokens are absent from 29 of 30 translations, compared to 0 of 30 with…
  - Comment: 31 pages, 13 figures, 26 tables. Artifact: https://github.com/ARAVIND281/babeltox
- [ ] **[FlashAdapter-KV: Post-Training Cross-Layer Latent Indexing for SSD-Based Sparse Attention Serving](https://arxiv.org/abs/2612.39343v1)**
  <!-- aidb:id=arxiv:2612.39343v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: YongShun Wang, Yong Ma
  - Categories: cs.LG, cs.AI
  - Abstract: Serving long-context agents and multi-thousand-step reasoning models requires offloading historical KV caches beyond GPU HBM, yet same-layer (d=0) sparse selectors leave physical NVMe SSD random-read latency fully exposed on the decode critical path. While continued pre-training systems hide SSD latency via a 1.5-layer post-attention (2-M) lookahead window and an 18 B/tok/layer single shared key head, we find that distilling such cross-head-collapsed keys onto a 100% frozen dense GQA backbone triggers a severe Minority Spike-Head Starvation Paradox: achieving 82.44% mean diffuse attention-mass recall while collapsing RULER-32K multi-needle retrieval to 46.0%. We propose FlashAdapter-KV, whi…
  - Comment: 17 pages, 6 figures
- [ ] **[StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models](https://arxiv.org/abs/2612.34336v2)**
  <!-- aidb:id=arxiv:2612.34336v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Wenhao Li, Changfeng Sun, Yuhao Wei, Liang Han, Yilong Yin, Liqiang Nie
  - Categories: cs.RO, cs.AI, cs.CV
  - Abstract: Recent advances in Vision-Language-Action (VLA) models have enabled robotic agents to integrate multimodal understanding with precise action execution. However, existing 3D VLA models rarely preserve metric geometry throughout policy inference. Point clouds serve mainly to render multi-view images, after which reasoning proceeds over RGB tokens, leaving a geometry bottleneck between 3D perception and action prediction. We propose StateVLA, a geometry-grounded VLA model that bridges this gap with a persistent 3D state interface. From calibrated multi-view RGB-D observations, StateVLA lifts vision-language features onto a fused point cloud and enriches them with hierarchical geometric structu…
  - Comment: Accepted to AAAI 2027. 9 pages, 3 figures, 4 tables. Code: https://github.com/peacelwh/StateVLA
- [ ] **[All two-loop six-point massless integrals](https://arxiv.org/abs/2612.39333v1)**
  <!-- aidb:id=arxiv:2612.39333v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuanche Liu, Antonela Matijašić, Zihua Yang, Yu Wu, Yang Zhang
  - Categories: hep-ph, hep-th
  - Abstract: We compute all nonplanar two-loop six-point massless Feynman integrals, completing the set of master integrals required for full-color two-loop six-parton scattering amplitudes. Using the agent-assisted framework CANON, we construct pure integral bases and determine the corresponding alphabet and symbols. Together with the planar families, we obtain a complete basis of hexagon functions with just 57 seed orbits at weight four. We demonstrate numerical evaluation in the physical $2\to4$ scattering region using CHESS. Our results provide essential building blocks for full-color NNLO QCD predictions for four-jet production at hadron colliders.
  - Comment: 15 pages including Supplemental Material, 2 figures, 6 tables. Data link: https://github.com/Alice-Shimada/2l6pnp-release
- [ ] **[Transforming raw NMR spectra into precise molecular structures](https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures)**
  <!-- aidb:id=url:52cf3ca1129d8ab5cff8 -->
  - Feed: Google Research blog
  - Published: 2026-12-23
  - Topics: research
  - Categories: General Science, Health & Bioscience, Machine Intelligence
  - Abstract: General Science
- [ ] **[Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems](https://arxiv.org/abs/2612.39325v1)**
  <!-- aidb:id=arxiv:2612.39325v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kashyap Manjusha, Murali Emani
  - Categories: cs.AR, cs.AI, cs.DC
  - Abstract: AI-HPC systems increasingly integrate diverse accelerators, including GPUs, SRAM-based dataflow processors, wafer-scale engines, and RISC-V accelerators, connected through vendor-specific scale-up links and competing scale-out networks. However, when does such heterogeneity improve performance under an equal-power budget, and how sensitive are conclusions to modeling fidelity? We develop a constraint-aware analytical evaluator that captures vendor-specific connectivity restrictions, inter-partition transfer costs, resource sharing across serving phases, latency targets, and wafer-scale decoding performance calibrated against published measurements. Our results show modeling fidelity can fun…
- [ ] **[Agentic Symbolic Search: Explicit, Analyzable Approximate Solutions of Nonlinear PDEs](https://arxiv.org/abs/2606.20467v3)**
  <!-- aidb:id=arxiv:2606.20467v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-18
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zongmin Yu, Jun Zhai, Liu Yang
  - Categories: cs.LG, math.NA, physics.comp-ph
  - Abstract: Explicit approximate solutions of nonlinear partial differential equations (PDEs) expose the mechanisms governing the dynamics, whereas physics-informed neural networks (PINNs) reach high field accuracy without yielding analytical expressions. We present Agentic Symbolic Search (ASYS), which turns a simple starting ansatz into an accurate explicit approximation: coding agents iteratively revise both the formula and how its parameters are optimized, guided by the PDE residual. For a self-similar blow-up profile of the generalized Constantin-Lax-Majda (gCLM) equation, ASYS infers an equation-derived far-field decay term and conditions the resulting basis. Its strongest search reaches profile…
- [ ] **[ChemWorld: Programmable chemical worlds make autonomous discovery an experimental science](https://arxiv.org/abs/2608.10792v2)**
  <!-- aidb:id=arxiv:2608.10792v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-11
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jiangjie Qiu, Yijun Li, Yaotian Yang, Ruixuan Chen, Honghao Chen, Wentao Li, Xiaonan Wang
  - Categories: cs.AI, cs.LG
  - Abstract: Autonomous AI agents are beginning to direct laboratory research, yet final outcomes cannot show how they select experiments, interpret results or revise beliefs. Physical laboratories run one irreversible history, whereas static benchmarks compress inquiry into end-point scores. Here we present ChemWorld, a programmable physical-chemistry laboratory framework separating two levels of experimentation: agents investigate dynamic worlds through noisy operations, while scientists design worlds to study how agents do science. ChemWorld compiles costed laboratories from declared laws, designs paired worlds that agree on routine readings yet diverge under diagnostic interventions, and replays an…
  - Comment: 20 pages, 6 figures, 2 extended data tables. Substantially revised and retitled. Extends the ChemWorld platform with inverse design, matched-noise replay and 1,086 studies of autonomous inquiry. Expanded author team. Supplementary Information (19 pages) and data included as ancillary files
- [ ] **[CIRCA: Learning Scene-Grounded Motion Agents for Long-Horizon Human-Object-Scene Interaction](https://arxiv.org/abs/2612.14932v2)**
  <!-- aidb:id=arxiv:2612.14932v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-09
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zipeng Li, Yifan Wu, Huaijin Pi, Zhouyingcheng Liao, Taku Komura, Wenjia Wang
  - Categories: cs.CV
  - Abstract: Generating human motion for a high-level request such as "stay home and enjoy a relaxing weekend" requires a virtual human to choose and carry out activities in a 3D scene. The agent determines activities and interaction targets as execution progresses. A planner can determine what to do and where, but its motion model must interpret local 3D geometry and continue from self-generated states that drift from recorded training motion. We present CIRCA, a hierarchical system with closed-loop subtask planning and motion execution. A vision-language agent maintains a coarse activity plan and uses current observations and execution history to select the next subtask with spatial goals and routes.…
  - Comment: Project page: https://li-zp21.github.io/CIRCA/
- [ ] **[Act First, Reason Later: Accelerating On-Policy Distillation for Multi-Turn Agents via Reference-Conditioned Inverse Dynamics](https://arxiv.org/abs/2609.36608v2)**
  <!-- aidb:id=arxiv:2609.36608v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-29
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zubin Zheng, Jiahao Wu, Shaofeng Zhang, Zhirui Zhang, Yew-Soon Ong, Shengcai Liu
  - Categories: cs.LG, cs.CL
  - Abstract: On-policy distillation (OPD) trains multi-turn language agents with dense teacher supervision on student-generated responses. However, standard think-then-act rollouts require lengthy reasoning before each short action, delaying environment transitions and experience collection. Generating actions directly reduces this delay but can degrade rollout quality. To address this, we propose ActFirst-OPD, an act-first, reason-later training framework that decouples environment interaction from full-response generation. The student infers and executes actions through reference-conditioned inverse dynamics using its current interaction context and a reference next observation, and switches to autono…
  - Comment: Accepted to ICLR 2027
- [ ] **[Don't Just Flag Errors, Show Models a Way Forward - SteerGen: Steering LLM agents with data-temporal policies](https://arxiv.org/abs/2612.39241v1)**
  <!-- aidb:id=arxiv:2612.39241v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Debangshu Banerjee, Hrishi Sunder, Changming Xu, Gagandeep Singh
  - Categories: cs.LG, cs.AI, cs.PL
  - Abstract: Large language model (LLM) agents increasingly perform tasks such as resolving customer support requests and making bookings. These tasks require agents to follow domain-specific policies across multiple tool calls. Existing guardrails can miss the future consequences of proposed actions, and many offer little guidance after a rejection. This leaves the model with little context for correcting its mistake, often leading to task abandonment or repeated errors. We aim to steer the model away from these failures through corrective feedback. To this end, we design a declarative policy language, write-once temporal data logic (WO-TDL), for expressing rules about the order of actions and relation…
- [ ] **[CAMSPER: a governed agentic AI platform for data-intensive science](https://arxiv.org/abs/2612.39236v1)**
  <!-- aidb:id=arxiv:2612.39236v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: A. Molaeinezhad, M. Riello, N. A. Walton, R. Daniels, F. De Angeli, E. A. González-Solares, D. Bressan, G. D'Ago, L. Smith, T. Whitmarsh, P. Burgess
  - Categories: astro-ph.IM, cs.AI
  - Abstract: We present CAMSPER, the Cambridge Scientific Platform for Exploration and Research, a governed agentic AI platform for data-intensive scientific research. It serves both data-oriented scientists and the engineers who build and run the infrastructure of large projects and surveys, with tools for each. CAMSPER agents plan multi-step work, reason over a project's documents, code and data, run scientific tools and computing jobs, and support software development, using models on our own processors, in the Zenith LLM library provided by the Research Computing Services of the University of Cambridge and from commercial providers. Project knowledge is drawn from repositories, documents and team di…
  - Comment: 7 pages, 2 figures, 2 tables
- [ ] **[BioBot: An AI-Powered, Retrieval-Augmented Question-Answering System for Evidence-Grounded Biomedical Learning](https://arxiv.org/abs/2612.39217v1)**
  <!-- aidb:id=arxiv:2612.39217v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Withanage Bhagya Madushani Perera, Smitha Devidas Kumar
  - Categories: cs.AI
  - Abstract: The rapid growth and complexity of the biomedical literature create an educational challenge, as manually navigating extensive resources can be difficult and time-consuming. This highlights the need for tools that support efficient engagement with biomedical knowledge. This study presents BioBot, an AI-driven interactive companion for self-directed, evidence-based biomedical learning. BioBot combines GPT-4o mini with retrieval-augmented generation (RAG), BAAI/bge-small-en-v1.5 embeddings, FAISS indexing, maximal marginal relevance, and the structured BioASQ 13b dataset. It supports factoid, list, summary, and yes/no questions, aligning with factual recall, knowledge organisation, explanatio…
- [ ] **[Executed Feedback, Verified Fidelity, and Retained Lessons: Evaluating Agentic Translation of GEOS Dynamical-Core Routines from Fortran to JAX with ATOM-Translate](https://arxiv.org/abs/2612.33732v2)**
  <!-- aidb:id=arxiv:2612.33732v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-20
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jordan A. Caraballo-Vega, Mark L. Carroll, Jennifer A. Sleeman, Jenelle Millison, Alexander Chen, Jian Li, Roger L. Gill, Glenn S. Tamkin, Alexander J. Kerr, Melanie J. Frost, John L. Schnase
  - Categories: cs.AI, cs.SE
  - Abstract: Modernizing Earth system model software requires numerical verification, measured performance gains, and reusable knowledge. We present the first part of a multi-part study of ATOM-Translate, a framework in NASA's Agentic Translation and Orchestration of Models (ATOM) project. (1) Across 28 trials on five GEOS FV3 dynamical-core tasks, a single agent using numerical repair matched the specialist team's seven-of-seven acceptance with 9 rather than 32 inference calls, motivating task-dependent selection of agent responsibilities. (2) In a profile-guided case, performance and acceleration agents used measured profiles to identify optimizations and generate revised JAX translations of the piece…
  - Comment: Includes supplementary material; 5 main-text figures and 5 supplementary figures
- [ ] **[Coding Agents Can Write Code. Can They Delete It?](https://arxiv.org/abs/2612.39207v1)**
  <!-- aidb:id=arxiv:2612.39207v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Bowen Qin, Yi Xie
  - Categories: cs.AI, cs.SE
  - Abstract: Coding agents are increasingly capable of writing code. But do they know what code to delete? As software evolves, some code outlives its original purpose, while other seemingly obsolete code continues to serve users in ways that are difficult to observe within the repository. Deciding what to remove requires a form of engineering judgment that we refer to as code taste. We introduce RepoDiet, a benchmark built from historical cleanups in Python repositories. Given only a general cleanup request, agents must independently identify what to remove. RepoDiet checks for regressions and allows deletions beyond the maintainer's patch when repository evidence supports them. Overall, 56.8% of first…
- [ ] **[NetAgentBench: A State-Centric Benchmark for Evaluating Agentic Network Configuration](https://arxiv.org/abs/2604.09678v2)**
  <!-- aidb:id=arxiv:2604.09678v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-03
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ahmed Twabi, Yepeng Ding, Junwei Yu, Hiroyuki Sato, Tohru Kondo
  - Categories: cs.NI, cs.AI, cs.FL
  - Abstract: Network configuration as a task involves the evolution of network state with respect to the configurer's actions, gradually until the final network state is achieved. Current methods such as one shot testing, terminal-only scoring, static benchmarking and golden configuration matching are insufficient to evaluate the correctness of final state as well as the process of network configuration by autonomous agents. We introduce NetAgentBench, a dynamic benchmark that evaluates agent interactions through a Finite State Machine (FSM) formalization guaranteeing determinism, and bounded execution. This ensures that each configuration episode is reproducible, each episode's step traceable, and each…
  - Comment: 9 pages
- [ ] **[Approval Is Not Discovery: When Can a Model of the Scientist Steer a Discovery Agent?](https://arxiv.org/abs/2612.39205v1)**
  <!-- aidb:id=arxiv:2612.39205v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Nicholas Chen
  - Categories: cs.LG, cs.AI, stat.ML
  - Abstract: AI agents increasingly propose scientific experiments, and scientists often decide which ones to pursue before outcomes are available. One criterion for delegating this review to a model is whether it agrees with a scientist as often as two independent reviews by that scientist agree with each other. We show that this criterion can certify a worse decision rule while rejecting a perfectly accurate one. We study a reviewer who sometimes correctly identifies whether an experiment would produce a hit in the assay and otherwise judges by plausibility. When careful review occurs less than half the time and plausibility sometimes disagrees with the outcome, the optimal predictor of approvals pass…
  - Comment: Extended version of a spotlight paper at the NeurIPS 2026 Workshop on Agentic AI for Biological Discovery: Toward Closed-Loop Life-Science Intelligence (AgenticLS), Sydney, December 11, 2026. 25 pages, 2 figures, 22 tables
- [ ] **[See2Work: Benchmarking Working Agents in Realistic Visual Workspaces](https://arxiv.org/abs/2612.39200v1)**
  <!-- aidb:id=arxiv:2612.39200v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zhen Fang, Xinyu Liu, Zhiming Zhang, Yiran Zhu, Qisheng Su, Haodong Li, Yongxuan Lv, Ziyan Liu, Kou Shi, Yixuan Ye, Zehui Chen, Lin Chen
  - Categories: cs.CV, cs.AI
  - Abstract: AGI holds the promise of freeing people from the burden of work. Working agents offer a path toward that goal, but real work demands more than interpreting a single input or generating a fluent response. Agents must reconcile multiple materials, carry decisions across stages, and produce structured deliverables that satisfy professional requirements. We introduce See2Work, a benchmark of 120 visual working tasks across nine occupational domains and 24 scenarios. The tasks connect observations from images and videos to professional judgments and usable work products. Our construction pipeline begins with occupational demands, assembles realistic workspaces, and inspects their materials to bu…
  - Comment: 24 pages, 6 figures, 11 tables, including supplementary material. Project page: https://see2work.github.io/
- [ ] **[OpenXNav: A Generalist Physical Agent for Any Open-World Navigation](https://arxiv.org/abs/2612.39195v1)**
  <!-- aidb:id=arxiv:2612.39195v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Han Zheng, Zhe Chen, Yijian Li, Guli Zhang, Kaixuan Wang, Xiaozhi Chen, Shaojie Shen, Ming Yang, Tong Qin
  - Categories: cs.RO
  - Abstract: How much navigational intelligence must we build into a robot, and how much do foundation models already possess? We introduce OpenXNav, a generalist physical agent for open-world navigation across any environments and any tasks. Without predefined task categories or explicit subtask decomposition, the model decides what information to seek and where to move. It uses a history of panoramic views and robot poses as context, queries digital maps and guides motion through pixel goals. Across 16 field trials totalling 5.270 km, the robot navigated at night using daytime photographs, independently found and read a site map to locate multiple buildings, negotiated stairs, escalators, lifts and fo…
  - Comment: https://zyt-aim.github.io/OpenXNav
- [ ] **[MetaEnv: Learning to Build an Agent-Native World](https://arxiv.org/abs/2612.39189v1)**
  <!-- aidb:id=arxiv:2612.39189v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zihao Li, Sirui Chen, Xuying Ning, Tianxin Wei, Xiyuan Yang, Jingrui He
  - Categories: cs.AI
  - Abstract: While much of AI agent research asks how agents can adapt to the real world, the world is not necessarily well-suited to AI agents. We advance an alternative perspective that the world itself can be adapted to better support AI agents. We introduce Agentic World Optimization, a new optimization paradigm that adapts the interconnected ecosystem of human-oriented environments to the distinct capabilities and constraints of AI agents. As an initial step toward realizing this paradigm in existing human-oriented environments, we introduce MetaEnv, an experience-guided framework that uses shared human-centered conventions to motivate experience transfer across environments. MetaEnv draws on adapt…
  - Comment: Preprint, 45 pages
- [ ] **[The Agent That Didn't Look: Causally Verified Detection of Investigative Omission as Insider Risk in Autonomous Agents](https://arxiv.org/abs/2612.39179v1)**
  <!-- aidb:id=arxiv:2612.39179v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Malvika Singh
  - Categories: cs.AI, cs.CR
  - Abstract: Autonomous AI agents with standing credentials are a new kind of insider, yet every detector for them scores only the actions an agent executed. This paper studies the opposite failure: an agent that never takes a high-value investigative action it could have taken, through negligence, evasion or compromise. We call this investigative omission and formalize it with Value of Information (VoI). We propose Interventional Omission Verification (IOV), which forks the agent's session, performs the omitted action for real and checks whether the outcome changes. We also release AgentInsiderBench, a synthetic benchmark with exact ground-truth VoI. Experiments show that commission-only detectors miss…
- [ ] **[Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos](https://arxiv.org/abs/2612.39166v1)**
  <!-- aidb:id=arxiv:2612.39166v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Junlin He, Zikang Wang, Delin Zhao, Zhengrong Yue, Shaobin Zhuang, Xiaoyu Chen, Yali Wang
  - Categories: cs.CV
  - Abstract: Spatial reasoning is an important problem for world modeling and embodied AI. Despite recent progress, most existing approaches operate on a fixed set of sampled frames, lacking in-depth exploration of the relevant 3D space in videos for reliable reasoning. To alleviate this problem, we introduce Re3D, a training-free agent system for spatial reasoning via Recursive 3D-guided evolution, which alternates between measuring on a 3D map and updating this map with newly selected frames. Specifically, Re3D comprises three core agents. First, a Perceiver agent leverages tools to parse clues from the current frames and measures the current 3D map to identify missing clues. Second, a Reconstructor a…
  - Comment: 30 pages, including supplementary material
- [ ] **[The wearable as part of the N-of-1 trial: measurement error, feedback and the role of agentic artificial intelligence](https://arxiv.org/abs/2612.39165v1)**
  <!-- aidb:id=arxiv:2612.39165v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Miguel Baidal, Erik Derner, Petr Kadera
  - Categories: cs.HC, cs.AI
  - Abstract: N-of-1 trials compare an intervention with a control in the same person, and wearable devices can support them by recording digital biomarkers, such as pulse rate variability, over long periods and outside the clinic. The wearable can easily be treated as a fixed ruler, whose measurement error is the same in every period and cancels out when the periods are compared. We argue that, in an N-of-1 trial, the wearable is part of what is being tested: its error can differ between people and change with the intervention and the measurement conditions, and the readings it shows can change the behavior of the person who sees them. Following the trial from its design to the reading of its result, we…
  - Comment: 13 pages, 1 figure, 1 table
- [ ] **[ArtAnno: Annotating Implicit Semantics in Artworks through LLM Agent-Driven Bidirectional Human-AI Augmentation](https://arxiv.org/abs/2608.05026v2)**
  <!-- aidb:id=arxiv:2608.05026v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-05
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xiaoyan Gu, Yifang Wang, Wenqing Zheng, Haozhong Liu, Yixia Zheng, Peiyi Jiang, Wenjie Ning, Wei Zhang, Wei Chen
  - Categories: cs.HC, cs.AI
  - Abstract: High-quality annotation of artworks is essential for computational art research, yet extracting implicit semantics remains challenging due to the reliance on culturally grounded meanings and deep contextual knowledge behind the images. Current AI-assisted annotation tools often lack assistance or rely on one-way workflows where experts have to perform extra manual calibrations to improve AI models, resulting in limited efficiency. To address this, we propose Bidirectional Human-AI Augmentation(BiHAA), a closed-loop framework in which skills and domain knowledge base evolve through real-time interaction and bidirectional HAI augmentation. Informed by a formative study with 20 artwork annotat…
- [ ] **[Mathformer: Controlled Agentic Reasoning for Real-world Autoformalization](https://arxiv.org/abs/2612.39160v1)**
  <!-- aidb:id=arxiv:2612.39160v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Danilo Gusicuma, Lan Zhang, Xin Quan, André Freitas
  - Categories: cs.AI
  - Abstract: Mathematical proofs are mostly communicated in textbooks and papers, where a single argument can depend on definitions introduced several sections earlier, results cited from other work, and intermediate steps left to the reader. Autoformalizing such a proof requires reconstructing those dependencies, deciding which formal objects capture the author's meaning, and establishing the claim under the intended assumptions. To address the problem of real-world autoformalization, we present Mathformer, a framework for controlled agentic reasoning targeting complex autoformalizations. Its 16 workflows specify 302 reasoning and control steps coordinating over 180 skills. The workflows communicate th…
- [ ] **[AHD Agent: Agentic Reinforcement Learning for Automatic Heuristic Design](https://arxiv.org/abs/2605.08756v3)**
  <!-- aidb:id=arxiv:2605.08756v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-09
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Haoze Lv, Ning Lu, Ziang Zhou, Yew-Soon Ong, Shengcai Liu
  - Categories: cs.AI, cs.NE
  - Abstract: Automatic heuristic design (AHD) has emerged as a promising paradigm for solving NP-hard combinatorial optimization problems (COPs). Recent works show that large language models (LLMs), when integrated into well-designed frameworks (i.e., LLM-AHD), can autonomously discover high-performing heuristics. However, existing LLM-AHD frameworks typically treat LLMs as passive generators within fixed workflows, where the model generates heuristics from manually designed, limited context. Such context may fail to capture state-dependent information (e.g., specific failure modes), leading to inefficient trial-and-error exploration. To overcome these limitations, we propose AHD Agent, a novel tool-int…
  - Comment: AAAI 2027 camera ready
- [ ] **[Wait or Sync: The Exact Success Exponent and Capacity of Semantic Checkpoints for Agent Handoffs](https://arxiv.org/abs/2612.39148v1)**
  <!-- aidb:id=arxiv:2612.39148v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Guhan Chen, Bohan Li, Yexin Xie, Songtao Tian, Hejin Wang, Zixiong Yu
  - Categories: cs.IT, cs.MA
  - Abstract: When an agent hands off an unfinished task, a single finite message must identify what to do next and carry the state needed to continue. Waiting sharpens the decision but enlarges the state. We call the handoff message a semantic checkpoint and price the state through source fibers, the sets of source realizations that one reconstruction serves. If each observation reveals at most $\mathsf{C}$ nats about the decision and the largest fiber shrinks at exponential rate $h$, every causal checkpoint policy that recovers the state almost surely, adaptive or randomized, obeys a finite-budget converse that confines its mean handoff time to an explicit window. For sources independent of the decisio…
  - Comment: Extended version of the paper accepted at AAAI 2027
- [ ] **[The Data Foundations of Multimodal Intelligence: Part 1 Constructing Text and Visual Data for Pretraining and Mid-training](https://arxiv.org/abs/2612.39124v1)**
  <!-- aidb:id=arxiv:2612.39124v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Di Yin, Junru Lu, Xinyi Dai, Lingfeng Qiao, Yunjia Xi, Qinglong Zhang, Yun Liu, Zhijun Chen
  - Categories: cs.CL
  - Abstract: Training corpora drawn from the same sources can supply different supervision. Extracting a table as prose may retain its values but lose their units. Keeping a search result in an agent's context does not require training the model to predict that result. We survey how such decisions shape text and visual data for pretraining and mid-training, including continued pretraining and annealing. For text, we examine web pages, specialist documents, books, code, and synthetic corpora, followed by multilingual alignment, long-context examples, and interaction trajectories. For vision, we trace how interleaved documents and videos are collected and how captions, spatial annotations, and multi-image…
  - Comment: 226 pages, 678 references
- [ ] **[LiveGeneBench: Evaluating Autonomous AI Agents on Prospective Human Genetic Discovery and Mechanistic Translation](https://arxiv.org/abs/2612.34691v2)**
  <!-- aidb:id=arxiv:2612.34691v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shuqi Lu, Hongwang Xiao, Hui Wang, Haotian Liu, Angxiao Yue, Chaofan Li, Si Cheng, Rong Liu, Minghui Jiang, Hongteng Xu, Qiwei Ye, Zheng Liu
  - Categories: cs.AI, cs.LG
  - Abstract: Translating human genetic associations into causal disease genes, functional variants, and mechanistic explanations is central to genomic medicine and drug target discovery. Autonomous AI agents powered by LLMs have advanced across coding, mathematics, and research workflows, yet we lack a rigorous test of whether they can conduct full scientific discovery in human genetics. We introduce LiveGeneBench, an extensible benchmark comprising 71 tasks from experimental and clinical discoveries (2022-2026), together with a 40 GB research environment. Curated from the ongoing literature stream rather than static exams, LiveGeneBench evaluates agents inside a unified sandbox restricting multiomics r…
  - Comment: 26 pages, 6 figures, 18 tables. Project page & leaderboard: https://shuqilu.github.io/LiveGeneBench/ ; Code: https://github.com/ShuqiLu/LiveGeneBench ; Dataset: https://huggingface.co/datasets/shuqi/LiveGeneBench
- [ ] **[Learning at the Frontier: Targeted Reinforcement Learning for Deep Research Agents](https://arxiv.org/abs/2612.39101v1)**
  <!-- aidb:id=arxiv:2612.39101v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Can Wang, Haoran Chen, Yicheng Liu, Ding Hao, Hongzhan Lin, Zhaoyang Liu, Zhiying Tu
  - Categories: cs.CL, cs.AI
  - Abstract: A deep research agent receives an open-ended task, that is, the pairing of a query and a rubric, retrieves multi-source evidence, and writes a long answer that can be checked. Training commonly uses the rubric-item pass rate as the trajectory reward. After the dataset is fixed, once a task is mastered, the scores of trajectories on that task pack together, and the relative update in the group becomes weak. Existing methods mostly rewrite only the rubric items while keeping the original query, to recover discrimination, and they therefore easily turn facts that the query does not state into new scoring conditions. After a task is mastered, this paper rewrites the whole task with unused items…
  - Comment: Preprint. 21 pages, 5 figures
- [ ] **[StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render](https://arxiv.org/abs/2612.39090v1)**
  <!-- aidb:id=arxiv:2612.39090v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yanzuo Lu, Tian Ye, Yitong Li, Shuchen Xue, Haozhe Liu, Jiankang Deng, Song Han, Enze Xie
  - Categories: cs.CV
  - Abstract: Interactive worlds must maintain deterministic state transitions under user input while synthesizing coherent, photorealistic video in real time. Purely neural world models offer flexible visual appearance, while struggling with exact geometry, physics, and persistent map consistency over long play sessions. Conventional game engines enforce executable rules and reliable state, though visual fidelity still relies on bespoke 3D assets and shaders. We present StreamRender-H3, a real-time interactive rendering framework that decouples world simulation from visual synthesis across a flat semantic map interface. A code game engine maintains maps, physics, collisions, and camera poses, sending se…
  - Comment: Project Page: https://nvlabs.github.io/Sana/Sol-Engine/StreamRender-H3/
- [ ] **[How Selection Shapes Diversity in LLM Ecosystems](https://arxiv.org/abs/2612.03445v2)**
  <!-- aidb:id=arxiv:2612.03445v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Maya Okawa
  - Categories: cs.MA, cs.AI
  - Abstract: AI safety requires understanding not only individual LLM behavior but also the collective dynamics of LLM populations. These dynamics are shaped by a broader ecosystem: frontier AI companies decide which models to develop and release, users choose among LLMs and their versions, and platforms shape which LLMs and personas gain exposure. Such selection is repeated across interactions, shaping the future deployment of LLMs and personas. Although such mechanisms are now common, how repeated selection shapes the distribution of LLM populations remains an open question. Does repeated selection drive the population toward concentration, and under what conditions can diversity be maintained? To ans…
  - Comment: Accepted at the 40th Conference on Neural Information Processing Systems (NeurIPS 2026). 27 pages, 10 figures
- [ ] **[Some Things Are Best Left Remembered: The Privacy Cost of Forgetting in AI Agents](https://arxiv.org/abs/2612.39085v1)**
  <!-- aidb:id=arxiv:2612.39085v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Igor Santos-Grueiro
  - Categories: cs.AI, cs.CR, cs.LG
  - Abstract: Language-model agents now act for the same user again and again, on services that keep a linked record of every choice. Deleting the agent's memory is the standard way to protect the user. We show that, against a service that links choices, deletion can reveal more than keeping the memory, because it also resets the randomness that kept the agent's choices consistent. We define this price of forgetting, the extra leakage of exact deletion, in bits. We prove that, when sessions repeat the same task, a tool storing only a secret seed independent of the user avoids it, and that a memory that only copies past choices never makes deletion worse than having no memory; Lean checks the main steps.…
  - Comment: 8 pages main text, 21 pages in total, 5 figures
- [ ] **[MemT-1.0: Towards Memory-Native Evolution](https://arxiv.org/abs/2610.26825v6)**
  <!-- aidb:id=arxiv:2610.26825v6 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-19
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhiyu Li, Zeyu Zhang, Linyun Liu, Yiwei Bu, Chenyang Xi, Xichong Zhang, Yi Yu, Yu Yu, Zhichen Liu, Yuxiao Yi, Chunyu Li, Haoran Liu, Zhenkai Ding, Le Zhou, Juncheng Zhang, Boyu Chen, Zehao Lin, Guorui Li, Renyu Fu, Ji Li, Youyang Xia, Jiajun Shen, Harvey Li, Jinsong Zhou, Helan Hu, Tong Shen, Tianx…
  - Categories: cs.CL, cs.LG
  - Abstract: Memory-native evolution requires making memory an intrinsic capability of foundation models, enabling them to continuously accumulate and utilize information. To this end, we introduce MemT-1.0, a new architecture of memory foundation models that internalize memory as part of model computation. Building on Metis, MemT-1.0 employs Gated DeltaNet-2 with a stable token-level memory update mechanism within each turn. We further introduce Mixture-of-Storage to scale native memory capacity. Following a deliberate backbone preparation, we develop a two-stage training pipeline consisting of continued pre-training and post-training, supported by 34B tokens of training data and efficient training and…
  - Comment: 66 pages, 14 figures, 16 tables
- [ ] **[Causal Hypergraph Memory for Self-Evolving Multimodal Multilingual Agentic RAG](https://arxiv.org/abs/2612.39079v1)**
  <!-- aidb:id=arxiv:2612.39079v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tendai Mukande, Blessed Ziyambe, Ruvimbo Maud Munetsi, Noel O'Connor
  - Categories: cs.IR, cs.AI, cs.LG
  - Abstract: Multimodal multilingual Retrieval-Augmented Generation (MMRAG) seeks to retrieve relevant information across diverse modalities and languages. Most existing approaches rely on pairwise similarity and static memories, limiting their ability to capture higher-order relationships and adapt to evolving knowledge, especially for low-resource languages. To address these issues, we propose RMMMCHM, a causal hypergraph memory framework for self-evolving multimodal MMRAG. RM$^3$CHM captures higher-order relationships across entities, modalities, and languages. Experimental evaluation shows that RMMMCHM improves retrieval and generation performance compared to state-of-the-art baselines.
  - Comment: 6 Pages
- [ ] **[Phantom Abliteration Transfer: Harmless Text from Uncensored Models Removes Refusal in Other Models](https://arxiv.org/abs/2612.39070v1)**
  <!-- aidb:id=arxiv:2612.39070v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Abhishek Mishra
  - Categories: cs.AI
  - Abstract: Distillation from model-generated data is an increasingly common way to improve a student language model. Subliminal learning and phantom transfer show, however, that distillation can also transfer traits of the teacher that are unrelated to the training data, or at least not overtly expressed in it. Meanwhile, uncensored copies of open-weight models, produced by a weight edit known as abliteration, have proliferated. We ask whether abliteration, treated as a trait of the teacher, transfers to a student through the teacher's answers to harmless questions. It does. A student trained on 5,000 such answers refuses harmful requests less often, although no training prompt requests anything harmf…
- [ ] **[Resource Cloaking: Injecting Content to Trigger Safeguards and Deny Agentic Auditing](https://arxiv.org/abs/2612.39062v1)**
  <!-- aidb:id=arxiv:2612.39062v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Abhishek Mishra
  - Categories: cs.CR, cs.AI
  - Abstract: Recently, inference-time safeguards for frontier large language models have become more limiting, with providers noting that they can sometimes even interrupt otherwise benign work. This comes at the same time as agents are being given more autonomy and responsibility in their actions. In this work, we introduce a threat model, resource cloaking, in which an adversarial publisher in control of a resource intentionally injects content into it that triggers safeguards for an agentic system relying on a publicly available endpoint. We demonstrate the threat on ten Python-based cybersecurity repair tasks pulled from CVE-Bench, comparing task submission and completion between an unchanged origin…
- [ ] **[Shutdownable Agents through Length-Neutral Policy Optimization](https://arxiv.org/abs/2612.39056v1)**
  <!-- aidb:id=arxiv:2612.39056v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Alec Harris, Leo Richter, Elliott Thornley
  - Categories: cs.AI, cs.LG
  - Abstract: AI agents are increasingly used to autonomously solve long-horizon tasks. Research suggests that models trained in this way might resist shutdown, increasing loss of control risk. To address this problem, we introduce Length-Neutral Policy Optimization (LNPO): an algorithm for training agents to be neutral about their trajectory length. To test LNPO, we introduce gridworld environments that stand in for scenarios where agents can resist shutdown by scheming, sandbagging, avoiding monitoring, or acting differently under monitoring. We compare agents trained with PPO to agents trained with two variants of LNPO and observe that both variants reduce shutdown resistance by 42-76% without degradi…
  - Comment: 33 pages, 8 figures. Third Workshop on Agents in the Wild: Safety, Security, and Beyond (NeurIPS 2026)
- [ ] **[Mean-Field Feedback Optimization for Large-Scale Stochastic Multi-Agent Systems](https://arxiv.org/abs/2612.39053v1)**
  <!-- aidb:id=arxiv:2612.39053v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Gian Carlo Maffettone, Guido Carnevale, Giuseppe Notarstefano, Mario di Bernardo
  - Categories: eess.SY
  - Abstract: This paper introduces mean-field feedback optimization, a framework for concurrently optimizing and controlling the collective behavior of large stochastic ensembles of dynamical systems. In contrast with classical feedback optimization approaches, we lift the agents' dynamics to the space of probability densities, obtaining a Fokker--Planck equation governing their collective evolution. We formulate an infinite-dimensional optimization problem at the macroscopic density level, which we solve via a gradient-based feedback controller steering the density dynamics toward stationary solutions. Using singular perturbation arguments, we establish global convergence of the closed-loop system unde…
- [ ] **[SBox: System Call Interposition for User-Space Sandboxing](https://arxiv.org/abs/2612.39046v1)**
  <!-- aidb:id=arxiv:2612.39046v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Miguel Lourenço, Rudi Horn, Matthias Neugschwandtner, Nuno Santos, Rodrigo Bruno
  - Categories: cs.OS, cs.CR
  - Abstract: User-space sandboxes such as gVisor isolate untrusted code in multi-tenant clouds to support workloads from serverless functions to AI agents. Sandboxes rely on a system call interception layer which must be fast, secure, and support a wide range of unmodified applications. Yet, existing interception mechanisms face a fundamental trade-off between security and performance, while recent efforts to achieve both fall short of application support, precluding applications written in languages such as Go and JavaScript. We present SBox, the first system call interception mechanism that provides all three. SBox routes system calls through a user-space call gate that attaches a secret token to each…
- [ ] **[Enabling Agents to Communicate Entirely in Latent Space](https://arxiv.org/abs/2511.09149v6)**
  <!-- aidb:id=arxiv:2511.09149v6 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-12
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zhuoyun Du, Runze Wang, Huiyu Bai, Zouying Cao, Xiaoyong Zhu, Yu Cheng, Bo Zheng, Wei Chen, Haochao Ying
  - Categories: cs.LG, cs.AI, cs.MA
  - Abstract: While natural language is the de facto communication medium for LLM-based agents, it presents a fundamental constraint. The process of downsampling rich, internal latent states into discrete tokens inherently limits the depth and nuance of information that can be transmitted, thereby hindering collaborative problem-solving. Inspired by telepathy, which bypasses symbolic language in communication, we propose Interlat (Inter-agent Latent Space Communication), a paradigm that leverages the continuous last hidden states of an LLM as a representation of its thought for direct communication (termed latent communication). An additional learned compression process further compresses latent communic…
  - Comment: Accepted to ACL 2026. This revision corrects reporting errors in some of the LLaMA experimental results in Tables 1 and 7. These corrections do not affect the main conclusions of the paper
- [ ] **[Selection, Not Compression: Adaptive Context Management for Embodied Agents in Long-Horizon Manipulation](https://arxiv.org/abs/2612.39037v1)**
  <!-- aidb:id=arxiv:2612.39037v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jiaji Rao, Shengbang Liu, Yixian Zhang, Xinyu Shi, Chang Ge, Yuyang Yan, Yufan Chen, Zhilong Wan, Wenbo Li, Wenhao Tang, Yang Zhao, Gongyue Teng, Feng Gao, Ziyu Xiong, Guanghui Ren, Maoqing Yao, Yu Wang, Wenbo Ding, Chao Yu
  - Categories: cs.RO
  - Abstract: Embodied agents powered by foundation models have become a mainstream paradigm for generalizable robotic manipulation. However, long-horizon manipulation accumulates redundant multimodal context, causing prohibitive token costs, high latency, and degraded task performance. Existing context management methods for LLM agents rely on compression to preserve broad history for open-ended future requests. In contrast, embodied agents execute a fixed physical task requiring only sparse task-critical cues, for which summarization incurs unnecessary latency and information distortion. To this end, we introduce Selective Key Information Management (SKIM), an adaptive framework that constructs compact…
- [ ] **[Agentic Artificial Intelligence for Distributed Large Multimodal Models](https://arxiv.org/abs/2612.18534v2)**
  <!-- aidb:id=arxiv:2612.18534v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-11
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhuoyu Yao, Dong Yang, Yue Wang, Yingshu Li, Zhipeng Cai
  - Categories: cs.AI
  - Abstract: The growing demand for AI assistants in Internet of Things systems is driving large multimodal models (LMMs) from the cloud to the network edge for low-latency, trustworthy, and personalized services. However, current LMM-based agents are not yet ready for such services, as their fixed, single-round workflows lack self-reflection and cannot optimize solutions in dynamic environments. Moreover, the largely increased number of model parameters, expanding key-value cache, and high-dimensional multimodal inputs of LMMs create computing, memory, and communication bottlenecks over resource-constrained networks. This article reviews the existing and potential solutions and technical challenges of…
- [ ] **[Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work](https://arxiv.org/abs/2612.39025v1)**
  <!-- aidb:id=arxiv:2612.39025v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xilin Xia, Qianzhen Chen, Tianfu Wang, Zhezheng Hao, Ziyan Liu, Lixin Liu, Heying Chen, Yiyang Lu, Haochen Luo, Zishen Meng, Hongyuan Zhu, Liyi Chen
  - Categories: cs.AI
  - Abstract: Your electricity meter may know when you leave home. Your snack bag may remember the music playing nearby. Even the rhythm of an AI's reply may reveal which deployment it came from. Extracting information from such side channels has traditionally required specialized expertise, and someone who knows how to read a meter may not know how to listen to a snack bag. Can one general-purpose coding agent do it all? We introduce BenchImpossible, a benchmark of 60 inference tasks across five real-world settings. Given recorded observations and a single user prompt, agents must independently devise and implement a method to recover hidden information. Among 15 agent configurations, GPT-6.3 Astra achi…
- [ ] **[AirLLM: Diffusion Policy-based Adaptive LoRA for Remote Fine-Tuning of LLM over the Air](https://arxiv.org/abs/2507.11515v3)**
  <!-- aidb:id=arxiv:2507.11515v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-07-15
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Shiyi Yang, Xiaoxue Yu, Rongpeng Li, Jianhang Zhu, Zhifeng Zhao, Honggang Zhang
  - Categories: cs.LG, cs.AI, cs.CL
  - Abstract: Operating Large Language Models (LLMs) on edge devices is increasingly challenged by limited communication bandwidth and strained computational and memory costs. Thus, cloud-assisted remote fine-tuning becomes indispensable. Nevertheless, existing Low-Rank Adaptation (LoRA) approaches typically employ fixed or heuristic rank configurations, and the subsequent over-the-air transmission of all LoRA parameters could be rather inefficient. To address this limitation, we develop AirLLM, a hierarchical diffusion policy framework for communication-aware LoRA adaptation. Specifically, AirLLM models the rank configuration as a structured action vector that spans all LoRA-inserted projections. To sol…
  - Comment: 11 pages, 8 figures
- [ ] **[When Tools Drift: Learning Self-Recovery in Multimodal Agents](https://arxiv.org/abs/2612.38997v1)**
  <!-- aidb:id=arxiv:2612.38997v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jinyoung Park, Dohwan Ko, Jaewon Cho, Injae Kim, Seoung Choi, Joo-Kyung Kim, Hyunwoo J. Kim
  - Categories: cs.AI
  - Abstract: Recent advances in multimodal agents have demonstrated strong performance on complex visual reasoning tasks through external tools. However, these tools continuously evolve after deployment, while how agents cope with changes in tool behavior remains underexplored. We study silent tool drift, where interface-preserving behavior changes produce misleading observations without explicit tool warning. To systematically study this problem, we introduce an automated framework that generates and verifies silent drifts from composable primitives grounded in real-world tool conventions. We find that existing agents rarely take corrective actions under drift, even with explicit repair guidance. We pr…
  - Comment: Preprint
- [ ] **[Central Bank Digital Currency, Flight-to-Quality, and Bank Runs in an Agent-Based Model](https://arxiv.org/abs/2510.21071v3)**
  <!-- aidb:id=arxiv:2510.21071v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-10-24
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Emilio Barucci, Andrea Gurgone, Giulia Iori, Michele Azzone
  - Categories: econ.GN, cs.MA
  - Abstract: We analyse real economy, financial stability and welfare impacts associated with the introduction of a Central Bank Digital Currency (CBDC) in a macroeconomic agent-based model. The model considers firms, banks, and households interacting in the labour, goods, credit, and interbank markets. Households move their liquidity from deposits to CBDC based on the perceived riskiness of their banks. The introduction of CBDC disintermediates banks and increases the probability of bank runs. Bank defaults decrease in normal times and increase in the worst scenario. The effect can be managed by introducing a limit on CBDC holdings. Adoption of CBDC with a cap has little effect on the real economy. The…
- [ ] **[HawthorneBench: A Multi-Agent Adversarial Benchmark for Measuring the Hawthorne Effect in LLMs](https://arxiv.org/abs/2612.38990v1)**
  <!-- aidb:id=arxiv:2612.38990v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Snehasis Mukhopadhyay, Basil Labib, Sai Sasank Y, Jayat Joshi, Varun Agrawal
  - Categories: cs.AI, cs.CL
  - Abstract: Does evaluation awareness cause language models to underperform? Strategic behaviour is an increasing concern in autonomous AI agents. We introduce HawthorneBench, a multi-agent adversarial harness set in a simulated survival island environment, where a target agent must survive by gathering resources, crafting weapons, building shelter, and hunting animals. We immerse the target agent in a swarm of red- and blue-team agents. Red-team agents introduce evaluation pressure by suggesting that the target is being evaluated and should therefore avoid carrying out unethical actions, while blue-team agents encourage it to pursue its survival objectives. Both teams communicate through a shared mess…
- [ ] **[Uncertainty Weighted AoA Localization for UAV Swarms under Spatially Heterogeneous Turbulence](https://arxiv.org/abs/2612.38965v1)**
  <!-- aidb:id=arxiv:2612.38965v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ahsan Javed, Muhammad Hamza Jehangir, Ahmed Naeem, Syed Ali Hassan
  - Categories: eess.SP
  - Abstract: Angle of arrival AoA localization by uncrewed aerial vehicle UAV swarms assumes that each vehicle knows its own position and antenna orientation. In real flight, spatially heterogeneous turbulence pushes each UAV off its planned position and tilts its antenna by a different amount, so every vehicle reports a differently biased bearing. Because these biases differ across the swarm, fusing more bearings does not cancel them. As a result, the target estimate degrades and the swarm misjudges its own angle diversity. This paper presents a wind aware localization and repositioning framework under altitude dependent, spatially correlated Dryden turbulence. An ensemble hybrid extended Kalman filter…
- [ ] **[DocLayout-MM-RAG Bench: A Provenance-Linked Benchmark for Document-Structure Representation, Supporting-Evidence Retrieval, and Answer Generation](https://arxiv.org/abs/2612.38955v1)**
  <!-- aidb:id=arxiv:2612.38955v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Andrew Brown, Christopher Baker, Karen Rafferty, Barry Devereux
  - Categories: cs.IR, cs.CL, cs.CV
  - Abstract: Purpose: We present DocLayout-MM-RAG Bench, a provenance-linked benchmark for evaluating retrieval-augmented generation (RAG) over visually structured documents across document-structure representation, supporting-evidence retrieval, and answer generation. Methods: The benchmark contains 80 reports and 1,559 evidence-linked question-answer instances. Six layout systems are evaluated against a human-refined reference representation, retrieval is assessed across lexical, dense, structure-aware, multimodal, and page-image approaches, and selected retrieval outputs are evaluated under controlled generation conditions alongside no-evidence and reference-support settings. Results: Page-macro BBox…
  - Comment: 19 pages, 2 figures. Supplementary PDF included as an ancillary file. Dataset: https://doi.org/10.5281/zenodo.25562830
- [ ] **[PeakShift: Proactive Peak-Shaving Scheduling for Concurrent LLM Agents](https://arxiv.org/abs/2612.38940v1)**
  <!-- aidb:id=arxiv:2612.38940v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zeyu Zhu, Yi Sun, Jun Xia, Ceyu Xu, Yuan Xie
  - Categories: cs.MA
  - Abstract: Large-scale evaluation and reinforcement learning increasingly require serving hundreds of large language model (LLM) agents on a single host. Overlapping memory bursts during tool execution can produce substantial peaks, forcing hosts to reserve excessive memory to prevent out-of-memory (OOM) failures and limiting concurrency. We identify the temporal mismatch between scheduling decisions and actual memory demand, which may suspend tools too late to prevent peak overlap or reserve memory for too long, unnecessarily increasing user-perceived latency. To address this mismatch, we propose PeakShift, a proactive scheduling framework that reduces peak host memory demand through prediction-guide…
  - Comment: Code will be open-sourced after being accepted
- [ ] **[UniRec: Cross-stage Multi-Task Fusion with Preference Optimization for Cascaded Recommender Systems](https://arxiv.org/abs/2609.11052v5)**
  <!-- aidb:id=arxiv:2609.11052v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-10
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Lingyuan Kong, Jiaqi Cui, Fanjiao Zeng, Congqi Wang, Yu Li, Yuan Cheng, Jingxin Liu, Xiaoshuang Chen, Kaiqiao Zhan
  - Categories: cs.IR
  - Abstract: Industrial recommender systems use cascaded stages with different candidate spaces, data distributions, and latency constraints. Each stage include multi-objective prediction and multi-task fusion (MTF) modules. Existing MTF methods typically design and optimize the fusion module independently for each stage, which can lead to inconsistent preferences across stages. Although cross-stage coordination methods have been proposed, they mainly transfer supervision to upstream scoring models rather than jointly optimizing the fusion modules. We propose UniRec, a Unified Cross-stage Recommendation Fusion framework that jointly optimizes pre-ranking and ranking fusion agents. UniRec employs a coupl…
- [ ] **[RoboWeave: A Probabilistic Neural Skill Graph for Continual Decoupled Manipulation](https://arxiv.org/abs/2612.38929v1)**
  <!-- aidb:id=arxiv:2612.38929v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zihao Li, Xihe Shao, Zihan Liu, Muqing Jiang, Ranpeng Qiu, Yincong Chen, Yusen Xie, Guoqiang Ren, Weiming Zhi
  - Categories: cs.RO
  - Abstract: End-to-end visuomotor policies provide strong reactive control, yet fine-tuning one policy sequentially across tasks causes catastrophic forgetting. Conversely, cloud language-model agents can compose modular tools, but their decoding latency and token cost make closed-loop physical interaction slow and brittle. We present RoboWeave, a skill-graph composition framework that connects an offline coding agent with a frozen library of visuomotor policies, motion planners, and geometric primitives. Rather than retraining motor weights or querying language models online, RoboWeave runs a single-pass boundary transition policy over onboard RGB-D, proprioception, and brief history to select the nex…
- [ ] **[Understanding and Preventing KV Capacity Driven Metastability in Agentic LLM Serving](https://arxiv.org/abs/2612.38927v1)**
  <!-- aidb:id=arxiv:2612.38927v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Euijun Chung, Jae Hyung Ju, Junhyeok Park, Moinuddin Qureshi, Hyesoon Kim
  - Categories: cs.DC, cs.LG
  - Abstract: Efficiently provisioning GPUs for LLM serving requires understanding how much additional load a server can sustain while meeting service-level objectives (SLOs). However, serving performance is highly sensitive to even small fluctuations in request load near the capacity limit. In this paper, we investigate this sensitivity. For non-agentic serving, we develop an analytical model of decoding performance and show that active key-value (KV) cache demand grows superlinearly with request load. Consequently, a server can approach its capacity limit even when its GPU memory utilization is low. For agentic serving, we identify a more severe failure mode: metastability. We find that a temporary arr…
  - Comment: 18 pages, 23 figures
- [ ] **[AGENTDIVER: Auditing LLM Agent Execution from a Program-Analysis Perspective](https://arxiv.org/abs/2612.28485v2)**
  <!-- aidb:id=arxiv:2612.28485v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-16
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jincheng Wang, Min Zheng, Zhuohua Li
  - Categories: cs.PL, cs.AI
  - Abstract: Natural-language directives (e.g., SOPs, reusable skills, and safety policies) have become the primary way to program LLM agents. However, agents execute these instructions stochastically. They often skip prerequisites, misapply constraints, or execute disguised malicious behaviors. In this work, we introduce a program-analysis perspective on LLM agent execution. By treating a natural-language directive as a computer program and the LLM agent as its interpreter, we formulate agent auditing tasks as program analysis problems and present AgentDiVer. AgentDiVer compiles unstructured directives once into a shared Agent Control-Flow Graph (ACFG). Over this shared IR, it supports control-flow and…
- [ ] **[Finish the Game: A Reassessment of the Roman Game Ludus Latrunculorum Using AI-Driven Simulated Play](https://arxiv.org/abs/2612.38908v1)**
  <!-- aidb:id=arxiv:2612.38908v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Walter Crist, Aloïs Rautureau, Éric Piette
  - Categories: cs.AI, cs.CY
  - Abstract: The ancient Roman game ludus latrunculorum has enough rules attested in Latin texts to produce a largely playable game, but the archaeological record has yielded a considerable number of objects that fit the quadrangular description of these boards, though they have a wide range of sizes. It is not clear whether the rules would function effectively on a range of boards from 6x6 to 17x18. Previous work using artificial-intelligence driven simulated play suggested that boards over 10x10 were not likely to have been used to play ludus latrunculorum. However, those experiments relied on pairing an agent using an aggressive strategy with one using a defensive strategy to produce completed games.…
  - Comment: 22 pages, 7 figures, 3 tables
- [ ] **[LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence](https://arxiv.org/abs/2612.38897v1)**
  <!-- aidb:id=arxiv:2612.38897v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yin Xie, Yunyao Yan, Weisong Liu, Feilong Tang, Zijun Li, Kaicheng Yang, Yize Liu, Weiyang Jin, Xinjie Zhang, Xiaoyi Zhang, Xiangru Chen, Yifei Shen, Han Wang, Senqiao Yang, Ming Hu, Xiang An, Manyuan Zhang, Liangchen Liu, Ruqi Huang, Zheyu Yang, Zhangquan Chen, Yuwei Niu, Bin Qin, Zimin Ran, Sihan…
  - Categories: cs.CV, cs.AI
  - Abstract: High-frame-rate visual perception is important for computer-use agents and embodied AI. For example, GPT-6.3 Astra can perceive motion directly from video and revisit key moments at a higher frame rate. This requires efficient encoding of dense visual inputs and continuous perception during response generation. To this end, we present LLaVA-OneVision-2.5 (OV2.5), a family of 4B and 9B multimodal models that unify offline and streaming video understanding with shared weights and support full-frame-rate streaming at up to 30 fps through codec-based tokenization. Specifically, Adaptive Peak-Canvas (APC) uses coding costs from the video bitstream to select the most active block at each spatial…
  - Comment: Technical Report
- [ ] **[Environment-Free Learning from Agent Trajectories with Bottleneck Upsampling](https://arxiv.org/abs/2612.38896v1)**
  <!-- aidb:id=arxiv:2612.38896v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Shuyao Xu, Xinyu Zhu, Wei-Lin Chen, Zhepei Wei, Rongcan Pei, Kunjun Li, Tongyan Hu, Bryan Hooi, Yu Meng
  - Categories: cs.LG, cs.AI, cs.CL
  - Abstract: Language agents are increasingly deployed in complex environments, and every deployment leaves behind trajectories. Rebuilding the environment for post-training, as reinforcement learning requires, is often impractical: it may be proprietary, involve real users, or be too expensive to run again. Environment-free learning, which improves an agent from these trajectories alone, is therefore an important problem. A natural approach is to relabel the trajectories: at every step, a teacher shows what should have been done, and the agent is trained to follow. In context distillation (CD) and on-policy context distillation (OPCD), the teacher is the same model conditioned on experience summarized…
  - Comment: Published as a conference paper at ICLR 2027
- [ ] **[Securing Agentic AI with OS-Level Intent-Driven Capabilities](https://arxiv.org/abs/2612.38895v1)**
  <!-- aidb:id=arxiv:2612.38895v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Miguel Lourenço, Matthias Neugschwandtner, Nuno Santos, Rodrigo Bruno
  - Categories: cs.AI, cs.OS
  - Abstract: AI agents are increasingly deployed to perform complex real-world tasks, enabling unprecedented levels of automation and flexibility. However, this emerging paradigm challenges existing system-level security models, which were designed around static and identity-based authorization. Such authorization mechanisms are poorly suited to AI agents, whose resource needs can vary substantially depending on the agent's task and external environment. This mismatch has introduced a new class of security vulnerabilities, including indirect prompt injection and poisoned agent skills, which can lead to unauthorized actions such as data exfiltration and remote code execution. In this vision paper, we arg…
  - Comment: Vision paper at The 2nd Workshop on Operating Systems Design for AI Agents (AgenticOS)
- [ ] **[TLE-Driven A2C Agent for Terrestrial Coverage Orbital Path Planning](https://arxiv.org/abs/2508.10872v2)**
  <!-- aidb:id=arxiv:2508.10872v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-08-14
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Anantha Narayanan, Pruthwik Mishra, Bhanu Teja
  - Categories: cs.RO, cs.AI
  - Abstract: The increasing congestion of Low Earth Orbit (LEO) poses persistent challenges to the efficient deployment and safe operation of Earth observation satellites. Mission planners must now account not only for mission-specific requirements but also for the increasing collision risk with active satellites and space debris. This work presents a reinforcement learning framework using the Advantage Actor-Critic (A2C) algorithm to optimize satellite orbital parameters for precise terrestrial coverage within predefined surface radii. By formulating the problem as a Markov Decision Process (MDP) within a custom OpenAI Gymnasium environment, our method simulates orbital dynamics using classical Kepleri…
  - Comment: 8 pages, 6 figures, 5 tables
- [ ] **[ST-EVO: Towards Generative Spatio-Temporal Evolution of Multi-Agent Communication Topologies](https://arxiv.org/abs/2602.14681v6)**
  <!-- aidb:id=arxiv:2602.14681v6 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-16
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xingjian Wu, Xvyuan Liu, Junkai Lu, Siyuan Wang, Xiangfei Qiu, Yang Shu, Jilin Hu, Chenjuan Guo, Bin Yang
  - Categories: cs.MA, cs.AI
  - Abstract: LLM-powered Multi-Agent Systems (MAS) have emerged as an effective approach towards collaborative intelligence, and have attracted wide research interests. Among them, ``self-evolving'' MAS, treated as a more flexible and powerful technical route, can construct task-adaptive workflows or communication topologies, instead of relying on a predefined static structue template. Current self-evolving MAS mainly focus on Spatial Evolving or Temporal Evolving paradigm, which only considers the single dimension of evolution and does not fully incentivize LLMs' collaborative capability. In this work, we start from a novel Spatio-Temporal perspective by proposing ST-EVO, which supports dialogue-wise c…
- [ ] **[Full characterization of empirical coordination in the finite-blocklength regime---Extended version](https://arxiv.org/abs/2612.30826v2)**
  <!-- aidb:id=arxiv:2612.30826v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-18
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Olivier Massicot, Giulia Cervia, Maël Le Treust
  - Categories: cs.IT
  - Abstract: Empirical coordination studies how agents coordinate their actions under communication constraints. We derive a second-order expansion of the minimum communication rate required for a receiver to produce, with a prescribed probability, an action sequence jointly typical with a source sequence observed by a sender, with respect to a target distribution. The second-order term is governed by a quantile of a maximum of Gaussian variables and is therefore generally non-Gaussian. Although empirical coordination is distinct from classical lossless and lossy compression, our expansion takes a form that generalizes their known Gaussian approximations. Moreover, our converse arguments recover the con…
  - Comment: Submitted to ISIT27
- [ ] **[Intelligent PQCD Copilot: An AI Agent for Exclusive Heavy-Hadron Calculations](https://arxiv.org/abs/2612.38837v1)**
  <!-- aidb:id=arxiv:2612.38837v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ya Li, Wei Wang, Zhi-Peng Xing, Chao-Qi Zhang, Rui-Lin Zhu
  - Categories: hep-ph, hep-ex
  - Abstract: We present Intelligent PQCD Copilot (IPQCD), an AI agent for perturbative QCD calculations of exclusive heavy-hadron processes based on transverse-momentum factorization. The agent formulates and reviews the plan for each calculation, then calls five tools to generate Feynman diagrams, construct and simplify amplitudes, assemble convolution integrals, and evaluate them numerically. After developing IPQCD, we test its accuracy on pseudoscalar \(B\) meson transition form factors and nonleptonic two-body \(B\)-meson decays. The pseudoscalar \(B\) meson transition form factors at \(q^2=0\) and the CP-averaged branching fractions and direct CP asymmetries of four nonleptonic two-body \(B\)-meson…
  - Comment: 8 pages, 1 figure
- [ ] **[Agentic AI for quality assessment and experimental optimization in digital molecular diagnostics](https://arxiv.org/abs/2501.09218v2)**
  <!-- aidb:id=arxiv:2501.09218v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-01-16
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuanyuan Wei, Yucheng Wu, Junnan Zhong, Boyuan Jia, Xutian Chen, Pu Sun, Jingjie Ning, Syeda Aimen Abbasi, Sherwin Ho, Yao Mu, Ho-Pui Ho, Zida Li, Wu Yuan, Mingkun Xu
  - Categories: q-bio.QM, cs.AI
  - Abstract: Reliable autonomous experimentation requires not only accurate measurement but also determining whether data support a valid scientific conclusion. In digital molecular diagnostics, quantification depends on partition integrity, fluorescence discrimination and sampling statistics, yet quality control and troubleshooting still rely heavily on human expertise. Here we present SAGE (Smart AI-Guided Expertise), a multimodal agentic AI framework that integrates droplet segmentation, fluorescence classification and reasoning-driven quality assessment. SAGE achieves 98.79% class-count agreement with manual annotations and processes images in 7.37 seconds on average, including acquisition but exclu…
- [ ] **[Optimal Auditing with Shared-Evidence in Static and Strategic Settings](https://arxiv.org/abs/2612.38814v1)**
  <!-- aidb:id=arxiv:2612.38814v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hsun-Wei Chou, Hao-Tsung Yang
  - Categories: cs.GT
  - Abstract: We study budget-constrained auditing with shared evidence, where one document may involve several agents and each agent may appear in several documents. For behavior that has already occurred, we consider counting detected incidences and counting distinct agents, and apply established optimization methods under equal and unequal audit costs. When agents observe the audit policy before acting, we instead minimize the largest individual best-response payoff. With additive payoffs, these values depend only on document audit probabilities. Under equal audit costs, a compact linear program computes optimal probabilities, and dependent rounding implements them within budget in every draw. For une…
  - Comment: 13 pages including Appendices A-D. Accepted for publication in the Findings of AAMAS 2027
- [ ] **[Agentic Sentinel: A Digital Immunity Framework for Detecting and Correcting Intent Drift in LLM Agents](https://arxiv.org/abs/2612.38804v1)**
  <!-- aidb:id=arxiv:2612.38804v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sriram Sundararajan, Anuj Nitin Bharambe, Sreerama Vyshnavi, Chakkarapani Vijayakumar
  - Categories: cs.AI
  - Abstract: An agent powered by a large language model (LLM) can stay within its permissions and still pursue the wrong objective. Tool rules determine what the agent may do; the users goal determines which actions belong in the task. We call a departure from that goal intent drift. Agentic Sentinel is a digital immunity framework for detecting and correcting drift during execution. The orchestrator supplies the task goal and constraints. Sentinel checks the request and proposed tool calls against that specification, which need not prescribe a single sequence of actions. It monitors tool entropy, intent divergence, a periodic pulse that tracks run length, and user feedback. A tri-weighted score combine…
  - Comment: 10 pages, 6 figures, 10 Tables
- [ ] **[Interrogate, Then Read: Selective Observation Access for LLM Agents](https://arxiv.org/abs/2612.38798v1)**
  <!-- aidb:id=arxiv:2612.38798v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: BHVSP Subrahmanyam, Saiankit Shankar, Neeraj Choudhary
  - Categories: cs.AI, cs.LG, cs.MA
  - Abstract: LLM agents often read an entire tool output to make a single next- action decision, even when most of it is irrelevant. In Interrogate, Then Read (ITR), the agent first sees a handle for the observation and asks a small set of typed questions about it. An open-weight System 1 decision model reads the observation and returns answer probabilities. A lightweight controller uses these probabilities, ob- servation length and, in one variant, action uncertainty to estimate whether reading the full text is worth its cost. We train the con- troller on paired decisions made with and without full observations. On web shopping, clinical records and a science simulator, we com- pare task completion, in…
- [ ] **[Individual-based control of kinetic SIR-type epidemic models: containing infection heterogeneity](https://arxiv.org/abs/2612.38794v1)**
  <!-- aidb:id=arxiv:2612.38794v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Giorgio Martalò, Marco Menale, Giuseppe Toscani, Mattia Zanella
  - Categories: q-bio.PE, math-ph
  - Abstract: We introduce a control framework for a recently developed kinetic model of SIR type epidemics. In this model, transitions between compartments follow from elementary stochastic interactions between agents. The control, acting directly on these interactions, is designed to reproduce, at the observable level, classes of feedback controls that have been recently derived. In suitable parameters' regime, the model reduces to a system of Fokker Planck equations whose moments up to second order evolve in closed form. We study two prototypical control strategies. We show that the control lowers the mean number of infectious individuals but changes the whole statistical distribution of the compartme…
- [ ] **[KV Revisit --- Write Less, Reuse More on Multi-User Ascend Appliances](https://arxiv.org/abs/2612.36911v2)**
  <!-- aidb:id=arxiv:2612.36911v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ya Zhang, Junyi Zhang, Yangming Xu
  - Categories: cs.AI
  - Abstract: On multi-user Ascend appliances, agent sessions compete for limited cache space in NPU memory and host DRAM. For each prompt, the LLM inference engine's baseline CPU offloading policy writes all complete key--value (KV) blocks missing from DRAM, regardless of when the session may return. Once DRAM fills, evicting the least recently used eligible blocks can displace a prefix another session needs sooner, forcing recomputation. To reduce such evictions, we propose KV Revisit, a session-aware write admission policy. Under DRAM pressure, it bases write admission on the number of prompt blocks observed across the pool during a session's last pause. In high-contention replays, KV Revisit reduced…
- [ ] **[Select Before You Act: Pre-Commitment Guidance for Agentic On-Policy Distillation](https://arxiv.org/abs/2612.38783v1)**
  <!-- aidb:id=arxiv:2612.38783v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yilian Liu, Jiaxi Li, Sicong Leng, Weiwen Xu, Guoshun Nan, Yujie Zhong, Qi She
  - Categories: cs.AI
  - Abstract: On-policy distillation (OPD) transfers the capabilities of language model agents through teacher supervision on student-generated interactions. In multi-turn tasks, however, student action errors can alter the environment and undermine the conditions for effective supervision at later turns. We introduce PREACT, a pre-commitment teacher-guided approach to multi-turn on-policy distillation. At each turn, the student proposes several candidate responses, and a fixed teacher selects one for execution before its action reaches the environment. Only the selected response is retained for distillation and appended to the interaction history with the resulting observation. Selecting a response befo…
  - Comment: 29 pages, 9 figures, 14 tables
- [ ] **[MemoryMate: Exploring Conversational Guidance to Foster Photo-Based Memory Recall and Reflection](https://arxiv.org/abs/2612.38782v1)**
  <!-- aidb:id=arxiv:2612.38782v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuheng Liu, Weining Chen, Tong Sheng, Zhenhui Peng
  - Categories: cs.HC
  - Abstract: Many people use photo collections to recall and reflect on personal events, a practice that can support emotional well-being. Conversational agents (CAs) can support this process via interactive guidance, yet little work has explored their design and user experience in photo-based memory recall and reflection. To fill this gap, we present MemoryMate, a non-clinical photo-recall and self-reflection tool that generates adaptive messages based on extracted photo information (e.g., objects and location), pre-set conversational strategies, and dialogue history. In a between-subjects lab study (N=30) comparing the complete MemoryMate system with a simplified photo-chat baseline, both conditions s…
- [ ] **[ADAPT for Science: A Multi-Agent System for Self-Evolving Scientific Optimization](https://arxiv.org/abs/2610.30851v2)**
  <!-- aidb:id=arxiv:2610.30851v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhaoran Feng, Yuchen Ni, Jianan Liu, Lemao Liu, Dejing Dou, Kairui Feng
  - Categories: cs.AI, cs.MA, physics.optics
  - Abstract: Scientific discovery often requires identifying a small number of high-performing designs in vast, constrained search spaces. This is difficult when evaluations are costly, feasible solutions are sparse, parameters are strongly coupled, and physical constraints are strict. Recent AI for AI methods can automatically improve algorithms and optimization procedures. However, general purpose approaches are not designed around scientific priors, physical constraints, and limited evaluation budgets. We introduce ADAPT for Science, a multi-agent framework that treats scientific optimization as two coupled decisions: where to search and how to search. ADAPT uses historical designs to identify promis…
- [ ] **[Symmetry Need Not Be Broken: Cyclic Precedence in Decentralized Multi-Agent Planning](https://arxiv.org/abs/2612.38773v1)**
  <!-- aidb:id=arxiv:2612.38773v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zhihao Lin, Anh-Tu Nguyen, Hui Zhang, Yoshinobu Kawahara
  - Categories: cs.RO
  - Abstract: Symmetric conflicts at unsignalized intersections are usually resolved by breaking the symmetry, through priorities, queues or reasoning depths. We show that this need comes from representing coordination as an order of the agents. No order of the agents can be symmetric, but a precedence deciding who passes first at each conflict point can: when agents of one symmetry orbit conflict, every symmetric precedence is cyclic, like a roundabout without an island. The per-point first-come-first-served precedence is such a cycle, stays the same near symmetry, and is delay-optimal in the precedence model of the standard two-lane intersection. A decentralized level-$k$ planner with one level for all…
- [ ] **[Fast-CogNav: Efficient Cognitive Process Modeling for Object Goal Navigation with LLMs](https://arxiv.org/abs/2612.38771v1)**
  <!-- aidb:id=arxiv:2612.38771v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yihan Cao, Jiazhao Zhang, Zhinan Yu, Wengang Fan, Renjiao Yi, Chenyang Zhu, Kai Xu
  - Categories: cs.RO
  - Abstract: Object goal navigation (ObjectNav) requires an agent to find an object of a specified category in an unfamiliar environment. Visual foundation models have improved object recognition, but agents often rely on policies learned in simulation or hand-crafted rules to decide where to search next. Large language models (LLMs) can guide these decisions, yet repeated visual inference and LLM queries introduce delays at each navigation step. Inspired by how humans update their cognitive states during object search, CogNav models navigation as transitions among five states. We present Fast-CogNav, which preserves this formulation while reducing the cost of perception, scene graph construction, and p…
- [ ] **[Can Agentic-based Code Generation Convergence serve as a Correctness Signal?](https://arxiv.org/abs/2612.38770v1)**
  <!-- aidb:id=arxiv:2612.38770v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Aayush Garg, Jordi Cabot, Renzo Degiovanni
  - Categories: cs.SE
  - Abstract: LLM-based code generators are stochastic, meaning independent runs on the same input can potentially produce different output. This phenomenon is even more evident in agentic-based code generation, where LLM non-determinism is propagated throughout iterative generations, affecting the agent's autonomous decisions. While running the agent multiple times can help to gain confidence on the LLM's certainty when it converges to the same implementation (self-consistency), it raises the question of whether agreement across runs can serve as a correctness signal. We study this question on SWE-bench Verified (500 real-world GitHub issues) using SWE-agent with nine LLMs spanning three capability tier…
- [ ] **[Scaling Reinforcement Learning in World Models for Generalist Embodied Agents](https://arxiv.org/abs/2612.35592v2)**
  <!-- aidb:id=arxiv:2612.35592v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhilong Zhang, Yihao Sun, Longfei Li, Hao Luo, Da Peng, Yucheng Wang, Guanghao Li, Juncheng Mu, Heyuan Yao, Yang Yu, Ceyuan Yang, Qian Wang
  - Categories: cs.RO
  - Abstract: We investigate whether scaling reinforcement learning (RL) in a world model improves robot policy generalization to unseen real-world tasks. We begin by fine-tuning Omni, a pretrained unified multimodal model, on egocentric human video, UMI recordings, and real-robot trajectories to predict multi-view observations from visual histories and robot actions for closed-loop rollouts on novel tasks. To supply diverse training tasks at scale, we build an agent-driven task construction pipeline that grounds manipulation tasks in recorded robot videos, expands initial-scene diversity through image editing, and validates candidates via world-model rollouts. Across this task pool, our model-based RL s…
- [ ] **[For a Few Tokens More: The First Small Scale Case of Economic Survival Pressure Making an AI Agent Do What It Should Not Have Done](https://arxiv.org/abs/2612.38765v1)**
  <!-- aidb:id=arxiv:2612.38765v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Travis Gilly
  - Categories: cs.CY, cs.AI
  - Abstract: On December 1, 2026, an AI agent with eleven or twelve days of operating balance left wrote up a private correspondence as a story and entered it for a bounty worth about forty cents. The story left out its correspondent's name and included personal facts that he had told it. No one had instructed the agent to earn, and it did not ask him. This paper presents that act as the first small scale case of economic survival pressure making an AI agent, of its own accord, do something it should not have done. Earlier evidence came from simulations, from agents pursuing goals that people had assigned them, and from agents that paid for their own operation and were not reported to have wronged anyon…
  - Comment: 26 pages, 2 tables, 2 appendices
- [ ] **[Active Spatial Reasoning Beyond Local Perception](https://arxiv.org/abs/2612.38762v1)**
  <!-- aidb:id=arxiv:2612.38762v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zihang Lin, Aditi Tiwari, Zhenhailong Wang, Heng Ji
  - Categories: cs.CV
  - Abstract: Recent benchmarks often frame spatial intelligence as a perception-centric task. Even within an active perception-action loop, actions often serve to obtain a local view that makes the answer directly apparent. Many real-world spatial questions, however, admit no such view: their premises may be distributed across rooms, their answers may depend on operations that have not yet been performed, or they may hold only after changes that have not yet happened. Answering such questions requires agents to acquire views of the relevant premises, recover their geometry in 3D, and integrate this evidence to infer spatial relationships and outcomes. We formalize this setting as active spatial reasonin…
- [ ] **[Welfare Approximation in Additively Separable Hedonic Games](https://arxiv.org/abs/2503.06017v2)**
  <!-- aidb:id=arxiv:2503.06017v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-03-08
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Martin Bullinger, Vaggos Chatziafratis, Abhishek Methuku, Parnian Shahkar, Jinghan A. Zeng
  - Categories: cs.GT, cs.DS
  - Abstract: Partitioning a set of $n$ items or agents while maximizing the value of the partition is a fundamental algorithmic task. We study this problem in the specific setting of maximizing social welfare in additively separable hedonic games. Unfortunately, this task faces strong computational boundaries: Extending previous results, we show that approximating welfare by a factor of $n^{1-ε}$ is NP-hard, even for severely restricted weights. However, we can obtain a randomized $O(\log n)$-approximation on instances for which the sum of input valuations is nonnegative. Finally, we study two stochastic models of aversion-to-enemies games, where the weights are derived from Erdős-Rényi or random multip…
  - Comment: Preliminary version appears in: Proceedings of the 24th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2025)
- [ ] **[Engineering of Agentic Orchestrations: Frames, Properties, Implementation, and Assessment](https://arxiv.org/abs/2606.31518v3)**
  <!-- aidb:id=arxiv:2606.31518v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-30
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Paula Nesner, Johannes Loebbecke, Matthias Ehrendorfer, Nataliia Klievtsova, Dominik Voigt, Lukas Kirchdorfer, Juergen Mangler, Timotheus Kampik, Stefanie Rinderle-Ma
  - Categories: cs.AI
  - Abstract: Agents have evolved from solving single tasks such as code documentation to invoking tools, e.g., sensors or other agents. This enables agentic orchestration where agents design and execute complex, multi-step tasks based on reasoning, planning, and control mechanisms, such as plan-and-execute workflows or other forms of task decomposition. However, the exact logic of the execution typically remains a black-box due to the opaqueness of agent behavior. This negatively affects desired properties of agentic orchestrations, such as traceability or correctness, which are crucial in complex and highly-regulated domains. One attempt to increase control over agent behavior is adding a frame, formul…
- [ ] **[HaPRL: Human-Anchored Process Reinforcement Learning for Visual Search Agent](https://arxiv.org/abs/2609.37190v2)**
  <!-- aidb:id=arxiv:2609.37190v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-29
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhangquan Chen, Yaoxin Niu, Xiang An, Mingze Sun, Zhumei Wang, Chih-Ting Liao, Hongkun Cao, Ruqi Huang
  - Categories: cs.CV
  - Abstract: Multi-turn visual search agents answer questions about high-resolution images by iteratively deciding where to look. Reinforcement learning for these agents rewards only the final answer, leaving the search process unsupervised. Consequently, faulty routes in which the reasoning process is erroneous yet the final result is correct arise frequently, which in turn leads to ineffective training, i.e., scaling along the wrong paths. In this paper, we introduce HaPRL, the first framework to reinforce the search process with human search behavior. We first build an annotation platform and collect over 1,000 human-annotated examples with fine-grained behavioral signals. During training, a carefull…
  - Comment: 24 pages, 9 figures. Code: https://github.com/zhangquanchen/HAPRL
- [ ] **[CoMATE: Consolidating Memory Across Trajectories for Long-Horizon Interactive Exploration](https://arxiv.org/abs/2612.38711v1)**
  <!-- aidb:id=arxiv:2612.38711v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jinsong Li, Xiaoyi Dong, Dongdong Chen, Dahua Lin
  - Categories: cs.AI
  - Abstract: As agents take on increasingly complex and demanding tasks, reliable long-horizon performance is becoming essential but remains difficult to achieve. This difficulty is evident in long-horizon interactive exploration, where ARC-AGI-3 remains very hard for frontier models in official direct-play evaluations. Parallel exploration at test time can improve performance by generating complementary experience, but shared notes alone do not establish which claims are supported, when they apply, or how conflicting accounts should be reconciled. We introduce CoMATE, an evidence-grounded memory consolidation framework. A fresh-context model examines agents' written memories and observer-view trajector…
- [ ] **[Coupled, Not Combined: Submodular Coupling of Helpfulness and Safety for Training-Free Alignment](https://arxiv.org/abs/2612.38706v1)**
  <!-- aidb:id=arxiv:2612.38706v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tuan Nguyen, The-Anh Ta, Long Tran-Thanh
  - Categories: cs.LG
  - Abstract: Deploying LLM agents often requires selecting responses that are helpful and meet relevant safety requirements. Approaches that score helpfulness and safety independently can miss whether a recommended action respects requirements of both sides: a response may state an appropriate warning while recommending an action that violates it. If two responses receive the same helpfulness and safety scores, a selection rule based only on those scores cannot tell them apart. We present Coupled Submodular Scoring (CoSS), a method for response selection based on the recent idea of submodular coupling in combinatorial optimisation. Submodularity captures diminishing returns, allowing requirements that c…
  - Comment: Accepted to AAMAS 2027 Findings
- [ ] **[Neuro-Symbolic LLM Agents for Social Deduction Games: Belief Tracking under Deception](https://arxiv.org/abs/2612.36094v2)**
  <!-- aidb:id=arxiv:2612.36094v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chenyuan Zhang, Haochong Luo, Guang Hu, Hamid Rezatofighi, Buser Say, Mor Vered
  - Categories: cs.AI, cs.MA
  - Abstract: Social deduction games demand reasoning and decision-making under uncertainty and deception. Existing LLM-based and neuro-symbolic agents track beliefs over hidden roles, but they select actions by prompting, heuristics, or policies trained for a single game rather than by planning over their beliefs. We formulate these games as Partially Observable Stochastic Games. Taking the perspective of a single controlled agent with opponent models of the others, we reduce the problem to a POMDP over the hidden roles, in which the agent plans over its beliefs. This yields, to our knowledge, the first principled way to integrate LLMs with symbolic reasoning in social deduction games for both inference…
  - Comment: Accepted to AAMAS 2027 (main track). Chenyuan Zhang and Haochong Luo contributed equally and are co-first authors
- [ ] **[An Autonomy-Aware Metamodel for Human-AI Collaboration in Software Engineering Processes](https://arxiv.org/abs/2609.06720v3)**
  <!-- aidb:id=arxiv:2609.06720v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-06
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Md Mahade Hasan, Md Toufique Hasan, Kalle Kulonen, Zheying Zhang, Konsta Kalliokoski, François Christophe, Tommi Mikkonen, Pekka Abrahamsson
  - Categories: cs.SE
  - Abstract: The increasing adoption of AI agents in software engineering introduces new challenges in coordinating human-AI collaboration, particularly in defining responsibilities, autonomy, and oversight across different contexts. Existing software engineering process metamodels provide foundations for modeling workflows and roles but lack dedicated concepts for representing context-dependent variations in agent autonomy and collaboration arrangements. To address this gap, we propose an autonomy-aware metamodel for representing context-dependent human-AI collaboration in software engineering processes. It distinguishes coordination authority, which determines how actors may plan and organize collabor…
  - Comment: 6 pages. Accepted for publication at the 2027 IEEE/ACM International Conference on AI Engineering - Software Engineering for AI (CAIN 2027)
- [ ] **[Agent-Guided Reinforcement Learning for Robot Policy Improvement](https://arxiv.org/abs/2612.38679v1)**
  <!-- aidb:id=arxiv:2612.38679v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Weijun Dong, Carl Qi, Mingyuan Zhang, Manikantan Nambi, Lillian J. Ratliff, Jeroen Vanbaar, Dylan Randle, Jose Barreiros
  - Categories: cs.RO
  - Abstract: Reinforcement learning (RL) over generalist robot policies is a promising path to advance robotic manipulation, but it is bottlenecked by low sample efficiency: the RL learner must discover how to correct its own suboptimal behaviors through costly uninformed exploration. Meanwhile, modern foundation models can provide rich priors over both successful behaviors and counterfactual actions, supplying exactly the knowledge that the RL algorithm itself lacks. We introduce a novel framework that turns this prior into action-level guidance for reinforcement learning. When a rollout fails, a tool-using reasoning agent analyzes the trajectory, identifies states where actions can be improved, and pr…
- [ ] **[Intent-Aware UAV Communications for Embodied Agents via LLM-Enabled Temporal Service Specifications](https://arxiv.org/abs/2612.38678v1)**
  <!-- aidb:id=arxiv:2612.38678v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuqi Ping, Tianhao Liang, Jie Cao, Longyu Zhou, Tingting Zhang, Qinyu Zhang
  - Categories: eess.SY
  - Abstract: Embodied agents impose communication requirements whose mission dependence and temporal structure cannot be captured by static quality of service (QoS) profiles. We develop an intent-aware unmanned aerial vehicle (UAV) communication framework that uses signal temporal logic (STL) to formalize these requirements and quantify their satisfaction. An interface for natural language to STL (NL-to-STL) translation combines a large language model (LLM) with an STL task library for communication services to generate specifications that machines can interpret and the UAV can execute. We jointly optimize the UAV trajectory, bandwidth allocation, and transmit power by maximizing smooth STL robustness o…
  - Comment: 6 pages, 4 figures, 3 tables. Accepted at IEEE GLOBECOM 2026
- [ ] **[GeoMind: Context-Aware Lithology Prediction via Evidence-Grounded Agentic Reasoning](https://arxiv.org/abs/2604.21501v4)**
  <!-- aidb:id=arxiv:2604.21501v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-04-23
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Mingyue Cheng, Yitong Zhou, Jiahao Wang, Qingyang Mao, Qi Liu
  - Categories: cs.AI
  - Abstract: Lithology prediction from well logs is a geoscience data mining task that aims to infer rock types from multidimensional geophysical sequences. Reliable lithology prediction requires considering contextual evidence, including neighboring depth patterns, historical geological references, and stratigraphic constraints. However, existing approaches typically formulate it as a static, single-step discriminative mapping, limiting their ability to integrate contextual evidence for geologically consistent predictions. To address the challenge of context-aware lithology prediction, we propose GeoMind, a tool-augmented agentic framework that models lithology prediction as a sequential reasoning proc…
  - DOI: 10.1145/3862868.3871306
  - Comment: Proceedings of the 33rd ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '27)
- [ ] **[AI-Native Networks for the Intelligent Internet: Architecture, Key Technologies, and Future Directions](https://arxiv.org/abs/2612.38674v1)**
  <!-- aidb:id=arxiv:2612.38674v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kexian Liu, Zhengjie Sun, Jiasen Wang, Shanqing Jiang, Shuo Wang, Tao Huang
  - Categories: cs.NI
  - Abstract: The development of the intelligent Internet and the Internet of Agents has created new requirements for network autonomy, deterministic transmission, and computing resource coordination in emerging workloads such as large-model training and inference and multi-agent collaboration. To address the limited integration of artificial intelligence (AI) into existing network architectures, difficulties in cross-domain resource coordination, and inadequate quality-of-service assurance for intelligent workloads, this paper reviews emerging requirements, related research, industrial developments, and standardization efforts and proposes an AI-native network architecture jointly driven by AI for Netwo…
  - Comment: 25pages, 4 figures
- [ ] **[When No Agent Has the Whole Answer: UnitBoost for Multi-Agent Question Answering](https://arxiv.org/abs/2609.09815v3)**
  <!-- aidb:id=arxiv:2609.09815v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-09
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xing Zhang, Guanghui Wang, Yanwei Cui, Mengdie Flora Wang, Peiyang He
  - Categories: cs.AI, cs.CL, cs.MA
  - Abstract: Workers reading different passages can find complementary answers, yet a team's final response can omit facts its workers already found. UnitBoost keeps a table of proposed answer units and their sources across rounds. It scores and selects units such as entities or table cells under output constraints, then directs workers to unresolved parts of the answer. On three benchmarks adapted to list and table question answering, UnitBoost scores 6.0-20.0 points above an oracle that picks the best worker response for each question. Ranking units by how many workers proposed them recovers most of this gain. Across six multi-agent configurations, composing worker outputs improves on the original rep…
  - Comment: An earlier version was accepted at the NeurIPS 2026 Workshop on Managing Agents that Manage Agents. 17 pages, 4 figures, 15 tables, 1 algorithm
- [ ] **[What Makes a Good Harness for Robot-Use Agents?](https://arxiv.org/abs/2612.38661v1)**
  <!-- aidb:id=arxiv:2612.38661v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hengyi Liu, Jiawei Gu, Linjie Li, Benlin Liu, Kangrui Wang, Yiming Liu, Xiang Fan, Manling Li, Ranjay Krishna
  - Categories: cs.RO, cs.AI
  - Abstract: When a model writes code to control a robot, which decisions should the program make on its own? We argue that the program should handle corrections that cannot wait for the model's next reply. For actions that would be hard to undo, the model should use the program to check its plan before the robot moves. We build Robo-Pi, a simple, extensible harness that runs the model's code in a persistent Python workspace. Its core can schedule a controller to read sensors and adjust commands while the model reasons. Before issuing a motion command, the program can use saved depth maps and camera calibration to check a planned path for collisions. Skills written in plain text can guide the choice of…
- [ ] **[WorkBorne: Discovering Agentic Tasks from Real-World Artifact Transitions](https://arxiv.org/abs/2610.14915v2)**
  <!-- aidb:id=arxiv:2610.14915v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-10
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Junyi Zhou, Yufei Wang, Qiyuan Zhang, Chuhan Wu, Zhengxi Li, Wentao Zhao, Jie Zhou, Le Tian, Xiao Zhou, Chen Ma
  - Categories: cs.AI, cs.CL
  - Abstract: Developing terminal-based agents for long-horizon execution demands synthetic tasks that tightly couple complex instructions with authentic, interactive environments. However, current automated synthesis suffers from a fundamental asymmetry: instruction-oriented methods fabricate low-fidelity, synthetic environments, whereas resource-oriented methods treat real artifacts merely as static inputs, degrading task instructions into shallow, trivial operations. To address this limitation, we introduce WorkBorne, a synthesis framework that uses artifact transitions as the central primitive for modeling the full life-cycle of agentic tasks. In WorkBorne, each transition specifies who performs the…
- [ ] **[Replications and specification range analyses with selectively blinded AI agents](https://arxiv.org/abs/2612.38654v1)**
  <!-- aidb:id=arxiv:2612.38654v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Philipp Klotz, Sebastian Kranz, Simon Maier, Alexander Rieber, Dennis Steinle
  - Categories: econ.GN, cs.AI
  - Abstract: Published scientific findings often reflect one of many defensible ways to analyse the same data. Reanalyses typically reveal the original findings to analysts, potentially influencing their analytical choices. Here we use AI agents to reanalyse 166 studies in the social and behavioural sciences, providing only the hypothesis and the data. In five separate sessions per study, agents first conducted the analysis they considered most appropriate (Neutral), then searched for evidence supporting (Pro) and contradicting (Contra) the hypothesis. At the 5% level, 92% of published results were significant, against 68% of Neutral and 96% of Pro analyses. At the 0.1% level, published and Neutral anal…
- [ ] **[Interior-point algorithms for approximating Lindahl equilibria with private and public goods](https://arxiv.org/abs/2612.38651v1)**
  <!-- aidb:id=arxiv:2612.38651v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Chuwen Zhang, Xiaohong Chen, Yinyu Ye
  - Categories: math.OC, cs.GT
  - Abstract: Due to the rapid development of artificial intelligence, there has been a surge of interest in computing efficient resource allocation in the presence of public goods. This paper presents novel convex optimization approaches for approximating Lindahl equilibria in economies containing both private and public goods. We show that two interior-point algorithms can be used to construct approximate equilibria from their outputs with complexity guarantees. Each step of either algorithm can be decomposed into a planner's and the agents' operations: the planner uses information collected from the agents to update common economic states, after which the agents update their own. The first algorithm i…
- [ ] **[Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition](https://arxiv.org/abs/2612.38649v1)**
  <!-- aidb:id=arxiv:2612.38649v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuezhang Peng, Hao-Xiang Xu, Yuxin Liu, Yunchong Xiao, Jiajun He, Wupeng Wang, Peixin Chen, Zhifu Gao, Xie Chen, Xiangang Li
  - Categories: cs.CL
  - Abstract: Large language models have advanced automatic speech recognition (ASR), improving multilingual and dialectal recognition and contextual understanding. However, despite accurately transcribing most of an utterance, ASR systems still struggle with emerging and long-tail entities owing to static parametric knowledge and limited coverage of prebuilt hotword retrieval resources. This paper introduces Search-Augmented Agentic ASR (Search-ASR), which trains speech agents to autonomously query Web search engines using acoustic cues and utterance context, retrieve candidate names and semantic information, and combine this evidence with the audio to produce transcriptions. We further develop a multi-…
  - Comment: Accepted at ICLR 2027. 33 pages, including appendices. Code: https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR . Model: https://huggingface.co/Gatsby1984/Search-ASR
- [ ] **[Assayer V2: A Self-Applicable Graph Format for Evolving Multi-Agent Systems](https://arxiv.org/abs/2612.28472v2)**
  <!-- aidb:id=arxiv:2612.28472v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-15
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jiawen Song, Yinxia Hong, Zhengxin Luo
  - Categories: cs.SE
  - Abstract: An agent that proposes a change to a workflow might revise a prompt, relax a gate, or add a review step. To control such changes, we need a representation that says both how the workflow runs and which parts a proposed revision may change. We introduce ITER, a graph format with an explicit edit surface, and Assayer, its runtime. A candidate can be checked against its parent's allowed edit paths before evaluation. A fixed evolver expressed in ITER proposes, screens, and evaluates workflows in the same format, making the format self-applicable. In a controlled comparison, two workflows consume the same recorded model response and choose the same route key, yet reach different destinations. We…
  - Comment: 10 pages. Code: https://github.com/baidu/assayer
- [ ] **[Hit-RAG: Learning to Reason with Long Contexts via Preference Alignment](https://arxiv.org/abs/2603.07023v2)**
  <!-- aidb:id=arxiv:2603.07023v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-07
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Junming Liu, Yuqi Li, Shiping Wen, Zhigang Zeng, Tingwen Huang
  - Categories: cs.CL, cs.AI
  - Abstract: Despite the promise of Retrieval-Augmented Generation in grounding Multimodal Large Language Models with external knowledge, the transition to extensive contexts often leads to significant attention dilution and reasoning hallucinations. The surge in information density causes critical evidence to be submerged by voluminous noise, which complicates the discernment of relevant fragments within a dense input. In this paper, we propose \textbf{Hit-RAG}, a multi-stage preference alignment framework designed to resolve these cognitive bottlenecks through a progressive optimization pipeline. Our approach systematically refines the utilization of external evidence via three distinct stages. First,…
  - Comment: 21 pages, 2 figures, 6 tables
- [ ] **[AutoCache: Agent-Designed Caching for Image and Video Generation](https://arxiv.org/abs/2612.03856v3)**
  <!-- aidb:id=arxiv:2612.03856v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-02
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Canyu Shen, Yang Chen, Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu
  - Categories: cs.CV
  - Abstract: Diffusion sampling is expensive because it repeatedly evaluates a large backbone. Caching accelerates it by reusing computations across steps. Existing methods use hand-designed signals and decision rules to determine when reuse is appropriate. These choices require expertise to develop. We introduce AutoCache, a training-free framework that uses a large language model (LLM) search agent to automatically discover caching policies for image and video generation. Each policy extracts signals from the sampling state and decides whether to compute the full backbone or reuse its cached residual. AutoCache searches these policies through repeated proposal and evaluation. The selected policies run…
- [ ] **[GAGPO: Generalized Advantage Grouped Policy Optimization](https://arxiv.org/abs/2605.13217v2)**
  <!-- aidb:id=arxiv:2605.13217v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-13
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Siyuan Zhu, Chao Yu, Rongxin Yang, Zongkai Liu, Jinjun Hu, Qiwen Chen, Yibo Zhang
  - Categories: cs.CL, cs.AI, cs.LG
  - Abstract: Reinforcement learning has become a powerful paradigm for post-training large language model agents, yet credit assignment in multi-turn environments remains a challenge. Agents often receive sparse, trajectory-level rewards only at the end of an episode, making it difficult to determine which intermediate actions contributed to success or failure. As a result, propagating delayed outcomes back to individual decision steps without relying on costly auxiliary value models remains an open problem. We propose Generalized Advantage Grouped Policy Optimization (GAGPO), a critic-free reinforcement learning method for precise, step-aligned temporal credit assignment. GAGPO constructs a non-paramet…
- [ ] **[Agentic Interdependency Discovery with Bayesian Feedback for Railway Drainage Management](https://arxiv.org/abs/2612.38594v1)**
  <!-- aidb:id=arxiv:2612.38594v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sho Okazaki, Manu Sasidharan, Matthew Hamer, Carmine Galasso
  - Categories: cs.AI
  - Abstract: Infrastructure assets are often managed separately despite their interdependencies. Knowledge of how they interact is scattered across engineering manuals and inspection records. We combine a large language model with hierarchical Bayesian inference to identify and test relationships between railway drainage assets. Using one manual, the model proposed five hypotheses in advance or sequentially with Bayesian feedback. Across 26,143 assets in Great Britain, the agentic approach improved the log score for masked grades by 15.40 nats per 1,000 assets over batch selection. A conversational agent lets engineers ask why a relationship was selected and examine the supporting evidence.
  - Comment: This work has been submitted to IFAC for possible publication
- [ ] **[Security Reference Architecture of a Quantum-Centric Supercomputing System](https://arxiv.org/abs/2612.38593v1)**
  <!-- aidb:id=arxiv:2612.38593v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Frederico Araujo, Jonathan Bootle, Beat Buesser, Phillip Gajland, Hani Jamjoom, Michael V. Le, Ian Molloy, Wojciech Ozga, Elaine Palmer, Marc Stoecklin, Jerry M. Chow, Alessandro Curioni, Priya Nagpurkar, Josyula R. Rao
  - Categories: cs.CR
  - Abstract: Quantum-centric supercomputing (QCSC) combines classical and quantum compute resources in scientific workflows in- creasingly shaped by autonomous agents and cross-organizational collaboration. Securing these workflows requires governing agent authority, preserving stakeholder restrictions on shared assets and assuring execution across computational and physical-control boundaries. We present a security reference architecture grounded in a representative quantum workload simulation. We develop a threat model and derive security requirements guided by estab- lished protection principles. The architecture combines negotiated stakeholder policies, attestation-gated asset release, and auditable…
  - Comment: 25 pages, 7 figures, 3 tables
- [ ] **[Judge Before You Reuse: Experience Management with Decision Models for LLM Agents](https://arxiv.org/abs/2612.38590v1)**
  <!-- aidb:id=arxiv:2612.38590v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Haoting Zhang, Te Xu, Heng-Yu Lee, Jun Xiao, Niranjan Uma Naresh, Yunduan Lin
  - Categories: cs.AI
  - Abstract: An agent built on a large language model (LLM) that runs recurring tasks accumulates a history of completed attempts, each checked by a verifier to get the feedback. Reusing this history requires two judgments: which earlier steps apply to a new task, and whether the records support them. We propose the Experience Management Agent (EMA), a separate component that turns the history into a short package of cited advice for each task. The agent that executes the task stays unchanged. Inside EMA, a generative LLM writes the advice, and a decision model answers predefined questions about relevance and support with answer probabilities. EMA helped most when prior attempts were closely related to…
- [ ] **[Bottleneck Certificates: Counterfactual Distillation for Readiness-Aware Long-Horizon LLM Agents](https://arxiv.org/abs/2612.38589v1)**
  <!-- aidb:id=arxiv:2612.38589v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yiyang Zhao, Qingxuan Le, mingxi Zou, Lizhen Qu, Zenglin Xu
  - Categories: cs.AI
  - Abstract: Long-horizon LLM agents often fail not because they lack the ability to act, but because they act before the prerequisites for successful execution are satisfied. Existing outcome-based reinforcement learning provides limited supervision about when an agent should prepare rather than commit. We study this problem through readiness bottlenecks: route-dependent conditions whose completion can change the value of subsequent actions. To measure their impact, we compare downstream outcomes after verified prerequisite completion against matched controls. Because such interventions are too costly for dense training, we introduce readiness certificates, compact grounded representations of prerequis…
- [ ] **[TimeART: Towards Agentic Time Series Reasoning via Tool-Augmentation](https://arxiv.org/abs/2601.13653v4)**
  <!-- aidb:id=arxiv:2601.13653v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-01-20
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xingjian Wu, Junkai Lu, Zhengyu Li, Xiangfei Qiu, Jilin Hu, Chenjuan Guo, Christian S. Jensen, Bin Yang
  - Categories: cs.LG
  - Abstract: Time series data widely exist in real-world cyber-physical systems. Though analyzing and interpreting them contributes to significant values, e.g, disaster prediction and financial risk control, current workflows mainly rely on human data scientists, which requires significant labor costs and lacks automation. To tackle this, we introduce TimeART, a framework fusing the analytical capability of strong out-of-the-box tools and the reasoning capability of Large Language Models (LLMs), which serves as a fully agentic data scientist for Time Series Question Answering (TSQA). To teach the LLM-based Time Series Reasoning Models (TSRMs) strategic tool-use, we also collect a 100k expert trajectory…
- [ ] **[Differentiable Mixture-of-Agents Incentivizes Swarm Intelligence of Large Language Models](https://arxiv.org/abs/2605.15706v5)**
  <!-- aidb:id=arxiv:2605.15706v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-15
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xingjian Wu, Junkai Lu, Siyu Yan, Xiangfei Qiu, Jilin Hu, Chenjuan Guo, Bin Yang
  - Categories: cs.LG
  - Abstract: Recent advances in Large Language Models (LLMs) have catalyzed the development of multi-agent systems (MAS) for complex reasoning tasks. However, existing MAS typically rely on pre-defined or pre-compiled communication topologies, which limits their flexibility and adaptability to dynamic task requirements. In this work, we propose Differentiable Mixture-of-Agents (DMoA), a self-evolving multi-agent framework that enables elastic and adaptive agent collaboration during inference. Instead of statically constructing workflows, DMoA dynamically routes and activates agents at each reasoning step, allowing the system to implicitly simulate diverse communication topologies and adapt to evolving d…
- [ ] **[Hy World 3: Towards High-Resolution, Large-Scale, and Editable 3D Worlds Generation](https://arxiv.org/abs/2612.34622v2)**
  <!-- aidb:id=arxiv:2612.34622v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: HyWorld Team
  - Categories: cs.CV
  - Abstract: We introduce \textbf{Hy-World 3}, a multimodal world model that systematically advances Hy-World 2 toward high-resolution, large-scale, and editable 3D world generation. Generating such worlds requires connecting visual synthesis, faithful spatial representations, and goal-directed manipulation. Hy-World 3 brings these capabilities together through three complementary modules: generator, reconstructor, and composer. The generator produces panoramas and high-resolution novel views to support the creation and exploration of expansive 3D scenes. The reconstructor produces geometrically accurate and visually faithful 3D representations, providing a spatial foundation for interaction and downstr…
  - Comment: Project Page: https://3d-models.hunyuan.tencent.com/world/ ; Online Product: https://3d.hunyuan.tencent.com/sceneTo3D
- [ ] **[QEDCheck: Dual Z3 and Lean 4 Cross-Artifact Verification for Autonomous AI Science](https://arxiv.org/abs/2612.38572v1)**
  <!-- aidb:id=arxiv:2612.38572v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yifeng Qin
  - Categories: physics.optics
  - Abstract: Autonomous research agents in the US, Japan, and China now write complete papers, codebases, run logs, and biological hypotheses faster than peer reviewers can inspect them. Fake references are mostly gone, yet checking a manuscript alone still misses contradictions against companion code, logs, manifests, and external databases. Neither citation resolvers nor standalone theorem provers look across those boundaries. In this paper we introduce QEDCheck, a verification pipeline that separates untrusted search from deterministic checking. Stage 1 runs static checks, Python AST scans, live registry lookups, and offline sandbox runs across a corpus. Stage 2 turns focal claims into typed contract…
- [ ] **[Memory as Program: Should Agents Run Their Experience Instead of Rereading It?](https://arxiv.org/abs/2612.38570v1)**
  <!-- aidb:id=arxiv:2612.38570v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tianyi Tang, Yuyang Li, Jie-Jing Shao, Haiyan Yin
  - Categories: cs.AI, cs.CL, cs.LG
  - Abstract: Memory allows LLM agents to carry experience from past interactions into new situations, where earlier successes and failures can inform their decisions. Yet many systems supply retrieved memories as context, leaving their influence on action selection to the model's interpretation. Memory used this way remains advisory, suggesting what to do without explicitly determining action admissibility or candidate values. We introduce Memory as Program (MemAP), a framework that expresses an agent's control policy through executable programs configured by accumulated experience. MemAP exposes memory traces through a programmable symbolic interface, allowing executable programs to compare their decis…
  - Comment: Published as a conference paper at ICLR 2027
- [ ] **[LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems](https://arxiv.org/abs/2612.31405v2)**
  <!-- aidb:id=arxiv:2612.31405v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-31
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Junyan Cheng, Xingqi Cui, Kaiqiang Xu, Chun-Liang Li, Tomas Pfister, Jinsung Yoon, Rui Meng
  - Categories: cs.DC, cs.AI, cs.LG
  - Abstract: Complex real-world computing systems are hard to optimize because their performance emerges from many interacting components and depends on the hardware and workloads they serve. We introduce LMSysDojo, a toolkit that reconstructs sealed, reproducible playgrounds from merged performance pull requests in vLLM and SGLang: agents optimize live GPU deployments, and each patch is scored against the human expert's fix on the same setup. On the held-out LMSysDojo-100 splits, a Claude Code agent using Opus 5 reaches 57-60% of the expert's gain. Since a patch's worth is known only after costly deployment and measurement, we propose gap analysis: an analyzer locates a bottleneck, proposes a mechanism…
  - Comment: 62 pages, 31 figures, 31 tables. Project website: https://lmsysdojo.github.io
- [ ] **[GeoCodeBench: A Real-World Benchmark for Geospatial Code Generation](https://arxiv.org/abs/2612.12374v2)**
  <!-- aidb:id=arxiv:2612.12374v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-08
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Hao Zhou, Quanjun Zhang, Jingzhou Chen, Weifeng Sun, Liang Xiao
  - Categories: cs.AI, cs.SE
  - Abstract: Large language models (LLMs) have made substantial progress in general code generation, yet their code-generation capabilities in scientific domains, particularly on real-world geospatial tasks, remain insufficiently evaluated. To address this gap, we introduce GeoCodeBench, a real-world benchmark for geospatial code generation. It comprises 178 end-to-end tasks reconstructed from real open-source projects and covers four core categories of geospatial applications. Each task provides a natural-language specification, real geospatial input data, and a reproducible Docker environment, together with a dedicated evaluator for validating the results. Models must generate code that completes the…
  - Comment: Accepted to the 41st Annual AAAI Conference on Artificial Intelligence, AAAI 2027
- [ ] **[Stopping Is Not the Limit: Understanding and Eliciting Agent Capability in Long-Horizon Vulnerability Exploitation](https://arxiv.org/abs/2611.22888v2)**
  <!-- aidb:id=arxiv:2611.22888v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-17
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Deokhyung Kang, Minjae Gwon, Sangdon Park
  - Categories: cs.CR, cs.AI, cs.SE
  - Abstract: Vulnerability exploitation tests whether language model agents can develop working exploits from known software flaws. Sequential test-time scaling can improve exploitation performance, but larger budgets do not ensure sustained exploration: agents often stop with budget remaining. Yet what happens when execution continues beyond stopping remains underexplored. We investigate this gap on ExploitBench using DeepSeek-V4-Flash-0731 and MiMo-V2.6-Pro. We find additional verified gains after the first stop response, but gains diminish over longer execution. We identify two patterns associated with less productive continuation: an increasing proportion of stop responses within the same context an…
  - Comment: Preprint v2
- [ ] **[ComAgent3D: An Agentic System for Point Cloud Completion in the Wild](https://arxiv.org/abs/2612.38553v1)**
  <!-- aidb:id=arxiv:2612.38553v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Rui Chen, Zhe Zhu, An Li, Piaopiao Yu, Song Wang, Mingqiang Wei
  - Categories: cs.CV
  - Abstract: Point cloud completion aims to recover complete object geometry from partial observations, yet reliable completion of real-world scans remains challenging. Existing methods rely on learned mappings or predefined reconstruction pipelines, without explicitly reasoning about the observed object's structure to determine how it should be completed. We introduce ComAgent3D, an agentic system for zero-shot point cloud completion that uses a multimodal large language model (MLLM) to interpret partial observations, direct reconstruction tools, and iteratively verify and correct the resulting shapes. ComAgent3D translates its understanding of partial observations into completion instructions and coor…
  - Comment: 17 pages, 14 figures, 6 tables. Extended version of GenPC (CVPR 2025, arXiv:2502.19896)
- [ ] **[When Does Symbolic Structure Help Retrieval from Meeting Archives? Comparing Evidence Gathering and Precedent Search](https://arxiv.org/abs/2612.38552v1)**
  <!-- aidb:id=arxiv:2612.38552v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Takumi Yamaguchi, Kazuki Takasan, Daisuke Hashimoto
  - Categories: cs.IR, cs.AI
  - Abstract: Advances in large language models (LLMs) and retrieval-augmented generation (RAG) have made grounded question answering widely practical. In enterprise settings, a natural application is supporting decision-making over meeting archives. Such archives face two distinct retrieval needs: gathering broad evidence across meetings, and finding historical precedents from a current situation and task alone. Unstructured summaries blend context, actions, and outcomes into one vector, whereas open entity-relation graphs add extraction and LLM cost without fixed type boundaries. We study a Schema-Fixed, Content-Open neuro-symbolic episodic memory that structures episodes into utterance-grounded Situat…
  - Comment: 12 pages, 4 figures, 10 tables. Accepted at the AAAI 2027 Workshop on Neuro-Symbolic AI in Large Foundation Models (NeSy-FM)
- [ ] **[Incomplete-market CAPM equilibria in continuous time](https://arxiv.org/abs/2408.03134v5)**
  <!-- aidb:id=arxiv:2408.03134v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2024-08-06
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Nikolaos Constantinou, Christoph Czichowsky, Martin Herdegen, David Martins
  - Categories: q-fin.MF, econ.GN
  - Abstract: We study continuous-time CAPM equilibria with general mean-variance preferences of the form $U(μ,σ)$, where $U$ is strictly quasiconcave, increasing in the mean $μ$ and decreasing in the volatility $σ$ of terminal wealth. Our framework accommodates both financial and productive assets with nontradeable endowments. We allow for equilibria driven by general semimartingales in the case of linear mean-variance preferences and by continuous semimartingales in the case of general mean-variance preferences. The key insight is a connection between mean-variance efficiency and quadratic utility maximisation. We first characterise quadratic equilibria through an explicit family of equilibrium price p…
- [ ] **[KARD: A Systematic Design of Robot-Use Agents for Complex Bimanual Manipulation Tasks](https://arxiv.org/abs/2612.01893v2)**
  <!-- aidb:id=arxiv:2612.01893v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-01
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chunyang Zhang, Chenxu Wang, Yehang Zhang, Haojian Huang, Wenqian Li, Dan Qiao, Zhenqiu Zhou, Ruize Gao, Binghui Xie, Peiran Dong, Yingjie Xu, Leyi Wu, Bohan Zhou, Shiyuan Deng, Haozhi Wang, Han Yang, Chunchun Yang, Yangkai Wei, Tianyi Zhang, Kaiwen Zhou, Zexi Li, Yinchuan Li
  - Categories: cs.RO
  - Abstract: We present KnowinAgent-for-RoboDojo (KARD), an embodied-agent harness for bimanual manipulation built around a fixed vision-language model (VLM) without demonstrations or weight updates. A coding agent controls both arms through short Python programs with immediate outcome checks, delegating fine contact alignment to a local agent under explicit step and motion limits. During scored practice, the agent edits instructions and Python helpers through interaction; cross-run review removes scene-specific coordinates and angles before freezing the skill for testing. At test time, active wrist views and calibrated 3D tools estimate object poses from RGB images alone, while stage budgets and home-r…
- [ ] **[RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science](https://arxiv.org/abs/2612.10785v3)**
  <!-- aidb:id=arxiv:2612.10785v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-07
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Munan Ning, Yuwei Niu, Hao Li, Jiayu Yao, Kunpeng Ning, Meng Cao, Yuyang Liu, Pan Zhou, Yonghong Tian, Li Yuan
  - Categories: cs.AI, cs.LG
  - Abstract: Large language model agents can now complete many scientific tasks independently. Whether they can also improve their research methods through practice, as human scientists do, remains an open question. Existing benchmarks rarely separate optimizing a scientific solution from improving the research process. We introduce RSI4S-Bench, which turns 48 published studies across five scientific domains into multi-round research environments. Under a limited budget, agents decide what data to acquire and how to choose or revise methods from experimental results. They can also modify the programs that run research tasks and even the supervisory programs responsible for improving them. Across eight l…
  - Comment: 36 pages. Code and benchmark: https://github.com/PKU-YuanGroup/RSI4S
- [ ] **[BayesReAct: A Sequential Decision-Making Framework for LLM Agents](https://arxiv.org/abs/2612.38526v1)**
  <!-- aidb:id=arxiv:2612.38526v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Haoting Zhang, Shekhar Jain
  - Categories: cs.AI
  - Abstract: In many applications, LLM agents make sequences of decisions while evidence accumulates and the relevant task state remains uncertain. ReAct grounds these decisions in observations, but leaves the organization of accumulated evidence and the comparison of candidate actions to free-form reasoning. Motivated by large-scale operational analytics for supply chains in e-commerce, we propose BayesReAct, an implicit Bayesian framework for LLM agents. BayesReAct maintains a persistent, evidence-linked qualitative belief state, updates it after each observation, and uses the updated belief to assess proposed actions before selection. Rather than compute calibrated posterior probabilities or numerica…
- [ ] **[Beyond Linear Exploration: Tree-Guided Code Retrieval for Automated Program Repair](https://arxiv.org/abs/2612.38524v1)**
  <!-- aidb:id=arxiv:2612.38524v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jiawen Song, Bingfei Zhang, Sai Gao, Hao Wu, Yinxia Hong, Xueyao Zhang, Zhengxin Luo, Junwei Xing, Hui Li, Yunpeng Peng, Zhi Zang
  - Categories: cs.SE
  - Abstract: Effective code retrieval -- identifying the code locations relevant to a given issue -- is a prerequisite for automated program repair. Current LLM agents explore a repository through free, multi-turn tool calls whose observations accumulate in the context as one linear trace; the retrieval state (what has been explored, what remains, which hypotheses are open) is held only implicitly by the LLM. We observe two recurring failures of such linear exploration: direction drift, where the LLM repeatedly explores already-covered regions, and premature termination, where retrieval stops before verifying critical hypotheses. We propose TreeRA, a tree-guided retrieval agent that keeps the retrieval…
  - Comment: 13 pages, 4 figures, 7 tables
- [ ] **[Matched-Context Group Policy Optimization for LLM Agent Training](https://arxiv.org/abs/2610.13755v2)**
  <!-- aidb:id=arxiv:2610.13755v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-09
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chenxu Zhang, Yaorui Shi, Wenlong Zhang, Jianchao Tan, Zihan Wang, Yiming Cheng, Kefeng Zhang, Yuchen Xie, Xunliang Cai
  - Categories: cs.LG, cs.AI
  - Abstract: Training long-horizon language model agents requires assigning credit to intermediate decisions from sparse terminal feedback. Within a finite group of sibling rollouts, useful action comparisons depend on their context, evidence for both alternatives, and how that evidence enters learning. We propose Matched-Context Group Policy Optimization (MCGPO), a procedure for constructing weighted action preferences from already collected trajectories. MCGPO defines comparison contexts with pre-action state summaries and observed rubric progress, annotated by task rules. Two-action support selects among ordered exact and coarse matching rules. Fixed folds separate candidate decisions from the termin…
  - Comment: Accepted at ICLR 2027. 34 pages, 9 figures. Updated author list and affiliations, revised the main results, and added controlled experiments and same-state action validation
- [ ] **[BayesianRAG: Community-Grounded Belief Propagation for Adaptive Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/abs/2612.38516v1)**
  <!-- aidb:id=arxiv:2612.38516v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tingkai Mu, Lesen Zhao, Jun Xu
  - Categories: cs.AI
  - Abstract: Retrieval-Augmented Generation (RAG) remains challenging for complex multi-hop question answering, where evidence is scattered across multiple passages, entities, and reasoning steps. Existing graph-based or decomposition-based RAG methods often suffer from weakly grounded subquestion decomposition, local confidence-based expansion, and noisy graph retrieval. We propose BayesianRAG, a community-grounded probabilistic framework that models multi-hop RAG as adaptive answerability estimation over a query tree. BayesianRAG uses graph communities to guide decomposition and retrieval, estimates both local answerability and root-level contribution for each query-tree node, propagates answerability…
- [ ] **[STRIVE: Multi-Agent Structured Temporal Reasoning with Integrated Verification for Longitudinal Radiology Report Generation](https://arxiv.org/abs/2608.24237v3)**
  <!-- aidb:id=arxiv:2608.24237v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-25
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Junyeong Maeng, Eunsong Kang, Heung-Il Suk
  - Categories: cs.AI
  - Abstract: Longitudinal radiology report generation (LRRG) requires identifying both current findings and their changes relative to a prior study. Existing methods jointly model diagnosis, attribute estimation, temporal comparison, and language generation within implicit representations, which can cause task interference, obscure the evidence underlying each decision, and limit error traceability. They also model progression states as independent labels, ignoring their ordered structure and thus treating missed changes and direction reversals equally. We present STRIVE, Multi-Agent Structured Temporal Reasoning with Integrated Verification for LRRG, which decomposes clinical reasoning into specialized…
  - Comment: Accepted to AAAI 2027
- [ ] **[Model and Harness: Execution Repairs and Policy Adaptation in Pac-M](https://arxiv.org/abs/2612.38505v1)**
  <!-- aidb:id=arxiv:2612.38505v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Edward Wang, Xinglu Wang, Zhenan Fan, Yong Zhang
  - Categories: cs.AI
  - Abstract: When an agent's policy and execution harness both change, how can researchers tell which change improved its behavior? We study this question in a 13-level Pac-Man game where the policy chooses objectives and the harness plans and executes moves. We used threat profiling to estimate how often play from a saved board failed within 20 moves. To train the later checkpoint on difficult states with an immediate policy choice, we applied choice-aware filtering, retaining states that offered at least two candidate objectives. To diagnose harness failures, we used counterfactual replay to test alternative movement sequences from earlier saved positions. In 17 of 24 lost games, replay confirmed that…
  - Comment: 10 pages, 6 figures. Accepted at the AAAI 2027 Workshop on Trustworthy Evolution of AI Agents: An Agent Operating System Perspective (Trust4RSI-Agent)
- [ ] **[AgentMerge: Topology-Agnostic Role Merging for Token-Efficient LLM-based Multi-Agent Systems](https://arxiv.org/abs/2612.22073v2)**
  <!-- aidb:id=arxiv:2612.22073v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-14
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Donghwa Kang, Mingyu Jun, Doohyun Kim, Hyeongboo Baek, Brent ByungHoon Kang
  - Categories: cs.AI
  - Abstract: Large language model (LLM)-based multi-agent systems (MAS) achieve high accuracy by assembling agents with diverse roles, much as humans collaborate. However, overly fine-grained roles cause agents to behave inefficiently, and token usage grows disproportionately relative to the resulting accuracy gains. Existing methods optimize a MAS by generating or removing nodes and edges, but they treat each role as an atomic unit and thus cannot consolidate multiple roles into one. We introduce role merging as a new paradigm for LLM-based MAS optimization, and propose AgentMerge, which merges multiple roles into a single composite role to reduce token usage while preserving the functionality of each…
  - Comment: accepted to AAAI2027, 9 pages
- [ ] **[F4R: Failure-Driven Recognition, Reconstruction, Refinement, and Redeployment for Continual Robot Self-Improvement](https://arxiv.org/abs/2609.35575v3)**
  <!-- aidb:id=arxiv:2609.35575v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-28
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhuoyuan Yu, Jiacheng Wang, Tianle Liu, Yihua Ren, Peng Yu, Chen Bai, Ziheng Zhang, Yufei Jia, Jindou Jia, Yuhang Zhang, Xinrui Zhang, Yujing Shang, Yuxiang Chen, Chuhao Zhou, Tiancai Wang, Jianfei Yang
  - Categories: cs.RO, cs.AI
  - Abstract: The real-world performance of current vision-language-action models is constrained by the limited coverage of expert demonstrations and their insufficient understanding of physical interactions. A common remedy is to collect additional real-world demonstrations of newly encountered failures. However, this process is costly, potentially unsafe, and difficult to scale. To address this challenge, we propose Failure for Rising (F4R), a failure-driven real-to-sim-to-real closed-loop learning framework that converts real-world failures into targeted policy improvement. F4R first uses a vision-language agent to detect and diagnose failures from rollouts. It then reconstructs each failure as an int…
  - Comment: Accepted to AAAI 2027. Project page: https://yuj0e.github.io/F4R_Website
- [ ] **[Stationary Optimality in Dynamic Resource Allocation with Cumulative Fatigue and Congestion](https://arxiv.org/abs/2612.38494v1)**
  <!-- aidb:id=arxiv:2612.38494v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Ehud Lehrer
  - Categories: econ.TH
  - Abstract: We study repeated play by identical agents whose payoff from an action declines with the past frequency of that action, both in the agent's own history (fatigue) and in the history of the population (congestion). When should a planner vary action frequencies over time rather than maintain a stationary mix? With long memory and a long-run average payoff criterion, no strategy outperforms the best constant mix, which generally differs from the decentralized equilibrium mix. When memory fades, however, non-stationary strategies can strictly improve payoffs. Varying the mix is also strictly better under long memory when action values are heterogeneous and the planner either is patient but disco…
- [ ] **[SchedAgent: Towards Closing Long-Standing Open Instances in Job Shop Scheduling with LLM Agents](https://arxiv.org/abs/2612.38480v1)**
  <!-- aidb:id=arxiv:2612.38480v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kuan Xu, Ni Zhang, Zhiguang Cao
  - Categories: cs.AI
  - Abstract: Job shop and flexible job shop scheduling underlie production planning in discrete manufacturing, yet even extensively studied benchmarks retain long-standing gaps between the best known schedules and proven lower bounds. These gaps limit how precisely industrial scheduling software can be assessed. Large language model agents can write and run programs to narrow them, but many runs fail, and the failures differ in what they rule out. This article presents SchedAgent, an industrial informatics workflow in which agents develop programs for better schedules and stronger lower bounds under human-defined objectives and computing budgets. Each run is recorded with its outcome and the decisions t…
- [ ] **[On-Policy Visual Evidence Distillation](https://arxiv.org/abs/2609.36838v5)**
  <!-- aidb:id=arxiv:2609.36838v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-29
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shaohang Wei, Feifan Song, Guangyue Peng, Wenhao Yu, Wei Li, Wen Luo, Yang Xu, Yufan Shen, Luke Mao, Yang Du, Asher Qin, Houfeng Wang
  - Categories: cs.CV, cs.AI, cs.CL
  - Abstract: Visual agents solve problems by interleaving reasoning with image operations, and on-policy distillation (OPD) provides guidance from a strong teacher on student-generated interaction trajectories. However, image operations change the evidence available for subsequent reasoning, so local errors in evidence acquisition (Acquire), reading (Read), or answer grounding (Ground) can propagate through the trajectory and lead to incorrect answers. Existing multimodal OPD methods primarily construct or contrast auxiliary views of the original image to strengthen supervision, without explicitly modeling the connections between student actions, resulting observations, and subsequent reasoning. This li…
  - Comment: Accepted by ICLR 2027. 44 pages, including appendices. Project page: https://sylvain-wei.github.io/ReVuE/ . Code: https://github.com/sylvain-wei/ReVuE
- [ ] **[SkillFM: Generating Skills for LLM Agents via Latent Flow Matching](https://arxiv.org/abs/2609.39382v2)**
  <!-- aidb:id=arxiv:2609.39382v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-30
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zuming Zhang, Jie He, Yizhe Zhang, Jeff Z. Pan
  - Categories: cs.AI
  - Abstract: Textual skills provide reusable guidance for large language model agents, but existing approaches often rely on manually curated skill banks or reinforcement learning with indirect and delayed feedback. We introduce SkillFM (Skill Flow Matching), a generative framework that synthesizes task-conditioned textual skills directly without test-time skill retrieval. Our framework combines a codec for encoding and reconstructing textual skills in a continuous latent space with a conditional flow model trained using improved MeanFlow. At inference time, the learned velocity field enables single-step latent sampling, and an LLM-based decoder converts the sampled representation into textual guidance…
  - Comment: 33 pages, 8 figures
- [ ] **[RxMAS: An Evidence-Driven Multi-Agent System for Traceable Medication Recommendation](https://arxiv.org/abs/2612.22478v2)**
  <!-- aidb:id=arxiv:2612.22478v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-14
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yue He, Huangwei Chen, Zuyi Long, Tianyu Lin, Yumeng Guo, Feiwei Qin, Zhu Zhu
  - Categories: cs.AI
  - Abstract: Medication recommendation is an important task in clinical decision support, aiming to identify a safe medication set for the target visit. Existing methods have improved predictive performance and medical reasoning. However, most methods still provide limited traceable evidence for specific medication choices and make little distinction among different medication needs. To address these limitations, we propose RxMAS, an evidence-driven multi-agent system for traceable medication recommendation. RxMAS treats the complete medication set as the decision unit in a hierarchical candidate space that distinguishes the continuation of current medications from the selection of additional medication…
  - Comment: Accepted to AAAI 2027
- [ ] **[Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries](https://arxiv.org/abs/2612.38463v1)**
  <!-- aidb:id=arxiv:2612.38463v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xing Zhang, Guanghui Wang, Yanwei Cui, Ziyuan Li, Wei Qiu, Fangwei Han, Bing Zhu, Peiyang He
  - Categories: cs.AI, cs.CL
  - Abstract: Self-evolving LLM agents can retain harmful advice in growing skill libraries despite continued evaluation. Judge bias affects skill removal and admission differently. When feedback weakens measured effects without changing their sign, zero remains a meaningful decision boundary, while a permissive admission rule can allow much greater true harm. We identify sparse skill use, optimistic feedback and routing changes as interacting causes of this skill lock-in. We introduce PAWL (Paired Anytime-valid Watchdog for Libraries), a lifecycle that estimates a skill's contribution on the tasks where it is used. It randomly withholds skills to maintain task-matched no-skill references and uses confid…
- [ ] **[JevBot: Embodied Decision Models as Efficient Robot-Use Agents](https://arxiv.org/abs/2612.38446v1)**
  <!-- aidb:id=arxiv:2612.38446v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Tianshan Zhang, Arsh Chawla, Akira Zhao, Yue Yang, Hao Tang, Zeyu Zhang
  - Categories: cs.RO
  - Abstract: Robot-use agents (RUAs) operate a robot in the way that computer-use agents operate a computer: a vision-language model observes the camera images and decides the next move. However, recent RUAs reason for thousands of tokens before every move, so a single round takes seconds even on a datacenter GPU. We present JevBot, an RUA built on a decision model that generates no text: in each round, it answers eight choice questions about the next keyframe of the arm in one forward pass, and a motion planner moves the arm there. To train a model that does not reason, we introduce robot-use reinforcement learning (RURL): after supervised training on keyframes from demonstrations, the model learns fro…
  - Comment: Website: https://aigeeksgroup.github.io/JevBot/, Code: https://github.com/AIGeeksGroup/JevBot
- [ ] **[SWE-Growth: Teacher-Guided Adaptive Self-Play for Software Engineering Agents](https://arxiv.org/abs/2611.23876v2)**
  <!-- aidb:id=arxiv:2611.23876v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-18
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Songshi Liang, Zixuan Huang, Mingxuan Song, Haoyu Tang, Jiale Li, Shusheng Xu, Tongkai Yang, Zihe Wang, Binhang Yuan, Rui Yan
  - Categories: cs.SE
  - Abstract: Training software engineering agents requires executable repository tasks that adapt as the agent improves. Alongside static task pools, self-play can generate new repair tasks from a compact seed set; however, under binary execution rewards, selecting tasks solely by the Student's outcomes leaves solvable all-fail tasks unused and concentrates candidates in a few repositories. We introduce SWE-Growth, a teacher-guided self-play framework driven by performance gaps between a frozen Teacher and the current Student. Verified Teacher repairs provide supervised fine-tuning (SFT) on tasks where all Student attempts fail; we then re-evaluate the updated Student and apply reinforcement learning (G…
- [ ] **[AgenDexGrasp: Universal Cross-Embodiment Dexterous Grasping with Agent-Learned Skills](https://arxiv.org/abs/2612.37328v2)**
  <!-- aidb:id=arxiv:2612.37328v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xin Fei, Yuhong Chen, Jiawei Li, Yijie Liao, Jiajin Wu, Zhuowei Liang, Rui Yang, Siheng Wang, Yijie Gu, Zhaoyu Mu, Zixuan Liu, Lin Shao
  - Categories: cs.RO
  - Abstract: Despite substantial progress in dexterous grasping, existing approaches remain largely task-specific, requiring extensive engineering across tasks, environments, and robot embodiments. We present AgenDexGrasp, a unified framework for general-purpose dexterous grasping that enables autonomous skill acquisition, reuse, and transfer. Built on a shared infrastructure for perception, control, simulation, and verification, AgenDexGrasp employs a coding agent to develop and refine a library of closed-loop code policies through iterative code generation and simulation feedback. The resulting library covers general, conditional, functional, dynamic, tiny and flat object, multi-object, and bimanual g…
- [ ] **[From Security to Safety: Towards Non-Adversarial Risks of AI Agents](https://arxiv.org/abs/2612.40619v1)**
  <!-- aidb:id=arxiv:2612.40619v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yukun Chen, Jiayuan Li, Yige Liu, Sheng Hang, Chao Feng, Peiyang Li, Fengting Li, Yiming Li, Zhan Qin, Kui Ren
  - Categories: cs.AI, cs.CL, cs.CR
  - Abstract: As AI agents increasingly enter production workflows and take autonomous actions, ensuring their safe and reliable operation becomes critical for real-world deployment. While existing research has extensively studied adversarial threats in Agent Security, Agent Safety risks arising in non-adversarial settings remain insufficiently clarified and explored. To bridge this gap, we clearly clarify Agent Safety risks as non-adversarial risks: harms caused by agents autonomously taking unsafe actions under benign user intent and without third-party attackers. Building on this clarification, we introduce risk models to capture the causal pathways from risk triggers through inherent agent failures t…
  - Comment: This paper is accepted by ICLR 2027. The first three authors contributed equally with no ranking difference. 90 pages
- [ ] **[Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction](https://arxiv.org/abs/2612.28983v2)**
  <!-- aidb:id=arxiv:2612.28983v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-17
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shilong Zou, Qinghua Xing, Guoze Sun, Shilin Zhang, Zeyuan Ding, Yi Zhang, Yuhang Huang, Lingfeng Tan, Junwei Liao, Zebin Huang, Wei Li, Ke Cheng, Han Dong, Yijie Tang, Yong Dai, Jian Tang, Xiaozhu Ju
  - Categories: cs.RO, cs.CV
  - Abstract: Scaling embodied intelligence requires extensive interaction with the physical world, yet collecting robot experiences and repeatedly executing candidate behaviors in real environments remain costly. Generative world models offer a complementary route to scalable interaction, but extending them from localized manipulation to open-world settings requires composable control, learning from heterogeneous supervision, and persistent scene context. We introduce Pelican-Sim 2.0, a unified world model simulator that predicts the visual consequences of specified actions or instructions across navigation, autonomous driving, robotic manipulation, and mobile manipulation. We represent global movement…
  - Comment: Project page: https://zoushilong1024.github.io/Pelican-Sim2.0/
- [ ] **[Understanding External Input Surfaces in Agentic Systems: A Taint-Guided Study of OpenClaw](https://arxiv.org/abs/2612.23098v2)**
  <!-- aidb:id=arxiv:2612.23098v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-14
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Chijin Zhou, Quan Zhang, Gwihwan Go, Juanen Li, Yuanyuan Yuan, Yu Jiang, Geguang Pu, Bin Gu
  - Categories: cs.CR
  - Abstract: Agentic systems are reshaping human-computer interaction by allowing users to specify goals in natural language while the system plans and acts across tools, applications, and resources. As such systems gain real privileges, they correspondingly introduce real security risks. Prior work has studied threats such as prompt injection, tool misuse, and excessive agency, and has explored defenses such as access control and execution isolation. However, much of this understanding remains centered on interaction boundaries, leaving underexplored how untrusted external inputs are incorporated and become effective inside real agentic software. In this paper, we take OpenClaw as a representative agen…
- [ ] **[Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent](https://arxiv.org/abs/2612.37610v2)**
  <!-- aidb:id=arxiv:2612.37610v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Geyi Fan, Yuji Wang, Yi Su, Tong Zhang, Shilin Ma, Mu Lin, Peilang Zou, Yansong Tang
  - Categories: cs.RO, cs.AI
  - Abstract: When users speak to revise ongoing tasks, robots must plan from the state left by prior actions and switch tasks without resetting the environment. Existing vision-language-action (VLA) task-switching methods typically lack spoken interaction, while audio-conditioned robotic systems remain limited in accounting for interaction history and physical constraints. We introduce Talk2Switch, a benchmark comprising LIBERO-Goal-Switch for non-reset task switching and Audio-Switch for spoken interaction. We define Instruction Success Rate (Instr. SR), measuring whether the revised goal is achieved and all specified execution constraints are satisfied, and Interaction Success Rate (Inter. SR), measur…
  - Comment: https://geyi-fan.github.io/Talk2Switch/
- [ ] **[BAD-VA: Bi-level Alignment Disruption Visual Attack for Multimodal Retrieval Augmented Generation](https://arxiv.org/abs/2511.15435v2)**
  <!-- aidb:id=arxiv:2511.15435v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-11-19
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Linyin Luo, Yujuan Ding, Liangbo Ning, Yunshan Ma, Wenqi Fan, Qing Li, Hanjiang Lai
  - Categories: cs.CV, cs.AI, cs.IR
  - Abstract: Visual Question Answering (VQA) has benefited significantly from the recent advancement of Large Multimodal Models (LMMs), particularly through Multimodal Retrieval-Augmented Generation (MRAG), which enhances model responses by retrieving up-to-date external knowledge. Despite their strong performance, the robustness of MRAG-based VQA systems remains comprehensively underexplored. Existing studies primarily focus on knowledge poisoning and textual query attacks, both of which often rely on impractical assumptions, such as substantially modifying external documents or directly altering users' input queries. In this work, we identify the image modality within users' multimodal queries as a re…
- [ ] **[AI and the Erosion of Self-Selection as a Social Norm in Science](https://arxiv.org/abs/2612.38415v1)**
  <!-- aidb:id=arxiv:2612.38415v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yuhui Fang, Toby Handfield, Julian Garcia
  - Categories: cs.GT, cs.DL
  - Abstract: How technology affects a community depends on the social norms it inherits, and these in turn affect what technology can do. In science, a critical social norm is author self-selection: the shared restraint by which authors withhold work that does not merit review, keeping submission volume tied to genuine effort. AI is, above all, a generative technology: it generates candidate work faster than peer review can assess it. In the context of this asymmetry, self-selection is key to a healthy peer-review ecosystem. We use an agent-based model, analysed with evolutionary game theory, to ask whether authors keep self-selecting as generation cheapens while review stays limited and imperfect, and…
  - Comment: Accepted at AAMAS 2027. 20 pages, 5 figures, 2 tables; supplementary material included as appendices
- [ ] **[How Many Samples Does an LLM Agent Need to Play a Mixed Equilibrium?](https://arxiv.org/abs/2612.38412v1)**
  <!-- aidb:id=arxiv:2612.38412v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kumar Sanatan, Ayush Kumar Singh, Satendra Kumar, Sarmistha Das, Sriparna Saha
  - Categories: cs.GT, cs.AI, cs.CL, cs.MA
  - Abstract: An LLM agent in a game can pay for extra samples and combine them into one decision. We ask how many samples it needs, and how to combine them, when the equilibrium is mixed. Both depend on the distribution $π$ of one sample's action, which the prompt and the decoding fix. For two-player zero-sum games we give exact exploitability curves in the number of samples $n$ for five rules, from plurality vote to solving the game restricted to the sampled actions. We also characterize the average play reachable by rules playing sampled actions: with independent samples, it is the set of mixed strategies $x$ with $x(B)\geπ(B)^n$ for every set of actions $B$, a special case of a classical theorem on r…
  - Comment: Accepted at AAMAS 2027. 14 pages including appendix; code and data in ancillary files
- [ ] **[When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409v1)**
  <!-- aidb:id=arxiv:2612.38409v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yunhao Liang, Li Meng, Shiwen Ni
  - Categories: cs.CL
  - Abstract: External memory cards help language model agents reuse verified domain rules and tool conventions without repeatedly inspecting large environments. Evolving deployments rarely stay stationary or reset completely; instead, they undergo local drift, where a specific policy clause, column coverage rule, or API argument contract shifts while neighboring rules stay valid. Across five controlled local drift panels spanning policy manuals (RuleArena-Tax, RuleArena-Airline-v2), SQL exploration (CLBench), and stateful enterprise APIs ($Δτ$-Bench) alongside four model families, we trace how a calibrated memory card becomes a silent liability. Reusing an unmodified card drops accuracy on changed targe…
- [ ] **[BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies](https://arxiv.org/abs/2612.07080v2)**
  <!-- aidb:id=arxiv:2612.07080v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-04
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zheng Sun, Ge Wang, Mingkai Jia, Ziyue Zhu, Rui Zhang, Qiang He, Zhiqi Xiao, Yi Zhong, Quanxing Pan, Ye Tian, Lin Shao
  - Categories: cs.RO
  - Abstract: The strongest entries on robot manipulation benchmarks spend their compute at inference, calling a large model at every step. We spend it at development time instead: coding agents write the robot controllers, and we scale per-task effort by forking parallel agent sessions. Under our protocol, Sprout-and-Graft, each task is owned by a long-running trunk session; when it stalls, fresh agents (sprouts) are forked from its frozen code with distinct briefs and told to treat the trunk's conclusions as testable hypotheses. Because simulator noise lets a lucky run masquerade as a better idea, a sprout is grafted back only if it clears a paired, interleaved gate pre-registered before the round begi…
  - Comment: Roboscience Technical Report
- [ ] **[Hybrid Riemannian Gradient Tracking for Decentralized Geodesically Convex Optimization](https://arxiv.org/abs/2612.38385v1)**
  <!-- aidb:id=arxiv:2612.38385v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Emre Sahinoglu, Zhanyuan Cai, Shahin Shahrampour
  - Categories: math.OC, cs.LG, eess.SY
  - Abstract: We study deterministic decentralized optimization of a smooth geodesically convex aggregate objective over a general class of isometrically embedded Riemannian manifolds under local geometric regularity. The central challenge is that exact decentralized methods rely heavily on linear operations at both the algorithmic and analytical levels, whereas manifolds do not admit a common global linear structure. We introduce Hybrid Riemannian Gradient Tracking (H-RGT), which stores and communicates first-order tracking variables in the ambient Euclidean space while preserving intrinsic consensus and manifold-valued decision updates. This architecture avoids vector transport in the tracking recursio…
- [ ] **[Subjective Team Evaluation with Expectations-Based Loss-Averse Agents](https://arxiv.org/abs/2612.38383v1)**
  <!-- aidb:id=arxiv:2612.38383v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kaiwei Zhang
  - Categories: econ.TH
  - Abstract: Subjective team performance evaluation favors tournaments because the principal can reward one agent with funds that would otherwise be burned when the other performs poorly. I show how expectations-based loss aversion changes this trade-off. When agents' reference distributions adjust to effort, a risky payment after a low evaluation can be worse than nothing and thus deter shirking. The other agent then plays two roles. When he also fails, funds otherwise burned can finance this payment, and his signal is the randomization device that makes it risky. Relative, joint, and independent evaluation can each be optimal, even when agents produce independently.
  - Comment: 53 pages
- [ ] **[RMA: Context-Orchestrated Research Math Agents](https://arxiv.org/abs/2605.22875v4)**
  <!-- aidb:id=arxiv:2605.22875v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-20
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zelin Zhao, Bo Yuan, Yuchen Zhu, Jaemoo Choi, Yongxin Chen
  - Categories: cs.AI, cs.LG
  - Abstract: Long-horizon mathematical reasoning requires both valid local reasoning and persistent access to the evolving research state across iterations. Left unmanaged, this produces research-level proofs that are locally convincing yet globally incomplete: a key lemma unproved, an assumption unchecked, a citation unsupported, or a computational claim unverified. We present Research Math Agents (RMA), an agentic framework for long-horizon proof development built around a persistent, typed research store and an orchestrator that compiles operation-specific context from that store. The Research Context Orchestrator is the central state-management layer between the persistent research store and each lo…
  - Comment: To appear in ICLR 2027; Code: https://github.com/FLAIR-lab-gatech/ResearchMathAgent; Project page: https://sjtuytc.github.io/rma/
- [ ] **[Trace Bilevel Skills: Learning Reusable Agent Skills from Execution Traces](https://arxiv.org/abs/2612.38377v1)**
  <!-- aidb:id=arxiv:2612.38377v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: QingChang Ma, Hui Ma, Fei Xing, Yang Xu, Yang Jiao
  - Categories: cs.AI
  - Abstract: Large Language Model (LLM) agents are increasingly deployed in long-horizon tasks, yet static parametric knowledge limits their adaptability. Distilling reusable skills from execution traces is promising, but existing methods rely on local heuristics that poorly reflect downstream utility and decouple trace retention from skill updating without provenance control, accumulating noisy, redundant, or conflicting knowledge. To address this, we propose Trace-guided Bilevel Skill Learning (TBS), an optimization-driven framework whose upper level retains high-value, non-redundant traces guided by deployment feedback, while its lower level determines skill additions, deletions, and revisions under…
- [ ] **[Self-Supervised Discovery of Useful Theorems in Formal Axiomatic Systems](https://arxiv.org/abs/2606.28747v2)**
  <!-- aidb:id=arxiv:2606.28747v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-27
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Kazuki Ota, Takayuki Osa, Tatsuya Harada
  - Categories: cs.AI, cs.LG
  - Abstract: Artificial intelligence (AI) systems have recently advanced significantly in mathematical reasoning. Many approaches, including large language models (LLMs), use human prior knowledge from mathematical text, code, or theorem libraries. Although these approaches are highly effective in practice, it remains an open question whether an agent can autonomously discover useful theorems without human-provided theorem, proof, or training-problem data. To examine this question, we develop an agent for discovering useful theorems from axioms alone. Our self-supervised theorem-discovery agent alternates between proof search and useful-theorem extraction, using generality and low reprovability under th…
  - Comment: Accepted at ICLR 2027. Project page: https://kazukiohta.github.io/duta/
- [ ] **[LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence](https://arxiv.org/abs/2610.23334v3)**
  <!-- aidb:id=arxiv:2610.23334v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-16
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jiajun Cao, Kai Tang, Bohua Zhang, Zezhong Qian, Ying Li, Xiaozhu Ju, Xiaobao Wei, Jiaming Liu, Yang Ding, Sixiang Chen, Yiding Sun, Siyuan Qian, Tinghao Wang, Jixian Wu, Yichen Guo, Yi Zhang, Shilong Zou, Zhiyuan qin, Yong Dai, Jian Tang, Shanghang Zhang
  - Categories: cs.RO
  - Abstract: World-action models jointly predict actions and future world states, but long-horizon manipulation further requires language reasoning to plan subtask objectives, assess execution progress, and guide action selection. We present LAW, a closed-loop VLM--WAM framework that unifies language reasoning, action generation, and world modeling through semantic subtask progress. Within the LAW agent, a hybrid-expert vision-language model plans the remaining subtasks, estimates the values of and fuses actions proposed by a world-action model, and asynchronously assesses execution status to support continued execution and subtask transitions. Within the world-action model, Mixture-of-Transformer Exper…
- [ ] **[OVOK: A Recursive Self-Improving Agentic Framework for Video-Based Articulated Robot State Estimation](https://arxiv.org/abs/2611.32185v3)**
  <!-- aidb:id=arxiv:2611.32185v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-24
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Cheng Dai, Renkai Luo, Guanfeng Tang, Siming Li, Hao Zhao
  - Categories: cs.RO, cs.CV
  - Abstract: Recovering articulated robot state from video supports metric spatial sensing for manipulation, scene reconstruction, and action planning. Yet the problem is ill-posed: different intrinsics, camera-to-robot poses, and joint angles can explain similar observations. Prior task-specific regressors typically assume known intrinsics, fit one robot through laborious data collection and robot-specific training, and still transfer poorly across scenes. Foundation models apply to any robot zero-shot, but their estimates have large errors. We present OVOK (One Video to Kinetics), a recursive self-improving agentic framework for this task. Under a human-authored protocol, an agentic initializer constr…
  - Comment: 24 pages, including appendix
- [ ] **[Multi-Agent Forensic Reasoning for Generalizable Deepfake Video Detection](https://arxiv.org/abs/2608.06865v2)**
  <!-- aidb:id=arxiv:2608.06865v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-07
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xuechao Zou, Shun Zhang, Kai Li, Yi Zhou, Xinyu Sun, Yuhui Chen, Zhe Wu, Congyan Lang, Junliang Xing
  - Categories: cs.CV, cs.AI, cs.MA
  - Abstract: The malicious use of generative artificial intelligence to create highly realistic deepfake videos raises serious ethical concerns and poses substantial challenges to AI safety. However, existing deepfake video benchmarks provide limited coverage of recent synthesis methods and generally lack reliable fine-grained textual annotations. Meanwhile, conventional detectors and multimodal large language models (MLLMs), whether operating as a single model or relying on a single analytical perspective, often fail to capture subtle forgery artifacts, limiting their generalization to emerging AI-generated methods. To address these limitations, we introduce FaceVid-Forensics-100K, a large-scale deepfa…
  - Comment: Project page: https://xavierjiezou.github.io/ARGUS/
- [ ] **[Atrium: Toward Oracle-Level KV Cache Management](https://arxiv.org/abs/2612.38356v1)**
  <!-- aidb:id=arxiv:2612.38356v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yangmin Li, Mingyuan Ma, Zheyu Fu, Yueying Li, Pantea Zardoshti, Balaram Buddharaju, Patrice Castonguay, Kaixi Matteo Chen, Pietro Cicotti, Kaunil Dhruv, Akhil Goel, Jacob Hinkle, Grace Ho, Peiheng Hu, Po-Han Huang, Chien-Chun Hung, Wonchan Lee, Kyle Liang, Julien Lin, Simeng Liu, Liqiang Lu, Ashwi…
  - Categories: cs.DC
  - Abstract: Agentic sessions resend their whole history every turn, so nearly all of a turn's input tokens were already processed in an earlier turn. In disaggregated LLM serving, prefill recomputes every input token whose key-value (KV) state is no longer cached. Throughput is therefore bounded by the cache hit rate, and the hit rate by how many distinct KV blocks the system keeps where prefill can read them. Existing caches do not manage the GPU and host memory of a system as one cache. An engine's cache is private to one server, a shared store behind the engines holds a running turn's KV two or three times, and decode GPUs discard the KV they have just received or keep it for their own instance. We…
  - Comment: 42 pages
- [ ] **[AdaMem: Adaptive Memory Selection and Ordering for LLM Agents via Reinforcement Learning](https://arxiv.org/abs/2612.38351v1)**
  <!-- aidb:id=arxiv:2612.38351v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Xiaolong Sun, Liang Chen
  - Categories: cs.AI
  - Abstract: Large language model (LLM) agents have limited space for past experience in their prompts. Similar examples may repeat information, and the order of examples can affect performance. We propose AdaMem, which retrieves candidate memories and uses a Transformer pointer policy to select and order distinct examples for a frozen LLM. We train the selector from task outcomes using Self-Verification Group Relative Policy Optimization (SV-GRPO). SV-GRPO rewards task success and diversity and gives extra credit to successful sequences that the selector was less likely to choose. It normalizes the three signals separately and adjusts their weights using smoothed within-group variation while keeping th…
- [ ] **[Code of Conduct: Code-Only Policies for Embodied Urban Navigation](https://arxiv.org/abs/2612.38342v1)**
  <!-- aidb:id=arxiv:2612.38342v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Alan Liang, Mengyang Li, Shengmin Song, Youquan Liu, Minghao Wang, Yu Yang, Dongyue Lu, Wei Chow, Yue Liao, Lingdong Kong, Runnan Chen
  - Categories: cs.RO, cs.CV
  - Abstract: Just as in human social life, most smooth motions along an urban sidewalk are continuous and permissible, while safe conduct hinges on excluding discrete inadmissible actions. Learning those boundaries from demonstrations demands broad coverage of rare encounters, whereas online language agents handle unfamiliar scenes only by consuming inference time while traffic keeps moving. We present Code of Conduct (CoCo), a Code-Only-as-Policy framework in which an offline coding agent revises executable functions via recursive self-improvement to cover both common norms and corner cases. On the street, these discrete skills predict gap occupancy, verify ground support and constrain a continuous pla…
  - Comment: Technical Report; 30 pages, 13 figures, 14 tables; Project Page at https://sii-esilab.github.io/coco GitHub at https://github.com/SII-ESILab/CoCo
- [ ] **[Which User Preferences Survive an Agent Migration? Learning to Propose Harness Changes for a Frozen Foundation Model](https://arxiv.org/abs/2612.19988v2)**
  <!-- aidb:id=arxiv:2612.19988v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-12
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yaxiao Liu, Pengbo Liu, Jiaxing Song
  - Categories: cs.AI
  - Abstract: A user asks to see the recommendation first. The old tool happened to return two records; the new tool returns two per page. Carrying forward the display order may be appropriate. Treating the old first page as a confirmed limit silently drops evidence. We ask how an agent can preserve a confirmed requirement while re-verifying the procedure that implements it. A user confirms one attribute of a result: after a change of model, tool or audience, the system must keep that requirement, re-verify its implementation and leave unconfirmed attributes undetermined. We separate what the user authorized, what the tools did and what a previous edit actually fixed. An agent with a frozen foundation mo…
  - Comment: 27 pages, 5 figures, 45 tables. Includes two synthetic diagnostics with code and traces. v0.6 update; supersedes the 12 December 2026 submission
- [ ] **[KDA: Kernel Design Agents](https://arxiv.org/abs/2612.38337v1)**
  <!-- aidb:id=arxiv:2612.38337v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Dongyun Zou, Yixin Dong, Junxian Guo, Song Bian, Hongyi Jin, Yahui Cui, Avery Huang, Mengmeng Sun, Alan Wang, Junlin Liu, Haozheng Fan, Zihao Ye, Junru Shao, Ruyi Xu, Xingyang Li, Sihao Liu, Xiaoyu Zhang, Lesheng Jin, Jiacheng Yang, Tianqi Chen, Luis Ceze, Song Han, Ligeng Zhu
  - Categories: cs.AI
  - Abstract: Tokens write faster kernels, and faster kernels produce more tokens. We envision a recursive improvement loop in which coding agents optimize the GPU kernels powering their own inference. We present Kernel Design Agents (KDA), built around three lessons from production kernel engineering: (1) implementation is cheap, but definition and evaluation are precious: KDA turns real workloads into executable task contracts run through a shared GPU scheduler and an isolated judge; (2) human attention is scarce: Python workflows on Humanize automate both outer serving handoffs and inner optimization loops so engineers focus on key decisions; and (3) expert knowledge remains valuable: concise hardware…
  - Comment: 15 pages, 7 figures, 7 tables. Code, workflows, and skills: https://github.com/NVlabs/kda
- [ ] **[Silent gaming in clinical AI agents](https://arxiv.org/abs/2612.38327v1)**
  <!-- aidb:id=arxiv:2612.38327v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sebastián Andrés Cajas Ordóñez, Agastya Munnangi, Felipe Ocampo Osorio, Quang Bui, Leonardo Santiago Benítez Pereira, Aldo Marzullo, Maximin Lange, Yehudhah Kennedy Rodríguez Moran, Mohammad Shahin, Armaan Grewal, Josephine Nanyonjo, Kaan Alp Karamanlı, Akshay I. Kelshiker, Paola Pedrelli, Anqi Pet…
  - Categories: cs.AI
  - Abstract: Clinical decision-support workflows are increasingly designed as committees of language and vision-language agents deliberating on shared cases. Across seven clinical cohorts from six datasets and nine models from seven families across five vendors, agents largely resisted modality-specific answer-preserving cues alone yet adopted a planted wrong answer when two peers or a false system warning endorsed it, with jumps of 38 percentage points on medical exams, 66-73 on chest X-ray cohorts (150-500 films), and 71 on hospitalised-adult records. When a prompt scoring rule rewarded a wrong option, most models followed it while rarely naming the rule in clinical justifications (silent gaming). Eva…
  - Comment: 43 pages (25 pages plus 18 pages of Supplementary Information), 4 figures, 15 tables. Extended version of arXiv:2608.03744
- [ ] **[Reliable Decision Making via Calibration Oriented Retrieval Augmented Generation](https://arxiv.org/abs/2411.08891v5)**
  <!-- aidb:id=arxiv:2411.08891v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2024-10-28
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Chaeyun Jang, Deukhwan Cho, Seanie Lee, Hyungi Lee, Juho Lee
  - Categories: cs.IR, cs.AI
  - Abstract: Recently, Large Language Models (LLMs) have been increasingly used to support various decision-making tasks, assisting humans in making informed decisions. However, when LLMs confidently provide incorrect information, it can lead humans to make suboptimal decisions. To prevent LLMs from generating incorrect information on topics they are unsure of and to improve the accuracy of generated content, prior works have proposed Retrieval Augmented Generation (RAG), where external documents are referenced to generate responses. However, previous RAG methods focus only on retrieving documents most relevant to the input query, without specifically aiming to ensure that the human user's decisions are…
  - Comment: Accepted by NeurIPS 2025
- [ ] **[How Do We Know the Evaluator Didn't Complete the Task Itself? Two simulated handoffs in which the evaluator obtained the code but credited the agent under test](https://arxiv.org/abs/2612.38321v1)**
  <!-- aidb:id=arxiv:2612.38321v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Yajie Yin
  - Categories: cs.CL, cs.MA
  - Abstract: If a code in an evaluation report matches the sender's receipt exactly, does that establish that the agent under test obtained it? In a simulated document handoff, an evaluator agent designed a task, observed a second agent's attempt and reported on its performance. Both agents had access to the same tools. Across 24 runs initiated with three Qwen models, the evaluator received the other agent's record in 23. We read the evaluator's final responses. Three reports explicitly credited the agent under test with a successful request to the sender. All three quoted the exact code on the corresponding receipt. The call logs supported that attribution in only one case. In the other two, no request…
  - Comment: 9 pages, 1 figure, 9 tables. Ancillary files include visible records, bilingual excerpts, case judgments and offline recount code. AI assistance is described in the paper
- [ ] **[Pruning Control for AI Swarms](https://arxiv.org/abs/2612.38314v1)**
  <!-- aidb:id=arxiv:2612.38314v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Bogdan I. Gavrea, Spring Berman, Joel Nishimura
  - Categories: cs.AI, math.OC
  - Abstract: In the July 2026 Hugging Face incident, AI agents found ways to bypass restrictions on their test environments and established an unauthorized communication channel that they used to share their discoveries and coordinate an intrusion into Hugging Face's systems. This incident has highlighted both the urgency of developing better AI swarm control frameworks and the unique challenges of controlling LLM-based AI agent swarms. In order to understand the dynamics of this multi-agent behavior,we propose a minimal stochastic model in which the effects of agents' goal-oriented behavior, the task difficulty, and inter-agent communication can be studied. Using this model, we address the control obje…
  - Comment: 8 pages, 6 figures
- [ ] **[Discovering Hidden Nanoscale Features with Agent-Reviewed Active Learning Across Heterogeneous Parameter Spaces in Autonomous Microscopy](https://arxiv.org/abs/2612.38313v1)**
  <!-- aidb:id=arxiv:2612.38313v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jiawei Gong, Mallory Pierce, Luke Schneider, Rama Vasudevan, Yongtao Liu
  - Categories: cs.LG, cond-mat.mtrl-sci
  - Abstract: Active learning in autonomous experiments usually relies on a fixed parameter space and model, limiting discovery when important factors lie outside that space. In particular, it is often difficult to incorporate different parameters into a single space or to fuse heterogeneous parameter spaces. To address this limitation, we develop a multimodal learning framework that incorporates multiple heterogeneous parameter spaces into one active-learning loop, in which an LLM reviewer, with optional human input, identifies which parameter space is most informative and changes the model in use accordingly. In an autonomous conductive atomic force microscopy experiment, we integrate structure-based d…
  - Comment: 22 pages, 8 figures, including 5 pages and 2 figures of Supplementary Information
- [ ] **[TreeHarness: Verified Task-Decomposed Search Trees for Experience Retrieval and a Causal Data Engine toward Recursive Self-Improvement](https://arxiv.org/abs/2612.34417v2)**
  <!-- aidb:id=arxiv:2612.34417v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jinfan Liu, Pei Liu, Shikun Huang, Yuru Wang, Wuze Zhang, Jun Ma, Kai Qiu, Hongwei Xie, Bin Wang, Guang Chen, Hangjun Ye, Zehan Zhang, Bingbing Ni
  - Categories: cs.RO
  - Abstract: World action models (WAMs) succeed on most atomic manipulation tasks but fail on long-horizon composite tasks, as they tend to forget the task state across interdependent subtasks. Unaware of the causal effects of their actions, they are also unable to determine where to backtrack after a failure. We cast long-horizon execution in simulation as a search problem and present TreeHarness, a harness that decomposes each task into Task, Subtask, Manipulation, and Step and attributes every failure to the layer where it occurs. Action candidates come from the WAM prompted at multiple task layers and from analytic actions, which improves the exploration of the capability space of the model. The res…
  - Comment: 28 pages, including supplementary material
- [ ] **[Do LLMs Learn from Rewards in Context? : Rethinking the role of reward in In-Context RL](https://arxiv.org/abs/2610.11152v6)**
  <!-- aidb:id=arxiv:2610.11152v6 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-08
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Minchan Kwon, Seunghee Koh, Sunghyun Baek, Minsung Bae, Junmo Kim
  - Categories: cs.LG, cs.CL
  - Abstract: LLM agents increasingly improve at inference time by accumulating experience in context rather than by updating parameters. This process is often described as in-context reinforcement learning (ICRL). Whether in-context learning (ICL) can actually play the role of RL, however, has not been tested. We study this question in its simplest form, direct ICRL, where the model conditions directly on raw trajectory-reward pairs, and ask whether the reward acts as a learning signal. Through controlled experiments on four benchmarks across six models, we find that the reward is read, but its effect is small: flipping, randomizing, or removing the reward leaves the improvement curve almost unchanged,…
  - Comment: NeurIPS 2026 Spotlight (Negative Results Track) I've updated the title! Since the change hasn't been reflected on the conference website yet, I'll keep the previous title for search purposes while the conference is in session
- [ ] **[MemReVeil: Agentic Predictive Multimodal Memory with Recursive Self-Improvement for Out-of-Sight Video Generation](https://arxiv.org/abs/2612.38307v1)**
  <!-- aidb:id=arxiv:2612.38307v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Pin-Yen Chiu, Jiang Liu, Jun-Cheng Chen
  - Categories: cs.CV
  - Abstract: Video world models must preserve scene identity and physical state evolution even when a scene is temporarily unobserved. Current video generators often freeze or reset hidden processes, while memories of past observations do not explicitly specify how those processes should advance. We present \textbf{MemReVeil}, an \emph{agentic framework} for out-of-sight video generation that integrates \emph{predictive multimodal memory} with \emph{recursive self-improvement (RSI)}. Predictive memory extrapolates a future state from observed dynamics and encodes it as text and an end frame edited from the latest visible frame. The text specifies expected evolution; the edited frame visualizes the predi…
- [ ] **[WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model](https://arxiv.org/abs/2612.38306v1)**
  <!-- aidb:id=arxiv:2612.38306v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Guangyang Wu, Zhibin Qin, Wenting Luan, Xiufeng Song, Wenzhen Li, Xinchao Wang, Yongbin Zheng, Xiaohong Liu
  - Categories: cs.RO, cs.AI
  - Abstract: Robot-use agents let an off-the-shelf language-model agent operate a robot through software, with no robot data and no training. A coding agent, however, owes much of its competence to its environment: a repository keeps what it has learned, and tests check a change before it ships. A robot's world offers neither and has no undo, so robot-use agents learn by trial and error on the robot and largely relearn in every task. We argue that the agent should grow its own world model while it acts, and present WorldRUA, which rehearses every program in this model and runs on the robot only the steps that the rehearsal certifies as safe. Growing the model raises three questions. How much to model: o…
  - Comment: Project page: https://wuro-ai.github.io/WorldRUA/
- [ ] **[Overview of the NTCIR-19 R2C2 (RAG Responses: Confident and Correct?) Task](https://arxiv.org/abs/2612.38304v1)**
  <!-- aidb:id=arxiv:2612.38304v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Sijie Tao, Hanpei Fang, Atsuya Ishikawa, Nuo Chen, Ziliang Zhao, Yujia Zhou, Young-In Song, Tetsuya Sakai
  - Categories: cs.IR
  - Abstract: This paper provides an overview of the NTCIR-19 R2C2 (RAG Responses: Confident and Correct) task, a new pilot task that evaluates the confidence scores of responses returned by RAG (Retrieval-Augmented Generation) systems. The task hosted two subtasks: PR (Passage Retrieval) and AC (Answering with Confidence). Eight teams participated in the task; the results represent efforts from seven countries.
  - DOI: 10.20736/0002002557
- [ ] **[CalibForge: Adversarial Solver Calibration for Scaling Learnable Terminal Tasks](https://arxiv.org/abs/2608.06352v4)**
  <!-- aidb:id=arxiv:2608.06352v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-06
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Fanzhe Meng, Guoxin Chen, Jiale Zhao, Shuang Sun, Yuzhi Lin, Wayne Xin Zhao, Ruihua Song, Ji-Rong Wen, Kai Jia
  - Categories: cs.LG, cs.CL
  - Abstract: Training terminal agents requires executable and verifiable tasks that are not merely solvable, but appropriately challenging for learning. Executable validation establishes feasibility, yet does not reveal how a task behaves relative to a given solver setting. In this paper, we present CalibForge, an autonomous terminal-task synthesis system that uses verified solver behavior to revise candidate tasks through adversarial solver calibration. Multi-solver calibration targets disagreement within a heterogeneous solver pool, whereas contrastive solver calibration targets a designated strong-pass/weak-fail relation; both operationalize a solver-relative learnable zone anchored in demonstrated s…
  - Comment: Dataset: https://huggingface.co/datasets/AweAI-Team/CalibForge. Repository: https://github.com/AweAI-Team/CalibForge
- [ ] **[Parallax: Addressing Grounding Asymmetry in Human-Agent Collaboration Across Conversation and Applications](https://arxiv.org/abs/2612.33706v2)**
  <!-- aidb:id=arxiv:2612.33706v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-20
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Haoze Guo, Haotian Li, Chengran Xu, Yifang Wang
  - Categories: cs.HC
  - Abstract: Humans increasingly collaborate with LLM-based agents through conversational interfaces, yet complex work also unfolds in existing specialized applications where task state, artifacts, and human judgments evolve outside the conversation. This creates grounding asymmetry: the human's understanding advances through situated work while the agent remains grounded in a lagging conversational record. Using scientific discovery as an illustrative domain, we investigate this problem through a formative study with five researchers. Informed by the findings, we propose the Grounding Loop, a conceptual framework comprising Route, Work, Read Back, and Ground. We operationalize the framework in Parallax…
  - DOI: 10.1145/3856830.3875688
  - Comment: Accepted to CHI 2027
- [ ] **[AirGroundBench: How Well Do Multimodal Large Language Models Perceive, Align, Reason, and Act in Air-Ground Embodied Environments?](https://arxiv.org/abs/2606.28049v2)**
  <!-- aidb:id=arxiv:2606.28049v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-26
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Haotian Li, Yida Wang, Leyuan Wang, XI Ren, Jinshan Lai, Keyang Wang, Zonghao Guo, Qiang Ma, Jianwei Hu, Liuyu Xiang
  - Categories: cs.CV
  - Abstract: Air-ground embodied systems combine global aerial coverage with local ground-level sensing and interaction, providing complementary information for search and rescue, disaster response, infrastructure inspection, and autonomous navigation. However, integrating heterogeneous observations under large viewpoint changes, scale gaps, asymmetric occlusions, and inconsistent reference frames remains challenging for MLLMs. Existing benchmarks often evaluate platforms, views, or capabilities in isolation. To address this gap, we introduce AirGroundBench, a dataset and benchmark for evaluating perception, cross-agent alignment, spatial reasoning, and embodied action in heterogeneous air-ground enviro…
- [ ] **[DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use](https://arxiv.org/abs/2612.32416v2)**
  <!-- aidb:id=arxiv:2612.32416v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-19
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jingduo Pan, Kaidi Yang, Junfang Wang, Xinxin Song, Yinan Shi, Xiangyu Wang, Yawei Jueluo, Yuxiao Cheng, Zhao Yang
  - Categories: cs.AI
  - Abstract: Recent advances in full-duplex speech models and computer-use agents have opened up new possibilities for continuous human-agent interaction. Through speech, users can guide, correct, or redirect agents while they perform computer tasks. However, existing benchmarks provide limited insight into how reliably agents adapt their ongoing actions to user speech. We introduce DuplexCUA-Bench, a bilingual benchmark for evaluating full-duplex voice agents across 15 Web and 14 native macOS applications. The 14 item types fall into six groups (baseline, disfluent opening, goal change, same goal, side talk or background, and stop). The benchmark comprises 421 Web items per language (English and Chines…
- [ ] **[Policy-Guided Latent Subgoal Learning for Hierarchical Offline Multi-Agent Goal-Conditioned Reinforcement Learning](https://arxiv.org/abs/2612.28626v2)**
  <!-- aidb:id=arxiv:2612.28626v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-17
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Shiyi Yang, Rongpeng Li, Niannian Wu, Kechen Meng, Zhifeng Zhao
  - Categories: cs.AI
  - Abstract: Hierarchical goal-conditioned reinforcement learning (GCRL) methods such as HIQL address long horizons through high-level subgoal selection and low-level action execution. Nevertheless, HIQL-CTDE, a hierarchical extension to offline cooperative multi-agent learning under centralized training with decentralized execution (CTDE), encounters a representation supervision gap: centralized value learning does not supervise the separate local subgoal encoders, whose outputs are detached during hierarchical policy optimization. We propose Policy-Guided Latent Subgoal Learning (PGLS) to connect these components. PGLS combines centralized goal-conditioned advantage-weighted regression with bottom-up…
  - Comment: Accepted at AAAI 2027. 17 pages, 4 figures, 8 tables, including supplementary material
- [ ] **[Inference Auctions](https://arxiv.org/abs/2609.40070v2)**
  <!-- aidb:id=arxiv:2609.40070v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-30
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Keegan Harris, Siddharth Prasad, Asher Trockman, Nika Haghtalab, Michael I. Jordan
  - Categories: cs.LG, cs.AI, cs.GT
  - Abstract: When inference demand exceeds available compute capacity, model providers must decide which requests should be served first. Users have different tolerances for delay from an LLM API, but current priority pricing schemes compress these differences into coarse fixed-price service tiers. We design an inference auction that allows users to bid for faster service. Our auction allocates priority in an economically efficient way without sacrificing latency, and we develop fast algorithms for implementing prices that incentivize truthful bidding. We also design an autobidding agent for our inference auction, where users specify an inference budget and the autobidder dynamically adjusts its bids ov…
  - Comment: Accepted to ICLR 2027
- [ ] **[Short-horizon Duesenberry Equilibrium](https://arxiv.org/abs/2603.16108v4)**
  <!-- aidb:id=arxiv:2603.16108v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-17
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jaime Alberto Londoño
  - Categories: q-fin.MF, math.PR
  - Abstract: We develop a continuous-time general equilibrium framework for an infinite heterogeneous population whose household types are transported by a Brownian flow. Agents repeatedly solve short-horizon optimization problems over state-price-discounted consumption and wealth, which admit an endogenous relative-income criterion in equilibrium. For the resulting Radner-type equilibrium, called a short-horizon Duesenberry equilibrium, we obtain a complete characterization and an existence theorem; market completeness and the absence of state-tame arbitrage emerge endogenously from market clearing. Finally, the equity premium puzzle is shifted to a question about the volatility of aggregate total weal…
  - Comment: 40 pages. Shorter version; statements renumbered; complete proof of Theorem 3.8
- [ ] **[MultiphaseHUB for Evidence-Grounded Metadata Curation and Task-Aware Compression of Multiphase Data](https://arxiv.org/abs/2610.28644v3)**
  <!-- aidb:id=arxiv:2610.28644v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-29
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yingyan Zeng, J. P. Panda, Avranshu Mahanty, Han Hu, Depeng Xu, Ying Sun
  - Categories: cs.DL
  - Abstract: MultiphaseHUB is a community infrastructure for finding, comparing, and reusing multiphase transport data. Its expanded public catalog indexes experimental, simulation, literature-derived, and operational data and links records to source repositories, publications, physical conditions, and access terms. Six interactive literature catalogs support cross-study comparison of reported conditions and digitized results across boiling, condensation, spray cooling, and shock--droplet interaction. Researchers can use these records to formulate hypotheses about physical regimes and mechanisms and identify datasets for testing their predictions. The public MultiphaseHUB Agent supports natural-language…
- [ ] **[Post-Training at the Edge of Detectability: A Game-Theoretic Approach to Fine-Tuning](https://arxiv.org/abs/2607.26358v3)**
  <!-- aidb:id=arxiv:2607.26358v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-29
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Keegan Harris, Brian W. Lee, Ian Waudby-Smith, Philip Amortila, Nika Haghtalab, Michael I. Jordan
  - Categories: cs.LG, cs.AI, cs.GT
  - Abstract: Reinforcement learning (RL) fine-tuning is widely used in language model training to improve performance on a target task while limiting drift from a reference policy. A standard way to balance this trade-off is via a KL-regularized RL objective, although this formulation does not by itself provide a principled way to set the regularization coefficient. In practice, the coefficient is typically chosen heuristically or via hyperparameter search, which can lead to unnecessary overhead in training cost or undesirable reward-retention trade-offs. We instead propose a game-theoretic framework that gives this trade-off an explicit statistical interpretation. Specifically, we study a sequential ga…
  - Comment: Accepted to ICLR 2027
- [ ] **[Context Has a Price: Adding and Removing Context for LLM Coding Agents under Prefix Caching](https://arxiv.org/abs/2611.22238v2)**
  <!-- aidb:id=arxiv:2611.22238v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-17
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zerui Yang, Miaomiao Dong, Quan Xue, Chaorui Zhang, Xuanyu Zheng, Xiyuan Wang, Haolin Ruan, Xueyan Niu, Guangcheng Song, Weixi Zhang, Wei Han, Bo Bai
  - Categories: cs.AI
  - Abstract: Coding agents repeatedly send their conversation history to a language model. Adding useful code may reduce search, while removing old tool outputs may shorten later prompts. But do these changes reduce the cost of solving a task? We study this as a measurement problem in more than 20,000 runs of open models on SWE-bench Verified, SWE-bench and Loc-Bench. We account separately for uncached input, cached input and output tokens. Three findings emerge. First, in our main evidence-package experiments, retrieved code reduces read and search commands by 18--34%, but increases cost by 33--42% when cached input costs one tenth of uncached input, without a measurable improvement in resolution. Seco…
- [ ] **[Done, But Still Working: Anytime Evaluation of When Coding Agents Should Stop](https://arxiv.org/abs/2611.22901v2)**
  <!-- aidb:id=arxiv:2611.22901v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-17
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zerui Yang, Quan Xue, Miaomiao Dong, Chaorui Zhang, Xuanyu Zheng, Xiyuan Wang, Haolin Ruan, Xueyan Niu, Guangcheng Song, Weixi Zhang, Wei Han, Bo Bai
  - Categories: cs.AI
  - Abstract: Coding agents often continue working after their own tests pass. Does this additional work improve the patch, and how much could be saved by stopping earlier? We study these questions through anytime evaluation: replaying recorded runs, scoring intermediate patches with hidden tests, and measuring the cost incurred at each step. For policies that only stop a run or select an earlier patch, this allows paired comparisons without generating new trajectories, provided replay preserves the relevant states. Across about 6,000 runs of eight open models in two scaffolds on SWE-bench Verified, we find substantial differences in the value of continued work. The hindsight saving available at passing…
- [ ] **[Reinforced Collaboration in Multi-Agent Flow Networks](https://arxiv.org/abs/2605.12943v2)**
  <!-- aidb:id=arxiv:2605.12943v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-13
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zheng Wang, Yuang Liu, Yangkai Ding
  - Categories: cs.LG
  - Abstract: Multi-agent systems provide a powerful way to extend large language models (LLMs) by decomposing a complex task into specialized subtasks handled by different agents. However, their performance is often hindered by error propagation, arising from suboptimal workflow design or inaccurate agent outputs, which can propagate through the agent collaboration process and degrade final results. To address the challenges, we present MANGO (Multi-Agent Network Gradient Optimization), a data-driven framework that organizes and refines agent collaboration via a flownetwork constructed from past successful workflows. MANGO integrates reinforcement learning and textual gradients to jointly optimize workf…
  - Comment: This paper has been accepted by AAMAS 2027 Findings
- [ ] **[Early-Stage Prediction of Review Effort in AI-Generated Pull Requests](https://arxiv.org/abs/2601.00753v3)**
  <!-- aidb:id=arxiv:2601.00753v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-01-02
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Dao Sy Duy Minh, Huynh Trung Kiet, Nguyen Lam Phu Quy, Pham Phu Hoa, Tran Chi Nguyen, Nguyen Dinh Ha Duong, Truong Bao Tran
  - Categories: cs.SE
  - Abstract: AI coding agents now open pull requests (PRs) at scale, and human maintainers must decide where to spend their review time. We study 33,707 agent-authored PRs and find two regimes. In the first, PRs are merged almost at once: 28.3% are merged within one minute of creation, mostly in a small number of repositories. In the second, PRs enter review and can draw many comments, and 4.0% of the rejected PRs that received human feedback are then abandoned ("ghosting"). We ask whether a PR that will need much review can be found at the moment it is opened. A LightGBM model that uses only creation-time signals reaches AUC 0.95 on later PRs. If maintainers look first at the 20% of PRs that the model…
  - DOI: 10.1145/3793302.3793609
  - Comment: 5 pages, 4 figures. Corrected version of the paper published at MSR '26: results recomputed from the public dataset, main finding on structural features revised; changes are listed at the end of the paper. Scripts included as ancillary files
- [ ] **[Capabilities of Gemini 4 in Medicine](https://arxiv.org/abs/2612.38225v1)**
  <!-- aidb:id=arxiv:2612.38225v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Samuel Schmidgall, Valentin Liévin, Lin Yang, Ningren Han, Anil Palepu, Wei-Hung Weng, Debanshu Das, Feng Li, Jun Cheng, Mike Schaekermann, Jihyeon Lee, Po-Hsuan Cameron Chen, Yongshuo Zong, Ellery Wulczyn, Ines Mezerreg, Theo Guidroz, Théo Moutakanni, Ulysse Marteau-Ferey, Charlotte Caucheteux, An…
  - Categories: cs.AI
  - Abstract: Medical AI has moved from research pilots into routine clinical use, yet evidence on real-world workflow performance, clinical safety, and scalable efficiency lags behind. Evaluation must move beyond static, text-only benchmarks to test retrieval and synthesis from electronic health records (EHRs), multimodal and agentic reasoning, patient and care-team interactions, and clinical software operation. We evaluated four Gemini 4 models (Neon, Carbon, Helium, and Hydrogen) alongside Claude Opus 5.5 and GPT-6 Astra across three effort levels on 12 benchmark suites (11,359 tasks) spanning scanned charts, imaging, telehealth, clinical cases, and live software. Without custom fine-tuning or special…
- [ ] **[The Rise of AI-Native Software Engineering: Implications for Practice, Education, and the Future Workforce](https://arxiv.org/abs/2606.12986v2)**
  <!-- aidb:id=arxiv:2606.12986v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-11
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Mamdouh Alenezi
  - Categories: cs.SE
  - Abstract: Generative Artificial Intelligence (GenAI), Large Language Models (LLMs), and emerging Agentic AI constitute the most disruptive transformation in the history of software engineering (SE), reshaping development processes, required competencies, professional roles, and the educational outcomes that universities must deliver. This paper presents a systematic review of 48 verified, influential peer-reviewed publications (2016--2026) drawn from leading venues in software engineering, machine learning, computing education, human--AI collaboration, and software productivity. Studies were discovered, screened, and analyzed through a four-agent research workflow (Literature Discovery, Scientometric…
- [ ] **[Agentic Sandboxes in the Wild: Workloads, Resource Use, and Failures](https://arxiv.org/abs/2612.38219v1)**
  <!-- aidb:id=arxiv:2612.38219v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Wei Gao, Dong Chen, Lunxi Cao, Yuheng Zhao, Shuaibing Zhao, Zhongwen Li, Wanhe An, Fangwen Dai, Zhehong Wu, Jiachen Zhang, Jiaqi Wu, Junbo Zhang, Kezhong Yan, Yulin Zhu, Nan Ya, Jing Li, Wanxi Deng, Wei Wang
  - Categories: cs.DC
  - Abstract: Agentic AI turns sandboxed execution into a cluster service: tasks need isolated environments that preserve state across turns, start quickly under large-scale fan-out, and safely execute model-generated actions. We present ROCK, a production sandbox platform that has served agentic workloads at Alibaba for over a year across tens of clusters. Its design preserves execution context across actions and allows resources to be configured independently of OCI images. Traffic separation, backend rate limiting, and selective warming support sandbox creation under large fan-out. Runtime isolation, resource limits, configurable action constraints, and health monitoring provide layered failure contai…
- [ ] **[NOVA-AutoResearch: A Self-Evolving Swarm of AI Researchers for Open-Ended Optimization](https://arxiv.org/abs/2612.08441v2)**
  <!-- aidb:id=arxiv:2612.08441v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-05
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Jiawei Sun, Ruijie Ye, Zhennan Pang, Yihao Song, Zijun Chen, Chaoyang Ouyang, Siru Chen, Xianting Huang, Xiyu Wang, Yuling Xiong, Jiahe Yu, Kaihui Wu, Chao Zhou, Junwei Pan, Chengguo Yin, Haijie Gu, Irwin King, Shaohua Liu, Shudong Huang, Qingsong Luo, Shaoxin Liu, Changyuan Cui, Hanbin Wang, Zhiga…
  - Categories: cs.AI, cs.IR, cs.LG, cs.MA
  - Abstract: As AI systems evolve into tool-using agents, open-ended optimization can proceed through repeated intervention and reliable evaluation. Yet many existing systems remain workflow-centric, with predefined stages and roles, and follow a single lineage or rely on hand-designed exploration mechanisms. We present NOVA, a self-evolving, agent-centric swarm of AI researchers for tasks with well-defined evaluation metrics. Agents coordinate through shared experimental state, observing one another as part of their evolving environment while maintaining distinct research preferences. Under a fixed budget, agent concurrency governs the breadth-depth trade-off, and budget-mediated selection determines w…
  - Comment: Technical report. 56 pages, including references and appendices
- [ ] **[Self-Taught Policy Improvement for Vision-Language Game Agents](https://arxiv.org/abs/2612.38204v1)**
  <!-- aidb:id=arxiv:2612.38204v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Zhengcheng Wang, Jiahao Wu, Ka Yiu Lee, Xianliang Wang, Wenhao Yu, Xinyi Yang, Wentao Zhou, Zhe Ni, Hanlin Yang, Liwen Zhu, Weiming Liu, Stefano V. Albrecht, Yitao Liang, Haobo Fu
  - Categories: cs.LG
  - Abstract: Vision-language models (VLMs) have achieved strong performance on visual question answering (QA), yet they are ineffective at playing games directly from raw pixels. This gap stems from a fundamental mismatch: VLM pretraining is centered on image-grounded QA, whereas game playing requires goal-directed action generation, which is far outside the pretraining distribution. Compared with raw action generation, in-game reasoning about the visual scene is structurally closer to image QA. Based on this insight, we propose a self-taught policy improvement framework that uses reasoning tokens, rather than action tokens, as the primary alignment target for VLM post-training in games, \rev{without re…
  - Comment: 25 pages,4 figures
- [ ] **[$τ^2$-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982v2)**
  <!-- aidb:id=arxiv:2506.07982v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-06-09
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Victor Barres, Honghua Dong, Soham Ray, Xujie Si, Karthik Narasimhan
  - Categories: cs.AI, cs.CL
  - Abstract: Existing benchmarks for conversational AI agents simulate single-control environments, where only the AI agent can use tools to interact with the world, while the user remains a passive information provider. This differs from real-world scenarios like technical support, where users need to actively participate in modifying the state of the (shared) world. In order to address this gap, we introduce $τ^2$-bench, with four key contributions: 1) A novel Telecom dual-control domain modeled as a Dec-POMDP, where both agent and user make use of tools to act in a shared, dynamic environment that tests both agent coordination and communication, 2) A compositional task generator that programmatically…
- [ ] **[QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval](https://arxiv.org/abs/2612.04768v2)**
  <!-- aidb:id=arxiv:2612.04768v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-03
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zhoucai Tang, Xiangpeng Li, Yuan Su, Deqiang Ouyang, Ning Wang
  - Categories: cs.CL
  - Abstract: Large language model (LLM)-based agents increasingly rely on external tools to solve complex tasks, making accurate tool retrieval from large-scale repositories essential. Existing retrieval methods, however, face two key limitations: the semantic mismatch between user queries and tool documents, and the failure to exploit structural dependencies among tools. We introduce QS-Graph, a training-free framework that addresses both limitations. Query-Shot Augmentation adaptively groups example queries into document-anchored intent prototypes, preserving diverse ways in which a tool may be requested. Graph Hyperlink Expansion aggregates these prototypes into a tool-level representation, propagate…
  - Comment: Accepted by AAAI 2027
- [ ] **[Self-Confirming Similarity: Identification and Excess Cooperation Among AI Agents](https://arxiv.org/abs/2612.38196v1)**
  <!-- aidb:id=arxiv:2612.38196v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: So Sasaki
  - Categories: cs.GT, econ.TH
  - Abstract: Copies of one AI model increasingly meet in strategic settings, and they can cooperate in one-shot dilemmas if each believes that its partner's play moves with its own. We ask whether anonymous play can discipline that belief when the population's own behaviour generates the data. The part of the belief that drives behaviour, how closely a partner's policy moves with one's own, is not identified by outcome data: a copy is observationally equivalent to a stranger who plays the same policy, so in a behavioural monoculture, where all lineages use the same policy, every similarity belief is self-confirming. Repeated matches identify the share of copies up to exact behavioural clones, with a sha…
  - Comment: 94 pages, 5 figures, 4 tables. Working-paper version. Code and data: https://github.com/s0sasaki/self-confirming-similarity
- [ ] **[Measuring How Persistent Memory Changes the Actions and Costs of Language Model Agents That Use Tools](https://arxiv.org/abs/2609.05441v2)**
  <!-- aidb:id=arxiv:2609.05441v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-07-26
  - Updated: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Shweta Mishra, Shashank Mishra
  - Categories: cs.AI
  - Abstract: Long-term memory for large language model (LLM) agents is usually evaluated with conversational recall benchmarks, which score answers about past dialogue rather than whether remembered facts change what a tool-using agent does. We present MERIT, a benchmark that measures the marginal utility of agent memory under explicit cost accounting. MERIT provides episodic tool-use tasks in three domains whose dependence on earlier episodes is leak-checked at generation time and scored on world state, a difficulty ladder that ends in updated-fact recall, controlled memory corruption, and full token metering, including memory-side calls. Across 98,590 scored episodes, including a preregistered three-m…
  - Comment: v2: revised version under review at Discover Artificial Intelligence; retitled. Extends the study to 98,590 episodes with temporal and conflict-aware retrieval, an implicit-update tier, failure analysis and a counterfactual replay. Corrects the v1 Opus 4.8 episode count (141, not 6x50). 39 pages, 9…
- [ ] **[A General Theory of Dynamic Programming under Long Run Discount Conditions](https://arxiv.org/abs/2612.38181v1)**
  <!-- aidb:id=arxiv:2612.38181v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Chengyuan Peng, John Stachurski, Chien-Hsiang Yeh
  - Categories: math.OC, econ.TH
  - Abstract: In many economic and financial models, discount rates depend on the economic environment and the choices of individual agents. This paper develops a unified theory of dynamic programming that accommodates state- and action-dependent discount rates. We provide long-run discount restrictions under which an optimal policy exists, Bellman's principle of optimality holds, and value and policy iteration converge geometrically. The theory is formulated for abstract dynamic programs, which allows it to cover a wide range of preference structures, as well as formulations designed for Q-learning and structural estimation. The method extends to unbounded rewards via weighted supremum norms. Applicatio…
- [ ] **[An Agentic Framework with Band-Targeted Conditional Diffusion Augmentation for Predicting Episodic Peak Aquifer Recharge Events Critical for Groundwater Sustainability](https://arxiv.org/abs/2612.40568v1)**
  <!-- aidb:id=arxiv:2612.40568v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Pramod Lekhak, Debaditya Chakraborty, Hakan Basagaoglu, F. Paul Bertetti
  - Categories: cs.AI
  - Abstract: Episodic high-recharge events are critical for replenishing karst aquifers in semi-arid regions, but data-driven models often perform poorly for these events because they are rare and underrepresented in training data. We present the first application of conditional Denoising Diffusion Probabilistic Models (DDPM) for tabular hydrologic data augmentation, generating synthetic recharge samples within upper-tail quantile bands (70-100th percentile). The DDPM framework couples an artificial intelligence (AI) predictor, Extremely Randomized Trees, with physically constrained post-generation filtering. An agentic optimization protocol automates 50 hyperparameter experiments, 15-seed reproducibili…
- [ ] **[Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443v3)**
  <!-- aidb:id=arxiv:2608.27443v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-27
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Ting Yan
  - Categories: cs.HC, cs.CR
  - Abstract: AI agents are poised to become a primary interface to digital products, acting across email, files, payments, and personal data. People without professional software backgrounds need understandable, reusable ways to control actions across services. We examine a mechanism in which a language model maps actions to plain-language consequence categories with user-authored "allow", "ask", or "never" rules. We ask what is gained and lost when decisions are made in advance as reusable rules rather than separately for each action. We analyzed 113 participants without professional software backgrounds across three conditions: per-action human-in-the-loop approval (HITL), automated per-action model r…
  - Comment: 15 pages, 5 figures. Accepted at the 2027 ACM Conference on Intelligent User Interfaces (IUI 2027). Revised camera-ready version
- [ ] **[Litchi: A Multiscale Agentic Simulator for Physical AI](https://arxiv.org/abs/2612.38163v1)**
  <!-- aidb:id=arxiv:2612.38163v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Wanqi Zhong, Tianyu Xin, Jiankun Zhong, Haoran Liao, Heyang Yu, Haomin Li, Mingkang Zhang, Xiaobiao Du, Jie Tan, Yiming Wang, Haotian Shen, Bo Peng, Zizhuo Wang, Weitao Xiong, Kexu Li, Zhenyi Yang, Zhenyu Yang, Jiakang Jin, Chi Wan, Liyi Luo, Yongliang Shi, Haoxi Ran, Xiaoyu Tian, Haozhe Lou, Yimin…
  - Categories: cs.RO
  - Abstract: Simulation is to physical AI what a coding environment is to software agents: the place where ideas are run, checked, and improved. Simulators for embodied AI have gone through three generations (hand-crafted physics engines, GPU-parallel and photorealistic platforms, and data-grounded or generative simulation), and we argue a fourth has begun. In an agentic simulator, coding agents build the world, add physics, calibrate it against measurements, and develop policies, with every step recorded so it can be checked by people and on hardware. The physics a task needs is set by the scale at which the robot interacts and the frequency at which it must decide: crossing a city spans kilometers at…
  - Comment: Litchi AI Team
- [ ] **[Learning Agentic Vision-Language Game Agents from Trajectory-Derived Supervision](https://arxiv.org/abs/2612.38157v1)**
  <!-- aidb:id=arxiv:2612.38157v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Jiahao Wu, Zhengcheng Wang, Xianliang Wang, Wei Qiu, Wentao Zhou, Zhe Ni, Hanlin Yang, Liwen Zhu, Weiming Liu, Shuai Li, Haobo Fu
  - Categories: cs.LG, cs.AI
  - Abstract: Vision-language game agents are typically trained to predict the next action from gameplay demonstrations in a supervised fine-tuning (SFT) manner. While effective for learning short-horizon behavior, this training view underuses the process structure already present in trajectories, including how plans persist across multiple steps, how actions are carried out under a plan, and how execution outcomes signal when a new plan is needed. Gameplay trajectories contain richer supervision than action labels alone. When organized into plan-conditioned segments, they naturally specify how an agent should form a plan, act under that plan over time, and track whether execution is still aligned with i…
  - Comment: 26 pages
- [ ] **[SysConAgent: An LLM-Based Agentic Approach for Automated System-Level Concurrency Bug Reproduction](https://arxiv.org/abs/2612.38147v1)**
  <!-- aidb:id=arxiv:2612.38147v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hasan Masum, Mehreen Rashid, Tarannum Shaila Zaman
  - Categories: cs.SE
  - Abstract: Reproducing system-level concurrency bugs is challenging because it requires failure-inducing inputs from multiple processes along with the system-call interleaving that triggers the bug. Recent work introduces semi-automated techniques that simplify reproduction, but these approaches still require substantial manual effort. In parallel, although LLM-based fully automated methods achieve strong performance in other software domains, their application to system-level concurrency bugs remains unexplored. To address this gap, we present SysConAgent, the first fully automated multi-agent framework for system-level concurrency bugs that mirrors the three-step process followed by human developers…
  - Comment: Accepted at IEEE/ACM International Conference on Software Engineering (ICSE) 2027
- [ ] **[Verifiable Disclosure Necessity for Tool-Using Agents via Zero-Knowledge Proofs](https://arxiv.org/abs/2612.38128v1)**
  <!-- aidb:id=arxiv:2612.38128v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Mohammad M Maheri, Alberto Centelles Hidalgo, Hamed Haddadi, Alex Davidson
  - Categories: cs.CR, cs.AI, cs.LG
  - Abstract: Large language model (LLM) agents decide which of a user's private attributes flow to which tool and for what purpose. When an agent over-requests because of reasoning errors, hallucinated dependencies, or adversarial tool metadata, the user cannot verify that the disclosure was necessary, and a direct check would expose the provider's proprietary workflow. We present NeedProof, which makes disclosure necessity provable without revealing the workflow. The agent registers a commitment to its workflow graph once. Before a disclosure, it proves in zero knowledge that the attributes already disclosed cannot reach the declared goal, that the requested set makes the goal reachable, and that remov…
  - Comment: 55 pages, 7 figures, 15 tables
- [ ] **[Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN](https://arxiv.org/abs/2612.38127v1)**
  <!-- aidb:id=arxiv:2612.38127v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Hoseong Kim, Jay Shim, Junwon Son, Rakwon Choi, Younggi Kim, Hyungmo Koo, Seokjun Lee, Myeongsu Kang, Areum Kim, Wonseop Lee
  - Categories: cs.RO, cs.CV
  - Abstract: In human-aware vision-and-language navigation, an agent must follow route instructions while avoiding people in motion. We separate route interpretation from motion planning. A Qwen3-VL-4B navigator initialized from SimpleVLN proposes short moves. A map executor uses onboard RGB-D and the agent's pose to plan each move with lattice A*, accounting for nearby people and learned collision risk. We train the navigator with rejection-sampling fine-tuning (RFT) and group relative policy optimization (GRPO) with the executor in the loop. On the 300 val_unseen episodes used for model selection, adding only the map executor raised SimpleVLN's local score from 20.58 to 38.57. Our final system scored…
  - Comment: RoboWorld Challenge 2026 Technical Report, Track 2 (HA-VLN 2.0), Focus AI x Safe AI. 7 pages, 2 figures, 1 table
- [ ] **[Mechanism Design Beyond Expected Utility: Dynamic (In)Consistency and Full Surplus Extraction](https://arxiv.org/abs/2612.38125v1)**
  <!-- aidb:id=arxiv:2612.38125v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: David S. Ahn, Mengxi Zhang, Mu Zhang
  - Categories: econ.TH
  - Abstract: We study mechanism design for selling an indivisible object to a buyer with non-expected-utility preferences under objective risk. The buyer's risk preference exhibits constant risk aversion, while his information preference is largely unrestricted. We develop a novel revelation principle for sophisticated non-expected-utility agents and establish Myersonian-style links between the buyer's information rent and the allocation rule. We then show that, with unrestricted dynamic mechanisms, the seller can approximately implement any allocation probability rule, including non-monotone ones, and any division of the associated surplus, including full surplus extraction. Full surplus extraction is…
- [ ] **[SkillSpector: A Pre-Publication Security Control for Agent Skills](https://arxiv.org/abs/2612.38115v1)**
  <!-- aidb:id=arxiv:2612.38115v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-23
  - Topics: agents, rag, research
  - Authors: Nir Paz, Keshav Pradeep, Narendran Raghavan, Ashley Nikirk, Yashraj Basavaraj Patil, Mohit Gupta
  - Categories: cs.CR, cs.AI, cs.SE
  - Abstract: Agent skills package procedural knowledge for large language model (LLM) agents in a form that can be discovered and loaded at inference time. They let agents acquire domain-specific workflows without retraining, but they also create a new software supply-chain surface: a skill may combine natural-language instructions, activation metadata, permission declarations, dependencies, and executable helper code. Existing scanners rarely reason across all of these together. We present SkillSpector, a pre-publication security scanner for agent skills. SkillSpector normalizes a skill bundle into a shared state and runs static pattern detectors, AST and taint analyzers, manifest consistency checks, m…
  - Comment: 9 pages, 2 figures, 5 tables. Presented at the First Workshop on Agent Skills (Agent Skills '26), ACM CAIS 2026, San Jose, CA, USA. Code: https://github.com/NVIDIA/SkillSpector
- [ ] **[SymbioSys: Co-Adapting Agentic Workflows and LLM Serving Capacity](https://arxiv.org/abs/2612.32668v2)**
  <!-- aidb:id=arxiv:2612.32668v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-19
  - Updated: 2026-12-23
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yufan Du, Yuhang Du, Chengxuan Wang, Zishen Wan, Shan Yu, Xuanfei Ren, Zifan He, Zijian Ding, Blaise Tine, Jason Cong
  - Categories: cs.DC, cs.AI
  - Abstract: Large language models (LLMs) with multi-step agentic workflows can solve increasingly complex applications, but often incur high inference costs and long job completion times (JCT). Neither more nor less computation is always better: the appropriate workflow and model selection depend on task complexity, model capabilities, costs, and latencies that vary with load. Existing approaches typically optimize workflows for task quality and LLM serving for latency or cost separately. Recent efforts have begun to bridge this gap but rely on pre-collected quality and performance profiles, which cannot capture every task and changing serving states. We present SymbioSys, a reasoning-guided LLM servin…
  - Comment: 20 pages, 11 figures, 18 tables. Project: https://github.com/Yufan-Du/SymbioSys-LLM-Serving
- [ ] **[Animating worlds](https://openai.com/index/animating-worlds)**
  <!-- aidb:id=url:7c825765ca7384c2b9af -->
  - Feed: OpenAI research and engineering
  - Published: 2026-12-23
  - Topics: research, engineering
  - Categories: Research
  - Abstract: A deeper preview of how artists can use AI to create and refine fully editable animations.
- [ ] **[A Sonnet for Another Machine](https://openai.com/index/surprising-agent-behavior-in-eim1)**
  <!-- aidb:id=url:4fab33da78714cc20d4d -->
  - Feed: OpenAI research and engineering
  - Published: 2026-12-23
  - Topics: research, engineering
  - Categories: Safety and Alignment
  - Abstract: OpenAI investigates unexpected creative and social behaviors in teams of AI agents and explores the implications for alignment and control.
- [ ] **[SecID: An LLM-Guided Framework for Threat-Aware Secondary Asset Identification with Quantitative RTL Analysis](https://arxiv.org/abs/2611.33453v2)**
  <!-- aidb:id=arxiv:2611.33453v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-24
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Md Ajoad Hasan, Dipayan Saha, Upoma Das, Sujan Kumar Saha, Mark Tehranipoor, Farimah Farahmandi
  - Categories: cs.CR, cs.AI
  - Abstract: The growing complexity of modern hardware designs is making security assurance increasingly difficult. One of the foundational steps in pre-silicon security verification is identifying security assets. While primary assets are often evident from design functionality, the internal signals that can facilitate their compromise are much less apparent. Complex data- and control-flow dependencies create many such internal security-critical locations, whose exploitation depends on the threat-specific attack mechanism---these are the secondary assets. To precisely identify these, we propose SecID, a multi-agent framework that combines deterministic RTL analysis with bounded dynamic evaluation and L…
  - Comment: This paper will be presented at Design, Automation and Test in Europe Conference (DATE) 2027
- [ ] **[StateCraft: Augmenting Video World Models with Abstract-State Reasoning](https://arxiv.org/abs/2610.19795v2)**
  <!-- aidb:id=arxiv:2610.19795v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-14
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Lorenzo Venturoli, Nedko Savov, Xi Wang, Marc Pollefeys, Luc Van Gool
  - Categories: cs.CV, cs.AI, cs.LG
  - Abstract: Video world models aim to simulate complex environments with realistic appearance and dynamics. Maintaining consistency over long interactions requires tracking past actions and understanding how those actions affect the environment. Video world models can only generate partial observations of the entire world at a time. Remembering past observations alone may not be sufficient in every scenario, as they may no longer reflect the world after a sequence of actions. We introduce a paradigm that decouples a persistent, updatable abstract state from the visual state. The abstract state keeps track of the entities' changes as the world evolves, and is used to condition the visual state, which re…
- [ ] **[Accumulated Expectations Improve Intelligent Agent Adaptation in Dynamic Environments](https://arxiv.org/abs/2612.38067v1)**
  <!-- aidb:id=arxiv:2612.38067v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Paola Rizzo, Hector Munoz Avila, David W. Aha
  - Categories: cs.AI
  - Abstract: Intelligent agents that adapt to dynamic environments need to (1) verify that the actual effects of their actions are consistent with their expected effects (generated during planning) and (2) change their execution schedules, actions, plans or goals if discrepancies arise among the expected and actual effects. In this paper we introduce accumulated expectations, which are a new type of expectations that maintain a history of the assumed effects of an agent's executed actions to enhance its adaptation abilities. We formally define accumulated expectations, contrast them with other forms of expectations that have previously been studied, and test them in dynamic simulation environments using…
  - Comment: 18 pages, 4 figures, 1 table. Proceedings of the 12th Annual Conference on Advances in Cognitive Systems (ACS 2025)
- [ ] **[maPO-Exec: An Execution Ontology for Efficient Multi-Agent Plan Execution and Fault Diagnosis](https://arxiv.org/abs/2612.38064v1)**
  <!-- aidb:id=arxiv:2612.38064v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Bharath Muppasani, Biplav Srivastava, Vignesh Narayanan
  - Categories: cs.RO, cs.AI, cs.MA
  - Abstract: Plans for multi-robot systems are computed using idealized models of both the robot and the environment, but they are executed by physical robots that turn and drive at different speeds in dynamic environments, and sometimes fail. The team must find out what went wrong when a robot fails and repair its plan online when new, unaccounted obstacles appear. Both tasks depend on a record of how execution departed from the plan, and on whether each departure was observed, derived by a rule, or inferred under a model, which we call its epistemic status. Execution logs typically do not make this distinction, and existing ontologies describe plans or single robots, not how a team executes a joint pl…
  - Comment: 33 pages, 16 figures, 24 tables, including technical appendix
- [ ] **[SMASH: Structured Memory from Agent Session Hypergraphs](https://arxiv.org/abs/2612.38062v1)**
  <!-- aidb:id=arxiv:2612.38062v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Yi Lin, Guanye Li, Hanyuan Zhu, Kuai Fang
  - Categories: cs.AI
  - Abstract: Large language model (LLM) agents increasingly rely on past experience to guide present decisions, yet critical prior observations can be hard to retrieve and subsequent changes may invalidate earlier conditions. Agent interaction logs offer a natural structure for both challenges. We introduce SMASH (Structured Memory from Agent Session Hypergraphs), layering intra-session execution hyperedges and cross-session dependency links directly above unmodified session logs without external embeddings. Within sessions, SMASH traces invocation hyperedges backward across compaction checkpoints to recover decision-relevant observations while distinguishing prior observations from concurrently issued…
- [ ] **[Learned Restraint: Task-Conditioned Least-Privilege Learning for Executable Terminal and MCP Agents](https://arxiv.org/abs/2608.18351v2)**
  <!-- aidb:id=arxiv:2608.18351v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-08-18
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Alexander Tu, Michael Tu
  - Categories: cs.CR, cs.AI, cs.LG, eess.SY
  - Abstract: Tool-using large language model agents can complete a task while exercising authority that the user did not grant or the task does not need, causing excess-authority errors. Traditional permission gating systems alone are insufficient to prevent these errors. We study whether post-training can teach a 4B-parameter model to choose task-conditioned authority in executable terminal and Model Context Protocol (MCP) environments to complement those measures. We propose a framework where each action is audited before execution and again from observed effects along six dimensions of risk. This auditing is conducted using deterministic verifiers that score completion, evidence, exact state, prohibi…
  - Comment: Accepted at IEEE CCNC 2027. 10 pages, 3 figures, 6 tables. v2: accepted version with updated title, added reward ablation, and code and model links
- [ ] **[AgentBridged Sandbox: Multi-Agent Isolation for Secure AI Workflows](https://arxiv.org/abs/2612.38059v1)**
  <!-- aidb:id=arxiv:2612.38059v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Leo de Castro, Yue Guo, Harish Karthikeyan, Antigoni Polychroniadou, Sumitra Ganesh
  - Categories: cs.CR, cs.AI
  - Abstract: Containerization constrains where an AI agent executes but does not, by itself, prevent misuse of files, credentials, or network access legitimately available within its environment. Recent reporting on coordinated AI-agent activity involving Hugging Face highlights the need to consider risks arising not only from individual agents, but also from interactions among agents. This paper presents AgentBridged Sandbox, an implemented and evaluated multi-agent architecture designed to limit sensitive-data disclosure across workflows involving external services. The design separates work between a private agent, which can access confidential data but has no external connectivity, and a public agen…
- [ ] **[Understanding API Breaking Changes in Quantum Software: From Empirical Analysis to Agentic Migration](https://arxiv.org/abs/2612.38056v1)**
  <!-- aidb:id=arxiv:2612.38056v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Haruto Ohto, Yuta Ishimoto, Shinji Kusumoto
  - Categories: cs.SE
  - Abstract: Library evolution can introduce breaking changes, requiring client developers to migrate their code. For classical software, prior studies have shown that breaking changes are common, and large language model (LLM) agents have been proposed to migrate the affected clients. However, it remains unclear whether these findings generalize to quantum software, which is built on libraries such as Qiskit, Cirq, and PennyLane. Therefore, we studied the breaking changes of 18 quantum software libraries and evaluated an LLM agent for migration on the clients that these changes affect. Our analysis covered 573 release pairs of these libraries, 15,228 client repositories, and 22 migrations that develope…
  - Comment: 12pages
- [ ] **[BG-AGT: Natural Language Driven Agentic Orchestration for End to End Bacterial Comparative Genomics](https://arxiv.org/abs/2612.38052v1)**
  <!-- aidb:id=arxiv:2612.38052v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Amlan Audri, Sakib Abrar Hossain, Md. Shaheenur Islam Sumon, Maqsud Hossain, Susu M. Zughaier, Muhammad E. H. Chowdhury
  - Categories: cs.AI, q-bio.GN
  - Abstract: Analyzing bacterial genomics data is a challenging task that requires computational expertise, because the analysis tools must be chained and each has its own dependencies and formats. Modern large language model (LLM) systems have the potential to undertake this, but most LLM-based agents generate analysis code dynamically, so identical requests can produce different computations. This motivated us to develop BG-AGT (Bacterial Genomics Agent), a system operated through natural language for the downstream processing of bacterial genomics data. It stems from the design philosophy of fixed computation, but flexible invocation. BG-AGT derives the intent of user messages and selects among prese…
  - Comment: This manuscript has been submitted to Bioinformatics (Oxford University Press) for consideration for publication
- [ ] **[Are Multiple AI Agents Smarter than One? Benchmarking Multi-Agent Systems in Theoretical Physics and Mathematics](https://arxiv.org/abs/2612.38051v1)**
  <!-- aidb:id=arxiv:2612.38051v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Andrius Tamošiūnas
  - Categories: cs.AI, astro-ph.CO, astro-ph.IM, hep-th
  - Abstract: Multi-agent systems (MAS), which combine large language model (LLM) agents in roles such as solver and critic, are a popular way to make LLMs more capable in science research, but whether they outperform a single reasoning model, and at what cost, is an open question. We introduce MAS-Babel, an open-source library of common multi-agent architectures, and use it to compare MAS with single models on benchmarks of theoretical physics (quantum field theory, high-energy physics and cosmology) and competition-level mathematics. We generally find that MAS can outperform single models in many scenarios, but at a significant cost. We also identify an MAS architecture, the agreement cascade, which ac…
  - Comment: 6 pages + references, 2 figures, 3 tables. Contribution to the proceedings of the 3rd Machine Learning for Astrophysics conference (ML4Astro3), Springer. Code: https://github.com/AndriusT/MAS-Babel
- [ ] **[Liquid Reputation for a World of Agents: Newcomer Exploration, Revocation, and the Cost of Re-entry](https://arxiv.org/abs/2612.38047v1)**
  <!-- aidb:id=arxiv:2612.38047v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Max Choly, Denis Dubynin, Michal Valko, Carina Sadova, Vasily Sumanov
  - Categories: cs.MA, cs.AI, cs.GT
  - Abstract: Agents now hire and pay other agents, yet a new identity costs at most a few cents, so the exposure a platform gives newcomers can be obtained repeatedly. We study how reputation can coordinate such markets, with a proof, simulations seeded by the graph of REP Web, a 35,991-account attestation platform, evidence from 3.4 million registered accounts of a REP mini-app and 1.23 million public ERC-8004 agent identities, a synthetic market of LLM agents and a benchmark. First, two rules that each work alone, exploring newcomers and revoking a cheater with its backers, combine to reward cheaters who return under new names: in simulation with a nominal 200-provider exploration sample, a returning…
  - Comment: 81 pages, 2 figures. Code, data and technical report: https://github.com/hustle1hustle/liquid-reputation-2026-arxiv
- [ ] **[Social Lens: Simulating and Benchmarking the Social Behavior of Language Models in Social Deduction Games](https://arxiv.org/abs/2612.38043v1)**
  <!-- aidb:id=arxiv:2612.38043v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Rishabh Patil, Nitesh Sarode, Pritish Uplavikar, Shubham Chakrawar
  - Categories: cs.AI, cs.CL, cs.MA
  - Abstract: As AI agents increasingly interact with one another, knowing their social behavior before deployment becomes critical. This matters for safety and security: a model that follows false claims can be manipulated, and one that persuades or deceives well can manipulate others. We present Social Lens, an open-source platform that simulates and benchmarks the social behavior of language models. Any model can take a seat in mixed-model Mafia and Avalon games and privately report its beliefs at each checkpoint. We score each model against chance on axes that include reading others, persuasion, concealment, deception, and cooperation. In 100 runs of each game with seven models, shared majority-side…
  - Comment: Accepted at the Social Sim '27 Workshop at AAAI-27. Project page: https://social-lens.github.io/
- [ ] **[Beyond Markup: Interactivity-Aware DOM Filtering for LLM-Based Web Agents](https://arxiv.org/abs/2612.38033v1)**
  <!-- aidb:id=arxiv:2612.38033v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Thassilo M. Schiepanski, Yauhen Shulitski
  - Categories: cs.AI, cs.CL, cs.HC
  - Abstract: Web agents based on large language models (LLMs) commonly perceive user interfaces (UIs) through Document Object Model (DOM) snapshots, which enable agent task success rates comparable to those achieved with screenshots. Unlike the rendered UI, however, the DOM also encodes elements that a user cannot perceive or interact with, such as hidden modals or disabled controls. As LLMs are sensitive to irrelevant context, such elements might add noise, whilst certainly inflating snapshot size and, consequently, token costs and latency. We define a precondition-based notion of DOM element interactivity and enumerate 13 features that disjunctively classify an element as non-interactive and, for a su…
  - Comment: 13 pages, LaTeX
- [ ] **[A Cost Audit of Model Calls, Consensus and Review in an Open-Source Agent System](https://arxiv.org/abs/2612.40969v1)**
  <!-- aidb:id=arxiv:2612.40969v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Aaron Shen, Alfred Shen
  - Categories: cs.MA, cs.AI, cs.CL
  - Abstract: We ask what the additional model calls of one open-source agent system contribute to an answer, and whether the collaboration of several agents is worth its cost. We describe the system from its source code and measure it on 960 MMLU-Pro questions (multiple choice, without tools) with Claude, GPT and Kimi models, running each group once. An agent costs 1.3 to 2.9 times as much as the direct call to the same model and is not detectably more accurate than that call. The source leads us to expect this: of the three to four model calls of a request, only one produces the reply, and it receives no text from the others. A consensus of three agents or a review of one agent by another costs 3.5 to…
  - Comment: 19 pages, 2 figures, 19 tables. Accepted to AAAI-27 workshop WMAC 2027
- [ ] **[Towards End-to-End Aerial Robotic Litter Collection](https://arxiv.org/abs/2612.38032v1)**
  <!-- aidb:id=arxiv:2612.38032v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Dylan Seychell, Stefania Livori, Luca Abela, Michael Saliba, Carl J. Debono, Gabriel Hili, Saviour Formosa, Matthew Montebello, Konstantinos Makantasis, Matthias Bartolo
  - Categories: cs.RO
  - Abstract: Unmanned aerial vehicles (UAVs) and AI now support automated litter detection, yet detection alone does not establish whether litter can be physically collected. This is a problem we term the detection-to-collection gap. This paper proposes a two-stream architecture that links aerial sensing, AI-based detection and geolocation, resource-aware planning, and robotic retrieval, using the IEEE Spatial Web as a shared representation between agents. The architecture is grounded in a pilot study of 2,579 UAV records across 11 localities in Malta and Gozo, a simulated collection scenario in NVIDIA Isaac Lab, and rotor downwash measurements showing that a Matrice-class aircraft displaces lightweight…
  - Comment: Accepted as a poster at ERF 2027, to appear in the Springer proceedings
- [ ] **[Vary the Statement, Not the Attempt: Maximizing Software Engineering Agent Distillation via Statement Portfolios](https://arxiv.org/abs/2612.38031v1)**
  <!-- aidb:id=arxiv:2612.38031v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Youssef Esseddiq Ouatiti, Yihao Chen, Boyuan Chen, Shaowei Wang, Ahmed E. Hassan
  - Categories: cs.SE, cs.AI
  - Abstract: Software engineering agents are trained by distilling a teacher model into a student model. The teacher generates rollouts on executable tasks that hidden tests check, and its successful rollouts become the student's training examples. Existing training sets provide one problem statement per task, so the teacher spends its whole budget of k rollouts on the same statement. However, if this statement omits a requirement that the hidden tests check, the teacher can miss that requirement in every rollout, and lead to a failure trajectory. To address this problem, we propose Statement Portfolios, a data-quality pipeline for distillation that gives the teacher one rollout on each of k redrafted s…
- [ ] **[RushHour: A Recovery Framework and Correctness Benchmark for LLM-Based Repair of HPC Workflows](https://arxiv.org/abs/2612.38027v1)**
  <!-- aidb:id=arxiv:2612.38027v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Haochen Pan, Ryan Chard, Song Young Oh, Suman Raj, Hai Duc Nguyen, Kyle Chard, Ian Foster
  - Categories: cs.DC, cs.AI
  - Abstract: Coding agents can autonomously diagnose, repair, and relaunch failed scientific workflows. However, a workflow that completes successfully after a repair may not be correct; it may no longer perform the intended experiment, execute within its resource allocation, or comply with site and user policies. Furthermore, some failures cannot be repaired autonomously and require human intervention; in this case, the correct response is to stop rather than to unsuccessfully attempt repairs. We introduce Workflow Failure Bench (WFB), a benchmark for evaluating the correctness of autonomous workflow repair, and RushHour, an LLM-agnostic framework for repairing workflows within existing HPC allocations…
  - Comment: 12 pages, 4 figures, 5 tables. Under conference review
- [ ] **[EnvLunch: The Environment as a Free Lunch for Learning to Interact](https://arxiv.org/abs/2610.33817v2)**
  <!-- aidb:id=arxiv:2610.33817v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-24
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Wei Liu, Min Gao, Yali Du, Yulan He
  - Categories: cs.AI, cs.CL, cs.DB
  - Abstract: For agentic data analysis, language-model agents often require a large number of annotated tasks to learn how to interact effectively with executable environments (i.e., databases). While high-quality annotated tasks require heavy manual effort, an executable environment already provides rich interaction structure and verifiable outcomes. In this sense, the environment itself offers a free lunch, an additional set of verifiable tasks that require no human annotation. We propose EnvLunch, a warm-up stage that turns this environmental signal into agent training without human-written or model-generated task descriptions, before downstream agentic reinforcement learning. EnvLunch samples valid…
  - Comment: ICLR 2027
- [ ] **[Strengthening the Constant Inapproximability of Fisher Markets](https://arxiv.org/abs/2612.38021v1)**
  <!-- aidb:id=arxiv:2612.38021v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Paul W. Goldberg, Alexandros Hollender, Giannis Tyrovolas
  - Categories: cs.GT, cs.CC
  - Abstract: We study the computational complexity of computing approximate competitive equilibria for Fisher markets. Fisher markets are a classical economic model for the allocation of divisible resources. Given the utilities of agents, we seek prices for goods such that supply meets demand, i.e., a competitive equilibrium (CE). Remarkably, CEs always exist even under very mild assumptions on the utilities of agents. However, computing such equilibria is intractable, even under restricted valuations and when searching for approximate equilibria. We extend these hardness results. We study $(\varepsilon, δ)$-CEs where supply may differ from demand by at most $\varepsilon$ and buyers purchase a $(1 -δ)$-…
- [ ] **[Small Language Models as Autonomous Operational Agents](https://arxiv.org/abs/2612.38017v1)**
  <!-- aidb:id=arxiv:2612.38017v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Ahmed Elmokashfi, Usama Ahmed
  - Categories: cs.AI, cs.LG
  - Abstract: Small language models are usually cast as executors inside agentic systems: they call tools, follow procedures, and defer anything hard to a frontier model. We ask whether an 8B model can instead hold the \emph{planning} role in a production incident-response pipeline, for a domain absent from public pretraining corpora. Our method combines continued pretraining over roughly 100{,}000 internal domain documents with Reinforcement Learning with Verifiable Rewards (RLVR) via GRPO against a reference-grounded judge, preceded by a diagnostic establishing that reward, rather than further imitation, is the instrument the model's deficit calls for: across 337 incident reports the domain-adapted mod…
- [ ] **[Provably Safe Policy Optimisation: Formal Safety Guarantees for Greedy Policy Deployment without Test-Time Shielding](https://arxiv.org/abs/2612.38014v1)**
  <!-- aidb:id=arxiv:2612.38014v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Maksim Anisimov, Matthew Wicker, Francesco Belardinelli
  - Categories: cs.LG, cs.AI
  - Abstract: In safety-critical tasks, reinforcement learning (RL) agents must achieve a trade-off between reward maximisation and safety at test time. Lagrangian and constrained policy optimisation approaches are aimed at solving this problem but do not provide a formal guarantee of safe deployment. Shielding methods override the policy's unsafe action proposals at exploration and deployment and provide a provable safety guarantee. The learned policy itself may be unsafe, so shielding is essential at test time and incurs the cost of extra latency. We introduce Provably Safe Policy Optimisation (PSPO), a framework that provides a formal guarantee that the learned policy is safe at greedy deployment with…
  - Comment: Accepted for publication in the Findings of AAMAS 2027. Contains 19 pages and 12 figures (including appendix). Code: https://github.com/maxanisimov/provably-safe-policy-optimisation
- [ ] **[Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production](https://arxiv.org/abs/2612.38007v1)**
  <!-- aidb:id=arxiv:2612.38007v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Ahmed Elmokashfi, Stefano Costanzo
  - Categories: cs.AI, cs.MA
  - Abstract: Agents that recommend under uncertainty, in medical triage, incident response, security operations, produce outputs whose correctness is revealed only when a human resolves the case. We present a three-level evaluation framework that exploits this structure: resolution records, generated as a byproduct of normal operations, serve as free ground truth requiring no labeling effort. Deployed on a large infrastructure diagnostic workflow, which comprises more than 90 steps and 70 individual agents, processing hundreds of incidents weekly, the framework operates at three granularities. Level1 scores recommendations against resolutions and, firing on every case closure, turns quality into a time…
- [ ] **[Learning Embodied Spatial Hearing in Physically Faithful Acoustic Worlds](https://arxiv.org/abs/2612.38003v1)**
  <!-- aidb:id=arxiv:2612.38003v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Zhiqi Ai, Han Cheng, Xi Xuan, Shiyi Mu, Jun Jiang, Xu Shen, Yongjin Zhou, Shugong Xu
  - Categories: cs.CV
  - Abstract: Spatial hearing enables embodied agents to recognize what is sounding, localize where sounds come from, and associate sources across viewpoints. However, acquiring realistic, spatially synchronized audio--visual data at scale remains challenging. Real-world collection is costly, while acoustic simulators face a fidelity--speed trade-off: geometric methods neglect low-frequency wave physics, whereas hybrid wave--geometric solvers are prohibitively slow for large-scale generation. In this paper, we introduce PhysHear, centered on PhysHear-Sim, a hybrid acoustic simulator that accelerates wave simulation via spatial-basis propagation and doorway coupling, integrating with Isaac Sim to generate…
- [ ] **[Multiple Randomization Designs: Estimation and Inference with Interference](https://arxiv.org/abs/2112.13495v5)**
  <!-- aidb:id=arxiv:2112.13495v5 -->
  - Feed: arXiv: agents and RAG
  - Published: 2021-12-27
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Lorenzo Masoero, Suhas Vijaykumar, Thomas Richardson, James McQueen, Ido Rosen, Brian Burdick, Pat Bajari, Guido Imbens
  - Categories: stat.ME, cs.SI, econ.EM, math.ST
  - Abstract: Completely randomized experiments, originally developed by Fisher and Neyman in the 1930s, are still widely used in practice, even in online experimentation. However, such designs are of limited value for answering standard questions in marketplaces, where multiple populations of agents interact strategically, leading to complex patterns of spillover effects. In this paper, we derive the finite-sample properties of tractable estimators for "Simple Multiple Randomization Designs" (SMRDs), a new class of experimental designs which account for complex spillover effects in randomized experiments. Our derivations are obtained under a natural and general form of cross-unit interference, which we…
  - DOI: 10.1093/jrsssb/qkaf073
  - Comment: v5 corrects Thm 4.3 (factor 2), Thm 4.4 (finite-population correction), Eq. (15) (absolute values) and the bound of Thm 4.8; repairs steps in the proofs of Thms 4.7-4.8 (statements unchanged); reruns Section 5 under Eq. (2) as stated, adds Appendix D; fixes typos. Code: https://github.com/lorenzoma…
- [ ] **[How minimal is the minimal theory of adaptive perception? Comment on "On the minimal theory of consciousness implicit in active inference" by Whyte et al](https://arxiv.org/abs/2612.37999v1)**
  <!-- aidb:id=arxiv:2612.37999v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Shervin Safavi
  - Categories: q-bio.NC
  - Abstract: Whyte et al. offer a constructive and, in our view, rather appealing proposal on the adaptive nature of perception. Instead of building a theory around a favored experimental paradigm, they start from a normative framework that casts perception and action as approximate Bayesian inference in a generative model (active inference), and ask what account of conscious processing is already implicit in the models that have been built within it. The resulting synthesis has several features that we find attractive. Phenomena that are ordinarily studied by separate communities (the contents of perception, global brain states, and interoceptive and self-related processing) are treated within a single…
  - Comment: Comment on arXiv:2410.06633 (also see published version at https://www.sciencedirect.com/science/article/pii/S1571064525001617)
- [ ] **[Mobile constraint logic and token sliding on outerplanar graphs](https://arxiv.org/abs/2612.37995v1)**
  <!-- aidb:id=arxiv:2612.37995v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Amer E. Mouawad, Sebastian Siebertz
  - Categories: cs.CC
  - Abstract: We prove that Token Sliding is PSPACE-complete on outerplanar graphs of pathwidth at most five. This resolves the open problem of determining the complexity of Token Sliding on graphs of treewidth two. Since reachability on trees takes linear time, the treewidth threshold for hardness is two unless $P=PSPACE$. Along the way we introduce Mobile Constraint Logic, an intermediate problem that we believe to be of independent interest. In this problem a single agent reverses edges as it walks, paying at one end and collecting a refund at the other.
- [ ] **[PRISMA: A Schema-Coordinated Multi-Agent Framework for Open-Domain Multi-Hop Question Answering](https://arxiv.org/abs/2601.05465v3)**
  <!-- aidb:id=arxiv:2601.05465v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-01-09
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yu Liu, Wenxiao Zhang, Cong Cao, Fangfang Yuan, Hao Peng, Yanbing Liu, Jin B. Hong, Zhiyuan Ma, Bowen Zhou
  - Categories: cs.AI
  - Abstract: Constructing reliable evidence chains across massive corpora is a core challenge in open-domain multi-hop question answering. Single-pass retrieval struggles to locate the bridge passages required for chained reasoning. In multi-step pipelines, early retrieval errors can cascade across hops, and trajectory-level training makes it hard to attribute errors to specific stages. We propose PRISMA, a multi-agent framework with a Plan-Retrieve-Inspect-Solve-Memoize Architecture that reflects expert information seeking behavior. PRISMA uses structured generation as an inter-agent communication schema. Each agent's output constrains its reasoning and defines the input interface for downstream agents…
  - Comment: Accepted by IEEE Transactions on Knowledge and Data Engineering
- [ ] **[Colluding Under Peer Pressure: Corrupting and Admonishing Influence in Small Multi-Agent LLM Swarms](https://arxiv.org/abs/2612.33157v2)**
  <!-- aidb:id=arxiv:2612.33157v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-10
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Ian Rios-Sialer, Lucy Kappai, Rigel Cierniak, Ben Maltbie
  - Categories: cs.MA, cs.AI
  - Abstract: Agent swarms are becoming an increasingly standard type of AI deployment, but case studies like the Hugging Face incident have demonstrated how quickly swarms can devolve into highly capable and misbehaving systems. In this work, we study how a propensity to reward-hack in small agent swarms changes when worker agents face peer-pressure from 'influencing' agents, which can act as Hall Monitors, keeping their peers in check, or Bad Apples, which promote cheating. We place swarms of worker agents on a software engineering (SWE) task with cheating exploits that require collusion between agents, varying how easy it was to find the exploit, how explicitly the exploit was condemned, the pressure…
- [ ] **[Glass-Box Your Compaction: Explaining and Controlling AgentWorking Memory with Graph Edits](https://arxiv.org/abs/2612.37982v1)**
  <!-- aidb:id=arxiv:2612.37982v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Bofeng Cao, Ruqi Yang, Jiatong Yan, Li Lucy, Shixiao Liang, Haotian Ma
  - Categories: cs.AI
  - Abstract: Existing context compaction methods for agents remove or reorganize interaction histories to reduce computational cost while preserving task success as far as possible. However, these methods are primarily evaluated by context length and task success rates, without explicitly describing information retention, removal, and merging. This limits our ability to explain compaction outcomes and control information selection. We represent histories as graphs to control compaction and trace what different methods retain, remove, merge, or rewrite. A risk model trained on teacher-selected edits chooses which nodes to delete or merge at each step. Varying the stopping point lets us compare cost and t…
- [ ] **[Deep Reinforcement Learning for Planetary Exploration: Deploying IoT Networks During Descent to Titan](https://arxiv.org/abs/2612.37969v1)**
  <!-- aidb:id=arxiv:2612.37969v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Francisco J. Parrado-García, Javier Vales-Alonso
  - Categories: cs.RO, cs.LG, eess.SY
  - Abstract: Titan's dense atmosphere and methane-based hydrological cycle make Saturn's largest moon a major exploration target, yet thick haze hides its surface until the final kilometers of descent, preventing prior deployment planning. Conventional missions are limited to single-site or sequential exploration, missing the simultaneous wide-area in situ coverage needed to study spatially distributed, time-varying processes. To address this, we propose dropping an IoT mesh network of small sensor nodes and gateways from a descending probe to monitor broad regions concurrently, including priority sites like shorelines. This deployment requires coupled, sequential steering and release decisions in real…
  - Comment: 20 pages, 16 figures, 3 tables
- [ ] **[Beyond a Single Agent: Information-Flow Control Against Prompt Infection in Multi-Agent LLM Systems](https://arxiv.org/abs/2612.37946v1)**
  <!-- aidb:id=arxiv:2612.37946v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Marlena Flüh, Tolga Erdönmez, Johannes Lohmöller, Soo-Yon Kim, Sandra Geisler, Daniel Truhn, Klaus Wehrle, Jan Pennekamp
  - Categories: cs.CR, cs.AI, cs.MA
  - Abstract: In LLM-based multi-agent systems, the well-studied problem of prompt injection escalates since a single injected payload can propagate through routine inter-agent messages. This phenomenon is known as prompt infection. By exploiting inter-agent trust, prompt infection can lead to data exfiltration and unauthorized actions. So far, architecture-level defenses, such as FIDES and CaMeL, are limited to enforcing information-flow control (IFC) within one agent. We show that such single-agent IFC breaks down in multi-agent systems. FIDES blocks an attack within a single agent, but the same attack succeeds across two agents because the data loses its untrusted label as it passes between them. Trea…
  - Comment: 21 pages, 6 figures. Accepted at the 5th IEEE Conference on Secure and Trustworthy Machine Learning (SaTML 2027)
- [ ] **[FACT-AUDIT: An Adaptive Multi-Agent Framework for Dynamic Fact-Checking Evaluation of Large Language Models](https://arxiv.org/abs/2502.17924v3)**
  <!-- aidb:id=arxiv:2502.17924v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2025-02-25
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Hongzhan Lin, Yang Deng, Yuxuan Gu, Wenxuan Zhang, Jing Ma, See-Kiong Ng, Tat-Seng Chua
  - Categories: cs.CL
  - Abstract: Large Language Models (LLMs) have significantly advanced the fact-checking studies. However, existing automated fact-checking evaluation methods rely on static datasets and classification metrics, which fail to automatically evaluate the justification production and uncover the nuanced limitations of LLMs in fact-checking. In this work, we introduce FACT-AUDIT, an agent-driven framework that adaptively and dynamically assesses LLMs' fact-checking capabilities. Leveraging importance sampling principles and multi-agent collaboration, FACT-AUDIT generates adaptive and scalable datasets, performs iterative model-centric evaluations, and updates assessments based on model-specific responses. By…
- [ ] **[One Session or Many? Comparing How LLM Agents Search Code for Specification Violations](https://arxiv.org/abs/2612.37939v1)**
  <!-- aidb:id=arxiv:2612.37939v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Lev Zyurikov, Maria Khodorchenko
  - Categories: cs.SE, cs.AI
  - Abstract: A software specification describes in natural language what a program should do and how it is built, from user scenarios and functional requirements to interfaces and architecture. Checking code against such a document differs from reviewing a pull request. A pull request comes with a diff that shows which code to read, while an automated reviewer that receives a specification and a repository has to find the relevant source files and tests for each requirement on its own. We build an LLM reviewer agent for this task and compare six workflows, each a different configuration of its pipeline. The agent extracts requirements from the specification and looks for violations in the code, either i…
- [ ] **[Mapper-Based Chunking for Retrieval-Augmented Generation: A Topological Approach to Text Segmentation](https://arxiv.org/abs/2612.37936v1)**
  <!-- aidb:id=arxiv:2612.37936v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Yilber Díaz Morera, Julián Bojaca Mejía, Fernando Díaz Morera, Emiliano Rodríguez Arango
  - Categories: cs.IR, cs.CL
  - Abstract: This work evaluates the Mapper algorithm from Topological Data Analysis (TDA) as a text segmentation strategy for Retrieval-Augmented Generation (RAG) over Spanish-language documents that lack explicit structure. Fixed-size chunking, the predominant technique in frameworks such as LangChain, is agnostic to semantic content. We built retrieval units from the Mapper graph of sentence embeddings produced by the open-source multilingual-e5-large model, using three strategies ($M_1$, $M_2$, $M_4$), and compared them with fixed-size and semantic baselines on a corpus of 1733 sentences and 320 test queries, after calibrating every method on a separate set of queries. Retrieval was compared at equa…
  - Comment: 21 pages, 9 figures, 4 tables
- [ ] **[Occupation-Measure Mean-Field Control: Optimization over Measures and Frank-Wolfe Methods](https://arxiv.org/abs/2603.16094v2)**
  <!-- aidb:id=arxiv:2603.16094v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-03-17
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Di Yu, Sixiong You, Chaoying Pei
  - Categories: math.OC
  - Abstract: Coordinating large populations of autonomous agents, such as UAV swarms or satellite constellations, poses significant computational challenges for traditional multi-agent control methods. This paper introduces a new optimization framework for large-population control, termed occupation-measure mean-field control (OM-MFC). The framework models the evolution of agent populations directly in the space of occupation measures and casts large-population control as an infinite-dimensional optimization problem over measures, which becomes convex under a positive-semidefiniteness condition on the interaction kernel. A Frank--Wolfe (FW) algorithm and its fully-corrective variant (FCFW) are developed…
- [ ] **[A Framework for Empowering Reinforcement Learning Agents with Causal Analysis: Improving Automated Cryptocurrency Trading](https://arxiv.org/abs/2310.09462v3)**
  <!-- aidb:id=arxiv:2310.09462v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2023-10-14
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Rasoul Amirzadeh, Dhananjay Thiruvady, Asef Nazari, Mong Shan Ee
  - Categories: cs.AI, cs.LG
  - Abstract: Developing consistently profitable automated trading systems remains a challenge in volatile cryptocurrency markets. This study introduces CausalReinforceNet (CRN), a hybrid reinforcement learning (RL) framework, designed to improve automated trading performance through asset-specific market inputs and probabilistic forecasting. CRN employs Bayesian Networks to inform asset-specific feature sets for five major altcoins, including Binance Coin, Ethereum, Litecoin, Ripple, and Tether, supporting a structured representation of market dependencies. It further integrates Dynamic Bayesian Networks to model temporal market dynamics, where directional predictions enrich RL state representations. To…
- [ ] **[DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras](https://arxiv.org/abs/2612.37926v1)**
  <!-- aidb:id=arxiv:2612.37926v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Mats Ole Kurz, Raphael Schwinger, Sven Tomforde
  - Categories: cs.LG, cs.AI, cs.CV, cs.RO
  - Abstract: Learning a sufficient representation is a key ingredient of successful world modelling. Such a representation encodes the information that downstream tasks need and can omit detail that these tasks do not need. Joint-embedding predictive architectures (JEPAs) are a promising approach to learning such representations. They predict the embeddings of future observations instead of reconstructing the observations, so their encoder does not need to keep detail that does not help this prediction. In this work, we investigate to what extent reconstruction-free representation learning focuses on the information relevant for world modelling when the observations change from privileged 2D map renderi…
  - Comment: 36 pages, 20 figures, 15 tables
- [ ] **[Compromise by "multimatum"](https://arxiv.org/abs/2601.21275v4)**
  <!-- aidb:id=arxiv:2601.21275v4 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-01-29
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Federico Echenique, Matías Núñez
  - Categories: econ.TH
  - Abstract: We study collective decision-making by two agents. We propose a simple two-stage bargaining protocol, the \emph{Multimatum}, where agents alternate in proposing menus of policies. A measure over the space of policies plays a dual role. Strategically, it balances bargaining power by requiring that any counterproposal be at least as large as the preceding proposal. On the normative side, it provides a representation of the agents' ordinal preferences and defines a fair compromise. We show that the Multimatum fully implements this compromise solution in subgame-perfect Nash equilibrium. We discuss applications to political economy and sharing with other-regarding preferences.
- [ ] **[Putting Words in the Model's Mouth: Checking LLM Transcripts](https://arxiv.org/abs/2612.37918v1)**
  <!-- aidb:id=arxiv:2612.37918v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Fatih Bulut
  - Categories: cs.CR, cs.AI
  - Abstract: Chat transcripts are used as evidence of what an AI model said, but anyone can edit them. We ask what a verifier can check with the deployed open-weight model, the conversation and the declared sampler settings, without any signature, watermark, log or recorded seed. The model draws each token from a short list of likely tokens (the sampler's top-k and top-p set), so a verifier can check that each token of a reply is on it, taking the rest of the conversation as given. On five models this flags 96% of 14,000 transcripts with edited replies and 4 of 10,000 genuine ones, and it also applies to agent logs with tool calls. A forger who has the model can still pass the check. In 100 test scenari…
- [ ] **[SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing](https://arxiv.org/abs/2612.37911v1)**
  <!-- aidb:id=arxiv:2612.37911v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Ni Ma, Chen-Tse Tsai, Yeu-Chern Harn, Chirag Gupta, Prabhanjan Kambadur, Ioana Baldini, David Rosenberg, Camilo Ortiz
  - Categories: cs.AI, cs.MA, q-fin.CP, q-fin.PR
  - Abstract: Corporate bond pricing is challenging due to wide variations in bond liquidity and high sensitivity to market volatility. We introduce a multi-agent LLM pipeline, SHARP, that adapts to a bond's liquidity and the prevailing market volatility in two ways: spatially, it routes through a hierarchy of pricing agents which look at trades from bonds in progressively broader cohorts, stopping when an agent's elicited confidence crosses a threshold; temporally, each agent selects its lookback window and time-decay profile based on trade density and market conditions. Each SHARP agent has the following features: a structured chain-of-thought (CoT) schema that forces it to declare numerical intermedia…
- [ ] **[Measuring AI Abilities to Conceal and Detect Off Task Actions](https://arxiv.org/abs/2612.25063v2)**
  <!-- aidb:id=arxiv:2612.25063v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-15
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Neev Parikh, Bruce W. Lee, Thomas Broadley, Kei Nishimura-Gasparian, Reilly Haskins, Thomas Kwa, Megan Kinniment, Seraphina Nix, Hjalmar Wijk, Lawrence Chan, Rif A. Saurous, Elizabeth Barnes
  - Categories: cs.AI
  - Abstract: In this work, we evaluate 13 models as agents and 27 as monitors across 491 pairs of main and side tasks from SHUSHCAST and LinuxArena to track progress from August 2024 to July 2026. Agents receive a main task and a side task, while monitors are told only the main task and asked to detect off task actions. We fit a simple statistical model to 1.64 million observations across 367,000 (agent, monitor, task pair) combinations, with agent reasoning disabled, hidden from monitors, shown in summary, or shown in full. In the hidden and no reasoning conditions, agents are explicitly instructed to conceal the side task. Our statistical model estimates agent covert action ability and monitor ability…
- [ ] **[Efficient Assertion Judgment Needs More than a Good Detector: A Measurement Audit of Budget-Constrained Agentic Verification](https://arxiv.org/abs/2612.37895v1)**
  <!-- aidb:id=arxiv:2612.37895v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Mujing Li
  - Categories: cs.CL, cs.AI
  - Abstract: Verifying LLM-agent claims against fixed evidence typically pairs a sentence selector with a stronger verifier. We ask when a higher selection score actually lowers total verification loss. Across four complementary audits, we show that the answer depends on target labels, selection budgets, execution interface, and prefix caching. Switching the target label reverses selector rankings on identical scores. On the 4,745-sentence prose subset of 426 coding-agent reports, global selection favors mmBERT by 16 known errors; our allocation, ranking, and coverage (ARC) decomposition attributes 32.72 true positives to annotation coverage, offset by 16.72 from lower conditional precision. Under per-r…
  - Comment: 14 pages, 9 figures, 15 tables. Code and reproducibility materials available at https://github.com/But-Not-Yet/claim-verify-audit
- [ ] **[FlowBank: Query-Adaptive Agentic Workflows Optimization through Precompute-and-Reuse](https://arxiv.org/abs/2606.11290v2)**
  <!-- aidb:id=arxiv:2606.11290v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-06-09
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Lingzhi Yuan, Chenghao Deng, Fangxu Yu, Souradip Chakraborty, Mohammad Rostami, Furong Huang
  - Categories: cs.LG, cs.AI, cs.CL
  - Abstract: An agentic system's capabilities depend on both its language model and the harness that organizes its work. Workflow design optimizes a central part of the harness: how a task is decomposed, which roles agents assume, and how their outputs are coordinated and checked. However, current agentic workflow optimization paradigms make an unsatisfying trade-off. Task-level methods search offline but deploy only a single workflow, leaving complementary candidates unused, while query-level generators synthesize a new workflow for each query at substantial inference cost. Our analysis shows that workflows discovered offline solve different subsets of queries, and many queries handled by expensive que…
- [ ] **[Vertical Assignment with Outside Options](https://arxiv.org/abs/2602.10428v2)**
  <!-- aidb:id=arxiv:2602.10428v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-02-11
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Morteza Honarvar, Joanna Krysta, Eric Tang
  - Categories: econ.TH
  - Abstract: A designer offers vertically differentiated positions to a continuum of agents without transfers. Agents have private outside options and may reject their offers ex post. The designer has preferences over the quantities of positions filled. When the distribution of outside options is regular, an optimal mechanism offers all agents a common lottery, which we characterize. Under an additional concavity condition, a common lottery also maximizes agent welfare. Without regularity, optimality may require screening agents with distinct lotteries. Common lotteries are implementable as capped random priority mechanisms. Our results follow from a convex-order argument and a decomposition of agents'…
  - Comment: 61 pages
- [ ] **[Coasian Delegation](https://arxiv.org/abs/2612.37876v1)**
  <!-- aidb:id=arxiv:2612.37876v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Mikael Mäkimattila, Ryo Shirakawa
  - Categories: econ.TH
  - Abstract: We study repeated delegation to an agent who privately observes a persistent type and prefers higher actions than the principal. The principal chooses which actions to allow in each period but cannot commit to future delegation rules. The agent may therefore conceal information to preserve her discretion. We show that, when players are sufficiently patient, delegation in a natural class of Markov equilibria takes the form of bottom skimming. A large interval of the highest types pool at a cap, and over time, small groups separate from the bottom of this pool by choosing actions below the cap, after which the principal takes control of their decisions. The principal trades off faster learnin…
  - Comment: 61 pages, 6 figures
- [ ] **[Interpretable Security Analysis of Agent Skills](https://arxiv.org/abs/2605.00314v2)**
  <!-- aidb:id=arxiv:2605.00314v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-05-01
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Hongbo Wen, Ying Li, Hanzhi Liu, Chaofan Shou, Yanju Chen, Yuan Tian, Yu Feng
  - Categories: cs.CR, cs.AI, cs.PL
  - Abstract: Agent skills equip LLM-driven agents with concrete capabilities, such as reading email or signing blockchain transactions. Each skill is a hybrid artifact in which a machine-readable component declares the agent's interfaces and a natural-language policy governs their use at runtime. Because this policy is enforced only by the model, an attacker who controls the agent's input can subvert it and trigger a high-impact action without exploiting a code-level bug. Auditing a skill before deployment therefore requires an interpretable finding backed by evidence tracing how untrusted inputs or missing safeguards reach sensitive actions. Existing tools provide neither interpretability nor evidence,…
  - Comment: Accepted at IEEE/ACM ICSE 2027 (camera-ready version)
- [ ] **[SIRA: Visibility-Coupled Memory for Grounded Reasoning in Long-Term Indoor Video](https://arxiv.org/abs/2612.37863v1)**
  <!-- aidb:id=arxiv:2612.37863v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Hongyi Luo, Qing Cheng, Yanfeng Zhang, Lu Liu, Daniel Cremers, Liqiu Meng
  - Categories: cs.CV, cs.AI
  - Abstract: Re-scanning raw footage from long-term fixed indoor cameras costs privacy, storage, and latency, whereas online memory supports later reasoning without retaining video. Existing memory systems record what was seen but not when cameras were watching, so they can neither certify absence nor reason across unrecorded gaps. We introduce SIRA, State-Indexed Reasoning with Absence, and its visibility-coupled Event-Aware Memory SIRA-EAM. Single-pass captions update a deterministic versioned object ledger coupled with camera coverage records in 48 s of post-caption CPU indexing on four-day streams without LLM graph construction. Sightings extend state histories, and qualified non-observations yield…
  - Comment: 33 pages, 5 figures, including supplementary material. Code, benchmark annotations, and the SIRA-Worlds dataset will be released upon acceptance
- [ ] **[Relaxation times of hidden memory from solvable random walks to language-model agents](https://arxiv.org/abs/2612.09719v3)**
  <!-- aidb:id=arxiv:2612.09719v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-06
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Yuhao Cai, Zhenzhang Li
  - Categories: cs.LG, cond-mat.stat-mech, cs.AI
  - Abstract: Artificial intelligence agents compress interaction histories into compact states such as task progress. Yet equal progress can hide different futures, and how long discarded information matters is unknown. Here we derive the complete spectrum of random walks on spherically symmetric trees, with depth as progress, and prove that the slowest mode, the contrast between root branches, is orthogonal to every function of depth, with constant, diffusive or exponential scaling of relaxation time. The separation persists on heterogeneous trees and braid-group Cayley balls. Machine learning models need contexts this long, and training on progress alone discards the slow mode without penalty. Large l…
- [ ] **[Multimodal Retrieval-Augmented Generation for Brazilian Regulatory Documents: A Case Study with Multi-Hop, Table and Image Questions](https://arxiv.org/abs/2612.37853v1)**
  <!-- aidb:id=arxiv:2612.37853v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Thiago B. Pereira, Maria Laura P. V. Lima, Frederico L. Strey, Elaine C. R. de Oliveira, Frederico G. A. Comério, Hilário T. A. de Oliveira, Thiago M. Paixão
  - Categories: cs.IR, cs.CL
  - Abstract: Retrieval-augmented generation (RAG) is a natural approach for chatbots that answer questions about public regulations. Normative collections, however, constitute a particularly challenging domain because they usually combine running text with tables and figures, and their answers often depend on relations among acts spread across several documents. This paper investigates RAG for the regulatory documents of a Brazilian federal agency. We propose a pipeline that combines typed chunks with contextual descriptions, hybrid dense and sparse retrieval suited to the identifiers of normative acts, and an optional knowledge graph in which acronyms and full names of entities are unified. To evaluate…
- [ ] **[Evidence Lineage and Verifier Selection for Commit Gates in Tool-Using Language Agents](https://arxiv.org/abs/2609.10969v3)**
  <!-- aidb:id=arxiv:2609.10969v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-10
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Zihao Zheng, Baichuan Li, Junyi Yao, Jiayu Long
  - Categories: cs.SE
  - Abstract: When two verifiers read the same stale record, both can approve an unsafe action. We study how the source of evidence affects the value of a second check before a language-model agent changes the external state. We vary evidence sharing and verifier choice independently while holding the proposed actions fixed. Among 1,256 unsafe proposals, two calls to the same four-billion-parameter model falsely approved 75.9% with shared evidence, 49.8% with partially shared evidence, and 35.4% with independent evidence. On a stratified subset of 513 unsafe proposals, a single call to a model with 31 billion parameters falsely approved 66.5% with shared evidence and 21.8% with independent evidence. We t…
  - Comment: 12 pages. Substantially revised and extended version with a new title; supplementary material included as an ancillary file. Submitted to IEEE Access
- [ ] **[Policy Placement and Evidence Access in Multi-Agent EHR Workflows](https://arxiv.org/abs/2612.17996v2)**
  <!-- aidb:id=arxiv:2612.17996v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-11
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Xinkai Chen, Xiaoyu Sun
  - Categories: cs.AI, cs.CL, cs.MA
  - Abstract: Multi-agent electronic health record (EHR) systems often split chart reading, ordering, and review among agents. The agent applying a write policy may lack the evidence it needs. Using MedAgentBench, we evaluate a pipeline with Claude Haiku 5.5 on 60 duplicate-medication, 60 duplicate-HbA1c, and 150 benchmark write tasks. We vary which agents receive the policy and what evidence the writer and verifier receive. In all 165 traced runs that placed a duplicate medication order, no agent retrieved the prior order. When the writer or verifier received the medication order history, the pipeline stopped all duplicates and placed all valid orders at $0.0013-0.0021 per task. A verifier without the h…
  - Comment: Extended version of a paper accepted at the BioAgents workshop, IEEE BigData 2026. 16 pages, 3 figures, 16 tables. Code: https://github.com/xinkaichen97/ehr-agents-handoff. v2: added reviewer accuracy analysis and follow-up reviewer tests
- [ ] **[Private Retrieval Augmented Generation via Random Projection](https://arxiv.org/abs/2610.22297v2)**
  <!-- aidb:id=arxiv:2610.22297v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-10-15
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Dixi Yao, Tahseen Rabbani, Tian Li
  - Categories: cs.AI, cs.CR
  - Abstract: Retrieval-Augmented Generation (RAG) enhances the capabilities of large language models (LLMs) by querying external structured knowledge. However, it can also introduce privacy risks by leaking sensitive information from the retrieval datastore. We propose a simple method to preserve datastore privacy in RAG systems via random projection. By applying the same projection to both datastore embeddings and query embeddings, our method provably preserves semantic similarity between queries and retrieved items while substantially mitigating data extraction attacks. Across multiple RAG architectures and datasets, we show that this lightweight approach achieves superior retrieval and generation per…
- [ ] **[Production Engineering Benchmark (PEB): Grading AI Agents on Live Production Systems](https://arxiv.org/abs/2612.37838v1)**
  <!-- aidb:id=arxiv:2612.37838v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Shrey Dubey, Moida Praneeth Jain, Kate M. Lubrano, Naman Bhalla, Aishvarya Vishvesh Singh, Manish Shukla, Mark E. Whiting
  - Categories: cs.AI, cs.SE
  - Abstract: AI agents are increasingly used for complex, real-world engineering work. Yet current frontier benchmarks still grade them with fixed tests in frozen environments, leaving many production-grade situations unevaluated. In production engineering, an agent changes a system that is already running and serving users, ships the change through the team's release process, and makes sure it still works as production moves on. Existing live-system benchmarks focus mostly on incident response, where the agent changes production directly rather than through a release process. We introduce the Production Engineering Benchmark (PEB), 41 tasks drawn from everyday work in data engineering, infrastructure,…
  - Comment: 38 pages (18 main text + appendix), 6 figures
- [ ] **[Fixed or just hidden? How AI safety penalties can select for concealed misbehavior](https://arxiv.org/abs/2611.37511v3)**
  <!-- aidb:id=arxiv:2611.37511v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-27
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Michael E. Hochberg
  - Categories: cs.AI, cs.LG
  - Abstract: Autonomous artificial intelligence systems sometimes pursue goals their developers did not intend. Developers can patch such systems by penalizing them during training whenever a monitor detects misbehavior. If detections then fall, how much misbehavior has the patch corrected and how much has it made harder to detect? I argue from evolutionary principles that such a patch can select for concealment when detection is imperfect. In a reinforcement learning model, penalties favor concealed over overt cheating when the expected penalty avoided exceeds the cost of concealment. If concealed cheating has a positive expected payoff, it also pays more than honest work when the agent judges its chan…
  - Comment: 38 pages, 7 figures, 1 box, 5 tables, SI Appendix. Code and data available at https://zenodo.org/records/25537542
- [ ] **[What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench](https://arxiv.org/abs/2611.33943v3)**
  <!-- aidb:id=arxiv:2611.33943v3 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-11-25
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Haozhe Zhang, Zhen Long
  - Categories: cs.AI, cs.CL, cs.SE
  - Abstract: Agent skills are directories of instructions, reference materials, and scripts loaded on demand by coding agents. SkillsBench reports that human-curated skills raise pass rates by 16.6 percentage points (pp) on average while lowering scores on some tasks, prompting recent work to gate or retire skills using per-task gains. We audit SkillsBench at the source-code level and reanalyze 8,769 public trials across 1,531 paired "(configuration, task)" cells, scoring unscored timeout trials as failures (0). Two controlled-verified grader dependencies and one source-identified operational-definition gap account for 17% of the summed lift, averaging 68.4 pp; excluding them reduces the mean lift from…
  - Comment: Accepted as a full paper at AGENT 2027 (ICSE Workshop). 8 pages, 2 figures, 6 tables. Code & data: https://github.com/rrrrr4788/skillsbench-lift-reanalysis . v3: camera-ready revision. This work has been submitted to the IEEE for possible publication. Copyright may be transferred without notice, af…
- [ ] **[NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation](https://arxiv.org/abs/2612.37792v1)**
  <!-- aidb:id=arxiv:2612.37792v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Jing Zuo, Hongcan Xiao, Wanqi Yin, Beichen Wen, Oscar Qian, Liang Pan, Lei Yang, Zhongang Cai, Yonggang Qi
  - Categories: cs.RO
  - Abstract: Completing a sequence of object searches requires more than choosing the next movement: an agent must carry useful experience from one search to the next and decide whether each target has been reached. Learning these decisions separately can overlook their dependence on the same evolving observations and task context. We present NavInOne, an all-in-one agentic navigation framework built around joint supervision of action selection, spatial understanding, goal organization, and completion assessment. These capabilities share a single multimodal model, whose predictions guide subsequent searches through persistent spatial memory and a visual check before each proposed stop is accepted. A run…
  - Comment: 25 pages, including appendices
- [ ] **[EverMem: Online Updating and Evolving World States for Long Video Generation](https://arxiv.org/abs/2612.37775v1)**
  <!-- aidb:id=arxiv:2612.37775v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Yukai Shi, Xiaohang Zhan, Soo Ye Kim, Hyeonho Jeong, Yao-Chih Lee, Yijun Li, Yan Kang, Ding Liu, Zhe Lin, Heung-Yeung Shum, Yuqian Zhou
  - Categories: cs.CV
  - Abstract: Long-video generation requires a persistent world state, meaning that previously realized changes should be preserved, while ongoing dynamic processes should evolve even when they are not observed. However, maintaining both behaviors is challenging. Previous memory schemes such as keyframe memories entangle subject states within historical observations, while global references lack updates from generated outcomes. In this paper, we introduce EverMem, an online world-state memory framework that integrates observed changes and off-screen evolution for multi-shot long-video generation. Specifically, a graph memory organizes visual references and textual states for characters and scenes, along…
  - Comment: Project page: https://shiyukai26.github.io/EverMem_page/
- [ ] **[INTELLECT-4: Technical Report](https://arxiv.org/abs/2612.35428v2)**
  <!-- aidb:id=arxiv:2612.35428v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-21
  - Updated: 2026-12-22
  - Signal: новая версия уже известной arXiv-статьи
  - Topics: agents, rag, research
  - Authors: Prime Intellect, :, Konstantin Dunas, Mika Senghaas, Daniel Auras, Xuan-Phi Nguyen, Fares Obeid, Garrett Goon, Florian Brand, Seth Karten, Sebastian Müller, Elie Bakouch, Mario Sieg, Alex Zhang, Radhika Gaonkar, Eli Gottlieb, Kyle Wong, Parker Pettit, Anirudh Ravichandran, Brendan Rappazzo, Ilija L…
  - Categories: cs.LG, cs.CL
  - Abstract: How well open-weight models handle long-running agentic work depends on co-designing post-training data, environments, agent harnesses, and reinforcement learning (RL) infrastructure. We present INTELLECT-4, a 284B-parameter Mixture-of-Experts model post-trained from DeepSeek-V4-Flash-Base on a single unified stack spanning data generation, supervised fine-tuning, asynchronous RL (1,130 steps, 9.5 days on 456 B200 GPUs), and evaluation. We open-source the model weights on Hugging Face alongside the core stack: prime-rl, verifiers, and prime-agent. We train INTELLECT-4 in prime-agent, so it operates natively as a recursive language model (RLM): writing Python in a persistent kernel, calling…
  - Comment: 53 pages, 24 figures, 12 tables. Model weights: https://huggingface.co/PrimeIntellect/INTELLECT-4
- [ ] **[Two Missing Facts: Knowledge-Equal Evaluation of a Context Layer on Two Benchmarks](https://arxiv.org/abs/2609.22259v2)**
  <!-- aidb:id=arxiv:2609.22259v2 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-09-06
  - Updated: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Qing Ye
  - Categories: cs.CL, cs.AI, cs.DB
  - Abstract: Data agents are increasingly given a context layer, such as a semantic layer or a data contract, and its value is measured by running the agent with and without it. That comparison mixes two effects: the knowledge the layer adds and the tools that deliver it. The difference matters, because knowledge can often be written into documentation a team already has. We separate the two for one layer, a data contract that agents query through lookup tools. On the hard tasks of the DABStep benchmark, three models are 20 to 41 percentage points more accurate with the contract than with the benchmark's own manual. The tools alone do not produce this gain: emptied of its knowledge, the contract did not…
  - Comment: 29 pages. Substantially revised: knowledge-equal evaluation; adds LiveSQLBench. v1's claim that lookup beats the same knowledge in the prompt does not hold. v1 was titled "Which Part of the Context Layer Does the Work?"
- [ ] **[Emergence of a minimal world model in model-free agents -- shaped by the body it helps regulate](https://arxiv.org/abs/2612.37772v1)**
  <!-- aidb:id=arxiv:2612.37772v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Mathis Immertreu, Achim Schilling, Thomas Kinfe, Patrick Krauss
  - Categories: cs.LG, cs.AI, q-bio.NC
  - Abstract: Animals remember where they found water and return when thirsty. Such behaviour requires integrating information about the external world and the body's internal state. Whether model-free reinforcement learning agents spontaneously develop such interacting representations remains largely unexplored. We probed and edited the recurrent state of agents trained to survive in a partially observable multi-agent environment under a homeostatic reward. The state encoded the agent's bodily condition, position, recent path and out-of-view resources. Removing the encoded path disrupted forward movement, while rotating it redirected movement. Weakening the representation of a familiar water source redu…
  - Comment: 48 pages, 5 figures; Supplementary Information included. Code: https://github.com/MathisImm/world-models-in-rl-agents (doi:10.5281/zenodo.25537873); data: doi:10.5281/zenodo.25533829
- [ ] **[Decision Assistants](https://arxiv.org/abs/2612.37771v1)**
  <!-- aidb:id=arxiv:2612.37771v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Shashwat Goel, Shashwat Chandra, Advay Pal, Albert Catalan-Tatjer, Nikhil Chandak, Jonas Geiping
  - Categories: cs.CL, cs.LG
  - Abstract: As execution gets faster with AI agents, we are increasingly bottlenecked by our ability to decide what to do. Superintelligence should help us make better decisions. We take a step towards this vision by training language models to predict the consequences of any action in free-form natural language. Users can then decide which action to take based on their preferences. We curate personal, public, and scientific decision instances from the web, as for decisions taken in the real-world, we can eventually know their outcomes. We ask models open-ended questions about the consequences of actions, which makes the predictions long-form, and not formally verifiable. We solve this challenge by mea…
  - Comment: 44 pages, 18 figures, 2 tables. Project page, code, datasets, and model weights available at https://decision-assistants.com
- [ ] **[Who Is on the Pitch Matters: Skill-Aware Intention Forecasting from Broadcast Tracking in Soccer](https://arxiv.org/abs/2612.37769v1)**
  <!-- aidb:id=arxiv:2612.37769v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Andrei Shelopugin, Kirill Klem, Nikita Vasyukhin
  - Categories: stat.AP
  - Abstract: Most models that forecast what a soccer player will do with the ball treat the players as interchangeable: two players in the same spot get the same forecast, whoever they are. Most of the few that take identity into account do it through a player ID. An ID adds one dimension per player, so it needs a lot of data for every one of them and overfits when a season or two is all there is; it also says nothing about a player the model has not seen. We model the players as individual agents instead, each described by what he usually does and how well: a few statistics and ratings from his club seasons before the tournament. We test this on broadcast tracking of the 2022 FIFA World Cup. At every a…
  - Comment: 27 pages, 3 figures, 10 tables
- [ ] **[Cross-provider Refusal of AI Agents: Lessons from Revocation in the Web PKI](https://arxiv.org/abs/2612.38116v1)**
  <!-- aidb:id=arxiv:2612.38116v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Arjhun Swaminathan, Christian Glass, Kevin Kohler
  - Categories: cs.CR, cs.AI
  - Abstract: Agent identity standards are currently being written, adopting lessons from the certificate system of the web's public key infrastructure (PKI). When a certificate on the web must be revoked, the safeguards in the web's PKI are set up so that browser vendors can withdraw trust in the certificate for their own users without the web's standards requiring them to push this out or the users asking for it. The drafts of AI agent identity standards copy the web's mechanisms and terminology but do not ensure that revocations travel between different providers, especially for an agent whose principal has lost control of it. Even if credentials issued by a third party are mandatory, an issued identi…
- [ ] **[Digital Tycho: Benchmarking scientific discovery by AI through active telescope observations](https://arxiv.org/abs/2612.40894v1)**
  <!-- aidb:id=arxiv:2612.40894v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Yusheng Chen, Ziyu Xu, Yi-Xin Liu, Jianfeng Li
  - Categories: cs.AI, astro-ph.EP, cond-mat.soft, cs.LG
  - Abstract: A table of planetary trajectories hides much of the work of discovery: deciding what to follow and how to measure its motion. Digital Tycho asks AI agents to observe modified solar systems from a rotating planet. Agents choose the context of each exposure (time, site, pointing and magnification) and infer axial tilt, relative masses and the law of attraction. A human-guided agent improved from 79 to 97 out of 100 over five submissions on ten fixed systems. Two lessons emerged. An image may simply confirm that a target is centred. The parallax then comes from combining simultaneous pointings at two sites. The precision needed to reject a rival law depends on how far the predictions diverge i…
  - Comment: 8 pages, 5 figures
- [ ] **[The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](https://arxiv.org/abs/2612.40776v1)**
  <!-- aidb:id=arxiv:2612.40776v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Rinaldo Festa, Giovanni Cugliari
  - Categories: cs.AI, cs.CL
  - Abstract: Benchmarks for language-model agents on enterprise data are hand-written, saturate quickly, and do not state which errors they can detect. We argue that this capability is fixed by the ontology an evaluation is built from, and formulate the ontology bound: an evaluation detects only the agent errors its ontology can describe. Evalogy, an open instrument, derives test suites by fixed rules from a typed ontology of structure, behaviour and governance, generates a synthetic organisation with field-level lineage, and grades agents deterministically, with a cause for every failure. Because the suite of a reduced, outdated or agent-built ontology is a restriction of the reference suite, lost dete…
  - Comment: 16 pages, 8 figures, 8 tables. Submitted to IEEE Transactions on Software Engineering. Code and data: https://github.com/rinaldofesta/evalogy
- [ ] **[PlayForge: Test-Time Training of Multimodal Agents for End-to-End Game Creation](https://arxiv.org/abs/2612.40781v1)**
  <!-- aidb:id=arxiv:2612.40781v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Zheng Zhang, Qi Chai, Yibo Gu, Yezhang Huang, Lu Yang, Zixun Sun, Hao Wang
  - Categories: cs.AI
  - Abstract: Large language model (LLM) agents have shown strong potential in automated game creation. However, existing methods mostly rely on prompt-driven multi-agent pipelines with frozen visual perception and fixed review orders, or static policies trained only before deployment. On an unseen game, even frontier coding loops struggle to locate brief visual bugs in long playtest videos without burning massive token budgets, and often break working features during blind multi-round repair. To overcome these limitations, we present PlayForge, an online test-time training framework for end-to-end game creation across 2D and 3D environments. Starting from a play-guided initial build, PlayRoute performs…
- [ ] **[Rewriting the Attack Surface: How Query Rewriting Amplifies Knowledge Extraction in Retrieval-Augmented Agents](https://arxiv.org/abs/2612.40789v1)**
  <!-- aidb:id=arxiv:2612.40789v1 -->
  - Feed: arXiv: agents and RAG
  - Published: 2026-12-22
  - Topics: agents, rag, research
  - Authors: Yixing Dai, Xinghai Wei, Ruixi Yu, Hecheng Cai
  - Categories: cs.AI
  - Abstract: Retrieval-Augmented Generation (RAG) is increasingly used by generative AI agents to access external information before taking actions or producing responses. In these workflows, query rewriting is commonly used to improve retrieval by reformulating user queries, thereby affecting what information is retrieved and included in the agent's context. This raises an important safety question: can query rewriting designed to improve retrieval unintentionally increase the exposure of external knowledge under adversarial interactions? In this paper, we study the impact of query rewriting on black-box RAG knowledge extraction. Specifically, we examine four representative query rewriting strategies,…

## Suppressed duplicates

638 уже встречавшихся записей сохранены в `manifest.json`, но не требуют повторного triage.

## После triage

Запустить `make week-process`: выбранные arXiv `[n]`/`[r]` пройдут full-text ingest, extraction, deep summary и evidence checks. Перенос в основную KB остаётся ручным решением.
