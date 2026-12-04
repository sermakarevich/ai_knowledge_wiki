> [[index|Wiki]] | [[summary|Summary]]

# SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering? — Digest

## 1. [[wiki/01-swe-skills-bench-overview|SWE-Skills-Bench: Do Agent Skills Actually Help]]

**In one sentence:** SWE-Skills-Bench is the first requirement-driven benchmark that isolates the marginal utility of 49 public SWE skills on ~565 real-project task instances under paired with-skill vs. without-skill deterministic verification, finding skills help far less than adoption suggests (+1.2% average gain, 39/49 with zero improvement).

## Key points

- Agent skills are structured markdown packages encoding procedural knowledge, SOPs, code templates, and domain conventions, injected into the agent's context window at inference time with no model modification or retrieval pipeline required.
- The skill ecosystem grew explosively to over 84,192 skills created in just 136 days, yet no prior benchmark evaluated SWE skills in real-world development scenarios.
- SWE-Skills-Bench pairs 49 public SWE skills with authentic GitHub repositories pinned at fixed commits plus requirement documents with explicit acceptance criteria, yielding approximately 565 task instances (~11 per skill) across six SWE subdomains in containerized environments.
- Evaluation is requirement-driven and deterministic: each task's acceptance criteria are mapped to execution-based unit-test verifiers with full traceability, enabling controlled paired with-skill vs. without-skill comparison with no LLM-as-judge.
- Headline result: 39 of 49 skills yield zero pass-rate improvement and the average gain is only +1.2%, with token overhead ranging from modest savings to a 451% increase while pass rates remain unchanged.
- Only seven specialized skills produce meaningful gains (up to +30%), while three degrade performance (up to −10%) due to version-mismatched guidance conflicting with project context, making skills a narrow intervention dependent on domain fit, abstraction level, and contextual compatibility.
- Prior benchmarks lack this test: TerminalBench (200 tasks) and SWE-Bench Verified (500) have no skill condition, HumanEval (164) and BigCodeBench target self-contained function completion, and SkillsBench (84 tasks, only 16 SWE) measures broad cross-domain efficacy rather than requirement satisfaction in real development workflows.

## 2. [[wiki/02-requirement-driven-test-harness|Requirement-driven Test Harness]]

**In one sentence:** The chunk proposes a requirement-driven harness that translates each SWE requirement into deterministic executable tests under with-skill and without-skill conditions, reports limited average skill gains with domain-specific exceptions, and positions itself as the first SWE-exclusive skill benchmark with fixed-commit repositories and execution-based verification.

## Key points

- The harness translates each SWE requirement into executable test cases and deterministically verifies fulfillment under both with-skill and without-skill conditions.
- Skill injection yields limited marginal gains: 39 of 49 skills produce ∆P = 0, with an average pass-rate improvement of only +1.2%.
- Token overhead is decoupled from correctness: even among zero-delta skills, the token overhead ratio ρ ranges from −78% to +451%, reshaping reasoning paths without improving outcomes.
- A subset of 7 skills encoding specialized procedural knowledge — financial risk formulas, cloud-native traffic management, and GitLab CI patterns — delivers meaningful gains up to +30%.
- Three skills produce negative deltas up to −10% when version-specific conventions conflict with the target project's framework, showing structural context-interference risk.
- SWE-related benchmarks cited (SWE-Bench Verified with 500 instances from 12 Python repositories, TerminalBench with 200 containerized CLI tasks, HumanEval with 164 hand-crafted challenges) do not isolate the marginal benefit of injecting procedural skill documents.
- SkillsBench compares agent performance across skill conditions but is not SWE-specific and is not built around requirement satisfaction in repository-grounded workflows; this work claims to be the first benchmark evaluating agent skills in software engineering via fixed-commit repositories, explicit requirements, and deterministic execution-based verification.

## 3. [[wiki/03-data-science-ml-api-tasks|Data Science & ML API Development]]

