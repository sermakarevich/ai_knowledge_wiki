> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction and Background
**In one sentence:** This chunk frames LLM coding agents augmented with reusable audit skills as a promising but underexamined approach to smart-contract auditing, and motivates the first systematic study of 83 wild-collected skills on EVMBench across seven agent–model configurations along design, effectiveness, and behavioral-impact dimensions.
## Key points
- LLM agents, notably Claude Code [10] and OpenAI Codex [37], have evolved beyond code completion into general-purpose software-engineering agents that navigate repositories [7], localize defects [13], execute test suites [14], invoke external tools, and coordinate multi-step workflows with increasing autonomy.
- Smart-contract auditing requires repository understanding, domain-specific reasoning, tool-assisted analysis, and careful validation of suspected vulnerabilities; agents show strong vulnerability-discovery potential, yet fully autonomous audits still struggle with reliable detection [40], [50].
- Agent skills package domain knowledge, workflows, tool-use instructions, vulnerability taxonomies, and validation criteria into reusable artifacts, with audit-oriented skills appearing across marketplaces and community repositories [1]–[4], [30], [52].
- Prior work leaves a gap: general skill studies cover broad domains or software engineering [24], [29], [53] at a black-box level, while smart-contract research examined native LLM/agent auditing, repair, and exploitation [32], [35], [45], [50], [51], leaving skill-augmented auditing underexplored.
- The study collects and curates 83 smart-contract audit skills from the wild and evaluates them on EVMBench [50] across seven agent–model configurations, organized as RQ1 Design, RQ2 Effectiveness, and RQ3 Behavioral Impact.
- Previewed results: skills are mostly lightweight but heterogeneous hybrid auditing playbooks; effectiveness is driven primarily by backend model rather than harness, with Codex/GPT-5.5 gaining +22.8% Detect Score and +43.2% Detect Award without additional computational overhead; a same-backend DeepSeek-V4-Pro ablation isolates model capability as the main factor.
- Triggering is the key bottleneck: only Codex/GPT-5.5 activates skills consistently across all audits; when invoked, skills preserve a shared six-stage audit workflow while showing distinct loading patterns and configuration-dependent effects on knowledge use, tool invocation, and workflow structure.
- Skills follow Anthropic's Agent Skills Specification (December 2025, agentskills.io/specification), adopted across Claude Code, OpenAI Codex, Google Antigravity (formerly Gemini) [23], and other harnesses [8], with staged loading — discovery (metadata only), activation (full SKILL.md on task match), execution (follow instructions plus bundled resources) — keeping context overhead minimal until needed.
---
## 1. Abstract — problem, corpus, and main findings
The abstract defines skills as "reusable artifacts that package domain knowledge, workflows, and tool-use instructions" for agents including Claude Code and OpenAI Codex, and states that little is known about how such skills are designed or how they affect effectiveness and behavior in practice.
Method stated verbatim in scope: "We systematically collect 83 smart contract audit skills from the wild and evaluate them on EVMBench across seven agent–model configurations."
Three dimensions examined:
- (i) design characteristics including structure, knowledge representations, workflows, and tool dependencies;
- (ii) effectiveness in improving vulnerability detection;
- (iii) influence on agent execution trajectories.
Findings stated:
- "audit skills are mostly lightweight but heterogeneous in design, covering a broad yet imbalanced range of vulnerability types."
- "effectiveness is determined primarily by the model rather than the agent harness: Codex/GPT-5.5 achieves the largest gains, improving detection score by 22.8% and captured award by 43.2%."
- "skill triggering is a key bottleneck. When triggered, skills preserve a shared six-stage audit workflow while exhibiting distinct loading patterns and differential effects on agent behavior across configurations."
Artifacts released: skill corpus and artifacts to support future research.
Index Terms: Empirical Study, Agent Skills, Smart Contracts.

