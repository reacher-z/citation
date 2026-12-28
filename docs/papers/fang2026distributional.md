# Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework

- **BibTeX Citekey:** `fang2026distributional`
- **Authors:** Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, Dingjie Song, Yexin Liu, Hao Wang, Harry Yang, Qiang Sun, Yuan Yuan
- **Date:** 2026-07-17
- **Venue:** arXiv preprint arXiv:2607.15933
- **arXiv:** https://arxiv.org/abs/2607.15933
- **DOI:** https://doi.org/10.48550/arxiv.2607.15933
- **PDF:** https://arxiv.org/pdf/2607.15933.pdf
- **OpenAlex:** https://openalex.org/W7169804944
- **Project Page:** https://vq-research.github.io/Wasserstein-VQ/
- **Source Code:** https://github.com/VQ-Research/Wasserstein-VQ
- **Canonical HTML:** https://yuxuan.world/citation/papers/fang2026distributional.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/fang2026distributional.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/fang2026distributional.json
- **Topics:** Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

The effectiveness of modern visual representation learning and autoregressive models critically depends on vector quantization (VQ), which discretizes continuous feature representations using a learnable codebook. Despite its widespread use, existing VQ methods often suffer from training instability and codebook collapse, arising from gradient mismatch induced by the straight-through estimator and the under-utilization of code vectors. In this work, we show that both issues can be traced to a fundamental mismatch between the distributions of feature vectors and code vectors, leading to inefficient representation and information loss. Building on this observation, we propose a distributional matching framework for vector quantization. We introduce principled criteria for desirable VQ behavior and demonstrate through theoretical analysis and empirical evaluation that aligning feature and code vector distributions provides a unifying mechanism for mitigating training instability and codebook collapse. We instantiate this framework using a Wasserstein-based objective with an efficient closed-form under a mild Gaussian approximation, and further show that a nonparametric alternative based on maximum mean discrepancy yields comparable performance. Extensive experiments on visual tokenization benchmarks support the effectiveness and robustness of the proposed approach.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{fang2026distributional,
  title={Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework},
  author={Fang, Xianghong and Guo, Litao and Chen, Hengchao and Zhang, Yuxuan and Song, Dingjie and Liu, Yexin and Wang, Hao and Yang, Harry and Sun, Qiang and Yuan, Yuan and others},
  journal={arXiv preprint arXiv:2607.15933},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{fang2026distributional,
  title={{Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework}},
  author={Xianghong Fang and Litao Guo and Hengchao Chen and Yuxuan Zhang and XiaofanXia and Dingjie Song and Yexin Liu and Hao Wang and Harry Yang and Qiang Sun and Yuan Yuan},
  journal={arXiv preprint arXiv:2607.15933},
  year={2026},
  eprint={2607.15933},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2607.15933},
  url={https://arxiv.org/abs/2607.15933}
}
```
