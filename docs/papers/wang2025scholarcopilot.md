# ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations

- **BibTeX Citekey:** `wang2025scholarcopilot`
- **Authors:** Yubo Wang, Xueguang Ma, Ping Nie, Huaye Zeng, Zhiheng Lyu, Yuxuan Zhang, Benjamin Schneider, Yi Lu, Xiang Yue, Wenhu Chen
- **Date:** 2025-04-01
- **Venue:** COLM 2025
- **arXiv:** https://arxiv.org/abs/2504.00824
- **Published version:** https://doi.org/10.52202/087201-0047
- **Pages:** 1281–1303
- **DOI:** https://doi.org/10.52202/087201-0047
- **PDF:** https://arxiv.org/pdf/2504.00824.pdf
- **OpenAlex:** https://openalex.org/W4417228671
- **Project Page:** https://tiger-ai-lab.github.io/ScholarCopilot/
- **Source Code:** https://github.com/TIGER-AI-Lab/ScholarCopilot
- **Canonical HTML:** https://yuxuan.world/citation/papers/wang2025scholarcopilot.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/wang2025scholarcopilot.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/wang2025scholarcopilot.json
- **Topics:** Scientific AI, Peer Review & Academic Workflows, Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

Academic writing requires both coherent text generation and precise citation of relevant literature. Although recent Retrieval-Augmented Generation (RAG) systems have significantly improved factual accuracy in general-purpose text generation, their ability to support professional academic writing remains limited. In this work, we introduce ScholarCopilot, a unified framework designed to enhance existing large language models for generating professional academic articles with accurate and contextually relevant citations. ScholarCopilot dynamically determines when to retrieve scholarly references by generating a retrieval token [RET], which is then used to query a citation database. The retrieved references are fed into the model to augment the generation process. We jointly optimize both the generation and citation tasks within a single framework to improve efficiency. Our model is built upon Qwen-2.5-7B and trained on 500K papers from arXiv. It achieves a top-1 retrieval accuracy of 40.1% on our evaluation dataset, outperforming baselines such as E5-Mistral-7B-Instruct (15.0%) and BM25 (9.8%). On a dataset of 1,000 academic writing samples, ScholarCopilot scores 16.2/25 in generation quality – measured across relevance, coherence, academic rigor, completeness, and innovation – significantly surpassing all existing models, including much larger ones like the Retrieval-Augmented Qwen2.5-72B-Instruct. Human studies further demonstrate that ScholarCopilot, despite being a 7B model, significantly outperforms ChatGPT, achieving 100% preference in citation quality and over 70% in overall usefulness.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{wang2025scholarcopilot,
  title={Scholarcopilot: Training large language models for academic writing with accurate citations},
  author={Wang, Yubo and Ma, Xueguang and Nie, Ping and Zeng, Huaye and Lyu, Zhiheng and Zhang, Yuxuan and Schneider, Benjamin and Lu, Yi and Yue, Xiang and Chen, Wenhu},
  journal={arXiv preprint arXiv:2504.00824},
  year={2025}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{wang2025scholarcopilot,
  title={{ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations}},
  author={Yubo Wang and Xueguang Ma and Ping Nie and Huaye Zeng and Zhiheng Lyu and Yuxuan Zhang and Benjamin Schneider and Yi Lu and Xiang Yue and Wenhu Chen},
  booktitle={Second Annual Conference on Language Modeling (COLM 2025)},
  pages={1281--1303},
  year={2025},
  eprint={2504.00824},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.52202/087201-0047},
  url={https://doi.org/10.52202/087201-0047},
  publisher={COLM (Conference on Language Modeling)}
}
```
