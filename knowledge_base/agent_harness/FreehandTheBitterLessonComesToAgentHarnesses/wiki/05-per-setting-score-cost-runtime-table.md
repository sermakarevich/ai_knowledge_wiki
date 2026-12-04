> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Setting Score, Cost, and Runtime Table
**In one sentence:** Across all 11 benchmark-by-model settings in Table 2, Freehand (Ours) gets the highest score at the lowest cost, and controlled ablations show the gains come from strategy and execution freedom while first-party prompts and tools add cost and lower score.
## Key points
- Freehand is top score in all 11 settings: e.g. Terminal-Bench 4 GPT-6-astra 57.1% vs 51.1–54.6%, OSWorld 2.1 GPT-6-astra 76.2% vs 66.8–72.0%, and OSWorld 2.1 Claude Opus 5.5 80.1% vs 70.9–77.8%.
- Freehand is cheapest in all 11 settings: e.g. OSWorld GPT-6-astra $3.96 vs $8.17–$19.58, Terminal-Bench Science GPT-6-astra $7.71 vs $8.96–$56.56, and Agents' Last Exam Opus 5.5 $1.16 vs $1.46–$2.64.
- Freehand is fastest or tied-fastest in 7 of 11 settings: e.g. OSWorld GPT-6-astra 12.0 min vs 20.1–27.4 min, AutomationBench Opus 5.5 0.9 min tied with Pi, and Agents' Last Exam Opus 5.5 25.6 min vs 27.0–31.2 min.
- Removing context self-management leaves accuracy unchanged but raises cost: Agents' Last Exam 67.7% ± 1.0 vs 67.5% ± 0.4 at +19% cost ($2.28 vs $1.92), and Terminal-Bench 4 56.8% ± 2.1 vs 57.1% ± 3.0 at +7% cost ($3.35 vs $3.12).
- Restoring Codex's prompt and tools lowers score while sharply raising cost: Agents' Last Exam 67.5% down to 63.7% (−3.8 pp) at +68% cost ($1.92 → $3.23), and Terminal-Bench 4 57.1% down to 54.6% (−2.5 pp) at +53% cost ($3.12 → $4.78).
- Mini-swe-agent on Terminal-Bench 4 trails Freehand by 3.5 pp (53.7% vs 57.1%) at 35% higher cost ($4.21 vs $3.12) with nearly double the cross-round spread (±5.5 vs ±3.0).
- On short AutomationBench runs (600 tasks, 2 rounds), Freehand gains +4.7 and +6.5 pp and cuts cost by 30%–37% even though models leave history untouched on 99.8% of tasks.
---
## Table 2: score, cost, and runtime by benchmark, model, and harness
| Benchmark | Model | Harness | Score (%) ↑ | Cost ($) ↓ | Time (min) ↓ |
|---|---|---|---|---|---|
| Terminal-Bench 4 (63 tasks, 5 rounds) | GPT-6-astra | Codex | 54.6 | 5.88 | 19.0 |
|  |  | OpenCode | 54.3 | 5.33 | 21.2 |
|  |  | mini-swe-agent | 53.7 | 4.21 | 19.2 |
|  |  | Pi | 51.1 | 3.89 | 19.6 |
|  |  | DeepSeek Harness | 51.1 | 16.24 | 33.2 |
|  |  | Freehand (Ours) | 57.1 | 3.12 | 18.7 |
|  | Claude Opus 5.5 | Claude Code | 54.9 | 4.91 | 43.6 |
|  |  | OpenCode | 48.9 | 4.38 | 43.1 |
|  |  | Pi | 57.1 | 5.23 | 47.4 |
|  |  | DeepSeek Harness | 57.5 | 4.10 | 35.3 |
|  |  | Freehand (Ours) | 61.9 | 3.38 | 39.3 |
|  | Gemini 4 Carbon | Gemini CLI | 49.5 | 13.72 | 108.1 |
|  |  | Freehand (Ours) | 57.1 | 8.76 | 107.9 |
| Terminal-Bench Science (70 tasks, 3 rounds) | GPT-6-astra | Codex | 58.1 | 12.99 | 35.3 |
|  |  | OpenCode | 61.0 | 9.96 | 47.7 |
|  |  | Pi | 62.9 | 8.96 | 47.4 |
|  |  | DeepSeek Harness | 52.9 | 56.56 | 68.2 |
|  |  | Freehand (Ours) | 63.8 | 7.71 | 58.9 |
|  | Claude Opus 5.5 | Claude Code | 54.3 | 12.86 | 132.9 |
|  |  | OpenCode | 39.5 | 9.36 | 115.6 |
|  |  | Pi | 47.1 | 11.02 | 164.1 |
|  |  | DeepSeek Harness | 49.5 | 12.23 | 110.3 |
|  |  | Freehand (Ours) | 55.2 | 8.16 | 129.7 |
| Agents' Last Exam (105 tasks, 3 rounds) | GPT-6-astra | Codex | 63.6 | 4.45 | 13.4 |
|  |  | OpenCode | 63.6 | 3.73 | 17.9 |
|  |  | Pi | 66.5 | 2.62 | 14.8 |
|  |  | DeepSeek Harness | 60.3 | 7.86 | 17.6 |
|  |  | Freehand (Ours) | 67.5 | 1.92 | 14.3 |
|  | Claude Opus 5.5 | Claude Code | 62.2 | 2.29 | 31.2 |
|  |  | OpenCode | 63.7 | 2.64 | 27.9 |
|  |  | Pi | 62.1 | 1.46 | 27.0 |
|  |  | DeepSeek Harness | 63.9 | 2.26 | 28.5 |
|  |  | Freehand (Ours) | 66.5 | 1.16 | 25.6 |
| OSWorld 2.1 (108 tasks, 3 rounds) | GPT-6-astra | Codex | 68.3 | 14.94 | 23.2 |
|  |  | OpenCode | 70.9 | 12.34 | 25.3 |
|  |  | Pi | 72.0 | 8.17 | 20.1 |
|  |  | DeepSeek Harness | 66.8 | 19.58 | 27.4 |
|  |  | Freehand (Ours) | 76.2 | 3.96 | 12.0 |
|  | Claude Opus 5.5 | Claude Code | 74.9 | 7.49 | 28.2 |
|  |  | OpenCode | 70.9 | 2.72 | 17.2 |
|  |  | Pi | 72.9 | 2.77 | 21.7 |
|  |  | DeepSeek Harness | 77.8 | 7.52 | 26.0 |
|  |  | Freehand (Ours) | 80.1 | 2.09 | 15.5 |
| AutomationBench (600 tasks, 2 rounds) | GPT-6-astra | Codex | 44.8 | 0.89 | 2.2 |
|  |  | OpenCode | 44.5 | 0.90 | 2.6 |
|  |  | Pi | 47.8 | 0.59 | 2.0 |
|  |  | DeepSeek Harness | 43.8 | 1.00 | 3.6 |
|  |  | Freehand (Ours) | 49.5 | 0.56 | 2.0 |
|  | Claude Opus 5.5 | Claude Code | 47.9 | 0.27 | 1.0 |
|  |  | OpenCode | 51.0 | 0.22 | 1.1 |
|  |  | Pi | 53.3 | 0.20 | 0.9 |
|  |  | DeepSeek Harness | 50.8 | 0.24 | 1.3 |
|  |  | Freehand (Ours) | 54.4 | 0.19 | 0.9 |

