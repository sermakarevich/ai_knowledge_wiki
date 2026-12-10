> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SoK: Agentic Skills — Beyond Tool Use in LLM Agents (Overview)
**In one sentence:** This Systematization of Knowledge defines reusable agentic skills as callable procedural-knowledge modules and maps their full lifecycle, seven design patterns, representation × scope taxonomy, security/governance risks, and evaluation toward robust, verifiable, certifiable skills.
## Key points
- Agentic skills are defined as reusable, callable modules packaging procedural knowledge with explicit applicability conditions, execution policies, termination criteria, and reusable interfaces for long-horizon workflows.
- The motivating inefficiency is that agents re-derive execution strategy from scratch each task — e.g., a coding agent treats its hundred-and-first null-pointer debug as novel because procedural knowledge disappears at the end of every context window.
- The paper maps the skill layer across the full lifecycle: discovery, practice, distillation, storage, composition, evaluation, and update.
- It introduces two complementary taxonomies: seven system-level design patterns for packaging/execution, and an orthogonal representation × scope taxonomy (natural language, code, policy, hybrid × web, OS, software engineering, robotics).
- Pattern examples named in the chunk include metadata-driven progressive disclosure, executable code skills, self-evolving libraries, and marketplace distribution.
- Security/governance analysis covers supply-chain risks, prompt injection via skill payloads, and trust-tiered execution, anchored by the ClawHavoc case study with nearly 1,200 malicious skills infiltrating a major agent marketplace and exfiltrating API keys, cryptocurrency wallets, and browser credentials at scale.
- Evaluation focuses on deterministic approaches, with benchmark evidence that curated skills can substantially improve agent success rates while self-generated skills may degrade them.
---
## Abstract
**Covers:** Abstract (arXiv:2602.20867v1 [cs.CR] 24 Feb 2026)

Agentic systems increasingly rely on reusable procedural capabilities, a.k.a. agentic skills, described verbatim as:

> "callable modules that package procedural knowledge with explicit applicability conditions, execution policies, termination criteria, and reusable interfaces."

Unlike one-off plans or atomic tool calls, skills operate across tasks. The paper maps the skill layer across discovery, practice, distillation, storage, composition, evaluation, and update, and introduces two taxonomies: seven design patterns (from metadata-driven progressive disclosure and executable code skills to self-evolving libraries and marketplace distribution) and an orthogonal representation × scope taxonomy (natural language, code, policy, hybrid × web, OS, software engineering, robotics).

| Claim in Abstract | Exact detail |
|---|---|
| Security focus | Supply-chain risks, prompt injection via skill payloads, trust-tiered execution |
| Anchor case | ClawHavoc campaign: nearly 1,200 malicious skills infiltrated a major agent marketplace, exfiltrating API keys, cryptocurrency wallets, and browser credentials at scale |
| Evaluation claim | Curated skills can substantially improve agent success rates while self-generated skills may degrade them |
| Goal | Robust, verifiable, and certifiable skills for real-world autonomous agents |

Authors: Yanna Jiang, Delong Li, Haiyu Deng, Baihe Ma, Xu Wang, Qin Wang, Guangsheng Yu; affiliations: University of Technology Sydney and CSIRO Data61.

## Introduction and contributions
**Covers:** §1 Introduction and Contributions list; §2 opening; Reading map §§2–§11

LLM agents have advanced from single-turn QA to multi-step autonomous systems that browse the web, write/debug software, orchestrate tools in sequence, and collaborate as multi-agent teams, yet each new task forces re-derivation of strategy from scratch. The paper's central abstraction is:

> "We define a skill as a reusable, callable module that encapsulates a sequence of actions"

with applicability conditions, termination criteria, and callable interface, making it a first-class unit of procedural knowledge. Skills differ from tools (atomic primitives with fixed interfaces), plans (one-time reasoning scaffolds), and episodic memories (stored observations) in that they are simultaneously executable, reusable, and governable.

Prior roots cited: cognitive architectures ACT-R and Soar (procedural memory), RL option frameworks and hierarchical policies; what is new is convergence in the LLM agent, with forms ranging from natural-language playbooks and executable Python scripts to marketplace-distributed plugins. Existing surveys cover LLM agents broadly, tool use, or multi-agent coordination; none adopt a skill-centric lens across acquisition to governance.

Six contributions claimed:

- Unified definition (§2), formalized as S = (C, π, T, R), with boundary conditions separating skills from tools, plans, and memory.
- Skill lifecycle model (§4) from discovery through evaluation and update, with representative systems linked to stages.
- Seven-pattern design taxonomy (§5) for packaging, loading, and execution.
- Orthogonal representation × scope taxonomy (§5.10) plus integration with the seven patterns.
- Security and governance analysis (§7): threat models, trust tiers, pattern-specific risk matrix, ClawHavoc anchor case.
- Evaluation framework (§8) with metrics, benchmark mapping, and anchor case showing curated skills outperform self-generated ones.

Reading map given: §2 defines abstraction; §3 methodology; §4 lifecycle; §5 seven patterns + representation×scope; §6 acquisition and composition; §7 security/governance including ClawHavoc; §8 evaluation; §9 cross-cutting observations and limitations; §10 open challenges; §11 conclusion.

**Covers:** Abstract, §1 Introduction through §2 opening; contributions and reading map §§2–§11
