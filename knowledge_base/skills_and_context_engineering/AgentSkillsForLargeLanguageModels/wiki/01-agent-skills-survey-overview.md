> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent Skills Survey Overview
**In one sentence:** This survey argues that the shift from monolithic LLMs to modular skill-equipped agents — via composable on-demand skill packages, progressive disclosure, portable definitions, and MCP integration — must be understood along four axes of architecture, acquisition, deployment at scale, and security.
## Key points
- Agent skills are composable packages of instructions, code, and resources that agents load on demand to extend capabilities without retraining.
- The paradigm rests on three pillars named in the abstract: progressive disclosure, portable skill definitions, and integration with the Model Context Protocol (MCP).
- The survey organizes the field along four axes: (i) architectural foundations, (ii) skill acquisition, (iii) deployment at scale, and (iv) security.
- Acquisition covers reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis.
- Deployment at scale emphasizes computer-use agents (CUAs) alongside software-engineering, web, tool-use, and embodied-agent benchmarks.
- Security is motivated by the empirical finding that 26.1% of community-contributed skills contain vulnerabilities.
- The authors propose a Skill Trust and Lifecycle Governance Framework — a four-tier, gate-based permission model mapping skill provenance to graduated deployment capabilities — and identify seven open challenges toward trustworthy, self-improving skill ecosystems.
---
## Survey identity and framing
**Covers:** Title, authorship, venue, Abstract through Introduction opening (chunk 01)

Paper: "Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward" by Renjun Xu (ReDiscovery, Hangzhou, China, rux@zju.edu.cn) and Yang Yan (Westlake University, Hangzhou, China, yanyang@westlake.edu.cn).

Venue and identifiers:

| Item | Value |
|---|---|
| arXiv ID | arXiv:2602.12430v4 [cs.MA] 2 Jun 2026 |
| Venue | In Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills '26), San Jose, USA, May 26, 2026, 9 pages |
| DOI | https://doi.org/10.48550/arXiv.2602.12430 |
| Resources | https://github.com/scienceaix/agentskills |
| Keywords | Agent skills, large language models, tool use, computer-use agents, Model Context Protocol, skill libraries, agentic AI, progressive disclosure, security |
| CCS Concepts | Computing methodologies → Machine learning; Natural language processing; Software and its engineering → Software development techniques |

Scope claim (verbatim in substance): "Unlike prior surveys that broadly cover LLM agents or tool use, this work focuses specifically on the emerging skill abstraction layer and its implications for the next generation of agentic systems."

Four-axis organization (verbatim from Abstract):

- "(i) architectural foundations, examining the SKILL.md specification, progressive context loading, and the complementary roles of skills and MCP;"
- "(ii) skill acquisition, covering reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis;"
- "(iii) deployment at scale, emphasizing computer-use agents (CUAs) while situating them alongside software-engineering, web, tool-use, and embodied-agent benchmarks;"
- "and (iv) security, where recent empirical analyses report that 26.1% of community-contributed skills contain vulnerabilities, motivating our proposed Skill Trust and Lifecycle Governance Framework—a four-tier, gate-based permission model that maps skill provenance to graduated deployment capabilities."

Agenda claim: "We identify seven open challenges—from cross-platform skill portability to capability-based permission models—and propose a research agenda for realizing trustworthy, self-improving skill ecosystems."

## Why skills: the motivating tension
**Covers:** Introduction opening (chunk 01)

- General-purpose models "possess broad knowledge but lack the specialized procedural expertise that real-world tasks demand."
- Fine-tuning "addresses this partially, but at significant cost and with limited composability."
- Retrieval-augmented generation (RAG) "provides external knowledge, but the retrieved passages are passive—they cannot prescribe multi-step workflows, bundle executable code, or adapt the agent's tool permissions at runtime."

## What a skill is
**Covers:** Introduction definition (chunk 01)

> "Agent skills resolve this tension by introducing a modular, filesystem-based abstraction that equips agents with domain-specific expertise on demand."

- "A skill is not a model or a prompt template, but a self-contained package: a structured instruction file (SKILL.md), optional scripts, reference documents, and assets, organized in a directory that the agent discovers, loads, and follows when relevant tasks arise [37]."
- Architectural distinction: "tools execute and return results, whereas skills prepare the agent to solve a problem by injecting procedural knowledge, modifying execution context, and enabling progressive disclosure of information."

**Covers:** Survey framing: skill-equipped agents and the four-axis organization (Abstract through Introduction opening)
