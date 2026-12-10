[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks: PuzzleScript-t30, ARC-AGI-3, MazeBench — and Strategies of Successful Self-Improvers
**In one sentence:** The chunk defines longer-horizon and cross-engine transfer benchmarks (PS-t30, ARC-AGI-3 L1, MazeBench) and reports that only newer model generations self-improve, using human-recognizable self-regulated-learning strategies such as A/B testing, difficulty filtering, and learnability-seeking task selection.
## Key points
- PS-t30 draws 20 longer-horizon game levels (solution length 13–22) from the same base pool as PuzzleScript-t20, evaluated with a 30-turn horizon and 31k token budget to test generalization to longer horizons on a shared engine.
- ARC-AGI-3 (L1) tests transfer to different 2D game engines by evaluating on Level 1 of games in ARC-AGI-3, with a 30-turn horizon and 31k token budget.
- MazeBench is a 3D open world of rooms with obstacle challenges to retrieve gems; the paper draws 16 rooms solvable within 50 turns and evaluates with a 100-turn horizon and 75k token budget, testing longer horizons, 3D navigation via isometric-style ASCII projections, and 3D mechanics.
- Under matched game-rollout budgets, self-organized learning for Claude Opus-5 in the data-free setting achieves comparable performance to a prescribed GEPA optimization loop that hill-climbs on 20 real in-distribution games.
- On PuzzleScript-t20, three newer generations improve over the default-context player baseline: +20% for Claude Opus-5, +10% for GPT 6-Astra, +6% for GLM 5.3 — while older generations show little or no improvement.
- Self-improving models A/B test the same game with and without text artifacts, generate fewer trivial games (short solution lengths, high win rates), and — for Claude Opus-5 and GLM 5.3 — prefer smaller text updates; GPT 6-Astra and GLM 5.3 use more batched updates that improve observed performance on at least one generated game.
- Teacher sessions are scored on 13 subprocesses of Zimmerman's self-regulated learning cycle (forethought, performance, self-reflection) on a 0–3 scale with GPT 6-Astra as judge; models that self-improve score higher across most subprocesses, and most generated games are easy while newer generations spend the most replays (# replays) on low-to-medium win-rate games.
---
## PuzzleScript-t30 (PS-t30)
> "We draw 20 longer-horizon game levels (solution length 13-22) from the same base pool as PuzzleScript-t20, and evaluate with a 30-turn horizon and 31k token-budget. This retains the shared game engine but tests generalization to longer game horizons."

**Covers:** benchmark definition slice (PS-t30)

## ARC-AGI-3 (L1)
> "We test transfer to different 2D game engines by evaluating on Level 1 of games in ARC-AGI-3 [Foundation, 2026] (30-turn horizon, 31k token-budget)."

**Covers:** benchmark definition slice (ARC-AGI-3 L1)

## MazeBench
> "MazeBench is a 3D open world in which an agent navigates rooms with obstacle challenges to retrieve gems [Pappas and Pappas, 2026]. We adopt the benchmark's room-completion criteria, and draw a random set of 16 rooms solvable within 50 turns. We evaluate with a 100-turn horizon and 75k token-budget. This benchmark tests generalization to longer horizons, 3D navigation via isometric-style ASCII projections, and 3D mechanics."

**Covers:** benchmark definition slice (MazeBench)

## What are the strategies of successful self-improvers?
> "For Claude Opus-5, under matched game-rollout budgets, self-organized learning in our data-free setting achieves comparable performance to a prescribed optimization loop (GEPA, [Agrawal et al., 2026]) that hill-climbs on 20 real in-distribution games (Figure 3)."

- This calibrates the scale of expected performance gains with context optimization; the section then asks which agents construct useful learning procedures and tasks, and what strategies they employ.

**Covers:** Section 4 intro + Figures 6–7 captions

## Newer model generations teach themselves better
> "Across model families, the three more recently released and broadly capable generations improve over the default-context player baseline (+20% for Claude Opus-5, +10% for GPT 6-Astra, +6% for GLM 5.3). Critically however, this effect is not evident for all models; older generations show little or no improvement."

- Evaluation results on PuzzleScript-t20 are in Figure 4; the gap indicates a potential trajectory where self-organized self-learning is increasingly evident in successive model generations.

**Covers:** Section 4.1

## LLMs follow recognizable self-improvement strategies
Quantifiable gameplay and update behaviors (Figure 5):

> "Models that self-improve frequently test the same game with and without text artifacts to directly measure player performance differences (A/B testing). These models also generate fewer trivial games (both short solution lengths and high win-rates), corroborated by histograms over solution lengths of generated games (Figure 17)."

> "Claude Opus-5 and GLM 5.3 exhibit a preference for smaller text updates. GPT 6-Astra and GLM 5.3 exhibit more batched updates that improve observed performance on at least one generated game, versus their older generations."

Figure 8 example (Claude Opus-5 teacher session): the teacher "writes a random level generator and BFS solver to filter generated games for difficulty and employs A/B testing to identify where its optimized text artifacts are useful" (task-strategies), and "designs an adversarial game to test its advice and runs validation tests across earlier games to identify regressions" (learning goal orientation), including the "never idle" advice revision distinguishing intentional timing waits from idling.

Alignment to Self-Regulated Learning:

> "We functionally adapt this framework into a behavioral rubric for scoring the occurrence and quality of 13 subprocesses on a 0-3 scale, treating the teacher-player system as the unit of analysis. We use GPT 6-Astra as a judge."

- Framework is Zimmerman's cyclical phases model [Zimmerman, 2002]: forethought (goal setting and planning), performance (executing strategies and self-monitoring), self-reflection (evaluating performance and guiding subsequent learning).
- "Models that effectively self-improve show higher SRL alignment (Figure 6)"; scores for different teacher sessions of the same model align, indicating stable behavior across runs (Appendix D.2).
- Figure 9: context optimized under the canonical Gameplay (PS-t20) setting improves over the unoptimized baseline on 20- and 30-turn PuzzleScript horizons, with gains transferring to ARC-AGI-L1 and MazeBench; teacher toolsets compared are Read/Write, plus Bash, plus PuzzleScript-Gameplay tools, with ±1 SD error bars over three teacher seeds.

**Covers:** Section 4.2 through Figure 9 caption
