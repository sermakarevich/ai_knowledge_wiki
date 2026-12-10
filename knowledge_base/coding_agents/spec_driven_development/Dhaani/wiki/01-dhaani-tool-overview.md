> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Dhaani: A Data-Flow-Driven Tool for Greenfield Construction and Brownfield Modernisation
**In one sentence:** Dhaani is a free local-first desktop application that makes an annotated data-flow diagram (ADFD) the inspectable, editable contract between intent and implementation for greenfield program construction (Build) and brownfield Fortran-repository modernisation (Migrate).
## Key points
- Dhaani addresses end-to-end prompts leaving developers with little control over decomposition, interfaces, or assumptions that must survive later revisions, by making decomposition, data dependencies, and module contracts visible before code is accepted.
- Its central artifact is the annotated data-flow diagram (ADFD): a directed graph of processes, data stores, external entities, typed flows, per-process specifications, and pre/post-conditions that is editable, saved with the project, and used to order work.
- The greenfield workflow (Build) turns natural-language requirements into a typed graph, reviews process specifications and pre/post-conditions, ratifies generated modules, and proceeds in dependency order for Python or .NET (C#).
- The brownfield workflow (Migrate) uses source inference to recover an ADFD from a Fortran repository, performs target generation in bounded dependency groups, and exposes source–target alignment, generated code, errors, time, token use, and cost.
- Dhaani keeps code and artifacts on the user's machine and supports cloud or locally hosted models, with pre-built installers and usage instructions freely available.
- Two scientific synthesis case studies produced executable systems where matched low/no-code baselines failed or were substantially less accurate.
- On 50 open-source Fortran repositories, the migration workflow made all 382 fixed source-oracle probes runnable and passed 327 (85.6%), while two direct translation baselines each passed 83 (21.7% of planned probes).
- Human ratification is organized as bounded work against the explicit artifact rather than a monolithic response, with each round retained as ratify, revise, refute, or reject.
---
## Abstract
**Covers:** Title, authors, abstract, index terms

Dhaani is presented by Shraddha Surana and Ashwin Srinivasan (Department of Computer Science and Information Systems, BITS Pilani, K. K. Birla Goa Campus). Corresponding author: Shraddha Surana.

The abstract states:

> "Large language models can generate plausible code quickly, but an end-to-end prompt leaves developers with little control over decomposition, interfaces, or the assumptions that must survive later revisions."

Dhaani is described as:

> "a free desktop application for greenfield program construction and brownfield repository modernisation. It makes an annotated data-flow diagram (ADFD) the inspectable contract between intent and implementation."

Reported results in the abstract:

| Evaluation | Result stated in chunk |
|---|---|
| Scientific synthesis case studies | Two case studies produced executable systems where matched low/no-code baselines failed or were substantially less accurate |
| 50 open-source Fortran repositories, fixed source-oracle probes | All 382 probes made runnable; 327 passed (85.6%) |
| Two direct translation baselines | Each passed 83 (21.7% of planned probes) |

Tool and usage guide: https://shraddhasurana.github.io/dhaani/ . Video: https://youtu.be/SShWwOMgJ9c.

Index terms: LLM-based software engineering, program synthesis, repository modernisation, human–AI collaboration, scientific software.

## Motivation and Contribution
**Covers:** Section I. Motivation and Contribution

Code-generating models can improve developer productivity, yet developers often alternate between accelerated exploration and careful verification. The risk is amplified for scientific software: domain assumptions span data acquisition, transformation, modelling, validation, and reporting, while a plausible-looking port may silently change array, state, or numerical semantics. The chunk notes LLM-generated translations have been shown to introduce non-trivial bugs.

Dhaani addresses, verbatim:

> "the engineering problem between a natural-language goal and trustworthy modules: making decomposition, data dependencies, and module contracts visible before code is accepted."

Unlike a one-shot prompt or an ephemeral chat plan, the same ADFD artifact is editable, saved with the project, and used to order work. The approach extends structured-analysis DFDs from documentation to an active generation and migration boundary.

Intended users are:

- (i) scientists and data practitioners constructing greenfield procedural pipelines;
- (ii) software engineers who want a reviewable LLM-assisted modularisation workflow;
- (iii) maintainers modernising brownfield repositories.

The demonstration contributes:

- an ADFD-centered development environment in which system structure, typed interfaces, conditions, and dependencies remain inspectable and editable as implementation proceeds;
- human ratification organized as bounded work against that explicit artifact rather than a monolithic response;
- a local-first product surface that preserves provenance and separates operational diagnostics from independent behavioural evidence.

The chunk states prior studies used the tool for scientific-system construction, controlled IPARC synthesis tasks, and repository migration, while this paper focuses on Dhaani as the usable realization of the broader concept:

> "an explicit ADFD is the primary working artifact through which developers inspect, revise, generate, execute, and preserve decisions about software."

Greenfield construction and Migrate are two supported applications of this tool model. Figures 1 and 2 give separate high-level usage paths for them.

## Tool Workflow: ADFD-centered development model
**Covers:** Section II, opening paragraphs; Fig. 1 and Fig. 2

Dhaani treats the ADFD as the primary development object. Each saved graph records processes, typed inputs and outputs, stores, external entities, labeled flows, and editable pre/post-conditions. Declared flows expose eligible work and carry ratified upstream interfaces into bounded generation requests. For larger recovered graphs, strongly connected processes remain together while the component graph is topologically ordered into bounded groups.

![Greenfield project workflow: the user establishes and edits an ADFD, then generates, executes, and ratifies eligible processes in dependency order until the modular program is complete](images/source-p2-1.png)

Fig. 1. Greenfield project workflow. The user establishes and edits an ADFD, then generates, executes, and ratifies eligible processes in dependency order until the modular program is complete.

Fig. 2. Brownfield migration workflow. The user selects a repository and run settings; Migrate recovers an ADFD, generates the target in dependency groups, refines structural gaps, and exposes the saved result.

## Greenfield (Build): From Requirements to Modular Code
**Covers:** Section II.A. Greenfield (Build)

**From intent to an inspectable contract.** A user starts with a project name and free-form specification, optionally supplies a dataset path, and selects Python or .NET (C#). Alternatively, one of three bundled scientific projects can be cloned for immediate exploration. From the specification, Dhaani can draft an ADFD of processes, data stores, external entities, and labeled flows; the user can add, remove, reconnect, or rename these elements before any code is generated. *Auto-Generate Details* proposes per-process specifications, typed inputs and outputs, and pre/post-conditions, all of which remain editable. Optionally, user edits can receive an AI specification review. Multiple diagrams can be maintained within a project, laid out automatically, and exported as SVG. Fig. 3(a), for example, exposes the complete path and branches from Swiss-Prot retrieval to AMP-model evaluation (one of the scientific projects).

**Generate, execute, and ratify one process at a time.** Selecting a process in Build opens a bounded work item containing its responsibility, conditions, incoming and outgoing data, and ratified upstream interfaces. The assistant proposes code and an explanation, which the user assesses independently. Users can edit and execute proposal code from the application, discuss it with the assistant, accept it or provide focused revision feedback. Each round is retained as ratify, revise, refute, or reject, preserving why the module was accepted instead of reducing the decision to an ephemeral chat transcript. A successful ratification saves the module implementation and advances project progress; a failed execution or disputed explanation is localized to that module and can be corrected without regenerating the whole system. The retained history in Fig. 3(b) makes the model proposal, optional code and output views, human decision, and resulting completion state reviewable together.

**Assemble a dependency-consistent program.** The workflow view presents all modules in data-dependency order and, for each, shows its specification, conditions, data sources, dependencies, and interaction summary. Independent modules can be completed first, while downstream work receives reviewed interfaces and code from its predecessors. The chunk states this combines the speed of model generation with explicit checkpoints at the places where scientific assumptions, array shapes, units, or interface choices can otherwise propagate silently through a pipeline. The project sidebar and workflow-wide progress indicator make incomplete or unratified modules visible at a glance.

## Brownfield: From a Repository to a New Implementation
**Covers:** Section II.B. Brownfield (content present in chunk: recover intent; generate and refine with repository structure)

**Recover repository intent before generating a target.** The brownfield workflow, Migrate, currently migrates a local Fortran repository to Python. The user may name the run, select single-pass inference for fewer model calls or two-pass inference for a more detailed representation, and bound the inference and refinement iterations. Dhaani first constructs a compact static profile and performs *Source ADFD Inference*. The recovered graph makes processes, shared stores, external interactions, and cross-file data flows reviewable as one repository-level contract. Coverage checks identify important source elements not yet represented, and an optional checkpoint lets the user inspect or edit the graph before generation. The chunk states this addresses a central migration risk:

> "a plausible translation of each file can still omit repository behaviour or break interfaces that only become apparent across files."

**Generate and refine with repository structure.** *Target-Code Generation* organizes work into bounded dependency groups and produces Python modules in an order that preserves their relationships. It asks the model to implement named responsibilities and interfaces expressed by the source contract rather than to translate isolated files. Dhaani then infers an ADFD from the generated target and compares it with the source graph. Missing or additional processes, stores, and flows focus a bounded correction pass on structural gaps instead of restarting the migration. The chunk describes this round-trip check as an observable feedback mechanism for repository coverage and consistency.
