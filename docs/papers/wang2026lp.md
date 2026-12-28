# LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning

- **BibTeX Citekey:** `wang2026lp`
- **Authors:** Yueyang Wang, Baolong Bi, Shuo Lu, Jingyuan Zhang, Jiajun Shi, Yuxuan Zhang
- **Date:** 2026-07-06
- **Venue:** arXiv preprint arXiv:2607.04733
- **arXiv:** https://arxiv.org/abs/2607.04733
- **DOI:** https://doi.org/10.48550/arxiv.2607.04733
- **PDF:** https://arxiv.org/pdf/2607.04733.pdf
- **OpenAlex:** https://openalex.org/W7167580395
- **Canonical HTML:** https://yuxuan.world/citation/papers/wang2026lp.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wang2026lp.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wang2026lp.json
- **Topics:** Post-Training, Reward Modeling & Reasoning

## Abstract

Supervised fine-tuning (SFT) is widely used to adapt pretrained language models to downstream domains, but can over-specialize the model and degrade its pre-existing capabilities. Standard cross-entropy drives probability mass onto the observed target token and can make plausible alternatives that the pretrained model itself endorsed vanish. Using Shannon and Renyi entropies, we show that pretrained next-token distributions exhibit a regular multimodal structure, with entropy peaks corresponding to different numbers of plausible alternatives. Motivated by this observation, we propose LP-SFT, a Local-Preserving Supervised Fine-Tuning objective with two key design principles: it removes the supervised token from a local top-K candidate set to avoid conflict with cross-entropy, and applies a locally normalized KL loss to preserve relative preferences among the remaining non-label alternatives. Across mixed-domain and domain-specific fine-tuning experiments, LP-SFT consistently outperforms standard SFT and recent baselines in aggregate performance while keeping base-endorsed alternatives from vanishing, achieving a favorable balance between single-sample accuracy and finite-budget solution accessibility, as measured by pass@1 and pass@k, respectively, with only a modest increase in training cost.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wang2026lp,
  title={LP-SFT: Local-Preserving Supervised Fine-Tuning via Multimodal Entropy Structure},
  author={Wang, Yueyang and Bi, Baolong and Lu, Shuo and Zhang, Jingyuan and Shi, Jiajun},
  journal={arXiv preprint arXiv:2607.04733},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{wang2026lp,
  title={{LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning}},
  author={Yueyang Wang and Baolong Bi and Shuo Lu and Jingyuan Zhang and Jiajun Shi and Yuxuan Zhang},
  journal={arXiv preprint arXiv:2607.04733},
  year={2026},
  eprint={2607.04733},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2607.04733},
  url={https://arxiv.org/abs/2607.04733}
}
```
