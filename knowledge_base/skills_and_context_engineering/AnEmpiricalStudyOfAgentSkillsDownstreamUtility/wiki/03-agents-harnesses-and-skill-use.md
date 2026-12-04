> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agents, Harnesses, and Skill Use
**In one sentence:** Skill utility depends on the model–harness configuration because harnesses manage context, tool calls, and execution control while Skills supply reusable procedural knowledge under the SKILL.md specification, and prior retrieval, organization, and empirical work leaves open whether alternative published Skills improve completion of the same tasks.
## Key points
- ReAct-style action execution [23] is managed by an agent harness that handles context, tool calls, and execution control.
- SWE-agent and OpenHands investigate agent interface design and general-purpose software execution platforms, respectively [24, 25].
- Codex and OpenCode support coding tasks through file operations and command execution [26, 27], while OpenClaw connects models to external tools and services for general-purpose tool use and automation [28].
- Skill-Use shows the same model can exhibit different Skill-use behavior across harnesses [12], so the paper defines utility as depending on the model–harness pairing, called a model–harness configuration.
- Under the Agent Skills specification, each Skill contains a required SKILL.md file with YAML metadata and a Markdown body, optionally accompanied by scripts, references, and assets, with progressive disclosure exposing name and description for discovery, body upon activation, and supporting resources as needed [1].
- Retrieval alone does not ensure use: SRA finds retrieving a relevant Skill does not ensure appropriate decisions about loading and use [11], and the paper compares observed utility within a fixed, relevance-filtered candidate set.
- Multi-Skill organization schemes compared while holding original Skills and resources fixed provide no additional organization instructions, a use sequence, stage objectives, or artifact dependencies, with trajectories used to trace passing, checking, and revising intermediate results between Skills.
- Prior downstream evaluations (SkillsBench [8], SWE-Skills-Bench [9], Skill-Use [12]) establish outcome differences and obstacles to Skill use but do not test whether alternative published Skills following different practices improve completion of the same tasks under the same configuration.
---
## Agent harnesses and model–harness configurations
**Covers:** action exemplified by ReAct [23] through model–harness configuration definition

Agent action is exemplified by ReAct [23]. An agent harness manages context, tool calls, and execution control. SWE-agent and OpenHands investigate agent interface design and general-purpose software execution platforms, respectively [24, 25]. For example, Codex and OpenCode support coding tasks through file operations and command execution [26, 27]. OpenClaw connects models to external tools and services for general-purpose tool use and automation [28].

> "Skill utility thus depends on the model–harness pairing, which we call a model–harness configuration."

This follows the cited finding:

> "Skill-Use shows that the same model can exhibit different Skill-use behavior across harnesses [12]."

## Agent Skills specification and reuse
**Covers:** Agent Skills SKILL.md structure through downstream-utility focus

Agent Skills provide reusable procedural knowledge through instructions and supporting resources. Under the Agent Skills specification, each Skill contains a required SKILL.md file comprising YAML metadata and a Markdown body, optionally accompanied by scripts, references, and assets. Progressive disclosure first exposes the name and description for discovery, loads the body upon activation, and accesses supporting resources as needed [1]. This structure separates information for Skill selection, instructions for task execution, and resources available during use.

Public skill marketplaces enable developers to distribute and reuse these materials [4, 5]. SkillNet further provides infrastructure for Skill creation, evaluation, and relational organization [6]. Procedural knowledge reuse also appears in experience-based learning [29, 30], including natural-language insights in ExpeL [31], executable programs in Voyager and ASI [32, 33], and task workflows in Agent Workflow Memory [34]. The stated focus is:

> "Our focus is on published Skills with procedural instructions and supporting resources, specifically their downstream utility when supplied to agents."

## Skill retrieval and organization
**Covers:** Section 2.2 Skill Retrieval and Organization

Skill retrieval research examines how to select relevant support for a task from a candidate library. Related tool reuse research has established key challenges: general-purpose retrievers struggle with specialized tools [35], and structured documentation improves matching [36].

