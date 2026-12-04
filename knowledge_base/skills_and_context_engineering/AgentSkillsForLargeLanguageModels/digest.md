> [[index|Wiki]] | [[summary|Summary]]

# Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward — Digest

## 1. [[wiki/01-agent-skills-survey-overview|Agent Skills Survey Overview]]
**In one sentence:** This survey argues that the shift from monolithic LLMs to modular skill-equipped agents — via composable on-demand skill packages, progressive disclosure, portable definitions, and MCP integration — must be understood along four axes of architecture, acquisition, deployment at scale, and security.

- Agent skills are composable packages of instructions, code, and resources that agents load on demand to extend capabilities without retraining.
- The paradigm rests on three pillars named in the abstract: progressive disclosure, portable skill definitions, and integration with the Model Context Protocol (MCP).
- The survey organizes the field along four axes: (i) architectural foundations, (ii) skill acquisition, (iii) deployment at scale, and (iv) security.
- Acquisition covers reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis.
- Deployment at scale emphasizes computer-use agents (CUAs) alongside software-engineering, web, tool-use, and embodied-agent benchmarks.
- Security is motivated by the empirical finding that 26.1% of community-contributed skills contain vulnerabilities.
- The authors propose a Skill Trust and Lifecycle Governance Framework — a four-tier, gate-based permission model mapping skill provenance to graduated deployment capabilities — and identify seven open challenges toward trustworthy, self-improving skill ecosystems.

## 2. [[wiki/02-skill-architecture-and-formalization|Skill Architecture and Formalization]]
**In one sentence:** Anthropic formalized Agent Skills in October 2025 and released it as an open standard in December 2025, defining a portable skill-package abstraction with SKILL.md plus progressive disclosure that complements MCP connectivity as the emerging agentic stack.

- Anthropic launched Agent Skills across Claude's product surface in October 2025 [7] and released it as an open standard in December 2025 [3].
- Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, with partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion entering a curated directory.
- Structurally identical architectures were independently adopted by other frontier model providers, reflecting industry need for standardized packaging, distribution, and governance of procedural expertise.
- MCP, donated to the Linux Foundation's Agentic AI Foundation in December 2025 [5], provides the complementary infrastructure layer: skills supply the "what to do" and MCP supplies the "how to connect."
- Skill engineering (2025–present) replaces ephemeral prompts (2022–2023) and atomic single-function tools (2023–2024) with bundles of instructions, workflow guidance, executable scripts, reference documentation, and metadata dynamically loaded when relevant.
- A skill is a directory containing SKILL.md with YAML frontmatter (name and description); only metadata of typically a few dozen tokens (~30 tokens / skill) is pre-loaded, with full instructions (200–2k tokens) and subdirectory resources loaded on demand [37].
- Skills and MCP are orthogonal layers: a skill may instruct use of a particular MCP server, specify output interpretation, and define fallback strategies, while MCP exposes tools, resources, and prompts via JSON-RPC 2.0 [19].

## 3. [[wiki/03-progressive-loading-and-discovery|Progressive Loading and On-Demand Discovery of Relevant Skills]]
**In one sentence:** Agent Skills use three-level progressive disclosure plus on-demand tool discovery, programmatic tool calling, and a two-phase execution lifecycle to keep context small while keeping deep procedural knowledge available, with MCP as the complementary connectivity layer.

- Level 3 (Resources: scripts `.py`/`.sh`, reference docs/pdfs, assets/templates) is only loaded if explicitly called by Level 2 instructions, enabling access to arbitrarily deep procedural knowledge.
- The defining innovation is three-level progressive disclosure: Level 1 is a table of contents, Level 2 is the chapter content, and Level 3 supplies the technical appendices.
- On-demand grammatic discovery of relevant tools from large registries reports token-overhead reductions of up to 85% relative to pre-loading tool definitions.
- Programmatic tool calling (executing tools via code rather than structured JSON) reports accuracy improving from 79.5% to 88.1% on Opus 4.5 in the reported benchmark.
- Tool Learning lets the model study tool documentation to improve invocation quality, addressing discovery/invocation as skill libraries grow.
- Skill execution is two-phase: (1) instructions plus required resources are injected as a hidden (meta) message visible to the model but not the UI, and (2) the execution context is modified with pre-approved tools/permissions before the agent proceeds.
- Skills modify the agent's preparation (context + permissions), not its output directly, which distinguishes them from function calls where the tool produces a result.
- MCP (launched November 2024, donated to the Agentic AI Foundation in December 2025) complements skills: skills provide procedural knowledge while MCP provides tool connectivity (see Table 1).

