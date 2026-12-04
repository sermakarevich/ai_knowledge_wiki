> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# What Improves, Who Drives It: Introduction and Two-Axis Taxonomy
**In one sentence:** This survey argues that reliable recursive self-improvement requires both picking the right component to evolve and getting valid feedback to guide it, and organizes the field with a two-axis taxonomy (What Improves / Who Drives Improve) spanning seven milestones from output refinement to recursive self-improvement.
## Key points
- AI systems have moved beyond question answering and content generation toward agents that do complex, long-horizon tasks in dynamic environments.
- Agent performance depends not only on the foundation model but also on task planning, workflow orchestration, memory management, tool use, and environmental interaction.
- Improvement has expanded from temporal output refinement to persistent updates of models and harnesses, and further to continuous adaptation of environments and learning conditions, while feedback acquisition, utilization, and evolution have become increasingly automated.
- Capability gains in one iteration do not guarantee continued improvement: improving task ability does not necessarily improve the ability to generate further improvements; Recursive Self-Improvement (RSI) extends improvement to the mechanism that produces subsequent improvements.
- Reliable RSI faces two linked challenges: identifying appropriate components for evolution, and obtaining valid feedback signals to guide updates; wrong targets or signals can cause ineffective modifications, capability degradation, and error accumulation across iterations.
- The survey introduces a two-axis taxonomy: What Improves (components subject to modification) and Who Drives Improve (sources and mechanisms of feedback driving improvement).
- It organizes existing work into seven interrelated milestones: output refinement, foundation model training, agent harness evolution, environment synthesis, feedback automation, agent–environment co-evolution, and recursive self-improvement.
---
## Title and bibliographic details
| Field | Value from chunk |
|---|---|
| Title | What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement |
| Authors | Zhaoxu Liu, Yuyuan Feng, Sihan Huang, Haocong Niu, Chaobin Yang, Yujing Zhang, Chang Yang, Wei Chen, Jiwei Zheng, Jiao Li, Zhihong Zhang, Xiao Huang, Xin Wang, Qinggang Zhang, Yi Chang |
| Affiliations | 1 Jilin University; 2 Xiamen University; 3 The Hong Kong Polytechnic University; 4 Chinese Academy of Medical Sciences and Peking Union Medical College |
| Equal contribution / corresponding | Equal Contribution marked; Corresponding Authors marked |
| arXiv ID | arXiv:2611.37168v1 [cs.AI] 27 Nov 2026 |
| Resources | https://github.com/DEEP-JLU/Awesome-RSI |
| Index Terms | Recursive Self-Improvement, Self-Evolving Agent |

**Covers:** chunk 01 title block and author/affiliation lines.

## Abstract (verbatim claims)
The abstract states:

> "Recent advances in Large Language Models (LLMs) have enabled AI systems to evolve beyond conventional question answering and content generation toward agents capable of performing complex, long-horizon tasks in dynamic environments."

> "agent improvement has expanded from temporal output refinement to persistent updates of models, harnesses, and further to the continuous adaptation of environments and learning conditions."

> "feedback acquisition, utilization, and evolution have become increasingly automated, enabling agents to guide subsequent improvements more autonomously."

> "sustained improvements in agent capabilities do not necessarily translate into enhanced abilities to generate further improvements. Recursive Self-Improvement extends the improvement to the mechanism responsible for producing subsequent improvements."

> "achieving reliable RSI remains challenging, particularly in identifying appropriate components for evolution and obtaining valid feedback signals to guide evolutionary updates. Inappropriate evolution targets and feedback sources may lead to ineffective modifications, capability degradation, and error accumulation across recursive iterations."

The survey says it introduces "a two-axis taxonomy comprising What Improves and Who Drives Improve" and organizes work "into seven interrelated milestones, covering output refinement, foundation model training, agent harness evolution, environment synthesis, feedback automation, agent–environment co-evolution, and recursive self-improvement."

It also says it examines "the construction, self-modification, cross-generational reuse, and capability evaluation of improvement mechanisms" plus "representative benchmarks, practical applications, and promising research opportunities."

**Covers:** chunk 01 Abstract block.

## Contents / roadmap structure in chunk
The chunk reproduces the survey Contents (pages 2–3), listing 13 top-level sections:

| Section | Title in chunk |
|---|---|
| 1 | Introduction |
| 2 | Preliminaries (2.1 Definitions and Scope; 2.2 Two Complementary Views of Agent Improvement towards RSI) |
| 3 | Milestone I: Refining Output |
| 4 | Milestone II: Training Foundation Model (4.1 Enhancing Intrinsic Capabilities; 4.2 Strengthening Adaptive Capabilities) |
| 5 | Milestone III: Evolving Agent Harness (5.1 Workflow Optimization; 5.2 Tool Integration; 5.3 Memory Management; 5.4 Skill Evolution; 5.5 Harness Design Orchestration) |
| 6 | Milestone IV: Building Environment (6.1 Environment Synthesis; 6.2 Environment Orchestration; 6.3 Environment Evolution) |
| 7 | Milestone V: Automating Feedback (7.1 Human-Steered; 7.2 Environment-Grounded; 7.3 AI-Facilitated incl. LLM/Agent/Decision-Model as Judge; 7.4 Evolving Feedback) |
| 8 | Milestone VI: Co-Evolving Agent and Environment (8.1 Asynchronous; 8.2 Synchronous) |
| 9 | Milestone VII: Approaching Recursive Self-Improvement (9.1 Meta-Improvement; 9.2 Successively Stronger Agents; 9.3 Verifiable Recursive Improvement) |
| 10 | Benchmarks and Evaluation (10.1 What Improves: Target Evaluation; 10.2 Who Drives Improve: Feedback Evaluation) |
| 11 | Applications (Software Engineering; Autonomous AI Research; Scientific Discovery; Web and Digital Agents; Open-World and Embodied Agents) |
| 12 | Challenges and Future Directions (12.1 Trustworthy RSI; 12.2 Scientific Agent RSI; 12.3 Multi-Agent RSI; 12.4 RSI Infrastructure; 12.5 Intelligence Explosion) |
| 13 | Conclusion |

