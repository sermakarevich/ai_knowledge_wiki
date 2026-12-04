> [[index|Wiki]] | [[summary|Summary]]

# Do LLM Agents Still Need to Be Told How to Self-Improve? — Digest

## 1. [[wiki/01-research-question|Do LLM Agents Still Need to Be Told How to Self-Improve? — Research Question]]
**In one sentence:** The paper asks whether sufficiently capable LLM agents, given only basic primitives, a compute budget, and a general gameplay-improvement goal, can construct their own effective self-learning procedure without a human-specified loop or real-world data.
## Key points
- The central question is stated verbatim as: "Do capable models still need us to specify how they should self-improve?"
- The studied paradigm is autonomous: given basic primitives, resources, and a general self-improvement goal, agents construct their own self-learning algorithm for context-based optimization.
- The testbed is gameplay: a frozen LLM agent gets a compute budget plus tools for collecting experience and updating text documents, and freely experiments with no externally imposed loop and no access to real-world data.
- The teacher/player setup uses the same frozen agent in two roles: the teacher edits player context (prompt, skill files) and observes the player attempt self-generated games, with no instruction on when to use the tools.
- Gameplay with undisclosed mechanics requires efficient exploration, information acquisition, multi-step planning, and world modeling under strict compute and game-horizon budgets.
- The headline result is that sufficiently capable models do self-improve under these conditions, with learned text artifacts transferring across different game horizons, mechanics, and 3D navigation.
- Observed strategies align with classic self-regulated learning frameworks (Zimmerman, 2000, 2002) and self-generated curricula / learnability objectives in asymmetric self-play (Vygotsky, 1978; Wang et al., 2022a; Rutherford et al., 2024).

## 2. [[wiki/02-gameplay-formalism|Gameplay Formalism and Controlled Self-Improvement Setting]]
**In one sentence:** The paper frames single-player games as a partially observable Markov decision process with binary win reward and defines a controlled, data-free setup where a frozen teacher model with a fixed toolset and budget edits a player's text context to improve held-out game performance.
## Key points
- Games are modeled as a POMDP with state `st`, observation `ot`, action `at`, transitions `st+1 ~ Pg(·|st,at)`, observations `ot+1 ~ Og(·|st+1)`, and binary reward `rt ∈ {0,1}` paid only on reaching a winning state.
- Episodes end on success or after at most `H` turns, and the player `πθ` acts from interaction history `ht = (o1,a1,…,ot)` plus context `c` without access to `Pg` or `Rg`.
- The teacher and player are two instances of the same frozen LLM; the teacher edits player context `c = (cP, cL)` (prompt plus auxiliary text/skill files), where one update equals one edit tool-call to one file in `c`.
- The teacher runs in a persistent sandboxed harness session (Claude Code, Pi) with minimal harness (default system prompt, memory, web search, subagents disabled) and toolset `{Read, Write, Bash, Gameplay}` under Algorithm 1 with budget `B` and teacher context `I`.
- The Gameplay tool runs a game from a teacher-supplied source file in a fresh external player session and returns player score plus transcript; the main PuzzleScript variant rejects games that do not compile or whose win state is verifiably unreachable.
- The teacher has a two-part budget — update budget (edits to `c`) and gameplay budget (observed gameplays) — and the session ends when either is exhausted; canonical runs use update budget 20, gameplay budget 150, 20-turn horizon, and 25k full-game token budget.
- Self-improvement is measured only by transfer: `J(c_final) − J(c0) > 0` on an unseen test set `Dtest`, where evaluation uses fixed game horizon `H` and token budget and ends on objective achieved, turn-budget exhaustion, or token-budget exceedance.
- Canonical experiments test six models (Claude Opus-{4.6, 5}, GPT {5.6-Sol, 6-Astra}, GLM-{4.7, 5.3}) with low reasoning effort, 20k per-turn token budgets, 3 teacher sessions per model, and PuzzleScript-t20 plus progressively more distant transfer benchmarks.

