> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Zero-to-One Roadmap: Collect Tasks, Build Harness, Maintain Suites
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
---
## Collect tasks for the initial eval dataset
**Covers:** Steps 0–3 — start early, manual checks, unambiguous tasks, balanced sets

| Step | Rule | Details from source |
|---|---|---|
| Step 0. Start early | 20–50 simple tasks from real failures is a great start | Early changes have clear, noticeable impact and large effect size, so small samples suffice; mature agents need larger, more difficult evals; early product requirements translate into test cases, waiting means reverse-engineering success criteria from a live system |
| Step 1. Start with what you already test manually | Manual checks, bug tracker, support queue | Verify behaviors checked before each release and common end-user tasks; converting user-reported failures ensures the suite reflects actual usage; prioritize by user impact |
| Step 2. Write unambiguous tasks with reference solutions | Two experts reach the same pass/fail verdict | Experts could pass the task themselves; everything the grader checks should be clear from the task description; Terminal-Bench audit example: task asked for a script without specifying a filepath while tests assumed one, so the agent failed through no fault of its own; for each task create a known working output that passes all graders |
| Step 3. Build balanced problem sets | Test both where behavior should and shouldn't occur | One-sided evals create one-sided optimization; Claude.ai web-search example: queries where the model should search (like finding the weather) vs. answer from existing knowledge (like "who founded Apple?"); balancing undertriggering (not searching when it should) vs. overtriggering (searching when it shouldn't) took many rounds of prompt and eval refinements; keep adding examples as they come up |

> "A good task is one where two domain experts would independently reach the same pass/fail verdict."

> "With frontier models, a 0% pass rate across many trials (i.e. 0% pass@100) is most often a signal of a broken task, not an incapable agent"

## Design the eval harness and graders
**Covers:** Steps 4–5 — stable environment, grader design

| Step | Rule | Details from source |
|---|---|---|
| Step 4. Build a robust eval harness with a stable environment | Isolated trials from a clean environment, production-like agent | No unnecessary shared state (leftover files, cached data, resource exhaustion) causing correlated failures; shared state can inflate scores — e.g. Claude gained unfair advantage by examining git history from previous trials; trials failing from the same environment limit (like limited CPU memory) are not independent |
| Step 5. Design graders thoughtfully | Deterministic where possible, LLM where necessary/flexible, human judiciously for validation | Don't grade exact tool-call sequences — too rigid and brittle, agents find valid unanticipated approaches; grade what the agent produced, not the path; partial credit for multi-component tasks — e.g. support agent that identifies the problem and verifies the customer but fails the refund beats one failing immediately |

Grader iteration details from source:
- Calibrate LLM-as-judge graders closely with human experts until little divergence.
- To avoid hallucinations, give the LLM a way out such as returning "Unknown" when it lacks information.
- Use clear, structured rubrics per dimension and grade each dimension with an isolated judge rather than one judge for all dimensions; once robust, occasional human review suffices.
- Double-check tasks and graders for subtle failure modes: Opus 4.5 scored 42% on CORE-Bench until fixes (rigid grading penalizing "96.12" vs. expected "96.124991…", ambiguous specs, stochastic irreproducible tasks) plus a less constrained scaffold jumped it to 95%; METR time-horizon tasks asked to optimize to a stated threshold but grading required exceeding it, penalizing instruction-following Claude while rewarding models that ignored the goal.
- Make graders resistant to bypasses/hacks: passing must require genuinely solving the problem.

## Maintain and use the eval long-term
**Covers:** Steps 6–8 — transcripts, saturation, ownership and eval-driven development

| Step | Rule | Details from source |
|---|---|---|
| Step 6. Check the transcripts | Read transcripts and grades from many trials | Anthropic invested in transcript-viewing tooling and regularly reads them; transcript shows genuine agent mistake vs. grader rejecting a valid solution; failures should seem fair — clear what the agent got wrong and why; reading transcripts verifies the eval measures what matters |
| Step 7. Monitor for capability eval saturation | 100% tracks regressions but gives no improvement signal | Saturated evals leave only the hardest tasks, so large capability gains appear as small score increases; SWE-Bench Verified started at 30% and frontier models now near >80%; Qodo was unimpressed by Opus 4.5 on one-shot coding evals that missed gains on longer complex tasks, then built an agentic eval framework; rule: don't take scores at face value until someone digs into details and reads transcripts; revise unfair grading, ambiguous tasks, penalized valid solutions, or constraining harnesses |
| Step 8. Keep suites healthy through open contribution and maintenance | Eval suite is a living artifact with clear ownership | Most effective: dedicated evals teams own core infrastructure while domain experts and product teams contribute most tasks and run evaluations; owning evals should be as routine as unit tests; eval-driven development means building evals for planned capabilities before agents fulfill them, then iterating — internal bets that work "well enough" today pay off when new models drop and the suite reveals which bets paid off; people closest to requirements/users define success — product managers, customer success, or salespeople can contribute a task as a PR via Claude Code |

> "An eval at 100% tracks regressions but provides no signal for improvement."

> "We recommend practicing eval-driven development: build evals to define planned capabilities before agents can fulfill them, then iterate until the agent performs well."
