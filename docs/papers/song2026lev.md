# LEV: Thinking Fast and Deep with Looped Decision Models

- **BibTeX Citekey:** `song2026lev`
- **Authors:** Dingjie Song, Zhiling Yan, Yuxuan Zhang, Lichao Sun
- **Date:** 2026-10-14
- **Venue:** arXiv preprint arXiv:2610.20951
- **arXiv:** https://arxiv.org/abs/2610.20951
- **DOI:** https://doi.org/10.48550/arxiv.2610.20951
- **PDF:** https://arxiv.org/pdf/2610.20951.pdf
- **OpenAlex:** https://openalex.org/W7222712179
- **Project Page:** https://openlair.github.io/lev/
- **Source Code:** https://github.com/OpenLAIR/lev
- **Canonical HTML:** https://yuxuan.world/citation/papers/song2026lev.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/song2026lev.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/song2026lev.json
- **Topics:** Post-Training, Reward Modeling & Reasoning

## Abstract

Decision models answer typed questions about an input with one probability per option, computed in a single forward pass without generating text. Like the fast System 1 of dual-process theory, they answer at once, but their depth is fixed at training time, so they spend the same computation on easy and hard questions. Models that reason in generated text can think longer, but they pay for every extra step in decoded tokens. We present LEV, a decision model that thinks deeper by rerunning its layers in a loop instead of generating tokens. LEV builds on a language model pretrained as a loop, reads the options after every loop step and trains all steps jointly, so one checkpoint can answer at any depth. On three looped backbones, accuracy rises with depth on the same weights, mostly on hard questions, and a 2.6B LEV goes from 63.2% at depth one to 76.2% at depth four on JevBench. On-demand depth, set per question by a small stopper with a threshold fitted on unlabelled requests, saves 15% to 24% of the computation at a cost of under one accuracy point, level with or slightly above a fixed mix of depths. On a locked test set, the 1.4B and 3B models are 5.4 to 8.8 points more accurate than dense (non-looped) models and cascades of the same latency below 50 ms.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{song2026lev,
  title={LEV: Thinking Fast and Deep with Looped Decision Models},
  author={Song, Dingjie and Yan, Zhiling and Zhang, Yuxuan and Sun, Lichao},
  journal={arXiv preprint arXiv:2610.20951},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{song2026lev,
  title={{LEV: Thinking Fast and Deep with Looped Decision Models}},
  author={Dingjie Song and Zhiling Yan and Yuxuan Zhang and Lichao Sun},
  journal={arXiv preprint arXiv:2610.20951},
  year={2026},
  eprint={2610.20951},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.20951},
  url={https://arxiv.org/abs/2610.20951}
}
```
