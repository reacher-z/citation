# PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews

- **BibTeX Citekey:** `song2026premisecheck`
- **Authors:** Dingjie Song, Zhiling Yan, Ziqian Zhang, Yuxuan Zhang, Lichao Sun
- **Date:** 2026-10-15
- **Venue:** arXiv preprint arXiv:2610.21046
- **arXiv:** https://arxiv.org/abs/2610.21046
- **DOI:** https://doi.org/10.48550/arxiv.2610.21046
- **PDF:** https://arxiv.org/pdf/2610.21046.pdf
- **OpenAlex:** https://openalex.org/W7222691579
- **Project Page:** https://openlair.github.io/premisecheck/
- **Source Code:** https://github.com/OpenLAIR/PremiseCheck
- **Canonical HTML:** https://yuxuan.world/citation/papers/song2026premisecheck.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/song2026premisecheck.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/song2026premisecheck.json
- **Topics:** Scientific AI, Peer Review & Academic Workflows, Agent Benchmarks & Real-World Evaluation

## Abstract

Peer review is under strain from the growth of submissions, and review comments written by humans or AI can misstate what a paper says. We introduce ReviewFact, a benchmark that labels such factual errors in review comments under one definition across NLP, machine learning, and the natural sciences, and that measures cost and latency alongside accuracy. A frontier LLM checks comments well but must read the whole paper for each check, while cheap decision models, which score whether a statement holds in a text, fall far short on whole comments that mix several implicit assertions. PremiseCheck is a framework that combines the two. An LLM rewrites each comment as explicit premises without reading the paper, and a decision model checks each premise against the paper. When each comment is checked on its own, PremiseCheck reaches accuracy comparable to GPT-5.5 across all three fields at about half its cost, and on NLP reviews at a quarter of its cost and less than half its latency.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{song2026premisecheck,
  title={PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews},
  author={Song, Dingjie and Yan, Zhiling and Zhang, Ziqian and Zhang, Yuxuan and Sun, Lichao},
  journal={arXiv preprint arXiv:2610.21046},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{song2026premisecheck,
  title={{PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews}},
  author={Dingjie Song and Zhiling Yan and Ziqian Zhang and Yuxuan Zhang and Lichao Sun},
  journal={arXiv preprint arXiv:2610.21046},
  year={2026},
  eprint={2610.21046},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2610.21046},
  url={https://arxiv.org/abs/2610.21046}
}
```
