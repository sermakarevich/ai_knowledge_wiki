> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Cases: Benchmark, Expert-Curated, Offline/Online Evaluation and Improvement
**In one sentence:** For every benchmark, expert-curated, or synthetic case the process defines a step-level oracle, run mode, provenance, and slice tags feeding a versioned catalog, which Steps 3–4 then execute through complementary offline and online evaluations and convert into bounded runtime or governed offline improvements.
## Key points
- Each case (benchmark, expert-curated, or synthetic) gets a step-level oracle (pass, fail, or graded) for pipeline artifacts such as prompts, plans, retrieved knowledge, and tool outputs.
- Each case is assigned a run mode — offline baseline, online periodic, or signal-triggered probe — plus recorded provenance (origin and version) and optional Step 1 taxonomy slice tags.
- The catalog outputs are a versioned test catalog, a risk-prioritized comprehensive test suite combining pinned regression baselines with domain-specific and synthetic cases, and a tailored set of benchmarks and frameworks.
- Offline evaluation measures end-to-end outcomes with ground-truth metrics (task success, exactness, numerical correctness) to set baselines, while online evaluation uses operational proxies (completion/abandonment, escalation rate, satisfaction, latency, unit cost) under shadow, canary, and staged-expansion controls with feature flags and kill-switch.
- Intermediate artifacts (prompts, plans, retrieved knowledge, tool outputs) are checked for logical consistency and alignment using derived checks on future states — postconditions, invariants, metamorphic relations, schema validators — run in replay offline and as lightweight validators/monitors online.
- AI judges may be used for scale, complemented by human review for ambiguity, stakes, or low-confidence signals, with assessor-health indicators (uncertainty/dispersion summaries, consistency checks) recorded per slice.
- Step 4 translates evidence into change confined to underperforming slices, prioritizing the smallest effective change (e.g., prompt or routing adjustment before architectural or model change), with all changes versioned, auditable, and traceably linked to findings.
---
## Step 2 tail: per-case definition and test catalog
**Covers:** Evaluation case types: benchmark vs expert-curated cases — per-case oracle, run mode, provenance; Key Outputs; Exit criteria

> "For each case (benchmark, expert curated, or synthetic), define a step level oracle (pass, fail, or graded) for the relevant pipeline artifacts (e.g., prompts, plans, retrieved knowledge, tool outputs), assign a run mode (offline baseline, online periodic, or signal triggered probe), record provenance (origin and version), and optionally tag slices using the Step 1 taxonomy."

Key Outputs from the chunk:

| Output | Content (verbatim) |
|---|---|
| Versioned Test Catalog | "Identifiers, origins (benchmark, expert, synthetic), slice tags, oracle definitions, run modes and cadence, and version history for traceability and audit." |
| Comprehensive Test Suite | "Risk prioritized coverage that combines pinned regression baselines with domain specific and synthetic cases, exercising both end-to-end outcomes and intermediate artifacts." |
| Selected Benchmarks and Frameworks | "A tailored set of benchmarks and tooling that supports repeatable execution, step level inspection, online monitoring, evaluator plugins (AI and human), slice tagging, and privacy-safe export." |

Exit criteria (indicators) from the chunk:
- "Pinned regression baselines are defined and documented; the chosen framework supports automated execution, step level logging, slice tagging, online monitoring, evaluator plugins, and privacy-safe export;"
- "the suite includes at least one tool or workflow path per critical capability (D3); step level oracles and logging are defined for selected cases (D2); targeted adaptive probes are specified for top risk slices with triggers and cadence (D4);"
- "each case has provenance, slice tags, and an assigned run mode with contamination checks where feasible and a documented leakage policy (train/test/source overlap screening and disclosure) (D2, D4)."

## Step 3: Conduct Offline and Online Evaluations (D1, D2, D3, D4, D6)
**Covers:** Evaluation case types: benchmark vs expert-curated cases — §5.3 lifecycle coverage, metric mix, system-level anchor, adaptive evaluation, human oversight

This step "operationalizes lifecycle coverage (D1), a metric mix beyond aggregates (D2), a system level anchor (D3), adaptive evaluation (D4), and meaningful human oversight (D6)" combining "controlled offline evaluation with real-world online evaluation." "Offline runs verify that the agent meets baseline standards under controlled conditions. Online runs provide continuous performance and safety monitoring in production-like settings under evolving demands."

A "slice denotes a coherent subgroup (e.g., task type, user cohort, operating conditions, or difficulty/uncertainty band) used for targeted analysis and reporting."

Key Inputs:
- "Identified Benchmarks: From Step 2, used as pinned baselines for initial capability checks and regression detection, and to inform targeted test case generation."
- "Test Cases: From Step 2, providing routine and edge scenarios that assess both end-to-end outcomes and intermediate artifacts."
- "Evaluation Frameworks: Execution environment selected in Step 2 that can run cases at scale, capture execution trajectories (ordered states/actions/tool I/O with timestamps) with slice tags, and support AI and human evaluators across offline and online contexts."

