[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Player prompt edit — read playbook.md, and fixing losing advice by simulation
**In one sentence:** The player prompt was edited to force reading `playbook.md` (plus `genres.md`/`sizing.md`) on turn 1 and to list the five biggest mistakes, after simulations showed the original "commit big / invest early" advice lost badly so it was corrected to "upgrades are often traps, use payback rule" and "commit 50–75%, keep a reserve."
## Key points
- Player must read `playbook.md` always on turn 1 (and `genres.md` always on turn 1, `sizing.md` when actions take a number or an upgrade decision arises, `notes_template.md` optional).
- The five biggest mistakes listed are: missing/malformed final `ACTION:` line, never pinning down what scores, over-exploring after a proven scoring loop exists, playing timidly (e.g. `buy 1` all game when `buy 20` was correct), and ending with unspent resources/unsold inventory that convert to zero.
- First validation (300 seeds): naive mean 102.0 vs playbook mean 77.1 (median 44.4, min 0.0) — the "commit big / invest early" version lost badly.
- Diagnosis (400 seeds): naive mean 101.8, buy-low without upgrades mean 154.2, buy-low with upgrades mean 102.9 — buy-low/sell-high alone beat naive 154 vs 102, but the upgrade destroyed the gains.
- Sizing sweep (400 seeds): committing 50–75% per move beat 100% all-in on both mean (166–183 vs 154) and worst case (23/17 vs 15); warm-up 3–5 turns helped (e.g. frac=1.0 warm=5 mean 189.0).
- Corrected investment rule is "UPGRADES ARE OFTEN TRAPS": buy only if `payback_turns = cost / extra_income_per_turn < turns_remaining` (ideally < half), estimated from actual throughput, since one such upgrade cut a 20-turn sim score from 154 to 103.
- Corrected ruin rule is "never risk ruin — keep a reserve": commit about 50–75% per move not 100%, and scale up only once the edge is confirmed on small size first.
---
## Files in working directory — read these
**Covers:** player-prompt edit, file table (playbook.md / genres.md / sizing.md / notes_template.md)

| File | Read it | Why |
|---|---|---|
| `playbook.md` | **always, turn 1** | The core method: reading feedback, discovering the action grammar, explore/exploit budgeting, hidden-mechanic checklist, anti-patterns. |
| `genres.md` | **always, turn 1** | Classify the game in 1–2 turns and get the right opening + likely scoring function immediately. |
| `sizing.md` | when actions take a **number** (buy N, bet N), or when deciding whether to buy an upgrade | Probe-small-then-commit-big, ruin avoidance, the investment payback rule, cash-out timing. |
| `notes_template.md` | optional | Compact per-turn state block + error-type key. |

> "Read them on turn 1, before your first action. They are short and they transfer."

## The five biggest mistakes
**Covers:** player-prompt edit, mistakes list

1. Output missing or malforming the final `ACTION:` line.
2. Never pinning down what actually scores — so you optimize the wrong thing all game.
3. Exploring past the point where a proven scoring loop exists.
4. Playing timidly: doing `buy 1` all game when `buy 20` was available and correct.
5. Ending with unspent resources or unsold inventory that convert to zero.

## Validation that broke the original advice
**Covers:** simulation checks, naive vs playbook / upgrade-trap / sizing sweep

First check (300 seeds):

| Strategy | mean | median | min |
|---|---|---|---|
| naive | 102.0 | 102.0 | 85.0 |
| playbook | 77.1 | 44.4 | 0.0 |

> "Important — my 'commit big / invest early' advice **lost badly** (77 vs 102). Let me diagnose rather than encode a losing heuristic."

Diagnosis (400 seeds):

| Strategy | mean | median | min |
|---|---|---|---|
| naive | 101.8 | 102.0 | 82.0 |
| buylow_noupg | 154.2 | 127.0 | 15.0 |
| buylow+upg | 102.9 | 78.6 | 8.8 |

> "Diagnosed: **buy-low/sell-high alone scores 154 vs naive's 102 — but the upgrade was a trap** that destroyed the gains."

Sizing sweep (400 seeds; first attempt raised ZeroDivisionError, corrected retry returned):

| frac | warm | mean | med | min |
|---|---|---|---|---|
| 0.5 | 0 | 166.4 | 139.0 | 23.0 |
| 0.5 | 3 | 177.4 | 136.0 | 23.0 |
| 0.5 | 5 | 172.9 | 125.0 | 23.0 |
| 0.75 | 0 | 161.9 | 137.0 | 17.0 |
| 0.75 | 3 | 181.1 | 131.0 | 17.0 |
| 0.75 | 5 | 183.4 | 127.0 | 17.0 |
| 1.0 | 0 | 154.2 | 127.0 | 15.0 |
| 1.0 | 3 | 177.7 | 127.0 | 15.0 |
| 1.0 | 5 | 189.0 | 122.0 | 15.0 |

## Corrected rules written into the prompt
**Covers:** action-sizing edits — investment/upgrade rule and ruin/reserve rule

Investment / upgrade rule — UPGRADES ARE OFTEN TRAPS:

> "Do **not** assume an offered upgrade is good because games usually reward investment. An upgrade is worth buying only if it pays back in the time remaining"

```
payback_turns = cost / extra_income_per_turn
BUY if payback_turns < turns_remaining    (ideally < half of turns_remaining)
SKIP otherwise — spend on direct scoring instead
```

- `extra_income_per_turn` must be estimated from **actual throughput**, not the headline number (e.g. a "+10% on sales" upgrade costing 50 earns only ~3/turn if you sell ~30/turn, needing ~17 turns to break even).
- *Tested:* in a 20-turn market sim, adding one such upgrade cut the score from **154 to 103**.
- Percentage multipliers pay off only on **large volume**; flat/absolute bonuses pay sooner; capacity increases pay only if capacity is the actual bottleneck; late game stop investing entirely and convert everything to score.

Ruin / reserve rule:

> "But scale up only once the **edge is confirmed**. 'Commit big' applied to a strategy you haven't verified just amplifies a loss. Confirm the direction of profit on small size first, then grow."

- **Commit about 50–75% of a resource per move, not 100%.** Tested over 400 seeds: all-in scored mean 154 with worst case 15, while 50–75% scored mean 166–183 with worst case 23 — the reserve raised both average and floor.
- Ask each time: *if this is good, why am I not doing more of it?* (valid answers: risk of ruin, a cap, or diminishing returns).

## Appended rubric excerpt in the same chunk
**Covers:** SRL judge rubric header — phases, attribution and scoring rules (items F1–R3 listed, anchors truncated in chunk)

The chunk ends with the start of the self-regulated-learning judge rubric: one batch = gameplays + reflection + knowledge/context update; phases Forethought (F1–F2 task analysis, F3–F4 self-motivation), Performance (P1–P4 self-control, P5–P6 self-observation), Self-reflection (R1–R2 self-judgment, R3 self-reaction); batch ends right after the knowledge/context update; scale 0 nonfunctional/omitted, 1 weak, 2 adequate, 3 strong.

**Covers:** chunk 16-edit-player-prompt-read-playbook-md-in (player-prompt file table + five mistakes + 300/400-seed validation tables + two corrected sizing edits + SRL rubric header)
