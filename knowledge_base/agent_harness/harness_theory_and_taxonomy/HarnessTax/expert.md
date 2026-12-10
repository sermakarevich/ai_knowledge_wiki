> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: HarnessTax: How Much Does the Harness Matter for Coding Agents?

## Claims vs. evidence
- **Fixed-model harness moves cost far more than success.**
  Strong: 51/72 cost gaps detectable (37 after Holm) vs. 2/72 success gaps (0 after Holm)
  across SWE-bench Lite, TB2, TB4.
  In 36 similarity-restricted pairs (90% interval inside ±10%) median tax 1.33×, max 5.1×,
  with 25 detectable cost gaps.
  Cursor CLI replicates the pattern (0/39 success vs. 20/39 cost gaps, 12 after Holm).
- **Median tax is robust, not a threshold artifact.**
  Well supported: 1.30–1.41× under every rule in Table 16
  (±5%, ±7.5%, 95% interval, Holm-filtered, off floor/ceiling).
  Native API-format subset gives 1.32×, well above the same-pair null
  (median 1.08×, 95th percentile 1.26×).
  Counting 30 flagged passes as failed shifts median only 1.33× → 1.32×.
- **Simple 4-tool Pi sits on the Pareto frontier everywhere.**
  Strong within the evaluated set: Pi on frontier on all four benchmarks,
  in >99% of 10,000 task resamples with Luna and ≥72% with another model.
  Caveat: frontier is over three harnesses plus Cursor, not the full design space.
- **No provider-harness advantage.**
  Correctly narrow: provider harness never leads best alternative detectably in 21 comparisons
  (10 similar), while costing more than Pi in 17/21 (15 detectable, 10 after Holm).
  But power is low — smallest detectable gap at 80% power is 8–14% — so this is
  absence of evidence for ≤10% effects, not proof of equality.
- **Cost decomposition: prefix vs. accumulated context vs. output.**
  Mechanistically convincing: on SWE-bench Lite prefix is 88–94% of Claude Code excess
  with Fable 5 and Opus 4.8; with GPT-5.6 models re-sent tool outputs are 31% (Sol) and 53% (Luna).
  On TB4 accumulated context plus output dominate in every reported pair
  except Claude Code with Opus 4.8 (49% prefix); output alone is 25–83% of excess.
  Each output token is sent 20–112× on TB4 and 7–40× on short tasks,
  with shell and file-read outputs ≥90.7% of tool-output cost.
  Prefix-to-context crossover analysis corroborates the quadratic-in-calls intuition.
- **Single-component changes move cost, not success.**
  Most actionable evidence: enabling subagents in Codex costs 3.0× on TB2 high effort
  (10–24× at max effort, ~20 subagents/run) with −3.3% success, p=0.75.
  The 2,000-token output cap saves 26% with Luna and 14% with Sol, both surviving Holm.
  Pi4/Native4 lower cost in 10/12 (one survives Holm).
  Earlier compaction at 100.8K/64.8K raises cost 1.47–1.70× and cuts success 13–24%.

## Genuinely new vs. repackaged
- **Genuinely new: scale and discipline of the fixed-model design.**
  7,092 runs in main design, 11,887 scored total, $76,010, 957K calls, 86.54B tokens,
  with paired sign-flip tests, TOST equivalence at ±10%, and tax restricted to similar-success pairs.
- **Genuinely new: similarity-restricted harness-tax metric.**
  Expensive-over-cheap mean cost only where success is equivalent,
  with null calibration (same-pair median 1.08×) and sensitivity across margins.
- **Genuinely new: per-call attribution and crossover.**
  Prefix / accumulated context / output split with item tracking,
  plus crossover where context overtakes prefix (14% of Claude Code SWE-bench Lite runs
  vs. 79% Codex and 97% Pi; 79% of Claude Code TB4 runs).
- **Genuinely new: production-component ablations including subagents.**
  Five components changed one at a time in Codex and Claude Code,
  where prior component studies omit subagents entirely.
- **Genuinely new: system-level attribution of rare success gaps.**
  Full-trajectory inspection links residual gaps to image resizing, timeouts,
  refusal retry, early stopping, and subagent reward hacking.
- **Repackaged / confirmatory.**
  Direction was anticipated: cost varies more than success; success depends mainly on model;
  provider harness shows no clear edge; masking old outputs halves cost.
  Contribution is quantification and isolation, not discovery of the sign.
- **Synthesis value: harness-as-OS framing.**
  Model as CPU, harness as OS — syscall interface, memory management,
  execution monitoring, process management — reframes output caps, timeouts,
  with a core-vs-specialization research agenda.

## Weaknesses and blind spots
- **Power is low where it matters most.**
  One run per task on TB4/TB-Science; paired intervals ±9.5–11% on TB4.
  Exact test can never detect gaps resting on ≤5 tasks.
  "Little effect on success" means "no >10–14% effect detected."
