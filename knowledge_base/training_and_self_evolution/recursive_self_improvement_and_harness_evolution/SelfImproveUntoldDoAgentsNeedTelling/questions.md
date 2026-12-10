---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Do LLM Agents Still Need to Be Told How to Self-Improve?

### Q1. What is the paper's central question and its autonomous self-improvement test?

> [!tip]- Answer
> The verbatim question is "Do capable models still need us to specify how they should self-improve?", tested by giving a frozen LLM only basic primitives, a compute budget, and a general gameplay-improvement goal with no human-specified loop and no real-world data. The same frozen model plays two roles — a teacher that edits player context (prompt plus skill files) and a player that attempts self-generated games — under strict game-horizon and token budgets. The headline result is that sufficiently capable models do self-improve, with learned text artifacts transferring across horizons, mechanics, and 3D navigation. See [[wiki/01-research-question|Do LLM Agents Still Need to Be Told How to Self-Improve? — Research Question]].

### Q2. How are games formalized and how is self-improvement measured without real data?

> [!tip]- Answer
> Single-player games are modeled as a POMDP with state `st`, observation `ot`, action `at`, engine dynamics `Pg`, observation distribution `Og`, and binary win-only reward, with episodes ending on success or after at most `H` turns and the player acting from history plus context `c` with no access to the dynamics. The teacher runs a persistent sandboxed session with toolset `{Read, Write, Bash, Gameplay}` under a two-part budget — canonical 20 context updates plus 150 observed gameplays at 20-turn horizon and 25k full-game tokens — where one update equals one edit tool-call to one file. Improvement counts only as transfer, `J(c_final) − J(c0) > 0`, on an unseen test set, across six tested models with three teacher sessions each. See [[wiki/02-gameplay-formalism|Gameplay Formalism and Controlled Self-Improvement Setting]].

### Q3. What benchmarks test transfer, and which models actually self-improve?

> [!tip]- Answer
> PS-t30 tests longer horizons (20 levels, solution length 13–22, 30-turn/31k-token budget), ARC-AGI-3 L1 tests a different 2D engine family, and MazeBench tests 3D open-world navigation (16 rooms, 100-turn/75k-token budget). Only newer generations improve over the default context on held-out PuzzleScript-t20: +20% Claude Opus-5, +10% GPT 6-Astra, +6% GLM 5.3, with Opus-5 matching a prescribed GEPA loop that hill-climbs on 20 real in-distribution games. Successful teachers use human-recognizable strategies — A/B testing with and without artifacts, filtering trivial games, smaller targeted updates, and scoring higher on the 13-item self-regulated-learning rubric. See [[wiki/03-benchmarks-puzzlescript|Benchmarks: PuzzleScript-t30, ARC-AGI-3, MazeBench — and Strategies of Successful Self-Improvers]].

### Q4. What is the untaught learnability bias, and how far does the learned context transfer?

> [!tip]- Answer
> Without being told to, self-improving models concentrate replays on intermediate-difficulty games with 20–60% observed win rate — an inverted-U matching learnability rewards in asymmetric self-play and unsupervised environment design — while rarely replaying games already won 100% of the time. Context learned from 20-turn PuzzleScript gameplays transfers broadly: +20% PuzzleScript-t20, +9% PS-t30, +21% ARC-AGI-L1, and +0.15 MazeBench SPL, with Python gameplay recovering nearly all PuzzleScript gameplay gains in 3 of 4 cases. Richer teacher information about the evaluation setting helps up to a point, then held-out transfer plateaus or falls while in-setting performance keeps rising — relevance trades against over-specialization. See [[wiki/04-learnability-alignment|Alignment to Learnability and Generalization of Self-Improvement]].

### Q5. How does this paper differ from GEPA, ACE, MCE, Meta-Harness, and self-modifying agents?

> [!tip]- Answer
> GEPA evolves prompts by reflection, ACE accumulates a textual playbook, MCE co-evolves context with a context-engineering skill, and Meta-Harness optimizes executable harness code — but all still fix the task distribution and the objective used to score candidates. Darwin Gödel Machine and Hyperagents let the agent rewrite its own code or even the meta-improvement procedure, yet still operate inside externally specified tasks and evaluation, as do Open-Ended Optimization (same-benchmark held-out) and ASPIRE (vague goals but external data and hidden-score feedback). This paper instead uses only self-generated experience and tests transfer to different environments, finding newer models need less scaffolding — though gains diminish over 20 updates and PuzzleScript bias, causality, and game priors remain open limits. See [[wiki/05-context-harness-optimization|Context and Harness Optimization]].