## Figure 4: controlled factor ablations in the Freehand loop (GPT-6-astra)
Figure caption in chunk:

> "Figure 4 Controlled factor ablations inside the Freehand loop on Agents' Last Exam and Terminal-Bench 4 (GPT-6-astra). Across (a) Agents' Last Exam (3 rounds) and (b) Terminal-Bench 4 (5 rounds, alongside mini-swe-agent and native Codex), removing context self-management raises per-task cost at unchanged accuracy, whereas restoring Codex's prompt and specialized tools lowers accuracy while sharply inflating cost."

Plotted points in chunk:

- (a) Agents' Last Exam (GPT-6-astra, 3 rounds): Freehand 67.5% · $1.92; Freehand (w/o Self-Management) 67.7% · $2.28 (+19%); Codex 63.6% · $4.45 (+132%); +Codex Prompt+Tools 63.7% · $3.23 (+68%).
- (b) Terminal-Bench 4 (GPT-6-astra, 5 rounds): Freehand 57.1% · $3.12; Freehand (w/o Self-Management) 56.8% · $3.35 (+7%); +Codex Prompt+Tools 54.6% · $4.78 (+53%); Codex 54.6% · $5.88 (+88%); mini-swe-agent 53.7% · $4.21 (+35%).

## Section 5.2: controlled ablations and working-memory notes in chunk
Setup sentence in chunk:

> "To rule out confounding runner differences, we ablate individual intervention axes inside the same Freehand loop on Agents' Last Exam (3 rounds) and Terminal-Bench 4 (5 rounds) with GPT-6-astra (Figure 4, Appendix E):"

Ablation details in chunk:

- Removing context self-management means replacing model-side context self-management with 90% threshold auto-compaction. Accuracy is statistically unchanged on ALE (67.7% ± 1.0 vs 67.5% ± 0.4) and Terminal-Bench 4 (56.8% ± 2.1 vs 57.1% ± 3.0), while per-task cost rises 19% ($2.28 vs $1.92; cumulative input +56%, 0.92M vs 0.59M tokens) and 7% ($3.35 vs $3.12; cumulative input +41%, 1.40M vs 0.99M tokens).
- The chunk states this plus short-horizon AutomationBench (N = 600, 2 rounds, Freehand gains +4.7 and +6.5 pp and cuts cost by 30%–37% despite zero context edits on 99.8% of tasks):

> "this confirms that both capability gains and the bulk of cost savings stem from strategy and execution freedom, while context self-management further reduces cost on long-horizon tasks."

- Restoring first-party prompt and tools keeps Freehand's loop and context self-management intact while reintroducing Codex's system prompt and specialized toolset. ALE accuracy falls 3.8 pp from 67.5% to 63.7% at +68% cost ($1.92 → $3.23; input tokens 0.59M → 1.33M); Terminal-Bench 4 accuracy falls 2.5 pp from 57.1% to 54.6% at +53% cost ($3.12 → $4.78; input tokens 0.99M → 2.11M). Verbatim conclusion:

> "Prescriptive prompts and specialized tools are the primary driver of both score loss and cost inflation."

- Mini-swe-agent on Terminal-Bench 4, despite also exposing only bash, trails Freehand by 3.5 pp (53.7% vs 57.1%) at 35% higher cost ($4.21 vs $3.12) with nearly double the cross-round SD (±5.5 vs ±3.0), which the chunk uses to isolate:

> "the penalty of its six-step SWE checklist and hardcoded 30 s command timeout."

- Horizon-selective working-memory curation (A3) fragment in chunk: on short workflows (AutomationBench, ~14 turns), context stays small and models leave history untouched on 99.8% of tasks — incurring zero management overhead while cutting tokens by 51–67% via leaner turns; on multi-hour TB-Science (Opus), active context self-management compresses cumulative input from 24.54M to 8.92M tokens (−64%), far outweighing partial cache rebuilds.
- Scale framing fragment in chunk: "Lower-tier models · crutch (harness helps)" versus "Frontier models · cage (harness hurts)", with columns "First-party harness" and "Freehand".

**Covers:** Covers the full Table 2 breakdown: per-benchmark/model score, cost, and runtime vs baselines.
