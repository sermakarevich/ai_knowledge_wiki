[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward
**In one sentence:** The paper argues that the shift from monolithic LLMs to modular, skill-equipped agents — where composable SKILL.md-based packages loaded on demand extend capabilities without retraining — defines current practice and is surveyed along architecture, acquisition, deployment, and security axes.
## Key points
- Agent skills are composable packages of instructions, code, and resources that agents load on demand, enabling dynamic capability extension without retraining instead of encoding all procedural knowledge in weights.
- Skills are formalized via progressive disclosure, portable skill definitions, and integration with the Model Context Protocol (MCP).
- The survey organizes the rapidly evolved (last few months) landscape along four axes: architectural foundations, skill acquisition, deployment at scale, and security.
- Skill acquisition covers reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis.
- Deployment at scale emphasizes computer-use agents (CUAs) alongside software-engineering, web, tool-use, and embodied-agent benchmarks.
- Recent empirical analyses report that 26.1% of community-contributed skills contain vulnerabilities, motivating a Skill Trust and Lifecycle Governance Framework — a four-tier, gate-based permission model mapping provenance to graduated deployment capabilities.
- The authors identify seven open challenges, from cross-platform skill portability to capability-based permission models, toward trustworthy, self-improving skill ecosystems.
- Unlike prior surveys covering LLM agents or tool use broadly, this work focuses specifically on the skill abstraction layer and its implications for next-generation agentic systems.
---
## Framing: monolithic models to skill-equipped agents
The abstract states:

> "The transition from monolithic language models to modular, skill-equipped agents marks a defining shift in how large language models (LLMs) are deployed in practice."

The mechanism given is:

> "Rather than encoding all procedural knowledge within model weights, agent skills—composable packages of instructions, code, and resources that agents load on demand—enable dynamic capability extension without retraining."

Bibliographic facts in chunk: Renjun Xu (ReDiscovery, Hangzhou, China) and Yang Yan (Westlake University, Hangzhou, China); `arXiv:2602.12430v4 [cs.MA] 2 Jun 2026`; ACM Reference Format: Renjun Xu and Yang Yan. 2026. Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward. In Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills '26). ACM, New York, NY, USA, 9 pages. Keywords listed: Agent skills, large language models, tool use, computer-use agents, Model Context Protocol, skill libraries, agentic AI, progressive disclosure, security.

## What a skill is
From Section 1 Introduction:

> "Agent skills resolve this tension by introducing a modular, filesystem-based abstraction that equips agents with domain-specific expertise on demand."

A skill is defined negatively and positively:

> "a skill is not a model or a prompt template, but a self-contained package: a structured instruction file (SKILL.md), optional scripts, reference documents, and assets, organized in a directory that the agent discovers, loads, and follows when relevant tasks arise [37]."

Architectural distinction from tools:

> "tools execute and return results, whereas skills prepare the agent to solve a problem by injecting procedural knowledge, modifying execution context, and enabling progressive disclosure of information."

The introduction's problem statement contrasts two partial fixes: fine-tuning "at significant cost and with limited composability", and retrieval-augmented generation (RAG) where "the retrieved passages are passive—they cannot prescribe multi-step workflows, bundle executable code, or adapt the agent's tool permissions at runtime." General-purpose models "possess broad knowledge but lack the specialized procedural expertise that real-world tasks demand."

## Four-axis survey organization
The abstract lists the four axes verbatim:

- "(i) architectural foundations, examining the SKILL.md specification, progressive context loading, and the complementary roles of skills and MCP;"
- "(ii) skill acquisition, covering reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis;"
- "(iii) deployment at scale, emphasizing computer-use agents (CUAs) while situating them alongside software-engineering, web, tool-use, and embodied-agent benchmarks;"
- "(iv) security, where recent empirical analyses report that 26.1% of community-contributed skills contain vulnerabilities".

The paper proposes the "Skill Trust and Lifecycle Governance Framework—a four-tier, gate-based permission model that maps skill provenance to graduated deployment capabilities" and "identify seven open challenges—from cross-platform skill portability to capability-based permission models".

**Covers:** Paper framing: shift to modular, skill-equipped agents
