# TimeTravelContainer: A Live Forking Sandbox for Stateful Agent Exploration
Source: https://arxiv.org/abs/2611.32255
Kind: pdf
Fetched: 2026-11-29T15:42:35.100657+00:00
Tool: pdftotext
Research-Target: TimeTravelContainer: live forking sandbox for stateful agent exploration, NVlabs NVIDIA

                                               TimeTravelContainer: A Live Forking Sandbox
                                                      for Stateful Agent Exploration
                                                                 Zizheng Guo, Yanqing Zhang, Nathaniel Pinckney, Cunxi Yu, Brucek Khailany
                                                                                           NVIDIA Corporation
                                                                      {zizhengg,yanqingz,cunxiy,bkhailany}@nvidia.com


                                            Abstract—LLM agents that drive stateful tools (e.g., interac-    and quality, the sandbox that hosts the tool session must
                                         tive shells, design environments, simulation engines) frequently    support instant cloning, cheap branching, and transparent




arXiv:2611.32255v1 [cs.OS] 24 Nov 2026
                                         need to clone, backtrack, and parallelize live sessions to          isolation.
                                         support exploration. However, cloning a live session today
                                         requires serializing the tool’s in-memory state to disk or             Today’s agent harnesses do not support this well. Cloning
                                         relaunching from scratch, both prohibitively slow for interactive   a tool session currently means either checkpointing the tool’s
                                         exploration. Existing agent sandboxes based on microVMs or          state to disk and restoring it, or relaunching the tool from
                                         kernel patches either serialize full guest memory to storage or     scratch on a saved snapshot. Existing agent sandboxes [6],
                                         require privileged deployment, limiting use on shared compute       [7] provide isolation but no mechanism for cloning a live
                                         farms, personal computers, and other restricted environments.
                                         We present TimeTravelContainer (TTC), a rootless container          session. MicroVM-based platforms [8], [9], [10] support
                                         runtime that live-forks an entire running container, including      VM snapshots but serialize the full guest memory image to
                                         processes, memory, filesystem, and network, with copy-on-           storage, which is impractical when tools maintain tens of gi-
                                         write (CoW) semantics. Because the bulk of a tool session’s         gabytes of resident RAM. Kernel-level approaches [11], [12]
                                         memory is typically read-only after the fork point, clones share    achieve faster forking but require custom kernel modules
                                         it automatically and only diverged pages consume additional
                                         memory. TTC requires no kernel modifications, hardware              or elevated privileges, making them impractical on shared
                                         virtualization, or root privileges, and runs on all major plat-     compute farms, personal laptops, and edge devices where
                                         forms including Linux, macOS (Apple Silicon), and Windows           installing a kernel module is either complex and insecure, or
                                         (WSL 2), making it deployable as a portable foundation for          may require weeks of IT approval if it is permitted at all.
                                         agent harnesses. We evaluate TTC on two agentic electronic          Since the sandbox will be invoked by autorun agents directly,
                                         design automation (EDA) flows as representative stateful-tool
                                         workloads: MAGE (Innovus) and EvoDRC (KLayout). TTC                 the additional exposure to external malicious attacks from
                                         achieves 84.1× environment cloning speedup, 31–72% memory           using non-standard kernel modules is also a concern. The
                                         reduction, and 1.7–9.4× end-to-end speedup, demonstrating           lack of live forking support forces agents to either explore
                                         that live forking removes a scaling barrier for agent-driven        sequentially, wasting the parallelism that would accelerate
                                         exploration of stateful tool environments. https://github.com/      search, or pay a steep latency and memory tax for each clone.
                                         NVlabs/TimeTravelContainer
                                                                                                                We present TimeTravelContainer (TTC), a rootless Linux
                                                                                                             container runtime with a live forking primitive. Built on
                                                               I. I NTRODUCTION
                                                                                                             gVisor’s [13] userspace kernel, TTC clones an entire running
                                            LLM agents are increasingly capable of driving complex,          container, including all processes, threads, memory, filesys-
                                         stateful tools through multi-round interaction. In software         tem, and internal network state, with copy-on-write (CoW)
                                         engineering, agents open editors and terminals, propose             semantics. Because all OS state is managed in userspace,
                                         code changes, run tests, and iterate based on feedback [1],         TTC implements container-level fork without kernel patches,
                                         [2]. In electronic design automation (EDA), agents drive            hardware virtualization, or root privileges, and can itself run
                                         interactive tool shells to optimize a circuit [3], [4], [5].        inside another sandbox. TTC runs natively on Linux, Apple
                                         Similar patterns arise in robotics simulation, database tuning,     Silicon Macs (via Hypervisor.framework), and Windows
                                         scientific computing, and anywhere an agent maintains a             (through WSL 2), making it a portable foundation for agent
                                         long-lived session with an interactive tool.                        harnesses across platforms—from cloud clusters to personal
                                            A key capability for such agents is stateful exploration: the    computers. A fork creates independent clones that share the
                                         ability to clone a live tool session, try alternative actions in    same causal prefix: tool state that predates the fork point
                                         parallel, and roll back to earlier states without losing work.      remains shared; only memory pages that a clone actually
                                         This maps directly to tree search, Monte Carlo rollouts,            modifies are allocated. This makes fork cost independent of
                                         and speculative execution whose effectiveness depends on            resident memory size and proportional only to the subsequent
                                         the cost of creating and managing alternative execution             divergence.
                                         states. For agents to achieve superhuman turnaround time               We evaluate TTC on two agentic EDA flows as repre-
