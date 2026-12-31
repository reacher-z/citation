[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/agent-benchmarks.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Agent Benchmarks & Real-World Evaluation

> Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.

**Topic Slug:** `agent-benchmarks` · **Papers:** 15 · **Year Span:** 2025–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Evaluating large language model (LLM) agents requires moving beyond static question answering toward realistic, verifiable, long-horizon tasks. Research in this theme introduces expert-reviewed and market-validated benchmarks spanning browser-based website reconstruction, everyday online tasks across live web platforms, professional computer-use workflows, structured format generation, real-life consultation, deep research report synthesis, and interactive evaluation of agent harness creation and self-evolution.

Across these evaluations, a recurring empirical finding emerges: frontier models frequently achieve strong partial progress on isolated sub-steps yet struggle with end-to-end state persistence, implicit user constraints, complex multi-step execution, and reliable self-correction. Together, these benchmarks provide rigorous, auditable testbeds for tracking practical agent reliability.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[RSIBench: Can AI Agents Improve Their Own Harnesses?](#zhang2026rsibench)** (`zhang2026rsibench`) | 2026-12-24 | arXiv preprint arXiv:2612.41450 | [arXiv](https://arxiv.org/abs/2612.41450) · [PDF](https://arxiv.org/pdf/2612.41450.pdf) · [Code](https://github.com/AgentExams/RSIBench) · [Project](https://rsigym.org/) · [Page](https://yuxuan.world/citation/papers/zhang2026rsibench.html) | Introduces RSIBench, a 100-task benchmark across Terminal, Environment Learning, Software Engineering, and Science evaluating whether coding agents with fixed weights can iteratively revise their own Pi harness and generalize gains to held-out tasks. |
| 2 | **[WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](#zhang2026websitebench)** (`zhang2026websitebench`) | 2026-12-23 | arXiv preprint arXiv:2612.39766 | [arXiv](https://arxiv.org/abs/2612.39766) · [PDF](https://arxiv.org/pdf/2612.39766.pdf) · [Code](https://github.com/TIGER-AI-Lab/WebsiteBench) · [Project](https://website-bench.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026websitebench.html) | Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether AI agents can explore a website via a browser and rebuild a functional offline replica without source-code access. |
| 3 | **[LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis](#cao2026longbanana)** (`cao2026longbanana`) | 2026-11-04 | NeurIPS 2026 (Evaluations and Datasets Track) | [arXiv](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [Code](https://github.com/TIGER-AI-Lab/LongBanana) · [Project](https://long-banana.com/) · [Page](https://yuxuan.world/citation/papers/cao2026longbanana.html) | Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework. |
| 4 | **[WebHarbor: Docking Real Websites for Evolving GUI Agent Environments](#wang2026webharbor)** (`wang2026webharbor`) | 2026-11-02 | arXiv preprint arXiv:2611.03634 | [arXiv](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [Code](https://github.com/aiming-lab/WebHarbor) · [Project](https://aiming-lab.github.io/WebHarbor/) · [Page](https://yuxuan.world/citation/papers/wang2026webharbor.html) | Presents WebHarbor, a suite of 153 executable dockerized website environments with 3,518 multi-step and post-authentication tasks built via human-agent collaboration for deterministic GUI agent evaluation and RL training. |
| 5 | **[PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](#song2026premisecheck)** (`song2026premisecheck`) | 2026-10-15 | arXiv preprint arXiv:2610.21046 | [arXiv](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [Code](https://github.com/OpenLAIR/PremiseCheck) · [Project](https://openlair.github.io/premisecheck/) · [Page](https://yuxuan.world/citation/papers/song2026premisecheck.html) | Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency. |
| 6 | **[xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems](#peng2026xdailybench)** (`peng2026xdailybench`) | 2026-09-07 | arXiv preprint arXiv:2609.07784 | [arXiv](https://arxiv.org/abs/2609.07784) · [PDF](https://arxiv.org/pdf/2609.07784.pdf) · [Project](https://susan0803.github.io/xdaily/) · [Page](https://yuxuan.world/citation/papers/peng2026xdailybench.html) | Introduces xDailyBench, a 248-task benchmark across 51 real-life consultation scenarios graded with binary rubrics that exposes implicit-requirement inference as a persistent bottleneck for frontier LLMs. |
| 7 | **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](#wu2026harnessdev)** (`wu2026harnessdev`) | 2026-09-01 | arXiv preprint arXiv:2609.01437 | [arXiv](https://arxiv.org/abs/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026harnessdev.html) | Introduces HarnessDev, a benchmark shifting evaluation from task outputs to runnable infrastructure by testing whether LLMs can create and iteratively evolve agent harnesses across four domains and 2,207 downstream instances. |
| 8 | **[Aspire: Can Models Self-Evolve from Vague Goals?](#wu2026aspire)** (`wu2026aspire`) | 2026-08-31 | arXiv preprint arXiv:2608.31111 | [arXiv](https://arxiv.org/abs/2608.31111) · [PDF](https://arxiv.org/pdf/2608.31111.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026aspire.html) | Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items across six natural-language capability goals testing whether models can self-evolve weights and harnesses from vague goals alone. |
| 9 | **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](#shi2026s3gym)** (`shi2026s3gym`) | 2026-08-31 | arXiv preprint arXiv:2608.31100 | [arXiv](https://arxiv.org/abs/2608.31100) · [PDF](https://arxiv.org/pdf/2608.31100.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/shi2026s3gym.html) | Introduces S3Gym, an interactive benchmark across seven text-based games with executable verifiers diagnosing how effectively LLMs convert self-testing and self-judging into held-out self-improvement via ICL, memory, or training. |
| 10 | **[VGI-Bench: Probing Visual Intelligence in Video Generation Models](#he2026vgi)** (`he2026vgi`) | 2026-08-20 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [Code](https://github.com/hexuan21/VGI-Bench) · [Project](https://hexuan21.github.io/VGI-Bench/) · [Page](https://yuxuan.world/citation/papers/he2026vgi.html) | Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models. |
| 11 | **[StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows](#zhu2026startupbench)** (`zhu2026startupbench`) | 2026-08-18 | arXiv preprint arXiv:2608.17800 | [arXiv](https://arxiv.org/abs/2608.17800) · [PDF](https://arxiv.org/pdf/2608.17800.pdf) · [Project](https://startupbench.github.io/) · [Page](https://yuxuan.world/citation/papers/zhu2026startupbench.html) | Introduces StartupBench, an end-to-end general-purpose agent benchmark grounded in market-validated AI startup product workflows and fine-grained deliverable rubrics, where even top models complete only about 30% of tasks. |
| 12 | **[Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields](#zhu2026workflow)** (`zhu2026workflow`) | 2026-06-09 | arXiv preprint arXiv:2606.11042 | [arXiv](https://arxiv.org/abs/2606.11042) · [PDF](https://arxiv.org/pdf/2606.11042.pdf) · [Project](https://workflow-gym.github.io/) · [Page](https://yuxuan.world/citation/papers/zhu2026workflow.html) | Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks in specialized professional software environments, revealing that even the strongest models only slightly exceed 30% end-to-end success. |
| 13 | **[ClawBench: Can AI Agents Complete Everyday Online Tasks?](#zhang2026clawbench)** (`zhang2026clawbench`) | 2026-04-09 | Findings of EMNLP 2026 | [arXiv](https://arxiv.org/abs/2604.08523) · [PDF](https://arxiv.org/pdf/2604.08523.pdf) · [Code](https://github.com/TIGER-AI-Lab/ClawBench) · [Project](https://claw-bench.com) · [Page](https://yuxuan.world/citation/papers/zhang2026clawbench.html) | Introduces ClawBench, an evaluation framework of 153 everyday online tasks across 144 live production platforms with a safe submission-interception layer, showing frontier AI agents still complete only a small fraction of tasks. |
| 14 | **[Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports](#yao2025dr)** (`yao2025dr`) | 2025-10-02 | arXiv preprint arXiv:2510.02190 | [arXiv](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [Code](https://github.com/EVIGBYEN/DrBench) · [Page](https://yuxuan.world/citation/papers/yao2025dr.html) | Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness. |
| 15 | **[StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs](#yang2025structeval)** (`yang2025structeval`) | 2025-05-26 | TMLR 2026 | [arXiv](https://arxiv.org/abs/2505.20139) · [PDF](https://arxiv.org/pdf/2505.20139.pdf) · [Code](https://github.com/TIGER-AI-Lab/StructEval) · [Project](https://tiger-ai-lab.github.io/StructEval/) · [Page](https://yuxuan.world/citation/papers/yang2025structeval.html) | Introduces StructEval, a benchmark spanning 18 non-renderable and renderable structured formats across 44 generation and conversion task types with fidelity metrics exposing persistent gaps in structured output generation. |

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

<a id="zhang2026websitebench"></a>
### WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?

- **Citekey:** `zhang2026websitebench`
- **Authors (55):** Yuxuan Zhang, Yiwen Xie, Haoxiang Cao, Shaoyong Li, Hao Zhang, Dingjie Song, Junwen Miao, Tianlin Qu, Xinyang Bai, Yuxuan Wu, Jiarong Liang, Songcheng Cai, Qiulin Shang, Qiqi Lin, Rui-Jie Zhu, Cong Wei, Ruoxi Ning, Ziyang Wu, Yubo Wang, Cheng Luo, Haowen Xue, Yanfu Chen, Yulin Qiu, Liya Zhu, Zonglin Wu, Yipeng Zhu, Xinrui Qin, Xiangchao Chen, Zelin Zhao, Zining Huang, Yueyang Wang, Zehao Jin, Wenlong Deng, Jingyuan Zhang, Mingyang Gao, Jingzhe Ding, Xingwei Qu, Jiajun Shi, Keming Wu, Ziyan Jiang, Weicheng Gu, Xian Wu, Xueguang Ma, Wentao Ma, Yi Lu, Yuyu Zhang, Jimmy Lin, Haodong Duan, Rui Meng, Ge Zhang, Dongfu Jiang, Wenhu Chen, Ping Nie, Shen Yan, Kelsey R. Allen
- **Published / Year:** 2026-12-23 (2026)
- **Venue:** arXiv preprint arXiv:2612.39766
- **arXiv Categories:** `cs.CL`, `cs.SE`
- **DOI:** [`10.48550/arXiv.2612.39766`](https://doi.org/10.48550/arXiv.2612.39766)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [GUI & Web Agents](./gui-web-agents.md)
- **Keywords:** `web agents`, `browser exploration`, `website reconstruction`, `full-stack benchmark`, `stateful workflows`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026websitebench.html) · [arXiv:2612.39766](https://arxiv.org/abs/2612.39766) · [PDF](https://arxiv.org/pdf/2612.39766.pdf) · [arXiv HTML](https://arxiv.org/html/2612.39766) · [Code Repository](https://github.com/TIGER-AI-Lab/WebsiteBench) · [Project Page](https://website-bench.com/)

**TL;DR:** Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether AI agents can explore a website via a browser and rebuild a functional offline replica without source-code access.

**Abstract:**

Can AI agents rebuild a website simply by interacting with it? We introduce WebsiteBench, a benchmark of 70 full-stack websites built and reviewed by experts. In each task, an agent has 16 hours to explore a reference website through a browser and build an offline replica that matches its appearance and behavior. The agent can revisit the reference website throughout development but has no access to its source code. We evaluate reconstructions using 46,916 hidden tests covering page responses, visual fidelity, multi-step interactions, and state persistence across restarts. Across eight frontier models, overall test pass rates range from 7.3% to 26.1%. The best-performing model, Claude Opus 5.5, passes 71.2% of tests for individual page responses but only 21.8% of tests for interactive workflows. Our trajectory analysis reveals three failure modes: (1) underexploration, (2) failure to implement observed behavior, and (3) early stopping despite substantial time remaining. Agents fail to reproduce 89.7% of the stateful workflows they explore on the reference websites. In a separate experiment on 18 websites, providing Grok 4.6 with human exploration traces increases its mean per-site score from 2.8% to 9.8%. These findings suggest that both discovering how a website works and translating that understanding into working code remain significant challenges for current AI agents. Code and data are available on the project page: https://website-bench.com/

```bibtex
@article{zhang2026websitebench,
  title={{WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?}},
  author={Yuxuan Zhang and Yiwen Xie and Haoxiang Cao and Shaoyong Li and Hao Zhang and Dingjie Song and Junwen Miao and Tianlin Qu and Xinyang Bai and Yuxuan Wu and Jiarong Liang and Songcheng Cai and Qiulin Shang and Qiqi Lin and Rui-Jie Zhu and Cong Wei and Ruoxi Ning and Ziyang Wu and Yubo Wang and Cheng Luo and Haowen Xue and Yanfu Chen and Yulin Qiu and Liya Zhu and Zonglin Wu and Yipeng Zhu and Xinrui Qin and Xiangchao Chen and Zelin Zhao and Zining Huang and Yueyang Wang and Zehao Jin and Wenlong Deng and Jingyuan Zhang and Mingyang Gao and Jingzhe Ding and Xingwei Qu and Jiajun Shi and Keming Wu and Ziyan Jiang and Weicheng Gu and Xian Wu and Xueguang Ma and Wentao Ma and Yi Lu and Yuyu Zhang and Jimmy Lin and Haodong Duan and Rui Meng and Ge Zhang and Dongfu Jiang and Wenhu Chen and Ping Nie and Shen Yan and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2612.39766},
  year={2026},
  eprint={2612.39766},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arXiv.2612.39766},
  url={https://arxiv.org/abs/2612.39766}
}
```

---

<a id="cao2026longbanana"></a>
### LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis

- **Citekey:** `cao2026longbanana`
- **Authors (19):** Haoxiang Cao, Yuxuan Zhang, Penghui Du, Bo Li, Jiajiong Cao, Yingying Fan, Zimeng Wu, Yifu Luo, Mingzhe Zheng, Junwen Miao, Huaisong Zhang, Yang Yao, Yu Wang, Dongfu Jiang, Ping Nie, Wenhu Chen, Chaoqun Wang, Changqian Yu, Kelsey R. Allen
- **Published / Year:** 2026-11-04 (2026)
- **Venue:** NeurIPS 2026 (Evaluations and Datasets Track)
- **arXiv Categories:** `cs.CV`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2611.06856`](https://doi.org/10.48550/arxiv.2611.06856)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `image synthesis`, `multi-reference generation`, `long-context visual benchmark`, `entity-relation graph`, `agent harness`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/cao2026longbanana.html) · [arXiv:2611.06856](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [arXiv HTML](https://arxiv.org/html/2611.06856) · [Code Repository](https://github.com/TIGER-AI-Lab/LongBanana) · [Project Page](https://long-banana.com/)

**TL;DR:** Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework.

**Abstract:**

We introduce LongBanana, to our knowledge the first expert-designed and expert-verified benchmark for long-context multi-reference image synthesis in the age of agent-driven image generation. The task requires retrieving dispersed visual evidence, rejecting distractors, binding entities and relations, and composing one coherent final image from multiple references. LongBanana contains 90 carefully designed tasks organized by a 3-by-3 taxonomy; each task includes about 32 reference images, 20 constraints, and 50 evaluation items, yielding 4,670 expert-specified atomic evaluation items in total. Its graph-grounded evaluation design instantiates each task with reference images and an entity-relation graph, then converts node, edge, and whole-graph obligations into checklist items for Content Fidelity, Relational Binding, and Global Constraint Satisfaction. Reviewed expert labels include a 15% double-labeled subset with 89.4% exact agreement and 0.83 quadratic weighted kappa. We further introduce LongBanana-Gen, an agent-harness framework for long-horizon image generation; experiments show that minimal agent harnesses improve over direct generation, while a ReAct-Plan-Exec-Reflect (RPR) workflow yields harness-dependent gains by strengthening evidence grounding and repair. Together, LongBanana provides an auditable testbed for measuring dense visual evidence use and a shared target for developing stronger agent-driven image-generation systems. Code and data are available at the project page: https://long-banana.com/.

```bibtex
@article{cao2026longbanana,
  title={{LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis}},
  author={Haoxiang Cao and Yuxuan Zhang and Penghui Du and Bo Li and Jiajiong Cao and Yingying Fan and Zimeng Wu and Yifu Luo and Mingzhe Zheng and Junwen Miao and Huaisong Zhang and Yang Yao and Yu Wang and Dongfu Jiang and Ping Nie and Wenhu Chen and Chaoqun Wang and Changqian Yu and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2611.06856},
  year={2026},
  eprint={2611.06856},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2611.06856},
  url={https://arxiv.org/abs/2611.06856}
}
```

---

<a id="wang2026webharbor"></a>
### WebHarbor: Docking Real Websites for Evolving GUI Agent Environments

- **Citekey:** `wang2026webharbor`
- **Authors (57):** Zhaoyang Wang, Qianhui Wu, Boyu Gou, Demi Wang, Jiacheng Zhang, Peichun Hua, Qize Li, Shi Qiu, Yifan Jiang, Yifan Zhang, Zexu Jin, Baolin Peng, Bolin Shen, Chetan Bansal, Dehan Kong, Deren Lei, Dongshen Peng, Fengqing Jiang, Hao Cheng, Haoqing Wang, Jiaming Shan, Jicheng Wang, Jingguang Zhou, Jixuan He, Kaide Zeng, Kangyu Zhu, Lama Moukheiber, Mufan Qiu, Peng Xia, Qihan Sun, Qingwei Lin, Qiushi Sun, Ruichen Zhang, Shuqing Luo, Si Qin, Sicheng Fan, Tao Xiong, Wenlin Yao, Xinyu Zhang, Xinyue Zeng, Xuanrui Li, Xuchao Zhang, Yian Wang, Yichao Liu, Yiming Liang, Yiyang Zhou, Yizhu Jiao, Yuetai Li, Yurun Chen, Yuxuan Zhang, Zheyuan Yang, Zhiyuan Yao, Zhongyang Li, Zihao Li, Zili Wang, Jianfeng Gao, Huaxiu Yao
- **Published / Year:** 2026-11-02 (2026)
- **Venue:** arXiv preprint arXiv:2611.03634
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2611.03634`](https://doi.org/10.48550/arxiv.2611.03634)
- **Topics:** [GUI & Web Agents](./gui-web-agents.md), [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `GUI web agents`, `dockerized web environments`, `post-authentication workflows`, `reinforcement learning`, `interactive benchmarks`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026webharbor.html) · [arXiv:2611.03634](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [Code Repository](https://github.com/aiming-lab/WebHarbor) · [Project Page](https://aiming-lab.github.io/WebHarbor/)

**TL;DR:** Presents WebHarbor, a suite of 153 executable dockerized website environments with 3,518 multi-step and post-authentication tasks built via human-agent collaboration for deterministic GUI agent evaluation and RL training.

**Abstract:**

GUI web agents require realistic and interactive environments that remain stable during both evaluation and training. Live website evaluation suffers from changing content, access restrictions, and limited coverage of authenticated workflows, while existing synthetic environments for training often lack functional depth and visual fidelity. We propose WebHarbor, a suite of 153 executable and dockerized website environments that faithfully reconstruct the visual interfaces, content, and functional workflows of real-world web services under deterministic control. We build WebHarbor through task-driven human-agent collaboration, where environments evolve as new tasks expand their functional scope, coding agents implement the required changes, and human contributors audit visual fidelity, functional correctness, and task validity. The resulting suite comprises 3,518 tasks spanning multi-step and post-authentication workflows, where existing works often fail to cover. Beyond reliable evaluation, WebHarbor provides high-fidelity synthetic web environments for cost-efficient reinforcement learning (RL). We demonstrate that a Qwen 4B-level GUI agent trained with RL in WebHarbor generalizes to unseen tasks and performs competitively with leading open-source GUI web agents across four benchmarks. The code and data are publicly available at https://github.com/aiming-lab/WebHarbor.

```bibtex
@article{wang2026webharbor,
  title={{WebHarbor: Docking Real Websites for Evolving GUI Agent Environments}},
  author={Zhaoyang Wang and Qianhui Wu and Boyu Gou and Demi Wang and Jiacheng Zhang and Peichun Hua and Qize Li and Shi Qiu and Yifan Jiang and Yifan Zhang and Zexu Jin and Baolin Peng and Bolin Shen and Chetan Bansal and Dehan Kong and Deren Lei and Dongshen Peng and Fengqing Jiang and Hao Cheng and Haoqing Wang and Jiaming Shan and Jicheng Wang and Jingguang Zhou and Jixuan He and Kaide Zeng and Kangyu Zhu and Lama Moukheiber and Mufan Qiu and Peng Xia and Qihan Sun and Qingwei Lin and Qiushi Sun and Ruichen Zhang and Shuqing Luo and Si Qin and Sicheng Fan and Tao Xiong and Wenlin Yao and Xinyu Zhang and Xinyue Zeng and Xuanrui Li and Xuchao Zhang and Yian Wang and Yichao Liu and Yiming Liang and Yiyang Zhou and Yizhu Jiao and Yuetai Li and Yurun Chen and Yuxuan Zhang and Zheyuan Yang and Zhiyuan Yao and Zhongyang Li and Zihao Li and Zili Wang and Jianfeng Gao and Huaxiu Yao},
  journal={arXiv preprint arXiv:2611.03634},
  year={2026},
  eprint={2611.03634},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2611.03634},
  url={https://arxiv.org/abs/2611.03634}
}
```

---

<a id="song2026premisecheck"></a>
### PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews

- **Citekey:** `song2026premisecheck`
- **Authors (5):** Dingjie Song, Zhiling Yan, Ziqian Zhang, Yuxuan Zhang, Lichao Sun
- **Published / Year:** 2026-10-15 (2026)
- **Venue:** arXiv preprint arXiv:2610.21046
- **arXiv Categories:** `cs.CL`, `cs.AI`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2610.21046`](https://doi.org/10.48550/arxiv.2610.21046)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `peer review`, `fact-checking`, `ReviewFact benchmark`, `premise decomposition`, `decision models`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/song2026premisecheck.html) · [arXiv:2610.21046](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [arXiv HTML](https://arxiv.org/html/2610.21046) · [Code Repository](https://github.com/OpenLAIR/PremiseCheck) · [Project Page](https://openlair.github.io/premisecheck/)

**TL;DR:** Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency.

**Abstract:**

Peer review is under strain from the growth of submissions, and review comments written by humans or AI can misstate what a paper says. We introduce ReviewFact, a benchmark that labels such factual errors in review comments under one definition across NLP, machine learning, and the natural sciences, and that measures cost and latency alongside accuracy. A frontier LLM checks comments well but must read the whole paper for each check, while cheap decision models, which score whether a statement holds in a text, fall far short on whole comments that mix several implicit assertions. PremiseCheck is a framework that combines the two. An LLM rewrites each comment as explicit premises without reading the paper, and a decision model checks each premise against the paper. When each comment is checked on its own, PremiseCheck reaches accuracy comparable to GPT-5.5 across all three fields at about half its cost, and on NLP reviews at a quarter of its cost and less than half its latency.

```bibtex
@article{song2026premisecheck,
  title={{PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews}},
  author={Dingjie Song and Zhiling Yan and Ziqian Zhang and Yuxuan Zhang and Lichao Sun},
  journal={arXiv preprint arXiv:2610.21046},
  year={2026},
  eprint={2610.21046},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2610.21046},
  url={https://arxiv.org/abs/2610.21046}
}
```

---

<a id="peng2026xdailybench"></a>
### xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems

- **Citekey:** `peng2026xdailybench`
- **Authors (34):** Yongchang Peng, Qingshui Gu, Liya Zhu, Ge Zhang, Duo Wang, Haodong Wang, Jingzhe Ding, Tianhao Yu, Letian Gao, Yongjie Zhong, Chaoxin Li, Zixin Su, Jinchao Tao, Xingyu Ma, Xin'ao Guo, Feng Tian, Shiyuan Dong, Xiaoyan He, Sen Liu, Xin Chen, Jiajun Li, Zejia Zhang, Xi Lin, Wen Zhang, Yi Zhu, Duju Zeng, Xiang Gao, Yunyang Wang, Jiahao Wang, Yujia Qin, Jiaheng Liu, Shen Yan, Xiaolong Chang, Wenhao Huang
- **Published / Year:** 2026-09-07 (2026)
- **Venue:** arXiv preprint arXiv:2609.07784
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.07784`](https://doi.org/10.48550/arxiv.2609.07784)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `everyday assistance`, `professional consultation`, `implicit requirements`, `rubric evaluation`, `LLM benchmark`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/peng2026xdailybench.html) · [arXiv:2609.07784](https://arxiv.org/abs/2609.07784) · [PDF](https://arxiv.org/pdf/2609.07784.pdf) · [arXiv HTML](https://arxiv.org/html/2609.07784) · [Project Page](https://susan0803.github.io/xdaily/)

**TL;DR:** Introduces xDailyBench, a 248-task benchmark across 51 real-life consultation scenarios graded with binary rubrics that exposes implicit-requirement inference as a persistent bottleneck for frontier LLMs.

**Abstract:**

Large language models (LLMs) are increasingly used for everyday assistance, yet existing benchmarks only partially reflect the requests users naturally make in practice. Real-world requests are often open-ended, casually specified, and context-dependent, requiring models not only to follow explicit instructions but also to infer unstated needs from user background and situational context. We introduce xDailyBench, a benchmark of 248 carefully curated tasks spanning 51 scenarios across personal life, white-collar work, learning and research, and cross-domain activities. The tasks are grounded in requests that users have actually completed or genuinely intended to accomplish with AI, and are evaluated with fine-grained binary rubrics covering both explicit and implicit requirements. We evaluate 11 frontier models under standardized agentic settings. The best models achieve a task-level score of 75.6%, while all models perform substantially worse on implicit than explicit requirements, with gaps no less than 9 percentage points. These results reveal implicit requirement inference as a persistent bottleneck for reliably satisfying real-world everyday user needs.

```bibtex
@article{peng2026xdailybench,
  title={{xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems}},
  author={Yongchang Peng and Qingshui Gu and Liya Zhu and Ge Zhang and Duo Wang and Haodong Wang and Jingzhe Ding and Tianhao Yu and Letian Gao and Yongjie Zhong and Chaoxin Li and Zixin Su and Jinchao Tao and Xingyu Ma and Xin'ao Guo and Feng Tian and Shiyuan Dong and Xiaoyan He and Sen Liu and Xin Chen and Jiajun Li and Zejia Zhang and Xi Lin and Wen Zhang and Yi Zhu and Duju Zeng and Xiang Gao and Yunyang Wang and Jiahao Wang and Yujia Qin and Jiaheng Liu and Shen Yan and Xiaolong Chang and Wenhao Huang},
  journal={arXiv preprint arXiv:2609.07784},
  year={2026},
  eprint={2609.07784},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.07784},
  url={https://arxiv.org/abs/2609.07784}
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

<a id="he2026vgi"></a>
### VGI-Bench: Probing Visual Intelligence in Video Generation Models

- **Citekey:** `he2026vgi`
- **Authors (23):** Xuan He, Cong Wei, Yuhao Cheng, Linrui Ma, Yuxuan Zhang, Zuojun Li, Yuhao Wen, Jize Jiang, Zeyi Liu, Yuren Hao, Songcheng Cai, Keming Wu, Penghui Du, Kai Zou, Rui Yang, Chenkai Sun, Ke Yang, Ping Nie, Kelsey R Allen, Chenglong Wang, Michel Galley, Jianfeng Gao, ChengXiang Zhai
- **Published / Year:** 2026-08-20 (2026)
- **Venue:** EMNLP 2026
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.18653/2026.emnlp-main.1770`](https://doi.org/10.18653/2026.emnlp-main.1770)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `video generation`, `visual reasoning`, `visual intelligence benchmark`, `failure analysis`, `denoising dynamics`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/he2026vgi.html) · [arXiv:2608.19583](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [arXiv HTML](https://arxiv.org/html/2608.19583) · [Code Repository](https://github.com/hexuan21/VGI-Bench) · [Project Page](https://hexuan21.github.io/VGI-Bench/)

**TL;DR:** Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models.

**Abstract:**

Recent studies suggest that video generation models can exhibit certain forms of zero-shot visual reasoning through generated frames. Yet reliable evaluation remains challenging: benchmarks should adopt inputs aligned with the visual priors of current video models, require valid evolving processes rather than only plausible final states, and calibrate task difficulty to remain challenging yet partly feasible. To this end, we introduce VGI-bench, containing 27 tasks and 810 instances, organized by a two-level taxonomy of task domains and skill tags for fine-grained evaluation of visual reasoning capabilities of video generation models. Our evaluations show that current generative systems can solve a subset of visually grounded reasoning tasks, but remain far from reliable, with even the strongest model, Seedance 2.0, achieving only 51.0% under our evaluation criteria. Our analysis further explore the output failure modes, input condition sensitivity, performance transfer boundary from synthetic fine-tuning, and internal denoising perspective revealing limited self-correction, where later steps mainly refine early hypotheses rather than correct reasoning errors. We hope VGI-bench will help stimulate the development of next-generation video generation models. Website: https://hexuan21.github.io/VGI-Bench/

```bibtex
@inproceedings{he2026vgi,
  title={{VGI-Bench: Probing Visual Intelligence in Video Generation Models}},
  author={Xuan He and Cong Wei and Yuhao Cheng and Linrui Ma and Yuxuan Zhang and Zuojun Li and Yuhao Wen and Jize Jiang and Zeyi Liu and Yuren Hao and Songcheng Cai and Keming Wu and Penghui Du and Kai Zou and Rui Yang and Chenkai Sun and Ke Yang and Ping Nie and Kelsey R Allen and Chenglong Wang and Michel Galley and Jianfeng Gao and ChengXiang Zhai},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={40335--40371},
  year={2026},
  eprint={2608.19583},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.18653/2026.emnlp-main.1770},
  url={https://aclanthology.org/2026.emnlp-main.1770/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="zhu2026startupbench"></a>
### StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows

- **Citekey:** `zhu2026startupbench`
- **Authors (38):** Liya Zhu, Xin Ma, Tao Liu, Haodong Wang, Ge Zhang, Jingzhe Ding, Qingshui Gu, Yongjie Zhong, Jinxiang Meng, Yuan Gao, Yunqiu Zhou, Hao Zhu, Jifeng He, Yongzhi Liao, Xinyi Zhang, Chaoxin Li, Yi Zhu, Xi Lin, Duju Zeng, Xiang Gao, Wen Zhang, Yunyang Wang, Duo Wang, Huan Zhou, Zuo Wang, Jin Chen, Kaiyuan Zhang, Chuqian Yu, Tianhao Yu, Longxiang Liu, Jianbo Xue, Huimin Che, Jiahao Wang, Yujia Qin, Jiaheng Liu, Shen Yan, Xiaolong Chang, Wenhao Huang
- **Published / Year:** 2026-08-18 (2026)
- **Venue:** arXiv preprint arXiv:2608.17800
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2608.17800`](https://doi.org/10.48550/arxiv.2608.17800)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `end-to-end workflows`, `AI startup tasks`, `deliverable evaluation`, `general-purpose agents`, `real-world benchmark`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhu2026startupbench.html) · [arXiv:2608.17800](https://arxiv.org/abs/2608.17800) · [PDF](https://arxiv.org/pdf/2608.17800.pdf) · [arXiv HTML](https://arxiv.org/html/2608.17800) · [Project Page](https://startupbench.github.io/)

**TL;DR:** Introduces StartupBench, an end-to-end general-purpose agent benchmark grounded in market-validated AI startup product workflows and fine-grained deliverable rubrics, where even top models complete only about 30% of tasks.

**Abstract:**

Recent advances in Large Language Models(LLMs) and agents have substantially improved the ability of AI systems to execute complex tasks. Yet existing benchmarks largely rely on researcher-selected tasks, leaving uncertain whether such progress extends to the work that real-world users actually demand from AI systems. We introduce StartupBench, an E2E agent benchmark grounded in market-validated AI startup products. Rather than defining tasks from pre-defined assumptions about useful agent capabilities, we systematically study AI products with demonstrated adoption, together with their product workflows and users, to identify real-world tasks for which AI has established practical demand across diverse professional domains. We translate these workflows into complete deliverable-oriented tasks and evaluate them with fine-grained rubrics capturing their complex requirements. Across representative models evaluated under a unified agent harness, even the strongest model successfully completes only approximately 30% of StartupBench, despite making substantial partial progress on many tasks. Further analysis identifies aspects like complex instruction following and domain-specific expertise as major sources of failure. Our results reveal that many market-validated workflows remain beyond the reliable capabilities of current general-purpose agents, establishing StartupBench as an empirical measure of progress toward E2E completions of real-world user tasks.

```bibtex
@article{zhu2026startupbench,
  title={{StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows}},
  author={Liya Zhu and Xin Ma and Tao Liu and Haodong Wang and Ge Zhang and Jingzhe Ding and Qingshui Gu and Yongjie Zhong and Jinxiang Meng and Yuan Gao and Yunqiu Zhou and Hao Zhu and Jifeng He and Yongzhi Liao and Xinyi Zhang and Chaoxin Li and Yi Zhu and Xi Lin and Duju Zeng and Xiang Gao and Wen Zhang and Yunyang Wang and Duo Wang and Huan Zhou and Zuo Wang and Jin Chen and Kaiyuan Zhang and Chuqian Yu and Tianhao Yu and Longxiang Liu and Jianbo Xue and Huimin Che and Jiahao Wang and Yujia Qin and Jiaheng Liu and Shen Yan and Xiaolong Chang and Wenhao Huang},
  journal={arXiv preprint arXiv:2608.17800},
  year={2026},
  eprint={2608.17800},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2608.17800},
  url={https://arxiv.org/abs/2608.17800}
}
```

---

<a id="zhu2026workflow"></a>
### Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields

- **Citekey:** `zhu2026workflow`
- **Authors (66):** Liya Zhu, Jingzhe Ding, Jian Zhang, Jianbo Xue, Shihao Liang, Ge Zhang, Yi Zhu, Duju Zeng, Xiang Gao, Qingshui Gu, Mailun Gao, Huimin Che, Yan Zhao, Peiheng Zhou, Haojun Wang, Chaobo Xian, Lili Le, Chi Wu, Yiwei Liu, Shengda Long, Jiale Yang, Fangzhi Xu, Sijin Wu, Haodong Duan, Chao He, Zhaojian Li, Minchao Wang, Huan Zhou, Jiani Hou, Chuqian Yu, Weiran Shi, Hongwan Gao, Jiamin Chen, Guanhong Chen, Tingqin Luo, Kaiyuan Zhang, Zhixin Yao, Qing Hua, Yuhao Jiang, Jin Chen, Pu Chen, Zhenyu Hu, Xingyu Li, Zhengxuan Jiang, Meng Cao, Tianfeng Long, Haozhe Wang, Mingzhang Wang, Yichen Zhang, Yiming Dai, Chenchen Zhang, Jiaying Wang, Xinying Liu, Xingzu Liu, Lingling Zhang, Xinjie Chen, Yujia Qin, Wangchunshu Zhou, Zhiyong Wu, Yang Liu, Jiaheng Liu, Lei Zhang, Shen Yan, Wenhao Huang, Zaiyuan Wang, Xiaolong Chang
- **Published / Year:** 2026-06-09 (2026)
- **Venue:** arXiv preprint arXiv:2606.11042
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2606.11042`](https://doi.org/10.48550/arxiv.2606.11042)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [GUI & Web Agents](./gui-web-agents.md)
- **Keywords:** `computer-use agents`, `GUI benchmark`, `long-horizon workflows`, `professional software`, `error propagation`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhu2026workflow.html) · [arXiv:2606.11042](https://arxiv.org/abs/2606.11042) · [PDF](https://arxiv.org/pdf/2606.11042.pdf) · [arXiv HTML](https://arxiv.org/html/2606.11042) · [Project Page](https://workflow-gym.github.io/)

**TL;DR:** Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks in specialized professional software environments, revealing that even the strongest models only slightly exceed 30% end-to-end success.

**Abstract:**

Recent years have witnessed the rapid evolution of AI agents toward handling increasingly complex, real-world tasks. However, existing benchmarks rarely evaluate whether agents can operate graphical user interfaces to complete long-horizon, high-value professional workflows across diverse domains. Current GUI benchmarks still predominantly focus on general-purpose software, relatively simple applications, and short-horizon tasks, leaving it largely unknown whether modern agents can follow user instructions to autonomously operate domain-specific professional software and accomplish economically valuable work in an end-to-end manner. To bridge this gap, we introduce Workflow-GYM, a benchmark for long-horizon GUI tasks centered on professional domains and specialized software environments. Through extensive experiments on state-of-the-art models, we find that even the strongest models achieve only slightly above 30% success rates, highlighting that professional long-horizon GUI workflows remain highly challenging for current GUI agents. Further analysis reveals that current agents struggle to maintain long-horizon workflow consistency, frequently exhibiting workflow stage omission, error propagation, objective drift, and insufficient understanding of professional software environments. Our findings provide important insights into the limitations of current agent systems and suggest key directions for the next generation of GUI-agent research.

```bibtex
@article{zhu2026workflow,
  title={{Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields}},
  author={Liya Zhu and Jingzhe Ding and Jian Zhang and Jianbo Xue and Shihao Liang and Ge Zhang and Yi Zhu and Duju Zeng and Xiang Gao and Qingshui Gu and Mailun Gao and Huimin Che and Yan Zhao and Peiheng Zhou and Haojun Wang and Chaobo Xian and Lili Le and Chi Wu and Yiwei Liu and Shengda Long and Jiale Yang and Fangzhi Xu and Sijin Wu and Haodong Duan and Chao He and Zhaojian Li and Minchao Wang and Huan Zhou and Jiani Hou and Chuqian Yu and Weiran Shi and Hongwan Gao and Jiamin Chen and Guanhong Chen and Tingqin Luo and Kaiyuan Zhang and Zhixin Yao and Qing Hua and Yuhao Jiang and Jin Chen and Pu Chen and Zhenyu Hu and Xingyu Li and Zhengxuan Jiang and Meng Cao and Tianfeng Long and Haozhe Wang and Mingzhang Wang and Yichen Zhang and Yiming Dai and Chenchen Zhang and Jiaying Wang and Xinying Liu and Xingzu Liu and Lingling Zhang and Xinjie Chen and Yujia Qin and Wangchunshu Zhou and Zhiyong Wu and Yang Liu and Jiaheng Liu and Lei Zhang and Shen Yan and Wenhao Huang and Zaiyuan Wang and Xiaolong Chang},
  journal={arXiv preprint arXiv:2606.11042},
  year={2026},
  eprint={2606.11042},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2606.11042},
  url={https://arxiv.org/abs/2606.11042}
}
```

---

<a id="zhang2026clawbench"></a>
### ClawBench: Can AI Agents Complete Everyday Online Tasks?

- **Citekey:** `zhang2026clawbench`
- **Authors (28):** Yuxuan Zhang, Yubo Wang, Yipeng Zhu, Penghui Du, Junwen Miao, Xuan Lu, Zhuofeng Li, Xingwei Qu, Zhengkang Guo, Yuanzhe Shen, Dingjie Song, Han Zhou, Tuney Zheng, Xian Wu, Hao Yu, Songcheng Cai, Yi Lu, Yunzhuo Hao, Minyi Lei, Liang Chen, Kai Zou, Huifeng Yin, Wendong Xu, Dongfu Jiang, Ping Nie, Jiaheng Liu, Wenhu Chen, Kelsey R. Allen
- **Published / Year:** 2026-04-09 (2026)
- **Venue:** Findings of EMNLP 2026
- **arXiv Categories:** `cs.CL`, `cs.AI`
- **DOI:** [`10.18653/2026.findings-emnlp.447`](https://doi.org/10.18653/2026.findings-emnlp.447)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [GUI & Web Agents](./gui-web-agents.md)
- **Keywords:** `everyday online tasks`, `live production websites`, `web agents`, `form filling`, `submission interception`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026clawbench.html) · [arXiv:2604.08523](https://arxiv.org/abs/2604.08523) · [PDF](https://arxiv.org/pdf/2604.08523.pdf) · [arXiv HTML](https://arxiv.org/html/2604.08523) · [Code Repository](https://github.com/TIGER-AI-Lab/ClawBench) · [Project Page](https://claw-bench.com)

**TL;DR:** Introduces ClawBench, an evaluation framework of 153 everyday online tasks across 144 live production platforms with a safe submission-interception layer, showing frontier AI agents still complete only a small fraction of tasks.

**Abstract:**

AI agents may be able to assist with emails and documents, but can they reliably complete everyday online workflows on real websites? Everyday online tasks offer a realistic yet unsolved testbed for evaluating the next generation of AI agents. To this end, we introduce ClawBench, an evaluation framework comprising 153 everyday online tasks that people need to accomplish regularly in their lives and work, spanning 144 platforms across 15 categories, from completing purchases and booking appointments to submitting job applications. These tasks require capabilities beyond existing benchmarks, such as obtaining relevant information from user-provided documents, navigating multi-step workflows across diverse platforms, and write-heavy operations like filling in many detailed forms correctly. Unlike existing benchmarks that evaluate agents in offline sandboxes with static pages, ClawBench operates on production websites, preserving the full complexity, dynamic nature, and interaction challenges of real-world web environments. An interception layer captures and blocks the final submission request, ensuring safe evaluation without real-world side effects. Our evaluations of 8 frontier models show that both proprietary and open-source models complete only a small portion of these tasks. For example, Claude Sonnet 4.6 achieves only 33.3%, which exposes gaps in current AI agents. Progress on ClawBench brings us closer to AI agents that can function as general-purpose assistants.

```bibtex
@inproceedings{zhang2026clawbench,
  title={{ClawBench: Can AI Agents Complete Everyday Online Tasks?}},
  author={Yuxuan Zhang and Yubo Wang and Yipeng Zhu and Penghui Du and Junwen Miao and Xuan Lu and Zhuofeng Li and Xingwei Qu and Zhengkang Guo and Yuanzhe Shen and Dingjie Song and Han Zhou and Tuney Zheng and Xian Wu and Hao Yu and Songcheng Cai and Yi Lu and Yunzhuo Hao and Minyi Lei and Liang Chen and Kai Zou and Huifeng Yin and Wendong Xu and Dongfu Jiang and Ping Nie and Jiaheng Liu and Wenhu Chen and Kelsey R. Allen},
  booktitle={Findings of the Association for Computational Linguistics: EMNLP 2026},
  pages={9386--9408},
  year={2026},
  eprint={2604.08523},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.18653/2026.findings-emnlp.447},
  url={https://aclanthology.org/2026.findings-emnlp.447/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="yao2025dr"></a>
### Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports

- **Citekey:** `yao2025dr`
- **Authors (12):** Yang Yao, Yixu Wang, Yuxuan Zhang, Yi Lu, Tianle Gu, Lingyu Li, Dingyi Zhao, Keming Wu, Haozhe Wang, Ping Nie, Yan Teng, Yingchun Wang
- **Published / Year:** 2025-10-02 (2025)
- **Venue:** arXiv preprint arXiv:2510.02190
- **arXiv Categories:** `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2510.02190`](https://doi.org/10.48550/arxiv.2510.02190)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Scientific & Academic AI](./scientific-academic-ai.md)
- **Keywords:** `deep research agents`, `long-form reports`, `multidimensional evaluation`, `retrieval trustworthiness`, `reference bundles`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yao2025dr.html) · [arXiv:2510.02190](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [arXiv HTML](https://arxiv.org/html/2510.02190) · [Code Repository](https://github.com/EVIGBYEN/DrBench)

**TL;DR:** Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness.

**Abstract:**

As an embodiment of intelligence evolution toward interconnected architectures, Deep Research Agents (DRAs) systematically exhibit the capabilities in task decomposition, cross-source retrieval, multi-stage reasoning, information integration, and structured output, which markedly enhance performance on complex and open-ended tasks. However, existing benchmarks remain deficient in evaluation dimensions, response format, and scoring mechanisms, limiting their effectiveness in assessing such agents. This paper introduces Dr. Bench, a multidimensional evaluation framework tailored to DRAs and long-form report-style responses. The benchmark comprises 214 expert-curated challenging tasks across 10 broad domains, each accompanied by manually constructed reference bundles to support composite evaluation. This framework incorporates metrics for semantic quality, topical focus, and retrieval trustworthiness, enabling a comprehensive evaluation of long reports generated by DRAs. Extensive experimentation confirms the superior performance of mainstream DRAs over web-search-tool-augmented reasoning models, yet reveals considerable scope for further improvement. This study provides a robust foundation for capability assessment, architectural refinement, and paradigm advancement of DRAs.

```bibtex
@article{yao2025dr,
  title={{Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports}},
  author={Yang Yao and Yixu Wang and Yuxuan Zhang and Yi Lu and Tianle Gu and Lingyu Li and Dingyi Zhao and Keming Wu and Haozhe Wang and Ping Nie and Yan Teng and Yingchun Wang},
  journal={arXiv preprint arXiv:2510.02190},
  year={2025},
  eprint={2510.02190},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2510.02190},
  url={https://arxiv.org/abs/2510.02190}
}
```

---

<a id="yang2025structeval"></a>
### StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs

- **Citekey:** `yang2025structeval`
- **Authors (20):** Jialin Yang, Dongfu Jiang, Lipeng He, Sherman Siu, Yuxuan Zhang, Disen Liao, Zhuofeng Li, Huaye Zeng, Yiming Jia, Haozhe Wang, Benjamin Schneider, Chi Ruan, Wentao Ma, Zhiheng Lyu, Yifei Wang, Yi Lu, Quy Duc Do, Ziyan Jiang, Ping Nie, Wenhu Chen
- **Published / Year:** 2025-05-26 (2025)
- **Venue:** TMLR 2026
- **arXiv Categories:** `cs.SE`, `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2505.20139`](https://doi.org/10.48550/arxiv.2505.20139)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `structured output generation`, `format adherence`, `JSON/YAML/HTML/SVG`, `format conversion`, `LLM benchmark`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yang2025structeval.html) · [arXiv:2505.20139](https://arxiv.org/abs/2505.20139) · [PDF](https://arxiv.org/pdf/2505.20139.pdf) · [arXiv HTML](https://arxiv.org/html/2505.20139) · [Code Repository](https://github.com/TIGER-AI-Lab/StructEval) · [Project Page](https://tiger-ai-lab.github.io/StructEval/)

**TL;DR:** Introduces StructEval, a benchmark spanning 18 non-renderable and renderable structured formats across 44 generation and conversion task types with fidelity metrics exposing persistent gaps in structured output generation.

**Abstract:**

As Large Language Models (LLMs) become integral to software development workflows, their ability to generate structured outputs has become critically important. We introduce StructEval, a comprehensive benchmark for evaluating LLMs' capabilities in producing both non-renderable (JSON, YAML, CSV) and renderable (HTML, React, SVG) structured formats. Unlike prior benchmarks, StructEval systematically evaluates structural fidelity across diverse formats through two paradigms: 1) generation tasks, producing structured output from natural language prompts, and 2) conversion tasks, translating between structured formats. Our benchmark encompasses 18 formats and 44 types of task, with novel metrics for format adherence and structural correctness. Results reveal significant performance gaps-even state-of-the-art models like o1-mini achieve only 75.58 average score, with open-source alternatives lagging approximately 10 points behind. We find generation tasks more challenging than conversion tasks, and producing correct visual content more difficult than generating text-only structures.

```bibtex
@article{yang2025structeval,
  title={{StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs}},
  author={Jialin Yang and Dongfu Jiang and Lipeng He and Sherman Siu and Yuxuan Zhang and Disen Liao and Zhuofeng Li and Huaye Zeng and Yiming Jia and Haozhe Wang and Benjamin Schneider and Chi Ruan and Wentao Ma and Zhiheng Lyu and Yifei Wang and Yi Lu and Quy Duc Do and Ziyan Jiang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2505.20139},
  year={2025},
  eprint={2505.20139},
  archivePrefix={arXiv},
  primaryClass={cs.SE},
  doi={10.48550/arxiv.2505.20139},
  url={https://arxiv.org/abs/2505.20139}
}
```

---

## Explore Other Research Themes

- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (20 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
