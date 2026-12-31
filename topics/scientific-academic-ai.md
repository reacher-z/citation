[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/scientific-academic-ai.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Scientific AI, Peer Review & Academic Workflows

> Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.

**Topic Slug:** `scientific-academic-ai` · **Papers:** 6 · **Year Span:** 2025–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Scientific discovery and scholarly communication demand rigorous factual grounding, transparent provenance, and verifiable citations. Research in this theme builds tools, models, and benchmarks specifically designed for academic researchers and scientific workflows.

Key contributions include controllable, auditable human-in-the-loop workspaces that unify coding agents across research tasks; efficient fact-checking benchmarks and verifiers for human and AI-written peer reviews; language models trained to draft scholarly text with accurate literature citations; multidimensional evaluation of deep research agents from short answers to long-form reports; and systems promoting epistemic equity across multilingual encyclopedic knowledge.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](#song2026premisecheck)** (`song2026premisecheck`) | 2026-10-15 | arXiv preprint arXiv:2610.21046 | [arXiv](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [Code](https://github.com/OpenLAIR/PremiseCheck) · [Project](https://openlair.github.io/premisecheck/) · [Page](https://yuxuan.world/citation/papers/song2026premisecheck.html) | Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency. |
| 2 | **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](#du2026rsi)** (`du2026rsi`) | 2026-09-28 | arXiv preprint arXiv:2609.35561 | [arXiv](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [Code](https://github.com/DorothyDUUU/RSI-Master) · [Page](https://yuxuan.world/citation/papers/du2026rsi.html) | Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training. |
| 3 | **[Dr. Claw: An AI Scientist Workspace for Vibe Research](#song2026dr)** (`song2026dr`) | 2026-08-31 | EMNLP 2026 (System Demonstrations) | [arXiv](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [Code](https://github.com/OpenLAIR/dr-claw) · [Project](https://openlair.github.io/dr-claw/) · [Page](https://yuxuan.world/citation/papers/song2026dr.html) | Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research. |
| 4 | **[Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports](#yao2025dr)** (`yao2025dr`) | 2025-10-02 | arXiv preprint arXiv:2510.02190 | [arXiv](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [Code](https://github.com/EVIGBYEN/DrBench) · [Page](https://yuxuan.world/citation/papers/yao2025dr.html) | Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness. |
| 5 | **[WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions](#wang2025wikigap)** (`wang2025wikigap`) | 2025-05-30 | arXiv preprint arXiv:2505.24195 | [arXiv](https://arxiv.org/abs/2505.24195) · [PDF](https://arxiv.org/pdf/2505.24195.pdf) · [Code](https://github.com/reacher-z/WikiGap) · [Page](https://yuxuan.world/citation/papers/wang2025wikigap.html) | Presents WikiGap, a user-centered interface surfacing complementary facts from French, Russian, and Chinese Wikipedia inside English Wikipedia, improving fact-finding accuracy, speed, and usability in a mixed-methods study. |
| 6 | **[ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations](#wang2025scholarcopilot)** (`wang2025scholarcopilot`) | 2025-04-01 | COLM 2025 | [arXiv](https://arxiv.org/abs/2504.00824) · [PDF](https://arxiv.org/pdf/2504.00824.pdf) · [Code](https://github.com/TIGER-AI-Lab/ScholarCopilot) · [Project](https://tiger-ai-lab.github.io/ScholarCopilot/) · [Page](https://yuxuan.world/citation/papers/wang2025scholarcopilot.html) | Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on 500K arXiv papers that dynamically triggers reference lookup via a [RET] token and jointly optimizes coherent generation with accurate citations. |

## Annotated Bibliography

<a id="song2026premisecheck"></a>
### PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews

- **Citekey:** `song2026premisecheck`
- **Authors (5):** Dingjie Song, Zhiling Yan, Ziqian Zhang, Yuxuan Zhang, Lichao Sun
- **Published / Year:** 2026-10-15 (2026)
- **Venue:** arXiv preprint arXiv:2610.21046
- **arXiv Categories:** `cs.CL`, `cs.AI`, `cs.LG`
- **DOI:** [`10.48550/arxiv.2610.21046`](https://doi.org/10.48550/arxiv.2610.21046)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Agent Benchmarks](./agent-benchmarks.md)
- **Keywords:** `peer review`, `fact-checking`, `ReviewFact benchmark`, `premise decomposition`, `decision models`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/song2026premisecheck.html) · [arXiv:2610.21046](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [arXiv HTML](https://arxiv.org/html/2610.21046) · [Code Repository](https://github.com/OpenLAIR/PremiseCheck) · [Project Page](https://openlair.github.io/premisecheck/)

**TL;DR:** Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency.

**Abstract:**

Peer review is under strain from the growth of submissions, and review comments written by humans or AI can misstate what a paper says. We introduce ReviewFact, a benchmark that labels such factual errors in review comments under one definition across NLP, machine learning, and the natural sciences, and that measures cost and latency alongside accuracy. A frontier LLM checks comments well but must read the whole paper for each check, while cheap decision models, which score whether a statement holds in a text, fall far short on whole comments that mix several implicit assertions. PremiseCheck is a framework that combines the two. An LLM rewrites each comment as explicit premises without reading the paper, and a decision model checks each premise against the paper. When each comment is checked on its own, PremiseCheck reaches accuracy comparable to GPT-5.5 across all three fields at about half its cost, and on NLP reviews at a quarter of its cost and less than half its latency.

```bibtex
@article{song2026premisecheck,
  title={{PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews}},
  author={Dingjie Song and Zhiling Yan and Ziqian Zhang and Yuxuan Zhang and Lichao Sun},
  journal={arXiv preprint arXiv:2610.21046},
  year={2026},
  eprint={2610.21046},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.48550/arxiv.2610.21046},
  url={https://arxiv.org/abs/2610.21046}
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

<a id="song2026dr"></a>
### Dr. Claw: An AI Scientist Workspace for Vibe Research

- **Citekey:** `song2026dr`
- **Authors (13):** Dingjie Song, Hanrong Zhang, Dawei Liu, Yixin Liu, Zongxia Li, Zhengqing Yuan, Siqi Zhang, Henry Peng Zou, Zhiling Yan, Yuxuan Zhang, Yanfang Ye, Philip S. Yu, Lichao Sun
- **Published / Year:** 2026-08-31 (2026)
- **Venue:** EMNLP 2026 (System Demonstrations)
- **arXiv Categories:** `cs.AI`, `cs.CL`, `cs.CV`, `cs.LG`
- **DOI:** [`10.18653/2026.emnlp-demos.82`](https://doi.org/10.18653/2026.emnlp-demos.82)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `AI scientist workspace`, `human-in-the-loop research`, `auditable workflows`, `skill library`, `coding-agent orchestration`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/song2026dr.html) · [arXiv:2609.00365](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [arXiv HTML](https://arxiv.org/html/2609.00365) · [Code Repository](https://github.com/OpenLAIR/dr-claw) · [Project Page](https://openlair.github.io/dr-claw/)

**TL;DR:** Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research.

**Abstract:**

Command-line coding agents (e.g., Claude Code, Gemini CLI) can already read and write files and sustain long sessions, yet end-to-end research still fragments across chat tools, IDEs, terminals, and writing environments, and the decisions that make it auditable are rarely preserved. We present Dr. Claw, an open-source workspace that wraps existing coding-agent executors in a controllable and auditable human-in-the-loop workflow rather than introducing another autonomous agent. Persistent state objects, a reusable skill library, and multi-executor coordination link human decisions to AI execution, turning planning, execution, and writing into one traceable, recoverable loop. We demonstrate Dr. Claw through an interactive three-view scenario and a failure-recovery walkthrough, and evaluate it against a bare command-line agent sharing the same backend executor, so the comparison contrasts the whole orchestration layer (task graph, state objects, and skill library) with the agent it wraps. Holding the executor fixed, Dr. Claw scores higher on research completeness while persisting an auditable, recoverable process trail. Demo access: repository https://github.com/OpenLAIR/dr-claw, released under AGPL-3.0 with GPL-3.0 upstream components.

```bibtex
@inproceedings{song2026dr,
  title={{Dr. Claw: An AI Scientist Workspace for Vibe Research}},
  author={Dingjie Song and Hanrong Zhang and Dawei Liu and Yixin Liu and Zongxia Li and Zhengqing Yuan and Siqi Zhang and Henry Peng Zou and Zhiling Yan and Yuxuan Zhang and Yanfang Ye and Philip S. Yu and Lichao Sun},
  booktitle={Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing: System Demonstrations},
  pages={868--879},
  year={2026},
  eprint={2609.00365},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.18653/2026.emnlp-demos.82},
  url={https://aclanthology.org/2026.emnlp-demos.82/},
  address={Budapest, Hungary},
  publisher={Association for Computational Linguistics}
}
```

---

<a id="yao2025dr"></a>
### Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports

- **Citekey:** `yao2025dr`
- **Authors (12):** Yang Yao, Yixu Wang, Yuxuan Zhang, Yi Lu, Tianle Gu, Lingyu Li, Dingyi Zhao, Keming Wu, Haozhe Wang, Ping Nie, Yan Teng, Yingchun Wang
- **Published / Year:** 2025-10-02 (2025)
- **Venue:** arXiv preprint arXiv:2510.02190
- **arXiv Categories:** `cs.AI`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2510.02190`](https://doi.org/10.48550/arxiv.2510.02190)
- **Topics:** [Agent Benchmarks](./agent-benchmarks.md), [Scientific & Academic AI](./scientific-academic-ai.md)
- **Keywords:** `deep research agents`, `long-form reports`, `multidimensional evaluation`, `retrieval trustworthiness`, `reference bundles`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/yao2025dr.html) · [arXiv:2510.02190](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [arXiv HTML](https://arxiv.org/html/2510.02190) · [Code Repository](https://github.com/EVIGBYEN/DrBench)

**TL;DR:** Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness.

**Abstract:**

As an embodiment of intelligence evolution toward interconnected architectures, Deep Research Agents (DRAs) systematically exhibit the capabilities in task decomposition, cross-source retrieval, multi-stage reasoning, information integration, and structured output, which markedly enhance performance on complex and open-ended tasks. However, existing benchmarks remain deficient in evaluation dimensions, response format, and scoring mechanisms, limiting their effectiveness in assessing such agents. This paper introduces Dr. Bench, a multidimensional evaluation framework tailored to DRAs and long-form report-style responses. The benchmark comprises 214 expert-curated challenging tasks across 10 broad domains, each accompanied by manually constructed reference bundles to support composite evaluation. This framework incorporates metrics for semantic quality, topical focus, and retrieval trustworthiness, enabling a comprehensive evaluation of long reports generated by DRAs. Extensive experimentation confirms the superior performance of mainstream DRAs over web-search-tool-augmented reasoning models, yet reveals considerable scope for further improvement. This study provides a robust foundation for capability assessment, architectural refinement, and paradigm advancement of DRAs.

```bibtex
@article{yao2025dr,
  title={{Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports}},
  author={Yang Yao and Yixu Wang and Yuxuan Zhang and Yi Lu and Tianle Gu and Lingyu Li and Dingyi Zhao and Keming Wu and Haozhe Wang and Ping Nie and Yan Teng and Yingchun Wang},
  journal={arXiv preprint arXiv:2510.02190},
  year={2025},
  eprint={2510.02190},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2510.02190},
  url={https://arxiv.org/abs/2510.02190}
}
```

---

<a id="wang2025wikigap"></a>
### WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions

- **Citekey:** `wang2025wikigap`
- **Authors (6):** Zining Wang, Yuxuan Zhang, Dongwook Yoon, Nicholas Vincent, Farhan Samir, Vered Shwartz
- **Published / Year:** 2025-05-30 (2025)
- **Venue:** arXiv preprint arXiv:2505.24195
- **arXiv Categories:** `cs.HC`, `cs.CL`
- **DOI:** [`10.48550/arxiv.2505.24195`](https://doi.org/10.48550/arxiv.2505.24195)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `epistemic equity`, `multilingual Wikipedia`, `knowledge gaps`, `human-computer interaction`, `cross-lingual information access`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2025wikigap.html) · [arXiv:2505.24195](https://arxiv.org/abs/2505.24195) · [PDF](https://arxiv.org/pdf/2505.24195.pdf) · [arXiv HTML](https://arxiv.org/html/2505.24195) · [Code Repository](https://github.com/reacher-z/WikiGap)

**TL;DR:** Presents WikiGap, a user-centered interface surfacing complementary facts from French, Russian, and Chinese Wikipedia inside English Wikipedia, improving fact-finding accuracy, speed, and usability in a mixed-methods study.

**Abstract:**

With more than 11 times as many pageviews as the next largest edition, English Wikipedia dominates global knowledge access relative to other language editions. Readers are prone to assuming English Wikipedia as a superset of all language editions, leading many to prefer it even when their primary language is not English. Other language editions, however, comprise complementary facts rooted in their respective cultures and media environments, which are marginalized in English Wikipedia. While Wikipedia's user interface enables switching between language editions through its Interlanguage Link (ILL) system, it does not reveal to readers that other language editions contain valuable, complementary information. We present WikiGap, a system that surfaces complementary facts sourced from other Wikipedias within the English Wikipedia interface. Specifically, by combining a recent multilingual information-gap discovery method with a user-centered design, WikiGap enables access to complementary information from French, Russian, and Chinese Wikipedia. In a mixed-methods study (n=21), WikiGap significantly improved fact-finding accuracy, reduced task time, and received a 32-point higher usability score relative to Wikipedia's current ILL-based navigation system. Participants reported increased awareness of the availability of complementary information in non-English editions and reconsidered the completeness of English Wikipedia. WikiGap thus paves the way for improved epistemic equity across language editions.

```bibtex
@article{wang2025wikigap,
  title={{WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions}},
  author={Zining Wang and Yuxuan Zhang and Dongwook Yoon and Nicholas Vincent and Farhan Samir and Vered Shwartz},
  journal={arXiv preprint arXiv:2505.24195},
  year={2025},
  eprint={2505.24195},
  archivePrefix={arXiv},
  primaryClass={cs.HC},
  doi={10.48550/arxiv.2505.24195},
  url={https://arxiv.org/abs/2505.24195}
}
```

---

<a id="wang2025scholarcopilot"></a>
### ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations

- **Citekey:** `wang2025scholarcopilot`
- **Authors (10):** Yubo Wang, Xueguang Ma, Ping Nie, Huaye Zeng, Zhiheng Lyu, Yuxuan Zhang, Benjamin Schneider, Yi Lu, Xiang Yue, Wenhu Chen
- **Published / Year:** 2025-04-01 (2025)
- **Venue:** COLM 2025
- **arXiv Categories:** `cs.CL`
- **DOI:** [`10.52202/087201-0047`](https://doi.org/10.52202/087201-0047)
- **Topics:** [Scientific & Academic AI](./scientific-academic-ai.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `academic writing`, `citation generation`, `retrieval-augmented generation`, `scholarly retrieval`, `arXiv corpus`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/wang2025scholarcopilot.html) · [arXiv:2504.00824](https://arxiv.org/abs/2504.00824) · [PDF](https://arxiv.org/pdf/2504.00824.pdf) · [arXiv HTML](https://arxiv.org/html/2504.00824) · [Code Repository](https://github.com/TIGER-AI-Lab/ScholarCopilot) · [Project Page](https://tiger-ai-lab.github.io/ScholarCopilot/)

**TL;DR:** Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on 500K arXiv papers that dynamically triggers reference lookup via a [RET] token and jointly optimizes coherent generation with accurate citations.

**Abstract:**

Academic writing requires both coherent text generation and precise citation of relevant literature. Although recent Retrieval-Augmented Generation (RAG) systems have significantly improved factual accuracy in general-purpose text generation, their ability to support professional academic writing remains limited. In this work, we introduce ScholarCopilot, a unified framework designed to enhance existing large language models for generating professional academic articles with accurate and contextually relevant citations. ScholarCopilot dynamically determines when to retrieve scholarly references by generating a retrieval token [RET], which is then used to query a citation database. The retrieved references are fed into the model to augment the generation process. We jointly optimize both the generation and citation tasks within a single framework to improve efficiency. Our model is built upon Qwen-2.5-7B and trained on 500K papers from arXiv. It achieves a top-1 retrieval accuracy of 40.1% on our evaluation dataset, outperforming baselines such as E5-Mistral-7B-Instruct (15.0%) and BM25 (9.8%). On a dataset of 1,000 academic writing samples, ScholarCopilot scores 16.2/25 in generation quality – measured across relevance, coherence, academic rigor, completeness, and innovation – significantly surpassing all existing models, including much larger ones like the Retrieval-Augmented Qwen2.5-72B-Instruct. Human studies further demonstrate that ScholarCopilot, despite being a 7B model, significantly outperforms ChatGPT, achieving 100% preference in citation quality and over 70% in overall usefulness.

```bibtex
@inproceedings{wang2025scholarcopilot,
  title={{ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations}},
  author={Yubo Wang and Xueguang Ma and Ping Nie and Huaye Zeng and Zhiheng Lyu and Yuxuan Zhang and Benjamin Schneider and Yi Lu and Xiang Yue and Wenhu Chen},
  booktitle={Second Annual Conference on Language Modeling (COLM 2025)},
  pages={1281--1303},
  year={2025},
  eprint={2504.00824},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  doi={10.52202/087201-0047},
  url={https://doi.org/10.52202/087201-0047},
  publisher={COLM (Conference on Language Modeling)}
}
```

---

## Explore Other Research Themes

- [Agent Benchmarks & Real-World Evaluation](./agent-benchmarks.md) (15 papers) — Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities.
- [Self-Evolving Agents & Agent Harnesses](./self-evolving-agents.md) (20 papers) — Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models.
- [GUI, Browser & Web Agent Environments](./gui-web-agents.md) (5 papers) — Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation.
- [Post-Training, Reward Modeling & Reasoning](./post-training-reasoning.md) (18 papers) — Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards.
- [Multimodal Video, Image Synthesis & Visual Evaluation](./multimodal-video-image.md) (13 papers) — Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data.
- [Retrieval, Embeddings, Agent Memory & Data Curation](./retrieval-memory-data.md) (12 papers) — Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