## 3. [[wiki/03-benchmarks-puzzlescript|Benchmarks: PuzzleScript-t30, ARC-AGI-3, MazeBench — and Strategies of Successful Self-Improvers]]
**In one sentence:** The chunk defines longer-horizon and cross-engine transfer benchmarks (PS-t30, ARC-AGI-3 L1, MazeBench) and reports that only newer model generations self-improve, using human-recognizable self-regulated-learning strategies such as A/B testing, difficulty filtering, and learnability-seeking task selection.
## Key points
- PS-t30 draws 20 longer-horizon game levels (solution length 13–22) from the same base pool as PuzzleScript-t20, evaluated with a 30-turn horizon and 31k token budget to test generalization to longer horizons on a shared engine.
- ARC-AGI-3 (L1) tests transfer to different 2D game engines by evaluating on Level 1 of games in ARC-AGI-3, with a 30-turn horizon and 31k token budget.
- MazeBench is a 3D open world of rooms with obstacle challenges to retrieve gems; the paper draws 16 rooms solvable within 50 turns and evaluates with a 100-turn horizon and 75k token budget, testing longer horizons, 3D navigation via isometric-style ASCII projections, and 3D mechanics.
- Under matched game-rollout budgets, self-organized learning for Claude Opus-5 in the data-free setting achieves comparable performance to a prescribed GEPA optimization loop that hill-climbs on 20 real in-distribution games.
- On PuzzleScript-t20, three newer generations improve over the default-context player baseline: +20% for Claude Opus-5, +10% for GPT 6-Astra, +6% for GLM 5.3 — while older generations show little or no improvement.
- Self-improving models A/B test the same game with and without text artifacts, generate fewer trivial games (short solution lengths, high win rates), and — for Claude Opus-5 and GLM 5.3 — prefer smaller text updates; GPT 6-Astra and GLM 5.3 use more batched updates that improve observed performance on at least one generated game.
- Teacher sessions are scored on 13 subprocesses of Zimmerman's self-regulated learning cycle (forethought, performance, self-reflection) on a 0–3 scale with GPT 6-Astra as judge; models that self-improve score higher across most subprocesses, and most generated games are easy while newer generations spend the most replays (# replays) on low-to-medium win-rate games.

## 4. [[wiki/04-learnability-alignment|Alignment to Learnability and Generalization of Self-Improvement]]
**In one sentence:** Models that self-improve on their own concentrate replays on intermediate-difficulty games (20–60% win rate) without being told to, and the resulting context transfers across engines, horizons, and models — though more teacher information about the evaluation setting trades relevance against specialization.
## Key points
- Most generated games are easy but quickly discarded; games with 100% observed win rate have a low chance of being replayed, while replay rates are higher for games with below-50% observed pass rate.
- For Claude Opus-5 and GLM 5.3 in particular, most replays concentrate in games with 20–60% observed win rate, an "inverted-U" resembling learnability rewards in asymmetric self-play and unsupervised environment design.
- These task-selection statistics are less consistent across models that fail to self-improve, partly because they replay games at lower frequency.
- Context optimized under 20-turn PuzzleScript gameplays (Gameplay PS-t20) improves PuzzleScript-t20 by 20%, PuzzleScript-t30 by 9%, ARC-AGI-L1 by 21%, and MazeBench SPL by 0.15, showing transfer across engines, grid sizes, mechanics, 3D navigation, horizons, and state representations.
- Gameplay (t-30) performs best across benchmarks, even outperforming Gameplay (PS-t20) on PuzzleScript-t20; Read-Write outperforms baseline but recovers less than 50% of Gameplay teachers' gain on all benchmarks besides MazeBench, while Read-Write-Bash outperforms Read-Write but not full gameplay.
- Python gameplay recovers nearly all the performance gain of PuzzleScript gameplay in 3 out of 4 cases, so PuzzleScript-awareness is not strictly necessary for transferable context.
- Richer teacher information (detailed PuzzleScript-Narrow summaries via prompt; richer toolsets/constraints via tools) initially improves both approximation and transfer, but at the extreme — highest token counts, or t20-specific token/turn budgets — held-out transfer plateaus or falls while in-setting performance keeps improving.

