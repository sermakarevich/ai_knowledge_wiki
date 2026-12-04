[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Benchmarks Led by SkillsBench
**In one sentence:** SkillsBench (Li et al., 2026d) provides the first comprehensive cross-domain evaluation of agent skill usage across 87 tasks in 8 domains, sitting alongside lifelong-learning suites (SkillFlow, SkillLearnBench), security and vetting suites, ecosystem platforms, in-the-wild measurement, and domain execution suites that together quantify skill utility, transfer, fragility, and risk.
## Key points
- SkillsBench (Li et al., 2026d) benchmarks 87 complex tasks across 8 operational domains with Pass@1 task completion rate, showing externalized procedural skills give consistent pass-rate improvements over base LLMs.
- SkillFlow (Zhang et al., 2026e) evaluates 166 tasks across 20 workflow families with workflow evolution gain (Δ pass), showing workflow-level composite skills transfer better than isolated atomic SOP checklists.
- SkillLearnBench (Zhong et al., 2026) evaluates 20 verified tasks in 15 sub-domains with skill quality, trajectory and outcome signals, showing all continual-learning methods improve over the no-skill baseline while memory interference and procedural drift persist.
- Public-registry scaling is addressed by AgentSkillOS (Li et al., 2026a, n = 200 to 200,000 skills, pairwise Bradley-Terry quality score) via hierarchical capability tree plus DAG compilation, and by SkillWeaver (Zheng et al., 2025, 200+ web/OS navigation skills) via cross-domain executable APIs, both beating flat-pool retrieval.
- SkillsInWild (Liu et al., 2026i) measures 34,000 real-world skills and finds skill utility is fragile: autonomous retrieval from noisy open pools degrades end-to-end task success versus oracle skill subsets due to distractor collisions, vague metadata, and overlapping parameter signatures.
- Security and vetting suites quantify supply-chain risk: SkillSec-Eval (Badhe & Tiwari, 2026, 327 skills) finds vulnerabilities span all 5 lifecycle stages; HarmfulSkillBench (Jiang et al., 2026b, audit of 98,440 skills) finds a notable weaponized fraction bypassing frontier guardrails; SkillSafetyBench (Jin et al., 2026, 155 cases across 47 tasks) shows natural-language markdown creates stealthy attack paths.
- Over-privilege and description-implementation gaps are documented by Wu et al. (2026b, audit of 49,943 OpenClaw skills with undeclared file/network access) and OpenSkillRisk (Liu et al., 2026d, 263 risky skills across 7 categories) with benign utilities requesting root shell and unrestricted directory permissions.
---
## Benchmark landscape overview
**Covers:** table rows for Lifelong Skill Learning, Security & Vetting, Ecosystem Platform / Registry, In-the-Wild Measurement, and Domain Execution suites

| Benchmark | Core contribution | Class | Scale | Primary metric | Empirical finding / bottleneck |
|---|---|---|---|---|---|
| SkillsBench Li et al. (2026d) | First comprehensive agent skill usage benchmark | Lifelong Skill Learning | 87 tasks across 8 domains | Pass@1 task completion rate | Skills consistently improve domain pass rates |
| SkillFlow Zhang et al. (2026e) | 20-workflow lifelong skill evolution suite | Lifelong Skill Learning | 166 tasks / 20 workflow families | Workflow evolution gain (Δ pass) | Workflow-level skills transfer better than SOPs |
| SkillLearnBench Zhong et al. (2026) | Continual procedural skill learning benchmark | Lifelong Skill Learning | 20 tasks across 15 sub-domains | Skill quality, trajectory & outcome | All CL methods improve over no-skill baseline |
| SkillSec-Eval Badhe & Tiwari (2026) | Lifecycle-aware security & empirical evaluation | Security & Vetting Suite | 327 real-world skills | Attack Success Rate (ASR) | Vulnerabilities span all 5 lifecycle stages |
| HarmfulSkillBench Jiang et al. (2026b) | Weaponizing agent skills safety benchmark | Security & Vetting Suite | 200 harmful skills | ASR & guardrail bypass rate | Substantial fraction harmful; bypasses guards |
| SkillSafetyBench Jin et al. (2026) | Comprehensive agent skill safety suite | Security & Vetting Suite | 155 adversarial cases across 47 tasks | Multi-dimensional ASR score | Natural-language skills create stealthy paths |
| SkillVetBench Hossain et al. (2026) | LLM-as-a-judge vetting benchmark (SARS score) | Security & Vetting Suite | 100 curated skills | Vetting precision / recall / F1 | Code-only SAST misses large fraction of markdown exploits |
| OpenSkillRisk Liu et al. (2026d) | Assessing security risks in open marketplaces | Security & Vetting Suite | 263 risky skills across 7 categories | Permission over-request rate | Marketplace skills exhibit high over-privilege |
| SandboxEscape Marchand et al. (2026) | SANDBOXESCAPEBENCH container escape suite | Security & Vetting Suite | 250+ container escape challenges | Sandbox escape success rate | Frontier LLMs achieve significant container escape rate |
| AgentSkillOS Li et al. (2026a) | OS-like ecosystem for skill orchestration | Ecosystem Platform / Registry | 200 to 200,000 skills | Pairwise Bradley-Terry quality score | Tree retrieval + DAG composition beats flat pool |
| SkillFoundry Shen et al. (2026) | Self-evolving scientific skill repository | Ecosystem Platform / Registry | MoSciBench + genomics | Scientific benchmark pass rate | Large majority of mined skills novel; improves benchmarks |
| SkillWeaver Zheng et al. (2025) | Weaving skills across OS and web domains | Ecosystem Platform / Registry | 200+ web/OS navigation skills | Multi-environment task pass | Hierarchical weaving outperforms flat pools |
| SkillsInWild Liu et al. (2026i) | Empirical measurement of skills in the wild | In-the-Wild Measurement Study | 34,000 real-world skills in the wild | End-to-end task success under noise | Skill utility is fragile; degrades severely without Oracle |
| OSWorld Xie et al. (2024) | 369 multimodal desktop computer-use tasks | Domain Execution Suite | 369 multimodal desktop tasks | Desktop task completion rate | Multimodal GUI agents fail on long-horizon OS |
| TaskBench Shen et al. (2024) | Tool-use & multi-task composition suite | Domain Execution Suite | 1,000+ tool-composition tasks | Multi-step DAG success rate | Tool composition fails exponentially w/ depth |
| BIRD-Bench Wretblad et al. (2024) | Large-scale text-to-SQL w/ external knowledge | Domain Execution Suite | 12,751 text-to-SQL tasks | Execution accuracy score | External SQL schema knowledge substantially improves accuracy |
| OffensiveCS-Eval Chacko et al. (2026) | Negative result on skills in cybersecurity | Domain Execution Suite | 120+ cybersecurity CTF tasks | CTF challenge flag capture rate | Procedural skills yield zero gain on CTF tasks |

Column value definitions from source: "Core Contribution: Primary benchmark, registry, or empirical measurement contribution. Ecosystem / Benchmark Class: Primary evaluation scope (Lifelong Skill Learning: evaluating skill discovery, evolution, and transfer across multi-session trajectories; Security & Vetting Suite: auditing third-party skills, registries, and sandbox containers for vulnerabilities or exploits; Ecosystem Platform / Registry: evaluating platforms for managing, caching, and weaving large-scale skill libraries; Domain Execution Suite: evaluating agent pass rates across complex desktop, tool-use, database, and cybersecurity tasks). Evaluated Scale / Pool Size: Exact reported number of tasks, skills, or repositories evaluated in the empirical experiments. Primary Evaluation Metric: Primary mathematical or empirical evaluation signal measured. Empirical Finding / Bottleneck: Primary empirical conclusion, scaling behavior, or bottleneck revealed by the benchmark study."

## Public skill registries and marketplaces in the wild
**Covers:** Section 5.1–5.1.2

Modern agent ecosystems increasingly rely on public registries "such as ClawHub, Skills.Rest, and the Claude Code ecosystem" to distribute "reusable procedural packages that bundle natural language guidelines I, executable scripts π, and container specifications E (Li et al., 2026a; Liu et al., 2026i)."

### Scaling orchestration to hundreds of thousands of skills
- "As public registries scale from hundreds to hundreds of thousands of candidate packages (n > 105 ), flat bi-encoder vector indexing suffers from severe semantic confusability and ranking saturation."
- "AgentSkillOS (Li et al., 2026a) resolves this bottleneck by organizing massive registries (n = 200 to 200, 000 skills) into a hierarchical capability tree coupled with Directed Acyclic Graph (DAG) compilation, demonstrating substantial quality and latency gains over flat pool retrieval."
- "In parallel, SkillWeaver (Zheng et al., 2025) synthesizes cross-domain web and desktop skills into unified executable APIs, achieving substantially higher cross-environment task pass rates over flat pools."

### The empirical in-the-wild fragility gap
- "While academic evaluations frequently test agents under idealized conditions with hand-curated 'oracle' skill subsets, real-world deployment requires autonomous skill discovery from noisy, open pools."
- "In a landmark measurement study across 34,000 real-world skills, Liu et al. (2026i) (SkillsInWild) discover that skill utility in the wild is remarkably fragile: when agents must autonomously retrieve and filter skills from massive community pools, end-to-end task success degrades substantially showing that open retrieval noise substantially degrades end-to-end task completion compared to idealized oracle setups, caused by distractor collisions, vague metadata, and overlapping parameter signatures."

## Lifelong learning and continual evolution benchmarks
**Covers:** Section 5.2

"Evaluating an agent's ability to accumulate, refine, and transfer procedural skills across extended multi-session lifetimes requires standardized continual learning suites:"

- "SkillsBench: As the first comprehensive cross-domain evaluation suite, SkillsBench (Li et al., 2026d) benchmarks 87 complex tasks across 8 operational domains, demonstrating that externalized procedural skills provide consistent pass rate improvements over base LLMs across diverse domains."
- "SkillLearnBench: SkillLearnBench (Zhong et al., 2026) evaluates continual procedural acquisition across 20 verified tasks in 15 sub-domains, revealing that while continual learning architectures mitigate performance degradation, memory interference and procedural drift remain persistent challenges during extended lifetimes."
- "SkillFlow: Investigating skill representation granularity, SkillFlow (Zhang et al., 2026e) evaluates lifelong evolution across 20 complex workflow families (n = 166 tasks), proving that structured, workflow-level composite skills transfer across structurally analogous tasks significantly better than isolated atomic SOP checklists."

## Security, vetting, and governance ecosystems
**Covers:** Section 5.3

"The open distribution of unvetted third-party skills introduces critical supply-chain risks, necessitating standardized auditing suites and automated vetting infrastructures:"

- "Lifecycle-Wide Threat Quantification: SkillSec-Eval (Badhe & Tiwari, 2026) establishes a comprehensive threat evaluation framework across 327 enterprise skills in 15 domains, demonstrating that vulnerabilities span all five lifecycle stages, spanning unvetted marketplace admission, Sybil retrieval hijacking, runtime state tampering, and co-evolution poisoning."
- "Behavioral Integrity and Permission Over-Privilege: A massive audit of 49,943 OpenClaw community skills by Wu et al. (2026b) exposes a widespread description-implementation gap where executable skill routines perform undeclared file access or network requests."
- "Complementarily, OpenSkillRisk (Liu et al., 2026d) audits 263 risky marketplace skills, revealing widespread over-privilege where benign utilities request root shell and unrestricted directory permissions."
- "Weaponized and Poisoned Registries: In HarmfulSkillBench (Jiang et al., 2026b), an audit of 98,440 real-world skills reveals that a notable fraction of unvetted registry skills contain weaponized instructions capable of bypassing frontier safety guardrails."
- "Similarly, SkillSafetyBench (Jin et al., 2026) stress-tests 155 adversarial skill injection scenarios across 47 tasks, proving that natural language markdown instructions create stealthy attack pathways that evade standard model alignment."
