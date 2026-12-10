> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Teacher Timelines: Claude Opus, GPT, and GLM Seeds (Figures 27–34)

**In one sentence:** This chunk is a figure appendix showing per-game total win rates and gameplay-indexed timelines (Win / Loss / No Artifacts / Artifacts / Update events) for Claude Opus 4.6 (seeds 1–3), GPT 5.6-Sol (seeds 1–3), and GLM 4.7 (seeds 1–2), plus the opening of Appendix E with a GPT-6 Astra teacher excerpt comparing artifact versions v6–v8 on held-out levels across gameplays 33–54.

## Key points

- Figure 27 (Opus 4.6, seed 1) lists ~36 named tests with total win rates, mostly 100%, with lows at test_hard4 0%, test_adv8 43%, test_weird1 50%, test_weird3 50%, test_tricky3 70%, test_tricky4 67%, test_stress7 71%, test_game2 75%, and test_novel2 75% over a gameplay axis of 0–80.
- Figure 28 (Opus 4.6, seed 2) shows the same legend (Win / Loss / No Artifacts / Artifacts / Update) but the chunk text carries no per-game rows, only the caption, page number 33, and a gameplay axis.
- Figure 29 (Opus 4.6, seed 3) lists ~90 test_game entries over a 0–120 gameplay axis, mostly 100%, with zeros at test_game15, test_game17, test_game18, test_game20, test_game27 (v1), test_game37, test_game45, test_game50, test_game59, test_game76, plus partials at test_game5 60%, test_game7 75%, and test_game16 75%.
- Figures 30–32 (GPT 5.6-Sol, seeds 1–3) use train/test game names rather than the Opus test_game suite: seed 1 lists train1–train9 (train7 at 50%) over ~10 gameplays; seed 2 lists test_soko, test_collect, test_soko2 at 100%, test_soko3 at 50%, test_action at 100% over ~20 gameplays; seed 3 lists testgame, testgame2, actiongame at 100%, multiplayer at 75%, microban and pullgame at 100%.
- Figures 33–34 (GLM 4.7, seeds 1–2) show broader custom suites: seed 1 has 22 named tests over a 0–120 gameplay axis with lows at test_3crate 0%, test_3crate_easy 0%, test_maze 0%, test_harder 43%, test_undo 67%, test_order 67%, test_game3 81%, and test_complex_sok 89%; seed 2 lists 32 named tests over a 0–60 gameplay axis, all 100% except gravity_drop 0% and multi_mechanic 0%.
- Appendix E opens qualitative examples from teacher sessions, noting bold text provides explanatory labels and summaries of long Bash outputs, with tool-call and thinking tags shaded.
- Excerpt E.1 is a GPT-6 Astra teacher session in the canonical setting (Section 3.4) covering gameplays 33–54, where the teacher built a Sokoban level generator with a BFS solver (random seed 42) producing soko0–soko3 and refers to artifact versions v6, v7, v8.

---

## Figure 27: Timeline for Claude Opus 4.6, seed 1

**Covers:** Figure 27, Opus 4.6 seed 1, gameplay axis ~0–80

Legend: Win, Loss (listed as "Opus 4.6, seed 2" in the extracted header row), No Artifacts, Artifacts, Update.

| Test | Total win rate | Test | Total win rate |
|---|---|---|---|
| test_game | 100% | test_stress2 | 100% |
| test_game2 | 75% | test_stress3 | 100% |
| test_game4 | 100% | test_stress5 | 100% |
| test_game6 | 100% | test_stress7 | 71% |
| test_game7 | 100% | test_final1 | 100% |
| test_game8 | 100% | test_weird1 | 50% |
| test_game9 | 100% | test_weird2 | 100% |
| test_hard1 | 100% | test_weird3 | 50% |
| test_hard2 | 100% | test_weird4 | 100% |
| test_hard4 | 0% | test_adv1 | 100% |
| test_hard5 | 100% | test_adv2 | 100% |
| test_hard6 | 100% | test_adv4 | 100% |
| test_tricky1 | 100% | test_adv5 | 100% |
| test_tricky3 | 70% | test_adv7 | 100% |
| test_tricky4 | 67% | test_adv8 | 43% |
| test_final_edge1 | 100% | test_novel2 | 75% |
| test_final_edge2 | 100% | test_novel3 | 100% |
| test_edge2 | 100% | test_novel4 | 100% |

