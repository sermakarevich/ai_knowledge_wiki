[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Medicine Domain Results — Highest Baseline, Modest Gains
**In one sentence:** Medicine shows only modest improvement (+1.9%) despite the highest baseline retrieval performance (R@5: 0.906) because its comprehensive, well-structured, terminology-consistent articles with high chunk density (50.9 chunks/article) already favor naive vector retrieval, while the surrounding generation and retrieval module analyses show gains are driven by LLM scoring, domain-general vector retrieval plus density-matched reranking, and enrichment rather than compression.
## Key points
- Medicine has the highest baseline retrieval performance (R@5: 0.906) but only modest improvement (+1.9%), indicating the naive RAG baseline was already performing reasonably well.
- Wikipedia medical articles are comprehensive and well-structured with consistent patterns (symptoms, causes, diagnosis, treatment) and standardized terminology, giving high information density (50.9 chunks/article).
- Medicine's high chunk density necessitated sophisticated reranking via hybrid_rerank to process large candidate sets and identify the most relevant passages.
- Generation gains are driven by enhanced LLM scoring rather than semantic similarity: Mathematics +7.5% LLM score (41% long-answer), Computer Science +3.1%, while high-interpretation datasets show smaller gains (Medicine +5.3%, Finance +2.3%, Law +3.7%).
- Across all domains vector_retrieval dominates as retriever; multi_query expansion appears in 4/6 datasets but is omitted in Medicine and Defense Industry (50.9 and 50.6 chunks/article), where expansion adds noise or diminishing returns.
- Reranking is essential everywhere: cross_encoder for lower-density datasets (Finance: 43.5, Law: 37.3 chunks/article) versus hybrid_rerank for higher-density datasets (Medicine: 50.9, Defense Industry: 50.6 chunks/article).
- Passage compression was never selected, reflection_revising was selected across all domains, and long_context_reorder appears where chunk density or tokens/chunk are high (Medicine: 50.9 chunks/article; 190.3 tokens/chunk).
---
## Medicine baseline and article structure
**Covers:** chunk opening, Medicine baseline paragraph

Medicine, despite having the highest baseline retrieval performance (R@5: 0.906), shows more modest improvements (+1.9%), "suggesting that the naive RAG baseline was already performing reasonably well."

Wikipedia medical articles are described as "typically comprehensive and well-structured, following consistent organizational patterns (e.g., symptoms, causes, diagnosis, treatment) with standardized medical terminology."

This high information density (50.9 chunks/article) and terminological consistency means "even simple vector retrieval performs well." The high chunk density "necessitated sophisticated reranking strategies (hybrid_rerank) to efficiently process large candidate sets and identify the most relevant passages among many potentially relevant sections."

## 5.3 Generation Performance Analysis
**Covers:** §5.3, Table 5 reference

"The generation metrics reveal that improvements are primarily driven by enhanced LLM scoring rather than semantic similarity, as shown in Table 5."

Mathematics demonstrates the most significant LLM score improvement (+7.5%), which "directly correlates with its high proportion of long-answer questions (41%)." The combination of contextual_chunk_headers and long_context_reorder prompt maker "proved particularly effective for mathematical encyclopedia articles."

Wikipedia mathematics articles "often explain concepts through hierarchical relationships (e.g., how a theorem relates to lemmas, corollaries, and applications), and contextual chunk headers help preserve these conceptual dependencies when chunks are retrieved separately," which is "crucial for generating coherent explanations that connect abstract definitions to their properties and applications."

Computer Science shows strong LLM score gains (+3.1%), also benefiting from contextual augmentation through prev_next_augmenter: Wikipedia Computer Science articles "often explain concepts sequentially (e.g., describing an algorithm's steps, or explaining how data structures work through examples), making contiguous context particularly valuable for maintaining logical flow in generated explanations."

Conversely, datasets with high interpretation question ratios — Medicine: 53%, Finance: 51%, Law: 49% — show smaller LLM score improvements (+5.3%, +2.3%, +3.7% respectively), "suggesting that current RAG optimization techniques are less effective for questions requiring inferential reasoning beyond direct information retrieval."

## 5.4 Retrieval Module Analysis
**Covers:** §5.4, Table 6

"The retrieval phase in our modular pipeline comprises five stages: Pre-Embedding, Query Expansion, Retrieval, Reranking, and Passage Filtering."

Table 6 — Best-performing retrieval-side module combinations discovered by RAGSmith for each dataset ("–" indicates the module was not applied):

| Dataset | Pre-Embedding | Query Expansion | Retrieval | Rerank | Passage Filter |
|---|---|---|---|---|---|
| Finance | – | multi_query | vector_retrieval | cross_encoder | similarity_threshold |
| Law | – | multi_query | vector_retrieval | cross_encoder | similarity_threshold |
| Mathematics | contextual_chunk_headers | multi_query | vector_retrieval | hybrid_rerank | similarity_threshold |
| Medicine | – | – | vector_retrieval | hybrid_rerank | similarity_threshold |
| Defense Industry | – | – | vector_retrieval | hybrid_rerank | simple_threshold |
| Computer Science | – | multi_query | vector_retrieval | hybrid_rerank | similarity_threshold |

"Across all domains, vector_retrieval emerged as the dominant retriever," reflecting "its balanced performance between semantic precision and contextual coherence, suggesting that its embedding granularity generalizes effectively across domains with varying lexical overlap and content densities."

"The prevalence of multi-query expansion in four out of six datasets (Finance, Law, Mathematics, Computer Science) confirms its role in enhancing recall through semantic diversification." Medicine and Defense Industry omit query expansion, "which correlates with their high chunk densities (50.9 and 50.6 chunks/article respectively) — with more chunks already available, exhaustive query expansion may introduce diminishing returns or noise."

"Other query expansion modules such as decomposition and step-back prompting were consistently pruned during evolution, suggesting they suffer from overly restrictive assumptions about query structure that limit their generalizability."

"The pre-embedding stage, utilized only in Mathematics through contextual_chunk_headers, proved advantageous for this domain where Wikipedia articles are organized hierarchically," e.g. "a calculus article moving from definitions to theorems to examples," helping "maintain these conceptual relationships during retrieval" and aligning with Mathematics having the highest proportion of long-answer questions (41%).

"Reranking proved essential across all domains, with cross_encoder selected for lower-density datasets (Finance: 43.5, Law: 37.3 chunks/article) and hybrid_rerank (hybrid reranker) for higher-density datasets (Medicine: 50.9, Defense Industry: 50.6 chunks/article)." This reflects "a trade-off: cross-encoders provide more thorough evaluation suitable when candidate sets are smaller, while parallel hybrid reranking maintains competitive performance when processing larger candidate sets."

## 5.5 Generation Module Analysis
**Covers:** §5.5, Table 7

"Following retrieval, generation involves Passage Augmentation, Passage Compression, Prompt Making, and Post-Generation phases."

Table 7 — Best-performing generation-side module combinations ("–" indicates the module was not applied):

| Dataset | Passage Augment | Passage Compression | Prompt Maker | Post-Generation |
|---|---|---|---|---|
| Finance | prev_next_augmenter | – | – | reflection_revising |
| Law | relevant_segment_extractor | – | long_context_reorder | reflection_revising |
| Mathematics | prev_next_augmenter | – | long_context_reorder | reflection_revising |
| Medicine | prev_next_augmenter | – | long_context_reorder | reflection_revising |
| Defense Industry | relevant_segment_extractor | – | long_context_reorder | reflection_revising |
| Computer Science | prev_next_augmenter | – | – | reflection_revising |

"The selection of reflection_revising across all domains highlights its general utility in improving factual consistency and narrative coherence through iterative self-refinement," acting as "a dynamic correction mechanism, proving particularly effective for long-answer questions."

"Notably, passage compression was never selected by the evolutionary search, implying that compression-induced information loss outweighed any gain in input efficiency." This "demonstrates that the genetic algorithm correctly learned to prune ineffective design branches, and suggests that for current LLM context window sizes, information enrichment strategies are more valuable than reduction techniques."

"The choice between prev_next_augmenter (4 datasets) and relevant_segment_extractor (2 datasets) reflects different needs for contextual window flexibility." Fixed-window prev_next_augmenter dominates where "Wikipedia articles have relatively uniform information density and consistent chunk relevance patterns: Mathematics (where related concepts are typically adjacent), Medicine (standardized article structures), Computer Science (sequential explanations), and Finance (connected economic principles)."

"Conversely, adaptive-window extraction (relevant_segment_extractor) proves beneficial in Law and Defense Industry, where Wikipedia articles exhibit variable information density," e.g. "lengthy historical sections followed by brief but crucial legal provisions" or "extensive operational history but concise technical specifications," allowing the system to "dynamically adjust the context window size based on where relevant information is concentrated, rather than using a fixed window that might include irrelevant sections or miss relevant distant context."

"The long_context_reorder prompt maker appears in four datasets (Law, Mathematics, Medicine, Defense Industry), with a clear pattern: it is selected for datasets with either high chunk density (Medicine: 50.9, Defense: 50.6 chunks/article) or high average tokens per chunk (Law: 182.2, Medicine: 190.3 tokens/chunk)." This "helps manage the 'lost in the middle' problem for long context windows, ensuring relevant information is positioned optimally for the LLM's attention mechanism."

## 5.6 Dataset-Specific Analysis and Insights (opening, as present in chunk)
**Covers:** §5.6 opening, Computer Science paragraph

"Computer Science (+6.9% overall, +12.5% retrieval). The Computer Science dataset achieved the largest improvements, driven by a synergistic combination of low chunk density (34.4 chunks/article, lowest among all datasets) and balanced question distribution (30% factual, 37% interpretation, 33% long-answer)."

Wikipedia Computer Science articles are "typically concise and focused on specific concepts (e.g., individual algorithms, data structures, or programming paradigms), resulting in fewer but more focused chunks per article."

"This low chunk density makes multi-query expansion particularly effective, as semantic diversification can thoroughly cover the compact search space without introducing excessive noise." The combination with hybrid_rerank and prev_next_augmenter "proves especially effective because Computer Science encyclopedia entries often explain concepts through sequential progression (defining a concept, explaining how it works, then providing examples)."

"The dramatic mAP improvement (+14.1%) indicates that the optimized pipeline significantly improves ranking quality, moving the most relevant conceptual explanations to top positions."
