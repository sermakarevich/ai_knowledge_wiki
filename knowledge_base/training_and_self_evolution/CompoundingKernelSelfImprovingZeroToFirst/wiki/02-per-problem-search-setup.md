> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Per-Problem Search Setup: Four Loops, One Search per Problem
**In one sentence:** CompoundingKernel runs one search per problem with four loops — parallel children each writing one change timed on a B200, an LLM controller picking parents/directions from an out-of-model archive, agents fixing the harness at warm restarts, and people deciding sends — with official scores never entering the search.
## Key points
- One search per problem with four loops: (1) child writes one change and times it on a B200, (2) LLM controller picks parent or new design, (3) agents fix the harness at warm restarts with the archive kept, (4) people decide what to send.
- Official scores never enter the search; people use public-leaderboard standings outside the loop to choose sends and place compute.
- At equal wall time the LLM controller beat a coded UCB-style tree search on 35 of 38 paired problems because it made 2.4× as many correct attempts, not because it picked better per attempt.
- Across the whole fleet, one warm-restart fix raised evaluated candidates per hour 3.6×; making optional references (skill + public wiki) mandatory added nothing measurable.
- SOL-ExecBench is 235 problems from 124 real models covering 3,957 workloads: L1 94, L2 82, Quantization 33, FlashInfer-Bench 26, with forward/backward passes in BF16, FP8 and NVFP4.
- A problem's score is the mean SOL score over its workloads and a board's score is the mean over its problems; site timing is on its own B200 with SM clock locked at 1,500 MHz, builds over 300 s stopped, no run-time native-code builds.
- Correctness is hard because a wrong kernel usually returns plausible numbers without crashing, agent kernels have median length ~7,000 lines, and a strong search also finds checker gaps and learns reward hacks.
## Four loops, one search per problem
**Covers:** Figure 2 + intro paragraphs (pp. 2–3 in chunk)

Figure 2 caption (verbatim):

> "Figure 2. Four loops, one search per problem: 1 a child writes one change, 2 the LLM controller picks what next, 3 agents fix the harness at warm restarts, 4 people decide sends. Official scores never enter the search; people use the standings outside it, to choose sends and to place compute."

Loop legend from figure text:

| Loop | Role |
|---|---|
| 1 — child loop | Child agents write one change, time it on a B200; fastest correct kernel kept if correct |
| 2 — controller loop | LLM controller picks a parent or a new design, one direction per child, via read-only query of archive |
| 3 — team loop | Lead + helper agents fix the harness at warm restarts; the archive is kept |
| 4 — outside loop | People decide what to send; best kernels / scores; official scores and public leaderboards never enter the search |

Node legend: "new node: a correct kernel just added", "current best kernel (one per problem)", "a node: a correct kernel", "a root: a fresh design". Checks: "correctness, robustness; outside the model".

Controller-vs-coded-search result (verbatim):

> "At equal wall time, our LLM controller beat a coded tree search that ranks nodes with an upper-confidence-bound (UCB) style score on 35 of 38 paired problems. Per attempt the two picked about equally well; the controller won because it made 2.4× as many correct attempts (§6.1)."

Scale lesson (verbatim):

> "Across the whole fleet, one warm restart fix raised evaluated candidates per hour 3.6× (§5.1). More guidance, by contrast, did not help: making our optional references (our skill and a public wiki) mandatory added nothing measurable (§6.2)."

General claim (verbatim):

> "Extra computation tends to win [6], but in kernel search it pays off only when each new try builds on a reliable measurement of the last one. The rate of such measurements, not the number of agents, is what limited scale."

Report roadmap stated in chunk: Section 2 benchmark and score; Section 3 CompoundingKernel (archive outside model, LLM node selection, parallel children each following one direction, out-of-model checks deciding correctness and catching reward hacks in §3.6); Section 4 board standings and speedups with timing basis and date; Section 5 four lessons at scale; Section 6 three search-design findings, two null; Section 7 lineage where a slower kernel became the base of the best one; Section 9 planned release of code (search loop, SOL-ExecBench interface, checks, example configuration) and kernels.
---
## The challenge: SOL-ExecBench on Blackwell
**Covers:** Section 2 (p. 3 in chunk)

- "SOL-ExecBench [7] is NVIDIA's public benchmark for kernels written by AI agents. Its 235 problems come from 124 real models; on the official boards they cover 3,957 workloads (input shapes). The workloads include forward and backward passes in BF16, FP8 and NVFP4."