sentative stateful-tool workloads. EDA is a stress test for           motivates a general-purpose live forking primitive for agent
live forking: tools maintain tens to hundreds of gigabytes            sandboxes.
of resident RAM dominated by read-only data structures,
run as proprietary binaries that cannot be modified, and              B. Agent Sandboxes and Live Forking
execute on shared compute farms where root access is typi-               Agent harnesses execute tool calls inside sandboxed envi-
cally unavailable. We integrate TTC into MAGE [4], which              ronments for isolation and reproducibility. Most sandboxes
drives Cadence Innovus for interactive macro placement, and           prioritize security, i.e. preventing the agent from escaping
EvoDRC [5], which uses KLayout for evolutionary design-               the host, instead of execution flexibility such as cloning
rule-violation repair. Our contributions are:                         and restoring live states. Docker [6] and OCI containers
1) A portable live-forking primitive for agent sandboxes.             provide filesystem and process isolation but no mechanism
    TTC provides in-memory CoW container forking as a                 for cloning a running container. SWE-agent [1] and Open-
    rootless, unprivileged runtime that requires no kernel            Hands [2] wrap agent sessions in Docker; forking requires
    modifications and runs on Linux, macOS, and Windows,              stopping, committing, and relaunching, which discards in-
    addressing a performance gap in current agent infrastruc-         memory state. E2B [7] provides cloud sandboxes with
    ture (Table I).                                                   filesystem snapshots that serialize state to disk without
2) Integration into two agentic circuit design flows.                 capturing live process memory.
    We show how TTC replaces file-based checkpoint-                      Virtualization approaches. A growing body of work
    ing in MAGE/Innovus and tool relaunching in Evo-                  targets execution-state flexibility. AgentENV [8], CubeSand-
    DRC/KLayout, enabling transparent cloning and parallel            box [9], and forkd [10] build on microVM virtualization
    exploration with no changes to the tools themselves.              (KVM/Firecracker) and support snapshotting or forking vir-
3) Systematic evaluation. On MAGE, TTC achieves 84.1×                 tual machines. However, their fork primitives serialize the
    speedup on environment cloning (86.5 s → 1.03 s) and              full guest memory image to storage: the VM state must be
    31–72% resident memory reduction across concurrent                written out and read back to create a clone. Stateful tools
    instances. On EvoDRC, TTC delivers 1.8–2.1× end-to-               routinely maintain gigabytes to tens of gigabytes of resident
    end speedup on the original small benchmarks and 8–               RAM which is dominated by read-only data (loaded models,
    9.4× on larger designs, demonstrating that live forking           parsed databases, cached indices) that need not be copied
    removes a scaling barrier that previously limited the scope       at all. This makes disk-based VM snapshots impractical
    of agent-driven exploration.                                      for the sub-second cloning that interactive agent exploration
                                                                      requires.
                     II. P RELIMINARY
                                                                         Kernel-level approaches. Recent OS research addresses
A. Stateful Exploration in Agent Workflows                            live forking directly. TClone [11] injects a kernel module
    LLM agents increasingly drive stateful, interactive tools         into Linux to enable cross-container copy-on-write (CoW)
across domains. In software engineering, agents open editors,         page-table sharing and extends CRIU [27] to reconstruct
terminals, and debuggers to propose patches, run tests, and           process trees across namespaces without serializing mem-
iterate on feedback [1], [2]. In electronic design automation         ory to disk, achieving 3.4× lower fork latency than stock
(EDA), agents have been applied across the chip design                CRIU. DeltaBox [12] proposes an incremental checkpoint
flow: RTL generation and repair [14], [15], [16], verification        abstraction and accelerates rollback by forking from a frozen
and testbench construction [17], [18], [19], logic synthesis          template process. Fork-Explore-Commit [28] introduces a
optimization [20], [21], [22], physical implementation [3],           FUSE-based CoW filesystem that gives each agent clone
[23], [24], design-rule violation repair [5], [25], and end-          an isolated workspace, though it operates at the filesystem
to-end ASIC flows [26]. Similar stateful interaction patterns         level and does not fork live process state. These kernel-
arise in robotics simulation, database administration, scien-         module or kernel-patching approaches achieve fast forking
tific computing, and any domain where an agent maintains              but require deploying a custom kernel or privileged module,
a long-lived session with an interactive tool.                        limiting applicability on shared compute clusters, managed
    A common pattern across these domains is stateful explo-          cloud environments, personal computers, and mobile or edge
