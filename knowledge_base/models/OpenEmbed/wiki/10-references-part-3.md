[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 3 — Zhang / Shen Citation Block
**In one sentence:** This chunk is a bibliography slice (entries [63]–[84], partial) listing cited retrieval, embedding, benchmark, and dataset sources with their venues and in-paper citation pages.
## Key points
- Entries [63]–[73] cover multimodal retrieval and document/visual benchmarks, including EDIS (EMNLP 2023, pp. 4877–4894), Uncommon Objects in 3D (CVPR 2025, pp. 14102–14113), LAMRA (CVPR 2025, pp. 4015–4025), DREdRESS-related virtual try-on work (ECCV 2026, pp. 57–75), and Vidore v3 (ACL 2026, pp. 16570–16600).
- Entries [63]–[73] also include LLaVA-NeXT (2024), LlamaIndex vdr-multilingual-train (Hugging Face dataset, 2025), document-screenshot embedding work (EMNLP 2024, pp. 6492–6505), Vidore Benchmark v2 (arXiv:2505.17166, 2025), RefCOCO-style generation/comprehension work (CVPR 2016, pp. 11–20), DocVQA (WACV 2021, pp. 2199–2208), and ScienceQA thought-chains work (NeurIPS 2022, 35:2507–2521).
- Entries [74]–[76] cover CLIP generalization analysis (ICLR 2024, pp. 44153–44187), VLM2Vec-V2 multimodal embedding (arXiv:2507.04590, 2025), and teacher-assistant knowledge distillation (AAAI 2020, pp. 5191–5198).
- Entries [77]–[80] are online benchmark/result sources accessed November 2026: Mixedbread ViDoRe V3 evals (commit 48fbff3, tested September 2026), MTEB results repository entries for google gemini-embedding-2/1 (commit a6839140) and Nvidia Nemotron-3.5-Embed (commit 922b3df4), plus MS MARCO (2016).
- Entries [81]–[84, partial] cover Nomic Embed long-context text embedder (arXiv:2402.01613, 2024), NVIDIA Nemotron-3.5-Embed-1B/8B-BF16 model cards (released 2026-10-20, revisions e24ca1e3 and 781e779e), and Nemotron embedding fine-tuning/AutoModel retrieval examples (commits a121b64 and 2309acc).
- Each entry carries trailing in-paper citation page numbers (e.g. 32; 1, 4, 5, 8, 17; 20, 21; 6, 21, 23), showing where the source is cited in the OpenEmbed paper.
- No methods, results, or claims beyond bibliographic details are present in this chunk.
---
## Bibliography entries [63]–[73]
**Covers:** chunk entries [63]–[73], Zhang/Shen-adjacent citation block

| Entry | Citation as given in chunk | Venue / identifier | Pages / ID | Cited on paper pp. |
|---|---|---|---|---|
| [63] | Siqi Liu, Weixi Feng, Tsu-Jui Fu, Wenhu Chen, and William Wang. Edis: Entity-driven image search over multimodal web content. | Proc. 2023 Conf. on Empirical Methods in Natural Language Processing | 4877–4894, 2023 | 32 |
| [64] | Xingchen Liu, Piyush Tayal, Jianyuan Wang, Jesus Zarzar, Tom Monnier, Konstantinos Tertikas, Jiali Duan, Antoine Toisoul, Jason Y Zhang, Natalia Neverova, et al. Uncommon objects in 3d. | 2025 IEEE/CVF Conf. on Computer Vision and Pattern Recognition (CVPR) | 14102–14113, IEEE, 2025 | 32 |
| [65] | Yikun Liu, Yajie Zhang, Jiayin Cai, Xiaolong Jiang, Yao Hu, Jiangchao Yao, Yanfeng Wang, and Weidi Xie. Lamra: Large multimodal model as your advanced retrieval assistant. | 2025 IEEE/CVF Conf. on Computer Vision and Pattern Recognition (CVPR) | 4015–4025, IEEE, 2025 | 1, 8 |
| [66] | LlamaIndex. vdr-multilingual-train: a multilingual visual document retrieval training set. | Hugging Face dataset, llamaindex/vdr-multilingual-train, 2025 | — | 3, 32 |
| [67] | Davide Lobba, Fulvio Sanguigni, Bin Ren, Marcella Cornia, Rita Cucchiara, and Nicu Sebe. Dress-ed: Instruction-guided editing for virtual try-on and try-off. | European Conf. on Computer Vision | 57–75, Springer, 2026 | 32 |
| [68] | António Loison, Quentin Macé, Antoine Edy, Victor Xing, Tom Balough, Gabriel de Souza P Moreira, Bo Liu, Manuel Faysse, Céline Hudelot, and Gautier Viaud. Vidore v3: A comprehensive evaluation of retrieval augmented generation in complex real-world scenarios. | Proc. 64th Annual Meeting of the Assoc. for Computational Linguistics (Vol. 1: Long Papers) | 16570–16600, 2026 | 1, 6, 20 |
| [69] | Pan Lu, Swaroop Mishra, Tanglin Xia, Liang Qiu, Kai-Wei Chang, Song-Chun Zhu, Oyvind Tafjord, Peter Clark, and Ashwin Kalyan. Learn to explain: Multimodal reasoning via thought chains for science question answering. | Advances in neural information processing systems | 35:2507–2521, 2022 | 35 |
| [70] | Xueguang Ma, Sheng-Chieh Lin, Minghan Li, Wenhu Chen, and Jimmy Lin. Unifying multimodal retrieval via document screenshot embedding. | Proc. 2024 Conf. on Empirical Methods in Natural Language Processing | 6492–6505, 2024 | 32 |
| [71] | Quentin Macé, António Loison, and Manuel Faysse. Vidore benchmark v2: Raising the bar for visual retrieval. | arXiv preprint arXiv:2505.17166, 2025 | — | 6, 21 |
| [72] | Junhua Mao, Jonathan Huang, Alexander Toshev, Oana Camburu, Alan L Yuille, and Kevin Murphy. Generation and comprehension of unambiguous object descriptions. | Proc. IEEE conf. on computer vision and pattern recognition | 11–20, 2016 | 32 |
| [73] | Minesh Mathew, Dimosthenis Karatzas, and CV Jawahar. Docvqa: A dataset for vqa on document images. (truncated in chunk) | 2021 IEEE Winter Conf. on Applications of Computer Vision (WACV, continued from chunk header) | 2199–2208, IEEE, 2021 (from header fragment) | 32 |
| [prev] | Zhang, Sheng Shen, and Yong Jae Lee. Llavanext: Improved reasoning, ocr, and world knowledge, 2024. (header fragment) | — | 32 | 32 |

## Bibliography entries [74]–[80]
**Covers:** chunk entries [74]–[80]

| Entry | Citation as given in chunk | Venue / identifier | Pages / ID | Cited on paper pp. |
|---|---|---|---|---|
| [74] | Prasanna Mayilvahanan, Thaddäus Wiedemer, Evgenia Rusak, Matthias Bethge, and Wieland Brendel. Does clip's generalization performance mainly stem from high train-test similarity? | Int. Conf. on Learning Representations | 44153–44187, 2024 | 8 |
| [75] | Rui Meng, Ziyan Jiang, Ye Liu, Mingyi Su, Xinyi Yang, Yuepeng Fu, Can Qin, Zeyuan Chen, Ran Xu, Caiming Xiong, et al. Vlm2vec-v2: Advancing multimodal embedding for videos, images, and visual documents. | arXiv preprint arXiv:2507.04590, 2025 | — | 1, 4, 5, 8, 17 |
| [76] | Seyed Iman Mirzadeh, Mehrdad Farajtabar, Ang Li, Nir Levine, Akihiro Matsukawa, and Hassan Ghasemzadeh. Improved knowledge distillation via teacher assistant. | Proc. AAAI conf. on artificial intelligence | 5191–5198, 2020 | 8 |
| [77] | Mixedbread. Mixedbread quality evals: ViDoRe V3 (images); per-query results via github.com/mixedbread-ai/quality-evals | https://www.mixedbread.com/evals/vidore-v3-images | 2026; tested September 2026; repo commit 48fbff3, accessed 2026-11-07 | 20, 21 |
| [78] | MTEB. MTEB results repository: results/google gemini-embedding-2/1 | https://github.com/embeddings-benchmark/results | 2026; commit a6839140, accessed 2026-11-06 | 6, 21, 23 |
| [79] | MTEB. MTEB results repository: Nemotron 3.5 Embed, results/nvidia Nemotron-3.5-Embed-1B-BF16 (rev. afdf14eb) and -8B-BF16 (615e74a2) | https://github.com/embeddings-benchmark/results | 2026; commit 922b3df4, accessed 2026-11-07 | 20 |
| [80] | Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan Majumder, and Li Deng. Ms marco: A human-generated machine reading comprehension dataset. | 2016 | — | 32 |

## Bibliography entries [81]–[84] (partial)
**Covers:** chunk entries [81]–[84], entry [84] truncated in chunk

| Entry | Citation as given in chunk | Venue / identifier | Notes | Cited on paper pp. |
|---|---|---|---|---|
| [81] | Zach Nussbaum, John X Morris, Brandon Duderstadt, and Andriy Mulyar. Nomic embed: Training a reproducible long context text embedder. | arXiv preprint arXiv:2402.01613, 2024 | — | 8 |
| [82] | NVIDIA. Nemotron-3.5-Embed-1B-BF16 and Nemotron-3.5-Embed-8B-BF16. Model cards, huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16 | 2026 | Released 2026-10-20; revisions e24ca1e3 and 781e779e, accessed 2026-11-07 | 6, 7, 8, 21, 23, 37 |
| [83] | NVIDIA. Nemotron embedding fine-tuning recipes and AutoModel training examples (NeMo/nemotron multimodal.md and Automodel retrieval/nemotron_3_5 examples) | github.com/NVIDIA-NeMo/Nemotron; github.com/NVIDIA-NeMo/Automodel | Commits a121b64 and 2309acc, accessed 2026-11-07 | 8, 37 |
| [84] | Yasumasa Onoe, Sunayana Rane, Zachary Berger, Yonatan Bitton, Jaemin Cho, Roopal Garg, Alexander Ku, Zarana (truncated) | — | Entry cut off in chunk | — |
