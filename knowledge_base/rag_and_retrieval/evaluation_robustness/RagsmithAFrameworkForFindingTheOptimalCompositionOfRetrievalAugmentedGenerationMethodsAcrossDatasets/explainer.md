> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# RAGSmith: A Framework for Finding the Optimal Composition of Retrieval-Augmented Generation Methods Across Datasets — In Plain Language

## What is this about?

Imagine you ask an AI assistant a hard factual question, like "What are the side effects of this drug?" or "What does this theorem actually say?"

A plain language model answers from memory — and sometimes makes things up.

Retrieval-Augmented Generation (RAG) fixes this with a simple idea: look things up first, then answer using what you found.

RAGSmith is about a harder question: how do you build the *best* look-things-up-first system?

A real RAG system is not one trick. It is a chain of choices:

- How do you split documents into chunks?
- How do you rewrite or expand the user's question?
- How do you search: by keywords, by meaning, or both?
- How do you re-rank and filter the candidates?
- How do you stitch evidence together and order it in the prompt?
- How do you check and fix the final answer?

RAGSmith treats the whole chain as one design problem. It defines nine stages, with many options at each stage — 46,080 possible pipelines in total — and then automatically searches for the best complete recipe for each dataset.

Tested on six Wikipedia-based areas — Mathematics, Law, Finance, Medicine, Defense Industry, and Computer Science, 100 questions each — the automatically found recipes beat simple "naive" RAG by 3.8% on average, ranging from 1.2% to 6.9%.

## Why does it matter?

Most teams tune RAG the greedy way: pick the best retriever, then the best reranker, then the best prompt trick — each tested on its own — and glue the winners together.

RAGSmith shows why that breaks down: parts interact.

A retriever that looks great with one reranker can flop with another. An expansion trick that helps short factual questions can add noise elsewhere. A summarizer that saves tokens can throw away the exact fact the answer needed.

Three practical lessons fall out:

1. There is no universal best RAG. What works for tidy medical articles can fail on long legal documents with uneven section lengths.
2. Joint testing beats isolated testing. You have to score whole pipelines, not parts.
3. Small automatic search pays off. RAGSmith checks only about 100 candidates — roughly 0.2% of the space — and still finds reliably better setups.

It also reveals a limit: current RAG tricks are much better at finding and organizing facts than at deep interpretation. Factual and long-answer questions improve a lot; questions needing inference improve much less.

## How does it work?

Think of RAGSmith as a cooking contest for RAG recipes.

Step 1: Define the menu.

Every pipeline has nine slots: enrich chunks before search, expand the query, retrieve candidates, re-rank them, filter them, add neighboring context, optionally compress, build the prompt, and revise the answer at the end.

Step 2: Breed recipes with evolution.

Trying all 46,080 combinations would be far too slow, so RAGSmith uses a genetic algorithm:

- Start with 16 random recipes.
- Score each one on real questions.
- Keep the best 5, mix and mutate them to make new recipes.
- Repeat for up to 20 rounds, skipping any recipe already tried thanks to caching.

The score is simple: half retrieval quality (did we find the right passages, and rank them well?) and half answer quality (does an LLM judge like the answer, and is it semantically close to the reference?).

Step 3: Learn what generalizes and what adapts.

Two picks win everywhere: plain vector search for retrieval, plus a self-check-and-revise step at the end. That is the "robust backbone."

Everything else adapts to the dataset:

- Mathematics gets section labels on chunks, so an "Examples" chunk stays linked to its theorem.
- Dense, terminology-rich areas like Medicine skip query expansion — there is already plenty of evidence, and extra queries add noise.
- Sparse areas like Computer Science love multi-query expansion to cover the small search space.
- Crowded candidate sets get a fast hybrid reranker; smaller sets get a careful cross-encoder.
- Uneven documents like Law get flexible segment extraction; uniform ones get fixed neighbor context.
- Long contexts get "best passages first and last" ordering to fight the model's tendency to forget the middle.
- Passage compression is never picked: squashing evidence loses more than it saves.

## Where can this be used?

Anywhere an assistant must answer from a specific collection of documents:

- Customer support over help centers, tickets, and manuals.
- Medical, legal, and finance assistants that must ground claims in trusted sources.
- Enterprise search over wikis, code names, acronyms, and fast-changing internal docs.
- Technical tutoring — math, programming, engineering — where definitions, steps, and examples must stay connected.
- Evaluation teams that need a repeatable way to pick a pipeline per new corpus instead of hand-tuning.

The framework is also extensible: new tricks, such as graph-based retrieval, can be added as new menu options and searched the same way.

## Conclusions & takeaways

- Treat RAG as architecture search, not parts shopping. Score complete pipelines end to end.
- Start with the proven backbone: vector retrieval plus answer reflection and revision.
- Then adapt: match query expansion, reranking, context enrichment, and prompt ordering to chunk density, document structure, and question mix.
- Do not compress away evidence with today's roomy context windows — enrich instead.
- Expect bigger wins on factual and explanatory questions than on questions needing judgment or inference.
- Budget matters: better reranking and revision cost extra tokens and latency, so future versions should optimize for cost too.
- The headline number: about +3.8% overall across six domains, up to +12.5% in retrieval and +7.5% in generation — from searching less than 1% of the design space.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| RAG | Answering by searching documents first, then writing the answer from what was found. |
| Naive RAG | The simplest version: embed the question, fetch similar chunks, paste them into the prompt. |
| Vector retrieval | Search by meaning using numeric embeddings, not just matching words. |
| Query expansion | Rewriting one question as several related queries to catch more evidence. |
| Reranker | A second, more careful judge that re-orders the first batch of search hits. |
| Cross-encoder | A precise but slower reranker that reads the query and passage together. |
| Chunking | Splitting long documents into small pieces the search index can handle. |
| Contextual chunk header | A label like "this chunk is from the Fourier Transform section" added before search. |
| Long-context reorder | Putting the best passages at the start and end of the prompt, where models pay most attention. |
| Reflection / revision | The model re-reads its draft, checks support, and fixes unsupported claims. |
| Genetic search | Improving recipes by keeping winners, mixing them, and adding small random tweaks. |
| LLM-Judge | Using a strong language model to grade answer quality. |
