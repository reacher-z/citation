# MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning

- **BibTeX Citekey:** `fan2026medclaw`
- **Authors:** Yingying Fan, Penghui Du, Leyan Zhu, Runze He, Zimeng Wu, Yuxuan Zhang, Liang Chen, Jiahao Xie, Jiangtang Wang, Shuai Shao, Anchao Yang, Yutong Bai, Yan Wang
- **Date:** 2026-08-14
- **Venue:** arXiv preprint arXiv:2608.14015
- **arXiv:** https://arxiv.org/abs/2608.14015
- **DOI:** https://doi.org/10.48550/arxiv.2608.14015
- **PDF:** https://arxiv.org/pdf/2608.14015.pdf
- **OpenAlex:** https://openalex.org/W7203603198
- **Project Page:** https://fyycs.github.io/medclaw/
- **Canonical HTML:** https://yuxuan.world/citation/papers/fan2026medclaw.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/fan2026medclaw.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/fan2026medclaw.json
- **Topics:** Medical Imaging, Surgical Video, 3D Graphics & Visual Representation, Self-Evolving Agents & Agent Harnesses, Multimodal Video, Image Synthesis & Visual Evaluation

## Abstract

Understanding tens-of-minutes surgical videos requires long-horizon temporal reasoning, answering what happens before, after, or across stages of a procedure by grounding the question in visual evidence spread across time. Existing approaches handle this poorly: a one-shot vision-language model (VLM) compresses the whole procedure to fit its context window and loses the detail a "before" or "after" question depends on, while video agents that train the model where to look are data-hungry and transfer poorly to out-of-domain surgery. We build an agent harness that separates reasoning from perception and improves by evolving context rather than optimizing weights. A text-only orchestrator plans which evidence to gather and issues an auditable sequence of tool calls, while frozen vision-language sub-agents execute each call over the pixels, viewing, cropping, inspecting frames, and retrieving external knowledge. We further propose a gradient-free, reward-gated Heuristic Skill Distillation loop that mines the agent's own low-scoring traces and keeps a candidate skill only when it raises a validation reward, yielding reusable retrieval skills, notably directed re-look. Growing an external skill library rather than tuning weights, the loop adapts from only about 100 labeled examples, far fewer than supervised or reinforcement fine-tuning requires. To evaluate this agent, we introduce MedClawBench, a de-leaked, doctor-grounded benchmark of 1,123 questions over self-built long neurosurgery recordings and a held-out public lecture-video test split. Across both datasets and all four evaluation dimensions, our agent consistently outperforms one-shot VLMs and general video-agent frameworks, with the largest gains on the long, out-of-domain neurosurgery videos. Project page: https://fyycs.github.io/medclaw/.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@article{fan2026medclaw,
  title={MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning},
  author={Fan, Yingying and Du, Penghui and Zhu, Leyan and He, Runze and Wu, Zimeng and Zhang, Yuxuan and Chen, Liang and Xie, Jiahao and Wang, Jiangtang and Shao, Shuai and others},
  journal={arXiv preprint arXiv:2608.14015},
  year={2026}
}
```

## Enriched BibTeX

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
