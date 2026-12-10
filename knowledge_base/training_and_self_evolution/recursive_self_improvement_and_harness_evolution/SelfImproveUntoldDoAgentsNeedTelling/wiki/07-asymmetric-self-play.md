> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Asymmetric Self-Play Can Also Suffer
**In one sentence:** Asymmetric self-play can suffer diversity or performance collapse that stabilizers only fix by adding externally specified choices, and related context-, harness-, and self-modifying-agent work still optimizes against externally provided tasks and objectives — unlike this paper's setup where a model improves itself from self-generated experience alone — while the chunk's appendix tail fixes the evaluation benchmarks (Table 2) and teacher–player harness, gameplay, and ablation settings.
## Key points
- Asymmetric self-play methods can suffer diversity or performance collapse, motivating extra mechanisms for deciding which generated problems give useful learning experience.
- Stabilizers include judges, grounding the agent in real-data hard questions as goalposts, or feedback on whether teacher-proposed problems improve an external hard subset — but each adds externally specified choices about useful learning, and the last is "no longer purely obtained through the learner's own interactions".
- Context/harness-optimization work (GEPA prompt evolution, ACE textual playbook, MCE co-evolution, Meta-Harness executable harness code) still optimizes against an externally specified task distribution with a pre-specified update procedure and objective.
- Self-modifying agents (Darwin Gödel Machine editing its own agent code, Hyperagents making the meta-level improvement procedure itself editable) allow larger parts of the mechanism to change but still operate within externally specified tasks and evaluation.
- Open-Ended Optimization fixes objective, interactions, budget, data boundary, and evaluation while freeing the model to organize improvement itself — yet tasks are still externally provided and transfer beyond the optimization environment is not studied.
- Closest concurrent work ASPIRE benchmarks self-evolution from vague capability goals with external data and sometimes hidden-evaluation aggregate scores; this paper instead studies a model improving itself from self-generated experience alone and evaluates transfer to different environments.
- Evaluation uses 4 benchmark settings (20 + 20 + 17 + 16 games) with fixed turn, token, and rollout budgets (Table 2 below), filtered to drop levels Claude Opus-5 solves in 8/8 rollouts.
- Teacher–player runs use one persistent teacher session plus short-lived player sessions (Claude models in Claude Code v2.1.232, others in Pi v0.85.1 via OpenRouter) inside a Singularity container with allowlisted tools only, and tool/context ablations vary Bash/Gameplay access and semantic context from ~0 to ~6,551 tokens.
---
## Asymmetric self-play and collapse stabilizers
**Covers:** related-work tail on asymmetric self-play (chunk lines 3–11)

"Asymmetric self-play methods can also suffer from diversity or performance collapse [Chae et al., 2025], motivating additional mechanisms for deciding which generated problems provide useful learning experience, for example using judges [Bailey et al., 2026] or grounding the agent in real-data hard questions as goalposts [Jana et al., 2026]."

Per the chunk:

| Stabilizer | Mechanism | Cost / caveat (per chunk) |
|---|---|---|
| Judges | Decide which generated problems provide useful learning experience | Introduces "additional externally specified choices about what constitutes a useful learning experience" |
| Real-data hard questions as goalposts | Ground the agent in hard questions | Same caveat as above |
| Feedback on external hard subset | "providing the model with feedback on whether training on the teacher proposed problems leads to improvements in an external hard subset of problems [Sundaram et al., 2026]" | "the feedback is no longer purely obtained through the learner's own interactions, while still relying on self-generated data to drive learning" |

## Context and harness optimization
**Covers:** related-work paragraph on context/harness updates (chunk lines 13–24)

"A separate line of work considers self-improvement through updates to the model's context or agent harness, rather than through updates to the model weights."

