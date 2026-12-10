> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparison of Agent Sandboxes (TABLE I)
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
---
## TABLE I: Comparison of agent execution environments
**Covers:** Section II TABLE I rows plus footnote

| Platform | Live fork support | In-mem CoW | Unmodified kernel | Unprivileged |
|---|---|---|---|---|
| Docker [6] | ✗ | ✗ | ✓ | ✗ |
| SWE-agent [1] | ✗ | ✗ | ✓ | ✗ |
| OpenHands [2] | ✗ | ✗ | ✓ | ✗ |
| E2B [7] | ✗ | ✗ | ✓ | ✓ |
| AgentENV [8] | ✓ | ✗ | ✗ | ✗ |
| CubeSandbox [9] | ✓ | ✗ | ✗ | ✗ |
| forkd [10] | ✓ | ✗ | ✗ | ✗ |
| TClone [11] | ✓ | ✓ | ✗ | ✗ |
| DeltaBox [12] | ✓ | ✓ | ✗ | ✗ |
| FEC [28] | ✓∗ | ✗ | ✓ | ✓ |
| gVisor [13] | ✗ | ✗ | ✓ | ✓ |
| TTC (ours) | ✓ | ✓ | ✓ | ✓ |

> Verbatim footnote: "∗ Filesystem-only; does not fork live process state."

## Why plain fork and CRIU fall short
**Covers:** Section II text on fork() injection and CRIU [27]

- Injecting a `fork()` call does not copy open file descriptors pointing to container-local resources such as internal sockets or pseudo-terminals.
- Quote idea (paraphrased closely): a multi-threaded tool with background threads, IPC channels, and multi-process architecture "will crash or deadlock if merely injected with a fork() call."
- CRIU solves the multi-process rebuild problem by saving full state: threads, PIDs, file descriptors, signal handlers, namespace membership.
- CRIU's costs per chunk: (1) writes the entire memory image to disk, (2) restore needs elevated privileges (`CAP_CHECKPOINT_RESTORE` or `CAP_SYS_ADMIN`), (3) the restored copy gets every page as its own copy, including large read-only areas that could have been shared — no CoW sharing with the original.

## TTC foundation: userspace kernel (gVisor Sentry)
**Covers:** Section III.A — A Userspace Kernel as Portable Foundation

- Agent tools must run in many places: shared clusters, managed clouds, laptops, even inside other sandboxes — needing kernel modules, hardware virtualization, or root (as in [8], [11], [12]) limits where they can run.
- TTC uses gVisor's userspace kernel ("Sentry") as its base: a single unprivileged process that catches every system call and page fault from guest programs and copies the full Linux interface — process management, virtual memory, filesystems, networking, signals.
- Every guest process — "whether a multi-threaded application server, a database, or an EDA tool, sees a complete, unmodified Linux environment."
- Because all OS state lives in Sentry's own memory (not in host kernel tables), TTC can do container-level fork, pause, dehydration, and migration as operations on its own in-memory data, with no kernel help.
- These operations are invisible to the guest: the tool runs its normal unmodified binary and never knows it was forked or moved.
- Sandbox family model: all clones of one container form Git-like branches that "share a single platform instance (the daemon) and page pool but each owns an independent kernel object graph with its own process tree, file descriptors, virtual filesystem, and network stack."

## CoW idea: share what does not change
**Covers:** Section III.B — Copy-on-Write Memory for Parallel Exploration (chunk portion)

- Running copies the simple way means each copy holds its own full memory image; one interactive session may use "gigabytes to tens of gigabytes," so four parallel branches would multiply that size and "quickly exhaust node capacity."
- Most of that memory is the same across branches: parsed data structures, loaded libraries, cached indices, and tool state from before the fork are all read-only in practice, so TTC shares identical pages across branches.
- Fork-time mechanism: TTC marks every memory page in the source branch as copy-on-write — logically writable but mapped read-only in hardware.
- On first write to a shared page, the hardware MMU raises a page fault; TTC catches it, allocates a fresh 4 KiB page, copies the old content, and re-maps the new page as writable.
- After that, later reads/writes to that page are handled by the hardware MMU alone with no TTC work; the extra cost happens only once per changed page.
