[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Experiments
**In one sentence:** Across 11 model–benchmark settings, Freehand achieves the highest official score and the lowest per-task cost of any evaluated harness — strictly outperforming every baseline in both — while also achieving the fastest average runtime, with zero model- or domain-specific tuning.
## Key points
- Evaluates GPT-6-astra and Claude Opus 5.5 across five cross-domain benchmarks plus Gemini 4 Carbon on Terminal-Bench 4, for 11 model–benchmark settings all at `high` reasoning effort.
- Compares Freehand against each model's first-party harness (Codex; Claude Code; Gemini CLI), plus OpenCode, Pi, and DeepSeek Harness across all 10 Astra/Opus settings, and bash-only mini-swe-agent (`v2.4.6`) on Terminal-Bench 4, all pinned to latest default versions in identical containers with official verifiers.
- Spans 191 evaluation rounds (2–5 independent rounds per benchmark), with Freehand cross-round score SD of 0.2–4.0 pp and per-round means ± SD in Appendix D, Table 6; Freehand uses the identical prompt and interface across all models and benchmarks.
- Averaged over the ten Astra and Opus settings, Freehand scores 63.2% versus 58.4% first-party, 59.3% Pi, 57.4% DeepSeek Harness, and 56.8% OpenCode, at $3.41 per task versus $6.48, $4.59, $13.31, and $5.06.
- Relative to co-designed first-party harnesses, Freehand improves accuracy by +5.1 pp on average (up to +7.9 pp on OSWorld 2.1 Astra, +7.6 pp on Terminal-Bench 4 Carbon, +7.0 pp on Terminal-Bench 4 Opus) while cutting mean per-task cost by 45% ($3.89 vs. $7.14; −30% to −71% per setting).
- Achieves 31.7 min normalized net runtime per task versus 32.0 min OpenCode, 33.0 min first-party, 35.2 min DeepSeek Harness, and 36.5 min Pi, independently corroborated by a controlled same-machine, same-API 5-way lockstep rerun in Appendix H.
- Strictly dominates all third-party harnesses in score and cost in every setting, including +5.8 pp on average over DeepSeek Harness at 74% lower mean cost ($3.41 vs. $13.31) and +3.5 pp over mini-swe-agent at 23% lower cost ($3.34 vs. $4.33); aggregate gains are significant at _p <_ 0 _._ 001.
---
## 4.1 Experimental Setup
**Covers:** Section 4.1

**Models, benchmarks, and protocol.** From the chunk:

> "We evaluate GPT-6-astra and Claude Opus 5.5 across five cross-domain benchmarks, plus Gemini 4 Carbon on Terminal-Bench 4 (11 model–benchmark settings, all at `high` reasoning effort)"

| Benchmark | Tasks | Domain (per chunk) |
|---|---|---|
| Terminal-Bench 4 | 63 | systems/security tasks |
| TerminalBench Science | 70 | scientific computing tasks |
| Agents' Last Exam (ALE) | 105 | research/engineering tasks |
| OSWorld 2.1 | 108 | Ubuntu GUI tasks |
| AutomationBench | 600 | enterprise workflow tasks |

Baselines compared:
- Each model's first-party harness: Codex; Claude Code; Gemini CLI
- OpenCode, Pi, and DeepSeek Harness across all 10 GPT-6-astra and Claude Opus 5.5 settings
- Minimal bash-only evaluation baseline mini-swe-agent (`v2.4.6`) on Terminal-Bench 4

Protocol details stated in the chunk:
- All harnesses pinned to their latest default versions at evaluation time and run in identical containers and official verifiers (Appendix C; Freehand uses the identical prompt and interface across all models and benchmarks).
- 191 evaluation rounds (2–5 independent rounds per benchmark depending on task count; cross-round score SD for Freehand is 0.2–4.0 pp, with complete per-round means _±_ SD in Appendix D, Table 6).
- Reports official score (%), execution cost at unified list prices (Appendix C), and unified net per-task runtime normalized across host hardware, concurrency, and API speed drift (with full normalization methodology and an independent controlled 5-way lockstep validation in Appendix H).

## 4.2 Main Results
**Covers:** Section 4.2 (Table 2; Figure 3)

Headline claim from the chunk:

> "Across all 11 model–benchmark settings (Table 2), Freehand achieves both the highest official score and the lowest per-task cost of any evaluated harness—strictly outperforming every baseline in score and cost across all 11 settings—while also achieving the fastest average runtime."

Average over the ten GPT-6-astra and Claude Opus 5.5 settings (Figure 3):

| Harness | Mean score (%) | Mean cost per task ($) | Normalized net runtime per task (min) |
|---|---|---|---|
| Freehand | 63.2 | 3.41 | 31.7 |
| First-party harnesses | 58.4 | 6.48 | 33.0 |
| Pi | 59.3 | 4.59 | 36.5 |
| DeepSeek Harness | 57.4 | 13.31 | 35.2 |
| OpenCode | 56.8 | 5.06 | 32.0 |

Figure caption as given in the chunk:

> "**Figure 3** Average performance across the ten GPT-6-astra and Claude Opus 5.5 settings. Mean score, per-task cost, and normalized net runtime of each harness across five benchmarks and two models (per-setting results in Table 2; runtime normalization and controlled validation in Appendix H; the score axis starts at 50)."

Versus first-party harnesses co-designed for their own flagship models (Codex, Claude Code, and Gemini CLI):
- +5.1 pp average accuracy improvement (up to +7.9 pp on OSWorld 2.1 Astra, +7.6 pp on Terminal-Bench 4 Carbon, and +7.0 pp on Terminal-Bench 4 Opus).
- 45% lower mean per-task cost ($3.89 vs. $7.14; _−_ 30% to _−_ 71% per setting; 47% across the ten Astra and Opus settings).
- All with zero model- or domain-specific tuning, including beating GUI-equipped first-party and open-source stacks on OSWorld 2.1 on both Astra (76.2%, $4.51, 12.0 min) and Opus (80.1%, $2.09, 15.5 min) at less than half the first-party cost (29%–47%) and roughly half the runtime.

Versus every evaluated third-party harness (OpenCode, Pi, DeepSeek Harness, and mini-swe-agent), Freehand strictly dominates in both score and cost across every setting:
- On Terminal-Bench 4, removing Pi's remaining file-tool rules and threshold compaction yields +6.0 pp (Astra) and +4.8 pp (Opus) at 18–35% lower cost (26% lower mean cost than Pi across all 10 settings: $3.41 vs. $4.59).
- Surpasses DeepSeek Harness across all 10 settings by +2.4 to +11.0 pp (+5.8 pp on average) at 18–86% lower cost (74% lower mean cost: $3.41 vs. $13.31, e.g., +11.0 pp at $8.54 vs. $59.71 on Terminal-Bench Science Astra and +9.4 pp at $4.51 vs. $20.88 on OSWorld 2.1 Astra).
- Beats bash-only mini-swe-agent by +3.5 pp at 23% lower cost ($3.34 vs. $4.33; Appendix I).

Statistical significance and forward pointer, as stated in the chunk:

> "Task-level paired permutation tests and two-level cluster bootstraps confirm that Freehand's aggregate score gains and cost reductions against first-party and open-source harnesses are all statistically significant ( _p <_ 0 _._ 001; complete statistical methodology, per-setting tests, and ablation/interaction analyses appear in Appendix G). Why does removing these external presets simultaneously raise capability and cut execution cost nearly in half? Section 5 dissects both mechanisms."
