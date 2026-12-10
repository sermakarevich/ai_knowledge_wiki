> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Raven: The Harness of Harnesses for Composable Agentic Intelligence — In Plain Language

## What is this about?

An AI agent is more than a language model. It is the model plus everything around it: the tools it can call, how it manages its memory, the skills it can use, and how it recovers from mistakes. The paper calls that surrounding layer the **harness**.

Today people build one harness by hand for each kind of job: one for coding, one for research, one for making slides. This paper, from EverMind AI, asks a different question: what if a system could build these specialized agents on its own, keep improving them, and then get them to work together?

**Raven** is the answer. It is an open-source system with four main parts:

- **Specialist agents.** Raven ships its own (Raven-Research, Raven-Code, Raven-Design, Raven-Oncall). It can also use outside agents such as Claude Code and Codex.
- **A Host Agent.** It acts like a project manager. It breaks a goal into subtasks, hands each one to the best agent, and puts the results together.
- **Ways to improve.** Harnesses evolve, memory is kept, and useful skills are saved and reused.
- **A theory.** It says when teamwork of this kind is guaranteed to help.

## Why does it matter?

Two problems hold agents back today:

1. **Hand-built harnesses do not scale.** Every new model or domain brings many interacting design choices to tune by hand.
2. **One harness rarely fits everything.** A harness tuned for coding bakes in assumptions about tools and outputs. Joining it with a research agent or a design agent is awkward, because the handoffs do not line up.

If agents could be built automatically and combined safely, one assistant could handle work that no single agent does reliably. The authors' long-term picture is an "All-Domain Collaboration Network". Each device or environment would run its own Raven instance, and the instances would talk to each other.

The paper also reports measured gains. A few examples:

- On a new test of task planning, Raven's plans matched the reference answer exactly 71.1% of the time, against 60.7% for the best baseline.
- On long on-call style science jobs, Raven-Oncall solved 14 of 17 tasks (82.35%) against 11 (64.71%) for Claude Code. It cost $5.10 per case instead of $13.60.
- On slide generation, Raven-Design scored 72.9 against 52.4 for Claude Code with the same underlying model.

## How does it work?

**1. The Host Agent plans with a map of tasks.**
The host writes a plan as a graph. Each box is a call to one agent, and each arrow means "this step needs that step's output". Before any work starts, the system runs five groups of checks on the plan: format, structure, agent skills, agent status and environment. If a check fails, nothing runs. This avoids half-finished jobs.

**2. Work is run and judged step by step.**
Steps start as soon as their inputs are ready. Each step's result is saved as a file, and the next step reads it. A separate model call judges whether each step really did its job. If a step fails, the host picks one of three options: continue with a hint, give up on it, or re-plan. The host also answers a worker's questions itself, but only when the answer is clear. It never approves risky actions such as deleting, sending or paying.

**3. Agents keep experience.**
- *Group memory* passes relevant past experience and recent feedback into each agent's input.
- *EverOS* turns raw history into episodes, facts and scenes, and stores them as plain Markdown files.
- *Skill Forge* finds useful skills from three places: local ones, ones learned from memory, and a catalogue of about 96,000 curated skills (SkillHub). A gate model then picks a small set to hand to the agent. New skills are also written from past cases.

**4. Harnesses improve themselves.**
The model stays frozen. Only the harness around it is edited, in four areas: memory, planning, capability and action. The system looks at why a run failed, proposes a fix, and tests it on a sample of tasks. A "Gene Bank" keeps the best harness for each type of edit and failure. A candidate is accepted only if it clearly beats the current one in a paired test.

**5. The theory gives the guarantee.**
Every step and every handoff has a stated contract and a cost. The main results are:
- If every step succeeds and the budget holds, the answer is correct.
- The chance of success is at least 1 minus the sum of the per-step error bounds. No independence between errors is assumed.
- When the agents are good at different things, the team can solve tasks that none of them solves reliably alone.

These results are sufficient conditions, not a promise for every case. The paper says plainly that average test scores do not prove the assumptions hold.

## Where can this be used?

- **Deep research:** web questions that need many searches and careful reading (Raven-Research).
- **Software work:** bug fixing and moving a codebase to a new stack (Raven-Code). It also handles data analysis over databases.
- **Design:** slide decks, posters, dashboards and websites (Raven-Design).
- **Long-running science and engineering jobs:** pretraining a small model within a GPU-hour budget, or running simulations (Raven-Oncall). This agent sleeps between checks without calling the model, and it closes a job only with a report that passes a gate.
- **Mixed jobs:** for example "research a topic, then build a deck about it". The host can chain several specialists.
- **Existing agent stacks:** teams can plug in their own agents through adapters instead of rebuilding them.

## Conclusions & takeaways

- Treat each model–harness pair as a building block. Compose blocks with a typed, checked plan instead of loose chat between agents.
- Checking a plan before running it, and judging each step afterwards, makes multi-agent work easier to inspect and safer to stop.
- Good skill libraries help most when the agent also runs, verifies and fixes its work. Raven gained more than OpenClaw from the same skill selections.
- The reported results are strong but have caveats the paper itself states:
  - Costs for some baselines are not on a common basis.
  - Public benchmark copies may have leaked into model training.
  - Group memory is off by default and not evaluated.
  - The coding gains on some benchmarks are small, such as +2.0 points on SWE-bench Pro.
- Self-evolved harnesses improved a frozen model on all seven tested benchmarks, by +5.1 to +15.4 points. The guarantees cover the training search, not tasks the system has not seen.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Harness | Everything around a model that makes it an agent: tools, memory, skills, rules, recovery steps. |
| Host Agent | The "project manager" agent that splits a goal, assigns agents and merges results. |
| DAG (task graph) | A map of steps with arrows for "needs output from". It has no loops. |
| Admission checks | Tests a plan must pass before any step runs. |
| Skill Forge / SkillHub | Raven's system for finding, choosing and writing reusable how-to procedures, and the catalogue it draws from. |
| EverOS | Raven's long-term memory, which turns history into episodes, facts and scenes. |
| Gene Bank | A store that keeps the best harness found for each kind of edit and failure. |
| Frozen model | A model whose weights are never changed. Only the harness around it is improved. |
| MAOB | Multi-Agent Orchestration Benchmark: 140 tasks that test how well a system plans who does what. |
| Reliable task coverage | The set of tasks a system solves with high enough probability inside a fixed budget. |
| RRF (reciprocal rank fusion) | A way to merge several ranked lists by rank position, so different score scales do not clash. |
