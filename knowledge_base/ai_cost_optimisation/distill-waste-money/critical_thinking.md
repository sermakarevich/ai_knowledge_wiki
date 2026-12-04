> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: How Do AI Agents Waste Your Money?

## Claims vs. evidence
- Claim: 41–46% of model reasoning is removable without breaking tasks. Evidence: strong but narrow — online Restate+Padding pruning holds solved rates flat (SWE-bench 89.0% to 89.5%, MCP-Atlas 65.0% to 62.3%) versus 73.0%/56.0% when all reasoning is deleted.
- Claim: ~18% of output tokens are waste and one agent's waste often exceeds another's whole output on the same task (>45% of tasks). Evidence: observational, depends fully on the LLM-as-a-Judge being right; no independent human audit is reported in the digest.
- Claim: detours dominate waste because agents explore unfamiliar tools. Evidence: consistent across models in Figure 5, plausible, but "detour" is the most judge-subjective category — reasonable-then but unnecessary-in-hindsight.
- Claim: waste varies more across benchmarks than models, and longer context or longer runs do not consistently mean more waste. Evidence: solid comparative pattern (Figures 6–8); MCP-Atlas highest waste fits its open-ended multi-tool setup.
- Claim: extra reasoning stops paying off at Max effort. Evidence: strong paired-task numbers — High to Max adds 0.80M tokens with no success gain, 81% of extra tokens on unchanged outcomes, 1.62× cost on tasks solved by both with waste only 23.7% to 24.9%.
- Claim: harness choice reshapes volume and actions (>4× reasoning across harnesses) but less waste does not mean better success. Evidence: controlled Kimi-K3 same-effort comparison (Figures 15–17); concrete bugs (wrong Python env, 86400s vs 300s timeout) ground the harness-attribution claim.
- Counter-evidence the paper keeps visible: first-turn MCP-Atlas strict-waste removal drops solved 75.3% to 65.6%, and network-disabled runs produce more output with lower measured waste — the judge calls futile retries "locally reasonable."
- Claim: None-to-Low reasoning switch saves tokens and helps. Evidence: concrete — 1.48M fewer tokens with slight gain, plus ~12× fewer response/tool tokens on retail and SWE tasks because interpretation moves into the reasoning channel.
- Claim: waste is highest early and falls later, so naive truncation is wrong. Evidence: stage-split Figures 11 and 24; consistent across efforts, though all judge-dependent.
- Investigation logic: I trusted interventional numbers (delete-and-resume, online pruning) over observational ratios, and discounted any claim resting only on the judge without a resume check.
- Open question I kept: whether provider-native recount fully preserves the span math after formatting differences, since cost claims rest on reconstructed-minus-cleaned arithmetic.

## Genuinely new vs. repackaged
- New: cost versus waste split — total bill is not the target, removable spans are. This reframes "use fewer tokens" as the wrong objective.
- New: span-level minimalism definition (removable without eliminating useful work) applied uniformly across reasoning, visible responses, and tool calls, with strict waste (Restate, Duplicate-Fetch, Padding) separated from Detours.
- New: trace–identify–verify method — LiteLLM proxy with few-line harness patch, provider-native token recount, plus interventional validation (delete spans, resume, compare success and next-action shift: 3.0%/10.5% vs 25.0%/37.9% for full reasoning deletion).
- New: two-streams-diverge finding — more effort makes chain-of-thought more wasteful while visible actions get cleaner, so overall waste has no monotonic trend; plus harness-vs-model-task attribution (env bugs vs remembered-fix detour).
- Repackaged: longer reasoning has diminishing returns and overthinking exists; aggregate cost/latency reporting; step-level redundancy work. The paper's own related-work section concedes these; its contribution is finer localization plus removability proof.
- New slant on old idea: reasoning effort does not just add tokens but changes trajectory shape (deeper reasoning vs more actions) and action mix (less Derive, more Retrieve/Verify/Recover) in task-dependent ways (Figures 22–23).
- Still familiar: "detect constraints and stop early" as harness advice restates standard production wisdom about timeouts, circuit breakers, and fail-fast design.
- Framework code and dataset links are given in the digest, so the trace–identify–verify loop is checkable in principle even though I did not open them for this note.

