[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/vision-medical-3d.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Medical Imaging, Surgical Video, 3D Graphics & Visual Representation

> Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.

**Topic Slug:** `vision-medical-3d` · **Papers:** 6 · **Year Span:** 2021–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Beyond general web and language domains, visual representation learning and domain-grounded reasoning enable high-impact applications in clinical imaging, surgical video analysis, 3D neural graphics, and discrete visual tokenization. This theme brings together foundational visual representation theory and specialized medical and 3D computer vision systems.

Papers span heuristic agent harnesses for tens-of-minutes surgical video temporal reasoning, dilated residual and multi-scale attention networks for multimodal medical image fusion, retrieval over 3D neural graphics representations, distributional matching frameworks solving codebook collapse in vector quantization, and large-scale attribute-grounded visual recommendation datasets.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning](#fan2026medclaw)** (`fan2026medclaw`) | 2026-08-14 | arXiv preprint arXiv:2608.14015 | [arXiv](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [Project](https://fyycs.github.io/medclaw/) · [Page](https://yuxuan.world/citation/papers/fan2026medclaw.html) | Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions. |
| 2 | **[PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI](#he2025plaicraft)** (`he2025plaicraft`) | 2025-05-19 | arXiv preprint arXiv:2505.12707 | [arXiv](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [Project](https://plaicraft.ai/) · [Page](https://yuxuan.world/citation/papers/he2025plaicraft.html) | Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite. |
| 3 | **[Retri3D: 3D Neural Graphics Representation Retrieval](#guan2025retri3d)** (`guan2025retri3d`) | 2025-05-01 | ICLR 2025 (Spotlight) | [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) · [PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf) · [Code](https://github.com/GavinGuan95/Retri3DCode) · [Page](https://yuxuan.world/citation/papers/guan2025retri3d.html) | Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis and a Smart Camera Movement Module to extract clean multi-view embeddings. |
| 4 | **[Edge-enhanced dilated residual attention network for multimodal medical image fusion](#zhou2024edge)** (`zhou2024edge`) | 2024-12-03 | IEEE BIBM 2024 | [arXiv](https://arxiv.org/abs/2411.11799) · [PDF](https://arxiv.org/pdf/2411.11799.pdf) · [Code](https://github.com/simonZhou86/en_dran) · [Page](https://yuxuan.world/citation/papers/zhou2024edge.html) | Proposes an edge-enhanced Dilated Residual Attention Network with a gradient operator and parameter-free softmax weighted nuclear-norm fusion strategy for fast multimodal medical image fusion evaluated on brain tumor classification. |
| 5 | **[An Attention-based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion](#zhou2022attention)** (`zhou2022attention`) | 2022-12-09 | arXiv preprint arXiv:2212.04661 | [arXiv](https://arxiv.org/abs/2212.04661) · [PDF](https://arxiv.org/pdf/2212.04661.pdf) · [Code](https://github.com/simonZhou86/dilran) · [Page](https://yuxuan.world/citation/papers/zhou2022attention.html) | Introduces a Dilated Residual Attention Network for multi-scale deep semantic feature extraction paired with a softmax and matrix nuclear-norm weighted fusion strategy for multimodal medical image fusion. |
| 6 | **[Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba](#chen2021celebhair)** (`chen2021celebhair`) | 2021-08-07 | KSEM 2021 (Springer LNCS) | [arXiv](https://arxiv.org/abs/2104.06885) · [PDF](https://arxiv.org/pdf/2104.06885.pdf) · [Code](https://github.com/reacher-z/CelebHair) · [Page](https://yuxuan.world/citation/papers/chen2021celebhair.html) | Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation dataset enriched with facial landmark features and deep CNN face-shape and hairstyle classifications. |

## Annotated Bibliography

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
  title={MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning},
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
  title={PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI},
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

<a id="guan2025retri3d"></a>
### Retri3D: 3D Neural Graphics Representation Retrieval

- **Citekey:** `guan2025retri3d`
- **Authors (10):** Yushi Guan, Daniel Kwan, Jean Dandurand, Xi Yan, Ruofan Liang, Yuxuan Zhang, Nilesh Jain, Nilesh Ahuja, Selvakumar Panneer, Nandita Vijaykumar
- **Published / Year:** 2025-05-01 (2025)
- **Venue:** ICLR 2025 (Spotlight)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `3D retrieval`, `neural graphics representations`, `NeRF`, `3D Gaussian Splatting`, `view selection`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/guan2025retri3d.html) · [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) · [PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf) · [Code Repository](https://github.com/GavinGuan95/Retri3DCode)

**TL;DR:** Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis and a Smart Camera Movement Module to extract clean multi-view embeddings.

**Abstract:**

Learnable 3D Neural Graphics Representations (3DNGR) have emerged as promising 3D representations for reconstructing 3D scenes from 2D images. Numerous works, including Neural Radiance Fields (NeRF), 3D Gaussian Splatting (3DGS), and their variants, have significantly enhanced the quality of these representations. The ease of construction from 2D images, suitability for online viewing/sharing, and applications in game/art design downstream tasks make it a vital 3D representation, with potential creation of large numbers of such 3D models. This necessitates large data stores, local or online, to save 3D visual data in these formats. However, no existing framework enables accurate retrieval of stored 3DNGRs. In this work, we propose, Retri3D, a framework that enables accurate and efficient retrieval of 3D scenes represented as NGRs from large data stores using text queries. We introduce a novel Neural Field Artifact Analysis technique, combined with a Smart Camera Movement Module, to select clean views and navigate pre-trained 3DNGRs. These techniques enable accurate retrieval by selecting the best viewing directions in the 3D scene for high-quality visual feature embeddings. We demonstrate that Retri3D is compatible with any NGR representation. On the LERF and ScanNet++ datasets, we show significant improvement in retrieval accuracy compared to existing techniques, while being orders of magnitude faster and storage efficient.

```bibtex
@inproceedings{guan2025retri3d,
  title={Retri3D: 3D Neural Graphics Representation Retrieval},
  author={Yushi Guan and Daniel Kwan and Jean Dandurand and Xi Yan and Ruofan Liang and Yuxuan Zhang and Nilesh Jain and Nilesh Ahuja and Selvakumar Panneer and Nandita Vijaykumar},
  booktitle={International Conference on Learning Representations},
  volume={2025},
  pages={31771--31813},
  year={2025},
  url={https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html}
}
```

---

<a id="zhou2024edge"></a>
### Edge-enhanced dilated residual attention network for multimodal medical image fusion

- **Citekey:** `zhou2024edge`
- **Authors (5):** Meng Zhou, Yuxuan Zhang, Xiaolan Xu, Jiayi Wang, Farzad Khalvati
- **Published / Year:** 2024-12-03 (2024)
- **Venue:** IEEE BIBM 2024
- **DOI:** [`10.1109/bibm62325.2024.10821967`](https://doi.org/10.1109/bibm62325.2024.10821967)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md)
- **Keywords:** `medical image fusion`, `dilated residual attention`, `edge enhancement`, `weighted nuclear norm`, `brain tumor classification`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhou2024edge.html) · [arXiv:2411.11799](https://arxiv.org/abs/2411.11799) · [PDF](https://arxiv.org/pdf/2411.11799.pdf) · [arXiv HTML](https://arxiv.org/html/2411.11799) · [Code Repository](https://github.com/simonZhou86/en_dran)

**TL;DR:** Proposes an edge-enhanced Dilated Residual Attention Network with a gradient operator and parameter-free softmax weighted nuclear-norm fusion strategy for fast multimodal medical image fusion evaluated on brain tumor classification.

**Abstract:**

Multimodal medical image fusion is a crucial task that combines complementary information from different imaging modalities into a unified representation, thereby enhancing diagnostic accuracy and treatment planning. While deep learning methods, particularly Convolutional Neural Networks (CNNs) and Transformers, have significantly advanced fusion performance, some of the existing CNN-based methods fall short in capturing fine-grained multiscale and edge features, leading to suboptimal feature integration. Transformer-based models, on the other hand, are computationally intensive in both the training and fusion stages, making them impractical for real-time clinical use. Moreover, the clinical application of fused images remains unexplored. In this paper, we propose a novel CNN-based architecture that addresses these limitations by introducing a Dilated Residual Attention Network Module for effective multiscale feature extraction, coupled with a gradient operator to enhance edge detail learning. To ensure fast and efficient fusion, we present a parameter-free fusion strategy based on the weighted nuclear norm of softmax, which requires no additional computations during training or inference. Extensive experiments, including a downstream brain tumor classification task, demonstrate that our approach outperforms various baseline methods in terms of visual quality, texture preservation, and fusion speed, making it a possible practical solution for real-world clinical applications. The code will be released at https://github.com/simonZhou86/en_dran.

```bibtex
@inproceedings{zhou2024edge,
  title={Edge-enhanced dilated residual attention network for multimodal medical image fusion},
  author={Meng Zhou and Yuxuan Zhang and Xiaolan Xu and Jiayi Wang and Farzad Khalvati},
  booktitle={2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)},
  pages={4108--4111},
  year={2024},
  organization={IEEE},
  eprint={2411.11799},
  archivePrefix={arXiv},
  doi={10.1109/bibm62325.2024.10821967},
  url={https://ieeexplore.ieee.org/document/10821967/},
  publisher={IEEE}
}
```

---

<a id="zhou2022attention"></a>
### An Attention-based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion

- **Citekey:** `zhou2022attention`
- **Authors (3):** Meng Zhou, Xiaolan Xu, Yuxuan Zhang
- **Published / Year:** 2022-12-09 (2022)
- **Venue:** arXiv preprint arXiv:2212.04661
- **arXiv Categories:** `cs.CV`
- **DOI:** [`10.48550/arxiv.2212.04661`](https://doi.org/10.48550/arxiv.2212.04661)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md)
- **Keywords:** `medical image fusion`, `multi-scale feature learning`, `dilated residual attention`, `softmax nuclear norm`, `clinical imaging`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhou2022attention.html) · [arXiv:2212.04661](https://arxiv.org/abs/2212.04661) · [PDF](https://arxiv.org/pdf/2212.04661.pdf) · [arXiv HTML](https://arxiv.org/html/2212.04661) · [Code Repository](https://github.com/simonZhou86/dilran)

**TL;DR:** Introduces a Dilated Residual Attention Network for multi-scale deep semantic feature extraction paired with a softmax and matrix nuclear-norm weighted fusion strategy for multimodal medical image fusion.

**Abstract:**

Medical images play an important role in clinical applications. Multimodal medical images could provide rich information about patients for physicians to diagnose. The image fusion technique is able to synthesize complementary information from multimodal images into a single image. This technique will prevent radiologists switch back and forth between different images and save lots of time in the diagnostic process. In this paper, we introduce a novel Dilated Residual Attention Network for the medical image fusion task. Our network is capable to extract multi-scale deep semantic features. Furthermore, we propose a novel fixed fusion strategy termed Softmax-based weighted strategy based on the Softmax weights and matrix nuclear norm. Extensive experiments show our proposed network and fusion strategy exceed the state-of-the-art performance compared with reference image fusion methods on four commonly used fusion metrics.

```bibtex
@article{zhou2022attention,
  title={An Attention-based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion},
  author={Meng Zhou and Xiaolan Xu and Yuxuan Zhang},
  journal={arXiv preprint arXiv:2212.04661},
  year={2022},
  eprint={2212.04661},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  doi={10.48550/arxiv.2212.04661},
  url={https://arxiv.org/abs/2212.04661}
}
```

---

<a id="chen2021celebhair"></a>
### Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba

- **Citekey:** `chen2021celebhair`
- **Authors (5):** Yutao Chen, Yuxuan Zhang, Zhongrui Huang, Zhenyao Luo, Jinpeng Chen
- **Published / Year:** 2021-08-07 (2021)
- **Venue:** KSEM 2021 (Springer LNCS)
- **DOI:** [`10.1007/978-3-030-82153-1_27`](https://doi.org/10.1007/978-3-030-82153-1_27)
- **Topics:** [Medical, 3D & Vision](./vision-medical-3d.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `CelebHair`, `hairstyle recommendation`, `CelebA`, `facial landmarks`, `vision dataset`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/chen2021celebhair.html) · [arXiv:2104.06885](https://arxiv.org/abs/2104.06885) · [PDF](https://arxiv.org/pdf/2104.06885.pdf) · [arXiv HTML](https://arxiv.org/html/2104.06885) · [Code Repository](https://github.com/reacher-z/CelebHair)

**TL;DR:** Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation dataset enriched with facial landmark features and deep CNN face-shape and hairstyle classifications.

**Abstract:**

In this paper, we present a new large-scale dataset for hairstyle recommendation, CelebHair, based on the celebrity facial attributes dataset, CelebA. Our dataset inherited the majority of facial images along with some beauty-related facial attributes from CelebA. Additionally, we employed facial landmark detection techniques to extract extra features such as nose length and pupillary distance, and deep convolutional neural networks for face shape and hairstyle classification. Empirical comparison has demonstrated the superiority of our dataset to other existing hairstyle-related datasets regarding variety, veracity, and volume. Analysis and experiments have been conducted on the dataset in order to evaluate its robustness and usability.

```bibtex
@inproceedings{chen2021celebhair,
  title={Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba},
  author={Yutao Chen and Yuxuan Zhang and Zhongrui Huang and Zhenyao Luo and Jinpeng Chen},
  booktitle={Knowledge Science, Engineering and Management},
  pages={323--336},
  year={2021},
  organization={Springer},
  eprint={2104.06885},
  archivePrefix={arXiv},
  doi={10.1007/978-3-030-82153-1_27},
  url={https://link.springer.com/chapter/10.1007/978-3-030-82153-1_27},
  publisher={Springer International Publishing},
  series={Lecture Notes in Computer Science}
}
```

---

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (14 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (19 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
