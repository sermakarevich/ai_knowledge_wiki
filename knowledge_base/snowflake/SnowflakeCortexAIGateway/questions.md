---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents - SiliconANGLE

### Q1. What is Cortex AI Gateway and what enterprise problem is it positioned to solve?
> [!tip]- Answer
> It is a centralized control layer to connect, govern, and monitor enterprise AI agents reaching into models, tools, MCP servers, and internal systems. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> It is framed as connective tissue for the "agentic enterprise," where agents act across corporate data and applications. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> Snowflake argues traditional security architectures were not built for that cross-system agent activity, leaving gaps in visibility into actions and costs. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q2. Which internal and third-party agents does the gateway govern, and what centralized controls does it apply?
> [!tip]- Answer
> It governs Snowflake-built CoWork and CoCo agents alongside third-party agents from outside platforms such as Claude Code and Cursor. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> It supports more than 100 MCP servers and centralizes access policies, authentication, and permissions. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> Those controls decide which models, data, applications, and tools each agent can touch. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q3. What is the Natoma Labs foundation behind Cortex AI Gateway?
> [!tip]- Answer
> The gateway builds directly on Snowflake's acquisition of Natoma Labs Inc., agreed in May. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> Natoma is described as an MCP governance startup whose technology provides an enterprise-grade MCP platform. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> That platform brokers secure connections between agents and the systems they act on. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q4. What does the gateway's end-to-end activity record capture?
> [!tip]- Answer
> It keeps a single end-to-end record of agent activity across tools and systems. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> The log records which agent did what, which tools and systems it reached, and the order of steps followed. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q5. How does the gateway track tokens and control agent spending?
> [!tip]- Answer
> It tracks token consumption across models, teams, and workloads and attributes costs to the agents driving them. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> It lets finance and IT teams enforce spending limits on agent workloads. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> This is described as a hedge against runaway bills from agents running at scale. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q6. Which third-party access integrations launched with the gateway and what blind spot do they target?
> [!tip]- Answer
> The first wave names Aembit, Linx Security, SailPoint, Saviynt, and AgileBits (1Password). See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> Stated roles include 1Password for short-lived task-scoped access, Aembit for policy-based access without long-lived credentials, Saviynt for runtime intent checks, and SailPoint for visibility and accountability. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> They target agents operating under a user's broad credentials, where it is hard to tell which agent reached which data and under whose authority. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].

### Q7. Would you recommend an enterprise pilot Cortex AI Gateway now, given its availability and early signals?
> [!tip]- Answer
> A limited pilot is reasonable because the gateway is only due in public preview soon and third-party integrations follow in private preview, so production dependence would be premature. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> Early validation comes from Meltwater, whose CTO said it should connect agents to the right data and tools without loosening customer-trusted controls, while GA risk-posture, verified identity, and data-shielding updates reduce adjacent risk. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
> I would scope the pilot to a single-task session, logging plus spending limits, before expanding to broad third-party agent access. See [[wiki/01-cortex-ai-gateway-governance-monitoring|Snowflake debuts Cortex AI Gateway to govern and monitor enterprise AI agents]].