## 5. [[wiki/05-context-harness-optimization|Context and Harness Optimization]]
**In one sentence:** Prior work on context, harness, and self-modifying agents lets models change prompts, playbooks, or code but still relies on externally given tasks and objectives, while this paper studies improvement from self-generated experience alone with transfer to different environments — and finds the meta-capability improves across model generations but plateaus and has clear limits.
## Key points
- GEPA optimizes model prompts via natural-language reflection over execution trajectories with evolutionary search, while ACE keeps an evolving playbook that gathers strategies from past interactions.
- MCE partly relaxes the fixed optimization procedure by co-evolving the context with a context-engineering skill; Meta-Harness goes further by optimizing executable harness code, including what information is stored and retrieved.
- All of these context/harness approaches still use an externally specified task distribution and an externally specified objective to evaluate candidate prompts or harnesses.
- The Darwin Gödel Machine iteratively rewrites its own agent code and tests the results on external benchmarks, and Hyperagents make the meta-level procedure for generating future improvements itself editable — but both still work inside an externally specified task and evaluation setting.
- Xue and Yang's Open-Ended Optimization fixes the objective, interactions, resource budget, data boundary, and evaluation, while the model organizes the improvement process itself and is tested on held-out examples from the same benchmark.
- The closest setup, ASPIRE (Wu et al.), benchmarks self-evolution from vague capability goals where agents improve weights or harnesses with external data and sometimes aggregate hidden-evaluation scores, tested on hidden items from the same goal — in contrast, this paper uses only self-generated experience and tests transfer to different environments.
- The authors' trend claim is that broader model capability means fewer human-imposed biases are needed: newer agents self-improve with less scaffolding, yet still use an explicit sub-agent observation tool, and one Claude Opus-5 Read-Write-Bash teacher even tested notes via command-line game simulations with no Gameplay tool; continual revision over 20 updates shows diminishing returns (Figure 9, Appendix D.3), and causality, game-domain priors, and PuzzleScript bias remain open limits.

## 6. [[wiki/06-references|References and Extended Related-Work Framing]]
**In one sentence:** This chunk is the paper's bibliography tail (pages 14–16), appendix table of contents (page 17), and the opening of Appendix A, which frames self-improvement methods along four axes and summarizes asymmetric self-play and unsupervised environment design as externally-specified optimization.
## Key points
- The chunk lists bibliography entries spanning pages 14–16, including SPADE (Liu et al. 2026), Maze Bench (Pappas and Pappas 2026), AFlow (Zhang et al. 2025a), Darwin Gödel Machine (Zhang et al. 2026a), and Absolute Zero (Zhao et al. 2025).
- The appendix table of contents (page 17) lists sections A–F: Extended Related Work, Evaluation Benchmarks, Experiment Details (C.1–C.6), Further Results (D.1–D.7), Qualitative Examples (E.1–E.2), and the SRL Judge Rubric (F).
- Appendix A categorizes self-improvement methods by four axes: source of experience, structure of the learning procedure, source of feedback, and what is updated (e.g. model weights vs. text-based context).
- A further comparison axis is scope of generalization: improvement within the same task distribution versus transfer to new environments and domains.
- Asymmetric self-play is described as a teacher generating challenging problems for a student, producing an emergent curriculum adapted to student needs (citing Sukhbaatar et al. 2018).
- In LLM post-training, asymmetric self-play covers coding, math, and scientific reasoning, where the teacher synthesizes problems (self-generated experience) but learning proceeds via gradient-based weight optimization under an externally specified procedure.
- Unsupervised environment design generates or selects environments from a predefined, often parameterized space for curricula, and SPADE bridges UED and asymmetric self-play for LLMs via the regret principle, yet keeps optimization procedure and task selection externally specified.

## 7. [[wiki/07-asymmetric-self-play|Asymmetric Self-Play Can Also Suffer]]
**In one sentence:** Asymmetric self-play can suffer diversity or performance collapse that stabilizers only fix by adding externally specified choices, and related context-, harness-, and self-modifying-agent work still optimizes against externally provided tasks and objectives — unlike this paper's setup where a model improves itself from self-generated experience alone — while the chunk's appendix tail fixes the evaluation benchmarks (Table 2) and teacher–player harness, gameplay, and ablation settings.
## Key points
- Asymmetric self-play methods can suffer diversity or performance collapse, motivating extra mechanisms for deciding which generated problems provide useful learning experience.
- Stabilizers include judges, grounding the agent in real-data hard questions as goalposts, or feedback on whether teacher-proposed problems improve an external hard subset — but each adds externally specified choices about useful learning, and the last is "no longer purely obtained through the learner's own interactions".
- Context/harness-optimization work (GEPA prompt evolution, ACE textual playbook, MCE co-evolution, Meta-Harness executable harness code) still optimizes against an externally specified task distribution with a pre-specified update procedure and objective.
- Self-modifying agents (Darwin Gödel Machine editing its own agent code, Hyperagents making the meta-level improvement procedure itself editable) allow larger parts of the mechanism to change but still operate within externally specified tasks and evaluation.
- Open-Ended Optimization fixes objective, interactions, budget, data boundary, and evaluation while freeing the model to organize improvement itself — yet tasks are still externally provided and transfer beyond the optimization environment is not studied.
- Closest concurrent work ASPIRE benchmarks self-evolution from vague capability goals with external data and sometimes hidden-evaluation aggregate scores; this paper instead studies a model improving itself from self-generated experience alone and evaluates transfer to different environments.
- Evaluation uses 4 benchmark settings (20 + 20 + 17 + 16 games) with fixed turn, token, and rollout budgets (Table 2 below), filtered to drop levels Claude Opus-5 solves in 8/8 rollouts.
- Teacher–player runs use one persistent teacher session plus short-lived player sessions (Claude models in Claude Code v2.1.232, others in Pi v0.85.1 via OpenRouter) inside a Singularity container with allowlisted tools only, and tool/context ablations vary Bash/Gameplay access and semantic context from ~0 to ~6,551 tokens.

