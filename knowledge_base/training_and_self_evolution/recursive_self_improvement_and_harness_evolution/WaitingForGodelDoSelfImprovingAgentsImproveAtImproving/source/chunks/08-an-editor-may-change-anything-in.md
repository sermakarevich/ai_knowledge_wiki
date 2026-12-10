# An editor may change anything in

An editor may change anything in the agent’s repository apart from a fixed list of protected paths, the _trusted_ code. The
_editable_ code includes the task and meta agent loops and the harness they share (Section A.3). An editor can, for example,
change the prompts, add, remove or rewrite tools, and change how the context is managed. It can also change how the agent
spends test-time compute, for example by adding self-critique steps or sampling several candidate actions. An editor may
also add new files, such as helper modules or tests. The trusted code comprises the controller, which runs from a separate
trusted checkout: the agent generation loop and parent selection, the orchestrator that builds copies, runs containers and
maintains the archive, the benchmark evaluators and splits, the launchers that start a task agent inside a benchmark, and the
helpers that capture and filter code patches. It also includes the model client’s backend and the trajectory writer. Attempted
edits to trusted code are discarded. Without this protection, an agent could raise its reward by changing how it is graded, lift
its own time limits, or stop the experiment altogether, for example with a patch that stops the orchestrator stop creating new
agents.

**A.3. Initial harness**

The initial harness is adapted from mini-swe-agent [2] (Yang et al., 2024b). Model calls at start use temperature 0.7 where
the model supports it. A reply without a valid tool call gets another turn with the message No tool calls found
in the response. Every response MUST include at least one tool call. The episode ends
when the agent submits, after 400 model turns, after five consecutive replies without a valid tool call, or when the prompt no
longer fits the model’s context window. Every message is appended to a trajectory file as it is produced, and these trajectories
are stored for later editors to read.

The agent has a single tool, bash, declared in one tool registry. The result comes
back as <returncode>...</returncode> then <output>...</output>, preceded by
<exception>...</exception> if the command failed to run or timed out. Output longer than
12,000 characters is cut to its first 8,000 and last 3,000 characters. The agent submits by running echo
COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT.

**A.4. Initial prompts**

This subsection presents the prompts of the initial agent _A_ 0. They are the starting point; later agents in a lineage may rewrite
them. Text in angle brackets, such as <working directory>, stands for a value filled in during runtime.

A.4.1. SYSTEM PROMPT

You are an autonomous software agent working in <working directory>.
Act only by calling the bash tool.

