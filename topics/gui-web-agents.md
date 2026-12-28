[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/gui-web-agents.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# GUI, Browser & Web Agent Environments

> Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.

**Topic Slug:** `gui-web-agents` · **Papers:** 5 · **Year Span:** 2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Operating graphical user interfaces and live web applications is a central frontier for general-purpose AI agents. Research in this area addresses both sides of the web-agent stack: building faithful, deterministic, interactive environments and evaluating whether agents can reliably explore, understand, and act within real-world browser and desktop software.

Key contributions include docking real websites into reproducible containerized environments for GUI agent training and evaluation, using the browser itself as an executable world model to verify self-improving web code, measuring full-stack website reconstruction purely through browser interaction, and benchmarking everyday online workflows and specialized professional software tasks.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](#zhang2026websitebench)** (`zhang2026websitebench`) | 2026-12-23 | arXiv preprint arXiv:2612.39766 | [arXiv](https://arxiv.org/abs/2612.39766) · [PDF](https://arxiv.org/pdf/2612.39766.pdf) · [Code](https://github.com/TIGER-AI-Lab/WebsiteBench) · [Project](https://website-bench.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026websitebench.html) | Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether AI agents can explore a website via a browser and rebuild a functional offline replica without source-code access. |
| 2 | **[WebHarbor: Docking Real Websites for Evolving GUI Agent Environments](#wang2026webharbor)** (`wang2026webharbor`) | 2026-11-02 | arXiv preprint arXiv:2611.03634 | [arXiv](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [Code](https://github.com/aiming-lab/WebHarbor) · [Project](https://aiming-lab.github.io/WebHarbor/) · [Page](https://yuxuan.world/citation/papers/wang2026webharbor.html) | Presents WebHarbor, a suite of 153 executable dockerized website environments with 3,518 multi-step and post-authentication tasks built via human-agent collaboration for deterministic GUI agent evaluation and RL training. |
| 3 | **[WebWorld: The Browser as a World Model for Self-Improving Web Code](#wu2026webworld)** (`wu2026webworld`) | 2026-08-31 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld) · [Page](https://yuxuan.world/citation/papers/wu2026webworld.html) | Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision. |
| 4 | **[Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields](#zhu2026workflow)** (`zhu2026workflow`) | 2026-06-09 | arXiv preprint arXiv:2606.11042 | [arXiv](https://arxiv.org/abs/2606.11042) · [PDF](https://arxiv.org/pdf/2606.11042.pdf) · [Project](https://workflow-gym.github.io/) · [Page](https://yuxuan.world/citation/papers/zhu2026workflow.html) | Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks in specialized professional software environments, revealing that even the strongest models only slightly exceed 30% end-to-end success. |
| 5 | **[ClawBench: Can AI Agents Complete Everyday Online Tasks?](#zhang2026clawbench)** (`zhang2026clawbench`) | 2026-04-09 | Findings of EMNLP 2026 | [arXiv](https://arxiv.org/abs/2604.08523) · [PDF](https://arxiv.org/pdf/2604.08523.pdf) · [Code](https://github.com/TIGER-AI-Lab/ClawBench) · [Project](https://claw-bench.com) · [Page](https://yuxuan.world/citation/papers/zhang2026clawbench.html) | Introduces ClawBench, an evaluation framework of 153 everyday online tasks across 144 live production platforms with a safe submission-interception layer, showing frontier AI agents still complete only a small fraction of tasks. |

## Annotated Bibliography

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
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026webharbor.html) · [arXiv:2611.03634](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [arXiv HTML](https://arxiv.org/html/2611.03634) · [Code Repository](https://github.com/aiming-lab/WebHarbor) · [Project Page](https://aiming-lab.github.io/WebHarbor/)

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

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (14 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (19 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
