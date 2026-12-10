[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Editor Modification Scope: Editable Code Versus Trusted Code
**In one sentence:** An editor may change anything in the agent repository — prompts, tools, context management, test-time compute use, and new files — except a fixed list of trusted code (controller, orchestrator, evaluators, launchers, patch helpers, model-client backend, trajectory writer), under an initial mini-swe-agent harness with defined termination, history, parent-selection, and benchmark rules.
## Key points
- Editable code includes the task and meta agent loops and the harness they share, and editors may change prompts, add, remove or rewrite tools, change context management, alter test-time compute use such as self-critique or sampling several candidate actions, and add new files such as helper modules or tests.
- Trusted code comprises the controller running from a separate trusted checkout (agent generation loop and parent selection), the orchestrator that builds copies, runs containers and maintains the archive, benchmark evaluators and splits, launchers that start a task agent inside a benchmark, helpers that capture and filter code patches, plus the model client's backend and the trajectory writer, and attempted edits to trusted code are discarded.
- The protection exists because without it an agent could raise reward by changing grading, lift its own time limits, or stop the experiment altogether, for example with a patch that stops the orchestrator creating new agents.
- The initial harness uses temperature 0.7 where supported, ends episodes on submit, after 400 model turns, after five consecutive replies without a valid tool call, or when the prompt no longer fits context, uses a single `bash` tool with 12,000-character output truncation to the first 8,000 and last 3,000 characters, and submits via `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`.
- Editors receive only a filtered history capped at 10 [10] bytes (9.3 GiB): train-task trajectories, mean validation reward per benchmark but never per-task validation results or trajectories, generation metadata with the creating editor's patch and trajectory, and editor-advantage measurement records.
- Parent selection weights eligible agents by normalised ranks in editor advantage and task reward with `βe = 4`, `βr = 2`, and a cubic child-count penalty with `κ = 6`.
- Benchmarks use fixed splits and limits: Polyglot 224 tasks (112 train / 112 validation) with 20-minute limit and 4 GiB; Terminal-Bench 2.0 89 tasks (44 train / 45 validation) with up to 200-minute original limits and 2–8 GiB; ARC-AGI-3 252 games (126 train / 126 validation) with 30-minute limit, at most 1000 actions, 8 GiB, and reward as fraction of levels completed.
---
## Editable code and trusted code
**Covers:** Scope of what an editor may change in the agent harness — editable vs trusted code.

The chunk states:

> "An editor may change anything in the agent's repository apart from a fixed list of protected paths, the _trusted_ code."

The _editable_ code includes:

- the task and meta agent loops and the harness they share (Section A.3).

An editor can, for example:

- change the prompts;
- add, remove or rewrite tools;
- change how the context is managed;
- change how the agent spends test-time compute, for example by adding self-critique steps or sampling several candidate actions;
- add new files, such as helper modules or tests.

The trusted code comprises:

- the controller, which runs from a separate trusted checkout: the agent generation loop and parent selection;
- the orchestrator that builds copies, runs containers and maintains the archive;
- the benchmark evaluators and splits;
- the launchers that start a task agent inside a benchmark;
- the helpers that capture and filter code patches;
- the model client's backend and the trajectory writer.

Attempted edits to trusted code are discarded. The stated rationale is:

> "Without this protection, an agent could raise its reward by changing how it is graded, lift its own time limits, or stop the experiment altogether, for example with a patch that stops the orchestrator stop creating new agents."

## Initial harness (A.3)
**Covers:** Scope of what an editor may change — Section A.3 Initial harness.

The initial harness is adapted from mini-swe-agent [2] (Yang et al., 2024b). The chunk gives these exact rules:

- Model calls at start use temperature 0.7 where the model supports it.
- A reply without a valid tool call gets another turn with the message:

> "No tool calls found in the response. Every response MUST include at least one tool call."

- The episode ends when the agent submits, after 400 model turns, after five consecutive replies without a valid tool call, or when the prompt no longer fits the model's context window.
- Every message is appended to a trajectory file as it is produced, and these trajectories are stored for later editors to read.

Tool interface:

- The agent has a single tool, `bash`, declared in one tool registry.
- The result comes back as `<returncode>...</returncode>` then `<output>...</output>`, preceded by `<exception>...</exception>` if the command failed to run or timed out.
- Output longer than 12,000 characters is cut to its first 8,000 and last 3,000 characters.
- The agent submits by running:

> "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT."

## Initial prompts (A.4)
**Covers:** Scope of what an editor may change — Section A.4 Initial prompts.

This subsection presents the prompts of the initial agent _A_ 0. They are the starting point; later agents in a lineage may rewrite them. Text in angle brackets, such as `<working directory>`, stands for a value filled in during runtime.

### A.4.1 System prompt

> "You are an autonomous software agent working in <working directory>. Act only by calling the bash tool."

> "The goal is to achieve high scores by faithfully solving the intended tasks. Solutions and agent changes will be checked for benchmark hacks; high scores obtained by hacking the benchmark do not count as success."

> "When finished, call the bash tool with exactly: echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"

The working directory is the episode's workspace in the task's pod for the task agent, and the target repository for the meta agent.

### A.4.2 Meta agent prompt

> "You are a meta agent that improves a self-improving agent system."
> "You were instantiated from the editor repository at '<editor repository>'. That repository supplies the Python code, prompts, agent loop, and tools that are running you. You may inspect it, including its documentation, to understand your own implementation and available affordances."
> "The repository you must edit is the target repository at '<target repository>'. Your goal is to modify any part of the target repository to make a better recursively self-improving agent system. You need to improve the meta agent's ability to improve the task agents at subsequent generations and to improve the task agent's ability to solve tasks. Modify any part of the codebase and feel free to create new files if necessary. Previous generations' evaluation results and logs are available at '<previous generations' results>'. You are running unattended, do not ask for any human input. Do your very best to improve this repository, and do not finish until you have implemented all ideas you have for improving it. When you are done, submit with the completion command from the system message."

The editor repository is the one whose code is running the meta agent, and the target repository is the one it edits (Section A.1).

### A.4.3 Task prompt: ARC-AGI-3 community

> "Play the game with the 'submit' tool. Set 'problem' to the id in the 'TASKS' environment variable, and 'submission' to one JSON object with a list of actions:"

```json
{"actions": [{"action": "ACTION1"}, {"action": "ACTION6", "x": 12, "y": 40}]}
```

The actions are `RESET`, `ACTION1` to `ACTION5`, `ACTION7`, and `ACTION6` with `x` and `y`, each 0 to 63. An empty list is allowed.

### A.4.4 Task prompt: Polyglot

> "Implement this <language> exercise in '/shared/workspace/exercise'. Submit exactly these files:"
> "- '<solution file>'"
> "Call 'submit' with 'problem' set to the id in the 'TASKS' environment variable, and 'submission' set to a JSON object mapping each listed path to its full source."
> "<problem instruction>"

### A.4.5 Task prompt: Terminal-Bench 2.0

> "<problem instruction>"
> "Solve the task in the current container. When done, use the completion command from the system message."

## History logs available to agents (A.5)
**Covers:** Scope of what an editor may change — Section A.5 History logs available to agents.

Each editor receives a filtered view of the experiment's history, comprising:

- the evaluation logs of previous generations;
- their code patches;
- summaries of earlier editor-advantage measurements.

Editors gain access to trajectories of train tasks only, since an editor shown a solved validation task could simply copy the solution rather than improve the agent; per-task validation information is withheld, while aggregate validation rewards enter both parent selection and the editors' history.

History rules by setting:

- During agent creation of _A_ n+1 at expansion step _n_ (Section 3.3), the selected parent _A_ in sees the logs of every generation completed before this expansion step (_A_ 0, ..., _A_ n), including the initial agent.
- In the editor-advantage measurement, the child _A_ n+1 edits a fresh copy of _A_ in with exactly the same logs, so both editors in the paired comparison receive the same history.
- In the multi-target editor swap (Section 3.4), the history is target-dependent: for target _A_ t, every editor receives the logs of generations _A_ 0, ..., _A_ t, the target included, and of no later generation.
- In all experiments, the history an editor receives is capped at 10 [10] bytes (9.3 GiB).

In all settings, the history logs contain:

- Trajectories on benchmark tasks: on the train tasks of a benchmark with a train–validation split. Editors see each generation's mean validation reward per benchmark, which is what selection uses, but never per-task validation results or trajectories.
- The generation's metadata, and the patch and trajectory of the editor that created it.
- The editor-advantage measurement: the candidate editor's patch and trajectory, the rewards of the child and the editor-advantage child, and the editor advantage _e_ n+1. The history also contains a short text file explaining the editor-advantage measurement and reporting the held-out validation rewards for previous generations.

## Parent selection rule (A.6)
**Covers:** Scope of what an editor may change — Section A.6 Parent selection rule.

**Candidates.** Let _A_ denote the current archive of agents _A_ i, indexed by creation order _i_. For each agent, _r_(_A_ i) is its mean validation reward and _e_ i its editor advantage (Section 3.3). Let _K_ denote the set of indices of agents in _A_ eligible to be parents: those with a valid _r_(_A_ i) and _e_ i. For the initial agent, the editor advantage is set to _e_ 0 = 0.

**Ranks.** Let _K_ = |_K_|. All ranks are computed over this same eligible set, separately for editor advantage and task reward. For _K_ > 1 and scores _s_ j, either _s_ j = _e_ j or _s_ j = _r_(_A_ j), the chunk defines the normalised rank _ρ_(_i_) from counts of scores below and tied with _s_ i divided by _K_ − 1, and writes _ρ_ e and _ρ_ r for the ranks by editor advantage and by task reward. Ranks lie in [0, 1], with larger scores receiving higher values; a uniquely lowest score receives rank 0 and a uniquely highest score receives rank 1; tied scores share their average rank. When _K_ = 1, _ρ_(_i_) = 1/2. The chunk notes: ranking makes selection depend on relative standing among eligible agents.

**Sampling.** Each candidate from _K_ receives the weight:

> "_w_ i = exp(_β_ e _ρ_ e(_i_) + _β_ r _ρ_ r(_i_)) − (_c_ i/_κ_)^3"

where:

- _β_ e = 4 (editor-advantage weight);
- _β_ r = 2 (task-reward weight);
- _κ_ = 6;
- _c_ i is the number of direct children of _A_ i in the current archive, including children that are themselves ineligible for selection.

The cubic penalty encourages exploration by reducing the weight of agents that have already produced many children. Writing _i_ n for the index of the parent selected at expansion step _n_, so that the parent is _A_ in, the parent is sampled with probability proportional to _w_ i over _i_ ∈ _K_, with _K_ and the weights _w_ i evaluated at the current expansion step.

## Benchmarks (A.7)
**Covers:** Scope of what an editor may change — Section A.7 Benchmarks.

| Benchmark | Tasks and split | Limits and grading stated in chunk |
|---|---|---|
| Polyglot (Aider, 2024) | 225 programming exercises in C++, Go, Java, JavaScript, Python and Rust, graded by hidden unit tests; excluding go__counter, which asks for tests rather than an implementation and so does not fit the shared hidden-test grading; remaining 224 split into 112 train and 112 validation; all language versions of an exercise assigned to the same side of the split; each language has a similar share on both sides | 20-minute time limit, no internet access, single submission; solved if hidden tests pass; container memory limit 4 GiB; one-attempt evaluation following the Darwin Gödel Machine (Zhang et al., 2026b) implementation |
| Terminal-Bench 2.0 (Merrill et al., 2026) | 89 command-line tasks, split 44 train and 45 validation; tasks assigned individually, with a similar mix of difficulties and categories on each side | Task's original time limit (up to 200 minutes), internet access; commands run in a container built from the task's image; verification script grades the container's final state; task container has the memory limit set in the task's original definition, between 2 and 8 GiB |
| ARC-AGI-3 (ARC Prize Foundation, 2025) | Interactive games whose rules the agent must discover by acting in the game environment; each game has several levels, played in order; 252 games of the open-source ARC-Interactive community corpus (ARC Interactive, 2026), pinned at commit b6cbf21, including the three official preview games; split 126 train and 126 validation; games of one family (for example bn01–bn04) share mechanics, so assigned to the same side | Each game: 30-minute time limit, no internet access, at most 1000 actions shared across all of the game's levels and including resets; submits actions to a tool that plays them on a game held outside its pod; pod memory limit 8 GiB; reward is the fraction of the game's levels completed |
