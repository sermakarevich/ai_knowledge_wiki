# From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents

## From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents

Sanderson Oliveira de Macedo

_Federal_ _Institute_ _of_ _Goias_
```
            sanderson.macedo@ifg.edu.br

```

June 4, 2026


**Abstract**


AI tools for programming are no longer just autocomplete or chat assistants: they organize
themselves as development frameworks, with process, roles, artifacts and verification. Recent
surveys map agents and LLMs for software engineering, but a study centered on the operational
frameworks that turn these capabilities into process is missing. We ran a directed search of
primary sources, with a functional inclusion criterion and traction measurement, and selected
six frameworks: GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec
Kitty and Reversa. Each attacks AI development through a different path: spec-driven
development in full and lightweight variants, agent-driven agile planning, context engineering
over the agent, worktree isolation and review, and recovery of operational specifications from
legacy systems. Our central contribution is a six-dimension process taxonomy: specification,
context, roles, execution, validation and portability, with a scoring rubric that turns it
into a replicable instrument. We apply it to the six frameworks and an out-of-sample case,
Spec-Flow. Two results stand out. Among frameworks that already adopt some process there
is convergence: the isolated prompt loses centrality, and persistent artifacts, work contracts,
traceability and human review become mechanisms that reduce ambiguity and coordinate
agents. And no framework strongly covers all six dimensions, exposing a structural trade-off
between process depth and portability across agents. We also found recurring risks: drift
between specification and code, excessive trust in generated artifacts, fragility of community
extensions, platform dependence and a lack of benchmarks for the complete process. We
close with a research agenda for empirical evaluation, focused on intermediate-quality metrics,
context governance, installation security and reproducibility.


**Keywords:** AI software development; AI agents; specification; software engineering; agentic
frameworks; comparative study of frameworks.





### **1 Introduction**


Software development advances through leaps in abstraction and automation. High-level languages, integrated development environments, version control, automated testing and continuous
integration have, step by step, moved part of the manual effort to the tool. Language models
continue this trajectory. AI started as autocomplete and pointwise code generation, supporting
the programmer without changing how the work is organized [14].

Then came command-line development agents: Claude Code, OpenAI Codex CLI and Gemini
CLI. They run an agentic loop. They receive an objective, plan, edit files, run commands and
tests, read the result and iterate until done [18, 16]. The unit of interaction is no longer the
isolated prompt; it becomes an autonomous session over the repository. The agent alone does not
guarantee process. Without specification, traceability, defined roles and validation, the session


1

reproduces, at a larger scale, the problems of pointwise interaction: lost context, unrecorded
decisions, difficult review [29].

Frameworks supporting AI software development attack this gap. We call a framework a
structured set of artifacts, commands, roles, templates, workflows or policies that runs over the
agent to organize whoever uses it. Using the agent directly is one thing; a framework is another:
it defines how to collect context, how to record a decision, what role the agent takes at each
step, when a human reviews and what evidence remains. The recent examples vary widely. The
BMAD Method organizes planning, architecture and implementation into phases and specialized
agents [4, 5]. GitHub Spec Kit operationalizes Spec-Driven Development and treats specifications
as a central artifact that feeds plans, tasks and implementation [11, 10]. Reversa starts from the
other end: it uses reverse documentation engineering to turn legacy software into operational
specifications that the agent consumes [19].

Despite the popularity, there is no consensus on how to compare these frameworks. Some
are methodologies, others toolkits, others community extensions. Some start from product
and requirements; others, from legacy code; others, from commands and workflows over the
agent. Recent surveys organized the field of software agents by tasks, benchmarks and internal
components [18, 29, 16]; practical guides compare Spec-Driven Development tools by market
criteria [7, 22]. But comparing by number of agents, number of commands or repository stars
is not enough: none of this captures the function each mechanism plays in the engineering
process. This article fills the gap with four contributions: a six-dimension process taxonomy
that makes portability across agents an explicit criterion, absent from product comparisons;
its application to a set of frameworks of greatest traction that confronts, in the same analysis,
greenfield specification-driven development and the recovery of specifications from legacy systems
through reverse engineering; a map of recurring risks; and an empirical research agenda. We
detail each one at the end of the section.

Our hypothesis is that the central value of these frameworks lies less in automating the
writing of code and more in how they structure the cognitive and operational work around
the agent. The question stops being “which model writes better code?” and becomes “which
process lets humans and agents keep context, traceability and control over changes?”. This
brings the frameworks back to classic concerns of software engineering: specification, traceability,
architecture, review, validation and maintenance [28, 14].

The research questions that guide this study are:


- **RQ1:** Which architectural dimensions distinguish frameworks supporting AI software development?


- **RQ2:** Which frameworks that help users of development agents to develop software with AI
can be identified by a directed search of primary sources and recent grey literature?


- **RQ3:** Which risks and gaps remain when these frameworks are used in real projects?


- **RQ4:** Which research agenda can support empirical evaluation, comparison and governance
of these frameworks?


There are four contributions. The first is a six-dimension process taxonomy to analyze
frameworks supporting AI software development. One dimension is portability across agents,
which existing product comparisons do not make explicit. A scoring rubric accompanies the
taxonomy and turns it into an instrument replicable from explicit criteria, not just a descriptive
vocabulary. The second contribution applies this instrument to a set of frameworks of greatest
traction. The set covers two extremes that rarely appear in the same analysis: greenfield
specification-driven development (Spec Kit, OpenSpec, BMAD, GSD and Spec Kitty) and
the recovery of operational specifications from legacy systems through reverse documentation
engineering (Reversa). We also include an out-of-sample case, Spec-Flow, to test the generality


2

of the instrument. The central result is simple: no framework strongly covers all six dimensions.
There is a structural trade-off between process depth and portability. The third contribution
discusses recurring risks of specification, autonomy, extensibility and evaluation. The fourth
draws a research agenda for the field to move from demonstrations and usage reports to empirical
evaluations of the complete process.
