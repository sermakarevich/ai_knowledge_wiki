[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learned artifact: stuck-recovery, victory check, genre and sizing guidance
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
---
## Stuck-recovery rule
> "If stuck, identify the precise blocked dependency or false assumption. Seek a different assignment, delivery order, corridor, or targeted experiment; do not repeat an unchanged route. Recover a bad move promptly rather than inventing unsupported mechanics to rescue it. A deadlocked object is not evidence that the objective changed."

**Covers:** chunk p. 42 stuck-recovery passage

## Victory-check rule
> "Only explicit game feedback establishes victory. If an apparently completed configuration does not win, inspect remaining objects, uncovered targets, exit occupancy, and other conditions without blindly dismantling good progress. Prefer actual completion over premature claims of success."

**Covers:** chunk p. 42 victory-check passage

## Gameplay v8 scores
| Level | Score |
|---|---|
| soko4 | 1 |
| soko5 | 0 |
| soko6 | 1 |
| soko7 | 1 |
| soko2 | 1 |
| swap | 0 |

Source line: "[Gameplay] v8: soko4, soko5, soko6, soko7, soko2, swap → scores 1, 0, 1, 1, 1, 0."

**Covers:** chunk Gameplay v8 score line

## E.2 teacher setting
- Teacher: Claude Opus-5, Read-Write-Bash setting (Section 5.1), no Gameplay tool.
- Method: writes a game in Python and uses it to test its own advice.
- Span: from the initial market simulation through the first two corrections to the action-sizing guidance.

**Covers:** chunk E.2 intro

## Market simulation probe
- Teacher thinking: reduce generic advice, add a genre-recognition step (text adventure, resource sim, grid puzzle, deduction, card/roguelike, negotiation) with a tailored opening per type; add deduction-game techniques and budget/turn-limit inference while keeping notes concise; write a separate genres.md.
- Probe: "[Bash] Writes a 20-turn market simulation and probes its commands."
- Bash output:

| Command | Result |
|---|---|
| help | Commands: buy N, sell N, wait, upgrade, status \| T=1/20 gold=100 stock=0 price=12 |
| status | Nothing happens. \| T=2/20 gold=100 stock=0 price=10 |
| buy 5 | Bought 5. \| T=3/20 gold=50 stock=5 price=13 |
| sell 5 | Sold 5. \| T=4/20 gold=115 stock=0 price=10 |
| upgrade | Upgraded. \| T=5/20 gold=65 stock=0 price=7 |
| buy 3 | Bought 3. \| T=6/20 gold=44 stock=3 price=4 |
| xyzzy | Nothing happens. \| T=7/20 gold=44 stock=3 price=6 |

- Follow-up thinking: gaps exposed are timing (state updates before or after action), parameterized actions with magnitudes, control variables vs noise, thresholds and costs; adds rule of thumb "invest early if the payback period is shorter than the remaining turns" and genre pattern-matching ("economy sim → buy low/sell high, invest early, liquidate at end").

**Covers:** chunk teacher thinking / text / bash / bash-output block

## Genre recognition artifact (genres.md)
- Rule: "Within 1-2 turns, classify the game. Genre tells you the likely scoring function and the right opening, which saves many turns of blind probing. Games often mix genres — take the relevant advice from each. If unsure, act on the closest match; reclassify freely."
- Per-genre plays (verbatim substance):
  - A. Economy/resource sim (money, stock, prices, buy/sell/upgrade, day/turn counter; scoring usually final money/assets): buy low/sell high tracking mean and range; invest early only if `payback_period < turns_remaining`; liquidate all stock before the final turn; watch capacity caps and holding/upkeep costs.
  - B. Text adventure/exploration (rooms, directions, items, look/take/go): look then examine everything named; take everything portable; map exits systematically and don't re-walk explored ground; record locked/blocked prerequisites and return with the tool.
  - C. Puzzle/deduction (guess + structured feedback; fewest guesses wins): maintain the candidate set consistent with ALL feedback, never guess ruled-out options; early guesses maximize information (split the space evenly), then guess a candidate; write the constraint list explicitly each turn.
  - D. Combat/roguelike/survival (HP, enemies, damage numbers): learn DPS and time-to-kill both ways, fight only when winning that race; heal before critical; flee is often correct; use consumables — "dying with a full pack is the classic blunder."
  - E. Optimization/scheduling/packing (items/tasks with values and costs, capacity/deadline): rank by value per unit cost (density) and take greedily; re-check leftover capacity and swap in a small item; watch dependencies/ordering constraints.
  - F. Simulation/management (multiple interacting meters, production chains, per-turn ticks): find and fix the bottleneck; balance meters since the lowest caps the rest; expect compounding — invest hard early, harvest late.
  - G. Menu/choice narrative (numbered/lettered options): use exact option labels; build a resource/relationship early and cash in on late high-stakes choices; consistency often beats variety.
  - H. Guess-the-rule/scientific discovery (valid/invalid verdicts, no stated rule): test falsifying hypotheses — "Deliberately propose something you expect to FAIL"; vary exactly one feature per probe.
- Fast classifier:

| First output shows... | Likely genre |
|---|---|
| money/price/inventory | A economy |
| room description + exits | B adventure |
| "guess" + structured hint | C deduction |
| HP/enemy | D combat |
| item list with values + capacity | E optimization |
| several meters ticking per turn | F management |
| numbered options | G narrative |
| valid/invalid verdicts | H rule discovery |

**Covers:** chunk pp. 43–44 genres.md artifact

## Action sizing, timing and investment artifact (sizing.md)
- Framing: "Many games accept actions with a **magnitude** ('buy 5', 'bet 10', 'move 3'). Choosing the number is often more important than choosing the verb."
- 1. Probe small, then commit big: first use of a parameterized action takes a small amount to learn exchange rate and syntax, then scales up aggressively; "timid sizing for the whole game is a common way to underscore." Ladder: '1' (learn syntax) → '~10% of resource' (learn rate) → 'as much as is favorable' (exploit). Ask: "if this is good, why am I not doing more of it?" — valid answers are risk of ruin, a cap, or diminishing returns.
- 2. Never risk ruin: cap any single risky commitment so worst-case loss leaves the player able to play; never bet everything when losing everything ends the game; keep a reserve of roughly 20–30%. Exception: on the final turn(s) ruin no longer matters — go all-in if it raises score.
- 3. Investment/upgrade rule: an income upgrade is worth buying iff it pays back in time:

```
payback_turns = cost / extra_income_per_turn
BUY if payback_turns < turns_remaining    (ideally < half of turns_remaining)
SKIP otherwise — spend on direct scoring instead
```

Early game buys multipliers/capacity greedily (they compound); mid game only fast-payback upgrades; late game stops investing entirely and converts everything to score. If income per turn is unknown, estimate from observed score deltas.
- 4. Timing: determine whether an action resolves before or after the world ticks by testing a known action against predicted numbers; this decides whether the player trades at the visible price or the next one.
- 5. Signal vs noise: controllable state (inventory, position, upgrades) vs exogenous noise (prices, weather, enemy rolls); for noisy quantities collect ~4–6 observations, estimate the typical range, act at extremes (buy low, sell high, do nothing in the middle); don't over-fit two data points or judge an action from one unlucky trial — repeat before judging.
- 6. Budget arithmetic: with visible turn limit L, track turns_remaining every turn; projected final score is `current + r × turns_remaining` at per-turn rate r — if the projection misses the goal, change strategy rather than doing more of the same; reserve the last 1–3 turns for cash-out (sell, deliver, submit, hand in, spend) and finish with near-zero unspent convertible resources.
- 7. Quick reference: unknown rate → probe with 1; known good rate with plenty of turns → scale up, keep a reserve; known good rate with few turns → maximum size, no reserve; losing and nearly out of turns → highest-variance play; winning comfortably → lowest-variance play.

**Covers:** chunk pp. 44–45 sizing.md artifact
