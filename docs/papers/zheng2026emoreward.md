# EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL

- **BibTeX Citekey:** `zheng2026emoreward`
- **Authors:** Mingzhe Zheng, Yue Wu, Jing Tan, Chang Zou, Dengyang Jiang, Zeyue Tian, Xuanhua He, Ryan Xu, Yunyang Ge, Sihui Ji, Yunlong Lin, Kaihang Pan, Hongru Yan, Sixiang Chen, Dianyi Wang, Julian Zhang, Weijie Kong, Changlin Li, Lanqing Guo, Zhao Zhong, Qifeng Chen, Harry Yang
- **Date:** 2026-11-04
- **Venue:** arXiv preprint arXiv:2611.06518
- **arXiv:** https://arxiv.org/abs/2611.06518
- **DOI:** https://doi.org/10.48550/arxiv.2611.06518
- **PDF:** https://arxiv.org/pdf/2611.06518.pdf
- **OpenAlex:** https://openalex.org/W7225310889
- **Project Page:** https://emoreward-project.github.io/
- **Source Code:** https://github.com/Tencent-Hunyuan/EmoReward
- **Canonical HTML:** https://yuxuan.world/citation/papers/zheng2026emoreward.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zheng2026emoreward.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zheng2026emoreward.json
- **Topics:** Post-Training, Reward Modeling & Reasoning, Multimodal Video, Image Synthesis & Visual Evaluation, Self-Evolving Agents & Agent Harnesses

## Abstract

Group Relative Policy Optimization (GRPO) has advanced generative model post-training in verifiable domains such as code and mathematics, but evaluating video quality, especially emotional expression, often depends on subjective aesthetics and has no uniquely correct target. Existing approaches typically rely on fixed rewards for visual quality, motion quality, and text alignment that poorly capture emotional intent and can invite reward hacking, while RLHF is difficult to scale and subject to individual aesthetic differences that complicate the calibration of facial, body motion, and chromatic cues across narrative contexts. We introduce EmoReward, a new self-evolving training mechanism that distills evidence reliability from reward traces collected during an actual training run to adaptively guide multi-reward weight allocation in subsequent training by determining which emotional evidence to trust and how much to weight it. EmoReward first plans specific grounding cues from the emotional prompt to guide evaluation, then uses heterogeneous signal primitives to score the generated video during the act stage. Reflective Reward Gating calibrates their contributions through instance-level gates for phase, face confidence, conflict, and subtlety, then renormalizes weights over the active set to produce the sample's fused reward. RewardMemory then estimates each primitive's reliability from rollout scores and outcomes within each emotional regime in the finished training run, then fixes bounded multipliers that calibrate fusion weights in the next training run without updating reward models. Experiments on HunyuanVideo 1.5 show improvements across multiple RL algorithms and compare EmoReward with other agentic reward methods under SAGE-GRPO. Ablations and transfer experiments on SD 3.5 and FLUX further support adaptive reward calibration for visual generation.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{zheng2026emoreward,
  title={EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL},
  author={Zheng, Mingzhe and Wu, Yue and Tan, Jing and Zou, Chang and Jiang, Dengyang and Tian, Zeyue and He, Xuanhua and Xu, Ryan and Ge, Yunyang and Ji, Sihui and others},
  journal={arXiv preprint arXiv:2611.06518},
  year={2026}
}
```

## Enriched BibTeX

```bibtex
@article{zheng2026emoreward,
  title={{EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL}},
  author={Mingzhe Zheng and Yue Wu and Jing Tan and Chang Zou and Dengyang Jiang and Zeyue Tian and Xuanhua He and Ryan Xu and Yunyang Ge and Sihui Ji and Yunlong Lin and Kaihang Pan and Hongru Yan and Sixiang Chen and Dianyi Wang and Julian Zhang and Weijie Kong and Changlin Li and Lanqing Guo and Zhao Zhong and Qifeng Chen and Harry Yang},
  journal={arXiv preprint arXiv:2611.06518},
  year={2026},
  eprint={2611.06518},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2611.06518},
  url={https://arxiv.org/abs/2611.06518}
}
```
