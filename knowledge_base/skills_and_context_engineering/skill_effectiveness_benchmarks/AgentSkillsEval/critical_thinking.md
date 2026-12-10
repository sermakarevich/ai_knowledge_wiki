> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: darkrishabh/agent-skills-eval
## Claims vs. evidence
- Core claim: each prompt run `with_skill` vs `without_skill`
  shows whether the SKILL.md adds measurable lift ("receipts").
  Mechanism exists (`runEval` system-injection, `benchmark.json` delta).
  Evidence is minimal: demo is one eval (`top-revenue-month`)
  on a 3-row CSV where February/18 is unambiguous.
- Judge claim: LLM judge grades both outputs pass/fail with cited evidence.
  Implementation is strict (JSON-only prompt, verbatim assertion copy,
  caller-recomputed summary, fail-closed retry).
  But all grading tests use mock providers; no judge agreement,
  calibration, or real-model quality data is shown.
- Spec claim: full agentskills.io compliance (`SKILL.md` validation,
  `evals/evals.json`, `iteration-N` layout, frontmatter rules).
  Substantiated by parsing/validation code and mocked discovery tests.
- Artifact claim: portable JSON + JSONL plus static HTML fit CI/dashboards.
  True for format (`grading.json`, `timing.json`, `prompts.json`,
  `tool_calls.json`, JSONL reporters, offline `<details>` report).
  Gaps admitted: no schema-version field, no signed provenance,
  no per-case results/cost/sample-counts in `benchmark.json`,
  zero-assertion `pass_rate=1` means ungraded, not perfect.
- Provider claim: works with any OpenAI-compatible API plus deterministic
  tool-call assertions. Provider handles headers/retries/`max_tokens` remap.
  Tool assertions run locally without a judge, which is good.
  Caveat: `attachments: false` inlines files as `<file>` XML,
  and a captured tool call is a request, not proof it executed.
- Runtime claim: experimental native `AgentRuntime` moves beyond chat calls.
  Explicitly not wired into `evaluateSkills`/CLI, ships no adapters,
  labels `baselineComparability: 'unverified'`, no OS sandbox,
  synchronous copy/hash for small fixtures only.
## Genuinely new vs. repackaged
- New glue: a skill-centric A/B harness keyed to SKILL.md files,
  with `with_skill`/`without_skill` modes, `delta` rollup,
  and `iteration-N` vs `flat` vs `.history` workspace layouts.
- Repackaged: LLM-as-judge rubrics, YAML/CLI/SDK config precedence,
  bounded-concurrency worker pool, JSONL events, static HTML report.
  This is standard lm-eval-harness / promptfoo / RAG-eval practice.
- Synthesis value: pairing strict frontmatter validation with local
  `tool-called/arg-equals/contains/matches/count` checks alongside
  free-form judge assertions, plus an explicit artifact contract
  for external adapters, is pragmatic integration, not theory.
- Differentiator is candor: token/cost incompleteness, flat-layout wipe,
  `CI=true` reset to `iteration-1`, verifier/target separation limits,
  and `run.json` caveats are documented rather than hidden.
## Weaknesses and blind spots
- Judge validity: default `judge = target` invites self-grading bias.
  No guidance on judge strength, sampling, temperature, or dispute rate.
  Fail-closed maps unparseable judge output to all-fail,
  conflating harness error with skill failure.
- Statistics: N=1 to few prompts, equally-weighted means,
  population stddev, six-decimal rounding, no CIs or significance tests.
  Fixture deltas like `delta.pass_rate 0.5` look authoritative
  without variance or power context.
- Ecological validity: skill is one concatenated `system` block.
  No multi-turn loop, retrieval policy, or progressive disclosure;
  real AgentSkills agent behavior is not exercised.
- Provenance: no embedded schema version or generation hashes.
  `timing.json` excludes judge work and cost; missing usage reads as zero.
  Adapters must not invent billing data, leaving auditability weak.
- Workspace hygiene: `flat` wipes the skill dir, iteration resets under CI,
  history archiving is left to adapters — easy to lose the baseline
  in exactly the CI use case the tool targets.
- Security/ops: reads local files and sends prompts, file contents,
  and tool definitions to the provider; review-before-run is the only guard.
  Version 0.1.1, narrow Node 18/20/22 matrix, some chunks truncated.
## Applicability
- Fast skill iteration: one CLI call, YAML config, `--eval-id` filter,
  HTML report — low friction for "did this edit help?"
- CI regression gate: typecheck, `npm test`, pack dry-run,
  exit code on `failed > 0`, JSONL logs fit GitHub Actions
  if baselines are archived externally.
- Tool-contract checks: local `tool_assertions` give deterministic signal
  where LLM judges wobble; useful for function-call routing.
- **Relevance to my work**
  - AI/ML engineering: reuse per-skill A/B with frozen fixtures and JSON
    artifacts in CI; require a stronger judge than target, temp 0,
    and external baseline archiving before trusting any delta.
  - Agentic systems: use tool-call assertions for function contracts now;
    wait on `AgentRuntime`/`executeAgentRun` isolation until it is wired
    to CLI/SDK, sandboxed, and proven beyond fake-adapter tests.
  - Elisity data platform: relevant for domain skills over CSV/table
    and file-grounded prompts; do not send sensitive workspaces
    to third-party judges without redaction, and do not treat
    `pass_rate`/`delta` as production proof without larger eval sets
    plus separate cost/latency tracking.
## What this changes
- Moves skill work from "ship SKILL.md and assume better"
  to "show side-by-side receipts" — a cultural upgrade
  even with primitive statistics.
- Makes skill quality diffable: prompts, judge prompts, outputs,
  timings, and tool calls can be versioned and regressed like code.
- Clarifies the remaining gap: real runtime loops, isolation,
  provenance, cost accounting, and judge calibration
  are out of scope or explicitly experimental.
## Verdict
- Useful, narrow, immature: a clean prompt-level A/B harness,
  not a benchmark suite and not yet an agentic evaluator.
- Trial with guardrails: stronger judge, bigger eval sets,
  external artifact archiving, separate cost tracking,
  no sensitive data to third-party models.
- Revisit for adoption only after judge validity, stats,
  provenance, and runtime integration mature.
- **trial**
