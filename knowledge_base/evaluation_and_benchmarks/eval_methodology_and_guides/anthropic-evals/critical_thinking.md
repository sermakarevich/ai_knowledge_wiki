> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Demystifying evals for AI agents \ Anthropic

## Claims vs. evidence
- Claim: evals let teams ship agents confidently and upgrade models in days not weeks. Evidence given is anecdotal (Claude Code, Descript, Bolt AI) with no controlled numbers — plausible direction, weak magnitude.
- Claim: multi-turn agents compound mistakes, so single-turn tests cannot catch failures. Strong case: tool calls modify state and errors propagate; the τ2-bench loophole example supports it.
- Claim: three grader types (code, model, human) combined cover transcripts and outcomes. Well supported by the per-agent-type examples: unit tests plus LLM rubrics for coding, state checks plus empathy rubrics for support, groundedness plus coverage for research.
- Claim: capability evals should start at low pass rates, regression evals near 100%. Sensible rule, but no threshold guidance beyond that; the SWE-bench 40% to >80% in one year example shows how fast the line moves.
- Claim: pass@k vs pass^k resolves non-determinism reporting. Correct mathematically (the 75% over 3 trials ≈ 42% example checks out), but the digest gives no advice on choosing k or trial counts for cost control.
- Claim: the six-layer Swiss Cheese combination (evals, monitoring, A/B, feedback, transcript review, human studies) catches what any single layer misses. Reasonable framing, but mostly a taxonomy with pros/cons, not evidence that the combination works at stated cadences.
- Claim: reference solutions and the 0% pass@100 rule diagnose broken tasks. Useful heuristic, though it assumes frontier models as the baseline and may misfire on genuinely hard tasks.
- Claim: small early suites suffice because effect sizes are large. Plausible for young agents, but no data shows where the 20–50 number breaks down as agents mature.
- Overall: direction of each claim is credible and internally consistent; strength of evidence is illustrative examples, not measurements.

## Genuinely new vs. repackaged
- Genuinely useful: the vocabulary split — task vs trial vs transcript vs outcome vs harness vs scaffold vs suite — clears up confused team discussions.
- Genuinely useful: outcome-not-path grading, partial credit, isolated clean-environment trials, and the git-history contamination warning are concrete and easy to get wrong.
- Genuinely useful: the two-sided problem set idea (search vs don't-search) names a real overtriggering failure mode from Claude.ai work.
- Repackaged: capability vs regression evals is standard test-pyramid thinking renamed; "eval-driven development" is test-driven development applied to agents.
- Repackaged: the six-method comparison table restates familiar QA trade-offs (fast but synthetic vs real but slow); the Swiss Cheese label adds little.
- Repackaged: framework appendix (Harbor, Braintrust, LangSmith, Langfuse, Arize) is a vendor roundup with the honest caveat that tasks matter more than tooling.
- Genuinely useful: the Terminal-Bench filepath story and the CORE-Bench 42%-to-95% grading-fix story show how specs and graders, not models, often cause failures.
- Genuinely useful: DOM-versus-screenshot token/latency trade-off for computer-use agents is a practical detail most eval guides skip.
- Repackaged: "failures must seem fair" and "read the transcripts" restate basic test-debug discipline, though the emphasis on transcript tooling is welcome.

## Weaknesses and blind spots
- No costs or sample-size math: 20–50 starter tasks is asserted, but there is no power analysis, no trial-count rule, and no token/time budget for LLM judges or user simulators.
- LLM-judge reliability is underplayed: calibration, "Unknown" escape hatch, and per-dimension judges are recommended, yet drift, self-preference, and simulator-reality gaps get little weight.
- Adversarial and safety grading is thin: grader-hack resistance is mentioned once, with no red-teaming, prompt-injection, or data-exfiltration eval pattern despite tool-using agents raising exactly those risks.
- Multi-agent, long-horizon, and cost/latency trade-offs are deferred: the conclusion admits the field is nascent, but the body offers no pattern for agent-to-agent or budget-constrained grading.
- Saturation advice is circular: "read transcripts until failures seem fair" and "don't take scores at face value" are true but give no refresh cadence or retirement rule beyond the SWE-bench anecdote.
- Selection bias in stories: all three case studies (Claude Code, Descript, Bolt) succeed; there is no failed-eval story showing when evals misled a team.
- Correlated-trial risk is noted (shared state, CPU limits) but without a fix: no guidance on detecting or discounting non-independent trials.
- User-simulator fidelity gets a pass: conversational evals depend on a second LLM playing the user, yet persona design and its own validation are barely discussed.
- Ownership model assumes scale: a dedicated evals team plus contributing domain teams fits Anthropic-sized orgs, not small teams where one person owns everything.

## Applicability
- Directly applicable to any team shipping tool-calling agents: start from bug trackers and support queues, write reference solutions, isolate trials, grade outcomes first.
- The per-type grader recipes transfer: deterministic checks plus rubric for code, end-state plus interaction rubric with a user simulator for conversational, groundedness plus coverage plus source quality for research, backend-state verification for computer use.
- The maintenance rules transfer: graduate saturated capability tasks to regression, keep evals-team plus domain-team ownership, sample transcripts weekly.
- Limits: teams without production traffic cannot run the A/B layer; teams in regulated domains cannot rely on crowdsourced raters for the human layer and need experts.
- **Relevance to my work**
  - AI/ML engineering: adopt the task/trial/grader/transcript schema and reference-solution rule to make model upgrades measurable instead of vibes-based.
  - Agentic systems: use outcome-first grading with partial credit and pass^k for consistency-critical flows, pass@k for one-success-matters tools.
  - Elisity data platform: convert real pipeline and policy failures into balanced two-sided eval tasks, and track latency, token usage, cost per task, and error rates on the same static bank.
  - Elisity data platform: mirror the ownership split — small central harness plus task PRs from engineers closest to users — so evals stay current as sources and policies change.
- Not applicable as-is: WebArena/OSWorld-style GUI verification and τ-bench persona simulation only pay off once conversational or computer-use surface exists.

## What this changes
- Start evals before the agent works: define capability evals for planned behaviors now, so future model drops reveal which bets paid off.
- Shift grading effort from path-checking to outcome-checking: stop asserting exact tool sequences; assert end state plus a rubric over quality.
- Treat the suite as living infrastructure with owners, not a one-off notebook: weekly transcript reads, saturation watches, and two-sided additions as new failures arrive.
- Add the missing layers deliberately: CI evals pre-launch, monitoring post-launch, transcript sampling weekly, human calibration only where LLM judges decide subjective calls.
- What it does not change: it does not replace production judgment, cost engineering, or safety review — it only makes their inputs visible earlier.
- Practical first step implied: pick 20–50 real failures, write one reference solution each, and stand up the smallest isolated harness before buying framework features.
- Watch item: revisit metric choice (pass@k vs pass^k) and saturation signals once the suite grows past the starter stage.

## Verdict
- Strengths: concrete starter recipe, clear grader taxonomy, honest saturation and tooling caveats, strong worked examples per agent type.
- Limits: anecdotal evidence, no statistics or budgets, thin safety and multi-agent coverage, vague maintenance cadences.
- Net: the core loop — failures become test cases, test cases prevent regressions, metrics replace guesswork — is sound and cheap to start, even if the article oversells how easy calibration is.
- Call: **adopt**
