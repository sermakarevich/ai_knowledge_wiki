> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 2: Performance Improvements on GAIA (Open Deep Research and OWL)
**In one sentence:** EvoAgentX refines agent prompts and workflow configurations of Open Deep Research and OWL to significantly improve accuracy across all GAIA evaluation levels, with overall gains of 18.41% and 20.00% respectively.
## Key points
- EvoAgentX was applied to optimize two representative open-source frameworks from the GAIA leaderboard (Mialon et al., 2023): Open Deep Research and OWL.
- Optimization refines agent prompts and workflow configurations, evaluated by accuracy measuring correctness of generated answers against ground truth.
- Open Deep Research overall accuracy increases by 18.41% after EvoAgentX optimization.
- Open Deep Research level breakdown: +20.00% at Level 1, +8.71% at Level 2, and +7.69% at Level 3.
- OWL overall accuracy improves by 20.00% after EvoAgentX optimization.
- OWL level breakdown: +28.57% at Level 1, +10.00% at Level 2, and +100.00% at Level 3.
- Both systems improve across all evaluation levels, demonstrating effectiveness of EvoAgentX in enhancing real-world multi-agent systems through automated prompt and topology optimization.
---
## Experimental Settings
**Covers:** Section 4.2 Applications — Experimental Settings

Two representative open-source frameworks from the GAIA leaderboard (Mialon et al., 2023) were selected:

| System | Source |
|---|---|
| Open Deep Research | https://github.com/langchain-ai/open_deep_research |
| OWL | https://github.com/camel-ai/owl |

Method per chunk:

> "refine their agent prompts and workflow configurations using EvoAgentX, evaluating performance based on accuracy, which measures the correctness of generated answers against the ground truth."

Benchmark: GAIA (Mialon et al., 2023), described in chunk as a real-world benchmark.

## Results Analysis — Figure 2
**Covers:** Section 4.2 Applications — Results Analysis (Figure 2)

Figure caption in chunk:

> "Figure 2: Performance improvements of Open Deep Research and OWL Agent on the GAIA benchmark."

Claim in chunk:

> "EvoAgentX significantly improves the performance of both Open Deep Research and OWL across all evaluation levels on the GAIA benchmark."

Exact improvements:

| System | Overall | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| Open Deep Research | +18.41% | +20.00% | +8.71% | +7.69% |
| OWL | +20.00% | +28.57% | +10.00% | +100.00% |

Verbatim detail from chunk:

> "For Open Deep Research, the overall accuracy increases by 18.41%, with notable improvements of 20.00% at Level 1, 8.71% at Level 2, and 7.69% at Level 3."

> "Similarly, OWL achieves an overall accuracy improvement of 20.00%, driven by gains of 28.57% at Level 1, 10.00% at Level 2, and a remarkable 100.00% at Level 3."

Interpretation stated in chunk:

> "These results demonstrate the effectiveness of EvoAgentX in enhancing real-world multi-agent systems through automated prompt and topology optimization."
**Covers:** EvoAgentX paper §4.2 Applications (Experimental Settings + Figure 2 Results Analysis); chunk file chunks/04-figure-2-performance-improvements-of-open.md
