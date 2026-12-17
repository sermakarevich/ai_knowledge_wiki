> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix D: Model and Harness Configurations
**In one sentence:** Appendix D specifies the 14 model–harness configurations evaluated on Search-Engine Bench — six proprietary and eight open-weight models, all at maximum reasoning, ten running Claude Code v2.1.309 (including all eight open-weight models) and four GPT-6 models running Codex v0.164.0, with all 23 GPU tasks run on an identical NVIDIA A100-SXM4 40GB GPU across Stage 1 and Stage 2.
## Key points
- Table 14 lists “The 14 model–harness configurations evaluated on Search-Engine Bench, listed by overall Score@1 within each group” — 6 proprietary models and 8 open-weight models.
- Every configuration in Table 14 uses Reasoning = `max`, spanning release dates from 2026-07-16 (Kimi K3) to 2026-11-09 (Claude Fable 5.2).
- Ten configurations ran Claude Code v2.1.309 — Claude Fable 5.2, Claude Opus 5.5, and all eight open-weight models — while the four GPT-6 models (Sol, Astra, Terra, Luna) ran Codex v0.164.0.
- Although community submissions are not restricted to one GPU, all 14 report configurations ran all 23 GPU tasks on an identical NVIDIA A100-SXM4 40GB GPU, keeping the assigned single GPU across both Stage 1 and Stage 2, for controlled comparison.
- In every Claude Code configuration, including all eight open-weight models, “both the main agent and any spawned subagents invoke the exact same configured model.”
- Provider routes differ by model: Claude Fable 5.2 ran through the direct Anthropic API as `anthropic/claude-fable-5.2`, while GLM 5.3 and GLM 5.3 Flash used the official Z.ai endpoint via TokenPlus (SiliconFlow).
- The table fragment preceding Appendix D on p. 34 reports a proprietary-minus-open-weight gap (∆, Prop. − Open) ranging from +17.8 to +43.4 across its ten unlabelled columns, with the largest gap in the fourth column.

---
## Preceding score table (fragment)

The chunk opens mid-table on p. 34, before the Appendix D heading. The fragment's column headings are not present in this chunk, so the ten numeric columns are reproduced below as Column 1–Column 10 in source order, with bolding preserved from the source. The trailing row is the proprietary-minus-open-weight gap.

| Model | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 | Column 7 | Column 8 | Column 9 | Column 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| _Proprietary Models (6)_ | | | | | | | | | | |
| Claude Fable 5.2 | **53.6** | **49.3** | **48.2** | 90.5 | **56.3** | 48.3 | **56.3** | **49.0** | **50.4** | **57.8** |
| Claude Opus 5.5 | 49.5 | 44.2 | 43.2 | **91.9** | 45.9 | **51.5** | 49.8 | 46.9 | 44.7 | 56.2 |
| GPT-6.1 Sol | 49.1 | 36.4 | 45.7 | 52.7 | 48.2 | 44.2 | 49.8 | 42.9 | 47.3 | 44.7 |
| GPT-6 Astra | 49.3 | 33.5 | 45.7 | 47.5 | 46.8 | 44.8 | 49.7 | 42.0 | 46.6 | 44.4 |
| GPT-6.1 Terra | 42.7 | 41.8 | 40.2 | 62.5 | 43.0 | 41.9 | 44.7 | 40.2 | 40.9 | 46.1 |
| GPT-6 Luna | 14.9 | 6.5 | 14.7 | 0.0 | 11.1 | 15.5 | 10.5 | 15.8 | 15.8 | 7.4 |
| _Proprietary Mean_ | _43.2_ | _35.3_ | _39.6_ | _57.5_ | _41.9_ | _41.0_ | _43.5_ | _39.5_ | _40.9_ | _42.8_ |
| _Open-Weight Models (8)_ | | | | | | | | | | |
| DeepSeek V4.1 Flash 1017 | 28.0 | 26.1 | 27.2 | 31.2 | 28.1 | 27.0 | 32.2 | 22.8 | 25.3 | 32.4 |
| Kimi K3.1 Pro | 28.6 | 19.2 | 28.2 | 13.1 | 25.3 | 28.2 | 28.4 | 24.7 | 27.7 | 24.3 |
| Kimi K3 | 25.5 | 24.9 | 25.1 | 27.3 | 24.7 | 26.2 | 24.5 | 26.3 | 23.7 | 28.9 |
| Step 5 Preview | 21.3 | 12.8 | 19.5 | 19.1 | 17.9 | 21.4 | 19.2 | 19.7 | 19.2 | 20.0 |
| MiMo-V2.6-Pro | 20.9 | 10.1 | 20.8 | 0.0 | 21.8 | 14.7 | 19.1 | 18.2 | 20.6 | 14.4 |
| GLM 5.3 | 19.8 | 13.0 | 18.8 | 14.6 | 21.4 | 14.6 | 19.1 | 17.6 | 17.8 | 19.5 |
| GLM 5.3 Flash | 17.5 | 12.0 | 17.4 | 7.5 | 17.3 | 15.2 | 15.9 | 16.8 | 16.7 | 15.7 |
| MiMo-V2.6-Flash | 16.9 | 9.2 | 17.1 | 0.0 | 20.3 | 9.1 | 17.2 | 13.3 | 14.4 | 17.2 |
| _Open-Weight Mean_ | _22.3_ | _15.9_ | _21.8_ | _14.1_ | _22.1_ | _19.5_ | _22.0_ | _19.9_ | _20.7_ | _21.5_ |
| **Gap (∆, Prop. − Open)** | **+20.9** | **+19.4** | **+17.8** | **+43.4** | **+19.8** | **+21.5** | **+21.5** | **+19.6** | **+20.2** | **+21.3** |

