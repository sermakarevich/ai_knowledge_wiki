> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# GAIA Test Results
**In one sentence:** AgentOrchestra Evolved reaches 93.33 average on GAIA validation (96.23 / 93.02 / 88.46 on Levels 1–3) and 59.6 on HLE, outperforming Vanilla by 4.05% and 7.97% respectively through staged sub-agents plus self- and tool-evolution.
## Key points
- GAIA Validation (Table 2): Evolved scores 96.23 (L1), 93.02 (L2), 88.46 (L3), 93.33 avg versus Vanilla 92.45 / 88.37 / 88.46 / 89.70, an improvement of 4.09% / 5.26% / 0.00 / 4.05%.
- Evolved exceeds prior GAIA leaders in-chunk: agent-2030 and Alita both at 87.27 avg, Langfun at 79.39, AWorld at 77.58, Manus at 73.90.
- HLE with tools (Table 3): Evolved achieves 59.6 (open-source) versus Vanilla 55.2, an improvement of 7.97%, ahead of Kimi K2.6 Thinking (54.0), GPT-5.5 Pro (57.2), GPT-5.4 Pro (58.7), and Muse Spark (Contemplating) (58.4), but below Claude Mythos Preview (64.7).
- GPQA/AIME self-evolution (Table 4) is consistent across five backbones: Evolved improves GPQA on all five and AIME25 on all five, with the only flat result on AIME24 for grok-4.1-fast (96.67 to 96.67, base near saturation).
- Largest reasoning gains are on weaker backbones: gpt-4.1 improves 71.38% on AIME24 and 66.65% on AIME25, and gpt-4o doubles AIME25 (6.67 to 13.34, 100% improvement).
- Sub-agent ablation (Table 5): average rises 36.54 → 57.14 (+56.40%) adding Deep Researcher, → 72.76 (+27.33%) adding Browser Use Agent, → 79.07 (+8.67%) adding Deep Analyzer (Level 3: 46.94 → 61.22), → 89.04 (+12.61%) adding Tool Generator (Level 3: 61.22 → 81.63).
- Cost scales with complexity (30s / ~5k tokens simple; ~3 min / 25k medium; ~10 min / 100k complex multimodal), while the Tool Generator autonomously generated over 50 specialized tools with a 30% reuse rate.
---
## GAIA validation (Table 2)
**Covers:** Figure 3 / Table 2: GAIA Validation Results (Level1, Level2, Level3, Avg.)

| Agent | Level1 | Level2 | Level3 | Avg. |
|---|---|---|---|---|
| HF ODR (HuggingFace, 2024) | 67.92 | 53.49 | 34.62 | 55.15 |
| o3-DR (OpenAI, 2025) | 74.29 | 69.06 | 47.60 | 67.36 |
| DeSearch (Desearch-ai, 2024) | 90.57 | 72.01 | 38.46 | 72.73 |
| Co-Sight (Zhang et al., 2025) | 86.79 | 73.26 | 42.31 | 72.73 |
| Manus (Shen and Yang, 2025) | 86.50 | 70.10 | 57.69 | 73.90 |
| AWorld (Yu et al., 2025) | 88.68 | 77.91 | 53.85 | 77.58 |
| Langfun (Google, 2024) | 88.68 | 80.23 | 57.69 | 79.39 |
| agent-2030 | 96.23 | 90.70 | 57.69 | 87.27 |
| Alita (Qiu et al., 2025) | 88.68 | 89.53 | 76.92 | 87.27 |
| AGENTORCHESTRA Vanilla | 92.45 | 88.37 | 88.46 | 89.70 |
| AGENTORCHESTRA Evolved | 96.23 | 93.02 | 88.46 | 93.33 |
| Improvement(%) | 4.09↑ | 5.26↑ | 0.00 | 4.05↑ |

## HLE leaderboard (Table 3)
**Covers:** Table 3: Leaderboard of the HLE benchmark for Agents with Tools (Zoom AI, 2025); shaded rows mark open-source systems.

| Agent | Open | Score |
|---|---|---|
| Gemini 3 Pro | – | 45.8 |
| Gemini Deep Research | – | 46.4 |
| Yunjue Agent | ✓ | 48.0 |
| MiMo-V2.5-Pro | ✓ | 48.0 |
| DeepSeek-V4-Pro-Max | ✓ | 48.2 |
| Claude Sonnet 4.6 | – | 49.0 |
| GPT-5.2 Pro | – | 50.0 |
| Kimi K2.5 Thinking | ✓ | 50.2 |
| Muse Spark | – | 50.4 |
| Gemini 3.1 Pro | – | 51.4 |
| GPT-5.4 | – | 52.1 |
| GPT-5.5 | – | 52.2 |
| Zoom Federated AI | – | 53.0 |
| Claude Opus 4.6 | – | 53.1 |
| Gemini 3 Deep Think | – | 53.4 |
| Kimi K2.6 Thinking | ✓ | 54.0 |
| Claude Opus 4.7 | – | 54.7 |
| Poetiq Meta-System | – | 55.0 |
| GPT-5.5 Pro | – | 57.2 |
| Muse Spark (Contemplating) | – | 58.4 |
| GPT-5.4 Pro | – | 58.7 |
| Claude Mythos Preview | – | 64.7 |
| AGENTORCHESTRA Vanilla | ✓ | 55.2 |
| AGENTORCHESTRA Evolved | ✓ | 59.6 |
| Improvement(%) | | 7.97↑ |

