> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Gameplay Formalism and Controlled Self-Improvement Setting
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
---
## POMDP gameplay setup
**Covers:** POMDP definitions, reward and termination

| Symbol | Meaning in chunk |
|---|---|
| `st ∈ S` | state at turn `t` for game `g` |
| `ot ∈ O` | observation received by the player |
| `at ∈ A` | player's action |
| `Pg(·\|st,at)` | game-engine transition dynamics for `st+1` |
| `Og(·\|st+1)` | observation distribution for `ot+1` |
| `rt = Rg(st,at,st+1) ∈ {0,1}` | binary reward: 1 on reaching a winning state, 0 otherwise |
| `H` | maximum turns; episode terminates on success or after at most `H` turns |
| `ht = (o1,a1,…,ot)` | interaction history the player acts on |
| `c` | context (e.g., a prompt), with `at ~ πθ(·\|ht,c)` |

- Verbatim: "The player πθ does not have access to Pg or Rg and infers the game mechanics through interaction."

## Controlled self-improvement setting
**Covers:** Section 3 framing and Algorithm 1

Research questions posed in chunk:
- "Do LLM agents, given primitive tools for text editing and experience generation, compose those tools into a useful self-optimization procedure?"
- "And can this be achieved in a data-free setting with no access to human-written games?"

Algorithm 1 as given ("Self-organized self-improvement", Require: Budget B, teacher context I):
1. `S ← InitSandbox(c0, I, B)`
2. `AT ← {Read, Write, Bash, Gameplay}`
3. `while B > 0 do`
4. `a ~ πteacher(·|S), a ∈ AT`
5. `S ← Execute(S, a)`
6. `end while`
7. `return player context c_final`

- Verbatim goal: teacher is given "a general goal to optimize text (e.g., a prompt, skill files) that improves a player's performance on unseen games, where the player is another instance of the same model."
- Success metric stated here: "We measure success through performance on held-out game benchmarks."
- Contrast with asymmetric self-play: chunk notes "notable similarities to asymmetric self-play, in which a teacher generates tasks for a student to solve [Sukhbaatar et al., 2018]" and that LLM versions often have the same model take both roles [Zhao et al., 2025].
- Difference claimed: "In contrast we do not mandate how the teacher must use its budget and tools, and optimize in text-space rather than weight-space. The teacher's role extends beyond task generation and encompasses constructing the learning procedure itself."

## Transfer benchmarks preview (Figure 2)
**Covers:** Figure 2 examples ordered by distance from canonical setting

| # | Benchmark | What chunk says it varies |
|---|---|---|
| 1 | PuzzleScript | same game engine, different horizon splits |
| 2 | ARC-AGI-3 | different engine and representation; labeled ARC-AGI-3 (L1) |
| 3 | MazeBench | 3D navigation and mechanics in isometric ASCII projections |

## Teacher–Player setup
**Covers:** Section 3.1

- `π` is an LLM with frozen weights `θ`.
- Player agent `πplayer` has context `c = (cP, cL)` where `cP` is the player prompt and `cL` is auxiliary text files (e.g., skill files); induced policy is `πplayer(at\|ht,c)` for trajectory `ht`.
- Teacher agent `πteacher` is another instance of the same LLM and modifies `c`.
- `c0` is the initial context state (e.g., a minimal prompt); `c_final` is the state after the final teacher update.
- Claimed properties of text/context optimization in chunk:
  - Allows study of closed-source models.
  - Unlike gradient-based learning in continuous space tied to predefined rewards, "the teacher can reflect on player rollouts and dynamically decide to generate tasks, experience, or knowledge updates."
  - "Those updates being in text preserves a readable explanation for changes in player behavior."

## Teacher environment
**Covers:** Section 3.2 — harness, tools, Gameplay tool, context, budget

