[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References and Closing: LongBench Appendix, Recall Curves, and Prompts
**In one sentence:** This closing chunk lists references [17]–[34] and appends detailed LongBench per-subset scores, token-budget evidence-recall curves, and the segment-summarization prompt.
## Key points
- References [17]–[34] cover document segmentation, summarization, embeddings (BERT, M3-embedding, Late Chunking, AutoChunker), benchmarks (HotpotQA, RAGBench, VT-SSum, NewsNet), and LLMs (DeepSeek-R1, Qwen3, Llama 3).
- Table A1 reports RAG-pipeline scores on LongBench subsets (NarrativeQA, Qasper*, MFQA-en, MFQA-zh, HotpotQA, 2WikiM, MuSiQue, DuReader) for FC200, SC, LC, HC200, and HC200+AM across Llama3.1-8B, Qwen3-8B, and Qwen3-32B.
- On Llama3.1-8B average, HC200 leads at 43.17, followed by HC200+AM at 42.90, LC at 42.73, FC200 at 42.49, and SC at 42.12.
- On Qwen3-8B average, LC leads at 44.83, followed by HC200+AM at 44.41, FC200 at 43.95, HC200 at 43.90, and SC at 43.54.
- On Qwen3-32B average, LC leads at 47.43, followed by HC200+AM at 46.92, HC200 at 46.71, FC200 at 46.33, and SC at 46.29.
- Figure A1 shows evidence recall on HiCBench (T1) from 2k to 4k tokens, where HC200+AM always maintains the best performance versus FC200, SC, LC, and HC200.
- Listing A1 gives the verbatim segment-summarization prompt requiring a JSON object keyed by exact section identifiers (e.g., "SECTION 2.1.3") with no outside commentary.
---
## References [17]–[34]
**Covers:** References [17] Wang et al. through [34] Dubey et al.

| No. | Citation |
|---|---|
| [17] | Zhitong Wang, Cheng Gao, Chaojun Xiao, Yufei Huang, Shuzheng Si, Kangyang Luo, Yuzhuo Bai, Wenhao Li, Tangjian Duan, Chuancheng Lv, et al. Document segmentation matters for retrieval-augmented generation. In Findings of the Association for Computational Linguistics: ACL 2025, pages 8063–8075, 2025. |
| [18] | Sangwoo Cho, Kaiqiang Song, Xiaoyang Wang, Fei Liu, and Dong Yu. Toward unifying text segmentation and long document summarization. arXiv preprint arXiv:2210.16422, 2022. |
| [19] | Yang Liu, Chenguang Zhu, and Michael Zeng. End-to-end segmentation-based news summarization. arXiv preprint arXiv:2110.07850, 2021. |
| [20] | Qinglin Zhang, Qian Chen, Yali Li, Jiaqing Liu, and Wen Wang. Sequence model with self-adaptive sliding window for efficient spoken document segmentation. In 2021 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU), pages 411–418. IEEE, 2021. |
| [21] | Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirectional transformers for language understanding. In Proceedings of the 2019 conference of the North American chapter of the association for computational linguistics: human language technologies, volume 1 (long and short papers), pages 4171–4186, 2019. |
| [22] | Arihant Jain, Purav Aggarwal, and Anoop Saladi. Autochunker: Structured text chunking and its evaluation. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 6: Industry Track), pages 983–995, 2025. |
| [23] | Michael Günther, Isabelle Mohr, Daniel James Williams, Bo Wang, and Han Xiao. Late chunking: contextual chunk embeddings using long-context embedding models. arXiv preprint arXiv:2409.04701, 2024. |
| [24] | Omri Koshorek, Adir Cohen, Noam Mor, Michael Rotman, and Jonathan Berant. Text segmentation as a supervised learning task. In Proceedings of NAACL-HLT 2018, Volume 2 (Short Papers), pages 469–473, New Orleans, Louisiana, June 2018. |
| [25] | Tengchao Lv, Lei Cui, Momcilo Vasilijevic, and Furu Wei. Vt-ssum: A benchmark dataset for video transcript segmentation and summarization. arXiv preprint arXiv:2106.05606, 2021. |
| [26] | Haoqian Wu, Keyu Chen, Haozhe Liu, Mingchen Zhuge, Bing Li, Ruizhi Qiao, Xiujun Shu, Bei Gan, Liangsheng Xu, Bo Ren, et al. Newsnet: A novel dataset for hierarchical temporal segmentation. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 10669–10680, 2023. |
| [27] | Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and Christopher D. Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering. In Proceedings of EMNLP 2018, pages 2369–2380, Brussels, Belgium, October-November 2018. |
| [28] | Robert Friel, Masha Belyi, and Atindriyo Sanyal. Ragbench: Explainable benchmark for retrieval-augmented generation systems. arXiv preprint arXiv:2407.11005, 2024. |
| [29] | Zhishang Xiang, Chuanjie Wu, Qinggang Zhang, Shengyuan Chen, Zijin Hong, Xiao Huang, and Jinsong Su. When to use graphs in rag: A comprehensive analysis for graph retrieval-augmented generation. arXiv preprint arXiv:2506.05690, 2025. |
| [30] | Luyang Huang, Shuyang Cao, Nikolaus Parulian, Heng Ji, and Lu Wang. Efficient attentions for long document summarization. In Proceedings of NAACL-HLT 2021, pages 1419–1436, Online, June 2021. |
| [31] | DeepSeek-AI. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement learning, 2025. URL https://arxiv.org/abs/2501.12948. |
| [32] | Qwen Team. Qwen3 technical report, 2025. URL https://arxiv.org/abs/2505.09388. |
| [33] | Jianlyu Chen, Shitao Xiao, Peitian Zhang, Kun Luo, Defu Lian, and Zheng Liu. M3-embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation. In Findings of ACL 2024, pages 2318–2335, Bangkok, Thailand, August 2024. |
| [34] | Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. The llama 3 herd of models. arXiv e-prints, pages arXiv–2407, 2024. |

