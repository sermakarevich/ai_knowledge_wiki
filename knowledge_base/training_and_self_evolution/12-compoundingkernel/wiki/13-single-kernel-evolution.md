[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# From one scored kernel to a 235-problem search (Figure 15)
**In one sentence:** The chunk promises a Figure 15 trace from one scored kernel to a 235-problem search across eight milestones, but the body contains only the figure caption plus an unrelated related-systems table fragment, so the milestone walk itself cannot be recovered from this chunk.
## Key points
- The chunk's Figure 15 caption describes a path "from one scored kernel to a 235-problem search" with "eight milestones (five before launch)".
- The same caption says the figure shows "the final run's local score per board" plotted against "the share of the final run's time (0% = launch)".
- No milestone names, scores, timestamps, or board-level numbers for Figure 15 appear in the chunk body beyond that caption.
- The remainder of the chunk body is a fragment of "I. Related Systems in Full" / "Table I1. LLM and agent systems for GPU kernels (as of 2026-11-09)", where "–" means "not stated in the source".
- The table fragment lists systems including ForgeKernel, Cursor × NVIDIA, Recursive, KernelArc, DuoDiscover, AVO, KDA, JustGoal, ModelBlaster, EAT, AKO, Harness Engineering, K-Search, CAKE, KernelFalcon, and CudaForge with columns for training, search structure, hardware, benchmark, and anti-cheat measures.
- The table fragment breaks off mid-header at "Table I1 (continued)" on pages 37–38, so it is incomplete and cannot be used as a complete comparison.
- Because the Figure 15 trace is missing, this page records only the caption claim and notes the chunk as garbled/incomplete rather than reconstructing the evolution.
---
## Figure 15 caption (verbatim)
**Covers:** Figure 15 caption lines

> "Figure 15. From one scored kernel to a 235-problem search: eight milestones (five before launch) and the final run's local score per board. The x-axis is the share of the final run's time (0% = launch)."

No further Figure 15 text, milestone list, or per-board scores are present in the chunk.

## Related-systems table fragment present in the chunk (not Figure 15)
**Covers:** Section "I. Related Systems in Full", Table I1 fragment (pages 37–38 in the source fragment)

The chunk body after the caption contains only part of Table I1, "LLM and agent systems for GPU kernels (as of 2026-11-09)", with columns: System, Trains model?, Search structure, Hardware, Benchmark, Anti-cheat measures. Entries visible in the fragment include ForgeKernel (fixed frontier models, Architect→coder milestones, H100/B200/Ascend), Cursor × NVIDIA (planner + many workers, 27× B200, about 3 weeks, one run per language), Recursive, KernelArc, DuoDiscover, AVO, KDA, JustGoal, ModelBlaster, EAT, AKO, Harness Engineering, K-Search, CAKE, KernelFalcon, and CudaForge. The fragment ends mid-table at a repeated header row and is therefore incomplete.
