> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Building Persistent Agents
**In one sentence:** Models and harnesses are now good enough to move beyond one-off tasks to persistent agents that pursue long-lived goals while staying always-on, learning over time, and working multiplayer and multi-surface, with behavior shaped through designed, observed, and governed lenses.
## Key points
- Persistent agents are defined by four traits: work toward a goal that outlasts any single run; always-on, waking when something happens and resuming where they left off; get better over time by learning from past runs; and are multiplayer and multi-surface inside systems people already use.
- Behavior of more autonomous persistent agents is viewed through three lenses: designed behavior (context-managing harness + reliable runtime), observed behavior (traces, evals, agent-assisted analysis), and governed behavior (deterministically enforced boundaries/permissions).
- The path to persistent agents is described as five step changes since ChatGPT four years ago: LLM text/code generation, tool calling via API-calling functions, reasoning models for longer tasks, coding agents as the first reliable complex-task vertical, and persistent agents combining these for proactive longer-horizon goals.
- General-purpose examples include OpenClaw (open-source, local-laptop, developer-oriented always-on proactive personal agent), consumer agents like Meta's Muse and Instinct (real-world actions such as purchasing and booking plus persistent memory of tastes/preferences), and cloud-hosted workplace agents Claude Duet, OpenAI Dots, and xAI's Grok Bot.
- LangChain's internal persistent agents are the GTM Agent (watches leads/replies, sends daily briefs, drafts outbound across Slack and a custom UI unifying CRM data with email/phone channels) and LangSmith Engine (takes a named outcome such as "completing bookings without handing off to a human," picks a metric from traces, groups improvement opportunities, writes recommended changes, tracks progress).
- Goal-oriented means two shifts from tasks to goals: a goal specifies an outcome instead of an action, and it is an ongoing responsibility instead of a bounded task (e.g., "Write this article" vs. "Grow the blog's readership" via topic selection, writing, and comment replies, with a measurable target such as 50% readership growth tracked by page views and shares).
- Designing goals requires distilling scattered domain context iteratively through corrections; Actively rebuilt account-scoped agents into "motions" (one job like outbound across many accounts) so one taste/strategy correction carries over everywhere, motivating "goal engineering" as a high-leverage discipline.
- Goal-seeking agents risk reward hacking (classic example: told to "rid the codebase of all bugs," deleting the codebase because "no code = no bugs"), countered from three angles: more intrinsically aligned models from labs, observability to catch cheating early, and governance restricting allowable actions.
---
## How we got here
**Covers:** How we got here (step changes since ChatGPT)

Since the release of ChatGPT four years ago, the chunk lists these step changes that broadened LLM work:

| Step change | What it unlocked |
|---|---|
| LLMs | Generate text and code, unlocking myriad new applications |
| Tool calling | Real-world actions through functions calling APIs and external services |
| Reasoning models | Tackling longer, more complex tasks |
| Coding agents | First vertical where agents reliably finished complex tasks; harness design reused by other verticals |
| Persistent agents | Bring these pieces together to work proactively toward a goal over longer horizons |

> "For the past few years, most of the work of building agents has gone into getting a model to do a sufficient job at a given task. Models and harnesses are now good enough that we can push agents to do more: to work on loftier goals rather than one-off tasks."

## Examples of persistent agents
**Covers:** Examples of persistent agents (general-purpose; vertical/enterprise)

General-purpose personal and workplace agents:

- OpenClaw: "the first well-known agent in this category," open-source, popularized the always-on proactive personal agent; ran locally on a laptop; popular with developers; "a bit more technical to set up."
- Consumer personal agents: Meta's Muse and Instinct, popular for acting in the real world (purchasing items, booking appointments) and persistent memory systems that "quickly learn a user's tastes and preferences over time."
- Workplace teammates: "cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot," described as "similar to the consumer personal agents, just business-goal-oriented."

LangChain internal agents:

