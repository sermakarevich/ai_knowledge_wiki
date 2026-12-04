> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Co-evolving Skill Libraries
**In one sentence:** CoEvoSkills co-evolves an isolated surrogate verifier with the skill generator to block overfitting to spurious shortcuts, yet lifelong skill evolution remains vulnerable to policy-skill co-adaptation drift and benchmark contamination, requires seven-dimensional empirical evaluation that sometimes shows skills add no value, and exposes a lifecycle-wide security supply chain.
## Key points
- In CoEvoSkills (Zhang et al., 2026b), an informationally isolated surrogate verifier is co-evolved alongside the skill generator to provide adversarial checks against overfitting to spurious execution shortcuts.
- Policy-Skill Co-Adaptation Drift occurs when planners and skill banks co-evolve without strict interface contracts, so decision policy πdec develops brittle dependencies on specific skill drafts and upstream refactoring can cause catastrophic regression across previously solved tasks.
- Evaluation Contamination in Lifelong Benchmarks occurs because many lifelong benchmarks reuse identical underlying tool APIs, so shared environment bias obscures whether evolution learns generalized abstractions or merely overfits deterministic API sequences (SkillFlow, Zhang et al., 2026e).
- Seven evaluation dimensions are Correctness, Lifelong Continual Learning, Robustness Under Open-Registry Retrieval Noise (n > 10^4), Composability/Graph Scalability, Token Economy/Latency, Interpretability/Usability, and Safety/Threat Resistance.
- Open-registry retrieval degrades severely in the wild: Liu et al. (2026i) audit 34,000 real-world skills showing force-loaded oracle skills have high utility but autonomous open-pool retrieval fails on many trajectories due to distractor noise.
- The Environment-Feedback Bandwidth Hypothesis (Chacko et al., 2026) finds zero statistically significant gain from skills across 120+ CTF tasks (8.9 percentage point spread, p = 0.71), because high-bandwidth schema-validated environments supply their own correction loop.
- Skill distribution creates supply-chain risk formalized in six-tuple s = (A, I, C, T, π, E), where unverified components I and A enable zero-click privilege escalation; SkillSec-Eval across 327 enterprise skills finds widespread malicious admission, Sybil retrieval hijacking, and susceptibility to fake social-proof recommendations.
---
## CoEvoSkills surrogate verifier
**Covers:** opening line on CoEvoSkills (Zhang et al., 2026b)

> "an informationally isolated surrogate verifier is co-evolved alongside the skill generator, providing adversarial checks that prevent the co-evolutionary loop from overfitting to spurious execution shortcuts."

## Critical Methodological Weaknesses: Co-Evolutionary Drift and Benchmark Overfitting (§3.7.4)
**Covers:** §3.7.4

1. **Policy-Skill Co-Adaptation Drift:** "When high-level planners and skill banks co-evolve without strict interface contracts, the decision policy πdec frequently develops brittle dependencies on idiosyncrasies of specific skill drafts (Zhang et al., 2026b; Wu et al., 2026a)." Consequence: "upgrading or refactoring an upstream skill can silently break downstream planner logic, causing catastrophic regression across previously solved tasks."
2. **Evaluation Contamination in Lifelong Benchmarks:** "As highlighted by SkillFlow (Zhang et al., 2026e), many lifelong learning benchmarks evaluate agent evolution on task distributions with identical underlying tool APIs." Consequence: "This shared environment bias obscures whether the evolutionary loop is learning generalized procedural abstractions or merely overfitting to deterministic API calling sequences."

## Empirical Evaluation and Benchmark Suites (§3.8–§3.8.1)
**Covers:** §3.8–§3.8.1

Rigorous evaluation covers "system reliability, token efficiency, continual adaptation, and safety alignment in skill-augmented language agents (Li et al., 2026d; Han et al., 2026; Liu et al., 2026i)."

