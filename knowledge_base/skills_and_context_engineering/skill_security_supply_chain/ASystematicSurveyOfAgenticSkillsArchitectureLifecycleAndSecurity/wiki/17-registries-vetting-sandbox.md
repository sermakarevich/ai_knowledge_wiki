> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Automated Vetting Leaderboards and Sandbox
**In one sentence:** Automated LLM-as-judge vetting (SkillVetBench/SARS) and sandbox-escape probing (SandboxEscape) complement domain testbeds and motivate Zero-Trust, graph-compiled, feedback-aware skill architectures.
## Key points
- SkillVetBench (Hossain et al., 2026) vets 100 curated skills with the multi-dimensional Skill Agentic Risk Score (SARS), where hybrid semantic judges eliminate false negatives on markdown-layer exploits that bypass traditional SAST scanners.
- SandboxEscape (Marchand et al., 2026) shows frontier LLMs have non-trivial container breakout capability in improperly configured Docker sandboxes.
- Domain testbeds quantify scale effects: OSWorld spans 369 open-ended desktop tasks across Ubuntu/Windows/macOS, TaskBench spans 1,000+ tool composition graphs with success dropping exponentially as DAG depth grows, and BIRD-Bench spans 12,751 text-to-SQL queries.
- OffensiveCS-Eval (Chacko et al., 2026) gives a negative result over 120+ CTF tasks: static procedural skills yield zero statistically significant gain over raw tool baselines when CLI stderr tracebacks and exit codes supply the feedback loop.
- At registry scale (n > 10^5), flat dense retrievers collapse from semantic crowding and distractor collisions, while SkillRouter holds sub-second median latency at 80K scale via bi-encoder filtering plus cross-encoder reranking.
- Flat skill chains (sN ◦ ··· ◦ s1) incur O(N) global replanning on failure, whereas GraSP-style typed DAG orchestration enables locality-bounded O(dh) subtree recovery.
- The survey's forward fix for open distribution is Zero-Trust Procedural Architectures combining constraint-guided Datalog provers (SemiA), hardware-enforced capability sandboxing, and cryptographic provenance signatures (SecureAgentSkills).
---
## Automated vetting leaderboards and sandbox isolation
**Covers:** Automated Vetting Leaderboards and Sandbox Isolation subsection

| Benchmark | Authors | Mechanism / scale | Finding (verbatim/close) |
|---|---|---|---|
| SkillVetBench | Hossain et al., 2026 | LLM-as-a-judge security vetting benchmark across 100 curated skills; multi-dimensional Skill Agentic Risk Score (SARS) | "hybrid semantic judges eliminate false negatives on markdown-layer exploits that bypass traditional SAST scanners" |
| SandboxEscape | Marchand et al., 2026 | Frontier LLMs executed in improperly configured Docker sandboxes | "frontier LLMs exhibit non-trivial container breakout capabilities" |

## Domain-specific task execution environments (§5.4)
**Covers:** §5.4 Desktop/Mobile, Web/Task graphs, SWE/DB, CTF negative result

- Desktop and Mobile OS Automation: OSWorld (Xie et al., 2024) evaluates multimodal agents across 369 open-ended desktop tasks in real Ubuntu, Windows, and macOS installations; AndroidInTheWild (Rawles et al., 2023) benchmarks touch-screen mobile workflows.
- Web Browsing and Tool Composition Graphs: WebArena (Zhou et al., 2024) and WebVoyager (He et al., 2024) evaluate multi-page e-commerce and administrative web automation; TaskBench (Shen et al., 2024) tests 1,000+ tool composition graphs, "proving that execution success drops exponentially as the Directed Acyclic Graph (DAG) dependency depth increases."
- Software Engineering and Relational Database Querying: SWE-bench (Jimenez et al., 2024) evaluates end-to-end GitHub issue resolution against unit test suites; BIRD-Bench (Wretblad et al., 2024) measures text-to-SQL execution accuracy across 12,751 queries, "proving that domain-specific database schema skills substantially improve query execution accuracy over raw schema baselines."
- The CTF Negative Result and Feedback Bandwidth: OffensiveCS-Eval (Chacko et al., 2026) across 120+ tasks establishes that "static procedural skills provide zero statistically significant performance gain over raw tool baselines" because "immediate terminal stderr tracebacks and exit codes" supply self-correction, "proving that externalized skill utility is inversely proportional to environmental feedback bandwidth."

