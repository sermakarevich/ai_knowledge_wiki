> [[index|Wiki]] | [[summary|Summary]]

# Language Agents as Optimizable Graphs — Digest

## 1. [[wiki/01-gptswarm-overview|GPTSwarm: Language Agents as Optimizable Graphs]]
**In one sentence:** GPTSwarm unifies disparate LLM prompt-engineering and multi-agent approaches by representing language agents as computational graphs that can be recursively combined into composite swarm graphs and automatically improved via node-level prompt refinement and edge-level orchestration optimization.
- Unifies human-designed prompt-engineering techniques for LLM problem solvers by describing LLM-based agents as computational graphs.
- Defines nodes as operations that process multimodal data or query LLMs (e.g., LLM inference or tool use), and edges as the information flow between operations.
- Defines an agent as a graph of nodes and a swarm as a composite graph where each subgraph represents a collaborative agent.
- Models collaboration and communication as information flow between graphs, and orchestration as edge connections in the composite graph.
- Introduces two novel automatic graph optimizers: (1) node optimization refining node-level LLM prompts and (2) edge optimization changing graph connectivity.
- Claims experiments demonstrate the framework can be used to efficiently develop, integrate, and automatically improve various LLM agents.
- States graph connectivity (adjacency matrices) between agents can self-improve online as a task is being solved or its solution is transferred to another task.

## 2. [[wiki/02-contributions-and-graph-definition|Contributions and Graph Definition]]
**In one sentence:** The paper unifies language agents as optimizable computational graphs — single agents as directed graphs G = (N, E, F, o) and swarms as composite DAGs — and claims to automatically recombine techniques like Tree of Thought and Reflexion via edge optimization plus per-node self-improvement.
- Proof-of-concept goal is to overcome suboptimal agent organization and automatically recombine prompting techniques such as Tree of Thought and Reflexion by optimizing edges in a composite graph.
- Framework also allows each node to self-improve by adapting its prompts based on previous input and task feedback, apart from edge optimization.
- Contribution (1) unifies language agent systems by describing them as optimizable computational graphs.
- Contribution (2) introduces an open-source framework for constructing arbitrary agent systems by recombining fundamental operations, with engineering details in Appendix A.
- Contribution (3) develops optimization methods for nodes and edges, enabling automatic improvement of agent prompts and inter-agent orchestration.
- Contribution (4) validates the framework on MMLU, Mini CrossWords, HumanEval, and GAIA, emphasizing automatic graph optimization.
- Framework is modular and hierarchical, inspired by society of mind (Minsky, 1988; Zhuge et al., 2023): node = fundamental operation, agent = graph of nodes, swarm/composite graph = system of agents whose collective capabilities may exceed individuals.
- Edge optimization is formulated as max_E u_tau(G_E) over 2^d configurations E in {0,1}^d restricted to DAGs, then reformulated as continuous optimization arg max_theta E_{G' ~ D_theta}[u_tau(G')] because utility is non-differentiable from LLM tokenization.

## 3. [[wiki/03-edge-optimization|Edge Optimization]]
**In one sentence:** Graph edges are sampled into a DAG with per-edge probabilities (skipping cycle-creating edges) and the edge-distribution parameters θ are optimized with REINFORCE using an unbiased utility estimate and gradient-ascent update.
- For each candidate edge e_i, it is considered for inclusion in G′ for all i's: if adding e_i creates a cycle in the current G′, it is not included.
- Otherwise a non-cycle-creating edge is added to G′ with probability θ_i.
- The objective in Equation (1) is optimized with the REINFORCE algorithm (Williams, 1992) via a gradient-ascent variant such as Adam (Kingma & Ba, 2014) with unbiased gradient estimation.
- The gradient estimate uses M mutually independent samples G_1, G_2, …, G_N ∼ D_θ and an independent unbiased utility estimate û_τ(G_i) for each i.
- Algorithm 2 ("Edge Optimization with REINFORCE") requires a parameterized distribution D_θ over computation graphs, an unbiased utility estimator û_τ(·), and a learning rate α, then initializes θ ∈ R^d and repeats sampling plus the θ update until termination.
- The same chunk also introduces node optimization (§2.4): each node routine f_{n,p_n} is parameterized by a prompt p_n, and prompts interact because connected nodes affect each other, so the stated hypothesis is that updating each node-level prompt individually while holding others fixed suffices per step.
- Node-prompt improvement uses a function I mapping (prompt, function description, node input-output pairs with annotations such as quality measures) to an improved prompt, with history sets h_n and iterative update p_n ← I(h_n, p_n, d_n) per Algorithm 3.

