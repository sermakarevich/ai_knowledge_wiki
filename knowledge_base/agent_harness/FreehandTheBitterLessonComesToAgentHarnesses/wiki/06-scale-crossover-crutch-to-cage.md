[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scale Crossover: From Crutch to Cage on Terminal-Bench 4
**In one sentence:** The same first-party harness presets that help lower-tier models by 5.1–6.7 pp on Terminal-Bench 4 hurt frontier models, where Freehand wins by 2.5–7.6 pp.
## Key points
- On three lower-tier models, each first-party harness outscores Freehand by 5.1–6.7 pp (5-round means on Terminal-Bench 4).
- On GPT-6 Sol, Codex leads Freehand by 5.7 pp (34.9% vs. 29.2%).
- On Claude Sonnet 5.5, Claude Code leads Freehand by 6.7 pp (41.6% vs. 34.9%).
- On DeepSeek V4.1 Flash, DeepSeek Harness leads Freehand by 5.1 pp (28.9% vs. 23.8%).
- On frontier models the order reverses: Freehand leads by 2.5 pp on GPT-6-astra (57.1% vs. 54.6%), 7.0 pp on Claude Opus 5.5 (61.9% vs. 54.9%), and 7.6 pp on Gemini 4 Carbon (57.1% vs. 49.5%).
- Freehand holds the lead across all 11 frontier settings (+5.1 pp mean).
- The identical DeepSeek Harness (0.2.2rc2) that aids DeepSeek V4.1 Flash by +5.1 pp trails Freehand by 6.0 pp on GPT-6-astra and 4.4 pp on Claude Opus 5.5 (5.8 pp mean across all 10 frontier settings), showing the reversal reflects model capability, not weak harness implementation.
---
## Figure 5: from crutch to cage
**Covers:** Figure 5 + "From crutch to cage as model capability grows" text (Terminal-Bench 4, 5 rounds each; Table 7)

> "From crutch to cage on Terminal-Bench 4. Across three lower-tier models (left), each first-party harness outscores Freehand by 5.1–6.7 pp; across three frontier models (right), the order reverses completely (5-round means)."

> "From crutch to cage as model capability grows. Our central hypothesis predicts that the net effect of the same external presets flips from positive to negative as the underlying model strengthens."

Test setup from the chunk: lower-tier and frontier models paired with their first-party harnesses on Terminal-Bench 4, 5 rounds each.

## Lower-tier models: harnesses help
**Covers:** Figure 5 left group + Table 7 values

| Model (harness) | First-party | Freehand | Δ (first-party − Freehand) |
|---|---|---|---|
| GPT-6 Sol (Codex) | 34.9% | 29.2% | +5.7 pp |
| Claude Sonnet 5.5 (Claude Code) | 41.6% | 34.9% | +6.7 pp |
| DeepSeek V4.1 Flash (DeepSeek Harness) | 28.9% | 23.8% | +5.1 pp |

## Frontier models: Freehand wins
**Covers:** Figure 5 right group + Table 7 values

| Model (first-party harness) | Freehand | First-party | Δ (Freehand − first-party) |
|---|---|---|---|
| GPT-6-astra (Codex) | 57.1% | 54.6% | +2.5 pp |
| Claude Opus 5.5 (Claude Code) | 61.9% | 54.9% | +7.0 pp |
| Gemini 4 Carbon (Gemini CLI) | 57.1% | 49.5% | +7.6 pp |

Across all 11 frontier settings, Freehand holds the lead at +5.1 pp mean.

## Same-harness control: DeepSeek Harness 0.2.2rc2
**Covers:** DeepSeek Harness cross-model comparison paragraph

- Aids DeepSeek V4.1 Flash by +5.1 pp.
- Trails Freehand by 6.0 pp on GPT-6-astra and 4.4 pp on Claude Opus 5.5.
- 5.8 pp mean deficit across all 10 frontier settings.

Chunk conclusion:

> "Harnesses designed for earlier or weaker models still serve as a useful crutch, whereas for today's frontier intelligence those same designs become constraints and warrant reconsideration (full lower-tier metrics appear in Appendix E; formal capability-by-harness interaction tests confirming the reversal appear in Appendix G)."
