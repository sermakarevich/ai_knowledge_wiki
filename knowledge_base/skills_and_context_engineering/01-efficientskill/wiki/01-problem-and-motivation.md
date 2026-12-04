[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Problem and Motivation: Token-Inefficient Skill Optimizers
**In one sentence:** Reflective skill optimizers improve multi-turn agents by revising instructions from rollouts but bloat prompts and trap agents in long error-prone loops, so EfficientSkill uses a two-phase framework — first discover a reliable skill without token penalties, then prune it under an accuracy guard — to cut output tokens by up to 80% while raising accuracy on every benchmark.
## Key points
- Reflective optimizers revise skill instructions from failed and successful rollouts, but accumulating edge-case rules bloats prompts, inflates token use, and pushes agents into long, error-prone loops.
- Multi-turn cost compounds in two ways: output/reasoning tokens cost up to 5x input rates, and because history is re-sent every turn, cumulative input tokens grow quadratically.
- Repeatedly patching instructions for edge cases over-fits prompts, causing hesitant re-inspection loops, unproductive deliberation turns, and cascading execution errors.
- Penalizing tokens from the start of search stalls optimization near starting accuracy, because an agent beginning with a low-accuracy prompt on an unfamiliar environment needs exploratory instructions and diagnostic steps first.
- Post-hoc compressors such as SkillReducer trim static skill instructions (−27% input tokens) without shortening runtime reasoning or actions (+1.7% output), so they miss multi-turn generation cost.
- EfficientSkill's fix is sequential: Phase 1 repairs failed rollouts from minimal seed S0 without length penalties to reach anchor skill A* with target-model validation accuracy A*; Phase 2 warm-starts from A* and minimizes output tokens under a ≥ 0.90 A* validation gate, yielding concise rules plus zero-implementation-prompt-cost workspace utilities (S*).
- Headline result vs unconstrained EVOSKILL on 4 frontier/mid-tier/open-weight models × MATH-500, ALFWorld, SPREADSHEETBENCH: cuts output tokens on 11 of 12 configurations (by up to 80%) while raising mean accuracy on every benchmark, including +14.3 and +17.5 point gains on SPREADSHEETBENCH with Gemini 3.8 Flash and Grok 4.1 Fast.
---
## Abstract: EfficientSkill in brief
**Covers:** chunk lines 9–43 (Abstract)

Reflective skill optimizers improve multi-turn LLM agents by revising instructions from failed and successful rollouts, "yet accumulating edge-case rules bloats prompts, inflates token use, and pushes agents into long, error-prone loops."

EfficientSkill is "a two-step framework that first discovers a reliable skill without token penalties, and then warm-starts accuracy-guarded pruning from that skill to compress instructions, bound agent turns, and offload reusable code into workspace utilities with zero implementation prompt cost."

Evaluated on "four frontier, mid-tier, and open-weight models on MATH-500, ALFWORLD, and SPREADSHEETBENCH," it "cuts output tokens over unconstrained EVOSKILL on 11 of 12 configurations (by up to 80%) while raising mean accuracy on every benchmark, including +14.3 and +17.5 percentage-point gains on SPREADSHEETBENCH with Gemini 3.8 Flash and Grok 4.1 Fast by replacing stalled loops with compact workflows."

"By shrinking both generated tokens and replayed history, EFFICIENTSKILL lowers total token usage and serving cost across every evaluated configuration, with or without full-prefix KV caching."

## Introduction: why accuracy-only skill optimization fails in multi-turn deployments
**Covers:** chunk lines 45–56 and problem bullets (lines 9–28, 30–46)

Coding and tool-use agents organize domain knowledge into modular skill packages pairing natural-language instruction documents with executable workspace scripts and utilities; recent reflective optimizers automate skill authoring by iteratively revising instructions from failed execution traces, "yet optimize almost exclusively for task accuracy."

Optimizing skills for accuracy alone creates two compounding problems:

| Problem | Mechanism (verbatim from chunk) |
|---|---|
| High Output Cost and Quadratic History Growth | "Output and reasoning tokens cost up to 5× input rates and drive up per-turn billing. Moreover, because multi-turn APIs re-send the growing interaction history at every turn, cumulative input tokens grow quadratically (Sayed Ali et al., 2026; Liu, 2026)." |
| Prompt Over-Fitting and Multi-Turn Drift | "Repeatedly patching instructions for edge cases yields over-fitted prompts. Rather than acting decisively, agents fall into hesitant re-inspection loops, unproductive deliberation turns, and cascading execution errors (Laban et al., 2026; Khanal et al., 2026)." |

Prior efficiency approaches and why they fall short (per chunk):

| Approach | Limitation stated in chunk |
|---|---|
| Efficiency methods for prompts (Nayab et al., 2026; Xu et al., 2025; Han et al., 2025) and single-stage cost-regularized optimizers (Zhao et al., 2025; Shah et al., 2026) | "penalize token usage from the start of search. When an agent begins with a low-accuracy prompt on an unfamiliar environment, solving the task first requires exploratory instructions and diagnostic steps; penalizing tokens too early suppresses and stalls optimization near its starting accuracy." |
| Post-hoc compressors such as SkillReducer (Gao et al., 2026) | "trim static skill instructions (−27% input tokens) without shortening the reasoning or actions an agent generates at runtime." |

## The two-phase framework
**Covers:** chunk lines 47–56, Figure 1 caption (lines 61–63)

"We introduce EFFICIENTSKILL (Figure 1, Algorithm 1), a sequential two-phase framework that first discovers a reliable skill (A*) and then learns a token-efficient skill (S*)."

- "From minimal seed S0, Phase 1 repairs failed rollouts without length penalties to establish target-model validation accuracy A*."
- "Phase 2 starts from A* and evolves to minimize output tokens while ensuring that candidate accuracy is only allowed to be slightly below validation accuracy A*." Figure 1 caption states the gate as "≥ 0.90 A* validation gate" with pruning of "episodic output tokens (Eout)".
- Output S* combines "concise rules and zero-body-cost workspace tools."

## Four main findings previewed in this chunk
**Covers:** chunk lines 65–97

| # | Finding | Numbers/sections cited |
|---|---|---|
| 1. Substantial Output Compression (§5.1) | "cuts output tokens on 11 of 12 pairs (38–80% on 9 of 12), while preserving or improving accuracy" across MATH-500, ALFWORLD, SPREADSHEETBENCH | 11/12; 38–80% on 9/12 |
| 2. Acts as Regularization (§5.2) | "Enforcing token efficiency trims bloated rules and ensures skills are generalized. On SPREADSHEETBENCH, it raises held-out accuracy by +14.3 points on Gemini 3.8 Flash and +17.5 points on Grok 4.1 Fast by curbing timeouts and early exits." | +14.3, +17.5 pts |
| 3. Why the Starting Point Matters (§5.3) | "Pruning directly from seed S0 stalls on unfamiliar tasks since it struggles to find the successful trajectories required to learn the skills in the first place." | qualitative claim |
| 4. Lower Serving Cost (§5.4) | "Shorter horizons and offloaded utilities cut billed input tokens by 8–66% and lower serving cost across all 12 pairs (25–67% uncached and 31–75% under full-prefix provider KV caching on 10 of 12)." | 8–66% input; 25–67% uncached; 31–75% cached on 10/12 |
**Covers:** chunk 01-e-fficient-s-kill-learning-skills (Abstract + §1 Introduction + §2 Related Work opening + Figure 1 caption)
