[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Hybrid Retrieval (Sparse–Dense Fusion)
**In one sentence:** Hybrid retrieval runs a sparse and a dense retriever together and fuses their rankings, making it a robust default because dense covers paraphrase, sparse covers exact matches, and the two fail in different places.
## Key points
- Runs one sparse retriever and one dense retriever and fuses their rankings into a single result list.
- Fusion is typically done by weighted score combination or reciprocal rank fusion [52].
- Dense retrieval covers paraphrase while sparse retrieval covers exact matches, so they complement each other.
- Sparse–dense hybrids were designed to capitalize on the precision of sparse retrieval.
- Such hybrids sit at or near the top on large-scale retrieval benchmarks [50].
- A systematic study of RAG design choices makes hybrid search its default retriever, combining BM25 with dense retrieval for strong performance at relatively low latency [51].
- Its cost is two indexes plus a fusion step.
- Its main design question is how to weight the two signals, usually tuned on a validation set.
---
## How hybrid retrieval works
**Covers:** Section 5.3 Hybrid retrieval

Hybrid retrieval runs a sparse and a dense retriever and fuses their rankings, typically by weighted score combination or reciprocal rank fusion [52].

> "It is a robust default: dense retrieval covers paraphrase, sparse retrieval covers exact matches, and the two fail in different places."

Sparse–dense hybrids were designed precisely to capitalize on the precision of sparse retrieval, and they sit at or near the top on large-scale retrieval benchmarks [50].

A systematic study of RAG design choices likewise makes hybrid search its default retriever, combining BM25 with dense retrieval for strong performance at relatively low latency [51].

## Cost and design question

Its cost is two indexes and a fusion step, and its main design question is how to weight the two signals, which is usually tuned on a validation set.