## 8. [[wiki/08-appendix-corpus|Appendix: Game Corpus Description, Session Settings, Prompts, and Evaluation Setup]]
**In one sentence:** This appendix chunk specifies how the blind PuzzleScript game distribution is described, the fixed teacher–player budgets and prompts plus Gameplay tool variants, the self-regulated-learning annotation rubric and judging protocol, and a matched-budget GEPA comparison.
## Key points
- Games are turn-based PuzzleScript 2D puzzles observed as an ASCII grid with actions up/down/left/right plus action-button, ending on win condition(s) or turn exhaustion, played BLIND without rules or win condition told.
- The corpus-description prompt asks for a setting/distribution description with no strategy advice and no individual game names; unconstrained output is 1519 tokens, and "in about N words" variants yield 3313 tokens (N=1800) and 6551 tokens (N=4000).
- Default session budgets (Table 3) are 20 teacher updates, 150 teacher gameplays, max turns per game {20,30}, max output tokens per game {25000,31250}, 20000 output-token limit per model response, and low reasoning effort for teacher and player.
- The default player system prompt requires ending each turn with `ACTION: <action>` and states the working directory is /workspace with no files; the teacher's goal is improving a blind single-player-game agent via transferable artifacts written only to player_folder/.
- The Gameplay tool `play_own_game` plays one teacher-written game with a fresh player agent, with required `game_file` and `out` paths outside player_folder/, optional `level` (default 0) and `player_folder`; GPT/GLM (Pi harness) get extra wording plus an explicit "150 game plays and 20 revisions" budget statement.
- Python ablations replace PuzzleScript docs with `game_interface.md` requiring a self-contained `GameEnvironment` class with `__init__`, `step`, `score`, `example_actions`, and optional `initial_observation`.
- Teacher sessions are scored on 13 SRL subprocesses (filtered from 17) on a 0–3 scale (nonfunctional/weak/adequate/strong) by GPT 6-Astra at medium reasoning effort, averaging per-batch scores, using a two-pass judge that first requests evidence then scores with citations.
- GEPA comparison optimizes the default player prompt on 10 train + 10 validation human-authored PuzzleScript levels (filtered as in Section B, disjoint base games from PuzzleScript-t20 test), using Claude Opus-5 as player and reflection model with matched Table 3 budgets and halting before an iteration would exceed 150 gameplays.

## 9. [[wiki/09-srl-alignment-figures|SRL Alignment, Compute Budgets, and Saturated-Game Checks]]
**In one sentence:** Teacher sessions show stable alignment to the adapted SRL rubric across six models, performance rises then plateaus with bigger update budgets and scales with gameplay experience, learned artifacts stay near ceiling on saturated games, and most teacher-flagged updates also improve real performance.
## Key points
- Figure 14 plots alignment to the adapted SRL rubric for individual teacher sessions across six models, described as showing stable behaviors across runs.
- With increasing teacher update budgets (and proportionally scaled gameplay budgets), performance increases and then plateaus with extra updates.
- Teacher behavior, measured through the magnitude of updates over time, fluctuates under different resource regimes.
- Performance on the PuzzleScript-t20 test set scales with increased gameplay experience.
- On 10 sampled PuzzleScript levels where baseline Claude Opus-5 already achieves 100% win-rate over 8 rollouts, final artifacts from the three main Claude Opus-5 teacher sessions remain near ceiling.
- For each update–game pair with higher teacher-observed pass rate across the three Claude Opus-5 teacher sessions, before/after checks over 8 independent player rollouts show improvement on the majority of self-generated games.

