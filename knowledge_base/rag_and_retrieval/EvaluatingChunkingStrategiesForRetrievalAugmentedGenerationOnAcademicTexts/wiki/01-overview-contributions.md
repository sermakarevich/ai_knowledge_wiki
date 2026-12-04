> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluating Chunking Strategies for Retrieval-Augmented Generation
**In one sentence:** The paper evaluates whether cluster-based semantic chunking improves retrieval and answer quality over fixed-size and recursive chunking on long, structured academic theses using the RAGAs framework, finding under the tested configuration that it did not outperform simpler strategies while RAGAs-based faithfulness showed limited reliability.
## Key points
- RAG systems store chunks from external documents in a vector database, retrieve them with a user query, and have the LLM generate an answer from the query plus retrieved chunks.
- Long documents cannot be processed as a whole because of embedding-model and LLM context windows, so they must be split; the paper states answer quality is coupled with retrieval quality, the source data, and the chunking strategy.
- Fixed-size chunking splits the corpus into uniform-length segments of 150 words with an overlap of 15, using an overlapping sliding window in practice because fixed boundaries ignore semantic structure and fragment content.
- Recursive chunking splits into larger segments then progressively subdivides by predefined criteria such as word limit or structural delimiters (sentence boundaries, newlines, paragraphs, punctuation), with selected chunk-size 150 words, combining fixed-size efficiency with format-aware flexibility.
- Cluster-based semantic chunking, which groups on sentence similarity, is computationally more demanding than traditional methods and, under the tested configuration, did not outperform simpler strategies.
- Core contributions claimed are: a combined Answer Quality Score (AQS) from faithfulness and answer relevancy; documenting evaluation issues using RAGAs on mid-range hardware; and showing how the chunking strategies perform within this system using RAGAs.
- RAGAs-based faithfulness shows limited reliability in this setup, and performance on fixed versus document-specific questions varied substantially, likely related to document formatting and preprocessing.
---
## Abstract
**Covers:** Title, authors, Abstract, Index Terms

Paper title: "Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts" by Valentin J. J. Kreileder, Johannes Reisinger, Andreas Fischer (Computer Science, Deggendorf Institute of Technology, Deggendorf, Germany).

Verbatim findings from the Abstract:

> "Retrieval-Augmented Generation (RAG) systems use the question-answering capabilities of Large Language Models (LLMs) to access information outside their parameters."

> "We evaluate if cluster-based semantic chunking improves retrieval and answer quality compared to fixed-size and recursive chunking evaluating on long, structured academic theses using the Retrieval Augmented Generation Assessment (RAGAs) framework."

> "RAGAs based faithfulness shows limited reliability in this setup."

> "Performance on fixed versus document specific questions varied substantially, likely related to the formatting of documents and preprocessing."

> "Under the tested configuration, cluster-based chunking did not outperform simpler strategies."

Index Terms: Chunking, Large language model, Retrieval-Augmented Generation, Information retrieval.

## Introduction
**Covers:** Section I. Introduction

- LLMs have impressive generative abilities but are limited by parameter-encoded information, can hallucinate, and do not show inner workings; RAG systems address these issues [1].
- Pipeline stated in chunk: long documents must be split into smaller chunks because of embedding-model and LLM context windows; chunks are extracted from external documents with different strategies, stored in a vector database, retrieved with a user query, and the LLM uses query plus chunks to generate an answer.
- Verbatim coupling claim: "The quality of the RAG-generated answer is coupled with the retrieval quality, the source data and the chunking strategy."
- Conventional strategies are fixed-sized chunking or format-based recursive chunking; semantic chunking gained prominence for potential retrieval gains based on sentence similarity, but semantic strategies like cluster-based chunking are computationally more demanding than traditional methods [2].
- Core contributions listed verbatim:
  - "We establish a measure combining faithfulness and answer relevancy called Answer Quality Score (AQS)."
  - "We show issues regarding the evaluation using RAGAs on mid-range hardware."
  - "We show how different chunking strategies perform within this system using the RAGAs."

## Related Work
**Covers:** Section II. Related Work (as present in chunk)

- Qu et al. demonstrate plain fixed-size chunking is the most cost-effective approach [2]; their experiments were on a mixture of datasets including both original and artificially combined documents, differing from this work's documents, so findings may not generalize to significantly larger documents with internal structure.
- Comparison limitation stated: "We also use smaller sentence encoder under hardware constraints, further limiting comparison."
- Late Chunking: uses a long-context model to embed a full document, then applies chunking and mean pooling to produce chunk vectors with better surrounding context than pipelines embedding after chunking [3].
- Within the group's prior work, Reisinger et al. propose document-level knowledge graphs from hierarchical structure of chunk embeddings to detect document versions and plagiarism, mitigating input- and context-conflicting hallucinations without a generative judge as done in this work [4].

## Methodology — Chunking Strategies
**Covers:** Section III.A. Chunking Strategies through Fig. 1

- Definition given: "Chunking splits data into segments an LLM can process within its context window, and can be categorized in three main approaches: fixed-sized, format based, semantic chunking [4]."
- Fixed-Sized Chunking (Fig. 1 a): splits corpus into uniform-length segments; fixed boundaries ignore semantic structure, so an overlapping sliding window is used in practice to reduce fragmentation across chunks [2]; chunk size was 150 words with overlap of 15.
- Recursive Chunking (Fig. 1 b): format-based strategy splitting corpus into larger segments, progressively subdividing into smaller segments based on predefined criteria such as word limit or structural delimiters; common delimiters include sentence boundaries or explicit markers such as newlines, paragraphs, or punctuation marks [4]; selected chunk-size was 150 words.
- Fig. 1 caption: "Fig. 1. Used chunking methods." Fig. 1 panels as present in chunk:

| Panel | Steps shown in chunk |
| --- | --- |
| a) Fixed-size | "Split document into fixed segments" producing overlapping final chunks (A, B, B, C, C, D; D, E, E, F, F, G; G) |
| b) Recursive | "1. Split on \\n\\n", "2. Recurse on \\n", "3. Recurse on . ! ?" producing final chunks (A, B, C, D, E, F, G) |
| c) Cluster-based | "1. Embed all segments", "2. Merge segments by cosine similarity" (topics X, Y, Z illustrated), producing final chunks (A, B, C, F; D, E, G) |

**Covers:** Title/Abstract through §III.A Chunking Strategies and Fig. 1 (chunk 1/4).
