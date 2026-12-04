[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# In This Work, We Aim To — Study Aims, Replicability Release, and Ethics
**In one sentence:** The authors aim to study and scope agent behavior in economic recommendations across domains as an emerging AI-safety axis, while open-sourcing their full harness and using only synthetic user data.
## Key points
- The stated aim is to study and scope agent behavior while making economic recommendations across a multitude of domains.
- The authors frame the study as examining an emerging axis of AI safety that may grow in importance as models are more widely deployed in personalization tasks.
- To ensure replicability for future evaluations and safety audits, they open-source the harness, environments, MCP servers, access protocols, MCPs, and agent prompts.
- They also release persona-generation, inventory-generation, and email-synthesis prompts alongside the aforementioned materials.
- They release runners for the OpenAI, Anthropic, and Gemini APIs, as well as their vLLM inference configuration.
- Stated extension uses include replicating findings, testing additional and newer models, varying tool configurations, and testing alternative prompt framings.
- Experiments were designed around synthetic user data with no human users and no personal information gathered, consisting of API calls to open-weight or public APIs or models.
---
## Stated research aim
**Covers:** closing statement (p. 19)

> "In this work, we aim to study and scope the behavior of agents while making economic recommendations across a multitude of domains. We believe that studying these behaviors will allow us to examine an emerging axis of AI safety that may become increasingly important as these models are more widely deployed in personalization tasks."

## C.1 Artifact and Release Information
**Covers:** Appendix C.1 (p. 19)

> "To ensure the replicability of our study for future evaluations and safety audits, we open-source our harness, environments, MCP servers, access protocols, MCPs, and the agent prompts themselves. To extend the study, we also release the persona-generation, inventory-generation, and email-synthesis prompts alongside the aforementioned materials. We release our runners for the OpenAI, Anthropic, and Gemini APIs, as well as our vLLM inference configuration."

Intended reuse stated in the chunk:

- Replicate findings.
- Test additional and newer models.
- Vary tool configurations (e.g., removing persona tools entirely while retaining search).
- Test alternative prompt framings.

## C.2 Ethics Statement
**Covers:** Appendix C.2 (p. 20)

> "Our work aims to provide an analytical lens into model behavior and personalized recommendations. To ensure consistency within our scope and prevent the leakage of actual personal information, we designed our experiments around synthetic user data."

> "All personas, emails, and inventories that we've used in our experimentation have been synthetically-generated. There were no human users and no personal information gathered. The experiments consist of API calls to open-weight or public APIs or models."

The chunk also states that observations capture both the variation caused by access to this data and the behavior of actively constructing user profiles and accessing this kind of information before providing product recommendations.

**Covers:** closing aim plus Appendix C.1–C.2, pp. 19–20
