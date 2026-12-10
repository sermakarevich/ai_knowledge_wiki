[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# From Prompt to Process: Overview and Introduction
**In one sentence:** AI coding tools have become process-organizing frameworks rather than autocomplete assistants, so this paper proposes a six-dimension process taxonomy with a scoring rubric and applies it to six high-traction frameworks plus one out-of-sample case to show convergence on persistent artifacts and review alongside a structural trade-off between process depth and portability.
## Key points
- AI assistance shifted from autocomplete and pointwise code generation to CLI agents (Claude Code, OpenAI Codex CLI, Gemini CLI) running an agentic loop of plan, edit, run commands/tests, read results, and iterate as an autonomous session over the repository.
- A framework is defined as a structured set of artifacts, commands, roles, templates, workflows, or policies that runs over the agent to organize context collection, decision recording, agent roles, human review timing, and remaining evidence.
- Six frameworks were selected by directed search of primary sources with a functional inclusion criterion and traction measurement: GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty, and Reversa, plus Spec-Flow as an out-of-sample test.
- The central contribution is a six-dimension process taxonomy — specification, context, roles, execution, validation, and portability — with a scoring rubric intended as a replicable instrument rather than only a descriptive vocabulary.
- The central result is convergence among process-adopting frameworks away from the isolated prompt toward persistent artifacts, work contracts, traceability, and human review, combined with the finding that no framework strongly covers all six dimensions.
- The paper identifies a structural trade-off between process depth and portability across agents, plus recurring risks: specification-code drift, excessive trust in generated artifacts, fragility of community extensions, platform dependence, and lack of whole-process benchmarks.
---
## Abstract
**Covers:** Title, author, abstract (p. 1)

AI tools for programming "are no longer just autocomplete or chat assistants: they organize themselves as development frameworks, with process, roles, artifacts and verification."

Recent surveys map agents and LLMs for software engineering, but the paper claims "a study centered on the operational frameworks that turn these capabilities into process is missing."

Selection and coverage:

| Item | Detail from chunk |
| --- | --- |
| Search method | Directed search of primary sources, with functional inclusion criterion and traction measurement |
| Six selected frameworks | GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty, Reversa |
| Paths taken | Spec-driven development in full and lightweight variants; agent-driven agile planning; context engineering over the agent; worktree isolation and review; recovery of operational specifications from legacy systems |
| Out-of-sample case | Spec-Flow |
| Taxonomy dimensions | Specification, context, roles, execution, validation, portability, plus a scoring rubric |

Two results are highlighted:

> "Among frameworks that already adopt some process there is convergence: the isolated prompt loses centrality, and persistent artifacts, work contracts, traceability and human review become mechanisms that reduce ambiguity and coordinate agents."

> "And no framework strongly covers all six dimensions, exposing a structural trade-off between process depth and portability across agents."

Recurring risks listed: drift between specification and code, excessive trust in generated artifacts, fragility of community extensions, platform dependence, and lack of benchmarks for the complete process.

The abstract closes with a research agenda for empirical evaluation focused on intermediate-quality metrics, context governance, installation security, and reproducibility.

**Keywords:** AI software development; AI agents; specification; software engineering; agentic frameworks; comparative study of frameworks.

## 1 Introduction — from isolated prompt to autonomous session
**Covers:** Section 1 Introduction (pp. 1–2)

Software development is framed as advancing "through leaps in abstraction and automation," from high-level languages, IDEs, version control, automated testing, and continuous integration to language models continuing the trajectory.

The shift is from autocomplete and pointwise generation "supporting the programmer without changing how the work is organized" to command-line development agents — Claude Code, OpenAI Codex CLI, and Gemini CLI — that:

1. Receive an objective
2. Plan
3. Edit files
4. Run commands and tests
5. Read the result
6. Iterate until done

The claim is that "[t]he unit of interaction is no longer the isolated prompt; it becomes an autonomous session over the repository." However, "[t]he agent alone does not guarantee process," and without specification, traceability, defined roles, and validation, the session "reproduces, at a larger scale, the problems of pointwise interaction: lost context, unrecorded decisions, difficult review."

Recent examples cited:

- BMAD Method organizes planning, architecture, and implementation into phases and specialized agents.
- GitHub Spec Kit operationalizes Spec-Driven Development and treats specifications as the central artifact feeding plans, tasks, and implementation.
- Reversa starts from legacy software and uses reverse documentation engineering to produce operational specifications for agent consumption.

## Why counting agents, commands, or stars is insufficient
**Covers:** Section 1, comparison gap (p. 2)

The chunk states there is "no consensus on how to compare these frameworks" because they differ in kind — methodologies, toolkits, community extensions — and in starting point: product and requirements, legacy code, or commands and workflows over the agent.

Recent surveys organized software agents by tasks, benchmarks, and internal components, while practical guides compare Spec-Driven Development tools by market criteria. The paper argues:

> "But comparing by number of agents, number of commands or repository stars is not enough: none of this captures the function each mechanism plays in the engineering process."

Its stated hypothesis:

> "The central value of these frameworks lies less in automating the writing of code and more in how they structure the cognitive and operational work around the agent."

The guiding question therefore changes from "which model writes better code?" to "which process lets humans and agents keep context, traceability and control over changes?", returning to classic software-engineering concerns: specification, traceability, architecture, review, validation, and maintenance.

## Research questions
**Covers:** Section 1, RQ1–RQ4 (p. 2)

- **RQ1:** Which architectural dimensions distinguish frameworks supporting AI software development?
- **RQ2:** Which frameworks that help users of development agents to develop software with AI can be identified by a directed search of primary sources and recent grey literature?
- **RQ3:** Which risks and gaps remain when these frameworks are used in real projects?
- **RQ4:** Which research agenda can support empirical evaluation, comparison and governance of these frameworks?

## Four contributions
**Covers:** Section 1, contributions (p. 2)

1. A six-dimension process taxonomy for analyzing frameworks supporting AI software development, with portability across agents as an explicit criterion absent from product comparisons, accompanied by a scoring rubric intended to make it replicable from explicit criteria.
2. Application of that instrument to frameworks of greatest traction, covering greenfield specification-driven development — Spec Kit, OpenSpec, BMAD, GSD, and Spec Kitty — together with recovery of operational specifications from legacy systems through reverse documentation engineering — Reversa — plus Spec-Flow as an out-of-sample case to test generality.
3. Discussion of recurring risks concerning specification, autonomy, extensibility, and evaluation.
4. A research agenda for moving from demonstrations and usage reports to empirical evaluations of the complete process.

The stated central result is: "no framework strongly covers all six dimensions," described as "a structural trade-off between process depth and portability."
