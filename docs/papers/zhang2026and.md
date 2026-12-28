# Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback

- **BibTeX Citekey:** `zhang2026and`
- **Authors:** Huaisong Zhang, Hao Yu, Yuxuan Zhang, Jiahe Wang, Xinrui Chen, Haoxiang Cao, Feng Lu, Wendong Zhang, Changqian Yu, Chun Yuan
- **Date:** 2026-06-04
- **Venue:** NeurIPS 2026
- **arXiv:** https://arxiv.org/abs/2606.06113
- **DOI:** https://doi.org/10.48550/arxiv.2606.06113
- **PDF:** https://arxiv.org/pdf/2606.06113.pdf
- **OpenAlex:** https://openalex.org/W7163668630
- **Source Code:** https://github.com/nianbai006/SDG
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026and.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026and.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026and.json
- **Topics:** Multimodal Video, Image Synthesis & Visual Evaluation, Post-Training, Reward Modeling & Reasoning

## Abstract

Despite generating increasingly photorealistic images, text-to-image (T2I) models still exhibit localized, subtle, and structurally complex failures. Diagnosing these failures requires instance-level feedback that answers where a defect occurs, what type it is, why it is defective, and its importance to overall image quality. While recent dense-feedback methods move beyond scalar supervision, their heatmap-centric representations still formulate diagnosis as pixel-field regression, making it difficult to localize variable-cardinality defects and bind semantic reasons to individual failures. To address this representation bottleneck, we propose Structured Defect Grounding (SDG), which casts T2I diagnosis as structured set prediction by modeling each defect as a (location, type, reason, importance) tuple. To make this formulation trainable and measurable, we introduce SDG-30K, a 30K-image dataset with box-grounded annotations across four modern T2I generators, together with a dedicated evaluation protocol, SDG-Eval. Building on this structured representation, we further present a diagnosis-to-alignment framework in which a Vision-Language Model (VLM) serves as the SDG detector, and BoxFlow-GRPO converts predicted defect sets into box-derived, importance-weighted spatial rewards for diffusion model alignment. Extensive experiments show that our SDG detector outperforms leading proprietary VLMs on structured defect grounding, while SDG-guided rewards consistently improve T2I alignment and support localized image refinement. These results establish SDG as a unified, instance-level interface for diagnosing, evaluating, and enhancing modern generative models.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026and,
  title={Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback},
  author={Zhang, Huaisong and Yu, Hao and Zhang, Yuxuan and Wang, Jiahe and Chen, Xinrui and Cao, Haoxiang and Lu, Feng and Zhang, Wendong and Yu, Changqian and Yuan, Chun},
  journal={arXiv preprint arXiv:2606.06113},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{zhang2026and,
  title={{Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback}},
  author={Huaisong Zhang and Hao Yu and Yuxuan Zhang and Jiahe Wang and Xinrui Chen and Haoxiang Cao and Feng Lu and Wendong Zhang and Changqian Yu and Chun Yuan},
  journal={arXiv preprint arXiv:2606.06113},
  year={2026},
  eprint={2606.06113},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2606.06113},
  url={https://arxiv.org/abs/2606.06113}
}
```
