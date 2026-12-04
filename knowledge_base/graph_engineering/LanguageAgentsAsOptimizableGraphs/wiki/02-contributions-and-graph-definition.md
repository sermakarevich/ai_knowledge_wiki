> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Contributions and Graph Definition
**In one sentence:** The paper unifies language agents as optimizable computational graphs — single agents as directed graphs G = (N, E, F, o) and swarms as composite DAGs — and claims to automatically recombine techniques like Tree of Thought and Reflexion via edge optimization plus per-node self-improvement.
## Key points
- Proof-of-concept goal is to overcome suboptimal agent organization and automatically recombine prompting techniques such as Tree of Thought and Reflexion by optimizing edges in a composite graph.
- Framework also allows each node to self-improve by adapting its prompts based on previous input and task feedback, apart from edge optimization.
- Contribution (1) unifies language agent systems by describing them as optimizable computational graphs.
- Contribution (2) introduces an open-source framework for constructing arbitrary agent systems by recombining fundamental operations, with engineering details in Appendix A.
- Contribution (3) develops optimization methods for nodes and edges, enabling automatic improvement of agent prompts and inter-agent orchestration.
- Contribution (4) validates the framework on MMLU, Mini CrossWords, HumanEval, and GAIA, emphasizing automatic graph optimization.
- Framework is modular and hierarchical, inspired by society of mind (Minsky, 1988; Zhuge et al., 2023): node = fundamental operation, agent = graph of nodes, swarm/composite graph = system of agents whose collective capabilities may exceed individuals.
- Edge optimization is formulated as max_E u_tau(G_E) over 2^d configurations E in {0,1}^d restricted to DAGs, then reformulated as continuous optimization arg max_theta E_{G' ~ D_theta}[u_tau(G')] because utility is non-differentiable from LLM tokenization.
---
## Contributions
**Covers:** Introduction contributions (1)–(4) and proof-of-concept claim

> "As a proof-of-concept, we demonstrate how suboptimal agent organization can be overcome and how existing prompting techniques, such as Tree of Thought and Reflexion, can be automatically recombined by optimizing edges in a composite graph."

> "Apart from edge optimization, our framework allows each node in the graph to self-improve by adapting its prompts based on previous input and task feedback."

| # | Contribution as stated |
|---|------------------------|
| 1 | Unify language agent systems by describing them as optimizable computational graphs |
| 2 | Introduce an open-source framework that allows for constructing arbitrary agent systems by recombining fundamental operations (engineering-level contributions in Appendix A) |
| 3 | Develop optimization methods for nodes and edges, enabling automatic improvements of agent prompts and inter-agent orchestration |
| 4 | Validate framework on MMLU, Mini CrossWords, HumanEval, and GAIA, with emphasis on benefits of automatic graph optimization |

## Modular and hierarchical framework
**Covers:** Section 2.1 framing (society of mind)

> "Taking inspiration from the society of mind (SOM) (Minsky, 1988; Zhuge et al., 2023), we propose to organize intelligence within a modular and hierarchical framework."

| Component | Role as stated |
|-----------|----------------|
| Node | Fundamental operation including, but not limited to, LLM inference, tool use, function calls, and various embodied actions |
| Agent (graph) | Multiple nodes forming a coherent functional entity |
| Swarm / composite graph | Complex system of agents where collective capabilities may exceed those of individual agents |
| Edges within an agent | Define its execution topology |
| Edges between agents | Establish collaboration and communication among them |

## Single language agent as a graph
**Covers:** Section 2.2, single-agent definition and Algorithm 1

> "We model a language agent as a directed computational graph G, defined by a tuple (N, E, F, o), where N is a set of computational nodes, E subset N x N is a set of directed edges, F = {f_n}_{n in N} is a set of computational routines and o in N is an output node."

- Focus is on directed acyclic graphs (DAGs).
- Given input x, graph iteratively executes nodes in topological order; each node n receives input x and output z_n from predecessors pre(n); routine f_n(z_n, x) sends output to successors; graph output y-hat = G(x) is output f_o(z_o, x) from output node o; nodes without predecessors get empty context z.
- Inputs/outputs are strings in natural language in this work, but may take other data types more generally.
- Input x may be a natural-language question; routines include LLM queries with input data from other agents, instructions to generate prompts for web searches gathering task-related information, or tool usage.
- Formalization gives x to each node, but in practice many routines may ignore input and operate solely on predecessor context; output node answer corresponds to answer/solution of input task.

Algorithm 1 Graph Execution (verbatim):

| Step | Content |
|------|---------|
| Require | Computational graph G = (N, E, F, o), input x, empty context z for each node without predecessors |
| Loop | for n in TopologicalSort(N) do; z_n <- {f_v(z_v, x) : v in pre(n)}; end for |
| Ensure | f_o(z_o, x) |

## Swarm as a composite graph
**Covers:** Section 2.2, composite-graph definition

Given K agents {G_k = (N_k, E_k, F_k, o_k)}_{k=1}^K:

| Symbol | Definition as stated |
|--------|----------------------|
| N' | union_k N_k (union of nodes) |
| E' | union_k E_k (union of edges) |
| F' | union_k F_k (union of routines) |
| o' | in union_k {o_k} (output node for composite graph) |
| E | selection of edges subset union_{i != j} N_i x N_j connecting nodes from different agents |
| G_E | (N', E_E, F', o') where E_E = E' union E |
| Constraint | Composite graphs are restricted to DAGs |
| Execution | As in Algorithm 1; newly specified edges represent communication channels between agents |

## Edge optimization setup (beginning)
**Covers:** Sections 2.3–2.3.2 start

> "Given a task tau and its associated utility function u_tau that maps the candidate graphs to real numbers, we formulate an optimization problem about the choice of additional edges."

- Goal: identify edges connecting agents in a swarm, maximizing utility — i.e. most effective patterns of communication and information exchange.
- Potential edges {e_i}_{i=1}^d = E lead to 2^d configurations, E in {0,1}^d, restricted to DAGs; formal problem: max_E u_tau(G_E).
- Notes DAG optimization via pruning was present in first work on "deep learning" with deep feedforward networks (Ivakhnenko et al., 1965; Ivakhnenko, 1968); due to combinatorial DAG complexity, recent studies focus on continuous optimization (Vowels et al., 2022).
- Rationale for continuum: most node executions need one or more LLM queries for moderate-scale applications, and utility is typically non-differentiable due to tokenization of LLMs, even with differentiable DAG sampling — so reformulate as optimizing over continuum of probabilistic distributions over feasible DAGs: `arg max_{theta in Theta} E_{G' ~ D_theta}[u_tau(G')]` (Eq. 1), where D_theta is parameterized distribution and Theta feasible real-valued parameters.
- Parameterization start: assign real-valued theta_i in R to each potential edge e_i; let theta = [theta_1; ...; theta_d] in [0,1]^d; sampling initializes G' <- (N, E) then iteratively samples whether to include edge e_i.