## Open challenges and future directions (§6.1–§6.6)
**Covers:** §6–§6.6

- 6.1 Cross-Model Portability and SLM Deployment: skills authored for frontier models (e.g., Claude 3.7, GPT-4.5) fail on SLMs (3B–8B parameters) or quantized on-device builds via context window constraints, strict schema brittleness, and formatting hallucinations (Xu et al., 2026; Ling et al., 2026); proposed fix is model-agnostic serialization and lightweight engines (e.g., SkillDroid (Chen et al., 2026b), SkillOrchestra (Wang et al., 2026g)) compiling guidelines into "compact, verifiable state machines."
- 6.2 Sub-Second Dynamic Routing over Massive Registries (n > 10^5): flat dense embedding retrievers collapse from "semantic crowding, near-synonym confusability, and distractor collisions" (Liu et al., 2026i); SkillRouter (Zheng et al., 2026) shows sub-second median latency at 80K via bi-encoder filtering and cross-encoder reranking; at millions scale the survey calls for hierarchical capability trees and self-reflective meta-routers (AgentSkillOS (Li et al., 2026a)).
- 6.3 Graph-Structured Compilation and Locality-Bounded Error Recovery: flat sequential chains (sN ◦ ··· ◦ s1) trigger "catastrophic trajectory abortion or expensive global replanning (O(N))" on intermediate failure (Shen et al., 2024); GraSP (Xia et al., 2026c) enables "locality-bounded subtree recovery (O(dh))"; ContractSkill (Lu et al., 2026b) adds formal pre/post-condition invariants for "provably safe error recovery."
- 6.4 Zero-Trust Marketplace Security and Formal Program Verification: open unvetted packages create supply-chain risk from "description-implementation gaps" (Wu et al., 2026b) and "container breakout risks under misconfigured runtimes" (Marchand et al., 2026); because "natural language instructions I act as porous channels for indirect prompt injection and stealthy exfiltration" (Wang et al., 2026h; Schmotz et al., 2025a; Ji et al., 2026), governance must combine "constraint-guided formal Datalog provers (SemiA (Wen et al., 2026)) with hardware-enforced capability sandboxing and cryptographic provenance signatures (SecureAgentSkills (Li et al., 2026f))."
- 6.5 Lifelong Policy-Skill Co-Evolution without Procedural Drift: when policy πdec and memory M adapt without ground-truth supervision, "Co-Adaptation Drift" lets noisy rewards reinforce suboptimal heuristics (Zhang et al., 2026b; Wu et al., 2026a; Zhong et al., 2026); fixes are "virtual procedural paging (MemGPT (Packer et al., 2023), AutoSkill (Yang et al., 2026b))" and "non-parametric semantic policy gradient methods (Skill-Pro (Mi et al., 2026), Skill-R1 (Vishe et al., 2026))."
- 6.6 The Environmental Feedback Boundary and Lifelong Benchmark Realism: the Environment-Feedback Bandwidth Hypothesis (Chacko et al., 2026) states externalized skills give "diminishing marginal utility" in high-bandwidth schema-validated environments; future suites must modulate feedback bandwidth via interactive long-horizon testbeds (SkillsBench (Li et al., 2026d), SWE-SkillsBench (Han et al., 2026)).

## Conclusion and limitations (§7–§8)
**Covers:** §7 Conclusion; §8 Limitations

- Conclusion claim: moving from monolithic prompting and atomic tool use to "externalized executable skills" decouples "high-level cognitive planning from deterministic, procedural execution," addressing context scaling and reliability bottlenecks; the work formalizes the skill abstraction and a lifecycle-oriented reference architecture.
- Limitations: fast-moving runtimes/APIs/harnesses will outdate analyzed systems; focus is software engineering, OS automation, web navigation, and data analysis with only partial coverage of embodied robotics (physical dynamics/latency); analysis is English-language and Python/JavaScript-centric, reflecting open-source registries and public benchmarks.
**Covers:** Automated Vetting Leaderboards and Sandbox Isolation; §5.4 Domain-Specific Task Execution Environments through §8 Limitations
