# **3 The Reversa Framework**

### **3 The Reversa Framework**


This section presents Reversa as a reverse documentation engineering framework for legacy systems.
The objective of the framework is not to replace static analyzers, automatic documentation
tools, or existing coding agents. Its function is to produce an intermediate layer of operational
specifications: artifacts traceable to code, marked by confidence levels, and organized to guide
agents that will maintain, migrate, or evolve the system. The description below is based on the
project snapshot analyzed in this paper, in which Reversa is distributed as a Node.js package
with a CLI, installable agents, and artifact templates.


**3.1** **Design** **goals**


The design of Reversa starts from five goals. First, the framework must produce operational
contracts, not only narrative explanations. An operational specification should record expected
behavior, domain rules, dependencies, flows, reimplementation tasks, and sufficient evidence for
another agent or developer to act on the system with less ambiguity. Second, every relevant
claim should be traceable to legacy evidence, such as files, modules, routes, schemas, queries, or
previously extracted artifacts.

Third, the framework must make uncertainty explicit. Instead of hiding fragile inferences
in declarative text, Reversa separates confirmed claims, inferred claims, and gaps that require
human validation. Fourth, installation must not destroy or take over the legacy project: installed
files are registered, versioned, and protected by a manifest. Fifth, the process must be portable
across coding-agent engines, because the problem addressed by Reversa precedes the choice of a
specific tool.


5

![](../images/source-p6-1.png)

Figure 1: Conceptual pipeline of Reversa. The legacy system is analyzed by specialized agents;
the resulting specifications are reviewed for confidence and gaps; and the artifacts then guide
future migration, maintenance, and evolution.


**3.2** **General** **architecture**


Reversa is implemented as a JavaScript CLI, executed through the `npx` `reversa` command.
The entry point `bin/reversa.js` dispatches commands such as `install`, `update`, `status`,
`uninstall`, `add-agent`, `add-engine`, and `export-diagrams` . The standard installation starts
with `npx` `reversa` `install` . This command detects engines available in the project, asks which
agent teams should be installed, collects project metadata, and writes the state structure under
`.reversa/` .

The architecture separates three layers. The first is the installation and preservation layer,
composed of engine detection, prompts, file writing, validation, and manifest handling. The
second is the agent layer, formed by installable skills with their own instructions, references,
and templates. The third is the artifact layer, normally materialized in `_reversa_sdd/`, where
inventories, analyses, unit-level specifications, traceability matrices, gaps, and confidence reports
are written. This artifact layer follows contemporary architecture-description practice: system
knowledge should be expressed through structured descriptions, concerns, viewpoints, and
complementary artifacts rather than through a single diagram or prose document [14, 6, 31].

Figure 1 summarizes the flow. The legacy system is the primary source of evidence; the
Discovery team transforms this evidence into artifacts; the review process reclassifies fragile
claims and makes questions to the user explicit; and downstream teams consume the specifications for migration or future development. This structure addresses RQ1 by showing how
the transformation of legacy code into an operational specification is decomposed into steps
executable by agents.


**3.3** **Portable** **installation** **and** **manifest-based** **preservation**


During installation, Reversa detects engines such as Claude Code, Codex, Cursor, Gemini CLI,
Windsurf, Antigravity, Kiro, Opencode, Cline, Roo Code, GitHub Copilot, Aider, and Amazon

Q Developer. For each selected engine, the installer copies the agent skills to the expected
directory and installs an appropriate entry file, such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or
engine-specific rules. This decision makes the framework independent of a single agent interface.

The `.reversa/` directory concentrates the operational state. It includes `state.json`,
`config.toml`, `config.user.toml`, `plan.md`, a version file, templates, scripts, and installation
metadata. In addition, Reversa generates a SHA-256 manifest at `.reversa/_config/files-manifest.json` .
This manifest records hashes for installed files and enables each file to be classified as intact,
modified, or missing. During update, intact or missing files can be updated, while files modified
by the user are preserved. During uninstall, the same principle reduces the risk of deleting


6

**Agent** **or** **team** **Main** **role** **Expected** **artifacts**



`reversa` Orchestrates execution, resumption, and Execution plan and state under
activation of other agents. `.reversa/` .

`reversa-scout` Maps project surface, stack, dependencies, Initial inventory and evidence-backed sigand entry points. nals.



`reversa` Orchestrates execution, resumption, and
activation of other agents.



`reversa-scout` Maps project surface, stack, dependencies, Initial inventory and evidence-backed sigand entry points. nals.

`reversa-` Deepens technical analysis of modules and Modular analysis and classified technical
`archaeologist` internal structures. facts.



`reversa-` Deepens technical analysis of modules and Modular analysis and classified technical
`archaeologist` internal structures. facts.