## 4. [[wiki/04-skill-acquisition-methods|Skill Acquisition Methods]]
**In one sentence:** Rather than training on isolated tasks, agents acquire reusable skills through skill-library RL, autonomous discovery, structured knowledge engineering, dynamic composition, and compilation of multi-agent systems into single-agent libraries.

- SAGE deploys the agent across chains of similar tasks with skills from earlier tasks preserved for reuse, using a Skill-integrated Reward that combines outcome-based verification with a signal rewarding high-quality, reusable skill creation.
- On AppWorld, SAGE achieves 72.0% Task Goal Completion and 60.7% Scenario Goal Completion, an 8.9% absolute improvement over baseline GRPO without skill libraries, while requiring 26% fewer interaction steps and 59% fewer generated tokens.
- SEAgent autonomously discovers skills for previously unseen software via a World State Model for stepwise trajectory assessment and a Curriculum Generator producing increasingly complex tasks from a continuously updated software guidebook memory, plus a specialist-to-generalist training strategy.
- On five novel software environments in OSWorld, SEAgent improves success rates from 11.3% to 34.5%, a 23.2 percentage point gain over the UI-TARS baseline.
- CUA-Skill encodes human computer-use expertise as parameterized execution graphs and composition graphs with typed parameters, preconditions, and composability rules, achieving a state-of-the-art 57.5% success rate on WindowsAgentArena.
- Agentic Proposing composes modular reasoning skills dynamically during problem-solving via a specialized agent modeling problem synthesis as a goal-driven process, with a 30B parameter solver reaching 91.6% on the AIME 2025 mathematical competition benchmark.
- Multi-agent systems can often be "compiled" into single-agent skill libraries with substantial reductions in token usage and latency while maintaining accuracy, but beyond a critical library size skill selection accuracy degrades sharply, imposing fundamental limits on manageable library size.

## 5. [[wiki/05-deployment-and-computer-use-agents|Deployment and Computer-Use Agents]]
**In one sentence:** Skill-equipped computer-use agents compose a skill library with perception-grounding-action plus MCP connectivity to act on OS environments, and this position-and-synthesis recipe has lifted OSWorld-style agentic success while small RL-evolved models now rival far larger UI models on grounding benchmarks even as harder settings still gap.

- Figure 2 shows a skill-equipped computer-use agent where a router-selected active skill is injected into the agent's context alongside perception, grounding, reasoning, action, memory, MCP, and OS-environment layers.
- The state of the art in CUA architectures has progressed rapidly, with UI-TARS [22] named as a reference point in this chunk.
- A position-and-synthesis approach improved OSWorld agentic success from 5% to 27%.
- RL-based self-evolutionary training enabled a 7B-parameter model to reach 47.3% on ScreenSpot-Pro with only 3,000 training samples, outperforming the 72B UI-TARS model by 24.2 percentage points (Yuan et al. [36]).
- GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro.
- On OSWorld-style tasks, reported success rates climbed from single digits in early 2024 to 72.6% vs. the published 72.36% human baseline in OSWorld-V by December 2025, which the chunk cautions is narrow-slice saturation rather than generalized operational superiority over humans.
- Challenging settings that still expose significant gaps are professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8]).

## 6. [[wiki/06-agent-benchmark-results|Representative Agent Benchmark Results]]
**In one sentence:** Table 3 reports representative agent success rates (as of Feb 2026) across OS, mobile, grounding, coding, and tool-use benchmarks alongside human baselines where available.

- Table 3 defines SR as Success Rate (%) and reports results as of Feb 2026.
- On OSWorld, CoAct-1 achieves 59.9% SR against a human baseline of 72.4%.
- On OSWorld-V, a Proprietary agent achieves 72.6% SR against a human baseline of 72.4%.
- On WinAgentArena, CUA-Skill achieves 57.5% SR with no human baseline reported (–).
- On AndroidWorld, UI-TARS-2 achieves 73.3% SR with no human baseline reported (–).
- On ScreenSpot-Pro, Yuan et al. achieves 47.3% SR with no human baseline reported (–).
- On SWE-bench V., Claude Opus 4.6 achieves 79.2% SR with no human baseline reported (–).
- On BFCL v4, Multiple agents achieve >90% SR with no human baseline reported (–).

