# Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study

- **BibTeX Citekey:** `fang2025enhancing`
- **Authors:** Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, Dingjie Song, Yexin Liu, Hao Wang, Harry Yang, Yuan Yuan, Qiang Sun
- **Date:** 2025-06-18
- **Venue:** arXiv preprint arXiv:2506.15078
- **arXiv:** https://arxiv.org/abs/2506.15078
- **DOI:** https://doi.org/10.48550/arxiv.2506.15078
- **PDF:** https://arxiv.org/pdf/2506.15078.pdf
- **OpenAlex:** https://openalex.org/W4415333477
- **Source Code:** https://github.com/VQ-Research/Wasserstein-VQ
- **Canonical HTML:** https://yuxuan.world/citation/papers/fang2025enhancing.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/fang2025enhancing.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/fang2025enhancing.json
- **Topics:** Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

The success of autoregressive models largely depends on the effectiveness of vector quantization, a technique that discretizes continuous features by mapping them to the nearest code vectors within a learnable codebook. Two critical issues in existing vector quantization methods are training instability and codebook collapse. Training instability arises from the gradient discrepancy introduced by the straight-through estimator, especially in the presence of significant quantization errors, while codebook collapse occurs when only a small subset of code vectors are utilized during training. A closer examination of these issues reveals that they are primarily driven by a mismatch between the distributions of the features and code vectors, leading to unrepresentative code vectors and significant data information loss during compression. To address this, we employ the Wasserstein distance to align these two distributions, achieving near 100% codebook utilization and significantly reducing the quantization error. Both empirical and theoretical analyses validate the effectiveness of the proposed approach.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{fang2025enhancing,
  title={Enhancing vector quantization with distributional matching: A theoretical and empirical study},
  author={Fang, Xianghong and Guo, Litao and Chen, Hengchao and Zhang, Yuxuan and Song, Dingjie and Liu, Yexin and Wang, Hao and Yang, Harry and Yuan, Yuan and Sun, Qiang and others},
  journal={arXiv preprint arXiv:2506.15078},
  year={2025}
}
```

## Enriched BibTeX

```bibtex
@article{fang2025enhancing,
  title={{Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study}},
  author={Xianghong Fang and Litao Guo and Hengchao Chen and Yuxuan Zhang and XiaofanXia and Dingjie Song and Yexin Liu and Hao Wang and Harry Yang and Yuan Yuan and Qiang Sun},
  journal={arXiv preprint arXiv:2506.15078},
  year={2025},
  eprint={2506.15078},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2506.15078},
  url={https://arxiv.org/abs/2506.15078}
}
```
