# Dhaani: A Data-Flow-Driven Tool for Greenfield Construction and Brownfield Modernisation

# Dhaani: A Data-Flow-Driven Tool for Greenfield Construction and Brownfield Modernisation

Shraddha Surana and Ashwin Srinivasan
Department of Computer Science and Information Systems

BITS Pilani, K. K. Birla Goa Campus, Goa 403726, India

_{_ p20220031, ashwin _}_ @goa.bits-pilani.ac.in
ORCID: 0000-0002-3009-3178; 0000-0002-4911-0038

Corresponding author: Shraddha Surana

_**Abstract**_ **—Large** **language** **models** **can** **generate** **plausible** **code**
**quickly,** **but** **an** **end-to-end** **prompt** **leaves** **developers** **with** **lit-**
**tle** **control** **over** **decomposition,** **interfaces,** **or** **the** **assumptions**
**that** **must** **survive** **later** **revisions.** **We** **present** **DHAANI,** **a** **free**
**desktop** **application** **for** **greenfield** **program** **construction** **and**
**brownfield repository modernisation. It makes an annotated data-**
**flow** **diagram** **(ADFD)** **the** **inspectable** **contract** **between** **intent**
**and** **implementation.** **In** **the** **greenfield** **workflow,** _**Build**_ **,** **a** **user**
**turns** **natural-language** **requirements** **into** **a** **typed** **graph,** **reviews**
**process** **specifications** **and** **pre/post-conditions,** **ratifies** **generated**
**modules,** **and** **proceeds** **in** **dependency** **order** **for** **Python** **or** **.NET**
**(C#).** **In** **the** **brownfield** **workflow,** _**Migrate**_ **uses** **source** **inference**
**to** **recover** **an** **ADFD** **from** **a** **Fortran** **repository,** **performs** **target**
**generation** **in** **bounded** **dependency** **groups,** **and** **exposes** **source–**
**target** **alignment,** **generated** **code,** **errors,** **time,** **token** **use,** **and**
**cost. The tool keeps code and artifacts on the user’s machine and**
**supports** **cloud** **or** **locally** **hosted** **models.** **Two** **scientific** **synthesis**
**case studies produced executable systems where matched low/no-**
**code** **baselines** **failed** **or** **were** **substantially** **less** **accurate.** **On** **50**
**open-source** **Fortran** **repositories,** **the** **migration** **workflow** **made**
**all** **382** **fixed** **source-oracle** **probes** **runnable** **and** **passed** **327**
**(85.6%);** **two** **direct** **translation** **baselines** **each** **passed** **83** **(21.7%**
**of planned probes). Pre-built installers and usage instructions are**
**freely** **available.** **Tool** **and** **usage** **guide:** **[https://shraddhasurana.](https://shraddhasurana.github.io/dhaani/)**
**[github.io/dhaani/.](https://shraddhasurana.github.io/dhaani/)** **Video:** **[https://youtu.be/SShWwOMgJ9c.](https://youtu.be/SShWwOMgJ9c)**

_**Index Terms**_ **—LLM-based software engineering, program syn-**
**thesis,** **repository** **modernisation,** **human–AI** **collaboration,** **scien-**
**tific** **software**

I. MOTIVATION AND CONTRIBUTION

Code-generating models can improve developer productivity [1], yet developers often alternate between accelerated exploration and careful verification [2]. The risk is amplified for
scientific software: domain assumptions span data acquisition,
transformation, modelling, validation, and reporting, while a
plausible-looking port may silently change array, state, or
numerical semantics. LLM-generated translations have indeed
been shown to introduce non-trivial bugs [3].

DHAANI addresses the engineering problem between a
natural-language goal and trustworthy modules: making decomposition, data dependencies, and module contracts visible
before code is accepted. Its central artifact is an _annotated_
_data-flow_ _diagram_ (ADFD): a directed graph of processes,
data stores, external entities, typed flows, per-process specifications, and pre/post-conditions. Unlike a one-shot prompt
or an ephemeral chat plan, the same artifact is editable, saved

with the project, and used to order work. The approach extends
structured-analysis DFDs [4] from documentation to an active
generation and migration boundary.

The intended users are (i) scientists and data practitioners
constructing greenfield procedural pipelines, (ii) software engineers who want a reviewable LLM-assisted modularisation
workflow, and (iii) maintainers modernising brownfield repositories. The demonstration contributes:

_•_ an ADFD-centered development environment in which
system structure, typed interfaces, conditions, and dependencies remain inspectable and editable as implementation proceeds;

_•_ human ratification organized as bounded work against
that explicit artifact rather than a monolithic response;
and

_•_ a local-first product surface that preserves provenance
and separates operational diagnostics from independent
behavioural evidence.

Prior studies used the tool for scientific-system construction, controlled IPARC synthesis tasks, and repository migration [5]–[7]. Those studies provide technical evidence for
particular uses of the ADFD. This paper instead focuses on
DHAANI as the usable realization of the broader concept: an
explicit ADFD is the primary working artifact through which
developers inspect, revise, generate, execute, and preserve
decisions about software. Greenfield construction and _Migrate_
are two supported applications of this tool model. Figures 1
and 2 give separate high-level usage paths for them.

II. TOOL WORKFLOW

**ADFD-centered** **development** **model.** DHAANI treats the
ADFD also as the primary development object. Each saved
graph records processes, typed inputs and outputs, stores, external entities, labeled flows, and editable pre/post-conditions.
Declared flows expose eligible work and carry ratified upstream interfaces into bounded generation requests. For larger
recovered graphs, strongly connected processes remain together while the component graph is topologically ordered into
bounded groups. The following workflows show how these
general tool capabilities are applied when development starts
from requirements or from an existing system.

![](../images/source-p2-1.png)

revision feedback

Fig. 1. Greenfield project workflow. The user establishes and edits an ADFD,
then generates, executes, and ratifies eligible processes in dependency order
until the modular program is complete.

|Build a static Inspect or edit<br>Select a local Fortran<br>profile and the ADFD<br>repository and<br>infer the at the optional<br>run options<br>source ADFD checkpoint<br>Inspect<br>Infer the Generate Python in<br>generated files,<br>target ADFD, dependency-<br>diagnostics, and<br>compare, and refine ordered groups<br>provenance|Inspect or edit<br>the ADFD<br>at the optional<br>checkpoint|
|---|---|
|Inspect<br>generated fles,<br>diagnostics, and<br>provenance|Inspect<br>generated fles,<br>diagnostics, and<br>provenance|

remaining structural gaps

Fig. 2. Brownfield migration workflow. The user selects a repository and
run settings; _Migrate_ recovers an ADFD, generates the target in dependency
groups, refines structural gaps, and exposes the saved result.

_A._ _Greenfield_ _(Build):_ _From_ _Requirements_ _to_ _Modular_ _Code_

**From intent to an inspectable contract.** A user starts with
a project name and free-form specification, optionally supplies
a dataset path, and selects Python or .NET (C#). Alternatively,
one of three bundled scientific projects can be cloned for
immediate exploration. From the specification, DHAANI can
draft an ADFD of processes, data stores, external entities, and
labeled flows; the user can add, remove, reconnect, or rename
these elements before any code is generated. _Auto-Generate_
_Details_ proposes per-process specifications, typed inputs and
outputs, and pre/post-conditions, all of which remain editable.
Optionally, user edits can receive an AI specification review.
Multiple diagrams can be maintained within a project, laid
out automatically, and exported as SVG. This makes decomposition and interface contracts visible rather than planning
decisions hidden inside an end-to-end prompt. Fig. 3(a), for
example, exposes the complete path and branches from SwissProt retrieval to AMP-model evaluation (one of the scientific
projects).

**Generate,** **execute,** **and** **ratify** **one** **process** **at** **a** **time.**
Selecting a process in Build opens a bounded work item
containing its responsibility, conditions, incoming and outgoing data, and ratified upstream interfaces. The assistant
proposes code and an explanation, which the user assesses
independently. Users can edit and execute proposal code from
the application, discuss it with the assistant, accept it or
provide focused revision feedback. Each round is retained as
ratify, revise, refute, or reject, preserving why the module was
accepted instead of reducing the decision to an ephemeral chat
transcript. A successful ratification saves the module implementation and advances project progress; a failed execution

or disputed explanation is localized to that module and can be
corrected without regenerating the whole system. The retained
history in Fig. 3(b) makes the model proposal, optional code
and output views, human decision, and resulting completion
state reviewable together.

**Assemble** **a** **dependency-consistent** **program.** The workflow view presents all modules in data-dependency order and,
for each, shows its specification, conditions, data sources,
dependencies, and interaction summary. Independent modules
can be completed first, while downstream work receives reviewed interfaces and code from its predecessors. This combines the speed of model generation with explicit checkpoints
at the places where scientific assumptions, array shapes, units,
or interface choices can otherwise propagate silently through
a pipeline. The project sidebar and workflow-wide progress
indicator make incomplete or unratified modules visible at a
glance.

_B._ _Brownfield:_ _From_ _a_ _Repository_ _to_ _a_ _New_ _Implementation_

**Recover** **repository** **intent** **before** **generating** **a** **target.**
The brownfield workflow, _Migrate_, currently migrates a local
Fortran repository to Python. The user may name the run,
select single-pass inference for fewer model calls or two-pass
inference for a more detailed representation, and bound the
inference and refinement iterations. DHAANI first constructs
a compact static profile and performs _Source_ _ADFD_ _Infer-_
_ence_ . The recovered graph makes processes, shared stores,
external interactions, and cross-file data flows reviewable as
one repository-level contract. Coverage checks identify important source elements not yet represented, and an optional
checkpoint lets the user inspect or edit the graph before
generation. This addresses a central migration risk: a plausible
translation of each file can still omit repository behaviour or
break interfaces that only become apparent across files.

**Generate** **and** **refine** **with** **repository** **structure.** _Target-_
_Code_ _Generation_ organizes work into bounded dependency
groups and produces Python modules in an order that preserves
their relationships. It asks the model to implement named
responsibilities and interfaces expressed by the source contract
rather than to translate isolated files. DHAANI then infers an
ADFD from the generated target and compares it with the
source graph. Missing or additional processes, stores, and
flows focus a bounded correction pass on structural gaps
instead of restarting the migration. This round-trip check is an
observable feedback mechanism for repository coverage and
consistency.
