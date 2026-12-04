> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Survey Overview — A Survey on Agent Workflow: Status and Future
**In one sentence:** This survey reviews agent-workflow systems spanning academic frameworks and industrial implementations, classifying over 20 representative systems along functional and architectural dimensions to identify patterns, optimization and security concerns, and open problems.
## Key points
- In the age of LLMs, autonomous agents leverage tools, memory, and reasoning to accomplish user-defined goals, with agent workflows as structured orchestration frameworks for scalable, controllable, and secure behavior.
- Systems are classified along two key dimensions: functional capabilities (e.g., planning, multi-agent collaboration, external API integration) and architectural features (e.g., agent roles, orchestration flows, specification languages).
- Comparison covers over 20 representative systems to highlight common patterns, potential technical challenges, and emerging trends.
- Human problem-solving is framed as planning in advance then taking a sequence of actions, with workflow clarifying "what happens next" in a structured manner.
- Individual agents, no matter how powerful, are described as operating like isolated units unable to cooperate effectively or adapt to dynamic requirements without a unified workflow framework.
- Workflow is positioned not only as a task-execution tool but as the backbone of the emerging AI ecosystem, orchestrating agents across roles, capabilities, and modalities toward fully autonomous operation in complex, multi-step real-world scenarios.
- The survey roadmap spans background (Section 2), framework overview (Section 3), comparison (Section 4), optimization (Section 5), applications (Section 6), and security, limitations, future work, and conclusion (Sections 7, 8, 9).
---
## Abstract
**Covers:** Title, authors, Abstract (Keywords)

Survey by Chaojia Yu, Zihan Cheng, Hanwen Cui, Yishuo Gao, Zexu Luo, Yijin Wang, Hangbin Zheng, and Yong Zhao (corresponding author), all School of Computer Science, Sichuan University, Chengdu, China.

Verbatim claim: "In the age of large language models (LLMs), autonomous agents have emerged as a powerful paradigm for achieving general intelligence. These agents dynamically leverage tools, memory, and reasoning capabilities to accomplish user-defined goals."

Verbatim claim: "As agent systems grow in complexity, agent workflows—structured orchestration frameworks have become central to enabling scalable, controllable, and secure AI behaviors."

Scope stated: "comprehensive review of agent workflow systems, spanning academic frameworks and industrial implementations."

Classification stated: "along two key dimensions: functional capabilities (e.g., planning, multi-agent collaboration, external API integration) and architectural features (e.g., agent roles, orchestration flows, specification languages)."

Scale stated: "comparing over 20 representative systems."

Keywords (verbatim): "Agent Workflow, Specification, Orchestration, Standardization, LLM, Optimization, Security, MAS".

## Introduction
**Covers:** Section I. INTRODUCTION (Fig. 1–Fig. 2 references)

- Automation is framed as "no longer a mere engineering convenience but a shared aspiration," with building autonomous systems "an efficient path toward discovering the paradigm of intelligence."
- LLMs "revolutionized natural language understanding and decision-making, demonstrating remarkable capabilities in reasoning, planning, and tool-use coordination"; researchers explore granting LLMs "more autonomy in decision-making and task execution," e.g., "Auto-GPT is a product of an experimental project developed to make the use of GPT-4 autonomous [1]."
- Human cognition analogy: "To solve a problem or make a decision, we naturally follow some order by planning in advance, then taking a sequence of actions to complete the task," and problem-solving is represented "as a step-by-step procedure—a workflow that clarifies 'what happens next' in a structured manner."
- Gap: "as more agent workflows are introduced by major companies [2][3], the absence of a unified workflow framework is becoming increasingly clear," while "Individual agents—no matter how powerful—operate like isolated units, unable to cooperate effectively or adapt to dynamic requirements."
- Ecosystem claim: "workflow is not only a task execution tool but serves as the backbone of the emerging AI ecosystem, orchestrating agents across roles, capabilities, and modalities," with the goal "to enable agents to operate fully autonomous in real-world scenarios involving complex, multi-step task."
- Purpose: "provides a systematic introduction to agent workflows and offers a comparative analysis of their capabilities, architectures, and underlying mechanisms" to help readers "understand the current status and future directions of agent workflows."

## Roadmap
**Covers:** Survey structure (Sections 2–9)

| Section | Topic per chunk |
|---|---|
| Section 2 | Background |
| Section 3 | Overview of common frameworks: architecture, specification, and workflow management mechanisms |
| Section 4 | Comparative comparison for current agent workflows |
| Section 5 | Workflow-level optimization strategies |
| Section 6 | Major application domains |
| Section 7, 8, 9 | Security issues, limitations and future work, conclusion, respectively |

**Covers:** Abstract + Section I. INTRODUCTION; roadmap Sections 2–9 as listed in chunk.
