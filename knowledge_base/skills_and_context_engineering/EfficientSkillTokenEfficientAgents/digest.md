> [[index|Wiki]] | [[summary|Summary]]
# EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents — Digest

## 1. [[wiki/01-problem-and-motivation|Problem and Motivation: Token-Inefficient Skill Optimizers]]
**In one sentence:** Reflective skill optimizers improve multi-turn agents by revising instructions from rollouts but bloat prompts and trap agents in long error-prone loops, so EfficientSkill uses a two-phase framework — first discover a reliable skill without token penalties, then prune it under an accuracy guard — to cut output tokens by up to 80% while raising accuracy on every benchmark.
- Reflective optimizers revise skill instructions from failed and successful rollouts, but accumulating edge-case rules bloats prompts, inflates token use, and pushes agents into long, error-prone loops.
- Multi-turn cost compounds in two ways: output/reasoning tokens cost up to 5x input rates, and because history is re-sent every turn, cumulative input tokens grow quadratically.
- Repeatedly patching instructions for edge cases over-fits prompts, causing hesitant re-inspection loops, unproductive deliberation turns, and cascading execution errors.
- Penalizing tokens from the start of search stalls optimization near starting accuracy, because an agent beginning with a low-accuracy prompt on an unfamiliar environment needs exploratory instructions and diagnostic steps first.
- Post-hoc compressors such as SkillReducer trim static skill instructions (−27% input tokens) without shortening runtime reasoning or actions (+1.7% output), so they miss multi-turn generation cost.
- EfficientSkill's fix is sequential: Phase 1 repairs failed rollouts from minimal seed S0 without length penalties to reach anchor skill A* with target-model validation accuracy A*; Phase 2 warm-starts from A* and minimizes output tokens under a ≥ 0.90 A* validation gate, yielding concise rules plus zero-implementation-prompt-cost workspace utilities (S*).
- Headline result vs unconstrained EVOSKILL on 4 frontier/mid-tier/open-weight models × MATH-500, ALFWorld, SPREADSHEETBENCH: cuts output tokens on 11 of 12 configurations (by up to 80%) while raising mean accuracy on every benchmark, including +14.3 and +17.5 point gains on SPREADSHEETBENCH with Gemini 3.8 Flash and Grok 4.1 Fast.

