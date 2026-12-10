[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implementation: CoW Memory, Filesystem, and Resource Management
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
---
## Copy-on-write filesystem for data isolation
**Covers:** Section C — stateful tool data and git-worktree limits; virtual CoW file tree

Stateful tool sessions involve on-disk data such as design files, model weights, database snapshots, intermediate results, and configuration; concurrent branches must not interfere.

Limits of git worktree (used in SWE-agent and OpenHands per chunk): duplicates the entire working tree, consuming storage even for files never modified, and is strongest on ASCII Git-tracked text while many workloads use binary files or large non-Git-friendly artifacts.

TTC mechanism:
- Each branch sees a virtual CoW file tree.
- Every file operation is intercepted at the userspace kernel level, where the Sentry owns the filesystem interface guest processes use.
- Unmodified files are shared across branches by reference.
- On first write, TTC creates a branch-local copy (host filesystem reflinks where available, whole-file copy otherwise) and redirects later accesses to the local copy.
- Requires no FUSE module or kernel filesystem driver because TTC already mediates all guest I/O.

## Resource management for idle branches
**Covers:** Section D — Pause vs Dehydrate; rehydration behavior

Idle branches arise when a subagent finishes, waits for LLM inference, or is kept as a clean rollback point; left running they still consume CPU and memory.

| Mechanism | What it releases | Resume behavior | Use |
|---|---|---|---|
| Pause | Stops all threads, releases CPU; keeps memory resident | Instantaneous; threads restart exactly where stopped, no reloading | Short idle, e.g. waiting for LLM inference |
| Dehydrate | Writes private pages to persistent storage and releases physical memory; branch becomes completely cold | Instant from tool's perspective: processes start before all pages load; touched pages fetched on demand with priority, rest loaded asynchronously in background | Long/cold idle |

Two design decisions make dehydration practical:
1. Instant rehydration: execution resumes on the first instruction after dehydration without waiting for bulk restore.
2. Preserved CoW relationships: only pages private to the dehydrated branch (already diverged from live branches) are saved; shared pages remain in the page pool referenced by live branches, and rehydration re-establishes CoW references instead of materializing independent copies — so the cycle does not inflate memory usage.

## Cross-platform portability
**Covers:** Section E — OS backends; extensible hardware abstractions

Agent harnesses run on cloud clusters, on-prem servers, laptops, and edge devices, so a single-OS/architecture forking primitive limits adoption.

| Host | TTC backend |
|---|---|
| Linux (kernel ≥3.17) | Syscall interception via seccomp, no hardware/nested virtualization required; optional KVM backend for lower syscall latency |
| Apple Silicon Macs (macos 15.0+) | Native Hypervisor.framework backend; runs TTC itself as guest-facing kernel, full Linux environment without booting a Linux VM |
| Windows | Via WSL 2 |

In all cases the same container images, fork semantics, and CLI are supported. TTC is extensible: users add hardware abstractions and forking semantics; built-ins include in-container Vulkan/OpenGL graphics acceleration and CUDA GPGPU on Linux, enabling forkable graphics-accelerated Android or GPU inference (e.g. llama.cpp with Vulkan and CUDA) inside forkable containers. Portability targets include shared EDA farms without root access, researcher MacBooks, and edge devices collecting trajectories.

## Cross-node forking for cluster-scale exploration
**Covers:** Section F — remote fork and migration

Production stateful-tool workloads run on clusters; when parallel exploration exceeds one node's memory/CPU, branches must spill over. TTC supports remote fork (branch on one node forked to a new branch on another node) and migration of existing branches, without interrupting running processes.

Target node starts the new branch immediately with an initially empty memory image and fetches pages on demand: each 1 MiB memory chunk comes from the source node or shared storage (e.g. NFS or Lustre). The filesystem layer matches: shared base-image file objects come via the shared storage mount, while branch-local modifications transfer lazily with memory chunks. Wall-clock cost is therefore dominated by pages the target actually touches, not total resident size of the source branch.

## Experimental setup (fragment in chunk)
**Covers:** Section IV intro and setup — EDA flows MAGE and EvoDRC

Evaluated on two agentic EDA flows as stateful-tool workloads: MAGE, where an LLM agent drives Cadence Innovus for interactive macro placement; and EvoDRC, where an evolutionary agent drives KLayout for DRC violation repair. They represent checkpoint/restore replacement (MAGE) and tool-relaunch elimination (EvoDRC). EDA tools are demanding: tens to hundreds of gigabytes of resident RAM, proprietary binaries that cannot be instrumented, shared farms without root access.

Setup numbers present in chunk: dual Intel Xeon Platinum 8270 (2.70 GHz, 52 physical cores), 755 GiB RAM per node, Rocky Linux 8.9 kernel 6.1.62; 8 worker threads per tool operation, aggregate concurrency capped at 52 threads per node; MAGE revision 27c3ed7 with Cadence Innovus 23.37-s090 1, EvoDRC revision 69a138b with KLayout 0.30.12; fixed tool workloads replayed without LLM calls, so times exclude LLM inference latency.
