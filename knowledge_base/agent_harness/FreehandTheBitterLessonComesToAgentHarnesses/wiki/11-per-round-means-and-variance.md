[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Benchmark Model Harness Mean ± SD
**In one sentence:** The per-round mean ± SD table reports score, cost, time, input tokens, and every per-round official score for each benchmark–model–harness cell, with Freehand the top score and lowest cost/tokens in all ten frontier benchmark–model groups and stable round-to-round variance.
## Key points
- On TB4 (N = 63, 5 rounds), Astra Freehand scores 57.1 ± 3.0 at $3.12 ± 0.09, beating Codex (54.6 ± 1.8, $5.88), OpenCode (54.3 ± 4.1), mini-swe-agent (53.7 ± 5.5), Pi (51.1 ± 2.8), and DeepSeek Harness (51.1 ± 3.6).
- On TB4 with Opus 5.5, Freehand scores 61.9 ± 1.6 at $3.38 ± 0.19, beating DeepSeek Harness (57.5 ± 4.4), Pi (57.1 ± 5.8), Claude Code (54.9 ± 2.7), and OpenCode (48.9 ± 7.2).
- On TB-Science (N = 70, 3 rounds), Astra Freehand scores 63.8 ± 2.2 (per-round: 65.7, 64.3, 61.4) at $7.71 with 2.22M input tokens, beating Pi (62.9 ± 2.5), OpenCode (61.0 ± 1.6), Codex (58.1 ± 5.8), and DeepSeek Harness (52.9 ± 3.8, $56.56, 33.19M tokens).
- On ALE (N = 105, 3 rounds), Astra Freehand scores 67.5 ± 0.4 (67.0, 67.7, 67.7) at $1.92 with 0.59M tokens, and Opus 5.5 Freehand scores 66.5 ± 1.3 at $1.16 — top score and lowest cost/tokens in both model groups.
- On OSWorld 2.1 (N = 108, 3 rounds), Astra Freehand scores 76.2 ± 1.5 at $3.96 in 12.0 ± 0.7 min, and Opus 5.5 Freehand scores 80.1 ± 2.1 at $2.09 — top score and lowest cost in both model groups.
- On AutoBench (N = 600, 2 rounds), Astra Freehand scores 49.5 ± 0.2 (49.3, 49.7) at $0.56 with 0.18M tokens, and Opus 5.5 Freehand scores 54.4 ± 0.6 at $0.19 with 0.12M tokens — top score and lowest cost/tokens in both groups.
- Controlled ablations (Table 6, GPT-6-astra): on TB4 Freehand (57.1 ± 3.0) vs Freehand w/o Self-Management (56.8 ± 2.1, tokens 1.40M vs 0.99M) vs Freehand +Codex Prompt+Tools (54.6 ± 2.9, $4.78, 2.11M tokens); on ALE Freehand (67.5 ± 0.4) vs w/o Self-Management (67.7 ± 1.0) vs +Codex Prompt+Tools (63.7 ± 1.0).
- Lower-tier models on TB4 (Table 7, 63 tasks, 5 rounds): the first-party harness scores higher in all three cases — GPT-6 Sol Codex 34.9 ± 1.9 vs Freehand 29.2 ± 5.2; Claude Sonnet 5.5 Claude Code 41.6 ± 6.3 vs Freehand 34.9 ± 3.2; DeepSeek V4.1 Flash DeepSeek Harness 28.9 ± 7.3 vs Freehand 23.8 ± 6.3 — while Freehand is 60% cheaper than Codex on Sol ($0.97 vs $2.42), on par with Claude Code on Sonnet ($1.75 vs $1.70), and cuts input tokens 25% on DeepSeek self-hosted (18.46M vs 24.72M) at matched runtime (191.9 vs 192.2 min).
---
## Main per-round mean ± SD table
**Covers:** Benchmark–model–harness Mean ± SD, Cost ($), Time (m), In Tok (M), per-round official scores

| Benchmark | Model | Harness | Mean ± SD | Cost ($) | Time (m) | In Tok (M) | Per-round official scores |
|---|---|---|---|---|---|---|---|
| TB4 (N = 63) | Astra | Codex | 54.6 ± 1.8 | 5.88 ± 0.27 | 19.0 ± 1.1 | 3.32 | 57.1, 55.6, 54.0, 52.4, 54.0 |
| TB4 (N = 63) | Astra | OpenCode | 54.3 ± 4.1 | 5.33 ± 0.59 | 21.2 ± 1.1 | 2.87 | 60.3, 55.6, 52.4, 49.2, 54.0 |
| TB4 (N = 63) | Astra | mini-swe-agent | 53.7 ± 5.5 | 4.21 ± 0.29 | 19.2 ± 1.0 | 1.79 | 57.1, 50.8, 60.3, 54.0, 46.0 |
| TB4 (N = 63) | Astra | Pi | 51.1 ± 2.8 | 3.89 ± 0.22 | 19.6 ± 0.9 | 1.90 | 49.2, 49.2, 52.4, 49.2, 55.6 |
| TB4 (N = 63) | Astra | DeepSeek Harness | 51.1 ± 3.6 | 16.24 ± 1.24 | 33.2 ± 1.7 | 10.25 | 52.4, 55.6, 52.4, 49.2, 46.0 |
| TB4 (N = 63) | Astra | Freehand | 57.1 ± 3.0 | 3.12 ± 0.09 | 18.7 ± 0.9 | 0.99 | 57.1, 54.0, 57.1, 55.6, 61.9 |
| TB4 (N = 63) | Opus 5.5 | Claude Code | 54.9 ± 2.7 | 4.91 ± 0.44 | 43.6 ± 2.8 | 8.89 | 52.4, 55.6, 58.7, 55.6, 52.4 |
| TB4 (N = 63) | Opus 5.5 | OpenCode | 48.9 ± 7.2 | 4.38 ± 0.52 | 43.1 ± 5.1 | 7.68 | 55.6, 41.3, 50.8, 41.3, 55.6 |
| TB4 (N = 63) | Opus 5.5 | Pi | 57.1 ± 5.8 | 5.23 ± 0.30 | 47.4 ± 3.7 | 8.12 | 52.4, 63.5, 63.5, 54.0, 52.4 |
| TB4 (N = 63) | Opus 5.5 | DeepSeek Harness | 57.5 ± 4.4 | 4.10 ± 0.11 | 35.3 ± 1.8 | 6.20 | 61.9, 58.7, 60.3, 50.8, 55.6 |
| TB4 (N = 63) | Opus 5.5 | Freehand | 61.9 ± 1.6 | 3.38 ± 0.19 | 39.3 ± 3.3 | 4.59 | 63.5, 63.5, 60.3, 60.3, 61.9 |
| TB-Science (N = 70) | Astra | Codex | 58.1 ± 5.8 | 12.99 ± 1.54 | 35.3 ± 3.4 | 5.50 | 61.4, 51.4, 61.4 |
| TB-Science (N = 70) | Astra | OpenCode | 61.0 ± 1.6 | 9.96 ± 0.87 | 47.7 ± 1.6 | 5.50 | 60.0, 60.0, 62.9 |
| TB-Science (N = 70) | Astra | Pi | 62.9 ± 2.5 | 8.96 ± 1.78 | 47.4 ± 4.0 | 5.18 | 61.4, 61.4, 65.7 |
| TB-Science (N = 70) | Astra | DeepSeek Harness | 52.9 ± 3.8 | 56.56 ± 9.73 | 68.2 ± 6.1 | 33.19 | 51.4, 57.1, 50.0 |
| TB-Science (N = 70) | Astra | Freehand | 63.8 ± 2.2 | 7.71 ± 1.18 | 58.9 ± 7.5 | 2.22 | 65.7, 64.3, 61.4 |
| TB-Science (N = 70) | Opus 5.5 | Claude Code | 54.3 ± 1.4 | 12.86 ± 0.52 | 132.9 ± 6.8 | 24.54 | 52.9, 54.3, 55.7 |
| TB-Science (N = 70) | Opus 5.5 | OpenCode | 39.5 ± 0.8 | 9.36 ± 0.73 | 115.6 ± 12.2 | 12.99 | 40.0, 40.0, 38.6 |
| TB-Science (N = 70) | Opus 5.5 | Pi | 47.1 ± 1.4 | 11.02 ± 1.13 | 164.1 ± 4.7 | 12.25 | 48.6, 45.7, 47.1 |
| TB-Science (N = 70) | Opus 5.5 | DeepSeek Harness | 49.5 ± 1.6 | 12.23 ± 0.69 | 110.3 ± 6.2 | 15.24 | 48.6, 51.4, 48.6 |
| TB-Science (N = 70) | Opus 5.5 | Freehand | 55.2 ± 3.0 | 8.16 ± 0.71 | 129.7 ± 4.8 | 8.92 | 58.6, 54.3, 52.9 |
| ALE (N = 105) | Astra | Codex | 63.6 ± 1.9 | 4.45 ± 0.13 | 13.4 ± 0.3 | 2.70 | 65.6, 62.0, 63.1 |
| ALE (N = 105) | Astra | OpenCode | 63.6 ± 0.3 | 3.73 ± 0.16 | 17.9 ± 0.6 | 1.91 | 63.7, 63.8, 63.3 |
| ALE (N = 105) | Astra | Pi | 66.5 ± 1.5 | 2.62 ± 0.23 | 14.8 ± 0.5 | 1.30 | 65.1, 66.3, 68.1 |
| ALE (N = 105) | Astra | DeepSeek Harness | 60.3 ± 0.8 | 7.86 ± 0.07 | 17.6 ± 1.4 | 4.46 | 61.2, 60.0, 59.6 |
| ALE (N = 105) | Astra | Freehand | 67.5 ± 0.4 | 1.92 ± 0.17 | 14.3 ± 1.4 | 0.59 | 67.0, 67.7, 67.7 |
| ALE (N = 105) | Opus 5.5 | Claude Code | 62.2 ± 0.8 | 2.29 ± 0.12 | 31.2 ± 1.2 | 2.40 | 61.3, 62.5, 62.9 |
| ALE (N = 105) | Opus 5.5 | OpenCode | 63.7 ± 1.9 | 2.64 ± 0.71 | 27.9 ± 1.9 | 1.50 | 65.3, 64.4, 61.6 |
| ALE (N = 105) | Opus 5.5 | Pi | 62.1 ± 0.7 | 1.46 ± 0.10 | 27.0 ± 0.8 | 1.43 | 62.2, 62.7, 61.3 |
| ALE (N = 105) | Opus 5.5 | DeepSeek Harness | 63.9 ± 0.7 | 2.26 ± 0.37 | 28.5 ± 2.3 | 2.00 | 64.5, 63.8, 63.2 |
| ALE (N = 105) | Opus 5.5 | Freehand | 66.5 ± 1.3 | 1.16 ± 0.12 | 25.6 ± 0.3 | 0.94 | 67.9, 66.1, 65.4 |
| OSWorld 2.1 (N = 108) | Astra | Codex | 68.3 ± 3.8 | 14.94 ± 0.11 | 23.2 ± 1.1 | 12.66 | 66.0, 72.7, 66.1 |
| OSWorld 2.1 (N = 108) | Astra | OpenCode | 70.9 ± 0.3 | 12.34 ± 0.51 | 25.3 ± 1.4 | 9.59 | 70.5, 71.2, 70.8 |
| OSWorld 2.1 (N = 108) | Astra | Pi | 72.0 ± 1.7 | 8.17 ± 0.72 | 20.1 ± 1.8 | 5.99 | 70.2, 72.2, 73.5 |
| OSWorld 2.1 (N = 108) | Astra | DeepSeek Harness | 66.8 ± 2.2 | 19.58 ± 0.61 | 27.4 ± 0.6 | 13.35 | 64.3, 68.3, 67.9 |
| OSWorld 2.1 (N = 108) | Astra | Freehand | 76.2 ± 1.5 | 3.96 ± 0.37 | 12.0 ± 0.7 | 1.11 | 77.9, 75.8, 75.0 |
| OSWorld 2.1 (N = 108) | Opus 5.5 | Claude Code | 74.9 ± 3.5 | 7.49 ± 0.82 | 28.2 ± 16.9 | 8.44 | 76.9, 76.8, 70.9 |
| OSWorld 2.1 (N = 108) | Opus 5.5 | OpenCode | 70.9 ± 0.8 | 2.72 ± 0.15 | 17.2 ± 0.4 | 6.48 | 70.1, 71.7, 70.9 |
| OSWorld 2.1 (N = 108) | Opus 5.5 | Pi | 72.9 ± 2.1 | 2.77 ± 0.36 | 21.7 ± 8.3 | 7.57 | 73.8, 70.5, 74.4 |
| OSWorld 2.1 (N = 108) | Opus 5.5 | DeepSeek Harness | 77.8 ± 1.7 | 7.52 ± 3.16 | 26.0 ± 12.1 | 10.12 | 76.0, 79.3, 77.8 |
| OSWorld 2.1 (N = 108) | Opus 5.5 | Freehand | 80.1 ± 2.1 | 2.09 ± 0.19 | 15.5 ± 0.9 | 2.15 | 77.7, 80.8, 81.7 |
| AutoBench (N = 600) | Astra | Codex | 44.8 ± 1.8 | 0.89 ± 0.10 | 2.2 ± 0.1 | 0.37 | 43.5, 46.0 |
| AutoBench (N = 600) | Astra | OpenCode | 44.5 ± 0.9 | 0.90 ± 0.01 | 2.6 ± 0.1 | 0.30 | 43.8, 45.2 |
| AutoBench (N = 600) | Astra | Pi | 47.8 ± 1.4 | 0.59 ± 0.00 | 2.0 ± 0.0 | 0.19 | 48.8, 46.8 |
| AutoBench (N = 600) | Astra | DeepSeek Harness | 43.8 ± 0.2 | 1.00 ± 0.01 | 3.6 ± 0.2 | 0.39 | 43.7, 44.0 |
| AutoBench (N = 600) | Astra | Freehand | 49.5 ± 0.2 | 0.56 ± 0.01 | 2.0 ± 0.1 | 0.18 | 49.3, 49.7 |
| AutoBench (N = 600) | Opus 5.5 | Claude Code | 47.9 ± 0.8 | 0.27 ± 0.00 | 1.0 ± 0.0 | 0.36 | 48.5, 47.3 |
| AutoBench (N = 600) | Opus 5.5 | OpenCode | 51.0 ± 0.2 | 0.22 ± 0.00 | 1.1 ± 0.0 | 0.24 | 50.8, 51.2 |
| AutoBench (N = 600) | Opus 5.5 | Pi | 53.3 ± 1.6 | 0.20 ± 0.00 | 0.9 ± 0.0 | 0.16 | 54.5, 52.2 |
| AutoBench (N = 600) | Opus 5.5 | DeepSeek Harness | 50.8 ± 1.3 | 0.24 ± 0.00 | 1.3 ± 0.0 | 0.26 | 49.8, 51.7 |
| AutoBench (N = 600) | Opus 5.5 | Freehand | 54.4 ± 0.6 | 0.19 ± 0.00 | 0.9 ± 0.0 | 0.12 | 54.0, 54.8 |

## E — Controlled ablations and lower-tier scale comparison
**Covers:** Appendix E: controlled ablation arms, Table 6, lower-tier models, Table 7

Implementation of controlled ablation arms. To eliminate confounding differences in container runners or API clients, both controlled ablation arms on Terminal-Bench 4 and Agents' Last Exam modify Freehand directly:
- "Freehand (w/o Self-Management) (without context self-management; 90% fixed compaction): Removes the editable transcript.json paragraph and status footer from the prompt (leaving an 80-word non-prescriptive prompt with bash, plus a minimal view_image helper added solely to preserve multimodal inspection once transcript.json editing is disabled), and enables Codex-style automatic LLM summarization whenever context length reaches 90% of the model's context window."
- "Freehand (+Codex Prompt+Tools) (Codex prompt + specialized toolset with Freehand context self-management): Retains Freehand's Python execution loop and transcript.json context self-management (without threshold auto-compaction), while replacing the minimal prompt and bash schema with Codex's full GPT-6 system prompt ('When to ask the user for permission,' 'Autonomy and persistence,' 'Working with the user,' commentary/final channels, and tool guidelines) and Codex's 22-entry custom-provider toolset (apply_patch, stateful PTY exec_command/write_stdin, goal tracking, view_image, and collaboration sub-agents backed by child Freehand workers with costs summed into the parent)."

Table 6 Controlled factor ablations on Terminal-Bench 4 and Agents' Last Exam (GPT-6-astra). Runtimes report normalized net agent time (Appendix H).

| Benchmark | Variant | Score (%) | Cost ($) | Time (m) | In Tok (M) | Per-round official scores |
|---|---|---|---|---|---|---|
| TB4 (N = 63, 5r) | Freehand | 57.1 ± 3.0 | 3.12 ± 0.09 | 18.7 ± 0.9 | 0.99 | 57.1, 54.0, 57.1, 55.6, 61.9 |
| TB4 (N = 63, 5r) | Freehand (w/o Self-Management) | 56.8 ± 2.1 | 3.35 ± 0.35 | 21.1 ± 2.2 | 1.40 | 54.0, 58.7, 55.6, 57.1, 58.7 |
| TB4 (N = 63, 5r) | Freehand (+Codex Prompt+Tools) | 54.6 ± 2.9 | 4.78 ± 0.23 | 18.3 ± 1.1 | 2.11 | 55.6, 54.0, 54.0, 58.7, 50.8 |
| TB4 (N = 63, 5r) | mini-swe-agent | 53.7 ± 5.5 | 4.21 ± 0.29 | 19.2 ± 1.0 | 1.79 | 57.1, 50.8, 60.3, 54.0, 46.0 |
| TB4 (N = 63, 5r) | Codex | 54.6 ± 1.8 | 5.88 ± 0.27 | 19.0 ± 1.1 | 3.32 | 57.1, 55.6, 54.0, 52.4, 54.0 |
| ALE (N = 105, 3r) | Freehand | 67.5 ± 0.4 | 1.92 ± 0.17 | 14.3 ± 1.4 | 0.59 | 67.0, 67.7, 67.7 |
| ALE (N = 105, 3r) | Freehand (w/o Self-Management) | 67.7 ± 1.0 | 2.28 ± 0.23 | 14.8 ± 1.3 | 0.92 | 68.1, 66.6, 68.5 |
| ALE (N = 105, 3r) | Freehand (+Codex Prompt+Tools) | 63.7 ± 1.0 | 3.23 ± 0.16 | 13.8 ± 0.6 | 1.33 | 63.6, 62.7, 64.7 |
| ALE (N = 105, 3r) | Codex | 63.6 ± 1.9 | 4.45 ± 0.13 | 13.4 ± 0.3 | 2.70 | 65.6, 62.0, 63.1 |

Lower-tier models on Terminal-Bench 4. Table 7 gives the full metrics behind Figure 5. The first-party harness scores higher with all three lower-tier models. In cost, Freehand is 60% cheaper than Codex with GPT-6 Sol ($0.97 vs. $2.42) and on par with Claude Code with Claude Sonnet 5.5 ($1.75 vs. $1.70); on self-hosted DeepSeek V4.1 Flash (no public API list price), Freehand matches runtime (191.9 vs. 192.2 min) while cutting cumulative input tokens by 25% (18.46M vs. 24.72M).

Table 7 Lower-tier models on Terminal-Bench 4 (63 tasks, 5 rounds). Mean ± SD score, per-task cost, normalized net runtime (Appendix H), mean input tokens, and per-round official scores (GPT-6 Sol and Claude Sonnet 5.5 at high reasoning effort; DeepSeek V4.1 Flash runs on a self-hosted deployment with DeepSeek Harness 0.2.2rc2, so API cost is omitted and paired 5-round mean runtime is reported). These 30 lower-tier rounds are evaluated separately from the 191 frontier evaluation rounds.

| Model | Harness | Score (%) | Cost ($) | Time (m) | In Tok (M) | Per-round official scores |
|---|---|---|---|---|---|---|
| GPT-6 Sol | Codex | 34.9 ± 1.9 | 2.42 ± 0.54 | 19.3 ± 2.9 | 8.55 | 33.3, 38.1, 33.3, 34.9, 34.9 |
| GPT-6 Sol | Freehand | 29.2 ± 5.2 | 0.97 ± 0.05 | 16.3 ± 1.7 | 2.30 | 30.2, 33.3, 33.3, 28.6, 20.6 |
| Claude Sonnet 5.5 | Claude Code | 41.6 ± 6.3 | 1.70 ± 0.14 | 27.4 ± 2.8 | 7.14 | 36.5, 47.6, 49.2, 38.1, 36.5 |
| Claude Sonnet 5.5 | Freehand | 34.9 ± 3.2 | 1.75 ± 0.29 | 26.2 ± 3.1 | 4.46 | 38.1, 38.1, 31.7, 34.9, 31.7 |
| DeepSeek V4.1 Flash | DeepSeek Harness | 28.9 ± 7.3 | — | 192.2 | 24.72 | 17.5, 36.5, 33.3, 27.0, 30.2 |
| DeepSeek V4.1 Flash | Freehand | 23.8 ± 6.3 | — | 191.9 | 18.46 | 22.2, 15.9, 30.2, 30.2, 20.6 |

## F — Context-editing activation fragment in this chunk
**Covers:** Appendix F opening lines on transcript.json editing frequency

Context-editing activation across domains. Table 8 details how GPT-6-astra and Claude Opus 5.5 use transcript.json editing across all five benchmarks. On short horizons (AutomationBench, ~14 turns), where trajectories remain compact, both models leave the transcript untouched on 99.8% of tasks. As trajectories lengthen to 63–110 turns on Terminal-Bench Science, models actively edit 59–64% of episodes, concentrating edits immediately after completing a sub-experiment or build verification so bulky stdout logs are replaced with concise findings. On GUI OSWorld 2.1 (~60 turns), editing rises to 78–92% (28–30 edits per edited task) because models use the same transcript.json interface both to attach cropped screenshots for visual inspection and to prune stale images.

**Covers:** per-round means ± SD table: cross-round stability of Freehand across 191 frontier evaluation rounds (plus Table 6–7 ablation and lower-tier tables included in this chunk).