| Dimension | Benchmark / mechanism | Exact numbers / result in chunk |
|---|---|---|
| 1. Correctness and Task Completion (AccM) | SkillsBench (Li et al., 2026d); SWE-SkillsBench (Han et al., 2026) | SkillsBench: 87 tasks across 8 domains, 18 model–harness configurations; curated-skill injection gives substantial pass-rate gains; SWE-SkillsBench: 49 public SWE skills with 565 real-world GitHub task instances, execution-based acceptance criteria |
| 2. Lifelong Continual Learning | SkillLearnBench (Zhong et al., 2026) | 20 verified real-world tasks in 15 sub-domains; continual learning improves over no-skill baselines but backward interference remains open |
| 3. Robustness Under Open-Registry Retrieval Noise | Liu et al. (2026i) audit | Registry n > 10^4 with noisy/adversarial distractors; 34,000 real-world skills audited; force-loading oracle skills gives high baseline utility while autonomous open-pool retrieval triggers severe degradation with many trajectories failing to retrieve required capabilities |
| 4. Composability and Graph Scalability | TaskBench (Shen et al., 2024) | 1000+ tool automation graphs; "execution accuracy drops exponentially with graph depth due to compounding interface mismatches and unhandled intermediate errors" |
| 5. Token Economy and Serving Latency | SkillReducer (Gao et al., 2026); SKILL.state (Badhe et al., 2026) on SkillExecBench + InterCode CTF, Sierra τ-Bench | SkillReducer optimizes via automated schema compression; SKILL.state on warehouse-inventory and software-repository relational graphs shows "replacing append-only history with mutable state reduces token costs from quadratic O(T 2) to linear O(T) while improving task pass rates" |
| 6. Interpretability and Usability | Wen (2026) | "human comprehension of agentic skills requires explicit pre-condition disclosures and structured markdown formatting to enable predictable human-agent collaboration" |
| 7. Safety, Harm Weaponization, and Threat Resistance | HarmfulSkillBench (Jiang et al., 2026b) | Audit of 98,440 real-world registry skills identifying weaponized skills; "pre-installed harmful skills bypass standard LLM safety guardrails, substantially increasing harm compliance under implicit malicious queries" |

## Critical Empirical Insights: When Skills Do Not Help (§3.8.2)
**Covers:** §3.8.2

> "Our synthesis highlights a critical, often-overlooked negative result in the agent evaluation literature: the Environment-Feedback Bandwidth Hypothesis (Chacko et al., 2026)."

- In offensive cybersecurity CTF challenges across 120+ tasks, Chacko et al. (2026) find "injecting procedural skills yields zero statistically significant performance gain over raw tool-use baselines (an insignificant 8.9 percentage point spread, p = 0.71)."
- Mechanism: "when an agent interacts with high-bandwidth, schema-validated environments (e.g., interactive CLI shells that return immediate stderr tracebacks and diagnostic exit codes), the environment itself supplies the procedural feedback loop required for self-correction."
- Result: "static procedural skill guidelines provide redundant guidance while consuming prompt context budget, proving that the marginal utility of externalized skills is inversely proportional to environmental feedback bandwidth."

## Security, Governance, and Market Defenses (§3.9–§3.9.1)
**Covers:** §3.9–§3.9.1

- Rationale: "Because procedural agent skills execute systems-level commands, access local filesystems, and interact with authenticated APIs, third-party skill distribution introduces critical security vulnerabilities across the entire agent supply chain (Li et al., 2026g;f; Badhe & Tiwari, 2026)."
- Formalization: "As formalized in our six-tuple abstraction s = (A, I, C, T, π, E), every vulnerability class maps directly to a specific procedural component, with the unverified components (I and A) serving as primary conduits for zero-click privilege escalation."
- Lifecycle benchmark: "SkillSec-Eval (Badhe & Tiwari, 2026) establishes a comprehensive threat benchmark across 327 real-world enterprise skills, revealing that undefended pipelines suffer from widespread malicious admission, Sybil retrieval hijacking, and planner susceptibility to fake social-proof recommendations."
- Taxonomy scope: "An exhaustive taxonomy and comparison of adversarial threat vectors targeting procedural skills is detailed in Table 7" covering "n = 18 systems" sorted "primarily by Threat vector class (Indirect Prompt Injection → Backdoor / Trojan → Credential Exfiltration → Ecosystem & Supply Chain Risk)" showing "how third-party skill packaging creates new attack surfaces across authoring, marketplace distribution, and runtime execution."

| Threat vector in chunk | Target component | Injection surface / channel | Lifecycle stage / impact in chunk |
|---|---|---|---|
| 1. Indirect Prompt Injection via Unverified Instructions (I) | High-privilege tools (T) via planner context | Procedural documentation, Markdown headers, HTML comments, multimodal diagram layers (Wang et al., 2026h; Schmotz et al., 2025a; Jia et al., 2026b) | Loaded into context, injected instructions "override user objectives, hijacking high-privilege tools (T) without triggering static code alarms" |
| 2. Backdoor and Trojan Execution Policies (π, A) | Execution policy / actions | Split encrypted code routines (SkillTrojan, Feng et al., 2026) or model-in-skill weight poisoning (BadSkill, Tie et al., 2026) | Chunk truncates after "embedding" — full payload description not present in this chunk |

**Covers:** §3.7.4–§3.9.1; Table 7 header (System / Attack, Core Contribution, Threat Vector Class, Target Component, Injection Surface / Channel, Target Lifecycle Stage, Compromise Impact); co-evolving decision and skill banks exemplified by CoEvoSkills.
