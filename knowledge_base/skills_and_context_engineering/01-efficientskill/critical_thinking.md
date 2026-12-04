> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents

## Claims vs. evidence
- Headline claim: output tokens fall on 11/12 model–benchmark pairs (up to 80%) while mean accuracy rises on every benchmark.
- The evidence base is comparatively strong: 12 pairs (4 models × 3 benchmarks), Ntest = 280 each, frozen splits (seed 42).
- Reported means: MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, SpreadsheetBench 62.9% → 70.4% (Figure 2, +7.6 unrounded on Sheets).
- Largest deltas are on SpreadsheetBench: Gemini 58.2% → 72.5% (+14.3), Grok 57.5% → 75.0% (+17.5), Opus held at 88.6%.
- Warm-start claim is the best-supported: pruning from seed S0 stalls (Sheets 20.0% vs 50.0%; ALFWorld 71.8% vs 89.7%) and reverts to S0 test pass of 3.6% / 43.2%.
- Warm-started runs reach 72.5% (Sheets/Gemini) and 81.1% (ALFWorld/Gemma) — a clean, large, replicated gap.
- Mechanism evidence for "pruning as regularization" is concrete, not hand-waving.
- Gemini Sheets: unexecuted (no-code) turns 26.1% (763/2,923) → 14.1% (338/2,398); 20-turn timeouts 45 → 18 (−60%).
- Grok Sheets: unsaved exits 51/280 (18.2%, 0% pass) → 9/280 (3.2%), recovering 40 of 51 tasks.
- ALFWorld spoon task: 21 → 5 turns, output −96.3% (5,206 → 195), input −86.8% via alias matching and clean-in-place.
- Caveat: EvoSkill leaves tools.py empty (0 words) on all four Sheets models.
- Cause: 908–1,521-word SKILL.md drafts crowd out the trailing tools_py JSON field under the shared 5,000-token meta-optimizer cap.
- So part of the accuracy gain is "helpers finally fit in Phase 2", not pure pruning intelligence; the paper discloses the mechanism but keeps the flattering baseline comparison.
- Import-error impact is honestly bounded (Opus 0/280, Gemma 1/280, Gemini 8/280, Grok 17/280; ≤1.1pts), so the baseline is not broken — just under-equipped.
- Cost claims are two-sided: standard billing falls on all 12 pairs (25–67% on 10/12); prefix-cached savings hold on 10/12.
- But all-in break-even including the Opus 5.5 meta-optimizer (Ĉmeta ≈ $0.12 × Kbatch) hits 18,561–23,852 episodes on Gemini/Grok MATH-500 — cheap deployment, expensive onboarding.

## Genuinely new vs. repackaged
- New: the sequential repair-then-prune order with a fixed discrete accuracy floor (α = 0.90, Afloor on Nval = 40) and explicit Pareto commit rules (δ = 0.05, ≤1.1 Ebest tolerance).
- New: the demonstration that length-penalized search from S0 fails under that exact protocol — the "cold-start failure" ablation isolates warm-starting rather than asserting it.
- Useful and distinctive: S = (I, T) with zero-prompt-cost helper bodies plus bytecode compilation gates; one 305-word tools.py addition lifted validation 62.5% → 77.5% while cutting output 44.8%.
- Useful: pricing-agnostic Eout gating plus dual cost accounting (standard vs provider KV-cache at 90%/75%/50%) with per-episode break-even NBE tables.
- Repackaged: the reflective loop itself (REPAIR/PRUNE proposals on B = 8 batches, 4 checkpoints/epoch, patience 6, revert-to-incumbent) is Reflexion/DSPy-style machinery.
- Repackaged: compression motivation echoes Chain-of-Draft, LLMLingua-2, SkillReducer, CROP; the SkillReducer contrast (−27% input / +1.7% output) is a useful foil but not a novel opponent.
- Codified common sense: "one Python block per reply", "inspect-compute-save-verify in 1–2 turns", "write static values not formulas", "SUBMIT only after save".
- These hygiene rules are the highest-ROI content for practitioners, even though they are not theory.

