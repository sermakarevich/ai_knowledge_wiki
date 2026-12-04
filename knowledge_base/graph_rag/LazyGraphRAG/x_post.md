> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# LazyGraphRAG: Setting a new standard for quality and cost - Microsoft ResearchYour Privacy Choices Opt-Out IconYour Privacy Choices Opt-Out Icon — X post

## Post

Interesting read on GraphRAG from its builders at Microsoft Research: skip the index, spend at query time.
Cheap concept map, LLM checks top passages.
Whole-dataset answers at 700x lower cost.
Synthetic queries, LLM-judged, one news set.
Lazy or curated?
https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/

## Long version

Interesting read on GraphRAG from its builders at Microsoft Research: skip the index, spend at query time.

A plain text-processing pass builds a cheap concept map over the documents, no LLM summarising upfront, so indexing costs the same as plain vector search. At query time the LLM splits the question into subquestions, checks only the most promising passages against a fixed budget, and condenses the matching claims into an answer. Turn the budget knob for more quality.

The take: structure now, intelligence later. At vector-search cost it wins on specific questions and matches GraphRAG global search on whole-dataset questions at 700x lower query cost; at 4% of that cost it beats everything tested.

Caveat: synthetic queries, LLM-judged, one news set of 5,590 articles. Promising, not proven, verdict: trial.

Where would you spend the budget: lazy search or a curated index?
https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/

## Reply

Microsoft Research Blog, GraphRAG team (2025)

## Media

none

## Why this angle

Core idea: LazyGraphRAG defers all LLM work to query time over a cheap concept graph, carried by the post's line "skip the index, spend at query time".
Chose the 700x cost flip over the 4%-budget sweep because one number with its comparison fits a short post and carries the structure-now take; kept the synthetic-queries caveat since it changes how to weigh the claim.
Dropped the hybrid-index open question and streaming use cases as follow-ups, not the core.
