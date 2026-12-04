[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Exit Criteria and Indicators for Prioritised Findings
**In one sentence:** Each prioritised finding is mapped to a concrete change with post-change checks on the affected slices (D5, D4), satisfactory evaluator reliability, and safety-case updates where risk claims or controls change (D5, D6), all driven by the evaluation-first EDDOps reference architecture.
## Key points
- Each prioritised finding is mapped to a concrete change entry with associated post-change checks defined and executed on the affected slices (D5, D4).
- Evaluator reliability must be satisfactory before exit criteria are considered met.
- Where a change affects risk claims or controls, the safety case is updated with new evidence and rationale (D5, D6).
- The EDDOps reference architecture (Fig. 9) generalizes MLR findings and drivers D1–D6 as a preliminary, industry-cross-cutting facilitation reference architecture tied to coded evidence.
- An Evaluation Backbone and Control Loop connects offline and online evaluation to drive development and operations changes (D1–D5) with hybrid oversight (D6), instead of treating evaluation as a terminal checkpoint.
- The design rests on three principles: lifecycle integration (D1, pre- plus post-deployment), evaluation as a driver of change (D5, bounded runtime plus governed redevelopment), and system-anchored, adaptive, overseen evaluation (D2, D3, D4, D6).
- The Supply Chain Layer sets evaluation intent via plan/design, collect/generate data, build/select and evaluate model, and build and evaluate system activities, feeding a versioned Design/Dev. Artifacts store (D2, D3, D5).
- The Agent Layer exposes evaluation surfaces (Context Engine, Reasoning & Planning, Workflow Execution, Multi-layered Guardrails, Memory) and the Operation Layer connects offline results, online observability signals, and governed change paths back to engineering and runtime configuration (D1–D6).
---
## Exit criteria: from finding to change entry
**Covers:** exit-criteria paragraph (chunk lines 3–5)

> "Each prioritised finding is mapped to a concrete change entry; the associated post-change checks are defined and executed on the affected slices (D5, D4). Evaluator reliability is satisfactory. Where a change affects risk claims or controls, the safety case is updated with the new evidence and rationale (D5, D6)."

## EDDOps reference architecture (Section 6)
**Covers:** Section 6 intro and Fig. 9 (chunk lines 7–19, 62–74)

The architecture addresses RQ3 by analytically generalizing the MLR findings and cross-cutting evaluation drivers (D1–D6), complementing the Section 5 process model. Candidate components and control flows were iteratively checked against MLR themes and drivers and retained only when they accounted for recurrent patterns across sources. The backbone embeds lifecycle coverage (D1), a metric mix beyond aggregates (D2), a system-level anchor (D3), adaptive evaluation (D4), closed feedback loops (D5), and meaningful human oversight (D6) as first-class responsibilities. Unlike prior architectures that treat evaluation peripherally or as isolated validation stages, this one centers evaluation-as-control across the Supply Chain, Agent, and Operation layers (see Fig. 9: Agent Layer, Operation Layer, Supply Chain Layer with AgentOps Infrastructure, observability data, evaluators, test cases, safety cases, guardrails, memory).

## Design principles
**Covers:** three key principles (chunk lines 20–26, 65–66)

- Lifecycle integration (D1): evaluation spans pre-deployment and post-deployment, enabling continuous visibility and improvement.
- Evaluation as a driver of change (D5): findings instantiate bounded runtime adjustments and governed redevelopment, recorded as evidence-linked changes rather than static reports.
- System-anchored, adaptive, and overseen (D2, D3, D4, D6): mixed metrics with step-level signals, system-level anchoring, signal-triggered probes, and hybrid human/AI oversight.

## Supply Chain Layer (Section 6.1)
**Covers:** Section 6.1 (chunk lines 76–101)

- Plan and design: define user goals, governance constraints, high-level architecture, and derive the evaluation plan from Step 1 of the process model.
- Collect and generate data: prepare datasets for pinned baselines and slice-aware checks per the evaluation plan (Step 2), recording provenance and contamination/leakage screens.
- Build/Select and evaluate model: choose candidates, run initial checks (e.g., system cards, black-box tests) against planned metrics, noting limitations for system-level mitigation (Step 3).
- Build and Evaluate System: integrate model, tools, context, memory, guardrails; run offline system-level evaluations for trajectories, failure modes, safety arguments before live traffic (Step 3).
- Design/Dev. Artifacts repository aggregates versioned architecture descriptions, evaluation plans, seed test cases, draft safety cases (D2, D3, D5); Step 4 feeds offline/online results back so changes stay evidence-grounded.

## Agent Layer (Section 6.2)
**Covers:** Section 6.2 (chunk lines 103–130)

- Role: expose system-level evaluation surfaces and emit well-structured traces the Evaluation Backbone consumes (D2, D3, D5); boundaries drawn so reasoning, tool use, guardrails are observable and controllable.
- External environments (users, other agents, tools/APIs, knowledge bases) treated as explicit evaluation contexts (user cohort, tool family, knowledge source).
- Context Engine: aggregates environment and memory inputs, applies slice and run metadata tags.
- Reasoning & Planning: emits plan-level traces (identifiers, steps, tool intents) for step/trajectory-level evaluation and flaw localization.
- Workflow Execution: outputs execution traces (inputs, outputs, status, latency) targeting specific tools, paths, slices.
- Multi-layered Guardrails: safety/policy checks with logging and escalation hooks, enabling hybrid evaluation and human oversight.
- Memory: stores task and feedback context including evaluation-informed operational memories, explainable, auditable, rollback-capable.
- Operation Layer results feed back by adjusting prompts, routing, guardrail settings, memory policies within bounded limits (D4, D5, D6).

## Operation Layer (Section 6.3 opening)
**Covers:** Section 6.3 opening (chunk lines 132–137)

The center of continuous evaluation and adaptation: operationalizes the Evaluation Backbone and Control Loop (D1–D6) by connecting (i) offline results from the Supply Chain Layer, (ii) online observability signals, and (iii) governed change paths back to engineering and runtime configuration — making evaluation both the main source of evidence and the main driver of improvement.

**Covers:** Exit criteria and indicators for prioritised findings (plan.md); chunk 09-exit-criteria-indicators-each-prioritised-findin (Section 6 opening through §6.3 opening)