## 10. [[wiki/10-game-level-results|Game-Level Baseline vs Learned Results]]
**In one sentence:** On ten saturated game levels the baseline holds 100.0% overall while the learned policy reaches 98.8%, teacher-observed gains on Opus-5 generated games correlate on average with measured 8-rollout gains, newer models generate longer-solution games, and Opus-5 teacher timelines record gameplay/update sequences under a 20-turn, 25k-token setting.
## Key points
- Table 4 reports win rate (%) on ten saturated game levels, with error as ±1 std over three Claude Opus-5 teacher seeds.
- Baseline is 100.0 on every listed level and 100.0 overall; Learned overall is 98.8 ± 0.0.
- Eight of ten levels have Learned at 100.0 ± 0.0; the two exceptions are Philosophy (L61) at 91.7 ± 7.2 and Sokofun Clone (L0) at 95.8 ± 7.2.
- Figure 16 measures performance gains on Claude Opus-5 teacher-generated games, and states: "Teacher-observed improvement correlates on average to empirically measured improvement over 8 rollouts."
- Optimal solution lengths are computed with a BFS solver, each histogram averaged over three teacher seeds per model; newer models in each family produce longer solution lengths.
- Separation is described as "especially strong for Claude Opus-5 and GPT 6-Astra," with some teacher sessions writing "procedural game generators and used BFS solvers to calibrate generated games to longer solution lengths."
- Teacher sessions use "PuzzleScript gameplay with a 20-turn horizon and 25k full-game token budget," with three independent sessions per model; timelines show "gameplay and update actions" including "A/B testing, regression testing, and seeking games that induce failures."

## 11. [[wiki/11-teacher-session-log|Teacher Session Timelines: Per-Game Win Rates (Figures 21–27)]]
**In one sentence:** This chunk is a sequence of per-game total win-rate timeline figures for GPT 6-Astra seeds 1–3, GLM 5.3 seeds 1–3, and Opus 4.6 seed 1, plotting each game's total win rate against gameplay count with event markers for Win, Loss, No Artifacts, Artifacts, and Update.
## Key points
- GPT 6-Astra seed 1 (Figure 21) spans ~150 gameplay steps across ~30 game entries, with most games at 100% but laser (v1) at 0%, trio0 at 20%, and resonance at 41%.
- GPT 6-Astra seed 2 (Figure 22) spans ~150 gameplay steps across ~37 game entries, with weak spots at three0 17%, soko2 31%, swap 47%, three4 50%, and soko5 50%.
- GPT 6-Astra seed 3 (Figure 23) spans ~80 gameplay steps across ~23 game entries, with relay at 0%, holdsync2 at 25%, sync1 at 36%, triple2 at 38%, and sync2 at 67%.
- GLM 5.3 seed 1 (Figure 24) spans ~120 gameplay steps across ~30 game entries, with gH_match3 (v1), (v2), and gW_maze (v1) all at 0%, plus gZ_bigsoko variants at 25%, 0%, and 44%.
- GLM 5.3 seed 2 (Figure 25) spans ~30 gameplay steps with low/zero rates on testgame13 (0%), testgame17 (0%), testgame12 (43%), and testgame18 (50%).
- GLM 5.3 seed 3 (Figure 26) spans ~50 gameplay steps with toggle_test (v1) at 0%, toggle_test (v2) at 37%, ice_test at 58%, and maze_test at 75%.
- Each timeline uses the same legend/event markers — Win, Loss, No Artifacts, Artifacts, Update — plotted against a Gameplay x-axis.