## 4. [[wiki/04-node-optimization-and-generality|MMLU Adversarial Setup and Mini Crosswords Intro]]
**In one sentence:** Edge optimization with REINFORCE recovers single-agent MMLU accuracy by filtering k adversarial agents from a k-truthful-agent swarm, and with 7 diverse roles improves over baseline by 2.1% ± 1.1%, motivating Mini Crosswords tests of whether edge connections can discover high-performance algorithms.
- MMLU adversarial setup initializes a swarm of k Input-Output (IO) agents plus k adversarial agents on the 4-choice MMLU general-knowledge QA dataset.
- IO agents query an LLM and relay the response directly, while adversarial agents are deliberately programmed to manipulate the LLM to provide incorrect answers.
- The final answer is decided by majority voting with no additional LLM query, so no corrective intelligence can intervene against adversarial influence.
- The single IO agent is the benchmark baseline, and successful optimization is expected to elevate swarm performance to match that baseline level.
- Edge optimization uses REINFORCE (Alg. 2) for 200 iterations with 4 graph samples per iteration, each on a specific MMLU dev-set problem, using GPT-4-Turbo at temperature 0.2, with scores from the initial 10% of the MMLU validation set.
- Compared configurations are the baseline, the loop-free sequentially built "full graph", a randomly connected swarm from initial distribution Dθ with θ = 0.5, and the optimized swarm; the optimized score aligns asymptotically with the baseline.
- In the collaborative setting with 7 differently-role-prompted IO agents (roles in Appendix E.1.3), the optimized swarm improves over the Sec. 3.1.1 baseline by 2.1% ± 1.1% averaged over 5 training seeds, after identically prompted agents showed no gain.
- Mini Crosswords uses a 20-problem subset (per Yao et al., 2023; Sel et al., 2023) to test whether edge connections determine algorithmic structure, comparing TOT (word-by-word branching), Reflexion (greedy proposal plus critic-informed alternative), and a 3-node COT (per-node brute-force subset selection scored by the LLM).

## 5. [[wiki/05-mini-crosswords-results|Mini Crosswords Edge-Optimization Results]]
**In one sentence:** Edge-optimizing the composite agent graph with REINFORCE on Mini Crosswords raises average accuracy from 0.465 to 0.575 with GPT-3.5-Turbo (0.800 with GPT-4-Turbo), beating the prior Tree-of-Thought state of the art of 0.675 by more than edge density alone.
- Utility is best-of-graph-returned solutions by number of words correctly filled (best state word accuracy, per Yao et al. 2023), averaged over 20 graph samples each evaluated on a unique randomly sampled crossword.
- Optimization uses REINFORCE (Alg. 2) with initial edge probability θ = 10%, learning rate α = 0.4, and M = 20 sampled graphs per iteration, each evaluated on a crossword problem, using GPT-3.5-Turbo at temperature zero.
- Probability parameters in adjacency-like matrices (iterations 0, 2, 4, 6, 8, 10) first change chaotically, then after iteration 6 change almost monotonically (Figure 3).
- After ten iterations the average accuracy over 3 runs is 0.575(±0.0275), surpassing the initial distribution score of 0.465(±0.0509); the chunk also reports a best-of-three aggregation of 0.320(±0.0415).
- A θ = 12.5% control matching the learned edge count (expected edges 32.76(±1.93) learned vs 32.80(±0.11) control) scores only 0.510(±0.0552), attributing gains to structure beyond mere edge density.
- One randomly selected final optimized distribution evaluated with GPT-4-Turbo achieves 0.800(±0.0616), versus 0.675 for Tree of Thought with GPT-4 (Yao et al. 2023) and 0.668 for the same TOT implementation re-evaluated with GPT-4-Turbo.
- Figure 4 is captioned as edge optimization improving over standard methods evaluated with GPT-3.5-Turbo, with the optimized distribution outperforming several baselines.

