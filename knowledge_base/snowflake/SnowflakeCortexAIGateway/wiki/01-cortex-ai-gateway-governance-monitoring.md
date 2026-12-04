> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents
**In one sentence:** Snowflake introduced Cortex AI Gateway as a centralized control layer to connect, govern, and monitor enterprise AI agents across models, tools, MCP servers, and internal systems, with activity logging, cost controls, and third-party identity integrations.
## Key points
- Cortex AI Gateway is positioned as connective tissue for the "agentic enterprise," governing agents acting across corporate data and applications rather than only retrieving information.
- The gateway governs agents built inside Snowflake, including CoWork and CoCo agents, alongside third-party agents built on outside platforms such as Claude Code and Cursor.
- It supports more than 100 MCP servers and centralizes access policies, authentication, and permissions for which models, data, applications, and tools each agent can touch.
- It builds on Snowflake's acquisition of Natoma Labs Inc., agreed in May, whose technology provides an enterprise-grade MCP platform for brokering secure agent-to-system connections.
- It keeps an end-to-end record of agent activity: which agent did what, which tools and systems it reached, and the order of steps followed.
- It tracks token consumption across models, teams, and workloads, attributes costs to driving agents, and lets finance and IT enforce spending limits against runaway bills at scale.
- It launched with secure third-party agent access integrations with Aembit Inc., Linx Security Inc., SailPoint Inc., Saviynt Inc., and AgileBits Inc. (1Password), targeting agents operating under a user's broad credentials.
- Cortex AI Gateway is due in public preview soon, while the third-party agent access integrations will follow in private preview; related zero-trust updates include generally available AI risk posture, verified agent identity, and sensitive-data shielding, with single-task session scoping still in private preview.
---
## Gateway as control layer for the agentic enterprise
**Covers:** Snowflake Cortex AI Gateway debut for governing and monitoring enterprise AI agents.

Snowflake Inc. introduced Cortex AI Gateway as a centralized control layer that lets enterprises connect, govern and monitor AI agents as they reach into models, tools, Model Context Protocol servers and internal systems.

The company cast it as connective tissue for the "agentic enterprise," the point where autonomous agents act across corporate data and applications. Snowflake argues traditional security architectures were not built for that cross-system activity, leaving organizations without consistent visibility into agent actions or costs.

| Item | Detail from chunk |
|---|---|
| Announced by | Snowflake Inc. |
| Reported | Updated 09:00 EDT / July 28 2026, by Duncan Riley |
| Product | Cortex AI Gateway |
| Function | Connect, govern and monitor AI agents reaching into models, tools, MCP servers and internal systems |

> "Enterprise AI is moving from data interoperability to agent interoperability, and security has to be at the center of that shift," said Mayank Upadhyay, chief security and trust officer at Snowflake. "Agent interoperability only works when enterprises can trust how agents from different platforms access data, invoke tools and take action on behalf of users. The future of the agentic enterprise will not be built in closed agent ecosystems, and Snowflake is the trusted control plane that enables secure enterprise work."

## Governed agents, MCP support, and Natoma foundation
**Covers:** Snowflake Cortex AI Gateway debut for governing and monitoring enterprise AI agents.

The gateway is designed to govern agents built inside Snowflake, including its own CoWork and CoCo agents, alongside third-party agents developed on outside platforms such as Claude Code and Cursor.

| Capability | Detail from chunk |
|---|---|
| Internal agents covered | CoWork and CoCo agents |
| External platforms named | Claude Code and Cursor |
| MCP support | More than 100 MCP servers |
| Centralized controls | Access policies, authentication and permissions deciding which models, data, applications and tools each agent can touch |
| Foundation | Builds directly on Snowflake's acquisition of Natoma Labs Inc., the MCP governance startup it agreed to buy in May; Natoma's technology gives the gateway an enterprise-grade MCP platform for brokering secure connections between agents and systems they act on |

## Activity logging, token tracking, and spending limits
**Covers:** Snowflake Cortex AI Gateway debut for governing and monitoring enterprise AI agents.

Access control is only part of the product. The gateway keeps an end-to-end record of agent activity and tracks consumption and cost.

| Mechanism | Detail from chunk |
|---|---|
| Activity log | Single log of which agent did what, which tools and systems it reached, and order of steps followed |
| Token tracking | Tracks token consumption across models, teams and workloads |
| Cost attribution | Attributes costs to the agents driving them |
| Cost control | Lets finance and IT teams enforce spending limits, described as a hedge against runaway bills from agents running at scale |

## Third-party access integrations and partner roles
**Covers:** Snowflake Cortex AI Gateway debut for governing and monitoring enterprise AI agents.

Snowflake paired the gateway with a first wave of secure third-party agent access integrations with identity and security vendors Aembit Inc., Linx Security Inc., SailPoint Inc., Saviynt Inc. and AgileBits Inc., maker of 1Password. The integrations target the blind spot where an agent operates under a user's broad credentials, making it hard to tell which agent reached which data and under whose authority.

| Partner | Role stated in chunk |
|---|---|
| 1Password (AgileBits Inc.) | Per CTO Nancy Wang: gives third-party agents short-lived, task-scoped access tied to a clear record of the person behind each agent, letting companies move agents into production without leaving standing access to sensitive data |
| Aembit Inc. | Per co-founder and CEO David Goldschlag: policy-based access does away with long-lived credentials |
| Saviynt Inc. | Works at runtime, weighing an agent's intent and permissions before letting it act |
| SailPoint Inc. | Frames its role around giving security teams visibility and accountability over third-party agent access |
| Linx Security Inc. | Named as integration vendor; no separate role detailed in chunk |

## Early adopter and availability
**Covers:** Snowflake Cortex AI Gateway debut for governing and monitoring enterprise AI agents.

| Item | Detail from chunk |
|---|---|
| Early adopter | Media intelligence firm Meltwater N.V.; CTO Aditya Jami said the gateway should let its agents connect to the right data and tools without loosening controls its customers count on |
| Gateway availability | Due in public preview soon |
| Third-party integrations availability | To follow in private preview |
| Paired security updates, generally available now | Tools for gauging AI risk posture, giving agents a verified identity, and shielding sensitive data |
| In private preview | Controls that hold an agent session to the scope of a single task |
