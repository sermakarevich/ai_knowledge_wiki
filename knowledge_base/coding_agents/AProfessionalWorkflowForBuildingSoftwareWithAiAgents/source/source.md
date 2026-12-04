> PDF source: /private/tmp/medium_src/medium-constrain-ai-workflow.md (no local source.pdf; local-file article input)
# Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f
Source: /private/tmp/medium_src/medium-constrain-ai-workflow.md
Kind: article
Fetched: 2026-10-30T04:55:05.533478+00:00
Tool: local-file
Topic: research

Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f

# A Professional Workflow for Building Software With AI Agents

22

Listen

Share

I’m a hands-on Engineering leader, and I build real software systems with AI agents at work, on personal projects, and increasingly with my teams.

AI can write code. That part’s done. What it’s terrible at is knowing what not to do.

If you’ve tried to build anything non-trivial with AI agents, you’ve probably seen the failure modes:

- Requirements quietly mutate mid-implementation

- Architecture gets “simplified” for speed

- One agent learns something critical and no other agent benefits

- Context evaporates between sessions

- Humans lose track of why decisions were made

The problem isn’t model capability. It’s process collapse.

This article describes my current workflow for developing applications with AI agents in a way that prioritizes correctness, alignment, and durability over raw speed. This setup is evolving fast but the underlying principles have held up surprisingly well as models and tooling change.

I’ll walk through:

- the mental model

- the tools I use

- how they fit together

- and how you can emulate this approach without copying it blindly

I’ve also included my AGENTS.md as a downloadable starting point. That file does a lot of the heavy lifting, and importantly, reflects lessons learned the hard way.

## The Core Idea: Constrain the AI, Don’t “Empower” It

Most AI dev workflows focus on capability: better prompts, bigger models, more autonomy.

I optimize for something else:

> AI should operate inside a clear hierarchy of authority, or it will invent one.

AI should operate inside a clear hierarchy of authority, or it will invent one.

This wasn’t obvious to me at first.

Early versions of this workflow failed in very predictable, and very painful, ways. Agents would drift from intent, reinterpret requirements, or make what looked like “reasonable” shortcuts that violated architectural constraints. More than once, an agent merged directly to main without any meaningful UAT because nothing in the process made that behavior explicitly invalid.

The code usually worked. That was the problem.

What I learned over many iterations is that suggested process is ignored. Only mandatory, authoritative process actually shapes agent behavior. Ordering also matters. The sequence in which agents encounter intent, constraints, and execution instructions has a real psychological effect on how they reason about their work.

Getting that ordering right took a long time.

I also learned this the hard way: my earliest attempts tried to pack everything into AGENTS.md. The file became bloated, brittle, and hard to reuse. Splitting responsibilities across an AGENTS file, specification files, and explicit policy files let me keep the core instructions tight and reusable while still enforcing the depth of governance I wanted.

That structure didn’t emerge fully formed. It took many revisions, several false starts, and a lot of cleanup to get there.

Every system I use now enforces a clear hierarchy of authority:

- Business intent — what we’re building and why

- Architecture constraints — what is allowed and forbidden

- Feature behavior — how the system should act

- Execution design — how work is broken down and accepted

- Procedural memory — what we learned so we don’t repeat mistakes

If those layers drift or conflict, the agent must stop and escalate. Speed is never an excuse to bypass alignment.

That principle shows up everywhere in the workflow, and it’s the throughline that keeps the system from drifting as agents get faster and more capable.

The question, then, is how you actually encode that hierarchy in a way both humans and AI agents can follow consistently, repeatably, and without relying on tribal knowledge or constant supervision.

For me, the first concrete answer to that question was an execution primitive that treats work itself as a governed artifact.

## Beads: Execution Is a First-Class Artifact

Beads was originally designed by Steve Yegge as a lightweight, CLI-first system for tracking work as a hierarchy of Epics and Issues, with an emphasis on thinking clearly about work, not just tracking it.

What Beads was designed for:

- Clear decomposition of work

- Explicit acceptance criteria

- Minimal ceremony

- CLI-native workflows

What I use Beads for:

- Treating execution as a contract, not a task

- Forcing design and intent to exist before implementation

- Giving AI agents a durable, inspectable unit of work

Beads are not tickets. They are execution contracts.

A bead doesn’t just answer “what should I do?” It captures:

- links to the relevant PRDs

- architectural constraints

- execution design

- acceptance signals

For anything non-trivial, design lives on the bead.

That matters because AI agents are very good at completing tasks, and very bad at knowing whether they should be doing them in the first place. Beads force that conversation to happen before code exists.

Typical workflow looks like:

```
bd ready
bd show <id>
bd update <id> --status in_progress
```

And when design matters:

```
bd update <id> --design "$(cat design.md)"
```

