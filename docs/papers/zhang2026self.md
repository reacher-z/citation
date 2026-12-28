# Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization

- **BibTeX Citekey:** `zhang2026self`
- **Authors:** Xuanqi Zhang, Ruinan Jin, Running Yang, Yuxuan Zhang, Minghui Chen, Wenlong Deng, Xiaoxiao Li
- **Date:** 2026-09-28
- **Venue:** arXiv preprint arXiv:2609.34151
- **arXiv:** https://arxiv.org/abs/2609.34151
- **DOI:** https://doi.org/10.48550/arxiv.2609.34151
- **PDF:** https://arxiv.org/pdf/2609.34151.pdf
- **OpenAlex:** https://openalex.org/W7214783591
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026self.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026self.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026self.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

Self-evolving agents can continually improve their behavior, while tools define the executable action space through which they interact with the environment. However, exposing the full tool library to model introduces substantial irrelevant context and can impair tool-use decisions. We study tool-space self-evolution, where each recurring task type maintains a persistent tool space which is constructed from accumulated output experience. We identify three limitations of existing methods: (1) output-unaware selection: they rely primarily on tool descriptions or model priors rather than observed tool outputs; (2) statelessness across request: they select tools independently for each request without consolidating prior output experience into persistent task-specific state; (3) inference cost: they repeatedly search, rank, or reason over candidate tools for subsequent requests of the same task. We address these limitations through output-aware tool scoring, persistent task-specific tool spaces, amortized tool selection, and reusable configurations across models. We introduce LOTS (Likelihood-Only Tool Scoring), which evolves an agent's tool space from accumulated output experience while keeping model parameters fixed. After each request, LOTS holds the model's generated answer and estimates each tool's contribution by measuring how much the answer likelihood changes when its observed output is removed. These contributions are aggregated within each recurring task to rank tools and update its persistent space. Across three benchmarks, LOTS improves task performance while substantially reducing tool context. More importantly, sequential experiments demonstrate that task-specific spaces persist and continue to improve over time, while cross-model experiments show that learned configurations transfer across different models.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026self,
  title={Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization},
  author={Zhang, Xuanqi and Jin, Ruinan and Yang, Running and Zhang, Yuxuan and Chen, Minghui and Deng, Wenlong and Li, Xiaoxiao},
  journal={arXiv preprint arXiv:2609.34151},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{zhang2026self,
  title={{Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization}},
  author={Xuanqi Zhang and Ruinan Jin and Running Yang and Yuxuan Zhang and Minghui Chen and Wenlong Deng and Xiaoxiao Li},
  journal={arXiv preprint arXiv:2609.34151},
  year={2026},
  eprint={2609.34151},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.34151},
  url={https://arxiv.org/abs/2609.34151}
}
```