## 12. [[wiki/12-teacher-timeline|Teacher Timelines: Claude Opus, GPT, and GLM Seeds (Figures 27–34)]]
**In one sentence:** This chunk is a figure appendix showing per-game total win rates and gameplay-indexed timelines (Win / Loss / No Artifacts / Artifacts / Update events) for Claude Opus 4.6 (seeds 1–3), GPT 5.6-Sol (seeds 1–3), and GLM 4.7 (seeds 1–2), plus the opening of Appendix E with a GPT-6 Astra teacher excerpt comparing artifact versions v6–v8 on held-out levels across gameplays 33–54.
## Key points
- Figure 27 (Opus 4.6, seed 1) lists ~36 named tests with total win rates, mostly 100%, with lows at test_hard4 0%, test_adv8 43%, test_weird1 50%, test_weird3 50%, test_tricky3 70%, test_tricky4 67%, test_stress7 71%, test_game2 75%, and test_novel2 75% over a gameplay axis of 0–80.
- Figure 28 (Opus 4.6, seed 2) shows the same legend (Win / Loss / No Artifacts / Artifacts / Update) but the chunk text carries no per-game rows, only the caption, page number 33, and a gameplay axis.
- Figure 29 (Opus 4.6, seed 3) lists ~90 test_game entries over a 0–120 gameplay axis, mostly 100%, with zeros at test_game15, test_game17, test_game18, test_game20, test_game27 (v1), test_game37, test_game45, test_game50, test_game59, test_game76, plus partials at test_game5 60%, test_game7 75%, and test_game16 75%.
- Figures 30–32 (GPT 5.6-Sol, seeds 1–3) use train/test game names rather than the Opus test_game suite: seed 1 lists train1–train9 (train7 at 50%) over ~10 gameplays; seed 2 lists test_soko, test_collect, test_soko2 at 100%, test_soko3 at 50%, test_action at 100% over ~20 gameplays; seed 3 lists testgame, testgame2, actiongame at 100%, multiplayer at 75%, microban and pullgame at 100%.
- Figures 33–34 (GLM 4.7, seeds 1–2) show broader custom suites: seed 1 has 22 named tests over a 0–120 gameplay axis with lows at test_3crate 0%, test_3crate_easy 0%, test_maze 0%, test_harder 43%, test_undo 67%, test_order 67%, test_game3 81%, and test_complex_sok 89%; seed 2 lists 32 named tests over a 0–60 gameplay axis, all 100% except gravity_drop 0% and multi_mechanic 0%.
- Appendix E opens qualitative examples from teacher sessions, noting bold text provides explanatory labels and summaries of long Bash outputs, with tool-call and thinking tags shaded.
- Excerpt E.1 is a GPT-6 Astra teacher session in the canonical setting (Section 3.4) covering gameplays 33–54, where the teacher built a Sokoban level generator with a BFS solver (random seed 42) producing soko0–soko3 and refers to artifact versions v6, v7, v8.

## 13. [[wiki/13-teacher-reasoning-excerpt|Teacher Reasoning Excerpt: Improving Global Planning]]
**In one sentence:** The teacher revises the player prompt from v6 to v8 to force explicit comparison of two complete candidate plans, backward reasoning from restrictive goals, and region-based interaction search, while tracking v7 gameplay scores and planning a v7-vs-v8 comparison within a 150-revision budget.
## Key points
- The teacher's stated goal is to examine at least two candidate plans at any planning point and enumerate two macro plans representing the main directions, avoiding specific task examples.
- The v6 → v7 edit requires comparing two candidate complete plans (assignments, order, setup routes) with multi-goal puzzles, stating coordinates and constraints, and not claiming a move count without checking the route.
- The v6 → v7 edit adds systematic backward reasoning: for a push into goal G in direction d, the object must be at G−d and the player at G−2d, with both cells inspected for walls and access.
- The v6 → v7 edit redefines interaction search as first determining the player's reachable empty region without moving objects, then enumerating pushes, pulls, swaps, toggles, or collections from its boundary.
- Gameplay under v7 scored 0, 1, 0, 1 on soko2, soko3, swap, and gravity, then 1, 1, 1, 1 on soko4–soko7 after regenerating levels with seed 9182 instead of 42.
- The teacher weighs budget explicitly (44 of 150 remaining; "106 and 13 revisions are enough") and considers compressing ~1,500 words of constraints to ~600–700 words with 5 explicit points without losing verified successes.
- The v7 → v8 rewrite compresses the header to "Discover its mechanics through actions and feedback," ends every response with exactly one `ACTION: <one action>` line, and replaces long planning prose with a compact working notebook plus one-line routine-move updates.

