# Paper links checked on 2026-12-27 (Singapore)

The [publication list](https://yuxuan.world/publications/) and [research catalog](https://yuxuan.world/research/papers/catalog.json) supplied candidates. Each match uses a paper identifier, a link in the paper itself or corroborating details from the authors. For example, [WebsiteBench](https://github.com/TIGER-AI-Lab/WebsiteBench) links [2612.39766](https://arxiv.org/abs/2612.39766), and [RSI-Master](https://github.com/DorothyDUUU/RSI-Master) links [2609.35561](https://arxiv.org/abs/2609.35561).

The [overrides](../data/enrichment_overrides.json) now include code links for 34 records and project pages for 30. Of 50 records, 44 have at least one of these links. Shared projects account for some repeated URLs.

| Records | Evidence for the mapping |
| --- | --- |
| `zhang2026rewardharness`, `zhangrewardharness` | The [project](https://rewardharness.com/) lists COLM 2026, the [preprint](https://arxiv.org/abs/2605.08703) and the [repository](https://github.com/TIGER-AI-Lab/RewardHarness). Each record keeps its own citation. |
| `fang2026distributional`, `fang2025enhancing` | The [author's publication list](https://yuxuan.world/publications/) links both to [Wasserstein-VQ](https://github.com/VQ-Research/Wasserstein-VQ). Its [project page](https://vq-research.github.io/Wasserstein-VQ/) describes the 2026 version. |
| `guan2025retri3d` | The [repository](https://github.com/GavinGuan95/Retri3DCode) lists the same title, ten authors and [OpenReview submission](https://openreview.net/forum?id=q3EbOXb4y1) as the author's publication list. |
| `yang2026iquest` | The author's publication list pairs [2610.30949](https://arxiv.org/abs/2610.30949) with [IQuest-Q1](https://github.com/IQuestLab/IQuest-Q1). The model name and 320B total / 15B active parameters agree. |
| `peng2026xdailybench`, `he2025plaicraft`, `zhou2022attention` | The links appear in the papers themselves, respectively [2609.07784](https://arxiv.org/html/2609.07784v1), [2505.12707](https://arxiv.org/html/2505.12707v1) and [2212.04661](https://arxiv.org/html/2212.04661v1). |
| `song2026dr`, `shi2026s3gym` | [Dr. Claw](https://github.com/OpenLAIR/dr-claw) links its [site](https://openlair.github.io/dr-claw/) and paper. The [shared agent project](https://self-developing-agents.github.io/) links S3Gym, Aspire and HarnessDev with distinct arXiv IDs. |

Hugging Face lists [WebWorld](https://huggingface.co/papers/2608.30530) and [MIRA](https://huggingface.co/papers/2605.30288) with their project collections. They are counted as project pages.

The code URLs advertised for LP-SFT and MedClaw and the Retri3D project page returned HTTP 404. Those fields remain blank. The [d-OPSD repository](https://github.com/xingzhejun/d-opsd-code) and [VidGround site](https://vidground.etuagi.com/) use their final redirect destinations.

When refreshing metadata, `scripts/enrich_metadata.py` keeps nonempty HTTP(S) code and project links in the existing output by citekey. Use a new `--output` file to compare automatically extracted links. Update reviewed URLs in the overrides and run `python3 scripts/build_all.py` and `python3 scripts/verify_discoverability.py`.
