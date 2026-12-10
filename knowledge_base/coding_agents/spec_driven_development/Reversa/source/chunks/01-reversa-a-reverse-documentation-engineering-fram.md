# Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents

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
