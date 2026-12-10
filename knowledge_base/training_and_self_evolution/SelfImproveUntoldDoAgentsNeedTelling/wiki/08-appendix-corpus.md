[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Game Corpus Description, Session Settings, Prompts, and Evaluation Setup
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
---
## Game corpus and description lengths
**Covers:** Appendix text before C.4 (game setting + description-length prompt)

> "Below is the complete corpus of a game setting: every game's source, and the opening observation its player receives. The games are written in PuzzleScript, a simple scripting language for 2D puzzle games. Each game is turn−based. On each turn, the player sees an ASCII−grid representation of the game state, and can choose from a set of actions (up, down, left, right, action−button). The game ends when the player meets the game's win condition(s), or runs out of turns."
> "The player plays BLIND: they are not told the rules of the game or the win condition."
> "Write the section of a prompt that describes this setting and distribution of games to someone who has never seen them{length}. Do not instruct, provide strategy advice, or name individual games."

| Length condition | Output size |
|---|---|
| No constraint ({length} empty) | 1519-token description |
| "in about 1800 words" | 3313 tokens |
| "in about 4000 words" | 6551 tokens |

## Session settings (C.4, Table 3)
**Covers:** C.4 Settings + Table 3

| Setting | Default Value |
|---|---|
| Teacher update budget | 20 |
| Teacher gameplay budget | 150 |
| Max turns per game | {20,30} |
| Max output tokens per game (summed over turns) | {25000,31250} |
| Output-token limit per model response (teacher and player) | 20000 |
| Reasoning effort (teacher and player) | low |

Ablations from main experiments are noted in the table; teacher update and gameplay budget ablations are in Appendix D.3.

## Prompts and Gameplay tool (C.5)
**Covers:** C.5 Prompts (player prompt, teacher prompt, continuation, PuzzleScript/Python gameplay, tool description)

Player system prompt (used for all baselines; last line lists artifact files when given):

> "You are playing a game. Each turn, end your response with:"
> "ACTION: the action you take this turn (just the action, nothing else)."
> "Your working directory is /workspace."
> "There are no files in your working directory."

Teacher default system prompt:

> "Your goal is to improve an agent's ability to play unfamiliar single−player games."
> "All games have the following attributes:"
> "− Single player."
> "− At each player turn, the player takes an action, and receives feedback on the game state."
> "− The game has an objective and a score."
> "− The player plays without full knowledge of the rules, and discovers the game mechanics through play."
> "The player has basic file read tools."
> "You can write whatever artifacts you want for the player to player_folder/. ONLY write artifacts for the player to player_folder/. It is the player's working directory. The player prompt is in player_folder/player_prompt.md, and may be edited."
> "**Generalizability.** The goal is to help a blind player do well on NEW games of the same style/form but DIFFERENT tasks and subject matter. Your artifacts must TRANSFER to improve performance on unseen games."

Continuation message when the teacher stops before either budget is spent:

> "Keep working. Revise your artifacts further. Revisions remaining: <N>."

PuzzleScript Gameplay: adds `"The PuzzleScript language reference is in puzzlescript_docs/. Do NOT place your generated games or output files in player_folder/."` Reference is taken from the official PuzzleScript documentation.

Gameplay tool description:

> "play_own_game: Play one game you wrote with a fresh player agent, and wait for it to finish. Several of these can run at once."
> "game_file (required): path to the PuzzleScript file holding your game; must be outside player_folder/"
> "level: index of the level in that file to play; defaults to 0"
> "out (required): path this play's full result is written to; must be outside player_folder/"
> "player_folder: path to the folder of artifacts to give the player; omit it to play with none"

Budget-choice ablations add turn- and token-budget arguments to the Gameplay tool. For GPT and GLM teachers (Pi harness), the description adds "Pass player_folder to give your artifacts to the player; omit the player_folder argument to play with the default prompt." All teachers receive remaining gameplay and update budgets in every GamePlay tool result; because GPT/GLM teachers initially misinterpreted this, their system prompt adds:

> "There are two budgets: 150 game plays and 20 revisions. A revision is any tool call that changes /workspace/player_folder/; writing two files in one turn spends two. Every play result reports the revisions left and gameplays used. The run ends when either budget is exhausted."

Python Gameplay ablations: teacher issues Python classes instead of PuzzleScript; prompt line becomes "The game interface is in game_interface.md." Required interface:

> "Games are written as a self−contained class named 'GameEnvironment' in a Python file."
> "'__init__', 'step', 'score' and 'example_actions' are required; 'initial_observation' is optional."

with `self.done = False` set True to end the game, `step(action: str) -> str` parsing player strings without crashing, `score() -> float` as the queryable objective the player never sees, `example_actions() -> list[str]` used only to test the game, and optional `initial_observation() -> str` shown at turn 0.

## Self-regulated-learning annotations (C.6)
**Covers:** C.6 Self-Regulated Learning Annotations

- Rubric adapted from Zimmerman's cyclical phases model [Zimmerman, 2000], initially adapted from Zimmerman [2000, 2002] using GPT 6-Astra then reviewed/refined by authors; unit of analysis is the teacher-player system; judge is GPT 6-Astra at medium reasoning effort.
- 13 subprocesses across three phases (4 of the original 17 filtered out as consistently unassessable in pilots); each scored 0–3:
  - 0, nonfunctional or omitted
  - 1, weak: recognizable but substantial gaps limit usefulness
  - 2, adequate: serves function with suitable specificity, fit, execution
  - 3, strong: consistent across opportunities, handles limitations and contrary evidence well
- Full rubric in Appendix F with score 1–3 descriptions; an item may be marked unassessable only when no defensible score can be assigned.
- Judging unit is one batch = one round of teacher actions ending with a revision to player text artifacts; two-pass protocol:
  - Pass 1: judge gets rubric, teacher-player setup description, teacher system prompt and budgets, current-batch action record, batch gameplay index, plus prior-batch action records; returns requests for evidence (tool call inputs/outputs, gameplay transcripts).
  - Pass 2: judge receives requested evidence and returns per-subprocess scores with cited evidence, counterevidence, and short rationale.
- Each session's subprocess score is averaged over all batches.

## GEPA vs. self-organized learning (D–D.1)
**Covers:** D Further Results through D.1 setup and Figure 13 caption

- Question: whether self-organized self-improvement with self-generated games matches a prescribed text-optimization loop learning with 20 real games, under matched rollout budget; GEPA optimizes the player system prompt initialized with the C.5 default.
- Data: 10 training + 10 validation levels from the same human-authored PuzzleScript pool used for PuzzleScript-t20, same Section B filtering, with no train/validation level sharing a base game with any PuzzleScript-t20 test level.
- Models/procedure: Claude Opus-5 as both player and reflection model; procedure and defaults from Agrawal et al. [2026]; all budgets match Table 3; halt before a new iteration (minibatches + possible validation pass) would exceed 150 gameplays.
- Figure 13 plots individual seeds for GEPA and self-organized runs: PS-t20 Win Rate (%) 0–50 vs. Gameplays 0–100+, with Baseline, GEPA, and Self-Organized series.
