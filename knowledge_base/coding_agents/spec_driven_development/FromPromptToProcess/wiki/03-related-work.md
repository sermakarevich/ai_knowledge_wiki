[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** Existing agent reviews, A-SDLC/infrastructure work, SDD studies, and product guides cover agents, lifecycles, or greenfield tools in isolation, but none jointly compares support frameworks by process with portability across agents, legacy recovery, and an auditable selection criterion — which this study does over six frameworks.
## Key points
- The literature is organized into three fronts: broad AI/agent-in-SE reviews, agentic life-cycle architecture and governance, and specification-driven tools plus practical guides.
- Academic reviews map LLMs by life-cycle task (Hou et al.), taxonomize agents by cognitive components and reasoning (Liu et al.; Wang et al.), examine design/testing/maintenance challenges (Jin et al.), and review internal architecture plus multi-agent cooperation (He et al.).
- Process/infrastructure work includes Bhati's formalization of the agentic life cycle (A-SDLC) with productivity gains under human delegation, and Sengupta et al.'s meta-engineering harnesses with continuous verification and agentic contracts.
- SDD literature treats specifications as living development contracts (Piskala) and shows probing/validation hooks coupled to Spec Kit reduce context-blindness and hallucinated APIs in corporate repositories (Taghavi and Bhavani).
- Product/grey comparisons (Daniel; OpenSpec; BCMS; Augment Code) compare real tools by ease of installation, platform coupling, and setup complexity, but as product content without explicit taxonomy, auditable selection, or portability as an explicit dimension — and OpenSpec's comparison comes from one of the tools being compared.
- Positioning (Table 3): no prior work meets all four criteria — compares support frameworks by process, portability across agents, legacy recovery, auditable selection; only this study meets all four over six frameworks.
- Two gaps motivate the study: (1) abstraction versus operational process — missing SE lens on frameworks that organize the cycle at repository/process level; (2) greenfield isolated from legacy recovery (code-to-specification, e.g., Reversa) and portability, plus omission of recent context-engineering/flow frameworks (GSD, Spec Kitty).
---
## What Exists in the Literature
**Covers:** Section 3, "What Exists in the Literature"

Agents and LLMs in engineering tasks have several reviews: Hou et al. [14] map LLM use by life-cycle task in a systematic review; Liu et al. [18] and Wang et al. [29] propose taxonomies by cognitive components of the agent (perception, memory and action) and reasoning capability; Jin et al. [16] examine challenges in design, testing, and maintenance; He et al. [13] review internal architecture and multi-agent cooperation, drawing a roadmap to consolidate agentic systems.

In a process line, Bhati [3] formalizes the transition to the agentic life cycle (A-SDLC) and documents productivity gains under human delegation. On infrastructure and governance, Sengupta et al. [26] propose meta-engineering harnesses with continuous verification and agentic contracts for large-scale production.

In Spec-Driven Development (SDD), Piskala [23] treats specifications as living development contracts in the era of AI assistants. Taghavi and Bhavani [27] show that probing and validation hooks coupled to Spec Kit strengthen agentic flows and reduce context-blindness and hallucinated APIs in corporate repositories.

Commercial grey literature (Daniel [7], OpenSpec [22], BCMS [2], Augment Code [1]) compares real tools by ease of installation, platform coupling, and setup complexity.

## Comparison with Existing Reviews and Guides
**Covers:** Section 3, "Comparison with Existing Reviews and Guides" (Table 3)

Liu et al. [18] and He et al. [13] categorize agents by cognitive components and multi-agent cooperation; this study instead adopts an engineering-process lens and compares operational frameworks by specification, context, roles, execution, validation, and portability. Bhati [3] and Sengupta et al. [26] address the macro agentic-life-cycle transition and continuous-verification harnesses, respectively; this study keeps the unit of analysis on the support framework running over the agent, not the agent or the organization.

The closest confrontation is with SDD comparisons: Daniel [7], BCMS [2], Augment Code [1], and the OpenSpec portal [22] already cover Spec Kit, BMAD, and OpenSpec, but as product content — without an explicit taxonomy, without an auditable selection criterion, and, in the OpenSpec case, from one of the tools being compared. Against these guides, this article differs in three verifiable points:

1. A declared functional inclusion criterion and a declared traction filter.
2. A portability dimension across agents that product comparisons do not make explicit.
3. Inclusion of reverse documentation engineering (Reversa [19]) as the complementary legacy-to-specification path that greenfield SDD guides do not cover.

Piskala [23] and Taghavi and Bhavani [27] deepen the conceptual basis of SDD and grounding hooks over Spec Kit, respectively; this study situates those pointwise contributions within the broader six-framework comparative ecosystem.

Table 3 — Positioning of this study relative to anchor reviews and product comparisons (cell marked when the work meets the criterion):

| Work | Compares support frameworks by process | Portability across agents | Legacy recovery | Auditable selection criterion |
| --- | --- | --- | --- | --- |
| Hou et al. [14] | No | No | No | Yes |
| Liu, Wang [18, 29] | No | No | No | Yes |
| Jin, He [16, 13] | No | No | No | Yes |
| Bhati [3] | No | No | No | Partial |
| Product comparisons [7, 2, 1, 22] | Partial | No | No | No |
| This study | Yes (six) | Yes | Yes | Yes |

Claim from chunk: "No prior work meets all four. This study is the only one that compares support frameworks by process while also covering portability across agents, legacy recovery and an auditable selection criterion, over six frameworks."

## Research Gaps
**Covers:** Section 3, "Research Gaps"

Two main gaps remain:

1. **Abstraction versus Operational Process:** current academic reviews prioritize abstract agent architectures or classification of pointwise techniques by isolated life-cycle tasks; an SE lens is missing to characterize operational frameworks organizing the development cycle at repository and process level.
2. **Greenfield isolated from legacy recovery and portability:** comparisons, academic and grey, almost always address greenfield SDD (new software). They rarely discuss recovering specifications from legacy systems — the reverse code-to-specification path of Reversa [19] — or portability across agents as an explicit criterion. No review integrates these two aspects plus recent community context-engineering/flow frameworks (GSD and Spec Kitty) into a single process taxonomy; grey comparisons tend to be partial or carry promotional product bias.

## Proposal of Our Project
**Covers:** Section 3, "Proposal of Our Project"

To fill these gaps, the study characterizes the transition from isolated prompt to traceable development process, with three contributions plus a map of recurring risks:

- **Architectural Process Taxonomy:** unified comparative framework on six operational process dimensions (specification, context, roles, execution, validation, and portability), treating portability across agents as a first-class criterion, not an installation detail.
- **Conceptual Comparative Matrix:** impartial analysis of six open, academic, and community frameworks (GitHub Spec Kit, OpenSpec, BMAD Method, GSD, Spec Kitty, and Reversa) spanning greenfield SDD to reverse documentation engineering of legacy systems, delimiting strengths, trade-offs, and dependencies.
- **Research Agenda for Empirical Evaluation:** focused on process benchmarks, supply-chain security of agentic templates, mitigation of specification drift, and context governance.

## Evidence-base confidence table included in chunk (Table 2)
**Covers:** Section 3 chunk body, Table 2 (confidence is authors' judgement, not a validated measurement)

| Framework | Primary source | Independent academic evaluation | Maturity | Confidence |
| --- | --- | --- | --- | --- |
| GitHub Spec Kit | Official documentation and repository | No | High | Medium |
| OpenSpec | Official documentation and repository | No | High | Medium |
| BMAD Method | Official documentation and repository | No | High | Medium |
| Get Shit Done (GSD) | Official documentation and repository | No | High | Medium |
| Spec Kitty | Official documentation and repository | No | Low | Low |
| Reversa framework | Article (preprint) and framework | Partial (preprint, with declared conflict of interest) | Medium | Medium |
