[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Mathematics domain results (+5.1% overall, +5.4% retrieval)
**In one sentence:** Mathematics gains +5.1% overall and +5.4% retrieval because contextual_chunk_headers plus multi-query expansion and long_context_reorder preserve hierarchical section context for its 41% long-answer questions, yielding +7.5% LLM score — a pattern the chunk extends into cross-domain comparisons by question type, recurrent backbone modules, and design principles.
## Key points
- Mathematics improves +5.1% overall and +5.4% retrieval by uniquely employing contextual_chunk_headers, motivated by its highest proportion of long-answer questions (41%).
- Contextual chunk headers enrich each chunk with section context so retrieval understands that an "Applications of Fourier Transform" chunk relates to "Fourier Transform" chunks, countering loss of definition–example–application links when hierarchical Wikipedia mathematics articles are chunked.
- The pipeline of contextual_chunk_headers with multi-query expansion and long_context_reorder is described as optimized for retrieving and organizing related mathematical concepts.
- Mathematics shows a +7.5% LLM score improvement, validating that these techniques help generate coherent explanations connecting definitions to properties and applications.
- Long-answer ratio correlates with contextual techniques: Mathematics (41%) and Computer Science (33%) show the largest LLM score improvements (+7.5% and +3.1%) when employing prev_next_augmenter or contextual_chunk_headers.
- Interpretation ratio inversely correlates with gains: datasets above 45% interpretation (Medicine 53%, Finance 51%, Law 49%, Defense 46%) average +2.8%, while those below 40% (Computer Science 37%, Mathematics 34%) average +6.0%.
- Across all six datasets vector_retrieval (6/6) and reflection_revising (6/6) recur as a "robust RAG backbone," while passage compression is never selected and multi-query expansion is favored over decomposition and step-back prompting.
---
## Mathematics configuration
**Covers:** Mathematics subsection: contextual headers, hierarchical articles, and pipeline synergy

| Item | Value from chunk |
| --- | --- |
| Overall improvement | +5.1% |
| Retrieval improvement | +5.4% |
| LLM score improvement | +7.5% |
| Long-answer question share | 41% (highest proportion) |
| Unique module | contextual_chunk_headers |
| Pipeline | contextual_chunk_headers + multi-query expansion + long_context_reorder |

Wikipedia mathematics articles "typically organize content hierarchically, with main topics subdivided into definitions, properties, examples, and applications."

When chunked, "the semantic relationship between them (e.g., that an 'Example' section refers to concepts defined earlier) can be lost."

Remedy stated verbatim: "Contextual chunk headers address this by enriching each chunk with its section context, helping the retrieval system understand that a chunk about 'Applications of Fourier Transform' is related to chunks about 'Fourier Transform.'"

Synergy claim: "The synergy between contextual_chunk_headers, multi-query expansion, and long_context_reorder creates a pipeline optimized for retrieving and organizing related mathematical concepts."

Validation claim: "The substantial LLM score improvement (+7.5%) validates that these techniques help the model generate coherent explanations that properly connect definitions to their properties and applications."

## Law, Finance, Medicine, and Defense Industry context in chunk
**Covers:** Law (+3.5% overall, +5.4% retrieval), Finance (+4.4% overall, +7.9% retrieval), Medicine (+1.9% overall), Defense Industry (+1.2% overall) subsections

| Dataset | Overall | Retrieval / other gains | Question mix | Chunk stats |
| --- | --- | --- | --- | --- |
| Law | +3.5% | +5.4% retrieval | 49% interpretation | 37.3 chunks/article; 182.2 tokens/chunk average |
| Finance | +4.4% | +7.9% retrieval; +0.1% semantic similarity; +2.3% LLM score | 51% interpretation | 43.5 chunks/article |
| Medicine | +1.9% | baseline 0.872; highest interpretation 53% | 53% interpretation | 50.9 chunks/article; 106,552 total tokens |
| Defense Industry | +1.2% | — | 46% interpretation | 50.6 chunks/article |

Law and Finance use "multi-query expansion, vector_retrieval, and cross_encoder reranking" to improve precision; Law uniquely employs relevant_segment_extractor because legal articles have "sections of vastly different lengths and relevance densities" and long_context_reorder manages "relatively lengthy chunks (182.2 tokens/chunk average)"; Finance uses prev_next_augmenter because finance articles "often explain concepts through connected principles (e.g., explaining how interest rates affect various economic indicators in sequence)."

Medicine omits query expansion: "medical terminology is sufficiently standardized that single-query retrieval suffices," with standardized symptom/cause/diagnosis/treatment/epidemiology structure and abundant relevant chunks reducing marginal benefit of sophisticated retrieval.

Defense Industry uses relevant_segment_extractor to adaptively "expand to include multiple chunks when technical specifications are spread across several sections, or contracting when a single chunk contains concentrated relevant information."

## Question type impact on technique effectiveness
**Covers:** Section 5.7 — inverse correlation of interpretation ratio with gains; long-answer correlation with contextual techniques

- "Our analysis reveals a strong inverse correlation between interpretation question ratio and overall improvement magnitude."
- Above 45% interpretation (Medicine: 53%, Finance: 51%, Law: 49%, Defense: 46%) shows "average improvement of +2.8%, while those below 40% (Computer Science: 37%, Mathematics: 34%) show average improvement of +6.0%."
- Interpretation questions "requiring nuanced understanding of implications and contextual inference beyond retrieved text, are less amenable to retrieval-focused optimizations."
- "long-answer questions exhibit the strongest positive correlation with contextual techniques."
- "Mathematics and Computer Science, with long-answer ratios of 41% and 33% respectively, show the largest LLM score improvements (+7.5% and +3.1%) when employing prev_next_augmenter or contextual_chunk_headers."

## Cross-domain patterns and genetic search dynamics
**Covers:** Section 5.8 — recurrent modules, search efficiency, and pruned modules

- "Across all six datasets, several modules appeared recurrently among top configurations: vector_retrieval for retrieval (6/6 datasets) and reflection_revising for post-generation (6/6 datasets)."
- These form "a 'robust RAG backbone'—a minimal set of effective building blocks that generalize well across domains."
- Genetic search "consistently identified high-performing configurations after a limited number of evaluations" via "balanced interplay between exploration of new combinations and exploitation of promising patterns."
- "Passage compression was never selected, indicating the algorithm correctly learned that compression-induced information loss outweighs efficiency gains."
- "Alternative query expansion methods (decomposition, step-back prompting) were pruned in favor of multi-query expansion, suggesting that flexible, unrestricted query generation generalizes better than structured approaches making assumptions about query format."

## Broader implications and design principles
**Covers:** Section 5.9 — robust components, augmentation, reranking, and question-type awareness

- Robust Components: "consistent selection of vector_retrieval for retrieval and reflection_revising for post-generation across all domains suggests these should be considered foundational components."
- Domain-Adaptive Augmentation: "choice between fixed-window augmentation (prev_next_augmenter) and adaptive-window extraction (relevant_segment_extractor) should be guided by information density uniformity."
- Density-Aware Reranking: "cross-encoders for thorough evaluation when candidate sets are small (<40 chunks/article); hybrid rerankers (cross-encoder + LLM) for computational efficiency when candidate sets are large (>50 chunks/article)" — with caveat: "These tendencies should be read qualitatively. Their strength varies with hyperparameters (k, candidate pool size), and context budget; a fuller ablation is left to future work."
- Question-Type Awareness: higher interpretation shares (Medicine: 53%, Finance: 51%, Law: 49%) show "+1.2% to +4.4%" versus "Computer Science: +6.9%, Mathematics: +5.1%" for more factual and long-answer questions.

## Limitations and future directions
**Covers:** Section 5.10 — interpretation challenge, computational trade-offs, generalization, and granularity

- Interpretation Question Challenge: "modest improvements on interpretation-heavy datasets suggest that current RAG techniques are less effective for questions requiring deep contextual understanding and inferential reasoning," with future work on "multi-hop reasoning chains, or explicit reasoning trace generation."
- Computational Trade-offs: "parallel reranking and reflection-based revision introduce significant computational costs," motivating "multi-objective optimization, incorporating latency and cost-awareness."
- Limited Cross-Domain Generalization: "optimal configurations vary substantially across domains (e.g., Medicine omits query expansion while Computer Science requires it)," motivating transfer/meta-learning using "dataset characteristics (chunk density, question distribution, token statistics) as features."
- Question Type Granularity: "three-category taxonomy (factual, interpretation, long-answer) may be too coarse," with finer categories such as "single-hop vs. multi-hop reasoning, comparison questions, causal reasoning."
