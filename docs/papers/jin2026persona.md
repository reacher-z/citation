# Persona Dosing: Calibrated Activation Steering for Graded Trait Control

- **BibTeX Citekey:** `jin2026persona`
- **Authors:** Zehao Jin, Junran Wang, Ruixuan Deng, Jiahao Chen, Jingyuan Zhang, Yuxuan Zhang, Xinjie Shen
- **Date:** 2026-09-28
- **Venue:** arXiv preprint arXiv:2609.36388
- **arXiv:** https://arxiv.org/abs/2609.36388
- **DOI:** https://doi.org/10.48550/arxiv.2609.36388
- **PDF:** https://arxiv.org/pdf/2609.36388.pdf
- **OpenAlex:** https://openalex.org/W7214977243
- **Canonical HTML:** https://yuxuan.world/citation/papers/jin2026persona.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/jin2026persona.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/jin2026persona.json
- **Topics:** Post-Training, Reward Modeling & Reasoning

## Abstract

An activation-steering coefficient sets intervention strength, but requesting a particular degree of persona expression requires a behavioral scale. We study persona dosing: controlling a language model through a trait description and a requested mean intensity. PersonaDose specializes a shared, description-conditioned FLAS controller on persona responses, then calibrates its flow time against measured trait expression. Training responses are not paired with requested target intensities. Across Llama-3.1-8B, Qwen3-8B, and Gemma-3-4B, PersonaDose raises core-trait expression at the Persona Vectors coherence floor of 75 by 33.2, 18.3, and 17.8 points over contrastive activation addition. Calibration-selected settings retain an expression advantage on held-out questions, although the coherence floor does not hold for every trait there. Across seven trained traits, calibrated requests yield mean targeting errors of 4.7-6.2 points over 14-22 calibration-reachable targets out of 28 per model. These results separate the behavioral range learned by a controller from the accuracy of requests within that range.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{jin2026persona,
  title={Persona Dosing: Calibrated Activation Steering for Graded Trait Control},
  author={Jin, Zehao and Wang, Junran and Deng, Ruixuan and Chen, Jiahao and Zhang, Jingyuan and Zhang, Yuxuan and Shen, Xinjie},
  journal={arXiv preprint arXiv:2609.36388},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{jin2026persona,
  title={{Persona Dosing: Calibrated Activation Steering for Graded Trait Control}},
  author={Zehao Jin and Junran Wang and Ruixuan Deng and Jiahao Chen and Jingyuan Zhang and Yuxuan Zhang and Xinjie Shen},
  journal={arXiv preprint arXiv:2609.36388},
  year={2026},
  eprint={2609.36388},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.36388},
  url={https://arxiv.org/abs/2609.36388}
}
```
