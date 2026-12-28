# ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement

- **BibTeX Citekey:** `wu2026modularrsi`
- **Authors:** Siwei Wu, Jincheng Ren, Yizhi Li, Haau-Sing Li, Chengran Yang, Xudong Ma, Yuxuan Zhang, Weicheng Gu, Jian Yang, Riza Batista-Navarro, Chuanyi Zhang, Xianglong Liu, Ming Zhou, Bryan Dai, Chenghua Lin
- **Date:** 2026-09-14
- **Venue:** arXiv preprint arXiv:2609.14857
- **arXiv:** https://arxiv.org/abs/2609.14857
- **DOI:** https://doi.org/10.48550/arxiv.2609.14857
- **PDF:** https://arxiv.org/pdf/2609.14857.pdf
- **OpenAlex:** https://openalex.org/W7213359549
- **Source Code:** https://github.com/IQuestLab/ModularRSI
- **Canonical HTML:** https://yuxuan.world/citation/papers/wu2026modularrsi.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wu2026modularrsi.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wu2026modularrsi.json
- **Topics:** Self-Evolving Agents & Agent Harnesses

## Abstract

Recent work extends recursive self-improvement (RSI) to agent harnesses for long-horizon coding and terminal tasks, enabling agents to improve execution mechanisms from experience. However, generalizable harness RSI remains challenging. First, evolving harnesses on evaluation benchmarks or their subsets makes it difficult to distinguish reusable improvements from benchmark-specific adaptation. Second, single-trajectory updates can conflate systematic harness deficiencies with instance-specific reasoning and solution details, producing modifications that transfer poorly to unseen tasks. Third, localizing recurring behavioral deficiencies within monolithic harnesses is difficult, while whole-harness optimization can entangle unrelated mechanisms and complicate attribution and validation. We propose ModularRSI, a benchmark-disjoint, contrastive, and modular framework for generalizable harness evolution. ModularRSI contrasts successful and failed trajectories for the same task and aggregates evidence across tasks to identify recurring behavioral deficiencies. It decomposes the evolvable harness into five functional modules: Agent Loop, Tool Use, Observation Management, Context Management, and Task Completion Detection. Each module evolves independently within a restricted modification scope, followed by an integration stage that combines the evolved modules into a unified harness and resolves potential conflicts. To support benchmark-disjoint evolution, we curate 2,000 executable evolution tasks from external sources that are disjoint from downstream evaluation benchmarks. Experiments on TB2.0 and SWE-Bench Verified show consistent improvements on unseen in-domain and cross-domain tasks, with the evolved harness also transferring across different foundation models.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wu2026modularrsi,
  title={ModularRSI: Modular and generalizable recursive harness self-improvement},
  author={Wu, Siwei and Ren, Jincheng and Li, Yizhi and Li, Haau-Sing and Yang, Chengran and Ma, Xudong and Zhang, Yuxuan and Gu, Weicheng and Yang, Jian and Batista-Navarro, Riza and others},
  journal={arXiv preprint arXiv:2609.14857},
  year={2026}
}
```

## Enriched BibTeX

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