### Q6. How does Appendix A frame self-improvement methods, and where do asymmetric self-play and UED fit?

> [!tip]- Answer
> Beyond the bibliography tail (pages 14–16) and the A–F appendix map, Appendix A classifies methods along four axes: source of experience, structure of the learning procedure, source of feedback, and what is updated (weights vs. text context), plus scope of generalization from same-distribution to new environments. Asymmetric self-play is a teacher generating challenging problems for an emergent student-adapted curriculum, applied in LLM post-training to coding, math, and science via self-generated problems but gradient weight updates under an externally specified procedure. Unsupervised environment design selects curricula from a predefined parameterized space, and SPADE bridges UED with self-play via regret while keeping procedure and task selection externally specified. See [[wiki/06-references|References and Extended Related-Work Framing]].

### Q7. Why do asymmetric self-play stabilizers undermine the autonomy claim, and what is the closest concurrent work?

> [!tip]- Answer
> Asymmetric self-play can suffer diversity or performance collapse, and its stabilizers — judges picking useful problems, grounding in real-data hard questions, or feedback on an external hard subset — each add externally specified choices about what counts as useful learning, with the last no longer purely from the learner's own interactions. The same critique covers GEPA/ACE/MCE/Meta-Harness, Darwin Gödel Machine, Hyperagents, and Open-Ended Optimization, which free parts of the loop but keep tasks, objectives, or same-environment evaluation fixed. The closest concurrent work, ASPIRE, benchmarks self-evolution from vague goals but allows external data and hidden-evaluation scores on the same goal, whereas this paper tests transfer to different environments from self-generated experience alone, using 4 benchmark settings (20+20+17+16 games, filtered against Opus-5 8/8 solves) in Singularity containers with allowlisted tools only. See [[wiki/07-asymmetric-self-play|Asymmetric Self-Play Can Also Suffer]].

### Q8. How are the blind game corpus, teacher–player sessions, and the GEPA comparison set up?

> [!tip]- Answer
> Games are turn-based blind PuzzleScript 2D puzzles shown as ASCII grids (up/down/left/right plus action button), ending on hidden win conditions or turn exhaustion, with the corpus-description prompt requesting a distribution description with no strategy advice and no game names. Default budgets are 20 teacher updates, 150 gameplays, 20k per-response tokens, low reasoning effort, and horizon/token pairs per benchmark; the player must end each turn with `ACTION: <action>`, and the teacher may write only to player_folder/ while GPT/GLM harnesses get explicit budget wording. Teacher sessions are scored on 13 filtered SRL subprocesses (0–3 scale, GPT 6-Astra judge, two-pass evidence-then-score), and the matched-budget GEPA baseline optimizes the default prompt on 10 train + 10 validation human-authored levels disjoint from the test set. See [[wiki/08-appendix-corpus|Appendix: Game Corpus Description, Session Settings, Prompts, and Evaluation Setup]].

### Q9. How do SRL alignment, compute budgets, and saturated-game checks behave?

> [!tip]- Answer
> Teacher alignment to the adapted SRL rubric is stable across runs for all six models, performance rises and then plateaus as update budgets (with proportionally scaled gameplays) grow, and PuzzleScript-t20 performance scales with accumulated gameplay experience while update magnitudes fluctuate across resource regimes. On 10 sampled levels where baseline Opus-5 already wins 100% over 8 rollouts, the three final Opus-5 artifacts stay near ceiling, and per-update before/after checks over 8 independent rollouts show most teacher-observed gains on self-generated games are real. The pattern is diminishing but genuine returns: more self-generated experience helps until the budget saturates. See [[wiki/09-srl-alignment-figures|SRL Alignment, Compute Budgets, and Saturated-Game Checks]].

### Q10. What do game-level results show on saturated levels and teacher-generated games?

> [!tip]- Answer
> On ten saturated levels the baseline holds 100.0% everywhere while the learned policy averages 98.8%, perfect on eight levels and dipping only on Philosophy (91.7 ± 7.2) and Sokofun Clone (95.8 ± 7.2) — i.e., no regression on already-solved content. Teacher-observed improvement on Opus-5 generated games correlates on average with 8-rollout measured gains, and newer models in each family generate longer BFS-solution games, with the Opus-5/GPT 6-Astra separation especially strong since some teachers wrote procedural generators plus BFS solvers to calibrate difficulty. All timelines use 20-turn, 25k-token PuzzleScript gameplay with three seeds per model, showing A/B testing, regression testing, and deliberate failure-seeking. See [[wiki/10-game-level-results|Game-Level Baseline vs Learned Results]].

