> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# EvoAgentX: An Automated Framework for Evolving Agentic Workflows — In Plain Language

## What is this about?

EvoAgentX is an open-source toolkit for building teams of AI agents that can improve themselves.

Think of it this way: instead of one big language model trying to do everything,
you split a hard job into smaller jobs and give each one to a specialist agent.
One agent plans, another writes code, another checks the answer.

The catch is that setting up such a team by hand is slow and fiddly.
You have to write every role, every instruction, and every handoff yourself.

EvoAgentX automates that setup work, and then keeps tuning the team after it runs.
It can generate a workflow from a high-level goal, run it, score the result,
and then rewrite the instructions and the team layout to do better next time.

In short: describe what you want, let the system build the agent team,
and let it evolve the team until the scores go up.

## Why does it matter?

Multi-agent systems are already used for hard tasks like multi-hop question
answering, software engineering, code generation, math problem solving,
and dialogue systems.

But popular frameworks such as CrewAI, CAMEL AI, and LangGraph mostly give you
plumbing: roles, messages, and execution logic.
You still have to hand-craft the workflow and the rules for who talks to whom.

That breaks down when tasks change, inputs shift, or complexity grows.
Every new domain means more manual re-tuning.

Point optimizers exist — DSPy and TextGrad for better prompts, and others for
better wiring — but they live in separate tools with separate setups.
They are hard to compare and hard to combine.

EvoAgentX matters because it puts generation, execution, evaluation,
and evolution in one place.
The reported payoff is concrete: about 7.44% F1 gain on HotPotQA,
10.00% pass@1 gain on MBPP, 10.00% solve-accuracy gain on MATH,
and up to 20.00% overall accuracy improvement on GAIA.

## How does it work?

EvoAgentX is organized in five layers that stack like building blocks.

1. Basic components: config files, logging, file handling, and storage.
   This layer also connects to many language models through OpenRouter and LiteLLM.
2. Agent layer: each agent combines a language model, memory, and actions.
   An action is one job, such as summarize, retrieve, or call an API,
   with its own prompt template and input-output format.
3. Workflow layer: the whole team is drawn as a graph, W = (V, E).
   Each node is a task with inputs, outputs, agents, and a status
   like PENDING, RUNNING, COMPLETED, or FAILED.
   Edges say what runs after what and what data flows where.
4. Evolving layer: three tuners learn from evaluation feedback.
   The agent optimizer rewrites prompts and tool settings with TextGrad and MIPRO.
   The workflow optimizer rewires the graph with SEW and AFlow.
   The memory optimizer for long-term memory is still being built.
5. Evaluation layer: two kinds of scoring.
   A task-specific scorer compares answers to ground truth on HotPotQA, MBPP, and MATH.
   A model-based scorer uses a language model for quality, consistency,
   and flexible criteria that fixed metrics miss.

Building something is deliberately simple.
You configure a model with OpenAILLMConfig, create a CustomizeAgent
with a name, description, prompt, and model config, then call it.
For a team, you list tasks in a SequentialWorkFlowGraph — for example
Planning followed by Coding — attach agents with an AgentManager,
wrap it in a WorkFlow, and call workflow.execute with your inputs.

Then optimization runs in rounds.
A typical AFlow setup uses one strong model for proposing changes,
such as Claude 3.5 Sonnet, and a cheaper model for doing the work,
such as GPT-4o-mini, with a few validation rounds, a few test rounds,
and up to 20 total rounds of try, score, and rewrite.

Two vivid before-and-after cases show what evolution does.
A single-step math solver becomes a small pipeline: analyze the problem,
write Python code, generate three candidate solutions, vote with ScEnsemble,
and format the winner as a boxed answer.
A tiny prompt like "answer in a box" becomes a structured recipe:
assess difficulty, pick the right theorem, show steps, verify assumptions,
and only thenbox the answer.

## Where can this be used?

Anywhere a job is too big or too mixed for one prompt, EvoAgentX fits.

- Multi-hop question answering: split a question into lookups, compare evidence, and combine answers.
- Code generation and debugging: plan first, code second, test and revise in a loop.
- Math problem solving: analyze, compute with code, sample several answers, and pick the best.
- Real-world research assistants: the paper tunes Open Deep Research and OWL on GAIA,
  improving both at every difficulty level.
- Rapid prototyping: use the linear SequentialWorkFlowGraph to get a team running fast,
  then switch to a full WorkFlowGraph with branches and parallel steps when needed.

If your workflow keeps changing — new tools, new data, new edge cases —
the evolve-and-rescore loop is the main attraction.

## Conclusions & takeaways

Hand-built agent teams work, but they do not scale and they do not adapt on their own.
Fragmented tuning tricks help, yet they are awkward to stitch together.

EvoAgentX unifies the loop: build the team, run it, score it, and evolve it.
The same platform covers prompts, wiring, and evaluation, with standard
benchmarks so improvements can be compared fairly.

The headline evidence is breadth: gains on HotPotQA, MBPP, and MATH,
plus large GAIA gains for two real systems — Open Deep Research up 18.41%
overall and OWL up 20.00% overall, better at every level.
The mechanism is visible too: richer workflows and much more explicit prompts.

The honest limit from the digest: memory optimization is still under development,
so long-term memory tuning is a promise, not yet a result.
Everything else — agents, graphs, prompt and topology optimizers, scorers —
is presented as working and reusable code.

## Jargon decoder

| Term | What it really means |
|------|----------------------|
| Multi-agent system (MAS) | A team of AI agents that split a big task into smaller tasks |
| Agentic workflow | The plan for who does what, in what order, with what data |
| Workflow graph W = (V, E) | A diagram of tasks (dots) and dependencies (arrows) between them |
| Agent optimizer | The tuner that rewrites agent instructions and tool settings |
| Workflow optimizer | The tuner that rewires the team layout and task order |
| TextGrad | A method that improves prompts using feedback, like gradients for words |
| MIPRO | A method that searches for better prompts, often with examples |
| AFlow / SEW | Methods that search for better workflow shapes and execution paths |
| ScEnsemble | A voting step that picks the best answer from several tries |
| Task-specific evaluator | A scorer that checks answers against known correct answers |
| LLM-based evaluator | A scorer where a language model judges quality and consistency |
