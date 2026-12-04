> [[index|Wiki]] | [[summary|Summary]]

# TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration — Digest

## 1. [[wiki/01-overview-live-forking-sandbox|Overview: TimeTravelContainer, a live-forking sandbox]]

**In one sentence:** This chunk contains only the paper title, author list, and the start of the abstract, and is cut off mid-sentence, so the full argument cannot be recovered from this chunk alone.

## Key points

- The paper title in this chunk is "TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration".
- The listed authors are Zizheng Guo, Yanqing Zhang, Nathaniel Pinckney, Cunxi Yu, and Brucek Khailany.
- The listed affiliation is NVIDIA Corporation.
- The chunk names stateful tools as examples: interactive shells, design environments, and simulation engines.
- The partial abstract states that LLM agents driving such stateful tools frequently do something (text cut off here).
- The partial abstract states that the sandbox hosting the tool session must support instant cloning, cheap branching, and transparent (text cut off here).
- Note: the chunk file ends mid-sentence at "transparent" and contains no further claims, numbers, tables, or mechanisms.

## 2. [[wiki/02-problem-cloning-stateful-sessions|The problem: cloning live stateful tool sessions is too slow]]

**In one sentence:** Agents need to clone, backtrack, and parallelize live stateful tool sessions for exploration, but today's options — serializing state to disk or relaunching from scratch, disk-based microVM snapshots, or privileged kernel modules — are too slow, memory-hungry, or undeployable on shared machines.

## Key points

- Stateful exploration means cloning a live tool session, trying alternatives in parallel, and rolling back without losing work — the primitive behind tree search, Monte Carlo rollouts, and speculative execution.
- Cloning a live session today requires either serializing in-memory state to disk or relaunching from scratch, both described as prohibitively slow for interactive exploration.
- MicroVM-based platforms (AgentENV, CubeSandbox, forkd) support VM snapshots but serialize the full guest memory image to storage, impractical when tools hold tens of gigabytes of resident RAM.
- Kernel-level approaches (TClone achieves 3.4× lower fork latency than stock CRIU; DeltaBox forks from a frozen template) are faster but require custom kernel modules or elevated privileges, impractical on shared farms, laptops, and edge devices.
- Plain Docker/OCI containers and harnesses (SWE-agent, OpenHands, E2B) provide isolation or filesystem snapshots but no mechanism for cloning a live container including running process memory.
- The paper's headline claim for the fix (TTC): 84.1× environment cloning speedup, 31–72% memory reduction, and 1.7–9.4× end-to-end speedup on agentic EDA flows.
- Unix `fork()` is near-instantaneous via copy-on-write regardless of memory size, but cannot directly clone a complex app environment: it duplicates only the calling thread and does not preserve PIDs or parent–child relationships (text truncates here).

## 3. [[wiki/03-design-comparison-of-agent-sandboxes|Comparison of Agent Sandboxes (TABLE I)]]

**In one sentence:** TABLE I shows only TTC has all four properties at once — live fork, in-memory CoW, unmodified kernel, and unprivileged operation — while Docker-like, CRIU-based, and prior forking sandboxes each miss at least one.

## Key points

- TABLE I compares 12 platforms on 4 columns: Live fork support, In-mem CoW, Unmodified kernel, Unprivileged — only TTC (ours) scores ✓ on all four.
- Docker, SWE-agent, OpenHands, E2B, and gVisor all score ✗ on live fork and ✗ on in-mem CoW; E2B and gVisor run unprivileged, the others do not.
- AgentENV, CubeSandbox, and forkd support live fork (✓) but lack in-mem CoW (✗) and need modified kernels / privileges (✗, ✗).
- TClone and DeltaBox support live fork plus in-mem CoW (✓, ✓) but still need kernel changes and privileges (✗, ✗).
- FEC is marked ✓∗ on live fork, but the ∗ footnote says "Filesystem-only; does not fork live process state" — so it is not a full live-process fork.
- Plain `fork()` injection is not enough: it does not copy open file descriptors to container-local resources such as internal sockets or pseudo-terminals, and a multi-threaded tool with background threads, IPC, and multi-process structure can crash or deadlock.
- CRIU captures the full process tree (threads, PIDs, file descriptors, signal handlers, namespace membership) but serializes the whole memory image to disk, needs `CAP_CHECKPOINT_RESTORE` or `CAP_SYS_ADMIN` to restore, and gives the copy its own full set of pages with no CoW sharing.
- TTC builds on gVisor's userspace kernel (Sentry): one unprivileged process that catches every system call and page fault and pretends to be the full Linux system, so fork/pause/dehydration/migration become simple in-memory operations with no kernel help and no changes to the tool's binary.

