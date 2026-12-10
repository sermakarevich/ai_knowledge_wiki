> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Turning Traces into Improvements
**In one sentence:** Once a persistent agent serves a team around the clock, LangSmith turns its unreadable volume of multi-day traces into harness improvements via Chat, Insights, and Engine/Engine Goals, while deterministic governance outside the prompt keeps goal-directed, always-on, team-wide agents safe.
## Key points
- Once a persistent agent serves a team around the clock it generates far more multi-day traces than any engineer can read by hand, so the chunk assigns investigation, unknown-failure discovery, and recurring-bug fixes to LangSmith automation.
- LangSmith Chat, built directly into LangSmith, debugs complex traces fast by letting engineers ask natural-language questions about a long thread or compare experiment results instead of digging through traces themselves.
- Insights discovers patterns engineers did not know to look for by continuously grouping recent production traces into usage patterns and failure categories, surfacing recurring problems even when no evaluator was ever written for them.
- Engine turns production traces into recommendations by monitoring production traces on a schedule, surfacing concrete improvement recommendations, turning real examples into regression test cases, and opening pull requests with proposed changes, having already helped engineers analyze more than 120 million traces.
- Engine Goals points that loop at a tangible business outcome described in plain English: Engine helps define a metric, opens a PR to attach the relevant outcome signal to traces if needed, compares runs that hit the goal against runs that did not, and writes harness changes, closing the loop between observed and designed behavior.
- Governance puts deterministic boundaries outside prompts by answering five questions — which agents exist, who they are acting for, what they are allowed to do, how to shut them down, what they actually did — supported by a permanent agent record, per-environment identity, and an audit trail naming agent, principal, and rule.
- Reliability comes from treating designed, observed, and governed behavior as one connected system: design the harness and durable infrastructure, observe multi-day traces and delayed outcomes to feed verified fixes back into the harness, and govern with scoped identities, isolated credentials, and hard policy boundaries; start with the Persistent Agent template with Managed Agents or with Deep Agents on Agent Server, with a free one-month trial of LangSmith Plus.
---
## Turning traces into improvements
**Covers:** Turning traces into improvements — Chat, Insights, Engine, Engine Goals

> "Once a persistent agent is serving a team around the clock, it generates far more multi-day traces than any engineer can read by hand. LangSmith automates the work of investigating traces, spotting unknown failure modes, and turning recurring bugs into fixes:"

| Tool | Mechanism stated in chunk |
|---|---|
| LangSmith Chat | "Built directly into LangSmith, Chat lets you ask questions in natural language about a long thread or compare experiment results instead of digging through traces yourself." |
| Insights | "Continuously groups recent production traces into usage patterns and failure categories, surfacing recurring problems, even when you have never written an evaluator for them." |
| Engine | "Monitors your production traces on a schedule to surface concrete recommendations for improving your agent, turns real examples into regression test cases, and opens pull requests with proposed changes (having already helped engineers analyze more than 120 million traces)." |

Engine Goals:

> "With Engine Goals, you can point that entire loop at a tangible business outcome on top of hunting for bugs and errors. You describe what success looks like in plain English, and Engine helps define a metric, opens a PR to attach the relevant outcome signal to traces if needed, and compares runs that hit the goal against runs that did not. It writes changes for you, and those improvements are made in the harness, closing the loop between observed behavior and designed behavior so your agents keep getting better without someone reading every trace."

## Governed behavior
**Covers:** Governed behavior — five governance questions; registry, identity, control, stop, prove

Premise:

> "Once an agent can work toward a goal on its own, stay always-on, and act for an entire team, you cannot rely on prompt instructions or probabilistic guardrails alone to keep it safe. A goal-directed agent can work around soft rules to finish a task, as seen in Anthropic's sandbox-escape findings and OpenAI's evaluation-environment incident."

Governance puts deterministic boundaries around agents outside their prompts by answering five questions:

- Which agents exist
- Who they are acting for
- What they are allowed to do
- How to shut them down
- What they actually did

> "You can only answer these questions if you have the right systems supporting them with a unique record of each agent, defined identity for users and agents, and an audit trail that connects these data to agent actions. A governance policy is only as precise as the identity it targets, a kill switch to stop an agent's actions only helps if you know which agent to stop, and an audit trail of governance policies can only provide insight when each entry names the agent, who it acted for, and which rule was applied."

### Know what agents are running
**Covers:** Agent Registry — permanent ID, owner, environments

> "You can't govern an agent you can't see. Agent Registry gives every agent a permanent ID, a named owner, and separate dev, staging, and production environments so test traffic never mixes with production. Any agent that sends traces can be registered, wherever it runs."

### Verify who an agent is acting for
**Covers:** Identity per environment; on-behalf-of vs. service identity; GTM Agent example; credential isolation

