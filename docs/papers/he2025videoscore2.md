# VideoScore2: Think before You Score in Generative Video Evaluation

- **BibTeX Citekey:** `he2025videoscore2`
- **Authors:** Xuan He, Dongfu Jiang, Ping Nie, Minghao Liu, Zhengxuan Jiang, Mingyi Su, Wentao Ma, Junru Lin, Chun Ye, Yi Lu, Keming Wu, Benjamin Schneider, Quy Duc Do, Zhuofeng Li, Yiming Jia, Yuxuan Zhang, Guo Cheng, Haozhe Wang, Wangchunshu Zhou, Qunshu Lin, Yuanxing Zhang, Ge Zhang, Wenhao Huang, Wenhu Chen
- **Date:** 2025-09-26
- **Venue:** TMLR 2026
- **arXiv:** https://arxiv.org/abs/2509.22799
- **DOI:** https://doi.org/10.48550/arxiv.2509.22799
- **PDF:** https://arxiv.org/pdf/2509.22799.pdf
- **OpenAlex:** https://openalex.org/W4415331461
- **Project Page:** https://tiger-ai-lab.github.io/VideoScore2/
- **Source Code:** https://github.com/TIGER-AI-Lab/VideoScore2
- **Canonical HTML:** https://yuxuan.world/citation/papers/he2025videoscore2.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/he2025videoscore2.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/he2025videoscore2.json
- **Topics:** Multimodal Video, Image Synthesis & Visual Evaluation, Post-Training, Reward Modeling & Reasoning

## Abstract

Recent advances in text-to-video generation have produced increasingly realistic and diverse content, yet evaluating such videos remains a fundamental challenge due to their multi-faceted nature encompassing visual quality, semantic alignment, and physical consistency. Existing evaluators and reward models are limited to single opaque scores, lack interpretability, or provide only coarse analysis, making them insufficient for capturing the comprehensive nature of video quality assessment. We present VideoScore2, a multi-dimensional, interpretable, and human-aligned framework that explicitly evaluates visual quality, text-to-video alignment, and physical/common-sense consistency while producing detailed chain-of-thought rationales. Our model is trained on a large-scale dataset VideoFeedback2 containing 27,168 human-annotated videos with both scores and reasoning traces across three dimensions, using a two-stage pipeline of supervised fine-tuning followed by reinforcement learning with Group Relative Policy Optimization (GRPO) to enhance analytical robustness. Extensive experiments demonstrate that VideoScore2 achieves superior performance with 44.35 (+5.94) accuracy on our in-domain benchmark VideoScore-Bench-v2 and 50.37 (+4.32) average performance across four out-of-domain benchmarks (VideoGenReward-Bench, VideoPhy2, etc), while providing interpretable assessments that bridge the gap between evaluation and controllable generation through effective reward modeling for Best-of-N sampling. Project Page: https://tiger-ai-lab.github.io/VideoScore2/

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{he2025videoscore2,
  title={Videoscore2: Think before you score in generative video evaluation},
  author={He, Xuan and Jiang, Dongfu and Nie, Ping and Liu, Minghao and Jiang, Zhengxuan and Su, Mingyi and Ma, Wentao and Lin, Junru and Ye, Chun and Lu, Yi and others},
  journal={arXiv preprint arXiv:2509.22799},
  year={2025}
}
```

## Enriched BibTeX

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
