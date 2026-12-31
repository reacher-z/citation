[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/multimodal-video-image.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Multimodal Video, Image Synthesis & Visual Evaluation

> Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.

**Topic Slug:** `multimodal-video-image` · **Papers:** 13 · **Year Span:** 2025–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

As multimodal generative and vision-language models scale across images, video, and audio, faithful grounding and interpretable evaluation become critical bottlenecks. Papers in this theme study how to evaluate, diagnose, and post-train multimodal systems so outputs remain visually consistent, temporally grounded, and aligned with fine-grained human preferences.

Specific efforts include expert-verified graph-grounded benchmarks for long-context multi-reference image synthesis, structured defect grounding for text-to-image feedback, chain-of-thought and visual-reasoning benchmarks for generative video models, self-evolving reward calibration for video RL, visually grounded video post-training that eliminates text-only shortcuts, and large-scale time-aligned vision-speech-action datasets for embodied agents.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[Omni2Vec: From Omni-Modal Language Models to Unified Embeddings](#lu2026omni2vec)** (`lu2026omni2vec`) | 2026-12-06 | arXiv preprint arXiv:2612.09747 | [arXiv](https://arxiv.org/abs/2612.09747) · [PDF](https://arxiv.org/pdf/2612.09747.pdf) · [Code](https://github.com/EIT-NLP/Omni2Vec) · [Project](https://lux-1997.github.io/omni2vec/) · [Page](https://yuxuan.world/citation/papers/lu2026omni2vec.html) | Presents Omni2Vec, an open framework that transforms omni-modal language models into unified any-to-any multimodal embedding models using balanced exposure, source-homogeneous batching, and multi-positive contrastive learning. |
| 2 | **[LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis](#cao2026longbanana)** (`cao2026longbanana`) | 2026-11-04 | NeurIPS 2026 (Evaluations and Datasets Track) | [arXiv](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [Code](https://github.com/TIGER-AI-Lab/LongBanana) · [Project](https://long-banana.com/) · [Page](https://yuxuan.world/citation/papers/cao2026longbanana.html) | Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework. |
| 3 | **[EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](#zheng2026emoreward)** (`zheng2026emoreward`) | 2026-11-04 | arXiv preprint arXiv:2611.06518 | [arXiv](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [Code](https://github.com/Tencent-Hunyuan/EmoReward) · [Project](https://emoreward-project.github.io/) · [Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html) | Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation. |
| 4 | **[VGI-Bench: Probing Visual Intelligence in Video Generation Models](#he2026vgi)** (`he2026vgi`) | 2026-08-20 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [Code](https://github.com/hexuan21/VGI-Bench) · [Project](https://hexuan21.github.io/VGI-Bench/) · [Page](https://yuxuan.world/citation/papers/he2026vgi.html) | Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models. |
| 5 | **[MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning](#fan2026medclaw)** (`fan2026medclaw`) | 2026-08-14 | arXiv preprint arXiv:2608.14015 | [arXiv](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [Project](https://fyycs.github.io/medclaw/) · [Page](https://yuxuan.world/citation/papers/fan2026medclaw.html) | Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions. |
| 6 | **[Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework](#fang2026distributional)** (`fang2026distributional`) | 2026-07-17 | arXiv preprint arXiv:2607.15933 | [arXiv](https://arxiv.org/abs/2607.15933) · [PDF](https://arxiv.org/pdf/2607.15933.pdf) · [Code](https://github.com/VQ-Research/Wasserstein-VQ) · [Project](https://vq-research.github.io/Wasserstein-VQ/) · [Page](https://yuxuan.world/citation/papers/fang2026distributional.html) | Presents a unified theoretical and empirical distributional matching framework for vector quantization using closed-form Wasserstein and nonparametric MMD objectives to mitigate training instability and codebook collapse in visual tokenization. |
| 7 | **[RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations](#zhangrewardharness)** (`zhangrewardharness`) | 2026-07-08 | COLM 2026 | [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com/) · [Page](https://yuxuan.world/citation/papers/zhangrewardharness.html) | Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations. |
| 8 | **[Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback](#zhang2026and)** (`zhang2026and`) | 2026-06-04 | NeurIPS 2026 | [arXiv](https://arxiv.org/abs/2606.06113) · [PDF](https://arxiv.org/pdf/2606.06113.pdf) · [Code](https://github.com/nianbai006/SDG) · [Page](https://yuxuan.world/citation/papers/zhang2026and.html) | Proposes Structured Defect Grounding (SDG), casting text-to-image defect diagnosis as structured (location, type, reason, importance) set prediction with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment. |
| 9 | **[RewardHarness: Self-Evolving Agentic Post-Training](#zhang2026rewardharness)** (`zhang2026rewardharness`) | 2026-05-09 | arXiv preprint arXiv:2605.08703 | [arXiv](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com) · [Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) | Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing. |
| 10 | **[Watch Before You Answer: Learning from Visually Grounded Post-Training](#zhang2026watch)** (`zhang2026watch`) | 2026-04-06 | arXiv preprint arXiv:2604.05117 | [arXiv](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [Code](https://github.com/reacher-z/vidground) · [Project](https://vidground.etuagi.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026watch.html) | Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data. |
| 11 | **[VideoScore2: Think before You Score in Generative Video Evaluation](#he2025videoscore2)** (`he2025videoscore2`) | 2025-09-26 | TMLR 2026 | [arXiv](https://arxiv.org/abs/2509.22799) · [PDF](https://arxiv.org/pdf/2509.22799.pdf) · [Code](https://github.com/TIGER-AI-Lab/VideoScore2) · [Project](https://tiger-ai-lab.github.io/VideoScore2/) · [Page](https://yuxuan.world/citation/papers/he2025videoscore2.html) | Presents VideoScore2, a multi-dimensional interpretable video evaluator trained via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score visual quality, text alignment, and physical consistency with chain-of-thought rationales. |
| 12 | **[Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study](#fang2025enhancing)** (`fang2025enhancing`) | 2025-06-18 | arXiv preprint arXiv:2506.15078 | [arXiv](https://arxiv.org/abs/2506.15078) · [PDF](https://arxiv.org/pdf/2506.15078.pdf) · [Code](https://github.com/VQ-Research/Wasserstein-VQ) · [Page](https://yuxuan.world/citation/papers/fang2025enhancing.html) | Demonstrates theoretically and empirically that aligning feature and code vector distributions with Wasserstein distance mitigates training instability and codebook collapse in vector quantization, achieving near-100% utilization. |
| 13 | **[PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI](#he2025plaicraft)** (`he2025plaicraft`) | 2025-05-19 | arXiv preprint arXiv:2505.12707 | [arXiv](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [Project](https://plaicraft.ai/) · [Page](https://yuxuan.world/citation/papers/he2025plaicraft.html) | Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite. |

## Annotated Bibliography

<a id="lu2026omni2vec"></a>
### Omni2Vec: From Omni-Modal Language Models to Unified Embeddings

- **Citekey:** `lu2026omni2vec`
- **Authors (9):** Xuan Lu, Haohang Huang, Qiang Li, Weixiong Lin, Anhao Zhao, Junlong Tong, Yuxuan Zhang, Rui Meng, Xiaoyu Shen
- **Published / Year:** 2026-12-06 (2026)
- **Venue:** arXiv preprint arXiv:2612.09747
- **arXiv Categories:** `cs.IR`, `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2612.09747`](https://doi.org/10.48550/arxiv.2612.09747)
- **Topics:** [Retrieval, Memory & Data](./retrieval-memory-data.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `omni-modal embeddings`, `multimodal retrieval`, `contrastive learning`, `KL distillation`, `MMEB-V3`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/lu2026omni2vec.html) · [arXiv:2612.09747](https://arxiv.org/abs/2612.09747) · [PDF](https://arxiv.org/pdf/2612.09747.pdf) · [arXiv HTML](https://arxiv.org/html/2612.09747) · [Code Repository](https://github.com/EIT-NLP/Omni2Vec) · [Project Page](https://lux-1997.github.io/omni2vec/)

**TL;DR:** Presents Omni2Vec, an open framework that transforms omni-modal language models into unified any-to-any multimodal embedding models using balanced exposure, source-homogeneous batching, and multi-positive contrastive learning.

**Abstract:**

Recent advances in omni-modal large language models (Omni LLMs) offer unprecedented opportunities for learning unified representations across text, images, videos, and audio. However, how to effectively transfer their capabilities into general-purpose embedding models remains underexplored. We introduce Omni2Vec, the first fully open framework for transforming Omni LLMs into unified embedding models for any-to-any multimodal retrieval. Our training recipe combines balanced data exposure, source-homogeneous batching, and multi-positive contrastive learning to accommodate heterogeneous retrieval tasks. Using approximately three million training exposures exclusively from public datasets, Omni2Vec achieves an overall score of 54.7 across 190 tasks on MMEB-V3, outperforming all baselines in our public-data and comparable-scale evaluation. Through systematic experiments, we characterize the interplay between data and model scaling and identify effective strategies for training omni-modal embeddings, including KL distillation, which yields a 3.27-point improvement on video tasks under a matched training budget. Comparisons with models trained on substantially larger corpora suggest considerable potential for further scaling. Beyond semantic alignment, we demonstrate that target-modality preferences can be effectively controlled through lightweight query calibration without modifying the encoder or candidate index. We release the complete training and evaluation pipeline, including data construction recipes, training data, training logs, intermediate checkpoints, model weights, and comprehensive evaluation results, providing a fully reproducible foundation for future research on omni-modal embeddings. Code and models are available at https://github.com/EIT-NLP/Omni2Vec

```bibtex
@article{lu2026omni2vec,
  title={{Omni2Vec: From Omni-Modal Language Models to Unified Embeddings}},
  author={Xuan Lu and Haohang Huang and Qiang Li and Weixiong Lin and Anhao Zhao and Junlong Tong and Yuxuan Zhang and Rui Meng and Xiaoyu Shen},
  journal={arXiv preprint arXiv:2612.09747},
  year={2026},
  eprint={2612.09747},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arxiv.2612.09747},
  url={https://arxiv.org/abs/2612.09747}
}
```

---

<a id="cao2026longbanana"></a>
### LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis

- **Citekey:** `cao2026longbanana`
- **Authors (19):** Haoxiang Cao, Yuxuan Zhang, Penghui Du, Bo Li, Jiajiong Cao, Yingying Fan, Zimeng Wu, Yifu Luo, Mingzhe Zheng, Junwen Miao, Huaisong Zhang, Yang Yao, Yu Wang, Dongfu Jiang, Ping Nie, Wenhu Chen, Chaoqun Wang, Changqian Yu, Kelsey R. Allen
- **Published / Year:** 2026-11-04 (2026)
- **Venue:** NeurIPS 2026 (Evaluations and Datasets Track)
- **arXiv Categories:** `cs.CV`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2611.06856`](https://doi.org/10.48550/arxiv.2611.06856)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `image synthesis`, `multi-reference generation`, `long-context visual benchmark`, `entity-relation graph`, `agent harness`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/cao2026longbanana.html) · [arXiv:2611.06856](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [arXiv HTML](https://arxiv.org/html/2611.06856) · [Code Repository](https://github.com/TIGER-AI-Lab/LongBanana) · [Project Page](https://long-banana.com/)

**TL;DR:** Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework.

**Abstract:**

We introduce LongBanana, to our knowledge the first expert-designed and expert-verified benchmark for long-context multi-reference image synthesis in the age of agent-driven image generation. The task requires retrieving dispersed visual evidence, rejecting distractors, binding entities and relations, and composing one coherent final image from multiple references. LongBanana contains 90 carefully designed tasks organized by a 3-by-3 taxonomy; each task includes about 32 reference images, 20 constraints, and 50 evaluation items, yielding 4,670 expert-specified atomic evaluation items in total. Its graph-grounded evaluation design instantiates each task with reference images and an entity-relation graph, then converts node, edge, and whole-graph obligations into checklist items for Content Fidelity, Relational Binding, and Global Constraint Satisfaction. Reviewed expert labels include a 15% double-labeled subset with 89.4% exact agreement and 0.83 quadratic weighted kappa. We further introduce LongBanana-Gen, an agent-harness framework for long-horizon image generation; experiments show that minimal agent harnesses improve over direct generation, while a ReAct-Plan-Exec-Reflect (RPR) workflow yields harness-dependent gains by strengthening evidence grounding and repair. Together, LongBanana provides an auditable testbed for measuring dense visual evidence use and a shared target for developing stronger agent-driven image-generation systems. Code and data are available at the project page: https://long-banana.com/.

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

---

<a id="zheng2026emoreward"></a>
### EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL

- **Citekey:** `zheng2026emoreward`
- **Authors (22):** Mingzhe Zheng, Yue Wu, Jing Tan, Chang Zou, Dengyang Jiang, Zeyue Tian, Xuanhua He, Ryan Xu, Yunyang Ge, Sihui Ji, Yunlong Lin, Kaihang Pan, Hongru Yan, Sixiang Chen, Dianyi Wang, Julian Zhang, Weijie Kong, Changlin Li, Lanqing Guo, Zhao Zhong, Qifeng Chen, Harry Yang
- **Published / Year:** 2026-11-04 (2026)
- **Venue:** arXiv preprint arXiv:2611.06518
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.48550/arxiv.2611.06518`](https://doi.org/10.48550/arxiv.2611.06518)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `video generation RL`, `reward calibration`, `emotional expression`, `reflective reward gating`, `GRPO`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html) · [arXiv:2611.06518](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [arXiv HTML](https://arxiv.org/html/2611.06518) · [Code Repository](https://github.com/Tencent-Hunyuan/EmoReward) · [Project Page](https://emoreward-project.github.io/)

**TL;DR:** Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation.

**Abstract:**

Group Relative Policy Optimization (GRPO) has advanced generative model post-training in verifiable domains such as code and mathematics, but evaluating video quality, especially emotional expression, often depends on subjective aesthetics and has no uniquely correct target. Existing approaches typically rely on fixed rewards for visual quality, motion quality, and text alignment that poorly capture emotional intent and can invite reward hacking, while RLHF is difficult to scale and subject to individual aesthetic differences that complicate the calibration of facial, body motion, and chromatic cues across narrative contexts. We introduce EmoReward, a new self-evolving training mechanism that distills evidence reliability from reward traces collected during an actual training run to adaptively guide multi-reward weight allocation in subsequent training by determining which emotional evidence to trust and how much to weight it. EmoReward first plans specific grounding cues from the emotional prompt to guide evaluation, then uses heterogeneous signal primitives to score the generated video during the act stage. Reflective Reward Gating calibrates their contributions through instance-level gates for phase, face confidence, conflict, and subtlety, then renormalizes weights over the active set to produce the sample's fused reward. RewardMemory then estimates each primitive's reliability from rollout scores and outcomes within each emotional regime in the finished training run, then fixes bounded multipliers that calibrate fusion weights in the next training run without updating reward models. Experiments on HunyuanVideo 1.5 show improvements across multiple RL algorithms and compare EmoReward with other agentic reward methods under SAGE-GRPO. Ablations and transfer experiments on SD 3.5 and FLUX further support adaptive reward calibration for visual generation.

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

---

<a id="he2026vgi"></a>
### VGI-Bench: Probing Visual Intelligence in Video Generation Models

- **Citekey:** `he2026vgi`
- **Authors (23):** Xuan He, Cong Wei, Yuhao Cheng, Linrui Ma, Yuxuan Zhang, Zuojun Li, Yuhao Wen, Jize Jiang, Zeyi Liu, Yuren Hao, Songcheng Cai, Keming Wu, Penghui Du, Kai Zou, Rui Yang, Chenkai Sun, Ke Yang, Ping Nie, Kelsey R Allen, Chenglong Wang, Michel Galley, Jianfeng Gao, ChengXiang Zhai
- **Published / Year:** 2026-08-20 (2026)
- **Venue:** EMNLP 2026
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.18653/2026.emnlp-main.1770`](https://doi.org/10.18653/2026.emnlp-main.1770)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `video generation`, `visual reasoning`, `visual intelligence benchmark`, `failure analysis`, `denoising dynamics`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/he2026vgi.html) · [arXiv:2608.19583](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [arXiv HTML](https://arxiv.org/html/2608.19583) · [Code Repository](https://github.com/hexuan21/VGI-Bench) · [Project Page](https://hexuan21.github.io/VGI-Bench/)

**TL;DR:** Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models.

**Abstract:**

Recent studies suggest that video generation models can exhibit certain forms of zero-shot visual reasoning through generated frames. Yet reliable evaluation remains challenging: benchmarks should adopt inputs aligned with the visual priors of current video models, require valid evolving processes rather than only plausible final states, and calibrate task difficulty to remain challenging yet partly feasible. To this end, we introduce VGI-bench, containing 27 tasks and 810 instances, organized by a two-level taxonomy of task domains and skill tags for fine-grained evaluation of visual reasoning capabilities of video generation models. Our evaluations show that current generative systems can solve a subset of visually grounded reasoning tasks, but remain far from reliable, with even the strongest model, Seedance 2.0, achieving only 51.0% under our evaluation criteria. Our analysis further explore the output failure modes, input condition sensitivity, performance transfer boundary from synthetic fine-tuning, and internal denoising perspective revealing limited self-correction, where later steps mainly refine early hypotheses rather than correct reasoning errors. We hope VGI-bench will help stimulate the development of next-generation video generation models. Website: https://hexuan21.github.io/VGI-Bench/

```bibtex
@inproceedings{he2026vgi,
  title={{VGI-Bench: Probing Visual Intelligence in Video Generation Models}},
  author={Xuan He and Cong Wei and Yuhao Cheng and Linrui Ma and Yuxuan Zhang and Zuojun Li and Yuhao Wen and Jize Jiang and Zeyi Liu and Yuren Hao and Songcheng Cai and Keming Wu and Penghui Du and Kai Zou and Rui Yang and Chenkai Sun and Ke Yang and Ping Nie and Kelsey R Allen and Chenglong Wang and Michel Galley and Jianfeng Gao and ChengXiang Zhai},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing},
  pages={40335--40371},
  year={2026},
  eprint={2608.19583},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.18653/2026.emnlp-main.1770},
  url={https://aclanthology.org/2026.emnlp-main.1770/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="fan2026medclaw"></a>
### MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning

- **Citekey:** `fan2026medclaw`
- **Authors (13):** Yingying Fan, Penghui Du, Leyan Zhu, Runze He, Zimeng Wu, Yuxuan Zhang, Liang Chen, Jiahao Xie, Jiangtang Wang, Shuai Shao, Anchao Yang, Yutong Bai, Yan Wang
- **Published / Year:** 2026-08-14 (2026)
- **Venue:** arXiv preprint arXiv:2608.14015
- **arXiv Categories:** `cs.CV`, `cs.AI`
- **DOI:** [`10.48550/arxiv.2608.14015`](https://doi.org/10.48550/arxiv.2608.14015)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md), [Self-Evolving Agents](./self-evolving-agents.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `surgical video reasoning`, `agent harness`, `heuristic skill distillation`, `long-horizon video`, `MedClawBench`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/fan2026medclaw.html) · [arXiv:2608.14015](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [arXiv HTML](https://arxiv.org/html/2608.14015) · [Project Page](https://fyycs.github.io/medclaw/)

**TL;DR:** Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions.

**Abstract:**

Understanding tens-of-minutes surgical videos requires long-horizon temporal reasoning, answering what happens before, after, or across stages of a procedure by grounding the question in visual evidence spread across time. Existing approaches handle this poorly: a one-shot vision-language model (VLM) compresses the whole procedure to fit its context window and loses the detail a "before" or "after" question depends on, while video agents that train the model where to look are data-hungry and transfer poorly to out-of-domain surgery. We build an agent harness that separates reasoning from perception and improves by evolving context rather than optimizing weights. A text-only orchestrator plans which evidence to gather and issues an auditable sequence of tool calls, while frozen vision-language sub-agents execute each call over the pixels, viewing, cropping, inspecting frames, and retrieving external knowledge. We further propose a gradient-free, reward-gated Heuristic Skill Distillation loop that mines the agent's own low-scoring traces and keeps a candidate skill only when it raises a validation reward, yielding reusable retrieval skills, notably directed re-look. Growing an external skill library rather than tuning weights, the loop adapts from only about 100 labeled examples, far fewer than supervised or reinforcement fine-tuning requires. To evaluate this agent, we introduce MedClawBench, a de-leaked, doctor-grounded benchmark of 1,123 questions over self-built long neurosurgery recordings and a held-out public lecture-video test split. Across both datasets and all four evaluation dimensions, our agent consistently outperforms one-shot VLMs and general video-agent frameworks, with the largest gains on the long, out-of-domain neurosurgery videos. Project page: https://fyycs.github.io/medclaw/.

```bibtex
@article{fan2026medclaw,
  title={{MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning}},
  author={Yingying Fan and Penghui Du and Leyan Zhu and Runze He and Zimeng Wu and Yuxuan Zhang and Liang Chen and Jiahao Xie and Jiangtang Wang and Shuai Shao and Anchao Yang and Yutong Bai and Yan Wang},
  journal={arXiv preprint arXiv:2608.14015},
  year={2026},
  eprint={2608.14015},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2608.14015},
  url={https://arxiv.org/abs/2608.14015}
}
```

---

<a id="fang2026distributional"></a>
### Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework

- **Citekey:** `fang2026distributional`
- **Authors (11):** Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, Dingjie Song, Yexin Liu, Hao Wang, Harry Yang, Qiang Sun, Yuan Yuan
- **Published / Year:** 2026-07-17 (2026)
- **Venue:** arXiv preprint arXiv:2607.15933
- **arXiv Categories:** `cs.CV`
- **DOI:** [`10.48550/arxiv.2607.15933`](https://doi.org/10.48550/arxiv.2607.15933)
- **Topics:** [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `vector quantization`, `distributional matching`, `Wasserstein distance`, `maximum mean discrepancy`, `codebook collapse`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/fang2026distributional.html) · [arXiv:2607.15933](https://arxiv.org/abs/2607.15933) · [PDF](https://arxiv.org/pdf/2607.15933.pdf) · [arXiv HTML](https://arxiv.org/html/2607.15933) · [Code Repository](https://github.com/VQ-Research/Wasserstein-VQ) · [Project Page](https://vq-research.github.io/Wasserstein-VQ/)

**TL;DR:** Presents a unified theoretical and empirical distributional matching framework for vector quantization using closed-form Wasserstein and nonparametric MMD objectives to mitigate training instability and codebook collapse in visual tokenization.

**Abstract:**

The effectiveness of modern visual representation learning and autoregressive models critically depends on vector quantization (VQ), which discretizes continuous feature representations using a learnable codebook. Despite its widespread use, existing VQ methods often suffer from training instability and codebook collapse, arising from gradient mismatch induced by the straight-through estimator and the under-utilization of code vectors. In this work, we show that both issues can be traced to a fundamental mismatch between the distributions of feature vectors and code vectors, leading to inefficient representation and information loss. Building on this observation, we propose a distributional matching framework for vector quantization. We introduce principled criteria for desirable VQ behavior and demonstrate through theoretical analysis and empirical evaluation that aligning feature and code vector distributions provides a unifying mechanism for mitigating training instability and codebook collapse. We instantiate this framework using a Wasserstein-based objective with an efficient closed-form under a mild Gaussian approximation, and further show that a nonparametric alternative based on maximum mean discrepancy yields comparable performance. Extensive experiments on visual tokenization benchmarks support the effectiveness and robustness of the proposed approach.

```bibtex
@article{fang2026distributional,
  title={{Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework}},
  author={Xianghong Fang and Litao Guo and Hengchao Chen and Yuxuan Zhang and XiaofanXia and Dingjie Song and Yexin Liu and Hao Wang and Harry Yang and Qiang Sun and Yuan Yuan},
  journal={arXiv preprint arXiv:2607.15933},
  year={2026},
  eprint={2607.15933},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2607.15933},
  url={https://arxiv.org/abs/2607.15933}
}
```

---

<a id="zhangrewardharness"></a>
### RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations

- **Citekey:** `zhangrewardharness`
- **Authors (13):** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R Allen
- **Published / Year:** 2026-07-08 (2026)
- **Venue:** COLM 2026
- **DOI:** [`10.52202/087202-0626`](https://doi.org/10.52202/087202-0626)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `agentic reward modeling`, `instruction-guided image editing`, `few-shot preference learning`, `context evolution`, `COLM 2026`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhangrewardharness.html) · [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code Repository](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project Page](https://rewardharness.com/)

**TL;DR:** Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations.

**Abstract:**

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines the library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Project page: https://rewardharness.com/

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

---

<a id="zhang2026and"></a>
### Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback

- **Citekey:** `zhang2026and`
- **Authors (10):** Huaisong Zhang, Hao Yu, Yuxuan Zhang, Jiahe Wang, Xinrui Chen, Haoxiang Cao, Feng Lu, Wendong Zhang, Changqian Yu, Chun Yuan
- **Published / Year:** 2026-06-04 (2026)
- **Venue:** NeurIPS 2026
- **arXiv Categories:** `cs.CV`
- **DOI:** [`10.48550/arxiv.2606.06113`](https://doi.org/10.48550/arxiv.2606.06113)
- **Topics:** [Multimodal Video & Image](./multimodal-video-image.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `text-to-image feedback`, `structured defect grounding`, `SDG-30K`, `BoxFlow-GRPO`, `diffusion alignment`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026and.html) · [arXiv:2606.06113](https://arxiv.org/abs/2606.06113) · [PDF](https://arxiv.org/pdf/2606.06113.pdf) · [arXiv HTML](https://arxiv.org/html/2606.06113) · [Code Repository](https://github.com/nianbai006/SDG)

**TL;DR:** Proposes Structured Defect Grounding (SDG), casting text-to-image defect diagnosis as structured (location, type, reason, importance) set prediction with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment.

**Abstract:**

Despite generating increasingly photorealistic images, text-to-image (T2I) models still exhibit localized, subtle, and structurally complex failures. Diagnosing these failures requires instance-level feedback that answers where a defect occurs, what type it is, why it is defective, and its importance to overall image quality. While recent dense-feedback methods move beyond scalar supervision, their heatmap-centric representations still formulate diagnosis as pixel-field regression, making it difficult to localize variable-cardinality defects and bind semantic reasons to individual failures. To address this representation bottleneck, we propose Structured Defect Grounding (SDG), which casts T2I diagnosis as structured set prediction by modeling each defect as a (location, type, reason, importance) tuple. To make this formulation trainable and measurable, we introduce SDG-30K, a 30K-image dataset with box-grounded annotations across four modern T2I generators, together with a dedicated evaluation protocol, SDG-Eval. Building on this structured representation, we further present a diagnosis-to-alignment framework in which a Vision-Language Model (VLM) serves as the SDG detector, and BoxFlow-GRPO converts predicted defect sets into box-derived, importance-weighted spatial rewards for diffusion model alignment. Extensive experiments show that our SDG detector outperforms leading proprietary VLMs on structured defect grounding, while SDG-guided rewards consistently improve T2I alignment and support localized image refinement. These results establish SDG as a unified, instance-level interface for diagnosing, evaluating, and enhancing modern generative models.

```bibtex
@article{zhang2026and,
  title={{Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback}},
  author={Huaisong Zhang and Hao Yu and Yuxuan Zhang and Jiahe Wang and Xinrui Chen and Haoxiang Cao and Feng Lu and Wendong Zhang and Changqian Yu and Chun Yuan},
  journal={arXiv preprint arXiv:2606.06113},
  year={2026},
  eprint={2606.06113},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2606.06113},
  url={https://arxiv.org/abs/2606.06113}
}
```

---

<a id="zhang2026rewardharness"></a>
### RewardHarness: Self-Evolving Agentic Post-Training

- **Citekey:** `zhang2026rewardharness`
- **Authors (14):** Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Junwen Miao, Huaisong Zhang, Songcheng Cai, Yubo Wang, Dongfu Jiang, Yuyu Zhang, Changqian Yu, Ping Nie, Wenhu Chen, Kelsey R. Allen
- **Published / Year:** 2026-05-09 (2026)
- **Venue:** arXiv preprint arXiv:2605.08703
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.CV`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2605.08703`](https://doi.org/10.48550/arxiv.2605.08703)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `agentic reward modeling`, `context evolution`, `instruction-guided image editing`, `FlowGRPO`, `few-shot preference alignment`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) · [arXiv:2605.08703](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [arXiv HTML](https://arxiv.org/html/2605.08703) · [Code Repository](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project Page](https://rewardharness.com)

**TL;DR:** Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing.

**Abstract:**

Aligning generative models with human preferences remains a central challenge. While RLHF is widely adopted, it relies on large-scale preference data. This limitation is particularly evident in evaluating instruction-guided image edits, even though humans can often learn such preferences from only a few examples. We present RewardHarness, a training-free, self-evolving agentic reward framework that reframes reward modeling as context evolution rather than weight optimization. Instead of learning from large-scale annotations, RewardHarness aligns with human preferences by iteratively evolving a library of tools and skills from as few as 100 preference demonstrations. Given a source image, an edited image, and an editing instruction, an orchestrator agent selects the most relevant subset of tools and skills from the maintained library, and sub-agents invoke them to construct a reasoning chain that produces a reward score. By comparing predicted scores with ground-truth preferences and analyzing successes and failures in the reasoning process, the orchestrator automatically refines its library of tools and skills without additional human annotation. Using only 0.05% of the EditReward preference data, RewardHarness achieves 47.4% average accuracy on EditReward-Bench K=2/3/4 and GenAI-Bench, surpassing GPT-5 by 5.3 points. When used as a reward signal in FlowGRPO, RL-tuned models achieve 3.52 on ImgEdit-Bench. Code and model are available at the project page: https://rewardharness.com/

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

---

<a id="zhang2026watch"></a>
### Watch Before You Answer: Learning from Visually Grounded Post-Training

- **Citekey:** `zhang2026watch`
- **Authors (11):** Yuxuan Zhang, EunJeong Hwang, Huaisong Zhang, Penghui Du, Yiming Jia, Dongfu Jiang, Xuan He, Shenhui Zhang, Ping Nie, Peter West, Kelsey R. Allen
- **Published / Year:** 2026-04-06 (2026)
- **Venue:** arXiv preprint arXiv:2604.05117
- **arXiv Categories:** `cs.CV`, `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2604.05117`](https://doi.org/10.48550/arxiv.2604.05117)
- **Topics:** [Multimodal Video & Image](./multimodal-video-image.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `video understanding`, `visual grounding`, `post-training data curation`, `linguistic bias`, `VLM reinforcement learning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026watch.html) · [arXiv:2604.05117](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [arXiv HTML](https://arxiv.org/html/2604.05117) · [Code Repository](https://github.com/reacher-z/vidground) · [Project Page](https://vidground.etuagi.com/)

**TL;DR:** Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data.

**Abstract:**

It is critical for vision-language models (VLMs) to comprehensively understand visual, temporal, and textual cues. However, despite rapid progress in multimodal modeling, video understanding performance still lags behind text-based reasoning. In this work, we find that progress is even worse than previously assumed: commonly reported long video understanding benchmarks contain 40-60% of questions that can be answered using text cues alone. Furthermore, we find that these issues are also pervasive in widely used post-training datasets, potentially undercutting the ability of post-training to improve VLM video understanding performance. Guided by this observation, we introduce VidGround as a simple yet effective solution: using only the actual visually grounded questions without any linguistic biases for post-training. When used in tandem with RL-based post-training algorithms, this simple technique improves performance by up to 6.2 points relative to using the full dataset, while using only 69.1% of the original post-training data. Moreover, we show that data curation with a simple post-training algorithm outperforms several more complex post-training techniques, highlighting that data quality is a major bottleneck for improving video understanding in VLMs. These results underscore the importance of curating post-training data and evaluation benchmarks that truly require visual grounding to advance the development of more capable VLMs. Project page: http://vidground.etuagi.com.

```bibtex
@article{zhang2026watch,
  title={{Watch Before You Answer: Learning from Visually Grounded Post-Training}},
  author={Yuxuan Zhang and EunJeong Hwang and Huaisong Zhang and Penghui Du and Yiming Jia and Dongfu Jiang and Xuan He and Shenhui Zhang and Ping Nie and Peter West and Kelsey R. Allen},
  journal={arXiv preprint arXiv:2604.05117},
  year={2026},
  eprint={2604.05117},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2604.05117},
  url={https://arxiv.org/abs/2604.05117}
}
```

---

<a id="he2025videoscore2"></a>
### VideoScore2: Think before You Score in Generative Video Evaluation

- **Citekey:** `he2025videoscore2`
- **Authors (24):** Xuan He, Dongfu Jiang, Ping Nie, Minghao Liu, Zhengxuan Jiang, Mingyi Su, Wentao Ma, Junru Lin, Chun Ye, Yi Lu, Keming Wu, Benjamin Schneider, Quy Duc Do, Zhuofeng Li, Yiming Jia, Yuxuan Zhang, Guo Cheng, Haozhe Wang, Wangchunshu Zhou, Qunshu Lin, Yuanxing Zhang, Ge Zhang, Wenhao Huang, Wenhu Chen
- **Published / Year:** 2025-09-26 (2025)
- **Venue:** TMLR 2026
- **arXiv Categories:** `cs.CV`, `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2509.22799`](https://doi.org/10.48550/arxiv.2509.22799)
- **Topics:** [Multimodal Video & Image](./multimodal-video-image.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `video quality evaluation`, `chain-of-thought reward model`, `VideoFeedback2`, `GRPO`, `Best-of-N sampling`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/he2025videoscore2.html) · [arXiv:2509.22799](https://arxiv.org/abs/2509.22799) · [PDF](https://arxiv.org/pdf/2509.22799.pdf) · [arXiv HTML](https://arxiv.org/html/2509.22799) · [Code Repository](https://github.com/TIGER-AI-Lab/VideoScore2) · [Project Page](https://tiger-ai-lab.github.io/VideoScore2/)

**TL;DR:** Presents VideoScore2, a multi-dimensional interpretable video evaluator trained via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score visual quality, text alignment, and physical consistency with chain-of-thought rationales.

**Abstract:**

Recent advances in text-to-video generation have produced increasingly realistic and diverse content, yet evaluating such videos remains a fundamental challenge due to their multi-faceted nature encompassing visual quality, semantic alignment, and physical consistency. Existing evaluators and reward models are limited to single opaque scores, lack interpretability, or provide only coarse analysis, making them insufficient for capturing the comprehensive nature of video quality assessment. We present VideoScore2, a multi-dimensional, interpretable, and human-aligned framework that explicitly evaluates visual quality, text-to-video alignment, and physical/common-sense consistency while producing detailed chain-of-thought rationales. Our model is trained on a large-scale dataset VideoFeedback2 containing 27,168 human-annotated videos with both scores and reasoning traces across three dimensions, using a two-stage pipeline of supervised fine-tuning followed by reinforcement learning with Group Relative Policy Optimization (GRPO) to enhance analytical robustness. Extensive experiments demonstrate that VideoScore2 achieves superior performance with 44.35 (+5.94) accuracy on our in-domain benchmark VideoScore-Bench-v2 and 50.37 (+4.32) average performance across four out-of-domain benchmarks (VideoGenReward-Bench, VideoPhy2, etc), while providing interpretable assessments that bridge the gap between evaluation and controllable generation through effective reward modeling for Best-of-N sampling. Project Page: https://tiger-ai-lab.github.io/VideoScore2/

```bibtex
@article{he2025videoscore2,
  title={{VideoScore2: Think before You Score in Generative Video Evaluation}},
  author={Xuan He and Dongfu Jiang and Ping Nie and Minghao Liu and Zhengxuan Jiang and Mingyi Su and Wentao Ma and Junru Lin and Chun Ye and Yi Lu and Keming Wu and Benjamin Schneider and Quy Duc Do and Zhuofeng Li and Yiming Jia and Yuxuan Zhang and Guo Cheng and Haozhe Wang and Wangchunshu Zhou and Qunshu Lin and Yuanxing Zhang and Ge Zhang and Wenhao Huang and Wenhu Chen},
  journal={arXiv preprint arXiv:2509.22799},
  year={2025},
  eprint={2509.22799},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2509.22799},
  url={https://arxiv.org/abs/2509.22799}
}
```

---

<a id="fang2025enhancing"></a>
### Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study

- **Citekey:** `fang2025enhancing`
- **Authors (11):** Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, Dingjie Song, Yexin Liu, Hao Wang, Harry Yang, Yuan Yuan, Qiang Sun
- **Published / Year:** 2025-06-18 (2025)
- **Venue:** arXiv preprint arXiv:2506.15078
- **arXiv Categories:** `cs.CV`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2506.15078`](https://doi.org/10.48550/arxiv.2506.15078)
- **Topics:** [Multimodal Video & Image](./multimodal-video-image.md)
- **Keywords:** `vector quantization`, `Wasserstein distance`, `codebook utilization`, `gradient mismatch`, `visual representation learning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/fang2025enhancing.html) · [arXiv:2506.15078](https://arxiv.org/abs/2506.15078) · [PDF](https://arxiv.org/pdf/2506.15078.pdf) · [arXiv HTML](https://arxiv.org/html/2506.15078) · [Code Repository](https://github.com/VQ-Research/Wasserstein-VQ)

**TL;DR:** Demonstrates theoretically and empirically that aligning feature and code vector distributions with Wasserstein distance mitigates training instability and codebook collapse in vector quantization, achieving near-100% utilization.

**Abstract:**

The success of autoregressive models largely depends on the effectiveness of vector quantization, a technique that discretizes continuous features by mapping them to the nearest code vectors within a learnable codebook. Two critical issues in existing vector quantization methods are training instability and codebook collapse. Training instability arises from the gradient discrepancy introduced by the straight-through estimator, especially in the presence of significant quantization errors, while codebook collapse occurs when only a small subset of code vectors are utilized during training. A closer examination of these issues reveals that they are primarily driven by a mismatch between the distributions of the features and code vectors, leading to unrepresentative code vectors and significant data information loss during compression. To address this, we employ the Wasserstein distance to align these two distributions, achieving near 100% codebook utilization and significantly reducing the quantization error. Both empirical and theoretical analyses validate the effectiveness of the proposed approach.

```bibtex
@article{fang2025enhancing,
  title={{Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study}},
  author={Xianghong Fang and Litao Guo and Hengchao Chen and Yuxuan Zhang and XiaofanXia and Dingjie Song and Yexin Liu and Hao Wang and Harry Yang and Yuan Yuan and Qiang Sun},
  journal={arXiv preprint arXiv:2506.15078},
  year={2025},
  eprint={2506.15078},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2506.15078},
  url={https://arxiv.org/abs/2506.15078}
}
```

---

<a id="he2025plaicraft"></a>
### PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI

- **Citekey:** `he2025plaicraft`
- **Authors (10):** Yingchen He, Christian D. Weilbach, Martyna E. Wojciechowska, Yiyuan Sun, Jason Yoo, Yuxuan Zhang, Oluwanifemi A. Adekanye, Chia-Hong Hsu, Vasileios Lioutas, Frank Wood
- **Published / Year:** 2025-05-19 (2025)
- **Venue:** arXiv preprint arXiv:2505.12707
- **arXiv Categories:** `cs.LG`, `cs.AI`, `cs.MA`
- **DOI:** [`10.48550/arxiv.2505.12707`](https://doi.org/10.48550/arxiv.2505.12707)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md), [Multimodal Video & Image](./multimodal-video-image.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `embodied AI`, `multimodal dataset`, `Minecraft gameplay`, `vision-speech-action`, `millisecond alignment`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/he2025plaicraft.html) · [arXiv:2505.12707](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [arXiv HTML](https://arxiv.org/html/2505.12707) · [Project Page](https://plaicraft.ai/)

**TL;DR:** Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite.

**Abstract:**

Advances in deep generative modeling have made it increasingly plausible to train human-level embodied agents. Yet progress has been limited by the absence of large-scale, real-time, multi-modal, and socially interactive datasets that reflect the sensory-motor complexity of natural environments. To address this, we present PLAICraft, a novel data collection platform and dataset capturing multiplayer Minecraft interactions across five time-aligned modalities: video, game output audio, microphone input audio, mouse, and keyboard actions. Each modality is logged with millisecond time precision, enabling the study of synchronous, embodied behaviour in a rich, open-ended world. The dataset comprises 5525 hours of interactive gameplay from more than 232 participants. Alongside the dataset, we provide an evaluation suite for benchmarking model capabilities in object recognition, spatial awareness, language grounding, and long-term memory. PLAICraft opens a path toward training and evaluating agents that act fluently and purposefully in real time, paving the way for truly embodied artificial intelligence.

```bibtex
@article{he2025plaicraft,
  title={{PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI}},
  author={Yingchen He and Christian D. Weilbach and Martyna E. Wojciechowska and Yiyuan Sun and Jason Yoo and Yuxuan Zhang and Oluwanifemi A. Adekanye and Chia-Hong Hsu and Vasileios Lioutas and Frank Wood},
  journal={arXiv preprint arXiv:2505.12707},
  year={2025},
  eprint={2505.12707},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  doi={10.48550/arxiv.2505.12707},
  url={https://arxiv.org/abs/2505.12707}
}
```

---

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (15 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (20 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