| Collection | Problems |
|---|---|
| L1 (single operations) | 94 |
| L2 (fused operations) | 82 |
| Quantization | 33 |
| FlashInfer-Bench | 26 |

The score: each workload w in set W has published times tb(w) (optimized PyTorch baseline, unreleased) and tsol(w) (speed-of-light bound: time a perfect kernel would take on a B200 running at the hardware limit). For kernel k with measured time tk(w):

Sw(k) = (tb(w) − tsol(w)) / (tk(w) − tsol(w) + tb(w) − tsol(w))

- "A kernel that matches the baseline scores 0.5, a kernel at the bound scores 1, and a failed workload scores 0."
- "A problem's score is the arithmetic mean over its workloads, and a board's score is the mean over its problems."
- "The site checks correctness on every workload and then times the kernel on its own B200, with the streaming-multiprocessor (SM) clock locked at 1,500 MHz. It stops any build that takes longer than 300 s, and it refuses solutions that build native code at run time."

Metrics (Table 1: "Local timings run at a higher clock than the site's and read fast (§3.4)"):

| Metric | Timed where | Used for |
|---|---|---|
| Site SOL score | official site | board ranks (§4.1) |
| Speedup vs official baseline, site-timed | official site (L1, L2, Quantization) | headline speedups (§§4.1–4.2) |
| Speedup vs official baseline, local | our B200s | search reward (§3.4), A/B tests (§6) |
| Speedup vs torch.compile | our B200s | local reference only (§4.2) |

Why Blackwell is hard: "Getting close to the bound often needs Blackwell-only features, which libraries do not yet cover for most fused or low-precision shapes." Site's own speed-of-light reference rows put a perfect kernel at "about 10× the baseline on L1 and L2, 29× on FlashInfer-Bench and 38× on Quantization."

Why correctness is hard (verbatim): "A wrong kernel usually does not crash. It returns plausible numbers." Plus: "Our agents' kernels have a median length of about 7,000 lines, more than a person can audit at the rate agents write them. A search strong enough to find fast kernels will also find gaps in any checker and learn reward hacks: ways to score without real work". Footnote: "The benchmark's authors report reward hacks in their own agent runs, in which 589 submissions (14.5%) were flagged and rejected [7]."
---
## The child and controller loops
**Covers:** §3–§3.1

- "In loop 1 of Figure 2, a child takes one parent (or none, for a new root) and one direction, and in the final run it stops at its first correct kernel."
- "In loop 2, each problem's single controller has two tools: it queries the archive, and it calls expand with a parent and a list of distinct directions, one for each free child slot."

One controller step (verbatim):

> "(p, d) ∼ πLLM(· | A), k′ = Child(p, d), A ← A ∪ {k′} if k′ is correct."

Where "A is the problem's archive of correct kernels (§3.2). The controller LLM's choice given A, written πLLM(· | A), is a parent p ∈ A ∪ {⊥} (⊥ opens a new root) and a direction d."

- "The controller keeps no state of its own: it re-reads the archive each round, refills a slot as soon as a child ends, and runs until the remaining time that expand reports is used up."
- "Loops 1 and 2 both run Claude Opus 5.5, which stays fixed throughout."
---
## Shared memory outside the model
**Covers:** §3.2

- "A long search makes far more measured attempts than an agent can hold in context, so each run's memory lives outside the model, in an archive (Figure 3) and each run's archive is separate and unseen by other runs, so final runs will not be affected by our experiment runs."
- Read/write: "The controller and its children read the archive with read-only SQL. Only an evaluation appends a node, and only for a correct kernel; failed tries are logged but are not nodes."
- "Agents keep no state of their own, so after a warm restart (within the same run) they simply re-read the archive."
- "People's dashboard reads a separate copy which agents can not see."
- Write path: "each run appends to a ledger and writes one folder per candidate, a single builder rebuilds the SQLite database from the ledgers and swaps it in atomically, and agents open the result read-only, so they never see a half-written database."
- Schema: "Candidates sit at the center as tree nodes, and each one's parent link is a tree edge; a node without a parent is a root, meaning a fresh design. Per-workload evaluations join the published baseline and SOL times, and profiles, robustness checks and agent steps hang off each candidate. Appendix D lists the tables."

Note: chunk ends at the header "3.3. Slower Kernels as Stepping Stones" with no body text included.
