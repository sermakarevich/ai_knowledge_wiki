[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Counts and Harness Roster
**In one sentence:** This roster table lists task counts (N) and reported mean values with relative ratios for Freehand (ours) versus Codex/CC, Pi, OpenCode, and DeepSeek Harness across 5 benchmarks × 2 models.
## Key points
- The table covers 10 cells (5 benchmarks × 2 models: GPT-6-astra and Claude Opus 5.5) with 44 tasks per model (20 + 9 + 9 + 4 + 2).
- Freehand (Ours) is the 1.00× baseline in every cell; all other harness values carry a relative ratio in parentheses.
- Macro Average over 10 cells (Mean Time): Freehand 6.25 min, Codex / CC 7.18 min, Pi 7.24 min, OpenCode 8.70 min, DeepSeek Harness 6.89 min.
- Macro Average relative ratio: Freehand 1.00×, Codex / CC 1.22×, Pi 1.17×, OpenCode 1.62×, DeepSeek Harness 1.28×.
- Main-Paper Normalized Rel. Ratio (Ref.) row: 1.00×, 1.18×, 1.16×, 1.20×, 1.43× for Freehand, Codex/CC, Pi, OpenCode, DeepSeek Harness respectively.
- Baselines are faster than Freehand in several cells, e.g. Terminal-Bench 4 GPT-6-astra Codex 4.59 (0.73×) vs Freehand 6.28, and TB-Science GPT-6-astra Codex 9.32 (0.75×) vs Freehand 12.45.
- The largest slowdowns vs Freehand are on OSWorld 2.1 GPT-6-astra OpenCode 12.13 (3.35×) and Agents' Last Exam Claude Opus 5.5 OpenCode 2.30 (2.21×).
---
## Per-benchmark values by model and harness
**Covers:** evaluation roster tail table, page 31

| Benchmark | Model | N | Freehand (Ours) | Codex / CC | Pi | OpenCode | DeepSeek Harness |
|---|---|---|---|---|---|---|---|
| AutomationBench | GPT-6-astra | 20 | 1.97 (1.00×) | 1.94 (0.98×) | 1.63 (0.83×) | 2.45 (1.24×) | 2.50 (1.26×) |
| AutomationBench | Claude Opus 5.5 | 20 | 0.77 (1.00×) | 0.80 (1.04×) | 0.87 (1.13×) | 0.84 (1.10×) | 0.86 (1.11×) |
| Agents' Last Exam | GPT-6-astra | 9 | 2.81 (1.00×) | 3.15 (1.12×) | 2.33 (0.83×) | 4.39 (1.56×) | 3.34 (1.19×) |
| Agents' Last Exam | Claude Opus 5.5 | 9 | 1.04 (1.00×) | 2.03 (1.95×) | 2.04 (1.96×) | 2.30 (2.21×) | 2.22 (2.14×) |
| OSWorld 2.1 | GPT-6-astra | 9 | 3.62 (1.00×) | 5.97 (1.65×) | 5.01 (1.38×) | 12.13 (3.35×) | 5.99 (1.66×) |
| OSWorld 2.1 | Claude Opus 5.5 | 9 | 4.24 (1.00×) | 7.75 (1.83×) | 6.33 (1.49×) | 7.26 (1.71×) | 4.56 (1.08×) |
| Terminal-Bench 4 | GPT-6-astra | 4 | 6.28 (1.00×) | 4.59 (0.73×) | 5.01 (0.80×) | 8.78 (1.40×) | 7.71 (1.23×) |
| Terminal-Bench 4 | Claude Opus 5.5 | 4 | 5.73 (1.00×) | 4.73 (0.83×) | 5.32 (0.93×) | 7.47 (1.30×) | 6.66 (1.16×) |
| TB-Science | GPT-6-astra | 2 | 12.45 (1.00×) | 9.32 (0.75×) | 11.83 (0.95×) | 15.38 (1.24×) | 13.87 (1.11×) |
| TB-Science | Claude Opus 5.5 | 2 | 23.61 (1.00×) | 31.50 (1.33×) | 32.02 (1.36×) | 25.99 (1.10×) | 21.21 (0.90×) |

## Macro averages
**Covers:** Macro Average (10 cells, Mean Time), Macro Average Rel. Ratio, and Main-Paper Normalized Rel. Ratio rows

| Row | N total | Freehand (Ours) | Codex / CC | Pi | OpenCode | DeepSeek Harness |
|---|---|---|---|---|---|---|
| Macro Average (10 cells, Mean Time) | 44 | 6.25 min | 7.18 min | 7.24 min | 8.70 min | 6.89 min |
| Macro Average (10 cells, Rel. Ratio) | 44 | 1.00× | 1.22× | 1.17× | 1.62× | 1.28× |
| Main-Paper Normalized Rel. Ratio (Ref.) | — | 1.00× | 1.18× | 1.16× | 1.20× | 1.43× |
