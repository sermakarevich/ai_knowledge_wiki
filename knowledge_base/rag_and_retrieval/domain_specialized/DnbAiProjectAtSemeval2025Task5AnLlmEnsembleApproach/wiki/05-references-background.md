> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Background: Automated Subject Indexing Literature
**In one sentence:** This chunk is a bibliography segment listing prior work on automated subject indexing, extreme multi-label classification, LLM ensembles and retrieval, plus Appendix Table 4 of prompt-sampling configurations and the verbatim complete-stage instruction.
## Key points
- The chunk opens with the citation Koraljka Golub. 2021. Automated subject indexing: An overview. Cataloging & Classification Quarterly, 59(8):702–719.
- It lists subject-indexing background works including Olena Medelyan. 2009. Human-competitive automatic topic indexing (Ph.D. thesis, University of Waikato), Osma Suominen. 2019. Annif (LIBER Quarterly 29(1):1–25), and Toepfer and Seifert. 2020. Fusion architectures under concept drift (IJDL 21(2):169–189).
- It lists extreme multi-label classification works including Khandagale et al. 2020. Bonsai (Machine Learning 109(11):2099–2119) and Zhu and Zamani. 2024. ICXML (arXiv:2311.09649).
- It lists LLM-ensemble and ranking works including Jiang et al. 2023b. LLM-Blender (ACL 2023, pp. 14165–14178), Lu et al. 2023. Routing to the expert, Wang et al. 2023. Fusing models with complementary expertise, and Tekin et al. 2024. LLM-Topla.
- It lists retrieval and infrastructure works including Robertson and Zaragoza. 2009. BM25 and beyond (FnTIR 3(4):333–389), Malkov and Yashunin. 2016. HNSW (TPAMI 42:824–836), Kwon et al. 2023. PagedAttention, and DVC (2025).
- Appendix Table 4 defines 15 prompt-sampling configurations varying Language (German/English/Mixed), Nexamples (8 or 12), Nlabels (random, 1–2, 5–10), and Simlemma (random, 0.7–1, 0–0.3).
- The verbatim complete-stage instruction is bilingual German/English, telling the assistant to reply with keywords (Schlagwörtern) to the user's text.
---
## Bibliography entries
The chunk contains only citation text, with no claims, results, or argument beyond the references themselves. Verbatim entries present:

- Koraljka Golub. 2021. Automated subject indexing: An overview. Cataloging & Classification Quarterly, 59(8):702–719.
- Aaron Grattafiori et al. 2024. The llama 3 herd of models.
- Bairu Hou, Joe O'Connor, Jacob Andreas, Shiyu Chang, and Yang Zhang. 2023. Promptboosting: Black-box text classification with ten forward passes. In ICML, pages 13309–13324. PMLR.
- Albert Q. Jiang et al. 2023a. Mistral 7b.
- Albert Q. Jiang et al. 2024. Mistral of experts.
- Dongfu Jiang, Xiang Ren, and Bill Yuchen Lin. 2023b. LLM-blender: Ensembling large language models with pairwise ranking and generative fusion. In Proc. 61st ACL (Vol. 1: Long Papers), pages 14165–14178, Toronto, Canada.
- Sujay Khandagale, Han Xiao, and Rohit Babbar. 2020. Bonsai: diverse and shallow trees for extreme multi-label classification. Machine Learning, 109(11):2099–2119.
- Olena Medelyan. 2009. Human-competitive automatic topic indexing. Ph.D. thesis, The University of Waikato, New Zealand.
- Rajvardhan Patil and Venkat Gudivada. 2024. A review of current trends, techniques, and challenges in large language models (llms). Applied Sciences, 14(5).
- Youri Peskine et al. 2023. Definitions matter: Guiding gpt for multi-label classification. In Findings of EMNLP 2023, pages 4054–4063, Singapore.
- Silviu Pitis et al. 2023. Boosted prompt ensembles for large language models. arXiv:2304.05970.
- Stephen Robertson and Hugo Zaragoza. 2009. The probabilistic relevance framework: Bm25 and beyond. Foundations and Trends in Information Retrieval, 3(4):333–389.
- Osma Suominen. 2019. Annif: Diy automated subject indexing using multiple algorithms. LIBER Quarterly 29(1):1–25.
- Selim Furkan Tekin et al. 2024. Llm-topla: Efficient llm ensemble by maximising diversity.
- Martin Toepfer and Christin Seifert. 2020. Fusion architectures for automatic subject indexing under concept drift: Analysis and empirical results on short texts. IJDL, 21(2):169–189.
- Fouad Trad and Ali Chehab. 2024. To ensemble or not: Assessing majority voting strategies for phishing detection with LLMs. arXiv:2412.00166.
- Fanqi Wan et al. 2024. Knowledge fusion of large language models. arXiv:2401.10491.
- Hongyi Wang et al. 2023. Fusing models with complementary expertise. arXiv:2310.01542.
- Jingfeng Yang et al. 2024. Harnessing the power of llms in practice: A survey on chatgpt and beyond. ACM TKDD, 18(6).
- Wayne Xin Zhao et al. 2023. A survey of large language models. arXiv:2303.18223.
- Woosuk Kwon et al. 2023. Efficient memory management for large language model serving with pagedattention. In Proc. ACM SIGOPS 29th SOSP.
- Wanhae Lee et al. 2023. Toward keyword generation through large language models. In Companion Proc. IUI '23, pages 37–40.
- Keming Lu et al. 2023. Routing to the expert: Efficient reward-guided ensemble of large language models.
- Yu A. Malkov and D. A. Yashunin. 2016. Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs. IEEE TPAMI, 42:824–836.
- Reza Yousefi Maragheh et al. 2023. Llm-take: Theme-aware keyword extraction using large language models. In 2023 IEEE BigData, pages 4318–4324.
- DVC team. 2025. Dvc: Data version control - git for data & models.
- Yaxin Zhu and Hamed Zamani. 2024. Icxml: An in-context learning framework for zero-shot extreme multi-label classification. arXiv:2311.09649.

## Appendix Table 4 — Prompt sampling overview
Table 4 as printed in the chunk:

| # | Language | Nexamples | Nlabels | Simlemma |
|---|----------|-----------|---------|----------|
| 1 | German | 8 | random | random |
| 2 | German | 8 | random | random |
| 3 | German | 8 | random | random |
| 4 | German | 8 | random | random |
| 5 | German | 8 | random | random |
| 6 | English | 8 | random | random |
| 7 | English | 8 | random | random |
| 8 | English | 12 | random | random |
| 9 | Mixed | 8 | random | random |
| 10 | Mixed | 8 | random | random |
| 11 | Mixed | 12 | random | random |
| 12 | German | 8 | 1-2 | 0.7-1 |
| 13 | German | 8 | 1-2 | 0-0.3 |
| 14 | German | 8 | 5-10 | 0.7-1 |
| 15 | German | 8 | 5-10 | 0-0.3 |

Caption in chunk: Table 4: Prompt sampling overview.

## Appendix A.1.2 — Instruction for complete
Verbatim instruction quoted in the chunk under heading A.1.2 Instruction for complete, introduced by the line "The instruction we used for the complete-stage:":

> Dies ist eine Unterhaltung zwischen einem intelligenten, hilfsbereitem KI-Assistenten und einem Nutzer. Der Assistent antwortet mit Schlagwörtern auf den Text des Nutzers.
> This is a conversation between an intelligent, helpful AI-assistant and a user. The assistant replies with keywords to the text entered by the user.

**Covers:** chunk 05-koraljka-golub-2021-automated-subject-indexing (references list + Appendix Table 4 prompt-sampling overview + A.1.2 complete-stage instruction)
