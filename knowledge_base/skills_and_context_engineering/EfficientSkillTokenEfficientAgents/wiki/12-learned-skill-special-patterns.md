[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learned Skill: Special Patterns and Edge Cases
**In one sentence:** The learned skill adds narrow special-case rules (lamp tasks, two-object goals, strict no-loop failure handling) plus paired trajectories showing EfficientSkill fixes no-code loops, unsaved exits, room wandering, and code-retry waste.
## Key points
- Lamp/light tasks: take X then put it on diningtable, and never search for a lamp.
- Two-X goals: put the first object; fetch a second only if the goal did not complete.
- "You can't see any X" means X does not exist — never retry it or guess other numbers.
- Failed puts follow a one-pass ladder (next mapped destination → in-place state change → replacement object from elsewhere → stop), never repeating a put at the same receptacle more than twice and never cycling close/open, re-heat, or revisits, with a budget of about 12 turns.
- On SpreadsheetBench (12,130 turns), EfficientSkill cuts Gemini 3.8 Flash unexecuted turns from 26.1% (763/2,923) to 14.1% (338/2,398) with 60% fewer 20-turn timeouts (45 → 18), and cuts Grok 4.1 Fast unsaved exits from 51/280 (18.2%) to 9/280 (3.2%).
- On ALFWorld spoon-on-table task, alias matching (spoon → ladle) plus start-at-countertop-1 and clean-in-place finishes in 5 turns vs 21, cutting output tokens 96.3% (5,206 → 195) and input tokens 86.8% (49,167 → 6,479).
- On MATH-500 (10,304 runs), single-turn symbolic solves pass 78.7% at 3,363 tokens vs 75.4% at 15,316 tokens (4.6× higher) for multi-turn Python/SymPy; EfficientSkill shifts Gemini 3.8 Flash mean turns 1.76 → 1.04 and Gemma 4 26B 1.70 → 1.19.
---
## Special patterns
**Covers:** learned skill content: special patterns and edge cases

- **Lamp/light tasks:** "take X, then put it on diningtable. Never search for a lamp."
- **Two X:** "put the first one. Fetch a second only if the goal did not complete."

## Failure handling (strict, no loops)
**Covers:** learned skill content: special patterns and edge cases

- **"You can't see any X":** "X does not exist. Never retry it or guess other numbers."
- **A put did not complete the goal:** "take the object back and go down this ladder once each: 1. The next mapped destination (another instance or type). 2. A different state change in place (the required one again if skipped; otherwise cool for food, clean otherwise), then put. 3. If the object was originally taken from the destination itself, look for another matching object elsewhere, apply the state change, then put. 4. Stop."
- **"Never repeat** a put at the same receptacle more than twice."
- **"Never cycle** close/open, re-heat, or revisit an already-checked location."
- **"Budget:** about 12 turns. After that, or once every location has been checked, stop."

## Side-by-side trajectory comparisons (Appendix E)
**Covers:** learned skill content: special patterns and edge cases

- Compares held-out test trajectories under EVOSKILL (A*) and EFFICIENTSKILL (S*) on the same tasks across SPREADSHEETBENCH, ALFWORLD, and MATH-500 (§6).

## E.1 SpreadsheetBench: stopping no-code loops and unsaved submissions
**Covers:** learned skill content: special patterns and edge cases

- Across 12,130 evaluated turns (10,730 in the 4 × 2 × 280 main test matrix plus seed and ablation runs), "two failure modes drive most accuracy losses under verbose, helper-free skills."
- Gemini 3.8 Flash: EVOSKILL's "1,271-word SKILL.md and empty tools.py leave 26.1% of turns (763/2,923) without executable code (27% following another no-code turn) while inline scripting errors raise next-turn error rates from 5.8% to 10.4%"; EfficientSkill "cuts unexecuted turns to 14.1% (338/2,398: 311 code-free completion turns and 27, or 1.1%, non-empty prose turns) and cuts 20-turn timeouts by 60% (45 → 18)."
- Grok 4.1 Fast: "long Turn-1 plans under EVOSKILL emit the completion signal before saving on 51/280 runs (18.2%, 0% pass)"; EfficientSkill "cuts unsaved exits to 9/280 (3.2%) and recovers 40 of those 51 tasks (+49-task net gain)."

| | EVOSKILL (A*) — Task 15380, Gemini 3.8 Flash | EFFICIENTSKILL (S*) — Task 15380, Gemini 3.8 Flash |
|---|---|---|
| Result | FAIL: 20 turns, 36,669 out tok, 134,553 in tok | PASS: 6 turns, 11,708 out tok, 25,629 in tok |
| Story | Hits naive-code bug at Turn 6 ("01" falsely matches "2014" → "JAN"), stalls across 9 prose-only turns (22,852 output tokens), times out at Turn 20 without saving | Mandatory-code rules keep every turn executable, catch the "2014" collision at Turn 3, save verified labels by Turn 6 (−68.1% output, −81.0% input tokens) |
| Total | 32,027 reasoning + 4,642 visible (9 unexecuted turns) = 36,669 | 10,070 reasoning + 1,638 visible (0 unexecuted turns) = 11,708 |

- Task 15380: extracts two-digit campaign codes from A3:A14 (e.g., "2014_09_D2_Reminder_EN" → "09"), maps via named ranges codes2 (D3:D14) and month (E3:E14), writes month labels ("SEP", ..., "NOV") to B3:B14.
- Same Task 15380 on Claude Opus 5.5 with EfficientSkill "finishes in 3 turns (468 output, 7,954 input tokens: 16-tok inspect, 440-tok compute-and-verify, 12-tok submit)."

| | EVOSKILL (A*) — Task 36191, Grok 4.1 Fast | EFFICIENTSKILL (S*) — Task 36191, Grok 4.1 Fast |
|---|---|---|
| Result | FAIL: 1 turn, 14,649 out tok, 2,173 in tok | PASS: 2 turns, 2,597 out tok, 3,940 in tok |
| Story | Task strips trailing emails from Column B names (e.g., "Sam Landon sam@BTR.com" → "Sam Landon") to Column C; 14,649 Turn-1 output tokens (14,152 visible), inline inspection script crashes, trailing plan emits completion signal, ends on untouched file | tools.py inspection helper prints A1:C3 and reminds agent no edits saved yet; verified 2-turn solve (−82.3% output tokens) |
| Total | 497 reasoning + 14,152 visible = 14,649 | 2,429 reasoning + 168 visible = 2,597 |

## E.2 ALFWorld: targeted search vs. wandering
**Covers:** learned skill content: special patterns and edge cases

- "On ALFWORLD, actions are short (4–15 tokens), so token cost comes mainly from per-turn reasoning and extra room visits."
- Task T20190911_131350_027076 ("put clean spoon on the table"), Gemini 3.8 Flash: under EVOSKILL "sees ladle 1 on countertop 1 at Turn 2 but walks past it looking for a literal spoon, checks 7 other receptacles (Turns 3–11) and 4 nonexistent IDs (Turns 12–15), and spends 5,083 reasoning tokens before returning at Turn 16"; under EfficientSkill "three simple rules (start at countertop 1, match aliases like spoon → ladle on sight, and run clean in place) finish in 5 turns, cutting output tokens by 96.3% (5,206 → 195) and input tokens by 86.8% (49,167 → 6,479)."

| Turn | EVOSKILL (A*) PASS: 21 turns, 5,206 out tok, 49,167 in tok | EFFICIENTSKILL (S*) PASS: 5 turns, 195 out tok, 6,479 in tok |
|---|---|---|
| T1 | go to diningtable 1 → empty (115 tok) | go to countertop 1 → sees knife 1, mug 1, ladle 1 (24 tok) |
| T2 | go to countertop 1 → sees ladle 1, walks past it (75 tok) | take ladle 1 (spoon → ladle alias) (44 tok) |
| T3 | go to sinkbasin 1 → empty (138 tok) | clean ladle 1 with sinkbasin 1, in-place (41 tok) |
| T4–T5 | Visits/opens cabinet 1 → plate 1 (159 tok) | T4: go to diningtable 1; T5: put ladle 1 → goal completed (86 tok; T4: 61, T5: 25) |
| T6–T11 | Opens/checks fridge 1, microwave 1, coffeemachine 1, stove 1 (1,475 tok) | (finished at Turn 5) |
| T12–T15 | Guesses nonexistent drawer 1, cabinet 2, garbagecan 1, countertop 2 (1,495 tok) | |
| T16–T21 | Returns, takes ladle 1 (1,284 tok); cleans (245 tok); places at diningtable 1 → goal (220 tok) | |
| Total | 5,083 reasoning + 123 action = 5,206 | 156 reasoning + 39 action = 195 |

- "Ordered fallback locations also lift Claude Opus 5.5 accuracy from 88.9% to 93.2% (12 failed test tasks recovered, 0 lost)."
- Task T20190908_210847_591144 ("Place a warm cup on the counter where the microwave is", microwave on sidetable 1): "EVOSKILL repeatedly re-heats cup 1 and mug 1 until timing out at Turn 25 (3,448 output, 87,486 input tokens), whereas EFFICIENTSKILL heats cup 1 once and checks countertop 1 → diningtable 1 → sidetable 1 in order to pass in 11 turns (590 output, 17,236 input tokens)."

## E.3 MATH-500: direct symbolic solution vs. repeated code retries
**Covers:** learned skill content: special patterns and edge cases

- "Across 10,304 evaluated MATH-500 runs (2,240 in the 4 × 2 × 280 test matrix plus validation and ablation runs), single-turn symbolic solutions pass 78.7% at 3,363 total tokens per solve, whereas multi-turn Python/SymPy runs pass 75.4% at 15,316 tokens (4.6× higher, reflecting both harder problems when models call Python and retry overhead)."
- "EFFICIENTSKILL shifts Gemini 3.8 Flash (T̄: 1.76 → 1.04) and Gemma 4 26B (T̄: 1.70 → 1.19) from code retries to direct Turn-1 derivations while trimming prose restatements."
- test_precalculus_190: Gemini 3.8 Flash under EVOSKILL "spends 4 turns across unreduced SymPy output, a no-code pause, a float check, and a long write-up (2,496 output, 9,946 input tokens)"; under EfficientSkill "it applies trigonometric identities directly in 1 turn (471 output, 1,775 input tokens; −81.1% and −82.2%)."
- test_intermediate_algebra_1354: "Gemma 4 26B fails across 10 malformed tool calls under EVOSKILL (2,336 output, 45,580 input tokens) versus a 1-turn symbolic solve under EFFICIENTSKILL (544 output, 1,643 input tokens)."
- "On single-turn Claude Opus 5.5, EFFICIENTSKILL strips extra prose (792 → 100 output tokens on test_precalculus_190; 522 → 33 on test_intermediate_algebra_1247)."

| Turn | EVOSKILL (A*) PASS: 4 turns, 2,496 out tok, 9,946 in tok | EFFICIENTSKILL (S*) PASS: 1 turn, 471 out tok, 1,775 in tok |
|---|---|---|
| T1 | SymPy sp.simplify(sp.prod(...)) → unreduced radian product (570 tok) | Pairs sin(180°−θ)=sin θ into (sin 20° sin 40° sin 60° sin 80°)², applies sin(3θ) identity → 9/256 → Pass (471 tok; 325 reasoning + 146 visible) |
| T2 | Prose without code block → no output (166 tok) | (finished at Turn 1) |
| T3 | Python float product (0.03515625), checks Fraction(3,16)² = 9/256 (696 tok) | |
| T4 | Full prose proof, final answer 9/256 → Pass (1,064 tok) | |
| Total | 1,527 reasoning + 969 visible = 2,496 | 325 reasoning + 146 visible = 471 |
