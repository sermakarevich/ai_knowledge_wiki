> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HyPE Framework Illustration
**In one sentence:** RAG grounds LLM responses in a specified document set to enable domain-specific and updated information, and HyPE optimizes its retrieval by precomputing hypothetical questions for each chunk at indexing time and storing their embeddings as question-form proxies for the chunk.
## Key points
- RAG modifies interaction with an LLM so the model responds to user queries with reference to a specified set of documents, augmenting information from its own vast, static training data.
- RAG enables use of domain-specific and/or updated information, with use cases including chatbot access to internal company data and factual information only from an authoritative source.
- Figure 1 illustrates the HyPE framework as precomputing hypothetical questions during indexing to optimize retrieval efficiency in RAG systems.
- For each coherent chunk, an LLM generates multiple hypothetical prompts simulating possible user queries the chunk might answer, with no new prompts generated per user request at query time.
- Each hypothetical prompt is embedded with a pre-trained dense retrieval model as `vij = f(qij)` in `R^d` and indexed as a vector–chunk pair `E = {(v11, C1), (v12, C1), ..., (vnk, Cn)}`, so each chunk is represented multiple times.
- HyPE contrasts with HyDE's runtime generation of synthetic answers by shifting LLM generation burden to the offline phase, avoiding additional inference overhead per query.
- HyPE treats every generated question in `Qi = {qi1, ..., qik}` with equal importance and does not filter by quality, leaving prompt-quality determination as an open, likely domain-dependent issue.
---
## What RAG is
RAG is described as:

> "a technique that grants generative artificial intelligence models information retrieval capabilities."

Mechanism stated in chunk:
- It "modifies interactions with a large language model (LLM) so that the model responds to user queries with reference to a specified set of documents, using this information to augment information drawn from its own vast, static training data."
- "This allows LLMs to use domain-specific and/or updated information."

Stated use cases:
- "providing chatbot access to internal company data"
- "giving factual information only from an authoritative source."

## Figure 1: HyPE framework illustration
Verbatim caption:

> "FIGURE 1: Illustration of the Hypothetical Prompt Embeddings (HyPE) framework, showcasing the process of precomputing hypothetical questions during indexing to optimize retrieval efficiency in Retrieval-Augmented Generation (RAG) systems."

Visible question–embedding pairs in the figure:

| Hypothetical question shown | Embedding shown |
|---|---|
| How does Retrieval-Augmented Generation (RAG) modify interactions with a large language model (LLM)? | [0.31, -0.74, 0.91, ..., 0.20, 0.63] |
| What are some use cases of Retrieval-Augmented Generation (RAG)? | [0.35, -0.76, 0.89, ..., 0.22, 0.60] |
| How can Retrieval-Augmented Generation (RAG) be used to provide chatbot access to internal company data? | [0.38, -0.71, 0.91, ..., 0.24, 0.62] |
| How does Retrieval-Augmented Generation (RAG) ensure that a model provides factual information only from an authoritative source? | [0.39, -0.76, 0.88, ..., 0.20, 0.59] |

## Methodology fragment included in chunk
- "HyPE addresses the challenge of aligning user queries and relevant content by pre-computing hypothetical prompts at the indexing stage, contrasting with HyDE's runtime generation of synthetic answers."
- "This shift avoids additional inference overhead per query and improves retrieval precision by ensuring that both user queries and stored embeddings share a question-like form."
- "This shifts the burden of LLM generation to the offline phase."
- "The method begins by splitting the corpus D into coherent chunks C1, C2, ..., Cn, where each chunk provides a self-contained unit of information."
- "For each chunk Ci, an LLM G generates multiple hypothetical prompts Qi = qi1, qi2, ..., qik, simulating possible user queries that the chunk might answer."
- "This offline step does not introduce any additional computational cost at query time, as no new prompts need to be generated for each user request."
- "Each hypothetical prompt qij is then mapped to an embedding vij = f(qij) in R^d using a pre-trained dense retrieval model f."
- "Rather than storing these prompt embeddings separately, we associate each vij with the original chunk Ci, thus building an index of vector–chunk pairs:"
- `E = {(v11, C1), (v12, C1), ..., (vnk, Cn)}`
- "Each chunk is effectively represented multiple times, once for each hypothetical prompt."
- "This extends the coverage of how queries may be phrased and matched."
- "The retrieval process at runtime follows a standard approximate nearest-neighbor (ANN) search in the vector space."
- "At present HyPE treats every generated question in the set Qi = {qi1, ..., qik} with equal importance: each prompt is embedded once and contributes a single vector to the index."
- "We do not yet attempt to decide which hypothetical questions are 'better' or discard those that are less representative."
- "Determining prompt quality is an open issue—and likely to be domain-dependent."
- Domain-knowledge note fragment: "In settings where domain knowledge is available (e.g. biomedical literature or legal texts) con-" [truncated in chunk].

## Algorithm 1: HyPE Indexing Phase (offline)
As printed in chunk:

> "Algorithm 1 HyPE Indexing Phase (offline)"
> "Require: Corpus D = {d1, ..., dM}; chunker C; generator LLM G; encoder f; prompts-per-chunk k"
> "Ensure: Vector index E mapping embeddings to chunks"

| Step | Operation as printed |
|---|---|
| 1 | `E <- empty` |
| 2 | `for all document d in D do` |
| 3 | `C <- C(d)` — split d into coherent chunks |
| 4 | `for all chunk c in C do` |
| 5 | `Q <- GENERATE QUESTIONS(c), k` |
| 6 | `for all question q in Q do` |
| 7 | `v <- f(q)` — embed question |
| 8 | `E <- E union (v, c)` |
| 9 | `end for` |
| 10 | `end for` |
| 11 | `end for` |
| 12 | `return E` |

**Covers:** HyPE framework illustration (Figure 1: per-chunk hypothetical questions and their embeddings)
