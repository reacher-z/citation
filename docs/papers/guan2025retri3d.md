# Retri3D: 3D Neural Graphics Representation Retrieval

- **BibTeX Citekey:** `guan2025retri3d`
- **Authors:** Yushi Guan, Daniel Kwan, Jean Dandurand, Xi Yan, Ruofan Liang, Yuxuan Zhang, Nilesh Jain, Nilesh Ahuja, Selvakumar Panneer, Nandita Vijaykumar
- **Date:** 2025-05-01
- **Venue:** ICLR 2025 (Spotlight)
- **ICLR Proceedings:** https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html
- **Pages:** 31771–31813
- **PDF:** https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf
- **OpenAlex:** https://openalex.org/W7236514856
- **Source Code:** https://github.com/GavinGuan95/Retri3DCode
- **Canonical HTML:** https://yuxuan.world/citation/papers/guan2025retri3d.html
- **Original BibTeX:** https://yuxuan.world/citation/papers/guan2025retri3d.bib
- **JSON:** https://yuxuan.world/citation/api/v1/papers/guan2025retri3d.json
- **Topics:** Medical Imaging, Surgical Video, 3D Graphics & Visual Representation, Retrieval, Embeddings, Agent Memory & Data Curation

## Abstract

Learnable 3D Neural Graphics Representations (3DNGR) have emerged as promising 3D representations for reconstructing 3D scenes from 2D images. Numerous works, including Neural Radiance Fields (NeRF), 3D Gaussian Splatting (3DGS), and their variants, have significantly enhanced the quality of these representations. The ease of construction from 2D images, suitability for online viewing/sharing, and applications in game/art design downstream tasks make it a vital 3D representation, with potential creation of large numbers of such 3D models. This necessitates large data stores, local or online, to save 3D visual data in these formats. However, no existing framework enables accurate retrieval of stored 3DNGRs. In this work, we propose, Retri3D, a framework that enables accurate and efficient retrieval of 3D scenes represented as NGRs from large data stores using text queries. We introduce a novel Neural Field Artifact Analysis technique, combined with a Smart Camera Movement Module, to select clean views and navigate pre-trained 3DNGRs. These techniques enable accurate retrieval by selecting the best viewing directions in the 3D scene for high-quality visual feature embeddings. We demonstrate that Retri3D is compatible with any NGR representation. On the LERF and ScanNet++ datasets, we show significant improvement in retrieval accuracy compared to existing techniques, while being orders of magnitude faster and storage efficient.

## Canonical BibTeX (`CITEME.bib`)

```bibtex
@inproceedings{guan2025retri3d,
  title={Retri3D: 3D Neural Graphics Representation Retrieval},
  author={Guan, Yushi and Kwan, Daniel and Dandurand, Jean and Yan, Xi and Liang, Ruofan and Zhang, Yuxuan and Jain, Nilesh and Ahuja, Nilesh and Panneer, Selvakumar and Vijaykumar, Nandita},
  booktitle={International Conference on Learning Representations},
  volume={2025},
  pages={31771--31813},
  year={2025}
}
```

## Enriched BibTeX

```bibtex
@inproceedings{guan2025retri3d,
  title={{Retri3D: 3D Neural Graphics Representation Retrieval}},
  author={Yushi Guan and Daniel Kwan and Jean Dandurand and Xi Yan and Ruofan Liang and Yuxuan Zhang and Nilesh Jain and Nilesh Ahuja and Selvakumar Panneer and Nandita Vijaykumar},
  booktitle={International Conference on Learning Representations},
  volume={2025},
  pages={31771--31813},
  year={2025},
  url={https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html}
}
```
