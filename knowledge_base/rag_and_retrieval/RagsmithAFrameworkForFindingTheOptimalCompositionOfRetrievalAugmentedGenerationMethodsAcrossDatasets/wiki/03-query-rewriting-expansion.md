[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Query Rewriting and Query Expansion
**In one sentence:** Query rewriting and expansion raise RAG recall by adding terms, synonyms, or generated pseudo-answer context to the query so at least one relevant chunk is retrieved and grounds the generator.
## Key points
- Classical pseudo-relevance feedback (PRF) retrieves an initial candidate set, assumes (some of) the documents are relevant, extracts salient terms, and re-issues an expanded query to bridge vocabulary gaps between query and passages.
- Neural doc2query trains a sequence-to-sequence model to generate plausible queries for each document, augmenting the document index with "imagined" questions to improve matching for sparse and dense retrievers alike.
- Hypothetical Document Embeddings (HyDE) invert that direction by prompting an LLM to generate a short "pseudo answer passage" for the user question, then embedding that passage as the dense retrieval query.
- HyDE helps dense retrieval specifically when the original query is short, underspecified, or informal, because the hypothetical passage supplies richer semantic context.
- Conversational query rewriting recovers an explicit context-independent standalone query from anaphoric or elliptical turns (e.g. "What about his patents?"), encoding conversation history before retrieval.
- Black-box systems such as RePlug use iterative LLM-driven query reformulation — injecting synonyms, paraphrases, or domain terms — to surface better evidence and improve recall@k before final answer generation.
- Overall, the mechanism benefits RAG directly: increasing the chance that at least one relevant chunk appears in the retrieved set exposes the generator to more grounded evidence.
---
## Pseudo-relevance feedback
PRF is presented as the classic expansion strategy: first retrieve candidates, assume (some of) them are relevant, extract salient terms, then issue an expanded query [18, 19]. Stated effect:

> "PRF and related relevance feedback methods improve recall by bridging vocabulary gaps between the original query and target passages."

**Covers:** Section 2.3.1, PRF passage (p. 6)

## Neural expansion: doc2query
A generation model synthesizes likely answer-bearing text used to guide retrieval. Specifically, doc2query trains a sequence-to-sequence model to generate plausible queries per document, "effectively augmenting the document index with 'imagined' questions and improving matching for sparse and dense retrievers alike [20]."

**Covers:** Section 2.3.1, neural variants passage (p. 6)

## HyDE: expand the query with a hypothetical passage
Instead of expanding documents, HyDE expands the query: "Hypothetical Document Embeddings (HyDE) prompt a large language model to generate a short 'pseudo answer passage' for the user question; that passage is then embedded and used as the retrieval query in a dense vector index [21]." The chunk states HyDE "improves dense retrieval in cases where the original user query is short, underspecified, or informal, because the generated hypothetical passage provides richer semantic context [21]."

**Covers:** Section 2.3.1, HyDE passage (p. 6)

## Conversational query rewriting
In conversational / multi-turn QA, rewriting recovers "an explicit, context-independent query from anaphoric or underspecified user turns (e.g., 'What about his patents?' or 'And where did that happen?')". Systems "generate a fully specified standalone query that encodes the conversation history, then submit that rewritten query to retrieval [22, 23]." This is described as "critical for conversational search and dialogue-style assistants, where raw user turns are often elliptical and cannot be directly matched in the index."

**Covers:** Section 2.3.1, conversational rewriting passage (p. 6)

## On-the-fly LLM rewriting and self-expansion
LLMs make "on-the-fly query rewriting, self-expansion, or self-clarification at inference time" practical. Example given: "black-box retrieval-augmented generation systems such as RePlug treat the retriever as a modular component and use iterative query reformulation to surface better supporting evidence before final answer generation [24]." The mechanism: "inject synonyms, paraphrases, or domain terms that the original user did not explicitly mention, improving recall@k in downstream RAG."

**Covers:** Section 2.3.1, LLM rewriting / RePlug passage (p. 6)

## Overall effect on RAG
Closing claim of the subsection:

> "Overall, query rewriting / expansion increases the chance that at least one relevant chunk appears in the retrieved set, which directly benefits the generator in RAG by exposing it to more grounded evidence."

**Covers:** Section 2.3.1, summary passage (p. 6)
