> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 4.3. Optimizing LLM Inference and Self-Improvement
**In one sentence:** The chunk frames tuning of LLM prompting and inference structure as meta-learning and positions GPTSwarm's iterative per-node prompt improvement plus RL over potential graph edges against OPRO, PromptBreeder, DSPy, DyLAN, and STOP.
## Key points
- Much of deep learning research tunes learning algorithms, architectures, hyper-parameters, and the learning pipeline, and meta-learning attempts to automate large parts of that process.
- Because LLMs can learn in context, prompting and structuring LLM inference can be viewed as configuring learning algorithms, so optimizing inference structure and prompts is viewed as meta-learning in LLMs.
- OPRO generates better prompts through iterative LLM queries using prior solutions and their performance.
- PromptBreeder evolves and self-improves task-specific and meta-prompts through mutation and LLM prompting, and similarly this work self-improves future prompts by prompting LLMs.
- DSPy implements LLM pipelines as computational graphs with modular LLM queries as nodes parameterized by prompts and neural network weights, using a two-stage process that first generates candidate solutions per node and then optimizes across the Cartesian product of those sets.
- To address DSPy's combinatorial optimization challenge, this work decomposes a solution into nodes with expected functions and iteratively improves each node individually conditioned on the graph execution history with current node prompts.
- DyLAN uses a fixed heuristic to improve LLM-agent collaboration by selecting agents and determining the number of communication rounds, while STOP optimizes prompts and inference structure together by applying an initial improver program to itself iteratively; this work instead optimizes inference structure with RL techniques applied to the potential edges of a given graph.
---
## Prompting and inference as meta-learning
**Covers:** Section 4.3, framing paragraph

Deep learning tunes learning algorithms, architectures, hyper-parameters, and other pipeline aspects, with meta-learning automating large parts of that process. Recent research and engineering on prompting and structuring LLM inference is presented as the analogous effort to make better use of LLMs and build better agents.

> "one can view this process as configuring learning algorithms."

> "The optimization of the inference structure and the prompts can then be viewed as meta-learning in LLMs."

The stated basis for this view is the ability of LLMs to learn in context.

## Prompt optimization
**Covers:** Section 4.3, prompt-optimization paragraph

- OPRO (Yang et al., 2023) generates better prompts through iterative LLM queries using prior solutions and their performance.
- PromptBreeder (Fernando et al., 2023) implements a mechanism that evolves and self-improves task-specific and meta-prompts through mutation and LLM prompting.
- Related to these works, the authors self-improve future prompts by prompting LLMs.
- DSPy (Khattab et al., 2023) implements LLM pipelines as computational graphs with modular LLM queries as nodes, parameterized by prompts and neural network weights; it first generates a set of candidate solutions for each node, then optimizes across the Cartesian product of these candidate solution sets to find an effective parameter combination for the whole graph.
- To address the combinatorial optimization challenge raised in DSPy, the authors propose an iterative process: by decomposing a solution into nodes with expected functions, at each iteration they improve each node individually, conditioned on the execution history of the graph with the current prompts of each node.

## Inference-structure optimization
**Covers:** Section 4.3, inference-structure paragraph

- DyLAN (Liu et al., 2023) uses a fixed heuristic to improve collaboration of LLM agents by selecting agents and determining the number of communication rounds.
- STOP (Zelikman et al., 2023) optimizes both prompts and inference structure together by introducing an initial improver program applied to itself to iteratively improve performance, in line with prior ideas on self-referential learning.
- In this work, the authors optimize the inference structure by employing RL techniques applied to the potential edges of a given graph.

**Covers:** Section 4.3. Optimizing LLM Inference and Self-Improvement
