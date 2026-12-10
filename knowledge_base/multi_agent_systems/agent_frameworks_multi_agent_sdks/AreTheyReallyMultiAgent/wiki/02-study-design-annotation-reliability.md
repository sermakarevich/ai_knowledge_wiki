> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Annotation and Reliability, and RQ1: How Agent Systems Are Built
**In one sentence:** Hand-coded architecture labels reach substantial agreement (κ = .74–.94) where a static extractor fails on class (43%, κ = .24), and over 443 LangGraph systems two-thirds are workflows or single agents, only 21.0% fixed-roster multi-agent, with two-thirds of those invisible from the outer graph alone.
## Key points
- Architecture was coded by hand because a static extractor recovers interrupts (96%) but only 43% of classes (κ = .24); independent labels reach Cohen's κ = .85 (pilot) and .74 (main overlap) for effective class, and .94 in both for frame-vs-closure difference.
- Pilot (150 repos, two annotators) and main block (428 divided, 10% / 43 double-coded) do not differ in class mix (permutation p = .81) or topology (p = .76), so blocks are pooled; 4 empty checkouts excluded, leaving 574 with readable code.
- All 42 first-labelled _custom_ systems were re-read against a contrast sample (blind second coder on 12, κ = .84) with 21 moved into named shapes; every divergent system got a divergence pass (pilot 18 double-coded, κ = .78 [.55–1.00] above .70 gate; 88 in main block single-coded).
- Of 443 analysed systems, 34.3% are workflows, 33.0% single-agent (together 67.3% [62.8–71.5]), 21.0% fixed-roster multi-agent (median 4 agents, max 12; 30 of 93 exactly two), and 11.7% runtime-built rosters.
- Two class–topology pairs cover 47.2% of systems (122 workflow-as-sequence, 87 single-agent tool loop); of 93 multi-agent systems, 42 are hierarchical, 21 supervisor, 14 sequential, 7 router, 7 custom; 74.2% nest subgraphs/in-node agents, 17.2% hand off, one five-agent swarm is peer-to-peer.
- Topology predicts conversational and human-pause behaviour better than agent count (V = .38 vs .28 and .35 vs .26; all topology associations Holm-adjusted p ≤ .002); hierarchies combine most capabilities (64% run model code, 43% pause for human).
- Outer graph shows 32 multi-agent systems where closure shows 93, so 62 of 93 (66.7% [56.6–75.4]) are not multi-agent at the frame; 93 systems (21.0%) change class, all but one toward more agents; hidden agents are deep-agent subagents (24), in-node built (18), compiled graphs as nodes (12), invoked graphs (10), or behind ordinary tools (7), 69.4% via prebuilt constructors, running model-selected in 65.9%, input-dependent in 17.6%, always in 16.5%.
- MCP integration (42.0%) far exceeds agent-to-agent protocols (3.6%), rising from 28% of workflows and 38% of single agents to 55% of multi-agent and 73% of runtime rosters (V = .29, p < .001); at most 14 of 145 multi-agent/roster systems (9.7% [5.8–15.6]) call an externally deployed agent.
---
## Annotation and reliability
**Covers:** Annotation procedure, agreement, and divergence passes

The architecture was coded by hand from the source at the pinned commit. Authors 1 and 2 independently annotated a pilot block of 150 repositories using the shared codebook. Disagreements were resolved through discussion between the two annotators, followed by one codebook revision. The remaining 428 repositories were divided between them, with a random 10% (43 repositories) independently annotated by both to assess consistency; disagreements in this overlap were resolved using the same procedure.

Four repositories whose checkout was empty when labelled were later excluded, leaving the 574 with readable code. On the two annotators' independent labels, before reconciliation:

- Cohen's κ for the effective class was .85 in the pilot and .74 in the main-block overlap;
- for whether frame and closure differ, .94 in both (per-field tables in the replication package).

> "The pilot and main blocks do not differ in class mix (permutation p = .81) or topology (p = .76), so we pool them."

> "A static fact extractor recovers mechanical facts such as interrupts (96%) but only 43% of classes (κ = .24), which is why the architecture is coded by hand."

Two further passes refine the labels:

- All 42 systems first labelled _custom_ were re-read against a contrast sample (blind second coder on 12, κ = .84), and 21 moved into named shapes by the codebook's own rules.
- Every divergent system was re-read in a _divergence pass_ that codes the mechanism hiding its agents; both annotators coded the 18 divergent pilot systems (κ = .78 [.55–1.00], above a pre-set gate of .70) and one annotator the 88 in the main block.