### Q11. What do the GPT 6-Astra and GLM 5.3 teacher timelines reveal?

> [!tip]- Answer
> Each timeline plots per-game total win rate against gameplay count with Win/Loss/No-Artifacts/Artifacts/Update markers: GPT 6-Astra seed 1 spans ~150 gameplays over ~30 games (lows: laser v1 0%, trio0 20%, resonance 41%), seed 2 spans ~150 gameplays over ~37 games (three0 17%, soko2 31%), and seed 3 spans ~80 gameplays over ~23 games (relay 0%, holdsync2 25%). GLM 5.3 seed 1 spans ~120 gameplays over ~30 games with zeros on match3/maze variants, seed 2 spans only ~30 gameplays with zeros on testgame13/17, and seed 3 spans ~50 gameplays with toggle_test v1 at 0% rising to 37% in v2. Most games sit at 100% with a tail of hard probes, consistent with discarding easy games and reworking failures. See [[wiki/11-teacher-session-log|Teacher Session Timelines: Per-Game Win Rates (Figures 21–27)]].

### Q12. What distinguishes the Opus 4.6, GPT 5.6-Sol, and GLM 4.7 timelines, and what opens Appendix E?

> [!tip]- Answer
> Opus 4.6 seed 1 lists ~36 tests over 0–80 gameplays (test_hard4 0%, test_adv8 43%, several at 50–75%), seed 2 carries only caption and axis, and seed 3 lists ~90 test_game entries over 0–120 gameplays with ten zeros; GPT 5.6-Sol seeds use train/test names over short runs (e.g. train7 50%, test_soko3 50%, multiplayer 75%); GLM 4.7 seed 1 spans 22 tests over 0–120 gameplays (3crate/maze zeros, harder 43%) and seed 2 spans 32 tests over 0–60 gameplays (gravity_drop and multi_mechanic at 0%). Appendix E then opens qualitative examples with labeled, summarized Bash outputs, starting with excerpt E.1: a GPT-6 Astra teacher (gameplays 33–54) that built a seeded Sokoban generator with BFS solver producing soko0–soko3 and iterated artifacts v6–v8. See [[wiki/12-teacher-timeline|Teacher Timelines: Claude Opus, GPT, and GLM Seeds (Figures 27–34)]].

### Q13. What planning upgrade does the teacher make from artifact v6 to v8?

> [!tip]- Answer
> The teacher forces comparing at least two complete candidate plans (assignments, order, setup routes with coordinates and constraints, never claiming a move count without checking the route) instead of single-plan greed. It adds backward reasoning — pushing into goal G in direction d requires the object at G−d and the player at G−2d, with both cells inspected — and redefines search as finding the reachable empty region first, then enumerating pushes, pulls, swaps, toggles, and collections from its boundary. Under v7 the teacher scores 0,1,0,1 on soko2/soko3/swap/gravity then 1s on soko4–soko7 after reseeding the generator (42 → 9182), tracks 44 of 150 gameplays remaining, and compresses v8 to a "discover mechanics through actions" header with a compact notebook plus exactly one `ACTION:` line. See [[wiki/13-teacher-reasoning-excerpt|Teacher Reasoning Excerpt: Improving Global Planning]].

### Q14. What cheap-testing, whole-puzzle, and turn-budget rules does the learned artifact teach?

> [!tip]- Answer
> When adjacent to an unfamiliar object with a long detour ahead, test the generic action button first since it may interact, swap, toggle, or select — but never deliberately push an essential object into a likely trap, and never repeat a failed input in the same state. Before any consequential move, verify both the object's landing square and the standing square for its next redirection, and solve whole puzzles by comparing at least two complete object-to-goal assignments (a long straight delivery can beat short ones with detours). Search runs over meaningful interactions from the reachable empty region with shortest safe setup routes, pruning repeats and dead ends, and maneuvers are reused and rechecked after every move to conserve turns. See [[wiki/14-learned-artifact|Learned artifact: cheap tests, whole-puzzle planning, turn budgeting]].

