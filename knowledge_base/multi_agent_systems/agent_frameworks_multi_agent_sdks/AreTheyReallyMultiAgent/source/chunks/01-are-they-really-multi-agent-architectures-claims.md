# **Are They Really Multi-Agent?** **Architectures, Claims, and Containers in LangGraph Systems**

## **Are They Really Multi-Agent?** **Architectures, Claims, and Containers in LangGraph Systems**

**Meriem Mastouri** [1] **, Emna Ksontini** [1] **, Amine Barrak** [2]

1University of North Carolina Wilmington, USA
2Oakland University, USA
aminebarrak@oakland.edu

**Abstract**

Large language model (LLM) agents are increasingly shaping software frameworks, benchmarks, and deployment platforms. However, the distinction between workflows and agents
remains inconsistent, and little is known about how multiagent systems are actually implemented, described, and deployed. In this paper, we conduct an empirical study of 443
open-source LangGraph systems that ship deployment artifacts. We examine their source-level architectures, compare
implemented architectures with repository claims, and investigate how logical agents map to container deployments. Our
findings reveal substantial gaps between claims and implementations. We find that 67.3% of systems are fixed workflows or single-agent applications, while 40.7% of systems
making architectural claims overstate their agent multiplicity.
Two-thirds of fixed-roster multi-agent systems hide agents beyond the outer graph, and only three systems assign an agent
role its own container. Moreover, multi-agent systems are substantially more likely to execute model-generated code, often
without isolation. These findings help researchers develop
more representative benchmarks and datasets, practitioners
assess agent architectures beyond advertised claims, and tool
and platform developers design analysis and deployment solutions that better reflect real-world agentic systems.

**1** **Introduction**

LLM agents are becoming building blocks of software systems, and research increasingly builds for them: failure taxonomies are derived from multi-agent traces (Cemri et al.
2025), agent operating systems schedule many agents at
once (Mei et al. 2025), and agent-to-agent protocols assume agents deployed as separate services (Linux Foundation
2026). All of this rests on knowing what an agent is and how
agents are implemented, composed and deployed in practice.

Yet “agent” has no agreed meaning. Surveys characterize
agents by their roles, capabilities or internal components (Xi
et al. 2025; Guo et al. 2024; Sumers et al. 2024), while
Anthropic separates them from workflows by who controls
execution: “Workflows are systems where LLMs and tools
are orchestrated through predefined code paths,” whereas
agents “are systems where LLMs dynamically direct their
own processes and tool usage” (Anthropic 2024). Several

Copyright © 2027, Association for the Advancement of Artificial
Intelligence (www.aaai.org). All rights reserved.

![](../images/source-p1-1.png)

![](../images/source-p1-2.png)

Figure 1: Code-directed (a, workflow) versus model-directed
(b, agent) execution.

LLM calls are therefore not necessarily several agents. To
identify agents in source code, we adopt this definition:

**Definition 1 (Agent).** _An agent is a logically distinct LLM-_
_driven_ _unit_ _whose_ _output_ _selects_ _the_ _next_ _action_ _the_ _system_
_executes,_ _rather_ _than_ _providing_ _content_ _that_ _a_ _developer-_
_defined rule evaluates._

Figure 1 illustrates the difference. In (a) the LLM returns
a score that a developer’s threshold turns into the next step;
in (b) the LLM names the next step and the code dispatches
it. Both contain an LLM and a branch; they differ in which
decision is delegated to the model. The number of LLM calls
or prompted roles is thus not the number of agents.

Identifying agents is only the first step, because a system’s
architecture can be read in four places that need not agree:
the _claimed_ architecture in its README, the _outer graph_ its
framework exposes, the _execution_ _closure_ it actually runs,
including agents nested in subgraphs, nodes and tools, and
the _deployment_ architecture in its packaging. A “multi-agent”
README may describe a pipeline of role-prompted calls,
one node may hide several agents, and several agents may
share one container.

These gaps matter for software engineering. Mining studies that sample by claims may study the wrong architecture;
architecture-recovery, testing and tracing tools that read the
outer graph may miss agents; and platforms that run agents as
one unit cannot isolate, scale or restart them individually. Recent empirical studies have examined the source-level scaf

**(a) Workflow**

**(b) Agent**

folds of coding agents (Rombaut 2026), agent configuration
practices (Galster et al. 2026), and production agents through
interviews and practitioner surveys (Pan et al. 2026). These
studies provide complementary perspectives on agentic software systems, while the relationships between their documented architectures, graph representations, source-level implementations and deployment configurations remain poorly
understood.

We investigate these relationships through an empirical
study of 443 open-source LangGraph (LangChain 2024) systems that ship deployment artifacts. We characterize agent
architectures based on execution control, examine their composition beyond the outer graph, compare documented architectural claims against their implementations, and investigate
how logical agent boundaries map to deployment configurations. This paper makes the following contributions:

 - a source-level characterization of agentic architectures
based on execution control, distinguishing the outer graph
from the execution closure;

 - a large-scale empirical investigation of agent composition, coordination patterns, and the correspondence between claimed and implemented architectures;

 - an empirical analysis of the relationship between agent
architectures, deployment boundaries, execution capabilities and protection mechanisms, with implications for
agentic software engineering.

The dataset, codebooks and analysis scripts are available
in our replication package (Mastouri, Ksontini, and Barrak
2026).

**2** **Study Design**

