> [[index|Wiki]] | [[summary|Summary]]
# Demystifying evals for AI agents \ Anthropic — Digest

## 1. [[wiki/01-introduction|Introduction]]
**In one sentence:** Good evals let teams ship AI agents confidently by making problems and behavioral changes visible before production, using automated multi-turn tests with defined tasks, graders, and harnesses.
## Key points
- Without evals teams get stuck in reactive loops — catching issues only in production, where fixing one failure creates others, and flying blind on regressions.
- Agents are harder to evaluate than single-turn LLMs because they act over many turns, calling tools, modifying state, and adapting — so mistakes propagate and compound.
- An eval is automated and developer-run: give the AI an input, then apply grading logic to its output to measure success, without real users.
- Evals compound over the agent lifecycle: early they force teams to specify what success means, later they uphold a quality bar and provide baselines (latency, token usage, cost per task, error rates) for free.
- Teams without evals face weeks of manual testing to adopt a new model; teams with evals can measure strengths, tune prompts, and upgrade in days.
- Three grader types combine to score transcripts or outcomes: fast/cheap/objective code-based graders, flexible/nuanced model-based graders, and gold-standard but slow/expensive human graders.
- Capability ("quality") evals start at a low pass rate and ask what the agent can do well; regression evals should pass near 100% and ask whether it still handles what it used to.

## 2. [[wiki/02-evaluating-coding-agents|Evaluating coding agents]]
**In one sentence:** Effective agent evals combine well-specified tasks with deterministic outcome checks plus transcript/rubric grading tailored to each agent type, and use pass@k versus pass^k to handle non-deterministic success rates.
## Key points
- Coding agents write, test, and debug code while navigating codebases and running commands like a human developer; effective evals rely on well-specified tasks, stable test environments, and thorough tests for the generated code.
- Deterministic graders are natural for coding because "does the code run and do the tests pass?" is straightforward: SWE-bench Verified grades GitHub issues from popular Python repositories (pass only if failing tests are fixed without breaking existing ones), with LLMs progressing from 40% to >80% in just one year, while Terminal-Bench tests end-to-end technical tasks such as building a Linux kernel from source or training an ML model.
- Once pass-or-fail outcome tests exist, grading the transcript adds value: heuristics-based code quality rules go beyond passing tests, and model-based graders with clear rubrics assess behaviors like tool calls and user interaction.
- Conversational agents (support, sales, coaching) maintain state, use tools, and act mid-conversation, so evals rely on verifiable end-state outcomes plus rubrics for task completion and interaction quality, often requiring a second LLM to simulate the user; τ-Bench and τ2-Bench simulate multi-turn retail-support and airline-booking scenarios with a user-persona model.
- Research agents gather, synthesize, and analyze information where quality is relative to context; evals combine groundedness checks (claims supported by sources), coverage checks (key facts included), source-quality checks (authoritative, not just first retrieved), exact match for objective facts, and LLM rubrics calibrated frequently against expert human judgment.
- Computer-use agents act via screenshots, clicks, keyboard, and scrolling in real or sandboxed GUIs; WebArena verifies browser tasks via URL/page-state plus backend state, OSWorld verifies full-OS control via file system, configs, databases, and UI properties, and Claude for Chrome evals check tool selection because DOM interactions are fast but token-heavy while screenshot interactions are slower but more token-efficient.
- Agent behavior varies run to run, so pass@k (likelihood of at least one success in k attempts, rises with k; 50% pass@1 means half the tasks succeed first try) suits one-success-matters tools, while pass^k (probability all k trials succeed, falls with k; e.g. 75% per-trial over 3 trials gives (0.75)³ ≈ 42%) suits consistency-critical customer-facing agents; at k=1 they are identical, by k=10 pass@k approaches 100% while pass^k falls toward 0%.

