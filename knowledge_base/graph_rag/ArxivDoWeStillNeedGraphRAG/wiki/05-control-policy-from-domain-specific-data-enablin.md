> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Control Policy from Domain-Specific Data, Enabling Adaptive Retrieval
**In one sentence:** RAGSearch keeps retrieval backends and interaction protocol fixed and learns only the agent policy via GRPO on trajectory-level correctness + format rewards, enabling a controlled comparison of training-free versus RL-learned control over identical dense RAG and GraphRAG infrastructures.
## Key points
- Agentic search is formulated as RL where LLM-parameterized policy πθ interacts with retrieval environment B (dense RAG or GraphRAG) to produce trajectory τ = (s1, a1, ..., sT, aT) ending in answer y with trajectory reward r(q, y, τ), maximizing E over q∼D and τ∼πθ(·|q,B).
- Optimization uses Group Relative Policy Optimization (GRPO): sample K trajectories per query, normalize rewards within the group to compute relative advantage Â(τi), then upweight positive-advantage trajectories under clipping and KL regularization toward πref with strength β.
- Rewards are trajectory-level and identical across backends — (i) outcome-based correctness (e.g., exact match or task-specific accuracy) plus (ii) format-based adherence — so learned differences reflect policy × retrieval-infrastructure interaction, not reward design.
- Backends and protocol stay unchanged under RL; only the policy is optimized with domain-specific supervision, allowing systematic comparison of training-free vs learned control and how policy learning interacts with explicit graph structure.
- RAGSearch instantiates six interchangeable backends behind a unified interface: one unstructured dense RAG baseline (semantic similarity over text chunks) plus five GraphRAG variants (Tree-based GraphRAG and RAPTOR, Entity-graph HippoRAG2, HyperGraph HypergraphRAG, Tri-Graph LinearRAG).
- All GraphRAG backends require offline graph construction but are accessed via the same agentic protocol without backend-specific agent changes, enabling direct dense-vs-graph comparison under both training-free and RL-based inference.
- Experiments target five research questions (RQ1–RQ5) on six QA datasets — General QA: NQ, PopQA, TriviaQA; Multi-hop QA: HotpotQA, Musique, 2WikiMultiHopQA — with Table 1 reporting Contain Exact Match (EM) across single-shot, training-free, and RL-based systems.
---
## RL-Based Agentic Search Formulation
**Covers:** Section 4.3 (RL formulation, GRPO, Reward Design, Remark) through Section 4.4–5.1 + Table 1

Following Search-R1 and Graph-R1, agentic search is an RL problem where agent policy πθ is parameterized by an LLM with trainable parameters θ. Given query q, the agent interacts with retrieval environment B (dense RAG or GraphRAG) and generates:

> τ⁽ⁱ⁾ = (s₁⁽ⁱ⁾, a₁⁽ⁱ⁾, ..., sT⁽ⁱ⁾, aT⁽ⁱ⁾)

Each action aₜ is a retrieval-related decision or a termination action producing final answer y. Scalar reward r(q, y, τ) is assigned to the entire trajectory after termination. Learning objective (4):

> max_{πθ} E_{q∼D, τ∼πθ(·|q,B)} [r(q, y, τ)]

Verbatim claim:

> "This formulation directly optimizes sequence-level agent behavior, allowing the policy to learn task-specific retrieval and reasoning patterns."

To optimize, RAGSearch adopts Group Relative Policy Optimization (GRPO), as used in Search-R1 and Graph-R1. For each training query q, the agent samples a group of K trajectories {τ⁽¹⁾, ..., τ⁽ᴷ⁾} under the current policy. Each trajectory receives reward r⁽ᵏ⁾, normalized within the group to relative advantage Â(τᵢ). The policy is updated by increasing likelihood of positive-advantage trajectories, constrained via KL regularization toward fixed reference πref (Eq. 5, L_GRPO(θ) with likelihood ratio ρθ, clipping function g_{ε}, and β controlling regularization strength).

Verbatim claims:

> "GRPO avoids explicit value-function learning and has been shown to be effective for training long-horizon LLM-based agents."

## Reward Design
Rewards are defined at the trajectory level and focus on task correctness and output validity:

- (i) outcome-based reward measuring answer correctness (e.g., exact match or task-specific accuracy);
- (ii) format-based reward encouraging the agent to follow the expected interaction and answer format.

> "Importantly, the same reward formulation is applied across dense RAG and GraphRAG retrieval environments, ensuring that learned differences in agent behavior reflect the interaction between the policy and the retrieval infrastructure rather than differences in reward design."

Remark (unified perspective):