`reversa-detective` Extracts business rules, states, permis- Recovered rules, gaps, and decisions.
sions, and implicit exceptions.



Deepens technical analysis of modules and
internal structures.



Recovered rules, gaps, and decisions.



`reversa-architect` Synthesizes architecture, dependencies,
data, and impact across components.



`reversa-architect` Synthesizes architecture, dependencies, Architecture, diagrams, and impact madata, and impact across components. trix.

`reversa-writer` Converts extracted knowledge into unit- `requirements.md`, `design.md`, `tasks.md`,
level specifications. and traceability.



`reversa-writer` Converts extracted knowledge into unit- `requirements.md`, `design.md`, `tasks.md`,
level specifications. and traceability.

`reversa-reviewer` Reviews claims, confidence, and gaps for Confidence report, questions, and remainhuman validation. ing gaps.



`reversa-reviewer` Reviews claims, confidence, and gaps for Confidence report, questions, and remainhuman validation. ing gaps.

Migration Plans reconstruction or modernization Strategy, risks, target architecture, and
from the specifications. parity specs.



Migration Plans reconstruction or modernization Strategy, risks, target architecture, and
from the specifications. parity specs.

Code Forward Transforms new ideas into requirements, Evolution artifacts traced to the legacy
roadmap, actions, and audit. system.



Evolution artifacts traced to the legacy
system.



Table 2: Central agentic roles in Reversa and their expected artifacts.


content that does not belong to Reversa or was locally changed.


**3.4** **Agent** **teams**


The main abstraction in Reversa is a team of agents with separated responsibilities. The Discovery
team covers the path from initial mapping to specification writing and review. Additional teams
extend the cycle to migration, future evolution, pricing, and translation of structured inputs.
Table 2 summarizes the central roles used in this paper.

This decomposition addresses RQ3. Instead of asking a single agent to read the whole
repository and produce final documentation in one step, Reversa distributes the process across
roles with explicit inputs and outputs. This separation reduces cognitive coupling between tasks:
mapping the project surface differs from inferring domain rules; synthesizing architecture differs
from writing unit-level contracts; reviewing confidence differs from generating new text.


**3.5** **Confidence,** **gaps,** **and** **traceability** **model**


The confidence model is the main uncertainty-management mechanism in Reversa. Agent
instructions distinguish confirmed claims, inferred claims, and gaps. A confirmed claim must
have direct evidence in code or in a verifiable artifact. An inferred claim may be supported by
recurring patterns, names, flows, or structure, but should not be written as certainty. A gap
records information that could not be determined safely and needs human validation.

This model appears especially in the Writer and Reviewer. The Writer must produce
specifications with evidence and traceability, omitting lines when there is not enough basis. The Reviewer rereads the specifications, returns to the original code to check fragile
claims, reclassifies items when necessary and consolidates user questions in artifacts such
as `questions.md`, `gaps.md`, and `confidence-report.md` . At more complete documentation
levels, the process also generates matrices such as `traceability/code-spec-matrix.md` and
`traceability/spec-impact-matrix.md` . This emphasis is consistent with recent mapping evidence that traceability can affect maintenance and evolution activities, while also introducing
maintenance costs that must be managed [30].

This design addresses RQ2. The point is not to claim that agents never err, but to create
a protocol in which uncertainty is preserved as output data. For legacy systems, this decision


7

![](../images/source-p8-1.png)

Figure 2: Closed loop in Reversa: discovery recovers legacy knowledge, migration transforms it
into modernization decisions, and Code Forward reuses it as a basis for continuous evolution.
Explicit confidence, with confirmed, inferred, and gap states, crosses the whole flow.


is central: a partially uncertain specification that is honest about its gaps is more useful for
responsible maintenance than fluent documentation that presents assumptions as facts.


**3.6** **Closed** **loop:** **discovery,** **migration,** **and** **evolution**


Reversa also proposes a closed loop between discovery, migration, and evolution. The first
cycle extracts knowledge from the legacy system and produces operational specifications. The
Migration team consumes these artifacts to plan modernization, record paradigm decisions, select
strategy, map risks, design the target architecture, model domain and data, and produce parity
specifications. The Code Forward team acts in another direction: it starts from a new feature
intent, transforms this intent into requirements and a plan, audits consistency with existing
specifications, and guides future implementation.

This connection differentiates Reversa from a tool that only generates static documentation.
Reverse documentation becomes a maintained operational artifact: it guides changes and, after
those changes, can be used as a reference for new extractions, regression checks, and contract
updates. In this version of the paper, this hypothesis is presented as a design contribution and
initial exploratory evidence, not as a broad empirical conclusion. Section 4 defines how this cycle
can be evaluated, and Section 5 reports a first instantiation of the protocol.
