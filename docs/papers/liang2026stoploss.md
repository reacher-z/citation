# StopLoss: Teaching Agents to Predict Failure and Stop Early

- **BibTeX Citekey:** `liang2026stoploss`
- **Authors:** Jiarong Liang, Xueguang Ma, Dongfu Jiang, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Date:** 2026-10-18
- **Venue:** arXiv preprint arXiv:2610.25525
- **arXiv:** https://arxiv.org/abs/2610.25525
- **DOI:** https://doi.org/10.48550/arxiv.2610.25525
- **PDF:** https://arxiv.org/pdf/2610.25525.pdf
- **OpenAlex:** https://openalex.org/W7223071094
- **Project Page:** https://tiger-ai-lab.github.io/StopLoss/
- **Source Code:** https://github.com/TIGER-AI-Lab/StopLoss
- **Canonical HTML:** https://yuxuan.world/citation/papers/liang2026stoploss.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/liang2026stoploss.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/liang2026stoploss.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Post-Training, Reward Modeling & Reasoning

## Abstract

Coding agents keep working on runs that will fail verification, and asking a frontier model to watch for this is expensive in its own right. We introduce StopLoss, a small external monitor that learns failure recognition from completed trajectories and their verifier outcomes. The name is inspired by the stop-loss order in finance: StopLoss ends a run early when the run is likely to fail, which saves resources. Final outcomes label earlier local windows, so a fine-tuned language model can score the most recent tool steps in a single forward pass, and a threshold calibrated on successful runs turns that score into an abort decision without changing the executor. Trained on GPT-family SWE-rebench trajectories and evaluated on SWE-bench Verified and a SWE-bench Pro subset with GPT and Claude executors, StopLoss is compared against six general-purpose judges reading identical windows. Outcome supervision lifts failure prediction from near chance to a useful signal at the first check, at one to two orders of magnitude lower cost per check than any tested judge. This translates into savings: relative to completing every task, StopLoss lowers cost per retained solve by 4.5% on Verified while preserving 99% of successful runs, and by up to 31% on the costlier Pro subset, reaching 48% with a Qwen3-8B backbone, and in all four settings its cost per retained solve is below that of every judge policy. Outcome-trained small monitors can make failure recognition cheap enough for early stopping to pay for itself.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{liang2026stoploss,
  title={StopLoss: Teaching Agents to Predict Failure and Stop Early},
  author={Liang, Jiarong and Ma, Xueguang and Jiang, Dongfu and Zhang, Yuxuan and Nie, Ping and Chen, Wenhu},
  journal={arXiv preprint arXiv:2610.25525},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{liang2026stoploss,
  title={{StopLoss: Teaching Agents to Predict Failure and Stop Early}},
  author={Jiarong Liang and Xueguang Ma and Dongfu Jiang and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.25525},
  year={2026},
  eprint={2610.25525},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.25525},
  url={https://arxiv.org/abs/2610.25525}
}
```