| Approach | Claim in chunk |
|---|---|
| SkillRet | Introduces a large-scale retrieval benchmark and finds that Skill-specific training outperforms general-purpose retrievers [37] |
| SkillRouter | Shows names and descriptions alone omit useful routing information and reports task-performance gains from its full-text retrieval and reranking pipeline [38] |
| SRA | Finds retrieving a relevant Skill does not ensure appropriate decisions about loading and use [11], highlighting a gap between retrieval quality and downstream performance |

The paper positions its comparison as:

> "We compare observed utility within a fixed, relevance-filtered candidate set to assess whether operation support helps candidate selection."

Structured representations and compilation further characterize the operations and execution conditions required by Skills:

| Representation | Claim in chunk |
|---|---|
| SSL | Separates scheduling information, execution structure, and evidence of actions and resource use, applying this representation to Skill discovery and risk assessment [16] |
| SkVM | Decomposes Skill requirements into primitive capabilities, assesses support from model–harness configurations, and adapts execution through compilation and runtime mechanisms [13] |
| SkCC | Uses an intermediate representation to separate Skill semantics from platform-specific formats for deployment across frameworks [39] |

The chunk states:

> "Such representations provide a basis for extracting comparable operations and constraints from natural-language content. We adopt this operation decomposition to analyze support for task requirements, while using the original Skill content and resources for execution."

Multi-Skill organization research examined:

| System | Mechanism in chunk |
|---|---|
| Graph of Skills | Incorporates dependencies into retrieval to return Skill sets within a context budget [41] |
| SkillDAG | Uses typed edges to represent dependencies, conflicts, and other relationships, allowing agents to update the graph using execution evidence [42] |
| GraSP | Converts Skill sets into graphs with precondition and effect relationships, combining node verification with local repair during execution [15] |
| AgentSkillOS | Organizes discovery through a capability tree and coordinates execution through a DAG, reporting higher artifact quality than flat invocation with the same Skill set [14] |

The chunk states:

> "These findings provide evidence for explicit organization. We compare the utility of four organization schemes while holding the original Skills and resources fixed. These schemes provide no additional organization instructions, a use sequence, stage objectives, or artifact dependencies. Execution trajectories let us trace how agents pass intermediate results between Skills, check them, and revise them under each organization scheme."

Multi-Skill organization research examines how selected capabilities are connected [40].

## Empirical studies of Agent Skills
**Covers:** Section 2.3 Empirical Studies of Agent Skills

Existing empirical studies examine Agent Skills primarily through content analysis and downstream performance evaluation.

Content studies:

- Hong et al. analyze the semantic components of SKILL.md, synthesize authoring practices through a multivocal literature review, and define violations as Skill smells to study their prevalence and evolution [3].
- Wu et al. examine downstream modifications, identifying adaptation patterns and relationships among changes to procedures, resources, and local environments [2].

Limitation stated:

> "These studies establish content requirements and recurring adaptation needs, but do not test whether alternative published Skills following different practices improve completion of the same tasks. Our authoring analysis grounds practices in comparisons of published Skill content, the procedures agents actually follow, and the outcomes they achieve on the same tasks."

Downstream evaluations:

| Study | Claim in chunk |
|---|---|
| SkillsBench | Compares execution without Skills, with curated Skills, and with model-generated Skills across domains using programmatic verification [8] |
| SWE-Skills-Bench | Evaluates Skills in software repositories, reporting limited gains and regressions involving conflicts with project context [9] |
| Skill-Use | Examines triggering, procedural compliance, and operational boundaries across harnesses [12] |

Positioning stated:

> "These studies establish outcome differences and obstacles to Skill use. We compare relevant alternatives for the same task under the same configuration, tracing which procedures and resources agents use, skip, or supplement. This distinguishes support described in Skills from support used in task execution."

Content-to-outcome connection:

> "Some studies also connect content changes to downstream outcomes when improving Skill generation and management."

Huang et al. compare experience generation, Skill extraction, and consumption, deriving content evaluation criteria and a meta-skill for [chunk truncates at this point].
