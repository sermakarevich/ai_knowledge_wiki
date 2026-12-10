[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# EvoDRC/KLayout: end-to-end tool-call results (TABLE V)
**In one sentence:** On the EvoDRC/KLayout flow, TTC's live fork gives ~1.7–2.3× end-to-end speedup on small blocks but 31–173× single-call and 8.0–9.7× ten-call speedups on large designs, turning multi-day runs into sub-hour experiments.
## Key points
- Small blocks (Block1–Block7) get steady ~2× end-to-end gains: single-call speedups of 1.8–2.3× and 10-call speedups of 1.7–2.1×.
- Large designs are dominated by KLayout loading cost, so TTC's live fork gives 31.9× (AES), 103.5× (Ibex), and 173.0× (JPEG) single-call speedups.
- Over 10 calls the large-design speedups remain transformative: 8.0× (AES), 9.7× (Ibex), and 9.4× (JPEG).
- JPEG over 10 calls drops from 85,273 s (23.7 hours) to 9,032 s (2.5 hours), the largest absolute saving in the table.
- The chunk's conclusion: "These results demonstrate that TTC removes a scaling barrier in agent-driven exploration."
- When per-branch work is short relative to tool startup cost, TTC "enables short per-branch exploration on a heavy tool state at scale, which falls well in the advantage of LLM agents that prefer rapid trials with immediate feedback."
- On large cases the result makes "iterative agent exploration practical on these cases for the first time" by turning "multi-day runs into sub-hour experiments".
---
## TABLE V: end-to-end tool-call runtime comparison
**Covers:** TABLE V EvoDRC/KLayout end-to-end tool-call results and speedups.

Single call = one tool call (Orig s vs TTC s with speedup ×); 10 calls = ten calls (Orig s vs TTC s with speedup ×).

| Design | Single Orig (s) | Single TTC (s) | Single speedup × | 10-call Orig (s) | 10-call TTC (s) | 10-call speedup × |
|---|---|---|---|---|---|---|
| Block1 | 18.3 | 10.0 | 1.8 | 185 | 104 | 1.8 |
| Block2 | 13.5 | 7.1 | 1.9 | 136 | 72 | 1.9 |
| Block3 | 14.6 | 7.7 | 1.9 | 168 | 80 | 2.1 |
| Block4 | 16.9 | 9.1 | 1.9 | 169 | 92 | 1.8 |
| Block5 | 13.1 | 6.6 | 2.0 | 135 | 68 | 2.0 |
| Block6 | 18.9 | 10.6 | 1.8 | 191 | 112 | 1.7 |
| Block7 | 64.4 | 27.6 | 2.3 | 652 | 310 | 2.1 |
| AES | 1,318 | 41.3 | 31.9 | 13,823 | 1,725 | 8.0 |
| Ibex | 3,088 | 29.8 | 103.5 | 30,879 | 3,179 | 9.7 |
| JPEG | 8,527 | 49.3 | 173.0 | 85,273 | 9,032 | 9.4 |

Note: AES/Ibex/JPEG spacing in the chunk OCR is ambiguous ("1 318", "3 088", "8 527", "13 823", "1 725", "30 879", "3 179", "85 273", "9 032"); values above use the reading consistent with the stated speedups and with "JPEG drops from 23.7 hours to 2.5 hours" (85,273 s ≈ 23.7 h; 9,032 s ≈ 2.5 h).

## End-to-end impact
- "On small designs where the tool's startup cost is modest, TTC provides a steady ∼2× improvement."
- "On larger designs where KLayout loading dominates, TTC achieves 31–173× single-call speedup."
- "turning what would be multi-day runs into sub-hour experiments and making iterative agent exploration practical on these cases for the first time."
- "when per-branch work is short relative to tool startup cost, TTC's live fork delivers transformative end-to-end speedups."
- "TTC enables short per-branch exploration on a heavy tool state at scale, which falls well in the advantage of LLM agents that prefer rapid trials with immediate feedback."
