# Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models

- **BibTeX Citekey:** `wang2026function`
- **Authors:** Yubo Wang, Jiarong Liang, Yuxuan Zhang, Xuye Liu, Cong Wei, Yuyu Zhang, Ping Nie, Wenhu Chen
- **Date:** 2026-07-14
- **Venue:** arXiv preprint arXiv:2607.12463
- **arXiv:** https://arxiv.org/abs/2607.12463
- **DOI:** https://doi.org/10.48550/arxiv.2607.12463
- **PDF:** https://arxiv.org/pdf/2607.12463.pdf
- **OpenAlex:** https://openalex.org/W7168372324
- **Source Code:** https://github.com/TIGER-AI-Lab/FIM-Midtraining
- **Canonical HTML:** https://yuxuan.world/citation/papers/wang2026function.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wang2026function.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wang2026function.json
- **Topics:** Post-Training, Reward Modeling & Reasoning, Self-Evolving Agents & Agent Harnesses

## Abstract

Coding agents must integrate external tool returns into ongoing reasoning - a capability that standard left-to-right pretraining on code exposes only in its forward direction. We observe that the action-observation-continuation loop of a coding agent is structurally isomorphic to a function call site, where a caller binds arguments, a callee returns a value computed elsewhere, and downstream code consumes that value. This conditioning structure exists at internet scale in ordinary code. We exploit it through function-aware fill-in-the-middle (FIM) mid-training: a self-supervised objective that masks functions selected via program dependency graph analysis and a complexity-inferability double criterion. We mid-train Qwen2.5-Coder-Instruct (7B/14B) and Qwen3-8B on a 2.6B-token decontaminated corpus drawn from 968 GitHub repositories, then apply existing agentic post-training pipelines. Mid-training improves SWE-Bench-Verified by +2.8/+3.0 at 7B/14B and by +3.2 on Qwen3-8B; SWE-Bench-Lite gains are +3.7/+4.0/+5.4 on the same models. The improvement holds across two post-training pipelines (R2E-Gym, SWE-Smith) and on a non-Qwen2.5 base (Qwen3-8B with SWE-Lego). Beyond in-domain gains, mid-training also mitigates the capability erosion that agentic post-training otherwise inflicts on non-agent coding (e.g., LiveCodeBench) and non-coding tool-use benchmarks (tau-bench, BFCL): although the mid-training corpus contains Python code only, the function-call inductive bias survives post-training and yields consistent gains.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wang2026function,
  title={Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models},
  author={Wang, Yubo and Liang, Jiarong and Zhang, Yuxuan and Liu, Xuye and Wei, Cong and Zhang, Yuyu and Nie, Ping and Chen, Wenhu},
  journal={arXiv preprint arXiv:2607.12463},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{wang2026function,
  title={{Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models}},
  author={Yubo Wang and Jiarong Liang and Yuxuan Zhang and Xuye Liu and Cong Wei and Yuyu Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2607.12463},
  year={2026},
  eprint={2607.12463},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2607.12463},
  url={https://arxiv.org/abs/2607.12463}
}
```