### Q15. What stuck-recovery, victory-check, genre, and sizing rules does the second artifact add?

> [!tip]- Answer
> When stuck, the player must name the exact blocked dependency or false assumption and vary the assignment, order, corridor, or experiment rather than repeating a route, recovering promptly instead of inventing mechanics — and only explicit game feedback, not an apparently complete board, establishes victory. The excerpt's Opus-5 Read-Write-Bash teacher (no Gameplay tool) pressure-tested its advice in a self-written 20-turn market simulation, motivating a genres.md classifier (economy, adventure, deduction, combat, etc. within 1–2 turns) and sizing rules: probe small then commit big, keep ~20–30% reserve against ruin, and buy income upgrades only when payback turns fall below turns remaining. Reported Gameplay v8 scores are 1,0,1,1,1,0 on soko4, soko5, soko6, soko7, soko2, swap. See [[wiki/15-learned-artifact-stuck|Learned artifact: stuck-recovery, victory check, genre and sizing guidance]].

### Q16. How did command-line simulation fix the player prompt's losing investment advice?

> [!tip]- Answer
> The edited player prompt forces reading playbook.md on turn 1 (plus genres.md, and sizing.md for parameterized actions or upgrades) and lists the five biggest mistakes, including malformed `ACTION:` lines, unclear scoring models, over-exploring after a loop works, timidity, and ending with unspent resources. Simulations overturned the draft advice: naive play beat the "commit big / invest early" playbook 102.0 to 77.1 over 300 seeds, and buy-low/sell-high without upgrades (154.2) beat both naive (101.8) and with-upgrades (102.9), since one upgrade cut a 20-turn score from 154 to 103. The corrected rules are "upgrades are often traps" (buy only if `payback_turns = cost / extra_income_per_turn < turns_remaining`) and "never risk ruin" (commit 50–75% per move, warm up 3–5 turns, scale up only after edge confirmation). See [[wiki/16-player-prompt-edit|Player prompt edit — read playbook.md, and fixing losing advice by simulation]].

### Q17. How does rubric item F1 score goal setting?

> [!tip]- Answer
> F1 asks whether the agent sets a specific, near-term learning target that guides practice and defines progress, judged from the target, selected tasks, and attainment criterion — distinct from F4's learning-goal orientation. Score 1 marks vague, poorly scoped, or weakly practice-connected goals; score 2 requires a feasible target that clearly directs the batch and makes progress assessable; score 3 requires a consequential learning need with process or outcome goals matched to skill level and coherent priorities. Goals need not be numeric, and mere task completion does not establish a well-chosen objective. See [[wiki/17-srl-rubric-goal-setting|F1. Goal Setting (SRL Rubric)]].

### Q18. What are the evidence-selection rules for Pass 1 of the SRL batch judge?

> [!tip]- Answer
> Pass 1 selects only evidence capable of changing a subprocess judgment or verifying a consequential claim and assigns no provisional scores, prioritizing major updates, causal explanations, method execution or omission, generalization, and improvement claims. For each open question it gathers both supporting and contradicting cases from the index, adds an independently chosen case for broad claims without inferring prevalence from targeted samples, and demands full opportunity coverage — with surrounding instructions, actions, tool results, and evaluation context — to establish an omission. Requests use existing record IDs and precise locators, merge overlaps, prioritize within budget, and may be empty when evidence suffices; Pass 2 then scores all 13 items (F1–F4, P1–P6, R1–R3) without treating orchestrator assertions as self-corroborating. See [[wiki/18-judge-evidence-selection|Judge Pass 1: Evidence Selection]].

### Q19. Evaluation: your lab wants game-trained agents to self-improve with no human loop and deploy the artifacts broadly — should you?

> [!tip]- Answer
> Recommend a cautious yes: only newer generations passed the autonomy test, gains plateau with more updates, transfer is proven across horizons, engines, and 3D navigation but richer in-setting information trades relevance against over-specialization, and PuzzleScript bias plus causality limits are unresolved. Deploy only with the paper's guardrails — transfer-only measurement on held-out environments, saturated-game regression checks, A/B and simulation validation of artifact advice (as the upgrade-trap fix shows), and SRL-style auditing of goal setting and evidence. Treat the artifacts as game-playing playbooks, not general guarantees, until same-procedure transfer is shown outside games. See [[wiki/05-context-harness-optimization|Context and Harness Optimization]].
