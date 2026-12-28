# WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?

- **BibTeX Citekey:** `zhang2026websitebench`
- **Authors:** Yuxuan Zhang, Yiwen Xie, Haoxiang Cao, Shaoyong Li, Hao Zhang, Dingjie Song, Junwen Miao, Tianlin Qu, Xinyang Bai, Yuxuan Wu, Jiarong Liang, Songcheng Cai, Qiulin Shang, Qiqi Lin, Rui-Jie Zhu, Cong Wei, Ruoxi Ning, Ziyang Wu, Yubo Wang, Cheng Luo, Haowen Xue, Yanfu Chen, Yulin Qiu, Liya Zhu, Zonglin Wu, Yipeng Zhu, Xinrui Qin, Xiangchao Chen, Zelin Zhao, Zining Huang, Yueyang Wang, Zehao Jin, Wenlong Deng, Jingyuan Zhang, Mingyang Gao, Jingzhe Ding, Xingwei Qu, Jiajun Shi, Keming Wu, Ziyan Jiang, Weicheng Gu, Xian Wu, Xueguang Ma, Wentao Ma, Yi Lu, Yuyu Zhang, Jimmy Lin, Haodong Duan, Rui Meng, Ge Zhang, Dongfu Jiang, Wenhu Chen, Ping Nie, Shen Yan, Kelsey R. Allen
- **Date:** 2026-12-23
- **Venue:** arXiv preprint arXiv:2612.39766
- **arXiv:** https://arxiv.org/abs/2612.39766
- **DOI:** https://doi.org/10.48550/arXiv.2612.39766
- **PDF:** https://arxiv.org/pdf/2612.39766.pdf
- **OpenAlex:** https://openalex.org/W7254340424
- **Project Page:** https://website-bench.com/
- **Source Code:** https://github.com/TIGER-AI-Lab/WebsiteBench
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026websitebench.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026websitebench.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026websitebench.json
- **Topics:** Agent Benchmarks & Real-World Evaluation, GUI, Browser & Web Agent Environments

## Abstract

Can AI agents rebuild a website simply by interacting with it? We introduce WebsiteBench, a benchmark of 70 full-stack websites built and reviewed by experts. In each task, an agent has 16 hours to explore a reference website through a browser and build an offline replica that matches its appearance and behavior. The agent can revisit the reference website throughout development but has no access to its source code. We evaluate reconstructions using 46,916 hidden tests covering page responses, visual fidelity, multi-step interactions, and state persistence across restarts. Across eight frontier models, overall test pass rates range from 7.3% to 26.1%. The best-performing model, Claude Opus 5.5, passes 71.2% of tests for individual page responses but only 21.8% of tests for interactive workflows. Our trajectory analysis reveals three failure modes: (1) underexploration, (2) failure to implement observed behavior, and (3) early stopping despite substantial time remaining. Agents fail to reproduce 89.7% of the stateful workflows they explore on the reference websites. In a separate experiment on 18 websites, providing Grok 4.6 with human exploration traces increases its mean per-site score from 2.8% to 9.8%. These findings suggest that both discovering how a website works and translating that understanding into working code remain significant challenges for current AI agents. Code and data are available on the project page: https://website-bench.com/

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026websitebench,
  title={WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?},
  author={Zhang, Yuxuan and Xie, Yiwen and Cao, Haoxiang and Li, Shaoyong and Zhang, Hao and Song, Dingjie and Miao, Junwen and Qu, Tianlin and Bai, Xinyang and Wu, Yuxuan and Liang, Jiarong and Cai, Songcheng and Shang, Qiulin and Lin, Qiqi and Zhu, Rui-Jie and Wei, Cong and Ning, Ruoxi and Wu, Ziyang and Wang, Yubo and Luo, Cheng and Xue, Haowen and Chen, Yanfu and Qiu, Yulin and Zhu, Liya and Wu, Zonglin and Zhu, Yipeng and Qin, Xinrui and Chen, Xiangchao and Zhao, Zelin and Huang, Zining and Wang, Yueyang and Jin, Zehao and Deng, Wenlong and Zhang, Jingyuan and Gao, Mingyang and Ding, Jingzhe and Qu, Xingwei and Shi, Jiajun and Wu, Keming and Jiang, Ziyan and Gu, Weicheng and Wu, Xian and Ma, Xueguang and Ma, Wentao and Lu, Yi and Zhang, Yuyu and Lin, Jimmy and Duan, Haodong and Meng, Rui and Zhang, Ge and Jiang, Dongfu and Chen, Wenhu and Nie, Ping and Yan, Shen and Allen, Kelsey R.},
  journal={arXiv preprint arXiv:2612.39766},
  year={2026}
}
```

## Enriched BibTeX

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