> "RL-based agentic search can be viewed as learning an adaptive control policy within the same agentic framework introduced in Sections 4.1 and 4.2. The retrieval backends and interaction protocol remain unchanged; only the agent's policy is optimized using domain-specific supervision."

> "This allows RAGSearch to systematically compare training-free and learned agentic control over identical RAG and GraphRAG infrastructures, and to assess how policy learning interacts with explicit graph structure under agentic search."

## Retrieval Backends in RAGSearch (Section 4.4)
RAGSearch instantiates a fixed set of retrieval backends as interchangeable environments. All backends expose a unified retrieval interface and differ only in how external knowledge is organized and accessed.

| Backend type | Backend | Mechanism in chunk |
|---|---|---|
| Dense baseline | Dense RAG | Indexes corpus as unstructured text chunks; retrieves via semantic similarity search |
| Tree Based | GraphRAG [3] | Hierarchical communities for multi-hop evidence aggregation |
| Tree Based | RAPTOR [29] | Retrieves evidence from a recursive summarization tree |
| Entity Graph Based | HippoRAG2 [7] | Entity-centric graph representations |
| HyperGraph Based | HypergraphRAG [24] | Captures higher-order relations via hyperedges |
| Tri-Graph Based | LinearRAG [40] | Lightweight linear structure over retrieved content |

> "All GraphRAG backends incur offline preprocessing to construct their graph representations but are accessed through the same agentic interaction protocol described in Section 4.1, without backend-specific agent modifications."

> "This standardized setup enables direct comparison between dense and graph-structured retrieval under both training-free and RL-based agentic inference."

## Experiments Setup and Table 1 (Section 5–5.1)
Research questions stated in chunk:

- RQ1: Can agentic search compensate for the absence of explicit graph structure in dense RAG?
- RQ2: Does explicit graph structure continue to provide benefits under training-free agentic search?
- RQ3: How does policy learning via reinforcement learning interact with different retrieval infrastructures?
- RQ4: How do RAG and GraphRAG differ in their robustness and stability under agentic inference?
- RQ5: What impact do different modules have in agentic systems?

Datasets (Sec. 5.1.1): six standard QA datasets [15]: (1) General QA: Natural Questions (NQ) [18], PopQA [26] and TriviaQA [16]; (2) Multi-hop QA: HotpotQA [35], Musique [31] and 2WikiMultiHopQA (2Wiki) [11]. Details in Appendix A.

Sec. 5.1.2 (partial in chunk): "To investigate whether GraphRAG remains necessary under agentic inference, we adopt" — truncated in chunk.

Table 1: Overall Contain Exact Match (EM) for single-shot inference, training-free agentic systems, and RL-based agentic systems. ♠ denotes best result among five GraphRAG variants. ↑ and ↓ indicate, for same method, performance difference between graph-based and dense-retrieval-based RAG; † denotes in-domain dataset, ★ denotes cross-domain dataset.

| System | Methods | NQ† | PopQA★ | TriviaQA★ | HotpotQA† | 2Wiki★ | Musique★ |
|---|---|---|---|---|---|---|---|
| Single-shot | Qwen-2.5-7B-Dense | 46.62 | 32.14 | 58.60 | 19.00 | 35.53 | 20.99 |
| Single-shot | Qwen-2.5-7B-GraphRAG♠ | 48.31 (↑1.69) | 32.82 (↑0.68) | 57.65 (↓0.95) | 46.70 (↑27.70) | 62.56 (↑27.03) | 47.95 (↑26.96) |
| Training-free | Search-o1-7B-Dense | 38.20 | 25.57 | 58.74 | 33.76 | 29.64 | 12.62 |
| Training-free | Search-o1-7B-GraphRAG♠ | 38.34 (↑0.14) | 28.01 (↑2.44) | 59.50 (↑0.76) | 42.75 (↑8.99) | 65.56 (↑35.92) | 32.44 (↑19.82) |
| Training-free | GraphSearch-7B-Dense | 58.27 | 36.29 | 68.70 | 38.22 | 47.43 | 13.33 |
| Training-free | GraphSearch-7B-GraphRAG♠ | 61.22 (↑2.95) | 44.77 (↑8.48) | 72.47 (↑3.77) | 58.64 (↑20.42) | 79.88 (↑32.45) | 55.26 (↑41.93) |
| RL-based | Search-R1-7B | 48.72 | 33.10 | 63.96 | 35.76 | 33.56 | 14.42 |
| RL-based | Graph-R1-7B♠ | 46.71 (↓2.01) | 36.23 (↑3.13) | 66.21 (↑2.25) | 53.42 (↑17.66) | 66.25 (↑32.69) | 40.82 (↑26.40) |
