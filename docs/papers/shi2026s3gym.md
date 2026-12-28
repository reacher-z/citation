# S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?

- **BibTeX Citekey:** `shi2026s3gym`
- **Authors:** Jiajun Shi, Siyuan Tao, Yuhao Wu, Zexuan Wang, Jingyuan Zhang, Jiaheng Liu, Xinping Lei, Xinrong Zhang, Siyuan Fang, Zhewen Tan, Tianle Cai, Junhao Fang, Jiameng Huang, Yueyang Wang, Jinkai Liu, Yuxuan Zhang, Jian Yang, Zhoujun Li, Shen Yan, Wenhao Huang, Ge Zhang
- **Date:** 2026-08-31
- **Venue:** arXiv preprint arXiv:2608.31100
- **arXiv:** https://arxiv.org/abs/2608.31100
- **DOI:** https://doi.org/10.48550/arxiv.2608.31100
- **PDF:** https://arxiv.org/pdf/2608.31100.pdf
- **OpenAlex:** https://openalex.org/W7204896194
- **Project Page:** https://self-developing-agents.github.io/
- **Canonical HTML:** https://yuxuan.world/citation/papers/shi2026s3gym.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/shi2026s3gym.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/shi2026s3gym.json
- **Topics:** Agent Benchmarks & Real-World Evaluation, Self-Evolving Agents & Agent Harnesses

## Abstract

Large language models (LLMs) increasingly interact with external environments and accumulate substantial behavioral experience, yet existing agent benchmarks largely evaluate them as fixed policies. It therefore remains unclear whether an agent can actively test its behavior, judge the resulting experience, and use that experience to improve future decisions. We introduce S3Gym, an interactive benchmark for evaluating LLM self-improvement through three coupled capabilities: Self-Testing, Self-Judging, and Self-Improvement. S3Gym separates permissive exploration from strict held-out evaluation and instantiates this protocol in seven text-based games with executable environment verifiers. We evaluate three pathways for incorporating interaction experience: direct History ICL, score-conditioned Summary Memory, and parameter Training. Our experiments reveal that self-improvement is neither automatic nor uniform. Context-level experience improves performance for several model–game pairs, but the most effective pathway depends strongly on the task structure: summaries are beneficial when experience can be compressed into reusable strategic rules, yet often underperform raw history when success depends on precise, state-contingent information. Parameter training produces substantial gains on some tasks, but also exhibits unstable improvement and severe negative transfer on others. These findings show that recognizing successful actions is insufficient; agents must also transform feedback into executable and transferable policies. S3Gym provides a unified framework for diagnosing this process and identifying the bottlenecks that prevent agents from translating interaction experience into reliable self-improvement.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{shi2026s3gym,
  title={S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?},
  author={Shi, Jiajun and Tao, Siyuan and Wu, Yuhao and Wang, Zexuan and Zhang, Jingyuan and Liu, Jiaheng and Lei, Xinping and Zhang, Xinrong and Fang, Siyuan and Tan, Zhewen and others},
  journal={arXiv preprint arXiv:2608.31100},
  year={2026}
}
```

## Enriched BibTeX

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