**In one sentence:** This chunk contains no prose argument, only the garbled text of Figure 2 showing the distribution of curated skills and generated tasks across SWE domains including Data Science & ML and API Development.

## Key points

- The chunk contains no complete claims, numbers, or mechanisms about Data Science & ML API development tasks.
- The only intelligible text is the section header "Data Science & ML API Development" and domain labels for other SWE slices.
- The only verbatim caption present is "Figure 2: The distribution of the curated skills and generated tasks."
- The figure is described as having panel "(a) Curated skills across SWE domains" and panel "(b) Generated tasks across skills".
- The remaining body is a garbled word-cloud-like list of skill names (e.g., `django-patterns`, `dbt-transformation-patterns`, `spark-optimization`, `risk-metrics-calculation`) with no counts attached.
- No task definitions, evaluation results, or comparisons can be extracted from this chunk alone.
- Any substantive account of the Data Science & ML API task slice must come from other chunks, not this one.

## 4. [[wiki/04-multi-stage-evaluation-pipeline|Multi-Stage Evaluation Pipeline (Stages 1–3)]]

**In one sentence:** SWE-Skills-Bench narrows 84,192 public skills to 49 testable SWE skills, pairs each with a fixed-commit GitHub project and templated requirement document to form (R, E, P, S) task instances, and converts every acceptance criterion into deterministic pytest verifiers for paired with/without-skill evaluation.

## Key points

- The pipeline starts from 84,192 public skills (from mcpmarket.com and awesome-agent-skills, created in 136 days) and yields 49 SWE skills via category selection, semantic filtering, and feasibility screening.
- Six of nine mcpmarket categories are retained as SWE-aligned and unit-testable: Developer Tools, Security & Testing, API Development, Data Science & ML, Deployment & DevOps, and Analytics & Monitoring.
- Semantic filtering keeps only concrete SWE actions such as "fix, build, and develop" and excludes generative or subjective skills; feasibility screening excludes repositories that are prohibitively large or costly to set up.
- The 49 skills split as Deployment & DevOps (13), Analytics & Monitoring (12), API Development (10), Data Science & ML (9), Security & Testing (4), and Developer Tools (1).
- Each skill produces approximately 10 task instances (Figure 3 caption states 565 instances; diagram states 550 (R, E, P, S) tuples), each pinning an authentic open-source GitHub project at a fixed commit with a Docker container.
- Every requirement document P follows a standardized template — Background, Requirement, File Operations, Acceptance Criteria — and never references the skill S; skill activation is purely physical injection (S copied into `~/.claude` only in the with-skill condition, after removing `.claude/skills`).
- Requirement-driven verification converts every acceptance criterion into deterministic pytest tests via a fixed "professional test engineer" prompt that enumerates testable behaviors, instantiates representative and edge-case scenarios, and verifies concrete outputs/structures rather than keyword heuristics.

## 5. [[wiki/05-skill-effectiveness-results|Skill Effectiveness Results: Per-Skill Pass Rates, Deltas, and Costs]]

**In one sentence:** Across 49 skills (565 tasks), skill injection raises the average pass rate by only +1.2% (from 89.8% to 91.0%) while increasing average token consumption by 10.5%, with highly heterogeneous per-skill behavior dominated by zero-delta cases.

## Key points