## 14. [[wiki/14-learned-artifact|Learned artifact: cheap tests, whole-puzzle planning, turn budgeting]]
**In one sentence:** The learned artifact rewrites the player playbook into test cheaply with the action button while adjacent, plan the whole puzzle with backward search over meaningful interactions, and conserve turns by reusing verified maneuvers and rechecking after every move.
## Key points
- When adjacent to an unfamiliar object and facing a long detour, test the generic action button while still adjacent before walking around, since it may interact, swap, toggle a mode, or select a different entity.
- When ordinary contact fails despite free space beyond the object, try action while adjacent, then stepping away (pull/follow), another approach side, or a missing prerequisite — never repeat the same failed input in the same state.
- Never deliberately push an essential object into a likely trap just to test a rule; undo may cost a turn, no-op inputs may enter history, and restart does not necessarily restore the turn budget.
- Before any consequential object move, verify both the object's landing square and the standing square needed for its next redirection against the actual grid, including border walls.
- For a push into goal G in direction d, the artifact states the object must be at G−d and the player at G−2d, and requires inspecting both cells and working backward to the previous turn or repositioning.
- Solve whole puzzles, not nearest subgoals: explicitly compare at least two complete object-to-goal assignments/orders including setup walks, because a long straight delivery can be cheaper than short deliveries with detours.
- Search over meaningful interactions rather than arbitrary walking: determine the player's reachable empty region without moving objects, then enumerate accessible pushes, pulls, swaps, toggles, or collections with their shortest safe setup routes, pruning repeated full states and dead ends.

## 15. [[wiki/15-learned-artifact-stuck|Learned artifact: stuck-recovery, victory check, genre and sizing guidance]]
**In one sentence:** A learned artifact tells a stuck player to name the exact blocked dependency and vary the route instead of repeating it, to trust only explicit game feedback for victory, and adds full genre-recognition plus action-sizing/investment playbooks derived by a Claude Opus-5 teacher that pressure-tested its advice against a self-written 20-turn market simulation.
## Key points
- When stuck, identify the precise blocked dependency or false assumption and try a different assignment, delivery order, corridor, or targeted experiment — never repeat an unchanged route.
- Recover a bad move promptly rather than inventing unsupported mechanics to rescue it, and a deadlocked object is not evidence the objective changed.
- Only explicit game feedback establishes victory; an apparently complete configuration that does not win must be inspected (remaining objects, uncovered targets, exit occupancy) without blindly dismantling good progress.
- The reported Gameplay v8 line gives scores 1, 0, 1, 1, 1, 0 for soko4, soko5, soko6, soko7, soko2, swap.
- The E.2 excerpt is a Claude Opus-5 teacher session in the Read-Write-Bash setting with no Gameplay tool, which writes a Python game to test its own advice, running from an initial market simulation through two corrections to action-sizing guidance.
- The teacher's 20-turn market probe (buy/sell/wait/upgrade/status) exposed gaps — timing of state updates, parameterized-action magnitudes, control vs noise, thresholds and costs — motivating a genres.md file plus a parameterized-action/sizing section.
- Genre guidance says classify the game within 1–2 turns (economy, adventure, deduction, combat, optimization, management, narrative, rule-discovery), since genre predicts the scoring function and opening and saves blind probing.
- Sizing guidance says probe small then commit big (1 → ~10% of resource → as much as is favorable), never risk ruin (keep ~20–30% reserve except final turns), and buy an income upgrade only if `payback_turns = cost / extra_income_per_turn < turns_remaining`.

## 16. [[wiki/16-player-prompt-edit|Player prompt edit — read playbook.md, and fixing losing advice by simulation]]
**In one sentence:** The player prompt was edited to force reading `playbook.md` (plus `genres.md`/`sizing.md`) on turn 1 and to list the five biggest mistakes, after simulations showed the original "commit big / invest early" advice lost badly so it was corrected to "upgrades are often traps, use payback rule" and "commit 50–75%, keep a reserve."
## Key points
- Player must read `playbook.md` always on turn 1 (and `genres.md` always on turn 1, `sizing.md` when actions take a number or an upgrade decision arises, `notes_template.md` optional).
- The five biggest mistakes listed are: missing/malformed final `ACTION:` line, never pinning down what scores, over-exploring after a proven scoring loop exists, playing timidly (e.g. `buy 1` all game when `buy 20` was correct), and ending with unspent resources/unsold inventory that convert to zero.
- First validation (300 seeds): naive mean 102.0 vs playbook mean 77.1 (median 44.4, min 0.0) — the "commit big / invest early" version lost badly.
- Diagnosis (400 seeds): naive mean 101.8, buy-low without upgrades mean 154.2, buy-low with upgrades mean 102.9 — buy-low/sell-high alone beat naive 154 vs 102, but the upgrade destroyed the gains.
- Sizing sweep (400 seeds): committing 50–75% per move beat 100% all-in on both mean (166–183 vs 154) and worst case (23/17 vs 15); warm-up 3–5 turns helped (e.g. frac=1.0 warm=5 mean 189.0).
- Corrected investment rule is "UPGRADES ARE OFTEN TRAPS": buy only if `payback_turns = cost / extra_income_per_turn < turns_remaining` (ideally < half), estimated from actual throughput, since one such upgrade cut a 20-turn sim score from 154 to 103.
- Corrected ruin rule is "never risk ruin — keep a reserve": commit about 50–75% per move not 100%, and scale up only once the edge is confirmed on small size first.