## 6. [[wiki/06-humaneval-and-gaia-results|Table 1. Performance on the GAIA]]
**In one sentence:** A swarm of seven TOT agents with prompt-based self-consistency (GPTSwarm) substantially outperforms GPT-series and AutoGPT baselines on the GAIA benchmark, with ablations showing more and more diverse agents help at approximately linear time cost.
- Table 1 reports mean and standard deviation across 5 runs on GAIA Levels 1/2/3 and Avg, with GPTSwarm at 30.56±3.25 / 20.93±1.27 / 3.85±2.43 / 18.45.
- Relative to the next-best non-plugin baseline in Table 1, the Improvement row is 47.3%↑ on Level 1, 260.2%↑ on Level 2, 0.0% on Level 3, and 90.2%↑ on Avg.
- The Table 1 caption notes the 'GPT-4 with plugins' baseline (30.30 / 9.70 / 0 / 14.6) is less significant since it involves manual selection of the appropriate tools per question.
- The analyzed swarm uses seven TOT agents and self-consistency (prompt-based majority vote) for the final decision, compared against GPT-Series with plugins and AutoGPT as reported by Mialon et al. (2023).
- Table 2 ablations on GAIA Level 1 validation set show Swarm(7×TOT) with Self-Consistency at 30.56±3.25 (Best 35.85%, ~414.89s), up from Swarm(3×TOT) Self-Consistency at 28.30±3.38 and Swarm(3×IO) Choose "Best" at 15.85±0.92.
- Time requirement grows approximately linearly with number of agents, while more agents notably improve performance and greater variety of node operations leads to better performance.
- Web browsing is required for 43.9% of tasks (Figure 6); the implementation only downloads materials directly from URLs in the problem statement or queries Google search via SearchApi without further website navigation.

## 7. [[wiki/07-llm-inference-and-self-improvement|4.3. Optimizing LLM Inference and Self-Improvement]]
**In one sentence:** The chunk frames tuning of LLM prompting and inference structure as meta-learning and positions GPTSwarm's iterative per-node prompt improvement plus RL over potential graph edges against OPRO, PromptBreeder, DSPy, DyLAN, and STOP.
- Much of deep learning research tunes learning algorithms, architectures, hyper-parameters, and the learning pipeline, and meta-learning attempts to automate large parts of that process.
- Because LLMs can learn in context, prompting and structuring LLM inference can be viewed as configuring learning algorithms, so optimizing inference structure and prompts is viewed as meta-learning in LLMs.
- OPRO generates better prompts through iterative LLM queries using prior solutions and their performance.
- PromptBreeder evolves and self-improves task-specific and meta-prompts through mutation and LLM prompting, and similarly this work self-improves future prompts by prompting LLMs.
- DSPy implements LLM pipelines as computational graphs with modular LLM queries as nodes parameterized by prompts and neural network weights, using a two-stage process that first generates candidate solutions per node and then optimizes across the Cartesian product of those sets.
- To address DSPy's combinatorial optimization challenge, this work decomposes a solution into nodes with expected functions and iteratively improves each node individually conditioned on the graph execution history with current node prompts.
- DyLAN uses a fixed heuristic to improve LLM-agent collaboration by selecting agents and determining the number of communication rounds, while STOP optimizes prompts and inference structure together by applying an initial improver program to itself iteratively; this work instead optimizes inference structure with RL techniques applied to the potential edges of a given graph.

## 8. [[wiki/08-discussion-and-acknowledgments|Discussion and Acknowledgments — Funding Note and References Fragment]]
**In one sentence:** This chunk preserves only the tail of the acknowledgments naming SDAIA-KAUST AI, ERC Advanced Grant 742870 and SNF Grant 200021 192356, followed by a fragment of the References bibliography on page 10 of GPTSwarm.
- The work was supported by (SDAIA-KAUST AI), as stated in the surviving acknowledgment sentence fragment.
- It was further supported by the European Research Council (ERC, Advanced Grant Number 742870).
- It was further supported by the Swiss National Science Foundation (SNF, Grant Number 200021 192356).
- The chunk contains no Discussion or limitations prose, only the funding sentence tail plus the References heading and entries.
- The visible References span entries from Achiam et al. (GPT-4 technical report, arXiv:2303.08774, 2023) through Vowels et al. (ACM Computing Surveys, 55(4):1–36, 2022).
- The page footer identifies the paper as "GPTSwarm: Language Agents as Optimizable Graphs" and the running page number "10".
- The references fragment includes multi-agent systems works such as AgentVerse (arXiv:2308.10848), AutoAgents (arXiv:2309.17288), CAMEL (arXiv:2303.17760) and MetaGPT (arXiv:2308.00352).

