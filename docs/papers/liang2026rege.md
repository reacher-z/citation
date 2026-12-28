# ReGE: Stronger Agents through Experience Synthesis

- **BibTeX Citekey:** `liang2026rege`
- **Authors:** Jiarong Liang, Yubo Wang, Zijie Liu, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Date:** 2026-10-24
- **Venue:** arXiv preprint arXiv:2610.33861
- **arXiv:** https://arxiv.org/abs/2610.33861
- **DOI:** https://doi.org/10.48550/arxiv.2610.33861
- **PDF:** https://arxiv.org/pdf/2610.33861.pdf
- **OpenAlex:** https://openalex.org/W7223838716
- **Project Page:** https://tiger-ai-lab.github.io/ReGE/
- **Source Code:** https://github.com/TIGER-AI-Lab/ReGE
- **Canonical HTML:** https://yuxuan.world/citation/papers/liang2026rege.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/liang2026rege.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/liang2026rege.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

Repeated attempts at interactive tasks uncover facts, useful operations, and failures that can inform subsequent execution. We introduce ReGE, a framework for turning this recorded experience into guidance for a fresh attempt. Its main implementation, ReGE-Syn, uses a single coach call to jointly synthesize bounded execution records and available artifacts into self-contained guidance, connecting task-specific findings with proposed actions and relevant pitfalls. A student starts from the task's initial environment state and adapts this guidance to current observations. Source generation, synthesis, and student execution use the same base model, without parameter updates or a stronger teacher. Across four benchmarks, ReGE improves accuracy by an average of 9.9 percentage points for GPT and 8.8 percentage points for Claude compared with unguided execution. On matched BrowseComp-Plus subsets, ReGE-Syn reduces guidance-construction tokens by 98.2% on GPT and 95.5% on Claude relative to adapted AggAgent, with observed success. Combined construction and execution tokens decrease by 15.7% and 35.4%, respectively, counting input plus output and excluding source generation. BrowseComp-Plus ablations further associate access to process information with fewer student steps and show that joint synthesis produces substantially shorter guidance than Direct history or Independent summaries, with observed success. These results demonstrate how agents can use their own recorded experience to improve subsequent task completion, and suggest a low-cost way to consolidate the execution records of parallel agent systems such as agent swarms.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{liang2026rege,
  title={ReGE: Stronger Agents through Experience Synthesis},
  author={Liang, Jiarong and Wang, Yubo and Liu, Zijie and Zhang, Yuxuan and Nie, Ping and Chen, Wenhu},
  journal={arXiv preprint arXiv:2610.33861},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{liang2026rege,
  title={{ReGE: Stronger Agents through Experience Synthesis}},
  author={Jiarong Liang and Yubo Wang and Zijie Liu and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.33861},
  year={2026},
  eprint={2610.33861},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.33861},
  url={https://arxiv.org/abs/2610.33861}
}
```
