---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Language Agents as Optimizable Graphs

### Q1. In GPTSwarm, what are nodes, edges, agents, and swarms?

> [!tip]- Answer
> Nodes are operations such as LLM inference or tool use, and edges are the information flow between operations. An agent is a graph of nodes, while a swarm is a composite graph where each subgraph is a collaborative agent. Collaboration is information flow between graphs and orchestration is the edge topology of the composite graph. See [[wiki/01-gptswarm-overview|GPTSwarm Overview]].

### Q2. What are the paper's four contributions and its proof-of-concept claim?

> [!tip]- Answer
> The contributions are unifying language agents as optimizable graphs, releasing an open-source framework for recombining operations, developing node and edge optimizers, and validating on MMLU, Mini CrossWords, HumanEval, and GAIA. The proof-of-concept claim is that suboptimal agent organization can be overcome and techniques like Tree of Thought and Reflexion automatically recombined via edge optimization. Nodes additionally self-improve by adapting prompts from input and task feedback. See [[wiki/02-contributions-and-graph-definition|Contributions and Graph Definition]].

### Q3. How is a single language agent formalized and executed as a graph?

> [!tip]- Answer
> A single agent is a directed acyclic graph G = (N, E, F, o), with nodes N, directed edges E, routines F = {f_n}, and output node o. Algorithm 1 executes nodes in topological order, where each node receives the input x plus predecessor outputs z_n and sends f_n(z_n, x) to successors. The graph output is f_o(z_o, x) from the output node, with inputs and outputs as natural-language strings. See [[wiki/02-contributions-and-graph-definition|Contributions and Graph Definition]].

### Q4. How is a swarm formalized as a composite graph, and what is the edge-optimization objective?

> [!tip]- Answer
> Given K agents, the composite graph unions their nodes, edges, and routines, selects cross-agent edges E from pairs in different agents, and forms G_E = (N', E' ∪ E, F', o') restricted to DAGs. The discrete objective is max_E u_τ(G_E) over 2^d configurations, reformulated as arg max_θ E_{G' ∼ D_θ}[u_τ(G')] over distributions because LLM tokenization makes utility non-differentiable. Execution follows Algorithm 1, with new edges acting as inter-agent communication channels. See [[wiki/02-contributions-and-graph-definition|Contributions and Graph Definition]].

### Q5. How are edges sampled to keep graphs acyclic, and how is θ optimized?

> [!tip]- Answer
> Each candidate edge e_i is considered in turn: if adding it creates a cycle in the current G′, it is skipped, otherwise it is added with probability θ_i. The Equation (1) objective is optimized with REINFORCE via a gradient-ascent variant such as Adam, using the unbiased estimate (1/M) Σ û_τ(G_i) ∇_θ log p_θ(G_i) over M independent samples. Algorithm 2 initializes θ ∈ R^d, samples M graphs per step, and applies the θ update until termination. See [[wiki/03-edge-optimization|Edge Optimization]].

### Q6. How does node optimization improve per-node prompts?

> [!tip]- Answer
> Each routine f_{n,p_n} is parameterized by its own prompt p_n with an intended-function description d_n, and the hypothesis is that updating each prompt individually while holding others fixed suffices per step. An improver function I maps the current prompt, description, and history h_n of input-output pairs with quality annotations to an improved prompt via p_n ← I(h_n, p_n, d_n). Histories accumulate by executing G_P(x) on sampled inputs and appending each node's context and output. See [[wiki/03-edge-optimization|Edge Optimization]].

### Q7. What is the MMLU adversarial setup, and what does edge optimization achieve there?

> [!tip]- Answer
> The swarm has k truthful Input-Output agents plus k adversarial agents that manipulate the LLM into wrong answers, with the final answer by majority vote and no corrective LLM query. Optimization runs REINFORCE for 200 iterations with 4 graph samples per iteration on MMLU dev problems using GPT-4-Turbo at temperature 0.2, scored on the first 10% of the validation set. The optimized swarm asymptotically matches the single-IO-agent baseline, showing adversaries are filtered out. See [[wiki/04-node-optimization-and-generality|MMLU Adversarial Setup]].

### Q8. When does the swarm beat rather than merely match the MMLU baseline, and what do the Mini Crosswords agents look like?

> [!tip]- Answer
> Identically prompted IO agents show no gain, but 7 IO agents with different role prompts improve 2.1% ± 1.1% over the baseline averaged across 5 seeds after edge optimization. Mini Crosswords uses a 20-problem subset to test whether edges determine algorithmic structure, combining a word-by-word branching TOT agent, a greedy-plus-critic Reflexion agent, and a 3-node COT agent doing per-node brute-force subset selection scored by the LLM. See [[wiki/04-node-optimization-and-generality|MMLU Adversarial Setup]].

### Q9. What are the Mini Crosswords edge-optimization results, and why is the density control important?

> [!tip]- Answer
> With GPT-3.5-Turbo at temperature zero (θ = 10%, α = 0.4, M = 20 graphs per iteration), ten iterations raise accuracy from 0.465 (±0.0509) to 0.575 (±0.0275) averaged over 3 runs. A θ = 12.5% control with matched edge counts (32.76 vs 32.80 expected edges) scores only 0.510, so gains come from structure rather than density. One optimized distribution evaluated with GPT-4-Turbo reaches 0.800, beating Tree of Thought at 0.675 with GPT-4 and 0.668 re-evaluated with GPT-4-Turbo. See [[wiki/05-mini-crosswords-results|Mini Crosswords Results]].

