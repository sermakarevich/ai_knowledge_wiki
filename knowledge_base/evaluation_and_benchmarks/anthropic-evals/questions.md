---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Demystifying evals for AI agents \ Anthropic

### Q1. Why are AI agents harder to evaluate than single-turn LLMs, and what goes wrong for teams without evals?
> [!tip]- Answer
> Agents act over many turns, calling tools, modifying state, and adapting to intermediate results, so mistakes propagate and compound in ways a single prompt-response test cannot catch. Without evals teams fall into reactive loops: catching issues only in production, fixing one failure only to create another, and flying blind on whether changes are regressions or noise. Good evals make problems and behavioral changes visible before users are affected. See [[wiki/01-introduction|Introduction]].

### Q2. What are the three grader types, and how do capability evals differ from regression evals?
> [!tip]- Answer
> Teams combine fast, cheap, objective code-based graders with flexible, nuance-capturing model-based graders and slow, expensive, gold-standard human graders, scoring transcripts or outcomes with weighted, binary, or hybrid rules. Capability ("quality") evals start at a low pass rate and ask what the agent can do well, giving teams a hill to climb. Regression evals should pass near 100% and ask whether the agent still handles what it used to, so any decline signals something broken. See [[wiki/01-introduction|Introduction]].

### Q3. How should coding-agent evals be built, and what do SWE-bench Verified and Terminal-Bench illustrate?
> [!tip]- Answer
> Coding agents write, test, and debug code like a human developer, so evals need well-specified tasks, stable environments, and thorough tests for the generated code. SWE-bench Verified grades GitHub issues from popular Python repos by requiring failing tests to be fixed without breaking existing ones, with LLM scores rising from 40% to over 80% in a year, while Terminal-Bench tests end-to-end tasks like building a Linux kernel or training an ML model. Once deterministic outcome tests exist, teams add transcript grading: heuristic code-quality rules plus model-based rubrics for tool calls and user interaction. See [[wiki/02-evaluating-coding-agents|Evaluating coding agents]].

### Q4. How do evals differ for conversational, research, and computer-use agents?
> [!tip]- Answer
> Conversational agents need verifiable end-state outcomes (ticket resolved, refund processed) plus rubrics for task completion and interaction quality, often with a second LLM simulating the user, as in τ-Bench and τ2-Bench retail and airline scenarios. Research agents combine groundedness, coverage, and source-quality checks with exact match for objective facts and LLM rubrics frequently calibrated against expert judgment. Computer-use agents are checked via environment state — WebArena via URL, page, and backend state, OSWorld via files, configs, and databases — with tool-selection grading balancing fast but token-heavy DOM actions against slower but token-efficient screenshots. See [[wiki/02-evaluating-coding-agents|Evaluating coding agents]].

### Q5. When should you use pass@k versus pass^k, and how do they behave as k grows?
> [!tip]- Answer
> Agent runs are non-deterministic, so each task has its own success rate and a pass on one run may fail on the next. Use pass@k, the chance of at least one success in k attempts, when one success matters (e.g. a coding tool where any working solution counts); use pass^k, the chance all k trials succeed, when consistency is essential (e.g. customer-facing agents). At k=1 they are identical, but by k=10 pass@k approaches 100% while pass^k falls toward 0% — for example 75% per-trial over 3 trials gives (0.75)³ ≈ 42% pass^3. See [[wiki/02-evaluating-coding-agents|Evaluating coding agents]].

### Q6. What is the zero-to-one roadmap for collecting tasks, building the harness, and maintaining the suite?
> [!tip]- Answer
> Start early with 20–50 simple tasks drawn from real failures (manual checks, bug trackers, support queues), since early changes have large effect sizes; write unambiguous tasks two experts would grade identically, each with a reference solution, and build balanced two-sided sets (e.g. search vs. don't-search) to avoid one-sided optimization. Run each trial isolated from a clean production-like environment, grade what the agent produced rather than the path, give partial credit on multi-component tasks, and calibrate LLM judges with an "Unknown" escape hatch and per-dimension rubrics. Keep suites healthy by reading transcripts until failures seem fair, treating 100% as regression-only signal (SWE-Bench Verified saturated from 30% to >80%), and practicing eval-driven development with shared ownership between evals infrastructure and domain teams. See [[wiki/03-zero-to-one-roadmap|Zero-to-One Roadmap: Collect Tasks, Build Harness, Maintain Suites]].

### Q7. Your team relies only on automated evals and ships a support-agent change that passes them, yet complaints spike after launch. What layered approach do you recommend and why?
> [!tip]- Answer
> Recommend keeping automated evals as the pre-launch and CI/CD first line of defense but layering the other five methods like the Swiss Cheese Model, since no single layer catches every failure. Add production monitoring for drift and real-world failures, A/B testing once traffic suffices, continuous user-feedback triage plus weekly transcript sampling, and systematic human studies to calibrate LLM graders on the subjective support quality. This combination covers the eval-to-reality gap: evals give fast reproducible iteration, monitoring gives ground truth, and periodic human review gives calibration. See [[wiki/04-evals-in-holistic-picture|An overview of approaches for understanding AI agent performance]].
