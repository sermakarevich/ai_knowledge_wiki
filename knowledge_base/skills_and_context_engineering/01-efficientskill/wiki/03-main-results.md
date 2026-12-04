[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Main Results: Test Pass Rate
**In one sentence:** EfficientSkill cuts output tokens on 11 of 12 model–benchmark pairs while raising four-model mean test accuracy on every benchmark (MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, SpreadsheetBench 62.9% → 70.4%, led by +7.5 points unrounded +7.6 on SpreadsheetBench).
## Key points
- Guarded pruning raises four-model mean held-out test accuracy on all three benchmarks: MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, SpreadsheetBench 62.9% → 70.4% (Figure 2).
- Largest gains are on SpreadsheetBench, where unconstrained EvoSkill expands prompts to 908–1,521 words with empty tools.py modules.
- On SpreadsheetBench, EfficientSkill lifts Gemini 3.8 Flash by +14.3 points (58.2% → 72.5%) and Grok 4.1 Fast by +17.5 points (57.5% → 75.0%), while matching Opus (88.6%; −1.4 points on Gemma).
- On MATH-500, output tokens fall 40–76% on Claude Opus 5.5, Gemini 3.8 Flash, and Gemma 4 26B (14% on Grok 4.1 Fast) while matching or slightly exceeding EvoSkill accuracy.
- On SpreadsheetBench, output tokens fall 38–58% across all four models (48% Opus, 38% Gemini, 58% Grok, 54% Gemma) by shortening multi-turn editing loops and moving recurring code into workspace utilities.
- Warm-starting Phase 2 pruning from A* reaches 72.5% (SpreadsheetBench, Gemini 3.8 Flash) and 81.1% (ALFWorld, Gemma 4 26B), while pruning directly from seed S0 stalls and reverts (3.6% and 43.2% test pass, even at B = 24).
- Input-side savings hold too: shorter SKILL.md instructions (20–59% fewer words), offloaded tools.py helpers, and fewer turns cut cumulative billed input tokens by 8–66% and lower standard serving cost on all 12 pairs (25–67% on 10 of 12).
---
## Output-token compression (Table 1, 12 model–benchmark pairs)
**Covers:** Section 5.1 Output-Token Compression
- Table 1 reports held-out test performance across all 12 model–benchmark pairs; EfficientSkill cuts output generation on 11 of 12 pairs while raising mean benchmark accuracy.
- MATH-500: cuts output tokens by 40–76% on Claude Opus 5.5, Gemini 3.8 Flash, and Gemma 4 26B (14% on Grok 4.1 Fast) while matching or slightly exceeding EvoSkill accuracy; learned skills replace multi-turn code retries with direct symbolic derivation, cutting turns from 1.76 → 1.04 on Gemini and 1.70 → 1.19 on Gemma (App. E.3).
- ALFWorld: on Opus and Gemini, where output is dominated by deliberation, distilling compact object-location priors cuts output tokens by 60% and 80% and lifts Opus accuracy by +4.3 points (88.9% → 93.2%); on Gemma 4 (0 reasoning tokens), finishing in fewer turns (10.74 → 9.12) still cuts billed input tokens and cost by 37% (Table 2).
- SpreadsheetBench: cuts output tokens by 38–58% across all four models (48% on Opus, 38% on Gemini, 58% on Grok, and 54% on Gemma) by shortening multi-turn editing loops and moving recurring code into workspace utilities.

## Pruning acts as regularization
**Covers:** Section 5.2, Figure 2
- Across all three benchmarks, guarded pruning raises four-model mean test accuracy (81.1% → 82.8% on MATH-500, 87.9% → 89.0% on ALFWorld, and 62.9% → 70.4% on SpreadsheetBench; Figure 2).
- Figure 2 caption (verbatim): "Mean held-out pass rate across all four models improves on every benchmark under EFFICIENTSKILL, led by +7.5 points on SPREADSHEETBENCH (+7.6 unrounded)."
- Fewer timeouts and early exits: test accuracy up +14.3 points on Gemini 3.8 Flash (58.2% → 72.5%) and +17.5 points on Grok 4.1 Fast (57.5% → 75.0%) while matching Opus (88.6%; −1.4 points on Gemma); combined timeout and deliberation-drift failures on Gemini fall 35.7% → 19.6% (20-turn timeouts 16.1% → 6.4%) and premature Turn-1 exits on Grok fall 18.2% → 3.2%.
- Shorter prompts and reusable helpers: Phase 2 shrinks prompt instructions by 23–59% (Table 2) while populating 241–554 words of reusable inspection, parsing, and verification helpers in tools.py (Table 5; Appendix D.2).

## Why the starting point matters
**Covers:** Section 5.3, Figure 3
- Applying Phase 2's pruning prompt and static 0.90 A* gate directly from S0 without Phase 1 warm-starting fails: best candidate proposals prior to gate rejection stall at 20.0% on SpreadsheetBench (vs. 50.0% unconstrained) and 71.8% on ALFWorld (vs. 89.7%), failing the 0.90 A* gate until patience reverts to S0 (3.6% and 43.2% test pass, even at B = 24, vs. 72.5% and 81.1% warm-started).
- Figure 3 caption (verbatim): "Starting Point Matters. Pruning directly from seed S0 stalls and reverts (N = 280), whereas warm-starting from A* (EFFICIENTSKILL) reaches 72.5% and 81.1%."
- Training schedule in chunk: each phase runs mini-batches of B = 8 training tasks for up to 10 epochs (4 validation checkpoints/epoch, patience 6, α = 0.90, δ = 0.05; Appendix A.2); EvoSkill runs unconstrained accuracy-only search under Phase 1's identical schedule, with Phase 2 adding warm-started pruning (extended-budget EvoSkill control in Appendix B.2; marginal spend in Table 9).

## Input tokens and serving cost
**Covers:** Section 5.4, Table 2
- Lower input tokens and serving cost: shorter skill instructions (20–59% fewer words in SKILL.md), offloaded tools.py helpers, and fewer turns per trajectory cut cumulative input tokens by 8–66% and lower standard serving cost across all 12 pairs (25–67% on 10 of 12).
- Savings hold under prefix caching: even when discounting reused conversation prefixes at provider KV-cache rates (Appendix B.4, Table 8), serving cost still drops on all 12 pairs (31–75% on 10 of 12) because pricier output tokens and newly appended turn observations remain uncached (Phase 2 payback in Table 9).

## Trajectory analysis
**Covers:** Section 6, Appendix E
- Stopping no-code loops (Gemini 3.8 Flash): under EvoSkill (1,271-word prompt, empty tools.py), 26.1% of turns (763/2,923) are without executable code; unexecuted turns leave the file unchanged in context, triggering self-reinforcing no-code loops (27% follow another no-code turn) and compounding with inline scripting errors (5.8% → 10.4% next-turn error rate). EfficientSkill cuts total unexecuted turns to 14.1% (338/2,398) and 20-turn timeouts by 60% (45 → 18).
- Preventing unsaved submissions (Grok 4.1 Fast): under EvoSkill, verbose Turn-1 plans often emit the completion signal before saving edits, ending 51/280 runs (18.2%, 0% pass) on untouched files; EfficientSkill requires verified edits first, cutting early exits to 9/280 (3.2%) and recovering 40 of those 51 tasks (+49-task net gain).
