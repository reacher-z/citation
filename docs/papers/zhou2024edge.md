# Edge-enhanced dilated residual attention network for multimodal medical image fusion

- **BibTeX Citekey:** `zhou2024edge`
- **Authors:** Meng Zhou, Yuxuan Zhang, Xiaolan Xu, Jiayi Wang, Farzad Khalvati
- **Date:** 2024-12-03
- **Venue:** IEEE BIBM 2024
- **arXiv:** https://arxiv.org/abs/2411.11799
- **Published version:** https://ieeexplore.ieee.org/document/10821967/
- **Pages:** 4108–4111
- **DOI:** https://doi.org/10.1109/bibm62325.2024.10821967
- **PDF:** https://arxiv.org/pdf/2411.11799.pdf
- **OpenAlex:** https://openalex.org/W4406260983
- **Source Code:** https://github.com/simonZhou86/en_dran
- **Canonical HTML:** https://yuxuan.world/citation/papers/zhou2024edge.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/zhou2024edge.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/zhou2024edge.json
- **Topics:** Medical Imaging, Surgical Video, 3D Graphics & Visual Representation

## Abstract

Multimodal medical image fusion is a crucial task that combines complementary information from different imaging modalities into a unified representation, thereby enhancing diagnostic accuracy and treatment planning. While deep learning methods, particularly Convolutional Neural Networks (CNNs) and Transformers, have significantly advanced fusion performance, some of the existing CNN-based methods fall short in capturing fine-grained multiscale and edge features, leading to suboptimal feature integration. Transformer-based models, on the other hand, are computationally intensive in both the training and fusion stages, making them impractical for real-time clinical use. Moreover, the clinical application of fused images remains unexplored. In this paper, we propose a novel CNN-based architecture that addresses these limitations by introducing a Dilated Residual Attention Network Module for effective multiscale feature extraction, coupled with a gradient operator to enhance edge detail learning. To ensure fast and efficient fusion, we present a parameter-free fusion strategy based on the weighted nuclear norm of softmax, which requires no additional computations during training or inference. Extensive experiments, including a downstream brain tumor classification task, demonstrate that our approach outperforms various baseline methods in terms of visual quality, texture preservation, and fusion speed, making it a possible practical solution for real-world clinical applications. The code will be released at https://github.com/simonZhou86/en_dran.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@inproceedings{zhou2024edge,
  title={Edge-enhanced dilated residual attention network for multimodal medical image fusion},
  author={Zhou, Meng and Zhang, Yuxuan and Xu, Xiaolan and Wang, Jiayi and Khalvati, Farzad},
  booktitle={2024 IEEE international conference on bioinformatics and biomedicine (BIBM)},
  pages={4108--4111},
  year={2024},
  organization={IEEE}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{zhou2024edge,
  title={{Edge-enhanced dilated residual attention network for multimodal medical image fusion}},
  author={Meng Zhou and Yuxuan Zhang and Xiaolan Xu and Jiayi Wang and Farzad Khalvati},
  booktitle={2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)},
  pages={4108--4111},
  year={2024},
  eprint={2411.11799},
  archivePrefix={arXiv},
  doi={10.1109/bibm62325.2024.10821967},
  url={https://ieeexplore.ieee.org/document/10821967/},
  publisher={IEEE}
}
```