## RQ1: How Are Agent Systems Built?
**Covers:** RQ1 Motivation, Approach, and Results

### Motivation
Frameworks offer multi-agent coordination designs (Wu et al. 2024; Hong et al. 2024), and benchmarks, failure taxonomies and agent runtimes are increasingly built for multi-agent systems (Cemri et al. 2025; Mei et al. 2025), yet how many deployed systems contain agents at all, and how they combine them, has not been measured.

> "It also matters _where_ agents sit: tools that read only the top-level graph can see a system only if its agents appear there."

### Approach
Each system's class is labelled over the execution closure and over the outer graph, plus its topology and interaction flags. Topology and class are related to four behaviours (holding a conversation, pausing for a human, running model-generated code, and MCP use) with Cramér's V. For every system whose class or agent count differs between frame and closure, a divergence pass codes the mechanism that hides its agents and whether they run on every invocation. MCP and agent-to-agent protocol use come from the static extractor.

| Class, over the closure | n | % | 95% CI |
|---|---|---|---|
| workflow | 152 | 34.3 | [30.0–38.9] |
| single-agent | 146 | 33.0 | [28.7–37.5] |
| multi-agent | 93 | 21.0 | [17.5–25.0] |
| runtime-built roster | 52 | 11.7 | [9.1–15.1] |

Table 2 (partial): Architecture of the 443 analysed systems. Topologies are in Table 3.

| Interaction | n / split | % |
|---|---|---|
| nested agent or subgraph | 137 | 30.9 [26.8–35.4] |
| handoff between agents | 16 | 3.6 [2.2–5.8] |
| MCP / agent-to-agent protocol | 186 / 16 | 42.0 / 3.6 |

| Topology | n | multi-turn conv. | human pause | model code | MCP |
|---|---|---|---|---|---|
| sequential | 147 | 35 | 7 | 10 | 30 |
| parallel | 25 | 16 | 12 | 4 | 36 |
| reflection | 24 | 38 | 8 | 12 | 21 |
| loop | 93 | 72 | 8 | 30 | 41 |
| router | 21 | 76 | 24 | 10 | 29 |
| supervisor | 21 | 71 | 24 | 38 | 43 |
| hierarchical | 42 | 79 | 43 | 64 | 67 |
| custom | 21 | 62 | 52 | 33 | 62 |
| none (roster) | 45 | 58 | 31 | 47 | 73 |

Table 3: Capabilities by control-flow topology (% of systems with each capability). Associations: V (topology) .38 / .35 / .40 / .29; V (class) .28 / .26 / .38 / .29. Orchestrator (3) and network (1) shapes omitted.

### Two-thirds of LangGraph systems implement workflows or single-agent architectures
Of the 443 systems, 34.3% are classified as workflows, in which LLM calls never choose the path, and 33.0% as single-agent systems, together accounting for 67.3% of the corpus [62.8–71.5].

Only 21.0% implement fixed-roster multi-agent architectures, with a median of four agents (maximum 12), and a third of these (30 of 93) have exactly two; 11.7% construct their agent roster at run time.

> "Benchmarks and failure taxonomies focused on fixed-roster multi-agent architectures thus represent only a subset of deployed agentic systems, and would benefit from stratifying by the measured rather than the claimed class."

### Multi-agent systems predominantly adopt centralized coordination architectures
Two class–topology pairs cover 47.2% of systems: a workflow wired as a fixed sequence (122) and a single agent looping over its tools (87). Beyond these, workflows fan out in parallel (20), single agents reflect with a critic (24) or route once (14), and runtime rosters mostly have no fixed shape (45 of 52).

Of the 93 multi-agent systems, 42 are hierarchical and 21 supervisor-shaped, against 14 sequential, 7 router-shaped and 7 custom. Most of them (74.2%) nest subgraphs or in-node agents, 17.2% hand control from one agent to another, and a single system, a five-agent swarm, is peer-to-peer.

### Control-flow topology beats agent multiplicity for conversational and interruption behaviour
Pipelines resemble batch jobs: sequential and parallel graphs hold a conversation in 35% and 16% of cases and rarely run model code (10% and 4%), and generator–critic reflection loops converse in 38%. Loops, routers, supervisors and hierarchies, in which a model picks the next step for each request, converse in 71–79%, and hierarchies combine the most capabilities, running model-generated code in 64% of cases and pausing for a human in 43%.

