# OpenSkill: Open-World Self-Evolution for LLM Agents

- **BibTeX Citekey:** `yan2026openskill`
- **Authors:** Zhiling Yan, Dingjie Song, Hanrong Zhang, Wei Liang, Yuxuan Zhang, Yutong Dai, Lifang He, Philip S. Yu, Ran Xu, Xiang Li, Lichao Sun
- **Date:** 2026-06-04
- **Venue:** EMNLP 2026
- **arXiv:** https://arxiv.org/abs/2606.06741
- **Published version:** https://aclanthology.org/2026.emnlp-main.1118/
- **Pages:** 25602–25618
- **DOI:** https://doi.org/10.18653/2026.emnlp-main.1118
- **PDF:** https://arxiv.org/pdf/2606.06741.pdf
- **OpenAlex:** https://openalex.org/W7163920704
- **Project Page:** https://openlair.github.io/openskill/
- **Source Code:** https://github.com/OpenLAIR/OpenSkill
- **Canonical HTML:** https://yuxuan.world/citation/papers/yan2026openskill.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/yan2026openskill.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/yan2026openskill.json
- **Topics:** Self-Evolving Agents & Agent Harnesses

## Abstract

Self-evolving agents requires adaptation after deployment, but existing approaches assume a usable learning loop, such as curated skills, successful trajectories, or verifier signals. Real open-world deployments may provide none of these, offering only a task prompt. In this work, we study open-world self-evolution, where an agent must build both its skills and its own verification signals from scratch, using open-world resources but no target-task supervision. We propose OpenSkill, a framework that bootstraps this loop: it acquires grounded knowledge and verification anchors from documentation, repositories, and the web, synthesizes them into transferable skills, and refines those skills against self-built virtual tasks grounded in the anchors rather than in target answers. The open world thus supplies both the knowledge to be learned and a supervision-independent practice environment, with target-task supervision reserved for final evaluation. Across three benchmarks and two target agents, OpenSkill attains the best automated pass rate while satisfying the no-supervision constraint. Analysis shows its skills transfer across models without model-specific adaptation, and its self-built verifier aligns with ground-truth outcomes despite never accessing them.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{yan2026openskill,
  title={OpenSkill: Open-World Self-Evolution for LLM Agents},
  author={Yan, Zhiling and Song, Dingjie and Zhang, Hanrong and Liang, Wei and Zhang, Yuxuan and Dai, Yutong and He, Lifang and Yu, Philip S and Xu, Ran and Li, Xiang and others},
  journal={arXiv preprint arXiv:2606.06741},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{yan2026openskill,
  title={{OpenSkill: Open-World Self-Evolution for LLM Agents}},
  author={Zhiling Yan and Dingjie Song and Hanrong Zhang and Wei Liang and Yuxuan Zhang and Yutong Dai and Lifang He and Philip S. Yu and Ran Xu and Xiang Li and Lichao Sun},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={25602--25618},
  year={2026},
  eprint={2606.06741},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.18653/2026.emnlp-main.1118},
  url={https://aclanthology.org/2026.emnlp-main.1118/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```
