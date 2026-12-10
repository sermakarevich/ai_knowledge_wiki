> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Reversa: A Reverse Documentation Engineering Framework — Overview, Abstract and Introduction
**In one sentence:** Reversa is a multi-agent reverse documentation engineering framework that converts legacy software into traceable, confidence-marked operational specifications with explicit gaps to guide AI coding agents, instantiated in an exploratory COBOL-to-Go ATM migration.
## Key points
- Legacy knowledge is often implicit in code, data, configuration, and maintenance practices, so migration requires reconstructing what the system does, why, and what must not break.
- Reversa organizes specification recovery as a multi-agent pipeline: map the project surface, analyze modules, extract implicit rules, synthesize architecture, write unit-level specifications, and review generated claims.
- Three risk-reduction mechanisms are central: traceability between code and specification, explicit confidence marking, and preservation of gaps for human validation.
- The framework ships as a Node.js CLI that installs skills across multiple agent engines and uses a SHA-256 manifest to preserve modified files during update or uninstall.
- The exploratory ATM (COBOL to Go) case study produced 517 claims classified by an internal confidence index, 10 registered gaps, 53 Gherkin parity scenarios, and a reconstruction plan with 9 of 11 tasks completed at inventory time.
- Final parity validation and cutover were not completed in this study, and the paper explicitly does not claim broad empirical superiority.
- The proposed evaluation protocol uses metrics for coverage, traceability, confidence, utility, and cost.
---
## Paper identity
**Covers:** Title block, authorship, date; Abstract; Section 1 Introduction (pp. 1–2)

- Title: "Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents".
- Authors: Sanderson Oliveira de Macedo (Federal Institute of Goias – Brazil, sanderson.macedo@ifg.edu.br, ORCID 0000-0002-5255-596X) and Ronaldo Martins da Costa (Federal University of Goias – Brazil, ronaldocosta@ufg.br, ORCID 0000-0003-1892-9080).
- Date: May 18, 2026.
- Keywords: reverse documentation engineering; legacy systems; AI agents; operational specifications; traceability; software migration.

## Problem statement
**Covers:** Section 1 Introduction (pp. 1–2)

- Legacy systems concentrate "business rules, architectural decisions, operational exceptions, data conventions, and usage flows accumulated over years of maintenance, modernization, and evolution."
- Part of that knowledge appears in "function names, SQL queries, validations, comments, or configuration files"; another part "remains implicit in implementation patterns, change history, actual system use, or tacit knowledge."
- Therefore modifying, modernizing, replatforming, or migrating a legacy system's language requires reconstructing, "with some degree of confidence, what the system does, why it does it, and which behaviors must not be broken."
- The gap named in the chunk: "Without a systematic bridge between legacy systems without explicit specifications and agents that need operational contracts, AI-assisted maintenance automation tends to operate on incomplete context and implicit confidence."
- Language-model-based coding agents depend on "reliable context, correctness criteria, and behavioral contracts to modify real systems with lower risk."

## Proposed solution: Reversa defined
**Covers:** Abstract; Section 1 Introduction (pp. 1–2)

- The paper defines "_reverse_ _documentation_ _engineering_" as "the process of deriving, from an existing system, technical documentation and operational specifications that make behavior, architecture, domain rules, gaps, and confidence levels explicit."
- Reversa is described as "a reverse documentation engineering framework for converting legacy software into traceable operational specifications for AI agents."
- It is organized as "a multi-agent pipeline: a central orchestrator coordinates specialized agents to map the project surface, analyze modules, extract implicit rules, synthesize architecture, write unit-level specifications, and review generated claims."
- Verbatim scope statement: "The terminology is deliberate: 'reverse engineering' alone often evokes recovery of code or architecture from binaries; here, the goal is to transform an existing system into documentary contracts that guide AI-assisted maintenance, migration, and evolution."
- The expected result is "not only narrative documentation, but operational specifications that are traceable to code, marked by confidence levels, and accompanied by gaps that require human validation."
- Explicit non-claim: "Reversa is not presented as a replacement for human validation, nor as definitive empirical evidence of superiority over other approaches, but as a system framework, an evaluation protocol, and a first exploratory evidence point."

## Three core mechanisms
**Covers:** Abstract; Section 1 (pp. 1–2)

| Mechanism | What the chunk says |
|---|---|
| Traceability | Specifications are "traceable to code" via "traceability between code and specification" |
| Confidence marking | Generated claims carry "explicit confidence marking" / are "marked by confidence levels," including the "internal confidence index" used for the 517 claims |
| Gap preservation | "Preservation of gaps for human validation" — gaps "that require human validation" are kept explicit rather than filled with false certainty |

## Distribution and portability
**Covers:** Abstract; Section 1 contribution (iv)

- "The framework is distributed as a Node.js CLI, installs skills across multiple agent engines, and uses a SHA-256 manifest to preserve modified files during update or uninstall operations."
- Portability across coding-agent engines plus manifest-controlled installation/update is listed as contribution (iv) below.

## Five contributions
**Covers:** Section 1, p. 2

1. Operationally define reverse documentation engineering in the context of legacy systems and AI agents.
2. Present Reversa as a multi-agent framework for converting legacy code into traceable operational specifications.
3. Describe a confidence and gaps model for reducing the risk of generated documentation with false certainty.
4. Detail an architecture portable across coding-agent engines, with installation and update controlled by a manifest.
5. Propose an evaluation protocol and instantiate it in an exploratory COBOL–Go case study.

## Four research questions
**Covers:** Section 1, p. 2

- **RQ1:** "How can a multi-agent framework transform legacy code into operational specifications consumable by AI agents?"
- **RQ2:** "Which traceability and confidence mechanisms are needed to prevent agent-generated specifications from hiding uncertainty about legacy behavior?"
- **RQ3:** "How does the separation of agentic roles help cover distinct stages of understanding, synthesis, specification writing, and review?"
- **RQ4:** "What evaluation protocol can measure whether generated specifications are useful for AI-assisted maintenance, migration, or evolution?"

## Exploratory case study (as previewed in abstract/intro)
**Covers:** Abstract; Section 1 (p. 2)

| Item | Value stated in chunk |
|---|---|
| Task | Migrating an ATM from COBOL to Go (a Go reimplementation) |
| Claims produced | 517 claims classified by an internal confidence index |
| Registered gaps | 10 |
| Parity scenarios | 53 Gherkin parity scenarios |
| Reconstruction plan | 9 of 11 tasks completed at inventory time |
| Not completed | Final parity validation and cutover were not completed in this study |

## Paper roadmap
**Covers:** Section 1, closing paragraph (p. 2)

- "Section 2 discusses related work; Section 3 presents the framework; Section 4 describes the evaluation methodology; Section 5 reports the exploratory case study; Section 6 discusses implications; Section 7 presents threats to validity; and Section 8 concludes the paper."