## 4. [[wiki/04-implementation-cow-memory-filesystem-network|Implementation: CoW Memory, Filesystem, and Resource Management]]

**In one sentence:** TTC forks cheaply by sharing unmodified memory pages and files across branches and only paying for pages and files that actually differ, with pause/dehydrate for idle branches plus portable and cross-node forking.

## Key points

- Memory cost follows diverged pages only: shared pages stay in a shared page pool by reference, not per-branch copies.
- CoW filesystem isolates branches by sharing unmodified files by reference and creating a branch-local copy only on first write, using host reflinks where available or whole-file copy otherwise.
- No FUSE module or kernel filesystem driver is needed because TTC's userspace kernel (Sentry) already mediates all guest I/O.
- Pause releases CPU but keeps memory resident with instantaneous resume, suited to short idles such as waiting for LLM inference; Dehydrate writes private pages to storage and releases physical memory for fully cold branches.
- Dehydrate preserves CoW relationships by saving only private (already diverged) pages, so a dehydrate–rehydrate cycle does not inflate memory usage.
- Rehydration starts processes immediately with on-demand page fetch plus background loading, so execution resumes without waiting for bulk restore.
- TTC is portable via userspace-kernel backends: Linux seccomp (kernel ≥3.17), optional KVM, Apple Silicon Hypervisor.framework (macOS 15.0+), and Windows via WSL 2, with in-container Vulkan/OpenGL and CUDA examples.
- Remote fork/migration moves branches across cluster nodes with lazy transfer in 1 MiB memory chunks plus lazy file deltas, so wall-clock cost follows touched pages, not total resident size.

## 5. [[wiki/05-evaluation-benchmark-designs-mage|Evaluation Benchmark Designs and MAGE/Innovus Results]]

**In one sentence:** The chunk defines the TABLE II benchmark suite (MAGE, DAC26 DRC, and ResizerAgent designs) and reports MAGE/Innovus cloning speedups of 84.1×/61.8× and CoW memory savings up to 70–72% at fork time.

## Key points

- TABLE II spans 12 designs: MAGE Ariane133 (118,594 cells / 172,525 nets) and BlackParrot (719,401 cells / 1,354,154 nets) on Nangate45, seven DAC26 DRC blocks on ASAP7 (47–574 cells), and ResizerAgent AES/Ibex/JPEG on ASAP7 (31K–76K cells).
- On Ariane133, TTC fork reduces cloning latency from 86.5 s (11.4 s save + 75.1 s load) to 1.03 s, an 84.1× speedup; on BlackParrot from 185.7 s (22.3 s + 163.4 s) to 3.01 s, a 61.8× speedup.
- TTC fork cost is dominated by metadata serialization and is largely independent of resident memory size, versus checkpoint/restore that must save and reload the full image.
- After forking, each child independently performs connectivity checks, DRC runs, and three edit-and-timing-report cycles to verify isolated operation and measure divergence.
- With 6 branches on Ariane133, TTC saves 70% of memory at fork time (25.1 GB → 7.5 GB) and still 56% after divergence (27.9 GB → 12.2 GB); on BlackParrot 6 branches save 72% at fork (50.1 GB → 14.0 GB) and 34% after full divergence (62.4 GB → 40.9 GB).
- Memory savings come from copy-on-write sharing of read-only pages — netlist graph, libraries, technology data, and routing databases that predate the fork — with only incrementally modified pages consuming extra memory.
- In EvoDRC, TTC prepares the Python layout context and a persistent KLayout process once then forks per candidate, versus launching a fresh KLayout per candidate, with geometry, DRC reports, and repair verdicts verified to match.

