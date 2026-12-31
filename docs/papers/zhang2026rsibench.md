# RSIBench: Can AI Agents Improve Their Own Harnesses?

- **BibTeX Citekey:** `zhang2026rsibench`
- **Authors:** Yuxuan Zhang, Haoxiang Cao, Weicheng Gu, Weichu Xie, Hao Zhang, Yiwen Xie, Zhishang Xiang, Junwen Miao, Dingjie Song, Zining Huang, Liya Zhu, Jiarong Liang, Cong Wei, Rui-Jie Zhu, Ruoxi Ning, Haohang Huang, Xuan Lu, Wenlong Deng, Jingzhe Ding, Yifu Luo, Zehao Jin, Zelin Zhao, Hao Yu, Shukai Liu, Siwei Wu, Zhiheng Lyu, Jiajun Shi, Yu Wang, Yueyang Wang, Yuxuan Wu, Jingyuan Zhang, Han Zhou, Penghui Du, Xingwei Qu, Haodong Duan, Ziyang Wu, Cheng Luo, Jun Feng, Yuyu Zhang, Mohan Zhang, Xiaoyu Shen, Yaxin Du, Chengyi Yang, Zhiling Yan, Yuwen Li, Haotian Luo, Xian Wu, Jiajun Wu, Shaoyong Li, Yipeng Zhu, Zhengkang Guo, Tuney Zheng, Jian Yang, Yuhao Wu, Chenghua Lin, Ge Zhang, Dongfu Jiang, Ping Nie, Rui Meng, Wenhu Chen, Shen Yan, Kelsey R. Allen
- **Date:** 2026-12-24
- **Venue:** arXiv preprint arXiv:2612.41450
- **arXiv:** https://arxiv.org/abs/2612.41450
- **DOI:** https://doi.org/10.48550/arXiv.2612.41450
- **PDF:** https://arxiv.org/pdf/2612.41450.pdf
- **Project Page:** https://rsigym.org/
- **Source Code:** https://github.com/AgentExams/RSIBench
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026rsibench.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026rsibench.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026rsibench.json
- **Topics:** Agent Benchmarks & Real-World Evaluation, Self-Evolving Agents & Agent Harnesses

## Abstract

Recursive self-improvement (RSI) rests on a simple loop: an AI system improves itself, and each updated version repeats the process. As agent harnesses increasingly shape how language models use context, tools, and feedback, evolving those harnesses offers a plausible near-term way to realize this loop. But can today's agents improve their own harnesses? Do these gains generalize to unseen tasks? Which harness changes help? To answer these questions, we introduce RSIBench, a benchmark that tests whether agents can improve their own harnesses. At each round, an agent uses task trajectories to revise its open-source Pi harness, while the model weights remain fixed. If a harness revision improves performance on training tasks, it replaces the current harness. The agent then uses the revised harness to solve tasks and propose the next revision. Unlike most prior work, we evaluate the final harness on held-out tasks. We evaluate seven models on 100 tasks across Terminal, Environment Learning, Software Engineering, and Science. We define RSI lift as the final harness's held-out score minus the initial harness's held-out score. Claude Opus 5 achieves an RSI lift of +8.33 percentage points (pp) across all held-out tasks. However, for GPT-5.5, the overall gain is small (+0.55 pp) and uneven: it improves on Science training tasks but loses 8.33 pp on held-out tasks, and cross-domain transfer varies across source-target pairs, underscoring the importance of evaluating RSI on held-out tasks. Overall, RSIBench provides an empirical testbed for a concrete step toward RSI: whether a model can revise its own harness under an inherited loop and generalize those gains to unseen tasks. Code and data are available on the project page: https://rsigym.org/

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026rsibench,
  title={RSIBench: Can AI Agents Improve Their Own Harnesses?},
  author={Zhang, Yuxuan and Cao, Haoxiang and Gu, Weicheng and Xie, Weichu and Zhang, Hao and Xie, Yiwen and Xiang, Zhishang and Miao, Junwen and Song, Dingjie and Huang, Zining and Zhu, Liya and Liang, Jiarong and Wei, Cong and Zhu, Rui-Jie and Ning, Ruoxi and Huang, Haohang and Lu, Xuan and Deng, Wenlong and Ding, Jingzhe and Luo, Yifu and Jin, Zehao and Zhao, Zelin and Yu, Hao and Liu, Shukai and Wu, Siwei and Lyu, Zhiheng and Shi, Jiajun and Wang, Yu and Wang, Yueyang and Wu, Yuxuan and Zhang, Jingyuan and Zhou, Han and Du, Penghui and Qu, Xingwei and Duan, Haodong and Wu, Ziyang and Luo, Cheng and Feng, Jun and Zhang, Yuyu and Zhang, Mohan and Shen, Xiaoyu and Du, Yaxin and Yang, Chengyi and Yan, Zhiling and Li, Yuwen and Luo, Haotian and Wu, Xian and Wu, Jiajun and Li, Shaoyong and Zhu, Yipeng and Guo, Zhengkang and Zheng, Tuney and Yang, Jian and Wu, Yuhao and Lin, Chenghua and Zhang, Ge and Jiang, Dongfu and Nie, Ping and Meng, Rui and Chen, Wenhu and Yan, Shen and Allen, Kelsey R.},
  journal={arXiv preprint arXiv:2612.41450},
  year={2026}
}
```

## Enriched BibTeX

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
