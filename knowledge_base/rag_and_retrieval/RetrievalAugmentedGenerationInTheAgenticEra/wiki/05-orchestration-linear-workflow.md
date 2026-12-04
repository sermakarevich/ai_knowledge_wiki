> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Linear Workflow: Fixed Retrieve-Then-Read Orchestration
**In one sentence:** The linear workflow runs each RAG stage exactly once in a fixed order, which is cheap and predictable for simple well-indexed queries but cannot recover from a bad first retrieval or request more evidence mid-generation.
## Key points
- Linear orchestration runs each stage once in a fixed order, with the retrieve-then-read baseline as the standard pattern.
- RAG [4] is the canonical instance: a dense retriever feeds passages to a sequence-to-sequence generator.
- Re2G [55] keeps the linear order and slots a reranker between retrieval and generation.
- MedRGAG [92] extends the chain to three sequential stages for medical QA: retrieve from several medical corpora, generate background documents covering retrieval gaps, then select a final evidence set from retrieved plus generated documents together.
- Most early RAG methods are linear, and linear remains the right default when queries are simple and the corpus is well indexed.
- Limitation 1: a single retrieval cannot recover from a bad first query.
- Limitation 2: a single generation pass cannot request more evidence.
---
## The fixed-order pattern
**Covers:** Section 7.1, lines 3–5

> "The linear workflow runs each stage once, in a fixed order: the retrieve-then-read baseline."

Each stage executes one time; there is no loop, branch, or model-driven decision to repeat a step.

## Canonical instances
**Covers:** Section 7.1, lines 4–6

| Method | Linear arrangement |
|--------|--------------------|
| RAG [4] | Dense retriever → sequence-to-sequence generator (passages fed to generator) |
| Re2G [55] | Retrieval → reranker → generation (reranker slotted between retrieval and generation) |

## Longer linear chain: MedRGAG
**Covers:** Section 7.1, lines 6–9

MedRGAG [92] uses three sequential stages for medical question answering:

1. Retrieve from several medical corpora.
2. Generate the background documents that cover the knowledge gaps the retrieval left.
3. Select a final evidence set from the retrieved and generated documents together.

The chain is longer but still strictly sequential — no stage repeats and no path is chosen at run time.

## When linear is the right default, and where it breaks
**Covers:** Section 7.1, lines 9–12

> "Most early methods are linear, and it remains the right default when queries are simple and the corpus is well indexed."

> "Its limitation is that a single retrieval cannot recover from a bad first query, and a single generation cannot request more evidence."

| Condition | Verdict from source |
|-----------|---------------------|
| Queries simple + corpus well indexed | Use linear (cheapest predictable default; most early methods used it) |
| First query was bad | Fails: no second retrieval to recover |
| Generation needs more evidence | Fails: single generation cannot ask for more |

**Covers:** Section 7.1 (Sec 7.1 Linear, orchestration: linear retrieve-then-read workflow)
