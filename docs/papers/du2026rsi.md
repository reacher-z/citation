# RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement

- **BibTeX Citekey:** `du2026rsi`
- **Authors:** Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, Jiajun Wang, Sijie Chen, Zehui Liu, Yuxin Zhang, Weicheng Gu, Julian Zhang, Zixing Lei, Siheng Chen
- **Date:** 2026-09-28
- **Venue:** arXiv preprint arXiv:2609.35561
- **arXiv:** https://arxiv.org/abs/2609.35561
- **DOI:** https://doi.org/10.48550/arxiv.2609.35561
- **PDF:** https://arxiv.org/pdf/2609.35561.pdf
- **OpenAlex:** https://openalex.org/W7214774070
- **Source Code:** https://github.com/DorothyDUUU/RSI-Master
- **Canonical HTML:** https://yuxuan.world/citation/papers/du2026rsi.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/du2026rsi.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/du2026rsi.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Post-Training, Reward Modeling & Reasoning, Scientific AI, Peer Review & Academic Workflows

## Abstract

Recursive self-improvement (RSI) seeks to enable AI systems to participate in improving their own capabilities. A concrete pathway is autonomous model development, where agents iteratively explore post-training strategies to improve a base model. This setting faces two challenges: agents may exploit open-ended experimental actions through hacking, and repeated experimentation may lead to strategy lock-in, where an early direction is refined rather than reconsidered. We introduce RSI-Master, which addresses the two challenges at two levels: regularize step-wise actions, avoiding hacking behaviors, and promote well-structured exploration of research directions, avoiding strategy lock-in. RSI-Master consists of an Experiment OS, which enables regularized experimental actions and maintains persistent, traceable experimental records, and Reviewer-Guided Research Orchestration, which organizes Workers and Reviewers in a dynamically growing research DAG. Workers explore diverse research directions and Reviewers compare evidence across related experiments for subsequent explorations. On PostTrainBench with Qwen3-4B-Base, it averages 54.49 versus 46.53 for the strongest agent baseline, with a 0.0% hacking rate. Scaling to 35B model, RSI-Master surpasses the human-developed Instruct model on LiveCodeBench-v6 (41.21 vs. 37.36) and SciCode, and reaches a nonzero score on HorizonMath, a benchmark of unsolved research problems on which most frontier models score near zero.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{du2026rsi,
  title={RSI-Master: Structuring experiments to guide autonomous model improvement},
  author={Du, Yaxin and Yang, Xiyuan and Zhou, Zhifan and Ge, Yujie and Wang, Cheng and Wang, Jiajun and Chen, Sijie and Liu, Zehui and Zhang, Yuxin and Gu, Weicheng and others},
  journal={arXiv preprint arXiv:2609.35561},
  year={2026}
}
```

## Enriched BibTeX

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
