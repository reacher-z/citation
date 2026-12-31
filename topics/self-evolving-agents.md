[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/self-evolving-agents.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Self-Evolving Agents & Agent Harnesses

> Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.

**Topic Slug:** `self-evolving-agents` · **Papers:** 20 · **Year Span:** 2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Modern agent performance depends not only on model weights, but also on the surrounding execution infrastructure—the agent harness—that coordinates context windows, tools, memory, verification, and iterative retries. Papers in this theme investigate how agents can recursively construct, optimize, and generalize their own harnesses, skills, and tool spaces from accumulated behavioral experience.

Complementing empirical frameworks for open-world skill acquisition, modular recursive self-improvement, experience synthesis, and trajectory failure monitoring, this line of work also formalizes the computational resource costs of agent harnesses (communication, memory access, recomputation, and checkpointing) and develops foundation models tailored to long-horizon agentic CLI execution.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[RSIBench: Can AI Agents Improve Their Own Harnesses?](#zhang2026rsibench)** (`zhang2026rsibench`) | 2026-12-24 | arXiv preprint arXiv:2612.41450 | [arXiv](https://arxiv.org/abs/2612.41450) · [PDF](https://arxiv.org/pdf/2612.41450.pdf) · [Code](https://github.com/AgentExams/RSIBench) · [Project](https://rsigym.org/) · [Page](https://yuxuan.world/citation/papers/zhang2026rsibench.html) | Introduces RSIBench, a 100-task benchmark across Terminal, Environment Learning, Software Engineering, and Science evaluating whether coding agents with fixed weights can iteratively revise their own Pi harness and generalize gains to held-out tasks. |
| 2 | **[EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](#zheng2026emoreward)** (`zheng2026emoreward`) | 2026-11-04 | arXiv preprint arXiv:2611.06518 | [arXiv](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [Code](https://github.com/Tencent-Hunyuan/EmoReward) · [Project](https://emoreward-project.github.io/) · [Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html) | Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation. |
| 3 | **[EvoMemState: Evolving Memory State for Personal Agents](#xiang2026evomemstate)** (`xiang2026evomemstate`) | 2026-11-02 | arXiv preprint arXiv:2611.03743 | [arXiv](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [Code](https://github.com/XMUDeepLIT/EvoMemState) · [Page](https://yuxuan.world/citation/papers/xiang2026evomemstate.html) | Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses. |
| 4 | **[ReGE: Stronger Agents through Experience Synthesis](#liang2026rege)** (`liang2026rege`) | 2026-10-24 | arXiv preprint arXiv:2610.33861 | [arXiv](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [Code](https://github.com/TIGER-AI-Lab/ReGE) · [Project](https://tiger-ai-lab.github.io/ReGE/) · [Page](https://yuxuan.world/citation/papers/liang2026rege.html) | Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage. |
| 5 | **[IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems](#yang2026iquest)** (`yang2026iquest`) | 2026-10-22 | arXiv preprint arXiv:2610.30949 | [arXiv](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [Code](https://github.com/IQuestLab/IQuest-Q1) · [Page](https://yuxuan.world/citation/papers/yang2026iquest.html) | Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems. |
| 6 | **[StopLoss: Teaching Agents to Predict Failure and Stop Early](#liang2026stoploss)** (`liang2026stoploss`) | 2026-10-18 | arXiv preprint arXiv:2610.25525 | [arXiv](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [Code](https://github.com/TIGER-AI-Lab/StopLoss) · [Project](https://tiger-ai-lab.github.io/StopLoss/) · [Page](https://yuxuan.world/citation/papers/liang2026stoploss.html) | Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve. |
| 7 | **[Harnessing LLMs as Agents: What Does It Cost?](#zhao2026harnessing)** (`zhao2026harnessing`) | 2026-10-01 | arXiv preprint arXiv:2610.02488 | [arXiv](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf) · [Page](https://yuxuan.world/citation/papers/zhao2026harnessing.html) | Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses. |
| 8 | **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](#du2026rsi)** (`du2026rsi`) | 2026-09-28 | arXiv preprint arXiv:2609.35561 | [arXiv](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [Code](https://github.com/DorothyDUUU/RSI-Master) · [Page](https://yuxuan.world/citation/papers/du2026rsi.html) | Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training. |
| 9 | **[Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization](#zhang2026self)** (`zhang2026self`) | 2026-09-28 | arXiv preprint arXiv:2609.34151 | [arXiv](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [Page](https://yuxuan.world/citation/papers/zhang2026self.html) | Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces. |
| 10 | **[ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](#wu2026modularrsi)** (`wu2026modularrsi`) | 2026-09-14 | arXiv preprint arXiv:2609.14857 | [arXiv](https://arxiv.org/abs/2609.14857) · [PDF](https://arxiv.org/pdf/2609.14857.pdf) · [Code](https://github.com/IQuestLab/ModularRSI) · [Page](https://yuxuan.world/citation/papers/wu2026modularrsi.html) | Presents ModularRSI, a benchmark-disjoint contrastive framework that decomposes an agent harness into five functional modules, evolves each independently on 2,000 external tasks, and integrates them for generalizable cross-model gains. |
| 11 | **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](#wu2026harnessdev)** (`wu2026harnessdev`) | 2026-09-01 | arXiv preprint arXiv:2609.01437 | [arXiv](https://arxiv.org/abs/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026harnessdev.html) | Introduces HarnessDev, a benchmark shifting evaluation from task outputs to runnable infrastructure by testing whether LLMs can create and iteratively evolve agent harnesses across four domains and 2,207 downstream instances. |
| 12 | **[Dr. Claw: An AI Scientist Workspace for Vibe Research](#song2026dr)** (`song2026dr`) | 2026-08-31 | EMNLP 2026 (System Demonstrations) | [arXiv](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [Code](https://github.com/OpenLAIR/dr-claw) · [Project](https://openlair.github.io/dr-claw/) · [Page](https://yuxuan.world/citation/papers/song2026dr.html) | Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research. |
| 13 | **[Aspire: Can Models Self-Evolve from Vague Goals?](#wu2026aspire)** (`wu2026aspire`) | 2026-08-31 | arXiv preprint arXiv:2608.31111 | [arXiv](https://arxiv.org/abs/2608.31111) · [PDF](https://arxiv.org/pdf/2608.31111.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026aspire.html) | Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items across six natural-language capability goals testing whether models can self-evolve weights and harnesses from vague goals alone. |
| 14 | **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](#shi2026s3gym)** (`shi2026s3gym`) | 2026-08-31 | arXiv preprint arXiv:2608.31100 | [arXiv](https://arxiv.org/abs/2608.31100) · [PDF](https://arxiv.org/pdf/2608.31100.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/shi2026s3gym.html) | Introduces S3Gym, an interactive benchmark across seven text-based games with executable verifiers diagnosing how effectively LLMs convert self-testing and self-judging into held-out self-improvement via ICL, memory, or training. |
| 15 | **[WebWorld: The Browser as a World Model for Self-Improving Web Code](#wu2026webworld)** (`wu2026webworld`) | 2026-08-31 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld) · [Page](https://yuxuan.world/citation/papers/wu2026webworld.html) | Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision. |
| 16 | **[MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning](#fan2026medclaw)** (`fan2026medclaw`) | 2026-08-14 | arXiv preprint arXiv:2608.14015 | [arXiv](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [Project](https://fyycs.github.io/medclaw/) · [Page](https://yuxuan.world/citation/papers/fan2026medclaw.html) | Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions. |
| 17 | **[Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](#wang2026function)** (`wang2026function`) | 2026-07-14 | arXiv preprint arXiv:2607.12463 | [arXiv](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [Code](https://github.com/TIGER-AI-Lab/FIM-Midtraining) · [Page](https://yuxuan.world/citation/papers/wang2026function.html) | Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion. |
| 18 | **[RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations](#zhangrewardharness)** (`zhangrewardharness`) | 2026-07-08 | COLM 2026 | [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com/) · [Page](https://yuxuan.world/citation/papers/zhangrewardharness.html) | Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations. |
| 19 | **[OpenSkill: Open-World Self-Evolution for LLM Agents](#yan2026openskill)** (`yan2026openskill`) | 2026-06-04 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2606.06741) · [PDF](https://arxiv.org/pdf/2606.06741.pdf) · [Code](https://github.com/OpenLAIR/OpenSkill) · [Project](https://openlair.github.io/openskill/) · [Page](https://yuxuan.world/citation/papers/yan2026openskill.html) | Presents OpenSkill, an open-world self-evolution framework that extracts grounded knowledge and verification anchors from docs, repos, and the web to synthesize and refine transferable agent skills without target-task supervision. |
| 20 | **[RewardHarness: Self-Evolving Agentic Post-Training](#zhang2026rewardharness)** (`zhang2026rewardharness`) | 2026-05-09 | arXiv preprint arXiv:2605.08703 | [arXiv](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com) · [Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) | Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing. |

## Annotated Bibliography

<a id="zhang2026rsibench"></a>
### RSIBench: Can AI Agents Improve Their Own Harnesses?

- **Citekey:** `zhang2026rsibench`
- **Authors (62):** Yuxuan Zhang, Haoxiang Cao, Weicheng Gu, Weichu Xie, Hao Zhang, Yiwen Xie, Zhishang Xiang, Junwen Miao, Dingjie Song, Zining Huang, Liya Zhu, Jiarong Liang, Cong Wei, Rui-Jie Zhu, Ruoxi Ning, Haohang Huang, Xuan Lu, Wenlong Deng, Jingzhe Ding, Yifu Luo, Zehao Jin, Zelin Zhao, Hao Yu, Shukai Liu, Siwei Wu, Zhiheng Lyu, Jiajun Shi, Yu Wang, Yueyang Wang, Yuxuan Wu, Jingyuan Zhang, Han Zhou, Penghui Du, Xingwei Qu, Haodong Duan, Ziyang Wu, Cheng Luo, Jun Feng, Yuyu Zhang, Mohan Zhang, Xiaoyu Shen, Yaxin Du, Chengyi Yang, Zhiling Yan, Yuwen Li, Haotian Luo, Xian Wu, Jiajun Wu, Shaoyong Li, Yipeng Zhu, Zhengkang Guo, Tuney Zheng, Jian Yang, Yuhao Wu, Chenghua Lin, Ge Zhang, Dongfu Jiang, Ping Nie, Rui Meng, Wenhu Chen, Shen Yan, Kelsey R. Allen
- **Published / Year:** 2026-12-24 (2026)
- **Venue:** arXiv preprint arXiv:2612.41450
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arXiv.2612.41450`](https://doi.org/10.48550/arXiv.2612.41450)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `recursive self-improvement`, `agent harness`, `coding agents`, `held-out generalization`, `self-evolving agents`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026rsibench.html) · [arXiv:2612.41450](https://arxiv.org/abs/2612.41450) · [PDF](https://arxiv.org/pdf/2612.41450.pdf) · [arXiv HTML](https://arxiv.org/html/2612.41450) · [Code Repository](https://github.com/AgentExams/RSIBench) · [Project Page](https://rsigym.org/)

**TL;DR:** Introduces RSIBench, a 100-task benchmark across Terminal, Environment Learning, Software Engineering, and Science evaluating whether coding agents with fixed weights can iteratively revise their own Pi harness and generalize gains to held-out tasks.

**Abstract:**

Recursive self-improvement (RSI) rests on a simple loop: an AI system improves itself, and each updated version repeats the process. As agent harnesses increasingly shape how language models use context, tools, and feedback, evolving those harnesses offers a plausible near-term way to realize this loop. But can today's agents improve their own harnesses? Do these gains generalize to unseen tasks? Which harness changes help? To answer these questions, we introduce RSIBench, a benchmark that tests whether agents can improve their own harnesses. At each round, an agent uses task trajectories to revise its open-source Pi harness, while the model weights remain fixed. If a harness revision improves performance on training tasks, it replaces the current harness. The agent then uses the revised harness to solve tasks and propose the next revision. Unlike most prior work, we evaluate the final harness on held-out tasks. We evaluate seven models on 100 tasks across Terminal, Environment Learning, Software Engineering, and Science. We define RSI lift as the final harness's held-out score minus the initial harness's held-out score. Claude Opus 5 achieves an RSI lift of +8.33 percentage points (pp) across all held-out tasks. However, for GPT-5.5, the overall gain is small (+0.55 pp) and uneven: it improves on Science training tasks but loses 8.33 pp on held-out tasks, and cross-domain transfer varies across source-target pairs, underscoring the importance of evaluating RSI on held-out tasks. Overall, RSIBench provides an empirical testbed for a concrete step toward RSI: whether a model can revise its own harness under an inherited loop and generalize those gains to unseen tasks. Code and data are available on the project page: https://rsigym.org/

```bibtex
@article{zhang2026rsibench,
  title={{RSIBench: Can AI Agents Improve Their Own Harnesses?}},
  author={Yuxuan Zhang and Haoxiang Cao and Weicheng Gu and Weichu Xie and Hao Zhang and Yiwen Xie and Zhishang Xiang and Junwen Miao and Dingjie Song and Zining Huang and Liya Zhu and Jiarong Liang and Cong Wei and Rui-Jie Zhu and Ruoxi Ning and Haohang Huang and Xuan Lu and Wenlong Deng and Jingzhe Ding and Yifu Luo and Zehao Jin and Zelin Zhao and Hao Yu and Shukai Liu and Siwei Wu and Zhiheng Lyu and Jiajun Shi and Yu Wang and Yueyang Wang and Yuxuan Wu and Jingyuan Zhang and Han Zhou and Penghui Du and Xingwei Qu and Haodong Duan and Ziyang Wu and Cheng Luo and Jun Feng and Yuyu Zhang and Mohan Zhang and Xiaoyu Shen and Yaxin Du and Chengyi Yang and Zhiling Yan and Yuwen Li and Haotian Luo and Xian Wu and Jiajun Wu and Shaoyong Li and Yipeng Zhu and Zhengkang Guo and Tuney Zheng and Jian Yang and Yuhao Wu and Chenghua Lin and Ge Zhang and Dongfu Jiang and Ping Nie and Rui Meng and Wenhu Chen and Shen Yan and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2612.41450},
  year={2026},
  eprint={2612.41450},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arXiv.2612.41450},
  url={https://arxiv.org/abs/2612.41450}
}
```

---

<a id="zheng2026emoreward"></a>
### EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL

- **Citekey:** `zheng2026emoreward`
- **Authors (22):** Mingzhe Zheng, Yue Wu, Jing Tan, Chang Zou, Dengyang Jiang, Zeyue Tian, Xuanhua He, Ryan Xu, Yunyang Ge, Sihui Ji, Yunlong Lin, Kaihang Pan, Hongru Yan, Sixiang Chen, Dianyi Wang, Julian Zhang, Weijie Kong, Changlin Li, Lanqing Guo, Zhao Zhong, Qifeng Chen, Harry Yang
- **Published / Year:** 2026-11-04 (2026)
- **Venue:** arXiv preprint arXiv:2611.06518
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.48550/arxiv.2611.06518`](https://doi.org/10.48550/arxiv.2611.06518)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `video generation RL`, `reward calibration`, `emotional expression`, `reflective reward gating`, `GRPO`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html) · [arXiv:2611.06518](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [arXiv HTML](https://arxiv.org/html/2611.06518) · [Code Repository](https://github.com/Tencent-Hunyuan/EmoReward) · [Project Page](https://emoreward-project.github.io/)

**TL;DR:** Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation.

**Abstract:**

Group Relative Policy Optimization (GRPO) has advanced generative model post-training in verifiable domains such as code and mathematics, but evaluating video quality, especially emotional expression, often depends on subjective aesthetics and has no uniquely correct target. Existing approaches typically rely on fixed rewards for visual quality, motion quality, and text alignment that poorly capture emotional intent and can invite reward hacking, while RLHF is difficult to scale and subject to individual aesthetic differences that complicate the calibration of facial, body motion, and chromatic cues across narrative contexts. We introduce EmoReward, a new self-evolving training mechanism that distills evidence reliability from reward traces collected during an actual training run to adaptively guide multi-reward weight allocation in subsequent training by determining which emotional evidence to trust and how much to weight it. EmoReward first plans specific grounding cues from the emotional prompt to guide evaluation, then uses heterogeneous signal primitives to score the generated video during the act stage. Reflective Reward Gating calibrates their contributions through instance-level gates for phase, face confidence, conflict, and subtlety, then renormalizes weights over the active set to produce the sample's fused reward. RewardMemory then estimates each primitive's reliability from rollout scores and outcomes within each emotional regime in the finished training run, then fixes bounded multipliers that calibrate fusion weights in the next training run without updating reward models. Experiments on HunyuanVideo 1.5 show improvements across multiple RL algorithms and compare EmoReward with other agentic reward methods under SAGE-GRPO. Ablations and transfer experiments on SD 3.5 and FLUX further support adaptive reward calibration for visual generation.

```bibtex
@article{zheng2026emoreward,
  title={{EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL}},
  author={Mingzhe Zheng and Yue Wu and Jing Tan and Chang Zou and Dengyang Jiang and Zeyue Tian and Xuanhua He and Ryan Xu and Yunyang Ge and Sihui Ji and Yunlong Lin and Kaihang Pan and Hongru Yan and Sixiang Chen and Dianyi Wang and Julian Zhang and Weijie Kong and Changlin Li and Lanqing Guo and Zhao Zhong and Qifeng Chen and Harry Yang},
  journal={arXiv preprint arXiv:2611.06518},
  year={2026},
  eprint={2611.06518},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2611.06518},
  url={https://arxiv.org/abs/2611.06518}
}
```

---

<a id="xiang2026evomemstate"></a>
### EvoMemState: Evolving Memory State for Personal Agents

- **Citekey:** `xiang2026evomemstate`
- **Authors (10):** Zhishang Xiang, Yunbo Tang, Zhongqiao Liu, Junkai Chen, Zerui Chen, Qingguo Hu, Yuxuan Zhang, William Grant, Qinggang Zhang, Jinsong Su
- **Published / Year:** 2026-11-02 (2026)
- **Venue:** arXiv preprint arXiv:2611.03743
- **arXiv Categories:** `cs.IR`, `cs.AI`
- **DOI:** [`10.48550/arXiv.2611.03743`](https://doi.org/10.48550/arXiv.2611.03743)
- **Topics:** [Retrieval, Memory & Data](./retrieval-memory-data.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `long-term agent memory`, `personal agents`, `relational state`, `reasoning state`, `reinforcement learning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/xiang2026evomemstate.html) · [arXiv:2611.03743](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [arXiv HTML](https://arxiv.org/html/2611.03743) · [Code Repository](https://github.com/XMUDeepLIT/EvoMemState)

**TL;DR:** Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses.

**Abstract:**

Long-term memory enables large language model (LLM) agents to provide continuous personalized assistance by retaining user information across interactions. Existing systems support this process through fact extraction, organization, updating, and retrieval, but largely maintain memories as independent facts. This fact-centric paradigm may overlook how new facts update, constrain, or conflict with earlier ones, while leaving their applicability, role, and priority for the current request implicit. In this paper, we introduce EvoMemState, a state-centric framework that augments persistent facts with two complementary states: Relational States that capture how facts remain valid and relate to one another as memory evolves, and a Reasoning State that determines how these facts should be applied to the current request. Specifically, EvoMemState consists of three key components: (i) Ontology-Guided Memory State Induction extracts Persistent Facts and constructs Relational States that maintain their validity, scope, and evolving relations. (ii) RL-Based State Evolution internalizes memory-use experience into a policy through reinforcement learning to generate a request-specific Reasoning State. (iii) State-Aware Reasoning then combines the relevant facts with their Relational States and the generated Reasoning State to guide the personal agent. Extensive experiments on long-term dialogue and memory-use benchmarks demonstrate consistent improvements over existing memory systems in retrieval completeness and memory-grounded response accuracy. Our code and implementation details are available at https://github.com/XMUDeepLIT/EvoMemState.git.

```bibtex
@article{xiang2026evomemstate,
  title={{EvoMemState: Evolving Memory State for Personal Agents}},
  author={Zhishang Xiang and Yunbo Tang and Zhongqiao Liu and Junkai Chen and Zerui Chen and Qingguo Hu and Yuxuan Zhang and William Grant and Qinggang Zhang and Jinsong Su},
  journal={arXiv preprint arXiv:2611.03743},
  year={2026},
  eprint={2611.03743},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arXiv.2611.03743},
  url={https://arxiv.org/abs/2611.03743}
}
```

---

<a id="liang2026rege"></a>
### ReGE: Stronger Agents through Experience Synthesis

- **Citekey:** `liang2026rege`
- **Authors (6):** Jiarong Liang, Yubo Wang, Zijie Liu, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-10-24 (2026)
- **Venue:** arXiv preprint arXiv:2610.33861
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2610.33861`](https://doi.org/10.48550/arxiv.2610.33861)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `experience synthesis`, `test-time self-improvement`, `agent guidance`, `trajectory consolidation`, `token efficiency`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/liang2026rege.html) · [arXiv:2610.33861](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [arXiv HTML](https://arxiv.org/html/2610.33861) · [Code Repository](https://github.com/TIGER-AI-Lab/ReGE) · [Project Page](https://tiger-ai-lab.github.io/ReGE/)

**TL;DR:** Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage.

**Abstract:**

Repeated attempts at interactive tasks uncover facts, useful operations, and failures that can inform subsequent execution. We introduce ReGE, a framework for turning this recorded experience into guidance for a fresh attempt. Its main implementation, ReGE-Syn, uses a single coach call to jointly synthesize bounded execution records and available artifacts into self-contained guidance, connecting task-specific findings with proposed actions and relevant pitfalls. A student starts from the task's initial environment state and adapts this guidance to current observations. Source generation, synthesis, and student execution use the same base model, without parameter updates or a stronger teacher. Across four benchmarks, ReGE improves accuracy by an average of 9.9 percentage points for GPT and 8.8 percentage points for Claude compared with unguided execution. On matched BrowseComp-Plus subsets, ReGE-Syn reduces guidance-construction tokens by 98.2% on GPT and 95.5% on Claude relative to adapted AggAgent, with observed success. Combined construction and execution tokens decrease by 15.7% and 35.4%, respectively, counting input plus output and excluding source generation. BrowseComp-Plus ablations further associate access to process information with fewer student steps and show that joint synthesis produces substantially shorter guidance than Direct history or Independent summaries, with observed success. These results demonstrate how agents can use their own recorded experience to improve subsequent task completion, and suggest a low-cost way to consolidate the execution records of parallel agent systems such as agent swarms.

```bibtex
@article{liang2026rege,
  title={{ReGE: Stronger Agents through Experience Synthesis}},
  author={Jiarong Liang and Yubo Wang and Zijie Liu and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.33861},
  year={2026},
  eprint={2610.33861},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.33861},
  url={https://arxiv.org/abs/2610.33861}
}
```

---

<a id="yang2026iquest"></a>
### IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems

- **Citekey:** `yang2026iquest`
- **Authors (177):** A. Jian Yang, An Huang, Bo Dan, Chen Mu, Chengran Yang, Chuan Shi, Feng Chang, Hongxin Li, Hongyuan Tao, Jinxing Zhang, Jujie He, Kun Wang, Lin Jing, Ming Yang, Qicheng Hu, Renyuan Li, Shark Liu, Shawn Guo, Shi Qing, Shi Zhong, Tianyu Zheng, Wei Liu, Wei Zhang, Wenrui Cai, Wenxiao Chen, Xuxing Chen, Yan Xing, Yi Xing, Yifan Luo, Yiran Xing, Yizhi Li, Yongsheng Kang, Yucheng Ding, Yue Song, Yun Qing, Yunqi Liu, Zelong Huang, Zhengmao Ye, Zhentao Fan, Zhiteng Li, Ziling Huang, Bihong Tang, Bingli Wang, Ce Jun, Changhao Chen, Chen Hu, Chen Xiao, Chi Liu, Chunjiang Ge, Danyang Li, Deyang Kong, Dian Qi, Ding Tan, Evan Yang, Fanglin Xu, Fei Bai, Gang Liu, Guochang Li, Hao Tang, Haoran Feng, Haowen Wang, Huahao Hu, Huanjin Yao, Huatong Song, Jia Deng, Jiajun Wu, Jialiang Cheng, Jiayi Liang, Jiayi Wu, Jie Deng, Jiejun Tan, Jing Yang, Jingda Xu, Junhang Cheng, Junxiao Liu, Kai Lv, Kaixiang Pan, Kecheng Lu, Kun Zeng, Kun Zheng, Kunbo Ding, Liang Qiu, Lingyi Sun, Luan Zhang, Mengxiao Lv, Ning Dong, Pei Wang, Peng Zhang, Qingsong Cai, Qixiang Yin, Qiyao Wang, Renbiao Liu, Renfei Dang, Ruihang Li, Ruirui Huang, Shanhui Yin, Shen Jian, Shengjie Fang, Shikai Li, Shinan Zhang, Shiqi Chen, Shuai Liu, Shuangqi Li, Shuo Tang, Shuqing Deng, Sijin Hao, Siwei Wu, Siyue Wang, Tao Hai, Tao Ren, TingYang Chen, Wei Shao, Weicheng Gu, Weihan Peng, Wenlong Miao, Xavier Yu, Xiangyuan Ji, Xiaocheng Li, Xiaodong Huang, Xiaohan Ge, Xiaoxiang Shi, Xiaoyang Zhang, Xiaoyu Yang, Xidong Wang, Xin Li, Xinyu Tang, Xiyuan Yang, Xudong Ma, Ya Tong, Yachao Wang, Yang Tian, Yaxin Du, Yeli Ruan, Yi Wang, Yi Yu, Yibin Feng, Yibo Tan, Yihang Wang, Yiming Ju, Yinda Chen, Yinda Chen, Yingjie Du, Yiwei Liu, Yizhi Zhou, Yuan Wei, Yuli Chen, Yuqi Zhu, Yuwen Li, Yuxi Dong, Yuxuan Zhang, Yuyang Song, Zhange Zhang, Zhaohan Zhang, Zhaoyi Li, Zhen Zhang, Zhengbo Zhang, Zhihang Hu, Zhiwei Yu, Zhixin Xie, Zhiyu Chen, Zhizhao Luo, Zhongyuan Wu, Zhou Fang, Zhu Lin, Zhuocheng Gong, Zixi Zhao, Ziyang Zeng, Ziyi Wang, Ziyu Zhao, Ran Tao, Mingjie Tang, Chuan Hao, Peihao Wu, Jianzhou Wang, Nan Jiang, Yuan Zhi, Bryan Dai
- **Published / Year:** 2026-10-22 (2026)
- **Venue:** arXiv preprint arXiv:2610.30949
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2610.30949`](https://doi.org/10.48550/arxiv.2610.30949)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `agentic foundation model`, `Mixture-of-Experts`, `CLI coding agents`, `multi-scaffold post-training`, `model merging`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yang2026iquest.html) · [arXiv:2610.30949](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [arXiv HTML](https://arxiv.org/html/2610.30949) · [Code Repository](https://github.com/IQuestLab/IQuest-Q1)

**TL;DR:** Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems.

**Abstract:**

We present IQuest-Q1, a sparse Mixture-of-Experts (MoE) agentic foundation model with 320B total parameters (15B activated). IQuest-Q1 is developed through a three-stage process: (1) stable and efficient pre-training, combining Stable SplitNorm, Muon, and muP with a two-stage curriculum whose second stage increases the coding-data mixture, preserving a wide stability margin between safe and optimal learning rates; (2) fine-grained mid-training, expanding the data mixture across domains and formats and progressively extending the context; and (3) multi-scaffold with multi-version post-training, combining SFT, domain-specialized RL, and MOPD across various scaffolds to integrate complementary training signals and strengthen agentic coding capabilities. Furthermore, model merging combines different experts and checkpoints from different stages while mitigating conflicts among their parameter updates. The resulting IQuest-Q1 demonstrates capabilities in both coding and general tasks. We release IQuest-Q1 as an open-source model to support community research and development.

```bibtex
@article{yang2026iquest,
  title={{IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems}},
  author={A. Jian Yang and An Huang and Bo Dan and Chen Mu and Chengran Yang and Chuan Shi and Feng Chang and Hongxin Li and Hongyuan Tao and Jinxing Zhang and Jujie He and Kun Wang and Lin Jing and Ming Yang and Qicheng Hu and Renyuan Li and Shark Liu and Shawn Guo and Shi Qing and Shi Zhong and Tianyu Zheng and Wei Liu and Wei Zhang and Wenrui Cai and Wenxiao Chen and Xuxing Chen and Yan Xing and Yi Xing and Yifan Luo and Yiran Xing and Yizhi Li and Yongsheng Kang and Yucheng Ding and Yue Song and Yun Qing and Yunqi Liu and Zelong Huang and Zhengmao Ye and Zhentao Fan and Zhiteng Li and Ziling Huang and Bihong Tang and Bingli Wang and Ce Jun and Changhao Chen and Chen Hu and Chen Xiao and Chi Liu and Chunjiang Ge and Danyang Li and Deyang Kong and Dian Qi and Ding Tan and Evan Yang and Fanglin Xu and Fei Bai and Gang Liu and Guochang Li and Hao Tang and Haoran Feng and Haowen Wang and Huahao Hu and Huanjin Yao and Huatong Song and Jia Deng and Jiajun Wu and Jialiang Cheng and Jiayi Liang and Jiayi Wu and Jie Deng and Jiejun Tan and Jing Yang and Jingda Xu and Junhang Cheng and Junxiao Liu and Kai Lv and Kaixiang Pan and Kecheng Lu and Kun Zeng and Kun Zheng and Kunbo Ding and Liang Qiu and Lingyi Sun and Luan Zhang and Mengxiao Lv and Ning Dong and Pei Wang and Peng Zhang and Qingsong Cai and Qixiang Yin and Qiyao Wang and Renbiao Liu and Renfei Dang and Ruihang Li and Ruirui Huang and Shanhui Yin and Shen Jian and Shengjie Fang and Shikai Li and Shinan Zhang and Shiqi Chen and Shuai Liu and Shuangqi Li and Shuo Tang and Shuqing Deng and Sijin Hao and Siwei Wu and Siyue Wang and Tao Hai and Tao Ren and TingYang Chen and Wei Shao and Weicheng Gu and Weihan Peng and Wenlong Miao and Xavier Yu and Xiangyuan Ji and Xiaocheng Li and Xiaodong Huang and Xiaohan Ge and Xiaoxiang Shi and Xiaoyang Zhang and Xiaoyu Yang and Xidong Wang and Xin Li and Xinyu Tang and Xiyuan Yang and Xudong Ma and Ya Tong and Yachao Wang and Yang Tian and Yaxin Du and Yeli Ruan and Yi Wang and Yi Yu and Yibin Feng and Yibo Tan and Yihang Wang and Yiming Ju and Yinda Chen and Yinda Chen and Yingjie Du and Yiwei Liu and Yizhi Zhou and Yuan Wei and Yuli Chen and Yuqi Zhu and Yuwen Li and Yuxi Dong and Yuxuan Zhang and Yuyang Song and Zhange Zhang and Zhaohan Zhang and Zhaoyi Li and Zhen Zhang and Zhengbo Zhang and Zhihang Hu and Zhiwei Yu and Zhixin Xie and Zhiyu Chen and Zhizhao Luo and Zhongyuan Wu and Zhou Fang and Zhu Lin and Zhuocheng Gong and Zixi Zhao and Ziyang Zeng and Ziyi Wang and Ziyu Zhao and Ran Tao and Mingjie Tang and Chuan Hao and Peihao Wu and Jianzhou Wang and Nan Jiang and Yuan Zhi and Bryan Dai},
  journal={arXiv preprint arXiv:2610.30949},
  year={2026},
  eprint={2610.30949},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2610.30949},
  url={https://arxiv.org/abs/2610.30949}
}
```

---

<a id="liang2026stoploss"></a>
### StopLoss: Teaching Agents to Predict Failure and Stop Early

- **Citekey:** `liang2026stoploss`
- **Authors (6):** Jiarong Liang, Xueguang Ma, Dongfu Jiang, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-10-18 (2026)
- **Venue:** arXiv preprint arXiv:2610.25525
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2610.25525`](https://doi.org/10.48550/arxiv.2610.25525)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `early stopping`, `failure prediction`, `coding agents`, `outcome supervision`, `cost efficiency`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/liang2026stoploss.html) · [arXiv:2610.25525](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [arXiv HTML](https://arxiv.org/html/2610.25525) · [Code Repository](https://github.com/TIGER-AI-Lab/StopLoss) · [Project Page](https://tiger-ai-lab.github.io/StopLoss/)

**TL;DR:** Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve.

**Abstract:**

Coding agents keep working on runs that will fail verification, and asking a frontier model to watch for this is expensive in its own right. We introduce StopLoss, a small external monitor that learns failure recognition from completed trajectories and their verifier outcomes. The name is inspired by the stop-loss order in finance: StopLoss ends a run early when the run is likely to fail, which saves resources. Final outcomes label earlier local windows, so a fine-tuned language model can score the most recent tool steps in a single forward pass, and a threshold calibrated on successful runs turns that score into an abort decision without changing the executor. Trained on GPT-family SWE-rebench trajectories and evaluated on SWE-bench Verified and a SWE-bench Pro subset with GPT and Claude executors, StopLoss is compared against six general-purpose judges reading identical windows. Outcome supervision lifts failure prediction from near chance to a useful signal at the first check, at one to two orders of magnitude lower cost per check than any tested judge. This translates into savings: relative to completing every task, StopLoss lowers cost per retained solve by 4.5% on Verified while preserving 99% of successful runs, and by up to 31% on the costlier Pro subset, reaching 48% with a Qwen3-8B backbone, and in all four settings its cost per retained solve is below that of every judge policy. Outcome-trained small monitors can make failure recognition cheap enough for early stopping to pay for itself.

```bibtex
@article{liang2026stoploss,
  title={{StopLoss: Teaching Agents to Predict Failure and Stop Early}},
  author={Jiarong Liang and Xueguang Ma and Dongfu Jiang and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.25525},
  year={2026},
  eprint={2610.25525},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.25525},
  url={https://arxiv.org/abs/2610.25525}
}
```

---

<a id="zhao2026harnessing"></a>
### Harnessing LLMs as Agents: What Does It Cost?

- **Citekey:** `zhao2026harnessing`
- **Authors (5):** Zelin Zhao, Xinyu Guo, Jingyuan Zhang, Yuxuan Zhang, Yongxin Chen
- **Published / Year:** 2026-10-01 (2026)
- **Venue:** arXiv preprint arXiv:2610.02488
- **arXiv Categories:** `cs.LG`
- **DOI:** [`10.48550/arxiv.2610.02488`](https://doi.org/10.48550/arxiv.2610.02488)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `agent harness theory`, `computational cost`, `red-blue pebbling`, `memory access bounds`, `optimal checkpointing`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhao2026harnessing.html) · [arXiv:2610.02488](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf)

**TL;DR:** Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses.

**Abstract:**

Language-model agents increasingly rely on harnesses that manage bounded context, persistent memory, tools, verification, and repeated execution, yet existing notions of model capability do not quantify the computational resources these mechanisms consume. We introduce the Language Model Agent Machine (LAM), a resource-bounded abstraction that fixes the underlying semantic model while explicitly charging harness-level resources. We establish four classes of results. Communication: LAM execution is instancewise equivalent to red–blue pebbling under simultaneous call–transfer budgets, transferring classical I/O lower bounds to context–memory traffic. Access: memory interfaces induce asymptotic separations, including a $Θ(n)$ gap between random and non-speculative sequential access on pointer chasing. Recomputation: bit-reversal DAGs require $Θ(n^2/(C+S)+n)$ model calls with context capacity C and persistent-memory capacity S, quantifying when stored intermediate state avoids repeated semantic computation. Reliability: we derive tight stage-local sampling bounds, exact imperfect-verification costs, and a Young–Daly-type checkpoint law with a closed-form optimal verification interval. Controlled and held-out experiments on GPT-6 Astra test communication and reliability predictions, including checkpoint optima, policy selection under programmatic checking, and tradeoffs among call granularity, logical input traffic, and reliability on chained MATH tasks. Together, these results provide a resource theory for the computational cost of language-model agent harnesses.

```bibtex
@article{zhao2026harnessing,
  title={{Harnessing LLMs as Agents: What Does It Cost?}},
  author={Zelin Zhao and Xinyu Guo and Jingyuan Zhang and Yuxuan Zhang and Yongxin Chen},
  journal={arXiv preprint arXiv:2610.02488},
  year={2026},
  eprint={2610.02488},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  doi={10.48550/arxiv.2610.02488},
  url={https://arxiv.org/abs/2610.02488}
}
```

---

<a id="du2026rsi"></a>
### RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement

- **Citekey:** `du2026rsi`
- **Authors (13):** Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, Jiajun Wang, Sijie Chen, Zehui Liu, Yuxin Zhang, Weicheng Gu, Julian Zhang, Zixing Lei, Siheng Chen
- **Published / Year:** 2026-09-28 (2026)
- **Venue:** arXiv preprint arXiv:2609.35561
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.35561`](https://doi.org/10.48550/arxiv.2609.35561)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Scientific & Academic AI](./scientific-academic-ai.md)
- **Keywords:** `recursive self-improvement`, `autonomous post-training`, `Experiment OS`, `research DAG`, `anti-hacking`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/du2026rsi.html) · [arXiv:2609.35561](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [arXiv HTML](https://arxiv.org/html/2609.35561) · [Code Repository](https://github.com/DorothyDUUU/RSI-Master)

**TL;DR:** Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training.

**Abstract:**

Recursive self-improvement (RSI) seeks to enable AI systems to participate in improving their own capabilities. A concrete pathway is autonomous model development, where agents iteratively explore post-training strategies to improve a base model. This setting faces two challenges: agents may exploit open-ended experimental actions through hacking, and repeated experimentation may lead to strategy lock-in, where an early direction is refined rather than reconsidered. We introduce RSI-Master, which addresses the two challenges at two levels: regularize step-wise actions, avoiding hacking behaviors, and promote well-structured exploration of research directions, avoiding strategy lock-in. RSI-Master consists of an Experiment OS, which enables regularized experimental actions and maintains persistent, traceable experimental records, and Reviewer-Guided Research Orchestration, which organizes Workers and Reviewers in a dynamically growing research DAG. Workers explore diverse research directions and Reviewers compare evidence across related experiments for subsequent explorations. On PostTrainBench with Qwen3-4B-Base, it averages 54.49 versus 46.53 for the strongest agent baseline, with a 0.0% hacking rate. Scaling to 35B model, RSI-Master surpasses the human-developed Instruct model on LiveCodeBench-v6 (41.21 vs. 37.36) and SciCode, and reaches a nonzero score on HorizonMath, a benchmark of unsolved research problems on which most frontier models score near zero.

```bibtex
@article{du2026rsi,
  title={{RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement}},
  author={Yaxin Du and Xiyuan Yang and Zhifan Zhou and Yujie Ge and Cheng Wang and Jiajun Wang and Sijie Chen and Zehui Liu and Yuxin Zhang and Weicheng Gu and Julian Zhang and Zixing Lei and Siheng Chen},
  journal={arXiv preprint arXiv:2609.35561},
  year={2026},
  eprint={2609.35561},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.35561},
  url={https://arxiv.org/abs/2609.35561}
}
```

---

<a id="zhang2026self"></a>
### Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization

- **Citekey:** `zhang2026self`
- **Authors (7):** Xuanqi Zhang, Ruinan Jin, Running Yang, Yuxuan Zhang, Minghui Chen, Wenlong Deng, Xiaoxiao Li
- **Published / Year:** 2026-09-28 (2026)
- **Venue:** arXiv preprint arXiv:2609.34151
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.34151`](https://doi.org/10.48550/arxiv.2609.34151)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `tool-space optimization`, `likelihood-guided scoring`, `self-evolving agents`, `tool selection`, `context reduction`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026self.html) · [arXiv:2609.34151](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [arXiv HTML](https://arxiv.org/html/2609.34151)

**TL;DR:** Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces.

**Abstract:**

Self-evolving agents can continually improve their behavior, while tools define the executable action space through which they interact with the environment. However, exposing the full tool library to model introduces substantial irrelevant context and can impair tool-use decisions. We study tool-space self-evolution, where each recurring task type maintains a persistent tool space which is constructed from accumulated output experience. We identify three limitations of existing methods: (1) output-unaware selection: they rely primarily on tool descriptions or model priors rather than observed tool outputs; (2) statelessness across request: they select tools independently for each request without consolidating prior output experience into persistent task-specific state; (3) inference cost: they repeatedly search, rank, or reason over candidate tools for subsequent requests of the same task. We address these limitations through output-aware tool scoring, persistent task-specific tool spaces, amortized tool selection, and reusable configurations across models. We introduce LOTS (Likelihood-Only Tool Scoring), which evolves an agent's tool space from accumulated output experience while keeping model parameters fixed. After each request, LOTS holds the model's generated answer and estimates each tool's contribution by measuring how much the answer likelihood changes when its observed output is removed. These contributions are aggregated within each recurring task to rank tools and update its persistent space. Across three benchmarks, LOTS improves task performance while substantially reducing tool context. More importantly, sequential experiments demonstrate that task-specific spaces persist and continue to improve over time, while cross-model experiments show that learned configurations transfer across different models.

```bibtex
@article{zhang2026self,
  title={{Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization}},
  author={Xuanqi Zhang and Ruinan Jin and Running Yang and Yuxuan Zhang and Minghui Chen and Wenlong Deng and Xiaoxiao Li},
  journal={arXiv preprint arXiv:2609.34151},
  year={2026},
  eprint={2609.34151},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.34151},
  url={https://arxiv.org/abs/2609.34151}
}
```

---

<a id="wu2026modularrsi"></a>
### ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement

- **Citekey:** `wu2026modularrsi`
- **Authors (15):** Siwei Wu, Jincheng Ren, Yizhi Li, Haau-Sing Li, Chengran Yang, Xudong Ma, Yuxuan Zhang, Weicheng Gu, Jian Yang, Riza Batista-Navarro, Chuanyi Zhang, Xianglong Liu, Ming Zhou, Bryan Dai, Chenghua Lin
- **Published / Year:** 2026-09-14 (2026)
- **Venue:** arXiv preprint arXiv:2609.14857
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2609.14857`](https://doi.org/10.48550/arxiv.2609.14857)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `recursive self-improvement`, `agent harness evolution`, `modular decomposition`, `contrastive trajectory analysis`, `benchmark-disjoint evolution`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wu2026modularrsi.html) · [arXiv:2609.14857](https://arxiv.org/abs/2609.14857) · [PDF](https://arxiv.org/pdf/2609.14857.pdf) · [arXiv HTML](https://arxiv.org/html/2609.14857) · [Code Repository](https://github.com/IQuestLab/ModularRSI)

**TL;DR:** Presents ModularRSI, a benchmark-disjoint contrastive framework that decomposes an agent harness into five functional modules, evolves each independently on 2,000 external tasks, and integrates them for generalizable cross-model gains.

**Abstract:**

Recent work extends recursive self-improvement (RSI) to agent harnesses for long-horizon coding and terminal tasks, enabling agents to improve execution mechanisms from experience. However, generalizable harness RSI remains challenging. First, evolving harnesses on evaluation benchmarks or their subsets makes it difficult to distinguish reusable improvements from benchmark-specific adaptation. Second, single-trajectory updates can conflate systematic harness deficiencies with instance-specific reasoning and solution details, producing modifications that transfer poorly to unseen tasks. Third, localizing recurring behavioral deficiencies within monolithic harnesses is difficult, while whole-harness optimization can entangle unrelated mechanisms and complicate attribution and validation. We propose ModularRSI, a benchmark-disjoint, contrastive, and modular framework for generalizable harness evolution. ModularRSI contrasts successful and failed trajectories for the same task and aggregates evidence across tasks to identify recurring behavioral deficiencies. It decomposes the evolvable harness into five functional modules: Agent Loop, Tool Use, Observation Management, Context Management, and Task Completion Detection. Each module evolves independently within a restricted modification scope, followed by an integration stage that combines the evolved modules into a unified harness and resolves potential conflicts. To support benchmark-disjoint evolution, we curate 2,000 executable evolution tasks from external sources that are disjoint from downstream evaluation benchmarks. Experiments on TB2.0 and SWE-Bench Verified show consistent improvements on unseen in-domain and cross-domain tasks, with the evolved harness also transferring across different foundation models.

```bibtex
@article{wu2026modularrsi,
  title={{ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement}},
  author={Siwei Wu and Jincheng Ren and Yizhi Li and Haau-Sing Li and Chengran Yang and Xudong Ma and Yuxuan Zhang and Weicheng Gu and Jian Yang and Riza Batista-Navarro and Chuanyi Zhang and Xianglong Liu and Ming Zhou and Bryan Dai and Chenghua Lin},
  journal={arXiv preprint arXiv:2609.14857},
  year={2026},
  eprint={2609.14857},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2609.14857},
  url={https://arxiv.org/abs/2609.14857}
}
```

---

<a id="wu2026harnessdev"></a>
### HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?

- **Citekey:** `wu2026harnessdev`
- **Authors (19):** Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Xinping Lei, Qingshui Gu, Yuxuan Zhang, Zexuan Wang, Chen He, Chen Huang, Maojia Song, Zhiyuan Zeng, Shaowen Wang, Jinkai Liu, Yunfeng Shi, Jiaheng Liu, Shen Yan, Wenhao Huang, Ge Zhang, Wenxuan Zhang
- **Published / Year:** 2026-09-01 (2026)
- **Venue:** arXiv preprint arXiv:2609.01437
- **arXiv Categories:** `cs.SE`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2609.01437`](https://doi.org/10.48550/arxiv.2609.01437)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `agent harness creation`, `harness evolution`, `infrastructure benchmark`, `held-out transfer`, `execution efficiency`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wu2026harnessdev.html) · [arXiv:2609.01437](https://arxiv.org/abs/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437.pdf) · [arXiv HTML](https://arxiv.org/html/2609.01437) · [Project Page](https://self-developing-agents.github.io/)

**TL;DR:** Introduces HarnessDev, a benchmark shifting evaluation from task outputs to runnable infrastructure by testing whether LLMs can create and iteratively evolve agent harnesses across four domains and 2,207 downstream instances.

**Abstract:**

As agents move from research prototypes to deployed tools, their capability increasingly depends on model-external execution infrastructure, commonly termed the agent harness. Changing this harness while holding model weights fixed can substantially alter task performance. Current agent evaluations typically report downstream performance under a chosen harness, leaving a model's ability to develop the harness itself comparatively underexplored. We introduce HarnessDev, a benchmark that shifts the unit of evaluation from task outputs to runnable infrastructure. HarnessDev covers two stages. In Creation, the agent starts from a minimal seed and a small number of cases, then builds a complete execution system. In Evolution, it starts from its own created harness and iteratively revises it using downstream execution feedback, with the goal of improving benchmark performance. We then evaluate each constructed harness on capability (task success on held-out benchmarks) and efficiency (execution-token cost). The reported Creation results cover six creator LLMs, four domains, and five downstream benchmarks totaling 2,207 unique downstream instances, with hidden evaluation tasks withheld from development. We find that generated harnesses remain substantially behind mature human-engineered references on code and on search and research, while matching or exceeding the selected references on writing and machine-learning experimentation, with large variation in execution cost. Evolution produces some performance gains, but they are unstable and transfer only partially to held-out tasks. Experiments with a fixed runtime model further show that the gains depend strongly on the model executing the harness, indicating limited transfer across models.

```bibtex
@article{wu2026harnessdev,
  title={{HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?}},
  author={Yuhao Wu and Jingyuan Zhang and Jiajun Shi and Xinping Lei and Qingshui Gu and Yuxuan Zhang and Zexuan Wang and Chen He and Chen Huang and Maojia Song and Zhiyuan Zeng and Shaowen Wang and Jinkai Liu and Yunfeng Shi and Jiaheng Liu and Shen Yan and Wenhao Huang and Ge Zhang and Wenxuan Zhang},
  journal={arXiv preprint arXiv:2609.01437},
  year={2026},
  eprint={2609.01437},
  archivePrefix={arXiv},
  primaryClass={cs.SE},
  doi={10.48550/arxiv.2609.01437},
  url={https://arxiv.org/abs/2609.01437}
}
```

---

<a id="song2026dr"></a>
### Dr. Claw: An AI Scientist Workspace for Vibe Research

- **Citekey:** `song2026dr`
- **Authors (13):** Dingjie Song, Hanrong Zhang, Dawei Liu, Yixin Liu, Zongxia Li, Zhengqing Yuan, Siqi Zhang, Henry Peng Zou, Zhiling Yan, Yuxuan Zhang, Yanfang Ye, Philip S. Yu, Lichao Sun
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** EMNLP 2026 (System Demonstrations)
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.CV`, `cs.LG`
- **DOI:** [`10.18653/2026.emnlp-demos.82`](https://doi.org/10.18653/2026.emnlp-demos.82)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `AI scientist workspace`, `human-in-the-loop research`, `auditable workflows`, `skill library`, `coding-agent orchestration`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/song2026dr.html) · [arXiv:2609.00365](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [arXiv HTML](https://arxiv.org/html/2609.00365) · [Code Repository](https://github.com/OpenLAIR/dr-claw) · [Project Page](https://openlair.github.io/dr-claw/)

**TL;DR:** Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research.

**Abstract:**

Command-line coding agents (e.g., Claude Code, Gemini CLI) can already read and write files and sustain long sessions, yet end-to-end research still fragments across chat tools, IDEs, terminals, and writing environments, and the decisions that make it auditable are rarely preserved. We present Dr. Claw, an open-source workspace that wraps existing coding-agent executors in a controllable and auditable human-in-the-loop workflow rather than introducing another autonomous agent. Persistent state objects, a reusable skill library, and multi-executor coordination link human decisions to AI execution, turning planning, execution, and writing into one traceable, recoverable loop. We demonstrate Dr. Claw through an interactive three-view scenario and a failure-recovery walkthrough, and evaluate it against a bare command-line agent sharing the same backend executor, so the comparison contrasts the whole orchestration layer (task graph, state objects, and skill library) with the agent it wraps. Holding the executor fixed, Dr. Claw scores higher on research completeness while persisting an auditable, recoverable process trail. Demo access: repository https://github.com/OpenLAIR/dr-claw, released under AGPL-3.0 with GPL-3.0 upstream components.

```bibtex
@inproceedings{song2026dr,
  title={{Dr. Claw: An AI Scientist Workspace for Vibe Research}},
  author={Dingjie Song and Hanrong Zhang and Dawei Liu and Yixin Liu and Zongxia Li and Zhengqing Yuan and Siqi Zhang and Henry Peng Zou and Zhiling Yan and Yuxuan Zhang and Yanfang Ye and Philip S. Yu and Lichao Sun},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing: System Demonstrations},
  pages={868--879},
  year={2026},
  eprint={2609.00365},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.18653/2026.emnlp-demos.82},
  url={https://aclanthology.org/2026.emnlp-demos.82/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="wu2026aspire"></a>
### Aspire: Can Models Self-Evolve from Vague Goals?

- **Citekey:** `wu2026aspire`
- **Authors (21):** Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Yuxuan Zhang, Xinping Lei, Junting Zhou, Zexuan Wang, Yuchen Wu, Huan Zhou, Duo Wang, Yinzhu Piao, Yongchang Peng, Yunfeng Shi, Jin Chen, Zuo Wang, Jinkai Liu, Jiaheng Liu, Wenxuan Zhang, Shen Yan, Wenhao Huang, Ge Zhang
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** arXiv preprint arXiv:2608.31111
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2608.31111`](https://doi.org/10.48550/arxiv.2608.31111)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `vague-goal self-evolution`, `weight evolution`, `harness evolution`, `hidden evaluation`, `autonomous learning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wu2026aspire.html) · [arXiv:2608.31111](https://arxiv.org/abs/2608.31111) · [PDF](https://arxiv.org/pdf/2608.31111.pdf) · [arXiv HTML](https://arxiv.org/html/2608.31111) · [Project Page](https://self-developing-agents.github.io/)

**TL;DR:** Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items across six natural-language capability goals testing whether models can self-evolve weights and harnesses from vague goals alone.

**Abstract:**

Many important forms of human learning begin with a vague goal, such as "become a better physicist" or "improve at research." Learners must interpret the goal, identify capability gaps, decide how to learn, and determine whether they have actually improved. In contrast, existing work on LLM self-evolution typically begins with tasks and evaluation metrics specified by humans, reducing self-evolution to optimizing an explicit objective rather than deciding what and how to learn. We introduce ASPIRE, a benchmark for vague-goal-driven self-evolution. ASPIRE provides only a natural-language capability goal while downstream evaluation tasks remain hidden. The agent must operationalize the goal by choosing data and update methods, constructing training and validation signals, and deciding when to evaluate. ASPIRE supports both model-weight and agent-harness evolution in a unified interactive environment and evaluates the resulting systems on a hidden, expert-authored set of 520 items spanning six goals. Our experiments show that vague goals redirect search effort toward goal interpretation. Current agents routinely complete training and harness-editing loops, but weight-level gains remain sparse and unstable, and the strongest evolved harness remains below the engineered Qwen-Agent reference. Agents often train on mismatched data and trust narrow self-evaluations, so local gains fail to transfer to hidden evaluation and continued search and training can erase earlier improvements.

```bibtex
@article{wu2026aspire,
  title={{Aspire: Can Models Self-Evolve from Vague Goals?}},
  author={Yuhao Wu and Jingyuan Zhang and Jiajun Shi and Yuxuan Zhang and Xinping Lei and Junting Zhou and Zexuan Wang and Yuchen Wu and Huan Zhou and Duo Wang and Yinzhu Piao and Yongchang Peng and Yunfeng Shi and Jin Chen and Zuo Wang and Jinkai Liu and Jiaheng Liu and Wenxuan Zhang and Shen Yan and Wenhao Huang and Ge Zhang},
  journal={arXiv preprint arXiv:2608.31111},
  year={2026},
  eprint={2608.31111},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2608.31111},
  url={https://arxiv.org/abs/2608.31111}
}
```

---

<a id="shi2026s3gym"></a>
### S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?

- **Citekey:** `shi2026s3gym`
- **Authors (21):** Jiajun Shi, Siyuan Tao, Yuhao Wu, Zexuan Wang, Jingyuan Zhang, Jiaheng Liu, Xinping Lei, Xinrong Zhang, Siyuan Fang, Zhewen Tan, Tianle Cai, Junhao Fang, Jiameng Huang, Yueyang Wang, Jinkai Liu, Yuxuan Zhang, Jian Yang, Zhoujun Li, Shen Yan, Wenhao Huang, Ge Zhang
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** arXiv preprint arXiv:2608.31100
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2608.31100`](https://doi.org/10.48550/arxiv.2608.31100)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `self-testing`, `self-judging`, `self-improvement`, `interactive text games`, `experience utilization`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/shi2026s3gym.html) · [arXiv:2608.31100](https://arxiv.org/abs/2608.31100) · [PDF](https://arxiv.org/pdf/2608.31100.pdf) · [arXiv HTML](https://arxiv.org/html/2608.31100) · [Project Page](https://self-developing-agents.github.io/)

**TL;DR:** Introduces S3Gym, an interactive benchmark across seven text-based games with executable verifiers diagnosing how effectively LLMs convert self-testing and self-judging into held-out self-improvement via ICL, memory, or training.

**Abstract:**

Large language models (LLMs) increasingly interact with external environments and accumulate substantial behavioral experience, yet existing agent benchmarks largely evaluate them as fixed policies. It therefore remains unclear whether an agent can actively test its behavior, judge the resulting experience, and use that experience to improve future decisions. We introduce S3Gym, an interactive benchmark for evaluating LLM self-improvement through three coupled capabilities: Self-Testing, Self-Judging, and Self-Improvement. S3Gym separates permissive exploration from strict held-out evaluation and instantiates this protocol in seven text-based games with executable environment verifiers. We evaluate three pathways for incorporating interaction experience: direct History ICL, score-conditioned Summary Memory, and parameter Training. Our experiments reveal that self-improvement is neither automatic nor uniform. Context-level experience improves performance for several model–game pairs, but the most effective pathway depends strongly on the task structure: summaries are beneficial when experience can be compressed into reusable strategic rules, yet often underperform raw history when success depends on precise, state-contingent information. Parameter training produces substantial gains on some tasks, but also exhibits unstable improvement and severe negative transfer on others. These findings show that recognizing successful actions is insufficient; agents must also transform feedback into executable and transferable policies. S3Gym provides a unified framework for diagnosing this process and identifying the bottlenecks that prevent agents from translating interaction experience into reliable self-improvement.

```bibtex
@article{shi2026s3gym,
  title={{S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?}},
  author={Jiajun Shi and Siyuan Tao and Yuhao Wu and Zexuan Wang and Jingyuan Zhang and Jiaheng Liu and Xinping Lei and Xinrong Zhang and Siyuan Fang and Zhewen Tan and Tianle Cai and Junhao Fang and Jiameng Huang and Yueyang Wang and Jinkai Liu and Yuxuan Zhang and Jian Yang and Zhoujun Li and Shen Yan and Wenhao Huang and Ge Zhang},
  journal={arXiv preprint arXiv:2608.31100},
  year={2026},
  eprint={2608.31100},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2608.31100},
  url={https://arxiv.org/abs/2608.31100}
}
```

---

<a id="wu2026webworld"></a>
### WebWorld: The Browser as a World Model for Self-Improving Web Code

- **Citekey:** `wu2026webworld`
- **Authors (10):** Jiajun Wu, Jian Yang, Yaxin Du, Wei Zhang, Haowen Wang, Junhang Cheng, Yuxuan Zhang, Tuney Zheng, Xianglong Liu, Ming Zhou
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** EMNLP 2026
- **arXiv Categories:** `cs.CL`, `cs.SE`
- **DOI:** [`10.18653/2026.emnlp-main.612`](https://doi.org/10.18653/2026.emnlp-main.612)
- **Topics:** [GUI & Web Agents](./gui-web-agents.md), [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `browser world model`, `web code generation`, `VLM self-improvement`, `interaction contracts`, `certified SFT`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wu2026webworld.html) · [arXiv:2608.30530](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [arXiv HTML](https://arxiv.org/html/2608.30530) · [Project Page](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld)

**TL;DR:** Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision.

**Abstract:**

VLM-driven self-improvement of web code has a structural flaw: the model that proposes the repair is the model that judges it, and visual plausibility under that judge is a poor proxy for whether the page actually works. What the loop is missing is a counterparty the VLM cannot fool, and the browser already is that counterparty: a deterministic, executable simulator of how an HTML artifact behaves under user actions, and in everything but name a world model for web code. We present WebWorld, the interface that lets a VLM prior interact with this browser-as-world-model autonomously and decides which interactions become supervision. Each round, the VLM emits a critique that the planner compiles into a typed interaction contract; the browser re-executes the candidate and issues an acceptance certificate only when both target progress and preservation of every previously verified capability hold; certified transitions accumulate as a quality ratchet that is the only thing the SFT export ever sees. Under matched training, WebWorld-27B improves Raw-27B by 5.3 points on HTMLBench-400 and 14.9 points on MiniAppBench-Val, and reaches the level of strong frontier systems such as Kimi-K2.6 and GPT-5.4 on interactive HTML generation. Equal-size ablations show that browser-backed admission carries the gain: without the certificate, the matched 9B lift nearly disappears.

```bibtex
@inproceedings{wu2026webworld,
  title={{WebWorld: The Browser as a World Model for Self-Improving Web Code}},
  author={Jiajun Wu and Jian Yang and Yaxin Du and Wei Zhang and Haowen Wang and Junhang Cheng and Yuxuan Zhang and Tuney Zheng and Xianglong Liu and Ming Zhou},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={14080--14102},
  year={2026},
  eprint={2608.30530},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.18653/2026.emnlp-main.612},
  url={https://aclanthology.org/2026.emnlp-main.612/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="fan2026medclaw"></a>
### MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning

- **Citekey:** `fan2026medclaw`
- **Authors (13):** Yingying Fan, Penghui Du, Leyan Zhu, Runze He, Zimeng Wu, Yuxuan Zhang, Liang Chen, Jiahao Xie, Jiangtang Wang, Shuai Shao, Anchao Yang, Yutong Bai, Yan Wang
- **Published / Year:** 2026-08-14 (2026)
- **Venue:** arXiv preprint arXiv:2608.14015
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.48550/arxiv.2608.14015`](https://doi.org/10.48550/arxiv.2608.14015)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md), [Self-Evolving Agents](./self-evolving-agents.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `surgical video reasoning`, `agent harness`, `heuristic skill distillation`, `long-horizon video`, `MedClawBench`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/fan2026medclaw.html) · [arXiv:2608.14015](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [arXiv HTML](https://arxiv.org/html/2608.14015) · [Project Page](https://fyycs.github.io/medclaw/)

**TL;DR:** Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions.

**Abstract:**

Understanding tens-of-minutes surgical videos requires long-horizon temporal reasoning, answering what happens before, after, or across stages of a procedure by grounding the question in visual evidence spread across time. Existing approaches handle this poorly: a one-shot vision-language model (VLM) compresses the whole procedure to fit its context window and loses the detail a "before" or "after" question depends on, while video agents that train the model where to look are data-hungry and transfer poorly to out-of-domain surgery. We build an agent harness that separates reasoning from perception and improves by evolving context rather than optimizing weights. A text-only orchestrator plans which evidence to gather and issues an auditable sequence of tool calls, while frozen vision-language sub-agents execute each call over the pixels, viewing, cropping, inspecting frames, and retrieving external knowledge. We further propose a gradient-free, reward-gated Heuristic Skill Distillation loop that mines the agent's own low-scoring traces and keeps a candidate skill only when it raises a validation reward, yielding reusable retrieval skills, notably directed re-look. Growing an external skill library rather than tuning weights, the loop adapts from only about 100 labeled examples, far fewer than supervised or reinforcement fine-tuning requires. To evaluate this agent, we introduce MedClawBench, a de-leaked, doctor-grounded benchmark of 1,123 questions over self-built long neurosurgery recordings and a held-out public lecture-video test split. Across both datasets and all four evaluation dimensions, our agent consistently outperforms one-shot VLMs and general video-agent frameworks, with the largest gains on the long, out-of-domain neurosurgery videos. Project page: https://fyycs.github.io/medclaw/.

```bibtex
@article{fan2026medclaw,
  title={{MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning}},
  author={Yingying Fan and Penghui Du and Leyan Zhu and Runze He and Zimeng Wu and Yuxuan Zhang and Liang Chen and Jiahao Xie and Jiangtang Wang and Shuai Shao and Anchao Yang and Yutong Bai and Yan Wang},
  journal={arXiv preprint arXiv:2608.14015},
  year={2026},
  eprint={2608.14015},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2608.14015},
  url={https://arxiv.org/abs/2608.14015}
}
```

---

<a id="wang2026function"></a>
### Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models

- **Citekey:** `wang2026function`
- **Authors (8):** Yubo Wang, Jiarong Liang, Yuxuan Zhang, Xuye Liu, Cong Wei, Yuyu Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-07-14 (2026)
- **Venue:** arXiv preprint arXiv:2607.12463
- **arXiv Categories:** `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2607.12463`](https://doi.org/10.48550/arxiv.2607.12463)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `coding agents`, `mid-training`, `fill-in-the-middle`, `program dependency graph`, `capability preservation`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026function.html) · [arXiv:2607.12463](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [arXiv HTML](https://arxiv.org/html/2607.12463) · [Code Repository](https://github.com/TIGER-AI-Lab/FIM-Midtraining)

**TL;DR:** Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion.

**Abstract:**

Coding agents must integrate external tool returns into ongoing reasoning - a capability that standard left-to-right pretraining on code exposes only in its forward direction. We observe that the action-observation-continuation loop of a coding agent is structurally isomorphic to a function call site, where a caller binds arguments, a callee returns a value computed elsewhere, and downstream code consumes that value. This conditioning structure exists at internet scale in ordinary code. We exploit it through function-aware fill-in-the-middle (FIM) mid-training: a self-supervised objective that masks functions selected via program dependency graph analysis and a complexity-inferability double criterion. We mid-train Qwen2.5-Coder-Instruct (7B/14B) and Qwen3-8B on a 2.6B-token decontaminated corpus drawn from 968 GitHub repositories, then apply existing agentic post-training pipelines. Mid-training improves SWE-Bench-Verified by +2.8/+3.0 at 7B/14B and by +3.2 on Qwen3-8B; SWE-Bench-Lite gains are +3.7/+4.0/+5.4 on the same models. The improvement holds across two post-training pipelines (R2E-Gym, SWE-Smith) and on a non-Qwen2.5 base (Qwen3-8B with SWE-Lego). Beyond in-domain gains, mid-training also mitigates the capability erosion that agentic post-training otherwise inflicts on non-agent coding (e.g., LiveCodeBench) and non-coding tool-use benchmarks (tau-bench, BFCL): although the mid-training corpus contains Python code only, the function-call inductive bias survives post-training and yields consistent gains.

```bibtex
@article{wang2026function,
  title={{Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models}},
  author={Yubo Wang and Jiarong Liang and Yuxuan Zhang and Xuye Liu and Cong Wei and Yuyu Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2607.12463},
  year={2026},
  eprint={2607.12463},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2607.12463},
  url={https://arxiv.org/abs/2607.12463}
}
```

---

<a id="zhangrewardharness"></a>
### RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations

- **Citekey:** `zhangrewardharness`
- **Authors (13):** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R Allen
- **Published / Year:** 2026-07-08 (2026)
- **Venue:** COLM 2026
- **DOI:** [`10.52202/087202-0626`](https://doi.org/10.52202/087202-0626)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `agentic reward modeling`, `instruction-guided image editing`, `few-shot preference learning`, `context evolution`, `COLM 2026`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhangrewardharness.html) · [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code Repository](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project Page](https://rewardharness.com/)

**TL;DR:** Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations.

**Abstract:**

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines the library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Project page: https://rewardharness.com/

```bibtex
@inproceedings{zhangrewardharness,
  title={{RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations}},
  author={Yuxuan Zhang and Cong Wei and Penghui Du and Bo Li and Huaisong Zhang and Songcheng Cai and Yubo Wang and Dongfu Jiang and Yuyu Zhang and Changqian Yu and Ping Nie and Wenhu Chen and Kelsey R Allen},
  booktitle={Third Annual Conference on Language Modeling (COLM 2026)},
  pages={18849--18866},
  year={2026},
  doi={10.52202/087202-0626},
  url={https://doi.org/10.52202/087202-0626},
  publisher={COLM (Conference on Language Modeling)}
}
```

---

<a id="yan2026openskill"></a>
### OpenSkill: Open-World Self-Evolution for LLM Agents

- **Citekey:** `yan2026openskill`
- **Authors (11):** Zhiling Yan, Dingjie Song, Hanrong Zhang, Wei Liang, Yuxuan Zhang, Yutong Dai, Lifang He, Philip S. Yu, Ran Xu, Xiang Li, Lichao Sun
- **Published / Year:** 2026-06-04 (2026)
- **Venue:** EMNLP 2026
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.LG`
- **DOI:** [`10.18653/2026.emnlp-main.1118`](https://doi.org/10.18653/2026.emnlp-main.1118)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `open-world self-evolution`, `skill synthesis`, `self-built verifiers`, `zero target supervision`, `transferable skills`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yan2026openskill.html) · [arXiv:2606.06741](https://arxiv.org/abs/2606.06741) · [PDF](https://arxiv.org/pdf/2606.06741.pdf) · [arXiv HTML](https://arxiv.org/html/2606.06741) · [Code Repository](https://github.com/OpenLAIR/OpenSkill) · [Project Page](https://openlair.github.io/openskill/)

**TL;DR:** Presents OpenSkill, an open-world self-evolution framework that extracts grounded knowledge and verification anchors from docs, repos, and the web to synthesize and refine transferable agent skills without target-task supervision.

**Abstract:**

Self-evolving agents requires adaptation after deployment, but existing approaches assume a usable learning loop, such as curated skills, successful trajectories, or verifier signals. Real open-world deployments may provide none of these, offering only a task prompt. In this work, we study open-world self-evolution, where an agent must build both its skills and its own verification signals from scratch, using open-world resources but no target-task supervision. We propose OpenSkill, a framework that bootstraps this loop: it acquires grounded knowledge and verification anchors from documentation, repositories, and the web, synthesizes them into transferable skills, and refines those skills against self-built virtual tasks grounded in the anchors rather than in target answers. The open world thus supplies both the knowledge to be learned and a supervision-independent practice environment, with target-task supervision reserved for final evaluation. Across three benchmarks and two target agents, OpenSkill attains the best automated pass rate while satisfying the no-supervision constraint. Analysis shows its skills transfer across models without model-specific adaptation, and its self-built verifier aligns with ground-truth outcomes despite never accessing them.

```bibtex
@inproceedings{yan2026openskill,
  title={{OpenSkill: Open-World Self-Evolution for LLM Agents}},
  author={Zhiling Yan and Dingjie Song and Hanrong Zhang and Wei Liang and Yuxuan Zhang and Yutong Dai and Lifang He and Philip S. Yu and Ran Xu and Xiang Li and Lichao Sun},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={25602--25618},
  year={2026},
  eprint={2606.06741},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.18653/2026.emnlp-main.1118},
  url={https://aclanthology.org/2026.emnlp-main.1118/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="zhang2026rewardharness"></a>
### RewardHarness: Self-Evolving Agentic Post-Training

- **Citekey:** `zhang2026rewardharness`
- **Authors (14):** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Junwen Miao, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R. Allen
- **Published / Year:** 2026-05-09 (2026)
- **Venue:** arXiv preprint arXiv:2605.08703
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.CV`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2605.08703`](https://doi.org/10.48550/arxiv.2605.08703)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `agentic reward modeling`, `context evolution`, `instruction-guided image editing`, `FlowGRPO`, `few-shot preference alignment`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) · [arXiv:2605.08703](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [arXiv HTML](https://arxiv.org/html/2605.08703) · [Code Repository](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project Page](https://rewardharness.com)

**TL;DR:** Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing.

**Abstract:**

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a training-free, self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines its library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Code and model are available at the project page: https://rewardharness.com/

```bibtex
@article{zhang2026rewardharness,
  title={{RewardHarness: Self-Evolving Agentic Post-Training}},
  author={Yuxuan Zhang and Cong Wei and Penghui Du and Bo Li and Junwen Miao and Huaisong Zhang and Songcheng Cai and Yubo Wang and Dongfu Jiang and Yuyu Zhang and Changqian Yu and Ping Nie and Wenhu Chen and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2605.08703},
  year={2026},
  eprint={2605.08703},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2605.08703},
  url={https://arxiv.org/abs/2605.08703}
}
```

---

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (15 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
