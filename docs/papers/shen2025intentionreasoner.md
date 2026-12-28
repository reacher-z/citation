# IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement

- **BibTeX Citekey:** `shen2025intentionreasoner`
- **Authors:** Yuanzhe Shen, Zisu Huang, Zhengkang Guo, Yide Liu, Guanxu Chen, Ruicheng Yin, Xiaoqing Zheng, Xuanjing Huang
- **Date:** 2025-08-27
- **Venue:** arXiv preprint arXiv:2508.20151
- **arXiv:** https://arxiv.org/abs/2508.20151
- **DOI:** https://doi.org/10.48550/arxiv.2508.20151
- **PDF:** https://arxiv.org/pdf/2508.20151.pdf
- **OpenAlex:** https://openalex.org/W4414430436
- **Canonical HTML:** https://yuxuan.world/citation/papers/shen2025intentionreasoner.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/shen2025intentionreasoner.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/shen2025intentionreasoner.json
- **Topics:** Post-Training, Reward Modeling & Reasoning

## Abstract

The rapid advancement of large language models (LLMs) has driven their adoption across diverse domains, yet their ability to generate harmful content poses significant safety challenges. While extensive research has focused on mitigating harmful outputs, such efforts often come at the cost of excessively rejecting harmless prompts. Striking a balance among safety, over-refusal, and utility remains a critical challenge. In this work, we introduce IntentionReasoner, a novel safeguard mechanism that leverages a dedicated guard model to perform intent reasoning, multi-level safety classification, and query rewriting to neutralize potentially harmful intent in edge-case queries. Specifically, we first construct a comprehensive dataset comprising approximately 163,000 queries, each annotated with intent reasoning, safety labels, and rewritten versions. Supervised fine-tuning is then applied to equip the guard model with foundational capabilities in format adherence, intent analysis, and safe rewriting. Finally, we apply a tailored multi-reward optimization strategy that integrates rule-based heuristics and reward model signals within a reinforcement learning framework to further enhance performance. Extensive experiments show that IntentionReasoner excels in multiple safeguard benchmarks, generation quality evaluations, and jailbreak attack scenarios, significantly enhancing safety while effectively reducing over-refusal rates and improving the quality of responses.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{shen2025intentionreasoner,
  title={Intentionreasoner: Facilitating adaptive llm safeguards through intent reasoning and selective query refinement},
  author={Shen, Yuanzhe and Huang, Zisu and Guo, Zhengkang and Liu, Yide and Chen, Guanxu and Yin, Ruicheng and Zheng, Xiaoqing and Huang, Xuanjing},
  journal={arXiv preprint arXiv:2508.20151},
  year={2025}
}
```

## Enriched BibTeX

```bibtex
@article{shen2025intentionreasoner,
  title={{IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement}},
  author={Yuanzhe Shen and Zisu Huang and Zhengkang Guo and Yide Liu and Guanxu Chen and Ruicheng Yin and Xiaoqing Zheng and Xuanjing Huang},
  journal={arXiv preprint arXiv:2508.20151},
  year={2025},
  eprint={2508.20151},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2508.20151},
  url={https://arxiv.org/abs/2508.20151}
}
```
