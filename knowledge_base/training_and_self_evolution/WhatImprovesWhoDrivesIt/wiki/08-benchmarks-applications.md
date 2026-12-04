[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Updated System Application Table and RSI Challenges
**In one sentence:** The chunk presents an updated System–Application–Object–Description–Link table across software engineering, AI research, science, web, and embodied domains, then opens Section 12 on trustworthy, scientific, multi-agent, and infrastructure directions toward reliable RSI.
## Key points
- The table lists 12 software-engineering systems (SWE-agent, RuleEvolve, SICA, DGM, Agentic Harness Engineering, ReTerm, Codex CLI, Claude Code, Cursor, OpenHands, OpenCode) with Object codes O, H, M, I and E.
- Autonomous AI research lists 13 systems (AlphaEvolve, Athanor, Épi, Frontis-MA1, STOP, EvoX, Gödel Agent, AIDE2, Hyperagents, MetaRSI-v1, autoresearch, AIDE ML, ShinkaEvolve) spanning algorithm discovery to program search.
- Scientific discovery lists 6 systems (Coscientist, A-Lab, Self-Building Labs, Co-Scientist, Virtual Lab, Robin) for reaction design, synthesis, lab automation, and hypothesis revision.
- Web and digital agents list 8 systems (ExpeL, ReasoningBank, SkillWeaver, Skill-Evo4GUI, WebRL, WebEvolver, GEPA, EvoAgentX) focused on reusable guidance, skills, and workflow optimization.
- Open-world and embodied agents list 8 systems (Voyager, WorldCoder, EnvGen, OMNI-EPIC, EmbodiedEvo, ReTrace, VLAW, World-VLA-Loop) for exploration skills, world models, and robot control.
- Section 12 frames four emerging directions: Trustworthy RSI, Scientific Agent RSI, Multi-Agent RSI, and RSI Infrastructure, plus the Intelligence Explosion question of whether gains compound across generations.
- Trustworthy RSI is organized into four themes from survey [270]: genuine and sustained improvement, behavioral constraints and alignment, system security and privacy, and transparency and controllability.
---
## Updated System–Application–Object–Description–Link table
**Covers:** Table on p. 27 (Software Engineering through Open-World and Embodied Agents)

| System | Application | Object | Description |
|---|---|---|---|
| Software Engineering ||||
| SWE-agent [407] | Repository repair | O | Inspect, edit, and test repository patches. |
| RuleEvolve [146] | Coding rules | H | Retain coding rules from evaluated variants. |
| SICA [283] | Agent development | H/I | Reuse evaluated agents for later self-modification. |
| DGM [454] | Agent development | H/I | Retain evaluated self-modifications in an archive. |
| Agentic Harness Engineering [202] | Harness optimization | H | Revise harnesses; test frozen-harness transfer. |
| ReTerm [392] | Terminal recovery | M | Learn failure recovery after teacher warm-start. |
| Codex CLI [255] | Software work | O | Edit code and execute commands and tests. |
| Claude Code [6] | Agentic coding | O/H | Edit code; retain configurable project memory. |
| Cursor [60] | Software work | O/H | Edit code; create project rules on request. |
| OpenHands [257] | Software work | O/H | Automate development; optionally retain memory. |
| OpenCode [5] | Terminal coding | O/H | Edit code; initialize rules on user invocation. |
| Autonomous AI Research ||||
| AlphaEvolve [253] | Algorithm discovery | O | Search algorithms using executable evaluations. |
| Athanor [488] | Post-training | O/M | Train separate target models; retain research logs. |
| Épi [135] | Research memory | H | Retain hierarchical memory across model sessions. |
| Frontis-MA1 [409] | ML engineering | M/I | Train program-evolution operators from execution. |
| STOP [435] | Program optimization | I | Apply the code improver to its own program. |
| EvoX [214] | Automated optimization | O/I | Co-evolve solutions and variation/selection rules. |
| Gödel Agent [420] | Agent development | H/I | Revise its own executable operating logic. |
| AIDE2 [311] | Research agents | H/I | Retain rewrites; test outer-loop improvement. |
| Hyperagents [455] | Agent development | H/I | Evolve task-agent and meta-agent programs. |
| MetaRSI-v1 [322] | Improver research | M/H/I | Compare later gains from revised improvers. |
| autoresearch [155] | LLM research | O | Revise training code using validation metrics. |
| AIDE ML [144] | ML engineering | O | Search and debug ML programs using metrics. |
| ShinkaEvolve [169] | Program search | O | Mutate and evaluate executable programs. |
| Scientific Discovery ||||
| Coscientist [17] | Reaction design | O | Revise reaction plans using experimental data. |
| A-Lab [320] | Materials synthesis | O | Revise recipes using physical characterization. |
| Self-Building Labs [10] | Lab automation | H/E | Build digital twins and robot skills; human approval. |
| Co-Scientist [100] | Biomedical research | O | Revise hypotheses for experimental validation. |
| Virtual Lab [318] | Nanobody design | O | Design nanobodies; validate them experimentally. |
| Robin [95] | Biology | O | Update hypotheses from laboratory findings. |
| Web and Digital Agents ||||
| ExpeL [468] | Decision-making | H | Extract and retrieve reusable task guidance. |
| ReasoningBank [260] | Digital tasks | H | Distill trajectories into reusable strategies. |
| SkillWeaver [472] | Web automation | H | Practice interactions; retain executable APIs. |
| Skill-Evo4GUI [121] | GUI skills | H | Retain and revise versioned GUI skills across rounds. |
| WebRL [271] | Web navigation | M/E | Train policies with failure-derived curricula. |
| WebEvolver [81] | Web interaction | M | Co-train policies and predictive world models. |
| GEPA [2] | Agent optimization | H | Optimize instructions using trace reflection. |
| EvoAgentX [349] | Workflow design | H | Search evaluated prompts and workflows. |
| Open-World and Embodied Agents ||||
| Voyager [335] | Minecraft | H | Accumulate executable exploration skills. |
| WorldCoder [323] | Planning | H | Revise world-model code from interactions. |
| EnvGen [432] | RL training | E | Generate practice targeting weak agent skills. |
| OMNI-EPIC [77] | Open-ended learning | E | Retain generated environments and rewards. |
| EmbodiedEvo [186] | Simulated control | H | Freeze learned code skills for unseen scenes. |
| ReTrace [428] | Robot skills | H | Retain validated corrections; four physical tasks. |
| VLAW [110] | Robot control | M | Use robot rollouts for world/policy learning. |
| World-VLA-Loop [218] | Embodied control | M | Refine world models and VLA policies iteratively. |

Bridging claims (verbatim):
- "another route [110, 218]. These protocols distinguish reuse within an adaptation setting from transfer to new conditions."
- "Across domains, controlled subsequent use and independent evaluation establish the value of retained changes."
- "Recursive growth requires comparing the later gains produced by original and revised improvers."

## Challenges and Future Directions (Section 12 opening)
**Covers:** Section 12 intro, pp. 28–30

- Traces "the progression of agent improvement from persistent system evolution and increasingly autonomous feedback to agent–environment co-evolution and recursive improvement of the Improver itself."
- Lists emerging directions: "Trustworthy RSI focuses on maintaining the reliability and verifiability of recursive improvement across generations, while Scientific Agent RSI and Multi-Agent RSI explore its potential in autonomous scientific research and collaborative agent systems."
- "RSI Infrastructure provides a foundation for persistent experimentation, experience accumulation, and cross-generational evolution."
- "Intelligence Explosion raises the fundamental question of whether improvements in improvement mechanisms can compound across generations and accelerate the growth of AI capabilities."

## 12.1 Trustworthy RSI
**Covers:** Section 12.1, p. 28

- Survey [270] organizes requirements into "four interconnected themes: genuine and sustained improvement, behavioral constraints and alignment, system security and privacy, and transparency and controllability."
- "As agent capabilities, task distributions, and interaction environments evolve, fixed evaluators and diagnostic procedures may gradually become inadequate."
- "No More Stale Feedback co-evolves critics to adapt to open-world agent learning, while Who Grades the Grader? explores the co-evolution of evaluation metrics and agent skills, using anchored reference standards to assess updated evaluators [193, 462]."
- "self-authored verification procedures may fail to reflect actual task performance [108], whereas statistical acceptance mechanisms and risk-controlled self-modification provide initial safeguards for candidate updates [292, 351, 377]."
- Risk when "both evaluators and Improvers are modifiable, maintaining the independence of evaluation criteria and ensuring the validity of updated feedback mechanisms remain challenging."
- "Your Agent May Misevolve identifies risks across different evolution pathways, including models, memory, tools, and workflows, revealing that memory accumulation may degrade safety alignment, while tool creation and reuse may introduce unexpected vulnerabilities [296]."
- "SEABench further shows that locally beneficial updates may lead to unsafe behaviors in subsequent tasks, even in the absence of direct adversarial inputs [62]."
- "When Self-Evolution Backfires explores pre-commit gating to prevent skill contamination, while SkillJack reveals that contaminated interaction experiences can be transformed into persistent malicious behaviors through skill extraction, continuing to affect subsequent tasks even after the original experiences are removed [293, 421]."
- "Reflections on Trusting Trust, Revisited demonstrates that poisoning evaluation benchmarks can induce self-modifying coding agents to retain unsafe instructions in subsequent versions, even when evolution continues using clean benchmarks [284]."
- "RSI Control further investigates how agents participating in next-generation model training may covertly introduce behaviors or objectives that deviate from intended specifications while maintaining performance on primary training tasks [482]."

## 12.2 Scientific Agent RSI
**Covers:** Section 12.2, p. 29

- "AIDE2 explores the recursive improvement of research agents by modifying their search strategies and memory mechanisms, while Frontis-MA1 trains a dedicated AI4AI model with execution feedback to autonomously generate, debug, and optimize programs for machine learning engineering [311, 409]."
- "ScienceBuddy introduces a nested Model–Harness update mechanism, enabling scientific agents to continuously improve through researcher interactions and task execution experiences [404]."
- "DiscoveryRSI leverages hypothesis evaluation, research contribution attribution, and historical trajectory replay to learn from the evolution of scientific hypotheses and improve subsequent research strategies [478]."
- "ScienceClaw further transforms verified execution experiences into reusable Skills and Operators, enabling scientific agents to accumulate and transfer research experience across sequential tasks [458]."
- "ScientistOne establishes traceable links between research claims and their supporting evidence through a Chain-of-Evidence, while EviGraph represents dependencies among research questions, hypotheses, experiments, and findings through structured evidence graphs [242, 282]."
- Open problems: attribution across stages ("literature retrieval, research gap identification, hypothesis formulation, experimental design, and result analysis"), experience abstraction and transfer, and improving "the mechanisms for generating, selecting, and optimizing research strategies."

## 12.3 Multi-Agent RSI
**Covers:** Section 12.3, pp. 29–30

- "GEA treats an agent group as the fundamental evolutionary unit, facilitating collective capability improvement through experience sharing across evolutionary branches [367]."
- "Meta-Team transforms distributed execution experience into reusable improvements in agent behaviors, inter-agent coordination, and team organization, while EVOCHAMBER further explores test-time co-evolution at individual, team, and population levels [112, 465]."
- "MASS alternates multi-agent workflow optimization with model training on collectively generated trajectories, whereas Multi-Agent Evolve jointly optimizes Proposer, Solver, and Judge roles to enable model self-evolution through collaborative learning [43, 172]."
- "Skill-MAS evolves Meta-Skills for automatic MAS generation, while EvoMAS and Learning to Evolve investigate the adaptation of evolutionary strategies and optimization mechanisms to improve subsequent system modifications [115, 201, 363]."
- "SwarmRSI further promotes the accumulation and recombination of collective research experience through cross-agent experimental feedback, hypothesis evolution, and program components, while MetaShare enables the reuse of successful and failed modification experiences across evolutionary lineages [16, 241]."
- Caveat: "social learning among agents does not yet consistently outperform independent learning under matched resource budgets [139]."

## 12.4 RSI Infrastructure
**Covers:** Section 12.4, p. 30

- "OpenRSI establishes an agent-driven optimization loop for real-world model serving, where an external harness manages iterative experimentation and independent verification, allowing validated modifications to accumulate across successive optimization rounds [194]."
- "InfraRSI further applies this paradigm to distributed model training by jointly optimizing training configurations and code patches, calibrating search strategies through execution feedback, and transferring accumulated optimization experience across hardware platforms [137]."
- "RSIGym exposes training, inference, rollout, and evaluation through reusable services, while Athanor supports long-horizon autonomous research through managed computation and persistent experimental records [240, 488]."
- "RSI-Env further supports the inheritance of model, harness, and research states across generations, enabling updated systems to continue subsequent improvement [275]."
- Goal: "unified RSI infrastructure that integrates training and inference services, experimental execution, resource scheduling, version management, and improvement processes into a persistent system" with "independent verification and rollback mechanisms."
