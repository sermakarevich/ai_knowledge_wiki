> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Reversa Framework
**In one sentence:** Reversa is a reverse documentation engineering framework that converts a legacy system into traceable, confidence-marked operational specifications — produced by specialized agent teams through a portable CLI installation — to guide maintenance, migration, and evolution.
## Key points
- Reversa's objective is not to replace static analyzers, documentation tools, or coding agents, but to produce an intermediate layer of operational specifications traceable to code, marked by confidence levels, and organized to guide agents.
- The five design goals are: produce operational contracts (behavior, rules, dependencies, flows, tasks, evidence); trace every relevant claim to legacy evidence; make uncertainty explicit (confirmed vs. inferred vs. gaps); install without destroying the legacy project via registered, versioned, manifest-protected files; and stay portable across coding-agent engines.
- Reversa is implemented as a JavaScript CLI run via `npx reversa`, with entry point `bin/reversa.js` dispatching `install`, `update`, `status`, `uninstall`, `add-agent`, `add-engine`, and `export-diagrams`; standard install (`npx reversa install`) detects engines, asks which agent teams to install, collects metadata, and writes state under `.reversa/`.
- The architecture separates three layers: (1) installation and preservation (engine detection, prompts, file writing, validation, manifest handling); (2) the agent layer (installable skills with instructions, references, templates); and (3) the artifact layer, normally in `_reversa_sdd/` (inventories, analyses, unit-level specs, traceability matrices, gaps, confidence reports).
- Installation detects engines including Claude Code, Codex, Cursor, Gemini CLI, Windsurf, Antigravity, Kiro, Opencode, Cline, Roo Code, GitHub Copilot, Aider, and Amazon Q Developer, copying skills and installing entry files such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or engine-specific rules.
- Preservation relies on `.reversa/` state (`state.json`, `config.toml`, `config.user.toml`, `plan.md`, version file, templates, scripts, installation metadata) plus a SHA-256 manifest at `.reversa/_config/files-manifest.json` that classifies files as intact, modified, or missing so updates preserve user-modified files and uninstall avoids deleting foreign or locally changed content.
- The confidence model distinguishes confirmed claims (direct evidence in code or verifiable artifact), inferred claims (supported by patterns, names, flows, or structure but not stated as certainty), and gaps (information that could not be determined safely, needing human validation), enforced by the Writer (evidence, traceability, omitting unsupported lines) and Reviewer (rechecking code, reclassifying claims, consolidating `questions.md`, `gaps.md`, `confidence-report.md`, plus `traceability/code-spec-matrix.md` and `traceability/spec-impact-matrix.md` at fuller levels).
- Discovery (mapping to specification writing and review) feeds Migration (modernization planning, paradigm decisions, strategy, risks, target architecture, parity specs) and Code Forward (new intent into requirements, plan, consistency audit, implementation guidance), forming a maintained closed loop rather than static documentation.
---
## 3.1 Design goals
The framework's function is stated as producing "an intermediate layer of operational specifications: artifacts traceable to code, marked by confidence levels, and organized to guide agents that will maintain, migrate, or evolve the system." The description is based on the project snapshot analyzed in the paper, "in which Reversa is distributed as a Node.js package with a CLI, installable agents, and artifact templates."

Five goals:
1. Produce operational contracts, not only narrative explanations — recording "expected behavior, domain rules, dependencies, flows, reimplementation tasks, and sufficient evidence for another agent or developer to act on the system with less ambiguity."
2. Trace every relevant claim to legacy evidence, "such as files, modules, routes, schemas, queries, or previously extracted artifacts."
3. Make uncertainty explicit: "Instead of hiding fragile inferences in declarative text, Reversa separates confirmed claims, inferred claims, and gaps that require human validation."
4. Installation "must not destroy or take over the legacy project: installed files are registered, versioned, and protected by a manifest."
5. The process "must be portable across coding-agent engines, because the problem addressed by Reversa precedes the choice of a specific tool."

## 3.2 General architecture
Reversa "is implemented as a JavaScript CLI, executed through the `npx` `reversa` command. The entry point `bin/reversa.js` dispatches commands such as `install`, `update`, `status`, `uninstall`, `add-agent`, `add-engine`, and `export-diagrams`."

Three layers:
- Installation and preservation layer: "engine detection, prompts, file writing, validation, and manifest handling."
- Agent layer: "installable skills with their own instructions, references, and templates."
- Artifact layer, "normally materialized in `_reversa_sdd/`, where inventories, analyses, unit-level specifications, traceability matrices, gaps, and confidence reports are written."

The artifact layer "follows contemporary architecture-description practice: system knowledge should be expressed through structured descriptions, concerns, viewpoints, and complementary artifacts rather than through a single diagram or prose document [14, 6, 31]."

![Figure 1: Conceptual pipeline of Reversa. The legacy system is analyzed by specialized agents; the resulting specifications are reviewed for confidence and gaps; and the artifacts then guide future migration, maintenance, and evolution.](images/source-p6-1.png)

Flow: "The legacy system is the primary source of evidence; the Discovery team transforms this evidence into artifacts; the review process reclassifies fragile claims and makes questions to the user explicit; and downstream teams consume the specifications for migration or future development." The chunk states: "This structure addresses RQ1 by showing how the transformation of legacy code into an operational specification is decomposed into steps executable by agents."