Process Steps:
1. "Evaluate final results. Measure end-to-end outcomes, noting that measures differ by context. Offline, teams rely on ground-truth metrics (e.g., task success, exactness, numerical correctness) to establish comparable baselines under controlled conditions; these do not by themselves localize decision faults [31, 73]. Online, full ground truth is uncommon, so operational proxies are common (e.g., task completion/abandonment, human escalation rate, user satisfaction, latency, unit cost)."
2. Online release controls: "shadow evaluation (0% user-visible), canary rollout to a small traffic share, and staged expansion only when probe and SLO checks pass. Feature flags and a kill-switch enable immediate rollback if anomalies or policy violations are detected. Sampling rates, cost/latency budgets, and per-slice minima are enforced by policy from Step 1."
3. "Evaluate intermediate pipelines and artifacts. Inspect prompts and intermediate results, and analyze execution artifacts such as plans [74], retrieved knowledge [66], and tool outputs [75] to check logical consistency, coherence, and alignment, helping prevent error propagation into final outputs [35]." Concretely, "apply derived checks to future states (the next observed state after an action), e.g., postconditions, invariants, metamorphic relations, and schema validators. Offline, these checks run in replay to localize faults inside trajectories; online, lightweight validators and monitors raise slice-level probes when thresholds or disagreement signals are crossed."
4. "Teams may use AI judges for scale [56, 76], complemented by human review where ambiguity, stakes, or low-confidence signals warrant it [77]. When AI judges are used, basic assessor-health indicators (uncertainty/dispersion summaries; simple consistency checks) are recorded per slice before decisions are acted upon."

Outputs:
- "Offline Evaluations: Baseline metrics, error analyses, and pass/fail summaries from controlled scenarios for regression tracking; post-mortem scoring of captured trajectories with defect localization (enabled by trajectory capture)."
- "Online Evaluations: Real-world measures including user impact, adaptive responses, and behavioral patterns under operational variability; per-slice anomaly flags; and inline validator results over future states (e.g., 'no error banner,' schema invariants) attached to trajectories for later replay and analysis. These same validators can gate the distillation of procedural/strategic/tool memories at test time [14]."
- "Actionable Feedback: Synthesized findings (affected slices, exemplar trajectories, proposed probes) that populate tickets or change requests for Step 4."

Exit Criteria (Indicators): "Results are labeled as offline or online and include slice identifiers and full provenance (D1, D2, D3). Minimum per-slice samples for the reporting window are met (D2). Anomaly signals trigger probes within target latency and outcomes are logged (D4). The evaluator policy is applied with recorded escalation decisions (D6)."

## Step 4: Analyze and Improve (D5; enables D1–D4, D6)
**Covers:** Evaluation case types: benchmark vs expert-curated cases — §5.4 translating evaluation evidence into bounded runtime and governed offline change (partial, chunk cuts off mid-outputs)

"This step translates evaluation evidence into change (D5), allowing the agent to learn from its own past experience [38, 40]." It applies "targeted improvements through (i) bounded, policy-approved runtime adjustments and (ii) governed offline redevelopment, ensuring human oversight and traceability are preserved (D6)." "By targeted, actions are confined to the specific subset of cases that underperformed, hereafter a slice (a coherent subgroup defined by task type, user cohort, operating conditions, or difficulty/uncertainty band) [38]." "The smallest effective change is prioritized—the least intrusive intervention expected to resolve the observed failure (for example, a prompt or routing adjustment before architectural or model modification)." "All changes are versioned, auditable, and traceably linked to their originating findings."

Key Inputs:
- "System-level evaluation results (from Step 3): Offline (controlled) and online (operational) findings, which may be disaggregated by slice and labeled with slice identifiers (e.g., task type, user group, difficulty, uncertainty band) [78]. Results may include quantitative metrics and qualitative notes that surface baseline gaps, emergent behaviors, and user-visible issues, together with evaluator-health metadata (e.g., agreement rates, uncertainty/confidence) to help avoid acting on noisy aggregates."
- "Model evaluation results: Although the focus is system-level, vendor reports and public benchmarks can reveal model tendencies; these can inform system-level mitigations (e.g., guardrails, prompts/policies, routing) and, where justified, model changes."

Runtime (online) improvements — bounded adjustments under pre-set limits with logging for auditability and rollback:
- "selecting or minimally adjusting a prompt/profile for a specific intent that appears to fail under time pressure;"
- "serving conditional in-context examples when an intent detector matches the failing pattern;"
- "altering routing or policy for the slice (e.g., directing scheduling requests to a stronger toolchain; tightening retry/backoff);"
- "modifying guardrail thresholds for a sensitive domain cohort; or writing evaluation-gated operational memories (procedural/strategic/tool) for the affected intent [14]."
- "updating tool configuration (e.g., shorter timeouts or safer fallbacks when an upstream API drifts)."

Redevelopment (offline) improvements — governed design changes verified offline:
- "Refining architecture/specification. Strengthening planning scaffolds, retrieval/data paths, and tool contracts; tightening acceptance criteria where evaluations reveal ambiguity [79]. For example, adding precondition checks before invoking destructive tools or reconfiguring retrieval filters for date-sensitive queries."
- "Updating the model (when justified). If deficits are attributable to model capability, considering targeted fine-tuning/retraining with selected previous evaluation results [40] or selecting a better-suited model [80, 81]; pairing any model change with system-level mitigations (e.g., post-generation verification) to maintain holistic reliability."
- "After redevelopment, re-run the relevant offline evaluations on the same slices to confirm the intended deltas; pooled aggregates can mislead. For online adaptation (updates during live interaction), rely on continuous inline validation with guardrails (e.g., allow memory writes only after a checklist pass) to prevent 'misevolution' [82]."

Outputs (as far as the chunk extends):
- "Safety cases: Updated safety cases that link changes to risk claims and controls with slice-level evidence [37]."
- "Refined agent architecture: Documented modifications to components and specifications aligned with observed gaps and operational goals."
- "Updated LLM (if applicable): Fine-tuned, retrained, or newly selected models, with stated limitations and associated mitigations."
- "Refined pipelines/artifacts: Adjusted prompts, policies, tools, workflows, memory artifacts, and, where appropriate, conditional in-context example sets addressing the failing intents."
