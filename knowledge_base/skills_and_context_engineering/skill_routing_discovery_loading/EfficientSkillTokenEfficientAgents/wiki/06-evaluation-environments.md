[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Stateless Evaluation Environment
**In one sentence:** All four models run in the same stateless multi-turn loop with SKILL.md as system prompt and tools.py on disk, under isolated sandboxes, strict token logging, and a fixed mini-batch / checkpoint / acceptance schedule, where pruning directly from the seed fails and warm-starting from Phase 1 accuracy enables token savings.
## Key points
- All four models run in the same stateless multi-turn loop (not vendor CLI agents such as Claude Code or Codex), with maximum turns per episode of 10, 25, and 20 on MATH-500, ALFWORLD, and SPREADSHEETBENCH.
- SKILL.md passes as the system prompt while tools.py sits on disk in the episode workspace; full function bodies never enter the system prompt, but short call signatures in SKILL.md and printed runtime output count toward Turn-1 and cumulative input tokens (I1 and Ein).
- Each turn resends prior action and observation history without past internal reasoning tokens (stripped automatically by providers) and logs exact input, reasoning, and completion tokens; code benchmarks extract fenced Python blocks while ALFWORLD extracts a single TextWorld command.
- Each MATH-500 and SPREADSHEETBENCH episode runs in a fresh temporary working directory with stdin disabled, per-turn subprocess timeouts of 10 s (MATH-500) and 15 s (SPREADSHEETBENCH), and stdout/stderr caps of 4,000 and 8,000 characters.
- SPREADSHEETBENCH grading requires editing and saving `input.xlsx` in place before outputting `SUBMIT: DONE`, then opens `input.xlsx` via openpyxl (`data_only=True`) without Excel or LibreOffice, so new formula strings read back as None and saves under another filename leave `input.xlsx` unchanged.
- Training uses mini-batches of B = 8 for up to E = 10 epochs with four validation checkpoints per epoch after batch indices b in {3, 5, 8, 10} and early-stopping patience P = 6 checkpoints (15 training batches), with the Claude Opus 5.5 meta-optimizer (5,000 max output tokens) proposing a JSON edit to S' after every batch.
- Phase 2 warm-starts from Phase 1 accuracy with fixed floor Afloor at 0.90 A* (e.g. Gemma 4 26B SPREADSHEETBENCH: A* = 17/40 = 42.5%, floor = 15/40 = 37.5%) and commits only on token reduction or accuracy gain; pruning directly from seed S0 stalls at 20.0% vs. 50.0% (SPREADSHEETBENCH) and 71.8% vs. 89.7% (ALFWORLD) and rolls back to S0.
- Running unconstrained EVOSKILL 6 extra checkpoints past A* never beats A* while SKILL.md stays bloated at 908–1,521 words with empty tools.py, whereas guarded pruning trims SKILL.md to 521–785 words and populates 241–554 words of helpers (one 305-word tools.py addition lifted validation 62.5% to 77.5% while cutting validation output tokens 44.8%, 78.7k to 43.5k).
---
## Stateless evaluation loop
**Covers:** evaluation environments/setup including stateless setting

Table 3 summarizes all three benchmarks (10, 25, and 20 maximum turns per episode on MATH-500, ALFWORLD, and SPREADSHEETBENCH).

> "Rather than wrapping vendor-specific CLI agents (such as Claude Code or Codex), we run all four models in the same stateless multi-turn loop."

- Skill instructions (SKILL.md) pass as the system prompt, while helper scripts (tools.py) sit on disk in the episode workspace; full function bodies never enter the system prompt, whereas short call signatures in SKILL.md and printed runtime output count toward Turn-1 and cumulative input tokens (I1 and Ein; API and cache pricing in Table 8).
- Each turn resends the prior action and observation history (without past internal reasoning tokens, which providers strip automatically) and logs exact input, reasoning, and completion tokens.
- Code benchmarks extract fenced Python blocks from model replies, while ALFWORLD extracts a single TextWorld command.

## Isolated code sandboxes
- Each MATH-500 and SPREADSHEETBENCH episode runs in a fresh temporary working directory with standard input disabled.
- Subprocesses exceeding the per-turn timeout (10 s on MATH-500; 15 s on SPREADSHEETBENCH) are killed, and standard output and error streams are each capped at 4,000 and 8,000 characters, respectively.

## SPREADSHEETBENCH grading
- Each episode places the initial workbook at `input.xlsx` and instructs the agent to edit and save `input.xlsx` in place before outputting `SUBMIT: DONE`.
- At submission, the grader opens `input.xlsx` via openpyxl (`data_only=True`) without running Excel or LibreOffice.
- Newly written formula strings carry no cached value and read back as None, and edits saved only under another filename (such as `output.xlsx`) leave `input.xlsx` unchanged.

## Optimization schedule and state updates
- Mini-batch schedule and validation checkpoints: both phases train on mini-batches of B = 8 tasks for up to E = 10 epochs (10 batches per 80-task epoch; on ALFWORLD, batch 10 has 7 tasks).
- Four validation checkpoints run per epoch after batch indices b in {3, 5, 8, 10} (spaced every 3, 2, 3, 2 batches), with early-stopping patience P = 6 checkpoints (15 training batches).
- After every batch, the Claude Opus 5.5 meta-optimizer (5,000 max output tokens; Appendix C) proposes a JSON edit to the working skill S' without receiving prior rejection history; episodes with transient API or network errors are dropped before reflection.
- Between checkpoints, S' carries forward directly to the next training batch. At checkpoints, accepted candidates update the incumbent (Sacc or S*) and reset patience to 0, whereas rejected candidates roll S' back to the incumbent and add 1 to the patience counter.
- Code compilation check: whenever a proposed edit includes non-empty tools.py code, syntax and bytecode compilation are checked in an isolated subprocess (5 s timeout), and invalid tools.py drafts are discarded before evaluation.
- Phase 1 (and unconstrained EVOSKILL) commits S' at a checkpoint when A(S') > A* (or >= A(S0) while still at the initial seed S0), updating (Sacc, A*) <- (S', A(S')).
- Phase 2 warm-starts (S*, Abest, Ebest) <- (Sacc, A*, Eout(Sacc)) and sets a fixed discrete accuracy floor Afloor = A* - max(1, round((1 - alpha) A* Nval))/Nval with alpha = 0.90.
- Example given: on Gemma 4 26B SPREADSHEETBENCH (Nval = 40, A* = 17/40 = 42.5%), round(0.10 x 17) = 2 tasks, giving Afloor = 15/40 = 37.5%.
- At each Phase 2 checkpoint, a candidate with valid tools.py and A(S') >= Afloor is committed if and only if (i) Eout(S') <= (1 - delta) Ebest (delta = 0.05), (ii) A(S') >= Abest and Eout(S') < Ebest, or (iii) A(S') > Abest and Eout(S') <= 1.10 Ebest. Accepted candidates update (S*, Abest, Ebest) <- (S', A(S'), Eout(S')), while Afloor stays fixed to Phase 1's A*.

## Pruning directly from the seed vs. starting from a learned skill
- Setup: this ablation applies Phase 2's pruning meta-prompt and fixed 0.90 A* validation gate directly to the minimal seed skill S0 with Ebest = Eout(S0), skipping Phase 1 discovery.
- The chunk notes this "isolates the effect of warm-starting under our fixed-gate protocol rather than benchmarking soft running-incumbent penalties (Zhao et al., 2025; Shah et al., 2026)."
- Why pruning from the seed stalls: penalizing output length from the start discourages the exploratory rules needed to learn environment conventions, so even the best candidate skills evaluated prior to gate rejection stall well below unconstrained Phase 1 discovery (20.0% vs. 50.0% on SPREADSHEETBENCH; 71.8% vs. 89.7% on ALFWORLD).
- Because updates from S0 cannot clear the 0.90 A* gate within 2-3 provisional batches, every checkpoint rejects the candidate and rolls back to S0 until patience (P = 6) runs out.
- Starting from A* vs. starting from S0 (Table 4): on ALFWORLD with Gemma 4 26B, pruning directly from S0 peaks at 71.8% (B = 8) and 64.1% (B = 24) among candidate proposals before reverting to S0 (43.2% test accuracy), versus 81.1% when warm-started from A*. On SPREADSHEETBENCH with Gemini 3.8 Flash, candidate proposals from S0 peak at 20.0% on validation before reverting to S0 (3.6% test accuracy), whereas warm-starting from A* reaches 72.5%.

Table 4: Pruning directly from the minimal seed skill (S0) vs. warm-starting from A* (EFFICIENTSKILL). "Val Pass" shows the selected skill's validation accuracy; for seed-pruning runs that roll back to S0, * marks the highest validation accuracy reached by any rejected checkpoint candidate. "Test OutTok" reports cumulative output tokens across Ntest = 280 tasks, with the per-episode mean in parentheses.

| Benchmark / Model | Optimization Method | Batch B | Val Pass | Test Pass | Test OutTok (Per-Ep) |
|---|---|---|---|---|---|
| ALFWORLD (Gemma 4 26B, 0.9 A* = 80.8%) | EVOSKILL (Accuracy Only, A*) | 8 | 89.7% | 81.4% | 26.7k (95.2) |
| ALFWORLD (Gemma 4 26B, 0.9 A* = 80.8%) | Prune Directly from Seed (S0) | 8 | 71.8%* | 43.2% | - (reverts to S0) |
| ALFWORLD (Gemma 4 26B, 0.9 A* = 80.8%) | Prune Directly from Seed (S0) | 24 | 64.1%* | 43.2% | - (reverts to S0) |
| ALFWORLD (Gemma 4 26B, 0.9 A* = 80.8%) | EFFICIENTSKILL (Start from A*) | 8 | 84.6% | 81.1% | 27.8k (99.4) |
| SPREADSHEETBENCH (Gemini 3.8 Flash, 0.9 A* = 45.0%) | EVOSKILL (Accuracy Only, A*) | 8 | 50.0% | 58.2% | 3,745.1k (13,376) |
| SPREADSHEETBENCH (Gemini 3.8 Flash, 0.9 A* = 45.0%) | Prune Directly from Seed (S0) | 8 | 20.0%* | 3.6% | - (reverts to S0) |
| SPREADSHEETBENCH (Gemini 3.8 Flash, 0.9 A* = 45.0%) | EFFICIENTSKILL (Start from A*) | 8 | 50.0% | 72.5% | 2,342.0k (8,364) |

Footnote: "* Highest validation pass rate across rejected checkpoint candidates before early-stopping rollback to S0. Seed skill S0 scores 43.6% on ALFWORLD validation (84.0k test OutTok, or 300.0 tok/ep at T-bar = 18.83) and 2.5% on SPREADSHEETBENCH validation."

## Search progression, helper functions and accuracy-floor sensitivity
- Running EVOSKILL longer does not help (Table 5): on SPREADSHEETBENCH, running unconstrained EVOSKILL for 6 extra validation checkpoints past A* (15 training batches, one full patience window P = 6) fails to improve validation accuracy on any model while SKILL.md remains bloated at 908-1,521 words with an empty tools.py.
- Under the shared 5,000-token reflection cap, long SKILL.md drafts crowd out the trailing tools_py JSON field, whereas trimming SKILL.md in Phase 2 frees budget to populate tools.py.
- Held-out trace audits confirm that uncaught tools import errors occur on only 0-6.1% of EVOSKILL test tasks, with negligible accuracy impact (Appendix D.2).
- Compressing SKILL.md and populating tools.py: on SPREADSHEETBENCH, guarded pruning trims SKILL.md to 521-785 words and populates 241-554 words of reusable helpers in tools.py (Table 5).
- During Claude Opus 5.5 Phase 2 search on SPREADSHEETBENCH, adding a 305-word tools.py module between consecutive Epoch 1 checkpoints lifted validation accuracy from 62.5% to 77.5% while cutting validation output tokens by 44.8% (78.7k -> 43.5k).
- On MATH-500, where Python is optional, tools.py moves from 197-403 to 352-502 words on Gemini, Grok, and Gemma, and drops from 252 to 0 words on Opus as its skill shifts to direct symbolic derivation (ALFWORLD executes text commands rather than Python; Appendix D.4).
- Accuracy-floor sensitivity (Table 6): across all 12 model-benchmark pairs, the default 10% relative retention floor (>= 0.90 A*) and a 5-point absolute slack floor (>= A* - 5%) select identical or adjacent checkpoints within +/-3.2 test accuracy points and 0-5.3 percentage points of output-token savings.
- Table 5 context given: skill-package word counts and validation/test progression on SPREADSHEETBENCH (Nval = 40, Ntest = 280). "Next 6 Checkpoints" shows the validation pass rate and output-token range across candidate skills evaluated after A*; none beat A*, so EVOSKILL retains its A* skill. On Gemma 4 26B, A* = 17/40 (42.5%), and rounding the 10% allowance (round(0.10 x 17) = 2 tasks) sets the discrete validation floor to 15/40 (37.5%).

**Covers:** evaluation environments/setup including stateless setting