If a bead doesn’t contain DESIGN, the work is incomplete even if the code “works.”

## What About My Project Management Tool?

I want to be explicit about this up front: your existing project management tool is probably doing exactly what it was designed to do.

In my own career, that tool has most often been Jira, but the same observations generally apply to Linear, Asana, Shortcut, Azure DevOps, and similar systems.

Across organizations, these tools are typically used for (this list is not exhaustive):

- collaborating with Product Owners and other stakeholders

- defining high-level objectives and features

- running Scrum, Kanban, and other project-management workflows

- tracking delivery at the program and portfolio level

- elevating visibility to leadership

That pre-work matters. I still do it. Where most project management tools start to break down today is as an execution surface for AI agents.

What I use Beads for instead:

- agent-first execution

- binding work to explicit design and constraints

- creating units of work that can be inspected, resumed, and reasoned about by machines

A project-management task may:

- inform a PRD

- influence priority

- provide context

But it does not always map 1:1 to a bead, and that’s intentional.

> Project management tools capture organizational intent.
Beads capture executable intent.

Project management tools capture organizational intent.
Beads capture executable intent.

That line may blur in the future. Agents will get better. Project management platforms will evolve. When that happens, my opinion may change.

For now, this separation works extremely well, and crucially, without forcing teams to abandon tools they already rely on.

## CASS: Memory That Survives Agents, Sessions, and Time

CASS was designed as a procedural memory system for AI agents. Not a chat history, not a document store, and not a dumping ground for thoughts.

What CASS was designed for:

- Capturing durable procedural rules

- Sharing learning across agents

- Avoiding repeated mistakes

What I use CASS for:

- Teaching agents how to work, not what to think

- Preserving lessons learned across sessions and models

- Enforcing discipline around what gets remembered

Most AI systems treat memory as “more context.” That’s a mistake.

CASS is used for one thing only: Durable procedural memory.

Not transcripts.
Not chain-of-thought.
Not vibes.

CASS stores rules learned through experience. Especially painful ones.

The loop is intentionally strict:

Start of non-trivial work

```
cm context "<task>" --json
```

During work Inline annotations when rules help or harm:

```
// [cass: helpful b-123]
// [cass: harmful b-456]
```

End of work Write 1–3 concise procedural rules if warranted.

This creates a shared learning surface across agents. One agent discovers a sharp edge; every future agent benefits.

Critically, memory is scoped. Most lessons are project-specific. Global memory is the exception, not the rule.

## Beads UI: Humans Still Matter

Beads UI was designed to provide a lightweight graphical interface over Beads for humans who don’t want to live exclusively in a terminal.

## Get Todd Orr’s stories in your inbox

Join Medium for free to get updates from this writer.

Remember me for faster sign in

What Beads UI was designed for:

- Visualizing bead state

- Making work easier to browse

- Lowering the barrier for human participation

What I use Beads UI for:

- Making AI execution legible to humans

- Reviewing progress without interrupting flow

- Maintaining trust and shared understanding

## The /specs Directory: Guardrails, Not Documentation

Specs are where intent and constraints live. They are not “documentation.”

My repos follow a simple structure:

```
/specs
  /prd
  /architecture
  /features
```

- PRDs define what and why

- Architecture specs define what is forbidden

- Feature specs define behavior, bounded by architecture

Agents are not allowed to silently modify PRDs or architecture. Ever. If intent changes, that’s a human decision with visible blast radius.

This prevents the most dangerous AI behavior of all:
quiet reinterpretation of goals.

## The /policies Directory: Constraining How Work Gets Done

If /specs define what we’re building and why, the /policies directory defines how work is allowed to be executed.

This directory is a key part of what I think of as the AI Developer Experience (AIDX).

I don’t think AIDX is a widely established term yet, and that’s intentional. Much like DX or DevEx before it, I’m using it to name a problem space that teams are already struggling with but don’t yet have shared language for: the experience of developers working with AI agents as first-class collaborators.

Early on, I tried to encode execution rules directly into AGENTS.md. I had things like commit conventions, tooling constraints, or which mechanisms agents were allowed to use all sandwiched in there. That didn’t scale. The file became noisy, brittle, and hard to reuse across projects.

The /policies directory solved that problem.

What /policies is designed for:

- defining execution constraints

- documenting approved tools and commands

- encoding standards that should not be re-litigated on every task

What I use /policies for:

- enforcing conventional commit formats

- constraining how and when agents can use MCPs or other tools

- defining stack-specific rules without polluting core agent instructions

- making execution rules explicit, inspectable, and enforceable

AGENTS.md does not contain all of the rules. It contains pointers to authority.

When an agent needs to know how to do something — how to commit, how to run tests, how to interact with external systems — it is required to follow the relevant policy instead of guessing. This separation matters.

