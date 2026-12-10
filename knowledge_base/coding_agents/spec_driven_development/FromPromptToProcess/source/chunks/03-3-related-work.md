# **3 Related Work**

### **3 Related Work**


The related literature is organized into three fronts: broad reviews on AI and agents in software
engineering, architectural discussions about the agentic development life cycle, and practical
guides on specification-driven tools. This section synthesizes the state of the art on these fronts,
details the gaps and positions our study.


5

Table 2: Confidence of the evidence base per object-framework. The confidence level is the
authors’ judgement from the sources, not a validated measurement.



**Framework** **Primary** **source** **Independent**
**academic**
**evaluation**



**Maturity** **Confidence**



GitHub Spec
Kit



Official documentation and repository



OpenSpec Official documentation and repository

BMAD Method Official documentation and repository



Get Shit Done
(GSD)



Official documentation and repository



No High Medium


No High Medium


No High Medium


No High Medium


No Low Low



Spec Kitty Official documentation and repository

Reversa Article (preprint) and
framework



Partial
(preprint,

with declared
conflict of
interest)



Medium Medium



**What** **Exists** **in** **the** **Literature.** Agents and Large Language Models (LLMs) in engineering

tasks have already produced several reviews. Hou et al. [14] map, in a systematic review, the
use of LLMs by life-cycle task. Liu et al. [18] and Wang et al. [29] propose taxonomies by the
cognitive components of the agent (perception, memory and action) and reasoning capability. Jin
et al. [16] examine the challenges of agents in the design, testing and maintenance phases, and
He et al. [13] review the internal architecture and multi-agent cooperation, drawing a roadmap
to consolidate agentic systems.

In a process line, Bhati [3] formalizes the transition to the agentic life cycle (A-SDLC) and
documents productivity gains under human delegation. On the infrastructure and governance
side, Sengupta et al. [26] propose meta-engineering harnesses with continuous verification and
agentic contracts for sustainable large-scale production.

In the field of Spec-Driven Development (SDD), Piskala [23] treats specifications as living
development contracts in the era of AI assistants. At a more technical level, Taghavi and Bhavani

[27] show that probing and validation hooks coupled to Spec Kit strengthen agentic flows and
reduce context-blindness and hallucinated APIs in corporate repositories.

The commercial grey literature completes the picture: guides by Daniel [7], OpenSpec [22],
BCMS [2] and Augment Code [1] compare real tools by ease of installation, platform coupling
and setup complexity.
**Comparison** **with** **Existing** **Reviews** **and** **Guides.** Confronted directly, these works delimit
the space of this study. Liu et al. [18] and He et al. [13] categorize agents by cognitive components
and by multi-agent cooperation; we adopt an engineering-process lens and compare operational
frameworks by specification, context, roles, execution, validation and portability. Bhati [3] and
Sengupta et al. [26] deal, respectively, with the macro transition to the agentic life cycle and
with continuous-verification harnesses; we keep the unit of analysis on the support framework
that runs over the agent, not on the agent nor on the organization. The closest confrontation is
with the Spec-Driven Development comparisons. Daniel [7], the BCMS guide [2], the Augment
selection [1] and the comparison from the OpenSpec portal [22] already cover Spec Kit, BMAD
and OpenSpec, but as product content: without an explicit taxonomy, without an auditable


6

selection criterion and, in the OpenSpec case, from one of the very tools being compared. Against
these guides, this article differs in three verifiable points. The first is a declared functional
inclusion criterion and a declared traction filter. The second is a portability dimension across
agents that product comparisons do not make explicit. The third is the inclusion of reverse
documentation engineering (Reversa [19]) as a complementary path, from the legacy to the
specification, that greenfield SDD guides do not cover. Piskala [23] and Taghavi and Bhavani

[27], in turn, deepen, respectively, the conceptual basis of SDD and grounding hooks over Spec
Kit; we situate these pointwise contributions within the broader comparative ecosystem of the
six frameworks.

Table 3 summarizes this positioning. It confronts the anchor reviews and the product
comparisons with this study on four verifiable criteria. No prior work meets all four. This study
is the only one that compares support frameworks by process while also covering portability
across agents, legacy recovery and an auditable selection criterion, over six frameworks.


Table 3: Positioning of this study relative to the anchor reviews and the product comparisons. A
cell is marked when the work meets the criterion.



**Work** **Compares**
**support**
**frameworks**
**by** **process**



**Portability**
**across**
**agents**



**Legacy**
**recovery**



**Auditable**
**selection**
**criterion**



Hou et al. [14] No No No Yes
Liu, Wang [18, 29] No No No Yes
Jin, He [16, 13] No No No Yes
Bhati [3] No No No Partial
Product comparisons [7, 2, 1, 22] Partial No No No
This study Yes (six) Yes Yes Yes


**Research** **Gaps.** Despite the rapid advance of the literature, two main gaps remain:


1. **Abstraction** **versus** **Operational** **Process** : Current academic reviews prioritize the
abstract analysis of agent architectures or the classification of pointwise techniques by
isolated life-cycle tasks. A Software Engineering lens is missing to characterize operational
frameworks that organize the development cycle at the repository and process level.


2. **Greenfield** **isolated** **from** **legacy** **recovery** **and** **portability** : Current comparisons,
academic and grey, almost always deal with greenfield specification-driven development,
that is, creating specifications for new software. They rarely discuss two aspects that are
decisive in real projects. The first is recovering specifications from legacy systems, the
reverse path, from code to specification, proposed by frameworks such as Reversa [19]. The
second is the portability of a framework across agents, which product comparisons rarely
treat as an explicit criterion. No review integrates these two aspects, together with the
recent community frameworks of context engineering and flow (GSD and Spec Kitty), into
a single process taxonomy; and the grey-literature comparisons, although useful, tend to
be partial or to carry promotional product bias.


**Proposal** **of** **Our** **Project.** To fill these gaps, we propose a comparative study that characterizes
the practical transition from the isolated prompt to a traceable development process. It is
structured into three central contributions, plus a map of recurring risks:


 - **Architectural** **Process** **Taxonomy** : We propose a unified comparative framework based
on six operational process dimensions (specification, context, roles, execution, validation


7

and portability), treating portability across agents as a first-class comparative criterion,
and not as an installation detail.


 - **Conceptual** **Comparative** **Matrix** : We analyze and confront in an impartial way six
open, academic and community frameworks (GitHub Spec Kit, OpenSpec, BMAD Method,
GSD, Spec Kitty and Reversa) that span from greenfield specification-driven development to
reverse documentation engineering of legacy systems, delimiting their strengths, trade-offs
and dependencies.


 - **Research** **Agenda** **for** **Empirical** **Evaluation** : We outline a research agenda focused on
process benchmarks, supply chain security of agentic templates, mitigation of specification
drift and context governance.