Figure 2 gives the workflow. Throughout, bracketed ranges
are Wilson 95% intervals; associations are tested with
Fisher’s exact or permutation tests, Holm-corrected within
each family, and measured by bias-corrected Cramér’s _V_,
with a bootstrap interval where we claim no difference.

**Corpus.** We harvested GitHub by repository search (name,
description, topics, README) and by code search for LangGraph imports, bisecting by creation date to get past the
1,000-result cap. We kept non-fork Python repositories with
LangGraph evidence, at least six stars, and a deployment artifact: a Dockerfile, a Compose file, a Kubernetes or Helm
manifest, or a platform descriptor. The star floor is the only
popularity filter. Of the 579 repositories harvested, each
pinned to a commit, 574 had code to read. A repository
is in scope if an artifact it ships containerizes and runs a
LangGraph graph defined in it; 72 (12.5%) do not, and 59
are _collections_ of unrelated graphs rather than one system.
Both groups are excluded, leaving 443 systems. Table 1 describes them. Code measures are taken at the pinned commit
(LOC counts non-blank, non-comment lines); stars, forks
and contributors were fetched on 2026-10-08; stack rows are
extractor facts. The median system has 38 stars, two contributors and 5.7k lines of Python, and is 2.7 months old
from creation to its pinned commit (commits dated February
2024 to July 2026). The typical system builds one image,
runs a three-service Compose stack and integrates four LLM

Q1 median Q3 max

_Size and activity_
Stars 19 38 110 110k
Forks 3 8.5 28 21k
Contributors 1 2 5 237
Commits at the pin 16 54 171 7,116
Age at the pin (months) 0.4 2.7 7.8 95
Created in 2025 or 2026 84.0% (368)
Python files 23 51 136 1,886
Python LOC 1,874 5,736 23,221 1.1M
All source LOC 2,634 7,844 28,390 1.4M

_Stack_
Dockerfiles 1 1 2 30
Compose services 2 3 5 28
LLM provider SDKs 2 4 5 11
Python 3.11/3.12/3.13+ 43/30/11%
Uses uv 45.6% (202)
Lockfile committed 47.2% (209)
OpenAI SDK present 90.1% (399)
Vector database 45.1% (200)
PostgreSQL / Redis 37.0 / 37.0%
LangGraph _≥_ 1.0 ( _n_ = 195) 63.1% (123)

_Practices_
CI workflow at the pin 47.7% (209)
Tests at the pin 40.0% (175)
Licence declared 65.3% (286)
At least one release 25.6% (112)

Table 1: Characteristics of the 443 LangGraph systems.

provider SDKs, almost always including OpenAI’s; these
are integrations in the code, not necessarily providers used
in production. Of the systems whose committed lockfiles fix
a LangGraph version, 63% already use LangGraph 1.x. The
corpus is young and mostly small-team, as the ecosystem is.

**What** **counts** **as** **an** **agent.** A LangGraph application is a
graph whose nodes are Python functions, prebuilt agents or
nested subgraphs, sharing a state object (LangChain 2024);
control moves along static edges, conditional edges or transfers issued by a node. We apply Definition 1 to every LLM
unit: it is an _agent_ if its own output decides what runs
next (Figure 1b) and otherwise a _generator_ . Agent roles are
counted after de-duplication (a ReAct loop is one agent, and
so are a producer and its critic), and the count gives the class:
a _workflow_ has none, a _single-agent_ system one, a _multi-_
_agent_ system two or more coordinated by a hub, a handoff
or a shared dispatch, and a _runtime-built_ _roster_ creates its
agents (or some of them) at run time. Because agents are
often built inside a node rather than appearing as one, we
record class and agent count twice: over the outer graph (the
_frame_ ), which visualizers and most static tools read, and over
the _execution closure_, the primary deployed graph with every
subgraph and agent that runs within one invocation. We call
a system _divergent_ when its class or count differs between
the two.

**Codebook.** We built the codebook with a taxonomydevelopment method (Nickerson, Varshney, and Muntermann 2013) from seven sources that name and define

![](../images/source-p3-1.png)

|Locate graphs<br>and deployment<br>artifacts|Col2|Scope check<br>artifact runs a graph<br>defined in the repo?|443 deployed<br>LangGraph<br>systems|
|---|---|---|---|
|**Locate graphs**<br>and deployment<br>artifacts||||
|**Locate graphs**<br>and deployment<br>artifacts|_−_**72 out of scope,**_ −_**59 collections**|_−_**72 out of scope,**_ −_**59 collections**|_−_**72 out of scope,**_ −_**59 collections**|

![](../images/source-p3-2.png)

Figure 2: Overview of the study workflow.

patterns: LangGraph and LangChain documentation, Anthropic’s guidance, Microsoft’s orchestration patterns and a
peer-reviewed survey (LangChain 2026b; Anthropic 2024;
Guo et al. 2024); the replication package lists all seven.
A term was admitted only if its source both names and
defines it, and synonyms were merged by control mechanism rather than by label: Anthropic’s _orchestrator–workers_,
LangGraph’s _supervisor_ and Guo et al.’s _centralized_ structure are one hub pattern. Topology is the control shape of
the primary graph, assigned most-specific-first from hierarchical, supervisor, orchestrator, network, reflection, loop,
router, parallel and sequential, with _custom_ as the residual.
Three flags record handoff between agents, nesting, and a
roster built at run time. Each label is linked to its supporting
source location. The codebook’s decision rules were applied
during independent annotation and reconciliation; the full
codebook is in the replication package.