## 3. [[wiki/03-zero-to-one-roadmap|Zero-to-One Roadmap: Collect Tasks, Build Harness, Maintain Suites]]
**In one sentence:** Start early with 20–50 real-failure tasks, write unambiguous tasks with reference solutions and balanced problem sets, build an isolated harness with outcome-focused graders, and keep suites healthy by reading transcripts, watching for saturation, and practicing eval-driven development.
## Key points
- Start with 20–50 simple tasks drawn from real failures: early agent changes have large effect sizes so small samples suffice, while mature agents later need larger, harder evals.
- Start from existing manual checks, bug trackers, and support queues, converting user-reported failures into test cases and prioritizing by user impact.
- A good task is one where two domain experts would independently reach the same pass/fail verdict and could pass it themselves; ambiguity in specs or rubrics becomes noise in metrics.
- Each task needs a reference solution that passes all graders, and a 0% pass rate across many trials (0% pass@100) with frontier models most often signals a broken task, not an incapable agent.
- Build balanced, two-sided problem sets (e.g. search vs. don't-search) because one-sided evals create one-sided optimization such as overtriggering.
- Run each trial isolated from a clean environment with a production-like agent, grade what the agent produced rather than the path it took, give partial credit on multi-component tasks, and calibrate LLM judges against humans with an "Unknown" escape hatch and per-dimension rubrics.
- Read transcripts from many trials because failures must seem fair, and treat a 100% eval as regression-only signal: SWE-Bench Verified went from 30% to >80% saturation, where large capability gains look like small score increases.
- Maintain suites as living artifacts via dedicated evals teams owning infrastructure while domain/product teams contribute tasks, practicing eval-driven development by defining capability evals before agents can pass them.

## 4. [[wiki/04-evals-in-holistic-picture|An overview of approaches for understanding AI agent performance]]
**In one sentence:** No single method catches every agent failure, so effective teams layer automated evals, production monitoring, A/B testing, user feedback, transcript review, and human studies — like the Swiss Cheese Model — to cover each other's gaps.
## Key points
- Automated evals run programmatically without real users on every commit, giving fast, reproducible, zero-user-impact iteration, but need up-front build cost plus ongoing maintenance to avoid drift and can create false confidence if they do not match real usage.
- Production monitoring tracks live metrics and errors to reveal real user behavior at scale and catch issues synthetic evals miss, but it is reactive (users are hit first), has noisy signals, needs instrumentation investment, and lacks grading ground truth.
- A/B testing compares variants on real traffic to measure actual outcomes (retention, task completion) while controlling for confounds, but takes days or weeks to reach significance, needs sufficient traffic, only tests deployed changes, and gives little "why" without transcript review.
- User feedback (thumbs-down, bug reports) surfaces unanticipated problems with real examples correlated with product goals, but is sparse, self-selected, skewed to severe issues, rarely explains why, is not automated, and shifts issue-catching cost onto users.
- Manual transcript review builds intuition for failure modes and calibrates what "good" looks like, catching subtle quality issues automated checks miss, but is time-intensive, does not scale, has inconsistent coverage, suffers reviewer fatigue/disagreement, and is usually qualitative rather than quantitative.
- Systematic human studies with trained raters are the gold standard for subjective or ambiguous tasks and calibrate model-based graders, but are expensive, slow, hard to run frequently, need reconciliation of inter-rater disagreement, and need domain experts for complex fields (legal, finance, healthcare).
- The recommended combination is: automated evals pre-launch and in CI/CD as first line of defense, production monitoring post-launch for drift and real-world failures, A/B testing for significant changes once traffic suffices, ongoing user-feedback triage plus weekly transcript sampling, and human studies reserved for calibrating LLM graders or subjective outputs.

## The argument in five moves
1. Without automated evals teams stay stuck in reactive production loops, because multi-turn agents compound mistakes in ways single-turn tests cannot catch.
2. The fix is well-specified tasks plus combined graders — deterministic outcome checks with transcript and rubric grading tailored to coding, conversational, research, and computer-use agents — interpreted with pass@k versus pass^k for non-determinism.
3. Building that system starts small and early: 20–50 real-failure tasks with unambiguous specs, reference solutions, and balanced two-sided sets, run in isolated production-like harnesses that grade outcomes and give partial credit.
4. Suites only keep their signal if teams read transcripts, watch for saturation where 100% means regression-only, and practice eval-driven development with shared ownership between evals infrastructure and domain teams.
5. Even healthy evals are one layer among six, so effective teams combine them with monitoring, A/B testing, user feedback, transcript review, and human studies like the Swiss Cheese Model, treating evals as a core compounding asset rather than an afterthought.
