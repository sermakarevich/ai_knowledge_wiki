# Contextual Retrieval in AI Systems \ Anthropic

**Article:** [Contextual Retrieval in AI Systems \ Anthropic](https://www.anthropic.com/news/contextual-retrieval) — Anthropic, Sep 2024

## Human Readable TL;DR

Imagine a library where someone tore pages out of books and filed them loose: one page says "revenue grew 3%", but not which company or which year, so you can never find it when you need it. That is what ordinary retrieval for AI does when it cuts documents into small pieces. Contextual Retrieval fixes this by stapling a short sticky note to every piece ("this is from ACME's Q2 2023 filing") before it is filed. Then a final "judge" step re-reads the best candidates and picks the top few, like a librarian double-checking the shelf before handing you books. Together, these steps cut the number of missed answers by about two thirds, for roughly one dollar per million words of documents.

## TL;DR

Traditional RAG splits documents into chunks that lose their surrounding context, so the right chunk often is not retrieved. Contextual Retrieval has Claude (3 Haiku) write a 50–100 token, chunk-specific context and prepend it to each chunk before both embedding (Contextual Embeddings) and BM25 indexing (Contextual BM25). Prompt caching makes this cost about $1.02 per million document tokens. On 1 minus recall@20 (average over codebases, fiction, ArXiv and science papers, Gemini Text 004), the failure rate falls from 5.7% to 3.7% (−35%) with Contextual Embeddings, to 2.9% (−49%) when BM25 is added, and to 1.9% (−67%) when a reranker (Cohere) scores the top 150 chunks and keeps the top 20.

---

## Problem & Motivation

AI models need background knowledge to be useful: a support chatbot needs business-specific information and a legal assistant needs past cases. Retrieval-augmented generation (RAG) supplies this by fetching relevant pieces of a knowledge base and adding them to the prompt. If the knowledge base is smaller than about 200,000 tokens (roughly 500 pages), the article says to skip RAG and put everything in the prompt, helped by prompt caching, which cuts latency more than 2x and cost by up to 90%. Larger knowledge bases need retrieval.

Standard RAG chops the corpus into chunks of a few hundred tokens, turns them into embeddings, and stores them in a vector database. Many systems add BM25, a lexical ranking function built on TF-IDF that is good at exact strings such as "Error code TS-999", where embeddings may only find general error-code content. The two result lists are merged with rank fusion. The weakness is that chunking destroys context. A chunk reading "The company's revenue grew by 3% over the previous quarter" names neither the company nor the period, so a question about ACME Corp's Q2 2023 growth cannot reliably find it.

## Main Original Ideas

1. **Contextual Embeddings.** Before a chunk is embedded, a short explanation that situates it in the whole document is prepended. The example chunk becomes "This chunk is from an SEC filing on ACME corp's performance in Q2 2023; the previous quarter's revenue was $314 million. The company's revenue grew by 3%…". The embedding now carries the missing who and when.

2. **Contextual BM25.** The same prepended context is also included when building the BM25 index, so exact-match search can hit on the company name or period that the raw chunk lacked. Using both keeps the semantic and lexical strengths of hybrid retrieval.

3. **LLM-generated context at scale.** Annotating thousands or millions of chunks by hand is impractical, so Claude 3 Haiku receives the whole document and the chunk with a fixed prompt asking for a short, succinct context to improve search retrieval, and answers only with that context (usually 50–100 tokens). The authors contrast this with other context-based ideas, such as generic document summaries (very limited gains), hypothetical document embeddings and summary-based indexing (low performance in their evaluation).

4. **Prompt caching to make it affordable.** Without caching, the full document would be re-sent for every chunk. With caching it is loaded once and referenced, giving a one-time cost of $1.02 per million document tokens under the stated assumptions (800-token chunks, 8k-token documents, 50 tokens of instructions, 100 tokens of context per chunk).

5. **Reranking on top.** Retrieve a wide set (150 chunks), pass them with the query to a reranking model that scores each for relevance and importance, keep the top 20, and give those to the generator. This filters noise, so the model reads less, improving answers while lowering cost and latency of generation.

## Key Findings

Contextual Embeddings reduced the top-20 retrieval failure rate from 5.7% to 3.7% (a 35% reduction). Adding Contextual BM25 brought it to 2.9% (49%). Adding the Cohere reranker brought it to 1.9% (67%). Contextualizing helped in every embedding-and-source combination tested.

Other results: embeddings plus BM25 beat embeddings alone; Voyage and Gemini were the best embedding models tested; passing 20 chunks to the model beat 10 or 5; and all the benefits stack. Reranking adds a small amount of latency even though chunks are scored in parallel, so there is a trade-off between reranking more chunks (accuracy) and fewer (latency and cost). The reported charts are averages across domains, so individual datasets vary (breakdowns are in the appendices). The numbers come from Anthropic's own evaluation, not an independent benchmark.

## Suggestions & Future Directions

The recommended recipe is to combine contextual embeddings (Voyage or Gemini) with contextual BM25, add a reranking step, and put the top 20 chunks in the prompt. Practical advice: tune chunk size, boundaries and overlap; try domain-specific contextualizer prompts, for example including a glossary of terms defined only in other documents; test the number of chunks on your own use case (20 was best for them); and always run evals. Generation may also improve if you pass the contextualized chunk and clearly separate the context from the chunk. The Voyage reranker was not tested ("did not have time"), leaving it as an open option. Readers are pointed to Anthropic's cookbook to experiment and deploy.

## Authors & Institutions

Published by Anthropic as a company article; the wiki pages name no individual authors. The context generator is Claude 3 Haiku, and the third-party components mentioned are Gemini Text 004 and Voyage embeddings and the Cohere reranker.