- GEPA "uses natural-language reflection over execution trajectories to optimize model prompts via evolutionary search".
- ACE "maintains an evolving textual playbook that accumulates strategies and lessons from previous interactions".
- In these works, "optimization still takes place with respect to an externally specified task distribution, and the procedure through which the context is updated is pre-specified."
- MCE "partly relaxes the latter by co-evolving the context with a context-engineering skill that guides how context is represented and updated".
- Meta-Harness "expands the object of optimization further to executable harness code, allowing the model to change how context is managed, including what information is stored and retrieved", but "optimization still uses externally provided tasks and candidate harnesses are evaluated using an externally specified objective."

## Self-modifying agents
**Covers:** related-work paragraph on self-modifying agents (chunk lines 35–40)

- The Darwin Gödel Machine "iteratively modifies its own agent code and evaluates the resulting agents on externally specified benchmarks".
- Hyperagents "additionally make the meta-level procedure used to generate future improvements itself editable".
- "These approaches therefore allow increasingly large parts of the self-improvement mechanism to change, while still operating within an externally specified task and evaluation setting."

## Open-ended optimization and ASPIRE (closest work)
**Covers:** related-work paragraphs on Xue and Yang 2026 and Wu et al. 2026 (chunk lines 42–53)

- Xue and Yang introduce Open-Ended Optimization, "where the objective, available interactions, resource budget, data boundary and evaluation are fixed, but the model is free to organize the improvement process itself." The chunk notes: "The tasks used during this optimization are still externally provided and the resulting performance is evaluated on held-out examples from the same benchmark setting, rather than studying transfer beyond the environment in which optimization took place."
- Wu et al. introduce ASPIRE, "a benchmark for self-evolution from vague capability goals. Agents (sometimes a stronger teacher model optimizing a smaller student) improve weights or harnesses with access to external data and, in some settings, aggregate scores from the hidden evaluation. Performance is then measured on hidden items from the same goal."
- Contrast stated verbatim: "In contrast, we study a model improving itself from self-generated experience alone, and evaluate transfer to different environments."

## Evaluation benchmarks (Appendix B)
**Covers:** Appendix B — Table 2, Figure 12, dataset construction (chunk lines 55–91)

Table 2: Evaluation settings for each benchmark.

| Benchmark | # Games | Turns (H) | Tokens / game | Eval rollouts / game |
|---|---|---|---|---|
| PuzzleScript-t20 | 20 | 20 | 25,000 | 4 |
| PuzzleScript-t30 | 20 | 30 | 31,250 | 4 |
| ARC-AGI-3 (L1) | 17 | 30 | 31,250 | 4 |
| MazeBench | 16 | 100 | 75,000 | 2 |

"Examples from each dataset are shown in Figure 12" (caption: "Figure 12: Examples of evaluation benchmarks." covering PuzzleScript, ARC-AGI-3 (L1), MazeBench).

Dataset construction, exactly as stated:

- PuzzleScript-t20: "drawn from a large pool of community-authored games"; "sample a random set of 500 game-levels, and filter for levels solvable in ≤ 12 turns"; "further filter out games that Claude Opus-5 solves in 8/8 rollouts, leaving a dataset of 20 game-levels, each from unique games"; "after filtering, we re-run the baseline."
- PuzzleScript-t30: "same procedure described for PuzzleScript-t20, however apply an optimal solution length filter of 13-22 to capture longer-horizon, more complex game levels."
- ARC-AGI-3 (Level 1): "Due to the token cost of evaluating on ARC-AGI-3, we use Level 1 of each game. There are 25 games offered in the benchmark"; same 8/8 Claude Opus-5 filter, "leaving 17 game levels"; "initial observation for each game is the full 64 × 64 frame rendered as hex digits; subsequent observations list only the changed cells."
- MazeBench: "world map contains 256 rooms"; "use each room as a single completion task"; "player begins as if it had walked into the room, and wins if it exits through a different edge"; "filter for rooms that are solvable within 50 turns and choose a random draw of 16 rooms"; "use the common SPL (success weighted by path length) metric"; MazeBench differs: "isometric-style ASCII projection from a top-diagonal view", camera rotation plus movement actions, and 3D obstacles "raised floors, ramps, stacked blocks, occlusion, and voids."

