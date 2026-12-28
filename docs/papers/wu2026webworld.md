# WebWorld: The Browser as a World Model for Self-Improving Web Code

- **BibTeX Citekey:** `wu2026webworld`
- **Authors:** Jiajun Wu, Jian Yang, Yaxin Du, Wei Zhang, Haowen Wang, Junhang Cheng, Yuxuan Zhang, Tuney Zheng, Xianglong Liu, Ming Zhou
- **Date:** 2026-08-31
- **Venue:** EMNLP 2026
- **arXiv:** https://arxiv.org/abs/2608.30530
- **Published version:** https://aclanthology.org/2026.emnlp-main.612/
- **Pages:** 14080–14102
- **DOI:** https://doi.org/10.18653/2026.emnlp-main.612
- **PDF:** https://arxiv.org/pdf/2608.30530.pdf
- **OpenAlex:** https://openalex.org/W7204878731
- **Project Page:** https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld
- **Canonical HTML:** https://yuxuan.world/citation/papers/wu2026webworld.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wu2026webworld.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wu2026webworld.json
- **Topics:** GUI, Browser & Web Agent Environments, Self-Evolving Agents & Agent Harnesses, Post-Training, Reward Modeling & Reasoning

## Abstract

VLM-driven self-improvement of web code has a structural flaw: the model that proposes the repair is the model that judges it, and visual plausibility under that judge is a poor proxy for whether the page actually works. What the loop is missing is a counterparty the VLM cannot fool, and the browser already is that counterparty: a deterministic, executable simulator of how an HTML artifact behaves under user actions, and in everything but name a world model for web code. We present WebWorld, the interface that lets a VLM prior interact with this browser-as-world-model autonomously and decides which interactions become supervision. Each round, the VLM emits a critique that the planner compiles into a typed interaction contract; the browser re-executes the candidate and issues an acceptance certificate only when both target progress and preservation of every previously verified capability hold; certified transitions accumulate as a quality ratchet that is the only thing the SFT export ever sees. Under matched training, WebWorld-27B improves Raw-27B by 5.3 points on HTMLBench-400 and 14.9 points on MiniAppBench-Val, and reaches the level of strong frontier systems such as Kimi-K2.6 and GPT-5.4 on interactive HTML generation. Equal-size ablations show that browser-backed admission carries the gain: without the certificate, the matched 9B lift nearly disappears.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wu2026webworld,
  title={WebWorld: The Browser as a World Model for Self-Improving Web Code},
  author={Wu, Jiajun and Yang, Jian and Du, Yaxin and Zhang, Wei and Wang, Haowen and Cheng, Junhang and Zhang, Yuxuan and Zheng, Tuney and Liu, Xianglong and Zhou, Ming},
  journal={arXiv preprint arXiv:2608.30530},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{wu2026webworld,
  title={{WebWorld: The Browser as a World Model for Self-Improving Web Code}},
  author={Jiajun Wu and Jian Yang and Yaxin Du and Wei Zhang and Haowen Wang and Junhang Cheng and Yuxuan Zhang and Tuney Zheng and Xianglong Liu and Ming Zhou},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={14080--14102},
  year={2026},
  eprint={2608.30530},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.18653/2026.emnlp-main.612},
  url={https://aclanthology.org/2026.emnlp-main.612/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```