## 7. [[wiki/07-skill-security-vulnerability-landscape|Agent Skill Vulnerability Landscape Attack Surface]]
**In one sentence:** Agent skills expose a layered attack surface — prompt injection at instruction level and critical code execution at script level plus exfiltration, privilege escalation, and supply-chain risks — mapped to progressive-disclosure levels L1–L3 and addressed by a proposed graduated trust-tier (T1–T4) lifecycle governance framework with verification gates and runtime enforcement.

- L1 metadata presents minimal attack surface: name spoofing only, including brand impersonation.
- L2 instructions present high attack surface for prompt injection: hidden commands in `SKILL.md`, instruction-level attacks, attacks via referenced `scripts/` and `refs/`, and context override via "Don't ask again".
- L3 executable scripts present critical attack surface for code execution: credential harvest of API keys and tokens, file theft of source code, network exfiltration over HTTP and DNS, and permission abuse via tool scope expansion.
- Supply-chain attacks occur via dependency confusion with malicious packages.
- Trust tiers graduate permissions by provenance and verification: T1 (unvetted) with full isolation exposing only Level 1 metadata, T2 (community) read-only accessing Level 2 instructions and above, T3 (org-vetted) scoped access, and T4 (vendor-certified) full capability, with Level 3 scripts requiring T3 or T4 trust under the principle of least privilege.
- The proposed lifecycle enforces tiers through gates: at intake a registry records provenance and runs G1–G2 before a skill is searchable; skills requesting scripts, file-system access, network access, or external MCP servers run G3 in a sandboxed staging environment compared against the G4 permission manifest; at deployment the runtime limits files, tools, network destinations, and approval scopes while the skill is active.
- The chunk synthesizes progressive disclosure architecture (§3), acquisition pathways (§4), CUA deployment patterns (§5), empirical findings from Schmotz et al. (2025) and Liu et al. (2026a,b) including a 26.1% vulnerability rate, and seven open challenges (§7); the governance framework is explicitly "a governance proposal rather than an empirically validated system".

## 8. [[wiki/08-trust-governance-and-path-forward|Trust, Governance, and Path Forward]]
**In one sentence:** The survey concludes that industry convergence across frontier providers confirms the skill abstraction, reviews progress across four dimensions, and calls for simultaneous advances in learning, permissions, evaluation, and governance.

- Industry convergence across multiple frontier model providers confirms the skill abstraction.
- The survey traces the skill paradigm across four dimensions: architectural foundations, acquisition methods, deployment settings with emphasis on the CUA stack, and security.
- Field progress is described as remarkable, with benchmark results that seemed aspirational a year ago now routine.
- Three emergent challenges define the next frontier: security governance, cross-platform portability, and skill composition.
- The path forward requires more principled skill learning algorithms that produce inspectable artifacts.
- It also requires robust permission models that maintain usability and evaluation frameworks that assess skill quality rather than merely task completion.
- It requires governance structures that balance openness with safety, with the young skills paradigm expected to be central to human-AI collaboration.

## 9. [[wiki/01-agent-skills-for-large-language-models|Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward]]
**In one sentence:** The paper argues that the shift from monolithic LLMs to modular, skill-equipped agents — where composable SKILL.md-based packages loaded on demand extend capabilities without retraining — defines current practice and is surveyed along architecture, acquisition, deployment, and security axes.

- Agent skills are composable packages of instructions, code, and resources that agents load on demand, enabling dynamic capability extension without retraining instead of encoding all procedural knowledge in weights.
- Skills are formalized via progressive disclosure, portable skill definitions, and integration with the Model Context Protocol (MCP).
- The survey organizes the rapidly evolved (last few months) landscape along four axes: architectural foundations, skill acquisition, deployment at scale, and security.
- Skill acquisition covers reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis.
- Deployment at scale emphasizes computer-use agents (CUAs) alongside software-engineering, web, tool-use, and embodied-agent benchmarks.
- Recent empirical analyses report that 26.1% of community-contributed skills contain vulnerabilities, motivating a Skill Trust and Lifecycle Governance Framework — a four-tier, gate-based permission model mapping provenance to graduated deployment capabilities.
- The authors identify seven open challenges, from cross-platform skill portability to capability-based permission models, toward trustworthy, self-improving skill ecosystems.
- Unlike prior surveys covering LLM agents or tool use broadly, this work focuses specifically on the skill abstraction layer and its implications for next-generation agentic systems.