For conversation and human pauses, the topology separates systems more sharply than the class (V = .38 vs .28 and .35 vs .26; every topology association has Holm-adjusted p ≤ .002 over the four), whereas for model code and MCP the two are comparable.

> "Reporting the control shape (pipeline, loop, hub, hierarchy) thus describes a system better than its agent count alone."

### Two-thirds of fixed-roster multi-agent systems are invisible from the outer graph alone
The outer graph shows 32 multi-agent systems where the closure shows 93 (Figure 3): 62 of the 93 (66.7% [56.6–75.4]) are not multi-agent at the outer graph. Overall, 93 systems (21.0%) change class between frame and closure, all but one towards more agents. 88 main-block systems were re-examined and divergence confirmed in 86. In one case, the outer graph showed more agents than the execution closure.

![Class over the outer graph against class over the execution closure; coloured ribbons are the 93 systems whose class changes](images/source-p4-1.png)

Among the 85 systems with hidden agents, the hidden agents are mostly deep-agent subagents behind a task tool (24 systems), agents built inside a node (18), compiled agent graphs added as a node (12), separate graphs invoked from a node (10) and agents behind an ordinary tool (7); 69.4% used prebuilt constructors. Hidden agents ran when selected by the model in 65.9% of systems, depending on the input in 17.6%, and on every invocation in 16.5%.

> "A test or trace with fixed inputs may therefore never exercise them. Visualizers, static analyzers and tracers that read only the compiled top-level graph would report a workflow where a supervisor and its subagents run; following the execution closure, and measuring test coverage over the agents a model can reach, would avoid this blind spot."

### Tool-protocol integration far exceeds agent-to-agent protocol integration
42.0% of systems integrate MCP, against 3.6% for an agent-to-agent protocol. MCP use increases with the class, from 28% of workflows and 38% of single agents to 55% of multi-agent systems and 73% of runtime rosters (V = .29, p < .001). Of the 145 multi-agent or runtime-roster systems, at most 14 (9.7% [5.8–15.6]) call an agent deployed elsewhere, an upper bound from a code scan that excludes SDK clients.

## RQ2: Are Systems Described Accurately? (beginning)
**Covers:** RQ2 Motivation and claim-coding Approach; full claim-vs-measured results are in the next chunk

### Motivation
READMEs are how users choose systems and how researchers sample them. If "multi-agent" in a README does not mean multi-agent in the code, keyword-sampled studies and evaluations inherit the error.

Checking software's self-description against its behaviour has a long line (Gorla et al. 2014; Liesenfeld and Dingemanse 2024), and README content has been coded systematically (Prana et al. 2019), but not for agent architecture.

### Approach (claim coding)
Each repository's _claimed_ architecture (multi-agent, single-agent, agentic-unspecified, or no agent claim), its scope (the system itself, or a framework, example or roadmap) and strength (explicit or implied), were coded from its name, GitHub description, topics and the README at the pinned commit, blind to the measured class. Only system-scoped claims enter the comparison: a template that lets users "build multi-agent pipelines" makes a capability claim, not a claim about itself.

Two human annotators coded the claims with a shared codebook, in two rounds. On the original 150 repositories, both independently coded a 15-repository pilot to refine the codebook and then a 50-repository validation set (class κ = .97, scope κ = .93, above a pre-set gate of .70); Annotator 2 then coded the remaining 85. When the corpus was extended, Annotator 2 coded the 429 added repositories, and Annotator 1 blindly re-coded a random 30 of them (κ = .80 [.62–.95]).

Annotator 2 recorded a confidence for each label, and both annotators jointly reviewed the 137 labels below 0.7, 92 of them among the 443 analysed systems. Claimed levels map to agent counts as none (no claim), one (single-agent or unspecified) and two or more (multi-agent); measured multi-agent and runtime-roster systems both count as two or more. A system _over-states_ its architecture when it claims more agents than measured and _under-states_ it when it claims fewer.

![README claim against measured class for the 443 systems; percentages are of each row](images/source-p5-1.png)

Figure 4 (introduced here; analysed in next page): README claim against measured class for the 443 systems; percentages are of each row. The top three rows are the 359 system-scoped claimants. The outlined cell: 71 multi-agent claims describe a fixed workflow.

### First result line in this chunk
Four in five systems claim to implement agents, and nearly half claim to be multi-agent. Of the 443 systems, 208 claim to be multi-agent, 106 single-agent and 45 agentic without saying how many, while 84 make no system-scoped claim. The mix is similar across all 579 harvested repositories (262, 45.3%, claim to be multi-agent).