ration: the agent opens an interactive tool session, proposes         devices where agents increasingly run.
incremental changes, evaluates feedback, and decides to                  Unix fork() and its limitations. The fork() system
proceed, backtrack, or clone into parallel alternatives. The          call [29] creates a child process sharing the parent’s address
effectiveness of this exploration is bounded by the cost of           space via CoW, making it nearly instantaneous regardless
managing alternative execution states. When backtracking              of memory size. However, fork() cannot directly clone a
requires a file-based checkpoint and relaunching the tool             complex application environment: it duplicates only the call-
from scratch, the agent either explores fewer alternatives or         ing thread, leaving all other threads terminated in the child;
pays a large wall-clock and memory penalty. This bottleneck           it does not preserve process IDs, parent–child relationships,



                                                                  2
 TABLE I: Comparison of agent execution environments.                    instance (the daemon) and page pool but each owns an
    Platform                Live fork In-mem Unmodified Unprivi-         independent kernel object graph with its own process tree,
                             support   CoW     kernel    leged           file descriptors, virtual filesystem, and network stack. The
    Docker [6]                  ✗            ✗               ✓   ✗       following subsections describe how TTC realizes live fork-
    SWE-agent [1]               ✗            ✗               ✓   ✗
    OpenHands [2]               ✗            ✗               ✓   ✗
                                                                         ing, copy-on-write resource sharing, lifecycle management,
    E2B [7]                     ✗            ✗               ✓   ✓       cross-platform portability, and cross-node scaling.
    AgentENV [8]                ✓            ✗               ✗   ✗
    CubeSandbox [9]             ✓            ✗               ✗   ✗       A. A Userspace Kernel as Portable Foundation
    forkd [10]                  ✓            ✗               ✗   ✗
    TClone [11]                 ✓            ✓               ✗   ✗          An agent harness must run in diverse environments: shared
    DeltaBox [12]               ✓            ✓               ✗   ✗       compute clusters, managed clouds, personal laptops, and
    FEC [28]                    ✓∗           ✗               ✓   ✓
    gVisor [13]                 ✗            ✗               ✓   ✓
                                                                         even inside other sandboxes. Requiring kernel modules,
    TTC (ours)                  ✓            ✓               ✓   ✓       hardware virtualization, or root privileges, as prior work
    ∗
        Filesystem-only; does not fork live process state.               does [11], [12], [8], limits deployment to environments
                                                                         where such modifications are permitted.
or session/group membership; and it does not replicate open                 TTC adopts gVisor’s userspace kernel [13] as its foun-
file descriptors pointing to container-local resources such as           dation. The gVisor’s userspace kernel (called Sentry) is a
internal sockets or pseudo-terminals. A multi-threaded tool              single unprivileged process that intercepts every system call
with background threads, IPC channels, and a multi-process               and page fault from guest applications and simulates the full
architecture will crash or deadlock if merely injected with a            Linux kernel interface: process management, virtual memory,
fork() call.                                                             filesystems, networking, and signals. Every guest process,
   CRIU (Checkpoint/Restore in Userspace) [27] solves                    whether a multi-threaded application server, a database, or an
the multi-process reconstruction problem by capturing the                EDA tool, sees a complete, unmodified Linux environment.
full state of a process tree, including threads, PIDs, file                 Because all OS state lives inside the Sentry’s address space
descriptors, signal handlers, and namespace membership.                  rather than in host kernel data structures, TTC can implement
However, it does so by serializing the entire memory                     container-level fork, pause, dehydration, and migration as
image to disk. Restoration requires elevated privileges                  operations on its own in-process data, without any kernel
(CAP_CHECKPOINT_RESTORE or CAP_SYS_ADMIN),                               cooperation. These operations are invisible to the guest
and the restored copy materializes every page independently,             application and require no co-design with it: the tool runs its
including the large read-only regions that could have been               unmodified binary and is unaware that its environment has
shared, with no CoW sharing with the original.                           been forked or migrated.
   gVisor and TTC. gVisor [13] reimplements the Linux
                                                                         B. Copy-on-Write Memory for Parallel Exploration
kernel interface entirely in userspace as a sandboxed process
(the “Sentry”), intercepting application system calls without               Parallel exploration means running multiple copies of
kernel modifications or hardware virtualization. Because the             the same tool. Naively, each copy materializes its own
Sentry manages all OS state including page tables, file                  full memory image. A single interactive session may use
descriptors, PIDs, and sockets in its own address space,                 gigabytes to tens of gigabytes of resident memory. Running
it can present to the guest processes a complete Linux                   four parallel branches would multiply this proportionally,
kernel while implementing its own layers of abstraction for              quickly exhausting node capacity.
security purposes. We found the abstraction power of gVisor                 In practice, most of that memory does not change across
to extend beyond sandbox security needs, and can serve                   branches: parsed data structures, loaded libraries, cached
as a general memory and OS resources virtualization layer.               indices, and tool state that predates the fork point are all read-
TimeTravelContainer (TTC) extends gVisor with exactly the                only. TTC exploits this by transparently sharing identical
primitives agents need: a container-level fork that clones               pages across branches.
the complete environment (processes, threads, filesystem,                   At fork time, TTC marks every memory page in the source
network, memory) with CoW semantics, without requiring                   branch as copy-on-write: logically writable, but mapped
kernel patches, KVM, or elevated privileges. The technical               read-only in hardware. When a branch first writes to a
details are elaborated in Section III. Table I compares TTC              shared page, the hardware MMU generates a page fault.
against existing platforms.                                              TTC intercepts the fault, allocates a fresh 4 KiB page, copies
                                                                         the original content, and remaps the new page as writable.
                    III. T IME T RAVEL C ONTAINER                        Subsequent reads and writes to that page are handled entirely
   Fig. 1 shows the architecture of TimeTravelContainer                  by the hardware MMU with no TTC involvement. The CoW
