> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Language Agents as Optimizable Graphs — In Plain Language

## What is this about?

This paper introduces GPTSwarm, a simple shared language for describing AI agents.

Think of every AI helper as a small flowchart. Each step in the flowchart
does one job: ask a language model a question, search the web, read a file,
or write code. Arrows between steps show where information flows.

In this view:

- One step is a node.
- One helper is a graph of nodes.
- A team of helpers is a bigger composite graph, called a swarm.
- Teamwork is just information flowing between graphs.
- Team organization is just which arrows connect which helpers.

The big idea is that once everything looks like a graph, the computer
can improve it automatically instead of people hand-tuning every prompt
and workflow by trial and error. Two tuners do this: one improves wording
inside each step, the other improves which helpers talk to which helpers.

## Why does it matter?

Right now there are many clever tricks for getting more out of language models:
step-by-step reasoning, branching search, self-critique, debate, role play,
tool use, and multi-agent chat.

Each trick usually lives in its own code with its own prompts. Mixing them
is manual work, and a bad team layout can make results worse, not better.

This matters because:

- It gives one common blueprint for single tricks and whole teams.
- Parts become reusable across many different teams.
- Teams can fix themselves: cut harmful members, keep useful links.
- It turns prompt design from art into something measurable and repeatable.

In short, it moves the field from hand-built agents to agents you can
build from blocks and then let the machine tune.

## How does it work?

The system runs in a loop: build a team graph, try it on real tasks,
score it, then adjust the graph and try again.

First, build the graphs.

A single agent is defined as nodes, arrows, routines, and one output step.
It runs in order: each step reads what came before plus the original
question, does its job, and passes its answer forward. The final step
gives the answer for the whole task.

A swarm joins several such agents together. You keep all their internal
steps and add new arrows between agents as communication channels. The whole
team must stay loop-free so work flows forward to a final vote.

Second, tune the arrows. This is called edge optimization.

Every possible cross-agent arrow gets a probability. To try a team layout,
the system walks through the arrows one by one: skip any arrow that would
create a loop, otherwise keep it with its probability. It tries many such
sampled teams, scores each one, and then nudges probabilities up for arrows
that led to good scores and down for arrows that led to bad scores.

Because language-model scores cannot be differentiated like ordinary math,
the system uses a trial-and-error learner called REINFORCE, usually with
the Adam updater. Good teams become more likely over time.

Third, tune the wording. This is called node optimization.

Each step has a prompt, like "write Python code" or "propose crossword words."
The system saves what each step saw and produced, marks what worked,
and asks a helper routine to write a better prompt. For example, after seeing
a division mistake, "generate Python code" can become "generate Python code
and pay attention to data types."

Each step is improved one at a time while the others stay fixed. The two
tuners can stack: first find a good team layout, then polish instructions.

## Where can this be used?

The paper tests the same machinery on four very different jobs.

Question answering with saboteurs: a mix of honest answerers and liars
votes on multiple-choice general-knowledge questions. Tuning the arrows
learns to ignore the liars and recover honest-only accuracy. With seven
differently role-prompted honest helpers, the tuned team beats the single
helper by about two percent.

Puzzle solving: Tree of Thought, Reflexion, and step-by-step search teams
solve mini crosswords. Tuning the arrows discovers a better mix than any
single method alone. Accuracy rises from about 0.47 to about 0.58, and the
same tuned layout with a stronger model reaches 0.80, above the prior best
of about 0.68. A control with the same number of arrows but random wiring
does worse, so structure matters, not just size.

Code writing: a code-writing helper that retries with test feedback gets
better prompts automatically by keeping demonstration examples that pass
tests. Accuracy climbs during early rounds, and in a running online test
from about 0.76 to about 0.88 without hand-crafted prompts.

General assistant tasks: teams of search, file-reading, and reasoning helpers
answer real-world questions that need browsing and tools. A seven-member team
with vote-based agreement strongly beats single-model baselines, and more
and more varied members help at roughly linear time cost.

The same pattern fits anywhere you today hand-wire prompts and handoffs:
support bots, research assistants, coding teams, and data-analysis pipelines.

## Conclusions & takeaways

- One graph language can describe single prompts, single agents, and whole
  swarms, making them comparable and combinable.
- Team wiring can be learned: cut bad links, keep good ones, discover new
  mixes of known tricks.
- Step wording can be learned too: keep examples and instructions that
  actually helped on recent tasks.
- Small automatic changes add up: filtering liars, finding better puzzle
  strategies, polishing code prompts, and scaling assistant teams.
- Tuning is also cheaper in the reported tests than heavier alternatives,
  while matching their accuracy.
- Limits remain: internal layout inside each agent is mostly fixed, changing
  shape on the fly is future work, and past about a hundred agents keeping
  communication fast and robust is still an open challenge.

If you remember one sentence: draw your agents as flowcharts, then let
the machine learn both better wiring and better wording.

## Jargon decoder

| Term | What it means in plain words |
|------|------------------------------|
| Node | One work step, such as asking the model, searching, or reading a file. |
| Edge | An arrow showing that one step's output feeds into another step. |
| Graph / agent | A whole flowchart of steps that together do one job. |
| Swarm / composite graph | Several agents wired together into one bigger team flowchart. |
| Edge optimization | Learning which team arrows to keep so the team scores higher. |
| Node optimization | Learning better wording and examples for each step's prompt. |
| REINFORCE | A trial-and-error learner: reward wirings that worked, avoid ones that did not. |
| Utility / score | A number saying how good a team answer was on a task. |
| Self-consistency / majority vote | Let several helpers answer, then pick the most common answer. |
| Tree of Thought | Try many branches of ideas, keep the promising ones, prune the rest. |
| Reflexion | Draft an answer, get critique, then write an improved version. |
| DAG | A flowchart with no loops, so work always moves forward to an answer. |
