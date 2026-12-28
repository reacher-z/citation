# Omni2Vec: From Omni-Modal Language Models to Unified Embeddings

- **BibTeX Citekey:** `lu2026omni2vec`
- **Authors:** Xuan Lu, Haohang Huang, Qiang Li, Weixiong Lin, Anhao Zhao, Junlong Tong, Yuxuan Zhang, Rui Meng, Xiaoyu Shen
- **Date:** 2026-12-06
- **Venue:** arXiv preprint arXiv:2612.09747
- **arXiv:** https://arxiv.org/abs/2612.09747
- **DOI:** https://doi.org/10.48550/arxiv.2612.09747
- **PDF:** https://arxiv.org/pdf/2612.09747.pdf
- **OpenAlex:** https://openalex.org/W7248844880
- **Project Page:** https://lux-1997.github.io/omni2vec/
- **Source Code:** https://github.com/EIT-NLP/Omni2Vec
- **Canonical HTML:** https://yuxuan.world/citation/papers/lu2026omni2vec.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/lu2026omni2vec.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/lu2026omni2vec.json
- **Topics:** Retrieval, Embeddings, Agent Memory & Data Curation, Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

Recent advances in omni-modal large language models (Omni LLMs) offer unprecedented opportunities for learning unified representations across text, images, videos, and audio. However, how to effectively transfer their capabilities into general-purpose embedding models remains underexplored. We introduce Omni2Vec, the first fully open framework for transforming Omni LLMs into unified embedding models for any-to-any multimodal retrieval. Our training recipe combines balanced data exposure, source-homogeneous batching, and multi-positive contrastive learning to accommodate heterogeneous retrieval tasks. Using approximately three million training exposures exclusively from public datasets, Omni2Vec achieves an overall score of 54.7 across 190 tasks on MMEB-V3, outperforming all baselines in our public-data and comparable-scale evaluation. Through systematic experiments, we characterize the interplay between data and model scaling and identify effective strategies for training omni-modal embeddings, including KL distillation, which yields a 3.27-point improvement on video tasks under a matched training budget. Comparisons with models trained on substantially larger corpora suggest considerable potential for further scaling. Beyond semantic alignment, we demonstrate that target-modality preferences can be effectively controlled through lightweight query calibration without modifying the encoder or candidate index. We release the complete training and evaluation pipeline, including data construction recipes, training data, training logs, intermediate checkpoints, model weights, and comprehensive evaluation results, providing a fully reproducible foundation for future research on omni-modal embeddings. Code and models are available at https://github.com/EIT-NLP/Omni2Vec

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{lu2026omni2vec,
  title={Omni2Vec: From Omni-Modal Language Models to Unified Embeddings},
  author={Lu, Xuan and Huang, Haohang and Li, Qiang and Lin, Weixiong and Zhao, Anhao and Tong, Junlong and Zhang, Yuxuan and Meng, Rui and Shen, Xiaoyu},
  journal={arXiv preprint arXiv:2612.09747},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{lu2026omni2vec,
  title={{Omni2Vec: From Omni-Modal Language Models to Unified Embeddings}},
  author={Xuan Lu and Haohang Huang and Qiang Li and Weixiong Lin and Anhao Zhao and Junlong Tong and Yuxuan Zhang and Rui Meng and Xiaoyu Shen},
  journal={arXiv preprint arXiv:2612.09747},
  year={2026},
  eprint={2612.09747},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arxiv.2612.09747},
  url={https://arxiv.org/abs/2612.09747}
}
```
