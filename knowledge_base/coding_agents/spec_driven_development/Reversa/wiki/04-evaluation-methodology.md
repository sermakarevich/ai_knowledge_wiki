> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Evaluation Methodology
**In one sentence:** The paper defines a five-stage, seven-metric evaluation protocol for traceability, reliability, and agent utility of Reversa specifications, instantiated only as an exploratory ATM COBOL-to-Go case study observing plausibility and traceability while controlled baselines and utility measurements remain future work.
## Key points
- The protocol has five stages: record initial project state, install Reversa with `npx reversa install`, run the Discovery team to `_reversa_sdd/`, review `confidence-report.md`, `questions.md`, `gaps.md` and traceability matrices, then evaluate by human inspection and downstream coding-agent tasks where possible.
- Seven candidate metrics are proposed — file coverage, unit coverage, traceability density, confidence distribution, blocking gaps, expert precision, and agent utility — of which only the first five were observed or measured in the ATM study.
- The unit of analysis is the legacy project submitted to Reversa, with internal units varying by granularity; in this version it is a COBOL ATM and the internal units are the modules in the parity scope.
- The ATM case classified 517 active-scope claims (490 confirmed, 24 inferred, 3 gaps) for an internal confidence index of 97.1% under the rule confirmed = 1.0, inferred = 0.5, explicitly not factual precision because there was no external audit.
- Ten project-level gaps were registered (3 critical, 3 moderate, 2 cosmetic, 2 out of scope), with 5 resolved by documented human decision, 3 kept residual, and 2 excluded from parity scope.
- Discovery (May 4–7, 2026) produced inventory through confidence report, migration produced briefing through coding handoff, and reconstruction yielded 53 Gherkin parity scenarios across login, balance, withdrawal, deposit, transfer, statement, formatting, and keyboard masking, with 9 of 11 migration tasks completed.
- The three baselines are (i) a single repository-documentation prompt without role decomposition, (ii) a generic coding agent without prior specifications, and (iii) a conventional documentation or static-analysis tool; Reversa is to be compared "by utility, traceability, explicit uncertainty, and capacity to guide subsequent actions," not text volume.
---
## 4 Evaluation protocol
**Covers:** Section 4

This section defines how to evaluate whether operational specifications from reverse documentation engineering are "traceable, reliable, and potentially useful to support AI-assisted maintenance, migration, and evolution."

The protocol is informed by prior evaluations of specification generation, repository-level code tasks, and agentic software-engineering systems [37, 18, 15, 38, 19], and in this version is instantiated only in the exploratory case study in Section 5, which "observes initial plausibility and traceability; controlled comparisons with baselines and direct measurements of utility remain future work."

### Five stages

1. Record the initial state: language, dependencies, existing documentation, presence of tests, and analyzed version.
2. Install Reversa with `npx reversa install`, selecting engines, agent teams, and output configuration.
3. Execute the Discovery team until the main artifacts are generated in `_reversa_sdd/`.
4. Review confidence and gaps, collecting `confidence-report.md`, `questions.md`, `gaps.md`, and traceability matrices when available.
5. Evaluate the artifacts through human inspection and, when possible, through downstream tasks executed by coding agents.

### Candidate metrics (Table 3)

| Metric | Description | Expected interpretation | In the ATM case |
|---|---|---|---|
| File coverage | Proportion of relevant files associated with some specification. | Measures extraction reach, but does not guarantee quality without audit. | Observed by inventory. |
| Unit coverage | Proportion of modules, endpoints, screens, or entities with their own specifications. | Indicates alignment between system organization and chosen granularity. | Observed by module. |
| Traceability density | Average number of evidence references per requirement, rule, or task. | Suggests auditability when the evidence is pertinent. | Observed qualitatively. |
| Confidence distribution | Proportion of confirmed claims, inferred claims, and gaps. | Exposes internal certainty classification; does not measure factual accuracy without audit. | Measured. |
| Blocking gaps | Number of gaps that prevent safe reimplementation, migration, or maintenance. | Helps prioritize human validation before downstream tasks. | Measured. |
| Expert precision | Percentage of claims accepted by independent human reviewers. | Measures substantive quality of the specifications. | Not measured. |
| Agent utility | Performance difference between agents with and without Reversa specifications. | Evaluates support for AI-assisted maintenance, migration, or evolution. | Not measured in a controlled way. |

Table 3: Candidate metrics for evaluating operational specifications generated by Reversa and observation status in the ATM study.

### Cost, audit package, and baselines

In addition to these metrics, operational cost should be recorded: execution time, number of human interactions, quantity of generated questions, artifact size, traceability maintenance effort, and review effort. The rationale given is: "A specification that is useful but too expensive to maintain may not be viable in real teams, especially because traceability itself introduces both benefits and maintenance costs [30]."

Each case study should produce a minimal auditable artifact package: project identifier, analyzed version, Reversa configuration, engines and teams used, main artifacts under `_reversa_sdd/`, confidence and gap reports, relevant instructions, parity scenarios when they exist, and a downstream task plan. When human intervention occurs, the package should also record decisions made, answered questions, and gaps removed from scope.

The most relevant baselines are: (i) a single repository documentation prompt, without role decomposition; (ii) a generic coding agent operating without prior specifications; and (iii) a conventional documentation or static-analysis tool, when applicable. Verbatim comparison rule:

> "Reversa should not be compared by text volume, but by utility, traceability, explicit uncertainty, and capacity to guide subsequent actions."

The paper notes that in the ATM case the authors "recorded the transformation of artifacts into a reconstruction plan and parity tests, but we have not yet executed a controlled comparison with a single agent or an independent factual-precision review."

