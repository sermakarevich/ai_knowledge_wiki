[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SBSLocator CPIdentifier Step 1: Causal Graph
**In one sentence:** This chunk presents Figure 2's two-stage failure-attribution pipeline in which SBSLocator constructs a causal graph G = (V, E) and runs Shapley-enhanced bottleneck localization plus counterfactual simulation, while CPIdentifier extracts multi-dimensional features and runs the CDC-MAS algorithm to output critical steps and a diagnostic report.
## Key points
- The pipeline has two named modules: the SBSLocator module for agent attribution and the CPIdentifier module for identifying critical steps.
- SBSLocator Step 1 is causal graph construction defined by the edge set `E = {(vi, vj) | output(vi) ⊆ input(vj)}`.
- The graph nodes are defined as `V = {vi (ai, si, ci)}` with the graph written as `G = (V, E)`.
- SBSLocator Step 2 is Shapley Value-Enhanced Bottleneck Localization using the Monte-Carlo estimate fragment `\hat{\phi}_j^{(m)} = \frac{1}{m} \sum_{k=1}^{m} [v(\pi_{\leq j}^{(k)}) − v(\pi_{< j}^{(k)})]`.
- SBSLocator Step 3 is counterfactual simulation analysis, whose outputs feed agent Shapley values, causal paths, and counterfactual analysis results.
- CPIdentifier Step 1 is Multi-Dimensional Feature Extraction over four listed features: agent config, sequential, semantic consistency, and interaction complexity features.
- CPIdentifier Step 2 is the CDC-MAS Algorithm, which handles confounding factors in non-stationary data and produces ACE, causal paths, and the critical step report.
- The figure's numeric labels include 0.28 (shaply), 0.35, 0.12, 0.72, and node labels C, B, alongside execution-trace inputs (multi-agent dialogue history, agent config, task info/descriptions, and agent-config fields such as reasoning depth, temperature, max response length, and retry attempts).
---
## SBSLocator: causal graph and localization steps
**Covers:** SBSLocator/CPIdentifier method and Step 1 causal graph construction

| Item | Chunk text |
|---|---|
| SBSLocator Step 1 | Causal Graph construction |
| Edge definition | `E = {(vi, vj) \| output(vi) ⊆ input(vj)}` |
| Node / graph definition | `V = {vi (ai, si, ci)}`, `G = (V, E)` |
| SBSLocator Step 2 | Shapley Value-Enhanced Bottleneck Localization |
| Shapley estimator (fragment) | `\hat{\phi}_j^{(m)} = \frac{1}{m} \sum_{k=1}^{m} [v(\pi_{\leq j}^{(k)}) − v(\pi_{< j}^{(k)})]` |
| SBSLocator Step 3 | counterfactual simulation analysis |
| SBSLocator outputs | Agent Shaply [sic], Causal Path, Counterfactual analysis results |
| Figure numeric labels | 0.28 (next to "shaply"), 0.35, 0.12, 0.72; nodes C and B |

## CPIdentifier: features and CDC-MAS
| Item | Chunk text |
|---|---|
| CPIdentifier Step 1 | Multi-Dimensional Feature Extraction |
| Listed features | Agent config feature; Sequential feature; Semantic consistency feature; Interaction complexity feature |
| CPIdentifier Step 2 | CDC-MAS Algorithm |
| CDC-MAS context | Confounding factors; ACE of Causal Path |
| CPIdentifier outputs | Critical Step & report |
| Trace inputs | Multi-Agent Dialogue History; Agent_config; Task_info / Task_description / Task_level; AgentConfig fields: Reasoning_depth, Temperature, Max_response_lenth [sic], Retry_attemptes |
| Trace notation (fragment) | `T = Ai, Si, Ti ni=1` (garbled OCR) |

## Figure caption (verbatim quote)
> "Figure 2: Failure attribution process based on performance causality inversion and hierarchical causal discovery. This figure illustrates how our method transforms the original execution trace into an actionable diagnostic report through a two-stage pipeline. Key innovations include the SBSLocator module for agent attribution and the CPIdentifier module for identifying critical steps, with the latter integrating our CDC-MAS algorithm to handle confounding factors in non-stationary data."
