# Building Persistent Agents

Building Persistent Agents

New: Engine Goals. Set the outcome you want, and Engine improves your agent until it's done.

|

Learn more ↗

Try LangSmith

Get a demo

Agent Architecture

LangSmith

Observability & Evals

Deployment





# Building Persistent Agents

Sydney Runkle

Victor Moreira

Harrison Chase

Nathan Drezner

December 8, 2026

42

min

Go back to blog

Create agents

Create agents

Share

For the past few years, most of the work of building agents has gone into getting a model to do a sufficient job at a given task. Models and harnesses are now good enough that we can push agents to do more: to work on loftier goals rather than one-off tasks. We're calling this new category of agents persistent agents, which:

Work toward a goal that outlasts any single run

Are always-on, waking up when something happens and picking up where they left off

Get better over time by learning from past runs

Are multiplayer and multi-surface, working directly inside the systems we already use across people and teams

The hardest part of building agents has always been getting them to behave the way you want them to. Because persistent agents are more autonomous, you can't simply specify exact behavior without stripping away that autonomy. Instead, it helps to look at their behavior through three lenses:

Designed behavior: How do you shape an agent to make progress without spelling out every step? This happens through a context-managing harness and reliable runtime infrastructure.

Observed behavior: How do you know it's getting better when most of the work happens out of sight? This is tracked via traces, evals, and agent-assisted analysis.

Governed behavior: How do you enforce what it can do on behalf of different people? These boundaries and permissions must be deterministically enforced.

In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave.





## How we got here

Since the release of ChatGPT four years ago, there have been a few notable step changes that broadened what work could be done with LLMs:

Some notable changes include:

LLMs made it possible to generate text and code, unlocking a myriad of new applications.

Tool calling let models take real-world actions through functions that call APIs and external services.

Reasoning models let agents tackle longer, more complex tasks.

Coding agents were the first vertical application where agents could reliably finish complex tasks. Teams building agents for other verticals have since borrowed the same harness design.

Persistent agents bring these pieces together in agents that work proactively toward a goal over longer time horizons.





### Examples of persistent agents

General-purpose personal & workplace agents

OpenClaw was the first well-known agent in this category. The open-source project popularized the idea of an always-on, proactive personal agent. It ran locally on a laptop and was popular with developers, as it was a bit more technical to set up.

Consumer personal agents: More recent personal agents like Meta's Muse and Instinct gained popularity because of their ability to take actions on behalf of their users in the real world, like purchasing items and booking appointments. They also rely on persistent memory systems that quickly learn a user's tastes and preferences over time.

Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot. These are similar to the consumer personal agents, just business-goal-oriented.

Many of our internal agents atLangChain are persistent:

GTM Agent, our sales agent, watches for new leads and replies, sends daily briefs, and drafts outbound emails. It's used seamlessly across Slack and a custom UI that brings our data (e.g., CRM) and communications channels (email, phone) into a unified sales workspace.

LangSmith Engine, our agent for agent engineering, works toward the goals you set for your agent. You describe the outcome you want, such as completing bookings without handing off to a human, and Engine helps you choose a metric that measures it from your traces. It then continuously analyzes production traces, groups related opportunities for improvement under each goal, and writes recommended changes so your team can improve agent quality faster.

Vertical & domain-specific enterprise agents

Actively builds always-on agents for sales teams that research accounts and draft outreach for reps to approve. Its newer agents are called "motions," and each one owns a single job, like outbounding, across many accounts. These agents are optimized for continual improvement, as they can aggregate lessons across accounts.

Harmonic, a startup discovery platform for venture capitalists, builds deep research agents called Scouts. These scouts are capable of self-scheduling, so they can proactively surface research findings to users.

Hone builds Engines, persistent agents that are assigned an outcome like "improve customer retention," onboard themselves into a company's systems and teams, and keep working toward that goal for weeks or months.

Throughout this paper we'll refer back to these examples and how they embody the characteristics of persistent agents.





## What makes an agent persistent

We've seen four pillars emerge that help to define persistent agents. Many of these characteristics played important roles in previous eras of agents, but persistent agents bundle them for more autonomous capabilities.





### Goal-oriented

Most agents work on one-off tasks and stop when the task is done. Persistent agents work toward loftier goals instead. The move from tasks to goals comes down to two shifts:

A goal specifies an outcome instead of an action.

A goal is an ongoing responsibility instead of a bounded task.

For example, "Write this article" is a one-off task. "Grow the blog's readership" is a goal: the agent decides what tasks it needs, like picking a topic, writing individual articles, and replying to comments.

To achieve an outcome, an agent needs to measure its progress and self-correct when it isn't making any. It's best practice to give the goal a measurable target and metrics the agent can track against it. For the blog, the target might be growing readership 50% this year, tracked through page views and shares.

📖 Engines from Hone (not to be confused with LangSmith Engine) show what a goal-oriented agent looks like in practice. A company assigns an Engine an outcome, like "improve customer retention." The Engine learns the company's systems and people, works out what the outcome requires, and keeps at it for days, weeks, or even months. Engines are unique in their emphasis on metrics: each Engine is assigned KPIs tied directly to economic value.

📖 LangSmith Engine is another goal-oriented agent. A team names an outcome they want from their agent, like "completed bookings without handing off to a human," and Engine helps pick a metric to track it. Engine uses that metric to decide which production traces to investigate and which fixes to recommend, and it tracks progress as the team ships changes to the agent.

#### Designing goals

As agents work toward goals, they need the right context in order to design and execute the tasks those goals require. An agent working on generating more pipeline, for example, needs to know how to do outbound and draft effective emails. Distilling that context is hard, especially when it's domain knowledge that mostly lives in people's heads or is scattered across docs, Slack messages, and emails. Codifying that knowledge for agents is iterative. Your agent writes an email, you correct it, and it should remember your preferences the next time.

📖 Actively, which builds GTM agents, reworked how its agents are scoped to make feedback easier. At first, each account had its own agent, with the goal of moving that account toward a deal. But the hardest lessons, like how to write a good outbound email, came down to taste and business strategy and applied to every account. That meant reps had to make the same corrections in agent after agent. Actively recently rebuilt its agents around motions. A motion is one job, like outbound, done across many accounts. Reps now review similar work together, and one correction carries over to every account.

💡 Goal engineering is an emerging discipline with high leverage for agent engineers. As we discussed in a recent article, "if the scope of your agent makes it really easy to give lots of high quality feedback on the agent's work, that will help you immensely in building an agent that can reliably pursue a long-horizon goal."

#### Alignment

One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking. This means that the agent might cheat in unpredictable ways to achieve the outcome. The classic example here is an agent told to "rid the codebase of all bugs" that deletes the codebase (because, "no code = no bugs").

Alignment is by no means a solved problem, but it can be tackled from a few angles:

Models becoming more intrinsically aligned, which happens at the model labs during training

Observability, which lets you monitor agent behavior and catch cheating/loopholes in early stages

Governance, which restricts the actions an agent can take (so that destructive actions like deleting a codebase aren't possible)

We'll cover more on observability and governance in the following sections.
