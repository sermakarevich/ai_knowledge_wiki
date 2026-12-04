---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Contextual Retrieval in AI Systems \ Anthropic

### Q1. Why does traditional RAG often fail to retrieve the right chunk, and what example does the article use?
> [!tip]- Answer
> Chunking removes context, so a chunk may no longer say what it is about. The article's example is "The company's revenue grew by 3% over the previous quarter.", which names neither the company nor the period, so it is hard to match to "revenue growth for ACME Corp in Q2 2023". See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]].

### Q2. What are the two sub-techniques of Contextual Retrieval, and how is the context produced?
> [!tip]- Answer
> Contextual Embeddings and Contextual BM25: a short, chunk-specific context is prepended to each chunk before embedding and before building the BM25 index. Claude 3 Haiku writes it from the whole document and the chunk using a fixed prompt, usually 50-100 tokens. See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]].

### Q3. When can you skip RAG entirely, and why is that option cheap?
> [!tip]- Answer
> If the knowledge base is under 200,000 tokens (about 500 pages), you can put it all in the prompt. Prompt caching makes this practical, cutting latency by more than 2x and cost by up to 90%. See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]].

### Q4. How does prompt caching make generating context for every chunk affordable, and what is the cost?
> [!tip]- Answer
> Without caching, the whole document would be sent again for every chunk. With caching it is loaded once and then referenced, so the one-time cost is about $1.02 per million document tokens (assuming 800-token chunks, 8k-token documents, 50 instruction tokens and 100 context tokens per chunk). See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]].

### Q5. What failure rates did the article measure for baseline, Contextual Embeddings, and Contextual Embeddings + BM25, and with which metric?
> [!tip]- Answer
> The metric is 1 minus recall@20 (top-20 chunks, Gemini Text 004). Baseline is 5.7%, Contextual Embeddings 3.7% (-35%), and plus Contextual BM25 2.9% (-49%). See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]].

### Q6. Describe the reranking pipeline and its measured effect.
> [!tip]- Answer
> Retrieve the top 150 chunks, pass them with the query to a reranker (Cohere was tested), score each for relevance and importance, and keep the top 20 for the model. Combined with Contextual Embeddings and Contextual BM25, this cut the failure rate by 67% (5.7% → 1.9%). See [[wiki/02-further-boosting-performance-with-reranking|Reranking]].

### Q7. What trade-off does reranking introduce, and what does the article advise?
> [!tip]- Answer
> It adds a small runtime latency even though chunks are scored in parallel, plus some cost. Reranking more chunks improves accuracy while fewer lowers latency and cost, so you should experiment on your own use case. See [[wiki/02-further-boosting-performance-with-reranking|Reranking]].

### Q8. Evaluation: You run a support bot over a 150,000-token knowledge base, and another over a 50-million-token one. What would you recommend for each?
> [!tip]- Answer
> The 150,000-token base fits under 200,000 tokens, so put it all in a cached prompt and skip RAG. For the 50-million-token base, use Contextual Embeddings plus Contextual BM25, add reranking (150 → top 20) if the latency and cost are acceptable, and run evals on your own data, since the article's gains (up to 67%) were measured on its own datasets. See [[wiki/01-introducing-contextual-retrieval|Introducing Contextual Retrieval]] and [[wiki/02-further-boosting-performance-with-reranking|Reranking]].
