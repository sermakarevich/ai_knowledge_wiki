> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SWE-Skills-Bench: Do Agent Skills Actually Help
**In one sentence:** SWE-Skills-Bench is the first requirement-driven benchmark that isolates the marginal utility of 49 public SWE skills on ~565 real-project task instances under paired with-skill vs. without-skill deterministic verification, finding skills help far less than adoption suggests (+1.2% average gain, 39/49 with zero improvement).
## Key points
- Agent skills are structured markdown packages encoding procedural knowledge, SOPs, code templates, and domain conventions, injected into the agent's context window at inference time with no model modification or retrieval pipeline required.
- The skill ecosystem grew explosively to over 84,192 skills created in just 136 days, yet no prior benchmark evaluated SWE skills in real-world development scenarios.
- SWE-Skills-Bench pairs 49 public SWE skills with authentic GitHub repositories pinned at fixed commits plus requirement documents with explicit acceptance criteria, yielding approximately 565 task instances (~11 per skill) across six SWE subdomains in containerized environments.
- Evaluation is requirement-driven and deterministic: each task's acceptance criteria are mapped to execution-based unit-test verifiers with full traceability, enabling controlled paired with-skill vs. without-skill comparison with no LLM-as-judge.
- Headline result: 39 of 49 skills yield zero pass-rate improvement and the average gain is only +1.2%, with token overhead ranging from modest savings to a 451% increase while pass rates remain unchanged.
- Only seven specialized skills produce meaningful gains (up to +30%), while three degrade performance (up to −10%) due to version-mismatched guidance conflicting with project context, making skills a narrow intervention dependent on domain fit, abstraction level, and contextual compatibility.
- Prior benchmarks lack this test: TerminalBench (200 tasks) and SWE-Bench Verified (500) have no skill condition, HumanEval (164) and BigCodeBench target self-contained function completion, and SkillsBench (84 tasks, only 16 SWE) measures broad cross-domain efficacy rather than requirement satisfaction in real development workflows.
---
## Abstract
**Covers:** Abstract (arXiv:2603.15401v1 [cs.SE] 16 Mar 2026)

> "Agent skills, structured procedural knowledge packages injected at inference time, are increasingly used to augment LLM agents on software engineering tasks. However, their real utility in end-to-end development settings remains unclear."

- Presents SWE-Skills-Bench as "the first requirement-driven benchmark that isolates the marginal utility of agent skills in real-world software engineering (SWE)."
- Scale stated: 49 public SWE skills paired with authentic GitHub repositories pinned at fixed commits and requirement documents with explicit acceptance criteria, yielding "approximately 565 task instances across six SWE subdomains."
- Method stated: "a deterministic verification framework that maps each task's acceptance criteria to execution-based tests, enabling controlled paired evaluation with and without the skill."
- Results stated: "39 of 49 skills yield zero pass-rate improvement, and the average gain is only +1.2%"; "Token overhead varies from modest savings to a 451% increase while pass rates remain unchanged"; "Only seven specialized skills produce meaningful gains (up to +30%), while three degrade performance (up to −10%) due to version-mismatched guidance conflicting with project context."
- Interpretation stated: "agent skills are a narrow intervention whose utility depends strongly on domain fit, abstraction level, and contextual compatibility."
- Availability: "https://github.com/GeniusHTX/SWE-Skills-Bench"; authors Tingxu Han (Nanjing University / MBZUAI), Yi Zhang, Wei Song, Chunrong Fang, Zhenyu Chen, Youcheng Sun, Lijie Hu; pre-print with preliminary results, work in progress.

## Introduction: skills at inference time and the evaluation gap
**Covers:** Section 1 Introduction + Figure 1

- LLM agents deployed across code generation, bug fixing, CI/CD pipeline configuration, and infrastructure management.
- Figure 1 illustration: given a natural-language requirement (e.g., "Update the calculate function so it supports add, sub, mul, and div through an op parameter while keeping addition as the default behavior"), the agent selects the most relevant skill from its library (writing code, running tests, debugging, creating pull requests, deploying), injects it into the context window, then executes SWE actions to produce artifacts such as a `calculate(a, b, op="add")` diff.
- Mechanism contrast: "Unlike fine-tuning or retrieval-augmented generation, no model modification or external retrieval pipeline is required."
- Gap claim: "Despite this rapid adoption, no existing benchmark evaluates SWE skills in real-world software development scenarios."
- Why prior benchmarks do not suffice: TerminalBench evaluates CLI tasks in multi-file repositories but has no skill-augmentation condition; HumanEval and BigCodeBench target self-contained function completion without multi-file context or skill augmentation; SkillsBench is the first cross-domain benchmark with paired skill conditions and deterministic verification, but SWE is only 16 of its 84 tasks and its goal is broad cross-domain efficacy, not requirement satisfaction in real-world workflows.
- Requirement-driven premise:

> "Does the skill help the agent satisfy the task's requirements?"

> "a task succeeds when every acceptance criterion stated in its specification is met, and unit tests serve as the executable encoding of those criteria."

- Design: curate 49 SWE skills from public repositories, pair each with an authentic GitHub project pinned at a fixed commit, evaluate under controlled with-skill vs. without-skill conditions, all verified by deterministic execution-based checks with no LLM-as-judge.
- Stated contribution in this chunk: "Benchmark. We build SWE-Skills-Bench, a benchmark of 49 real-world SWE skills with ∼11 task instances per skill (∼565 total). Tasks are sourced from public skill repositories and evaluated on fixed-commit GitHub projects in containerized environments."

## Benchmark comparison (Table 1)
**Covers:** Table 1: Comparison with existing benchmarks

| Benchmark | Size | Skill Cond. | Real Projects | Det. Verifier | SWE-Focused |
|---|---|---|---|---|---|
| SWE-Bench Verified [1] | 500 | None | Yes | Yes | Yes |
| TerminalBench [10] | 200 | None | Yes | Yes | Yes |
| HumanEval [11] | 164 | None | No | Partial | No |
| SkillsBench [9] | 84 | Yes | Yes | Yes | Partial |
| SWE-Skills-Bench | 565 | Yes | Yes | Yes | Yes |

- "Skill Cond." = whether the benchmark includes agent skills; "Det. Verifier" = whether deterministic (non-LLM) verification is included; "SWE-Focused" = whether specifically designed for software engineering tasks.
- Only SWE-Skills-Bench is Yes on all three of Skill Cond., Det. Verifier (full), and SWE-Focused at size 565.

**Covers:** Abstract through Section 1 Introduction and Table 1 (benchmark motivation and whether agent skills help in real-world SWE tasks).
