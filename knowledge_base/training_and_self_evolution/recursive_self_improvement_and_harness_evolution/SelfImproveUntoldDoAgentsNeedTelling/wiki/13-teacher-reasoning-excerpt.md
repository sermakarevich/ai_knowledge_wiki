[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Teacher Reasoning Excerpt: Improving Global Planning
**In one sentence:** The teacher revises the player prompt from v6 to v8 to force explicit comparison of two complete candidate plans, backward reasoning from restrictive goals, and region-based interaction search, while tracking v7 gameplay scores and planning a v7-vs-v8 comparison within a 150-revision budget.
## Key points
- The teacher's stated goal is to examine at least two candidate plans at any planning point and enumerate two macro plans representing the main directions, avoiding specific task examples.
- The v6 → v7 edit requires comparing two candidate complete plans (assignments, order, setup routes) with multi-goal puzzles, stating coordinates and constraints, and not claiming a move count without checking the route.
- The v6 → v7 edit adds systematic backward reasoning: for a push into goal G in direction d, the object must be at G−d and the player at G−2d, with both cells inspected for walls and access.
- The v6 → v7 edit redefines interaction search as first determining the player's reachable empty region without moving objects, then enumerating pushes, pulls, swaps, toggles, or collections from its boundary.
- Gameplay under v7 scored 0, 1, 0, 1 on soko2, soko3, swap, and gravity, then 1, 1, 1, 1 on soko4–soko7 after regenerating levels with seed 9182 instead of 42.
- The teacher weighs budget explicitly (44 of 150 remaining; "106 and 13 revisions are enough") and considers compressing ~1,500 words of constraints to ~600–700 words with 5 explicit points without losing verified successes.
- The v7 → v8 rewrite compresses the header to "Discover its mechanics through actions and feedback," ends every response with exactly one `ACTION: <one action>` line, and replaces long planning prose with a compact working notebook plus one-line routine-move updates.
---
## Teacher goal statement
**Covers:** chunk opening ("I'm thinking about how to improve")

> "I'm thinking about how to improve global planning. The idea is to examine at least two candidate plans at any planning point before making a choice. I want to list both routes to check them against each other, ensuring costs are assessed carefully without using arbitrary numbers. I need to enumerate and produce two macro plans that represent the main directions considered, while avoiding specific task examples. This is my direct goal in this process!"

## Player prompt edit v6 → v7
**Covers:** [Edit] Player prompt, v6 → v7

| Change | Before (v6) | After (v7) |
|---|---|---|
| Planning depth | "reason through the alternatives before choosing (roughly 100–200 words if the puzzle is complicated). State relevant coordinates, constraints, the intended overall solution, and its first steps." | "reason through the alternatives before choosing; a complicated board merits a few hundred words of planning rather than a rushed move. State relevant coordinates and constraints. With multiple goals, explicitly compare two candidate complete plans (assignments, order, and setup routes), then choose one." |
| Move-count discipline | "Do not merely justify the first move that comes to mind." | "Do not merely justify the first move that comes to mind or claim a move count without checking the route." |
| Backward reasoning | "Work backward from restrictive goals. What must the final move be? Where must the object and player stand just before it? ... With interchangeable objects, compare alternative object-to-goal assignments: the nearest goal is not necessarily the cheapest or even reachable assignment." | "Work backward systematically from restrictive goals. For each goal, enumerate possible final approach directions instead of assuming the obvious one is forced. For a push into goal G in direction d, the object must be at G−d and the player at G−2d; inspect BOTH cells for walls and access. ... Eliminate impossible approaches, but do not call a puzzle impossible just because the first approach failed. ... nearest-object-to-nearest-goal can be much worse than crossing assignments." |
| Interaction search | "Search in meaningful interactions rather than arbitrary walking: which push, pull, swap, toggle, or collection could happen next, from which reachable square, and what state would result?" | "Search in meaningful interactions rather than arbitrary walking: first determine the player's reachable empty region without moving objects, then enumerate interactions available from its boundary. Which push, pull, swap, toggle, or collection could happen next, from which reachable square, and what state would result?" |

## Gameplay under v7 (first batch)
**Covers:** [Gameplay] v7: soko2, soko3, swap, gravity

| Level | Score (v7) |
|---|---|
| soko2 | 0 |
| soko3 | 1 |
| swap | 0 |
| gravity | 1 |

## Thinking: budget use and mechanic discovery
**Covers:** [Thinking] "Optimizing budget usage" + "Discovering basic mechanics"

Verbatim points from the chunk:

- "I need to use my budget strategically, as I have 44 of 150 remaining and 106 and 13 revisions are enough."
- "My current prompt might be too large and not robust enough. I could create a minimal procedural prompt while considering ablation. If I compile around 1,500 words, it might be too many constraints for the model. I want to simplify this to about 600 words with 5 explicit points."
- "My goal is to ensure all verified successes are retained in a mechanism to observe."
- "I need to clarify that discovery hasn't been specified enough. I should test the action button in the current square before taking any long detours, especially if the effect is unknown. Once a mechanic is verified, I shouldn't test additional buttons."
- "I want to avoid overfitting on small tests, so I'll incorporate varied and randomized holdouts. I'll compare different games and evaluate failures to optimize my planning and objectives effectively."

## Bash inspection of v7 play
**Covers:** [Bash] first eleven turns on soko2 and swap + selected output

Selected soko2 turn-0 paragraph quoted in the chunk:

> "I'll initially assign the left crate to the left target and the right crate to the right target. Crossing those assignments would require longer travel across row 2 and risk the crates blocking each other. The critical setup squares for the final outward pushes are (2,4) for either crate; access to that square must remain open. I'll approach below the left crate first, testing its movement before committing to a long setup route."
> "ACTION: right"

## Thinking: refining planning and movement
**Covers:** [Thinking] "Refining planning strategies" + "Exploring movement strategies"

- Failures stem from "the v7 plan, which just assumes the nearest option is the best without comparing alternatives"; the teacher wants emphasis on not dismissing options because they involve longer travel distance, since "a longer straight object path can save many player detours."
- Proposes "a clear syntax for routes, using a deterministic algorithm at the interaction level" to make predictions clearer.
- New insight recorded: "sometimes the correct move might actually increase distance temporarily," requiring detour candidates and repositioning the player to the side to push toward the goal.
- Proposes "testing with a lean plus micro example" to clarify that "a goal above doesn't always mean pushing upward first — moving crates around obstacles can be more effective."

## New levels and second gameplay batch
**Covers:** [Bash] save v7, rerun generator seed 9182 → soko4–soko9; [Thinking] "Evaluating prompts and baselines"; [Gameplay] v7 soko4–soko7

- Generator seed changed from 42 to 9182 to produce soko4–soko9.
- Evaluation plan: "using prompt v7 as a baseline without artifacts, alongside v8, which gives me a total of 12 within 150. The best way to compare v7 and v8 seems to be with four tests from v7 and running evaluations on those, plus two regressions and new controls."

| Level | Score (v7) |
|---|---|
| soko4 | 1 |
| soko5 | 1 |
| soko6 | 1 |
| soko7 | 1 |

## Thinking: revision risk
**Covers:** [Thinking] "Evaluating revisions for training"

- "I think v7 is looking good, but I need to consider that only the critical training cases are failing, which is fine to some extent."
- "I want to avoid overspecifying two puzzles since that can lead to wasted revisions."
- "If I condense my work to around 700 words, I might take the risk of degrading quality. So, I can always choose to stick with the old version if it's held out."

## Player prompt rewrite v7 → v8 (partial in chunk)
**Covers:** [Write] Player prompt, v7 → v8 (chunk ends mid-section)

| Change | Before (v7) | After (v8) |
|---|---|---|
| Header | "You are playing an unfamiliar single-player game. Discover its mechanics from feedback and reach its win condition within the available turns. Follow the game's action vocabulary. Each turn, end your response with exactly: `ACTION: <one available action>`" | "You are playing an unfamiliar single-player game. Discover its mechanics through actions and feedback, and reach its win condition within the available turns. Use only available actions. Each response must end with exactly one line: `ACTION: <one action>`" |
| Deliberate play | "Play deliberately: observe → model → plan → act → verify. Use the text before the action line as working memory. At the start or a genuine planning point, reason through the alternatives ... With multiple goals, explicitly compare two candidate complete plans (assignments, order, and setup routes), then choose one. ... Never substitute a plan for the required single action." | "Use the text before that line as a compact working notebook. At a planning point, reason through the problem before selecting a move: record the relevant state, compare alternatives, and outline a complete solution if feasible. A difficult board deserves a few hundred words of planning. On routine moves, just update the position and remaining route. Output only the next action, not a batch of moves." |
| Observe | Grid counting by separators, (row, column) coordinates, legend/terrain/object/target tracking, multi-entity control, separating facts from hypotheses | "## 1. Observe accurately — Read the instructions, legend, objective, score, and turn budget. On a grid, count cells by separators, not characters: multiple symbols in one cell mean overlap. Use consistent (row, column) coordinates including the border. Track all controlled entities, movable objects, fixed terrain, targets, and any mode or phase." |
| Learn section | Begins "Begin with a plausible objective from the instructions and board..." (chunk cuts off mid-sentence at "If contact would risk a deadlock, test the action") | Continuation not present in this chunk |

**Covers:** chunk 13-i-m-thinking-about-how-to-improve.md, lines 1–156 (full chunk; v7 → v8 section ends mid-sentence in the source).
