[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Participant Systems Overview
**In one sentence:** Table 2 overviews 12 teams' methods, LLMs/embeddings used, and rankings across all-subjects, tib-core, and qualitative evaluations, with detail fragments on contrastive retriever fine-tuning and the Jim, LA²I²F, and last_minute systems.
## Key points
- Annif used LLM-based synthetic data generation plus XMTC traditional classifier ensemble with Llama-3.1-8B-Instruct, ranking 1st all-subjects, 2nd tib-core, 4th qualitative.
- DNB-AI used few-shot prompting to an LLM ensemble of seven models (Llama-3.2-3B-Instruct, Llama-3.1-70B-Instruct, Mistral-7B-v0.1, Mixtral-8x7B-Instruct-v0.1, OpenHermes-2.5-Mistral-7B, Teuken-7B-instruct-research-v0.4, Llama-3.1-8B-Instruct), ranking 4th all-subjects, N/A tib-core, 1st qualitative.
- DUTIR831 used synthetic data generation, GND knowledge distillation, and supervised finetuning with Qwen2.5-72B-Instruct, ranking 2nd all-subjects, 4th tib-core, 2nd qualitative.
- RUC Team retrieved pre-indexed similar records and used their subject tags as candidates with Arctic-Embed 2.0, Llama-8B, and ChatGLM 4 (130B), ranking 3rd all-subjects, 1st tib-core, 3rd qualitative.
- Jim used a BERT model ensemble (German cased/uncased, multilingual, ModernBERT base) finetuned on TIBKAT and GND data, ranking 7th all-subjects, N/A tib-core, 5th qualitative.
- LA²I²F transferred concepts from similar documents plus concept similarity to target using Llama-3.1-8B as baseline and all-mpnet-base-v2 Sentence Transformer, ranking 6th all-subjects, 3rd tib-core, 8th qualitative.
- TartuNLP used bi-encoder candidate retrieval plus finetuned cross-encoder re-ranking with multilingual-e5-large-instruct and mdeberta-v3-base, ranking 8th all-subjects, 7th tib-core, 7th qualitative.
- Homa, last_minute, NBF, silp_nlp, and YNU-HPCC cover RAG-based ranking, rank-rerank-refine, finetuned embeddings, and sentence-transformer similarity with ranks ranging from 9th–11th all-subjects and 6th–12th qualitative as listed in Table 2.
---
## Table 2: Teams, methods, LLMs used, and rankings
**Covers:** participant systems overview: teams, methods, LLMs used, and rankings table

| Team | Method | LLMs Used | Ranking |
| --- | --- | --- | --- |
| Annif | LLM-based synthetic data generation and XMTC traditional classifier models ensemble | Llama-3.1-8B-Instruct | 1st all-subjects, 2nd tib-core, 4th qualitative |
| DNB-AI | Few-shot prompting to an LLM ensemble | Llama-3.2-3B-Instruct, Llama-3.1-70B-Instruct, Mistral-7B-v0.1, Mixtral-8x7B-Instruct-v0.1, OpenHermes-2.5-Mistral-7B, Teuken-7B-instruct-research-v0.4, LLama-3.1-8B-Instruct | 4th all-subjects, N/A tib-core, 1st qualitative |
| DUTIR831 | Synthetic data generation, GND knowledge distillation, and supervised finetuning | Qwen2.5-72B-Instruct | 2nd all-subjects, 4th tib-core, 2nd qualitative |
| Homa | RAG-based ranking and retriever fine-tuning | Qwen2.5-0.5B | N/A all-subjects, 10th tib-core, 10th qualitative |
| Jim | BERT model ensemble | German BERT cased/uncased, Multilingual, ModernBERT base | 7th all-subjects, N/A tib-core, 5th qualitative |
| LA²I²F | Transfer of concepts from similar documents to target and concept similarity to target document | Llama-3.1-8B as baseline, all-mpnet-base-v2 Sentence Transformer | 6th all-subjects, 3rd tib-core, 8th qualitative |
| last_minute | Subjects are ranked, then re-ranked with embeddings, and refined with an LLM | stella-en-400M-v5, granite-embedding-125m-english, Llama-3.2-1B | N/A all-subjects, 9th tib-core, 11th qualitative |
| NBF | Finetuned embeddings using Burst Attention and multi-layer perceptron | all-mpnet-base-v2, german-roberta | 9th all-subjects, N/A tib-core, 9th qualitative |
| RUC Team | Retrieves pre-indexed similar records and uses their subject tags as candidates | Arctic-Embed 2.0, Llama-8B, ChatGLM 4 (130B) | 3rd all-subjects, 1st tib-core, 3rd qualitative |
| silp_nlp | Multilingual sentence transformer-based embedding similarity | jina-embeddings-v3-559M, distiluse-base-multilingual-cased-v2 | 11th all-subjects, 6th tib-core, N/A qualitative |
| TartuNLP | Bi-encoder candidate subject retrieval, and finetuned cross-encoder re-ranking model | multilingual-e5-large-instruct, mdeberta-v3-base | 8th all-subjects, 7th tib-core, 7th qualitative |
| YNU-HPCC | Combines Sentence-BERT with contrastive learning | distilroberta, minilm, mpnet | 10th all-subjects, 8th tib-core, 12th qualitative |

> "Table 2: Overview of teams, methods, LLMs used, and rankings from quantitative scores over the two dataset collections and from the qualitative evaluations. The full leaderboard is released on our shared task website."

## Fine-tuning with contrastive learning (fragment)
**Covers:** RAG-based ranking framework fragment, retriever fine-tuning

- "Fine-Tuning with Contrastive Learning – The retriever is fine-tuned using contrastive learning, training on positive and negative record-subject pairs to improve distinction between relevant and irrelevant subjects."

## Jim (Hahn, 2025) method steps
**Covers:** Jim system: multilingual BERT ensemble, finetuning, ensemble inference

- "1) Multilingual BERT Ensemble – The system uses an ensemble of four BERT models (two multilingual m1 & m2, one German-only, one English-only)."
- "2) Fine-Tuning on TIBKAT and GND Data – The models are finetuned on TIBKAT records paired with GND subject labels, leveraging the AutoTrain framework (Thakur, 2024) for efficient optimization."
- "3) Ensemble-Based Inference – Subject predictions are ranked by summing confidence scores across models."

## LA²I²F (Salfinger et al., 2025) method steps
**Covers:** LA²I²F analogical + ontological reasoning

- "1) Embedding-Based Retrieval – MPNet sentence embeddings (Reimers and Gurevych, 2019) are used to represent documents and GND subjects in a shared vector space, enabling similarity-based matching."
- "2) Analogical Reasoning for Subject Transfer – The system identifies semantically similar training documents and transfers their human-assigned subject labels to the target document."
- "3) Ontology-Based Subject Matching – GND subjects are embedded and matched to documents based on semantic closeness, retrieving the most conceptually relevant subjects."
- "4) Final Fusion and Re-Ranking – Predictions from both methods are merged and ranked by similarity, ensuring complementary information is integrated."
- The chunk describes this as combining "ontology concepts (ontological reasoning)" and analogical transfer "for optimal subject tagging."

## last_minute (Sarlak and Ansari, 2025) approach
**Covers:** last_minute rank, rerank, and refine approach

- "The system followed a rank, rerank, and refine approach using contextual vector embeddings stored in the" [chunk truncates here].
