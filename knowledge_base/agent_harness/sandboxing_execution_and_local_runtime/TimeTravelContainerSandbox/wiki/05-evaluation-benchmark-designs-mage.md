[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Benchmark Designs and MAGE/Innovus Results
**In one sentence:** The chunk defines the TABLE II benchmark suite (MAGE, DAC26 DRC, and ResizerAgent designs) and reports MAGE/Innovus cloning speedups of 84.1×/61.8× and CoW memory savings up to 70–72% at fork time.
## Key points
- TABLE II spans 12 designs: MAGE Ariane133 (118,594 cells / 172,525 nets) and BlackParrot (719,401 cells / 1,354,154 nets) on Nangate45, seven DAC26 DRC blocks on ASAP7 (47–574 cells), and ResizerAgent AES/Ibex/JPEG on ASAP7 (31K–76K cells).
- On Ariane133, TTC fork reduces cloning latency from 86.5 s (11.4 s save + 75.1 s load) to 1.03 s, an 84.1× speedup; on BlackParrot from 185.7 s (22.3 s + 163.4 s) to 3.01 s, a 61.8× speedup.
- TTC fork cost is dominated by metadata serialization and is largely independent of resident memory size, versus checkpoint/restore that must save and reload the full image.
- After forking, each child independently performs connectivity checks, DRC runs, and three edit-and-timing-report cycles to verify isolated operation and measure divergence.
- With 6 branches on Ariane133, TTC saves 70% of memory at fork time (25.1 GB → 7.5 GB) and still 56% after divergence (27.9 GB → 12.2 GB); on BlackParrot 6 branches save 72% at fork (50.1 GB → 14.0 GB) and 34% after full divergence (62.4 GB → 40.9 GB).
- Memory savings come from copy-on-write sharing of read-only pages — netlist graph, libraries, technology data, and routing databases that predate the fork — with only incrementally modified pages consuming extra memory.
- In EvoDRC, TTC prepares the Python layout context and a persistent KLayout process once then forks per candidate, versus launching a fresh KLayout per candidate, with geometry, DRC reports, and repair verdicts verified to match.
---
## TABLE II: Benchmark designs
**Covers:** chunk lines 4–20 (TABLE II body)

| Flow | Design | Tech. | Cells | Nets |
|---|---|---|---|---|
| MAGE | Ariane133 | Nangate45 | 118 594 | 172 525 |
| MAGE | BlackParrot | Nangate45 | 719 401 | 1 354 154 |
| DAC26 DRC | Block1 | ASAP7 | 143 | 120 |
| DAC26 DRC | Block2 | ASAP7 | 62 | 43 |
| DAC26 DRC | Block3 | ASAP7 | 76 | 62 |
| DAC26 DRC | Block4 | ASAP7 | 107 | 81 |
| DAC26 DRC | Block5 | ASAP7 | 47 | 28 |
| DAC26 DRC | Block6 | ASAP7 | 155 | 101 |
| DAC26 DRC | Block7 | ASAP7 | 574 | 410 |
| ResizerAgent | AES | ASAP7 | 31 163 | 18 612 |
| ResizerAgent | Ibex | ASAP7 | 32 705 | 23 029 |
| ResizerAgent | JPEG | ASAP7 | 75 803 | 61 925 |

## MAGE/Innovus cloning latency (Table III)
**Covers:** chunk lines 21–44

| Design | Save (s) | Load (s) | Total (s) | TTC fork (s) | Speedup |
|---|---|---|---|---|---|
| Ariane133 | 11.4 | 75.1 | 86.5 | 1.03 | 84.1× |
| BlackParrot | 22.3 | 163.4 | 185.7 | 3.01 | 61.8× |

- Method verbatim: "instead forks the running container, preserving the initialized Innovus process and sharing its memory via copy-on-write."
- "Both paths complete after an equivalent readiness query succeeds; we measure the total time from initiating the clone to readiness."
- "These results isolate the cloning primitive and do not include the MAGE agent's end-to-end runtime, which is currently dominated by Innovus routing."
- "On Ariane133, TTC reduces cloning latency from 86.5 s to 1.03 s, an 84.1× speedup."
- "On the larger BlackParrot design (719 K cells), checkpoint/restore takes 185.7 s; TTC fork completes in 3.0 s, a 61.8× speedup."
- "TTC's fork cost is dominated by metadata serialization and is largely independent of resident memory size."

## MAGE: Memory reduction (Table IV)
**Covers:** chunk lines 47–63 (TABLE IV body plus §C text)

TABLE IV title in chunk: "MAGE/Innovus: total resident memory (GB) across concurrent branches. 'Saved' is the fraction of memory eliminated by CoW sharing."

| Branches | Divergence step | Ckpt | TTC | Saved |
|---|---|---|---|---|
| Ariane133 (single instance: 5.0 GB) | | | | |
| 2 | Ready | 9.1 | 5.8 | 37% |
| 2 | Conn. + DRC | 9.6 | 6.5 | 33% |
| 2 | 3× edit+rpt | 9.9 | 6.8 | 31% |
| 6 | Ready | 25.1 | 7.5 | 70% |
| 6 | Conn. + DRC | 27.7 | 12.3 | 56% |
| 6 | 3× edit+rpt | 27.9 | 12.2 | 56% |
| BlackParrot (single instance: 8.8 GB) | | | | |
| 2 | Ready | 17.1 | 10.6 | 38% |
| 2 | Conn. + DRC | 19.0 | 14.4 | 24% |
| 2 | 3× edit+rpt | 20.5 | 15.5 | 24% |
| 6 | Ready | 50.1 | 14.0 | 72% |
| 6 | Conn. + DRC | 59.7 | 36.1 | 40% |
| 6 | 3× edit+rpt | 62.4 | 40.9 | 34% |

- "In the checkpoint/restore baseline, each branch materializes an independent memory image, so total memory scales linearly with the number of branches."
- "With TTC, branches share read-only pages via copy-on-write: only pages that a branch actually modifies are duplicated."
- "With 2 branches on Ariane133, TTC reduces memory by 37% immediately after forking ('Ready')."
- "With 6 branches the savings are more pronounced: 70% at fork time, and 56% after divergence."
- "but only 40.9 GB under TTC after full divergence, a 34% reduction."
- "These results confirm that CoW sharing is effective for EDA workloads: the bulk of resident memory consists of read-only data structures (the netlist, libraries, and routing databases that predate the fork point), and only the incremental modifications made by each branch consume additional memory."

## EvoDRC setup and partial end-to-end results (as present in chunk)
**Covers:** chunk lines 35–64 (chunk is truncated mid-sentence at line 64)

- "In the conventional EvoDRC path, each candidate evaluation prepares a Python layout context and launches a fresh KLayout process for DRC checking."
- "With TTC, we prepare the context and a persistent KLayout process once, then fork this environment for each candidate evaluation."
- "Each child inherits the fully initialized state while its modifications remain isolated from the parent; candidate rendering and layout loading remain part of the per-child evaluation."
- "We verified that geometry, DRC reports, and repair verdicts match between the two paths."
- "Table V reports end-to-end runtime under two settings: a single evolutionary call (one generation of mutations) and 10 consecutive calls (a full repair campaign)."
- "On the small blocks (Block1–7), TTC delivers 1.8–2.3× speedup per call."
- "With 10 calls the speedups are similar (1.8–2.1×), confirming that the per-round savings compound linearly."
- "On AES (31 K cells), TTC achieves 31.9× speedup on a single call and 8.0× over 10 calls."
- "On Ibex and JPEG, the single-call speedups reach 103× and 173×, respectively."
- "The 10-call speedups (9.7× and 9.4×) are lower in ratio because they include the one-time initialization" — sentence truncated in chunk; remainder not present.