(TTC). A sandbox family groups all clones of one container               retirement cost is thus a one-time event per diverged page,
into Git-like branches. The branches share a single platform             and the steady-state memory overhead is proportional only



                                                                     3
                                                                                                     node 1       node 2
                                                        fork                                 remote fork


           Branch A (src)                           Branch B                     Branch C                                       Branch D
                    running                            paused                      running                                        running

                Guest                                 Guest                       Guest                                          Guest
              Applications                          Applications                Applications                                   Applications

          Userspace Kernel                      Userspace Kernel           Userspace Kernel                                 Userspace Kernel
         TaskSet, VFS, netstack,                TaskSet, VFS, netstack,   TaskSet, VFS, netstack,                          TaskSet, VFS, netstack,
         FD table, signals, IPC…                FD table, signals, IPC…   FD table, signals, IPC…                          FD table, signals, IPC…

                                                                                                           On-demand
        Syscall /           Page map /                                    Dehydrate      Rehydrate         Page fetch
       Page fault         File operations

      TimeTravelContainer Daemon                                                                                        TTC Daemon (remote)

                                  Shared Page Pool                            CoW Filesystem
                                                                           shared read-only base,                        Shared
                                                                                                                                            CoW
          S         S    S       S      P   S      S     S      S     S      branch local writes,                         Page
                                                                                                                                        Filesystem
          S = shared (CoW) P = private                                        objects and trees             Network,      Pool
                                                                                                             Shared
                                                                                                            mounts

Fig. 1: TTC architecture. All branches share one userspace platform and a common page pool. Each branch maintains an
independent kernel (processes, VFS, network). Pages marked S are shared via CoW; pages marked P have diverged and are
branch-private. Operations shown: fork (instantaneous in-memory clone), pause (CPU release, memory resident), dehydrate
(private pages to disk), and remote fork (cross-node clone with on-demand page fetch).


to the pages that actually differ between branches, not to the                    D. Resource Management for Idle Branches
total resident size.
                                                                                     Container branches frequently become idle. A subagent
                                                                                  may finish its exploration, wait for LLM inference, or simply
C. Copy-on-Write Filesystem for Data Isolation                                    serve as a clean rollback point that the main agent preserves
   Stateful tool sessions often involve substantial on-disk                       in case subsequent attempts fail. These idle branches still
data: design files, model weights, database snapshots, inter-                     consume CPU time and memory if left running.
mediate results, and configuration. Agents and tools read and                        TTC provides two graduated mechanisms for releasing
write these files, and concurrent branches must not interfere                     resources:
with each other.                                                                     Pause stops all threads in the branch and releases CPU,
   In software engineering agent harnesses such as SWE-                           but keeps the branch’s memory resident. Resume is instan-
agent [1] and OpenHands [2], file isolation is typically                          taneous: the threads restart exactly where they stopped with
achieved via git worktree, which duplicates the entire                            no reloading. This is suitable for short idle periods such as
working tree. This approach has two limitations for general                       waiting for LLM inference.
stateful tools: it duplicates all files regardless of whether                        Dehydrate goes further: it writes the branch’s private
they will be modified, consuming substantial storage; and its                     pages to persistent storage and releases the corresponding
strength lies in ASCII text files tracked by Git, while many                      physical memory, allowing a branch to become completely
workloads predominantly use binary files or large artifacts                       cold. Two design decisions make dehydration practical:
that are not Git-friendly.                                                           First, rehydration is instant from the tool’s perspective.
   TTC instead presents each branch with a virtual CoW                            When a dehydrated branch is resumed, TTC starts its pro-
file tree. Every file operation is intercepted at the userspace                   cesses immediately before all memory pages have been
kernel level, where the Sentry already owns the entire filesys-                   loaded from disk. Pages that the process accesses are fetched
tem interface that guest processes interact with. Unmodified                      on demand with priority; all remaining pages are loaded
files are shared across branches by reference. When a branch                      asynchronously in the background. The tool resumes execu-
first writes to a file, TTC creates a branch-local copy (using                    tion on the first instruction after dehydration without waiting
host filesystem reflinks where available, or whole-file copy                      for a bulk restore.
otherwise) and redirects subsequent accesses to the local                            Second, dehydration preserves CoW relationships. Only
copy. This requires no FUSE module or kernel filesystem                           pages that are private to the dehydrated branch, i.e. pages
driver, because TTC already mediates all guest I/O.                               that have already diverged from other live branches, are



                                                                            4
saved. Shared pages remain in the page pool, referenced              memory image and fetches pages on demand: each 1 MiB
by the live branches that still need them. When the branch           memory chunk is retrieved from the source node or from
is later rehydrated, it re-establishes CoW references to the         shared storage (e.g., NFS or Lustre).
shared pages rather than materializing independent copies. A            The filesystem layer follows the same pattern. File objects
dehydrate–rehydrate cycle therefore does not inflate memory          from the shared base image are accessible through the shared
usage.                                                               storage mount. Branch-local file modifications are transferred
                                                                     lazily alongside memory chunks. This design means that the
E. Cross-Platform Portability                                        wall-clock cost of a remote fork is dominated by the pages
   Agent harnesses run in increasingly diverse settings: cloud       the target actually touches, not by the total resident size of
clusters, on-premises servers, developer laptops, and edge           the source branch.
devices. A live-forking primitive tied to a single OS or
architecture limits adoption.                                                       IV. E XPERIMENTAL R ESULTS
   TTC achieves cross-platform portability through its                  We evaluate TTC on two agentic electronic design au-