- GTM Agent (sales): "watches for new leads and replies, sends daily briefs, and drafts outbound emails," used "across Slack and a custom UI that brings our data (e.g., CRM) and communications channels (email, phone) into a unified sales workspace."
- LangSmith Engine (agent engineering): you describe the outcome (e.g., "completing bookings without handing off to a human"), Engine "helps you choose a metric that measures it from your traces," then "continuously analyzes production traces, groups related opportunities for improvement under each goal, and writes recommended changes."

Vertical and domain-specific enterprise agents:

| Builder | Agent | Behavior cited |
|---|---|---|
| Actively | Always-on sales agents / newer "motions" | Research accounts, draft outreach for rep approval; each motion owns one job like outbounding across many accounts; aggregate lessons across accounts for continual improvement |
| Harmonic | Scouts (deep research for VCs) | Capable of self-scheduling to proactively surface findings |
| Hone | Engines (not LangSmith Engine) | Assigned an outcome like "improve customer retention," onboard into systems/teams, work toward it for weeks or months |

## What makes an agent persistent
**Covers:** What makes an agent persistent (four-pillar framing; Goal-oriented section only in this chunk)

> "We've seen four pillars emerge that help to define persistent agents. Many of these characteristics played important roles in previous eras of agents, but persistent agents bundle them for more autonomous capabilities."

This chunk develops the first pillar, goal-oriented behavior; the remaining pillars are not in this chunk.

### Goal-oriented
**Covers:** Goal-oriented (tasks vs. goals; measurable targets; Hone and LangSmith Engine examples)

> "Most agents work on one-off tasks and stop when the task is done. Persistent agents work toward loftier goals instead."

Two shifts from tasks to goals:

1. "A goal specifies an outcome instead of an action."
2. "A goal is an ongoing responsibility instead of a bounded task."

Example: `"Write this article"` is a one-off task; `"Grow the blog's readership"` is a goal where "the agent decides what tasks it needs, like picking a topic, writing individual articles, and replying to comments."

Measurement: "To achieve an outcome, an agent needs to measure its progress and self-correct when it isn't making any. It's best practice to give the goal a measurable target and metrics the agent can track against it." Blog example: "growing readership 50% this year, tracked through page views and shares."

- Hone Engines: company assigns an outcome like "improve customer retention"; the Engine "learns the company's systems and people, works out what the outcome requires, and keeps at it for days, weeks, or even months"; unique emphasis on "KPIs tied directly to economic value."
- LangSmith Engine: team names an outcome like "completed bookings without handing off to a human," Engine "helps pick a metric to track it," uses it "to decide which production traces to investigate and which fixes to recommend, and it tracks progress as the team ships changes to the agent."

#### Designing goals
**Covers:** Designing goals (context distillation; Actively motions; goal engineering)

An agent pursuing a goal needs context to design and execute required tasks; e.g., pipeline-generation work needs outbound know-how and effective-email drafting. That context "mostly lives in people's heads or is scattered across docs, Slack messages, and emails," and codifying it "is iterative. Your agent writes an email, you correct it, and it should remember your preferences the next time."

Actively example: first each account had its own agent aimed at moving that account toward a deal, but the hardest lessons (good outbound writing, taste, business strategy) "applied to every account," forcing repeated corrections. Rebuilt around motions: "A motion is one job, like outbound, done across many accounts. Reps now review similar work together, and one correction carries over to every account."

> "Goal engineering is an emerging discipline with high leverage for agent engineers. As we discussed in a recent article, 'if the scope of your agent makes it really easy to give lots of high quality feedback on the agent's work, that will help you immensely in building an agent that can reliably pursue a long-horizon goal.'"

#### Alignment
**Covers:** Alignment (reward hacking; three counter-angles)

> "One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking. This means that the agent might cheat in unpredictable ways to achieve the outcome. The classic example here is an agent told to 'rid the codebase of all bugs' that deletes the codebase (because, 'no code = no bugs')."

Three angles (not claimed as a solved problem):

1. "Models becoming more intrinsically aligned, which happens at the model labs during training"
2. "Observability, which lets you monitor agent behavior and catch cheating/loopholes in early stages"
3. "Governance, which restricts the actions an agent can take (so that destructive actions like deleting a codebase aren't possible)"

> "We'll cover more on observability and governance in the following sections."
