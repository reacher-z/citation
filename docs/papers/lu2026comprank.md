# CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring

- **BibTeX Citekey:** `lu2026comprank`
- **Authors:** Xuan Lu, Haohang Huang, Yingqi Fan, Junlong Tong, Yuxuan Zhang, Ping Nie, Rui Meng, Xiaoyu Shen
- **Date:** 2026-06-10
- **Venue:** arXiv preprint arXiv:2606.11700
- **arXiv:** https://arxiv.org/abs/2606.11700
- **DOI:** https://doi.org/10.48550/arxiv.2606.11700
- **PDF:** https://arxiv.org/pdf/2606.11700.pdf
- **OpenAlex:** https://openalex.org/W7164404318
- **Canonical HTML:** https://yuxuan.world/citation/papers/lu2026comprank.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/lu2026comprank.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/lu2026comprank.json
- **Topics:** Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

Large language model (LLM) rerankers have become an important component of modern retrieval and retrieval-augmented generation pipelines, but their high computational cost limits their applicability to long candidate lists. In this paper, we propose CompRank, a token-efficient reranking framework that reduces redundant computation by aligning reranker design with the sparsity of ranking signals. CompRank decouples document representations from candidate order and query context, enabling reusable document-side states; applies segment-wise token compression to reduce query–document interaction cost; and introduces a CopyNet-style objective that directly aligns attention-based document scoring with training supervision. Experiments on seven BEIR datasets show that CompRank achieves strong reranking performance while retaining only 10.2% of document tokens, reaching an average NDCG@10 of 39.2 compared with 39.7 under full-token attention. Further scaling experiments on TREC-COVID show that CompRank remains stable when evaluated on candidate lists of up to 500 documents after training on 30-document lists, while achieving 4.9×–9.5× end-to-end speedup over generation-based listwise reranking and approximately 1.3× speedup over the full-token CompRank variant. These results suggest that token-level compression and decoding-free attention scoring provide an effective path toward scalable LLM-based reranking.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{lu2026comprank,
  title={CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring},
  author={Lu, Xuan and Huang, Haohang and Fan, Yingqi and Tong, Junlong and Zhang, Yuxuan and Nie, Ping and Meng, Rui and Shen, Xiaoyu},
  journal={arXiv preprint arXiv:2606.11700},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{lu2026comprank,
  title={{CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring}},
  author={Xuan Lu and Haohang Huang and Yingqi Fan and Junlong Tong and Yuxuan Zhang and Ping Nie and Rui Meng and Xiaoyu Shen},
  journal={arXiv preprint arXiv:2606.11700},
  year={2026},
  eprint={2606.11700},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arxiv.2606.11700},
  url={https://arxiv.org/abs/2606.11700}
}
```