userspace kernel design. On Linux hosts (kernel ≥3.17),              tomation (EDA) flows as representative stateful-tool work-
TTC intercepts system calls via seccomp, without requiring           loads. EDA tools are a demanding test case for live forking:
hardware virtualization or nested virtualization at all. In          they maintain tens to hundreds of gigabytes of resident
environments where hardware virtualization is supported, an          RAM, run as proprietary binaries that cannot be instru-
optional KVM backend is also available for lower syscall             mented, and operate on shared compute farms where root
latency. On Apple Silicon Macs (macOS 15.0+), TTC uses               access is unavailable. We use MAGE [4], where an LLM
a native Hypervisor.framework backend: it runs itself as             agent drives Cadence Innovus for interactive macro place-
the guest-facing kernel inside the hypervisor, providing a           ment; and EvoDRC [5], where an evolutionary agent drives
full Linux environment without booting a Linux VM. On                KLayout for DRC violation repair. These two flows represent
Windows, TTC runs through WSL 2. In all cases, the same              different integration patterns: checkpoint/restore replacement
container images, fork semantics, and CLI interface are fully        (MAGE) and tool-relaunch elimination (EvoDRC).
supported.                                                              Experimental setup. All experiments ran on servers with
   TTC is an extensible platform in which users can add              dual Intel Xeon Platinum 8270 processors (2.70 GHz, 52
their own abstractions of physical hardware and define               physical cores) and 755 GiB RAM per node, running Rocky
their forking semantics. As built-in examples, TTC sup-              Linux 8.9 with kernel 6.1.62. Each tool operation used 8
ports in-container Vulkan and OpenGL graphics accelera-              worker threads, with aggregate concurrency capped at 52
tion and CUDA GPGPU on Linux, which allows booting                   threads per node. We used MAGE revision 27c3ed7 1
a forkable, graphics-accelerated Android [30] or running             with Cadence Innovus 23.37-s090 1, and EvoDRC revision
GPU-accelerated inference (e.g., llama.cpp with Vulkan and           69a138b 2 with KLayout 0.30.12. All experiments replay
CUDA backends) inside a forkable container. This extensi-            fixed tool workloads without invoking an LLM, so reported
bility lets TTC adapt to workloads that require specialized          times exclude LLM inference latency.
hardware, from EDA tools using compute accelerators to               A. Benchmarks
agents driving graphical applications.
   The special focus on portability enables TTC to serve                Table II summarizes the designs used in our experiments.
as a foundation for agent harnesses that must run across             The MAGE benchmarks (Ariane133 and BlackParrot) are
platforms: on shared EDA compute farms where root access             large-scale designs from the MAGE flow. The EvoDRC
is unavailable, on a researcher’s MacBook during develop-            benchmarks comprise seven small blocks (Block1–7) from
ment, or on edge devices collecting agent trajectories for           the DAC’26 DRC benchmark suite [31] and three larger
continuous training data.                                            designs (AES, Ibex, JPEG) that we adapted from ResizerA-
                                                                     gent [32].
F. Cross-Node Forking for Cluster-Scale Exploration
                                                                     B. MAGE: Cloning Speedup
   Stateful tools are resource-intensive, and production work-
                                                                       We compare two ways to create an independently usable
loads typically run on clusters of compute nodes. When
                                                                     copy of a prepared Innovus session. In the conventional
parallel exploration exceeds the memory or CPU capacity
                                                                     MAGE workflow, the agent saves an Innovus checkpoint
of a single node, branches must spill to other nodes.
                                                                     to disk, launches a new Innovus process, and restores the
   TTC supports remote fork: a branch on one node can be
                                                                     checkpoint; both saving and loading are I/O-bound and
forked to create a new branch on a different physical node,
                                                                     scale with the on-disk image size. With TTC, the agent
or an existing branch can be migrated between nodes, all
without interrupting the running processes. The target node            1 https://github.com/ABKGroup/MAGE

starts the new branch immediately with an initially empty              2 https://github.com/ASU-VDA-Lab/EvoDRC




                                                                 5
                TABLE II: Benchmark designs.                           TABLE IV: MAGE/Innovus: total resident memory (GB)
    Flow           Design          Tech.       Cells        Nets       across concurrent branches. “Saved” is the fraction of mem-
    MAGE           Ariane133     Nangate45   118 594     172 525
    MAGE           BlackParrot   Nangate45   719 401   1 354 154
                                                                       ory eliminated by CoW sharing.
    DAC26 DRC      Block1         ASAP7          143         120                 Branches Divergence step Ckpt TTC Saved
    DAC26 DRC      Block2         ASAP7           62          43                 Ariane133 (single instance: 5.0 GB)
    DAC26 DRC      Block3         ASAP7           76          62                     2      Ready                 9.1  5.8 37%
    DAC26 DRC      Block4         ASAP7          107          81                            Conn. + DRC           9.6  6.5 33%
    DAC26 DRC      Block5         ASAP7           47          28                            3× edit+rpt           9.9  6.8 31%
    DAC26 DRC      Block6         ASAP7          155         101                     6      Ready               25.1   7.5 70%
    DAC26 DRC      Block7         ASAP7          574         410                            Conn. + DRC         27.7 12.3 56%
    ResizerAgent   AES            ASAP7       31 163      18 612                            3× edit+rpt         27.9 12.2 56%
    ResizerAgent   Ibex           ASAP7       32 705      23 029                 BlackParrot (single instance: 8.8 GB)
    ResizerAgent   JPEG           ASAP7       75 803      61 925                     2      Ready               17.1 10.6 38%
                                                                                            Conn. + DRC         19.0 14.4 24%
                                                                                            3× edit+rpt         20.5 15.5 24%
 TABLE III: MAGE/Innovus: cloning latency comparison.                                6      Ready               50.1 14.0 72%
       Design      Save Load Total TTC fork Speed-                                          Conn. + DRC         59.7 36.1 40%
                    (s)  (s)   (s)    (s)     up                                            3× edit+rpt         62.4 40.9 34%
       Ariane133   11.4 75.1 86.5    1.03   84.1×
       BlackParrot 22.3 163.4 185.7  3.01   61.8×
                                                                       but only 40.9 GB under TTC after full divergence, a 34%
                                                                       reduction.
