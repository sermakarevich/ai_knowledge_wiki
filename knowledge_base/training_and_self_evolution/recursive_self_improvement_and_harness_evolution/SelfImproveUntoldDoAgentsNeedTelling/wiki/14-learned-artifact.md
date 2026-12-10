> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Learned artifact: cheap tests, whole-puzzle planning, turn budgeting

**In one sentence:** The learned artifact rewrites the player playbook into test cheaply with the action button while adjacent, plan the whole puzzle with backward search over meaningful interactions, and conserve turns by reusing verified maneuvers and rechecking after every move.

## Key points
- When adjacent to an unfamiliar object and facing a long detour, test the generic action button while still adjacent before walking around, since it may interact, swap, toggle a mode, or select a different entity.
- When ordinary contact fails despite free space beyond the object, try action while adjacent, then stepping away (pull/follow), another approach side, or a missing prerequisite — never repeat the same failed input in the same state.
- Never deliberately push an essential object into a likely trap just to test a rule; undo may cost a turn, no-op inputs may enter history, and restart does not necessarily restore the turn budget.
- Before any consequential object move, verify both the object's landing square and the standing square needed for its next redirection against the actual grid, including border walls.
- For a push into goal G in direction d, the artifact states the object must be at G−d and the player at G−2d, and requires inspecting both cells and working backward to the previous turn or repositioning.
- Solve whole puzzles, not nearest subgoals: explicitly compare at least two complete object-to-goal assignments/orders including setup walks, because a long straight delivery can be cheaper than short deliveries with detours.
- Search over meaningful interactions rather than arbitrary walking: determine the player's reachable empty region without moving objects, then enumerate accessible pushes, pulls, swaps, toggles, or collections with their shortest safe setup routes, pruning repeated full states and dead ends.

---

## Predict, distinguish failure causes, and compare after every move

**Covers:** chunk pp. 40–41, pre-section guidance (old playbook lines retained/reworded)

| Rule | Verbatim content from chunk |
|---|---|
| Approach safely | "button from a useful adjacent position instead, or approach from a safer side. Do not deliberately create a likely deadlock just to test a rule and undo it. Predict an uncertain interaction, then compare the full state against that prediction." |
| Diagnose failures | "When an interaction fails, distinguish causes: obstacle beyond the object, wrong approach side, missing prerequisite, immovable object, different mechanic, or global cancellation. Do not repeat the same failed input in the same state." |
| Simplest rule | "Prefer the simplest rule that explains the observations. Do not invent hidden facing requirements, remote ranges, or special powers without evidence." / rewritten as "Use the simplest rule consistent with what happened. Do not assume unobserved facing requirements, remote interaction ranges, pulling, or extra powers." |
| After-move check | "After EVERY move, compare the actual whole state with your prediction. What moved, disappeared, changed type, or changed elsewhere? Do not keep executing a plan when feedback contradicts it. A blocked player may still advance time or move other entities." |
| Simultaneous / automatic effects | "Watch for gravity, sliding, automatic motion, alternating phases, teleports, and distant switch effects. Infer their order from observed outcomes rather than guessing." / rewritten as "Watch for simultaneous control, gravity, sliding, transformations, alternating phases, and effects on attempted versus completed movement." |
| Undo / restart cost | "Undo is useful for a dangerous experiment or a newly recognized bad move if available, but it may consume a turn. ... Restart only if genuinely stuck or recovering would cost more; retain what you learned. Do not assume restart resets the turn budget." / rewritten as "Undo can recover experiments, but it may cost a turn. Inspect feedback after undo; no-op inputs may also have entered history. Restart does not necessarily restore the turn budget." |

## 2. Discover with cheap, useful tests

**Covers:** chunk new section 2 (p. 41)

- "Start with a simple provisional model, but avoid expensive setup based solely on a guess. Prefer experiments that also advance a plausible solution and preserve options."
- "If you are adjacent to an unfamiliar object and would otherwise need a long detour to interact, consider testing the action button there first."
- "If ordinary contact fails despite clear space beyond, try action while still adjacent; if it does nothing, consider stepping away (pull/follow), another approach side, or a missing prerequisite. Do not repeat the same failed test in the same state."
- "Do not deliberately push an essential object into a likely trap just to test a rule."
- "Once a useful mechanic is verified, exploit it rather than spending turns testing unnecessary alternatives."

## 3. Solve the whole puzzle, not just the nearest subgoal

**Covers:** chunk new section 3 (pp. 41)

- "For a small deterministic board, plan through to completion under the current rule model before committing consequential moves."
- "With several goals, explicitly compare at least two complete assignments/orders, including the player's setup walks. Do not dismiss an alternative merely because its objects travel farther. A long straight delivery can be cheaper than several short deliveries with detours."
- "If the direct route fails, consider moving an object temporarily AWAY from its goal into another corridor; apparent regression can be necessary."
- "Work backward from restrictive goals. Enumerate possible final approach directions rather than assuming one is forced. For a push into G along direction d, the object must be at G−d and the player at G−2d. Check both squares in the actual grid, then trace how to get there."
- "Search over meaningful interactions: determine where the player can walk without changing objects, then consider which pushes, pulls, swaps, toggles, or collections are accessible from that region. For each candidate, account for the resulting positions and shortest safe setup route. Prune repeated full states and dead ends. Include every controlled entity and phase in a state."
- "Before an important object move, explicitly check its landing square AND the standing square required for its next redirection. Verify these against the board; never rely on 'I can get around later.'"
- Trap-avoidance list: "Avoid non-goal corners, boundary traps, blocked passages, and premature goal placements that prevent later access, unless a verified mechanic makes them recoverable. Use walls to hold one entity still while another moves when input is shared. Respect keys, consumables, fragile paths, and other irreversible prerequisites."

## 4. Execute, verify, and conserve turns

**Covers:** chunk new section 4 (p. 41, truncated)

- "Keep an exact short route to the next setup square; count steps so you do not overshoot. Reuse verified local maneuvers instead of improvising each repetition."
- "Budget walking, tests, toggles, failed moves, and recovery—not just object movement."
- "Replan before spending turns on a route you already know cannot finish within budget."
- Replaced old "Budget and completion" guidance, which had added: "If stuck, identify the precise obstacle or untested assumption, then choose one targeted experiment or alternative plan" and "A deadlocked object is evidence of a bad move, not evidence that the objective has changed: recover promptly"; and "After an apparent goal is reached without a win, inspect remaining objects, uncovered targets, required exit occupancy, and possible additional conditions."

**Covers:** chunk 14-40-button-from-a-useful-adjacent.md, pp. 40–41 of the learned player-playbook artifact (old `-` lines vs rewritten `+` sections 2–4).
