[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Self-Improving Memory
**In one sentence:** Self-Improving Memory lets one model (Kimi-K2.6) discover task-specific memory prompts via harness optimization and then fine-tune those behaviors into its weights via harness distillation, beating hand-written prompts (56.0 vs 44.6) and generic-run training (43.1 vs 37.6).
## Key points
- A single model (Kimi-K2.6) acts as both meta agent (rewrites memory prompts) and task agent (runs tasks), so it is trained on memory skills it discovered itself.
- In harness optimization, the meta agent reads task-agent trajectories, finds memory failures, and rewrites LOAD/OFFLOAD prompts, keeping versions that score best on a holdout set.
- On three Continual Learning Bench tasks (Database, Codebase, Spectrum), discovered prompts score 56.0 vs 44.6 for the best hand-written prompts (+11.4 points).
- In harness distillation, the agent runs with optimized prompts, the prompts are swapped back to generic ones in the logs, and the model is fine-tuned on the result, moving prompt-taught skills into weights.
- After fine-tuning with only generic prompts, the model scores 43.1 vs 37.6 when trained on its generic-prompt runs (+5.5 points).
- Persistent memory is a file directory that carries over between subtasks: each subtask starts in a fresh session with empty context, and only memory files persist via file read/write/edit tools.
- Optimization search starts from S human-written harnesses (summary, retrieval, skill-library, hypothesis-tracking), evaluates each with N (e.g., 5) full task-stream runs, ranks by mean score, and revises the top P (e.g., 4) parents per iteration.
---
## Overview
**Covers:** Overview section of chunk 01-self-improving-memory

The goal is language models that "get better at a task the longer they work on it", which for an agent means managing memory: "what to write down, how to organize it, and when to read it back."

> "Today these choices come from hand-written prompts, and no single prompt works best on every task."

> "Self-Improving Memory lets the model discover these choices itself and then trains them into its weights."

Two stages:

| Stage | What happens |
|---|---|
| 1. Harness optimization | Meta agent reads task-agent trajectories, finds where memory use falls short, rewrites memory prompts; each new prompt is evaluated and best kept for further revision |
| 2. Harness distillation | Task agent runs with optimized prompts, prompts swapped back to generic ones in recorded runs, model fine-tuned on result so "part of what the prompts taught moves into its weights" |

Exact numbers from overview: discovered prompts beat best hand-written ones by 11.4 points (56.0 vs 44.6); fine-tuning on runs with them gains 5.5 points over fine-tuning on generic runs (43.1 vs 37.6).

## Motivation: Memory skills should be learned
**Covers:** Motivation section of chunk 01-self-improving-memory

- Agents working on multiple related tasks can pick up reusable knowledge from earlier tasks and apply it to later ones; persistent memory enables this by letting information pass beyond a single task boundary.
- Setting: "every subtask starts in a fresh session with an empty context, and the only thing that carries over is a persistent memory directory that the agent reads and writes with file tools."
- Evaluation: Continual Learning Bench, focusing on three tasks: Database, Codebase, and Spectrum.
- Pilot study: each memory strategy is implemented through two prompts — OFFLOAD (instructs agent to offload what it learned after completing a subtask, "a process sometimes called dreaming") and LOAD (instructs it to load relevant information before the next subtask).
- Finding (Figure 2): "no single strategy performs best across all three tasks, consistent with the findings of Continual Learning Bench."
- Conclusion: "Rather than following a hand-written design, it should decide what to write, how to organize it, and what to recall."

## Method: Self-Improving Memory
**Covers:** Method intro section of chunk 01-self-improving-memory

> "Our goal is to optimize a task model's weights for continual learning tasks under a fixed generic harness."

Discover-Demonstrate-Distill pipeline:

1. Discover: meta agent discovers memory-management skills through harness optimization.
2. Demonstrate: task agent generates trajectories that demonstrate these skills.
3. Distill: demonstrated skills are distilled into model weights.

> "Because the meta agent and the task agent use the same model, this process updates the task model's weights to internalize skills discovered by the model itself."

## Setup: The generic harness
**Covers:** Setup subsection of chunk 01-self-improving-memory

- A task agent consists of a task model and a harness; the generic harness uses a file system as persistent memory.
- The memory directory starts empty and persists throughout the task stream; the harness provides file-reading, writing, and editing tools plus two task-independent instructions: LOAD and OFFLOAD.
- After each subtask, an OFFLOAD prompt instructs the model to update persistent memory; "The live context is then cleared."
- Before the next subtask, a LOAD prompt allows the model to load and retrieve relevant information; the model "may read memory files immediately at the start of a subtask (e.g., README.md) or defer doing so until later in the problem-solving process."
- Generic LOAD/OFFLOAD instructions are "deliberately concise: they simply direct the model to manage its memory through file-tool calls while leaving the specific strategy to the model itself."

## Harness Optimization
**Covers:** Harness Optimization subsection of chunk 01-self-improving-memory

LOAD and OFFLOAD prompts can provide explicit strategies, e.g. "when the agent should access memory or how it should organize information into tables, skill libraries, or entity inventories."

> "Our meta-optimization loop analyzes task-agent trajectories and compares alternative memory designs to identify LOAD and OFFLOAD instructions that maximize the task agent's mean score (on a holdout set different from the train split that the meta agent can see)."

Search procedure:

1. Initialize the pool: "start with S human-written harnesses (i.e., pairs of LOAD and OFFLOAD prompts) representing summary, retrieval, skill-library, and hypothesis-tracking memory designs."
2. Evaluate the harnesses: "For each unevaluated candidate, the task agent executes the full task stream N (e.g., 5) times, producing trajectories, subtask scores, and memory directories."
3. Select promising designs: "rank the pool by mean task score across the N runs and select the top P (e.g., 4) harnesses as parents for revision."
4. Analyze experience and propose new designs: "For each parent, a meta agent analyzes the task agent's message histories, subtask scores, and final memory directories from the training split. It identifies recurring failures and proposes revisions to the harness instructions." To handle trajectory volume, "the meta agent first summarizes each subtask, then analyzes each complete run, and finally consolidates evidence across runs into revised LOAD and OFFLOAD instructions."

> "We repeat this procedure for a given number of iterations and select the highest-ranking surviving harness."

## Harness Distillation
**Covers:** Harness Distillation subsection of chunk 01-self-improving-memory

Demonstrate:

- "For each task, we select the harness with the highest mean task score and run the base task model under this optimized harness on the train subtasks."
- "We log every language model call, including its prompt, response, reasoning content, tool calls and arguments, and the corresponding tool responses."
- "We then replace the optimized LOAD and OFFLOAD instructions wherever they appear in the recorded history with their generic counterparts."
- "This replacement works because the demonstrated behavior stays compatible with the generic instructions: the optimized harness specifies a memory design, while the generic harness leaves those choices to the model."
- Compatible behaviors quoted verbatim: "organizing memory files (QUICKSTART.md for repository metadata, REGISTRY.md for reusable fixes, and SCHEMA.md for schema facts), recording useful facts (table relationships, column types, price units, timestamp encodings, and test commands), and reusing problem-solving strategies (running tests before editing, checking analogous functions, and verifying join keys before aggregation)."

Distill:

- "For $K$ tasks, let $\mathcal D_k$ denote the transformed demonstrations from the train subtasks of task $k$."
- "We pool these demonstrations across tasks into a single dataset, reserving a validation split to monitor training."
- Fine-tuning objective (masked next-token prediction loss):

\[\mathcal L(\theta) = -\frac{1}{K}\sum_{k=1}^{K} \frac{1}{N_k}\sum_{\tau\in\mathcal D_k} \sum_{i\in A_\tau} \log p_\theta(x_i^\tau\mid x_{\lt i}^\tau).\]

- "Here $A_\tau$ indexes assistant tokens, including reasoning and tool calls, while instructions, task requests, and tool responses provide context and are masked from the loss."
- "The count $N_k=\sum_{\tau\in\mathcal D_k}|A_\tau|$ is the number of supervised tokens for task $k$. Normalization by $N_k$ and averaging over $K$ tasks give each task equal weight."
- "This objective trains the model to internalize the demonstrated capabilities in its weights and reproduce them under generic memory instructions."