instead forks the running container, preserving the initialized
Innovus process and sharing its memory via copy-on-write.                 These results confirm that CoW sharing is effective for
Both paths complete after an equivalent readiness query                EDA workloads: the bulk of resident memory consists of
succeeds; we measure the total time from initiating the clone          read-only data structures (the netlist, libraries, and routing
to readiness. These results isolate the cloning primitive and          databases that predate the fork point), and only the incremen-
do not include the MAGE agent’s end-to-end runtime, which              tal modifications made by each branch consume additional
is currently dominated by Innovus routing.                             memory.
   Table III reports the results. On Ariane133, TTC reduces            D. EvoDRC: End-to-End Tool Call Speedup
cloning latency from 86.5 s to 1.03 s, an 84.1× speedup.
On the larger BlackParrot design (719 K cells), check-                    In the conventional EvoDRC path, each candidate evalu-
point/restore takes 185.7 s; TTC fork completes in 3.0 s, a            ation prepares a Python layout context and launches a fresh
61.8× speedup. TTC’s fork cost is dominated by metadata                KLayout process for DRC checking. With TTC, we prepare
serialization and is largely independent of resident memory            the context and a persistent KLayout process once, then
size. After forking, each child independently performs con-            fork this environment for each candidate evaluation. Each
nectivity checks, DRC runs, and three edit-and-timing-report           child inherits the fully initialized state while its modifications
cycles to verify correct isolated operation and to measure             remain isolated from the parent; candidate rendering and
memory divergence under realistic workloads (Table IV).                layout loading remain part of the per-child evaluation. We
                                                                       verified that geometry, DRC reports, and repair verdicts
                                                                       match between the two paths.
C. MAGE: Memory Reduction
                                                                          Table V reports end-to-end runtime under two settings: a
   Table IV reports the total resident memory when run-                single evolutionary call (one generation of mutations) and
ning multiple concurrent Innovus branches. In the check-               10 consecutive calls (a full repair campaign).
point/restore baseline, each branch materializes an indepen-              On the small blocks (Block1–7), TTC delivers 1.8–2.3×
dent memory image, so total memory scales linearly with                speedup per call. These blocks have modest KLayout startup
the number of branches. With TTC, branches share read-only             cost, so the absolute time saved per fork is small, but
pages via copy-on-write: only pages that a branch actually             the relative improvement is consistent. With 10 calls the
modifies are duplicated.                                               speedups are similar (1.8–2.1×), confirming that the per-
   With 2 branches on Ariane133, TTC reduces memory                    round savings compound linearly.
by 37% immediately after forking (“Ready”). After the                     The advantage becomes dramatic on larger designs. On
branches diverge through connectivity checks, DRC runs,                AES (31 K cells), TTC achieves 31.9× speedup on a single
and edit–timing-report cycles, TTC still saves 31% because             call and 8.0× over 10 calls. On Ibex and JPEG, the single-
most of the memory (netlist graph, libraries, and technology           call speedups reach 103× and 173×, respectively. These
data) remains shared. With 6 branches the savings are more             designs have large layout databases that make KLayout
pronounced: 70% at fork time, and 56% after divergence.                relaunching extremely expensive; TTC’s live fork bypasses
The same trend holds on the larger BlackParrot design, where           this cost entirely. The 10-call speedups (9.7× and 9.4×) are
6 branches would require 62.4 GB under checkpoint/restore              lower in ratio because they include the one-time initialization



                                                                   6
TABLE V: EvoDRC/KLayout: end-to-end tool-call runtime                here: large read-mostly memory footprints, expensive tool
comparison.                                                          initialization, and the need for isolated parallel exploration,
                   Single call          10 calls                     are shared by many stateful agent workloads. Database
       Design Orig. TTC Speedup Orig. TTC Speedup                    agents that explore query plans or schema migrations on
                 (s)  (s)     ×      (s)   (s)  ×
       Block1 18.3 10.0      1.8    185 104    1.8
                                                                     multi-gigabyte databases face the same clone-or-relaunch
       Block2 13.5 7.1       1.9    136    72  1.9                   dilemma. Robotics simulation agents that evaluate action
       Block3 14.6 7.7       1.9    168    80  2.1                   sequences in physics engines would benefit from forking a
       Block4 16.9 9.1       1.9    169    92  1.8
       Block5 13.1 6.6       2.0    135    68  2.0
                                                                     simulator mid-episode rather than replaying from the initial
       Block6 18.9 10.6      1.8    191 112    1.7                   state. Software engineering agents already use file-level
       Block7 64.4 27.6      2.3    652 310    2.1                   isolation (git worktree), but forking the entire environment
       AES    1 318 41.3    31.9 13 823 1 725  8.0
       Ibex   3 088 29.8   103.5 30 879 3 179  9.7
                                                                     with running servers, databases, and build caches, would
       JPEG 8 527 49.3     173.0 85 273 9 032  9.4                   enable richer exploration. TTC’s CoW fork is tool-agnostic:
                                                                     it operates below the application layer, requires no instru-
                                                                     mentation or co-design with the guest tool, and its benefits
costs in the beginning of sessions to demonstrate end-to-end
                                                                     scale with the fraction of memory that remains shared
speed-up, but the absolute time savings remain substantial:
                                                                     across branches. Moreover, TTC’s cross-platform portability
