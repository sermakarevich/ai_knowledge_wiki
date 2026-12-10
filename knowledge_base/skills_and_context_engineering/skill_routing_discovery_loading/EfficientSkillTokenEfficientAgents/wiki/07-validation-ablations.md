[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Validation Ablations (N=40)
**In one sentence:** On SpreadsheetBench validation (N=40), skills grow from a 20-word seed to 521–785 words plus tools code while holding pass rate and cutting output tokens, and the savings come mostly from shorter turns with fewer turns on top.
## Key points
- Seed (S0) starts at 20 SKILL.md words and 0 tools.py lines, with validation pass rates of 17.5% (Opus 5.5), 2.5% (Gemini 3.8 Flash), 15.0% (Grok 4.1 Fast), and 17.5% (Gemma 4 26B).
- Unconstrained EVOSKILL (A*) grows SKILL.md to 1,521 words (Opus), 1,271 (Gemini), 908 (Grok), 1,198 (Gemma) and reaches 82.5%, 50.0%, 67.5%, and 42.5% validation pass.
- EFFICIENTSKILL keeps the same validation pass as A* (75.0%, 50.0%, 67.5%, 37.5%) with smaller SKILL.md (785, 521, 703, 698 words) plus 554, 241, 520, 407 lines of tools.py, and lower validation output tokens (35.7k, 540.5k, 197.8k, 92.6k).
- Held-out test (N=280) under EFFICIENTSKILL reaches 88.57% (Opus), 72.50% (Gemini), 75.00% (Grok), 45.71% (Gemma) with 212.9k, 2,342.0k, 1,195.8k, and 608.6k cumulative output tokens.
- Per-episode output change splits into fewer turns and shorter turns via Eout = Tbar * n, where n = Eout / Tbar; e.g. Opus on MATH-500 keeps 1.00 turn but cuts 426 to 102 tokens/turn (-76.0%), while Grok on SpreadsheetBench cuts turns 2.71 to 1.97 (-27.3%) and tokens/turn 3,711 to 2,168 (-41.6%) for -57.5% total.
- The Gemma ALFWorld exception grows output +4.4% (turns 10.74 to 9.12 at -15.1%, but tokens/turn 8.9 to 10.9 at +22.9%), yet a shorter SKILL.md still cuts billed input tokens by 36.9% and serving cost by 36.7%.
- Input cost is modeled over T turns as Ein = sum of It, compared as standard billing Coststd = Ein*pin + Eout*pout versus provider prefix caching CostKV-prov that discounts reused prefix Ein - IT by dm in {90%, 75%, 50%}.
---
## Validation progression S0 to A* and held-out test
**Covers:** validation experiments and ablations (N=40 setting)

Table 6: Validation progression (S0 → A*) and held-out test accuracy and cumulative output tokens (Ntest = 280) under unconstrained EVOSKILL (A*), the default 10% relative floor (≥ 0.90 A*), and the 5%-point absolute slack floor (≥ A* − 5%).

| Model | Method | SKILL.md | tools.py | Val Pass | Val OutTok | Next 6 Checkpoints | Test Pass | Test OutTok |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | Seed (S0) | 20 | 0 | 17.5% | 72.1k | – | – | – |
|  | EVOSKILL (A*) | 1,521 | 0 | 82.5% | 71.7k | 72.5–80.0% (66k–85k) | 88.57% | 410.4k |
|  | EFFICIENTSKILL | 785 | 554 | 75.0% | 35.7k | – | 88.57% | 212.9k |
| Gemini 3.8 Flash | Seed (S0) | 20 | 0 | 2.5% | 496.5k | – | – | – |
|  | EVOSKILL (A*) | 1,271 | 0 | 50.0% | 599.4k | 2.5–45.0% (568k–700k) | 58.21% | 3,745.1k |
|  | EFFICIENTSKILL | 521 | 241 | 50.0% | 540.5k | – | 72.50% | 2,342.0k |
| Grok 4.1 Fast | Seed (S0) | 20 | 0 | 15.0% | 201.3k | – | – | – |
|  | EVOSKILL (A*) | 908 | 0 | 67.5% | 445.3k | 10.0–57.5% (238k–527k) | 57.50% | 2,815.8k |
|  | EFFICIENTSKILL | 703 | 520 | 67.5% | 197.8k | – | 75.00% | 1,195.8k |
| Gemma 4 26B | Seed (S0) | 20 | 0 | 17.5% | 108.2k | – | – | – |
|  | EVOSKILL (A*) | 1,198 | 0 | 42.5% | 156.4k | 32.5–40.0% (144k–204k) | 47.14% | 1,309.5k |
|  | EFFICIENTSKILL | 698 | 407 | 37.5% | 92.6k | – | 45.71% | 608.6k |

## Validation and test under accuracy floors
Selected rows present in chunk for SpreadsheetBench:

| Model | S0 → A* Val (%) | Test (%) | OutTok | 10% Relative Floor Test (%) | OutTok | 5%-Point Slack Test (%) | OutTok |
|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | 17.5 → 82.5 | 88.57 | 410.4k | 88.57 | 212.9k | 88.57 | 212.9k |
| Gemini 3.8 Flash | 2.5 → 50.0 | 58.21 | 3,745.1k | 72.50 | 2,342.0k | 69.29 | 2,285.8k |
| Grok 4.1 Fast | 15.0 → 67.5 | 57.50 | 2,815.8k | 75.00 | 1,195.8k | 74.64 | 1,239.6k |
| Gemma 4 26B | 17.5 → 42.5 | 47.14 | 1,309.5k | 45.71 | 608.6k | 47.86 | 551.0k |

## Turn reduction vs. per-turn output compression
Definition from chunk:

> "Define mean output tokens per turn as n = Eout / Tbar, so mean output tokens per episode factor as Eout = Tbar · n."

Table 7: Breakdown of per-episode output-token changes (ΔEout) from unconstrained EVOSKILL to EFFICIENTSKILL into mean turns (Tbar) and mean output tokens per turn (n = Eout / Tbar).

| Benchmark | Model | Tevo → Teff | nevo → neff (Tok/T) | Δ Turns | Δ Tok/T | ΔEout |
|---|---|---|---|---|---|---|
| MATH-500 | Claude Opus 5.5 | 1.00 → 1.00 | 426 → 102 | 0.0% | −76.0% | −76.0% |
|  | Gemini 3.8 Flash | 1.76 → 1.04 | 985 → 522 | −40.9% | −47.0% | −68.7% |
|  | Grok 4.1 Fast | 1.01 → 1.00 | 1,918 → 1,665 | −0.4% | −13.8% | −14.1% |
|  | Gemma 4 26B | 1.70 → 1.19 | 794 → 677 | −30.2% | −14.5% | −40.3% |
| ALFWorld | Claude Opus 5.5 | 10.21 → 7.33 | 91 → 51 | −28.2% | −43.9% | −59.7% |
|  | Gemini 3.8 Flash | 9.85 → 7.16 | 579 → 161 | −27.2% | −72.2% | −79.7% |
|  | Grok 4.1 Fast | 9.15 → 8.71 | 1,395 → 1,418 | −4.8% | +1.6% | −3.2% |
|  | Gemma 4 26B | 10.74 → 9.12 | 8.9 → 10.9 | −15.1% | +22.9% | +4.4% |
| SpreadsheetBench | Claude Opus 5.5 | 2.80 → 3.04 | 524 → 250 | +8.7% | −52.3% | −48.1% |
|  | Gemini 3.8 Flash | 10.44 → 8.56 | 1,281 → 977 | −18.0% | −23.8% | −37.5% |
|  | Grok 4.1 Fast | 2.71 → 1.97 | 3,711 → 2,168 | −27.3% | −41.6% | −57.5% |
|  | Gemma 4 26B | 5.41 → 3.39 | 865 → 641 | −37.3% | −25.8% | −53.5% |

Note from chunk:

> "On ALFWORLD, Gemma emits 0 reasoning tokens (95.2 → 99.4 action tok/ep), while 15.1% fewer turns and a shorter SKILL.md cut billed input tokens by 36.9% and serving cost by 36.7% (Tables 2 and 8)."

## Multi-turn input billing, prefix caching and optimization payback
Points present in chunk:

- Turn 1 sends I1 tokens (skill instructions plus task description), and each later turn appends new action–observation tokens (about 30–46 per turn on ALFWorld versus about 700–1,400 on SpreadsheetBench).
- Standard billing: `Coststd = Ein pin + Eout pout`.
- Provider prefix caching: the prior prefix It−1 hits the cache on turns t ≥ 2, totaling Ein − IT cached-read tokens, leaving IT billed at full input rate, with provider discount dm in {90%, 75%, 50%}.
- Phase 2 cost: Phase 1 discovery is shared with EVOSKILL, Cprune is the extra Phase 2 target-model spend, and break-even volume is NBE = ceil(Cprune / ΔCost), which is 257–2,063 standard episodes (734–2,860 under KV-Prov) on 10 of 12 pairs.

**Covers:** validation experiments and ablations (N=40 setting)