Chunk claims on HLE:
- "Evolved achieves 59.6 on HLE, improving over Vanilla by 7.97% and substantially outperforming a broad set of strong agent systems, including open-source methods such as Kimi K2.6 Thinking (54.0) and proprietary systems such as GPT-5.5 Pro (57.2) and GPT-5.4 Pro (58.7)."
- "While Claude Mythos Preview remains the strongest overall system at 64.7, our result places AGENTORCHESTRA among the leading entries on this expert-level benchmark and establishes a particularly strong position among open systems."
- HLE interpretation verbatim: "HLE appears to reward systems that can sustain structured reasoning over long solution trajectories rather than relying on isolated retrieval or short-horizon tool use" and "self-evolution mainly strengthens domain-specific problem-solving strategies and error correction, rather than merely improving surface-level evidence collection."

## GPQA and AIME self-evolution (Table 4)
**Covers:** Table 4: GPQA and AIME Results (Vanilla vs Evolved, stripped-down Deep Analyzer setting).

| Backbone | Variant | GPQA | AIME24 | AIME25 |
|---|---|---|---|---|
| gpt-4o | Vanilla | 47.98 | 13.34 | 6.67 |
| gpt-4o | Evolved | 58.08 | 16.67 | 13.34 |
| gpt-4o | Improvement(%) | 21.05↑ | 24.97↑ | 100↑ |
| gpt-4.1 | Vanilla | 65.15 | 23.34 | 20.00 |
| gpt-4.1 | Evolved | 67.67 | 40.00 | 33.33 |
| gpt-4.1 | Improvement(%) | 3.87↑ | 71.38↑ | 66.65↑ |
| grok-4.1-fast | Vanilla | 83.33 | 96.67 | 90.00 |
| grok-4.1-fast | Evolved | 89.34 | 96.67 | 96.67 |
| grok-4.1-fast | Improvement(%) | 7.21↑ | 0.00 | 7.41↑ |
| claude-sonnet-4.5 | Vanilla | 78.28 | 76.67 | 73.33 |
| claude-sonnet-4.5 | Evolved | 81.44 | 86.67 | 90.00 |
| claude-sonnet-4.5 | Improvement(%) | 4.04↑ | 13.04↑ | 22.73↑ |
| gemini-3-flash-preview | Vanilla | 88.38 | 83.33 | 83.33 |
| gemini-3-flash-preview | Evolved | 90.40 | 93.33 | 93.33 |
| gemini-3-flash-preview | Improvement(%) | 2.28↑ | 12.00↑ | 12.00↑ |

Chunk findings verbatim in sense: gains are "highly consistent across model families"; "the only flat result appearing on AIME24 for grok-4.1-fast, where the base score is already near saturation"; "largest gains occur on the lower- and medium-reasoning backbones, especially on the harder mathematical settings"; "grok-4.1-fast, claude-sonnet-4.5, and gemini-3-flash-preview all improve on GPQA and/or AIME25."

## Sub-agent ablation (Table 5)
**Covers:** Table 5: Sub-agent effectiveness across GAIA Test (cumulative stages).

| Config (P R B A T) | Level 1 | Level 2 | Level 3 | Average | Improvement |
|---|---|---|---|---|---|
| ✓ | 54.84 | 33.96 | 10.20 | 36.54 | – |
| ✓✓ | 86.02 | 47.17 | 34.69 | 57.14 | +56.40% |
| ✓✓✓ | 89.25 | 71.07 | 46.94 | 72.76 | +27.33% |
| ✓✓✓✓ | 91.40 | 77.36 | 61.22 | 79.07 | +8.67% |
| ✓✓✓✓✓ | 98.92 | 85.53 | 81.63 | 89.04 | +12.61% |

Chunk reading of stages:
- "adding the Deep Researcher raises the average score from 36.54 to 57.14, and adding the Browser Use Agent further increases it to 72.76, indicating that broad evidence gathering and fine-grained web interaction are complementary in long-horizon agentic tasks."
- "The Deep Analyzer improves the average score from 72.76 to 79.07 and boosts Level 3 from 46.94 to 61.22, suggesting that the hardest multimodal cases require dedicated reasoning beyond retrieval and interaction alone."
- "The Tool Generator provides the largest late-stage gain, improving the average score from 79.07 to 89.04 and Level 3 from 61.22 to 81.63, which highlights the importance of on-demand capability expansion once strong planning, retrieval, interaction, and analysis are already in place."

## Efficiency and tool evolution
**Covers:** Efficiency analysis; effectiveness of self-evolution and tool evolution paragraphs.

- "Simple tasks typically complete within 30 seconds using approximately 5k tokens, while medium-complexity tasks require around 3 minutes and 25k tokens. Complex multimodal or long-horizon scenarios take roughly 10 minutes and 100k tokens."
- "the hierarchical architecture allocates expensive reasoning and tool use primarily to harder sub-problems, while keeping simpler cases relatively lightweight."
- "self-evolution remains beneficial even in a stripped-down setting with only the Deep Analyzer Agent, suggesting that part of the gain comes from improving reasoning structure itself rather than adding more agentic actions."
- "during evaluation, it autonomously generated over 50 specialized tools and achieved a 30% reuse rate across subsequent tasks."
- Design lesson verbatim: "competitive performance increasingly depends on combining strong base models with explicit role decomposition, iterative verification, and adaptive capability refinement" and "strong GAIA performance emerges from the staged composition of complementary agent roles rather than from any single module in isolation."