JPEG drops from 23.7 hours to 2.5 hours.
                                                                     (Linux, macOS, Windows) and rootless deployment mean
   These results demonstrate that TTC removes a scaling              that these benefits are accessible on personal computers and
barrier in agent-driven exploration. On small designs where          edge devices, opening the possibility of collecting branched
the tool’s startup cost is modest, TTC provides a steady             agent trajectories across diverse real-world tasks for training
∼2× improvement. The savings are significant for larger              continuously improving agentic models.
designs, turning what would be multi-day runs into sub-hour
experiments and making iterative agent exploration practical                                  V. C ONCLUSION
on these cases for the first time.
                                                                        We presented TimeTravelContainer (TTC), a rootless,
E. Discussion                                                        unprivileged container runtime that live-forks running tool
                                                                     sessions with copy-on-write semantics. TTC requires no ker-
   The MAGE and EvoDRC results demonstrate complemen-
                                                                     nel modifications, hardware virtualization, or root privileges,
tary aspects of TTC’s value.
                                                                     runs on all major platforms, making it a portable foundation
   Cloning cost. MAGE shows that TTC reduces per-clone
                                                                     for agent harnesses across platforms.
latency by 61–84× compared to Innovus checkpoint/restore.
                                                                        Evaluated on two agentic EDA flows as representa-
This speedup is the building block for any agent strategy that
                                                                     tive stateful-tool workloads, TTC achieves 84.1× cloning
branches: tree search, Monte Carlo rollouts, or speculative
                                                                     speedup over Innovus checkpoint/restore, 31–72% memory
exploration. Although MAGE’s current end-to-end runtime
                                                                     reduction across concurrent branches, and up to 9.4× end-
is dominated by Innovus routing (minutes per route), the
                                                                     to-end speedup, demonstrating that live forking removes a
cloning speedup becomes decisive as agents move toward
                                                                     fundamental scaling barrier for agent-driven exploration.
finer-grained exploration with shorter per-branch work.
                                                                        Beyond EDA, TTC enables a broader class of agent
   Memory efficiency. CoW sharing reduces resident mem-
                                                                     strategies that combine multi-round interaction with paral-
ory by 30–70% depending on the degree of divergence.
                                                                     lel exploration. Any domain where agents drive stateful,
This directly translates to higher branch parallelism on
                                                                     long-lived tool sessions: software engineering, database ad-
a fixed memory budget: on Ariane133 with 6 branches,
                                                                     ministration, robotics simulation, and scientific computing,
checkpoint/restore requires 25–28 GB while TTC fits in 7.5–
                                                                     can benefit from instant, memory-efficient forking. Because
12.2 GB, allowing either more branches or room for other
                                                                     TTC’s forking primitive is tool-agnostic and its deployment
workloads on the same node.
                                                                     is unprivileged, it extends to environments ranging from
   End-to-end impact. EvoDRC shows that when per-branch
                                                                     shared compute clusters to personal computers and edge
work is short relative to tool startup cost, TTC’s live fork
                                                                     devices, opening the possibility of collecting branched agent
delivers transformative end-to-end speedups. On larger de-
                                                                     trajectories across diverse real-world tasks for training con-
signs where KLayout loading dominates, TTC achieves 31–
                                                                     tinuously improving agentic models.
173× single-call speedup. TTC enables short per-branch
exploration on a heavy tool state at scale, which falls well                                     R EFERENCES
in the advantage of LLM agents that prefer rapid trials with
immediate feedback.                                                   [1] J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan,
                                                                          and O. Press, “SWE-agent: Agent-computer interfaces enable au-
   Generalizability beyond EDA. While our evaluation uses                 tomated software engineering,” in Advances in Neural Information
EDA tools, the properties that make live forking effective                Processing Systems (NeurIPS), 2024.




                                                                 7
 [2] X. Wang, B. Li, Y. Song, F. F. Xu, X. Tang, M. Zhuge, J. Pan, Y. Song,       [25] C.-C. Chang, C.-T. Ho, Y. Li, Y. Chen, and H. Ren, “DRC-Coder:
     B. Li, J. Singh, H. H. Tran, F. Li, R. Ma, M. Zheng, B. Qian, Y. Shao,            Automated DRC checker code generation using LLM autonomous
     N. Muennighoff, Y. Zhang, B. Hui, J. Lin, R. Brennan, H. Peng,                    agent,” in Proc. ACM/IEEE Int. Symp. Physical Design (ISPD), 2025,
     H. Ji, and G. Neubig, “OpenHands: An open platform for AI software                arXiv:2412.05311.
     developers as generalist agents,” arXiv preprint arXiv:2407.16741,           [26] A. Allam, Y. Mansour, and M. Shalan, “ASIC-agent: An autonomous
     2024.                                                                             multi-agent system for ASIC design with benchmark evaluation,” in
 [3] H. Wu, Z. He, X. Zhang, X. Yao, S. Zheng, H. Zheng, and B. Yu,                    IEEE International Conference on LLM-Aided Design (ICLAD), 2025,
     “ChatEDA: A large language model powered autonomous agent for                     arXiv:2508.15940.
     EDA,” IEEE Transactions on Computer-Aided Design of Integrated               [27] “CRIU: Checkpoint/restore in userspace,” https://criu.org.
     Circuits and Systems, 2024, arXiv:2308.10204.                                [28] C. Wang and Y. Zheng, “Fork, explore, commit: OS primitives
 [4] A. B. Kahng, S. Kundu, and B. Pramanik, “MAGE: Human-like                         for agentic exploration,” in AgenticOS Workshop at ASPLOS, 2026,
     macro placement via agentic multimodal reasoning,” arXiv preprint                 arXiv:2602.08199.
     arXiv:2607.18536, 2026.                                                      [29] A. Silberschatz, P. B. Galvin, and G. Gagne, Operating System
 [5] B.-Y. Wu, C.-T. Ho, H. Yang, B. Khailany, and V. A. Chhabria,                     Concepts, 10th ed. Wiley, 2018.
     “EvoDRC: A self-evolving agentic framework for automated DRC                 [30] “ReDroid: Gpu-accelerated Android containers on linux,” https://
     violation repair,” in Asia and South Pacific Design Automation Con-               github.com/remote-android/redroid-doc, 2024.
     ference (ASP-DAC), 2027, arXiv:2607.20019.                                   [31] B.-Y. Wu, C.-T. Ho, H. Yang, C.-C. Chang, A. Akkur, B. Khailany,
 [6] “Docker: Accelerated container application development,” https://                 and V. A. Chhabria, “Toward agentic solution for DRC challenges
     www.docker.com.                                                                   in digital VLSI design,” in Design Automation Conference (DAC),
 [7] “E2B,” https://e2b.dev, 2024.                                                     Special Research Session, 2026.
 [8] “AgentENV,” https://github.com/kvcache-ai/AgentENV, 2026.                    [32] V. A. Chhabria, A. Dey, A. B. Kahng, I. Savidis, P. Shrestha, and B.-Y.
 [9] “CubeSandbox,”          https://github.com/TencentCloud/CubeSandbox,              Wu, “ResizerAgent: Agentic strategy selection for timing optimization
     2025.                                                                             in OpenROAD resizer,” in Machine Learning for CAD (MLCAD),
                                                                                       2026.
