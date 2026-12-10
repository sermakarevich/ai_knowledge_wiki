> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# caipe-io/ai-platform-engineering — In Plain Language

## What is this about?

CAIPE (pronounced "cape") is an open-source platform for building and running
AI assistants — called agents — inside a company, with a focus on platform
engineering work.

Think of it as a self-hosted control center for AI helpers. Instead of each
team wiring its own chatbot to its own tools, CAIPE gives everyone one shared
place to create agents, connect them to company tools and documents, chat with
them, schedule them, and keep track of what they did.

The project has four big pieces:

- **Agent runtime.** You define an agent in a web UI (which model it uses,
  which tools it may call, who may see it), and the platform runs it.
- **Tool and knowledge connections.** Agents reach outside systems through
  standard tool plugs, and can look up answers in company documents.
- **Web UI and chat.** People talk to agents in the browser or in Slack and
  Webex, much like chatting with a coworker.
- **Deployment and governance.** Everything ships as installable packages with
  login, permissions, audit logs, and tests, so IT can actually run it safely.

It is a community project: weekly open meetings, shared chat, a roadmap, and
about fourteen major folders covering the UI, the Python backend, install
packages, docs, tests, and automation.

## Why does it matter?

Giving every team its own disconnected AI helper creates three problems:
nobody knows which helper can touch what, answers cannot be traced back to
sources, and security reviews have to start from zero each time.

CAIPE matters because it treats AI helpers like real production software:

- **One front door.** Every chat goes through the same web layer, which checks
  who you are before the agent is allowed to act.
- **Permissions on tools.** An agent can only call the tools it was granted,
  and sensitive tools check each call against a permissions service.
- **Receipts.** A dedicated audit service records what happened and lets
  operators search the history later.
- **Reuse instead of rebuild.** Skills (how-to instructions), tool connections,
  and document sources are defined once and shared across agents.
- **Enterprise fit.** It plugs into company login, team membership, document
  stores, and chat apps rather than living as an isolated demo.

In short: it turns "a clever chatbot someone built" into "an AI service the
company can trust, share, and operate."

## How does it work?

Here is the everyday flow, in plain terms:

1. **Set up.** An administrator installs the platform (local containers,
   test cluster, or cloud install), connects a language model, and loads a
   starter file that seeds default models, agents, and tool connections.
2. **Build an agent.** In the web UI you pick a model, write instructions,
   attach tools (for example: "look up docs", "open a ticket", "check a
   dashboard"), and set who may use it: just you, your team, or everyone.
3. **Chat.** You open a conversation in the browser, or message the agent in
   Slack. Your message travels: browser → web layer → agent runtime → tool
   gateway → outside system. Answers stream back live.
4. **Look things up.** For knowledge questions, the agent searches company
   documents stored in search and graph databases, so answers come with
   retrievable sources instead of pure guesswork.
5. **Schedule work.** Routine jobs (for example, "every morning, summarize
   overnight alerts") are stored as scheduled tasks and fire automatically,
   running under the task owner's identity.
6. **Stay safe.** A login service verifies users, a policy service approves or
   denies each tool call, and the audit service logs events for later review.
7. **Change carefully.** New features start as written specs, go through
   checklists and automated tests (chat quality, permissions, install checks),
   and ship through automated build-and-release pipelines.

Behind the curtain this means a Python backend (agents, scheduler, search,
chat bots), a web layer that guards all browser traffic, install packages
that wire everything together, and scripts that keep teams, roles, and tool
permissions in sync.

## Where can this be used?

- **Platform and operations teams.** An agent that reads runbooks, checks
  dashboards, opens tickets, and summarizes incidents.
- **Developer self-service.** "Set me up with a test environment" or "what
  changed in the deployment?" answered from real tools and docs.
- **Company knowledge helpdesks.** HR, finance, or security questions answered
  from indexed internal documents with sources.
- **Scheduled assistants.** Morning status summaries, stale-ticket nudges, or
  weekly report drafts that run on a timer.
- **Chat-embedded helpers.** Agents that live inside Slack or Webex channels
  the team already uses.
- **Regulated environments.** Teams that need login, per-tool permissions, and
  searchable audit trails before AI is allowed near production.
- **Inner-source platform teams.** Groups that want one shared, self-hosted AI
  platform instead of many one-off bots.

## Conclusions & takeaways

- CAIPE is a **platform for AI agents**, not a single chatbot: build, run,
  share, schedule, and govern many agents in one place.
- Its core idea is **safe self-service**: teams get powerful helpers, while
  login, permissions, and audit logs stay centrally enforced.
- The design is **modular but opinionated**: agent runtime, web layer, tool
  gateway, knowledge search, scheduler, and audit each do one job.
- It is **operations-first**: installable packages, seeded configuration,
  scheduled tasks, conformance and permission tests, and automated releases.
- If you remember one sentence: **CAIPE lets a company run helpful,
  tool-using AI agents the way it runs any other trusted internal service.**

## Jargon decoder

| Term | What it means in plain language |
| ---- | ------------------------------- |
| Agent | An AI helper with instructions, a chosen model, and permission to use certain tools. |
| MCP / tool plug | A standard way to connect an agent to an outside system, like tickets, docs, or dashboards. |
| BFF (web layer) | The website's server side: it checks your login and forwards your chat safely to the agent. |
| RAG / knowledge base | The agent looking up your question in company documents before answering. |
| Scheduler / cron task | A job that runs an agent automatically on a timetable or trigger. |
| Keycloak (login service) | The part that verifies who you are and what teams you belong to. |
| OpenFGA / policy check | The bouncer that approves or denies each tool call based on permissions. |
| Audit service | The logbook that records agent activity so it can be searched later. |
| Skill | A reusable how-to instruction pack that makes an agent good at one kind of task. |
| Helm chart | A ready-made install recipe that sets the platform up on a server cluster. |
