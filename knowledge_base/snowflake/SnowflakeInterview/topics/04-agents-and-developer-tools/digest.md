> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Agents and developer tools (Cortex Code)

**In one sentence:** The sources jointly establish Cortex Code as a Snowflake-native, data-context-aware AI coding agent that turns natural language into governed, production-ready pipelines and apps, announced formally in February 2026 and demonstrated live as the builder workflow in the Summit 2026 Builder Keynote.

## Key points
- Cortex Code is positioned not as a generic code generator but as a Snowflake-native agent that understands Snowflake data, compute, governance, and operational semantics and supports the full lifecycle from design to optimization and operations. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]]
- Teams access it where they work via Cortex Code CLI, generally available in the terminal or editors like VS Code or Cursor, and via Cortex Code in Snowsight, generally available soon. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]]
- The Builder Keynote demonstrates the same agent-team pattern live: a one-shot prompt triggers parallel explorers and a planning agent to build the Data Donuts churn app across 30+ tables linked via Iceberg and catalog-link databases, enriched with Cortex AI, AutoML, Streams/Tasks scoring, and Slack alerts. [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]]
- Trust is treated as non-negotiable in both sources: Cortex Code is secure by design and strictly governed, while the keynote shows Snowflake RBAC, lineage, and audit extended to Coco Desktop with no shadow copies, plus separated tester and reviewer agents and a 12-check harness that catch stream, cost, modeling, and API errors. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]] [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]]
- Vibe-coding with v0 by Vercel lets developers to analysts create AI-powered data apps in natural language and deploy them securely inside Snowflake through Snowpark Container Services / Snowflake App Runtime one-click deploy. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]] [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]]
- The release adds surrounding platform pieces: Brave Search API in public preview bringing real-time web knowledge into Snowflake Intelligence, Cortex Code, and Cortex Agents, and Shared Workspaces, Snowflake Notebooks, and OIDC-based authentication now generally available for collaborative secure development. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]]
- Early validation is cited on both sides: nine named Cortex Code users including Braze, dentsu, LendingTree, TextNow, United Rentals, and WHOOP accelerating idea to production, alongside keynote-scale evidence from ICE at 350+ accounts and petabyte scale, Medtronic modernizing tens of thousands of reports, and Vercel dogfooding 100+ internal apps and agents. [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]] [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]]

---
## What the sources agree on
Both sources agree the differentiator is enterprise data context plus governance: AI assistance must operate inside the Snowflake perimeter with inherited identity, access, and audit rather than generating isolated code. Both agree the workflow spans natural-language request to governed production deploy, and both name Vercel v0 plus Snowflake runtime as the app-delivery path.

## Where they differ
The press release is definitional and commercial: what Cortex Code is, how to access it, availability status, and who already uses it. The keynote is demonstrative and methodological: how agent teams actually build, verify, and deploy under governance, including failure cases caught by independent agents and enterprise operating scale. Neither contradicts the other; they cover announcement versus live proof.

## Evidence quality
Press-release evidence is vendor-claimed and forward-looking: nine customer quotes attest to faster governed delivery, but availability is split between now-GA and soon-GA / public preview, and benefit claims carry an explicit SEC forward-looking disclaimer. Keynote evidence is demo plus customer-story based: the Data Donuts build and ICE / Medtronic / Vercel figures illustrate feasibility at scale, but as a staged transcript with no independent benchmarks or failure-rate data.

## Sources in this sub-topic
| source | kind | what it contributes |
| [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary\|Builder Keynote]] (src-07) | video | Live Builder Keynote demo of agent-team building, trust/verification pattern, and ICE/Medtronic/Vercel scale stories |
| [[research_topics/snowflake/SnowflakeCortexCode/summary\|Cortex Code Release]] (src-08) | article | Formal Feb 2026 Cortex Code unveiling: data-context-aware positioning, CLI/Snowsight access, v0/Brave/Workspaces additions, nine early users |
