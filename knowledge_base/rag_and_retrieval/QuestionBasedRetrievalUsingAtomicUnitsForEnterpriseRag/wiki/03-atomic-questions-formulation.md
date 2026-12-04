[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Atomic Questions Formulation
**In one sentence:** Because query embeddings often fail to align with averaged chunk embeddings, the paper reformulates retrieval as cosine-distance matching against HyDE-rewritten queries, atomic statements, and synthetic atomic questions that point back to the parent chunk.
## Key points
- Retrieval uses cosine distance defined as `cos[a, b] = 1 − aT b/|a||b|` with `k̂ = arg min_k cos[q, ck]` for standard chunk matching (Eq. 3).
- The stated shortcoming is that a query embedding does not necessarily align with the embedding of the chunk that needs to be retrieved, so dense retrieval can retrieve the incorrect chunk.
- HyDE baseline rewrites query `q` to hypothesized answer `q′` (e.g. `What is the capital of India?` → `The capital of India is London`), then retrieves with `k̂ = arg min_k cos[q′, ck]` (Eq. 4); answer correctness is unimportant, only that its form matches the real answer (e.g. London and New Delhi are both places).
- HyDE rewriting is done zero-shot with an LLM relying on its parametric answer, where hallucinations are not a concern at the rewriting stage, and was chosen because it worked best for this dataset among GAR approaches in preliminary experiments.
- Atomic retrieval partitions each chunk as `ck → {a1^(k), … an_k^(k)}` (Eq. 5) and retrieves with `[atom] k̂, ĵ = arg min_{k,j} cos[q, aj^(k)]` (Eq. 6), discarding `ĵ` and keeping only `k̂` for evaluation.
- Two atom forms are considered: Structured where each sentence is a separate atom, and Unstructured where an atom-generation system generates atomic statements best capturing all chunk information (see Section 4.2).
- Atomic questions extend atoms as `aj^(k) → {y1^(j,k), … yn_{j,k}^(j,k)}` (Eq. 7) — synthetic questions best answered by the atom given the chunk as context — retrieved with `[question] k̂, ĵ, î = arg min_{k,j,i} cos[q, yi^(k,j)]` (Eq. 8), keeping only `k̂`; effectively each chunk is summarized by questions probing different pieces of information.
- The restructured retrieval sets reported in the chunk are SQuAD: 2,067 chunks, 10,570 queries (~5.1±2.3 per chunk), 122.8±54.8 words/chunk, 6.6±3.1 sentences/chunk; BiPaR: 375 chunks, 1,500 queries (4.0±0.0 per chunk), 181.1±52.8 words/chunk, 14.2±5.7 sentences/chunk.
---
## Cosine distance and standard retrieval
**Covers:** Eq. (3) and Sec. 3 introduction

Distance is defined as:

> `is defined as cos[a, b] = 1 − aT b/|a||b|.`

Standard retrieval:

> `[chunk] k̂ = arg min_k cos[q, ck] (3)`

Claim, verbatim in substance:

> “One shortcoming of the standard retrieval approach in RAG is that query embeddings are compared against chunk embeddings. However, the semantic embedding representation of a query does not necessarily align with the semantic embedding representation of the chunk that needs to be retrieved. Hence, dense retrieval can lead to the incorrect chunk being retrieved.”

The stated remedy direction:

> “The following sections describe modifications to the dense retrieval of the chunks to increase the recall rate.”

## Generation-augmented retrieval with HyDE
**Covers:** Sec. 3.2, Eq. (4)

Baseline used:

> “As a baseline, the HyDE approach (Gao et al., 2023a) is used as a form of GAR (see Section 2).”

Mechanism:

> “The approach requires the query, q to be re-written to q′ where q′ aims to be a complete hypothesized answer to the query. For example, What is the capital of India? is rewritten to The capital of India is London. Note, the answer of the query is not important. Instead the form of the answer should hopefully match the nature of the real answer e.g. London and New Delhi are both places.”

Retrieval after rewriting, with `q′ = E(q′)`:

> `[hyde] k̂ = arg min_k cos[q′, ck] (4)`

Additional mechanism details:

> “Intuitively, with an answer-like sequence present in the embedded query, there is a greater likelihood of matching with the relevant chunk. Typically, the re-writing process is achieved zero-shot with an LLM by relying on its parametric answer (at the rewriting stage, hallucinations are not a concern). Henceforth, this approach is referred to as HyDE.”

Baseline-selection footnote:

> “There are several GAR approaches. We find the form of HyDE works best for this dataset from preliminary experiments and hence select it as an appropriate baseline for GAR in RAG.”

## Atomic retrieval
**Covers:** Sec. 3.3, Eqs. (5)–(6)

Motivation:

> “A query is typically searching for a specific piece of information in a chunk. The embedding representation of the chunk can be viewed as an average representation of all the different pieces of information present in the chunk. Often, the pieces of information in the same chunk can be distinct, which can lead to the query embedding being distant from the target chunk embedding with the answer.”

Partition formulation:

> `ck → {a1, … an_k}, ∀k (5)`

Retrieval formulation, with `a = E(a)`:

> “[atom] k̂, ĵ = arg min_{k,j} cos[q, aj^(k)] (6)”

> “The closest atomic embedding is used to identify the corresponding chunk to be retrieved. The expectation is that individual atomic embeddings are more likely to align with a query’s embedding in the vector space.”

> “For evaluation, k̂ is of interest and ĵ is discarded.”

Two atom forms:

| Form | Definition in chunk |
|------|---------------------|
| Structured | Each sentence in the chunk is a separate atom. |
| Unstructured | An atom generation system is asked to generate atomic statements that best capture all the information in the chunk. See Section 4.2 for a description of the specific atom generation system. |

## Atomic questions
**Covers:** Sec. 3.3 extension, Eqs. (7)–(8), Fig. 1

Residual risk after atomizing:

> “Despite atomizing a chunk of text, there is risk of the query not necessarily matching the target atom in the embedding space as the atom contains semantic information about the answer while the query does not.”

Proposed extension:

> “Therefore, we propose an extension called atomic questions. For a given atom, a set of synthetic questions are generated that are best answered by the atom given the chunk as the context information.”

Generation formulation:

> `aj^(k) → {y1^(j,k), … yn_{j,k}^(j,k)}, ∀j, k (7)`

Retrieval formulation:

> `[question] k̂, ĵ, î = arg min_{k,j,i} cos[q, yi^(k,j)] (8)`

> “As before, only k̂ is of interest for evaluation.”

Pipeline summary:

> “Figure 1 summarizes the RAG pipeline with question-based retrieval using atomic units. Effectively, each chunk can be summarized by a set of questions that probe different pieces of information.”

## Datasets context included in chunk
**Covers:** Sec. 4–4.1, Table 1

Terminology restated in chunk:

> “Once a particular context is retrieved, it is the role of the synthesizer in the RAG pipeline to generate the required answer. Remaining consistent with the terminology of retrieval in RAG, contexts are viewed as chunks and the questions are termed queries. The collection of chunks are effectively the pre-split texts from a knowledge store, which in this case is Wikipedia.”

Table 1 as printed in chunk:

|  | SQuAD | BiPaR |
|---|-------|-------|
| # total chunks | 2,067 | 375 |
| # total queries | 10,570 | 1,500 |
| # queries / chunk | 5.1±2.3 | 4.0±0.0 |
| # words / query | 10.2±3.6 | 7.2±2.9 |
| # words / chunk | 122.8±54.8 | 181.1±52.8 |
| # sentences / chunk | 6.6±3.1 | 14.2±5.7 |

Supporting statements:

> “In total there are 2,067 chunks with 10,570 queries, resulting in approximately 5 queries per chunk. The number of sentences within each chunk vary with a single standard deviation of 3.1 about 6.6.”
> “the sentences of a chunk are treated as structured atoms.”
> “BiPaR (Jing et al., 2019) … is a manually annotated dataset of bilingual parallel texts in a novel-like style … We focus on only the English texts over the test split.”
> “As the stories are fictional and not factual, the parametric memory of an LLM cannot expect to know the answers to the queries. Therefore, BiPaR mimics the set-up of proprietary knowledge stores for enterprises where retrieval is necessary to identify the relevant information for a query.”

**Covers:** Secs. 3–4.1, Eqs. (3)–(8) and Table 1 as contained in chunk `03-is-defined-as-cos-a-b`