## 5 Exploratory case study setup (as included in this chunk)
**Covers:** Section 5 through Section 5.4

The study migrates an ATM system written in COBOL to a Go reimplementation. Its objective "is not to demonstrate statistical generalization, but to observe whether Reversa can produce traceable artifacts, explicit gaps, and operational inputs capable of structuring a controlled reconstruction," conducted in an educational project with a single stakeholder and no production use.

### 5.1 Legacy characterization (Table 4)

The legacy system, called `banco-atm`, implements basic automated teller machine operations in GnuCOBOL. The active parity scope includes five modules: `MENU`, `CONTA`, `EXTRATO`, `UTIL`, and `kbdread`. Two components were excluded from parity: `ADD-CLIENTE`, because it is a technical operation outside the ATM domain, and `x25-communication`, because it exists as a specification without a corresponding implementation. The original persistence uses `.DAT` files; no automated tests, CI/CD, or Docker setup existed.

| Aspect | Observed value |
|---|---|
| Domain | Single-user, single-process ATM for basic checking-account operations. |
| Languages | COBOL, with a C helper for unbuffered keyboard reading. |
| Modules in scope | `MENU`, `CONTA`, `EXTRATO`, `UTIL`, and `kbdread`. |
| Persistence | Indexed and sequential `.DAT` files. |
| Preexisting tests | No automated tests found. |
| Target system | Go reimplementation with SQLite and Gherkin parity tests. |

Table 4: Summary characterization of the COBOL-to-Go ATM case study.

### 5.2 Pipeline execution

The Reversa pipeline was executed between May 4 and May 7, 2026. The discovery stage produced artifacts such as inventory, code analysis, architecture, domain model, state machines, dependencies, questions, gaps, and confidence report. The migration stage produced a briefing, paradigm and topology decisions, target business rules, migration strategy, risk register, cutover plan, target architecture, domain model, data model, data migration plan, parity specifications, Gherkin tests, and coding handoff.

![Instantiation of the Reversa pipeline in the ATM case study](images/source-p11-1.png)

Figure 3: "Instantiation of the Reversa pipeline in the ATM case study. The COBOL legacy system feeds discovery, the artifacts in `_reversa_sdd/` guide migration, and the parity specifications guide the Go reconstruction."

The most important intermediate result stated is "the transition from a system without tests to a set of specification artifacts and 53 Gherkin parity scenarios, distributed across login, balance, withdrawal, deposit, transfer, statement, monetary formatting, and keyboard masking," acting "as a bridge between reverse documentation and executable reconstruction."

### 5.3 Confidence, gaps, and reconstruction (Tables 5–7)

The confidence report classified 517 claims in the active scope: 490 confirmed, 24 inferred, and 3 gaps. With confirmed claims worth 1.0 and inferred claims worth 0.5, the calculated internal confidence index was 97.1%. The paper cautions: "This index summarizes the classification assigned by the pipeline and should not be interpreted as factual precision, because there was no external audit of the claims."

| Spec | Confirmed | Inferred | Gap | Index |
|---|---|---|---|---|
| `menu` | 32 | 1 | 0 | 98.5% |
| `conta` | 129 | 6 | 0 | 97.8% |
| `extrato` | 124 | 9 | 1 | 95.9% |
| `util` | 115 | 4 | 2 | 96.7% |
| `kbdread` | 90 | 4 | 0 | 97.9% |
| Active total | 490 | 24 | 3 | 97.1% |

Table 5: Distribution of the internal confidence index for claims in the active scope of the case study.

In addition to claim-level gaps, the process registered 10 project gaps: 3 critical, 3 moderate, 2 cosmetic, and 2 out of scope. Five critical or moderate gaps were resolved by documented human decision; three remained residual; and two were removed from the parity scope.

| Gap class | Quantity | Treatment in the study |
|---|---|---|
| Critical | 3 | Resolved by documented human decision. |
| Moderate | 3 | Two resolved; one kept as residual. |
| Cosmetic | 2 | Kept as low-severity residuals. |
| Out of scope | 2 | Excluded from the parity scope. |
| Total | 10 | 5 resolved, 3 residual, and 2 out of scope. |

Table 6: Gaps registered in the case study by severity and treatment.

In reconstruction, the migration plan was organized into 11 tasks. At inventory time, 9 were completed, the Docker parity task was in progress, and the final cutover stage remained pending.

| Task group | Status | Produced evidence |
|---|---|---|
| Bootstrap, utilities, keyboard, repository, statement, account, logger, menu, and CLI entry modules. | 9 completed | Go packages, SQLite, entry point, and domain modules. |
| Parity with Docker and cross-execution | In progress | 53 Gherkin scenarios and Parallel Run strategy. |
| Cutover, final validation, and Go release | Pending | Cutover plan and technical handoff. |

Table 7: Summary status of reconstruction tasks at inventory time.

The paper notes this "partial execution prevents strong conclusions about final migration success, but shows that the generated artifacts structured a Go implementation sequence with packages, SQLite persistence, entry points, parity tests, and technical handoff."

### 5.4 Case interpretation

Three preliminary observations are given: first, Reversa decomposed a legacy system without tests into verifiable artifacts of domain, architecture, gaps, confidence, and parity; second, confidence marking separated confirmed behavior from inference and absence of evidence; third, the migration stage reused reverse documentation to produce a plan, architectural decisions, and executable scenarios.

Caveat stated verbatim in sense: the case has only one system, a simple domain, a single stakeholder, and an educational COBOL-to-Go migration, with "no controlled comparison against a single agent, a conventional documentation tool, or execution without specifications," so "the case reinforces the plausibility of the framework and exemplifies its metrics, but does not replace the comparative studies proposed in Section 4."
