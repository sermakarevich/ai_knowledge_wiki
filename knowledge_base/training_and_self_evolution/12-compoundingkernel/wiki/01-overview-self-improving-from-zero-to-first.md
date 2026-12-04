> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview: Self-Improving from Zero to First
**In one sentence:** CompoundingKernel is a self-improving agent system that writes GPU kernels by search starting from only each problem's PyTorch definition, and as of 2026-11-11 its kernels rank #1 on the public L1, L2 and Quantization boards of SOL-ExecBench (NVIDIA B200).
## Key points
- As of 2026-11-11, generated kernels rank #1 on the public L1 (SOL Score 0.823339), L2 (0.819260) and Quantization (0.909670) boards of SOL-ExecBench on NVIDIA B200.
- They held #1 on L1 since 2026-10-27, "albeit a short loss on 2026-11-07".
- All 235 problems have a site-verified correct kernel; on the 209 public-board problems they are 4.40× faster than the benchmark's reference baseline (geometric mean; median 3.78%).
- The search starts from zero: agents get each problem's PyTorch definition but no reference kernels or official scores, and official scores never enter loops 1 and 2.
- A per-problem archive outside the model holds every correct kernel and its lineage; an LLM controller reads it, picks a parent or a new design, and gives each parallel child agent one direction.
- Checks outside the model decide correctness; over a thousand agents ran at once, 98.4% of evaluated candidates were correct (as of 2026-11-02), and one warm restart fix raised evaluation rate 3.6×.
- At equal wall time, the system beat a coded UCB style tree on 35 of 38 problems by making 2.4× as many correct attempts; the authors find "the rate of reliable measurements, not the number of agents, limits how far such a search scales."
---
## Abstract: #1 on three boards from zero
**Covers:** Abstract (arXiv:2611.19230v2 [cs.AI] 20 Nov 2026)

> "We present CompoundingKernel, a self-improving agent system that writes GPU kernels by search."

- As of 2026-11-11, generated kernels rank #1 on the public L1, L2 and Quantization boards of SOL-ExecBench (NVIDIA B200).
- Held #1 on L1 since 2026-10-27, "albeit a short loss on 2026-11-07."
- "All 235 problems have a site-verified correct kernel; on the 209 public-board problems they are 4.40× faster than the benchmark's reference baseline."
- "The search starts from zero: agents get each problem's PyTorch definition but no reference kernels or official scores."
- "A per-problem archive outside the model holds every correct kernel and its lineage. An LLM controller reads it, picks a parent or a new design, and gives each parallel child agent one direction."
- "Checks outside the model decide correctness."
- "At equal wall time, it beat a coded UCB style tree on 35 of 38 problems by making 2.4× as many correct attempts."
- "Over a thousand agents ran at once, and one warm restart fix raised their evaluation rate 3.6×."
- "We find that the rate of reliable measurements, not the number of agents, limits how far such a search scales."

## Figure 1: public boards and one evolving search
**Covers:** Figure 1a–1b

Public boards, top 3, as of 2026-11-11 (other rows shown by rank only):

| Board | Rank | User | SOL Score |
|---|---|---|---|
| L1 – Single Operations (B200) | – | SOL Bound | 1.000000 |
| L1 | 1 | Qian & Hubert @ CI (ours) | 0.823339 |
| L1 | 2 | #2 | 0.812832 |
| L1 | 3 | #3 | 0.811459 |
| L2 – Fused Operations (B200) | – | SOL Bound | 1.000000 |
| L2 | 1 | Qian & Hubert @ CI (ours) | 0.819260 |
| L2 | 2 | #2 | 0.818372 |
| L2 | 3 | #3 | 0.815463 |
| Quantization (B200) | – | SOL Bound | 1.000000 |
| Quantization | 1 | Qian & Hubert @ CI (ours) | 0.909670 |
| Quantization | 2 | #2 | 0.909664 |
| Quantization | 3 | #3 | 0.908503 |

- Figure 1b shows Quantization board problem No.030's best path, "6.25× to 27.36×" local speedup over the official baseline over the run, over its lineage (grey) and others (teal): "first correct 6.25×", "a rewrite dips to 1.52×", "best 27.36×".

## 1. Introduction: From Zero to #1
**Covers:** Section 1, through "Four loops, one search per problem"

- "A kernel is the program that runs one operation on a GPU, and faster kernels make the same model work take less GPU time."
- "New hardware features arrive faster than libraries can use them. On NVIDIA Blackwell, the fast paths go through the tcgen05 tensor-core instructions, tensor memory and the Tensor Memory Accelerator (TMA) copy engine, and most fused or low-precision shapes have no library kernel that uses them yet."
- "Writing such a kernel is a search: try a design, measure it, fix what the measurement shows, and try again. The hard part is making that search build on its earlier tries, run it across hundreds of problems at once, and keep it from fooling itself."
- Boards rank teams by mean score over a whole collection of problems; the site also ranks each problem on its own: "there we are first on 89 of the 209 problems we entered and in the top 10 on 193."
- Site timing of public rows as of 2026-11-11: 4.40× faster than the PyTorch baseline (geometric mean; median 3.78×).
- "Over a thousand agent sessions ran at once, and 98.4% of the candidates they evaluated were correct (as of 2026-11-02)."
- "'From zero' describes the search, not the model. Each run starts cold, with the problem's PyTorch definition, shapes and data types and nothing from earlier runs, and it learns only from our own tests and timings. It never sees a reference kernel or an official result."
- "The model itself was pretrained on public code, and agents could read the CUTLASS headers, the web and a public wiki (§3.5)."
- Figure 1b example: "on Quant/030, climbing from 6.25× to 27.36× (local timing)."
- "The harness around the agents (their prompts, tools and evaluation) changed only at warm restarts. A warm restart stops the agents, updates the harness and relaunches them, but keeps the run and every problem's archive of past attempts."
- "The agents keep no memory of their own, so after the restart they re-read the archive and the search continues where it stopped, rather than starting from zero as in a cold start."
- Four nested loops (Figure 2), each slower than the one inside it:
  1. Inner loop: "a child agent is given a starting kernel (its parent) and one direction to try; it edits, compiles and times the code on a B200, checks outside the model decide whether the result is correct, and the new candidate is written with its timings and parent to the problem's archive, a record of every kernel tried so far."
  2. Controller loop: "whenever a child slot frees up, an LLM controller reads the archive, picks an existing kernel to refine or opens a new design, and writes the direction the next child will follow; because the archive keeps every correct kernel, a slow kernel can later become the parent of the fastest one (§7)."
  3. Team loop: "lead and helper agents monitor the system and progress, fix faults in the harness, notify the people for decisions if needed and each fix goes live at the next warm restart without losing the archives."
  4. Outer loop: "people decide which kernels to send to the public board and when. Official scores never enter loops 1 and 2, which learn only from our own tests and timings."
- Footnote: "FlashInfer-Bench kernels were verified correct on the site as private rows; we do not publish their results."
- Correspondence: Qian Qu <quqian@amazon.com>, <eequq99@gmail.com>. Authors include Qian Qu, Hongyang Wang, Wenbo Chen, Yichuan Li, Jingguo Liu, Xian Li, Xuan Wang, Ruochen Wen, Leo Fan, Yiming Yan, Yutong Chen, Zheshen Wang, Benoit Dumoulin (Amazon). HuggingFace Space linked.

**Covers:** Abstract + Figure 1 + Section 1 (pp. 1–2, through "Four loops, one search per problem")