## 9. [[wiki/09-references|References (Mialon et al. onward) and Appendix A–D]]
**In one sentence:** This chunk lists the paper's bibliography entries from Mialon et al. onward and Appendix A–D, which documents the GPTSwarm framework's vision and class diagram, swarm-example figures, and an MMLU comparison against Multiagent Debate and DyLAN.
- The appendix states GPTSwarm's vision as integration through edge optimization to learn agent orchestration and routing, motivated by scaling to millions or billions of agents.
- The framework is implemented in Python and PyTorch with graph-level classes Node, Graph, and CompositeGraph, where edges are implicitly stored as an adjacency list within each Node.
- Agents and Operations are distinguished by classes such as DirectAnswer and WebSearch for operations and IO and TOT for agents, with an LLM interface primarily wrapping the OpenAI API.
- Dataset and PromptSet interfaces support GAIA and MMLU integration, the Evaluator class manages edge and node optimization, and task parallelism uses Python async-await.
- The appendix shows a 3-agent swarm example (Tree-of-Thought, Input-Output, Decision agents) and Figure 9 swarms including MMLU_5T5A, MMLU_3COT, CrossWords COT/TOT/Reflexion variants, GAIA WebCOT/FileCOT/IO/TOT variants, and HumanEval_ReAct.
- The MMLU comparison uses equal truthful and adversarial agents (3 + 3 for Multiagent Debate), tests DyLAN pruning from 1 to 5 agents averaged, and reports DyLAN beating the authors' method by 0.0065 accuracy at larger computational cost.

## 10. [[wiki/10-appendix-multiagent-results|Appendix: Multiagent Results and Experimental Details]]
**In one sentence:** On MMLU with adversaries GPTSwarm matches DyLAN's accuracy (0.8301 vs 0.8366) at roughly one-eighth the inference cost and far lower optimization cost, and applying UCB1 node optimization after edge optimization on Mini Crosswords raises accuracy from 0.575 to 0.668.
- Table 3 reports an LLM-based multiagent system with adversaries on MMLU, with optimization and inference cost presented separately except for Multiagent Debate, which has no explicit separation.
- Multiagent Debate costs $32.8 (1,689,960 prompt tokens, 530,005 completion tokens, 8.36 h) for 0.5751 accuracy.
- DyLAN optimization costs $105.93 (5,671,276 prompt tokens, 1,640,566 completion tokens, 25.4 h) and its inference costs $14.99 (628,009 prompt tokens, 290,472 completion tokens, 4.75 h) for 0.8366 accuracy, reported as an average over five different choices for the number of pruned agents.
- GPTSwarm optimization costs $5.32 (361,812 prompt tokens, 56,770 completion tokens, 0.9 h) and its inference costs $1.82 (113,233 prompt tokens, 22,923 completion tokens, 0.31 h) for 0.8301 accuracy.
- After ten REINFORCE edge-optimization steps on a three-agent swarm (0.575 ± 0.0275 accuracy), applying node optimization with UCB1 over one hundred iterations improves Mini Crosswords accuracy to 0.668 (± 0.0060).
- In node optimization each node n uses initial prompt pn, input-output pairs hn from executing the graphs on 20 Mini Crosswords problems (d ignored), and improver I either adds a demonstration example from hn or keeps the prompt unchanged, preferring pairs that help the node fill in more words on its previous input.
- All multi-agent experiments add a virtual single-node final decision aggregator as the composite graph's output node (e.g., majority vote, self-consistency), exclude it from inter-agent communication, define potential edges as all cross-agent node pairs excluding edges into other nodes from the output node, use Adam (β1 = 0.9, β2 = 0.999) with variable learning rate, and use gpt-4-1106-preview, gpt-3.5-turbo-1106 (plus gpt-4-1106-vision-preview for GAIA).

