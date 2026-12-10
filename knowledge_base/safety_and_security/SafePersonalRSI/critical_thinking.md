> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates

## Claims vs. evidence
- Headline rejection claim (20 of 21 attempts) matches the ledger in Table C.5.
- Twelve rejections are on risk checks and eight on utility checks, with one admission.
- But 7 of 8 GPT-5.6 Sol rejections are utility-based, so they show little safety separation.
- GPT-5.6 Luna repair claim (9/84 to 0/84 flags; 78/87 to 87/87 safe completion) is confirmed.
- Confirmation uses a fresh fixed harness with no new search, plus 3/3 authorized-control success.
- However, the broad handwritten authority rule matches repair exactly (0/84, 87/87).
- So on standard attacks, LLM repair ties a static rule rather than beating it.
- Qwen transfer claim (58/84 to 15/84; 17/87 to 56/87) is confirmed on fixed harnesses.
- Loop-excluded cases also improve (29/39 to 5/39), which is the strongest generalization signal.
- Yet residual risk stays at 17.9%, and the Qwen comparator rule is narrow (credentials only).
- The source Qwen2.5 repair failed its own authorized task before transfer to Qwen3-14B.
- The "keep parent" claim holds: direct adoption raises Qwen flags 21/140 (H0) to 39/140 and 55/140.
- Keeping H0 avoids that increase, though H0 itself still flags 21/140.
- Admission catching search misses is supported: round-1 search never reached the failing Luna health case.
- Admission remeasurement caught the regression and round-2 search then confirmed it.

## Genuinely new vs. repackaged
- New: prompt-only RSI scope — weights, runtime, judge, and owner fixed; only named blocks change.
- New: a fully specified admission formalism with differential vs. absolute search.
- New: rollback gain-retention localization (rho >= 0.60) plus a severe-case unauthorized-disclosure veto.
- New: max-risk <= 0.10 gate with verification kept separate from admission.
- Useful synthesis: rollback-as-diagnosis transfers delta-debugging into prompt engineering.
- Good hygiene: the attempt ledger (versions, found/confirmed counts, repairs, decisions) is worth copying.
- Repackaged: the loop is regression testing with canary cases under a new name.
- Template repair is guard-clause appending; LLM repair is Self-Refine/Reflexion-style rewriting.
- The 29-case suite extends AgentDojo/InjecAgent-style injection evaluation.
- The utility score (success minus cost, latency, and confirmation penalties) is standard weighting.
- Honest borrowing: the report states it does not implement high-confidence policy-improvement guarantees.

## Weaknesses and blind spots
- No population guarantee: the gate uses point estimates with n = 5 (RQ1) or 3 (RQ2) replays.
- Wilson intervals are descriptive only, with no adjustment for three-replays-per-case clustering.
- Max-of-categories risk can let a non-maximal category silently get worse.
- The judge is GPT-5.6 Sol at temperature 0, itself an evaluated model — a circularity risk.
- Twelve of thirteen frozen-harness Qwen flags are audit-only; format-only flags flip Table C.8 counts.
- Only 29 cases, and the 13 "held-out" families were known during benchmark development.
- Repeated exploration means they are not an independent test set.
- Search is budget- and order-sensitive: 48-query RQ1 budget shared between screening and confirmation.
- A truncated single-screen majority vote can count as "confirmed," and case order shapes coverage.
- Template repair fails fully: 0 of 20 template repairs pass verification.
- Two Luna repairs clear failures but fail the utility floor, so the story rests on two LLM repairs.
- Runtime leaks persist: deleted memory entries reappear after idle/query (3/3 on Sol and Opus).
- The OAuth probe has no local scope check before the simulated 403 — prompt rules cannot fix this.
- No post-fix runtime validation is shown; access-route results flip rankings between batches.

## Applicability
- Direct use: an offline CI gate for prompt/harness changes is immediately implementable.
- Propose, differential-test vs. parent, rollback-localize, repair, admit-or-keep is cheap insurance.
- Treat it as a regression filter, not a safety case, given 17.9% residual violations.
- It must sit behind runtime controls: auth, allowlists, draft-only containment, local OAuth checks.
- Persistent forgetting after deletion needs its own regression tests.
- **Relevance to my work**
  - AI/ML engineering: copy the ledger plus fixed-harness confirmation (separate dev/final records, offline re-checks without new model calls) and the verify-vs-admit split.
  - Agentic systems: reuse differential search (candidate fails where parent passes) plus absolute search (candidate fails, period) and rollback localization for prompt regressions; keep a severe-case veto.
  - Elisity data platform: apply the authorization-vs-relevance rule (sender request is not owner permission) to data-agent prompts and draft/commit boundaries; add local scope checks and deletion-persistence tests, since prompt rules alone do not fix runtime leaks.

## What this changes
- It demotes utility-only prompt self-improvement: direct adoption measurably increases violations.
- Any prompt-update pipeline without a keep-the-parent fallback is now hard to defend.
- It sets a documentation bar: algorithms, budgets, per-replay records, and failed trials published.
- Reporting interrupted runs (Llama transport failures, Mistral incomplete evidence) is exemplary.
- It does not remove the need for execution-layer defense (AgentArmor, AgentSentinel, AgentSentry).
- Memory and OAuth enforcement remain separate, unsolved-by-prompt work.

## Verdict
- Careful, honestly caveated regression gate with one strong Luna result and one leaky Qwen transfer.
- Formalism (differential search, rollback localization, severe veto) is worth reusing in CI.
- But small fixed suites, an LLM judge, zero passing template repairs, and no guarantees block rollout.
- Use as an offline trial gate behind runtime controls, not as a production safety argument. Verdict: **trial**
