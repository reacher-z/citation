# EvoMemState: Evolving Memory State for Personal Agents

- **BibTeX Citekey:** `xiang2026evomemstate`
- **Authors:** Zhishang Xiang, Yunbo Tang, Zhongqiao Liu, Junkai Chen, Zerui Chen, Qingguo Hu, Yuxuan Zhang, William Grant, Qinggang Zhang, Jinsong Su
- **Date:** 2026-11-02
- **Venue:** arXiv preprint arXiv:2611.03743
- **arXiv:** https://arxiv.org/abs/2611.03743
- **DOI:** https://doi.org/10.48550/arXiv.2611.03743
- **PDF:** https://arxiv.org/pdf/2611.03743.pdf
- **OpenAlex:** https://openalex.org/W7225093219
- **Source Code:** https://github.com/XMUDeepLIT/EvoMemState
- **Canonical HTML:** https://yuxuan.world/citation/papers/xiang2026evomemstate.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/xiang2026evomemstate.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/xiang2026evomemstate.json
- **Topics:** Retrieval, Embeddings, Agent Memory & Data Curation, Self-Evolving Agents & Agent Harnesses

## Abstract

Long-term memory enables large language model (LLM) agents to provide continuous personalized assistance by retaining user information across interactions. Existing systems support this process through fact extraction, organization, updating, and retrieval, but largely maintain memories as independent facts. This fact-centric paradigm may overlook how new facts update, constrain, or conflict with earlier ones, while leaving their applicability, role, and priority for the current request implicit. In this paper, we introduce EvoMemState, a state-centric framework that augments persistent facts with two complementary states: Relational States that capture how facts remain valid and relate to one another as memory evolves, and a Reasoning State that determines how these facts should be applied to the current request. Specifically, EvoMemState consists of three key components: (i) Ontology-Guided Memory State Induction extracts Persistent Facts and constructs Relational States that maintain their validity, scope, and evolving relations. (ii) RL-Based State Evolution internalizes memory-use experience into a policy through reinforcement learning to generate a request-specific Reasoning State. (iii) State-Aware Reasoning then combines the relevant facts with their Relational States and the generated Reasoning State to guide the personal agent. Extensive experiments on long-term dialogue and memory-use benchmarks demonstrate consistent improvements over existing memory systems in retrieval completeness and memory-grounded response accuracy. Our code and implementation details are available at https://github.com/XMUDeepLIT/EvoMemState.git.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{xiang2026evomemstate,
  title={EvoMemState: Evolving Memory State for Personal Agents},
  author={Xiang, Zhishang and Tang, Yunbo and Liu, Zhongqiao and Chen, Junkai and Chen, Zerui and Hu, Qingguo and Zhang, Yuxuan and Grant, William and Zhang, Qinggang and Su, Jinsong},
  journal={arXiv preprint arXiv:2611.03743},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{xiang2026evomemstate,
  title={{EvoMemState: Evolving Memory State for Personal Agents}},
  author={Zhishang Xiang and Yunbo Tang and Zhongqiao Liu and Junkai Chen and Zerui Chen and Qingguo Hu and Yuxuan Zhang and William Grant and Qinggang Zhang and Jinsong Su},
  journal={arXiv preprint arXiv:2611.03743},
  year={2026},
  eprint={2611.03743},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arXiv.2611.03743},
  url={https://arxiv.org/abs/2611.03743}
}
```