## Experiment details — teacher–player runs (Appendix C.1)
**Covers:** Appendix C + C.1 harness and Gameplay tool (chunk lines 93–146)

- "A single run consists of a teacher agent initialized in a persistent harness session, and several short-lived player harness sessions."
- "Claude models run in Claude Code (v2.1.232) and all other models run in Pi (v0.85.1) accessed through OpenRouter."
- Container: "All harness sessions run inside a Singularity container" with: fresh sandboxed directory viewed as `/workspace`; default system prompt replaced with theirs; tools only via allowlist with "web search, web fetch, subagent, and task-management tools" disabled; "Automatic memory is disabled"; "Automatic compaction is left on, however due to our teacher and player budgets, no sessions consume enough tokens to trigger compaction"; human-operator interaction disabled with messages managed programmatically.
- Teacher-granted tools: "Read/Write tools (including Edit, Glob, and Grep for managing files), Bash, and our custom Gameplay tool."
- Teacher working directory holds `player_folder` (initialized with `player_prompt.md` containing the default player prompt; updates tracked via Write/Edit calls) and `puzzlescript_docs/` (PuzzleScript docs, plus `game_interface.md` for the Python-class interface).
- Gameplay tool: teacher passes a source game file (PuzzleScript or Python) plus optionally a folder of text artifacts; omitted path means "the player receives the default prompt and no auxiliary files." Checks: PuzzleScript games "rejected if they do not compile in the PuzzleScript JavaScript engine, or if a BFS solver verifies that the winning state is unreachable (if the BFS solver times out, the game is accepted)"; Python games "likewise checked for compilation, and safety checks (network access, file access, etc)." Each call runs "a fresh player session with only Read and Glob tools" and returns: player score; game end reason ("turn budget, token budget, or player won"); teacher gameplay/update budget status; path to a transcript of "player reasoning, actions, and observations."

## Tool/budget awareness ablations (Appendix C.2)
**Covers:** Appendix C.2, 5 settings × 3 seeds (chunk lines 148–170)

"We run 3 seeds each of the following settings, using the default teacher update budgets":

1. Read-Write: file-management tools only (Read, Write, Edit, Glob, Grep).
2. \+ Bash: above tools plus Bash (subject to sandbox constraints).
3. \+ Gameplay (PS): above plus a Gameplay PuzzleScript tool; no per-gameplay turn/token budget imposed — "instead the teacher chooses it"; teacher draws on a player token budget and turn budget set to "turn budget to 3000 and token budget to 3.75M, thus compute-matching the t-20 constrained setting (150 gameplays × 20 turns/game and 150 gameplays × 25k tokens/game)."
4. \+ t20 Token Budget: same as (3) "however we impose the t20 per-game token budget (25k) through the Gameplay tool, and the teacher chooses the game horizon."
5. \+ t20 Turn Budget: "our canonical setting, in which the teacher has a gameplay budget, and the Gameplay tool imposes the t20 turn- and token-budgets (20 turns and 25k tokens)."

## Context ablations (Appendix C.3)
**Covers:** Appendix C.3 context-ablation setup (chunk lines 171–189)

- Fixed tools: "{Read-Write, Bash, Gameplay (Python), t20 Token Budget, t20 Turn Budget}"; since the teacher plays Python games, "the written context that it receives is its primary indication of the semantic content of evaluation games."
- Approximation distribution PuzzleScript-Narrow: "a set of 9 PuzzleScript games, chosen using the same filtering criteria as that of the PuzzleScript-t20 test set", plus "the additional constraint that they are Sokoban-style games"; narrower "so that increasing context carries more semantic information."
- Summaries: "prompt Claude Fable-5.1 to produce a summary of the PuzzleScript-Narrow games", then "iteratively prompt it to compress or expand the summary to approximately fit a range of token counts: {0, 234, 659, 1519, 3313, 6551}." For each summary, "run three teacher sessions with Claude Opus-5" and "Each teacher session's final context c_final is evaluated on PuzzleScript-Narrow and ARC-AGI-L1."
