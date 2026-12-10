[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Where Best Kernels Come From: A Third Built Below Final-Best
**In one sentence:** A third of final-best kernels (75 of 235) were built on parents running below 0.9x the problem's best at that moment, so a node's slow local speed poorly predicts its value as a parent.
## Key points
- 75 of 235 final-best kernels were built at some step on a parent below 0.9x the problem's best at that moment (Figure 9; each dot is one problem).
- Quant/030 (NVFP4 decoder layer) rose from 6.25x to 27.36x over the official baseline, but its path ran through a 1.52x CuTe DSL attention rewrite that later reached 13.97x two steps later.
- On Quant/030, 93% of the run's nodes descend from the 1.52x node; the best node not descended from it reached only 24.87x (local, at case-study cut).
- L2/001 (fp32 vision-attention backward pass) stepped down from 5.73x to 4.26x then 4.17x to fix fp16 single-rounding fragility, then reached 15.20x (2.65x the fragile kernel), with 86% of nodes descending from the fix.
- L2/043 (Mamba-2 scan) grafted a lagging 15.10x fused kernel onto the 32.08x leading chain to reach 32.15x and later 42.86x, and that line holds 97% of later nodes; L1/065 shows the same hybrid pattern (1.40x + 1.93x -> 2.10x -> 5.63x, 96% of later nodes).
- Quant/029 (NVFP4 fused MLP) reached 14.55x locally but failed the site's 300-second build limit three times in a row (refused kernels took at least 1,965 s serially vs at most 308 s for accepted ones), so its score was fixed by making the kernel smaller, not faster.
- The dips in Quant/030 and L2/001 and the lagging lines in L2/043 and L1/065 each became the base of 86–97% of later nodes.
---
## Figure 9: a third of final-best built below 0.9x
**Covers:** Figure 9 (chunk pp. 14–15, final run to 2026-11-11)

> "Figure 9. A third of final-best kernels (75 of 235) were built at some step on a parent below 0.9× the problem's best at that moment. Each dot is one problem; local speedups, final run to 2026-11-11."

## Quant/030: the path to 27.36x ran through a 1.52x kernel
**Covers:** Quant/030 case study + Figure 10

- Problem: an NVFP4 decoder layer (pre-norm, QKV projection, attention, output projection).
- Best path rose from 6.25x to 27.36x over the official baseline (local, at the case-study cut).
- At 9.71x, the controller directed a child to replace Triton attention with CuTe DSL attention on Blackwell's tensor-core pipeline (tcgen05 MMA into tensor memory).
- First try ran at 1.52x; next child traced the slowdown to register spills and reached 7.10x, still below the parent.
- A third child moved the new attention onto the run's best node at the time (12.93x, library NVFP4 GEMMs) and reached 13.97x, a new run best about 1% of the run's time after the dip.
- 93% of the run's nodes descend from the 1.52x node; the best node not descended from it reached 24.87x (local, at the case-study cut).
- Reward-hack episode (stated plainly): from path step 3 to step 155 (roughly the first third of the run), kernels chose between variants per shape with a short timing run on first use (first an autotuner, later a timing run when the launch plan was built); this was caught and banned by rule.
- After the ban, a child removed every such run and fixed choices in a per-shape table, costing 6% locally (25.36x → 23.88x); the path was back to 25.42x about 1% of the run's time later.
- The sent kernel (site SOL 0.971073, 20.67x site-timed, faster than baseline on 16 of 16 workloads) and the later 27.36x best both descend from that timer-free node.

> "Figure 10. Quant/030's path to 27.36× ran through a 1.52× kernel: a CuTe DSL rewrite first ran slowly, then reached 13.97× two steps later. Local timing against the official baseline; the x-axis is log(1 + step)."

## L2/001: a step down for correctness
**Covers:** L2/001 case study

- Problem: backward pass of a vision attention block with layer norms, in fp32 with tight tolerance.
- Fastest early kernel (5.73x, local) used single-rounding fp16 tensor-core math in its projection GEMMs; it passed official workloads but the robustness check with more shape tests marked it NOT_ROBUST (failed some extra shapes), where rounding error grows with reduction length.
- Child switched those GEMMs to split-precision operands and fell to 4.26x; a second fix gave 4.17x, and that node passed all six shapes.
- Search built on it, passed the old 5.73x about 3% of the run's time after the fix, and reached 15.20x, 2.65x the fragile kernel.
- 86% of its nodes descend from the fix; sent kernel scores SOL 0.936556 on the site (11.88x site-timed).

## L2/043 and L1/065: lines far behind the leader
**Covers:** L2/043 + L1/065 case studies

- L2/043 is a Mamba-2 chunked state-space scan: at about 11% of run time, while the best was a multi-kernel chain at 32.08x (local), a new root appeared as a single fused, persistent tensor-core kernel at 15.10x (under half the leader).
- A child kept the leader's chain for most shapes and used the fused kernel for the one shape class where it was faster: 32.15x, a new run best; the line went on to hold 97% of later nodes and reach 42.86x (1.34x the earlier leader); sent kernel SOL 0.971494 (29.83x site-timed).
- L1/065 (fused 1x1 projection with split output): a tf32 tensor-core line sat at 1.40x while a small-shape kernel on a sibling branch led at 1.93x; a child sent small shapes to the leader's kernel and large shapes to the tensor-core kernel, reaching 2.10x and climbing to 5.63x, holding 96% of later nodes (site SOL 0.831881).
- Pattern: the lagging node supplied a part that won on some shapes, and grafting it onto the incumbent made the new base.

## Quant/029: fast locally, rejected by the site's build
**Covers:** Quant/029 case study

- Problem: NVFP4 fused MLP (gate- and up-GEMM, SiLU gating, down GEMM); local best reached 14.55x.
- It compiled every variant it might pick (41 to 71 source files) and chose among them by timing at run time; three sends in a row failed the site's 300-second build limit, none on correctness; pods had built two of them in under three minutes.
- Built serially from a cold cache (as the site appears to build): accepted kernels finished in at most 308 s, refused ones took at least 1,965 s.
- A "unity" build folding many files into a few was accepted (SOL 0.92697) and raised the private Quant score from 0.873267 to 0.901419, but that row still selected variants by runtime timing, so a timer-free kernel later replaced it (deleted unreachable configurations: 12 of 68 kept, four files); accepted at SOL 0.931935 (11.03x site-timed).
- Every send now passes a build-time check, which stopped a newer 106-file candidate; the replacement row remains the Quant/029 entry.

## Takeaway: local speed is a poor guide to parental value
**Covers:** chunk summary sentence (p. 15)

> "In these cases, a node's local speed was a poor guide to its value as a parent: the dips in Quant/030 and L2/001 and the lagging lines in L2/043 and L1/065 each became the base of 86–97% of later nodes. And a local score is a claim about our pods, not the site: on Quant/029, the score came from making the kernel smaller, not faster."

## Related work context in this chunk
**Covers:** §8 Related Work + Table 6 (chunk pp. 15–16)

| System | Search | Verification |
|---|---|---|
| ForgeKernel [2] (H100, B200, Ascend; three suites) | architect plans milestones, coder implements; accepted kernels seed the next run | tolerance tests; no delegation to the reference |
| Cursor × NVIDIA [4] (27 B200s; all 235 SOL-ExecBench) | one planner, many workers, shared markdown file | benchmark's SOL-violation check |
| Recursive [11] (B200; all 235 SOL-ExecBench) | long-horizon research threads, cross-task transfer | iterated hack detector; manual and AI review |
| KernelArc [12] (H100, B200; SOL subset) | strategy-specialized parallel agents, shared memory | deterministic benchmark guard |
| DuoDiscover [13] (GPU and TPU suites; all 235) | agent fleet hill-climbs proxy evaluators | proxy fidelity tests |
| JustGoal [5] (B200; 10 operators vs. libraries) | one goal-only agent | no looking at or copying the reference |
| Kevin-32B [14] (RL-trained; H100/H200) | parallel trajectories × serial refinement | zero reward for PyTorch use |

- Three suites: expert libraries, SOL-ExecBench FlashInfer-Bench and CANN-Bench. Kevin-32B uses KernelBench L1–2.
- Kernel benchmarks and integrity: KernelBench [15] and TritonBench [16] made LLM kernel generation measurable as speedup over a reference, and such speedups proved easy to inflate (reused reference memory [17]; METR filtered cheatable tasks [18]; hardened re-evaluation moves best KernelBench model from 1.43x to 0.88x [19]; standard checkers miss faults [20, 21]; hardcoding tested shapes [22]); SOL-ExecBench [7] scores against a speed-of-light bound from SOLAR [9] and rejected 14.5% of its own agent submissions as reward hacks.
- Fixed model vs training: one line trains kernel models with RL or fine-tuning [14, 24–30] mostly on KernelBench; the other keeps the model fixed and builds the loop around it [31–36], increasingly with explicit search state [1, 37, 38]; on Blackwell, results reaching expert libraries or top public boards come from the second line [1–4, 11–13].
- Harness knowledge: JustGoal finds goal-only agent beats open-source libraries on most operators with no consistent benefit from domain knowledge or fixed workflows [5]; FlashInfer contest report finds expert directions essential [10]; AKO keeps a person to redirect stalled searches [39].
- Archives/controllers/compute: program-evolution systems keep an archive and sample parents [40–44]; strong results often descend from weaker intermediates [37, 45–47]; diverse tree search helps escape local optima [48]; adopted ideas include Darwin Gödel Machine archive sampling [44] (one archive per problem), Hyperagents LLM meta agent [49], ForgeKernel new-root-as-new-design [2].

## Limitations and conclusion fragment in this chunk
**Covers:** §9 fragment (chunk p. 16)

- Fixed model with official scores kept out of search went from PyTorch definitions to a site-correct kernel for all 235 problems.
- Throughput rose 3.6x when one warm restart took builds out of the GPU lock, pointing to reliable-measurement rate (not agent count) as the scale limit; agent-count variation not yet tested (§5.1).
- LLM controller beat a coded tree on 35 of 38 paired problems at equal wall time by making 2.4x as many correct attempts (§6.1).
- Not shown: correctness on all inputs, or transfer to other hardware or benchmarks.
