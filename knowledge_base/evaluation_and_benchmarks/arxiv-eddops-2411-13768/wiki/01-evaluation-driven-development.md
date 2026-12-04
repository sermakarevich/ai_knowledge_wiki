[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation-Driven Development and Operations of LLM Agents — Intro and Motivation
**In one sentence:** LLM agents need evaluation as a continuous, governing function across the whole lifecycle, so the paper proposes EDDOps to unify offline and online evaluation in a closed feedback loop that drives runtime adaptation and governed redevelopment.
## Key points
- LLM agents autonomously interpret under-specified goals and execute workflows using external tools, knowledge bases, and other agents, making them compound socio-technical systems rather than single models.
- Open-ended reasoning and autonomy create failure modes such as goal drift, tool misuse, reasoning errors, harmful outputs, privacy breaches, and regulatory violations, especially under ambiguity or novel scenarios.
- Evaluation is defined as applying criteria to observed outcomes to judge acceptability relative to stated objectives, subsuming testing, benchmarking, validation/verification, online monitoring, and risk/impact assessment.
- Existing benchmarks and testing frameworks focus on model-level prompt–response correctness and aggregate scores, missing intermediate artifacts, long-horizon workflows, task slices, user cohorts, and operational-context drift.
- Classical TDD and BDD are insufficient because they assume stable specifications, executable oracles, deterministic outcomes, and mainly pre-deployment testing, while LLM agents are non-deterministic and keep adapting after deployment.
- EDDOps is defined as the disciplined use of offline and online evaluation evidence to prioritize and govern targeted changes during agent runtime and subsequent redevelopment.
- The approach is grounded in a multivocal literature review (MLR) of academic and industrial evaluation practices, yielding a process model plus a reference architecture with evaluation embedded as continuous governance, not a terminal checkpoint.
---
## Abstract
**Covers:** Title, authors, arXiv:2411.13768v3 [cs.SE] 17 Nov 2025, Abstract

- Paper: "EVALUATION-DRIVEN DEVELOPMENT AND OPERATIONS OF LLM AGENTS: A PROCESS MODEL AND REFERENCE ARCHITECTURE" by Boming Xia, Qinghua Lu, Liming Zhu, Zhenchang Xing, Dehai Zhao, Hao Zhang (Responsible AI Research Centre Australia; Adelaide University; CSIRO's Data61; UNSW).
- Core claim (verbatim): evaluation is challenging "because their behavior is open ended, probabilistic, and shaped by system-level interactions over time."
- Diagnosis (verbatim): "Traditional evaluation methods, built around fixed benchmarks and static test suites, fail to capture emergent behaviors or support continuous adaptation across the lifecycle."
- Method: "we conduct a multivocal literature review (MLR) synthesizing academic and industrial evaluation practices."
- Artifacts: "a process model and a reference architecture that embed evaluation as a continuous, governing function rather than a terminal checkpoint" — together the "evaluation-driven development and operations (EDDOps) approach, which unifies offline (development-time) and online (runtime) evaluation within a closed feedback loop."
- Goal: "By making evaluation evidence drive both runtime adaptation and governed redevelopment, EDDOps supports safer, more traceable evolution of LLM agents aligned with changing objectives, user needs, and governance constraints."
- Keywords: Agent, Agentic, AgentOps, Large Language Model, Foundation Model, Evaluation, Operation, Process Model, Reference Architecture.

## 1 Introduction — what LLM agents are and why evaluation must change
**Covers:** Section 1 Introduction (chunk pp. 1–2)

- LLM agents "dynamically interpret high-level, under-specified user goals," perceiving context, reasoning, planning, and executing workflows, often integrating external tools, knowledge bases, and other agents; example given is "AI Scientist [1]".
- Capabilities arise from interactions among models, tools, data, and human/organizational environments; the LLM is one component in a broader socio-technical system.
- Risks named: degraded performance (goal drift, tool misuse, reasoning errors) and safety issues (harmful outputs, privacy breaches, regulatory violations), plus governance challenges when autonomous tool/workflow choices diverge from human intent or regulatory constraints.
- Three requirements stated for effective evaluation:
  - Evaluating at the system level: cover agent pipelines (prompts, intermediate results, final outputs) and artifacts (goals, memory, reasoning, plans, workflows, tools, knowledge bases, other agents, LLMs, guardrails); partial tools cited are Inspect.AI and DeepEval, which focus on patterns like RAG or tool invocations rather than full runtime behavior.
  - Embedding evaluation as a continuous, adaptive process: agents update behaviour over time (e.g., modifying memory or policies) from real-world interactions; static benchmarks and predefined test cases do not capture this, so add real-time monitoring, retrospective analysis, and structured feedback loops.
  - Using evaluation results to drive improvements: findings must feed governed change including architectural refinements, pipeline/artifact adjustments (example: "operational memory update [14]"), and updates to test suites or safety cases [15]; without explicit feedback pipelines, adaptation stays fragmented and ad hoc.
- EDDOps positioning: "builds on the iterative principles of TDD and BDD while adapting them to the distinctive demands of LLM agents"; TDD writes automated tests before code changes for rapid feedback, BDD structures behavior as executable scenarios for shared stakeholder understanding; EDDOps differs because it handles "non-deterministic behavior and post-deployment evolution" and positions "evaluation as a dynamic and unifying capability."
