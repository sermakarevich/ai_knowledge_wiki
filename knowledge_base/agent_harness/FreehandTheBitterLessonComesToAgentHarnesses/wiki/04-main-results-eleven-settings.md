[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Main Results Across All 11 Settings
**In one sentence:** Across all 11 model–benchmark settings Freehand gets the highest score at the lowest per-task cost — and the fastest average runtime — beating every baseline harness on both score and cost.
## Key points
- Freehand is strictly best on all 11 settings: highest official score and lowest per-task cost versus every baseline, plus the fastest average runtime.
- Ten-setting average (GPT-6-astra + Claude Opus 5.5, Figure 3): Freehand scores 63.2% vs 58.4% first-party, 59.3% Pi, 57.4% DeepSeek Harness, 56.8% OpenCode.
- Same ten-setting average for cost: $3.23 per task vs $6.70 first-party, $4.49 Pi, $12.76 DeepSeek Harness, $5.16 OpenCode.
- Same ten-setting average for runtime: 31.7 min normalized net runtime vs 32.0 min OpenCode, 33.0 min first-party, 35.1 min DeepSeek Harness, 36.5 min Pi.
- Versus first-party harnesses (Codex, Claude Code, Gemini CLI): +5.1 pp average accuracy gain while cutting mean per-task cost 49% ($3.73 vs $7.34; −30% to −74% per setting), with zero model- or domain-specific tuning.
- On OSWorld 2.1 Freehand beats GUI-equipped stacks on both models — Astra 76.2% at $3.96 in 12.0 min, Opus 80.1% at $2.09 in 15.5 min — at roughly one-quarter the first-party cost and roughly half the runtime.
- Versus third-party harnesses it strictly dominates OpenCode, Pi, DeepSeek Harness, and mini-swe-agent on score and cost in every setting, with aggregate gains confirmed significant (p < 0.001).
---
## Strict dominance across all 11 settings
Across all 11 model–benchmark settings (Table 2), Freehand achieves "both the highest official score and the lowest per-task cost of any evaluated harness — strictly outperforming every baseline in score and cost across all 11 settings — while also achieving the fastest average runtime."
**Covers:** Section 4.2 opening claim over all 11 model–benchmark settings (Table 2)

## Ten-setting average — Figure 3
Averaged over the ten GPT-6-astra and Claude Opus 5.5 settings (Figure 3):

| Harness | Mean score (%) | Mean cost ($/task) | Mean runtime (min) |
|---|---|---|---|
| Freehand | 63.2 | 3.23 | 31.7 |
| First-party | 58.4 | 6.70 | 33.0 |
| Pi | 59.3 | 4.49 | 36.5 |
| DeepSeek Harness | 57.4 | 12.76 | 35.1 |
| OpenCode | 56.8 | 5.16 | 32.0 |

Higher score is better; lower cost and runtime are better. Runtime is normalized net runtime per task. The runtime result is "independently corroborated by a controlled same-machine, same-API 5-way lockstep rerun in Appendix H." Figure caption: "Mean score, per-task cost, and normalized net runtime of each harness across five benchmarks and two models (per-setting results in Table 2; runtime normalization and controlled validation in Appendix H; the score axis starts at 50)."
**Covers:** Figure 3 average over ten Astra/Opus settings

## Against first-party harnesses
"Relative to first-party harnesses co-designed for their own flagship models (Codex, Claude Code, and Gemini CLI), Freehand improves accuracy by +5.1 pp on average (up to +7.9 pp on OSWorld 2.1 Astra, +7.6 pp on Terminal-Bench 4 Carbon, and +7.0 pp on Terminal-Bench 4 Opus) while cutting mean per-task cost by 49% ($3.73 vs. $7.34; −30% to −74% per setting) — all with zero model- or domain-specific tuning."

On OSWorld 2.1 it beats "GUI-equipped first-party and open-source stacks" on both models: Astra (76.2%, $3.96, 12.0 min) and Opus (80.1%, $2.09, 15.5 min), "at roughly one-quarter the first-party cost and roughly half the runtime."
**Covers:** Section 4.2 first-party comparison including OSWorld 2.1 Astra/Opus numbers

## Against third-party harnesses
"Freehand also strictly dominates every evaluated third-party harness (OpenCode, Pi, DeepSeek Harness, and mini-swe-agent) in both score and cost across every setting":

- On Terminal-Bench 4, "removing Pi's remaining file-tool rules and threshold compaction yields +6.0 pp (Astra) and +4.8 pp (Opus) at 20–35% lower cost (28% lower mean cost than Pi across all 10 settings: $3.23 vs. $4.49)."
- Versus DeepSeek Harness across all 10 settings: "+2.3 to +10.9 pp (+5.8 pp on average) at 18–86% lower cost (75% lower mean cost: $3.23 vs. $12.76, e.g., +10.9 pp at $7.71 vs. $56.56 on Terminal-Bench Science Astra and +9.4 pp at $3.96 vs. $19.58 on OSWorld 2.1 Astra)."
- Versus bash-only mini-swe-agent: "+3.5 pp at 26% lower cost ($3.12 vs. $4.21)."
**Covers:** Section 4.2 third-party comparison (Pi, DeepSeek Harness, mini-swe-agent)

## Statistical significance and what comes next
"Task-level paired permutation tests and two-level cluster bootstraps confirm that Freehand's aggregate score gains and cost reductions against first-party and open-source harnesses are all statistically significant (p < 0.001; complete statistical methodology, per-setting tests, and ablation/interaction analyses appear in Appendix G)."

Closing question leading into Section 5: "Why does removing these external presets simultaneously raise capability and cut execution cost nearly in half? Section 5 dissects both mechanisms."
**Covers:** Section 4.2 significance statement and bridge to Section 5
