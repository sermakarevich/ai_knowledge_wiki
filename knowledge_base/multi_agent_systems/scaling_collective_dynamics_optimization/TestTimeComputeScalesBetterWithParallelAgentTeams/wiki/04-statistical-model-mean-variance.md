[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Statistical Model: Mean + Variance Gain (Table 2)
**In one sentence:** A normal-distribution statistical model using only mean µ and standard deviation σ predicts the best-of-N gain of parallel teams over parallel agents and explains why expensive teams sit on the steeper part of the curve.
## Key points
- Table 2 reports mean µ, standard deviation σ, and Shapiro–Wilk W for one Qwen3.8-27B agent vs one team of ten on all 12 tasks, where W equals 1 for a normal sample.
- Gain is defined as the expected best of 10 teams over that of 100 agents, with both predicted and measured columns and italic marking a predicted gain with the wrong sign.
- The model explains the frontier model's flat curve: "a high mean with a small standard deviation leaves little for parallel sampling to gain."
- Non-normality breaks the prediction, e.g. pile-up below a ceiling on KDA Chunk Forward and W = 0.66 on Ad Placement Optimization.
- Best-of-N rises fastest at small N then flattens, so at equal budget an expensive method sits on the steep part while a cheap method is already flat.
- Differentiating Equation 2 gives return to one more agent of budget as σ / B √(2 ln(B/c)), which grows with cost c.
- At 20 agents the model gives a team of ten (N = 2) a marginal return ln 20 / ln 2 ≈ 2.1 times that of an agent (N = 20) at equal σ; measured ratio is 1.27% to 0.64%.
---
## Table 2: statistical model on all 12 tasks
**Covers:** Table 2 — one Qwen3.8-27B agent vs one team of ten

> "Table 2 The statistical model on all 12 tasks. Mean µ and standard deviation σ of one Qwen3.8-27B agent and one team of ten. W is the Shapiro–Wilk statistic (Shapiro and Wilk, 1965), which equals 1 for a normal sample. Gain is the expected best of 10 teams over that of 100 agents. Italic marks a predicted gain with the wrong sign."

| Task | One agent µ | One agent σ | One agent W | One team of ten µ | One team σ | One team W | Gain predicted | Gain measured |
|---|---|---|---|---|---|---|---|---|
| Dabic Gravity Inversion | 9.5 | 8.6 | 0.79 | 22.3 | 5.4 | 0.73 | -1.4% | +4.6% |
| Borden Source Inversion | 49.1 | 18.9 | 0.96 | 76.5 | 19.5 | 0.93 | +10.5% | +22.1% |
| Graph Node Classification | 52.1 | 11.8 | 0.89 | 79.0 | 8.5 | 0.96 | +12.7% | +17.0% |
| Ad Placement Optimization | 62.0 | 17.9 | 0.66 | 74.3 | 1.8 | 0.99 | -28.0% | +0.7% |
| Carleson Formalization | 3.5 | 4.5 | 0.78 | 23.2 | 15.7 | 0.93 | +222.7% | +187.7% |
| MoE Load Balance | 0.566 | 0.146 | 0.80 | 0.643 | 0.222 | 0.59 | +5.7% | +9.2% |
| Active Learning | 0.451 | 0.083 | 0.70 | 0.530 | 0.015 | 0.87 | -15.9% | -1.6% |
| Browser Exploit | 3.75 | 0.75 | 0.82 | 5.40 | 0.92 | 0.90 | +20.8% | +16.7% |
| KDA Chunk Forward | 7.27 | 3.27 | 0.93 | 13.12 | 1.61 | 0.96 | +0.8% | +39.8% |
| Kimi-Linear Decode | 0.724 | 0.712 | 0.83 | 1.334 | 0.646 | 0.92 | -7.2% | -7.9% |
| SwinMLP BF16 | 3.58 | 1.50 | 0.97 | 6.74 | 1.02 | 0.96 | +13.2% | +32.5% |
| Multiscale Cantilever | 7.81 | 2.58 | 0.91 | 11.60 | 0.12 | 0.77 | -17.5% | +1.7% |

Notable cases from the chunk:
- Largest predicted and measured gain: Carleson Formalization (+222.7% predicted, +187.7% measured).
- Negative measured gain only on Kimi-Linear Decode (-7.9%) and Active Learning (-1.6%).
- Largest miss: KDA Chunk Forward (+0.8% predicted vs +39.8% measured), attributed to "pile-up below a ceiling on KDA Chunk Forward (Appendix B)".
- Low-normality examples: Ad Placement Optimization agent W = 0.66, Active Learning agent W = 0.70, Multiscale Cantilever team W = 0.77.

## Fewer samples, steeper gains
**Covers:** Section 4.5

> "The same statistical model explains why teams scale better. The best-of-N curve rises fastest at small N and flattens as N grows. At a given budget an expensive method has drawn few samples and still sits on the steep part of its curve while a cheap method is already on the flat part."

- Return to one more agent of budget from differentiating Equation 2: `σ / B √(2 ln(B/c))`, growing with cost c.
- At 20 agents the model gives a team of ten (N = 2) marginal return `ln 20 / ln 2 ≈ 2.1` times that of an agent (N = 20) at equal standard deviation.
- Measured ratio is 1.27% to 0.64% (Figure 3b).
- Prior work context given: "Earlier work observes a trade-off between the quality and the quantity of samples at equal compute (Brown et al., 2024; Snell et al., 2024; Wu et al., 2025). Our statistical model makes this trade-off precise for best-of-N."

## Figure 7: prediction works when scores are close to normal
**Covers:** Figure 7 — Graph Node Classification and Browser Exploit with Qwen3.8-27B

> "Figure 7 The statistical model predicts the measured curves when scores are close to normal. Left of each task: score distributions of one Qwen3.8-27B agent (blue) and one team of ten (orange) with normal fits. Right: predicted (solid) and measured (dotted) expected best score."

- Tasks shown: Machine learning (Graph Node Classification, EdgeBench) and Cybersecurity (Browser Exploit, ExploitBench).
- Legend: One agent, One team of 10, Predicted by normal fit, Measured.
- Axes: Left panels Probability density vs Score; right panels Expected best score vs Total agents.

## Figure 8: two agents for 6 hours beat one agent for 12 hours
**Covers:** Figure 8 — Qwen3.8-27B on Graph Node Classification

> "Figure 8 Two agents for 6 hours beat one agent for 12 hours. Qwen3.8-27B on Graph Node Classification. (a) Expected best score against agent-hours. (b) A longer session barely shifts the score distribution, while a team of two at the same cost shifts it to the right."

- (a) Expected best score at equal agent-hours; x-axis Budget (agent-hours) 12–120; series: Parallel team of 2 (6h), Parallel agent (6h), Parallel agent (12h).
- (b) Score distributions and normal fits; x-axis Score 0–100; series: Parallel team of 2 (6h), Parallel agent (6h), Parallel agent (12h); Histogram + Normal fit.

## Figure 9: DeepSeek V4.1 Flash gains less on easy tasks
**Covers:** Figure 9 — four tasks

> "Figure 9 With DeepSeek V4.1 Flash, teams gain less on tasks that are easy for the model. Parallel agents (blue) and parallel teams of ten (orange) on four of the eight tasks in Figure 12. Brackets give the teams' gain at the largest budget."

- Panels: Hydrogeology (Borden Source Inversion, EdgeBench), Machine learning (Graph Node Classification, EdgeBench), GPU kernel optimization (KDA Chunk Forward, KernelBench), Cybersecurity (Browser Exploit, ExploitBench).
- X-axes Total agents 1–100; y-axis Score; series: Parallel agents, Parallel teams.
- Visible bracket labels in chunk: +17%, -1%, +34%.

**Covers:** Table 2 and Section 4.5 (Fewer samples, steeper gains), Figures 7–9 as captured in chunk 04-6-table-2-the-statistical-model
