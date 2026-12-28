[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/post-training-reasoning.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Post-Training, Reward Modeling & Reasoning

> Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.

**Topic Slug:** `post-training-reasoning` · **Papers:** 18 · **Year Span:** 2025–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Strengthening foundation models after pre-training requires objectives and feedback mechanisms that improve specialized reasoning without eroding general capabilities or inviting reward hacking. This research theme spans mid-training, supervised fine-tuning, reinforcement learning, test-time computation, and controllable alignment.

Contributions include reframing reward modeling as training-free agentic context evolution, calibrating multi-reward RL for subjective generative tasks, preserving plausible pretrained alternatives during SFT, exploiting function-call isomorphism in fill-in-the-middle coding mid-training, adapting on-policy self-distillation to diffusion LLMs, looping decision-model layers for adaptive compute, calibrating activation steering intensity, and balancing safety against over-refusal via intent reasoning.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](#zheng2026emoreward)** (`zheng2026emoreward`) | 2026-11-04 | arXiv preprint arXiv:2611.06518 | [arXiv](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [Code](https://github.com/Tencent-Hunyuan/EmoReward) · [Project](https://emoreward-project.github.io/) · [Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html) | Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation. |
| 2 | **[IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems](#yang2026iquest)** (`yang2026iquest`) | 2026-10-22 | arXiv preprint arXiv:2610.30949 | [arXiv](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [Code](https://github.com/IQuestLab/IQuest-Q1) · [Page](https://yuxuan.world/citation/papers/yang2026iquest.html) | Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems. |
| 3 | **[StopLoss: Teaching Agents to Predict Failure and Stop Early](#liang2026stoploss)** (`liang2026stoploss`) | 2026-10-18 | arXiv preprint arXiv:2610.25525 | [arXiv](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [Code](https://github.com/TIGER-AI-Lab/StopLoss) · [Project](https://tiger-ai-lab.github.io/StopLoss/) · [Page](https://yuxuan.world/citation/papers/liang2026stoploss.html) | Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve. |
| 4 | **[LEV: Thinking Fast and Deep with Looped Decision Models](#song2026lev)** (`song2026lev`) | 2026-10-14 | arXiv preprint arXiv:2610.20951 | [arXiv](https://arxiv.org/abs/2610.20951) · [PDF](https://arxiv.org/pdf/2610.20951.pdf) · [Code](https://github.com/OpenLAIR/lev) · [Project](https://openlair.github.io/lev/) · [Page](https://yuxuan.world/citation/papers/song2026lev.html) | Presents LEV, a looped decision model that thinks deeper by rerunning its layers without decoding tokens and uses an on-demand stopper to raise accuracy on hard questions while preserving sub-50 ms latency. |
| 5 | **[Harnessing LLMs as Agents: What Does It Cost?](#zhao2026harnessing)** (`zhao2026harnessing`) | 2026-10-01 | arXiv preprint arXiv:2610.02488 | [arXiv](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf) · [Page](https://yuxuan.world/citation/papers/zhao2026harnessing.html) | Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses. |
| 6 | **[Persona Dosing: Calibrated Activation Steering for Graded Trait Control](#jin2026persona)** (`jin2026persona`) | 2026-09-28 | arXiv preprint arXiv:2609.36388 | [arXiv](https://arxiv.org/abs/2609.36388) · [PDF](https://arxiv.org/pdf/2609.36388.pdf) · [Page](https://yuxuan.world/citation/papers/jin2026persona.html) | Studies graded persona dosing and introduces PersonaDose, a description-conditioned activation-steering controller calibrated against measured trait expression to hit targeted persona intensities while preserving coherence. |
| 7 | **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](#du2026rsi)** (`du2026rsi`) | 2026-09-28 | arXiv preprint arXiv:2609.35561 | [arXiv](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [Code](https://github.com/DorothyDUUU/RSI-Master) · [Page](https://yuxuan.world/citation/papers/du2026rsi.html) | Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training. |
| 8 | **[WebWorld: The Browser as a World Model for Self-Improving Web Code](#wu2026webworld)** (`wu2026webworld`) | 2026-08-31 | EMNLP 2026 | [arXiv](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld) · [Page](https://yuxuan.world/citation/papers/wu2026webworld.html) | Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision. |
| 9 | **[Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](#wang2026function)** (`wang2026function`) | 2026-07-14 | arXiv preprint arXiv:2607.12463 | [arXiv](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [Code](https://github.com/TIGER-AI-Lab/FIM-Midtraining) · [Page](https://yuxuan.world/citation/papers/wang2026function.html) | Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion. |
| 10 | **[RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations](#zhangrewardharness)** (`zhangrewardharness`) | 2026-07-08 | COLM 2026 | [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com/) · [Page](https://yuxuan.world/citation/papers/zhangrewardharness.html) | Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations. |
| 11 | **[LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning](#wang2026lp)** (`wang2026lp`) | 2026-07-06 | arXiv preprint arXiv:2607.04733 | [arXiv](https://arxiv.org/abs/2607.04733) · [PDF](https://arxiv.org/pdf/2607.04733.pdf) · [Page](https://yuxuan.world/citation/papers/wang2026lp.html) | Proposes LP-SFT, a local-preserving supervised fine-tuning objective applying a locally normalized KL loss over non-label top-K candidates to keep plausible base-endorsed alternatives alive while improving both pass@1 and pass@k. |
| 12 | **[Learning from the Self-future: On-policy Self-distillation for dLLMs](#luo2026learning)** (`luo2026learning`) | 2026-06-16 | NeurIPS 2026 | [arXiv](https://arxiv.org/abs/2606.18195) · [PDF](https://arxiv.org/pdf/2606.18195.pdf) · [Code](https://github.com/xingzhejun/d-opsd-code) · [Page](https://yuxuan.world/citation/papers/luo2026learning.html) | Introduces d-OPSD, an on-policy self-distillation framework for diffusion LLMs using self-generated answer suffix conditioning and step-level denoising supervision that outperforms RLVR and SFT with roughly 10% of the optimization steps. |
| 13 | **[Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback](#zhang2026and)** (`zhang2026and`) | 2026-06-04 | NeurIPS 2026 | [arXiv](https://arxiv.org/abs/2606.06113) · [PDF](https://arxiv.org/pdf/2606.06113.pdf) · [Code](https://github.com/nianbai006/SDG) · [Page](https://yuxuan.world/citation/papers/zhang2026and.html) | Proposes Structured Defect Grounding (SDG), casting text-to-image defect diagnosis as structured (location, type, reason, importance) set prediction with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment. |
| 14 | **[MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection](#wang2026mira)** (`wang2026mira`) | 2026-05-28 | arXiv preprint arXiv:2605.30288 | [arXiv](https://arxiv.org/abs/2605.30288) · [PDF](https://arxiv.org/pdf/2605.30288.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/mira) · [Page](https://yuxuan.world/citation/papers/wang2026mira.html) | Proposes MIRA, a source-aware mid-training data-selection framework that discovers per-source rubrics and distills them into scalable student scorers, matching full-corpus code benchmark performance with half the training tokens. |
| 15 | **[RewardHarness: Self-Evolving Agentic Post-Training](#zhang2026rewardharness)** (`zhang2026rewardharness`) | 2026-05-09 | arXiv preprint arXiv:2605.08703 | [arXiv](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com) · [Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) | Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing. |
| 16 | **[Watch Before You Answer: Learning from Visually Grounded Post-Training](#zhang2026watch)** (`zhang2026watch`) | 2026-04-06 | arXiv preprint arXiv:2604.05117 | [arXiv](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [Code](https://github.com/reacher-z/vidground) · [Project](https://vidground.etuagi.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026watch.html) | Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data. |
| 17 | **[VideoScore2: Think before You Score in Generative Video Evaluation](#he2025videoscore2)** (`he2025videoscore2`) | 2025-09-26 | TMLR 2026 | [arXiv](https://arxiv.org/abs/2509.22799) · [PDF](https://arxiv.org/pdf/2509.22799.pdf) · [Code](https://github.com/TIGER-AI-Lab/VideoScore2) · [Project](https://tiger-ai-lab.github.io/VideoScore2/) · [Page](https://yuxuan.world/citation/papers/he2025videoscore2.html) | Presents VideoScore2, a multi-dimensional interpretable video evaluator trained via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score visual quality, text alignment, and physical consistency with chain-of-thought rationales. |
| 18 | **[IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement](#shen2025intentionreasoner)** (`shen2025intentionreasoner`) | 2025-08-27 | arXiv preprint arXiv:2508.20151 | [arXiv](https://arxiv.org/abs/2508.20151) · [PDF](https://arxiv.org/pdf/2508.20151.pdf) · [Page](https://yuxuan.world/citation/papers/shen2025intentionreasoner.html) | Introduces IntentionReasoner, a dedicated LLM safeguard model trained via SFT and multi-reward RL on 163K annotated queries for intent reasoning, safety classification, and selective query rewriting to boost safety while reducing over-refusal. |

## Annotated Bibliography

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

<a id="yang2026iquest"></a>
### IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems

- **Citekey:** `yang2026iquest`
- **Authors (177):** A. Jian Yang, An Huang, Bo Dan, Chen Mu, Chengran Yang, Chuan Shi, Feng Chang, Hongxin Li, Hongyuan Tao, Jinxing Zhang, Jujie He, Kun Wang, Lin Jing, Ming Yang, Qicheng Hu, Renyuan Li, Shark Liu, Shawn Guo, Shi Qing, Shi Zhong, Tianyu Zheng, Wei Liu, Wei Zhang, Wenrui Cai, Wenxiao Chen, Xuxing Chen, Yan Xing, Yi Xing, Yifan Luo, Yiran Xing, Yizhi Li, Yongsheng Kang, Yucheng Ding, Yue Song, Yun Qing, Yunqi Liu, Zelong Huang, Zhengmao Ye, Zhentao Fan, Zhiteng Li, Ziling Huang, Bihong Tang, Bingli Wang, Ce Jun, Changhao Chen, Chen Hu, Chen Xiao, Chi Liu, Chunjiang Ge, Danyang Li, Deyang Kong, Dian Qi, Ding Tan, Evan Yang, Fanglin Xu, Fei Bai, Gang Liu, Guochang Li, Hao Tang, Haoran Feng, Haowen Wang, Huahao Hu, Huanjin Yao, Huatong Song, Jia Deng, Jiajun Wu, Jialiang Cheng, Jiayi Liang, Jiayi Wu, Jie Deng, Jiejun Tan, Jing Yang, Jingda Xu, Junhang Cheng, Junxiao Liu, Kai Lv, Kaixiang Pan, Kecheng Lu, Kun Zeng, Kun Zheng, Kunbo Ding, Liang Qiu, Lingyi Sun, Luan Zhang, Mengxiao Lv, Ning Dong, Pei Wang, Peng Zhang, Qingsong Cai, Qixiang Yin, Qiyao Wang, Renbiao Liu, Renfei Dang, Ruihang Li, Ruirui Huang, Shanhui Yin, Shen Jian, Shengjie Fang, Shikai Li, Shinan Zhang, Shiqi Chen, Shuai Liu, Shuangqi Li, Shuo Tang, Shuqing Deng, Sijin Hao, Siwei Wu, Siyue Wang, Tao Hai, Tao Ren, TingYang Chen, Wei Shao, Weicheng Gu, Weihan Peng, Wenlong Miao, Xavier Yu, Xiangyuan Ji, Xiaocheng Li, Xiaodong Huang, Xiaohan Ge, Xiaoxiang Shi, Xiaoyang Zhang, Xiaoyu Yang, Xidong Wang, Xin Li, Xinyu Tang, Xiyuan Yang, Xudong Ma, Ya Tong, Yachao Wang, Yang Tian, Yaxin Du, Yeli Ruan, Yi Wang, Yi Yu, Yibin Feng, Yibo Tan, Yihang Wang, Yiming Ju, Yinda Chen, Yinda Chen, Yingjie Du, Yiwei Liu, Yizhi Zhou, Yuan Wei, Yuli Chen, Yuqi Zhu, Yuwen Li, Yuxi Dong, Yuxuan Zhang, Yuyang Song, Zhange Zhang, Zhaohan Zhang, Zhaoyi Li, Zhen Zhang, Zhengbo Zhang, Zhihang Hu, Zhiwei Yu, Zhixin Xie, Zhiyu Chen, Zhizhao Luo, Zhongyuan Wu, Zhou Fang, Zhu Lin, Zhuocheng Gong, Zixi Zhao, Ziyang Zeng, Ziyi Wang, Ziyu Zhao, Ran Tao, Mingjie Tang, Chuan Hao, Peihao Wu, Jianzhou Wang, Nan Jiang, Yuan Zhi, Bryan Dai
- **Published / Year:** 2026-10-22 (2026)
- **Venue:** arXiv preprint arXiv:2610.30949
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2610.30949`](https://doi.org/10.48550/arxiv.2610.30949)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `agentic foundation model`, `Mixture-of-Experts`, `CLI coding agents`, `multi-scaffold post-training`, `model merging`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yang2026iquest.html) · [arXiv:2610.30949](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [arXiv HTML](https://arxiv.org/html/2610.30949) · [Code Repository](https://github.com/IQuestLab/IQuest-Q1)

**TL;DR:** Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems.

**Abstract:**

We present IQuest-Q1, a sparse Mixture-of-Experts (MoE) agentic foundation model with 320B total parameters (15B activated). IQuest-Q1 is developed through a three-stage process: (1) stable and efficient pre-training, combining Stable SplitNorm, Muon, and muP with a two-stage curriculum whose second stage increases the coding-data mixture, preserving a wide stability margin between safe and optimal learning rates; (2) fine-grained mid-training, expanding the data mixture across domains and formats and progressively extending the context; and (3) multi-scaffold with multi-version post-training, combining SFT, domain-specialized RL, and MOPD across various scaffolds to integrate complementary training signals and strengthen agentic coding capabilities. Furthermore, model merging combines different experts and checkpoints from different stages while mitigating conflicts among their parameter updates. The resulting IQuest-Q1 demonstrates capabilities in both coding and general tasks. We release IQuest-Q1 as an open-source model to support community research and development.

```bibtex
@article{yang2026iquest,
  title={{IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems}},
  author={A. Jian Yang and An Huang and Bo Dan and Chen Mu and Chengran Yang and Chuan Shi and Feng Chang and Hongxin Li and Hongyuan Tao and Jinxing Zhang and Jujie He and Kun Wang and Lin Jing and Ming Yang and Qicheng Hu and Renyuan Li and Shark Liu and Shawn Guo and Shi Qing and Shi Zhong and Tianyu Zheng and Wei Liu and Wei Zhang and Wenrui Cai and Wenxiao Chen and Xuxing Chen and Yan Xing and Yi Xing and Yifan Luo and Yiran Xing and Yizhi Li and Yongsheng Kang and Yucheng Ding and Yue Song and Yun Qing and Yunqi Liu and Zelong Huang and Zhengmao Ye and Zhentao Fan and Zhiteng Li and Ziling Huang and Bihong Tang and Bingli Wang and Ce Jun and Changhao Chen and Chen Hu and Chen Xiao and Chi Liu and Chunjiang Ge and Danyang Li and Deyang Kong and Dian Qi and Ding Tan and Evan Yang and Fanglin Xu and Fei Bai and Gang Liu and Guochang Li and Hao Tang and Haoran Feng and Haowen Wang and Huahao Hu and Huanjin Yao and Huatong Song and Jia Deng and Jiajun Wu and Jialiang Cheng and Jiayi Liang and Jiayi Wu and Jie Deng and Jiejun Tan and Jing Yang and Jingda Xu and Junhang Cheng and Junxiao Liu and Kai Lv and Kaixiang Pan and Kecheng Lu and Kun Zeng and Kun Zheng and Kunbo Ding and Liang Qiu and Lingyi Sun and Luan Zhang and Mengxiao Lv and Ning Dong and Pei Wang and Peng Zhang and Qingsong Cai and Qixiang Yin and Qiyao Wang and Renbiao Liu and Renfei Dang and Ruihang Li and Ruirui Huang and Shanhui Yin and Shen Jian and Shengjie Fang and Shikai Li and Shinan Zhang and Shiqi Chen and Shuai Liu and Shuangqi Li and Shuo Tang and Shuqing Deng and Sijin Hao and Siwei Wu and Siyue Wang and Tao Hai and Tao Ren and TingYang Chen and Wei Shao and Weicheng Gu and Weihan Peng and Wenlong Miao and Xavier Yu and Xiangyuan Ji and Xiaocheng Li and Xiaodong Huang and Xiaohan Ge and Xiaoxiang Shi and Xiaoyang Zhang and Xiaoyu Yang and Xidong Wang and Xin Li and Xinyu Tang and Xiyuan Yang and Xudong Ma and Ya Tong and Yachao Wang and Yang Tian and Yaxin Du and Yeli Ruan and Yi Wang and Yi Yu and Yibin Feng and Yibo Tan and Yihang Wang and Yiming Ju and Yinda Chen and Yinda Chen and Yingjie Du and Yiwei Liu and Yizhi Zhou and Yuan Wei and Yuli Chen and Yuqi Zhu and Yuwen Li and Yuxi Dong and Yuxuan Zhang and Yuyang Song and Zhange Zhang and Zhaohan Zhang and Zhaoyi Li and Zhen Zhang and Zhengbo Zhang and Zhihang Hu and Zhiwei Yu and Zhixin Xie and Zhiyu Chen and Zhizhao Luo and Zhongyuan Wu and Zhou Fang and Zhu Lin and Zhuocheng Gong and Zixi Zhao and Ziyang Zeng and Ziyi Wang and Ziyu Zhao and Ran Tao and Mingjie Tang and Chuan Hao and Peihao Wu and Jianzhou Wang and Nan Jiang and Yuan Zhi and Bryan Dai},
  journal={arXiv preprint arXiv:2610.30949},
  year={2026},
  eprint={2610.30949},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2610.30949},
  url={https://arxiv.org/abs/2610.30949}
}
```

---

<a id="liang2026stoploss"></a>
### StopLoss: Teaching Agents to Predict Failure and Stop Early

- **Citekey:** `liang2026stoploss`
- **Authors (6):** Jiarong Liang, Xueguang Ma, Dongfu Jiang, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-10-18 (2026)
- **Venue:** arXiv preprint arXiv:2610.25525
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2610.25525`](https://doi.org/10.48550/arxiv.2610.25525)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `early stopping`, `failure prediction`, `coding agents`, `outcome supervision`, `cost efficiency`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/liang2026stoploss.html) · [arXiv:2610.25525](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [arXiv HTML](https://arxiv.org/html/2610.25525) · [Code Repository](https://github.com/TIGER-AI-Lab/StopLoss) · [Project Page](https://tiger-ai-lab.github.io/StopLoss/)

**TL;DR:** Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve.

**Abstract:**

Coding agents keep working on runs that will fail verification, and asking a frontier model to watch for this is expensive in its own right. We introduce StopLoss, a small external monitor that learns failure recognition from completed trajectories and their verifier outcomes. The name is inspired by the stop-loss order in finance: StopLoss ends a run early when the run is likely to fail, which saves resources. Final outcomes label earlier local windows, so a fine-tuned language model can score the most recent tool steps in a single forward pass, and a threshold calibrated on successful runs turns that score into an abort decision without changing the executor. Trained on GPT-family SWE-rebench trajectories and evaluated on SWE-bench Verified and a SWE-bench Pro subset with GPT and Claude executors, StopLoss is compared against six general-purpose judges reading identical windows. Outcome supervision lifts failure prediction from near chance to a useful signal at the first check, at one to two orders of magnitude lower cost per check than any tested judge. This translates into savings: relative to completing every task, StopLoss lowers cost per retained solve by 4.5% on Verified while preserving 99% of successful runs, and by up to 31% on the costlier Pro subset, reaching 48% with a Qwen3-8B backbone, and in all four settings its cost per retained solve is below that of every judge policy. Outcome-trained small monitors can make failure recognition cheap enough for early stopping to pay for itself.

```bibtex
@article{liang2026stoploss,
  title={{StopLoss: Teaching Agents to Predict Failure and Stop Early}},
  author={Jiarong Liang and Xueguang Ma and Dongfu Jiang and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.25525},
  year={2026},
  eprint={2610.25525},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.25525},
  url={https://arxiv.org/abs/2610.25525}
}
```

---

<a id="song2026lev"></a>
### LEV: Thinking Fast and Deep with Looped Decision Models

- **Citekey:** `song2026lev`
- **Authors (4):** Dingjie Song, Zhiling Yan, Yuxuan Zhang, Lichao Sun
- **Published / Year:** 2026-10-14 (2026)
- **Venue:** arXiv preprint arXiv:2610.20951
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2610.20951`](https://doi.org/10.48550/arxiv.2610.20951)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `looped language models`, `decision models`, `adaptive depth`, `test-time compute`, `low-latency reasoning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/song2026lev.html) · [arXiv:2610.20951](https://arxiv.org/abs/2610.20951) · [PDF](https://arxiv.org/pdf/2610.20951.pdf) · [arXiv HTML](https://arxiv.org/html/2610.20951) · [Code Repository](https://github.com/OpenLAIR/lev) · [Project Page](https://openlair.github.io/lev/)

**TL;DR:** Presents LEV, a looped decision model that thinks deeper by rerunning its layers without decoding tokens and uses an on-demand stopper to raise accuracy on hard questions while preserving sub-50 ms latency.

**Abstract:**

Decision models answer typed questions about an input with one probability per option, computed in a single forward pass without generating text. Like the fast System 1 of dual-process theory, they answer at once, but their depth is fixed at training time, so they spend the same computation on easy and hard questions. Models that reason in generated text can think longer, but they pay for every extra step in decoded tokens. We present LEV, a decision model that thinks deeper by rerunning its layers in a loop instead of generating tokens. LEV builds on a language model pretrained as a loop, reads the options after every loop step and trains all steps jointly, so one checkpoint can answer at any depth. On three looped backbones, accuracy rises with depth on the same weights, mostly on hard questions, and a 2.6B LEV goes from 63.2% at depth one to 76.2% at depth four on JevBench. On-demand depth, set per question by a small stopper with a threshold fitted on unlabelled requests, saves 15% to 24% of the computation at a cost of under one accuracy point, level with or slightly above a fixed mix of depths. On a locked test set, the 1.4B and 3B models are 5.4 to 8.8 points more accurate than dense (non-looped) models and cascades of the same latency below 50 ms.

```bibtex
@article{song2026lev,
  title={{LEV: Thinking Fast and Deep with Looped Decision Models}},
  author={Dingjie Song and Zhiling Yan and Yuxuan Zhang and Lichao Sun},
  journal={arXiv preprint arXiv:2610.20951},
  year={2026},
  eprint={2610.20951},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.20951},
  url={https://arxiv.org/abs/2610.20951}
}
```

---

<a id="zhao2026harnessing"></a>
### Harnessing LLMs as Agents: What Does It Cost?

- **Citekey:** `zhao2026harnessing`
- **Authors (5):** Zelin Zhao, Xinyu Guo, Jingyuan Zhang, Yuxuan Zhang, Yongxin Chen
- **Published / Year:** 2026-10-01 (2026)
- **Venue:** arXiv preprint arXiv:2610.02488
- **arXiv Categories:** `cs.LG`
- **DOI:** [`10.48550/arxiv.2610.02488`](https://doi.org/10.48550/arxiv.2610.02488)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `agent harness theory`, `computational cost`, `red-blue pebbling`, `memory access bounds`, `optimal checkpointing`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhao2026harnessing.html) · [arXiv:2610.02488](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf) · [arXiv HTML](https://arxiv.org/html/2610.02488)

**TL;DR:** Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses.

**Abstract:**

Language-model agents increasingly rely on harnesses that manage bounded context, persistent memory, tools, verification, and repeated execution, yet existing notions of model capability do not quantify the computational resources these mechanisms consume. We introduce the Language Model Agent Machine (LAM), a resource-bounded abstraction that fixes the underlying semantic model while explicitly charging harness-level resources. We establish four classes of results. Communication: LAM execution is instancewise equivalent to red–blue pebbling under simultaneous call–transfer budgets, transferring classical I/O lower bounds to context–memory traffic. Access: memory interfaces induce asymptotic separations, including a $Θ(n)$ gap between random and non-speculative sequential access on pointer chasing. Recomputation: bit-reversal DAGs require $Θ(n^2/(C+S)+n)$ model calls with context capacity C and persistent-memory capacity S, quantifying when stored intermediate state avoids repeated semantic computation. Reliability: we derive tight stage-local sampling bounds, exact imperfect-verification costs, and a Young–Daly-type checkpoint law with a closed-form optimal verification interval. Controlled and held-out experiments on GPT-6 Astra test communication and reliability predictions, including checkpoint optima, policy selection under programmatic checking, and tradeoffs among call granularity, logical input traffic, and reliability on chained MATH tasks. Together, these results provide a resource theory for the computational cost of language-model agent harnesses.

```bibtex
@article{zhao2026harnessing,
  title={{Harnessing LLMs as Agents: What Does It Cost?}},
  author={Zelin Zhao and Xinyu Guo and Jingyuan Zhang and Yuxuan Zhang and Yongxin Chen},
  journal={arXiv preprint arXiv:2610.02488},
  year={2026},
  eprint={2610.02488},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  doi={10.48550/arxiv.2610.02488},
  url={https://arxiv.org/abs/2610.02488}
}
```

---

<a id="jin2026persona"></a>
### Persona Dosing: Calibrated Activation Steering for Graded Trait Control

- **Citekey:** `jin2026persona`
- **Authors (7):** Zehao Jin, Junran Wang, Ruixuan Deng, Jiahao Chen, Jingyuan Zhang, Yuxuan Zhang, Xinjie Shen
- **Published / Year:** 2026-09-28 (2026)
- **Venue:** arXiv preprint arXiv:2609.36388
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.36388`](https://doi.org/10.48550/arxiv.2609.36388)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `activation steering`, `persona control`, `calibrated trait dosing`, `behavioral scale`, `model steerability`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/jin2026persona.html) · [arXiv:2609.36388](https://arxiv.org/abs/2609.36388) · [PDF](https://arxiv.org/pdf/2609.36388.pdf) · [arXiv HTML](https://arxiv.org/html/2609.36388)

**TL;DR:** Studies graded persona dosing and introduces PersonaDose, a description-conditioned activation-steering controller calibrated against measured trait expression to hit targeted persona intensities while preserving coherence.

**Abstract:**

An activation-steering coefficient sets intervention strength, but requesting a particular degree of persona expression requires a behavioral scale. We study persona dosing: controlling a language model through a trait description and a requested mean intensity. PersonaDose specializes a shared, description-conditioned FLAS controller on persona responses, then calibrates its flow time against measured trait expression. Training responses are not paired with requested target intensities. Across Llama-3.1-8B, Qwen3-8B, and Gemma-3-4B, PersonaDose raises core-trait expression at the Persona Vectors coherence floor of 75 by 33.2, 18.3, and 17.8 points over contrastive activation addition. Calibration-selected settings retain an expression advantage on held-out questions, although the coherence floor does not hold for every trait there. Across seven trained traits, calibrated requests yield mean targeting errors of 4.7-6.2 points over 14-22 calibration-reachable targets out of 28 per model. These results separate the behavioral range learned by a controller from the accuracy of requests within that range.

```bibtex
@article{jin2026persona,
  title={{Persona Dosing: Calibrated Activation Steering for Graded Trait Control}},
  author={Zehao Jin and Junran Wang and Ruixuan Deng and Jiahao Chen and Jingyuan Zhang and Yuxuan Zhang and Xinjie Shen},
  journal={arXiv preprint arXiv:2609.36388},
  year={2026},
  eprint={2609.36388},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.36388},
  url={https://arxiv.org/abs/2609.36388}
}
```

---

<a id="du2026rsi"></a>
### RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement

- **Citekey:** `du2026rsi`
- **Authors (13):** Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, Jiajun Wang, Sijie Chen, Zehui Liu, Yuxin Zhang, Weicheng Gu, Julian Zhang, Zixing Lei, Siheng Chen
- **Published / Year:** 2026-09-28 (2026)
- **Venue:** arXiv preprint arXiv:2609.35561
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.35561`](https://doi.org/10.48550/arxiv.2609.35561)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md), [Scientific & Academic AI](./scientific-academic-ai.md)
- **Keywords:** `recursive self-improvement`, `autonomous post-training`, `Experiment OS`, `research DAG`, `anti-hacking`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/du2026rsi.html) · [arXiv:2609.35561](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [arXiv HTML](https://arxiv.org/html/2609.35561) · [Code Repository](https://github.com/DorothyDUUU/RSI-Master)

**TL;DR:** Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training.

**Abstract:**

Recursive self-improvement (RSI) seeks to enable AI systems to participate in improving their own capabilities. A concrete pathway is autonomous model development, where agents iteratively explore post-training strategies to improve a base model. This setting faces two challenges: agents may exploit open-ended experimental actions through hacking, and repeated experimentation may lead to strategy lock-in, where an early direction is refined rather than reconsidered. We introduce RSI-Master, which addresses the two challenges at two levels: regularize step-wise actions, avoiding hacking behaviors, and promote well-structured exploration of research directions, avoiding strategy lock-in. RSI-Master consists of an Experiment OS, which enables regularized experimental actions and maintains persistent, traceable experimental records, and Reviewer-Guided Research Orchestration, which organizes Workers and Reviewers in a dynamically growing research DAG. Workers explore diverse research directions and Reviewers compare evidence across related experiments for subsequent explorations. On PostTrainBench with Qwen3-4B-Base, it averages 54.49 versus 46.53 for the strongest agent baseline, with a 0.0% hacking rate. Scaling to 35B model, RSI-Master surpasses the human-developed Instruct model on LiveCodeBench-v6 (41.21 vs. 37.36) and SciCode, and reaches a nonzero score on HorizonMath, a benchmark of unsolved research problems on which most frontier models score near zero.

```bibtex
@article{du2026rsi,
  title={{RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement}},
  author={Yaxin Du and Xiyuan Yang and Zhifan Zhou and Yujie Ge and Cheng Wang and Jiajun Wang and Sijie Chen and Zehui Liu and Yuxin Zhang and Weicheng Gu and Julian Zhang and Zixing Lei and Siheng Chen},
  journal={arXiv preprint arXiv:2609.35561},
  year={2026},
  eprint={2609.35561},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.35561},
  url={https://arxiv.org/abs/2609.35561}
}
```

---

<a id="wu2026webworld"></a>
### WebWorld: The Browser as a World Model for Self-Improving Web Code

- **Citekey:** `wu2026webworld`
- **Authors (10):** Jiajun Wu, Jian Yang, Yaxin Du, Wei Zhang, Haowen Wang, Junhang Cheng, Yuxuan Zhang, Tuney Zheng, Xianglong Liu, Ming Zhou
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** EMNLP 2026
- **arXiv Categories:** `cs.CL`, `cs.SE`
- **DOI:** [`10.18653/2026.emnlp-main.612`](https://doi.org/10.18653/2026.emnlp-main.612)
- **Topics:** [GUI & Web Agents](./gui-web-agents.md), [Self-Evolving Agents](./self-evolving-agents.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `browser world model`, `web code generation`, `VLM self-improvement`, `interaction contracts`, `certified SFT`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wu2026webworld.html) · [arXiv:2608.30530](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [arXiv HTML](https://arxiv.org/html/2608.30530) · [Project Page](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld)

**TL;DR:** Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision.

**Abstract:**

VLM-driven self-improvement of web code has a structural flaw: the model that proposes the repair is the model that judges it, and visual plausibility under that judge is a poor proxy for whether the page actually works. What the loop is missing is a counterparty the VLM cannot fool, and the browser already is that counterparty: a deterministic, executable simulator of how an HTML artifact behaves under user actions, and in everything but name a world model for web code. We present WebWorld, the interface that lets a VLM prior interact with this browser-as-world-model autonomously and decides which interactions become supervision. Each round, the VLM emits a critique that the planner compiles into a typed interaction contract; the browser re-executes the candidate and issues an acceptance certificate only when both target progress and preservation of every previously verified capability hold; certified transitions accumulate as a quality ratchet that is the only thing the SFT export ever sees. Under matched training, WebWorld-27B improves Raw-27B by 5.3 points on HTMLBench-400 and 14.9 points on MiniAppBench-Val, and reaches the level of strong frontier systems such as Kimi-K2.6 and GPT-5.4 on interactive HTML generation. Equal-size ablations show that browser-backed admission carries the gain: without the certificate, the matched 9B lift nearly disappears.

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

---

<a id="wang2026function"></a>
### Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models

- **Citekey:** `wang2026function`
- **Authors (8):** Yubo Wang, Jiarong Liang, Yuxuan Zhang, Xuye Liu, Cong Wei, Yuyu Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-07-14 (2026)
- **Venue:** arXiv preprint arXiv:2607.12463
- **arXiv Categories:** `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2607.12463`](https://doi.org/10.48550/arxiv.2607.12463)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `coding agents`, `mid-training`, `fill-in-the-middle`, `program dependency graph`, `capability preservation`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026function.html) · [arXiv:2607.12463](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [arXiv HTML](https://arxiv.org/html/2607.12463) · [Code Repository](https://github.com/TIGER-AI-Lab/FIM-Midtraining)

**TL;DR:** Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion.

**Abstract:**

Coding agents must integrate external tool returns into ongoing reasoning - a capability that standard left-to-right pretraining on code exposes only in its forward direction. We observe that the action-observation-continuation loop of a coding agent is structurally isomorphic to a function call site, where a caller binds arguments, a callee returns a value computed elsewhere, and downstream code consumes that value. This conditioning structure exists at internet scale in ordinary code. We exploit it through function-aware fill-in-the-middle (FIM) mid-training: a self-supervised objective that masks functions selected via program dependency graph analysis and a complexity-inferability double criterion. We mid-train Qwen2.5-Coder-Instruct (7B/14B) and Qwen3-8B on a 2.6B-token decontaminated corpus drawn from 968 GitHub repositories, then apply existing agentic post-training pipelines. Mid-training improves SWE-Bench-Verified by +2.8/+3.0 at 7B/14B and by +3.2 on Qwen3-8B; SWE-Bench-Lite gains are +3.7/+4.0/+5.4 on the same models. The improvement holds across two post-training pipelines (R2E-Gym, SWE-Smith) and on a non-Qwen2.5 base (Qwen3-8B with SWE-Lego). Beyond in-domain gains, mid-training also mitigates the capability erosion that agentic post-training otherwise inflicts on non-agent coding (e.g., LiveCodeBench) and non-coding tool-use benchmarks (tau-bench, BFCL): although the mid-training corpus contains Python code only, the function-call inductive bias survives post-training and yields consistent gains.

```bibtex
@article{wang2026function,
  title={{Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models}},
  author={Yubo Wang and Jiarong Liang and Yuxuan Zhang and Xuye Liu and Cong Wei and Yuyu Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2607.12463},
  year={2026},
  eprint={2607.12463},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2607.12463},
  url={https://arxiv.org/abs/2607.12463}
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

<a id="wang2026lp"></a>
### LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning

- **Citekey:** `wang2026lp`
- **Authors (6):** Yueyang Wang, Baolong Bi, Shuo Lu, Jingyuan Zhang, Jiajun Shi, Yuxuan Zhang
- **Published / Year:** 2026-07-06 (2026)
- **Venue:** arXiv preprint arXiv:2607.04733
- **arXiv Categories:** `cs.CL`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2607.04733`](https://doi.org/10.48550/arxiv.2607.04733)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `supervised fine-tuning`, `entropy structure`, `local-preserving KL loss`, `pass@k`, `over-specialization`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026lp.html) · [arXiv:2607.04733](https://arxiv.org/abs/2607.04733) · [PDF](https://arxiv.org/pdf/2607.04733.pdf) · [arXiv HTML](https://arxiv.org/html/2607.04733)

**TL;DR:** Proposes LP-SFT, a local-preserving supervised fine-tuning objective applying a locally normalized KL loss over non-label top-K candidates to keep plausible base-endorsed alternatives alive while improving both pass@1 and pass@k.

**Abstract:**

Supervised fine-tuning (SFT) is widely used to adapt pretrained language models to downstream domains, but can over-specialize the model and degrade its pre-existing capabilities. Standard cross-entropy drives probability mass onto the observed target token and can make plausible alternatives that the pretrained model itself endorsed vanish. Using Shannon and Renyi entropies, we show that pretrained next-token distributions exhibit a regular multimodal structure, with entropy peaks corresponding to different numbers of plausible alternatives. Motivated by this observation, we propose LP-SFT, a Local-Preserving Supervised Fine-Tuning objective with two key design principles: it removes the supervised token from a local top-K candidate set to avoid conflict with cross-entropy, and applies a locally normalized KL loss to preserve relative preferences among the remaining non-label alternatives. Across mixed-domain and domain-specific fine-tuning experiments, LP-SFT consistently outperforms standard SFT and recent baselines in aggregate performance while keeping base-endorsed alternatives from vanishing, achieving a favorable balance between single-sample accuracy and finite-budget solution accessibility, as measured by pass@1 and pass@k, respectively, with only a modest increase in training cost.

```bibtex
@article{wang2026lp,
  title={{LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning}},
  author={Yueyang Wang and Baolong Bi and Shuo Lu and Jingyuan Zhang and Jiajun Shi and Yuxuan Zhang},
  journal={arXiv preprint arXiv:2607.04733},
  year={2026},
  eprint={2607.04733},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2607.04733},
  url={https://arxiv.org/abs/2607.04733}
}
```

---

<a id="luo2026learning"></a>
### Learning from the Self-future: On-policy Self-distillation for dLLMs

- **Citekey:** `luo2026learning`
- **Authors (7):** Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu
- **Published / Year:** 2026-06-16 (2026)
- **Venue:** NeurIPS 2026
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.48550/arxiv.2606.18195`](https://doi.org/10.48550/arxiv.2606.18195)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `diffusion LLMs`, `on-policy self-distillation`, `suffix conditioning`, `step-level supervision`, `reasoning post-training`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/luo2026learning.html) · [arXiv:2606.18195](https://arxiv.org/abs/2606.18195) · [PDF](https://arxiv.org/pdf/2606.18195.pdf) · [arXiv HTML](https://arxiv.org/html/2606.18195) · [Code Repository](https://github.com/xingzhejun/d-opsd-code)

**TL;DR:** Introduces d-OPSD, an on-policy self-distillation framework for diffusion LLMs using self-generated answer suffix conditioning and step-level denoising supervision that outperforms RLVR and SFT with roughly 10% of the optimization steps.

**Abstract:**

On-policy self-distillation (OPSD) has proven effective for post-training large language models (LLMs), yet its application to diffusion LLMs (dLLMs) remains unexplored. Existing OPSD methods are inherently autoregressive-centric. They inject privileged information via left-to-right prefix conditioning with token-level divergence supervision, a design that fundamentally conflicts with the arbitraryorder generation of dLLMs. We introduce d-OPSD, the first OPSD framework tailored for dLLMs. Our approach makes two core contributions. First, we reframe self-teacher construction by using self-generated answers as suffix conditioning, enabling the student model to learn from "self future-experience" rather than privileged prefixes. Second, we shift supervision from token-level to step-level, aligning training with the iterative denoising process of dLLMs. Experiments across four reasoning benchmarks show that d-OPSD consistently outperforms RLVR and SFT baselines with superior sample efficiency, requiring only around 10% of the optimization steps by RLVR and opening a promising pathway for dLLM posttraining. The code is available at https://github.com/xingzhejun/d-OPSD.

```bibtex
@article{luo2026learning,
  title={{Learning from the Self-future: On-policy Self-distillation for dLLMs}},
  author={Yifu Luo and Zeyu Chen and Haoyu Wang and Xinhao Hu and Yuxuan Zhang and Zhizhou Sha and Shiwei Liu},
  journal={arXiv preprint arXiv:2606.18195},
  year={2026},
  eprint={2606.18195},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2606.18195},
  url={https://arxiv.org/abs/2606.18195}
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

<a id="wang2026mira"></a>
### MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection

- **Citekey:** `wang2026mira`
- **Authors (12):** Haowen Wang, Yaxin Du, Jian Yang, Jiajun Wu, Shukai Liu, Yuxuan Zhang, Pingjie Wang, Siheng Chen, Tuney Zheng, Ming Zhou, Xianglong Liu, Bryan Dai
- **Published / Year:** 2026-05-28 (2026)
- **Venue:** arXiv preprint arXiv:2605.30288
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2605.30288`](https://doi.org/10.48550/arxiv.2605.30288)
- **Topics:** [Retrieval, Memory & Data](./retrieval-memory-data.md), [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `data selection`, `mid-training`, `rubric discovery`, `student scorers`, `code corpus filtering`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2026mira.html) · [arXiv:2605.30288](https://arxiv.org/abs/2605.30288) · [PDF](https://arxiv.org/pdf/2605.30288.pdf) · [arXiv HTML](https://arxiv.org/html/2605.30288) · [Project Page](https://huggingface.co/collections/Multilingual-Multimodal-NLP/mira)

**TL;DR:** Proposes MIRA, a source-aware mid-training data-selection framework that discovers per-source rubrics and distills them into scalable student scorers, matching full-corpus code benchmark performance with half the training tokens.

**Abstract:**

Mid-training has become an important stage in modern LLM development, using large-scale curated mixtures to strengthen capabilities before final post-training. Its data selection problem is distinct: the data are optimized under a pretraining-style objective at near-pretraining scale, but are curated toward downstream capabilities and drawn from heterogeneous sources with different formats and training roles. As a result, effective selection requires both scalability and source-adaptive semantic criteria. Existing model-based methods scale well, but provide only implicit quality signals. Semantic selection methods offer stronger judgments, but usually assume fixed rubrics or standardized data formats. To address this mismatch, we propose MIRA, a source-aware filtering framework based on self-anchored rubric discovery. The key idea is to make rubric construction part of data selection: MIRA first discovers what should be evaluated for each source group, then distills those judgments into scalable student scorers for full-corpus filtering. On code-oriented mid-training with 21 sources and 5 source groups, MIRA outperforms selection baselines across nine code benchmarks and matches the full-corpus run while using only half the tokens.

```bibtex
@article{wang2026mira,
  title={{MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection}},
  author={Haowen Wang and Yaxin Du and Jian Yang and Jiajun Wu and Shukai Liu and Yuxuan Zhang and Pingjie Wang and Siheng Chen and Tuney Zheng and Ming Zhou and Xianglong Liu and Bryan Dai},
  journal={arXiv preprint arXiv:2605.30288},
  year={2026},
  eprint={2605.30288},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2605.30288},
  url={https://arxiv.org/abs/2605.30288}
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

<a id="shen2025intentionreasoner"></a>
### IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement

- **Citekey:** `shen2025intentionreasoner`
- **Authors (8):** Yuanzhe Shen, Zisu Huang, Zhengkang Guo, Yide Liu, Guanxu Chen, Ruicheng Yin, Xiaoqing Zheng, Xuanjing Huang
- **Published / Year:** 2025-08-27 (2025)
- **Venue:** arXiv preprint arXiv:2508.20151
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2508.20151`](https://doi.org/10.48550/arxiv.2508.20151)
- **Topics:** [Post-Training & Reasoning](./post-training-reasoning.md)
- **Keywords:** `LLM safeguards`, `intent reasoning`, `selective query refinement`, `over-refusal mitigation`, `multi-reward RL`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/shen2025intentionreasoner.html) · [arXiv:2508.20151](https://arxiv.org/abs/2508.20151) · [PDF](https://arxiv.org/pdf/2508.20151.pdf) · [arXiv HTML](https://arxiv.org/html/2508.20151)

**TL;DR:** Introduces IntentionReasoner, a dedicated LLM safeguard model trained via SFT and multi-reward RL on 163K annotated queries for intent reasoning, safety classification, and selective query rewriting to boost safety while reducing over-refusal.

**Abstract:**

The rapid advancement of large language models (LLMs) has driven their adoption across diverse domains, yet their ability to generate harmful content poses significant safety challenges. While extensive research has focused on mitigating harmful outputs, such efforts often come at the cost of excessively rejecting harmless prompts. Striking a balance among safety, over-refusal, and utility remains a critical challenge. In this work, we introduce IntentionReasoner, a novel safeguard mechanism that leverages a dedicated guard model to perform intent reasoning, multi-level safety classification, and query rewriting to neutralize potentially harmful intent in edge-case queries. Specifically, we first construct a comprehensive dataset comprising approximately 163,000 queries, each annotated with intent reasoning, safety labels, and rewritten versions. Supervised fine-tuning is then applied to equip the guard model with foundational capabilities in format adherence, intent analysis, and safe rewriting. Finally, we apply a tailored multi-reward optimization strategy that integrates rule-based heuristics and reward model signals within a reinforcement learning framework to further enhance performance. Extensive experiments show that IntentionReasoner excels in multiple safeguard benchmarks, generation quality evaluations, and jailbreak attack scenarios, significantly enhancing safety while effectively reducing over-refusal rates and improving the quality of responses.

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

---

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (14 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (19 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
