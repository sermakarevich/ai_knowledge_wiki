> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 14: Public scores
**In one sentence:** Table 14 compares the shared agents' scores in this paper ("Ours": Frontier score, Compr., LM train., Harness, Post-train.) with their published scores on four other RSI benchmarks — the Vals RSI Index, the Singularity-Index of SingularityBench, the open-ended Elo of AgenticRL-Bench, and the FrontierRSI leaderboard score.

## Key points
- Table 14 lists "the public scores used here, as published": the Vals RSI Index, the Singularity-Index of SingularityBench (from its site and paper), the open-ended Elo of AgenticRL-Bench, and FrontierRSI's leaderboard score.
- The AgenticRL-Bench open-ended Elo is based on three attempts per agent.
- The FrontierRSI leaderboard score is the mean over its 27 tasks of each agent's reward averaged over two trials, where a trial scores 1 if it is the best on the task and 0 if 10% or more worse.
- Vals task scores use a reference-anchored scale (0 = baseline, 0.5 = reference, 1 = best possible), and the Vals index is their mean; FrontierRSI scores are relative to the best trial per task.
- On "Ours", the Frontier score is highest for Fable 5.2 (0.40) and Opus 5.5 (0.40), followed by gpt-6-astra (0.36), Gemini 4 Carbon (0.35), GPT-6.1 Sol (0.31), Gemini 3.8 Flash (0.13), and Grok 4.7 (0.12).
- On the external benchmarks, Fable 5.2 has the highest Vals RSI Index (0.378) and the highest AgenticRL Elo (1248), while Opus 5.5 has the highest FrontierRSI score (0.34) and the only listed Singularity Index above 1 (1.25).
- A dash ("-") marks values not listed for that agent: Singularity Index is shown only for Opus 5.5 (1.25) and GPT-6.1 Sol (0.97), and Grok 4.7 has no listed values except its Ours Frontier score (0.12) and FrontierRSI score (0.09).

---
## Public scores as published

> "Table 14 lists the public scores used here, as published: the Vals RSI Index, the Singularity-Index of SingularityBench (from its site and paper), the open-ended Elo of AgenticRL-Bench (three attempts per agent), and FrontierRSI's leaderboard score, the mean over its 27 tasks of each agent's reward averaged over two trials, where a trial scores 1 if it is the best on the task and 0 if 10% or more worse."

## Table 14 — Scores of the shared agents here and on other RSI benchmarks

> "**Table 14** Scores of the shared agents here and on other RSI benchmarks. Vals task scores use its reference-anchored scale (0 = baseline, 0.5 = reference, 1 = best possible), its index their mean; FrontierRSI scores are relative to the best trial per task."

| Model | Ours: Frontier score | Ours: Compr. | Ours: LM train. | Ours: Harness | Ours: Post-train. | Vals RSI Index | Singularity Index | AgenticRL Elo | FrontierRSI Score |
|---|---|---|---|---|---|---|---|---|---|
| Fable 5.2 | 0.40 | 0.50 | 0.54 | 0.19 | 0.28 | 0.378 | - | 1248 | 0.33 |
| Opus 5.5 | 0.40 | 0.46 | 0.53 | 0.15 | 0.35 | 0.373 | 1.25 | 1036 | 0.34 |
| gpt-6-astra | 0.36 | 0.43 | 0.48 | 0.10 | 0.08 | 0.273 | - | 1180 | 0.21 |
| Gemini 4 Carbon | 0.35 | 0.43 | 0.51 | 0.17 | 0.00 | 0.278 | - | 911 | 0.30 |
| GPT-6.1 Sol | 0.31 | 0.43 | 0.43 | 0.20 | 0.00 | 0.265 | 0.97 | - | 0.23 |
| Gemini 3.8 Flash | 0.13 | 0.29 | 0.36 | 0.15 | 0.00 | 0.200 | - | - | — |
| Grok 4.7 | 0.12 | - | - | - | - | - | - | - | 0.09 |

Note: in the chunk text, the Gemini 3.8 Flash row is fused with the Grok 4.7 row ("Gemini 3.8 Flash 0.13 0.29 0.36 0.15 0.00 0.200 - - Grok 4.7 0.12 - - - - - - - 0.09"), so no FrontierRSI score for Gemini 3.8 Flash is legible in the chunk; it is shown as "—" above rather than invented.

**Covers:** Table 14 lists the public scores (Table 14 and its caption, p. 34 in the chunk).
