# RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations

- **BibTeX Citekey:** `zhangrewardharness`
- **Authors:** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R Allen
- **Date:** 2026-07-08
- **Venue:** COLM 2026
- **OpenReview:** https://openreview.net/forum?id=tXv4YSeA2j
- **Published version:** https://doi.org/10.52202/087202-0626
- **Pages:** 18849–18866
- **DOI:** https://doi.org/10.52202/087202-0626
- **PDF:** https://openreview.net/pdf?id=tXv4YSeA2j
- **OpenAlex:** https://openalex.org/W7252443838
- **Project Page:** https://rewardharness.com/
- **Source Code:** https://github.com/TIGER-AI-Lab/RewardHarness
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhangrewardharness.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhangrewardharness.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhangrewardharness.json
- **Topics:** Self-Evolving Agents & Agent Harnesses, Post-Training, Reward Modeling & Reasoning, Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines the library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Project page: https://rewardharness.com/

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@inproceedings{zhangrewardharness,
  title={RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations},
  author={Zhang, Yuxuan and Wei, Cong and Du, Penghui and Li, Bo and Zhang, Huaisong and Cai, Songcheng and Wang, Yubo and Jiang, Dongfu and Zhang, Yuyu and Yu, Changqian and others},
  booktitle={Third Conference on Language Modeling}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{zhangrewardharness,
  title={{RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations}},
  author={Yuxuan Zhang and Cong Wei and Penghui Du and Bo Li and Huaisong Zhang and Songcheng Cai and Yubo Wang and Dongfu Jiang and Yuyu Zhang and Changqian Yu and Ping Nie and Wenhu Chen and Kelsey R Allen},
  booktitle={Third Annual Conference on Language Modeling (COLM 2026)},
  pages={18849--18866},
  year={2026},
  doi={10.52202/087202-0626},
  url={https://doi.org/10.52202/087202-0626},
  publisher={COLM (Conference on Language Modeling)}
}
```