## 2. Section I — Introduction: agents, auditing asymmetry, and research questions
Agents-as-auditors context: "LLM agents, especially widely used harnesses such as Claude Code [10] and OpenAI Codex [37], are evolving beyond code completion assistants into general-purpose software engineering agents. They can navigate code repositories [7], localize defects [13], execute test suites [14], invoke external tools, and coordinate multi-step workflows with increasing autonomy."
Auditing fit and difficulty: auditing "requires repository understanding, domain-specific reasoning, tool-assisted analysis, and careful validation of suspected vulnerabilities" and "recent evaluations indicate that fully autonomous audits still struggle with reliable detection [40], [50]."
Epigraph (verbatim):
> "Coding agents are superhuman at finding vulnerabilities, and smart contract security is too asymmetric: defenders need to fix every bug while attackers need just one exploit to steal funds."
> — Manuel Araóz, May 27, 2026, Co-founder of OpenZeppelin [11]
Research questions (verbatim):
- "RQ1: (Design) What are the design characteristics of smart contract audit skills?"
- "RQ2: (Effectiveness) How does the availability of smart contract audit skills affect the vulnerability detection effectiveness of agents in realistic audit tasks?"
- "RQ3: (Behavioral Impact) How do audit skills influence the execution trajectories of coding agents?"
Design preview (§IV): "mostly lightweight and instruction-centric, yet heterogeneous," packaging knowledge "as hybrid auditing playbooks rather than monolithic prompts, combining heuristic, procedural, reporting, conceptual, and example-based knowledge"; "commonly tool-augmented, although only a minority explicitly depend on vulnerability analysis tools, with static analysis being the dominant technique"; "moderately complex, checkpoint-driven procedures"; "vulnerability coverage is broad but imbalanced: classical smart contract risks are widely covered, while protocol-specific and DeFi-oriented risks form a fragmented long tail."
Effectiveness/behavior preview (§V–§VI): benefits "depend strongly on whether agents can actually use them"; "Under native flagship models, audit skills consistently improve Detect Score, with Codex/GPT-5.5 achieving the largest gains (+22.8% Detect Score and +43.2% Detect Award) without additional computational overhead"; "same-backend ablation with DeepSeek-V4-Pro shows that skill effectiveness is driven primarily by backend model capability rather than the agent harness"; "skills induce statistically significant shifts in six of seven configurations, but triggering remains the key bottleneck: only Codex/GPT-5.5 activates skills consistently across all audits"; "When invoked, skills preserve a shared six-stage audit workflow while introducing distinct loading patterns and configuration-dependent effects on knowledge usage, tool invocation, and workflow structure."
Contributions (verbatim):
- "We provide the first empirical analysis of smart contract audit skills and characterize their design across structure, knowledge representation, tool dependencies, workflow, and vulnerability coverage."
- "We evaluate audit skills on realistic vulnerability detection tasks and identify backend model capability as the main factor governing their effectiveness."
- "We analyze execution trajectories and show how skill triggering and invocation patterns shape agent behavior."

## 3. Section II — Preliminaries: what a skill is and why auditing is the testbed
Skill definition source: "Agent Skills Specification was released by Anthropic in December 2025 and has since been adopted across Claude Code [10], OpenAI Codex [37], Google Antigravity (formerly Gemini) [23], and other agent harnesses [8]"; "Shortly afterward, Anthropic published The Complete Guide to Building Skills for Claude [16], which defines a skill as:" (verbatim definition):
> "A skill is a set of instructions—packaged as a simple folder that teaches Claude how to handle specific tasks or workflows."
Skill composition: "packaged as a folder containing a mandatory SKILL.md file and optional supporting" files; "The SKILL.md file stores metadata (e.g., name and description) together with task instructions, while additional files and directories may bundle scripts, reference materials, templates, and other resources." Installation: "either within a project workspace or in a global skill directory, where they are automatically discovered by compatible agent harnesses."
Skill execution — three phases:
- discovery: "the agent loads only the metadata of available skills";
- activation: "When a task matches a skill's description, the agent activates the skill by loading the complete SKILL.md instructions into context";
- execution: "the agent follows the loaded instructions and may access bundled resources as needed." Rationale: "allows agents to maintain a large skill library while adding only minimal context overhead until a skill is needed."
Why smart-contract auditing (three reasons given):
- realistic and consequential: agents show strong potential for vulnerability discovery, yet benchmarks indicate fully autonomous audits still struggle with reliable detection [40], [50];
- naturally rich artifacts rather than simple prompt shortcuts [28], potentially encoding domain knowledge, vulnerability taxonomies, tool-use instructions, audit workflows, and validation criteria;
- provides both an emerging ecosystem of real-world audit skills [52] and realistic audit benchmarks [50], enabling study of design, activation, and execution use — unlike SkillsBench [29] and SWE-Skills-Bench [24], whose black-box evaluations give limited insight into domain-specific design, activation behavior, or execution-level mechanisms.

## 4. Section III opening — collection and curation workflow (Fig. 1)
Lead-in: "Before answering RQs mentioned in §I, we first collect and curate a corpus of smart contract audit skills in this section."
Fig. 1 "Workflow of skills collection and curation" pairs:
- Skill Sources → Marketplaces, Aggregators, Benchmarks;
- Skill Curation → Selection, Deduplication, Dataset (labeled steps Selection, Deduplication, Dataset and ❶ Skill Sources / ❷ Skill Curation in the figure text).
No further collection numbers are in this chunk beyond the 83-skill corpus stated in Abstract/Introduction.

**Covers:** Abstract through §I Introduction, §II Preliminaries (definition, composition, execution, targeted-skills rationale), and §III opening / Fig. 1 collection–curation workflow.