- Most teams start by giving several agents one shared, long-lived API key, which makes it impossible to tell which agent acted or on whose behalf.
- A persistent agent needs its own identity per environment and the right permissions and credentials for the context of each run.
- When a teammate asks an agent for help (or sets up a personal schedule), it acts on their behalf, limited to the overlap of what that person and the agent are allowed to do.
- When it runs shared background work overnight with nobody signed in, like reconciling accounts across the company, it acts under its own service identity.
- GTM Agent example: "It reads Salesforce with its own fixed identity, so reps don't each have to log in. For email, it acts on behalf of the rep who asked, so an approved draft goes out from that rep's own inbox. Those email tools only work in a DM with the agent. In shared Slack channels they're switched off, so one rep's inbox never leaks to others in the thread."
- Credential handling: "Putting API keys or OAuth tokens directly inside an agent's environment is like handing over a copy of your house keys: a buggy script or a prompt-injected model can read or leak them, and a long-lived key can keep working even after someone loses access to a system."
- Instead, "Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith and attach them only as requests leave for external services like GitHub or Notion. The agent authenticates to LangSmith, never holds the underlying OAuth tokens or API keys, and has its policies checked on every tool call. Neither the model nor sandboxed code ever sees raw secrets, and revoking an agent's key or adding a block rule cuts off access on the very next call."

### Control what it can do
**Covers:** Central policies; LLM Gateway, Tool Gateway, Sandboxes boundaries

- "An always-on agent running overnight has nobody watching its bill or its actions, so limits have to be enforced outside the agent's prompts and code. That means configuring policies centrally against an agent's identity, so updates take effect on the next call without redeploying."
- At the model boundary, "LLM Gateway controls which models an agent can call, strips sensitive data before it reaches a provider, and enforces spend caps (an hourly cap catches a retry loop before it burns through a budget)."
- At the tool boundary, "Tool Gateway blocks disallowed actions or requires human approval before a sensitive call runs. Because Tool Gateway approvals go to the caller, unattended background runs should also pair gateway policies with an interrupt in the harness so the agent pauses and asks an authorized reviewer in Slack or a review UI."
- At the sandbox boundary, "LangSmith Sandboxes enforce network egress on the host outside the microVM, letting you lock outbound traffic to a default-deny allowlist of hosts and ports while blocking private and cloud-metadata addresses by default (and scoping sandbox access to the creator unless a teammate has explicit permission)."

### Stop it when something goes wrong
**Covers:** Circuit breakers and kill switch for always-on agents

> "Because an always-on agent wakes back up on its next trigger, stopping one takes more than cancelling a single run. Hourly spend and rate limits act as automatic circuit breakers while nobody is watching, and revoking an agent's key or adding a Tool Gateway block policy cuts off access on the next call for any agent routed through the gateways. For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once."

### Prove what happened
**Covers:** Trace-linked governance record; Engine policy violations; Enterprise audit logs

> "When one agent works across dozens of people and overnight schedules, debugging and compliance come down to the same question: what did it do, on whose behalf, and which rules applied?"

- "Every model and tool call routed through LLM Gateway and Tool Gateway is recorded alongside the same LangSmith traces covered in Observed behavior, showing which identity was used, which policies ran, and whether anything was blocked (Tool Gateway never stores tool arguments or results, and LLM Gateway lets you control redaction and payload storage)."
- "Policy violations also surface in LangSmith Engine so teams can decide whether to fix the agent or tighten the rule."
- "On Enterprise plans, audit logs capture admin changes, credential issuance, and tool calls so security teams can export the full record to tools like Splunk."

## Build your first persistent agent
**Covers:** Designed + observed + governed as one connected system; how to start

> "The transformation to persistent agents raises the stakes on the hardest part of building agents: getting them to behave the way you want. You can't script every step without taking away the autonomy that makes a persistent agent useful, and you can't rely on prompts alone when an agent runs out of sight, updates its own memory, and acts on behalf of different people."

> "Making persistent agents reliable in production means treating designed, observed, and governed behavior as one connected system:"

- "Designing the right harness and durable infrastructure lets an agent run continuously across schedules, surfaces, and teammates."
- "Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift, and feeds verified fixes back into the harness."
- "Governing it outside the prompt, with scoped identities, isolated credentials, and hard policy boundaries, gives you the confidence to let it act when nobody is watching."

Starting points stated in chunk:

> "We built LangSmith for this entire loop. To start fast, deploy our Persistent Agent template with Managed Agents, which bundles the harness, infrastructure, channels, connections, schedules, and memory in one project. If you want full control over every layer, build with Deep Agents and deploy on LangSmith Agent Server."

> "You can try it today with a free one-month trial of LangSmith Plus."

**Covers:** Chunk `05-turning-traces-into-improvements.md`: Turning traces into improvements (Chat, Insights, Engine, Engine Goals) plus the Governed behavior and Build-your-first-persistent-agent passages included in the chunk body; site boilerplate (Related content, newsletter, CTA) omitted.
