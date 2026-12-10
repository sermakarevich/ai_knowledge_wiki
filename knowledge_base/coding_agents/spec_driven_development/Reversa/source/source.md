# Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents
Source: https://arxiv.org/abs/2605.18684
Kind: pdf
Fetched: 2026-12-10T17:48:04.554014+00:00
Tool: pdfparse

## Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents



Sanderson Oliveira de Macedo
_Federal_ _Institute_ _of_ _Goias_ _-_ _Brazil_
```
sanderson.macedo@ifg.edu.br
```

ORCID: [0000-0002-5255-596X](https://orcid.org/0000-0002-5255-596X)



Ronaldo Martins da Costa
_Federal_ _University_ _of_ _Goias_ _-_ _Brazil_
```
   ronaldocosta@ufg.br
```

ORCID: [0000-0003-1892-9080](https://orcid.org/0000-0003-1892-9080)



May 18, 2026


**Abstract**


Legacy systems concentrate business rules, architectural decisions, and operational exceptions that often remain implicit in code, data, configuration, and maintenance practices. At
the same time, language-model-based coding agents depend on reliable context, correctness
criteria, and behavioral contracts to modify real systems with lower risk. This paper presents
Reversa, a reverse documentation engineering framework for converting legacy software into
traceable operational specifications for AI agents. Reversa organizes this process as a multiagent pipeline: specialized agents map the project surface, analyze modules, extract implicit
rules, synthesize architecture, write unit-level specifications, and review generated claims.
The proposal emphasizes three mechanisms: traceability between code and specification,
explicit confidence marking, and preservation of gaps for human validation. The framework is
distributed as a Node.js CLI, installs skills across multiple agent engines, and uses a SHA-256
manifest to preserve modified files during update or uninstall operations. In addition to the
architectural description, we report an exploratory case study on migrating an ATM from
COBOL to Go, in which the pipeline produced 517 claims classified by an internal confidence
index, 10 registered gaps, 53 Gherkin parity scenarios, and a reconstruction plan with 9 of 11
tasks completed at inventory time. Final parity validation and cutover were not completed in
this study. We do not claim broad empirical superiority; we position the contribution with
respect to the literature on reverse engineering, LLM-based documentation, and software
agents, and propose an evaluation protocol with metrics for coverage, traceability, confidence,
utility, and cost.


**Keywords:** reverse documentation engineering; legacy systems; AI agents; operational specifications; traceability; software migration.

### **1 Introduction**


Legacy systems are rarely only old collections of source files. In many contexts, they concentrate
business rules, architectural decisions, operational exceptions, data conventions, and usage flows
accumulated over years of maintenance, modernization, and evolution [35, 27, 2, 25, 9, 22].
Part of this knowledge appears in function names, SQL queries, validations, comments, or
configuration files; another part remains implicit in implementation patterns, change history,
actual system use, or tacit knowledge. Therefore, modifying, modernizing, replatforming, or
migrating the programming language of a legacy system does not only require editing code; it
requires reconstructing, with some degree of confidence, what the system does, why it does it,
and which behaviors must not be broken.


1

Without a systematic bridge between legacy systems without explicit specifications and
agents that need operational contracts, AI-assisted maintenance automation tends to operate
on incomplete context and implicit confidence. Recent literature shows that intermediate
representations, repository-level documentation, and specification generation remain central to
understanding, comparing, and maintaining software [35, 22, 3, 37, 18, 13]. At the same time,
AI agents already execute real tasks in repositories and require their own interfaces to operate
effectively [15, 38, 19, 20]. Despite these advances, it remains open how to transform implicit
legacy knowledge into traceable operational specifications, with explicit uncertainty, to guide
coding agents.

In this work, we propose Reversa, a reverse documentation engineering framework aimed at
legacy systems and coding agents. We call _reverse_ _documentation_ _engineering_ the process of
deriving, from an existing system, technical documentation and operational specifications that
make behavior, architecture, domain rules, gaps, and confidence levels explicit. Reversa organizes
this process as a multi-agent pipeline: a central orchestrator coordinates specialized agents to
map the project surface, analyze modules, extract implicit rules, synthesize architecture, write
unit-level specifications, and review generated claims. In addition to describing the framework,
we present an exploratory case study in which Reversa supports the migration of an ATM from
COBOL to a Go reimplementation.

The expected result is not only narrative documentation, but operational specifications that
are traceable to code, marked by confidence levels, and accompanied by gaps that require human
validation. The terminology is deliberate: “reverse engineering” alone often evokes recovery
of code or architecture from binaries; here, the goal is to transform an existing system into
documentary contracts that guide AI-assisted maintenance, migration, and evolution. This
emphasis also delimits the scope of the paper: Reversa is not presented as a replacement for
human validation, nor as definitive empirical evidence of superiority over other approaches, but
as a system framework, an evaluation protocol, and a first exploratory evidence point.

This paper makes five contributions: (i) we operationally define reverse documentation
engineering in the context of legacy systems and AI agents; (ii) we present Reversa as a multiagent framework for converting legacy code into traceable operational specifications; (iii) we
describe a confidence and gaps model for reducing the risk of generated documentation with false
certainty; (iv) we detail an architecture portable across coding-agent engines, with installation
and update controlled by a manifest; and (v) we propose an evaluation protocol and instantiate
it in an exploratory COBOL–Go case study.

These contributions are guided by four research questions:


**RQ1** How can a multi-agent framework transform legacy code into operational specifications
consumable by AI agents?


**RQ2** Which traceability and confidence mechanisms are needed to prevent agent-generated

specifications from hiding uncertainty about legacy behavior?


**RQ3** How does the separation of agentic roles help cover distinct stages of understanding,
synthesis, specification writing, and review?


**RQ4** What evaluation protocol can measure whether generated specifications are useful for

AI-assisted maintenance, migration, or evolution?


The remainder of the paper is organized as follows. Section 2 discusses related work; Section 3
presents the framework; Section 4 describes the evaluation methodology; Section 5 reports the
exploratory case study; Section 6 discusses implications; Section 7 presents threats to validity;
and Section 8 concludes the paper.


2

### **2 Background and Related Work**

This section positions Reversa across four research lines: reverse engineering and program
comprehension; repository documentation and summarization with LLMs; requirements and
specification generation; and LLM-based software agents. The synthesis of these lines shows
that the central problem is not the absence of techniques for understanding software, generating
documentation, or executing tasks with agents, but the lack of a systematic bridge between
legacy systems without explicit specifications and traceable operational specifications for coding
agents.


**2.1** **Reverse** **engineering** **and** **program** **comprehension**


Reversa builds on recent reverse-engineering, architecture-description, and modernization work
that treats existing systems as evidence sources for reconstructing structure, behavior, and
modernization options. Program metamodels and intermediate representations remain important
for classifying and extending reverse-engineering tools [35]. Model-driven reverse engineering
for legacy information systems and contemporary modernization studies reinforce the need
to preserve domain knowledge while changing technology platforms [27, 2, 25]. This framing
delimits the proposal of this paper: Reversa does not automatically recompile, restructure, or
modernize the system; it derives technical documentation and operational specifications from
existing evidence.

Recent empirical work on architecture practice shows that software architecture activities
remain difficult across requirements, design, construction, testing, and maintenance, with recurring
challenges around knowledge management, documentation, tooling, and process [31]. This view is
compatible with the Reversa hypothesis: before delegating maintenance, migration, or evolution
to AI agents, operational knowledge about the system must be reconstructed. Reversa aligns
with this modern reverse-engineering and modernization tradition, but changes the primary
consumer of the artifact: from humans and analysis tools to coding agents that need actionable,
traceable, and reviewable contracts.


**2.2** **Repository** **documentation** **and** **summarization** **with** **LLMs**


Recent work shows that LLMs can support documentation and comprehension at repository
level. RepoAgent proposes a framework to generate, maintain, and update repository-level code
documentation [22]. Hierarchical summarization approaches also explore summaries at multiple
levels, aggregating information from functions, files, and packages to support comprehension
of business applications [8]. Work on LLM-generated documentation for legacy modernization
explicitly studies legacy languages and highlights both the promise of generated comments and
the need for better evaluation metrics [9]. Knowledge-graph and benchmark-oriented work further
indicates that repository-level context is becoming a first-class object for code generation and
evaluation [3, 39]. These works are close to Reversa because they treat the repository as the unit
of analysis, not only isolated functions.

However, generated documentation is not automatically safe as a basis for agents. Macke
and Doyle empirically show that incorrect documentation can harm LLM code understanding,
while missing or incomplete documentation does not necessarily produce the same type of harm

[23]. This result supports a central Reversa decision: documentary claims should carry explicit
confidence levels and gaps, rather than presenting fragile inferences as facts. Thus, the goal of
Reversa is not only to produce explanatory text, but to organize reverse documentation as an
operational specification that is traceable to code and suitable for human validation.


3

**2.3** **Requirements** **and** **specification** **generation** **with** **LLMs**


Another line close to Reversa investigates requirements and specification generation with LLMs.
Xie et al. evaluate LLMs for generating software specifications from comments or documentation,
comparing multiple models with traditional approaches and analyzing failure cases [37]. Krishna
et al. evaluate GPT-4 and CodeLlama for generating, validating, and correcting software
requirements specification documents [18]. ReqInOne, in turn, proposes a modular agent for
converting natural language into structured SRS artifacts through stages such as summarization,
extraction, and requirements classification [42]. Adjacent requirements-engineering work explores
generative AI, retrieval-augmented generation, use-case model generation, and cause-effect graph
generation as mechanisms to improve requirements and test-related artifacts [1, 24, 11, 17].

These works demonstrate that LLMs can produce useful specification artifacts, but they differ
from Reversa in two aspects. First, many start from requirements, comments, or documentation
that are already available, while Reversa starts from existing systems in which operational
knowledge may be only implicit in code, data, and implementation conventions. Second, specification in Reversa is oriented toward use by coding agents, with traceability, confidence, and
explicit gaps as part of the contract. Formal-specification and assertion-generation works such
as AutoReSpec, KerSpecGen, and RAG-driven assertion generation reinforce the relevance of
verifiable specifications and validation feedback [5, 34, 21], but have a more localized or specialized
scope than reverse documentation engineering for whole legacy systems.


**2.4** **Software** **agents** **and** **multi-agent** **workflows**


LLM-based agents are already an active front in software engineering. Recent surveys map
hundreds of works on LLMs for SE and LLM-based agents, covering tasks such as code generation,
testing, debugging, maintenance, tool use, and interaction with external environments [41, 12,
13, 29, 20]. Work on code models, program synthesis, code-generation challenges, reasoning and
planning, agent training, and practical prompting further shows that the agentic SE landscape is
broadening beyond single-turn code completion [7, 4, 33, 10, 32, 36]. SWE-bench shows that real
maintenance problems extracted from issues and pull requests require repository comprehension,
coordination across files, and validation through tests [15]. SWE-agent, in turn, demonstrates
that agent-computer interfaces influence the performance of agents that navigate, edit, and test
repositories [38]. Recent evaluation work also stresses that agentic AI for software engineering
needs reproducible, explainable, and effective evaluation settings [19]; broader accounts of LLMs
in software engineering and acquisition reinforce the need to connect automation with governance,
evidence, and process constraints [40, 28, 16].

These works establish the downstream consumer of Reversa: agents that act on real code.
However, they usually assume that the task, context, and correctness criteria are already available.
Reversa proposes an earlier or complementary layer: transforming implicit legacy knowledge into
operational specifications that can guide those agents before maintenance, migration, or evolution
is executed. Multi-agent works such as ChatDev show that role decomposition and communication
between agents can structure development workflows [26]; in Reversa, this decomposition is
applied to another life-cycle phase, involving system mapping, technical analysis, rule extraction,
architectural synthesis, specification writing, and confidence review.


**2.5** **Positioning** **synthesis**


The literature covers important parts of the problem: reverse engineering provides the basis
for recovering knowledge from existing systems; documentation and summarization with LLMs
show how to produce repository-level explanations; requirements and specification generation
explores formal or semi-formal artifacts; and software agents demonstrate execution of real tasks
in repositories. Even so, the intersection of these fronts remains underconsolidated: converting


4

**Work** **line** **Main** **focus** **Typical** **consumer** **Reversa** **position**



Classical reverse engineering



Classical reverse en- Recover components, re- Engineers, architects, Uses the conceptual bagineering lationships, abstractions, and analysis tools. sis, but directs the out
and design. put to coding agents.

Repository documen- Generate and maintain Human developers and Requires traceability,
tation with LLMs explanations at code and technical documenta- confidence, and gaps



Recover components, relationships, abstractions,
and design.

Generate and maintain
explanations at code and
repository level.

Produce SRS, formal
contracts, or semiformal specifications.



Engineers, architects,
and analysis tools.



Repository documen- Generate and maintain Human developers and Requires traceability,
tation with LLMs explanations at code and technical documenta- confidence, and gaps

repository level. tion. for operational use.

Requirements and Produce SRS, formal Analysts, verifiers, and Uses the legacy system
specification genera- contracts, or semi- requirements pipelines. as the primary source,
tion formal specifications. not only requirements



Human developers and
technical documentation.

Analysts, verifiers, and
requirements pipelines.



Requirements and Produce SRS, formal Analysts, verifiers, and Uses the legacy system
specification genera- contracts, or semi- requirements pipelines. as the primary source,
tion formal specifications. not only requirements

or comments.
Software agents Execute maintenance, Repositories with de- Provides an earlier
testing, debugging, and fined tasks and correct- layer of operational
development tasks. ness criteria. contracts for these



Repositories with defined tasks and correctness criteria.



Provides an earlier
layer of operational
contracts for these
agents.



Table 1: Comparison between related-work lines and the positioning of Reversa.


legacy software without explicit specifications into traceable operational contracts, marked by
confidence and gaps, to guide coding agents.

Reversa occupies this intersection. Its contribution is not to replace classical reverse engineering, automatic documentation, SRS generation, or coding agents, but to connect them through
a reverse documentation engineering pipeline. This pipeline treats legacy code as a source of
evidence, produces operational specifications as an intermediate artifact, and preserves human
validation as an explicit part of the process.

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

### **4 Evaluation Methodology**


This section defines how to evaluate the extent to which operational specifications generated
by reverse documentation engineering are traceable, reliable, and potentially useful to support
AI-assisted maintenance, migration, and evolution. The protocol is informed by prior evaluations


8

**Metric** **Description** **Expected** **interpre-**
**tation**



File coverage Proportion of relevant files associated with some specification.


Unit coverage Proportion of modules, endpoints, screens, or entities with
their own specifications.



**In** **the** **ATM**
**case**


Observed by inventory.


Observed by
module.


Observed qualitatively.


Measured.


Measured.


Not measured.


Not measured in
a controlled way.



Traceability density


Confidence distribution



Average number of evidence references per requirement, rule,
or task.

Proportion of confirmed claims,
inferred claims, and gaps.



Measures extraction
reach, but does not
guarantee quality
without audit.

Indicates alignment
between system organization and chosen
granularity.

Suggests auditability
when the evidence is
pertinent.

Exposes internal certainty classification;
does not measure factual accuracy without
audit.

Helps prioritize human validation before
downstream tasks.

Measures substantive
quality of the specifications.

Evaluates support for
AI-assisted maintenance, migration, or
evolution.



Blocking gaps Number of gaps that prevent
safe reimplementation, migration, or maintenance.

Expert precision Percentage of claims accepted
by independent human reviewers.

Agent utility Performance difference between
agents with and without Reversa specifications.



Table 3: Candidate metrics for evaluating operational specifications generated by Reversa and
observation status in the ATM study.


of specification generation, repository-level code tasks, and agentic software-engineering systems

[37, 18, 15, 38, 19]. In this version, the protocol is instantiated in an exploratory case study,
reported in Section 5. The evaluation observes initial plausibility and traceability; controlled
comparisons with baselines and direct measurements of utility remain future work.

The protocol has five stages. First, record the initial state of the project: language, dependencies, existing documentation, presence of tests, and analyzed version. Second, install Reversa
with `npx` `reversa` `install`, selecting engines, agent teams, and output configuration. Third,
execute the Discovery team until the main artifacts are generated in `_reversa_sdd/` . Fourth,
review confidence and gaps, collecting `confidence-report.md`, `questions.md`, `gaps.md`, and
traceability matrices when available. Fifth, evaluate the artifacts through human inspection and,
when possible, through downstream tasks executed by coding agents.

The main unit of analysis is the legacy project submitted to Reversa. Within each project,
the evaluation may observe modules, endpoints, screens, entities, business flows, or services,
according to the chosen granularity. In the exploratory study in this version, the unit of analysis
is an ATM in COBOL and the internal units are the modules used in the parity scope.

In addition to these metrics, operational cost should be recorded: execution time, number of
human interactions, quantity of generated questions, artifact size, traceability maintenance effort,
and review effort. A specification that is useful but too expensive to maintain may not be viable
in real teams, especially because traceability itself introduces both benefits and maintenance
costs [30].

To make the evaluation auditable, each case study should produce a minimal artifact package:
project identifier, analyzed version, Reversa configuration, engines and teams used, main artifacts
under `_reversa_sdd/`, confidence and gap reports, relevant instructions, parity scenarios when
they exist, and a downstream task plan. When human intervention occurs, the package should


9

**Aspect** **Observed** **value**


Domain Single-user, single-process ATM for basic checking-account
operations.
Languages COBOL, with a C helper for unbuffered keyboard reading.
Modules in scope `MENU`, `CONTA`, `EXTRATO`, `UTIL`, and `kbdread` .
Persistence Indexed and sequential `.DAT` files.
Preexisting tests No automated tests found.
Target system Go reimplementation with SQLite and Gherkin parity tests.


Table 4: Summary characterization of the COBOL-to-Go ATM case study.


also record decisions made, answered questions, and gaps removed from scope.

The most relevant baselines are: (i) a single repository documentation prompt, without role
decomposition; (ii) a generic coding agent operating without prior specifications; and (iii) a
conventional documentation or static-analysis tool, when applicable. Repository-documentation,
requirements-generation, and coding-agent benchmarks provide useful reference points for designing these comparisons [22, 39, 42, 15]. Reversa should not be compared by text volume, but
by utility, traceability, explicit uncertainty, and capacity to guide subsequent actions.

In the ATM case, we recorded the transformation of artifacts into a reconstruction plan and
parity tests, but we have not yet executed a controlled comparison with a single agent or an
independent factual-precision review. Thus, the initial study observes part of the metrics in a
realistic scenario, while confirmation of the hypothesis requires new projects, independent review,
and comparison with baselines.

### **5 Exploratory Case Study: ATM COBOL to Go**


To instantiate the evaluation protocol in a concrete scenario, we analyze an exploratory case
study on migrating an ATM system written in COBOL to a Go reimplementation. The objective
of the study is not to demonstrate statistical generalization, but to observe whether Reversa
can produce traceable artifacts, explicit gaps, and operational inputs capable of structuring a
controlled reconstruction. The case was conducted in an educational project in a simplified
banking domain, with a single stakeholder and no production use.


**5.1** **Legacy** **characterization**


The legacy system, called `banco-atm`, implements basic automated teller machine operations in
GnuCOBOL. The active parity scope includes five modules: `MENU`, `CONTA`, `EXTRATO`, `UTIL`, and
`kbdread` . Two components were excluded from parity: `ADD-CLIENTE`, because it is a technical
operation outside the ATM domain, and `x25-communication`, because it exists as a specification
without a corresponding implementation. The original persistence uses `.DAT` files; no automated
tests, CI/CD, or Docker setup existed in the legacy system.


**5.2** **Pipeline** **execution**


The Reversa pipeline was executed between May 4 and May 7, 2026. The discovery stage
produced artifacts such as inventory, code analysis, architecture, domain model, state machines,
dependencies, questions, gaps, and confidence report. The migration stage produced a briefing,
paradigm and topology decisions, target business rules, migration strategy, risk register, cutover
plan, target architecture, domain model, data model, data migration plan, parity specifications,
Gherkin tests, and coding handoff.

Figure 3 summarizes the execution. The most important intermediate result was the transition
from a system without tests to a set of specification artifacts and 53 Gherkin parity scenarios,


10

![](../images/source-p11-1.png)











Figure 3: Instantiation of the Reversa pipeline in the ATM case study. The COBOL legacy system
feeds discovery, the artifacts in `_reversa_sdd/` guide migration, and the parity specifications
guide the Go reconstruction.


**Spec** **Confirmed** **Inferred** **Gap** **Index**


`menu` 32 1 0 98.5%
`conta` 129 6 0 97.8%
`extrato` 124 9 1 95.9%
`util` 115 4 2 96.7%
`kbdread` 90 4 0 97.9%


Active total 490 24 3 97.1%


Table 5: Distribution of the internal confidence index for claims in the active scope of the case
study.


distributed across login, balance, withdrawal, deposit, transfer, statement, monetary formatting,
and keyboard masking. These scenarios act as a bridge between reverse documentation and
executable reconstruction.


**5.3** **Confidence,** **gaps,** **and** **reconstruction**


The confidence report classified 517 claims in the active scope. Of this total, 490 were marked
as confirmed, 24 as inferred, and 3 as gaps. Using the operational rule adopted in the study,
where confirmed claims are worth 1.0 and inferred claims are worth 0.5, the calculated internal
confidence index was 97.1%. This index summarizes the classification assigned by the pipeline
and should not be interpreted as factual precision, because there was no external audit of the
claims. Table 5 presents the distribution by module.

In addition to claim-level gaps, the process registered 10 project gaps: 3 critical, 3 moderate, 2
cosmetic, and 2 out of scope. Five critical or moderate gaps were resolved by documented human
decision; three remained residual; and two were removed from the parity scope. This result
illustrates the expected function of Reversa: not only to increase the amount of documentation,
but to transform operational uncertainty into visible, prioritizable, and traceable items.

In reconstruction, the migration plan was organized into 11 tasks. At inventory time, 9
were completed, the Docker parity task was in progress, and the final cutover stage remained
pending, as summarized in Table 7. This partial execution prevents strong conclusions about
final migration success, but shows that the generated artifacts structured a Go implementation
sequence with packages, SQLite persistence, entry points, parity tests, and technical handoff.


**5.4** **Case** **interpretation**


The case study offers three preliminary observations. First, Reversa was able to decompose a
legacy system without tests into verifiable artifacts of domain, architecture, gaps, confidence,
and parity. Second, confidence marking helped separate confirmed behavior from inference and
absence of evidence. Third, the migration stage reused reverse documentation to produce a plan,
architectural decisions, and executable scenarios.


11

**Gap** **class** **Quantity** **Treatment** **in** **the** **study**


Critical 3 Resolved by documented human decision.
Moderate 3 Two resolved; one kept as residual.
Cosmetic 2 Kept as low-severity residuals.
Out of scope 2 Excluded from the parity scope.


Total 10 5 resolved, 3 residual, and 2 out of scope.


Table 6: Gaps registered in the case study by severity and treatment.


**Task** **group** **Status** **Produced** **evidence**


Bootstrap, utilities, keyboard, repository, 9 completed Go packages, SQLite, enstatement, account, logger, menu, and CLI try point, and domain
entry modules.

Parity with Docker and cross-execution In progress 53 Gherkin scenarios
and Parallel Run strategy.
Cutover, final validation, and Go release Pending Cutover plan and technical handoff.


Table 7: Summary status of reconstruction tasks at inventory time.


These findings should be interpreted cautiously. The case has only one system, a simple
domain, a single stakeholder, and an educational COBOL-to-Go migration. There is no controlled
comparison against a single agent, a conventional documentation tool, or execution without
specifications. Therefore, the case reinforces the plausibility of the framework and exemplifies its
metrics, but does not replace the comparative studies proposed in Section 4.

### **6 Discussion**


Reversa starts from a simple observation: coding agents can operate on real repositories, but
their utility depends on the quality of the context they receive. In legacy systems, this context
is rarely available as an explicit specification. The contribution of Reversa is to treat recovery
of this context as a proper engineering stage, not as an incidental instruction before asking an
agent to modify the system.

Traditional documentation and operational specification for agents have overlapping, but not
identical, objectives. Documentation aimed at humans can be narrative, selective, or pedagogical.
A coding agent needs more actionable contracts: behaviors to preserve, evidence that supports
claims, inferred rules, gaps that block safe implementation, and tasks derived from each analyzed
unit. Therefore, Reversa emphasizes traceability, confidence, and gaps. A fluent text may be
comfortable for human reading and still be dangerous as input to automation if it presents fragile
inferences as facts.

The multi-agent decomposition in Reversa does not claim that multiple agents are always
superior to a single agent. The reason for separating Scout, Archaeologist, Detective, Architect,
Writer, and Reviewer is to create checkpoints between different tasks: mapping the surface,

extracting rules, synthesizing architecture, writing specifications, and reviewing confidence. This
separation makes the process more auditable, because an incorrect claim can be traced to the
stage in which it was introduced.

The COBOL-to-Go ATM study illustrates this difference. The pipeline did not only produce
narrative documentation; it classified claims by confidence, registered gaps, organized human
decisions, and derived parity scenarios. Although exploratory and partial, the case shows that
the main output of Reversa is an operational basis for acting on the legacy system, not a static
report separated from migration.


12

The paper should be read as the presentation of a framework, an evaluation protocol, and
an exploratory case study, not as a conclusive demonstration of effectiveness. Artifact quality
depends on agents, prompts, the chosen engine, the analyzed project, and the availability of
evidence. Projects with highly dynamic code, rules hidden in databases, or production-dependent
behavior may require additional instruments. Reversa does not remove these difficulties; it offers
a way to make them visible, traceable, and treatable.

### **7 Threats to Validity**


This section summarizes threats to the validity of the study and delimits the scope of the
conclusions. Because the paper presents a framework with a first exploratory instantiation, these
threats are central to interpreting the results.

**Internal** **validity.** The ATM study was conducted without a controlled comparison against
a single agent, a conventional documentation tool, or an execution without prior specifications.
Therefore, it is not possible to isolate how much of the observed progress resulted from Reversa,
stakeholder knowledge, domain simplicity, or human decisions made during migration. The
internal confidence index was also computed from the classification produced by the pipeline
itself, not by an independent audit.

**Construct** **validity.** Metrics such as confidence distribution, gaps, and completed tasks
capture operational properties of the artifacts, but they do not directly measure factual accuracy,
utility for agents, or final migration success. In the ATM case, expert precision and utility
in downstream tasks were proposed as protocol metrics, but have not yet been measured in a
controlled way.

**External** **validity.** The analyzed case involves an educational system in a simplified banking
domain, with a single stakeholder, no production use, no preexisting tests, and a reduced scope
of COBOL modules. Therefore, the results should not be generalized automatically to industrial
legacy systems, regulated domains, larger teams, codebases with production-dependent behavior,
or projects with complex external integrations.

**Conclusion** **validity.** The Go reconstruction was partial at inventory time: 9 of 11
tasks were completed, parity with Docker was in progress, and cutover remained pending.
Consequently, the study supports only exploratory evidence of plausibility and process structuring,
not conclusive evidence of final parity, cost reduction, improved agent performance, or superiority
over alternatives.

### **8 Conclusion**


Legacy systems concentrate operational knowledge that frequently does not exist as explicit
specification. At the same time, coding agents depend on context, correctness criteria, and
behavioral contracts to perform maintenance, migration, or evolution with lower risk. This
combination creates a practical gap: before automating changes in legacy systems, it is necessary
to recover and organize operational knowledge in a traceable and reviewable way.

This paper presented Reversa, a reverse documentation engineering framework for transforming legacy software into traceable operational specifications for AI agents. The proposal combines
an installable CLI, support for multiple agent engines, specialized agentic teams, artifacts under
`_reversa_sdd/`, SHA-256 manifest-based preservation, and an explicit model of confidence,

inference, and gaps. We also reported an exploratory case study on migrating an ATM from
COBOL to Go, in which the pipeline produced specifications, gaps, a confidence report, parity
scenarios, and a reconstruction plan. Final parity and cutover were not completed in this version
of the study. The central contribution is not to generate more documentation, but to reposition
recovered documentation as an operational contract for agents that will act on the system.


13

The paper makes five contributions. First, we define reverse documentation engineering in
the context of legacy systems and AI agents. Second, we describe Reversa as a multi-agent
framework for converting existing code into operational specifications. Third, we present a
confidence and gaps model to prevent fragile inferences from being treated as facts. Fourth, we
detail an architecture that is portable across engines and preserves the legacy project. Fifth, we
propose an evaluation protocol and instantiate it in an exploratory COBOL–Go case study.

The main limitation of this version is the absence of broad empirical validation. Therefore,
Reversa should be interpreted as a framework with first exploratory evidence, not as conclusive
evidence of superiority over alternative approaches. Next steps are to execute additional case
studies in legacy projects, evaluate the artifacts with experts, compare the framework against
single-agent and conventional-documentation baselines, measure utility in downstream tasks, and
refine the metrics for coverage, traceability, confidence, and cost.

As future work, we plan to extend the initial study to legacy projects across different domains,
languages, and degrees of prior documentation. This extension should include auditable artifact
packages, independent artifact review, controlled comparison with baselines, downstream tasks
executed by coding agents, and analysis of the cost of maintaining specifications over new changes.
The goal is to transform the proposal presented here into systematic evidence about the role of
reverse documentation engineering in AI-agent-assisted maintenance, migration, and evolution.

### **Generative AI Use Statement**


The author conducted the research and wrote the manuscript. During the preparation of this study,
however, the author used Grammarly tools to improve textual agreement and OpenAI/Codex
to support text structuring and translation into English. After using these tools/services, the
author reviewed and edited the content as needed and takes full responsibility for the content of
the publication.

### **References**


[1] Chetan Arora, John Grundy, and Mohamed Abdelrazek. Advancing requirements engineering

through generative ai: Assessing the role of llms. Generative AI for Effective Software
Development, 2024. doi: `[10.1007/978-3-031-55642-5_6](https://doi.org/10.1007/978-3-031-55642-5_6)` .


[2] Wesley Klewerton Guez Assuncao, Luciano Marchezan, Alexander Egyed, and Rudolf Ramler.

Contemporary software modernization: Perspectives and challenges to deal with legacy
systems, 2024. doi: `[10.48550/arXiv.2407.04017](https://doi.org/10.48550/arXiv.2407.04017)` .


[3] Mihir Athale and Vishal Vaddina. Knowledge graph based repository-level code generation. In

_2025_ _IEEE/ACM_ _International_ _Workshop_ _on_ _Large_ _Language_ _Models_ _for_ _Code_ _(LLM4Code)_,
pages 169–176, 2025. doi: `[10.1109/LLM4Code66737.2025.00026](https://doi.org/10.1109/LLM4Code66737.2025.00026)` .


[4] Jacob Austin, Augustus Odena, Maxwell Nye, Maarten Bosma, Henryk Michalewski, David

Dohan, Ellen Jiang, Carrie Cai, Michael Terry, Quoc Le, and Charles Sutton. Program
synthesis with large language models, 2021. doi: `[10.48550/arXiv.2108.07732](https://doi.org/10.48550/arXiv.2108.07732)` .


[5] Ragib Shahariar Ayon and Shibbir Ahmed. AutoReSpec: A framework for generating

specification using large language models, 2026. doi: `[10.48550/arXiv.2604.03758](https://doi.org/10.48550/arXiv.2604.03758)` .


[6] Len Bass, Paul Clements, and Rick Kazman. _Software_ _Architecture_ _in_ _Practice_ . Addison
Wesley Professional, 4 edition, 2021.


[7] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto,

Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, Alex Ray,


14

Raul Puri, Gretchen Krueger, Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela Mishkin,
Brooke Chan, Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea Power, Lukasz Kaiser, Mohammad Bavarian, Clemens Winter, Philippe Tillet, Felipe Petroski Such, Dave Cummings,
Matthias Plappert, Fotios Chantzis, Elizabeth Barnes, Ariel Herbert-Voss, William Hebgen
Guss, Alex Nichol, Alex Paino, Nikolas Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji,
Shantanu Jain, William Saunders, Christopher Hesse, Andrew N. Carr, Jan Leike, Josh
Achiam, Vedant Misra, Evan Morikawa, Alec Radford, Matthew Knight, Miles Brundage,
Mira Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario Amodei, Sam McCandlish,
Ilya Sutskever, and Wojciech Zaremba. Evaluating large language models trained on code,
2021. doi: `[10.48550/arXiv.2107.03374](https://doi.org/10.48550/arXiv.2107.03374)` .


[8] Nilesh Dhulshette, Sapan Shah, and Vinay Kulkarni. Hierarchical repository-level code

summarization for business applications using local llms. In _2025_ _IEEE/ACM_ _International_
_Workshop_ _on_ _Large_ _Language_ _Models_ _for_ _Code_ _(LLM4Code)_, pages 145–152, 2025. [doi:](https://doi.org/10.1109/LLM4Code66737.2025.00023)

`[10.1109/LLM4Code66737.2025.00023](https://doi.org/10.1109/LLM4Code66737.2025.00023)` .


[9] Colin Diggs, Michael Doyle, Amit Madan, Siggy Scott, Emily Escamilla, Jacob Zimmer,

Naveed Nekoo, Paul Ursino, Michael Bartholf, Zachary Robin, Anand Patel, Chris Glasz,
William Macke, Paul Kirk, Jasper Phillips, Arun Sridharan, Doug Wendt, Scott Rosen,

Nitin Naik, Justin F. Brunelle, and Samruddhi Thaker. Leveraging llms for legacy code
modernization: Challenges and opportunities for llm-generated documentation, 2024. [doi:](https://doi.org/10.48550/arXiv.2411.14971)
`[10.48550/arXiv.2411.14971](https://doi.org/10.48550/arXiv.2411.14971)` .


[10] Hao Ding, Ziwei Fan, Ingo Guehring, Gaurav Gupta, Wooseok Ha, Jun Huan, Linbo Liu,

Behrooz Omidvar-Tehrani, Shiqi Wang, and Hao Zhou. Reasoning and planning with large
language models in code development. In _Proceedings_ _of_ _the_ _30th_ _ACM_ _SIGKDD_ _Conference_
_on_ _Knowledge_ _Discovery_ _and_ _Data_ _Mining_, pages 6480–6490, 2024. doi: `[10.1145/3637528.](https://doi.org/10.1145/3637528.3671452)`

`[3671452](https://doi.org/10.1145/3637528.3671452)` .


[11] Tobias Eisenreich, Nicholas Friedlaender, and Stefan Wagner. Leveraging large language

models for use case model generation from software requirements. In _2025_ _40th_ _IEEE/ACM_
_International_ _Conference_ _on_ _Automated_ _Software_ _Engineering_ _Workshops_ _(ASEW)_, pages
221–227, 2025. doi: `[10.1109/ASEW67777.2025.00050](https://doi.org/10.1109/ASEW67777.2025.00050)` .


[12] Muhammet Kursat Gormez, Murat Yilmaz, and Paul M. Clarke. Large language models for

software engineering: A systematic mapping study. In _Software_ _Process_ _Improvement_ _and_
_Capability_ _Determination_, pages 78–93. Springer, 2024. doi: `[10.1007/978-3-031-71139-8_](https://doi.org/10.1007/978-3-031-71139-8_5)`

`[5](https://doi.org/10.1007/978-3-031-71139-8_5)` .


[13] Xinyi Hou, Yanjie Zhao, Yue Liu, Zhou Yang, Kailong Wang, Li Li, Xiapu Luo, David

Lo, John Grundy, and Haoyu Wang. Large language models for software engineering: A
systematic literature review. _ACM_ _Transactions_ _on_ _Software_ _Engineering_ _and_ _Methodology_,
33(8):1–79, 2024. doi: `[10.1145/3695988](https://doi.org/10.1145/3695988)` .


[14] ISO/IEC/IEEE. Iso/iec/ieee 42010:2022, software, systems and enterprise - architecture

description, 2022.


[15] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press,

and Karthik Narasimhan. SWE-bench: Can language models resolve real-world github
issues? In _The_ _Twelfth_ _International_ _Conference_ _on_ _Learning_ _Representations_, 2024. [doi:](https://doi.org/10.48550/arXiv.2310.06770)
`[10.48550/arXiv.2310.06770](https://doi.org/10.48550/arXiv.2310.06770)` .


[16] Marcus Kessel and Colin Atkinson. Morescient gai for software engineering, 2024. [doi:](https://doi.org/10.48550/arXiv.2406.04710)

`[10.48550/arXiv.2406.04710](https://doi.org/10.48550/arXiv.2406.04710)` .


15

[17] Hiroyuki Kirinuki. CEGen: Cause-effect graph generation using large language models. In

_2024_ _31st_ _Asia-Pacific_ _Software_ _Engineering_ _Conference_ _(APSEC)_, pages 521–522, 2024.
doi: `[10.1109/APSEC65559.2024.00073](https://doi.org/10.1109/APSEC65559.2024.00073)` .


[18] Madhava Krishna, Bhagesh Gaur, Arsh Verma, and Pankaj Jalote. Using llms in software

requirements specifications: An empirical evaluation. In _2024_ _IEEE_ _32nd_ _International_
_Requirements_ _Engineering_ _Conference_ _(RE)_, pages 475–483, 2024. doi: `[10.1109/RE59067.](https://doi.org/10.1109/RE59067.2024.00056)`

`[2024.00056](https://doi.org/10.1109/RE59067.2024.00056)` .


[19] Jingyue Li and Andre Storhaug. Reproducible, explainable, and effective evaluations of

agentic ai for software engineering, 2026. doi: `[10.48550/arXiv.2604.01437](https://doi.org/10.48550/arXiv.2604.01437)` .


[20] Junwei Liu, Kaixin Wang, Yixuan Chen, Xin Peng, Zhenpeng Chen, Lingming Zhang, and

Yiling Lou. Large language model-based agents for software engineering: A survey. _ACM_
_Transactions_ _on_ _Software_ _Engineering_ _and_ _Methodology_, 2026. doi: `[10.1145/3796507](https://doi.org/10.1145/3796507)` .


[21] Zhuang Liu, Hailong Wang, Tongtong Xu, and Bei Wang. RAG-driven multiple assertions

generation with large language models. _Empirical_ _Software_ _Engineering_, 30(4), 2025. [doi:](https://doi.org/10.1007/s10664-025-10641-1)
`[10.1007/s10664-025-10641-1](https://doi.org/10.1007/s10664-025-10641-1)` .


[22] Qinyu Luo, Yining Ye, Shihao Liang, Zhong Zhang, Yujia Qin, Yaxi Lu, Yesai Wu, Xin

Cong, Yankai Lin, Yingli Zhang, Xiaoyin Che, Zhiyuan Liu, and Maosong Sun. RepoAgent:
An llm-powered open-source framework for repository-level code documentation generation,
2024. doi: `[10.48550/arXiv.2402.16667](https://doi.org/10.48550/arXiv.2402.16667)` .


[23] William Macke and Michael Doyle. Testing the effect of code documentation on large language

model code understanding. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_
_NAACL_ _2024_, pages 1044–1050, 2024. doi: `[10.18653/v1/2024.findings-naacl.66](https://doi.org/10.18653/v1/2024.findings-naacl.66)` .


[24] Arsalan Masoudifard, Mohammad Mowlavi Sorond, Moein Madadi, Mohammad Sabokrou,

and Elahe Habibi. Integrating graph retrieval augmented generation method with large
language models to improve software requirement specification, 2024. doi: `[10.2139/ssrn.](https://doi.org/10.2139/ssrn.4961380)`
`[4961380](https://doi.org/10.2139/ssrn.4961380)` .


[25] Thakshila Imiya Mohottige, Artem Polyvyanyy, Colin J. Fidge, Rajkumar Buyya, and

Alistair Barros. Reengineering software systems into microservices: State-of-the-art and
future directions. _Information_ _and_ _Software_ _Technology_, 183:107732, 2025. doi: `[10.1016/j.](https://doi.org/10.1016/j.infsof.2025.107732)`
`[infsof.2025.107732](https://doi.org/10.1016/j.infsof.2025.107732)` .


[26] Chen Qian, Wei Liu, Hongzhang Liu, Nuo Chen, Yufan Dang, Jiahao Li, Cheng Yang,

Weize Chen, Yusheng Su, Xin Cong, Juyuan Xu, Dahai Li, Zhiyuan Liu, and Maosong Sun.

ChatDev: Communicative agents for software development. In _Proceedings_ _of_ _the_ _62nd_
_Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_,

pages 15174–15186, 2024. doi: `[10.18653/v1/2024.acl-long.810](https://doi.org/10.18653/v1/2024.acl-long.810)` .


[27] Andre Reis and Alberto Rodrigues da Silva. XIS-Reverse: A model-driven reverse engineering

approach for legacy information systems. In _Proceedings_ _of_ _the_ _5th_ _International_ _Conference_
_on_ _Model-Driven_ _Engineering_ _and_ _Software_ _Development_, pages 196–207, 2017. [doi:](https://doi.org/10.5220/0006271501960207) `10.`

`[5220/0006271501960207](https://doi.org/10.5220/0006271501960207)` .


[28] John E. Robert, Ipek Ozkaya, and Douglas C. Schmidt. Transforming software engineering

and software acquisition with large language models. Artificial Intelligence and Large
Language Models, 2026. doi: `[10.1201/9781003492252-7](https://doi.org/10.1201/9781003492252-7)` .


[29] Valerio Terragni, Annie Vella, Partha Roop, and Kelly Blincoe. The future of ai-driven

software engineering, 2024. doi: `[10.48550/arXiv.2406.07737](https://doi.org/10.48550/arXiv.2406.07737)` .


16

[30] Fangchao Tian, Tianlu Wang, Peng Liang, Chong Wang, Arif Ali Khan, and Muhammad Ali

Babar. The impact of traceability on software maintenance and evolution: A mapping study.
_Journal_ _of_ _Software:_ _Evolution_ _and_ _Process_, 33(10), 2021. doi: `[10.1002/smr.2374](https://doi.org/10.1002/smr.2374)` .


[31] Zhiyuan Wan, Yun Zhang, Xin Xia, Yi Jiang, and David Lo. Software architecture in practice:

Challenges and opportunities. In _Proceedings_ _of_ _the_ _31st_ _ACM_ _Joint_ _European_ _Software_
_Engineering_ _Conference_ _and_ _Symposium_ _on_ _the_ _Foundations_ _of_ _Software_ _Engineering_, pages
1457–1469, 2023. doi: `[10.1145/3611643.3616367](https://doi.org/10.1145/3611643.3616367)` .


[32] Renxi Wang, Haonan Li, Xudong Han, Yixuan Zhang, and Timothy Baldwin. Learning from

failure: Integrating negative examples when fine-tuning large language models as agents,
2024. doi: `[10.48550/arXiv.2402.11651](https://doi.org/10.48550/arXiv.2402.11651)` .


[33] Zheer Wang. Advancements and challenges of large language model-based code generation

and completion. In _Proceedings_ _of_ _the_ _1st_ _International_ _Conference_ _on_ _Modern_ _Logistics_
_and_ _Supply_ _Chain_ _Management_, pages 208–213, 2024. doi: `[10.5220/0013271800004558](https://doi.org/10.5220/0013271800004558)` .


[34] Zi Wang, Xiaoyu Zhu, Hongqiang Wang, Yichun Yu, and Yuqing Lan. KerSpecGen:
Co-piloting formal kernel specification synthesis with refined knowledge graphs and large language models. _PLOS_ _ONE_, 20(12):e0338821, 2025. doi: `[10.1371/journal.pone.0338821](https://doi.org/10.1371/journal.pone.0338821)` .


[35] Hironori Washizaki, Yann-Gaël Guéhéneuc, and Foutse Khomh. ProMeTA: A taxonomy

for program metamodels in program reverse engineering. _Empirical_ _Software_ _Engineering_,
23:2323–2358, 2018. doi: `[10.1007/s10664-017-9592-3](https://doi.org/10.1007/s10664-017-9592-3)` .


[36] Nick Wienholt. Prompt engineering with ai coding agents. GitHub Copilot and AI Coding

Tools in Practice, 2025. doi: `[10.1007/979-8-8688-1784-7_4](https://doi.org/10.1007/979-8-8688-1784-7_4)` .


[37] Danning Xie, Byungwoo Yoo, Nan Jiang, Mijung Kim, Lin Tan, Xiangyu Zhang, and Judy S.

Lee. How effective are large language models in generating software specifications? In
_2025_ _IEEE_ _International_ _Conference_ _on_ _Software_ _Analysis,_ _Evolution_ _and_ _Reengineering_
_(SANER)_, 2025. doi: `[10.1109/SANER64311.2025.00014](https://doi.org/10.1109/SANER64311.2025.00014)` .


[38] John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik

Narasimhan, and Ofir Press. SWE-agent: Agent-computer interfaces enable automated
software engineering. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _37_, pages
50528–50652, 2024. doi: `[10.52202/079017-1601](https://doi.org/10.52202/079017-1601)` .


[39] YuBo Zhang, KaiChun Yao, LiBo Zhang, and Chen Zhao. RepoCBench: A benchmark for

c-oriented repository-level code generation with large language models and agents, 2025.
doi: `[10.2139/ssrn.5886003](https://doi.org/10.2139/ssrn.5886003)` .


[40] Wayne Xin Zhao, Kun Zhou, Junyi Li, Tianyi Tang, Xiaolei Wang, Yupeng Hou, Yingqian

Min, Beichen Zhang, Junjie Zhang, Zican Dong, Yifan Du, Chen Yang, Yushuo Chen,
Zhipeng Chen, Jinhao Jiang, Ruiyang Ren, Yifan Li, Xinyu Tang, Zikang Liu, Peiyu
Liu, Jian-Yun Nie, and Ji-Rong Wen. A survey of large language models, 2023. [doi:](https://doi.org/10.48550/arXiv.2303.18223)
`[10.48550/arXiv.2303.18223](https://doi.org/10.48550/arXiv.2303.18223)` .


[41] Zibin Zheng, Kaiwen Ning, Yanlin Wang, Jingwen Zhang, Dewu Zheng, Mingxi Ye, and

Jiachi Chen. A survey of large language models for code: Evolution, benchmarking, and
future trends, 2023. doi: `[10.48550/arXiv.2311.10372](https://doi.org/10.48550/arXiv.2311.10372)` .


[42] T. Zhu, L. C. Cordeiro, and Y. Sun. ReqInOne: A large language model-based agent for

software requirements specification generation. In _Proceedings_ _of_ _the_ _IEEE_ _International_
_Conference_ _on_ _Requirements_ _Engineering_, pages 449–457, 2025. doi: `[10.1109/RE63999.](https://doi.org/10.1109/RE63999.2025.00054)`

`[2025.00054](https://doi.org/10.1109/RE63999.2025.00054)` .


17

