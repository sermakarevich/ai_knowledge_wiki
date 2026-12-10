[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems
**In one sentence:** Studying 443 deployed open-source LangGraph systems, the paper defines an agent as the LLM unit that itself selects the next action and shows that most systems are fixed workflows or single agents while claimed, graph-visible, actually-executed, and deployed architectures frequently diverge.
## Key points
- The study examines 443 open-source LangGraph systems that ship deployment artifacts, comparing source-level architectures, repository claims, and logical-agent to container mappings.
- 67.3% of systems are fixed workflows or single-agent applications, while 40.7% of systems making architectural claims overstate their agent multiplicity.
- Two-thirds of fixed-roster multi-agent systems hide agents beyond the outer graph, so visualizers and static tools reading only the outer graph miss them.
- Only three systems assign an agent role its own container, with several agents normally sharing one container.
- Multi-agent systems are substantially more likely to execute model-generated code, often without isolation.
- An agent is a logically distinct LLM-driven unit whose output selects the next action the system executes, rather than providing content that a developer-defined rule evaluates; number of LLM calls or prompted roles is not the number of agents.
- The corpus was filtered from 579 harvested repositories (574 with code to read) by excluding 72 out of-scope systems (12.5%) and 59 collections, leaving 443 systems with median 38 stars, 2 contributors, 5,736 Python LOC, and 2.7 months from creation to pinned commit.
---
## Abstract and framing
**Covers:** Title, authors, Abstract

**Authors:** Meriem Mastouri [1], Emna Ksontini [1], Amine Barrak [2] — 1University of North Carolina Wilmington, USA; 2Oakland University, USA.

The paper studies how multi-agent systems are actually implemented, described, and deployed because the distinction between workflows and agents remains inconsistent. Verbatim problem statement: "Large language model (LLM) agents are increasingly shaping software frameworks, benchmarks, and deployment platforms. However, the distinction between workflows and agents remains inconsistent, and little is known about how multiagent systems are actually implemented, described, and deployed."

It reports an empirical study of "443 open-source LangGraph systems that ship deployment artifacts" examining "their source-level architectures," comparing "implemented architectures with repository claims," and investigating "how logical agents map to container deployments."

Abstract findings, verbatim with numbers:

- "We find that 67.3% of systems are fixed workflows or single-agent applications, while 40.7% of systems making architectural claims overstate their agent multiplicity."
- "Two-thirds of fixed-roster multi-agent systems hide agents beyond the outer graph, and only three systems assign an agent role its own container."
- "Moreover, multi-agent systems are substantially more likely to execute model-generated code, often without isolation."

Stated implications: "These findings help researchers develop more representative benchmarks and datasets, practitioners assess agent architectures beyond advertised claims, and tool and platform developers design analysis and deployment solutions that better reflect real-world agentic systems."

## Introduction — what counts as an agent
**Covers:** §1 Introduction, Definition 1, Figure 1

LLM agents are described as building blocks that downstream research assumes: "failure taxonomies are derived from multi-agent traces (Cemri et al. 2025), agent operating systems schedule many agents at once (Mei et al. 2025), and agent-to-agent protocols assume agents deployed as separate services (Linux Foundation 2026)."

Yet "'agent' has no agreed meaning." Surveys characterize agents by roles, capabilities or internal components (Xi et al. 2025; Guo et al. 2024; Sumers et al. 2024), while Anthropic separates agents from workflows by who controls execution. Verbatim: "'Workflows are systems where LLMs and tools are orchestrated through predefined code paths,' whereas agents 'are systems where LLMs dynamically direct their own processes and tool usage' (Anthropic 2024)."

Therefore "LLM calls are therefore not necessarily several agents." The paper adopts:

**Definition 1 (Agent).** "_An agent is a logically distinct LLM-driven unit whose output selects the next action the system executes, rather than providing content that a developer-defined rule evaluates._"

Figure 1 illustrates the difference: "In (a) the LLM returns a score that a developer's threshold turns into the next step; in (b) the LLM names the next step and the code dispatches it. Both contain an LLM and a branch; they differ in which decision is delegated to the model. The number of LLM calls or prompted roles is thus not the number of agents."

![Figure 1a: Code-directed workflow execution — LLM output evaluated by a developer-defined rule (panel a)](images/source-p1-1.png)

![Figure 1b: Model-directed agent execution — LLM output selects the next action (panel b)](images/source-p1-2.png)

**Figure 1: Code-directed (a, workflow) versus model-directed (b, agent) execution.**

A system's architecture can be read in four places that need not agree: "the _claimed_ architecture in its README, the _outer graph_ its framework exposes, the _execution closure_ it actually runs, including agents nested in subgraphs, nodes and tools, and the _deployment_ architecture in its packaging." Consequences given: "A 'multi-agent' README may describe a pipeline of role-prompted calls, one node may hide several agents, and several agents may share one container."

Why it matters for software engineering: "Mining studies that sample by claims may study the wrong architecture; architecture-recovery, testing and tracing tools that read the outer graph may miss agents; and platforms that run agents as one unit cannot isolate, scale or restart them individually."

Relation to prior empirical work: "Recent empirical studies have examined the source-level scaffolds of coding agents (Rombaut 2026), agent configuration practices (Galster et al. 2026), and production agents through interviews and practitioner surveys (Pan et al. 2026)." Gap: "the relationships between their documented architectures, graph representations, source-level implementations and deployment configurations remain poorly understood."

Contributions stated in the chunk:

- "a source-level characterization of agentic architectures based on execution control, distinguishing the outer graph from the execution closure;"
- "a large-scale empirical investigation of agent composition, coordination patterns, and the correspondence between claimed and implemented architectures;"
- "an empirical analysis of the relationship between agent architectures, deployment boundaries, execution capabilities and protection mechanisms, with implications for agentic software engineering."

Replication: "The dataset, codebooks and analysis scripts are available in our replication package (Mastouri, Ksontini, and Barrak 2026)."

## Study design — corpus, agent classes, and codebook
**Covers:** §2 Study Design through codebook (Figure 2, Table 1)

Statistical reporting convention: "Throughout, bracketed ranges are Wilson 95% intervals; associations are tested with Fisher's exact or permutation tests, Holm-corrected within each family, and measured by bias-corrected Cramér's _V_, with a bootstrap interval where we claim no difference."

![Figure 2 overview, part 1: locating graphs and deployment artifacts and scope check](images/source-p3-1.png)

![Figure 2 overview, part 2: study workflow detail](images/source-p3-2.png)

**Figure 2: Overview of the study workflow.**

**Corpus.** Harvesting: "We harvested GitHub by repository search (name, description, topics, README) and by code search for LangGraph imports, bisecting by creation date to get past the 1,000-result cap." Inclusion: "We kept non-fork Python repositories with LangGraph evidence, at least six stars, and a deployment artifact: a Dockerfile, a Compose file, a Kubernetes or Helm manifest, or a platform descriptor. The star floor is the only popularity filter."

Filtering: "Of the 579 repositories harvested, each pinned to a commit, 574 had code to read. A repository is in scope if an artifact it ships containerizes and runs a LangGraph graph defined in it; 72 (12.5%) do not, and 59 are _collections_ of unrelated graphs rather than one system. Both groups are excluded, leaving 443 systems."

Measurement points: "Code measures are taken at the pinned commit (LOC counts non-blank, non-comment lines); stars, forks and contributors were fetched on 2026-10-08; stack rows are extractor facts."

Corpus description: "The median system has 38 stars, two contributors and 5.7k lines of Python, and is 2.7 months old from creation to its pinned commit (commits dated February 2024 to July 2026). The typical system builds one image, runs a three-service Compose stack and integrates four LLM provider SDKs, almost always including OpenAI's; these are integrations in the code, not necessarily providers used in production. Of the systems whose committed lockfiles fix a LangGraph version, 63% already use LangGraph 1.x. The corpus is young and mostly small-team, as the ecosystem is."

Table 1: Characteristics of the 443 LangGraph systems:

| Measure | Value |
|---|---|
| Stars (Q1 / median / Q3 / max) | 19 / 38 / 110 / 110k |
| Forks (Q1 / median / Q3 / max) | 3 / 8.5 / 28 / 21k |
| Contributors (Q1 / median / Q3 / max) | 1 / 2 / 5 / 237 |
| Commits at the pin (Q1 / median / Q3 / max) | 16 / 54 / 171 / 7,116 |
| Age at the pin in months (Q1 / median / Q3 / max) | 0.4 / 2.7 / 7.8 / 95 |
| Created in 2025 or 2026 | 84.0% (368) |
| Python files (Q1 / median / Q3 / max) | 23 / 51 / 136 / 1,886 |
| Python LOC (Q1 / median / Q3 / max) | 1,874 / 5,736 / 23,221 / 1.1M |
| All source LOC (Q1 / median / Q3 / max) | 2,634 / 7,844 / 28,390 / 1.4M |
| Dockerfiles (Q1 / median / Q3 / max) | 1 / 1 / 2 / 30 |
| Compose services (Q1 / median / Q3 / max) | 2 / 3 / 5 / 28 |
| LLM provider SDKs (Q1 / median / Q3 / max) | 2 / 4 / 5 / 11 |
| Python 3.11 / 3.12 / 3.13+ | 43 / 30 / 11% |
| Uses uv | 45.6% (202) |
| Lockfile committed | 47.2% (209) |
| OpenAI SDK present | 90.1% (399) |
| Vector database | 45.1% (200) |
| PostgreSQL / Redis | 37.0 / 37.0% |
| LangGraph ≥ 1.0 (n = 195) | 63.1% (123) |
| CI workflow at the pin | 47.7% (209) |
| Tests at the pin | 40.0% (175) |
| Licence declared | 65.3% (286) |
| At least one release | 25.6% (112) |

**What counts as an agent.** LangGraph model: "A LangGraph application is a graph whose nodes are Python functions, prebuilt agents or nested subgraphs, sharing a state object (LangChain 2024); control moves along static edges, conditional edges or transfers issued by a node."

Coding rule: "We apply Definition 1 to every LLM unit: it is an _agent_ if its own output decides what runs next (Figure 1b) and otherwise a _generator_."

Counting and classes: "Agent roles are counted after de-duplication (a ReAct loop is one agent, and so are a producer and its critic), and the count gives the class: a _workflow_ has none, a _single-agent_ system one, a _multi-agent_ system two or more coordinated by a hub, a handoff or a shared dispatch, and a _runtime-built roster_ creates its agents (or some of them) at run time."

Frame versus closure: "Because agents are often built inside a node rather than appearing as one, we record class and agent count twice: over the outer graph (the _frame_), which visualizers and most static tools read, and over the _execution closure_, the primary deployed graph with every subgraph and agent that runs within one invocation. We call a system _divergent_ when its class or count differs between the two."

**Codebook.** Construction: "We built the codebook with a taxonomy-development method (Nickerson, Varshney, and Muntermann 2013) from seven sources that name and define patterns: LangGraph and LangChain documentation, Anthropic's guidance, Microsoft's orchestration patterns and a peer-reviewed survey (LangChain 2026b; Anthropic 2024; Guo et al. 2024); the replication package lists all seven."

Admission and merging: "A term was admitted only if its source both names and defines it, and synonyms were merged by control mechanism rather than by label: Anthropic's _orchestrator–workers_, LangGraph's _supervisor_ and Guo et al.'s _centralized_ structure are one hub pattern."

Topology and flags: "Topology is the control shape of the primary graph, assigned most-specific-first from hierarchical, supervisor, orchestrator, network, reflection, loop, router, parallel and sequential, with _custom_ as the residual. Three flags record handoff between agents, nesting, and a roster built at run time. Each label is linked to its supporting source location. The codebook's decision rules were applied during independent annotation and reconciliation; the full codebook is in the replication package."