## Table 14: The 14 model–harness configurations

**Table 14** caption, verbatim:

> The 14 model–harness configurations evaluated on Search-Engine Bench, listed by overall Score@1 within each group.

### Proprietary models

| Model | Agent Harness | Version | Provider Route | Reasoning | Release Date |
|---|---|---|---|---|---|
| Claude Fable 5.2 | Claude Code | v2.1.309 | Anthropic | max | 2026-11-09 |
| Claude Opus 5.5 | Claude Code | v2.1.309 | OpenRouter | max | 2026-09-22 |
| GPT-6.1 Sol | Codex | v0.164.0 | OpenAI | max | 2026-09-29 |
| GPT-6 Astra | Codex | v0.164.0 | OpenAI | max | 2026-09-03 |
| GPT-6.1 Terra | Codex | v0.164.0 | OpenRouter | max | 2026-10-26 |
| GPT-6 Luna | Codex | v0.164.0 | OpenRouter | max | 2026-09-22 |

### Open-weight models

| Model | Agent Harness | Version | Provider Route | Reasoning | Release Date |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | Claude Code | v2.1.309 | DeepSeek via OpenRouter | max | 2026-10-17 |
| Kimi K3.1 Pro | Claude Code | v2.1.309 | Moonshot AI | max | 2026-10-23 |
| Kimi K3 | Claude Code | v2.1.309 | Moonshot AI | max | 2026-07-16 |
| Step 5 Preview | Claude Code | v2.1.309 | StepFun | max | 2026-09-20 |
| MiMo-V2.6-Pro | Claude Code | v2.1.309 | Xiaomi via OpenRouter | max | 2026-09-21 |
| GLM 5.3 | Claude Code | v2.1.309 | Z.ai | max | 2026-08-18 |
| GLM 5.3 Flash | Claude Code | v2.1.309 | Z.ai | max | 2026-08-26 |
| MiMo-V2.6-Flash | Claude Code | v2.1.309 | Xiaomi via OpenRouter | max | 2026-09-21 |

## Single-GPU hardware

> Although Search-Engine Bench does not restrict community submissions to a single GPU model and displays each submission’s GPU model on the public leaderboard, all 14 configurations evaluated in this report ran all 23 GPU tasks on an identical NVIDIA A100-SXM4 40GB GPU for controlled comparison. Every run kept its assigned single GPU across both Stage 1 and Stage 2.

## Claude Code subagent parity and provider routes

> In every configuration running Claude Code, including all eight open-weight models, both the main agent and any spawned subagents invoke the exact same configured model. Claude Fable 5.2 (anthropic/claude-fable-5.2) ran through the direct Anthropic API. GLM 5.3 and GLM 5.3 Flash used the official Z.ai endpoint via TokenPlus (SiliconFlow).

**Covers:** Appendix D Model and Harness Configurations — Table 14 (14 model–harness configurations: 6 proprietary, 8 open-weight) and the following Single-GPU Hardware and Claude Code Subagent Parity and Provider Routes notes (pp. 34–35), plus the preceding unlabelled-column score table fragment on p. 34.