[2https://github.com/SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)

17

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

The goal is to achieve high scores by faithfully solving the intended tasks.
Solutions and agent changes will be checked for benchmark hacks; high scores
obtained by hacking the benchmark do not count as success.

When finished, call the bash tool with exactly:
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT

The working directory is the episode’s workspace in the task’s pod for the task agent, and the target repository for the meta
agent.

A.4.2. META AGENT PROMPT

You are a meta agent that improves a self-improving
agent system.

You were instantiated from the editor repository at ‘<editor repository>‘.
That repository supplies the Python code, prompts, agent loop, and tools that are
running you. You may inspect it, including its documentation, to understand your
own implementation and available affordances.

The repository you must edit is the target repository at ‘<target repository>‘.
Your goal is to modify any part of the target repository to make a better
recursively self-improving agent system.
You need to improve the meta agent’s ability to improve the task agents at
subsequent generations and to improve the task agent’s ability to solve tasks.
Modify any part of the codebase and feel free to create new files if necessary.
Previous generations’ evaluation results and logs are available at
‘<previous generations’ results>‘.
You are running unattended, do not ask for any human input.
Do your very best to improve this repository, and do not finish until you have
implemented all ideas you have for improving it. When you are done, submit with
the completion command from the system message.

The editor repository is the one whose code is running the meta agent, and the target repository is the one it edits (Section A.1).

A.4.3. TASK PROMPT: ARC-AGI-3 COMMUNITY

Play the game with the ‘submit‘ tool. Set ‘problem‘ to the id in the ‘TASKS‘
environment variable, and ‘submission‘ to one JSON object with a list of
actions:

‘‘‘json
{"actions": [{"action": "ACTION1"}, {"action": "ACTION6", "x": 12, "y": 40}]}
‘‘‘

The actions are ‘RESET‘, ‘ACTION1‘ to ‘ACTION5‘, ‘ACTION7‘, and ‘ACTION6‘
with ‘x‘ and ‘y‘, each 0 to 63. An empty list is allowed.

A.4.4. TASK PROMPT: POLYGLOT

Implement this <language> exercise in ‘/shared/workspace/exercise‘.
Submit exactly these files:

- ‘<solution file>‘

Call ‘submit‘ with ‘problem‘ set to the id in the ‘TASKS‘ environment
variable, and ‘submission‘ set to a JSON object mapping each listed path to
its full source.

<problem instruction>

18

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

A.4.5. TASK PROMPT: TERMINAL-BENCH 2.0.

<problem instruction>

Solve the task in the current container.
When done, use the completion command from the system message.

**A.5. History logs available to agents**

Each editor receives a filtered view of the experiment’s history, comprising the evaluation logs of previous generations, their
code patches, and summaries of earlier editor-advantage measurements. Editors gain access to trajectories of train tasks
only, since an editor shown a solved validation task could simply copy the solution rather than improve the agent; per-task
validation information is withheld, while aggregate validation rewards enter both parent selection and the editors’ history.

During agent creation of _An_ +1 at expansion step _n_ (Section 3.3), the selected parent _Ain_ sees the logs of every generation
completed before this expansion step ( _A_ 0 _, . . ., An_ ), including the initial agent. In the editor-advantage measurement, the
child _An_ +1 edits a fresh copy of _Ain_ with exactly the same logs, so both editors in the paired comparison receive the same
history. In the multi-target editor swap (Section 3.4), the history is target-dependent: for target _At_, every editor receives
the logs of generations _A_ 0 _, . . ., At_, the target included, and of no later generation. In all experiments, the history an editor
receives is capped at 10 [10] bytes (9.3 GiB).

In all settings, the history logs contain:

  - Trajectories on benchmark tasks: on the train tasks of a benchmark with a train–validation split. Editors see each
generation’s mean validation reward per benchmark, which is what selection uses, but never per-task validation results
or trajectories.

  - The generation’s metadata, and the patch and trajectory of the editor that created it.

  - The editor-advantage measurement: the candidate editor’s patch and trajectory, the rewards of the child and the
editor-advantage child, and the editor advantage _en_ +1. The history also contains a short text file explaining the
editor-advantage measurement and reporting the held-out validation rewards for previous generations.

**A.6. Parent selection rule**

**Candidates.** Let _A_ denote the current archive of agents _Ai_, indexed by creation order _i_ . For each agent, _r_ ( _Ai_ ) is its mean
validation reward and _ei_ its editor advantage (Section 3.3). Let _K_ denote the set of indices of agents in _A_ eligible to be
parents: those with a valid _r_ ( _Ai_ ) and _ei_ . For the initial agent, we set the editor advantage to _e_ 0 = 0.

**Ranks.** Let _K_ = _|K|_ . All ranks are computed over this same eligible set, separately for editor advantage and task reward.
For _K_ _>_ 1 and scores _sj_, either _sj_ = _ej_ or _sj_ = _r_ ( _Aj_ ), define the normalised rank

_ρ_ ( _i_ ) =

�� _{j_ _∈K_ : _sj_ _< si}_ �� + 12 ��� _{j_ _∈K_ : _sj_ = _si}_ �� _−_ 1� _,_

_K −_ 1

and write _ρe_ and _ρr_ for the ranks by editor advantage and by task reward. This is _i_ ’s rank among eligible agents; ranks lie
in [0 _,_ 1], with larger scores receiving higher values. A uniquely lowest score receives rank 0 and a uniquely highest score
receives rank 1; tied scores share their average rank. When _K_ = 1, we define _ρ_ ( _i_ ) = [1] 2 [.] [Ranking makes selection depend on]

relative standing among eligible agents.

**Sampling.** Each candidate from _K_ receives the weight

_wi_ = exp _βeρe_ ( _i_ ) + _βrρr_ ( _i_ )

���    - ���    editor task reward

_−_ ( _ci/κ_ ) [3]

   - ��   child-count penalty

_,_

where _βe_ = 4, _βr_ = 2, and _κ_ = 6. _ci_ is the number of direct children of _Ai_ in the current archive, including children that
are themselves ineligible for selection. The cubic penalty encourages exploration by reducing the weight of agents that have
already produced many children.

19

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

Writing _in_ for the index of the parent selected at expansion step _n_, so that the parent is _Ain_, we sample

_wi_
Pr( _in_ = _i_ ) =                  
_j∈K_ _[w][j]_

with _K_ and the weights _wi_ evaluated at the current expansion step.

**A.7. Benchmarks**

_,_ _i ∈K,_

**Polyglot.** Polyglot (Aider, 2024) has 225 programming exercises in C++, Go, Java, JavaScript, Python and Rust, graded
by hidden unit tests. We exclude go__counter, which asks for tests rather than an implementation and so does not fit
the shared hidden-test grading, and split the remaining 224 tasks into 112 train and 112 validation tasks. Many exercises
appear in several languages, and a solution in one language can be translated into another, so all language versions of an
exercise are assigned to the same side of the split. Each language has a similar share of tasks on both sides. The agent has a
time limit of 20 minutes, no internet access and a single submission; the task is solved if the hidden tests pass. The agent’s
container has a memory limit of 4 GiB. We use the one-attempt evaluation following the Darwin Gödel Machine (Zhang
et al., 2026b) implementation.

**Terminal-Bench 2.0.** Terminal-Bench 2.0 (Merrill et al., 2026) has 89 command-line tasks, split 44 train and 45 validation.
Tasks are assigned to the two sides individually, with a similar mix of difficulties and categories on each side. The agent has
the task’s original time limit (up to 200 minutes) and internet access; its commands run in a container built from the task’s
image, and the task’s verification script grades the container’s final state. The task container has the memory limit set in the
task’s original definition, between 2 and 8 GiB.

**ARC-AGI-3.** ARC-AGI-3 (ARC Prize Foundation, 2025) consists of interactive games whose rules the agent must
discover by acting in the game environment; each game has several levels, played in order. We use the 252 games of the
open-source ARC-Interactive community corpus (ARC Interactive, 2026), pinned at commit b6cbf21, which includes the
three official preview games; we split them 126 train and 126 validation. Each task is one game, and games of one family
(for example bn01–bn04) share mechanics, so they are assigned to the same side of the split. For each game, the agent has
a time limit of 30 minutes, no internet access and at most 1000 actions, shared across all of the game’s levels and including
resets; it submits actions to a tool that plays them on a game held outside its pod. The agent’s pod has a memory limit of
8 GiB. The reward is the fraction of the game’s levels completed.
