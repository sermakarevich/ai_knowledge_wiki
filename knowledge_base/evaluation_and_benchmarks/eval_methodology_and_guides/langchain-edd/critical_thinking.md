> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: What Is Eval-Driven Development? How to Improve AI Agents

## Claims vs. evidence
- Claim: manual prompt-and-try stops working as agents grow because no consistent metric shows if a change helped. Evidence: plausible and matches practice, but the digest cites no numbers — no team size, failure rate, or before/after scores.
- Claim: the three-step loop (define good, write eval first, compare experiments) gives objective evidence of improvement. Evidence: moderate — the worked docs-agent example shows a baseline, a regression ("How do I connect to VPN?" misfires), and a fix via narrower tool description. It is one toy example, not a production case study.
- Claim: datasets from real traffic plus synthetic rewrites (e.g. angrier messages) extend coverage. Evidence: weak — stated as advice, with no data on how well synthetic rewrites predict real traffic.
- Claim: experiment comparison, held-out sets, and traces catch regressions and overfitting. Evidence: moderate — the regression and overfitting warnings are concrete and actionable, but no threshold or false-positive rate is given.
- Claim: CI gating (fast code checks on PR, slow judges nightly) plus production monitoring (online evaluators, annotation queues, dashboards, trace clustering) prevents bad releases. Evidence: weak — described as LangSmith features, not backed by deployment statistics or cost/latency trade-off data.

- Dashboards and Insights clustering claim releases become visibly better or worse over time. Evidence: weakest — no example chart, cluster quality measure, or story of a caught production bug.
- Harbor/Terminal-Bench extension claims the same loop works for sandbox coding agents via end-state tests. Evidence: named but not shown — no task counts, pass rates, or comparison runs.

## Genuinely new vs. repackaged
- Genuinely useful framing: evals as the agent equivalent of tests, with explicit handling of non-determinism (varied outputs, multiple right answers, agent-chosen steps). Scoring runs across examples with code checks plus LLM judges is a real shift from exact-match testing.
- Repackaged: the TDD analogy (failing eval first), PRD-style spec (do / don't / keep intact), dataset splits, held-out sets, and CI gates are standard software and ML practice with new names.
- Workflow packaging is the contribution: one behavior at a time, one experiment per change, side-by-side comparison, and the loop from production clusters back into datasets. Little of this is novel alone; together it is a usable checklist.
- Platform marketing layer: pytest/Vitest integration, LangSmith experiments, comparison views, online evaluators, annotation queues, Insights clustering, and Harbor sandboxes read as product tour. The ideas transfer without LangSmith, but the article never shows a vendor-free setup.

- Vendor-free core survives without LangSmith: spec, dataset, scorer, baseline, comparison, held-out check. Everything else is convenience.
- Common-mistakes list (loose success, eval-after-fix, average-only, needless evals, unchecked judge) is the most portable part — five cheap rules any team can post on a wall.

## Weaknesses and blind spots
- Toy example problem: the create_ticket demo scores only tool choice on a handful of examples. Real agents fail on multi-step plans, bad retrievals, and state changes — mentioned via Harbor/sandboxes but not worked through.
- No judge reliability numbers: "compare judge vs. human first, ask narrow pass/fail questions" is good advice, but there is no agreement rate, sample size guidance, or cost-per-judged-run estimate.
- Dataset quality is hand-waved: "use real runs" assumes logging exists and is clean; no guidance on sampling, dedup, labeling cost, privacy/PII filtering, or how many examples are enough.
- Metric gaming risk: hill-climbing toward a small dataset invites overfitting. Held-out sets are mentioned once, with no routine for refreshing them or detecting drift.
- Cost and speed missing: LLM judges, nightly full suites, and sampling live traffic all cost money and time, but no budget rule or sampling math is given.
- Human review bottleneck: annotation queues are the backstop for judge trust and flagged runs, yet reviewer load, queue triage, and disagreement handling are not covered.
- Flaky judges and flaky agents compound: rerun variance is never quantified, so a "win" may be noise. No repeat-run or confidence-interval habit is taught.
- Regression review does not scale: side-by-side per-example inspection works for a handful of cases, not hundreds. No triage or auto-grouping rule beyond Insights clustering.
- Versioning gap: prompts, tools, data, judges, and datasets all drift, but there is no naming or pinning scheme for reproducing an old experiment exactly.
- Synthetic data risk: angrier-message rewrites test robustness to tone, not to new intents, tools, or broken retrieval. Over-reliance can give false confidence.
- Silent on safety and security: no discussion of harmful tool calls, permission checks, or evals for refusal/robustness — odd for an agent that files tickets and acts in systems.

## Applicability
- Small single-behavior change (new tool, new prompt branch, new retrieval source): directly applicable. Write the spec, build 10–30 examples, run baseline, compare.
- Multi-step or stateful agents (coding, data pipelines, ticket + search + action chains): partially applicable. Need end-state checks in clean sandboxes (Harbor-style), not just tool-choice scoring.
- Fast-moving teams with frequent deploys: CI split (fast code checks gate merges, slow judges nightly/pre-release) fits well.
- Early prototypes with no traffic: weaker fit — no real runs yet, so datasets are guesswork until logging starts.
- Regulated or data-sensitive settings (Elisity-like network telemetry): applicable only with scrubbing, sampling approvals, and retention limits — none of which the article covers.

**Relevance to my work**
- AI/ML engineering: adopt the one-behavior spec plus failing-eval-first habit; add judge-vs-human agreement checks and held-out sets to current eval practice.
- Agentic systems: score more than final answers — single steps, tool sequences, and multi-turn threads; use traces to debug, per-example regressions (not just averages) to accept a change.
- The Elisity data platform: seed datasets from real production runs with PII filtering; use splits for fast iteration and full suites pre-release; turn clustered live failures into new examples with assertions; track score, cost, and latency per release on dashboards.
- Cross-team effect: shared experiments and dashboards replace "looks better to me" debates with a common artifact — the per-example diff.

## What this changes
- Process change: no agent change without a written spec and a failing eval first; each change ships with its experiment comparison, not just a claim it looks better.
- Quality bar change: average score alone no longer accepts a change — zero unexplained per-example regressions and a held-out check become the gate.
- Workflow change: fast deterministic checks move into PR gates; slower LLM-judge suites move to nightly/pre-release; production sampling plus annotation queues feed the next dataset.
- Tooling change: if on LangSmith, use experiments, comparison views, online evaluators, and Engine-generated examples; if not, replicate with pytest plus logged JSON runs and a simple diff view.
- What stays the same: still need human judgment on spec quality, judge design, and dataset freshness. EDD organizes iteration; it does not remove it.

## Verdict
- The loop is sound, the tooling advice is LangSmith-heavy, and the evidence is thin — one toy example, no hard numbers. Still, the discipline (spec first, eval first, per-example comparison, production feedback) fixes the most common way agent teams regress.
- For my work the transferable core is small and cheap to try: narrow spec, small realistic dataset, code checks where possible, calibrated judges elsewhere, experiment comparison with regression review.
- Skip the full platform buy-in first; prove the loop on one behavior with plain pytest and logged runs before adding online evaluators and dashboards.
- Success looks like: fewer silent regressions, faster change reviews, and a growing dataset that reflects real traffic — not a perfect score on a frozen set.
- **trial**: pilot EDD on one Elisity agent behavior for two to four weeks, then keep or drop based on regression catches and review cost.
