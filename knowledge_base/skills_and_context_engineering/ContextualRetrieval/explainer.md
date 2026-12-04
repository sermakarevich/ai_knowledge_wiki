> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Contextual Retrieval in AI Systems \ Anthropic — In Plain Language

## What is this about?

AI models are much more useful when they know things about *your* business: your support articles, your legal cases, your code. The usual way to give them that knowledge is called RAG (retrieval-augmented generation). In simple terms:

1. Cut your documents into small pieces ("chunks").
2. When someone asks a question, find the pieces that look most relevant.
3. Paste those pieces into the prompt so the model can read them.

The article points out a flaw. When a document is cut into pieces, each piece loses the surroundings it had. Imagine a chunk that says:

> "The company's revenue grew by 3% over the previous quarter."

Which company? Which quarter? The chunk does not say. So if you ask "What was ACME Corp's revenue growth in Q2 2023?", the search may never find it.

Anthropic's fix is called **Contextual Retrieval**. Before storing each chunk, an AI model writes one or two sentences that explain where the chunk comes from. Those sentences are glued onto the front of the chunk. The same chunk becomes:

> "This chunk is from an SEC filing on ACME corp's performance in Q2 2023; the previous quarter's revenue was $314 million. The company's revenue grew by 3% over the previous quarter."

Now the search can find it.

## Why does it matter?

- **Retrieval is the weak link.** If the right piece of text is never found, even the best model cannot give a good answer.
- **The gains are large.** Measured on how often the right chunk is missed from the top 20 results:
  - Normal setup: missed 5.7% of the time.
  - With context added to chunks: 3.7% (35% fewer misses).
  - With context plus keyword search (BM25): 2.9% (49% fewer misses).
  - Adding a reranking step on top: 1.9% (67% fewer misses).
- **It is cheap to do.** Thanks to prompt caching, the one-time cost is about **$1.02 per million document tokens**.
- **It stacks with other tricks.** Each improvement adds to the others instead of replacing them.

## How does it work?

### Step 0: Do you even need RAG?

If your whole knowledge base is under 200,000 tokens (about 500 pages), skip all of this. Put everything in the prompt. Prompt caching keeps that fast (more than 2x lower delay) and cheap (up to 90% lower cost). Only larger collections need RAG.

### Step 1: Two ways to search

Normal RAG usually uses two kinds of search together:

- **Embeddings** turn text into numbers that capture *meaning*. They find pieces that are about the same idea, even with different words.
- **BM25** is classic keyword matching. It is great for exact things like an error code "TS-999", which embeddings may miss.

The results from both are merged and duplicates removed.

### Step 2: Add context to every chunk

Writing context for thousands of chunks by hand is not realistic. So a small, cheap model (Claude 3 Haiku) reads the whole document plus one chunk, and is asked for a short note that places the chunk in the document. The note is usually 50–100 tokens.

That note is added in front of the chunk **before** it is embedded and **before** the BM25 keyword index is built. These two uses are called Contextual Embeddings and Contextual BM25.

### Step 3: Keep the cost low with prompt caching

Doing step 2 naively means re-sending the whole document for every chunk, which is expensive. With prompt caching, the document is loaded once and reused for each chunk. That is how the price drops to about $1.02 per million document tokens.

### Step 4 (optional): Rerank

A reranker is a second model that re-scores results:

1. Search and take the top 150 chunks.
2. Give them, with the question, to the reranker.
3. It scores each chunk for relevance and importance.
4. Keep the best 20 and send them to the model.

The cost is a little extra waiting time at query time. You choose how many chunks to rerank: more is more accurate, fewer is faster and cheaper.

## Where can this be used?

- **Customer support bots** that must know product details and company rules.
- **Legal or financial analysis**, where a sentence like "revenue grew 3%" means nothing without the company and period.
- **Code search**: the tests included codebases, so explaining where a code snippet lives helps.
- **Research papers and long documents** (the tests also used ArXiv papers, science papers and fiction).
- **Any company knowledge base** too large to fit in one prompt: wikis, manuals, reports, ticket histories.

Anthropic also published a cookbook (example code) to try it.

## Conclusions & takeaways

- Chunks lose their meaning when cut away from their document. Adding a short explanation fixes much of this.
- Combine methods: embeddings + BM25 beats embeddings alone; context beats no context; reranking beats no reranking. The benefits add up.
- Sending 20 chunks to the model worked better than 10 or 5.
- Voyage and Gemini embedding models did best among those tested.
- Tune for your own data: chunk size, embedding model, the instruction used to write the context (for example, adding a glossary of key terms), and the number of chunks.
- **Always run your own evaluations.** These numbers are averages over Anthropic's test sets, not a promise for your data.
- A caution: the reranking tests used Cohere only. The Voyage reranker was not tried.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| RAG | Look up relevant text first, then give it to the AI with your question. |
| Chunk | A small piece of a longer document, usually a few hundred tokens. |
| Embedding | A list of numbers that captures the meaning of text, so similar meanings can be found. |
| BM25 | A classic keyword-matching search that is good at exact words and codes. |
| Contextual Retrieval | Adding an AI-written note about where a chunk comes from, before it is indexed. |
| Reranking | A second pass where another model re-scores the found chunks and keeps the best. |
| Prompt caching | Reusing an already-loaded prompt so the AI does not re-read it every time, saving time and money. |
| Token | A small unit of text (roughly three-quarters of a word) that models count and charge by. |
| Recall@20 | The share of the right chunks that appear in the top 20 results. The article reports "1 minus recall@20", the share that are missed. |
| Failed retrieval | The case where the chunk needed to answer is not among the results. |
