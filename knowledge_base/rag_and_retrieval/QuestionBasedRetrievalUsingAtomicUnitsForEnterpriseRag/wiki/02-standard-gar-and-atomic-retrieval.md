[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Standard, GAR and Atomic Retrieval
**In one sentence:** Enterprise RAG is bottlenecked at dense chunk retrieval due to query-chunk mismatch, context limits and costly fine-tuning, so the paper proposes zero-shot atomic decomposition and synthetic atomic questions as a pre-retrieval knowledge-store modification complementary to GAR/HyDE-style query rewriting and post-retrieval re-ranking.
## Key points
- Enterprise RAG pipeline is 1. Split documents into independent chunks, 2. Retrieve relevant chunks for a query, 3. Synthesize response with retrieved chunks plus query as prompt to a synthesizer LLM.
- The retrieval step is the bottleneck because incorrect chunks lead the synthesizer LLM to generate a false response, and correct information is often not retrieved (Arora et al., 2023).
- Transformer LLMs (Vaswani et al., 2017) have limited context windows due to quadratic attention cost, so company data cannot be fed directly as a prompt, and fine-tuning is typically infeasible due to budget, evolving data, and catastrophic forgetting (Luo et al., 2023).
- Standard dense retrieval embeds all chunks and the query with a sentence embedding model E(·) and selects the chunk with shortest cosine distance to the query embedding (Eqs. 1–2).
- A chunk carries a large amount of information causing query-chunk space mismatch, so each chunk is instead represented as a set of atomic pieces of information (structural sentences or unstructured generated atoms, following Min et al., 2023), and atoms are embedded for retrieval.
- Even atoms misalign with queries because atoms are statements while queries seek missing information, motivating synthetic atomic questions generated per atom (with the chunk as context) whose embeddings are matched to the query.
- Atom/question generation is a one-off cost over a closed enterprise document set, and larger embedding search is manageable with efficient algorithms such as FAISS (Douze et al., 2024).
---
## Introduction: enterprise RAG bottleneck
**Covers:** Section 1 Introduction

Since ChatGPT as instruction-finetuned LLM deployed at scale, businesses want enterprise LLMs handling proprietary on-premise queries for downstream tasks (Bahrini et al., 2023; Castelvecchi, 2023; Badini et al., 2023; Kim and Min, 2024). LLMs have general public knowledge in parametric memory extractable upon querying (Yu et al., 2023a).

> "combining powerful large language models (LLMs) with internal, possibly temporally changing, documents. In RAG, documents are first chunked. Relevant chunks are then retrieved for a user query, which are passed as context to a synthesizer LLM to generate the query response."

RAG (Lewis et al., 2020) is the de-facto zero-shot solution for enterprise LLMs: 2 steps of retrieval and synthesis. Contributions stated in chunk:

> "an exploration of how the retrieval step in the enterprise RAG pipeline is improved with structured and unstructured atomic representation of a document chunk and further improvement with the generation of atomic questions."

## Related work: fine-tuned vs zero-shot RAG
**Covers:** Section 2 Related Work

| Approach | Mechanism in chunk | Citation |
|---|---|---|
| End-to-end / domain fine-tuning | Adapt RAG for open-domain QA; RAFT learns to exclude distractors; joint retriever-generator training | Siriwardhana et al. (2023); Zhang et al. (2024); Siriwardhana et al. (2021); Lin et al. (2023) |
| HyDE | LLM transforms input query into answer form (hallucinations acceptable) for improved dense retrieval over chunks | Gao et al. (2023a) |
| query2doc | LLM expands query (Jagerman et al., 2023) with pseudo-generated document for dense retrieval | Wang et al. (2023b) |
| GAR + iterative feedback | Rewrite query for high recall; re-rank steps with GAR in iterative feedback loop | Shen et al. (2023); Feng et al. (2023); Arora et al. (2023) |
| Retrieve + re-rank / filter | Retrieve superfluous chunks then re-rank; FILCO filters retrieved documents; zero-shot LLM re-rankers; pairwise comparisons | Song et al. (2024); Wang et al. (2023c); Sun et al. (2023); Qin et al. (2023) |
| Summarized context | RAPTOR iterative summarization; Iter-RetGen iterative summarization; ActiveRAG uses parametric memory | Sarthi et al. (2024); Shao et al. (2023); Xu et al. (2024a) |

Gao et al. (2023b) summarize all advanced RAG as pre-retrieval (query routing, re-writing, expansion) or post-retrieval (re-ranking, summarization, fusion) steps. Claim:

> "The synthetic question retrieval over atomized units from the document set is a form of pre-retrieval that operates on the knowledge store rather than on the user query. Hence, our work remains complementary with all forms of post-retrieval RAG."

Dense retrieval background: BM25 (Robertson et al., 2009) superseded by dense vectors and similarity search (Hambarde and Proenca, 2023); sentence transformers Sentence-BERT (Reimers and Gurevych, 2019), ConSERT (Yan et al., 2021), SimCSE (Gao et al., 2021), DifCSE (Chuang et al., 2022), sentence-T5 (Ni et al., 2022), E5 (Wang et al., 2022), plus instruction-finetuned LM embedders (Li et al., 2023; Meng et al., 2024; Muennighoff et al., 2024; Wang et al., 2023a; BehnamGhader et al., 2024). This work restricts exploration to dense retrieval.

Retrieval granularity links: Chen et al. (2023) break passages into atomic expressions each encapsulating a single factoid; Zhang et al. (2022) represent a document with multiple diverse embeddings; Gospodinov et al. (2023) study Doc2Query hallucination minimization.

## Retrieval for RAG: task and standard setup
**Covers:** Section 3–3.1 Standard (Eqs. 1–2)

Core pipeline:

> "1. Split: Given a textual corpus of documents, a set of chunks are generated by splitting all text into distinct paragraphs. 2. Retrieve: For a given user query, the relevant set of chunks are retrieved. 3. Synthesize: The original query and the retrieved chunks are passed to a synthesis model to generate a response to the query using the provided chunk information as the context."

Scope assumption: answer to a specific query is present in only one chunk (no unanswerable queries; multiple chunks not required). Oracle task:

> "Task Let R(q; c) ∈ 0, 1 denote an oracle relevancy function that returns 1 if a chunk, c, contains the answer to the user query q and 0 otherwise. Given a set of N chunks, {c}1:N, and a user query q, retrieve chunk ck such that R(q; ck) = 1 but [sum] i≠k R(q; ci) = 0."

Standard dense retrieval:

```text
ci = E(ci), ∀i ∈ [1, N]   (1)
q  = E(q)                  (2)
```

Then chunk k̂ is selected such that k̂ and q have the shortest cosine distance between all chunk embeddings and the query embedding.

**Covers:** arXiv:2405.12363v2 [cs.CL] 30 Aug 2024, Sections 1–3.1 (Introduction through Standard dense retrieval formulation)