### Q10. What does the GAIA evaluation show, including the ablations?

> [!tip]- Answer
> A swarm of seven TOT agents with prompt-based self-consistency scores 30.56 / 20.93 / 3.85 / 18.45 across GAIA Levels 1/2/3/Avg, improving 47.3%, 260.2%, 0.0%, and 90.2% over the next-best non-plugin baselines. Table 2 ablations show accuracy rising from 3×TOT to 7×TOT (28.30 to 30.56) with time growing approximately linearly (~181s to ~415s), and richer node operations helping. Web browsing is needed for 43.9% of tasks, but the implementation only downloads linked URLs or queries Google via SearchApi. See [[wiki/06-humaneval-and-gaia-results|GAIA Results]].

### Q11. How does the paper position prompt and inference-structure optimization against prior work?

> [!tip]- Answer
> Because LLMs learn in context, configuring prompts and inference structure is framed as meta-learning in LLMs. Against OPRO, PromptBreeder, and DSPy, this work avoids DSPy's Cartesian-product combinatorial search by iteratively improving each node conditioned on graph execution history. Against DyLAN's fixed collaboration heuristic and STOP's self-applied improver program, it optimizes inference structure with RL over the potential edges of a given graph. See [[wiki/07-llm-inference-and-self-improvement|LLM Inference and Self-Improvement]].

### Q12. What does the Discussion and Acknowledgments chunk actually preserve?

> [!tip]- Answer
> It preserves no Discussion or limitations prose, only the funding-sentence tail naming SDAIA-KAUST AI, ERC Advanced Grant 742870, and SNF Grant 200021 192356. The rest is a References fragment from Achiam et al. through Vowels et al., including multi-agent works such as AgentVerse, AutoAgents, CAMEL, and MetaGPT. The page footer identifies the paper as GPTSwarm on page 10. See [[wiki/08-discussion-and-acknowledgments|Discussion and Acknowledgments]].

### Q13. What does Appendix A document about the GPTSwarm framework and its vision?

> [!tip]- Answer
> The vision is integration through edge optimization to learn orchestration and routing, motivated by scaling to millions or billions of agents. The Python/PyTorch implementation has graph-level Node, Graph, and CompositeGraph classes with edges stored as adjacency lists in each Node, plus DirectAnswer/WebSearch operations, IO/TOT agents, an OpenAI-wrapping LLM interface, Dataset/PromptSet interfaces, and an Evaluator managing optimization with async-await parallelism. Appendices B–D add a 3-agent swarm example, Figure 9 visualizations, and an MMLU comparison where DyLAN beats GPTSwarm by 0.0065 at larger cost. See [[wiki/09-references|References and Appendix A–D]].

### Q14. How do GPTSwarm's MMLU costs compare, and what happens when node optimization follows edge optimization on crosswords?

> [!tip]- Answer
> On MMLU with adversaries, GPTSwarm reaches 0.8301 versus DyLAN's 0.8366 and Debate's 0.5751, with optimization costing $5.32 (0.9h) and inference $1.82 (0.31h) against DyLAN's $105.93 (25.4h) plus $14.99 (4.75h). Applying UCB1-based node optimization for 100 iterations after ten REINFORCE edge steps raises Mini Crosswords accuracy from 0.575 to 0.668, choosing per node between adding a demonstration example or keeping the prompt. All multi-agent runs add a virtual single-node output aggregator excluded from inter-agent edges, use Adam (β1 = 0.9, β2 = 0.999), and run on gpt-4-1106-preview and gpt-3.5-turbo-1106. See [[wiki/10-appendix-multiagent-results|Multiagent Results]].

### Q15. How does HumanEval node optimization work, and what are the stated limitations?

> [!tip]- Answer
> Each node updates after every four new problems, labeling input-output pairs positive when the generated program passes tests, and holds at most four demonstration examples. Each step compares retained examples p1^n against a pool p2^n of up to four unique positives from the recent problems, selecting by pass counts on the last ten first-seen inputs Z. The ReAct-style prompts inject prior attempts plus unit-test feedback, and future work flags dynamic internal topology plus communication efficiency past 100 agents. See [[wiki/11-appendix-humaneval-details|HumanEval Details]].

### Q16. Evaluation: your team must reproduce the GAIA agent cheaply before committing to the full swarm. What would you build first, and what would you check in the cost tables?

> [!tip]- Answer
> I would start with the single GAIA TOT agent (~$2.21, ~1h) using the Tables 9–10 prompts with the FINAL ANSWER template and the Self-Consistency versus Choose "Best" final-decision variants, then scale to 3×TOT before 7×TOT. I would check Table 11 to confirm the steep cost jumps, especially Mini Crosswords edge-optimization eval at $377.54, before budgeting GPT-4-Turbo runs. This staged path validates prompts and decision strategy at low cost before paying approximately linear multi-agent time. See [[wiki/12-appendix-prompts|GAIA Prompts and Costs]] and [[wiki/06-humaneval-and-gaia-results|GAIA Results]].