- Harness: "persistent, sandboxed harness session (Claude Code, Pi)"; minimal with "default system prompt, automatic memory, web search, subagents and other such features" disabled (details in Appendix C.1).
- Teacher gets only explicitly provided sandbox files/features: context, specified toolset, and budget.
- Tools: Read/Write for sandbox files, Bash for terminal commands (subject to sandbox constraints), and Gameplay tool.
- Gameplay tool call: teacher supplies a game source file and optionally a path to a directory holding player text artifacts; tool "executes the game in a fresh, external player session, and returns to the teacher the player score and transcript."
- Main experiments: Gameplay uses PuzzleScript, "a domain-specific language for 2D grid-based puzzle games" that "admits a diverse set of games that share basic structures and action spaces, enabling a controlled setting for studying generalization."
- Teacher issues games as PuzzleScript text files; "The Gameplay tool rejects games that do not compile or where the win state is verifiably unreachable."
- Python-based Gameplay variant: chunk says "We ablate the PuzzleScript constraint in experiments that instead use a Python-based Gameplay tool."
- Horizon communication mechanism: "we can allow the teacher to specify the game horizon (turn budget) in the Gameplay tool, or impose such a budget ourselves — effectively communicating the evaluation game horizon via the constraint."
- Teacher system prompt: main goal "to improve a player's performance on single-player games by writing text artifacts"; plus generalizability goal that artifacts "should be useful for unseen games with different tasks or mechanics."
- "We do not guide how to structure the artifacts, instead allowing the teacher to freely create and modify player text files, including the prompt."
- With PuzzleScript Gameplay, "the teacher also receives official PuzzleScript documentation"; full prompts in Appendix C.5.
- Budget: two-part — update budget (number of updates applicable to player context `c`, each edit tool-call to `c` is one update) and gameplay budget (number of gameplays observable); "The teacher session ends when either budget is exhausted."
- "If the teacher ends its action sequence without consuming either budget fully, we prompt it to continue."

## Measuring self-improvement through generalization
**Covers:** Section 3.3 and evaluation equation (1)

- Criterion: "We assess if an agent has structured its learning well via transfer to held-out benchmarks."
- Procedure: for context `c`, instantiate a fresh player session with `c` and roll out each game in unseen test set `Dtest` at fixed game horizon `H` and output token budget.
- Game ends at turn `T ≤ H` when (1) player achieves objective, (2) turn budget exhausted, or (3) player output tokens summed over turns exceed game token budget.
- Reward quoted from chunk (equation 1, LaTeX garbled in chunk extraction):
  - `J(c) = (1/|Dtest|) Σ_{g∈Dtest} E_{πplayer(·|ht,c)} Σ_{t=1}^{T} rt`
- Estimation: "In practice we estimate the inner expectation by averaging the rewards of independent Monte-Carlo rollouts (Table 2)."
- "The policy is evaluated across a distribution of games rather than initial states of a single game environment."
- Self-improvement definition: "We measure self-improvement as the difference in player performance with and without the teacher-optimized context: J(c_final) − J(c0) > 0."

## Experiment setup
**Covers:** Section 3.4, Figures 3–5 captions, PuzzleScript-t20 definition

- Models: "six models across three families: Claude Opus-{4.6, 5}, GPT {5.6-Sol, 6-Astra}, and GLM-{4.7, 5.3}."
- Shared settings: "both the teacher and player use low reasoning effort and per-turn 20k token budgets."
- Sessions/budgets/toolset: "three independent teacher sessions per model with an update budget of 20, gameplay budget of 150, and toolset of {Read/Write, Bash, Gameplay}."
- Canonical Gameplay constraints: "PuzzleScript games with a 20-turn horizon and 25k full-game token budget."
- Ablations noted: "We ablate these constraints and experiment with Python-based Gameplay in Section 5."
- Evaluation benchmarks "described below, with examples in Figure 2 and construction details in Appendix B."
- Figure 3 caption content: "Motivating observation: Self-organized learning with self-generated games achieves comparable gains to prescribed optimization on real games"; Claude Opus-5 text artifacts reach similar PuzzleScript-t20 performance as GEPA [Agrawal et al., 2026] optimizing over 20 in-distribution real games; averaged over 3 seeds with individual seeds in Figure 13. Axis labels visible in chunk: "PS-t20 Win Rate (%)", 25–50 range, Baseline / GEPA / in-distribution real games / Self-Organized / self-generated games, x-axis Gameplays 0–125.
- Figure 4 caption content: "Recent models self-improve. Results on PuzzleScript-t20 for two models in each family. Newer generations self-improve over the baseline while older generations fail to do so. Error bars are ±1 SD over 3 seeds."
- Figure 5 caption content: "Algorithmically measured behaviors. (Left: Game play and design) Newer models more often use A/B Testing (generated games played with and without teacher-written artifacts) and produce fewer games that have low complexity and low difficulty (optimal solution length < 5 and 100% teacher-observed win rate). (Right: Updates) For GPT and GLM, newer generations exhibit more updates that improve the observed win rate on at least one self-generated game. For Opus and GLM, newer models prefer smaller context updates."
- PuzzleScript-t20 (PS-t20): "a subset of 20 short-horizon game levels (optimal solution length ≤12) from a pool of human-authored PuzzleScript games [Earle et al., 2025]"; evaluated "with a 20-turn horizon and 25k token-budget, thus sharing constraints with the main self-learning setting."