- Aggregate result over 49 skills / 565 tasks: Pass+ 91.0% vs Pass− 89.8%, for ∆P +1.2%, with average token cost C+ 335K vs C− 303K, overhead ρ +10.5%.
- 39 of 49 skills (roughly 80%) produce ∆P = 0, meaning skill injection neither helps nor hurts task-level success rate.
- Among zero-delta skills, 24 achieve Pass+ = Pass− = 100%, indicating the base model already solves every task instance without skill guidance.
- The remaining 15 zero-delta skills share identical but imperfect pass rates (e.g., xlsx at 36.4%, turborepo at 50.0%), suggesting bottlenecks in multi-step reasoning, unfamiliar API surfaces, or brittle harnesses rather than missing domain knowledge.
- Only a few skills show positive ∆P: risk-metrics-calculation +30.0% (100.0% vs 70.0%), gitlab-ci-patterns +14.3% (78.6% vs 64.3%), prompt-engineering-patterns +10.0%, similarity-search-patterns +10.0%, distributed-tracing +7.7%, tdd-workflow +7.1%, and istio-traffic-management +7.1%.
- Three skills show negative ∆P (interference): springboot-tdd −10.0% (70.0% vs 80.0%), linkerd-patterns −9.1% (90.9% vs 100.0%), and django-patterns −9.1% (81.8% vs 90.9%).
- Token overhead is large even when ∆P = 0 (e.g., service-mesh-observability ρ +450.8%, python-background-jobs ρ +236.8%, fix ρ +153.0%), and cost efficiency CE(s) = ∆P(s)/ρ(s) quantifies gain per unit relative cost, with negative CE indicating degraded performance or disproportionate overhead.

## 6. [[wiki/06-skill-injection-findings|Skill injection is not a universal performance booster]]

**In one sentence:** Skill injection is not a universal performance booster but a targeted intervention whose correctness gains are concentrated in 7 of 49 skills, whose token overhead is decoupled from correctness, and which can actively degrade performance through context interference.

## Key points

- Skill injection benefits are concentrated in a small subset: only 7 skills achieve ΔP > 0 (gains of +7.1% to +30.0%), while most skills show no correctness change.
- Token overhead is decoupled from correctness: among 24 skills with perfect pass rates in both conditions, the overhead ratio ρ ranges from −77.6% (python-resilience) to +450.8% (service-mesh-observability).
- Of those 24 perfect-score skills, 8 use fewer tokens with injection (ρ < −5%) — up to 77.6% savings for python-resilience and 56.4% for v3-performance-optimization — while the other 16 use more tokens (ρ > +5%).
- ρ and ΔP show no consistent correlation across all 49 skills: risk-metrics-calculation improves correctness (ΔP = +30.0%) while cutting tokens (ρ = −34.8%), while many ΔP = 0 skills sharply increase tokens.
- The ideal case is risk-metrics-calculation (ΔP = +30.0%, ρ = −34.8%), which improves correctness and reduces cost, versus tdd-workflow (+7.1% at +78.6% overhead, CE = 0.09), where checklist-style coverage improves correctness only at high token cost.
- Three skills exhibit negative ΔP — springboot-tdd (−10.0%), linkerd-patterns (−9.1%), and django-patterns (−9.1%) — showing that surplus holistic skill context can interfere with narrow tasks.
- In the linkerd-patterns case, Template 5 near-matches the task but anchors the agent on wrong values (v1beta1, proxyProtocol HTTP/1), triggering surface anchoring, hallucination of a nonexistent rules/metricsServers field, and concept bleed of an unrequested NetworkPolicy.

## 7. [[wiki/07-context-effects|Context Effects on Skill Usefulness]]

**In one sentence:** Skill utility is context-dependent — modulated by the base model, the agent scaffold, the skill's form and abstraction level, and retrieval/composition in realistic multi-skill settings — so the single-configuration result (Claude Code with Claude Haiku 4.5) must be extended across models and scaffolds.

## Key points

- All experiments in this work use a single agent configuration — Claude Code with Claude Haiku 4.5 — so reported skill utility is conditional on that model–scaffold pairing.
- Skill utility is likely modulated by the base model's existing knowledge and reasoning: a stronger model may already internalize the procedural knowledge in a skill (making it redundant), while a weaker model may lack capacity to leverage the injected context.
- The agent scaffold mediates how a skill is consumed via context-budget allocation, retrieval strategies for long skill documents, and structure imposed on the reasoning trace.
- Skill form, not just content, determines utility: concrete opinionated templates with hard-coded parameter values risk anchoring the agent on non-transferable specifics, while abstract guidance patterns may offer more robust benefits.
- The current evaluation assumes a one-skill-per-task setting with the relevant skill pre-placed in the project, unlike realistic deployments requiring selection from a large library or composition of multiple skills at inference time.
- Planned extensions are multi-model evaluation across scale, training-data composition and architecture; benchmarking across scaffolds (e.g., SWE-agent, OpenHands, Aider); studying granularity, abstraction level and organization (modular vs. monolithic); and evaluating retrieval accuracy, multi-skill interactions, and robustness under ambiguity.

