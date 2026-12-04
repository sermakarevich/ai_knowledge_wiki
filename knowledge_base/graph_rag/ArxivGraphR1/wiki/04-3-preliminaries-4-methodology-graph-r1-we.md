[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Preliminaries and Methodology: Graph-R1 Setup
**In one sentence:** Graph-R1 formalizes GraphRAG as construction → retrieval-pruning → generation and initializes an LLM agent over a knowledge hypergraph with a four-part action space under a fixed prompt template.
## Key points
- GraphRAG is formalized into three stages: (a) knowledge graph construction, (b) graph retrieval, and (c) answer generation.
- Construction maps a collection K = {d1, d2, ..., dN} to a unified graph via GK ~ Σ_{d∈K} π_ext(fd | d), where each fd = {(ri, Vri)} is relation-entity pairs (Eq. 1).
- Retrieval is a two-step process over GK: retrieve candidate reasoning paths Xq = {x1, ..., xm}, then select a relevant subset Zq ⊆ Xq, maximizing the joint likelihood in Eq. (2) with Tx and Tz retrieved/selected path counts.
- Generation is P(y | q, GK) = Σ_{Zq⊆Xq} P(y | q, Zq) · P(Zq | q, GK), separating generation likelihood from retrieval-pruning distribution (Eq. 3).
- Graph-R1 (Figure 3) comprises agent initialization, multi-turn graph interaction, and outcome-directed end-to-end RL optimization.
- Agent initialization provides an LLM-driven agent with knowledge hypergraph environment GH, action space A, state space S, and answer target yq given q.
- Hypergraph construction extracts m n-ary facts π_ext(d) → {(hi, Vhi)}^m_{i=1} per chunk, with shared encoder embeddings ϕ(v) = Enc(v), ϕ(hi) = Enc(hi), yielding GH = (V, EH, ϕ) where each hi ∈ EH connects Vhi (Eq. 4).
- Each action at ∈ A has four sub-actions: Thinking a^think_t (continue vs terminate), Query Generation a^query_t, Graph Retrieval a^ret_t, and Answering a^ans_t.
---
## 3. Preliminaries
**Covers:** Section 3, stages (a)–(c), Eqs. (1)–(3)

| Stage | Formulation in chunk |
|---|---|
| (a) Knowledge Graph Construction | "Given a knowledge collection K = {d1, d2, ..., dN}, the goal is to extract facts fd from each semantic unit d ∈ K into a unified graph GK" via `GK ∼ Σ_{d∈K} π_ext(fd \| d)` (Eq. 1), with "π_ext denotes an LLM-based extractor" and "fd = {(ri, Vri)}, with ri as the relation and Vri = {v1, ..., vn} the entities." |
| (b) Graph Retrieval | "Graph retrieval is formulated as a two-step process over GK: (1) retrieving candidate reasoning paths and (2) pruning irrelevant ones." Conditioned on query q, "the model first retrieves a candidate set Xq = {x1, ..., xm} and then selects a relevant subset Zq ⊆ Xq." Objective: "max_θ E_{Zq∼P(Zq\|q,GK)} [Π^T_x_{t=1} P_θ(xt\|x_<t, q, GK) · Π^T_z_{t=1} P_θ(zt\|z_<t, Xq, q)]" (Eq. 2), "where Tx & Tz are numbers of retrieved & selected paths." |
| (c) Answer Generation | "Given a query q and selected paths Zq, answer generation produces a natural language answer y grounded in graph-based evidence, formulated as: P(y \| q, GK) = Σ_{Zq⊆Xq} P(y \| q, Zq) · P(Zq \| q, GK)" (Eq. 3), "where P(y \| q, Zq) is generation likelihood and P(Zq \| q, GK) is retrieval-pruning distribution." |

## 4. Methodology: Graph-R1 — Overview and 4.1 Agent Initialization
**Covers:** Section 4 intro, Section 4.1, Eq. (4), Table 1

- Overview quote: "In this section, as illustrated in Figure 3, we introduce Graph-R1, including agent initialization, multi-turn graph interaction, and outcome-directed end-to-end RL optimization."
- Initialization quote: "Graph-R1 adopts an LLM-driven agent, initialized with a knowledge hypergraph environment GH, the action space A, the state space S, and the answer target yq, given q."
- Graph Environment GH: "We propose a lightweight method for constructing a knowledge hypergraph GH from given domain knowledge K = {d1, d2, ..., dN}." "For each chunk unit d ∈ K, an LLM-based extractor π_ext identifies m n-ary relational facts, where each comprises a semantic segment hi and a set of participating entities Vhi = {v1, ..., vn}."
- Encoder and hypergraph: "A shared encoder ϕ(·) is then used to generate semantic embeddings for both entities & relations: GH = (V, EH, ϕ), where π_ext(d) → {(hi, Vhi)}^m_{i=1}, and ϕ(v) = Enc(v), ϕ(hi) = Enc(hi)" (Eq. 4), "where each hi defines a hyperedge hi ∈ EH connecting its associated entities Vhi as v ∈ V." "The resulting hypergraph GH encodes n-ary relations with rich semantic grounding."
- Agent Action Space A: "In Graph-R1, each agent action at ∈ A comprises four sub-actions: Thinking a^think_t, which decides whether to continue or terminate reasoning; Query Generation a^query_t, which formulates a retrieval query; Graph Retrieval a^ret_t, which extracts relevant knowledge from the hypergraph; and Answering a^ans_t, which produces a final response if reasoning ends."

### Table 1 — Template for Graph-R1
> "Table 1. Template for Graph-R1. question will be replaced with the specific user query. Note that the knowledge retrieved is placed within <knowledge>...</knowledge> after <query>...</query>."

Verbatim template body:
> "You are a helpful assistant. Answer the given question. You can query from knowledge base provided to you to answer the question. You can query knowledge as many times as you want. You must first conduct reasoning inside <think>...</think>. If you need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge base after <think>...</think>. When you have the final answer, you can output the answer inside <answer>...</answer>. Question: question. Assistant:"