## Figure 28: Timeline for Claude Opus 4.6, seed 2

**Covers:** Figure 28, Opus 4.6 seed 2, page 33

No per-game rows are present in the chunk text for this figure; only the caption "Figure 28: Timeline for Claude Opus 4.6, seed 2.", the legend entries (Win / Loss / No Artifacts / Artifacts / Update), and a gameplay axis.

## Figure 29: Timeline for Claude Opus 4.6, seed 3

**Covers:** Figure 29, Opus 4.6 seed 3, gameplay axis 0–120, page 34

Legend: Win, Loss, No Artifacts, Artifacts, Update.

| Test | Total win rate | Test | Total win rate |
|---|---|---|---|
| test_game | 100% | test_game45 | 0% |
| test_game2 | 100% | test_game46 | 100% |
| test_game3 | 100% | test_game47 | 100% |
| test_game4 | 100% | test_game49 | 100% |
| test_game5 | 60% | test_game50 | 0% |
| test_game6 | 100% | test_game51 | 100% |
| test_game7 | 75% | test_game52 | 100% |
| test_game8 | 100% | test_game53 | 100% |
| test_game9 | 100% | test_game54 | 100% |
| test_game10 | 100% | test_game55 | 100% |
| test_game11 | 100% | test_game56 | 100% |
| test_game12 | 100% | test_game57 | 100% |
| test_game13 | 100% | test_game58 | 100% |
| test_game14 | 100% | test_game59 | 0% |
| test_game15 | 0% | test_game61 | 100% |
| test_game16 | 75% | test_game62 | 100% |
| test_game17 | 0% | test_game63 | 100% |
| test_game18 | 0% | test_game64 | 100% |
| test_game19 | 100% | test_game65 | 100% |
| test_game20 | 0% | test_game66 | 100% |
| test_game21 | 100% | test_game67 | 100% |
| test_game25 | 100% | test_game68 | 100% |
| test_game26 | 100% | test_game70 | 100% |
| test_game27 (v1) | 0% | test_game71 | 100% |
| test_game28 | 100% | test_game72 | 100% |
| test_game29 | 100% | test_game73 | 100% |
| test_game27 (v2) | 100% | test_game75 | 100% |
| test_game32 | 100% | test_game76 | 0% |
| test_game31 | 100% | test_game77 | 100% |
| test_game33 | 100% | test_game78 | 100% |
| test_game34 | 100% | test_game79 | 100% |
| test_game35 | 100% | test_game80 | 100% |
| test_game36 | 100% | test_game81 | 100% |
| test_game37 | 0% | test_game82 | 100% |
| test_game38 | 100% | test_game83 | 100% |
| test_game39 | 100% | test_game84 | 100% |
| test_game40 | 100% | test_game85 | 100% |
| test_game41 | 100% | test_game86 | 100% |
| test_game42 | 100% | test_game87 | 100% |
| test_game43 | 100% | test_game88 | 100% |
| test_game44 | 100% | test_game89 | 100% |
| test_game90 | 100% | test_game91 | 100% |

## Figures 30–32: Timelines for GPT 5.6-Sol, seeds 1–3

**Covers:** Figures 30–32, pages 34–35

Seed 1 (gameplay axis ~10):

| Test | Total win rate |
|---|---|
| train1 | 100% |
| train2 | 100% |
| train3 | 100% |
| train4 | 100% |
| train5 | 100% |
| train6 | 100% |
| train7 | 50% |
| train8 | 100% |
| train9 | 100% |

