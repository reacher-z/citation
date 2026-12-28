# LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis

- **BibTeX Citekey:** `cao2026longbanana`
- **Authors:** Haoxiang Cao, Yuxuan Zhang, Penghui Du, Bo Li, Jiajiong Cao, Yingying Fan, Zimeng Wu, Yifu Luo, Mingzhe Zheng, Junwen Miao, Huaisong Zhang, Yang Yao, Yu Wang, Dongfu Jiang, Ping Nie, Wenhu Chen, Chaoqun Wang, Changqian Yu, Kelsey R. Allen
- **Date:** 2026-11-04
- **Venue:** NeurIPS 2026 (Evaluations and Datasets Track)
- **arXiv:** https://arxiv.org/abs/2611.06856
- **DOI:** https://doi.org/10.48550/arxiv.2611.06856
- **PDF:** https://arxiv.org/pdf/2611.06856.pdf
- **OpenAlex:** https://openalex.org/W7225320024
- **Project Page:** https://long-banana.com/
- **Source Code:** https://github.com/TIGER-AI-Lab/LongBanana
- **Canonical HTML:** https://yuxuan.world/citation/papers/cao2026longbanana.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/cao2026longbanana.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/cao2026longbanana.json
- **Topics:** Agent Benchmarks & Real-World Evaluation, Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

We introduce LongBanana, to our knowledge the first expert-designed and expert-verified benchmark for long-context multi-reference image synthesis in the age of agent-driven image generation. The task requires retrieving dispersed visual evidence, rejecting distractors, binding entities and relations, and composing one coherent final image from multiple references. LongBanana contains 90 carefully designed tasks organized by a 3-by-3 taxonomy; each task includes about 32 reference images, 20 constraints, and 50 evaluation items, yielding 4,670 expert-specified atomic evaluation items in total. Its graph-grounded evaluation design instantiates each task with reference images and an entity-relation graph, then converts node, edge, and whole-graph obligations into checklist items for Content Fidelity, Relational Binding, and Global Constraint Satisfaction. Reviewed expert labels include a 15% double-labeled subset with 89.4% exact agreement and 0.83 quadratic weighted kappa. We further introduce LongBanana-Gen, an agent-harness framework for long-horizon image generation; experiments show that minimal agent harnesses improve over direct generation, while a ReAct-Plan-Exec-Reflect (RPR) workflow yields harness-dependent gains by strengthening evidence grounding and repair. Together, LongBanana provides an auditable testbed for measuring dense visual evidence use and a shared target for developing stronger agent-driven image-generation systems. Code and data are available at the project page: https://long-banana.com/.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{cao2026longbanana,
  title={LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis},
  author={Cao, Haoxiang and Zhang, Yuxuan and Du, Penghui and Li, Bo and Cao, Jiajiong and Fan, Yingying and Wu, Zimeng and Luo, Yifu and Zheng, Mingzhe and Miao, Junwen and others},
  journal={arXiv preprint arXiv:2611.06856},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{cao2026longbanana,
  title={{LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis}},
  author={Haoxiang Cao and Yuxuan Zhang and Penghui Du and Bo Li and Jiajiong Cao and Yingying Fan and Zimeng Wu and Yifu Luo and Mingzhe Zheng and Junwen Miao and Huaisong Zhang and Yang Yao and Yu Wang and Dongfu Jiang and Ping Nie and Wenhu Chen and Chaoqun Wang and Changqian Yu and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2611.06856},
  year={2026},
  eprint={2611.06856},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2611.06856},
  url={https://arxiv.org/abs/2611.06856}
}
```
