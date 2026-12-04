> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning — In Plain Language

## What is this about?

Imagine asking a question about a long report where the answer is split
across a paragraph on page 5, a chart on page 12, and a table on page 20.
A normal search engine finds one piece and stops. This paper asks: can an
AI find all the pieces *and* connect them in the right order?

That "connection pattern" is what the authors call the evidence topology:
which bits of evidence matter, and how they link together.

To test this, they built TopoGraphRAG-Bench: 2,024 questions spread over
201 long, visually rich documents (manuals, reports, and similar layouts).
About 15% are simple single-fact lookups, 50% are two-step chains, and
35% need combining 3–6 separate facts. Nearly 4 in 10 questions force the
system to cross modalities — for example, reading a figure and then a
paragraph of text.

Each question was built bottom-up from real layout pieces (a text block,
a figure, a table), so every answer can point at the exact boxes on the
exact pages it came from.

## Why does it matter?

Most earlier tests for GraphRAG — AI that stores knowledge as a network
of entities and relationships — only checked text. They chopped documents
into paragraphs and ignored charts and tables.

Meanwhile, tests for multimodal AI (text plus images) checked whether the
system could read a chart, but not whether it could follow a chain of
clues across a whole document.

Real documents do not work that way. A company name in a paragraph may
point you to a sales chart, whose trend only makes sense next to a table
of numbers. If the AI cannot follow that trail, it guesses — or cites the
wrong page.

This benchmark closes that gap. It checks whether the system recovers the
*intended trail*, not just whether it stumbles onto the right final word.
It even throws away questions that can be answered by shortcut: if a
question is solvable from one snippet alone, or without looking at the
image, it is removed.

## How does it work?

Think of the construction as baking the trail into the question.

First, every document is split into evidence units: each paragraph, figure,
or table keeps its document ID, page number, layout box, and modality
(text, figure, or table). Figures and tables also get OCR text, captions,
and machine-written descriptions so entities can be found inside them.

Second, the builders find shared entities — a person, product, date, or
metric that appears in several units. These are the "anchors" that link
one box to another.

Third, they write three kinds of questions from those anchors:

- Single-hop: one box holds the whole answer. Tests basic grounding.
- Bridge-chain: two mini-questions joined by a shared entity. The first
  asks for the entity indirectly ("the company with the steepest 2023
  rise"), the second uses that entity to ask about another box. The final
  question hides the entity name, so you must solve hop one to find hop two.
- Synthesis: one entity appears in five or more boxes; after removing
  duplicates, at least three distinct facts remain. The question asks for
  a trend, comparison, contradiction, or causal summary across them.

Fourth, counterfactual checks filter out weak questions: bridge questions
answerable from either hop alone are dropped, cross-modal questions
answerable from text only are dropped, and synthesis questions where
leaving one fact out still gives the same answer are dropped. Two expert
reviewers audited 15% of the set for correctness and grounding.

Scoring then has two halves. Retrieval is judged on whether the system
ranks the right boxes (and the middle link, like the bridge entity) above
distractions. Generation is judged on four things: is the final answer
right, is every claim backed by what was retrieved, does it actually
answer the question, and does it show the required middle steps.

## Where can this be used?

Anywhere people ask hard questions over long, mixed-format documents:

- Enterprise search over reports, manuals, and slide decks where tables
  and figures carry the key numbers.
- Financial or legal review, where a claim in text must be checked against
  a chart plus a footnote table.
- Technical support, where a symptom description leads to a diagram, which
  leads to a parts table.
- Building better AI assistants: the results tell developers whether to
  invest in layout maps, image-to-text alignment, or multi-fact combining
  rather than just bigger text search.

The follow-up test on 60 financial and legal documents (473 extra
questions) shows the same construction recipe works outside the original
document collection, so teams can reuse it on their own files.

## Conclusions & takeaways

- Multimodal GraphRAG (systems like RAG-Anything and MegaRAG) wins overall:
  best retrieval around 0.81 precision / 0.72 recall, best answers around
  0.53 accuracy with up to 0.99 faithfulness and 0.73 step coverage.
- But "best" is still fragile. Accuracy on pure text chains (~50–63%) falls
  below 10% for text-only systems when the chain runs figure-to-table or
  table-to-figure. Step-by-step coverage shows the same collapse.
- Seeing the page is not enough. Page-image retrieval (VisRAG) sees every
  pixel yet scores under 50% on bridge step coverage and around 23% on
  cross-modal synthesis — it lacks fine-grained links between boxes.
- Retrieval alone does not predict answers. One system retrieves best while
  another writes more faithful, complete answers, so lining up and combining
  evidence matters as much as finding it.
- Cheapest is not smartest: visual page search indexes in seconds per
  document, while graph systems spend thousands of seconds and millions of
  tokens building entity networks — the cost of structure.
- Bottom line: future document AI needs to model page layout, align visual
  and textual clues explicitly, and track which reasoning step each box
  plays — not just stuff more text into a graph.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| GraphRAG | AI search that stores facts as a network of people, things, and links instead of a flat pile of paragraphs |
| Evidence topology | The intended trail of clues: which boxes matter and how they connect (one hop, a chain, or a group) |
| Evidence unit | One citable box on a page: a paragraph, a figure, or a table, with its page and position recorded |
| Single-hop | A question answered from one box alone |
| Bridge-chain | A two-step question where step one names a thing indirectly and step two asks about that thing elsewhere |
| Bridge entity | The shared name or value that links the two hops, e.g. a company appearing in both text and chart |
| Multi-source synthesis | Combining 3–6 separate facts into one summary, trend, comparison, or cause |
| Cross-modal | Needing more than one format, e.g. a figure plus a paragraph, to answer |
| Counterfactual validation | Deleting a clue or a modality and re-testing, to prove each piece was truly needed |
| Step coverage | Share of required middle steps (bridge plus target, or each synthesis fact) actually shown in the answer |
| Faithfulness | Share of the answer's claims that are backed by the retrieved boxes, not invented |
| Layout-grounded | Tied to an exact page and box, so every claim can be pointed at on the document |
