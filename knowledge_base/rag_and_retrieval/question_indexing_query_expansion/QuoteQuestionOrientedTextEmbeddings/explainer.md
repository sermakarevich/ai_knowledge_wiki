> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# QuOTE: Question-Oriented Text Embeddings — In Plain Language

## What is this about?

QuOTE is a simple twist on how search works inside RAG systems.

Normally, a RAG system cuts documents into small chunks, turns each chunk
into an embedding, and stores those in a vector database. When you ask
a question, it embeds your question and looks for the closest chunks.

The problem: short user questions and long document chunks often "sound"
different to the embedding model, so the right chunk does not rank highly.
This is especially painful for short lookups ("who founded X?") or when many
chunks look alike.

QuOTE's idea: describe each chunk by the questions it can answer, not just by its raw text.

Before anyone searches, an LLM reads every chunk and invents hypothetical
questions that chunk could answer — for example, 10 per chunk. Each question is stored
with its chunk, and each question-plus-chunk pair gets its own embedding.

At search time, your real question is compared against all those
question-flavored embeddings. If your question resembles one of the invented
questions, the underlying chunk bubbles to the top.

In short: index questions, not just passages, so queries meet queries.

## Why does it matter?

Most RAG work has focused on the "G" — better generation, better prompts,
better answer models. Retrieval, the "R", got less attention, yet a wrong
chunk guarantees a wrong or hallucinated answer.

QuOTE matters because it attacks that retrieval gap directly:

- It closes the wording gap between brief queries and detailed passages.
- It helps most where disambiguation is hardest: many similar paragraphs
  under one article, or evidence spread across several documents.
- It moves extra work to index time (a one-time cost) instead of slowing
  down every user query.
- It works across embedding models and does not require a big expensive
  model to invent the questions — even small cheap models help.

The reported results: on SQuAD, Top-1 paragraph accuracy rose from about
67% naive to about 78% with 10 questions per chunk; on Natural Questions gains
were smaller (roughly 61% to 65%); on MultiHop-RAG, Full Match improved from
roughly 10% to about 15–16% at k=5, with partial credit rising from 35–45% to above 50–60% at larger k.

In other words, the same generator and the same embeddings suddenly look
smarter, just because the index speaks the language of questions.

## How does it work?

Think of it in two phases: prepare once, then search fast.

**Phase 1 — Build the index (done once, before any user arrives).**

1. Split the corpus into chunks or passages.
2. For each chunk, ask an LLM: "What questions could this text answer?"
   Generate several — typically around 10–15 per chunk.
3. For each generated question, make a new document: question + original chunk
   glued together, tagged with which chunk it came from.
4. Embed every question-plus-chunk document into the vector database. So one
   original chunk now appears many times, once per invented question.

Prompt wording matters a little: a "complex" prompt that asks for natural,
search-like questions (including how/why, short and long forms, multi-hop
questions combining several facts) beats a plain "generate enough questions"
prompt by a modest margin, mainly at picking the exact paragraph.

**Phase 2 — Answer a user query (done every time).**

1. Embed the user's question.
2. Over-retrieve: instead of fetching k results, fetch k × M (for example,
   k × 5), because several hits may point to the same original chunk.
3. Deduplicate: collapse hits that share the same original chunk, keeping the
   top-k distinct chunks.
4. Feed those final chunks plus the user question to the LLM for answering.

That deduplication step is unique to QuOTE — classical RAG does not need it
because each chunk appears only once.

Why 10–15 questions? Experiments show gains level off beyond that: 20 or 30
questions add index size without much extra accuracy. Letting the LLM decide
the count per chunk also works well in some cases.

Why not generate at query time instead? That is what HyDE does — invent a
hypothetical document per query. It can help accuracy but adds roughly 1–2
seconds per query. QuOTE pays more at indexing (~170s vs ~10s on one SQuAD
subset) but keeps per-query time close to naive search (~141 ms vs ~108 ms),
while HyDE took ~1274 ms per query there.

## Where can this be used?

Anywhere a short question must find a long answer:

- Enterprise search and help centers: brief support queries matched against
  detailed runbooks, policies, or tickets.
- Customer support bots: "how do I reset X?" mapped to the right how-to
  paragraph even when wording differs.
- Wikipedia-style open-domain QA: real Google-like queries over long articles
  where the right paragraph hides among dozens of similar ones.
- Multi-hop research assistants: questions needing two or more documents
  combined — for example, connecting a company name in one article with an
  allegation in another. QuOTE raises both full recovery (all pieces found)
  and partial recovery (at least some pieces found).
- Dense corpora with many lookalike chunks: the denser the article (many
  paragraphs per title), the larger the reported gain — up to 20%+ Top-1
  improvement on the densest SQuAD articles.
- Repeated-query deployments: pay the one-time question-generation cost at
  indexing, then serve many fast queries without per-query LLM overhead.
- Hybrid pipelines: future work suggests embedding some documents as-is and
  others with questions, or feeding live user feedback back into the index.

It is less critical where exact keyword match already wins (names, acronyms,
codes) — there sparse retrieval like BM25 or a hybrid sparse-plus-dense setup
may still be the better first step.

## Conclusions & takeaways

- Represent passages by the questions they answer, and retrieval gets easier
  because queries match questions naturally.
- The recipe is practical: generate ~10–15 questions per chunk at index time,
  embed question-plus-chunk, over-retrieve and deduplicate at query time.
- Gains are largest for exact-paragraph (Top-1) retrieval and in dense,
  ambiguous corpora; title-level retrieval is already near-perfect either way.
- The approach transfers across embedding models and works even with small,
  cheap question-writing models.
- Cost trade-off is favorable for serving: higher one-time indexing cost, only
  slightly slower queries, far faster than per-query generation methods.
- Open directions: learn from real user queries and feedback, auto-tune the
  question-writing prompts, and build hybrid indexes plus scaling rules for
  when question augmentation pays off most.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| RAG | A setup where the AI first searches documents, then writes an answer using what it found. |
| Chunk | A small slice of a document that gets searched and embedded on its own. |
| Embedding | A list of numbers capturing the meaning of a text, so similar meanings sit close together. |
| Vector database | A store for embeddings that can quickly find the nearest neighbors of a query. |
| Top-k retrieval | Keep only the k best-matching chunks to show the answer model. |
| Deduplication | Merging repeat hits that point to the same original chunk so slots are not wasted. |
| HyDE | An alternative trick that invents a fake answer per query at search time; accurate but slow. |
| Dense vs. sparse retrieval | Dense matches meaning via embeddings; sparse matches exact words like names and codes. |
| Reranker | A slower second model that re-sorts the first round of candidates more carefully. |
| Full vs. partial match | Full means all needed documents were found; partial means only some of them were. |