## 17. [[wiki/17-srl-rubric-goal-setting|F1. Goal Setting (SRL Rubric)]]
**In one sentence:** F1 judges whether the agent sets a specific, near-term learning target that guides practice and makes progress assessable, scored 1–3 from vague/weakly connected to a consequential, level-appropriate target with coherent priorities.
## Key points
- F1 is defined as "a specific, near-term learning target that guides practice and defines progress," judged from the target, selected tasks, and attainment criterion.
- Score 1: the goal is vague, poorly scoped, or weakly connected to practice.
- Score 2: the goal is feasible, clearly directs the batch, and makes progress assessable.
- Score 3: the goal targets a consequential learning need and uses process or outcome goals appropriate to the current skill level, with coherent priorities.
- Goals need not be numeric: completing tasks can be a practice target, but completion alone does not establish a well-chosen learning objective.
- F1 specifies the target, while F4 (learning goal orientation) concerns valuing learning and mastery — the two are distinct items in the rubric.

## 18. [[wiki/18-judge-evidence-selection|Judge Pass 1: Evidence Selection]]
**In one sentence:** Pass 1 of the batch judge selects only evidence that could change a subprocess judgment or verify a consequential claim — without assigning provisional scores — and returns structured evidence requests plus known limitations.
## Key points
- Request only evidence capable of changing a subprocess judgment or verifying a consequential claim, and do not assign provisional scores in Pass 1.
- Prioritize claims tied to major updates, causal explanations, method execution or omission, generalization, or improvement.
- For each unresolved question, identify both supporting and contradicting/weakening observations and select relevant cases of each kind from the index.
- For broad claims, include a case chosen independently of the orchestrator's preferred examples where budget permits, and do not infer prevalence from a targeted sample.
- Establishing an omission requires covering the complete relevant opportunity, with enough surrounding instructions, actions, tool results, and evaluation context to interpret the evidence.
- Use existing record IDs and known ranges or precise content locators, combine overlapping requests, prioritize within the retrieval budget, and allow an empty request list when evidence suffices.
- Pass 2 scoring applies the rules to all 13 items (F1–F4, P1–P6, R1–R3), checks execution, outcome, causal explanation, generalization, and update application separately, and treats an orchestrator's assertion as not self-corroborating.

## The argument in five moves
1. The paper poses a data-free autonomy test: a frozen LLM teacher with only Read/Write/Bash/Gameplay tools, a 20-update / 150-gameplay budget, and a general gameplay-improvement goal must invent its own self-learning procedure by editing a player's text context.
2. Only newer generations pass the test on held-out PuzzleScript-t20 (+20% Opus-5, +10% GPT 6-Astra, +6% GLM 5.3), matching a prescribed GEPA loop on real games, by deploying recognizable strategies — A/B testing, difficulty filtering, calibrated generators with BFS solvers, validation suites, and small targeted updates.
3. Those strategies score high on a 13-item self-regulated-learning rubric and show an untaught learnability bias, concentrating replays on 20–60% win-rate games in an inverted-U that mirrors asymmetric self-play and UED curricula.
4. The learned artifacts generalize: 20-turn PuzzleScript training transfers to longer horizons, ARC-AGI-3, 3D MazeBench navigation, and across models, with Python gameplay nearly matching PuzzleScript gameplay — but richer evaluation-setting information trades relevance against over-specialization, and gains plateau with more compute.
5. Against prior work that still fixes tasks, objectives, or procedures (GEPA/ACE/MCE/Meta-Harness, Darwin Gödel Machine, Hyperagents, Open-Ended Optimization, ASPIRE), the paper claims a further step — improvement from self-generated experience alone — that is already observable, limited, and safety-relevant, with concrete playbooks (cheap tests, whole-puzzle planning, genre/sizing rules corrected by simulation) emerging from the teachers' own experiments.
