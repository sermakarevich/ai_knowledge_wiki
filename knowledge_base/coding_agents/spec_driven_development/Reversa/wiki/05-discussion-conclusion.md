> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Discussion, Threats to Validity, and Conclusion
**In one sentence:** Reversa is presented as a framework, evaluation protocol, and exploratory COBOL-to-Go case study for recovering traceable operational specifications as an engineering stage before agents act — not as conclusive proof of effectiveness, with explicit validity threats and a partial (9-of-11-tasks) reconstruction.
## Key points
- Reversa treats recovery of legacy context as a proper engineering stage, not an incidental instruction before asking an agent to modify the system, because agent utility depends on the quality of context received.
- Operational specifications for agents differ from human documentation: agents need actionable contracts — behaviors to preserve, supporting evidence, inferred rules, blocking gaps, and per-unit derived tasks — with traceability, confidence, and gaps so fragile inferences are not presented as facts.
- The six-role decomposition (Scout, Archaeologist, Detective, Architect, Writer, Reviewer) is justified as creating auditable checkpoints between mapping the surface, extracting rules, synthesizing architecture, writing specifications, and reviewing confidence, so an incorrect claim can be traced to the stage that introduced it.
- The COBOL-to-Go ATM study is framed as exploratory and partial: it classified claims by confidence, registered gaps, organized human decisions, and derived parity scenarios, yielding an operational basis for action rather than a static report — but final parity and cutover were not completed.
- Internal validity is limited because there was no controlled comparison against a single agent, conventional documentation tool, or no-specification execution, and the internal confidence index was computed from the pipeline's own classification, not an independent audit.
- External and conclusion validity are limited because the case was an educational simplified-banking ATM with a single stakeholder, no production use, no preexisting tests, and reduced COBOL scope, and the Go reconstruction was partial at inventory time with 9 of 11 tasks completed, Docker parity in progress, and cutover pending.
- The paper claims five contributions — defining reverse documentation engineering for legacy systems and AI agents, the Reversa multi-agent framework, the confidence-and-gaps model, a portable engine-agnostic architecture with `_reversa_sdd/` artifacts and SHA-256 manifest-based preservation, and the evaluation protocol plus exploratory case — with next steps being more case studies, expert review, baseline comparisons, and downstream-task utility measurement.
---
## 6 Discussion
**Covers:** Section 6 Discussion (p. 12)

Reversa starts from the observation that coding agents can operate on real repositories but their utility depends on the quality of context they receive, which in legacy systems is rarely available as an explicit specification.

The claimed contribution is to treat recovery of this context as a proper engineering stage:

> "The contribution of Reversa is to treat recovery of this context as a proper engineering stage, not as an incidental instruction before asking an agent to modify the system."

Traditional documentation vs. operational specification:

| Human-oriented documentation | Operational specification for agents |
|---|---|
| Can be narrative, selective, or pedagogical | Needs actionable contracts: behaviors to preserve, evidence supporting claims, inferred rules, gaps blocking safe implementation, tasks derived from each analyzed unit |
| Fluent text comfortable for human reading | Must not present fragile inferences as facts; emphasizes traceability, confidence, and gaps |

On multi-agent decomposition:

> "The multi-agent decomposition in Reversa does not claim that multiple agents are always superior to a single agent."

The stated reason for separating Scout, Archaeologist, Detective, Architect, Writer, and Reviewer is to create checkpoints between different tasks — mapping the surface, extracting rules, synthesizing architecture, writing specifications, and reviewing confidence — making the process more auditable because an incorrect claim can be traced to the stage in which it was introduced.

On the COBOL-to-Go ATM study: the pipeline did not only produce narrative documentation; it classified claims by confidence, registered gaps, organized human decisions, and derived parity scenarios. The case is described as "exploratory and partial," showing that the main output is "an operational basis for acting on the legacy system, not a static report separated from migration."

Scope disclaimer:

> "The paper should be read as the presentation of a framework, an evaluation protocol, and an exploratory case study, not as a conclusive demonstration of effectiveness."