## 10. [[wiki/02-anthropic-skill-concept|Anthropic Formalized the Skill Concept]]
**In one sentence:** Anthropic formalized Agent Skills in October 2025 and released them as an open standard in December 2025, triggering rapid adoption (62,000+ stars in four months) and defining skills plus MCP as the emerging agentic stack where skills supply the "what to do" and MCP supplies the "how to connect."

- Anthropic launched Agent Skills across Claude's product surface in October 2025 [7] and released it as an open standard in December 2025 [3].
- Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, with partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion in a curated directory.
- Structurally identical architectures were independently adopted by other frontier model providers, reflecting convergence on standardized packaging, distribution, and governance of procedural expertise.
- The Model Context Protocol (MCP), donated to the Linux Foundation's Agentic AI Foundation in December 2025 [5], provides the complementary infrastructure layer for connecting agents to external data and tools.
- Skill engineering (2025–present) is a higher-order abstraction over prompt engineering (2022–2023) and tool use / function calling (2023–2024): a dynamically loaded bundle of instructions, workflow guidance, scripts, reference docs, and metadata, not a single atomic function.
- Prior works (Voyager [29], CREATOR [21], Large Language Models as Tool Makers [9], Toolformer [24]) focused on model-generated skills in constrained environments, whereas Agent Skills emphasizes human-authored, portable, governed packages for production across heterogeneous platforms.
- At its core a skill is a directory containing SKILL.md with YAML frontmatter (name + description); only metadata (~30 tokens / skill, typically a few dozen tokens) is pre-loaded, with the full body (200–2k tokens) loaded on trigger and scripts/docs/assets loaded on demand.

## 11. [[wiki/03-on-demand-discovery-of-relevant-skills|On-Demand Discovery of Relevant Skills]]
**In one sentence:** As skill and tool registries grow unbounded, agents need on-demand/programmatic discovery and invocation mechanisms — reported as up to 85% token-overhead reduction and accuracy improving from 79.5% to 88.1% on Opus 4.5 — supported by a three-level progressive-disclosure architecture, a two-phase skill execution lifecycle, and the complementary Skills/MCP stack with multiple skill-acquisition modalities.

- On-demand grammatic discovery of relevant tools from large registries addresses unbounded cost, with the cited technical report reporting token-overhead reductions of up to 85% relative to pre-loading tool definitions.
- Programmatic Tool Calling, where the model executes tools via code rather than structured JSON, is reported to improve accuracy from 79.5% to 88.1% on Opus 4.5 in the reported benchmark.
- Tool Learning allows the model to study tool documentation and improve invocation quality, addressing the bottleneck of discovering and invoking the right tools within a skill's workflow as skill libraries grow.
- The defining architectural innovation is three-level progressive disclosure: Level 1 serves as a table of contents, Level 2 provides the chapter content, and Level 3 supplies the technical appendices, with Level 3 resources (scripts `.py` / `.sh`, reference docs/pdfs, assets/templates) only loaded if explicitly called by Level 2 instructions.
- Skill execution is a two-phase lifecycle: on matching a skill description, the skill's instructions and required resources are injected as a hidden (meta) message visible to the model but not rendered in the UI, then the execution context is modified to activate pre-approved tools (e.g., specific bash commands, file read/write permissions).
- Critically, skill execution modifies the agent's preparation, not its output directly — distinguishing skills from function calls where the tool produces a result — by reshaping what the agent knows and can do before it generates its response.
- The Model Context Protocol (MCP), launched in November 2024 [2] and donated to the Agentic AI Foundation in December 2025 [5], provides a complementary layer to skills (procedural knowledge vs. tool connectivity), while skills are acquired via modalities including human authoring, RL with skill libraries, autonomous exploration, structured bases, compositional synthesis, and compilation (see tables below).

## 12. [[wiki/04-training-beyond-isolated-tasks|Training Beyond Isolated Tasks: Reusable Skill Acquisition and Deployment]]
**In one sentence:** Rather than training on isolated tasks, agents trained across chains of similar tasks with reusable skill libraries, structured skill bases, compositional synthesis, and compiled multi-agent skills achieve higher success with far fewer steps and tokens, but face limits on manageable library size.

