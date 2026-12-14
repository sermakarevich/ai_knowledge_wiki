[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Scalability Experiment Details
**In one sentence:** Appendix scalability experiments test four efficiency techniques on SANTOS Large and WDC, finding HNSW holds ~250 ms query time at k=60 — 3000X faster than linear scan and 400X faster than LSH.
## Key points
- The scalability experiments in Section 5.3 evaluate 4 efficiency techniques on Starmie on the SANTOS Large and WDC benchmarks.
- Figure 10(a) reports the SANTOS Large experiment as k increases from 10 to 60.
- Figure 16 reports the same experiment on 1M of the WDC tables.
- The trends are similar across both benchmarks in the stated ordering: HNSW index is fastest, followed by LSH index, then Pruning, then Linear.
- On the reported experiment, HNSW query time remains around 250 ms as k increases to 60.
- At that setting, HNSW is reported as 3000X faster than Linear and 400X faster than LSH index.
- The remainder of the chunk body after this passage is garbled table OCR and is not interpreted as factual claims.
---
## Scalability experiment setup
**Covers:** Section 5.3 — SANTOS Large and WDC benchmarks; Figure 10(a) and Figure 16

> "For the scalability experiments, in Section 5.3 we experiment with the 4 efficiency techniques on Starmie on the SANTOS Large and WDC benchmarks."

- Figure 10(a): experiment on SANTOS Large as k increases from 10 to 60.
- Figure 16: same experiment on 1M of the WDC tables.

## Query-time trends versus k
**Covers:** Section 5.3 — ordering of HNSW vs LSH vs Pruning vs Linear; k up to 60

> "The trends across both figures are similar, with the HNSW index having the fastest query time, followed by LSH index, Pruning, then Linear."

Exact numbers from the chunk:

| Setting | Claim |
|---|---|
| HNSW query time as k increases to 60 | remains around 250 ms |
| HNSW vs Linear | 3000X faster |
| HNSW vs LSH index | 400X faster |

Note: the chunk fragment ends mid-sentence after the speedup claim ("Thus,"), and the following lines (garbled MAP@k / column-count OCR tables) are unreadable, so no further numbers or conclusions are recorded here.