[10] “forkd,” https://github.com/deeplethe/forkd, 2025.
[11] Y. Huang, V. Srivatsa, A. Asch, H. T. Patwa, and Y. Zhang, “TClone:
     Low-latency forking of live GUI environments for computer-use
     agents,” arXiv preprint arXiv:2605.17320, 2026.
[12] Y. Dong, J. He, S. Liu, Y. Hou, D. Du, Z. Xu, S. Yu, B. Yang, Y. Xia,
     and H. Chen, “DeltaBox: Scaling stateful AI agents with millisecond-
     level sandbox checkpoint/rollback,” arXiv preprint arXiv:2605.22781,
     2026.
[13] Google LLC, “gVisor,” https://gvisor.dev, 2018.
[14] C.-T. Ho, H. Ren, and B. Khailany, “VerilogCoder: Autonomous
     Verilog coding agents with graph-based planning and AST-based
     waveform tracing tool,” in AAAI Conference on Artificial Intelligence,
     2025, arXiv:2408.08927.
[15] S. Thakur, J. Blocklove, H. Pearce, B. Tan, S. Garg, and R. Karri,
     “AutoChip: Automating HDL generation using LLM feedback,” arXiv
     preprint arXiv:2311.04887, 2023.
[16] Y.-D. Tsai, M. Liu, and H. Ren, “RTLFixer: Automatically fixing
     RTL syntax errors with large language models,” in Design Automation
     Conference (DAC), 2024, arXiv:2311.16543.
[17] R. Qiu, G. L. Zhang, R. Drechsler, U. Schlichtmann, and B. Li,
     “AutoBench: Automatic testbench generation and evaluation using
     LLMs for HDL design,” in Machine Learning for CAD (MLCAD),
     2024, arXiv:2407.03891.
[18] ——, “CorrectBench: Automatic testbench generation with functional
     self-correction using LLMs for HDL design,” in Design, Automation
     and Test in Europe (DATE), 2025, arXiv:2411.08510.
[19] W. Fang, M. Li, M. Li, Z. Yan, S. Liu, H. Zhang, and Z. Xie, “As-
     sertLLM: Generating and evaluating hardware verification assertions
     from design specifications via multi-LLMs,” in Asia and South Pacific
     Design Automation Conference (ASP-DAC), 2025, arXiv:2402.00386.
[20] A. Hosny, S. Hashemi, M. Shalan, and S. Reda, “DRiLLS: Deep
     reinforcement learning for logic synthesis,” in Asia and South Pacific
     Design Automation Conference (ASP-DAC), 2020.
[21] A. Grosnit, C. Malherbe, R. Tutunov, X. Wan, J. Wang, and H. Bou
     Ammar, “BOiLS: Bayesian optimisation for logic synthesis,” in De-
     sign, Automation and Test in Europe (DATE), 2022, arXiv:2111.06178.
[22] X. Yao, Y. Wang, X. Li, Y. Lian, R. Chen, L. Chen, M. Yuan, H. Xu,
     and B. Yu, “RTLRewriter: Methodologies for large models aided
     RTL code optimization,” in IEEE/ACM International Conference on
     Computer-Aided Design (ICCAD), 2024, arXiv:2409.11414.
[23] A. Ghose, A. B. Kahng, S. Kundu, and Z. Wang, “ORFS-agent: Tool-
     using agents for chip design optimization,” in Machine Learning for
     CAD (MLCAD), 2025, arXiv:2506.08332.
[24] H. Wu, H. Zheng, Z. He, and B. Yu, “Divergent thoughts toward
     one goal: LLM-based multi-agent collaboration system for electronic
     design automation,” arXiv preprint arXiv:2502.10857, 2025.




                                                                              8

