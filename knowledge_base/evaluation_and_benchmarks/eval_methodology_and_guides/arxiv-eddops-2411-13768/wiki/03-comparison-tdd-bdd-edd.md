[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparison of TDD, BDD, and EDDOps
**In one sentence:** Canonical TDD and BDD assure pre-deployment correctness against static requirements with binary pass/fail tests, while EDDOps embeds continuous, adaptive evaluation across the entire lifecycle to handle under-specified, non-deterministic, post-deployment-adapting LLM agents.
## Key points
- Scope differs: TDD and BDD operate pre-deployment (offline) in canonical form, while EDDOps spans the entire lifecycle both offline and online.
- Requirements differ: TDD uses static explicit requirements, BDD uses stakeholder-defined scenarios, and EDDOps handles evolving context-driven requirements.
- Approach differs: TDD uses unit tests with binary assertions, BDD uses acceptance tests and scenario checks, and EDDOps uses continuous adaptive evaluation both online and offline.
- Feedback sources differ: TDD feedback comes from developers, BDD from stakeholders, and EDDOps from online/offline AI and human evaluators.
- Adaptability differs: low for TDD (manual test updates), moderate for BDD (scenario revisions), and high for EDDOps (evaluation-driven improvements).
- Validation focus differs: TDD targets code-level correctness, BDD targets behavior against scenarios, and EDDOps targets system-level performance and safety.
- Relative fit for LLM agents is rated lower for TDD, moderate for BDD, and higher for EDDOps.
- TDD/BDD under-serve LLM agents for four stated reasons: static requirements and executable oracles, binary assertions missing graded context-dependent outcomes, pre-deployment focus neglecting runtime drift, and limited support for emergent behaviors and qualitative factors such as reasoning coherence, safety, and fairness.
---
## Table 1: TDD vs BDD vs EDDOps
**Covers:** Table 1 comparison

| Aspect | TDD | BDD | EDDOps |
|---|---|---|---|
| Scope | Pre-deployment (offline)* | Pre-deployment (offline) | Entire lifecycle (offline and online) |
| Requirements | Static, explicit | Stakeholder-defined scenarios | Evolving, context-driven |
| Approach | Unit tests, binary assertions | Acceptance tests, scenario checks | Continuous and adaptive evaluation; both online and offline |
| Feedback Sources | Developers | Stakeholders | online/offline AI/human evaluators |
| Adaptability | Low (manual test updates) | Moderate (scenario revisions) | High (evaluation-driven improvements) |
| Validation Focus | Code-level correctness | Behavior against scenarios | System-level performance and safety |
| Relative Fit | Lower | Moderate | Higher |

Footnote, verbatim: "In canonical form. Tests may also run in CI/CD after deployment, but the methods are defined around pre-deployment validation."

## Positioning EDDOps relative to TDD/BDD (§2.3)
**Covers:** §2.3 Positioning EDDOps Relative to TDD/BDD

- TDD [46] and BDD [47, 48] are described as established methodologies for systems with relatively stable, well-defined specifications; TDD enforces a red–green–refactor cadence by writing automated tests before implementation, and BDD validates behavior through stakeholder-defined scenarios such as Given–When–Then.
- LLM agents differ because they pursue under-specified goals, produce non-deterministic outputs, and continue to adapt after deployment.
- EDDOps is defined as embedding continuous, adaptive, and actionable evaluation across design time and run time, grounded in evidence from the MLR.
- Verbatim: evaluation is "a first-class system function that spans design time, build time, and runtime operation, where evaluation is not a static leaderboard but a continuous source of evidence, both offline (for example, controlled tests, replay, and scaffolds) and online (for example, live clarification bursts, blocked actions, quarantined results, and drift flags), about where the agent is uncertain, brittle, or overstepping."
- EDDOps treats evaluation as first-class by (i) observing system-level behavior across pipelines and intermediate artifacts, (ii) using quantitative and qualitative signals from human and AI evaluators, and (iii) maintaining feedback loops and traceability so findings inform iterative refinement of workflows, policies, prompts, reasoning strategies, and tool integration.

**Covers:** §2.3–§3.2 as present in chunk 03-table-1-comparison-of-tdd-bdd
