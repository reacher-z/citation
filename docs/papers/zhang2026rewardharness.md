# RewardHarness: Self-Evolving Agentic Post-Training

- **BibTeX Citekey:** `zhang2026rewardharness`
- **Authors:** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Junwen Miao, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R. Allen
- **Date:** 2026-05-09
- **Venue:** arXiv preprint arXiv:2605.08703
- **arXiv:** https://arxiv.org/abs/2605.08703
- **DOI:** https://doi.org/10.48550/arxiv.2605.08703
- **PDF:** https://arxiv.org/pdf/2605.08703.pdf
- **OpenAlex:** https://openalex.org/W7160953393
- **Project Page:** https://rewardharness.com
- **Source Code:** https://github.com/TIGER-AI-Lab/RewardHarness
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhang2026rewardharness.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhang2026rewardharness.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhang2026rewardharness.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Post-Training, Reward Modeling & Reasoning, Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a training-free, self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines its library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Code and model are available at the project page: https://rewardharness.com/

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zhang2026rewardharness,
  title={RewardHarness: Self-Evolving Agentic Post-Training},
  author={Zhang, Yuxuan and Du, Penghui and Li, Bo and Wei, Cong and Miao, Junwen and Zhang, Huaisong and Cai, Songcheng and Wang, Yubo and Jiang, Dongfu and Zhang, Yuyu and others},
  journal={arXiv preprint arXiv:2605.08703},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{zhang2026rewardharness,
  title={{RewardHarness: Self-Evolving Agentic Post-Training}},
  author={Yuxuan Zhang and Cong Wei and Penghui Du and Bo Li and Junwen Miao and Huaisong Zhang and Songcheng Cai and Yubo Wang and Dongfu Jiang and Yuyu Zhang and Changqian Yu and Ping Nie and Wenhu Chen and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2605.08703},
  year={2026},
  eprint={2605.08703},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2605.08703},
  url={https://arxiv.org/abs/2605.08703}
}
```
