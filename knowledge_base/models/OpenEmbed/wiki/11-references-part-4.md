[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 4: Parekh / Pont-Tuset Citation Block
**In one sentence:** This chunk is a bibliography slice (refs [85]–[107]) listing the distillation, embedding-model, benchmark, and dataset sources cited by OpenEmbed, anchored by the Parekh / Pont-Tuset DOCCI entry.
## Key points
- The chunk centers on Parekh, Jordi Pont-Tuset, Garrett Tanzer, et al., DOCCI (descriptions of connected and contrasting images), ECCV 2024, pages 291–309, cited on pages 1, 6, 21.
- Knowledge-distillation sources include Park et al. relational knowledge distillation (CVPR 2019, p. 8), Stanton et al. on whether distillation works (NeurIPS 34, 2021, p. 8), Tung and Mori similarity-preserving distillation (ICCV 2019, p. 8), and Vasu et al. MobileCLIP multi-modal reinforced training (CVPR 2024, p. 8).
- Multimodal embedding models cited include OpenSearch-AI Ops-MM-embedding-v1-7B (2025, p. 17), Amazon Nova Multimodal Embeddings (Poccia, 2025, pp. 6, 23, 37), Gemini embedding 2 (Salz et al., arXiv:2605.27295, 2026, pp. 6, 8, 21, 23, 26, 37), EmbeddingGemma 2 (Vera et al., arXiv:2610.37364, 2026, pp. 4, 17), and Ovis-embedding (arXiv:2609.25165, 2026, pp. 1, 4, 8, 17).
- Contrastive-learning and backbone sources include Thirukovalluru et al. Breaking the Batch Barrier (NeurIPS 38, 2026, p. 8), Radford CLIP transferable visual models (arXiv:2103.00020, 2021, pp. 1, 8, 32), Ramaswamy et al. Geode geographically diverse evaluation (NeurIPS 36, 2023, pp. 3, 32), and Ridnik et al. ImageNet-21k pretraining (arXiv:2104.10972, 2021, p. 32).
- Benchmark and contamination sources include Sainz et al. on LLM data contamination per benchmark (EMNLP Findings 2023, p. 8), Thorne et al. FEVER fact verification (NAACL 2018, pp. 809–819, p. 32), Shankar et al. First Quora dataset release (2017, p. 32), and TIGER-Lab MMEB leaderboard (accessed 2026-10-04, p. 22).
- Visual retrieval and video sources include TwelveLabs Marengo 3.5 with a ViDoRe v1–v3 chart and ViDoRe v3 (public) task (accessed 2026-11-07, pp. 20, 21).
- Image-editing and foundation-model sources include Pathiraja et al. RefEdit (ICCV 2025, p. 32), Pu et al. Picabench (ICLR 2025, p. 32), Qian et al. Pico-banana-400k (CVPR 2026, p. 32), Qwen Team Qwen3.5 (2026, pp. 2, 3), and Gemma Team Gemma 4 technical report (arXiv:2607.02770, 2026, pp. 3, 32).
---
## Distillation and training-method references
**Covers:** refs [86], [98], [104], [106], [101]

| Ref | Entry (verbatim) | Cited on pages |
|---|---|---|
| [86] | Wonpyo Park, Dongju Kim, Yan Lu, and Minsu Cho. Relational knowledge distillation. In 2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages 3962–3971. IEEE, 2019. | 8 |
| [98] | Samuel Stanton, Pavel Izmailov, Polina Kirichenko, Alexander A Alemi, and Andrew G Wilson. Does knowledge distillation really work? Advances in neural information processing systems, 34:6906–6919, 2021. | 8 |
| [104] | Frederick Tung and Greg Mori. Similarity-preserving knowledge distillation. In Proceedings of the IEEE/CVF international conference on computer vision, pages 1365–1374, 2019. | 8 |
| [106] | Pavan Kumar Anasosalu Vasu, Hadi Pouransari, Fartash Faghri, Raviteja Vemulapalli, and Oncel Tuzel. Mobileclip: Fast image-text models through multi-modal reinforced training. In 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages 15963–15974. IEEE, 2024. | 8 |
| [101] | Raghuveer Thirukovalluru, Rui Meng, Ye Liu, Mingyi Su, Ping Nie, Semih Yavuz, Yingbo Zhou, Wenhu Chen, Bhuwan Dhingra, et al. Breaking the batch barrier (b3) of contrastive learning via smart batch mining. Advances in Neural Information Processing Systems, 38:23218–23241, 2026. | 8 |

## Embedding models and retrieval infrastructure
**Covers:** refs [85], [88], [97 in chunk: Salz et al. Gemini embedding 2], [107 in chunk: Vera et al. EmbeddingGemma 2], [100], [105]

| Ref | Entry (verbatim) | Cited on pages |
|---|---|---|
| [85] | OpenSearch-AI. Ops-MM-embedding-v1. https://huggingface.co/OpenSearch-AI/Ops-MM-embedding-v1-7B, 2025. | 17 |
| [88] | Danilo Poccia. Amazon Nova Multimodal Embeddings: State-of-the-art embedding model for agentic RAG and semantic search. AWS News Blog, https://aws.amazon.com/blogs/aws/amazon-nova-multimodal-embeddings-now-available-in-amazon-bedrock/, 2025. | 6, 23, 37 |
| [97 in chunk] | Daniel Salz, Sonam Goenka, Chaitra Hegde, Ji Ma, et al. Gemini embedding 2: A native multimodal embedding model from gemini. arXiv preprint arXiv:2605.27295, 2026. | 6, 8, 21, 23, 26, 37 |
| [107 in chunk] | Henrique Schechter Vera, Sahil Dua, Jovan Andonov, Sara Smoot, Sebastian Russo, Ivan Llanos, Max Matveev, Jae Hyeon Yoo, Kat Black, Shih-Cheng Huang, et al. Embeddinggemma 2: Unified and efficient multimodal representations. arXiv preprint arXiv:2610.37364, 2026. | 4, 17 |
| [100] | Ovis-Embedding Team. Ovis-embedding: Pushing the frontiers of universal omni-modal embeddings. arXiv preprint arXiv:2609.25165, 5, 2026. | 1, 4, 8, 17 |
| [105] | TwelveLabs. Marengo 3.5: Built for the structure of video. https://www.twelvelabs.io/blog/marengo-3.5-built-for-the-structure-of-video, 2026. Chart "ViDoRe v1–v3", task "ViDoRe v3 (public)"; accessed 2026-11-07. | 20, 21 |

## DOCCI anchor and vision-language backbones
**Covers:** DOCCI header entry, refs [92], [93], [94]

> "Parekh, Jordi Pont-Tuset, Garrett Tanzer, et al. Docci: Descriptions of connected and contrasting images. In European Conference on Computer Vision, pages 291–309. Springer, 2024. 1, 6, 21"

| Ref | Entry (verbatim) | Cited on pages |
|---|---|---|
| [92] | A Radford. Learning transferable visual models from natural language supervision. arXiv preprint arXiv:2103.00020, 2021. | 1, 8, 32 |
| [93] | Vikram V Ramaswamy, Sing Yu Lin, Dora Zhao, Aaron Adcock, Laurens Van Der Maaten, Deepti Ghadiyaram, and Olga Russakovsky. Geode: a geographically diverse evaluation dataset for object recognition. Advances in Neural Information Processing Systems, 36:66127–66137, 2023. | 3, 32 |
| [94] | Tal Ridnik, Emanuel Ben-Baruch, Asaf Noy, and Lihi Zelnik-Manor. Imagenet-21k pretraining for the masses. arXiv preprint arXiv:2104.10972, 2021. | 32 |

## Benchmarks, datasets, and evaluation references
**Covers:** refs [95], [97 (Quora)], [102], [103], [87], [89], [90]

| Ref | Entry (verbatim) | Cited on pages |
|---|---|---|
| [95] | Oscar Sainz, Jon Campos, Iker García-Ferrero, Julen Etxaniz, Oier Lopez de Lacalle, and Eneko Agirre. Nlp evaluation in trouble: On the need to measure llm data contamination for each benchmark. In Findings of the Association for Computational Linguistics: EMNLP 2023, pages 10776–10787, 2023. | 8 |
| [97 (Quora)] | Iyer Shankar, Dandekar Nikhil, and Csernai Kornel. First quora dataset release: question pairs (2017). URL https://www.quora.com/q/quoradata/First-Quora-Dataset-Release-Question-Pairs, 2017. | 32 |
| [102] | James Thorne, Andreas Vlachos, Christos Christodoulopoulos, and Arpit Mittal. Fever: a large-scale dataset for fact extraction and verification. In Proceedings of the 2018 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long Papers), pages 809–819, 2018. | 32 |
| [103] | TIGER-Lab. MMEB leaderboard. https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard. Accessed October 4, 2026. | 22 |
| [87] | Bimsara Pathiraja, Maitreya Patel, Shivam Singh, Yezhou Yang, and Chitta Baral. Refedit: A benchmark and method for improving instruction-based image editing model on referring expressions. In 2025 IEEE/CVF International Conference on Computer Vision (ICCV), pages 15646–15656. IEEE, 2025. | 32 |
| [89] | Yuandong Pu, Le Zhuo, Songhao Han, Jinbo Xing, Kaiwen Zhu, Shuo Cao, Bin Fu, Si Liu, Hongsheng Li, Yu Qiao, et al. Picabench: How far are we from physical realistic image editing? In The Fourteenth International Conference on Learning Representations, 2025. | 32 |
| [90] | Yusu Qian, Eli Bocek-Rivele, Liangchen Song, Jialing Tong, Yinfei Yang, Jiasen Lu, Wenze Hu, and Zhe Gan. Pico-banana-400k: A large-scale dataset for text-guided image editing. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 37226–37235, 2026. | 32 |

## Foundation-model reports
**Covers:** refs [91], [99], [96-partial]

| Ref | Entry (verbatim) | Cited on pages |
|---|---|---|
| [91] | Qwen Team. Qwen3.5: Towards native multimodal agents, 2026. | 2, 3 |
| [99] | Gemma Team, Sherif El Abd, Vaibhav Aggarwal, Robin Algayres, Alek Andreev, Olivier Bachem, Ian Ballantyne, Cormac Brick, Victor Cărbune, Michelle Casbon, et al. Gemma 4 technical report. arXiv preprint arXiv:2607.02770, 2026. | 3, 32 |
| [96-partial] | Madhuri Shanbhogue, Zhe Li, Shanfeng Zhang, Gustavo Hernández Ábrego, Shih-Cheng Huang, Aashi Jain, [entry cut off in chunk] | cut off in chunk |

**Covers:** Bibliography entries around Parekh / Pont-Tuset / Tanzer (DOCCI) citation block, refs [85]–[107] as present in chunk 11/22.
