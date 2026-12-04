> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# GraphRAG for Complex Multi-Hop Reasoning
**In one sentence:** The chunk formalizes standard reasoning, one-shot RAG/GraphRAG, and train-free vs RL-based agentic search, and introduces RAGSearch as a unified benchmark that treats dense RAG and GraphRAG as interchangeable retrieval backends for iterative inference.
## Key points
- Standard LLM reasoning is formalized as `y ~ M(q)`, which relies only on parametric knowledge and fails on knowledge-intensive or multi-hop tasks requiring external information.
- RAG is formalized as retriever `R` plus LLM `M` over corpus `K = {d1, ..., dN}` with `Cq = R(q|K)` and `y ~ M(q, Cq)`, but retrieval is done once before decoding and stays fixed.
- GraphRAG is abstracted as `G = (V, E)` where nodes are textual units (documents, entities, summaries) and edges encode relationships, with retrieval of nodes/paths/subgraphs `Zq ⊆ G` and `y ~ M(q, Zq)`, adding structural inductive bias for multi-hop reasoning and evidence aggregation.
- Like dense RAG, GraphRAG retrieval is typically a single preprocessing step; the work instead benchmarks both under agentic search where retrieval is integrated iteratively during decoding with multi-round adaptive access.
- Agentic search is formalized ReAct-style: at each step `t` the agent reasons in `<think>...</think>`, emits `<search>qt</search>`, receives `It = Retrieve(qt, B)` wrapped in `<information>...</information>`, and ends with `<answer>...</answer>`.
- RAGSearch defines two agentic pipelines: training-free search via structured prompting and heuristic control (cf. Search-o1, GraphSearch), and RL-based search where the policy is optimized on domain-specific data (cf. Search-R1, Graph-R1).
- Train-based context in chunk: Search-R1 [14] teaches an LLM with RL to interleave step-by-step reasoning with multi-turn dense retrieval; Graph-R1 [23] extends multi-turn search to GraphRAG settings.
---
## 3 Preliminary
**Covers:** Section 3 — standard reasoning, RAG, GraphRAG definitions

Standard reasoning:

> "the model generates an answer y conditioned solely on the query: y ~ M(q). While powerful, this formulation relies entirely on the knowledge encoded in model parameters and is limited in its ability to handle knowledge-intensive or multi-hop reasoning tasks that require access to external information."

RAG:

> "Given a query q, the retriever selects a set of relevant documents or text chunks Cq = R(q | K), which are appended to the model input for answer generation: y ~ M(q, Cq)."

> "In most existing RAG pipelines, retrieval is performed once prior to decoding, and the retrieved context remains fixed throughout generation. This static or one-shot retrieval assumption underlies the majority of dense-retrieval-based RAG systems."

GraphRAG knowledge base:

> "We abstract a GraphRAG knowledge base as G = (V, E), where nodes V represent textual units (e.g., documents, entities, or summaries) and edges E encode relationships among them."

GraphRAG inference:

> "Retrieval in GraphRAG typically selects nodes, paths, or subgraphs from G, which are then provided as structured evidence to the LLM: y ~ M(q, Zq), Zq ⊆ G."

Claimed advantage and shared limit:

> "Compared to dense RAG, GraphRAG introduces explicit structural inductive bias that can improve multi-hop reasoning and evidence aggregation. However, similar to standard RAG, GraphRAG retrieval is typically in a single preprocessing step, and the selected evidence is appended to the model input before decoding."

Focus shift:

> "In this work, we focus on benchmarking RAG and GraphRAG under agentic search settings, where retrieval is integrated into inference and performed iteratively during decoding."

## 4–4.1 RAGSearch Benchmark and General Agentic Search Formulation
**Covers:** Sections 4 and 4.1 — benchmark goal, retrieval equation, answer-generation equation

Benchmark goal:

> "RAGSearch treats dense RAG and GraphRAG as interchangeable retrieval backends within a unified agentic search framework, enabling controlled and fair comparison across agentic inference paradigms under standardized settings."

> "An overview of the RAGSearch framework is shown in Figure 2."

Retrieval step (Eq. 1):

`It = Retrieve(qt, B)` — where `It` can be text chunks `Cqt` or subgraph `Zqt`.

Loop properties highlighted in chunk: "(i) retrieval is performed dynamically during inference, rather than as a one-shot preprocessing step; and (ii) the same agentic control logic can operate over different retrieval infrastructures."

Answer-generation process (Eq. 2, as printed):

`P(R,a | P,B) = ∏_t P(Rt | R_<t, P, qt, I_<t) · P(a | R, Iq, q)` split into "Reasoning Process" and "Answer Generation", where `P` is the system template and `Rt` is the reasoning sequence at step `t`.

Control tags verbatim: `<think>` / `</think>`, `<search>` / `</search>`, `<information>` / `</information>`, `<answer>` / `</answer>`.

## 4.2 Training-Free vs Train-Based Agentic Search
**Covers:** Section 4.2 plus train-based note (Search-R1, Graph-R1)

Training-free pipelines:

> "These methods do not learn an explicit control policy; instead, they rely on structured prompting and heuristic control to guide multi-round retrieval and reasoning during inference."

Representative systems named: Search-o1 [21] and GraphSearch [34].

Train-based methods named in chunk header passage:

- "Search-R1 [14] adopts an RL-based training paradigm to teach an LLM to interleave step-by-step reasoning with multi-turn search, typically instantiated with dense retrieval over an external corpus to provide information for each reasoning step."
- "While Graph-R1 [23] extends multi-turn search to the GraphRAG settings."

RAGSearch structure named: "training-free agentic search ... (Section 4.2), and reinforcement-learning–based agentic search, where the agent policy is optimized using domain-specific data (Section 4.3)" with "retrieval backends ... as environments within the benchmark (Section 4.4)".

## Figure 2 details present in chunk
**Covers:** Figure 2 caption region and timeline strip

| Item in chunk | Exact text |
|---|---|
| GraphRAG types strip | Tree-based, KG-based, HyperGraph, Tri-Graph |
| Named methods | Edge et al.; RAPTOR Sarthi et al.; HippoRAG2 Gutiérrez et al.; HyperGraphRAG Luo et al.; LinearRAG Wang et al. |
| Timeline ticks | 2024.04, 2025.02, 2025.03, 2025.10 |
| One-time retrieval example query | "What stadium has a capacity of 71,795 seats and is located on Kirby Drive at South Loop West Freeway?" |
| One-time reasoning snippet | "According to the context, NRG Stadium has a seating capacity of 71,795 …" |
| Agentic trace snippets | "To find out the exact stadium, I first need to identify all the stadiums located on Kirby Drive…", "Based on the context, I still need...", Think 1 / Think 2 / … / Think n, Action 1 / Action 2 / … / Action n, Answer 1 / Answer 2 / … / Answer n |
| RL-training branch labels | "Option: RL Training", "Policy LLM", "Rollout", "Reward Manager", "Update" |
