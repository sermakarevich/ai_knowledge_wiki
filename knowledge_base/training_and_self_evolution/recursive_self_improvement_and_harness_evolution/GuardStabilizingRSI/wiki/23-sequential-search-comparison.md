[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Parallel M=2 pooling vs equal-budget sequential search
**In one sentence:** At matched total candidate-evaluation budget TM = 2T on dual-axis ITSM, parallel M=2 candidate pooling with group-standardized fitness selection beats equal-budget single-candidate sequential M=1, 2T search by +2.23pp pooled ACC while cutting rejected gate rounds by 64% and turning backward transfer positive.
## Key points
- Controlled arms share identical paired-regret Analyze stage, rule pinning, and Soft-HURT Gate (δnoise = 15) on per-stage train splits, with candidates sampled from shared seed s0 every round and no cross-round ContrastEvolve updates, to isolate pooling.
- GUARD parallel M=2 (TM = 2T) reaches 81.08% pooled / 81.26% macro ACC vs W0 at 72.61% pooled / 73.39% macro ACC, a +8.47pp gain (p = 1.2×10−5), with 0/2 regressed axes.
- Against equal-budget sequential GUARD Sequential (M=1, 2T, 78.85% pooled / 79.15% macro), parallel pooling wins by +2.23pp pooled (p = 0.0267) and +3.26pp on evolving_tools (p = 0.0495).
- Against single-candidate GUARD w/o Pool (M=1, T, 77.20% pooled / 77.70% macro), parallel pooling wins by +3.88pp pooled (p = 0.0029) and +6.64pp on evolving_tools (p = 0.0033).
- Parallel pooling achieves positive backward transfer (Task BWT +0.61%) while both M=1 arms stay negative (−1.28% sequential, −1.65% w/o Pool), with Macro FWT +6.69pp vs +5.50pp and +3.58pp.
- Gate efficiency: parallel M=2 logs 3 promoted / 4 rejected (4 ledger entries) vs 2/5 (11 entries) for sequential and 1/6 (6 entries) for M=1, T — a 64% cut in rejected gate rounds (4 vs 11).
- All three GUARD configurations beat W0 with 0/2 regressed axes on this ITSM ablation (Skills ACC / Tools ACC split reported in Table C.8).

---
## Equal-budget setup
**Covers:** Table C.8 header and design notes (chunk lines 92–101)

Controlled single-model Gemini 4 Propose-stage and equal-budget (TM) ablation on EvoHarnessBench ITSM (7 continual stages across evolving_skills [T=4, N=59] and evolving_tools [T=3, N=73]; pooled N=132 held-out test tasks × 3 replicates = 396 final-stage rollouts/arm). All evolving arms run in isolated MCP sandboxes with zero shared rollouts.

> "to isolate pooling, every arm samples candidates from the shared seed 𝑠0 in every round, without cross-round ContrastEvolve updates."

Two-sided paired sign-flip p-values are computed over all N=132 task-level deltas (†: p=0.0267 vs. GUARD Sequential [M=1, 2T] and p=0.0029 vs. GUARD w/o Pool [M=1, T]).

## Table C.8 — headline numbers
**Covers:** Table C.8 body (chunk lines 103–107)

| Arm (ITSM, Unified Gemini 4) | Propose-Stage Configuration | Skills ACC | Tools ACC | Task ACC (Macro) | Δ vs. W0 (p) | Macro Solved | Macro FWT / Task BWT | Prom. / Rej. (Ledger) |
|---|---|---|---|---|---|---|---|---|
| No-Evolve (W0, Control) | Static base harness (M=0) | 80.70% | 66.08% | 72.61% (73.39%) | — | 51.36% | +0.00pp / −3.44% | 0 / 7 (0) |
| GUARD w/o Pool (M=1, T) | Single candidate (TM=T) | 82.46% | 72.95% | 77.20% (77.70%) | +4.59pp (0.0009) | 53.25% | +3.58pp / −1.65% | 1 / 6 (6) |
| GUARD Sequential (M=1, 2T seq.) | 2 sequential rounds/stage (TM=2T) | 81.96% | 76.34% | 78.85% (79.15%) | +6.24pp (0.0006) | 56.09% | +5.50pp / −1.28% | 2 / 5 (11) |
| GUARD (Ours) | Parallel M=2 pool + arg max_m Â_m (TM=2T) | 82.93% | 79.59% | 81.08%† (81.26%) | +8.47pp (1.2×10−5) | 56.61% | +6.69pp / +0.61% | 3 / 4 (4) |

Bold marks best per column; all three GUARD configurations have 0/2 regressed axes.

## Verbatim claim
**Covers:** chunk opening paragraph (lines 3–11)

> "At matched total candidate-evaluation budget 𝑇𝑀 = 2𝑇, parallel 𝑀=2 candidate pooling with group-standardized fitness selection (81.08% pooled / 81.26% macro ACC) outperforms single-candidate sequential 𝑀=1, 2𝑇 search (78.85%, +2.23pp, 𝑝 = 0.0267; +3.26pp, 𝑝 = 0.0495 on evolving_tools) while cutting rejected gate rounds by 64% (4 vs. 11 ledger entries), beats single-candidate 𝑀=1, 𝑇 (77.20%) by +3.88pp pooled (𝑝 = 0.0029) and +6.64pp on evolving_tools (𝑝 = 0.0033), and achieves positive backward transfer (BWT +0.61% vs. −1.28% and −1.65% under 𝑀=1)."

## Context tables in this chunk
**Covers:** Tables C.5–C.7 as included in chunk (lines 13–87)

- Table C.5: full 5-domain EvoHarnessBench continual evolution summary (236 local-gym test tasks across 16 stages plus hosted Calendar track); e.g. hosted Calendar 71.91%/48.84% W0 → 80.80%/58.14% GUARD; local-gym abstentions hold Wfinal = W0 on Calendar (77.15%), Drive (71.78%), HR (61.67%).
- Table C.6: offline calibration of reference-free two-layer self-reviewer S(τ) and Soft-HURT gate — false-positive pass on Layer-1-failed traces 22.2% (1-layer) → 0.0% (0/23); official verifier ACC on Layer-1-only fail vs pass 45.97% → 73.90% (+27.92pp, 82.6% NPV); execution-gated promotions 19/19 Δtest ≥ 0.
- Table C.7: matched five-domain leave-one-out ablation (M=2) — GUARD macro ACC 66.46% vs w/o Analyze 59.13% (−7.33pp, 2/5 regressed) vs w/o Soft-HURT Gate 56.11% (−10.35pp, 3/5 regressed, 16/0 promoted/rejected).