## 6. [[wiki/06-results-evodrc-klayout-end-to-end|EvoDRC/KLayout: end-to-end tool-call results (TABLE V)]]

**In one sentence:** On the EvoDRC/KLayout flow, TTC's live fork gives ~1.7–2.3× end-to-end speedup on small blocks but 31–173× single-call and 8.0–9.7× ten-call speedups on large designs, turning multi-day runs into sub-hour experiments.

## Key points

- Small blocks (Block1–Block7) get steady ~2× end-to-end gains: single-call speedups of 1.8–2.3× and 10-call speedups of 1.7–2.1×.
- Large designs are dominated by KLayout loading cost, so TTC's live fork gives 31.9× (AES), 103.5× (Ibex), and 173.0× (JPEG) single-call speedups.
- Over 10 calls the large-design speedups remain transformative: 8.0× (AES), 9.7× (Ibex), and 9.4× (JPEG).
- JPEG over 10 calls drops from 85,273 s (23.7 hours) to 9,032 s (2.5 hours), the largest absolute saving in the table.
- The chunk's conclusion: "These results demonstrate that TTC removes a scaling barrier in agent-driven exploration."
- When per-branch work is short relative to tool startup cost, TTC "enables short per-branch exploration on a heavy tool state at scale, which falls well in the advantage of LLM agents that prefer rapid trials with immediate feedback."
- On large cases the result makes "iterative agent exploration practical on these cases for the first time" by turning "multi-day runs into sub-hour experiments".

## 7. [[wiki/07-related-work-references|Related Work and References: Sandboxes, Stateful Agents, and EDA Agents]]

**In one sentence:** This chunk is the paper's reference list (refs [2]–[32] on p. 8), citing agent platforms, sandbox/container systems, stateful-agent forking work, and EDA/HDL agent baselines.

## Key points

- Cites generalist agent platforms OpenHands [2], ChatEDA [3], and divergent multi-agent EDA collaboration work [24].
- Cites EDA-specific agent frameworks: VerilogCoder [14], AutoChip [15], RTLFixer [16], AutoBench [17], CorrectBench [18], AssertLLM [19], and MAGE macro placement [4].
- Cites DRC/chip-optimization agent work: EvoDRC [5], DRC-Coder [25], ASIC-agent [26], Toward agentic solution for DRC challenges [31], ORFS-agent [23], and ResizerAgent [32].
- Cites sandbox/container substrates: Docker [6], E2B [7], AgentENV [8], CubeSandbox [9], gVisor [13], and ReDroid GPU-accelerated Android containers [30].
- Cites live-fork / checkpoint state work: forkd [10], TClone live GUI forking [11], DeltaBox millisecond checkpoint/rollback [12], CRIU [27], and Fork-explore-commit OS primitives [28].
- Cites logic-synthesis optimization baselines DRiLLS [20], BOiLS [21], and RTLRewriter [22], plus the Operating System Concepts textbook [29].

## The argument in five moves

1. Agents driving stateful tools need live session cloning for parallel exploration and rollback, but current cloning paths are too slow, memory-hungry, or undeployable.
2. No existing sandbox covers all four requirements at once — live fork, in-memory CoW, unmodified kernel, unprivileged operation — so TTC builds on gVisor's userspace kernel to get all four.
3. TTC shares unmodified memory pages and files across branches and pays only for diverged pages and files, with pause/dehydrate lifecycle management plus portable and cross-node forking.
4. On MAGE/Innovus, live fork cuts cloning latency 84.1×/61.8× and saves up to 70–72% of memory at fork time via CoW sharing of read-only EDA state.
5. On EvoDRC/KLayout, the same primitive delivers ~2× end-to-end gains on small blocks and 31–173× single-call speedups on large designs, turning multi-day runs into sub-hour experiments.
6. The work positions itself against agent platforms, sandbox/container substrates, live-fork/checkpoint systems, and EDA/HDL agent baselines in refs [2]–[32].
