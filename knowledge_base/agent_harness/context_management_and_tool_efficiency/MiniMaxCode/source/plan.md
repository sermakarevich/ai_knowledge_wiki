# Source Plan — MiniMax Code: Harness Engineering for Agent Efficiency

Source: https://arxiv.org/pdf/2612.13801 (PDF, copied to `source/source.pdf`, 1.2M < 2 MB)
Chunks: 17 (`source/chunks/`, bodies unread by planner; titles from `chunks.json`)

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-minimax-code-harness-engineering-for-agent-effic | 01-overview-pareto-frontier.md | Paper framing: three efficiency layers and 57%-fewer-tokens Pareto claim vs Claude Code |
| 02-1-introduction | 02-introduction.md | Introduction: harness-as-wrapper myth, 8-harness / 230-task motivation |
| 03-2-efficiency-modeling | 03-efficiency-modeling.md | Efficiency model: whole-system definition with non-inferiority quality gate |
| 04-3-token-efficiency | 04-token-efficiency.md | Token Efficiency layer: eliminating quadratic context re-reading |
| 05-evaluation-and-the-gdpval-trade-off-on | 05-evaluation-gdpval-tradeoff.md | Token-layer evaluation and GDPval quality-vs-cost trade-off |
| 06-col1-col2-col3-col4-col5-col6-0-6-l-max-0-7-l-ma | 06-token-efficiency-tables.md | Parsed results tables for token-efficiency experiments (L_max settings) |
| 07-4-attention-efficiency | 07-attention-efficiency.md | Attention Efficiency layer: asymmetric model coordination, single-window supervision |
| 08-read-write | 08-attention-cost-model.md | Read/write attention cost formalism supporting the attention-efficiency section |
| 09-figure-22-api-price-weighted-cost | 09-api-price-weighted-cost.md | Figure 22: API price-weighted cost comparison across harnesses |
| 10-5-leverage-efficiency | 10-leverage-efficiency.md | Leverage Efficiency layer: skills, plugins, and Mini Apps compounding across tasks |
| 11-6-benchmark | 11-benchmark-results.md | Benchmark: end-to-end results matching frontier quality at under half token cost |
| 12-7-related-work | 12-related-work.md | Related work on coding agents, harnesses, and efficiency |
| 13-9-conclusion | 13-conclusion.md | Conclusion and takeaways for harness engineering |
| 14-references | 14-references.md | Reference-list chunk; citation context |
| 15-appendix | 15-appendix.md | Appendix with supplementary run and method details |
| 16-minimax-code-harness-engineering-for-agent | 16-supplementary-overview.md | Supplementary overview/title chunk; consolidates framing and open-source note |
| 17-per-task-in-minimax-code-0-8-0 | 17-version-per-task-notes.md | Per-task cost notes for MiniMax Code 0.8.0 |