## 3.3 Portable installation and manifest-based preservation
During installation, Reversa detects engines "such as Claude Code, Codex, Cursor, Gemini CLI, Windsurf, Antigravity, Kiro, Opencode, Cline, Roo Code, GitHub Copilot, Aider, and Amazon Q Developer. For each selected engine, the installer copies the agent skills to the expected directory and installs an appropriate entry file, such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or engine-specific rules. This decision makes the framework independent of a single agent interface."

State: "The `.reversa/` directory concentrates the operational state. It includes `state.json`, `config.toml`, `config.user.toml`, `plan.md`, a version file, templates, scripts, and installation metadata."

Manifest: "Reversa generates a SHA-256 manifest at `.reversa/_config/files-manifest.json`. This manifest records hashes for installed files and enables each file to be classified as intact, modified, or missing. During update, intact or missing files can be updated, while files modified by the user are preserved. During uninstall, the same principle reduces the risk of deleting content that does not belong to Reversa or was locally changed."

## 3.4 Agent teams
"The main abstraction in Reversa is a team of agents with separated responsibilities. The Discovery team covers the path from initial mapping to specification writing and review. Additional teams extend the cycle to migration, future evolution, pricing, and translation of structured inputs."

Table 2 — Central agentic roles in Reversa and their expected artifacts (as given in the chunk):

| Agent or team | Main role | Expected artifacts |
|---|---|---|
| `reversa` | Orchestrates execution, resumption, and activation of other agents. | Execution plan and state under `.reversa/`. |
| `reversa-scout` | Maps project surface, stack, dependencies, and entry points. | Initial inventory and evidence-backed signals. |
| `reversa-archaeologist` | Deepens technical analysis of modules and internal structures. | Modular analysis and classified technical facts. |
| `reversa-detective` | Extracts business rules, states, permissions, and implicit exceptions. | Recovered rules, gaps, and decisions. |
| `reversa-architect` | Synthesizes architecture, dependencies, data, and impact across components. | Architecture, diagrams, and impact matrix. |
| `reversa-writer` | Converts extracted knowledge into unit-level specifications. | `requirements.md`, `design.md`, `tasks.md`, and traceability. |
| `reversa-reviewer` | Reviews claims, confidence, and gaps for human validation. | Confidence report, questions, and remaining gaps. |
| Migration | Plans reconstruction or modernization from the specifications. | Strategy, risks, target architecture, and parity specs. |
| Code Forward | Transforms new ideas into requirements, roadmap, actions, and audit. | Evolution artifacts traced to the legacy system. |

Decomposition rationale: "This decomposition addresses RQ3. Instead of asking a single agent to read the whole repository and produce final documentation in one step, Reversa distributes the process across roles with explicit inputs and outputs. This separation reduces cognitive coupling between tasks: mapping the project surface differs from inferring domain rules; synthesizing architecture differs from writing unit-level contracts; reviewing confidence differs from generating new text."

## 3.5 Confidence, gaps, and traceability model
"The confidence model is the main uncertainty-management mechanism in Reversa. Agent instructions distinguish confirmed claims, inferred claims, and gaps. A confirmed claim must have direct evidence in code or in a verifiable artifact. An inferred claim may be supported by recurring patterns, names, flows, or structure, but should not be written as certainty. A gap records information that could not be determined safely and needs human validation."

Writer and Reviewer roles: "The Writer must produce specifications with evidence and traceability, omitting lines when there is not enough basis. The Reviewer rereads the specifications, returns to the original code to check fragile claims, reclassifies items when necessary and consolidates user questions in artifacts such as `questions.md`, `gaps.md`, and `confidence-report.md`. At more complete documentation levels, the process also generates matrices such as `traceability/code-spec-matrix.md` and `traceability/spec-impact-matrix.md`."

The chunk notes: "This emphasis is consistent with recent mapping evidence that traceability can affect maintenance and evolution activities, while also introducing maintenance costs that must be managed [30]."

Design intent (RQ2): "This design addresses RQ2. The point is not to claim that agents never err, but to create a protocol in which uncertainty is preserved as output data." And: "a partially uncertain specification that is honest about its gaps is more useful for responsible maintenance than fluent documentation that presents assumptions as facts."

## 3.6 Closed loop: discovery, migration, and evolution
"Reversa also proposes a closed loop between discovery, migration, and evolution. The first cycle extracts knowledge from the legacy system and produces operational specifications. The Migration team consumes these artifacts to plan modernization, record paradigm decisions, select strategy, map risks, design the target architecture, model domain and data, and produce parity specifications. The Code Forward team acts in another direction: it starts from a new feature intent, transforms this intent into requirements and a plan, audits consistency with existing specifications, and guides future implementation."

![Figure 2: Closed loop in Reversa: discovery recovers legacy knowledge, migration transforms it into modernization decisions, and Code Forward reuses it as a basis for continuous evolution. Explicit confidence, with confirmed, inferred, and gap states, crosses the whole flow.](images/source-p8-1.png)

"This connection differentiates Reversa from a tool that only generates static documentation. Reverse documentation becomes a maintained operational artifact: it guides changes and, after those changes, can be used as a reference for new extractions, regression checks, and contract updates. In this version of the paper, this hypothesis is presented as a design contribution and initial exploratory evidence, not as a broad empirical conclusion. Section 4 defines how this cycle can be evaluated, and Section 5 reports a first instantiation of the protocol."

**Covers:** Section 3, §§3.1–3.6 (Figures 1–2)
