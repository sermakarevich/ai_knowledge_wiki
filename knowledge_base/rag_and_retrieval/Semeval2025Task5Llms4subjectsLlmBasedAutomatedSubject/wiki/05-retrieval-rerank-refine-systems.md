[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval, Rerank and Refine Systems
**In one sentence:** This chunk describes retrieval-centric systems that combine finetuned multilingual embeddings with Milvus/Faiss vector search, cross-encoder or Burst-Attention reranking, and LLM filtering, plus a cross-team synthesis of winning strategies.
## Key points
- One system uses Milvus vector database retrieval in three steps: finetuned stella-en-400M-v5 with Multiple Negatives Ranking Loss, granite-embedding-125m cross-encoder reranking of the top 100, and Llama-3.2-1B prompt-based filtering to the top 50.
- One system uses JinaAi/jina-embeddings-v3, a multilingual model supporting 89 languages, for English and German text with cosine similarity, reporting superior results over distiluse sentence transformers.
- NBF introduces Burst Attention, treating each embedding dimension as a token to capture inter-dimensional dependencies, trained with margin-based ranking loss plus an MLP refinement and top-k cosine-similarity search.
- RUC Team prioritizes accuracy, speed, and scalability over heavy LLM inference with Arctic-Embed 2.0 cross-lingual embeddings, Faiss inner-product nearest-neighbor search, and reranking by document similarity, term position, and title/abstract occurrence.
- TartuNLP retrieves a coarse candidate set with multilingual-e5-large-instruct bi-encoder then refines with a finetuned mdeberta-v3-base cross-encoder, nearly doubling recall versus the bi-encoder alone.
- YNU-HPCC finetunes multilingual sentence-BERT models (paraphrase-multilingual-MiniLM, -mpnet, mpnet-base) with contrastive loss and tests Balanced Positive-Negative Sampling via multi-label versus 1:1 single-label sampling.
- Leading teams Annif, DNB-AI, DUTIR831, RUC Team, and Jim shared three strategies — model ensembles, synthetic training data generation, and multilingual language models — while DUTIR831 and RUC Team used very large LLMs (Qwen2.5-72B-Instruct and ChatGLM 4 at 130B) versus 8B or fewer elsewhere.
---
## Milvus three-stage retrieve, rerank, refine
**Covers:** chunk sec. 5: Milvus vector database for efficient retrieval

- Pipeline quoted from chunk: `1) Finetuned Embedding Model – The stella-en-400M-v5 model (Zhang et al., 2024) is finetuned on the training data with Multiple Negatives Ranking Loss (Henderson et al., 2017).`
- `2) Re-Ranking with a Cross-Encoder Model – A granite-embedding-125m model (Granite Embedding Team, 2024) re-ranks the top 100 retrieved subject tags from the prior step, refining predictions before LLM processing.`
- `3) LLM Refinement – The Llama-3.2-1B LLM (2024) evaluates and selects the top 50 most relevant subject tags from the re-ranked list using prompt-based filtering.`

## JinaAi embeddings system
**Covers:** chunk passage on cosine similarity and JinaAi

- Retrieval is `on cosine similarity`.
- Model: `JinaAi/jina-embeddings-v3 (Sturua et al., 2024), a novel multilingual model supporting 89 languages, to process both en and de text.`
- Comparison claim: `Performance was compared against distiluse sentence transformers, with JinaAi embeddings achieving superior results.`

## NBF — Burst Attention
**Covers:** chunk sec. 8. NBF (Islam et al., 2025)

- Contribution: `The system introduces the use of Burst Attention (Sun et al., 2024), a lightweight self-attention mechanism that treats each embedding dimension as a token, capturing inter-dimensional dependencies to enhance subject retrieval.`
- Step 1: `Sentence Transformer Embeddings (2019): Articles and GND subjects are embedded using all-mpnet-base-v2 for en and german-roberta-sentence-transformer-v2 for de, aligning them in a shared space.`
- Step 2: `Margin-Based Retrieval with BurstAttention: The model is trained with a margin-based ranking loss, leveraging BurstAttention to refine embeddings by bringing relevant subjects closer and pushing irrelevant ones away.`
- Step 3: `Feed-Forward MLP for Refinement: A multi-layer perceptron (MLP) further refines embeddings to improve subject retrieval accuracy.`
- Step 4: `Top-k Search: At inference, cosine similarity between article and subject embeddings is computed, selecting the top-k closest subjects as final predictions.`

## RUC Team — Arctic-Embed plus Faiss
**Covers:** chunk sec. 9. RUC Team (Tian et al., 2025a)

- Framing: `used a retrieval-based method, prioritizing accuracy, speed, and scalability over heavy LLM inference.`
- Step 1: `Cross-Lingual Embeddings for Retrieval – Uses Arctic-Embed 2.0 (Yu et al., 2024), a multilingual embedding model, to match documents across English and German in a shared semantic space.`
- Step 2: `Vector-Based Nearest Neighbor Search – Computes inner product similarities between document embeddings using Faiss indexing to efficiently retrieve the most relevant records.`
- Step 3: `Ranking Relevant Subject Terms – Merges and re-ranks candidate subjects based on document similarity, term position, and term occurrence in the title/abstract.`

## silp_nlp
**Covers:** chunk sec. 10. silp_nlp (Singh et al., 2025)

- `This system utilizes sentence transformer embeddings (2019) for titles and abstracts, retrieving subjects based` [sentence truncated in chunk].

## TartuNLP — bi-encoder plus cross-encoder
**Covers:** chunk sec. 11. TartuNLP (Dorkin and Sirts, 2025)

- `The system first retrieves a coarse set of candidate subjects using a bi-encoder, viz. multilingual-e5-large-instruct (Wang et al., 2024), then refines the selection with a cross-encoder re-ranking model, viz. mdeberta-v3-base model (He et al.), finetuned on the task dataset.`
- Key insight: `the two-stage approach nearly doubles recall compared to using the bi-encoder alone, confirming the cross-encoder re-ranking's impact on performance.`

## YNU-HPCC — finetuned multilingual sentence-BERT
**Covers:** chunk sec. 12. YNU-HPCC (Mao et al., 2025)

- `The system fine-tuned multilingual sentence-BERT models, such as paraphrase-multilingual-MiniLM, -mpnet, and mpnet-base, using contrastive loss, to improve semantic alignment between the records and subjects.`
- Sampling: `Key was their Balanced Positive-Negative Sampling – Two strategies were tested: multi-label sampling, aggregating all true labels per document, and single-label sampling, constructing 1:1 positive-negative pairs to improve classification.`

## Cross-team synthesis
**Covers:** chunk review paragraph on 12 submissions

- `A review of the 12 submissions revealed unique methodological contributions, including Burst Attention (Islam et al., 2025), analogical/ontological reasoning (Salfinger et al., 2025), the use of toolkits like Annif (2022) (Suominen et al., 2025) and OntoAligner (2025) (Bayrami Asl Tekanlou et al., 2025), and multi-stage prompt engineering.`
- `Some teams (Tian et al., 2025a; Singh et al., 2025) also evaluated newer embedding models such as Arctic-Embed and JinAI.`
- `As shown in Table 2, top-performing systems went beyond standard sentence transformer embeddings (2019).`
- Shared winning strategies: `Key strategies among the leading teams—Annif (Suominen et al., 2025), DNB-AI (Kluge and Kähler, 2025), DUTIR831 (Tian et al., 2025b), RUC Team (Tian et al., 2025a), and Jim (Hahn, 2025)—included: (1) model ensembles, (2) synthetic training data generation, and (3) multilingual language models, the latter being common across submissions.`
- Scale contrast: `Notably, DUTIR831 and RUC Team deployed very large LLMs—Qwen2.5-72B-Instruct and ChatGLM 4 (130B)—while others used models with 8B or fewer parameters.`

## Leaderboard table present in chunk
**Covers:** chunk Table 3 and Figure 1–2 captions as printed

| Team Name (all-subjects side) | P@5 | R@5 | P@10 | R@10 | Ov. R@k |
| --- | --- | --- | --- | --- | --- |
| Annif | 0.26 | 0.49 | 0.16 | 0.57 | 0.63 |
| DUTIR831 | 0.26 | 0.48 | 0.15 | 0.56 | 0.6 |
| RUC Team | 0.23 | 0.44 | 0.14 | 0.52 | 0.59 |
| DNB-AI | 0.25 | 0.47 | 0.15 | 0.54 | 0.56 |
| icip | 0.2 | 0.39 | 0.12 | 0.46 | 0.53 |
| LA2 I2 F | 0.17 | 0.34 | 0.11 | 0.41 | 0.48 |
| Jim | 0.18 | 0.34 | 0.11 | 0.41 | 0.47 |
| TartuNLP | 0.13 | 0.27 | 0.08 | 0.33 | 0.38 |
| NBF | 0.08 | 0.17 | 0.06 | 0.23 | 0.32 |
| YNU-HPCC | 0.04 | 0.09 | 0.03 | 0.12 | 0.17 |

| Team Name (tib-core side) | P@5 | R@5 | P@10 | R@10 | Ov. R@k |
| --- | --- | --- | --- | --- | --- |
| RUC Team | 0.25 | 0.48 | 0.16 | 0.57 | 0.66 |
| Annif | 0.23 | 0.48 | 0.14 | 0.54 | 0.59 |
| LA2 I2 F | 0.2 | 0.41 | 0.13 | 0.49 | 0.58 |
| DUTIR831 | 0.23 | 0.49 | 0.13 | 0.54 | 0.56 |
| icip | 0.17 | 0.37 | 0.1 | 0.44 | 0.5 |
| silp_nlp | 0.16 | 0.34 | 0.11 | 0.42 | 0.49 |
| TartuNLP | 0.14 | 0.3 | 0.09 | 0.36 | 0.4 |
| YNU-HPCC | 0.05 | 0.12 | 0.03 | 0.16 | 0.23 |

- Table note in chunk: `Table 3: Quantitative performance comparisons for all-subjects and tib-core datasets. The 'Ov. R@k' column represents the average recall across k = 5, 10, ..., 45, 50.`
- Figure captions in chunk: `Figure 1: K@5 Results on the record type ablation. A - article, B - book, C - conference, R - report, and T - thesis.` and `Figure 2: K@5 Results on the language ablation.`

**Covers:** chunk 05-5-milvus-vector-database-for-efficient.md, systems 5/NBF/RUC Team/silp_nlp/TartuNLP/YNU-HPCC plus cross-team synthesis and Table 3 as printed
