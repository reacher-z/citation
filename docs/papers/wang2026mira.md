# MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection

- **BibTeX Citekey:** `wang2026mira`
- **Authors:** Haowen Wang, Yaxin Du, Jian Yang, Jiajun Wu, Shukai Liu, Yuxuan Zhang, Pingjie Wang, Siheng Chen, Tuney Zheng, Ming Zhou, Xianglong Liu, Bryan Dai
- **Date:** 2026-05-28
- **Venue:** arXiv preprint arXiv:2605.30288
- **arXiv:** https://arxiv.org/abs/2605.30288
- **DOI:** https://doi.org/10.48550/arxiv.2605.30288
- **PDF:** https://arxiv.org/pdf/2605.30288.pdf
- **OpenAlex:** https://openalex.org/W7162762457
- **Project Page:** https://huggingface.co/collections/Multilingual-Multimodal-NLP/mira
- **Canonical HTML:** https://yuxuan.world/citation/papers/wang2026mira.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wang2026mira.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wang2026mira.json
- **Topics:** Retrieval, Embeddings, Agent Memory & Data Curation, Post-Training, Reward Modeling & Reasoning

## Abstract

Mid-training has become an important stage in modern LLM development, using large-scale curated mixtures to strengthen capabilities before final post-training. Its data selection problem is distinct: the data are optimized under a pretraining-style objective at near-pretraining scale, but are curated toward downstream capabilities and drawn from heterogeneous sources with different formats and training roles. As a result, effective selection requires both scalability and source-adaptive semantic criteria. Existing model-based methods scale well, but provide only implicit quality signals. Semantic selection methods offer stronger judgments, but usually assume fixed rubrics or standardized data formats. To address this mismatch, we propose MIRA, a source-aware filtering framework based on self-anchored rubric discovery. The key idea is to make rubric construction part of data selection: MIRA first discovers what should be evaluated for each source group, then distills those judgments into scalable student scorers for full-corpus filtering. On code-oriented mid-training with 21 sources and 5 source groups, MIRA outperforms selection baselines across nine code benchmarks and matches the full-corpus run while using only half the tokens.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wang2026mira,
  title={MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection},
  author={Wang, Haowen and Du, Yaxin and Yang, Jian and Wu, Jiajun and Liu, Shukai and Zhang, Yuxuan and Wang, Pingjie and Chen, Siheng and Zheng, Tuney and Zhou, Ming and others},
  journal={arXiv preprint arXiv:2605.30288},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{wang2026mira,
  title={{MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection}},
  author={Haowen Wang and Yaxin Du and Jian Yang and Jiajun Wu and Shukai Liu and Yuxuan Zhang and Pingjie Wang and Siheng Chen and Tuney Zheng and Ming Zhou and Xianglong Liu and Bryan Dai},
  journal={arXiv preprint arXiv:2605.30288},
  year={2026},
  eprint={2605.30288},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2605.30288},
  url={https://arxiv.org/abs/2605.30288}
}
```
