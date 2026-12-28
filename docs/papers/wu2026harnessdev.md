# HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?

- **BibTeX Citekey:** `wu2026harnessdev`
- **Authors:** Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Xinping Lei, Qingshui Gu, Yuxuan Zhang, Zexuan Wang, Chen He, Chen Huang, Maojia Song, Zhiyuan Zeng, Shaowen Wang, Jinkai Liu, Yunfeng Shi, Jiaheng Liu, Shen Yan, Wenhao Huang, Ge Zhang, Wenxuan Zhang
- **Date:** 2026-09-01
- **Venue:** arXiv preprint arXiv:2609.01437
- **arXiv:** https://arxiv.org/abs/2609.01437
- **DOI:** https://doi.org/10.48550/arxiv.2609.01437
- **PDF:** https://arxiv.org/pdf/2609.01437.pdf
- **OpenAlex:** https://openalex.org/W7206192636
- **Project Page:** https://self-developing-agents.github.io/
- **Canonical HTML:** https://yuxuan.world/citation/papers/wu2026harnessdev.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wu2026harnessdev.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wu2026harnessdev.json
- **Topics:** Agent Benchmarks & Real-World Evaluation, Self-Evolving Agents & Agent Harnesses

## Abstract

As agents move from research prototypes to deployed tools, their capability increasingly depends on model-external execution infrastructure, commonly termed the agent harness. Changing this harness while holding model weights fixed can substantially alter task performance. Current agent evaluations typically report downstream performance under a chosen harness, leaving a model's ability to develop the harness itself comparatively underexplored. We introduce HarnessDev, a benchmark that shifts the unit of evaluation from task outputs to runnable infrastructure. HarnessDev covers two stages. In Creation, the agent starts from a minimal seed and a small number of cases, then builds a complete execution system. In Evolution, it starts from its own created harness and iteratively revises it using downstream execution feedback, with the goal of improving benchmark performance. We then evaluate each constructed harness on capability (task success on held-out benchmarks) and efficiency (execution-token cost). The reported Creation results cover six creator LLMs, four domains, and five downstream benchmarks totaling 2,207 unique downstream instances, with hidden evaluation tasks withheld from development. We find that generated harnesses remain substantially behind mature human-engineered references on code and on search and research, while matching or exceeding the selected references on writing and machine-learning experimentation, with large variation in execution cost. Evolution produces some performance gains, but they are unstable and transfer only partially to held-out tasks. Experiments with a fixed runtime model further show that the gains depend strongly on the model executing the harness, indicating limited transfer across models.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wu2026harnessdev,
  title={HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?},
  author={Wu, Yuhao and Zhang, Jingyuan and Shi, Jiajun and Lei, Xinping and Gu, Qingshui and Zhang, Yuxuan and Wang, Zexuan and He, Chen and Huang, Chen and Song, Maojia and others},
  journal={arXiv preprint arXiv:2609.01437},
  year={2026}
}
```

## Enriched BibTeX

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
