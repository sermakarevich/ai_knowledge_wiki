[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Orchestrating Human-AI Software Delivery: Thesis, Platform, and Programs
**In one sentence:** Across three modernization programs and five delivery configurations, progressively more orchestrated human-AI delivery with Chiron was associated with shorter delivery times, lower downstream issue load, higher first-release coverage, and lower modeled staffing burden, supporting the thesis that the largest gains appear when AI is embedded in an orchestrated workflow rather than deployed only as an isolated coding assistant.
## Key points
- The study covers three modernization programs — COBOL banking migration (~30k LOC), large accounting modernization (~400k LOC), and .NET/Angular mortgage modernization (~30k LOC) — across five configurations: a traditional baseline plus platform versions V1–V4.
- Chiron is a team-level delivery platform coordinating humans and AI agents across four measured stages — analysis, planning, implementation, and validation — not a standalone coding assistant.
- Under baseline staffing assumptions, portfolio totals move from 36.0 to 9.3 summed project-weeks (baseline to V4); modeled raw effort falls from 1080.0 to 232.5 person-days; modeled senior-equivalent effort falls from 1080.0 to 139.5 SEE-days.
- Validation-stage issue load falls from 8.03 to 2.09 issues per 100 recorded tasks, while task-weighted first-release coverage rises from 77.0% to 90.5%.
- The trajectory is non-monotonic: V1 and V2 compress analysis and planning before downstream quality recovers, while V3 and V4 — adding acceptance-criteria validation, repository-native review, and hybrid human-agent execution — simultaneously improve speed, coverage, and issue load.
- The benchmark was assembled retrospectively from engineering records and practitioner recall, so observed outcomes (stage durations, task volumes, validation issues, first-release coverage) are separated from modeled outcomes (raw person-days and senior-equivalent effort under explicit staffing scenarios).
- Results are descriptive, not causal: single-organization, observational and retrospective, with no randomized estimate, no attribution to any single model/prompt/tool/feature, and no measurement of post-release reliability or total lifecycle cost.
---
## Abstract — field study and headline results
**Covers:** Abstract (p. 1)

Evidence on AI in software engineering leans toward individual task completion and repository-level issue solving, while team-level delivery evidence remains comparatively scarce. This paper reports a retrospective longitudinal field study of Chiron, which coordinates humans and AI agents across analysis, planning, implementation, and validation.

![Orchestrated agentic software delivery across analysis, planning, implementation, and validation stages, showing hybrid human–AI coordination](images/source-p2-1.png)

The benchmark covers:

- a COBOL banking migration (approximately 30k LOC)
- a large accounting modernization (approximately 400k LOC)
- a .NET/Angular mortgage modernization (approximately 30k LOC)
- observed across five delivery configurations: a traditional baseline and four successive platform versions (V1–V4)

The benchmark separates _observed_ outcomes (stage durations, task volumes, validation-stage issues, and first-release coverage) from _modeled_ outcomes (raw person-days and senior-equivalent effort under explicit staffing scenarios).

Headline portfolio changes from traditional baseline to V4 under baseline staffing assumptions:

| Outcome | Baseline | V4 |
|---|---|---|
| Summed project-weeks | 36.0 | 9.3 |
| Modeled raw effort (person-days) | 1080.0 | 232.5 |
| Modeled senior-equivalent effort (SEE-days) | 1080.0 | 139.5 |
| Validation-stage issues per 100 recorded tasks | 8.03 | 2.09 |
| Task-weighted first-release coverage | 77.0% | 90.5% |

Longitudinal pattern:

> "V1 and V2 compress analysis and planning before downstream quality recovers. V3 and V4 add acceptance-criteria validation, repository-native review, and hybrid human-agent execution, and those later configurations simultaneously improve delivery speed, coverage, and downstream issue load."

Interpretive caution and thesis:

> "Because the study is observational, retrospective, and confined to a single organization, the results should be interpreted descriptively rather than causally."

> "the largest gains from agentic software delivery appear when AI is embedded in an orchestrated workflow rather than deployed only as an isolated coding assistant."

## 1 Introduction — why study orchestration
**Covers:** §1 Introduction (p. 2)

Large language models have changed the economics of _local_ programming work, with reported faster completion, throughput changes, and heterogeneous gains across experience levels and settings — but productivity is multidimensional and should not be collapsed into a single proxy.

A modern program moves through technical understanding, planning, decomposition, implementation, verification, review, and release coordination. Much existing evidence focuses on individual task assistance or repository-level issue-resolution benchmarks such as SWE-bench and SWE-agent, leaving open:

> "_what_ _happens_ _when_ _agents_ _are_ _embedded_ _in_ _an_ _end-to-end_ _delivery_ _workflow_ _used_ _by_ _a_ _hybrid_ _human-AI_ _team?_"

The paper studies Chiron as it evolved from tool-centric agent use (V1) toward integrated orchestration across documentation, backlog generation, acceptance-criteria validation, repository-native review, and hybrid execution, covering three modernization programs and five delivery configurations. Unlike a controlled trial, it does not isolate a single component or model; it characterizes an evolving delivery system in practice.

Motivating literature:

- Project-level open-source evidence suggests AI assistance can improve output while increasing integration time, so team coordination costs need not move with individual productivity gains.
- Repository-level agent research points to scaffolding, interfaces, context management, and verification loops rather than raw model capability alone.
- Long-horizon agentic systems show decomposition and local error correction grow more important as workflow length grows.

Descriptive, systems-oriented contributions:

1. define a measurement framework that cleanly separates _observed_ _delivery_ _outcomes_ from _modeled_ _staffing_ _scenarios_;
2. report a retrospective longitudinal field study covering three real modernization programs and five delivery configurations; and
3. show that the largest improvements appear only after orchestration, acceptance-criteria validation, and repository-native review are added.

What the evidence does _not_ show:

> "It does not provide a randomized causal estimate. It does not identify the contribution of any single foundation model, prompt, tool, or workflow feature. It does not measure post-release reliability or total lifecycle cost."

What it does provide is a reconstructed industrial record showing progressively more orchestrated human-AI configurations associated with shorter delivery times, lower downstream issue load, higher first-release coverage, and lower modeled staffing burden within one organization.

## 2 Study context and research questions
**Covers:** §2–§2.4 (pp. 3–4)

### 2.1 System under study

> "Chiron is a team-level software delivery platform rather than a standalone coding assistant."

It supports repository ingestion, technology-stack and business-logic analysis, documentation synthesis, backlog generation, agent- and human-assigned execution, acceptance-criteria-based validation, pull-request generation, and repository-native review. The unit of interest is a delivery program from technical understanding to validated first release, not an isolated model completion.

### 2.2 Platform evolution

Versions are successive delivery configurations, not independent experimental treatments; later versions combine architectural maturation, workflow redesign, and organizational learning.

| Version | Dominant capabilities | Practical interpretation |
|---|---|---|
| V1 | Tool-centric agent usage for repository analysis, migration documentation, backlog generation, and autonomous task execution, with limited integrated validation or repository-native review | Earliest gains appear in analysis and planning, but downstream quality weakens |
| V2 | CLI-orchestrated delivery pipelines for context preparation, implementation, and validation | Architectural normalization yields only modest improvement over V1 |
| V3 | Shared web workspace, brainstorming interface, task board, automatic task pickup, and first-generation validation against task acceptance criteria | Implementation and validation improve sharply once orchestration becomes task-centric |
| V4 | Repository authentication, branch and PR workflows, code review, document ingestion, process monitoring, and hybrid human-agent execution | Best observed balance of speed, first-release coverage, and downstream issue load |

Conservative reading: V1 approximates _tool-centric_ AI use — engineers use agents for local analysis, documentation, and task execution without a unified lifecycle workflow. V2–V4 add coordination and repository integration. The V1-to-V4 comparison is therefore important because those versions share the same nominal staffing scenario while differing in orchestration maturity.

### 2.3 Benchmark programs

Three programs chosen because they differ in scale, technology mix, and legacy burden:

| Project | Approx. size | Modernization summary | Traditional baseline |
|---|---|---|---|
| Bank application | ~30k LOC | COBOL backend to Python, terminal frontend to Next.js, database migration to PostgreSQL | 10.0 weeks |
| ACAS accounting platform | ~400k LOC | Large legacy accounting modernization | 20.0 weeks |
| Mortgage application | ~30k LOC | .NET 3 to .NET 8, Angular to React, REST to GraphQL | 6.0 weeks |

The cases span classic legacy migration and modern-stack modernization, reducing the risk the pattern is unique to COBOL translation alone. They do _not_ constitute a representative sample of all software projects.

### 2.4 Research questions

- **RQ1.** How do measured delivery durations change across platform evolution and relative to the traditional baseline?
- **RQ2.** How do downstream validation outcomes and first-release coverage change across versions?
- **RQ3.** Under explicit staffing scenarios, how large are the implied reductions in raw and senior-equivalent effort?
- **RQ4.** Which parts of platform evolution are most plausibly associated with the largest observed gains?
