[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Five-benchmark score vs cost figure
**In one sentence:** The chunk's score-vs-cost figure plots mean score (%) against mean per-task cost ($) across 5 benchmarks with Freehand at the top-left (highest score, lowest cost), but the extracted text is heavily garbled figure OCR mixed with Introduction prose.
## Key points
- The figure's axes are "Score (%), mean of 5 benchmarks" versus "Per-task cost ($, log scale), mean of 5 benchmarks".
- Two Freehand points are labeled "Freehand 63.6% · $3.00" and "Freehand 62.8% · $3.45".
- A DeepSeek Harness / OpenCode region includes the label "59.9% · $5.27".
- Pi-associated labels include "60.1% · $4.85", "58.9% · $6.45", and "58.5% · $4.14" near a "Claude Code" label.
- Other extracted labels include "57.9% · $7.83", "58.8% · $5.56", "55.0% · $20.25", and "OpenCode 54.8% · $3.86".
- The exact point-to-harness mapping cannot be recovered from this chunk alone because the figure text order is scrambled.
- The same chunk text also contains Introduction prose about harness presets, the 30-second timeout / 334-polling-calls example, and the crutch-to-cage hypothesis, overlapping chunk 01's material.
---
## Figure labels as extracted
**Covers:** Score (%), mean of 5 benchmarks — headline score-vs-cost figure (garbled OCR)

| Label text as found | Nearby harness name as found |
|---|---|
| 63.6% · $3.00 | Freehand |
| 62.8% · $3.45 | Freehand |
| 59.9% · $5.27 | OpenCode / DeepSeek Harness region |
| 60.1% · $4.85 | Pi region |
| 58.9% · $6.45 | Pi region |
| 58.5% · $4.14 | Pi / Claude Code region |
| 57.9% · $7.83 | DeepSeek Harness / Codex region |
| 58.8% · $5.56 | unclear (scrambled) |
| 55.0% · $20.25 | unclear (scrambled) |
| 54.8% · $3.86 | OpenCode |

## Verbatim axis and caption fragments
**Covers:** figure axes and surrounding fragments

- X-axis fragment (repeated twice): "Per-task cost ($, log scale), mean of 5 benchmarks"
- Y-axis fragment: "Score (%), mean of 5 benchmarks"
- Fragment: "context63 self-management."