## 8. [[wiki/08-files-to-modify-analysis|Files to Modify]]

**In one sentence:** The chunk gives an example generated requirement (Figure 8, p. 14) listing four PyTorch native files to modify to add `uint16`/`uint32`/`uint64` support for arithmetic, division/remainder, bitwise/shift, GCD, and comparison operators.

## Key points

- The four files to modify are `aten/src/ATen/native/BinaryOps.cpp`, `aten/src/ATen/native/cpu/BinaryOpsKernel.cpp`, `aten/src/ATen/native/TensorCompare.cpp`, and `aten/src/ATen/native/GcdLcm.cpp`.
- The implementation MUST explicitly add `uint16`, `uint32`, and `uint64` support for `add`, `sub`, `mul`, `floor_divide`, `remainder`, `bitwise_and`, `bitwise_or`, `bitwise_xor`, `lshift`/`left_shift`, `rshift`/`right_shift`, `gcd` (when present), and `eq`, `ne`, `lt`, `le`, `gt`, `ge`.
- For each operator, both the registration/type-dispatch tables and the CPU kernel implementations under `aten/src/ATen/native/` must accept unsigned integer tensors without dispatch errors, adding explicit kernel paths or thin dtype-preserving adapters where missing.
- Operators that are inherently floating-point-only (e.g., `sqrt`, `sin`, `exp`) must NOT be changed, and unsigned support is limited to operators with well-defined integer semantics.
- Same-dtype unsigned inputs must preserve that dtype (e.g., `add(uint32, uint32) -> uint32`), while mixed-type inputs follow existing PyTorch promotion rules with no new promotion behavior.
- `floor_divide` and `remainder` must keep current PyTorch integer semantics with no conversion to floating point, matching the mathematical quotient/remainder for non-negative integers.
- Acceptance requires no dispatch errors for `uint16`/`uint32`/`uint64`, numerically correct results, dtype preservation, consistent non-crashing edge cases (zero, max-value, boundary shifts), and unchanged floating-point-only operators plus minimal unit tests.

## The argument in five moves

1. Despite explosive adoption of agent skills (84,192 in 136 days) with no model changes required, no benchmark measured their marginal value in real development, motivating a requirement-driven test of whether skills help satisfy explicit acceptance criteria.
2. SWE-Skills-Bench narrows 84,192 public skills to 49 testable SWE skills across six subdomains, pairs each with fixed-commit GitHub projects and templated requirement documents forming (R, E, P, S) instances, and converts every acceptance criterion into deterministic pytest verifiers for paired with-skill vs. without-skill evaluation.
3. Aggregate evaluation on 565 tasks with Claude Code + Claude Haiku 4.5 shows only +1.2% average pass-rate gain (89.8% to 91.0%) at +10.5% average token cost, with 39 of 49 skills at ∆P = 0 — 24 already perfect without skills and 15 blocked by reasoning or harness limits rather than missing knowledge.
4. Disaggregated results reveal skills as a narrow, decoupled intervention: only 7 specialized skills gain meaningfully (up to +30% for risk-metrics-calculation, which also saves tokens), token overhead varies from −77.6% to +450.8% independent of correctness, and 3 skills actively harm (−9% to −10%) via anchoring, hallucination, and concept bleed from opinionated templates.
5. Because utility is conditional on model knowledge, scaffold context handling, abstract-vs-concrete skill form, and pre-placed single-skill retrieval, the work concludes for targeted skill design over blanket adoption and calls for multi-model, multi-scaffold, and retrieval/composition extensions.
