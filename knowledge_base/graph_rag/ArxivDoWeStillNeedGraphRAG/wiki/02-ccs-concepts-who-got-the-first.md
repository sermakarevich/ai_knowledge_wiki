[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CCS Concepts Who Got the First — Front Matter and Background Setup
**In one sentence:** This chunk carries the paper's front matter and setup, framing dense RAG as structure-free, GraphRAG as explicit graph structure, and agentic search as implicit structure through interaction, then asking whether agents can substitute for graphs and introducing RAGSearch plus related work to answer it.
## Key points
- Dense RAG retrieves and ranks text chunks independently by semantic similarity without explicitly modeling relationships among retrieved units.
- GraphRAG injects explicit graph structure as relational inductive bias to guide multi-step retrieval and reasoning, per Figure 1's contrast.
- Agentic search introduces implicit structure through interaction, using sequential control and multi-round retrieval to organize information access during inference.
- The central question is: can agentic search compensate for the lack of explicit graph structure in dense RAG, or does GraphRAG remain necessary under agentic inference?
- Prior evaluations are deemed inconclusive because of inconsistent protocols, partial test sets, uncontrolled retrieval calls and token usage, and treating GraphRAG as monolithic end-to-end systems rather than reusable retrieval infrastructures.
- RAGSearch is introduced as a unified benchmark treating dense RAG and graph-based RAG as alternative retrieval infrastructures evaluated under unified protocols, matched retrieval budgets, and full test-set evaluation.
- Beyond accuracy, the benchmark reports offline preprocessing cost, online inference efficiency, and stability under agentic control, with code, configurations, and leaderboards released.
---
## Front matter and Figure 1
**Covers:** ACM boilerplate, Figure 1 caption, explicit vs. implicit structure framing

| Item | Text from chunk |
|---|---|
| Figure 1 caption | "Figure 1: Explicit vs. Implicit Structure in RAG Systems." |
| Explicit (GraphRAG) | "GraphRAG relies on explicit graph construction, whereas" |
| Implicit (agentic dense RAG) | "agentic search over dense RAG can induce implicit evidence structure through multi-round retrieval and reasoning." |
| Dense RAG mechanism | "dense RAG retrieves and ranks text chunks independently based on semantic similarity, without explicitly modeling relationships among retrieved units." |
| GraphRAG mechanism | "GraphRAG introduces explicit graph structure, injecting relational inductive bias to guide multi-step retrieval and reasoning." |
| Agentic search mechanism | "Agentic search, in contrast, introduces implicit structure through interaction, using sequential control to organize information access during inference." |

Verbatim quotes:
- "Despite their effectiveness, existing RAG and GraphRAG systems are predominantly designed for a static or one-shot retrieval setting [1, 19, 20], where a fixed set of retrieved documents is provided to the LLM in a single pass."
- "In parallel, agentic search systems [14, 21, 22, 25, 27, 36] have recently emerged as a powerful alternative, shifting retrieval from a static preprocessing step to a dynamic, multi-round process."
- "Can agentic search compensate for the lack of explicit graph structure in dense RAG, or does GraphRAG remain necessary under agentic inference?"

## Motivation: cost and evaluation gaps
**Covers:** GraphRAG preprocessing cost, limits of prior evaluations

- GraphRAG gains on multi-hop and compositional reasoning come with substantial offline preprocessing cost, including entity extraction, summarization, graph construction, and index maintenance.
- Whether such costs are justified becomes increasingly unclear with agentic search, which may reduce reliance on explicit structure via deeper exploration and iterative refinement at inference time.
- Prior studies [14, 19, 23, 37] use inconsistent protocols, partial test sets, and varying compute budgets; for agentic systems, retrieval calls and token usage are rarely controlled.
- GraphRAG methods are typically evaluated as monolithic end-to-end systems [2], rather than as retrieval infrastructures reusable across inference paradigms.

## RAGSearch contributions
**Covers:** Benchmark contributions list

- "A unified benchmark. We introduce RAGSearch, the first and timely benchmark that systematically evaluates dense RAG and multiple representative GraphRAG pipelines as retrieval infrastructures under agentic search systems."
- RAGSearch unifies datasets, LLM backbones, retrieval budgets, and evaluation protocols, enabling controlled comparison across static retrieval and dynamic, agentic inference settings; it covers five representative GraphRAG methods.
- "A comprehensive evaluation. We implement and benchmark both training-free agentic search methods and reinforcement-learning–optimized agentic systems on top of vanilla RAG and" five representative GraphRAG methods.
- "Multi-dimensional analysis. Beyond answer accuracy, RAGSearch reports offline preprocessing cost, online inference efficiency, and stability under agentic control, revealing when agentic search can compensate for structure-agnostic retrieval and when graph-based retrieval remains beneficial despite higher construction cost."

## Related Work (Section 2)
**Covers:** Section 2 — RAG-based reasoning, GraphRAG-enhanced reasoning, Agentic Search

| Direction | Claims from chunk |
|---|---|
| RAG-based LLM reasoning | LLMs hallucinate on domain-specific or knowledge-intensive queries beyond training data; RAG [20] retrieves chunks from an external base; recent work splits into train-free [9, 39] and train-based [12, 32, 38] paradigms. |
| GraphRAG motivation | Standard RAG "may fall short for multi-hop or relational queries where supporting information is distributed across multiple documents"; GraphRAG [3] uses graph-structured representations. |
| RAPTOR [29] | Constructs a hierarchical tree index by recursively clustering and summarizing text chunks, enabling multi-level abstraction retrieval for long-context and multi-hop reasoning. |
| HippoRAG2 [7] | Inspired by hippocampal memory indexing theory; builds an entity-centric corpus graph from extracted facts and applies Personalized PageRank–style propagation for multi-hop, relation-aware evidence. |
| HyperGraphRAG [24] | Constructs the knowledge base as a hypergraph to capture higher-order relations. |
| LinearRAG [40] | Constructs a relation-free hierarchical "Tri-Graph" using lightweight entity extraction and semantic linking, enabling scalable graph-based retrieval without costly relation extraction. |
| Agentic Search | Most GraphRAG still uses single-shot retrieval; Search-o1 [21] interleaves step-by-step reasoning with on-demand retrieval plus a Reason-in-Documents module; GraphSearch [22] jointly queries textual chunks and (truncated in chunk). |

**Covers:** chunks/02-ccs-concepts-who-got-the-first.md (front matter through Section 2 opening, truncated mid-sentence on GraphSearch)