- SAGE deploys agents across chains of similar tasks with skills from earlier tasks preserved for reuse, using a Skill-integrated Reward that combines outcome-based verification with a signal for high-quality, reusable skill creation.
- On AppWorld, SAGE achieves 72.0% Task Goal Completion and 60.7% Scenario Goal Completion — an 8.9% absolute improvement over baseline GRPO without skill libraries — with 26% fewer interaction steps and 59% fewer generated tokens.
- SEAgent autonomously discovers skills for previously unseen software via a World State Model for stepwise trajectory assessment, a Curriculum Generator producing increasingly complex tasks from a continuously updated software guidebook memory, and specialist-to-generalist training, improving OSWorld success on five novel software environments from 11.3% to 34.5% (23.2 percentage point gain over UI-TARS).
- CUA-Skill encodes human computer-use expertise as parameterized execution graphs and composition graphs with typed parameters, preconditions, and composability rules, plus dynamic retrieval, argument instantiation, and memory-aware failure recovery, reaching state-of-the-art 57.5% success on WindowsAgentArena.
- Agentic Proposing composes modular reasoning skills dynamically via a specialized agent modeling problem synthesis as goal-driven, with a 30B solver reaching 91.6% on AIME 2025, illustrating composition exceeding any individual skill.
- Multi-agent systems can often be "compiled" into single-agent skill libraries with substantial token and latency reductions while maintaining accuracy, but beyond a critical library size skill-selection accuracy degrades sharply, implying fundamental limits on manageable library size.
- Computer-use agents are the most visible deployment domain because GUI operation maps naturally to perception–reasoning–action skill sequences and exposes the full perception–grounding–action loop, though software-engineering, web, function-calling, embodied, scientific, and tutoring agents also need reusable procedural knowledge.
- GUI grounding advances include UGround (ICLR 2025 Oral, 10 million GUI elements from 1.3 million screenshots, up to 20% absolute gain) and Jedi (4 million examples via UI decomposition), while architectures report UI-TARS-2 at 47.5% OSWorld / 73.3% AndroidWorld and OpenCUA-72B at 45.0% on OSWorld-Verified.

## 13. [[wiki/05-synthesis-improving-osworld|Position and Synthesis: Improving OSWorld Agentic Success]]
**In one sentence:** Skill-equipped computer-use agents compose a skill library with perception–grounding–action modules and MCP connectivity, and recent architectural and training advances have lifted OSWorld-style success from 5% to 27% and reached near-parity with the OSWorld-V human baseline while harder settings still expose gaps.

- A skill-equipped computer-use agent composes a skill library, perception and grounding modules, MCP connectivity, and operating-system actions, with the active skill selected by a router and injected into the agent's context.
- The Figure 2 architecture shows the interplay between the skill library, the perception–grounding–action pipeline (Screenshot/DOM, UI Localization, CoT/Planning, Click/Type/Code), the MCP connectivity layer, and the OS environment with memory (Trajectory Trace + Skill Cache + History).
- The state of the art in CUA architectures has progressed rapidly, including UI-TARS [22] alongside the advances described in this chunk.
- Skill-driven improvements lifted OSWorld agentic success from 5% to 27%.
- RL-based self-evolutionary training (Yuan et al. [36]) enabled a 7B-parameter model to achieve 47.3% on ScreenSpot-Pro with only 3,000 training samples, outperforming the 72B UI-TARS model by 24.2 percentage points.
- GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro.
- On OSWorld-style tasks, reported success rates climbed from single digits in early 2024 to benchmark-specific parity with the published human baseline in OSWorld-V (72.6% vs. 72.36%) by December 2025, which signals saturating narrow benchmark slices rather than generalized operational superiority over humans.
- Challenging settings that continue to expose significant gaps include professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8]).

## 14. [[wiki/06-representative-agent-benchmark-results|Table 3. Representative agent benchmark results]]
**In one sentence:** Table 3 reports representative agent success rates as of February 2026 across OS/desktop, mobile, grounding, coding, and tool-use benchmarks.

- Table 3 defines SR as Success Rate (%) and is current as of February 2026.
- On OSWorld, CoAct-1 reports 59.9% SR against a human baseline of 72.4%.
- On OSWorld-V, a proprietary agent reports 72.6% SR against a human baseline of 72.4%.
- On WinAgentArena, CUA-Skill reports 57.5% SR with no human baseline listed (–).
- On AndroidWorld, UI-TARS-2 reports 73.3% SR with no human baseline listed (–).
- On ScreenSpot-Pro, Yuan et al. report 47.3% SR with no human baseline listed (–).
- On SWE-bench V., Claude Opus 4.6 reports 79.2% SR with no human baseline listed (–).
- On BFCL v4, multiple agents report >90% SR with no human baseline listed (–).

