> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# LazyGraphRAG: Setting a new standard for quality and cost - Microsoft ResearchYour Privacy Choices Opt-Out IconYour Privacy Choices Opt-Out Icon — In Plain Language

## What is this about?

This is about a cheaper, simpler way to let AI answer questions over your own documents.

Normal AI search comes in two flavors, and each is good at only half the job.

Vector search (semantic search) is great at local questions:
who, what, when, and where questions whose answer lives in one or two passages.

GraphRAG is great at global questions:
big-picture questions over the whole collection, like "what are the main themes?"
or "what are the implications for X?"

The problem is that classic GraphRAG is very expensive to set up.
It uses an LLM before you ever ask a question to pull out entities,
describe relationships, and write summaries of every person, place, event, and community.

LazyGraphRAG is a "lazy" alternative from Microsoft Research:
do almost no expensive work up front, and do the smart work only when a question arrives.

Its indexing cost is identical to plain vector search,
about 0.1% of full GraphRAG indexing cost.
You get a graph structure almost for free.

At question time it mixes the two styles:
the precision of vector search with the breadth of GraphRAG.

At vector-search-like question cost it beats vector search, long-context search,
GraphRAG local search, and GraphRAG DRIFT search on local questions,
and matches GraphRAG global search on global questions at more than 700 times lower question cost.

Turn the budget up to about 4% of GraphRAG global-search cost (relevance test budget 500),
and it beats everything tested on both local and global questions.

## Why does it matter?

Because cost decides who can actually use GraphRAG.

If every dataset needs thousands of LLM calls just to build the index,
many teams will never try it.
It is too slow and costly for one-off questions, quick exploration, or changing data.

LazyGraphRAG matters for three practical reasons.

First, it removes the up-front barrier.
You index as cheaply as vector search and still answer both narrow and broad questions well.

Second, it gives one dial for cost versus quality: the relevance test budget.
Spend more at question time, get better answers.
Quality keeps rising from budget 100 to 500 to 1,500.

Third, one flexible mechanism beats the specialists across the whole local-to-global range.
That also makes it a useful yardstick:
a new method can claim "we beat LazyGraphRAG at budget Y on task Z."

The evidence comes from 5,590 licensed AP news articles
and 100 synthetic questions (50 local, 50 global),
judged head-to-head by an LLM on comprehensiveness, diversity, and empowerment.

## How does it work?

Think of classic GraphRAG as cooking everything before guests arrive,
and LazyGraphRAG as cooking to order.

Classic GraphRAG at build time uses an LLM to find entities and relationships,
uses an LLM to summarize every entity and community, and builds a hierarchy of communities.
At question time it answers from those pre-written summaries in a broad sweep.

LazyGraphRAG at build time uses cheap language processing to pull out noun phrases,
links phrases that appear together into a concept graph,
uses graph math to find communities and a hierarchy,
and writes no LLM summaries at all.

Then at question time it works harder, in three moves:

1. Refine the question. An LLM turns your question into 3–5 sub-questions,
   then expands them with matching concepts from the graph.

2. Match broadly but smartly. For each sub-question it ranks chunks
   by similarity (best-first, like vector search), groups them by community,
   then uses a cheap LLM judge to check chunks in community order (breadth-first).
   If a group yields nothing useful for a while, it dives into smaller sub-groups.
   It stops when nothing relevant is left or the relevance test budget runs out.

3. Map and reduce to an answer. From the relevant chunks it builds a small concept map,
   groups related chunks, and uses an LLM to pull out only the claims relevant to each sub-question,
   ranks them to fit a context window, then one final LLM call answers the expanded question.

The key image is iterative deepening:
start wide, test cheaply, go deeper only where there is signal,
and stop when the budget is spent.

## Where can this be used?

Anywhere you have a pile of private text and mixed questions.

News, research, or support archives where people ask both
"what happened on date X?" and "what are the big trends this year?"

One-off investigations you do not want to pre-index expensively,
and exploratory analysis where you do not yet know what you will ask.

Streaming or fast-changing data where rebuilding an LLM index daily is wasteful.

Cost-sensitive products that today can only afford vector search but need better broad answers.

Benchmarking: use LazyGraphRAG at a fixed budget as a baseline
to test whether a fancier approach is really worth it.

It was noted in June 2025 as integrated into Microsoft Discovery
and into Azure Local services in public preview.

## Conclusions & takeaways

LazyGraphRAG shows you do not need expensive up-front LLM summaries to get GraphRAG-quality answers.

Defer the LLM work until the question is known,
combine precise chunk ranking with community-aware breadth,
and control it all with one budget number.

At vector-search-like cost it already wins on narrow questions
and ties the big GraphRAG system on broad questions for 700x less.
At 4% of that big system's cost it wins outright on both.

But the authors do not say everything should be lazy:

- A full GraphRAG index is still useful as readable reports people share.
- A full GraphRAG index plus lazy-style search would likely beat lazy alone.
- A brand-new index designed for lazy search, for example by pre-extracting
  claims and topics, could do best of all.

In short: start lazy when cost, speed, or freshness matter; add heavier indexing only when you need its extra value.

## Jargon decoder

| Term | What it means in plain language |
|------|---------------------------------|
| Vector RAG / semantic search | Search that turns text into numbers and finds passages closest in meaning to your question; precise but narrow. |
| GraphRAG | Search that builds a graph of people, places, and ideas, then summarizes whole neighborhoods to answer broad questions. |
| Local query | A question answered from a few specific passages, like who did what and when. |
| Global query | A question about the whole collection, like main themes or implications for X. |
| Concept graph | A map of important phrases and which ones appear together, built here without an LLM. |
| Community / hierarchy | A cluster of closely linked concepts, grouped into bigger and smaller clusters like neighborhoods and blocks. |
| Relevance test budget | How many chunks the cheap LLM judge may check; the main cost-versus-quality dial. |
| Best-first search | Always look next at the highest-similarity chunk, like following the strongest scent. |
| Breadth-first search | Sweep across all major groups to cover the full width before going deep. |
| Iterative deepening | Start shallow across groups, then dive deeper only into groups that prove useful. |
