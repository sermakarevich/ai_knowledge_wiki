> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HyPE Methodology: Offline Indexing and Online Retrieval
**In one sentence:** HyPE moves hypothetical-content creation from query time to indexing time by embedding multiple hypothetical questions per chunk so online retrieval is plain question-to-question vector search with no query-time LLM calls.
## Key points
- HyPE's online retrieval phase is only two steps: encode the user query as `vq ← f(q)` and return the `k` nearest vectors via `ANN_SEARCH(E, vq, k)` (Algorithm 2).
- Question–question alignment helps because many embedding models exhibit style-based clustering, so interrogative user queries lie closer to interrogative hypothetical prompts.
- Generating multiple hypothetical queries per chunk broadens "semantic reach," raising the chance that at least one stored question closely corresponds to a differently phrased user query.
- HyPE mitigates the chunking tradeoff by storing one fine-grained vector per specific piece of information while retrieval still returns the entire chunk with its broader context.
- Indexing costs one LLM call per chunk (a set of `m` hypothetical questions in a single call), so `n` chunks require `n` LLM calls paid once, proportional to dataset size.
- After the index is built, HyPE's online path needs no additional LLM calls, keeping serving latency and operating cost flat as query volume grows.
- Table 1 isolates the design choice: Naive RAG has no augmentation and prompt-to-document context, HyDE augments at inference with document-to-document context, and HyPE augments at indexing with prompt-to-prompt context.
---
## Why question–question alignment works

This question–question alignment increases the probability of finding the correct chunks for two main reasons. First, many embedding models exhibit style-based clustering [17]: texts of similar form (e.g., interrogative sentences) often lie closer in the vector space, so a user's real-world query naturally aligns more closely with hypothetical prompts sharing its interrogative style. Second, generating multiple hypothetical queries per chunk broadens the "semantic reach," covering a wider range of possible question formulations, so even a slightly differently phrased user query has a higher chance of matching at least one of the chunk's hypothetical questions.

## Chunking tradeoff
HyPE addresses the inherent chunking tradeoff in retrieval systems: if chunks are too large, their embeddings become less precise because they encode a mix of multiple concepts, making vector-based similarity less reliable [18], while reducing chunk size improves embedding specificity but risks losing crucial surrounding context. HyPE mitigates this by ensuring each stored vector represents a specific piece of information within a chunk, while retrieval still returns the entire chunk with its broader context, retaining fine-grained embeddings without sacrificing context.

## Indexing cost and online retrieval (Algorithm 2)
HyPE invokes the language model once per chunk, prompting it to return a set of `m` hypothetical questions in a single call; a corpus of `n` chunks therefore requires `n` LLM calls during indexing, regardless of how many prompts are generated per chunk. The chunk notes this upfront cost can be substantial for very large datasets but is paid only once and is strictly proportional to dataset size. After the index is built, HyPE's online path involves nothing more than standard vector search, incurring no additional LLM calls at query time.

> Algorithm 2 HyPE Retrieval Phase (online)
> Require: User query q; encoder f; index E; top-k
> Ensure: Relevant chunk set R
> 1: vq ← f(q)
> 2: R ← ANN_SEARCH(E, vq, k) ▷ k nearest vectors
> return R

## Pipeline comparison (Table 1)
The chunk states the comparison isolates the effect of moving hypothetical content creation from the query stage (HyDE) to the indexing stage (HyPE):

| Retriever Pipeline | Augmentation stage | Context Space |
|---|---|---|
| Naive RAG | / | prompt-to-document |
| HyDE | Inference | document-to-document |
| HyPE | Indexing | prompt-to-prompt |

TABLE 1: Key differences of compared pipelines.

## Hypothetical-prompt generation prompt (Figure 3)
Verbatim prompt used to generate hypothetical prompts:

> Analyze the input text and generate essential questions that, when answered, capture the main points and core meaning of the text. The questions should be exhaustive and understandable without context. When possible, named entities should be referenced by their full name. Only answer with questions where each question should be written in its own line (separated by newline) with no prefix.

FIGURE 3: Prompt used to generate hypothetical prompts

## Future work noted in chunk
Conditioning the LLM on that knowledge could produce more accurate or stylistically appropriate questions, which in turn should strengthen retrieval; investigating prompt scoring and domain-specific generation therefore remains future work.

**Covers:** Methodology: offline indexing and online retrieval algorithms (Algorithm 2, Table 1, Figure 3 prompt, style-clustering and semantic-reach rationale, chunking tradeoff, per-chunk indexing cost with no query-time LLM calls)
