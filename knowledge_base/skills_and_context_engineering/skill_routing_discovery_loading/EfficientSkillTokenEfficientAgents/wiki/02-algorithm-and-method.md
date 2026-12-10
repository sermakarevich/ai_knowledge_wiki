[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Algorithm 1: EfficientSkill Sequential Optimization
**In one sentence:** EfficientSkill learns a token-efficient skill S* = (I*, T*) in two sequential phases — unconstrained failure-repair to establish an accuracy anchor, then accuracy-guarded pruning that cuts instructions, bounds turns, and offloads code into compilation-checked utilities.
## Key points
- Skill is a pair S = (I, T): prompt instructions I plus workspace utilities T (reusable executable functions in the agent's working directory).
- Offloading function bodies into T removes their system-prompt token cost, leaving only compact call signatures in I; runtime output enters observation history.
- Phase 1 (REPAIR, unconstrained) starts from seed S0 = (I0, ∅) and fixes failed rollouts with no token penalty, committing only when validation pass rate A(S') > A*.
- Phase 2 (PRUNE, warm-started from Sacc) tightens prose, bounds turns, and adds compilation-checked T'; it commits only if A(S') ≥ αA* and Eout(S') ≤ (1−δ)Ebest, plus Pareto/accuracy gains ≤1.1Ebest.
- Direct token penalization from S0 is avoided because it suppresses early task learning (cold-start failure); the two-phase order fixes learning first, efficiency second.
- Optimization uses training mini-batches with patience, a reflective meta-optimizer proposing provisional edits S' = (I', T'), and periodic validation checkpoints (4/epoch) that commit or revert to the incumbent.
- Motivation: multi-turn accuracy degrades as early mistakes accumulate in context, stateless APIs replay history at O(T²) input cost, and mid-episode compression can drop critical state and trigger recovery turns.
---
## Algorithm 1 (as printed)
**Covers:** Section 2 / Algorithm 1 block, Section 3 (skill representation), multi-turn reliability paragraph, Section 4 setup spillover + Table 1 tail

Input: Agent M, seed S0 = (I0, ∅), Dtrain, Dval, α, δ. Output: Token-efficient skill S* = (I*, T*).

- Phase 1 — Discover Anchor A* (unconstrained):
  - `Sacc, S' ← S0; A* ← A(S0)`
  - `for mini-batch B ⊂ Dtrain until patience do`
  - `S' ← REPAIR(S', ROLLOUT(M, S', B)) // fix failures`
  - `at ckpt: if A(S') > A* then Sacc, A* ← S', A(S') else S' ← Sacc`
- Phase 2 — Learn Efficient S* (warm-start from Sacc):
  - `S*, S' ← Sacc; Ebest ← Eout(Sacc)`
  - `for mini-batch B ⊂ Dtrain until patience do`
  - `S' ← PRUNE(S', ROLLOUT(M, S', B)) // cut I', add T'`
  - `at ckpt: if A(S') ≥ αA* and Eout(S') ≤ (1−δ)Ebest then S*, Ebest ← S', Eout(S') else S' ← S*`
  - `return S*`
- Footnote (†): "Requires valid T'; also commits Pareto/acc. gains ≤1.1Ebest (App. A.2)."

## Sequential optimization loop
- Let A(S) and Eout(S) denote validation pass rate and mean episodic output tokens on Dval.
- After each training mini-batch, "a reflective meta-optimizer proposes provisional edits S' = (I', T'), evaluated on Dval at periodic checkpoints (4/epoch) and committed or reverted to the incumbent (Appendix A.2)."
- Phase 1 commits improvements (A(S') > A*) to establish anchor skill Sacc with validation accuracy A*.
- Phase 2 warm-starts "(Abest, Ebest) ← (A*, Eout(Sacc)) under fixed discrete floor αA* (Appendix A.2)" and commits S' "under A(S') ≥ αA* when Eout drops by ≥ δ or Pareto-improves (Abest, Ebest)."

## Skill representation and token cost
- "An agent skill S = (I, T) pairs prompt instructions I (natural-language guidance supplied in context) with workspace utilities T (reusable executable functions placed in the agent's working directory)."
- "Offloading function bodies into T eliminates their system-prompt token cost, leaving only compact call signatures in I while any runtime output enters observation history."
- "Given a task, a frozen agent M conditioned on S interacts over T turns to produce τ = (o1, a1, ..., oT, aT) with episodic output tokens Eout(τ) across internal reasoning and visible actions."
- "Concise instructions I and offloaded utilities T curb both turn count T and output tokens Eout(τ)."

## Why two phases (cold-start)
- Verbatim claim: "Because penalizing tokens directly from S0 = (I0, ∅) suppresses early task learning, EfficientSkill runs two sequential phases" and avoids "cold-start failure via unconstrained discovery followed by accuracy-guarded pruning."
- Phase 2 "tightens prose, bounds turns, and offloads code into compilation-checked T'."

## Multi-turn reliability and context cost
- "Multi-turn accuracy degrades over long horizons as early mistakes and tracebacks accumulate in context (Wang et al., 2024b; Yang et al., 2024; Cemri et al., 2025; Laban et al., 2026; Khanal et al., 2026)."
- "Stateless APIs also replay history at O(T²) input cost (Sayed Ali et al., 2026; Pan et al., 2026), while mid-episode context compression (Jiang et al., 2023; Pan et al., 2024) can drop critical state and trigger recovery turns (Liu, 2026)."
- "Like codified workflows (Yang et al., 2025), EfficientSkill improves both cost and reliability at the source via concise instructions and workspace utilities."

## Chunk-tail spillover (Section 4 setup + Table 1, not the page focus)
- Benchmarks named in chunk tail: MATH-500 (symbolic equivalence), ALFWorld (simulator goal predicates), SpreadsheetBench (cell-level value matching); deterministic binary verifiers R ∈ {0, 1}.
- Protocol fragment: shared stateless execution environment, isolated per-episode workspaces, exact per-turn token logging; frozen 20%/10%/70% train/validation/test splits; each skill evaluated once on Dtest across Claude Opus 5.5, Gemini 3.8 Flash, Grok 4.1 Fast, Gemma 4 26B.
- Instantiation fragment: S = (I, T) with empty Markdown instructions (SKILL.md) and a Python module (tools.py), using Claude Opus 5.5 as optimizer (sentence cut off in chunk).
- Table 1 tail (Ntest = 280; selected rows verbatim): MATH-500 Claude Opus 5.5 EvoSkill 86.4% / Ours 87.5%, turns 1.00/1.00, Eout 426/102 (−76.0%); Gemini 85.0%/87.5%, 1.76/1.04, 1734/543 (−68.7%); Grok 72.5%/72.5%, 1.01/1.00, 1937/1665 (−14.1%); Gemma 80.4%/83.6%, 1.70/1.19, 1349/806 (−40.3%). Full table body is in the chunk file lines 86–108; detail-level results belong to the main-results page.
