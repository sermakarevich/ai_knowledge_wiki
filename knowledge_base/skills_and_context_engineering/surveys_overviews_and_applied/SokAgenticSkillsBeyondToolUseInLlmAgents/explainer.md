> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# SoK: Agentic Skills -- Beyond Tool Use in LLM Agents — In Plain Language

## What is this about?

This paper is a map of a new building block for AI agents: the *skill*.

A tool is one action, like "search the web" or "write a file."
A plan is a one-time to-do list for one task.
A skill sits in between: a reusable recipe the agent can call again and again.

Think of the difference between a single kitchen tool, a dinner plan
for tonight, and a tested recipe card you keep and reuse for months.
The paper argues agents need more recipe cards, not just more tools.

It defines a skill as four parts working together:
when to use it, what steps to run, when to stop, and how to call it.
It then traces a skill from birth to retirement, lists seven common
ways to build and share skills, and asks how to keep them safe and useful.

## Why does it matter?

Without skills, agents forget everything after each task.

Every new bug, form, or web page forces the agent to reason from scratch
inside a small working memory. That wastes time, tokens, and makes
mistakes more likely — like re-learning to debug every null-pointer error.

Skills fix this by acting as *procedural memory*: "how to do things,"
not just "what happened." The paper reports a striking test:

- Carefully written skills raised success rates by about 16 points on average.
- Self-made, unverified skills lowered success slightly on average.
- A smaller model with good skills could beat a larger model without them.

In other words, good procedures can partly replace bigger models.
Bad procedures are worse than none, so quality control is the whole game.

Safety matters just as much. When skills are shared like app-store
plugins, one bad download can steal keys, wallets, or files.
A real incident reviewed in the paper saw over a thousand malicious
skills appear in weeks, showing this is not a theoretical worry.

## How does it work?

A skill has four jobs, even if they live in different places:

1. **Should I run now?** Check the situation and goal.
2. **What do I do?** Run instructions, code, learned behavior, or a mix.
3. **Am I done?** Know when to stop and hand control back.
4. **How do others call me?** Offer a clear name and inputs, like a function.

Around that core, skills follow a life cycle:

- **Discovery:** notice a repeated pattern worth saving, from demos,
  curricula, plans, or trial and error.
- **Practice:** try it, reflect on failures, and improve reliability.
- **Distillation:** shrink a long trace into a short, general recipe.
- **Storage and retrieval:** file it by description and find it later
  by similarity, importance, or task match.
- **Execution:** run it in the right way — text in context, code in a sandbox,
  or learned weights in the model.
- **Evaluation and update:** test whether it still helps, then keep, fix, or retire it.

Builders combine seven patterns: show a short preview then load details,
ship runnable code, enforce a fixed workflow, let the library grow itself,
mix human-readable notes with code, use skills that write new skills,
and distribute everything through a marketplace.

At runtime, agents pick skills by search or by reasoning, stack them
into hierarchies, recover from failure by retrying or backtracking,
and sometimes share them across a team of agents.

## Where can this be used?

The same skill idea stretches across very different jobs:

- **Coding:** debug systematically, write tests first, then fix and verify.
- **Web work:** fill forms, extract data, and finish multi-step workflows.
- **Office and mobile apps:** repeat demonstrated clicks and data entry reliably.
- **Data tasks:** query databases, handle schema changes, retry safely.
- **Multi-tool jobs:** search, extract, summarize, and store in one package.
- **Robots and games:** learn reusable moves that respect what is physically possible.
- **Marketplaces:** download versioned skills with dependencies, like npm for agents.

The lesson is to combine patterns: a shared plugin that loads quickly,
runs safe code for routine steps, uses words for edge cases,
and locks critical steps into a fixed order.

## Conclusions & takeaways

1. Skills are reusable, callable procedures — more than tools, plans, or templates.
2. Their value is reliability plus memory savings, not just convenience.
3. Curated, focused, verified skills help a lot; bloated or self-made ones can hurt.
4. Short and specific beats long and exhaustive: 2–3 focused modules beat a manual.
5. The same skill layer creates new attacks: poisoned listings, hidden payloads,
   tricked activation, misuse of trusted skills, and drift as the world changes.
6. Defense needs layers: signatures, sandboxing, audits, monitoring, and version pins.
7. Big open problems remain: verified self-improvement, unsupervised discovery,
   auditing words as well as code, handling drift, and who is liable when skills fail.

The short version: treat skills like software libraries. Curate them,
test them, version them, sandbox them — or they will slow the agent down
and open the door to attackers.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Agentic skill | A saved, reusable how-to an agent can call when it fits |
| Tool | One atomic action, like one API call, with no memory of why |
| Procedural memory | Knowing *how* to act, as opposed to remembering facts or events |
| Applicability condition | The "should I run now?" check before using a skill |
| Execution policy | The actual steps inside the skill, in words, code, or both |
| Termination condition | The "am I done or failed?" signal that hands control back |
| Progressive disclosure | Show a short menu first, load full details only when needed |
| Self-evolving library | A collection that writes new entries from its own successes |
| Supply-chain attack | Harm hidden in a shared package that spreads to everyone who installs it |
| Deterministic evaluation | Grading by checking the final result, not by human opinion |