## 2. [[wiki/02-algorithm-and-method|Algorithm 1: EfficientSkill Sequential Optimization]]
**In one sentence:** EfficientSkill learns a token-efficient skill S* = (I*, T*) in two sequential phases — unconstrained failure-repair to establish an accuracy anchor, then accuracy-guarded pruning that cuts instructions, bounds turns, and offloads code into compilation-checked utilities.
- Skill is a pair S = (I, T): prompt instructions I plus workspace utilities T (reusable executable functions in the agent's working directory).
- Offloading function bodies into T removes their system-prompt token cost, leaving only compact call signatures in I; runtime output enters observation history.
- Phase 1 (REPAIR, unconstrained) starts from seed S0 = (I0, ∅) and fixes failed rollouts with no token penalty, committing only when validation pass rate A(S') > A*.
- Phase 2 (PRUNE, warm-started from Sacc) tightens prose, bounds turns, and adds compilation-checked T'; it commits only if A(S') ≥ αA* and Eout(S') ≤ (1−δ)Ebest, plus Pareto/accuracy gains ≤1.1Ebest.
- Direct token penalization from S0 is avoided because it suppresses early task learning (cold-start failure); the two-phase order fixes learning first, efficiency second.
- Optimization uses training mini-batches with patience, a reflective meta-optimizer proposing provisional edits S' = (I', T'), and periodic validation checkpoints (4/epoch) that commit or revert to the incumbent.
- Motivation: multi-turn accuracy degrades as early mistakes accumulate in context, stateless APIs replay history at O(T²) input cost, and mid-episode compression can drop critical state and trigger recovery turns.

## 3. [[wiki/03-main-results|Main Results: Test Pass Rate]]
**In one sentence:** EfficientSkill cuts output tokens on 11 of 12 model–benchmark pairs while raising four-model mean test accuracy on every benchmark (MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, SpreadsheetBench 62.9% → 70.4%, led by +7.5 points unrounded +7.6 on SpreadsheetBench).
- Guarded pruning raises four-model mean held-out test accuracy on all three benchmarks: MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, SpreadsheetBench 62.9% → 70.4% (Figure 2).
- Largest gains are on SpreadsheetBench, where unconstrained EvoSkill expands prompts to 908–1,521 words with empty tools.py modules.
- On SpreadsheetBench, EfficientSkill lifts Gemini 3.8 Flash by +14.3 points (58.2% → 72.5%) and Grok 4.1 Fast by +17.5 points (57.5% → 75.0%), while matching Opus (88.6%; −1.4 points on Gemma).
- On MATH-500, output tokens fall 40–76% on Claude Opus 5.5, Gemini 3.8 Flash, and Gemma 4 26B (14% on Grok 4.1 Fast) while matching or slightly exceeding EvoSkill accuracy.
- On SpreadsheetBench, output tokens fall 38–58% across all four models (48% Opus, 38% Gemini, 58% Grok, 54% Gemma) by shortening multi-turn editing loops and moving recurring code into workspace utilities.
- Warm-starting Phase 2 pruning from A* reaches 72.5% (SpreadsheetBench, Gemini 3.8 Flash) and 81.1% (ALFWorld, Gemma 4 26B), while pruning directly from seed S0 stalls and reverts (3.6% and 43.2% test pass, even at B = 24).
- Input-side savings hold too: shorter SKILL.md instructions (20–59% fewer words), offloaded tools.py helpers, and fewer turns cut cumulative billed input tokens by 8–66% and lower standard serving cost on all 12 pairs (25–67% on 10 of 12).

## 4. [[wiki/04-skill-size-analysis|SKILL.md Size Analysis: EvoSkill Words vs EfficientSkill]]
**In one sentence:** EfficientSkill compresses SKILL.md word counts well below EvoSkill levels on every model-benchmark pair while cutting input tokens and serving cost, by first learning a working skill and only then pruning it under a validation-accuracy guard.
- On MATH-500, SKILL.md shrinks from EvoSkill to EfficientSkill as 1,157 → 649 (Claude Opus 5.5), 1,073 → 863 (Gemini 3.8 Flash), 1,111 → 781 (Grok 4.1 Fast), and 1,134 → 757 (Gemma 4 26B).
- On ALFWorld, SKILL.md shrinks 1,175 → 500 (Opus), 1,135 → 656 (Gemini), 1,265 → 753 (Grok), and 1,341 → 880 (Gemma), with input-token changes of −65.3%, −54.6%, −29.9%, −36.9%.
- On SPREADSHEETBENCH, SKILL.md shrinks 1,521 → 785 (Opus), 1,271 → 521 (Gemini), 908 → 703 (Grok), and 1,198 → 698 (Gemma), with serving-cost changes of −32.8%, −25.3%, −54.3%, −64.2%.
- The paper attributes the gains to task-specific mechanisms: direct math derivation plus fewer code retries (MATH-500), compact search rules plus fewer navigation steps (ALFWorld), reusable helper functions plus fewer editing turns (SPREADSHEETBENCH).
- Rule 1 is "get the skill working before compressing": first run unconstrained repair to reach validation accuracy A*, then prune under ≥ 0.90 A*.
- Rule 2 is to move repeated code into helper scripts, avoiding prompt-body bloat and curbing inline scripting errors on programmatic tasks.
- Rule 3 is to cap output tokens to curb multi-turn drift (timeout spirals, uncached output generation, residual cached-read history costs); rule 4 is to re-optimize (re-run guarded pruning) for each target model because skills adapt to each model's verbosity and error profile.
- The limitation stated in the chunk is that guarded pruning gates on episodic output tokens E_out so packages stay pricing-agnostic, rather than optimizing provider-specific dollar cost; fixed-horizon workflows that expand prompt instructions |I| could in principle raise uncached input replay cost.

## 5. [[wiki/05-related-work-and-references|Related Work and References (with Evaluation Setup Appendix)]]
**In one sentence:** This chunk is the paper's bibliography tail (Khanal through Zhao, pp. 7–9) plus the start of Appendix A giving frozen benchmark splits, action spaces, turn caps, and deterministic verifiers for MATH-500, ALFWorld, and SpreadsheetBench-Verified.
- The chunk lists prior methods the paper builds on or contrasts with, including DSPy (Khattab et al. 2024, ICLR), Reflexion (Shinn et al. 2023, NeurIPS vol. 36), Voyager (Wang et al. 2024a, TMLR), and SWE-agent (Yang et al. 2024, NeurIPS vol. 37).
- Token/compression-related prior work cited includes LLMLingua-2 (Pan et al. 2024, ACL Findings pp. 963–981), Chain of Draft (Xu et al. 2025, arXiv:2502.18600), CodeAgents (Yang et al. 2025, arXiv:2507.03254), and CROP (Shah et al. 2026, IJCNLP-AACL pp. 934–951).
- Skill/agent-memory prior work cited includes SkillsBench (Li et al. 2026, arXiv:2602.12670), GRASP (Moll et al. 2026, EMNLP pp. 10390–10415), SkillOpt (Yang et al. 2026, NeurIPS), Agent Workflow Memory (Wang et al. 2025, ICML pp. 63897–63911), and TroVE (Wang et al. 2024c, ICML pp. 51177–51191).
- Multi-turn/reliability context cited includes Laban et al. 2026 "LLMs get lost in multi-turn conversation" (ICLR pp. 54738–54778), MINT (Wang et al. 2024b, ICLR), ALFWorld (Shridhar et al. 2021, ICLR), Beyond pass@1 reliability frame (Khanal et al. 2026, arXiv:2603.29231), and harness token-economics (Sayed Ali et al. 2026, arXiv:2607.06906).
- Appendix Table 3 freezes 1,198 unique tasks with 20%/10%/70% splits (seed 42): 400-task SpreadsheetBench-Verified, first 80/40/280 of shuffled MATH-500 (matched Ntest = 280), and 398 ALFWorld games balanced across all 6 task types.
- Per-benchmark turn caps and verifiers are: MATH-500 up to 10 turns with SymPy exact/symbolic match (3 s timeout); ALFWorld up to 25 turns with per-step simulator goal check; SpreadsheetBench up to 20 turns with cell-by-cell cached-value match (|va − vg| < 10−4 for floats; case-insensitive trimmed match for strings).

## 6. [[wiki/06-evaluation-environments|Stateless Evaluation Environment]]
**In one sentence:** All four models run in the same stateless multi-turn loop with SKILL.md as system prompt and tools.py on disk, under isolated sandboxes, strict token logging, and a fixed mini-batch / checkpoint / acceptance schedule, where pruning directly from the seed fails and warm-starting from Phase 1 accuracy enables token savings.
- All four models run in the same stateless multi-turn loop (not vendor CLI agents such as Claude Code or Codex), with maximum turns per episode of 10, 25, and 20 on MATH-500, ALFWORLD, and SPREADSHEETBENCH.
- SKILL.md passes as the system prompt while tools.py sits on disk in the episode workspace; full function bodies never enter the system prompt, but short call signatures in SKILL.md and printed runtime output count toward Turn-1 and cumulative input tokens (I1 and Ein).
- Each turn resends prior action and observation history without past internal reasoning tokens (stripped automatically by providers) and logs exact input, reasoning, and completion tokens; code benchmarks extract fenced Python blocks while ALFWORLD extracts a single TextWorld command.
- Each MATH-500 and SPREADSHEETBENCH episode runs in a fresh temporary working directory with stdin disabled, per-turn subprocess timeouts of 10 s (MATH-500) and 15 s (SPREADSHEETBENCH), and stdout/stderr caps of 4,000 and 8,000 characters.
- SPREADSHEETBENCH grading requires editing and saving `input.xlsx` in place before outputting `SUBMIT: DONE`, then opens `input.xlsx` via openpyxl (`data_only=True`) without Excel or LibreOffice, so new formula strings read back as None and saves under another filename leave `input.xlsx` unchanged.
- Training uses mini-batches of B = 8 for up to E = 10 epochs with four validation checkpoints per epoch after batch indices b in {3, 5, 8, 10} and early-stopping patience P = 6 checkpoints (15 training batches), with the Claude Opus 5.5 meta-optimizer (5,000 max output tokens) proposing a JSON edit to S' after every batch.
- Phase 2 warm-starts from Phase 1 accuracy with fixed floor Afloor at 0.90 A* (e.g. Gemma 4 26B SPREADSHEETBENCH: A* = 17/40 = 42.5%, floor = 15/40 = 37.5%) and commits only on token reduction or accuracy gain; pruning directly from seed S0 stalls at 20.0% vs. 50.0% (SPREADSHEETBENCH) and 71.8% vs. 89.7% (ALFWORLD) and rolls back to S0.
- Running unconstrained EVOSKILL 6 extra checkpoints past A* never beats A* while SKILL.md stays bloated at 908–1,521 words with empty tools.py, whereas guarded pruning trims SKILL.md to 521–785 words and populates 241–554 words of helpers (one 305-word tools.py addition lifted validation 62.5% to 77.5% while cutting validation output tokens 44.8%, 78.7k to 43.5k).

## 7. [[wiki/07-validation-ablations|Validation Ablations (N=40)]]
**In one sentence:** On SpreadsheetBench validation (N=40), skills grow from a 20-word seed to 521–785 words plus tools code while holding pass rate and cutting output tokens, and the savings come mostly from shorter turns with fewer turns on top.
- Seed (S0) starts at 20 SKILL.md words and 0 tools.py lines, with validation pass rates of 17.5% (Opus 5.5), 2.5% (Gemini 3.8 Flash), 15.0% (Grok 4.1 Fast), and 17.5% (Gemma 4 26B).
- Unconstrained EVOSKILL (A*) grows SKILL.md to 1,521 words (Opus), 1,271 (Gemini), 908 (Grok), 1,198 (Gemma) and reaches 82.5%, 50.0%, 67.5%, and 42.5% validation pass.
- EFFICIENTSKILL keeps the same validation pass as A* (75.0%, 50.0%, 67.5%, 37.5%) with smaller SKILL.md (785, 521, 703, 698 words) plus 554, 241, 520, 407 lines of tools.py, and lower validation output tokens (35.7k, 540.5k, 197.8k, 92.6k).
- Held-out test (N=280) under EFFICIENTSKILL reaches 88.57% (Opus), 72.50% (Gemini), 75.00% (Grok), 45.71% (Gemma) with 212.9k, 2,342.0k, 1,195.8k, and 608.6k cumulative output tokens.
- Per-episode output change splits into fewer turns and shorter turns via Eout = Tbar * n, where n = Eout / Tbar; e.g. Opus on MATH-500 keeps 1.00 turn but cuts 426 to 102 tokens/turn (-76.0%), while Grok on SpreadsheetBench cuts turns 2.71 to 1.97 (-27.3%) and tokens/turn 3,711 to 2,168 (-41.6%) for -57.5% total.
- The Gemma ALFWorld exception grows output +4.4% (turns 10.74 to 9.12 at -15.1%, but tokens/turn 8.9 to 10.9 at +22.9%), yet a shorter SKILL.md still cuts billed input tokens by 36.9% and serving cost by 36.7%.
- Input cost is modeled over T turns as Ein = sum of It, compared as standard billing Coststd = Ein*pin + Eout*pout versus provider prefix caching CostKV-prov that discounts reused prefix Ein - IT by dm in {90%, 75%, 50%}.

## 8. [[wiki/08-alfworld-cross-model-results|ALFWorld Cross-Model Results]]
**In one sentence:** On ALFWorld and SpreadsheetBench, EfficientSkill cuts per-episode cost substantially versus EvoSkill across Claude Opus 5.5, Gemini 3.8 Flash, Grok 4.1 Fast, and Gemma 4 26B, and Table 9 converts those savings into Phase 2 break-even episode counts.
- On ALFWorld with Claude Opus 5.5, EfficientSkill scores 7.33 versus 10.21 for EvoSkill while cutting standard cost from $0.57438 to $0.20337 (−64.6%) and cached cost from $0.16606 to $0.06759 (−59.3%).
- On ALFWorld with Gemini 3.8 Flash, EfficientSkill scores 7.16 versus 9.85 for EvoSkill, cutting cost from $0.00338 to $0.00110 (−67.3%) and cached cost from $0.00203 to $0.00052 (−74.5%).
- On ALFWorld with Grok 4.1 Fast, savings are smallest: 9.15 → 8.71 with cost $0.01156 → $0.00981 (−15.2%) and cached $0.00811 → $0.00740 (−8.7%).
- On ALFWorld with Gemma 4 26B, EfficientSkill scores 9.12 versus 10.74 for EvoSkill, cutting cost $0.00573 → $0.00362 (−36.7%) and cached $0.00314 → $0.00202 (−35.8%).
- On SpreadsheetBench, EfficientSkill lowers cost on all four models, e.g. Gemma 4 26B $0.00791 → $0.00283 (−64.2%) and Grok 4.1 Fast $0.00692 → $0.00316 (−54.3%), while Claude Opus 5.5 scores 3.04 versus 2.80 for EvoSkill.
- Under a uniform 90% prefix-cache discount across all four models, savings remain 31.0–74.5% on 10/12 pairs, with listed exceptions on Grok (−12.0%, −6.7%, −52.6%) and Gemma (−38.0%, −31.7%, −49.6%) across MATH-500, ALFWorld, and SpreadsheetBench.
- Table 9 reports Phase 2 target-model spend (Cprune), reflection batch counts (Kbatch), estimated Claude Opus 5.5 meta-optimizer spend (Ĉmeta ≈ $0.12 × Kbatch), per-episode savings, and break-even episodes (NBE) for target-only versus all-in spend.

## 9. [[wiki/09-learned-skill-mandatory-rules|Learned Skill: Mandatory Execution Rules]]
**In one sentence:** On SpreadsheetBench with Gemini 3.8 Flash, EfficientSkill shrinks SKILL.md by 59% (1,271 to 521 words) and adds a 241-word tools.py (vs 0 words for EvoSkill), lifting accuracy from 58.2% to 72.5% while cutting output tokens by 37.5%, by replacing long checklists with 5 mandatory execution rules.
- EfficientSkill SKILL.md is 521 words vs EvoSkill's 1,271 words (59% smaller) on Gemini 3.8 Flash SpreadsheetBench.
- EfficientSkill builds a 241-word tools.py module, while EvoSkill leaves tools.py empty (0 words) on all four SpreadsheetBench models.
- Test accuracy rises from 58.2% (EvoSkill) to 72.5% (EfficientSkill), with 37.5% fewer output tokens.
- Both optimizer phases share a 5,000-token meta-optimizer cap covering reasoning plus JSON fields ordered feedback, skill_md, and tools_py.
- When EvoSkill grows SKILL.md to 908–1,521 words, trailing tools_py drafts hit the cap and parse as empty; shrinking to 521–785 words in Phase 2 leaves room for 241–554 words of helpers.
- Leftover `from tools import *` line in Gemini's EvoSkill SKILL.md did not handicap the baseline: uncaught import errors occur on only 8/280 tasks (2.9%), passing at 62.5% (5/8) vs 58.1% (158/272) otherwise.
- Grok shows the largest import-error rate at 17/280 (6.1%), passing 52.9% vs 57.8%, for ≤1.1 points impact across models; Opus has 0/280 and Gemma 1/280.
- EvoSkill's losses instead come from no-code loops and unsaved submissions, fixed by rules that force exactly one Python block per reply and a 1–2 turn inspect-compute-save-verify flow.

## 10. [[wiki/10-learned-skill-core-patterns|Learned Skill: Core Execution Patterns]]
**In one sentence:** The learned spreadsheet skills encode four reusable core execution patterns — header/lookup matching, min/max filtering, reverse-order row deletion, and group aggregation with rank computation — supported by a 7-helper tools.py and a 3-turn inspect-compute-verify loop.
- Row/header matching maps header text (row 1 or header row) to column indices via `norm(cell.value)` and does exact string/numerical matching in Python dicts/lists instead of un-evaluated Excel lookup formulas.
- Min/max and conditional filtering iterates candidate ranges (e.g. columns B to N), parses numerics safely with `float(v)` only if `isinstance(v, (int, float))` and `v > 0`, and joins multiple matches with the specified delimiter (e.g. `, `).
- Row deletion and table re-ordering must iterate rows in reverse order (`range(ws.max_row, 0, -1)`) or build a new list of desired rows to prevent index shifting during deletion.
- Group aggregation and rank computing reads non-empty data into lists of tuples/dicts, groups by category/person/block, computes relative ranks or max values in Python, and writes target outputs directly to cells.
- The Gemini 3.8 Flash tools.py is 241 words with 7 helpers: `norm`, `to_date`, `output_path`, `load_both`, `inspect_wb`, `save_updates`, `copy_cell_style`.
- The Claude Opus 5.5 package pairs a 785-word SKILL.md with a 554-word tools.py in a 3-turn loop (dump → compute/write/verify → SUBMIT: DONE), finishing 93.2% (261/280) of test tasks in 3 turns at 88.6% accuracy with −48.1% output tokens.
- The Claude Opus 5.5 hard rules require Turn 3 to be exactly `SUBMIT: DONE`, every prior action to be a Python script, treating the question as a task, writing computed static values (not formulas) with openpyxl, and saving to `input.xlsx` unless told otherwise.
- Turn 2 is a single script: reload and compute, compare against examples with `check_examples(ws, {coord: value})` and fix logic in the same script, write only target cells, save, then reload and print the target range compactly with `verify` — with no separate re-check turn.

## 11. [[wiki/11-efficiency-analysis|Efficiency]]
**In one sentence:** The chunk enforces token efficiency with no exploratory turns, short prints, and `SUBMIT: DONE` only after save, exemplified by a 554-word / 10-helper spreadsheet `tools.py` and an ALFWorld package that cuts output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy.
- Efficiency rules are: no exploratory turns, keep prints short, and nothing after the save except `SUBMIT: DONE`.
- The spreadsheet `tools.py` package is labeled Claude Opus 5.5 | EFFICIENT SKILL | 554 words | 10 helpers.
- The 10 helpers are `dump`, `last_row`, `norm_key`, `find_col`, `build_lookup`, `check_examples`, `clear_range`, `set_font`, `insert_col`, and `verify`.
- On ALFWorld, agents issue short text commands rather than Python code, so EFFICIENT SKILL keeps `tools.py` empty (0 words).
- The ALFWorld SKILL.md is 656 words covering search order and object aliases (Gemini 3.8 Flash package).
- That ALFWorld package cuts output tokens by 79.7% (5,704 → 1,155) at 93.6% test accuracy.
- The ALFWorld workflow is specified as 4–6 turns: find, in-place state change, then go to destination and put immediately.

## 12. [[wiki/12-learned-skill-special-patterns|Learned Skill: Special Patterns and Edge Cases]]
**In one sentence:** The learned skill adds narrow special-case rules (lamp tasks, two-object goals, strict no-loop failure handling) plus paired trajectories showing EfficientSkill fixes no-code loops, unsaved exits, room wandering, and code-retry waste.
- Lamp/light tasks: take X then put it on diningtable, and never search for a lamp.
- Two-X goals: put the first object; fetch a second only if the goal did not complete.
- "You can't see any X" means X does not exist — never retry it or guess other numbers.
- Failed puts follow a one-pass ladder (next mapped destination → in-place state change → replacement object from elsewhere → stop), never repeating a put at the same receptacle more than twice and never cycling close/open, re-heat, or revisits, with a budget of about 12 turns.
- On SpreadsheetBench (12,130 turns), EfficientSkill cuts Gemini 3.8 Flash unexecuted turns from 26.1% (763/2,923) to 14.1% (338/2,398) with 60% fewer 20-turn timeouts (45 → 18), and cuts Grok 4.1 Fast unsaved exits from 51/280 (18.2%) to 9/280 (3.2%).
- On ALFWorld spoon-on-table task, alias matching (spoon → ladle) plus start-at-countertop-1 and clean-in-place finishes in 5 turns vs 21, cutting output tokens 96.3% (5,206 → 195) and input tokens 86.8% (49,167 → 6,479).
- On MATH-500 (10,304 runs), single-turn symbolic solves pass 78.7% at 3,363 tokens vs 75.4% at 15,316 tokens (4.6× higher) for multi-turn Python/SymPy; EfficientSkill shifts Gemini 3.8 Flash mean turns 1.76 → 1.04 and Gemma 4 26B 1.70 → 1.19.

## The argument in five moves
1. Accuracy-only reflective optimizers bloat skill prompts with edge-case patches, and in multi-turn settings that bloat compounds into quadratic history replay, hesitant re-inspection loops, and expensive output-token generation.
2. Penalizing tokens from the start fails because an unfamiliar agent first needs exploratory instructions to learn the task, so EfficientSkill splits optimization into unconstrained failure-repair (Phase 1, anchor A*) followed by accuracy-guarded pruning (Phase 2, gate ≥ 0.90 A*).
3. The skill representation S = (I, T) makes pruning work: prose is tightened and turns bounded while reusable code moves into workspace utilities whose bodies cost zero prompt tokens, enforced by compilation checks and validation checkpoints.
4. Across 12 model–benchmark pairs the guarded prune cuts output tokens on 11 (up to 80%), shrinks SKILL.md everywhere, lowers billed input and serving cost with or without KV caching, and raises mean accuracy on all three benchmarks — because shorter workflows stop no-code loops, unsaved exits, room wandering, and code-retry waste.
5. Warm-starting is load-bearing: pruning directly from the seed stalls and reverts, while pruning from A* pays back its Phase 2 spend within hundreds to a few thousand deployment episodes, with per-model re-optimization recommended since skills adapt to each model's verbosity and error profile.
6. The limitation is explicit: the gate targets pricing-agnostic output tokens rather than provider-specific dollar cost, so fixed-horizon prompt expansions could in principle raise input replay cost — a straightforward extension for future work.