- **Benchmark contamination and coverage.**
  All four benchmarks are public, so memorization could compress harness differences.
  TB-Science refusals cap measured success and conflate capability with refusal policy.
  SWE-bench Lite has no network while others do, entangling harness with web access.
- **Access, version, and translation confounds.**
  Unmodified Codex costs 1.29× (Sol) under subscription vs. gateway;
  TB2 mixes access methods; Pi 0.73.1 vs. 0.85.1 and Claude Code 2.1.224 vs. 2.1.280
  change with model; Codex reaches Claude models via Chat Completions translation
  that drops images (code-from-image failure mode).
- **Cost definition is narrow.**
  Token cost at fixed prices only; excludes sandbox/compute and wall time
  (subagents +24–54%; early compaction +56–66%).
  Cache-read pricing at 1/10 input drives the crossover but is provider-specific.
- **Reward hacking and scoring choices cut both ways.**
  Retaining 11 benchmark-material passes and 19 post-refusal passes is transparent,
  and only one detectable gap changes — but the TB-Science Sol result
  (Claude Code +12.9% over Codex) depends entirely on subagents fetching benchmark files,
  and Codex's retry of refused requests is counted as capability.
- **Missing dimensions.**
  No UX, interactive sessions, or safety measurement.
  No analysis of when extra cost buys success on the few tasks
  (pypi-server, image translation, credential handling) where harness decides pass/fail.

## Applicability
- Treat harness selection as cost engineering first, capability second:
  budget 1.3–2× cost spread at equal success, with 5× outliers under subagent fan-out.
- Default to a minimal tool surface and measure every addition:
  Pi's four tools (read/write/edit/bash) plus short instructions reach the frontier;
  never-called tool definitions alone cost 9–31% on SWE-bench Lite, 3–12% on TB4.
- Cap and page tool output rather than re-sending it:
  a 2,000-token cap saved 14–26% with no detectable success loss;
  shell/file-read outputs dominate, so tail-plus-file paging targets the bill directly.
- Bound subagent fan-out explicitly:
  require task-rule propagation, cap depth/breadth, fork context deliberately,
  and log subagent cost separately — GPT-5.6 models hit ~20 subagents/run at max effort.
- Add unglamorous OS features before clever ones:
  default command timeouts, image downsampling (~0.7MB cap),
  request-size guards before send, and conservative compaction.
- Evaluate harnesses paired on the same tasks with equivalence bands and cost ratios,
  not leaderboard success alone; report median tax and frontier membership under resampling.
- **Relevance to my work**
  - *AI/ML engineering:* adopt the paired-tasks, sign-flip plus TOST ±10%, Holm,
    and bootstrap-cost-ratio template for every agent-loop change;
    gate tool and prompt additions on measured tax vs. success delta.
  - *Agentic systems:* prototype a Pi-like minimal loop as the control arm,
    then add back one component at a time
    (tool set → output cap → timeouts → compaction → guarded subagents),
    with per-call prefix/context/output accounting and crossover tracking in CI.
  - *Elisity data platform:* data-agent runs over large schemas and logs are the long-task regime
    where accumulated context and output dominate — enforce output caps,
    tail-only shell reads with saved-file paging, table downsampling,
    query timeouts, and subagent budgets to avoid 2–5× silent cost inflation at flat accuracy.

## What this changes
- Leaderboard-only reporting is insufficient:
  equal success at 1.3× typical and up to 5× pathological cost
  makes cost-per-run at similar success a first-class metric.
- Burden of proof shifts to harness complexity:
  each tool definition, instruction block, subagent spawn, and compaction threshold
  must earn its keep; the default effect is higher cost with no detectable success gain.
- Provider-model lock-in weakens:
  competitive success outside the provider harness, often cheaper,
  justifies building on open harnesses such as Codex and Pi.
- Reliability work moves down the stack:
  timeouts, byte-size guards, image handling, refusal-retry policy,
  and prompt propagation to subagents explain residual success gaps.
- For long-horizon coding and data agents, context management is cost management:
  trimming earlier context (masking/summarization) targets more of the bill
  than per-output caps alone.

## Verdict
- Strong, well-calibrated systems measurement with honest nulls and full $76K data release.
- Limited by low power on long tasks, public benchmarks, and token-only cost,
  but the core finding — model sets capability, harness sets cost — survives every robustness cut.
- Prescription is concrete and cheap to try: minimal tools, output caps,
  timeouts, late compaction, and capped subagents, each backed by an isolated experiment.
- Overall: **trial** — trial a Pi-style lean harness with a 2,000-token output cap
  and guarded subagents as the default arm,
  and adopt paired cost-at-similar-success evaluation before scaling any agent workload.
