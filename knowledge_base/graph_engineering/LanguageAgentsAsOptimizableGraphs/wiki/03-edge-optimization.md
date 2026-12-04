> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Edge Optimization
**In one sentence:** Graph edges are sampled into a DAG with per-edge probabilities (skipping cycle-creating edges) and the edge-distribution parameters θ are optimized with REINFORCE using an unbiased utility estimate and gradient-ascent update.
## Key points
- For each candidate edge e_i, it is considered for inclusion in G′ for all i's: if adding e_i creates a cycle in the current G′, it is not included.
- Otherwise a non-cycle-creating edge is added to G′ with probability θ_i.
- The objective in Equation (1) is optimized with the REINFORCE algorithm (Williams, 1992) via a gradient-ascent variant such as Adam (Kingma & Ba, 2014) with unbiased gradient estimation.
- The gradient estimate uses M mutually independent samples G_1, G_2, …, G_N ∼ D_θ and an independent unbiased utility estimate û_τ(G_i) for each i.
- Algorithm 2 ("Edge Optimization with REINFORCE") requires a parameterized distribution D_θ over computation graphs, an unbiased utility estimator û_τ(·), and a learning rate α, then initializes θ ∈ R^d and repeats sampling plus the θ update until termination.
- The same chunk also introduces node optimization (§2.4): each node routine f_{n,p_n} is parameterized by a prompt p_n, and prompts interact because connected nodes affect each other, so the stated hypothesis is that updating each node-level prompt individually while holding others fixed suffices per step.
- Node-prompt improvement uses a function I mapping (prompt, function description, node input-output pairs with annotations such as quality measures) to an improved prompt, with history sets h_n and iterative update p_n ← I(h_n, p_n, d_n) per Algorithm 3.
---
## Edge sampling and DAG construction
**Covers:** edge-inclusion rule for G′

- Rule as stated in the chunk:
> "whether to include edge ei in G′ for all i's. If including ei causes a cycle in current G′, then the edge would not be included. Otherwise, add the edge to G′ with probability θi."
- Mechanism: cycle check first (guarantees acyclicity of the sampled graph); only acyclic-safe edges are admitted stochastically with parameter θ_i.

## Optimization algorithm (REINFORCE)
**Covers:** §2.3.3, Equation (2) and Algorithm 2

- Objective and method:
> "To optimize the objective function (Equation (1)), we apply the REINFORCE algorithm (Williams, 1992) by applying a gradient ascent variant (e.g., Adam (Kingma & Ba, 2014)) with an unbiased gradient estimation:"
- Gradient estimator, Equation (2):
> "∇_θ E_{G_E ∼ D_θ}[u_τ(G_E)] ≈ (1/M) Σ_{i=1}^{M} û_τ(G_i) ∇_θ log(p_θ(G_i)), (2)"
- Sampling and estimator conditions:
> "where G1, G2, ..., GN ∼ Dθ are mutually independent and û_τ(Gi) is an independent unbiased estimate of u_τ(Gi) for all i and some M ∈ N."
- Algorithm 2, verbatim requirements and loop:
> "Algorithm 2 Edge Optimization with REINFORCE"
> "Require: A parameterized probabilistic distribution over computation graphs Dθ, an unbiased utility estimator û_τ(·), and a learning rate α."
> "Initialize θ ∈ R^d."
> "while terminate condition not met do"
> "Sample Gi ∼ Dθ for i = 1, 2, ..., M."
> "Update θ ← θ + (α/M) Σ_{i=1}^{M} û_τ(Gi) ∇_θ log(p_θ(Gi))."
> "end while"
- The chunk notes Algorithm 2 "describes the optimization algorithm with vanilla gradient ascent."

## Node optimization (context present in chunk)
**Covers:** §2.4 (node-level prompts, function I, Algorithm 3 setup)

- Each node implements "a fundamental operation, such as querying an LLM, using a tool, calling an API, etc.", and most involve prompting an LLM; optimizing node prompts is stated as crucial.
- Contrast with single-prompt work:
> "Unlike many other works on prompt optimization, which optimize a single global prompt (e.g., Yang et al., 2023; Pryzant et al., 2023; Deng et al., 2022), our node optimization problem naturally involves several operations where each of them consists of a node-level prompt."
- Complexity and separation of concerns:
> "the optimization problem is more complex due to prompts affecting how other prompts operate on connected nodes."
> "our graph representation leads to a separation of concerns where each node has a specific purpose with its own associated prompt."
- Hypothesis:
> "we hypothesize that, for every optimization step, it is sufficient to update each node-level prompt individually, assuming that all other prompts are fixed."
- Parameterization: "Consider a parameterized computational graph GP = (N, E, F^P, o), where F^P = {f_{n,p_n}} are computational routines, each parameterized by a prompt p_n to be optimized for all n ∈ N."
- Each routine f_{n,p_n} ∈ F has a natural-language intended-function description d_n; example given: "a suitable description for a node designed to write Python programs would be 'a Python code generator'."
- Improver function I: "existing prompt optimization methods, such as OPRO (Yang et al., 2023), can be described as a function I that iteratively maps a prompt, a function description, and a set of node input-output pairs (which may include annotations such as a quality measure for each pair) to an improved prompt."
- Worked example in chunk: prompt "generate Python code", description "a Python code generator", pair "Input: evaluate two divided by one as an integer. Output: 2 / 1" where execution yields 1.0; improved prompt returned: "generate Python code and pay attention to data types".
- Iterative procedure: initialize empty history h_n per node n ∈ N; execute G_P(x) on sampled x per Algorithm 1; append ((z_n, x), f_{n,p_n}(z_n, x)) with context vector z_n from predecessors to h_n; update p_n ← I(h_n, p_n, d_n) for all n ∈ N.
- Algorithm 3 header as stated:
> "Algorithm 3 Node Optimization"
> "Require: A parameterized graph GP = (N, E, F^P, o), natural language function descriptions D = {d_n}_{n∈N}, and a distribution of inputs D_X."
> "Initialize pn for all n ∈ N."
> "Initialize hn ← ∅ for all n ∈ N."

## General applicability (fragment in chunk)
**Covers:** §2.5 opening sentences only

- "Frameworks such as AutoGPT (Torantulino et al., 2023) and LangChain (Chase, 2022) have set a standard for flexibility and reusability in various language-based tasks."
- "Our framework, GPTSwarm, introduces a graph-based design of agents and swarms."
- Claimed benefit in fragment: "This design further simplifies the reuse of modular components (nodes & agents) and the integration of such modules."
- Example fragment: "For instance, GPTSwarm supports 41 types of file analysis, web search (e.g., Google Search)," — sentence is cut off in the chunk, so no further claim is recorded.

**Covers:** edge-inclusion rule; §2.3.3 Edge Optimization with REINFORCE (Eq. 2, Algorithm 2); §2.4–§2.5 fragments as present in chunk 03
