> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Survey on Agent Workflow -- Status and Future — In Plain Language

This is a plain-language guide to a survey by Chaojia Yu and colleagues
(Sichuan University) that reviews over 20 agent-workflow systems,
from academic frameworks to industry platforms. No math or code needed.

## What is this about?

Imagine one smart assistant that can use tools, remember things, and reason
toward your goal. That is an AI agent: a language model plus a "body"
of memory and tools like search engines, calculators, and databases.

Now imagine a whole team of such assistants with a shared game plan:
who does what, in which order, and how they hand work to each other.
That shared game plan is an agent workflow.

The survey maps this young field. It asks: what can these team-of-agent
systems do, how are they built, and where are the gaps?
It compares more than 20 well-known systems — including ReAct, AutoGen,
CAMEL, ChatDev, LangGraph, CrewAI, n8n, and others — along two axes:
what they can do (planning, tool use, teamwork, memory) and how they
are built (roles, control flow, languages, protocols, deployment).
In short: single agents are clever loners; workflows turn them into an organized crew.

## Why does it matter?

A single powerful agent still hits limits. Like one person trying to run
a whole hospital, it cannot easily split work, double-check itself,
or adapt when the job changes. Without coordination, agents act like
isolated units that cannot cooperate well.

Workflows fix that. They make agent behavior:

- Scalable: break big jobs into small subtasks shared across agents.
- Controllable: spell out "what happens next" step by step, like a recipe.
- Secure and reliable: add checkers, reviewers, and guardrails.

The survey argues workflows are becoming the backbone of the AI ecosystem —
the layer that lets agents from different makers, with different skills,
work across roles and tools on messy, multi-step real-world tasks.
Without a shared framework, every company reinvents the same plumbing
and agents cannot talk to each other.

It also matters because running these teams is expensive. Every call to
a big language model burns tokens, so smarter coordination directly
saves money and waiting time.

## How does it work?

Think of a workflow in three layers, like a restaurant:
1. The dining room (UI/UX): where you place your order in plain words.
2. The kitchen manager (workflow management): decides the order of dishes,
   who cooks what, and when to redo a dish.
3. The cooks (agent collaboration): specialized agents that cooperate,
   chat, and pass subtasks around.
Agents take on roles, much like film crews. Common roles include:

- Planner (or Commander): splits the big task and assigns pieces.
- Executor (or Coder/Worker): does the subtask or calls a tool.
- Parser: reads outside data such as files, forms, or code.
- Critic/Reviewer: checks results and sends back fixes.
- Memory manager and Communicator: keep context and messages flowing.

Work can be organized in five basic patterns:
- Chain: step A feeds step B feeds step C, like an assembly line.
- Parallelization: run independent jobs at the same time.
- Routing: send each request to the right specialist by its type.
- Orchestrator–Workers: one boss agent splits work among helpers.
- Evaluator–Optimizer: one agent drafts, another grades and asks for rewrites.

Two execution styles exist. Static workflows follow a fixed recipe.
Dynamic workflows adapt on the fly as agents decide what to do next.
Under the hood, most systems loop through perceive, reason, decide,
act, and learn from feedback.

A concrete example is LangChain. You give it models, prompt templates,
memory (short- and long-term), chains that link steps, and standard tools.
It runs a think-and-act loop: think, pick a tool, run it, read the result,
and repeat until done. Newer versions add graph-style teamwork.

Two famous patterns show the range. ReAct alternates written reasoning with
actions ("search, act, check") and underpins many later tools. ReWoo plans
all tool calls up front and runs them together, saving tokens. AutoGen's
OptiGuide uses a Commander plus a Writer (writes code) and a Safeguard
(checks it), looping until the code runs or time runs out.

Tuning these teams is still hard. The survey lists four approaches:
hand-tweaking small teams by trial and error; heuristic rules of thumb
that are fast but can get stuck; Bayesian search that explores options
efficiently for small teams but is unproven at large scale; and asking
a language model itself to suggest better workflows, which handles words
well but struggles with numbers, memory-heavy, or spread-out systems.

## Where can this be used?

The same teamwork recipe gets customized per scene — different flows,
roles, tools, and feedback for each job. Five areas already use it:
- Healthcare: a treatment-planning agent that reads biomedical knowledge
  and drafts personal plans, plus medical Q&A that switches between
  knowledge graphs and web search.
- Urban planning: agents that draft a city plan, simulate it, remember
  what worked, and loop again to improve.
- Finance: platforms where analyst-like agents split a hard money question
  into steps, schedule the work, and team up on investment analysis.
- Education: feedback helpers for large online courses, and tutoring teams
  that break down topics, reflect on mistakes, and track short- and
  long-term memory of each learner.
- Law: simulated courtroom-style scenarios that generate practice data
  for training legal AI.

The broader idea is scene customization: a research helper stresses
finding papers and formatting citations, a coding helper stresses writing
and debugging code, and a DevOps helper watches logs and deployments.
Same engine, different uniforms.

## Conclusions & takeaways
- Lone agents do not scale; structured teamwork does. Workflow is the
  playbook that makes many agents act as one reliable system.
- The field has converged on shared ingredients (planning, tools, memory,
  roles, loops) but still lacks one common standard for describing and
  connecting workflows across vendors.
- Hands-on tuning works only for tiny teams; automatic, large-scale, and
  cost-aware optimization is still an open problem, especially as token
  bills grow.
- Real value already shows in clinics, cities, markets, classrooms, and
  courtrooms — mostly by tailoring a general framework to one scene.
- The long-term target is auto-pervasive agents: helpers that need only
  a general goal, then keep acting, reasoning, and adapting on their own.
  Getting there will need better standards, safety checks, and optimizers.
- Note on sources: the security/conclusion wiki page held only reference
  text, so safety and final-conclusion claims are left out, not guessed.

## Jargon decoder
| Term | What it means in plain words |
|---|---|
| Agent | A language model plus memory and tools that can decide and act on its own. |
| Workflow | The step-by-step playbook saying who does what and in which order. |
| Multi-agent system (MAS) | Several agents that chat, split work, and solve a job together. |
| Orchestration | Coordinating many agents and tools so the whole job runs smoothly. |
| Chain / DAG | A recipe drawn as boxes and arrows; a DAG simply forbids loops. |
| ReAct loop | Alternating "think a little, do a little" until the task is done. |
| Planner–Executor | One agent makes the plan, others carry out the pieces. |
| Token cost | The metered price of each model call; more calls means more money and delay. |
| Scene customization | Adapting one general teamwork kit to one job, like clinics or coding. |
| Static vs dynamic workflow | Fixed recipe versus a plan that rewrites itself as it goes. |