## Weaknesses and blind spots
- Judge circularity: the same LLM family that generates waste decides what counts as waste. Quote-cap (40 per stream), exact-quote fabrication risk, and detour ambiguity make the 18% and 41–46% numbers upper/lower bounds, not truths.
- Metric gap admitted by authors: it measures removable content, not futile-but-reasonable work. Network-cut runs prove the hole — agents burn tokens on impossible tasks while waste ratio falls.
- Reasoning generality is thin: full-trace effort analysis rests on Kimi-K3 alone (others summarize or hide reasoning). Conclusions about internal thought may not transfer to Claude, Gemini, or GPT families.
- Finite and fast-moving coverage: six models, five benchmarks, five-to-six harnesses. Harness bugs found today (wrong env, timeout mismatch) will be patched tomorrow; the taxonomy lasts longer than the bug list.
- Missing economics: judge + proxy + rerun cost is never billed. For practitioners the question is net savings after auditing, not gross waste removed.
- First-turn fragility: early-context pruning can hurt (MCP-Atlas turn-1 drop), yet most pruning guidance is stated as if position-independent. Early waste is also rated highest (Figure 11), creating a prune-where-it-hurts tension.
- No human-agreement baseline: digest reports reconstructed counts match provider counts, but not judge-vs-human span agreement, so false-positive rate on Restate vs useful restatement is unknown.
- Success-conditioned sampling risk: failed trajectories waste more in visible streams yet Kimi-K3 successes waste more in reasoning — without causal tests this pattern can be read either way.
- Concentration ignored in averages: ~10% of OpenHands trajectories hold 73% of its MCP-Atlas turns, so mean waste ratios hide a runaway-tail problem that needs capping, not average pruning.

## Applicability
- Applies where agents run multi-turn tool loops with observable traces (coding agents, data-tool agents, support agents). Less useful for single-turn QA or hidden-reasoning APIs where only visible text can be audited.
- Direct levers transfer: prune Restate+Padding in reasoning, fix harness-env connections, add early-stop on infeasible tasks, tune reasoning effort per task (Low→High pays, High→Max does not).
- Limits transfer: MCP-Atlas/SWE-bench patterns (open-ended tool search, repo repair) may not match short constrained workflows; tool-count-is-not-waste finding needs re-testing per stack.
- **Relevance to my work**
  - AI/ML engineering: adopt the paired-effort test (None/Low/High/Max on same tasks, tokens per outcome-change bucket) before raising reasoning budgets; gate Max effort behind measured fix-rate.
  - Agentic systems: split efficiency controls — compact-reasoning rules for thought, conciseness plus duplicate-fetch guards for visible/tool streams; log uncached/cache-read/cache-write/output separately.
  - Elisity data platform: biggest win is harness-side — correct execution env, valid tool schemas/timeouts, clear constraint messages plus termination when data or network is unavailable; second win is pruning restated policy/context echoes that inflate data-agent bills.

## What this changes
- Stop optimizing total tokens alone; measure removable waste by stream (reasoning vs responses/tool calls) and by pattern (strict vs detour).
- Treat harness as first-class cost center: audit env setup, schema-vs-runtime mismatches, and retry loops before blaming the model.
- Set reasoning effort empirically per workload instead of defaulting to Max; expect deeper-between-same-actions on some tasks and longer-trajectories-with-more-actions on others.
- Build stop rules for infeasible work: the most expensive waste is the kind this metric scores as non-waste.
- Cap runaway tails before average pruning: per-trajectory turn and token ceilings plus repetition detectors address the 10%-of-runs-drive-73%-of-turns pattern.
- Report waste per pattern and per stream, not one headline ratio: Hermes-style detour-heavy and Mini-SWE-style strict-heavy harnesses need different fixes.

## Verdict
- Useful, validated diagnostic with honest limits: strong on strict-waste pruning and harness attribution, weaker on detour objectivity and cross-model reasoning claims.
- Practical next step is low-risk replication on our own traces: proxy-log, judge-mark, delete-and-resume on a sample, then prune Restate+Padding online and measure net savings including judge cost.
- Do not adopt the 18% or 41–46% figures as universal constants; treat them as existence proofs that large removable slack is common.
- Risk of trial is low (read-only proxy, offline rescoring first); risk of full adopt now is over-fitting to one judge and one fully-traced model.
- Call: **trial**
