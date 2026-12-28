# Watch Before You Answer: Learning from Visually Grounded Post-Training

- **BibTeX Citekey:** `zhang2026watch`
- **Authors:** Yuxuan Zhang, EunJeong Hwang, Huaisong Zhang, Penghui Du, Yiming Jia, Dongfu Jiang, Xuan He, Shenhui Zhang, Ping Nie, Peter West, Kelsey R. Allen
- **Date:** 2026-04-06
- **Venue:** arXiv preprint arXiv:2604.05117
- **arXiv:** https://arxiv.org/abs/2604.05117
- **DOI:** https://doi.org/10.48550/arxiv.2604.05117
- **PDF:** https://arxiv.org/pdf/2604.05117.pdf
- **OpenAlex:** https://openalex.org/W7151851585
- **Project Page:** https://vidground.etuagi.com/
- **Source Code:** https://github.com/reacher-z/vidground
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026watch.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026watch.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026watch.json
- **Topics:** Multimodal Video, Image Synthesis & Visual Evaluation, Post-Training, Reward Modeling & Reasoning, Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

It is critical for vision-language models (VLMs) to comprehensively understand visual, temporal, and textual cues. However, despite rapid progress in multimodal modeling, video understanding performance still lags behind text-based reasoning. In this work, we find that progress is even worse than previously assumed: commonly reported long video understanding benchmarks contain 40-60% of questions that can be answered using text cues alone. Furthermore, we find that these issues are also pervasive in widely used post-training datasets, potentially undercutting the ability of post-training to improve VLM video understanding performance. Guided by this observation, we introduce VidGround as a simple yet effective solution: using only the actual visually grounded questions without any linguistic biases for post-training. When used in tandem with RL-based post-training algorithms, this simple technique improves performance by up to 6.2 points relative to using the full dataset, while using only 69.1% of the original post-training data. Moreover, we show that data curation with a simple post-training algorithm outperforms several more complex post-training techniques, highlighting that data quality is a major bottleneck for improving video understanding in VLMs. These results underscore the importance of curating post-training data and evaluation benchmarks that truly require visual grounding to advance the development of more capable VLMs. Project page: http://vidground.etuagi.com.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026watch,
  title={Watch before you answer: Learning from visually grounded post-training},
  author={Zhang, Yuxuan and Hwang, EunJeong and Zhang, Huaisong and Du, Penghui and Jia, Yiming and Jiang, Dongfu and He, Xuan and Zhang, Shenhui and Nie, Ping and West, Peter and others},
  journal={arXiv preprint arXiv:2604.05117},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{zhang2026watch,
  title={{Watch Before You Answer: Learning from Visually Grounded Post-Training}},
  author={Yuxuan Zhang and EunJeong Hwang and Huaisong Zhang and Penghui Du and Yiming Jia and Dongfu Jiang and Xuan He and Shenhui Zhang and Ping Nie and Peter West and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2604.05117},
  year={2026},
  eprint={2604.05117},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2604.05117},
  url={https://arxiv.org/abs/2604.05117}
}
```
