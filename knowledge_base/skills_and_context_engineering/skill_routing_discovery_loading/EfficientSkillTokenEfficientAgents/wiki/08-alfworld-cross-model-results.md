[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ALFWorld Cross-Model Results
**In one sentence:** On ALFWorld and SpreadsheetBench, EfficientSkill cuts per-episode cost substantially versus EvoSkill across Claude Opus 5.5, Gemini 3.8 Flash, Grok 4.1 Fast, and Gemma 4 26B, and Table 9 converts those savings into Phase 2 break-even episode counts.
## Key points
- On ALFWorld with Claude Opus 5.5, EfficientSkill scores 7.33 versus 10.21 for EvoSkill while cutting standard cost from $0.57438 to $0.20337 (−64.6%) and cached cost from $0.16606 to $0.06759 (−59.3%).
- On ALFWorld with Gemini 3.8 Flash, EfficientSkill scores 7.16 versus 9.85 for EvoSkill, cutting cost from $0.00338 to $0.00110 (−67.3%) and cached cost from $0.00203 to $0.00052 (−74.5%).
- On ALFWorld with Grok 4.1 Fast, savings are smallest: 9.15 → 8.71 with cost $0.01156 → $0.00981 (−15.2%) and cached $0.00811 → $0.00740 (−8.7%).
- On ALFWorld with Gemma 4 26B, EfficientSkill scores 9.12 versus 10.74 for EvoSkill, cutting cost $0.00573 → $0.00362 (−36.7%) and cached $0.00314 → $0.00202 (−35.8%).
- On SpreadsheetBench, EfficientSkill lowers cost on all four models, e.g. Gemma 4 26B $0.00791 → $0.00283 (−64.2%) and Grok 4.1 Fast $0.00692 → $0.00316 (−54.3%), while Claude Opus 5.5 scores 3.04 versus 2.80 for EvoSkill.
- Under a uniform 90% prefix-cache discount across all four models, savings remain 31.0–74.5% on 10/12 pairs, with listed exceptions on Grok (−12.0%, −6.7%, −52.6%) and Gemma (−38.0%, −31.7%, −49.6%) across MATH-500, ALFWorld, and SpreadsheetBench.
- Table 9 reports Phase 2 target-model spend (Cprune), reflection batch counts (Kbatch), estimated Claude Opus 5.5 meta-optimizer spend (Ĉmeta ≈ $0.12 × Kbatch), per-episode savings, and break-even episodes (NBE) for target-only versus all-in spend.
---
## ALFWorld per-model cost comparison (Table 8 rows, OCR-garbled)
**Covers:** ALFWorld rows of the per-episode cost table (Claude Opus 5.5 / Gemini 3.8 Flash / Grok 4.1 Fast / Gemma 4 26B, EvoSkill vs EfficientSkill)

| Model | Method | Score | Turns/token columns (as printed) | Std cost | Δ std | Cached cost | Δ cached |
|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | EVO SKILL | 10.21 | 2,972 / 33,627 / 933 / 34,560 | $0.57438 | – | $0.16606 | – |
| Claude Opus 5.5 | EFFICIENT SKILL | 7.33 | 1,333 / 11,680 / 376 / 12,056 | $0.20337 | −64.6% | $0.06759 | −59.3% |
| Gemini 3.8 Flash | EVO SKILL | 9.85 | 2,050 / 22,207 / 5,704 / 27,911 | $0.00338 | – | $0.00203 | – |
| Gemini 3.8 Flash | EFFICIENT SKILL | 7.16 | 1,231 / 10,086 / 1,155 / 11,241 | $0.00110 | −67.3% | $0.00052 | −74.5% |
| Grok 4.1 Fast | EVO SKILL | 9.15 | 2,640 / 25,922 / 12,761 / 38,683 | $0.01156 | – | $0.00811 | – |
| Grok 4.1 Fast | EFFICIENT SKILL | 8.71 | 1,884 / 18,170 / 12,350 / 30,520 | $0.00981 | −15.2% | $0.00740 | −8.7% |
| Gemma 4 26B | EVO SKILL | 10.74 | 2,367 / 28,534 / 95 / 28,629 | $0.00573 | – | $0.00314 | – |
| Gemma 4 26B | EFFICIENT SKILL | 9.12 | 1,667 / 18,011 / 99 / 18,110 | $0.00362 | −36.7% | $0.00202 | −35.8% |

## SpreadsheetBench per-model cost comparison (Table 8 rows, OCR-garbled)
**Covers:** SpreadsheetBench rows of the same per-episode cost table

| Model | Method | Score | Turns/token columns (as printed) | Std cost | Δ std | Cached cost | Δ cached |
|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | EVO SKILL | 2.80 | 4,062 / 15,475 / 1,466 / 16,941 | $0.34206 | – | $0.21998 | – |
| Claude Opus 5.5 | EFFICIENT SKILL | 3.04 | 2,165 / 11,525 / 761 / 12,286 | $0.22991 | −32.8% | $0.13911 | −36.8% |
| Gemini 3.8 Flash | EVO SKILL | 10.44 | 2,301 / 78,016 / 13,376 / 91,392 | $0.00986 | – | $0.00521 | – |
| Gemini 3.8 Flash | EFFICIENT SKILL | 8.56 | 2,302 / 64,759 / 8,364 / 73,123 | $0.00737 | −25.3% | $0.00360 | −31.0% |
| Grok 4.1 Fast | EVO SKILL | 2.71 | 2,195 / 9,440 / 10,056 / 19,496 | $0.00692 | – | $0.00613 | – |
| Grok 4.1 Fast | EFFICIENT SKILL | 1.97 | 1,915 / 5,140 / 4,271 / 9,411 | $0.00316 | −54.3% | $0.00289 | −52.9% |
| Gemma 4 26B | EVO SKILL | 5.41 | 2,314 / 34,882 / 4,677 / 39,559 | $0.00791 | – | $0.00512 | – |
| Gemma 4 26B | EFFICIENT SKILL | 3.39 | 1,339 / 11,986 / 2,174 / 14,160 | $0.00283 | −64.2% | $0.00207 | −59.6% |

Pricing (verbatim from chunk):

> "Pricing (per 1M uncached in / cached in / out tokens): Claude Opus 5.5 ($15.00 / $1.50 / $75.00, 90% cache discount); Gemini 3.8 Flash ($0.075 / $0.0075 / $0.30, 90% cache discount); Grok 4.1 Fast ($0.20 / $0.05 / $0.50, 75% cache discount); Gemma 4 26B ($0.20 / $0.10 / $0.20, 50% hosted cache discount). Relative changes ∆ use exact unrounded API costs. Under a uniform 90% prefix-cache discount across all four models, savings remain 31.0–74.5% on 10/12 pairs (−12.0%, −6.7%, −52.6% on Grok and −38.0%, −31.7%, −49.6% on Gemma across MATH-500, ALFWORLD, and SPREADSHEET BENCH)."

## Phase 2 optimization spend and break-even episodes (Table 9)
**Covers:** Table 9 caption, column definitions, and all 12 benchmark×model rows

Table 9 caption (verbatim): "Phase 2 optimization spend and deployment break-even episodes (NBE). Columns report Phase 2 target-model evaluation spend (Cprune), reflection batch count (Kbatch), estimated Claude Opus 5.5 meta-optimizer spend (Ĉmeta ≈ $0.12 Kbatch), per-episode serving savings (∆Cost = Costevo − Costours) under standard uncached billing vs. provider prefix caching ("KV-Prov"), and NBE for target-model spend alone vs. all-in (Cprune + Ĉmeta)."

| Benchmark | Model | Cprune | Kbatch | Ĉmeta | Savings/Ep Std | Savings/Ep KV-Prov | Target NBE Std | Target NBE KV-Prov | All-In NBE Std | All-In NBE KV-Prov |
|---|---|---|---|---|---|---|---|---|---|---|
| MATH-500 | Claude Opus 5.5 | $46.07 | 53 | $6.36 | $0.04193 | $0.04193 | 1,099 | 1,099 | 1,251 | 1,251 |
| MATH-500 | Gemini 3.8 Flash | $0.61 | 78 | $9.36 | $0.00054 | $0.00042 | 1,128 | 1,449 | 18,561 | 23,852 |
| MATH-500 | Grok 4.1 Fast | $0.78 | 28 | $3.36 | $0.00018 | $0.00018 | 4,326 | 4,363 | 22,938 | 23,138 |
| MATH-500 | Gemma 4 26B | $0.42 | 33 | $3.96 | $0.00085 | $0.00057 | 492 | 734 | 5,142 | 7,676 |
| ALFWorld | Claude Opus 5.5 | $95.15 | 18 | $2.16 | $0.37101 | $0.09847 | 257 | 967 | 263 | 989 |
| ALFWorld | Gemini 3.8 Flash | $1.22 | 30 | $3.60 | $0.00227 | $0.00152 | 537 | 806 | 2,120 | 3,181 |
| ALFWorld | Grok 4.1 Fast | $10.60 | 35 | $4.20 | $0.00176 | $0.00071 | 6,039 | 14,978 | 8,431 | 20,913 |
| ALFWorld | Gemma 4 26B | $2.32 | 23 | $2.76 | $0.00210 | $0.00112 | 1,102 | 2,060 | 2,414 | 4,515 |
| SpreadsheetBench | Claude Opus 5.5 | $231.28 | 30 | $3.60 | $0.11215 | $0.08087 | 2,063 | 2,860 | 2,095 | 2,905 |
| SpreadsheetBench | Gemini 3.8 Flash | $3.56 | 15 | $1.80 | $0.00250 | $0.00161 | 1,426 | 2,206 | 2,146 | 3,321 |
| SpreadsheetBench | Grok 4.1 Fast | $2.70 | 25 | $3.00 | $0.00375 | $0.00324 | 720 | 833 | 1,520 | 1,758 |
| SpreadsheetBench | Gemma 4 26B | $2.63 | 20 | $2.40 | $0.00508 | $0.00306 | 518 | 861 | 990 | 1,647 |

Notes (verbatim): "Both "Savings / Ep" (∆Cost) and break-even episode counts (NBE) are computed from exact unrounded per-episode API totals prior to 5-decimal display rounding in Table 8. Onboarding from S0 additionally incurs Phase 1 discovery cost (shared identically with EVO SKILL)."

## Optimizer meta-prompts and seed package (appendix fragment in chunk)
**Covers:** Appendix C optimizer meta-prompt setup and Appendix D.1 minimal seed package lines present in chunk

- EfficientSkill (§3) and the matched EvoSkill baseline call the same Claude Opus 5.5 meta-optimizer (5,000 max output tokens) after every 8-task training batch (B = 8).
- Proposed edits carry forward between batches and are accepted or rolled back on Dval at 4 checkpoints per epoch (Appendix A.2).
- Phase 1 (REPAIR, Skill Discovery, same prompt as EvoSkill) and Phase 2 (PRUNE, Accuracy-Guarded Pruning) apply the identical fixed template across all three benchmarks, sharing the same anti-memorization rules, tools.py instructions, and JSON output schema; only the objective block changes between phases.
- Accuracy-only objective (verbatim): "Your objective is unconstrained task success. Maximize domain coverage and pass rate by diagnosing all failure modes in the batch. Provide clear, robust procedural checklists, edge-case guardrails, and error recovery protocols so failed tasks succeed. Output tokens are unconstrained; prioritize functional correctness and domain robustness."
- Pruning objective (verbatim): "Your objective is to optimize the Pareto frontier: maintain high accuracy while aggressively compressing instructions and reducing agent execution tokens." With bullets: "Eliminate procedural redundancy, verbose conversational scaffolding, and excessive interaction turns." / "Encourage minimal-turn solutions (e.g. inspect and solve in 2 turns instead of 5). Prune verbal fluff while preserving critical constraints."
- External harness checks stated in chunk: "Bytecode compilation of tools.py and validation acceptance gates (α = 0.90, δ = 0.05) are enforced by the evaluation harness outside the meta-prompt; see Appendix A.2 for exact acceptance rules."
- Every optimization run initializes from an empty tools.py (0 words) and a minimal 20-word SKILL.md stub containing only YAML metadata and the benchmark submission line (zero task heuristics); the printed seed shows `name: spreadsheet-bench_model`, `description: Evolved skill for spreadsheet-bench.`, `# Active Skill: spreadsheet-bench_model`, and `Submission Protocol: When finished, output: SUBMIT: DONE`.
- Benchmark protocol lines in chunk: "MATH-500: Enclose final answer in \boxed{...}; ALFWORLD: Complete household task by navigating receptacles and manipulating objects."
