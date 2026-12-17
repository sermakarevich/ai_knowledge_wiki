> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Figure 14: Prompt-padding and centre-design

**In one sentence:** Longer raw-report prompts accompanied fewer good site decisions for the three inexpensive models but not for Gemini 4 Argon, and the inexpensive raw-report coordinators fell behind decentralized designs from about 8 drones, whereas with a planner tool none of the three fell behind up to 128 drones.

## Key points
- With 128 drones, a state-table call read 3,891 tokens, a tool-using call 4,730 tokens, and a raw-report call 13,796 tokens.
- Longer prompts went with fewer good site decisions for all three inexpensive models — gpt-oss 20B, Gemini 2.5 Flash-Lite, and Gemini 3.1 Flash-Lite — but not for Gemini 4 Argon; the lines are logistic fits.
- In the upper panel **b**, helpful or harmful planner-proposal changes are counted per 100 orders with the three smaller models pooled, and the percentages above the bars are the share of all orders the model changed, most of them changes that neither helped nor hurt.
- The inexpensive raw-report coordinators fell behind from 8.1 drones (Gemini 2.5 Flash-Lite), 8.9 drones (Gemini 3.1 Flash-Lite), and 8 or fewer drones (gpt-oss 20B).
- With the planner tool, none of the three smaller models fell behind up to 128 drones.
- The centre-design comparisons in the figure list a raw-report coordinator, a state-table coordinator, per-district coordinators, and a two-level coordinator against response-threshold drones, NatureSwarm whole-network, NatureSwarm neighbour-only, bee, solitary, router, and board designs.
- The lower (continued) tests use tiled worlds (Supplementary Fig. 10), three smaller models' means over seeds 0 to 2 for the language-model arms, and error bars as 95% CIs over world instances; panels **b** and **c** there are labelled exploratory.

---
## Upper panel a: prompt-padding (8 drones) and centre-design setups, and prompt tokens at 128 drones

The caption reads: "**a**, Prompt-padding (8 drones) and centre-design setups."

The figure text gives the prompt-token cost at 128 drones:

| Centre design at 128 drones | Prompt tokens per call |
|---|---|
| State-table coordinator | 3,891 |
| Tool-using call | 4,730 |
| Raw-report call | 13,796 |

![Supplementary Figure 14 setup panel](images/source-p68-1.png)

## Upper panel b: planner-proposal changes per 100 orders

The caption reads: "**b**, Helpful or harmful planner-proposal changes per 100 orders (three smaller models pooled); the percentages above the bars are the share of all orders that the model changed, most of them changes that neither helped nor hurt."

The figure text states the mechanism behind the exploratory relationship: "Longer prompts went with fewer good site decisions for all three inexpensive models, not for Gemini 4 Argon (lines, logistic fits)."

## Upper panel c: planner-tool coordinator prompt and reply (worked example)

The caption reads: "**c**, Planner-tool coordinator prompt and reply (Gemini 2.5 Flash-Lite, 128 drones, simple world, seed 0, time step 2)."

![Planner-tool coordinator prompt and reply](images/source-p68-5.png)

## Upper panel d: Argon raw-report coordinator and response-threshold comparisons

The caption reads: "**d**, Argon raw-report coordinator and response-threshold drones, plus smaller models' response-threshold drones and NatureSwarm (shaded). Bars, two-world means; circles, simple; squares, complex."

The figure contrasts three comparisons: raw-report coordinator against the best decentralized design; raw-report coordinator against response-threshold drones of the same model; and coordinator with a planner tool against the best decentralized design. Its legend states: "lines, 95% CI; shaded columns, behind already with 8 drones or not behind up to 128."

## Lower (continued) panels a–c: tiled worlds and exploratory trailing team sizes

The continued caption reads: "Lower (tiled worlds, Supplementary Fig. 10; language-model arms, three smaller models' means, seeds 0 to 2; error bars, 95% CIs over world instances). **a**, Prompt tokens per call. **b**, Exploratory: non-duplicate, non-stale assignments versus prompt tokens; lines, logistic fits. **c**, Exploratory: team size where raw-report (circles, triangles; Argon: 32 and 128 drones, seeds 0 and 1) or planner-tool coordinators (crosses) trail best decentralized or response-threshold designs (shaded, trailing at 8 or not by 128)."

## Breakpoints: team size from which the centre stays behind

The figure text states verbatim: "Breakpoints: the inexpensive raw-report coordinators fell behind from 8.1 (Gemini 2.5), 8.9 (Gemini 3.1) and 8 or fewer (gpt-oss) drones; with the planner tool, none of the three fell behind up to 128 drones."

| Model | Raw-report coordinator falls behind from | With planner tool |
|---|---|---|
| Gemini 2.5 Flash-Lite | 8.1 drones | Not behind up to 128 drones (none of the three fell behind) |
| Gemini 3.1 Flash-Lite | 8.9 drones | Not behind up to 128 drones (none of the three fell behind) |
| gpt-oss 20B | 8 or fewer drones | Not behind up to 128 drones (none of the three fell behind) |

The breakpoint axis is labelled "team size from which the centre stays behind (drones)", running from "8 or fewer" through 8, 16, 32, 64, and 128 to "beyond 128".

![Team size from which the centre stays behind](images/source-p68-6.png)

**Covers:** Supplementary Figure 14: prompt-padding controls and centre-designed organization variants — Upper and Lower (continued) panels a–d/a–c, NatureSwarm pp. 68–69 in the chunk.
