[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Selective Skill Exposure Overview
**In one sentence:** SkillBrowser is proposed as a Meta-Skill-managed framework for Selective Skill Exposure (SSE) — exposing relevant procedural skill content on demand via capability-need identification and targeted queries — because progressive disclosure pollutes context with growing metadata and static retrieval misaligns with emergent needs while injecting unnecessary skills.
## Key points
- Selective Skill Exposure (SSE) is defined as exposing the procedural support needed for a task while avoiding unnecessary skill information that may disrupt the agent's reasoning.
- Skills are distinguished from callable tools: loaded skills contribute instructions directly to the agent's working context and can therefore influence its subsequent reasoning, including auxiliary resources such as scripts or references.
- Progressive disclosure exposes lightweight metadata (typically skill names and descriptions) before loading details on demand, but its globally exposed metadata still grows with the repository, consuming context budget, introducing semantic noise, and potentially preventing access to the required skill.
- Static skill retrieval selects a small subset from an external repository, but it is misaligned when the initial user request is noisy or when the needed capability only emerges after reasoning begins, and its injected contents may interfere with tasks the agent could otherwise solve correctly.
- SkillBrowser enables the agent to identify current capability needs, formulate targeted queries, and selectively load skills on demand under Meta-Skill management.
- Across six SRA-Bench subsets and five LLMs, SkillBrowser improves aggregate accuracy over static retrieval and LLM-based selection, including multi-step tool use, and mitigates accuracy degradation on already-solvable instances.
- Benefits remain model- and task-dependent, with under-invocation of useful skills and additional latency as key limitations, demonstrating the viability of Meta-Skill-managed access for scalable skill repositories.
---
## Abstract
**Covers:** Title, authors, Abstract (arXiv:2610.23554v1 [cs.AI] 16 Oct 2026)

Paper: "SKILLBROWSER: Selective Skill Exposure for Scalable Skill-Using Agents" by Jin Ye, Yifan Jiang, and Lan-zhe Guo, Nanjing University, School of Information Science and Technology.

Verbatim problem statement:

> "However, scalable skill use requires Selective Skill Exposure: providing relevant procedural content when needed while avoiding unnecessary exposure that may disrupt reasoning."

Verbatim proposal and results:

> "We propose SKILLBROWSER, a Meta-Skill-managed framework that enables an agent to identify current capability needs, formulate targeted queries, and selectively load skills on demand."
> "Across six SRA-Bench subsets and five LLMs, SKILLBROWSER improves aggregate accuracy over static retrieval and LLM-based selection, including multi-step tool use, and mitigates accuracy degradation on already-solvable instances."
> "Benefits remain model- and task-dependent, with under-invocation of useful skills and additional latency as key limitations."

## 1 Introduction — skills and the SSE scalability problem
**Covers:** Introduction opening plus continued introduction text in right column

- LLMs evolved from passive text generators into agentic systems capable of planning, tool invocation, environmental interaction, and iterative problem solving, requiring external reusable capabilities beyond static parametric knowledge for open-ended, long-horizon tasks.
- Each skill contains task-specific procedural capabilities: procedural instructions and auxiliary resources such as scripts or references.
- Unlike callable tools, loaded skills contribute instructions directly to the agent's working context and can influence subsequent reasoning.
- Central scalability problem termed Selective Skill Exposure (SSE):

> "a scalable Skill system should expose the procedural support needed for solving a task while avoiding unnecessary Skill information that may disrupt the agent's reasoning."

| Paradigm | Mechanism in chunk | Failure mode stated in chunk |
|---|---|---|
| Progressive disclosure | Expose lightweight metadata, typically skill names and descriptions, before loading detailed instructions and resources on demand | Globally exposed metadata grows with repository, consuming context budget, introducing semantic noise, and preventing access to required skill; metadata exposure alone may exhaust available context before the Gold Skill is loaded (Figure 1(a)) |
| Static retrieval | Select small subset of skills from external repository from initial task query | Addresses exposure size rather than SSE itself: initial-request retrieval may be misaligned with procedural capability obscured by noisy request or emerging only after reasoning begins; injected contents irrespective of need may interfere with otherwise-solvable tasks (Figure 1(b)) |

## Figure panels visible in chunk (partial)
**Covers:** Figure fragments for panels (a), (b), (c) with CKD-EPI example

- Example task uses the 2021 CKD-EPI Creatinine equation to compute GFR in mL/min/1.73 m² for a 70-year-old male (serum creatinine 134 μmol/L).
- Panel (a) Progressive Disclosure: "Skill metadata list is appended to the prompt capped at 20,000 tokens" with "26,262" metadata/large skill list; "No Skills Loaded"; partial reasoning "Serum creatinine = 134 μmol/L. Convert to mg/dL: 134 ÷ 88.4 = 1.516 mg/dL"; ANSWER: 48.3.
- Panel (b) Static Retrieval: noisy patient-note query leads to poor retrieval via BM25 over candidates "Clinical-Reports", "Medical-Reports", "Apache-II-Score", "PSI-Score"; partial reasoning lists inputs Age = 70 years, Sex = male, 134 ÷ 88.4 = 1.516 mg/dL; ANSWER: 48.24.
- Panel (c) SkillBrowser: extracts intent with fields "query": "2021 CKD-EPI creatinine equation …", "task_context": "Compute initial admission …", "required_capabilities": […], "positive_signals": […]; retrieves Gold Skill "CKD-EPI-Equation" alongside "MDRD-GFR-Equation", "Hybrid Tool", "Creatinine-Clearance"; ANSWER: 49.0.

**Covers:** SkillBrowser problem setup and selective skill exposure for scalable agents (Title through Introduction opening and Figure 1 panels visible in chunk 01)
