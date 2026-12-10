[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work: RAG, Retrieval, Robustness, and Context Utilization
**In one sentence:** This chunk frames the paper as a behavioral, systems-level study of a fixed retrieval-then-generation RAG pipeline — examining how configuration choices, embedding-based reranking, retrieval corruption, context utilization failures, and seeded-run variance propagate across stages — rather than as model development.
## Key points
- RAG combines retrieval with neural generation for knowledge-intensive tasks, with Lewis et al. (2020) conditioning a sequence-to-sequence generator on retrieved passages, and later surveys describing a broader retrieval–augmentation–generation ecosystem (Gao et al., 2023; Saad-Falcon et al., 2024).
- This study follows a retrieval-then-generation pattern but focuses on behavioral analysis of a fixed pipeline under configuration changes, retrieval corruption, and repeated seeded runs, tracking how failures propagate across stages.
- Sensitivity experiments vary chunk size, top k, and reranking while holding dataset and generator fixed, treating sensitivity as system behavior to analyze directly rather than only a tuning concern.
- Dense retrieval uses MiniLM embeddings and FAISS indexing with an embedding-based similarity reranking signal; under the tested conditions reranking had limited measurable effect, treated as a pipeline-specific observation.
- Robustness is tested by controlled random retrieval corruption where each retrieved chunk is independently replaced by a random corpus chunk with probability noise percent / 100, keeping retrieval depth fixed while isolating corrupted evidence.
- Context-utilization literature (notably "Lost in the Middle," Liu et al., 2024) motivates the concern that more context need not monotonically improve quality; the paper reports regimes where Hit@k and gold-in-packed-context increase while EM and F1 decline.
- Stability is treated as an empirical property of a RAG configuration, evaluated as variance across repeated seeded runs with fixed configuration but varying retrieval corruption or other seeded components.
---
## 2.1 Retrieval-Augmented Generation
**Covers:** Section 2.1

RAG systems combine information retrieval with neural generation to improve performance on knowledge-intensive tasks. Lewis et al. (2020) introduced retrieval-augmented generation as a framework in which retrieved passages condition a sequence-to-sequence generator, making retrieval part of the answer-generation process. More recent RAG surveys and evaluation work describe a broader ecosystem of retrieval, augmentation, and generation components (Gao et al., 2023; Saad-Falcon et al., 2024).

The chunk states these studies motivate RAG as a modular pipeline, but many evaluations still emphasize final answer quality or component-level scores.

Positioning of the present study, verbatim in sense:

> "The present study follows this retrieval-then-generation pattern, but focuses on behavioral analysis rather than model development. We study how a fixed pipeline responds to configuration changes, retrieval corruption, and repeated seeded runs, with particular attention to how failures propagate across stages."

## 2.2 Sensitivity in Retrieval Configuration
**Covers:** Section 2.2

RAG behavior depends on configuration choices such as chunk size, retrieval depth, context budget, and reranking strategy. These choices affect both the retriever's chance of finding answer-bearing evidence and the generator's ability to use that evidence once packed into the prompt.

Existing benchmark and evaluation work has examined retrieval-augmented performance under different retrieval and context conditions (Chen et al., 2024; Gao et al., 2023), but sensitivity is often treated as a tuning concern rather than as a system behavior to analyze directly. The chunk states:

> "Our sensitivity experiments make these configuration tradeoffs explicit by varying chunk size, top k, and reranking while holding the dataset and generator fixed."

## 2.3 Dense Retrieval and Reranking
**Covers:** Section 2.3

Dense retrieval methods such as Dense Passage Retrieval (DPR) represent queries and passages in a shared vector space, enabling semantic retrieval through nearest-neighbor search (Karpukhin et al., 2020). Sentence-BERT and compact models such as MiniLM provide sentence-level embeddings commonly used in applied retrieval pipelines (Reimers and Gurevych, 2019; Wang et al., 2020). FAISS provides efficient similarity search over dense vector indexes (Johnson et al., 2021).

Recent reranking work emphasizes that evidence selection should account for downstream generation behavior, including dynamic adjustment of retrieved-document order and count and boundary-aware evidence selection under noisy retrieval (Sun et al., 2025, 2026).

This study's setup and finding:

- Uses MiniLM embeddings and FAISS indexing.
- Reranking is implemented using an embedding-based similarity signal.
- Under the tested conditions, reranking had limited measurable effect, potentially influenced by the similarity between the retrieval and reranking signals.

Verbatim pipeline-specific interpretation:

> "We treat this as a pipeline-specific observation: reranking may help when it introduces a stronger or more diverse relevance signal, but reordering alone does not guarantee downstream generation gains."

## 2.4 Robustness and Noise in RAG
**Covers:** Section 2.4

Recent RAG robustness work has shown that retrieval-augmented systems can be sensitive to irrelevant, noisy, or perturbed context (Chen et al., 2024; Perçin et al., 2025). Robustness studies matter because deployed retrieval systems rarely return perfectly clean evidence. Query-level RAG robustness work is singled out as especially relevant because it treats RAG performance as a behavior that changes under perturbation rather than a single static score.

Controlled corruption mechanism stated in the chunk:

> "Each retrieved chunk is independently replaced by a random corpus chunk with probability noise percent / 100. This keeps retrieval depth fixed while isolating the effect of corrupted evidence."

## 2.5 Context Utilization and Failure Propagation
**Covers:** Section 2.5

A growing body of work shows that language models do not always use long context reliably. The "Lost in the Middle" finding is cited as particularly relevant: models can struggle to use relevant information depending on its location and surrounding context (Liu et al., 2024). This supports the broader concern that retrieving more context may not monotonically improve answer quality.

Reported consistency with that concern:

- Regimes are observed where Hit@k and gold-in-packed-context increase while EM and F1 decline, suggesting extra context can introduce attention dilution, irrelevant evidence, or competing signals.
- The study separates retrieval failure from packing and generation failure, which helps explain where final answer errors arise.

## 2.6 Stability and Variance in Generation Systems
**Covers:** Section 2.6

RAG reproducibility depends not only on model weights and datasets, but also on retrieval randomness, noise injection, and pipeline-level stochasticity. Even when a configuration is fixed, repeated runs can vary if retrieval corruption or other seeded components change.

The chunk states:

> "This study treats stability as an empirical property of a RAG configuration and evaluates variance across repeated seeded runs."

## Chunk boundary note
**Covers:** Sections 3.1–3.5 (fragment at end of chunk file, lines 65–112)

The chunk file tails into Methodology (pipeline architecture separating preprocessing, retrieval, packing, generation, and failure analysis; SQuAD v1.1 corpus with 20,958 unique contexts and a frozen 500-question subset; chunk sizes 80, 100, 120, 140 tokens; MiniLM 384-dimensional embeddings; query `q = title + question`; `top k ∈ {2, 3, 4, 5}`), but the text truncates mid-table (Anchor A–D) and is therefore not covered in full on this page.