## Appendix A.1: Detail of LongBench
**Covers:** Appendix A.1 and Table A1

Table A1 caption verbatim: "RAG-pipeline evaluation on LongBench and each subset. The best result is in bold, and the sub-optimal result is in underlined. Qasper* is the subset of LongBench."

| Chunk Method | NarrativeQA | Qasper* | MFQA-en | MFQA-zh | HotpotQA | 2WikiM | MuSiQue | DuReader | Avg |
|---|---|---|---|---|---|---|---|---|---|
| Llama3.1-8B FC200 | 24.59 | 42.68 | 52.54 | 56.14 | 56.81 | 46.66 | 29.99 | 30.51 | 42.49 |
| Llama3.1-8B SC | 24.59 | 42.12 | 52.10 | 57.43 | 54.34 | 45.44 | 30.24 | 30.68 | 42.12 |
| Llama3.1-8B LC | 22.93 | 42.64 | 52.65 | 58.54 | 55.85 | 47.00 | 31.58 | 30.68 | 42.73 |
| Llama3.1-8B HC200 | 23.75 | 43.57 | 54.04 | 57.51 | 56.52 | 48.29 | 31.06 | 30.65 | 43.17 |
| Llama3.1-8B +AM (HC200+AM) | 24.46 | 43.85 | 52.10 | 56.65 | 57.27 | 46.24 | 31.82 | 30.84 | 42.90 |
| Qwen3-8B FC200 | 22.60 | 44.47 | 53.46 | 57.26 | 61.13 | 48.63 | 36.59 | 27.43 | 43.95 |
| Qwen3-8B SC | 24.73 | 43.69 | 52.83 | 58.66 | 56.22 | 46.77 | 37.83 | 27.59 | 43.54 |
| Qwen3-8B LC | 24.55 | 43.41 | 54.58 | 59.60 | 60.50 | 51.00 | 37.37 | 27.60 | 44.83 |
| Qwen3-8B HC200 | 21.96 | 42.38 | 51.23 | 58.47 | 62.84 | 49.57 | 38.03 | 26.74 | 43.90 |
| Qwen3-8B +AM (HC200+AM) | 21.79 | 46.37 | 52.81 | 58.86 | 61.94 | 47.17 | 39.09 | 27.28 | 44.41 |
| Qwen3-32B FC200 | 26.09 | 43.70 | 50.87 | 60.44 | 63.61 | 58.03 | 39.40 | 28.50 | 46.33 |
| Qwen3-32B SC | 26.19 | 43.47 | 49.54 | 61.63 | 61.37 | 58.13 | 40.65 | 29.34 | 46.29 |
| Qwen3-32B LC | 26.35 | 44.75 | 50.21 | 63.01 | 63.31 | 60.22 | 42.69 | 28.91 | 47.43 |
| Qwen3-32B HC200 | 27.01 | 44.44 | 49.69 | 62.16 | 61.85 | 61.24 | 38.54 | 28.54 | 46.71 |
| Qwen3-32B +AM (HC200+AM) | 26.97 | 44.49 | 50.28 | 60.47 | 61.67 | 62.37 | 40.80 | 28.29 | 46.92 |

Columns group NarrativeQA plus Qasper* under Single-Doc QA and MFQA-en, MFQA-zh, HotpotQA, 2WikiM, MuSiQue, DuReader under Multi-Doc QA.

## Appendix A.2: Evidence Recall under Different Token Budget
**Covers:** Appendix A.2 and Figure A1

- Retrieval context lengths from 2k to 4k (ticks at 2k, 2.5k, 3k, 3.5k, 4k) are tested, split into Llama3.1-8b (left, y-axis 55–80) and Qwen3-8b/32b (right, y-axis 55–80) panels.
- Legend entries: FC200, SC, LC, HC200, HC200+AM.
- Verbatim claim: "Compared with other chunking methods, the HC200+AM method always maintains the best performance."
- Figure caption verbatim: "Evidence recall metric across different token budget on HiCBench(T1)."

## Appendix A.3: Prompts — Segment Summarization
**Covers:** Appendix A.3, Listing A1

Verbatim prompt (Listing A1: Prompt for segment summarization):

> **Task:**
> "You are tasked with analyzing the provided document sections and their hierarchical structure. Your goal is to generate a concise and informative paragraph describing the content of each section and subsection."
> **Instructions:**
> "1. Each section or subsection is identified by a header in the format '=== SECTION xxx ===' (for example, '=== SECTION 1===', '=== SECTION 2.1===', etc.)."
> "2. For every section and subsection, write a brief, clear, and informative paragraph summarizing its content. Do not omit any section or subsection."
> "3. Present your output as a JSON object with the following structure: {'SECTION 1': 'description of section 1', 'SECTION 1.1': 'description of section 1.1', ..., 'SECTION n.m': 'description of section n.m'}."
> "4. Ensure that each key in the JSON object matches the exact section identifier (e.g., '"SECTION 2.1.3"'), and do not include any sections or subsections that are not present in the provided document fragment."
> "5. Do not add any commentary or explanation outside the JSON object."
> Plus a trailing "**Document Fragment:**" field for the input fragment.
