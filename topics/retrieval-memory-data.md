[← Back to Catalog](../README.md) · [Live Web Page](https://yuxuan.world/citation/topics/retrieval-memory-data.html) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)

# Retrieval, Embeddings, Agent Memory & Data Curation

> Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity.

**Topic Slug:** `retrieval-memory-data` · **Papers:** 12 · **Year Span:** 2021–2026 · **Machine-Readable:** [`papers.json`](../data/papers.json) | [`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)

## Thematic Overview

Effective knowledge access—whether retrieving cross-modal documents, maintaining coherent long-term user memory, reranking long candidate sets efficiently, or selecting high-value mid-training corpora—underpins reliable AI systems. This theme unifies representation learning, retrieval efficiency, stateful agent memory, and principled data curation.

Featured work introduces open training recipes for omni-modal any-to-any embeddings across text, images, video, and audio; state-centric personal agent memory tracking evolving relational validity; token-compressed decoding-free LLM reranking; source-aware mid-training rubric anchoring for data filtering; 3D neural representation retrieval; and surfacing cross-lingual knowledge gaps across Wikipedia editions.

## Comparative Summary Table

| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |
|---:|---|---|---|---|---|
| 1 | **[Omni2Vec: From Omni-Modal Language Models to Unified Embeddings](#lu2026omni2vec)** (`lu2026omni2vec`) | 2026-12-06 | arXiv preprint arXiv:2612.09747 | [arXiv](https://arxiv.org/abs/2612.09747) · [PDF](https://arxiv.org/pdf/2612.09747.pdf) · [Code](https://github.com/EIT-NLP/Omni2Vec) · [Project](https://lux-1997.github.io/omni2vec/) · [Page](https://yuxuan.world/citation/papers/lu2026omni2vec.html) | Presents Omni2Vec, an open framework that transforms omni-modal language models into unified any-to-any multimodal embedding models using balanced exposure, source-homogeneous batching, and multi-positive contrastive learning. |
| 2 | **[EvoMemState: Evolving Memory State for Personal Agents](#xiang2026evomemstate)** (`xiang2026evomemstate`) | 2026-11-02 | arXiv preprint arXiv:2611.03743 | [arXiv](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [Code](https://github.com/XMUDeepLIT/EvoMemState) · [Page](https://yuxuan.world/citation/papers/xiang2026evomemstate.html) | Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses. |
| 3 | **[ReGE: Stronger Agents through Experience Synthesis](#liang2026rege)** (`liang2026rege`) | 2026-10-24 | arXiv preprint arXiv:2610.33861 | [arXiv](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [Code](https://github.com/TIGER-AI-Lab/ReGE) · [Project](https://tiger-ai-lab.github.io/ReGE/) · [Page](https://yuxuan.world/citation/papers/liang2026rege.html) | Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage. |
| 4 | **[Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization](#zhang2026self)** (`zhang2026self`) | 2026-09-28 | arXiv preprint arXiv:2609.34151 | [arXiv](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [Page](https://yuxuan.world/citation/papers/zhang2026self.html) | Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces. |
| 5 | **[CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring](#lu2026comprank)** (`lu2026comprank`) | 2026-06-10 | arXiv preprint arXiv:2606.11700 | [arXiv](https://arxiv.org/abs/2606.11700) · [PDF](https://arxiv.org/pdf/2606.11700.pdf) · [Page](https://yuxuan.world/citation/papers/lu2026comprank.html) | Proposes CompRank, a token-efficient LLM reranking framework combining decoupled document states, segment-wise token compression, and decoding-free scoring to achieve 4.9x-9.5x speedup while retaining only 10.2% of document tokens. |
| 6 | **[MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection](#wang2026mira)** (`wang2026mira`) | 2026-05-28 | arXiv preprint arXiv:2605.30288 | [arXiv](https://arxiv.org/abs/2605.30288) · [PDF](https://arxiv.org/pdf/2605.30288.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/mira) · [Page](https://yuxuan.world/citation/papers/wang2026mira.html) | Proposes MIRA, a source-aware mid-training data-selection framework that discovers per-source rubrics and distills them into scalable student scorers, matching full-corpus code benchmark performance with half the training tokens. |
| 7 | **[Watch Before You Answer: Learning from Visually Grounded Post-Training](#zhang2026watch)** (`zhang2026watch`) | 2026-04-06 | arXiv preprint arXiv:2604.05117 | [arXiv](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [Code](https://github.com/reacher-z/vidground) · [Project](https://vidground.etuagi.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026watch.html) | Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data. |
| 8 | **[WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions](#wang2025wikigap)** (`wang2025wikigap`) | 2025-05-30 | arXiv preprint arXiv:2505.24195 | [arXiv](https://arxiv.org/abs/2505.24195) · [PDF](https://arxiv.org/pdf/2505.24195.pdf) · [Code](https://github.com/reacher-z/WikiGap) · [Page](https://yuxuan.world/citation/papers/wang2025wikigap.html) | Presents WikiGap, a user-centered interface surfacing complementary facts from French, Russian, and Chinese Wikipedia inside English Wikipedia, improving fact-finding accuracy, speed, and usability in a mixed-methods study. |
| 9 | **[PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI](#he2025plaicraft)** (`he2025plaicraft`) | 2025-05-19 | arXiv preprint arXiv:2505.12707 | [arXiv](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [Project](https://plaicraft.ai/) · [Page](https://yuxuan.world/citation/papers/he2025plaicraft.html) | Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite. |
| 10 | **[Retri3D: 3D Neural Graphics Representation Retrieval](#guan2025retri3d)** (`guan2025retri3d`) | 2025-05-01 | ICLR 2025 (Spotlight) | [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) · [PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf) · [Code](https://github.com/GavinGuan95/Retri3DCode) · [Page](https://yuxuan.world/citation/papers/guan2025retri3d.html) | Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis and a Smart Camera Movement Module to extract clean multi-view embeddings. |
| 11 | **[ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations](#wang2025scholarcopilot)** (`wang2025scholarcopilot`) | 2025-04-01 | COLM 2025 | [arXiv](https://arxiv.org/abs/2504.00824) · [PDF](https://arxiv.org/pdf/2504.00824.pdf) · [Code](https://github.com/TIGER-AI-Lab/ScholarCopilot) · [Project](https://tiger-ai-lab.github.io/ScholarCopilot/) · [Page](https://yuxuan.world/citation/papers/wang2025scholarcopilot.html) | Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on 500K arXiv papers that dynamically triggers reference lookup via a [RET] token and jointly optimizes coherent generation with accurate citations. |
| 12 | **[Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba](#chen2021celebhair)** (`chen2021celebhair`) | 2021-08-07 | KSEM 2021 (Springer LNCS) | [arXiv](https://arxiv.org/abs/2104.06885) · [PDF](https://arxiv.org/pdf/2104.06885.pdf) · [Code](https://github.com/reacher-z/CelebHair) · [Page](https://yuxuan.world/citation/papers/chen2021celebhair.html) | Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation dataset enriched with facial landmark features and deep CNN face-shape and hairstyle classifications. |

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
  title={Omni2Vec: From Omni-Modal Language Models to Unified Embeddings},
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

<a id="xiang2026evomemstate"></a>
### EvoMemState: Evolving Memory State for Personal Agents

- **Citekey:** `xiang2026evomemstate`
- **Authors (10):** Zhishang Xiang, Yunbo Tang, Zhongqiao Liu, Junkai Chen, Zerui Chen, Qingguo Hu, Yuxuan Zhang, William Grant, Qinggang Zhang, Jinsong Su
- **Published / Year:** 2026-11-02 (2026)
- **Venue:** arXiv preprint arXiv:2611.03743
- **arXiv Categories:** `cs.IR`, `cs.AI`
- **DOI:** [`10.48550/arXiv.2611.03743`](https://doi.org/10.48550/arXiv.2611.03743)
- **Topics:** [Retrieval, Memory & Data](./retrieval-memory-data.md), [Self-Evolving Agents](./self-evolving-agents.md)
- **Keywords:** `long-term agent memory`, `personal agents`, `relational state`, `reasoning state`, `reinforcement learning`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/xiang2026evomemstate.html) · [arXiv:2611.03743](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [arXiv HTML](https://arxiv.org/html/2611.03743) · [Code Repository](https://github.com/XMUDeepLIT/EvoMemState)

**TL;DR:** Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses.

**Abstract:**

Long-term memory enables large language model (LLM) agents to provide continuous personalized assistance by retaining user information across interactions. Existing systems support this process through fact extraction, organization, updating, and retrieval, but largely maintain memories as independent facts. This fact-centric paradigm may overlook how new facts update, constrain, or conflict with earlier ones, while leaving their applicability, role, and priority for the current request implicit. In this paper, we introduce EvoMemState, a state-centric framework that augments persistent facts with two complementary states: Relational States that capture how facts remain valid and relate to one another as memory evolves, and a Reasoning State that determines how these facts should be applied to the current request. Specifically, EvoMemState consists of three key components: (i) Ontology-Guided Memory State Induction extracts Persistent Facts and constructs Relational States that maintain their validity, scope, and evolving relations. (ii) RL-Based State Evolution internalizes memory-use experience into a policy through reinforcement learning to generate a request-specific Reasoning State. (iii) State-Aware Reasoning then combines the relevant facts with their Relational States and the generated Reasoning State to guide the personal agent. Extensive experiments on long-term dialogue and memory-use benchmarks demonstrate consistent improvements over existing memory systems in retrieval completeness and memory-grounded response accuracy. Our code and implementation details are available at https://github.com/XMUDeepLIT/EvoMemState.git.

```bibtex
@article{xiang2026evomemstate,
  title={EvoMemState: Evolving Memory State for Personal Agents},
  author={Zhishang Xiang and Yunbo Tang and Zhongqiao Liu and Junkai Chen and Zerui Chen and Qingguo Hu and Yuxuan Zhang and William Grant and Qinggang Zhang and Jinsong Su},
  journal={arXiv preprint arXiv:2611.03743},
  year={2026},
  eprint={2611.03743},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arXiv.2611.03743},
  url={https://arxiv.org/abs/2611.03743}
}
```

---

<a id="liang2026rege"></a>
### ReGE: Stronger Agents through Experience Synthesis

- **Citekey:** `liang2026rege`
- **Authors (6):** Jiarong Liang, Yubo Wang, Zijie Liu, Yuxuan Zhang, Ping Nie, Wenhu Chen
- **Published / Year:** 2026-10-24 (2026)
- **Venue:** arXiv preprint arXiv:2610.33861
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2610.33861`](https://doi.org/10.48550/arxiv.2610.33861)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `experience synthesis`, `test-time self-improvement`, `agent guidance`, `trajectory consolidation`, `token efficiency`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/liang2026rege.html) · [arXiv:2610.33861](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [arXiv HTML](https://arxiv.org/html/2610.33861) · [Code Repository](https://github.com/TIGER-AI-Lab/ReGE) · [Project Page](https://tiger-ai-lab.github.io/ReGE/)

**TL;DR:** Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage.

**Abstract:**

Repeated attempts at interactive tasks uncover facts, useful operations, and failures that can inform subsequent execution. We introduce ReGE, a framework for turning this recorded experience into guidance for a fresh attempt. Its main implementation, ReGE-Syn, uses a single coach call to jointly synthesize bounded execution records and available artifacts into self-contained guidance, connecting task-specific findings with proposed actions and relevant pitfalls. A student starts from the task's initial environment state and adapts this guidance to current observations. Source generation, synthesis, and student execution use the same base model, without parameter updates or a stronger teacher. Across four benchmarks, ReGE improves accuracy by an average of 9.9 percentage points for GPT and 8.8 percentage points for Claude compared with unguided execution. On matched BrowseComp-Plus subsets, ReGE-Syn reduces guidance-construction tokens by 98.2% on GPT and 95.5% on Claude relative to adapted AggAgent, with observed success. Combined construction and execution tokens decrease by 15.7% and 35.4%, respectively, counting input plus output and excluding source generation. BrowseComp-Plus ablations further associate access to process information with fewer student steps and show that joint synthesis produces substantially shorter guidance than Direct history or Independent summaries, with observed success. These results demonstrate how agents can use their own recorded experience to improve subsequent task completion, and suggest a low-cost way to consolidate the execution records of parallel agent systems such as agent swarms.

```bibtex
@article{liang2026rege,
  title={ReGE: Stronger Agents through Experience Synthesis},
  author={Jiarong Liang and Yubo Wang and Zijie Liu and Yuxuan Zhang and Ping Nie and Wenhu Chen},
  journal={arXiv preprint arXiv:2610.33861},
  year={2026},
  eprint={2610.33861},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2610.33861},
  url={https://arxiv.org/abs/2610.33861}
}
```

---

<a id="zhang2026self"></a>
### Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization

- **Citekey:** `zhang2026self`
- **Authors (7):** Xuanqi Zhang, Ruinan Jin, Running Yang, Yuxuan Zhang, Minghui Chen, Wenlong Deng, Xiaoxiao Li
- **Published / Year:** 2026-09-28 (2026)
- **Venue:** arXiv preprint arXiv:2609.34151
- **arXiv Categories:** `cs.AI`
- **DOI:** [`10.48550/arxiv.2609.34151`](https://doi.org/10.48550/arxiv.2609.34151)
- **Topics:** [Self-Evolving Agents](./self-evolving-agents.md), [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `tool-space optimization`, `likelihood-guided scoring`, `self-evolving agents`, `tool selection`, `context reduction`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/zhang2026self.html) · [arXiv:2609.34151](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [arXiv HTML](https://arxiv.org/html/2609.34151)

**TL;DR:** Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces.

**Abstract:**

Self-evolving agents can continually improve their behavior, while tools define the executable action space through which they interact with the environment. However, exposing the full tool library to model introduces substantial irrelevant context and can impair tool-use decisions. We study tool-space self-evolution, where each recurring task type maintains a persistent tool space which is constructed from accumulated output experience. We identify three limitations of existing methods: (1) output-unaware selection: they rely primarily on tool descriptions or model priors rather than observed tool outputs; (2) statelessness across request: they select tools independently for each request without consolidating prior output experience into persistent task-specific state; (3) inference cost: they repeatedly search, rank, or reason over candidate tools for subsequent requests of the same task. We address these limitations through output-aware tool scoring, persistent task-specific tool spaces, amortized tool selection, and reusable configurations across models. We introduce LOTS (Likelihood-Only Tool Scoring), which evolves an agent's tool space from accumulated output experience while keeping model parameters fixed. After each request, LOTS holds the model's generated answer and estimates each tool's contribution by measuring how much the answer likelihood changes when its observed output is removed. These contributions are aggregated within each recurring task to rank tools and update its persistent space. Across three benchmarks, LOTS improves task performance while substantially reducing tool context. More importantly, sequential experiments demonstrate that task-specific spaces persist and continue to improve over time, while cross-model experiments show that learned configurations transfer across different models.

```bibtex
@article{zhang2026self,
  title={Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization},
  author={Xuanqi Zhang and Ruinan Jin and Running Yang and Yuxuan Zhang and Minghui Chen and Wenlong Deng and Xiaoxiao Li},
  journal={arXiv preprint arXiv:2609.34151},
  year={2026},
  eprint={2609.34151},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  doi={10.48550/arxiv.2609.34151},
  url={https://arxiv.org/abs/2609.34151}
}
```

---

<a id="lu2026comprank"></a>
### CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring

- **Citekey:** `lu2026comprank`
- **Authors (8):** Xuan Lu, Haohang Huang, Yingqi Fan, Junlong Tong, Yuxuan Zhang, Ping Nie, Rui Meng, Xiaoyu Shen
- **Published / Year:** 2026-06-10 (2026)
- **Venue:** arXiv preprint arXiv:2606.11700
- **arXiv Categories:** `cs.IR`
- **DOI:** [`10.48550/arxiv.2606.11700`](https://doi.org/10.48550/arxiv.2606.11700)
- **Topics:** [Retrieval, Memory & Data](./retrieval-memory-data.md)
- **Keywords:** `LLM reranking`, `token compression`, `decoding-free scoring`, `retrieval-augmented generation`, `BEIR`
- **Links:** [Static Paper Page](https://yuxuan.world/citation/papers/lu2026comprank.html) · [arXiv:2606.11700](https://arxiv.org/abs/2606.11700) · [PDF](https://arxiv.org/pdf/2606.11700.pdf) · [arXiv HTML](https://arxiv.org/html/2606.11700)

**TL;DR:** Proposes CompRank, a token-efficient LLM reranking framework combining decoupled document states, segment-wise token compression, and decoding-free scoring to achieve 4.9x-9.5x speedup while retaining only 10.2% of document tokens.

**Abstract:**

Large language model (LLM) rerankers have become an important component of modern retrieval and retrieval-augmented generation pipelines, but their high computational cost limits their applicability to long candidate lists. In this paper, we propose CompRank, a token-efficient reranking framework that reduces redundant computation by aligning reranker design with the sparsity of ranking signals. CompRank decouples document representations from candidate order and query context, enabling reusable document-side states; applies segment-wise token compression to reduce query–document interaction cost; and introduces a CopyNet-style objective that directly aligns attention-based document scoring with training supervision. Experiments on seven BEIR datasets show that CompRank achieves strong reranking performance while retaining only 10.2% of document tokens, reaching an average NDCG@10 of 39.2 compared with 39.7 under full-token attention. Further scaling experiments on TREC-COVID show that CompRank remains stable when evaluated on candidate lists of up to 500 documents after training on 30-document lists, while achieving 4.9×–9.5× end-to-end speedup over generation-based listwise reranking and approximately 1.3× speedup over the full-token CompRank variant. These results suggest that token-level compression and decoding-free attention scoring provide an effective path toward scalable LLM-based reranking.

```bibtex
@article{lu2026comprank,
  title={CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring},
  author={Xuan Lu and Haohang Huang and Yingqi Fan and Junlong Tong and Yuxuan Zhang and Ping Nie and Rui Meng and Xiaoyu Shen},
  journal={arXiv preprint arXiv:2606.11700},
  year={2026},
  eprint={2606.11700},
  archivePrefix={arXiv},
  primaryClass={cs.IR},
  doi={10.48550/arxiv.2606.11700},
  url={https://arxiv.org/abs/2606.11700}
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
  title={MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection},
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
  title={Watch Before You Answer: Learning from Visually Grounded Post-Training},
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
  title={WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions},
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
  title={ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations},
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
- [Scientific AI, Peer Review & Academic Workflows](./scientific-academic-ai.md) (6 papers) — Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases.
- [Medical Imaging, Surgical Video, 3D Graphics & Visual Representation](./vision-medical-3d.md) (6 papers) — Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets.