Artifact quality is said to depend on agents, prompts, the chosen engine, the analyzed project, and evidence availability; projects with highly dynamic code, database-hidden rules, or production-dependent behavior may need additional instruments. Reversa "does not remove these difficulties; it offers a way to make them visible, traceable, and treatable."

## 7 Threats to Validity
**Covers:** Section 7 Threats to Validity

The section is framed as central to interpreting results because the paper presents a framework with a first exploratory instantiation.

- **Internal validity.** No controlled comparison against a single agent, a conventional documentation tool, or execution without prior specifications; therefore the observed progress cannot be isolated to Reversa vs. stakeholder knowledge, domain simplicity, or human migration decisions. The internal confidence index was computed from the pipeline's own classification, not by an independent audit.
- **Construct validity.** Confidence distribution, gaps, and completed tasks capture operational properties of artifacts but do not directly measure factual accuracy, utility for agents, or final migration success. Expert precision and downstream-task utility were proposed as protocol metrics but "have not yet been measured in a controlled way."
- **External validity.** The case was an educational system in a simplified banking domain with a single stakeholder, no production use, no preexisting tests, and reduced COBOL module scope; results "should not be generalized automatically" to industrial legacy systems, regulated domains, larger teams, production-dependent behavior, or complex external integrations.
- **Conclusion validity.** Exact inventory status at reporting time:

| Status item | Value |
|---|---|
| Go reconstruction tasks completed | 9 of 11 |
| Parity with Docker | in progress |
| Cutover | pending |

Consequence stated: the study supports "only exploratory evidence of plausibility and process structuring, not conclusive evidence of final parity, cost reduction, improved agent performance, or superiority over alternatives."

## 8 Conclusion
**Covers:** Section 8 Conclusion (p. 13)

Problem restated: legacy systems concentrate operational knowledge that rarely exists as explicit specification, while coding agents depend on context, correctness criteria, and behavioral contracts — creating a practical gap requiring traceable, reviewable recovery of operational knowledge before automating changes.

What was presented: Reversa, a reverse documentation engineering framework combining an installable CLI, multiple-agent-engine support, specialized agentic teams, artifacts under `_reversa_sdd/`, SHA-256 manifest-based preservation, and an explicit model of confidence, inference, and gaps; plus an exploratory ATM COBOL-to-Go case study producing specifications, gaps, a confidence report, parity scenarios, and a reconstruction plan, with final parity and cutover not completed.

Central contribution restated:

> "The central contribution is not to generate more documentation, but to reposition recovered documentation as an operational contract for agents that will act on the system."

Five contributions claimed:

1. Define reverse documentation engineering in the context of legacy systems and AI agents.
2. Describe Reversa as a multi-agent framework for converting existing code into operational specifications.
3. Present a confidence and gaps model to prevent fragile inferences from being treated as facts.
4. Detail a portable cross-engine architecture that preserves the legacy project.
5. Propose an evaluation protocol and instantiate it in an exploratory COBOL–Go case study.

Main limitation: absence of broad empirical validation — Reversa "should be interpreted as a framework with first exploratory evidence, not as conclusive evidence of superiority over alternative approaches."

Next steps listed: additional legacy case studies; expert evaluation of artifacts; comparison against single-agent and conventional-documentation baselines; measuring utility in downstream tasks; refining coverage, traceability, confidence, and cost metrics.

Future work direction: extend to legacy projects across domains, languages, and documentation levels, including auditable artifact packages, independent artifact review, controlled baseline comparison, coding-agent downstream tasks, and cost analysis of maintaining specifications over new changes — aiming to turn the proposal into systematic evidence on reverse documentation engineering for AI-agent-assisted maintenance, migration, and evolution.

## Generative AI Use Statement
**Covers:** Generative AI Use Statement

The author states they conducted the research and wrote the manuscript, but used Grammarly tools for textual agreement and OpenAI/Codex for text structuring and translation into English, then reviewed and edited the content and takes full responsibility for it.