It keeps AGENTS.md tight and reusable, while still allowing deep, project-specific governance. More importantly, it removes ambiguity. Agents don’t improvise process when policy exists. They comply with it.

Together, AGENTS.md, /specs, /policies, Beads, and CASS form a complete loop. One that is explicit, inspectable, and enforceable:

- intent is defined

- constraints are enforced

- execution is tracked

- learning is retained

## AGENTS.md: The Actual Product

AGENTS.md is where this workflow stops being a collection of tools and becomes a system. It is the piece that makes everything else cohere.

The most important artifact in this entire setup is AGENTS.md. This file is not guidance. It is law.

It defines:

- mandatory kickoff declarations

- pre-flight checks

- execution gates

- escalation rules

- self-correction requirements

If an agent violates process, the work is considered invalid even if the output is technically correct.

You can download my AGENTS.md and adapt it to your own repos. I strongly recommend keeping it short and cross-project, with detailed rules pushed into referenced policy files.

## Starter Repository

The concepts in this article are grounded in a working reference repository:

👉 https://github.com/ribrewguy/nuxt-agent-governance-starter

This repository provides a concrete Nuxt-based example of the workflow described here, including:

- AGENTS.md wired in as the governing contract for AI agents

- A /specs directory with example PRDs and architecture constraints

- A /policies directory defining execution rules (e.g., commit conventions, tool usage)

- Beads set up as the execution primitive for agent-driven work

- A minimal Nuxt application to make the workflow tangible

This repository is intentionally opinionated. It is designed to show how the pieces fit together, not to serve as a universal template.

If you’re evaluating this workflow, I recommend reading the article first, then walking the repository top-down:

- AGENTS.md

- /specs

- /policies

- Beads

- Application code

This repo is intended as a learning scaffold, not a template you blindly fork — although it should work pretty well out of the box. The goal is understanding, not duplication.

## How toIntroduce This to Teams

I wouldn’t introduce this workflow piecemeal.

I’ve tried incremental rollouts in the past, and in practice they create more confusion than clarity. When teams only see parts of the system, they’re forced to invent their own glue logic between tools and processes, and that’s exactly the kind of ambiguity this workflow is designed to eliminate.

Instead, I am convinced it is best to introduce the entire workflow as a coherent system:

- AGENTS.md as the governing contract

- /specs as the source of intent and constraints on the output

- /policies as the source for constraints on the development process

- Beads for agent execution

- CASS as shared procedural memory

I’m explicit that teams are encouraged to adapt the workflow over time, but they need to understand the whole shape of the system before they can responsibly change it.

What makes this approach work is training, not tool rollout. Not passive training. Not “watch this Udemy course.” In my experience, that is a certain path to make progress stall.

I’ve had the best results with:

- hands-on workshops

- live working sessions with agents

- walking through real failures and corrections

- reviewing beads, specs, policies, and CASS entries together

This aligns closely with external research. McKinsey has found that developer productivity gains from generative AI are significantly higher when organizations invest in enablement and hands-on training, not just access to tools or models:

https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/unleashing-developer-productivity-with-generative-ai

The takeaway matches my experience:

> Tools don’t change behavior. Systems plus training do.

Tools don’t change behavior. Systems plus training do.

By introducing the workflow end-to-end, and pairing it with real, applied training, teams build a shared mental model quickly. From there, adaptation becomes intentional instead of accidental.

## How to Emulate This Without Copying It Blindly

You don’t need my exact stack.

What you do need is:

Minimum viable setup

- a clear source-of-truth ladder

- explicit execution artifacts

- a place where design lives

- a rule that agents must stop when intent is unclear

If you want to go further

- shared procedural memory

- scoped learning

- human-visible execution state

- explicit escalation paths

This system will feel slower at first, especially if you’re used to agents improvising freely. That’s normal. You’re paying the alignment tax up front instead of paying the rework tax later.

## This Is a Snapshot, Not a Destination

This is my current workflow.

The AI landscape is moving fast. Models, agents, and protocols are evolving monthly. I expect parts of this setup to change, and some to become obsolete. By the time this article is published, it may already look different.

What I don’t expect to change are the principles:

- authority before autonomy

- intent before implementation

- memory as learning, not logging

- escalation over improvisation

I’m actively working on a follow-up article about OpenSpec, which is an attempt to formalize intent in a way that both humans and machines can execute against. That work is still in progress, but it builds directly on the same foundation.

If you’re serious about building real systems with AI, my advice is simple:

> Don’t ask how powerful your agent is.
Ask what happens when it’s wrong.

Don’t ask how powerful your agent is.
Ask what happens when it’s wrong.

That’s where the real work begins. Where AI stops being impressive demos and starts becoming dependable engineering leverage.