**Covers:** chunk 01 Contents list.

## Introduction: from agents to RSI
In simple terms: agents act step by step in an environment, and each run leaves behind outcomes and success/failure traces that could be reused to make the system better next time.

Key claims from Section 1 in the chunk:

- "agent performance depends not only on the underlying foundation model but also on multiple system components, including task planning, workflow orchestration, memory management, tool use, and environmental interaction."
- Agents "continuously generate task outcomes, interaction trajectories, and experiences of success and failure during execution, providing valuable information for subsequent system improvement."
- Research question quoted: "How to transform such execution experiences into system capabilities that can be accumulated and reused across runs."
- Prior surveys are split into mechanism-oriented (editable components, update timing/targets, model–environment co-evolution) and recursion-oriented (repeated optimization vs recursive improvement, degree of loop closure, autonomy over the improvement process itself).
- Two failure modes for reliable RSI are named: (a) hard to identify what to improve because bottlenecks may sit in different components and their interactions, plus noise/bias in experiences and automated feedback; (b) even with the right target, unreliable feedback or mismatch between evaluation criteria and actual objectives can steer improvement off course, and cross-iteration modifications may cause degradation and interference.

Verbatim central challenge:

> "achieving reliable recursive self-improvement remains challenging and requires both selecting appropriate components for evolution and using valid signals to guide the evolution updates."

> "Therefore, achieving reliable RSI requires not only identifying appropriate evolution targets but also obtaining accurate and effective feedback signals to guide their evolution."

**Covers:** chunk 01 Section 1 Introduction.

## Two-axis taxonomy and Figure 1
The taxonomy is defined as:

> "We introduce a two-axis analytical taxonomy comprising What Improves and Who Drives Improve, which characterize the components subject to modification and the sources and mechanisms of feedback driving improvement, respectively."

Figure 1 caption in chunk:

> "Figure 1 Two-Axis Taxonomy Towards Recursive Self-Improvement. What Improves and Who Drives Improve jointly characterize the scope and mechanisms of agent improvement, providing a unified view of how expanding improvement targets and increasingly autonomous feedback support progress toward RSI."

Figure 1 axes and columns visible in chunk:

| What Improves axis (columns) | Who Drives Improve axis (rows) |
|---|---|
| Output, Model, Harness, Environment, Improver | Human-steered, Environment-Grounded, AI-Facilitated, Evolving Feedback |

Example method labels placed on the map in the chunk include Reflexion, Self-Refine, Self-Debugging, CRITIC, CoVE, CodeT, ProMiSe, Constitutional AI, Self-rewarding LMs, STaR, DPO, InstructGPT, RLAIF, Voyager, ADAS, AFlow, Gödel Agent, DGM, SICA, Promptbreeder, STOP, and others, but the chunk figure text is partly layout-garbled so exact cell positions are not asserted here.

The seven milestones are tied to the taxonomy: "we organize existing research into seven interrelated milestones according to the expansion of improvement capabilities and their underlying mechanistic requirements."

**Covers:** chunk 01 Figure 1 and taxonomy definition.

## Main contributions listed
The chunk lists three contributions:

- "We systematically analyze existing improvement approaches along two complementary dimensions, What Improves and Who Drives Improve, characterizing the roles and interrelationships of different improvement mechanisms and clarifying the capability boundaries among task-local optimization, persistent system improvement, and recursive self-improvement."
- "We organize existing research into seven interrelated milestones, systematically examining the improvement capabilities and limitations of different approaches and elucidating the key connections between the accumulation of agent capabilities and the recursive enhancement of improvement mechanisms."
- "We further investigate the cross-generational inheritance and capability evaluation of improvement mechanisms, summarize representative benchmarks, practical applications, and open challenges, and discuss research directions toward reliable, sustainable, and verifiable RSI."

**Covers:** chunk 01 contributions list at end of Section 1.

## Preliminaries opening (truncated in chunk)
Section 2 opens with:

> "We clarify the core concepts and scope of agent improvement, and then introduce two complementary views, What Improves and Who Drives Improve, to establish the conceptual foundation for the roadmap toward recursive self-improvement (RSI)."

Section 2.1 begins:

> "2.1 Definitions and Scope"
> "An Agent is an interactive computational system that perceives its environment, makes decisions, and performs tasks through iterative execution. It primarily consists of a Foundation Model and an Agent Harness,"

The chunk ends mid-sentence at that point, so no further definitions are included in this page.

**Covers:** chunk 01, Sections 1–2.1 opening (title through truncated definition of Agent); title-based plan entry 01-what-improves-who-drives-it-a.
