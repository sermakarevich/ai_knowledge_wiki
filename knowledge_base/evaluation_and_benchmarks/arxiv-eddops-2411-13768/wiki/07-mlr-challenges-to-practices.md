[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# From MLR Challenges to Evaluation Drivers and Practices
**In one sentence:** Six MLR challenges are converted into cross-cutting evaluation drivers D1–D6 that are realized through specific steps of the process model and layers of the reference architecture, starting with risk-aware evaluation planning (Step 1) and adaptive test-case development (Step 2).
## Key points
- Fragmented lifecycle coverage becomes driver D1 Lifecycle Coverage, realized by Step 1 defining a lifecycle map, Steps 3–4 running offline/online and re-evaluations, and the Evaluation Backbone plus Operation layer maintaining continuous monitoring.
- Over-reliance on aggregated metrics becomes driver D2 Metric Mix Beyond Aggregates, realized by Step 1 metric-mix policy, Step 2 step-level oracles and slice taxonomy, Step 3 per-slice reporting, and the Evaluation Repository plus Agent layer storing results and emitting fine-grained traces.
- Gaps between model and system evaluations become driver D3 System-Level Anchor, realized by Step 1 architecture analysis, Step 2 system considerations, Step 3 full execution trajectories, and Agent/Observability layers exposing evaluation surfaces with standardised schema and IDs.
- Lack of adaptive evaluations becomes driver D4 Adaptive Evaluation, realized by Step 1 risk-based probe triggers, Step 2 new test generation, Step 3 updated test runs, and the Operation layer triggering probes from Observability with AgentOps tracking online evals.
- Failure to leverage evaluation for improvement becomes driver D5 Closed Feedback Loops, realized by Step 4 improving the agent online/offline and updating the Step 1 plan and Step 2 tests, with the Evaluation Backbone connecting results to Design/Dev Artifacts.
- Over-reliance on AI-only evaluators becomes driver D6 Meaningful Human Oversight, realized by Step 1 escalation policy, Step 3 hybrid judging, Step 4 human audit of major changes, and Evaluators plus Test/Safety Case Generators supporting AI/human/hybrid modes with human checkpoints.
- Evaluation planning (Step 1) translates user goals, governance constraints, and agent-architecture analysis into a versioned, risk-prioritized plan with SLO/SLA/SLS gates and explicit exit indicators for D1–D3 that enable D4 and D6.
---
## Table 2: MLR challenges to drivers and realization
**Covers:** Table 2: From MLR Challenges to Cross-Cutting Evaluation Drivers (D1–D6)

| MLR Challenge | Evaluation Driver | Process Model (Fig. 8) | Reference Architecture (Fig. 9) |
|---|---|---|---|
| Fragmented lifecycle coverage | D1 Lifecycle Coverage | Step 1 defines lifecycle map; Step 3 conducts offline and online evaluations; Step 4 re-evaluates after changes | Evaluation Backbone integrates offline/online loops; Operation layer (AgentOps & Observability) maintains continuous monitoring |
| Over-reliance on aggregated metrics | D2 Metric Mix Beyond Aggregates | Step 1 defines metric-mix policy; Step 2 specifies step-level oracles and slice taxonomy; Step 3 reports per-slice results | Evaluation Repository stores step- and end-to-end results; Agent layer emits fine-grained traces and maintains traceability |
| Gaps between model and system evaluations | D3 System-Level Anchor | Step 1 analyzes agent architecture; Step 2 incorporates system considerations; Step 3 exercises full exe. trajectories | Agent layer exposes evaluation surfaces; Observability standardises schema and IDs |
| Lack of adaptive evaluations | D4 Adaptive Evaluation | Step 1 includes risk-based probe triggers; Step 2 generates new tests; Step 3 runs updated tests | Operation layer triggers probes from Observability; AgentOps tracks online evals |
| Failure to leverage evaluation for improvement | D5 Closed Feedback Loops | Step 4 improves the agent online/offline; updates plan in Step 1 and tests in Step 2 | Evaluation Backbone connects Evaluation Results with Design/Dev Artifacts |
| Over-reliance on AI-only evaluators | D6 Meaningful Human Oversight | Step 1 sets escalation policy; Step 3 applies hybrid judging; Step 4 includes human audit of major changes | Evaluators support AI/human/hybrid modes; Test and Safety Case Generators embed human checkpoints |

## Inputs: governance and agent architecture
**Covers:** Step 1 inputs

- Governance Requirements: "Legal, ethical, and safety constraints (e.g., ensuring compliance with the EU AI Act) that shape scope and thresholds, and set privacy-safe logging and retention policies for traces [61]."
- Initial Agent Architecture: "The system's structural and behavioral blueprint, detailing key components, dependencies, and initial risk trade-offs. This input provides insight into technical complexities and potential areas of vulnerability that require focused evaluation."

## Step 1 process: five planning activities
**Covers:** Step 1 process steps 1–5

1. Understand User Goals: "Translate high level goals into structured, testable scenarios with expected interactions, conditions, success criteria, and failure tolerance (e.g., contract drafting with citation and factuality checks) [46, 62, 63]."
2. Incorporate governance requirements: "Carry regulatory and policy constraints into acceptance criteria, evaluator policies, and logging or retention choices (e.g., PII minimization in traces, right to be forgotten) [61]."
3. Analyze Initial Agent Architecture: "Identify workflows, tool paths, memories, guardrails, and external dependencies that warrant system level assessment, plus likely failure modes that shape evaluation focus (e.g., RAG latency and tool error handling)."
4. Risk-Based Prioritization: "Classify and prioritize scenarios by impact severity (e.g., safety or financial consequences), domain sensitivity (e.g., healthcare versus general use), and stakeholder risk tolerance; set baseline SLO/SLA/SLS targets (latency, cost, quality) as gates; use forward analysis to enumerate plausible risk paths and backward analysis to derive early thresholds from potential harms (e.g., stricter thresholds for medical advice) [64, 65]."
5. Generate evaluation plan: "Consolidate the above into a versioned plan that covers the elements listed in Key Outputs and is aligned with R1–R3 with policy hooks that enable R4 and R6. The plan supports continuous evaluation and iterative improvement via integrated feedback mechanisms so it remains aligned with evolving governance and operating conditions."

## Step 1 outputs and exit criteria
**Covers:** Step 1 key outputs and exit criteria

- Evaluation Scope and Purpose: "Defines objectives (e.g., accuracy, compliance) and evaluation targets (e.g., reasoning pipelines, retrieval-augmented generation [66], and guardrails [4]); sets the lifecycle coverage map across offline, online, and continuous operation, and records prioritized risks and governance constraints that shape scope."
- Evaluation Strategy and Methodology: "Explain how offline baselines and online checks work together for ongoing validation and monitoring. Specify: (i) the metric mix (end-to-end plus selected step-level checks) with minimum samples per slice; (ii) the run schedule for offline batches and online monitoring; (iii) the evaluator policy, including when AI-only judging escalates to human review; (iv) triggers for adaptive probes (e.g., drift, uncertainty spikes, incidents); and (v) privacy-safe tracing, logging, and retention."
- Evaluation Criteria and Metrics: "Combines quantitative and qualitative measures (e.g., success rates, response times, robustness scores) with interpretability methods to understand decision processes [67]; defines explicit oracles for step-level checks; and specifies the slice taxonomy (e.g., task type, user segment, input source, tool path) and run metadata schema (stage labels, slice tags, model or prompt or tool versions, seeds) for traceability, reproducibility, and audit."
- Preliminary safety cases "may be developed as structured arguments that collect early evidence of safety and compliance; these evolve as evaluation results accumulate [37]."
- Exit Criteria (Indicators): "The versioned plan includes: a lifecycle coverage map [D1]; a metric mix policy with sampling minima per slice [D2]; a system-level evaluation scope anchored in the current architecture with identified workflows, tools, and step-level signals [D3]; a published slice taxonomy and run metadata schema [D2, D3]; documented adaptive probe triggers [D4]; and a hybrid evaluator policy with escalation criteria and privacy constraints for traces [D6]. Direct: D1–D3; enables: D4, D6."

## Step 2: Develop Evaluation Test Cases (D2, D3, D4)
**Covers:** Section 5.2 Step 2 intro, key inputs, and process activities 1–4 (as present in chunk)

> "Building on the plan from Step 1, this step translates evaluation objectives into concrete, testable cases. We treat static benchmarks as necessary baselines for initial capability checks, comparability, and regression tracking; at the same time, they are not sufficient for system-level assurance or evolving contexts [68, 69]. Accordingly, we start from standardized benchmarks and suitable evaluation frameworks, then extend coverage with domain-informed, expert-curated, and synthetic cases that adapt over time. This balances baseline comparability with adaptive depth, addressing the MLR gaps on metric mix (D2), system-level focus (D3), and adaptivity (D4)."

Key inputs:

- Evaluation Plan: "Objectives, scenarios, criteria, slice taxonomy, and run metadata schema from Step 1 ensure alignment with goals, governance, and risk priorities."
- Historical Evaluation Results: "Operational logs and prior findings (e.g., trajectory traces, failure clusters) guide refinement of cases and probes [70]."
- Domain Knowledge Base: "Domain guidelines, regulations, and expert insights support realistic, high impact cases that reflect operational risks."

Process activities:

1. Identify Evaluation Benchmarks and Frameworks: "Select standardized benchmarks (e.g., AgentBench [6]) to establish pinned regression baselines for core capabilities and cross-version comparability" (what to run); choose execution frameworks matching needs that support "automated runs; step level and trajectory logging; online monitoring; evaluator plugins for AI and human review; privacy-safe logging and export for audit" (how to run). Example: "for a tax copilot, include RAG and browsing baselines for core tasks and select a framework that captures intermediate artifacts and online metrics."
2. Collect Domain Knowledge Bases: "Incorporate authoritative domain-specific sources to create contextually relevant cases [68, 69, 65]. For example, for a tax-copilot deployed in the US, this includes integrating IRS guidelines, tax codes, and relevant case law."
3. Curate Test Data with Domain Experts: "Collaborate with subject matter experts to identify edge cases, nuanced scenarios, and potential failure modes not captured by standardized benchmarks [68, 69]" — e.g., tax professionals designing scenarios "such as resolving conflicting interpretations of tax laws (e.g., home office deductions) or identifying errors in taxpayer-provided data that could trigger audits."
4. Generate Synthetic Test Data with LLMs: "Expand coverage where real data are sparse, especially rare or high risk conditions [71, 72]. This complements, rather than replaces, expert-curated and real-world data."
**Covers:** Table 2 + Step 1 evaluation planning + Step 2 test-case development (chunk pp. 15–16)
