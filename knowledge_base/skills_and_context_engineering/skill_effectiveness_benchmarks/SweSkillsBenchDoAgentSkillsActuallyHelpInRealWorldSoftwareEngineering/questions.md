---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?

### Q1. What is SWE-Skills-Bench and what headline result does it report about agent skills?

> [!tip]- Answer
> SWE-Skills-Bench is the first requirement-driven benchmark that isolates the marginal utility of 49 public SWE skills on about 565 real-project task instances using paired with-skill versus without-skill deterministic verification. It pairs each skill with a fixed-commit GitHub repository and a requirement document with explicit acceptance criteria mapped to execution-based tests. The headline result is that 39 of 49 skills yield zero pass-rate improvement and the average gain is only +1.2%, making skills a narrow intervention dependent on domain fit and contextual compatibility. See [[wiki/01-swe-skills-bench-overview|SWE-Skills-Bench: Do Agent Skills Actually Help]].

### Q2. How does the requirement-driven test harness verify whether a skill helps satisfy task requirements?

> [!tip]- Answer
> The harness translates each natural-language SWE requirement into executable test cases and deterministically verifies fulfillment under both with-skill and without-skill conditions. Success means every acceptance criterion in the specification is met, with unit tests serving as the executable encoding of those criteria and no LLM-as-judge. This paired design isolates the marginal benefit of injecting the procedural skill document from base model capability. See [[wiki/02-requirement-driven-test-harness|Requirement-driven Test Harness]].

### Q3. What does the Data Science & ML API Development wiki page actually contain, and what is its evidential limit?

> [!tip]- Answer
> The page contains no prose argument, only the garbled text of Figure 2 on the distribution of curated skills and generated tasks across SWE domains. Its only verbatim caption is "Figure 2: The distribution of the curated skills and generated tasks," with panels for curated skills across domains and generated tasks across skills. No task definitions, counts, evaluation results, or comparisons can be extracted from this chunk alone, so any substantive account must come from other chunks. See [[wiki/03-data-science-ml-api-tasks|Data Science & ML API Development]].

### Q4. How does Stage 1 narrow 84,192 public skills to 49 testable SWE skills?

> [!tip]- Answer
> Stage 1 applies category selection, semantic filtering, and feasibility screening to skills from mcpmarket.com and awesome-agent-skills created in 136 days. It retains six of nine categories as SWE-aligned and unit-testable — Developer Tools, Security & Testing, API Development, Data Science & ML, Deployment & DevOps, and Analytics & Monitoring — keeps only concrete actions such as fix, build, and develop, and excludes repositories that are prohibitively large or costly. The resulting 49 skills split as Deployment & DevOps (13), Analytics & Monitoring (12), API Development (10), Data Science & ML (9), Security & Testing (4), and Developer Tools (1). See [[wiki/04-multi-stage-evaluation-pipeline|Multi-Stage Evaluation Pipeline (Stages 1–3)]].

### Q5. How are task instances formed as (R, E, P, S) tuples and verified deterministically?

> [!tip]- Answer
> Each skill produces about 10 instances, each pinning an authentic open-source GitHub project R at a fixed commit with a Docker environment E plus a templated requirement document P with Background, Requirement, File Operations, and Acceptance Criteria. The document P never references the skill S, and activation is purely physical injection with S copied into `~/.claude` only in the with-skill condition. Every acceptance criterion is then converted into deterministic pytest verifiers via a fixed "professional test engineer" prompt that enumerates behaviors and verifies concrete outputs rather than keyword heuristics. See [[wiki/04-multi-stage-evaluation-pipeline|Multi-Stage Evaluation Pipeline (Stages 1–3)]].

### Q6. What are the aggregate results and metrics over 49 skills and 565 tasks?

> [!tip]- Answer
> Skill injection raises the average pass rate from 89.8% to 91.0% for a delta of +1.2%, while average token cost rises from 303K to 335K for an overhead of +10.5%. Metrics are Pass+(s) and Pass−(s) rates, utility delta ∆P(s) = Pass+ − Pass−, overhead ρ(s) = (C+ − C−)/C−, and cost efficiency CE(s) = ∆P(s)/ρ(s). Of 49 skills, 39 have ∆P = 0, including 24 already perfect at 100% in both conditions and 15 blocked at identical imperfect rates such as xlsx at 36.4% and turborepo at 50.0%. See [[wiki/05-skill-effectiveness-results|Skill Effectiveness Results: Per-Skill Pass Rates, Deltas, and Costs]].

### Q7. Which skills gain meaningfully, and how is token overhead decoupled from correctness?

> [!tip]- Answer
> Only seven skills achieve ∆P > 0, ranging from +7.1% to +30.0%, led by risk-metrics-calculation at +30.0% (100.0% vs 70.0%) alongside gitlab-ci-patterns, prompt-engineering-patterns, similarity-search-patterns, distributed-tracing, tdd-workflow, and istio-traffic-management. Token overhead is decoupled from correctness: among 24 perfect-score skills, ρ ranges from −77.6% for python-resilience to +450.8% for service-mesh-observability, with 8 saving tokens and 16 using more. The ideal case is risk-metrics-calculation improving correctness while cutting tokens (ρ = −34.8%), versus tdd-workflow gaining +7.1% only at +78.6% overhead (CE = 0.09). See [[wiki/06-skill-injection-findings|Skill injection is not a universal performance booster]].

### Q8. Why is all reported skill utility conditional, and what extensions are planned?

> [!tip]- Answer
> All experiments use a single configuration — Claude Code with Claude Haiku 4.5 — so utility is conditional on that model–scaffold pairing. A stronger model may already internalize the skill's knowledge while a weaker model may lack capacity to use it, and scaffolds differ in context budgets, retrieval strategies, and reasoning structure. Planned extensions cover multi-model evaluation, benchmarking across scaffolds such as SWE-agent, OpenHands, and Aider, studying granularity and abstraction, and evaluating retrieval accuracy and multi-skill composition under ambiguity. See [[wiki/07-context-effects|Context Effects on Skill Usefulness]].

### Q9. What does the Figure 8 example requirement ask an agent to change for unsigned integer support in PyTorch?

> [!tip]- Answer
> The example lists four files to modify: `aten/src/ATen/native/BinaryOps.cpp`, `aten/src/ATen/native/cpu/BinaryOpsKernel.cpp`, `aten/src/ATen/native/TensorCompare.cpp`, and `aten/src/ATen/native/GcdLcm.cpp`. It requires adding `uint16`, `uint32`, and `uint64` support for arithmetic, floor_divide/remainder, bitwise/shift, gcd, and comparison operators while leaving floating-point-only operators unchanged. Acceptance requires no dispatch errors, numerically correct and dtype-preserving results, consistent edge-case behavior, and minimal unit tests. See [[wiki/08-files-to-modify-analysis|Files to Modify]].

### Q10. Should an engineering team adopt SWE skills broadly across all development workflows?

> [!tip]- Answer
> No, the team should adopt skills selectively rather than broadly, prioritizing specialized procedural knowledge with demonstrated paired gains and abstract guidance patterns over concrete opinionated templates. Each candidate skill should be validated under with-skill versus without-skill deterministic tests with token overhead tracked, since surplus holistic context can anchor, hallucinate, or bleed concepts into narrow tasks. This targeted approach best balances the concentrated +7% to +30% gains against decoupled costs and the observed −9% to −10% interference risk. See [[wiki/06-skill-injection-findings|Skill injection is not a universal performance booster]].