## Weaknesses and blind spots
- Nval = 40 is tiny and the discrete floor is coarse (e.g. Gemma Sheets: 17/40 → floor 15/40); val→test jumps (Gemini Sheets 50.0% → 72.5%) signal noisy checkpoint selection.
- No significance tests, single split seed (42), apparently single optimization runs per pair — luck bars are unknown.
- Only three short-horizon benchmarks with deterministic verifiers (MATH ≤10 turns, ALFWorld ≤25, Sheets ≤20); no open-ended, noisy-reward, or 50+ turn tasks where pruning could drop load-bearing state.
- Skills do not transfer: per-model re-optimization is prescribed (verbosity/error profiles differ), multiplying onboarding cost by fleet size.
- Meta-optimizer is always Claude Opus 5.5, never ablated — a single expensive dependency and a possible source of Opus-flavored artifacts in all skills.
- Gates on Eout, not dollars (admitted limitation); under a uniform 90% cache discount Grok/Gemma rows go negative (−6.7% to −52.6%), and fixed-horizon prompt expansion could raise input replay cost unpenalized.
- Gemma ALFWorld exception (+4.4% output: −15.1% turns but +22.9% tokens/turn) shows the objective can trade turn count against verbosity unpredictably.
- Harness ≠ production: explicitly not Claude Code/Codex; reasoning-token stripping is provider-dependent (Gemma emits 0 reasoning tokens), so cross-model token comparisons are not apples-to-apples.
- Extended-budget EvoSkill control (+6 checkpoints, never beats A*) is good, but there is no comparison against a stronger joint objective or soft running penalties (Zhao 2025 / Shah 2026) — only against the authors' fixed-gate protocol.

## Applicability
- Best fit: high-volume, short-horizon, verifiable agentic loops (spreadsheet editing, table wrangling, text-sim navigation, tool-assisted math) where a frozen skill runs thousands of episodes.
- Target-only break-even of 257–2,063 episodes (10/12 pairs) is reachable for production batch jobs; below that, skip Phase 2.
- Poor fit: low-volume bespoke tasks (all-in NBE up to ~23k episodes), long-horizon stateful work, runtime-exploration tasks, or fleets where per-model re-optimization is unaffordable.
- **Relevance to my work**
  - AI/ML engineering: adopt repair-first-then-prune for any prompt/skill tuning; never length-penalize from a cold seed. Copy the discrete-floor + patience + revert harness — the most reusable artifact in the paper.
  - Agentic systems: offload repeated code into tested, compilation-checked helper modules instead of growing system prompts; enforce verify-before-submit and one-action-per-turn to kill no-code loops and unsaved exits.
  - Elisity data platform: spreadsheet/table-editing agents over device exports are the closest analog — pilot guarded pruning there, gate on billed dollars per resolved ticket (not raw Eout), and require per-model validation since skills do not transfer across models.

## What this changes
- Post-hoc prompt compression (SkillReducer-style: −27% input, +1.7% output) is the wrong target for multi-turn agents; runtime output tokens and turn count dominate cost.
- "Shorter is better" needs sequencing: compress only after an accuracy anchor exists, because joint accuracy+efficiency search from scratch stalls near the seed.
- Helper offload beats prose patches: moving code out of the prompt simultaneously cuts tokens and scripting errors while freeing optimizer context budget for tooling.
- Empty-tools baselines should be treated as a setup bug (context-budget crowding), not a fair comparator — check JSON field ordering and cap room in your own optimizer harness.
- Cost reporting should follow Table 8/9 practice: standard billing plus cached billing plus optimizer spend with break-even episodes, or savings claims are incomplete.

## Verdict
- Solid, well-instrumented engineering with honest cost accounting and a real ablation core.
- Weakened by a small validation set, a cap-flattered baseline, and narrow benchmark horizons — headline percentages will likely shrink in production.
- The durable ideas (warm-start order, S=(I,T) offload, verify-before-submit, break-even gating) survive that discount.
- **trial** — pilot repair-then-prune on one high-volume verifiable agent (spreadsheet/data-wrangling), gate on all-in dollars per task, and do not generalize to long-horizon or low-volume fleets without re-validation.
