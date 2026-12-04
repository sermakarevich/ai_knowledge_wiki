[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Token Usage and Total Cost Analysis
**In one sentence:** This chunk fragment reports input/output token use and monetary cost for Reflexion and LLM Compiler (Figure 15) together with the Tabular-2022 checkpoint operation/storage cost breakdown showing FAME ≈3.7×/≈2.5× cheaper than Durable Functions on operations and ≈95.2×/≈142.1× cheaper on storage cost despite larger checkpoints.
## Key points
- Figure 15 reports token use and cost for Reflexion and LLM Compiler across Query1–Query3, with bars for input/output tokens and markers for monetary cost in four panels: (a) Reflexion (RS/P1), (b) Reflexion (LA/F1), (c) LLM Compiler (RS/P1), (d) LLM Compiler (LA/F1).
- The cost/token accounting in the fragment distinguishes Planner input/output, Joiner input/output, Task fetching unit input/output, Executor input/output, plus Total cost, Infra cost, LLM cost, Avg. Input (10×), and Avg. Cost (¢).
- For RS steady-state latency (Fig. 18b), total MCP latency drops from 10.2 s to 7.9 s and per-call cost falls from ¢2.0 to ¢1.6.
- Singleton deployments remain useful for rare tools, heterogeneous resource needs, and tighter fault isolation.
- For checkpointing, a FAME operation set consists of S3 Put, List, and Get — storing the serialized LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and restoring the checkpoint on callback — while DF operation cost includes durable communication primitives and step overheads.
- On checkpoint operations after adding DF step overheads, FAME is ≈3.7× cheaper on the Agent–Tool (A–T) bridge (ratio 0.27×) and ≈2.5× cheaper on the Orchestrator–Agent (O–A) bridge (ratio 0.40×), even though O–A has slightly higher base unit cost (1.21×).
- On storage, FAME stores larger explicit LangGraph checkpoints (3.40× larger on A–T, 2.28× larger on O–A) but the S3-backed store yields lower storage cost (0.0105× / ≈95.2× cheaper on A–T; 0.0070× / ≈142.1× cheaper on O–A), so the main advantage is fewer durable operations, lower storage cost, and no replay of intermediate LangGraph steps.
---
## Figure 15 — Token use and cost for Reflexion and LLM Compiler
**Covers:** Figure 15 panels (a)–(d), Query1–Query3

Verbatim caption in chunk:

> Figure 15: Token use and cost for Reflexion and LLM Compiler. Bars show input/output tokens and markers show monetary cost.

Panel labels preserved in chunk:

- (a) Reflexion (RS/P1)
- (b) Reflexion (LA/F1)
- (c) LLM Compiler (RS/P1)
- (d) LLM Compiler (LA/F1)

Legend/category labels preserved in chunk:

- Planner input, Planner output, Task fetching unit input, Task fetching unit output, Executor input, Executor output
- Joiner input, Joiner output, Total cost, Infra cost, LLM cost
- Avg. Input (10×), Avg. Cost (¢), and Output Tok. / Avg. Input groupings

The chunk body for this figure is largely garbled OCR axis text (repeated “and Output Tok.” headings, “15K / 10K / 5K”, “1.00 / 0.50 / 0.00”, “E N C M MC” groupings, “DNF” markers), so no per-query token counts can be recovered from the text alone.

## Steady-state latency note and singleton use
**Covers:** Fig. 18b fragment preceding Section E

Verbatim claims:

> and improves steady-state latency (Fig. 18b). For RS, total MCP latency drops from 10.2 s to 7.9 s and per-call cost falls from ¢2.0 to ¢1.6. Singleton deployments remain useful for rare tools, heterogeneous resource needs, and tighter fault isolation.

## Long-running checkpoint operation and storage breakdown
**Covers:** Section E through Table 4 and Figures 16–17 captions

Verbatim framing:

> E Long-running Checkpoint Operation and Storage Breakdown
> Table 4 expands the Tabular-2022 checkpoint-cost comparison summarized in §6.5. We report the two async bridges separately: Agent–Tool (A–T) and Orchestrator–Agent (O–A). For FAME, an operation set consists of S3 Put, List, and Get: storing the serialized LangGraph checkpoint, finding the latest checkpoint for the ThreadId, and restoring the checkpoint on callback. For DF, the operation cost includes durable communication primitives and step overheads.

Verbatim operation-cost findings:

> For the A–T bridge, FAME has lower base operation cost than DF even before step overheads are included. After adding DF step overheads, FAME is ≈ 3.7× cheaper on checkpoint operations. For the O–A bridge, FAME has a slightly higher base unit cost, but becomes ≈ 2.5× cheaper after DF step overheads are included.

Verbatim storage finding:

> The storage comparison shows the opposite size/cost trade-off. FAME stores larger explicit LangGraph checkpoints, but the S3-backed checkpoint store yields lower storage cost for this workload.

> fewer durable operations, lower storage cost, and no replay of intermediate LangGraph steps.

Table 4 values as printed in chunk:

(a) Unit Cost & Base Operations

| Bridge | Funit | DFunit | Ru (Funit/DFunit) | Fops | DFbase | Rb (Fops/DFbase) |
|---|---|---|---|---|---|---|
| A-T | 0.00105 | 0.00258 | 0.41× | 0.04418 | 0.10320 | 0.43× |
| O-A | 0.00104 | 0.00086 | 1.21× | 0.02284 | 0.01806 | 1.26× |

(b) DF Step Overhead & Final Ratio

| Bridge | DFstep | DFops | Ro (Fops/DFops) |
|---|---|---|---|
| A-T | 0.06020 | 0.16340 | 0.27× (≈ 3.7× cheaper) |
| O-A | 0.03956 | 0.05762 | 0.40× (≈ 2.5× cheaper) |

(c) Data Storage (KB) & Cost

| Bridge | DFstorage [Min–Max] | Fstorage [Min–Max] | Rdata storage (Fs/DFs) | Rdata cost (Fcost/DFcost) |
|---|---|---|---|---|
| A-T | 922.18 [640.50–922.18] | 3138.90 [3138.90–4101.19] | 3.40× | 0.0105× (≈ 95.2× cheaper) |
| O-A | 1263.97 [1016.62–1263.97] | 2881.08 [2881.08–4017.41] | 2.28× | 0.0070× (≈ 142.1× cheaper) |

Other captions present in chunk without recoverable numbers:

> Figure 16: Per-task latency on LiveMCPBench and TauBench for Reflexion, comparing N and MC.
> Figure 17: Comparison of FAME and AgentCore on RS (P1–P3) and LA (F1–F3) under MC.

Truncated tail labels (no complete claim recoverable): Function Time, LLM Time, Cache Read Latency, Avg Cache Hits, MCP Time, S3 Upload Latency, Cache Write Latency, Total Tool Invocation Time (seconds), Avg. MCP Time (seconds), Query1/Query2/Query3.
**Covers:** Figure 15(a)–(d) token/cost panels through Section E / Table 4(a)–(c) and Figure 16–17 caption fragments