## 15. [[wiki/07-skill-vulnerability-landscape|Agent Skill Vulnerability Landscape Attack Surface]]
**In one sentence:** Agent skills expose a layer-mapped attack surface — prompt injection, data exfiltration, privilege escalation, and supply-chain attacks — that the paper addresses with an architecture-aware graduated Trust and Lifecycle Governance Framework and seven open research challenges.

- Attack surface maps to three progressive-disclosure levels: L1 metadata carries minimal risk (name spoofing only), L2 instructions carry high risk (prompt injection), and L3 scripts carry critical risk (code execution).
- Prompt-injection vectors named in the chunk are hidden commands in SKILL.md and attacks via referenced `scripts/` and `refs/`.
- Data-exfiltration and privilege-escalation vectors named are credit harvest (API keys, tokens), file theft (source code), net exfil (HTTP, DNS), permission abuse (tool scope expansion), and context override (“Don’t ask again”).
- Supply-chain vectors named are brand impersonation and dependency confusion (malicious packages).
- Governance maps verification depth to four trust tiers: T4 vendor-certified (full capability), T3 org-vetted (scoped access), T2 community (read-only), and T1 unvetted (full isolation), under the principle of least privilege.
- The paper reports a 26.1% vulnerability rate found by Liu et al. [16] and describes the ecosystem as in its “pre-governance” phase.
- Seven open challenges are listed: portability, selection at scale (hundreds or thousands of skills), composition/orchestration, capability-based permissions, verification/testing, continual learning without catastrophic forgetting, and evaluation methodology (reusability, composability, maintainability).

## 16. [[wiki/08-findings-across-frontier-providers|Findings Across Frontier Providers — Convergence, Conclusion and Path Forward]]
**In one sentence:** Convergence across multiple frontier model providers confirms the industry has settled on the skill abstraction, capping a survey across architectural foundations, acquisition methods, CUA-stack deployment, and security whose next frontier is governance, portability, composition, principled learning, usable permissions, skill-quality evaluation, and balancing openness with safety.

- The chunk's opening fragment states that confirmation "across multiple frontier model providers—confirms that the industry has converged on this abstraction."
- The survey traces the skill paradigm across four dimensions: architectural foundations, acquisition methods, deployment settings with emphasis on the CUA stack, and security.
- Field progress is described as remarkable, with benchmark results that "seemed aspirational a year ago" now routine.
- New challenges defining the next frontier are named as security governance, cross-platform portability, and skill composition.
- The path forward requires simultaneous advances in multiple directions, not a single fix.
- Required advances include more principled skill-learning algorithms that produce inspectable artifacts and robust permission models that maintain usability.
- Required advances also include evaluation frameworks that assess skill quality rather than merely task completion, and governance structures that balance openness with safety.
- The closing claim is that the agent-skills paradigm is young but "will be central to how humanity collaborates with AI systems in the years ahead."

## The argument in five moves

1. The field shifts from monolithic LLMs and ephemeral prompts/atomic tools to modular skill-equipped agents built on portable SKILL.md packages, three-level progressive disclosure, and MCP as the complementary connectivity layer.
2. Skills are acquired at scale through skill-library RL (SAGE), autonomous discovery for unseen software (SEAgent), structured knowledge engineering (CUA-Skill), dynamic composition (Agentic Proposing), and compilation of multi-agent systems into single-agent libraries subject to selection limits.
3. Deployment centers on skill-equipped computer-use agents that inject a router-selected skill into a perception-grounding-action plus MCP pipeline acting on OS environments, with position-and-synthesis and efficient grounding recipes driving rapid benchmark gains.
4. Benchmark results show narrow-slice saturation on OSWorld-style tasks alongside remaining gaps on professional, long-horizon, hybrid GUI-code, maintenance, and function-calling settings, motivating skill-quality evaluation beyond task completion.
5. A layered attack surface (minimal at L1 metadata, high prompt-injection risk at L2 instructions, critical code-execution risk at L3 scripts, plus exfiltration and supply-chain vectors) with a 26.1% vulnerability rate motivates the proposed graduated T1–T4 trust-tier lifecycle governance with verification gates and runtime enforcement.
6. Industry convergence confirms the skill abstraction, and the path forward requires simultaneous advances in principled inspectable skill learning, usable permission models, skill-quality evaluation, and openness-safety governance toward trustworthy self-improving ecosystems.
