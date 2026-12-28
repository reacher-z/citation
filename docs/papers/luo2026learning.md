# Learning from the Self-future: On-policy Self-distillation for dLLMs

- **BibTeX Citekey:** `luo2026learning`
- **Authors:** Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu
- **Date:** 2026-06-16
- **Venue:** NeurIPS 2026
- **arXiv:** https://arxiv.org/abs/2606.18195
- **DOI:** https://doi.org/10.48550/arxiv.2606.18195
- **PDF:** https://arxiv.org/pdf/2606.18195.pdf
- **OpenAlex:** https://openalex.org/W7165002948
- **Source Code:** https://github.com/xingzhejun/d-opsd-code
- **Canonical HTML:** https://yuxuan.world/citation/papers/luo2026learning.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/luo2026learning.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/luo2026learning.json
- **Topics:** Post-Training, Reward Modeling & Reasoning

## Abstract

On-policy self-distillation (OPSD) has proven effective for post-training large language models (LLMs), yet its application to diffusion LLMs (dLLMs) remains unexplored. Existing OPSD methods are inherently autoregressive-centric. They inject privileged information via left-to-right prefix conditioning with token-level divergence supervision, a design that fundamentally conflicts with the arbitraryorder generation of dLLMs. We introduce d-OPSD, the first OPSD framework tailored for dLLMs. Our approach makes two core contributions. First, we reframe self-teacher construction by using self-generated answers as suffix conditioning, enabling the student model to learn from "self future-experience" rather than privileged prefixes. Second, we shift supervision from token-level to step-level, aligning training with the iterative denoising process of dLLMs. Experiments across four reasoning benchmarks show that d-OPSD consistently outperforms RLVR and SFT baselines with superior sample efficiency, requiring only around 10% of the optimization steps by RLVR and opening a promising pathway for dLLM posttraining. The code is available at https://github.com/xingzhejun/d-OPSD.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{luo2026learning,
  title={Learning from the Self-future: On-policy Self-distillation for dLLMs},
  author={Luo, Yifu and Chen, Zeyu and Wang, Haoyu and Hu, Xinhao and Zhang, Yuxuan and Sha, Zhizhou and Liu, Shiwei},
  journal={arXiv preprint arXiv:2606.18195},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{luo2026learning,
  title={{Learning from the Self-future: On-policy Self-distillation for dLLMs}},
  author={Yifu Luo and Zeyu Chen and Haoyu Wang and Xinhao Hu and Yuxuan Zhang and Zhizhou Sha and Shiwei Liu},
  journal={arXiv preprint arXiv:2606.18195},
  year={2026},
  eprint={2606.18195},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2606.18195},
  url={https://arxiv.org/abs/2606.18195}
}
```