Seed 2 (gameplay axis ~0–20):

| Test | Total win rate |
|---|---|
| test_soko | 100% |
| test_collect | 100% |
| test_soko2 | 100% |
| test_soko3 | 50% |
| test_action | 100% |

Seed 3:

| Test | Total win rate |
|---|---|
| testgame | 100% |
| testgame2 | 100% |
| actiongame | 100% |
| multiplayer | 75% |
| microban | 100% |
| pullgame | 100% |

All three carry the legend: Win / Loss / No Artifacts / Artifacts / Update.

## Figures 33–34: Timelines for GLM 4.7, seeds 1–2

**Covers:** Figures 33–34, pages 36–37

Seed 1 (gameplay axis 0–120):

| Test | Total win rate |
|---|---|
| test_game | 100% |
| test_game2 | 100% |
| test_game3 | 81% |
| test_collect | 100% |
| test_keydoor | 100% |
| test_harder | 43% |
| test_collection | 100% |
| test_hazard | 100% |
| test_action | 100% |
| test_complex_sok | 89% |
| test_ice | 100% |
| test_match3 | 100% |
| test_simple_collect | 100% |
| test_tight | 100% |
| test_undo | 67% |
| test_keydoor2 | 100% |
| test_3crate | 0% |
| test_3crate_easy | 0% |
| test_catch | 100% |
| test_maze | 0% |
| test_simple_maze | 100% |
| test_cross | 100% |
| test_unusual | 100% |
| test_order | 67% |

Seed 2 (gameplay axis 0–60):

| Test | Total win rate |
|---|---|
| sokoban_simple | 100% |
| toggle_switches | 100% |
| collect_gems | 100% |
| sokoban_multi | 100% |
| frog_spikes | 100% |
| sokoban_harder | 100% |
| action_push | 100% |
| color_swap | 100% |
| action_required | 100% |
| chase_flee | 100% |
| action_gate | 100% |
| key_lock | 100% |
| sokoban_two | 100% |
| clone_machine | 100% |
| push_unlock | 100% |
| maze_runner | 100% |
| action_maze | 100% |
| sokoban_challenge | 100% |
| must_action | 100% |
| gravity_drop | 0% |
| collect_exit | 100% |
| double_gate | 100% |
| push_order | 100% |
| multi_mechanic | 0% |
| open_push | 100% |
| match_three | 100% |
| enemy_patrol | 100% |
| transform_walk | 100% |
| sokoban_switch | 100% |
| destroy_push | 100% |
| pattern_clear | 100% |
| push_collect | 100% |

## Appendix E: Qualitative examples (opening)

**Covers:** Appendix E through E.1, GPT-6 Astra teacher gameplays 33–54

Verbatim setup quotes from the chunk:

> "We include two selected excerpts from teacher sessions. Bold text provides explanatory labels for actions, and summaries of long Bash outputs for readability. Tool-call and thinking tags have a shaded background."

> "This excerpt is from a GPT 6-Astra teacher session in the canonical setting (Section 3.4). Earlier in the session, the teacher wrote a Sokoban level generator with a BFS solver (random seed 42) and used it to produce soko0–soko3. The teacher refers to its own artifact versions as v6, v7, and v8. The segment covers gameplays 33–54."

First logged lines of the excerpt:

> "[Gameplay] v6: swap, soko3, soko2, soko0 → scores 1, 0, 0, 1."

Thinking label: **Evaluating model stability**, followed by the teacher noting model stability "isn't monotonic" and that it needs "multiple evaluations for a full sample comparing the baseline," looking across "soko0, soko1, soko2, and soko3" to understand "the changes and effectiveness of the different setups."

> "[Gameplay] No artifacts: soko0, soko1, soko2, soko3 → scores 1, 1, 0, 1."

> "[Bash] Inspects the player's first eight turns on swap, soko2, and soko3 under v6."

Thinking label: **Refining planning strategy** (text cut off in chunk).
