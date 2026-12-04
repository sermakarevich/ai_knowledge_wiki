> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents - SiliconANGLE — In Plain Language

## What is this about?

Snowflake has introduced a new product called Cortex AI Gateway.

Think of it as a central checkpoint for AI agents at work.

AI agents are software helpers that can act on their own — look up data, use tools, connect to apps, and complete tasks.

Until now, many helpers worked in separate places with separate rules, with no single view of what they were doing.

Cortex AI Gateway is meant to fix that by sitting in the middle and handling three jobs:

1. Connect agents to the data, models, and tools they need.
2. Govern what each agent is allowed to touch.
3. Monitor what each agent actually did, and what it cost.

In Snowflake's words, it is the connective tissue for the "agentic enterprise" —
a workplace where many agents act across company systems, not just answer questions.

## Why does it matter?

Companies are moving from experimenting with AI to letting AI agents take real actions.

That creates three practical problems.

First, visibility. If agents work across many systems, IT and security lose track of who did what, with which tool, and on whose behalf.

Second, permission. An agent often runs with a person's login, which may give far more access than the task needs.

If something goes wrong, it is hard to tell which agent reached which data and under whose authority.

Third, cost. Agents use computing resources every time they run, often measured in tokens.

At scale, with many agents running many steps, bills can grow fast without anyone noticing.

Traditional security tools were not built for this — they protect data in one place, not an agent hopping between many places.

Snowflake's argument is simple: agent work will only grow, so security and cost control have to sit at the center.

## How does it work?

The gateway works like a supervised doorway every agent must pass to reach models, data, apps, and tools.

**1. It covers both home-grown and outside agents.**

It governs agents built inside Snowflake, including Snowflake's own CoWork and CoCo agents.

It also governs third-party agents built elsewhere, with Claude Code and Cursor named as examples.

That matters because companies rarely use only one AI platform.

**2. It centralizes permissions.**

For each agent it sets access policies, authentication, and permissions:
which models it can use, which data it can read, which apps it can open, and which tools it may press.

It supports more than 100 MCP servers, standard connectors that let agents reach outside systems.

The connector technology comes from Natoma Labs, a company Snowflake agreed to acquire in May.

**3. It keeps a full activity record.**

It logs which agent did what, which tools and systems it touched, and the order of steps it followed.

So instead of scattered clues, there is one end-to-end story.

**4. It tracks use and spending.**

It measures token consumption across models, teams, and workloads, and ties costs back to the agent that caused them.

Finance and IT teams can then set spending limits to stop runaway bills when agents run at large scale.

**5. It plugs into identity and security partners.**

The first integrations include Aembit, Linx Security, SailPoint, Saviynt, and 1Password maker AgileBits.

Their shared goal is to replace broad, always-on access with narrow, short-lived, task-specific access.

For example, an agent gets just enough access for one task, only for a short time, with a clear record of the person behind it.

Related updates add AI risk checks, verified identity for agents, shielding of sensitive data, and controls that hold a session to a single task.

## Where can this be used?

Any place where agents touch real company data and tools:

- Customer operations: an agent pulls data from several tools without loosening controls customers expect.
  Media intelligence firm Meltwater is cited as an early adopter.

- Software and data teams: teams using helpers from Claude Code or Cursor keep central rules on what those helpers may reach.

- Finance and IT management: leaders see token use by team and workload, assign costs to specific agents, and enforce budgets.

- Security teams: instead of guessing which agent used broad user credentials, they get visibility into intent, permissions, and actions.

- Regulated or sensitive work: shielding sensitive data and scoping each session to one task helps limit accidental overreach.

## Conclusions & takeaways

The core idea is easy to remember: more agents, one checkpoint.

Snowflake is betting companies will use agents from many platforms, so they will need a trusted control plane in the middle.

The gateway is due in public preview soon, with third-party access integrations to follow in private preview.

If it works as described, companies get three wins at once: clearer security, clearer accountability, and clearer costs.

The open question is adoption: value depends on routing all agent traffic through the gateway and keeping the rules up to date.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| AI agent | A software helper that can take steps on its own to complete a task |
| Cortex AI Gateway | Snowflake's new central checkpoint to connect, control, and watch agents |
| Agentic enterprise | A company where many AI agents act across data and apps, not just chat |
| MCP server | A standard connector that lets an agent safely reach an outside tool or system |
| Natoma Labs | A startup Snowflake agreed to buy whose tech powers secure agent connections |
| Access policy | A rule that says what an agent is allowed and not allowed to do |
| Authentication | Checking that an agent or person really is who they claim to be |
| Token consumption | How much AI computing an agent used; the basis for billing |
| Cost attribution | Tying spending back to the specific agent and team that caused it |
| Verified agent identity | Giving each agent its own trusted ID so actions can be traced |