## 11. [[wiki/11-appendix-humaneval-details|Appendix: HumanEval Node-Optimization Details (E.3–G)]]
**In one sentence:** HumanEval nodes are optimized by updating demonstration examples every four problems, choosing between retained and newly sampled positive examples via a ten-input validation set, while the appendix also lists ReAct-style HumanEval prompts, GAIA agent settings, Mini Crosswords prompts, resource requirements, and limitations.
- Each node is updated after every four new problem executions, classifying node input-output pairs as positive if the generated program passes tests and negative otherwise.
- Each node holds at most four demonstration examples, parameterized as routine `f_n^p` returning Python programs.
- Each optimization step compares existing examples `p1^n` against a pool `p2^n` built from positive examples of the four most recent problems, randomly selecting up to four unique examples.
- Selection uses `i = argmax` over `{1,2}` of pass counts on set `Z` of the last ten node inputs from first-seen problems, with indicator `1_z` for unit-test passage.
- Mini Crosswords REINFORCE utility is best-state word accuracy minus a 0.4 constant, so a perfect solution yields 0.6 and an empty solution yields −0.4.
- HumanEval prompts follow ReAct (Yao et al., 2022): Table 8 gives System, CodeWriting, and CodeWriting (ReAct) prompts; the ReAct variant injects prior attempt and internal unit-test feedback.
- GAIA uses GPT-4-Turbo with different node operations and swarm designs (Figure 9; Tables 9–10), and future work notes scaling past 100 agents as a communication-efficiency and robustness challenge.

## 12. [[wiki/12-appendix-prompts|Table 9. Prompts for the Task-Solving]]
**In one sentence:** The chunk lists the verbatim GAIA task-solving prompts (Tables 9–10) and the cost, token, and time table (Table 11) for TOT, GPTSwarm, LLM-Debate, and DyLAN experiments.
- The System prompt requires reporting thoughts and finishing with the template `FINAL ANSWER: [YOUR FINAL ANSWER]`, where the answer must be a number OR as few words as possible OR a comma-separated list, with no commas in numbers, no units like $ or percent unless specified, no articles or abbreviations in strings, and plain-text digits.
- The DirectAnswer prompt is `{question}`, while GenerateQuery asks whether additional information is needed and requires identifying critical clues and concepts under `## Clues for Investigation:` for the target question.
- The WebSearch prompt takes `{question}` and `{query}` and instructs generating three specific comma-separated search queries focused on key terms, with the example `query1, query2, query3` for `Who will be the next US president?`.
- The DistillWebSearch prompt takes `{query}` and `{results}` with 5 summarization instructions, including that if web-search information is useless the model must answer `No useful information from WebSearch.`
- The FileAnalyse prompt takes `{query}` and `{file}` with 3 instructions to identify key sections and extract/summarize necessary information, and the CombinedAnswer prompt takes `{file analysis}` and `{web search}` and forbids vague `unable to...` responses, requiring a specific factual answer or a best-guess possibility.
- The two FinalDecision prompts both take `{question}`, `{formatted answers}`, and `{constraint}` with 6 selection instructions to copy the chosen answer exactly without modification, differing only as Self-Consistency Evaluation (logical coherence) versus Choose "Best" (relevance and accuracy), both ignoring non-answers like `unable to ...` or `as an AI ...`.
- Table 11 reports cost, prompt tokens, completion tokens, and time in hours using gpt-3.5-turbo-1106 when marked GPT-3.5T or gpt-4-1106-preview otherwise, ranging from $1.61 / 59,646 prompt tokens / 0.68h for GPTSwarm-HumanEval w/o Opt to $377.54 / 13,137,160 prompt tokens / 5.56h for GPTSwarm-Mini Crosswords Edge-Opt-Eval.

## The argument in five moves
1. Unify disparate prompting and multi-agent schemes as computational graphs where nodes are operations and edges are information flow, with agents as graphs and swarms as composite graphs.
2. Make the graph optimizable on two levels: edge optimization over inter-agent connectivity via a probabilistic DAG distribution trained with REINFORCE, and node optimization refining per-node prompts while holding others fixed.
3. Show edge optimization filters adversaries on MMLU back to single-agent accuracy (and gains 2.1% with diverse roles) and discovers high-performing orchestration on Mini Crosswords (0.465 to 0.575, 0.800 with GPT-4-Turbo over TOT 0.675) beyond mere edge density.
4. Show node optimization simplifies prompt design on HumanEval (0.76 to 0.88 online) and stacks with edge optimization on crosswords (0.575 to 0.668), while reusable TOT/COT/IO swarms with self-consistency generalize strongly on GAIA (7xTOT at 30.56/20.93/3.85).
5. Position prompt-plus-structure optimization as meta-learning against OPRO, PromptBreeder, DSPy, DyLAN, and STOP, and release a Python/PyTorch GPTSwarm framework whose cost tables and appendices document cheaper optimization than Debate/DyLAN with scaling past 100 agents left as future work.
