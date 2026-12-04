> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f — In Plain Language

## What is this about?

This is a practical method for building real software with AI coding agents without chaos.

The core claim is simple: failures come from broken process, not weak models.

Agents do not usually fail because they cannot code. They fail because nobody constrained them.

They rewrite requirements mid-task, take shortcuts around architecture, forget lessons between sessions, and lose the reasons behind decisions.

The fix proposed here is to put every agent inside a strict chain of authority.

That chain has five layers, in order:

1. Business intent — what we are building and why.
2. Architecture constraints — what is allowed and forbidden.
3. Feature behavior — how the system should act.
4. Execution design — how the work is broken down and accepted.
5. Procedural memory — what we learned so we do not repeat mistakes.

If any layer is unclear or conflicts with another, the agent must stop and ask a human.

It must never improvise to save time.

## Why does it matter?

Because "the code usually worked. That was the problem."

An agent can produce working code that is still wrong: wrong intent, wrong architecture, wrong behavior, unreviewable, unrepeatable.

Without guardrails, each agent invents its own rules.

Suggestions do not work — the article stresses that only mandatory rules shape agent behavior.

The order matters too: what the agent reads first influences how it reasons.

So intent and constraints must come before execution instructions.

This matters for teams because one agent's shortcut becomes everyone's debt.

Learning stays trapped with one agent, context disappears between sessions, and humans cannot see why a decision was made.

The answer offered is to pay a small "alignment tax" up front — clear intent, checks, design — instead of a large "rework tax" later.

## How does it work?

It works by turning a pile of tools into one system governed by a short law-like file called AGENTS.md.

Think of AGENTS.md as the constitution. It does not contain every rule; it points to where the rules live and says what happens if they are broken.

Breaking process invalidates the work, even if the code runs.

The pieces it connects are:

**1. Beads — the execution contract.**

Beads track work from the terminal. Each unit of work, called a bead, links to its goals, constraints, design, and acceptance checks.

A bead is not a ticket. It is a contract: no design, no done.

For important work, the design must be saved on the bead before coding starts.

Typical flow is to find ready work, open it, mark it in progress, add the design, then implement.

**2. /specs — the guardrails for what and why.**

This folder holds three kinds of intent:

- PRDs: what to build and why.
- Architecture: what is forbidden.
- Features: how the system should behave, within architecture.

Agents may not quietly edit PRDs or architecture. Intent changes are human decisions with visible effects.

**3. /policies — the guardrails for how.**

This folder holds execution rules: how to commit, which tools are allowed, stack-specific standards.

This keeps AGENTS.md short and reusable across projects.

**4. CASS — memory that survives sessions.**

CASS stores only durable how-to lessons, not chat logs or raw thoughts.

At the start of hard work the agent loads relevant lessons. During work it marks what helped or harmed. At the end it saves 1–3 short rules.

One agent learns a painful lesson once; every future agent benefits.

Most memory stays project-specific. Shared global memory is rare.

**5. Human visibility.**

A lightweight Beads UI lets humans browse progress without living in the terminal.

That keeps execution legible, reviewable, and trustworthy.

Adoption advice: introduce the whole system at once with hands-on practice — live agent sessions, real failures, joint reviews — not piecemeal tools or passive videos.

## Where can this be used?

Use it wherever AI agents do non-trivial coding work that must stay correct over time.

Good fits include:

- Teams letting agents write production code across many sessions and models.
- Projects where architecture must not be silently "simplified" for speed.
- Codebases where requirements, constraints, and design must stay linked and reviewable.
- Organizations already using Jira, Linear, Asana, or similar for planning with humans.

Note the split: keep Jira-style tools for human planning, stakeholder talk, Scrum, and leadership visibility. Use Beads for agent execution.

One planning task does not equal one bead, on purpose.

You do not need the author's exact stack to start. The minimum version is a clear source-of-truth ladder, explicit work records, a place where design lives, and a stop-when-unclear rule.

Later you can add shared memory, scoped learning, visible execution state, and explicit escalation paths.

A starter example using Nuxt is provided to show how the pieces fit, meant as a learning scaffold rather than a blind template.

## Conclusions & takeaways

- Constrain agents; do not just empower them.
- Authority comes before autonomy, intent before implementation.
- Treat memory as learning, not logging.
- Escalate when unclear instead of improvising.
- Keep AGENTS.md short and strict; push details into /specs and /policies.
- Require design on the work item before code counts as done.
- Keep human planning tools and agent execution tools separate but linked.
- Roll out the whole system together, with hands-on training.
- Expect tools and models to change; the four principles above should endure.
- The key question is not "how powerful is the agent?" but "what happens when it is wrong?"

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| AGENTS.md | Short mandatory instruction file that governs every agent; the law, not advice |
| Beads | Terminal-based work records that act as contracts linking goals, constraints, design, and acceptance |
| Bead design | Written plan stored on the work item before coding; without it the work is incomplete |
| CASS | Shared memory system that saves durable how-to rules across agents and sessions |
| /specs | Folder holding product goals, architecture limits, and feature behavior |
| PRD | Short doc saying what to build and why |
| /policies | Folder holding how-to rules such as commit style and allowed tools |
| AIDX | Shorthand for AI Developer Experience: making agents reliable collaborators |
| Alignment tax | Small extra effort up front to stay aligned, avoiding big rework later |
| Escalation | Rule that the agent must stop and ask a human when intent is missing or conflicting |
