> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# QA and Retrieval Results
**In one sentence:** Using Llama-3.3-70B-Instruct as QA reader, HippoRAG 2 achieves the highest average QA F1 and the highest retrieval recall on most datasets, beating the strongest dense retriever NV-Embed-v2 by 9.5% F1 on 2Wiki and 3.1% on LV-Eval in QA and by 5.0% and 13.9% Recall@5 on MuSiQue and 2Wiki.
## Key points
- QA setup uses Llama-3.3-70B-Instruct as the QA reader, and HippoRAG 2 "achieves the highest average F1 score, demonstrating robustness across different settings."
- Large embedding models outperform smaller ones, with NV-Embed-v2 (7B) scoring 6.6% higher on average than GTR (T5-base).
- Structure-augmented RAG methods have lower computational costs but "excel mainly in simple QA while struggling in complex cases."
- HippoRAG 2 outperforms NV-Embed-v2 by 9.5% F1 on 2Wiki and by 3.1% F1 on the challenging LV-Eval dataset.
- Extended QA in Table 8 (Appendix C, EM and F1 with Llama or GPT-4o-mini, with extractor or triple filter) shows GPT-4o-mini follows Llama's trend, with NV-Embed-v2 outperforming structure-augmented methods except HippoRAG in multi-hop QA, while HippoRAG 2 outperforms all other methods across nearly all settings.
- In retrieval (Table 3), large 7B embedding models beat classic smaller LM-based models like Contriever and GTR by at least 9.8% higher F1.
- Reproducing HippoRAG with Llama-3.3-70B-Instruct and NV-Embed-v2 gives only minimal gains (+1.3% F1 over the original paper); it achieves the highest Recall@5 on PopQA but generally lags behind recent dense retrievers and HippoRAG 2.
- HippoRAG 2 achieves the highest recall scores across most datasets, with +5.0% Recall@5 on MuSiQue and +13.9% Recall@5 on 2Wiki compared to NV-Embed-v2.
---
## QA performance (Table 2)
**Covers:** QA Performance section, Table 2 and Table 8 note

Table 2 presents QA performance of various retrievers across multiple RAG benchmarks using Llama-3.3-70B-Instruct as the QA reader. Key reported numbers:

| Comparison | Result |
|---|---|
| NV-Embed-v2 (7B) vs GTR (T5-base) | +6.6% higher on average |
| HippoRAG 2 vs NV-Embed-v2 on 2Wiki | +9.5% F1 |
| HippoRAG 2 vs NV-Embed-v2 on LV-Eval | +3.1% F1 |

Verbatim claims from the chunk:
- "HippoRAG 2 achieves the highest average F1 score, demonstrating robustness across different settings."
- "Large embedding models outperform smaller ones"
- "These models also surpass structure-augmented RAG methods with lower computational costs but excel mainly in simple QA while struggling in complex cases."
- "Compared to HippoRAG, HippoRAG 2 shows even greater improvements, validating its neuropsychology-inspired approach."
- "These results highlight HippoRAG 2 as a state-of-the-art RAG system that enhances both retrieval and QA performance while being effectively powered by an open-source model."

Additional QA results: "Table 8 in Appendix C presents additional QA results (EM and F1) using Llama or GPT-4o-mini as the QA reader, along with an extractor or triple filter. GPT-4o-mini follows Llama's trend, with NV-Embed-v2 outperforming structure-augmented methods in most cases, except for HippoRAG in multi-hop QA. HippoRAG 2 consistently outperforms all other methods across nearly all settings."

## Retrieval performance (Table 3)
**Covers:** Retrieval Performance section, Table 3, Appendix F cost pointer

Retrieval results are reported for datasets with supporting passage annotations and models that explicitly retrieve passages (Table 3):

| Comparison | Result |
|---|---|
| Large 7B embedding models vs Contriever / GTR | at least +9.8% higher F1 |
| HippoRAG reproduction (Llama-3.3-70B-Instruct + NV-Embed-v2) vs original HippoRAG paper | only +1.3% F1 |
| HippoRAG 2 vs NV-Embed-v2 on MuSiQue Recall@5 | +5.0% |
| HippoRAG 2 vs NV-Embed-v2 on 2Wiki Recall@5 | +13.9% |

Verbatim claims from the chunk:
- "HippoRAG excels in entity-centric retrieval, achieving the highest recall@5 on PopQA, it generally lags behind recent dense retrievers and HippoRAG 2."
- "HippoRAG 2 achieves the highest recall scores across most datasets."

Cost note: comparison "of the computational resources (tokens, time and memory) required for each method can be found in Appendix F."
