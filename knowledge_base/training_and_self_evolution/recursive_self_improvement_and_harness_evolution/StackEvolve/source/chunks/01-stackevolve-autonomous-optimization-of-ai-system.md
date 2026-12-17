# **StackEvolve: Autonomous Optimization of AI Systems with** **Coding Agents**

## **StackEvolve: Autonomous Optimization of AI Systems with** **Coding Agents**

**Haoyu Zheng** **[1,2,]** _[†]_ **, Zhengyu Chen** **[1,*]** **, Huaisheng Zhu** **[1]** **,**

**Teng Xiao** **[3]** **, Jingang Wang** **[1]** **, Wenqiao Zhang** **[2,*]**

1Meituan LongCat Team 2Zhejiang University 3Allen Institute for AI

![](../images/source-p1-1.png)

**(a) Training-Step Time in Campaign Snapshots**

**(b) Verified Speedups by Measurement Regime**

**5.95× [Paired]**

|Col1|2<br>1.65×<br>.53×<br>1× [W|.47× n<br>[200-<br>non-e<br>arm]|on-e<br>Step]<br>nv (1.<br>(1.04|nv (2.<br>40× s<br>× 5-s|
|---|---|---|---|---|
|<br>**1**<br>**1.2**|<br>**1**<br>**1.2**|<br>**1**<br>**1.2**|<br>**1**<br>**1.2**|<br>**1**<br>**1.2**|

1× 2× 3× 4× 5× 6×

**Speedup Ratio (Hollow = Whole-Step / 5-Suite Geomean)**

_Each row reports its exact measurement protocol._

**Frozen Baseline**

**(Tuned BF16)**

**verl 262k Learner**

**(BF16+MTP)**

**verl 262k Whole-Step**

**(Same-Window)**

**Mid-Run Drift**
**(BF16 + Sandbox)**

**Kernel & Sched.**

**(25 AI patches)**

**Full Evolved Stack**
**(+ MTP & MoE-FP8)**

|Act|Col2|929s|R|ollout 524s|Env 519s|Col7|
|---|---|---|---|---|---|---|
||||||||
|||**Sandbox**|**Sandbox**|** spike: 1,7**|** 37s (+235%**|**  )**|
|||**84**<br>**(2.**<br>**642s 3**<br>**(3.81×**|**84**<br>**(2.**<br>**642s 3**<br>**(3.81×**|**8s 2.34×**<br>**89× non-e**<br>** .09× step**<br>** non-env)**|**  step**<br>** nv)**|**  step**<br>** nv)**|
|||<br>|<br>|<br>|<br>|<br>|
||||||||
||||||||
||||||||

0 500 1,000 1,500 2,000

**9B Math 32k RL**
**(200-Step Full)**

**Slime 262k Whole-Step**

**(Rapid Transfer)**

**vLLM 8-GPU Serving**

**(Matched Topology)**

**2,179s 0.91× raw**
**(3.32× non-env)**

**Whole-Step Wall Time (s) — Cross-Time Snapshots (8-GPU, 262k RL)**

Actor update Rollout + transitions Frozen sandbox (uncontrolled)

Figure 1: **StackEvolve** **across** **distributed** **AI** **systems.** (a) Full-step wall time in campaign snapshots on
8-GPU 262k coding-agent RL ( `verl` ): sandbox drift (+235%) masked a 3 _._ 32 _×_ faster compute stack; separated
stage accounting tracks gains through kernel/scheduling patches (2 _._ 89 _×_ non-env) and multi-token prediction
(MTP) + selective MoE-FP8 (3 _._ 81 _×_ non-env, 3 _._ 09 _×_ step). (b) Verified speedups under each benchmark’s native

protocol across `verl`, 200-step math RL, `Slime`, and matched-topology `vLLM` serving.

†Work done during an internship at Meituan.
∗Corresponding authors.

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**1** **Introduction**

During one live 262k-context coding-agent reinforcement learning (RL) campaign on an 8-GPU cluster, our GPU
compute stack ran 3 _._ 32 _×_ faster than baseline while the training step took 9 _._ 7% longer because an unmodified
external container pool drifted by +235% across days (Figure 1a). That paradox captures why optimizing

distributed AI systems end to end is fundamentally different from synthesizing fast standalone kernels. Recent

coding-agent and evolutionary optimizers achieve impressive gains on isolated kernels and self-contained

benchmarks [1–3], where an inexpensive, deterministic oracle checks a fixed function in milliseconds. Live

distributed AI training and serving stacks have no such oracle [4, 5]: they tightly couple hybrid attention

and Mixture-of-Experts (MoE) kernels, distributed collectives, colocated train–rollout memory handoffs, and

shared external pools, so a candidate patch can change the effective work performed, alter numerical or

service behavior, or pass an isolated replay only to fail at the next distributed phase transition. This raises
a central systems question: _can_ _coding_ _agents_ _sustain_ _end-to-end_ _optimization_ _over_ _live_ _distributed_ _AI_ _stacks_
_without chasing cluster noise or introducing silent regressions?_

Operating autonomous optimization loops on multi-GPU stacks exposes three recurring failure modes that
break naive generate-and-benchmark search: (1) _confounded end-to-end telemetry_, where shared-pool jitter
or changing token denominators swamp genuine multi-fold GPU gains; (2) _order-biased and fast-yet-invalid_
_proposals_, where single-run speedups flip sign when baseline and candidate order is reversed on the same

node, or win timing benchmarks precisely by violating gradient parity, random-seed diversity, or tail-latency
contracts; and (3) _cross-phase and distributed regressions_, where patches passing isolated stage replays trigger

out-of-memory (OOM) failures during colocated engine wake-up or deadlock 3D-parallel collectives. Prompt
level rules and generic LLM judges cannot close these gaps: whenever an agent can touch the evaluation

environment or commentary it is judged on, verification loses integrity.

We present StackEvolve, a target-agnostic, verification-first framework that couples an autonomous multi-agent

exploration plane with a small, frozen verification core across a strict read/write trust boundary (Figures 2–3).

During a run, only target repository code and read-only shared context evolve; agent weights, benchmarks,
and the verification harness remain fixed. In this two-plane closed loop, _profile-guided exploration decides what_
_gets tried, while independent verification decides what survives_, and every verdict doubles as grounded evidence

directing subsequent search. On the exploration side, concurrent ephemeral coding agents coordinate without

chat via expiring file-scoped claim leases, shared subsystem maps, bounded hardware microprobes, and an

asynchronous strategist that re-allocates attention as bottlenecks shift (for instance, from actor updates to

rollout generation) while separating fixable crashes from paired-falsified dead ends. Across the trust boundary,

only a candidate git diff enters the frozen four-gate harness combining zero-GPU abstract syntax tree (AST)

checks, order-balanced same-node `AB` / `BA` benchmarking under fixed equal-work denominators, evidence-only

domain fidelity and service-level objective (SLO) review, and periodic post-merge whole-step rollback. Because

full-context multi-GPU runs permit only a handful of paired repeats per candidate, StackEvolve pairs balanced

`AB` / `BA` blocks with conservative small-sample sequential gating to suppress timing false positives without

discarding real speedups.

Across heterogeneous AI stacks, the verification core stays fixed while a thin stack adapter supplies target
specific scope, stage counters, fidelity checks, and an integration anchor (Section 2). Verified profiles, code

maps, and failure ledgers return across the boundary solely as read-only context, allowing independent

workers to turn one agent’s partial measurement or rollback into the next agent’s starting point—as seen in

our four-agent lockstep scheduling relay—without compromising review integrity.

Deploying the identical frozen verification core across three multi-GPU stacks— `verl` and `Slime` for long-context
coding-agent RL, and standalone `vLLM` for serving (Figure 1b)—yields three main contributions:

 - **Closed-loop optimization architecture and cross-stack audit (Sections 2–3):** A two-plane architecture

uniting asynchronous lease-based multi-agent exploration, bounded microprobing, and failure-aware

knowledge compounding with a frozen four-gate verification core and thin stack-adapter contract. Offline

gate replay across **471 proposals** demonstrates how static prechecks, order-balanced benchmarking, and

evidence-only fidelity gates filter out timing noise and fast-yet-invalid patches before they reach the trunk.

 - **End-to-end** **RL** **gains,** **learning** **parity,** **and** **cross-stack** **transfer** **(Sections** **4,** **6,** **7):** On an alreadytuned `verl` coding-agent RL stack (Qwen3.5-35B-A3B), the evolved stack achieves **2.32** _×_ whole-step
speedup ( **2.18** _×_ token-normalized; **2.47** _×_ non-environment) in balanced same-window paired runs and
**3.81** _×_ non-environment ( **3.09** _×_ whole-step) across campaign snapshots—combining kernel and scheduling

patches with agent-engineered speculative decoding and selective routed-expert FP8 while preserving

coding accuracy and BF16 rollout-to-actor alignment. Reused unchanged on 200-step math RL, the same

2

StackEvolve: Autonomous Optimization of AI Systems Technical Report

stack runs **1.65** _×_ faster at matched accuracy; transferred unchanged across engines, StackEvolve reaches
**1.214** _×_ warm throughput and wins **6/6** matched-topology workloads on mature `vLLM` serving, and lands
**10 verified merges** on `Slime` ( **1.40** _×_ paired whole-step; **6.58** _×_ actor replay).

 - **Autonomous systems discoveries and reusable stack insights (Sections 5, 7):** Concrete AI-discovered

mechanisms beyond known recipes—three-stage lockstep Fully Sharded Data Parallel (FSDP) scheduling
(3 _._ 21 _×_ update latency cut), a cuBLASLt GEMV shape cliff ( _N_ =1024 _→_ 1025, 2 _._ 90 _×_ bandwidth jump) with

verified scoping, and zero-copy colocated weight views—alongside 65K execution-path parity attribution

and empirical evidence that evolved stacks transfer across subsequent runs and models without additional

search.

**2** **The StackEvolve Verification-First Architecture**

StackEvolve separates _proposal_ from _verification_ behind a strict read/write trust boundary so the same un
changed optimization harness can govern heterogeneous AI training and serving systems (Figure 2 and

Algorithm 1). Across every deployment, the frozen verification core owns four responsibilities: static invariant

enforcement (Gate 1), order-balanced same-node sequential benchmarking (Gate 2), evidence-only semantic

and fidelity review (Gate 3), and periodic post-merge whole-step rollback (Gate 4). Each target stack plugs in

through a thin adapter supplying only four stack-specific definitions: (i) editable vs. frozen repository paths

and precision contracts, (ii) stage decomposition and workload-conservation counters, (iii) deterministic parity,

diversity, or SLO fidelity checks, and (iv) an end-to-end integration test.

The harness enforces a uniform verification policy across stacks while keeping benchmark execution, metrics,

and ledgers strictly outside every agent’s write scope (module layout in Appendix A1). Coding agents edit only

target code inside isolated git worktrees and read prior findings through a whitelisted read-only mirror; only

the patch diff crosses the trust boundary.

**2.1** **Confounding Model and De-Confounded Measurement**

On live distributed AI infrastructure, end-to-end wall-clock execution time _T_ wall( _H, t_ ) over a measurement
window for repository state _H_ partitions into critical-path compute and boundary stages controlled by the

target stack plus external wait outside the stack’s control:

_T_ wall( _H, t_ ) = _T_ ctrl( _H, t_ ) + _T_ ext( _H, t_ ) =

∑︂

_s∈S_ ctrl

_Ts_ [exp] ( _H, t_ ) + _T_ ext( _H, t_ ) _,_ (1)

where each _Ts_ [exp] ( _H, t_ ) denotes the disjoint critical-path duration attributed to an adapter-declared stage

_s ∈S_ ctrl under a single attribution rule so controlled stages, waits, and _T_ ext( _H, t_ ) partition _T_ wall( _H, t_ ) without
double-counting overlapped work. In our colocated coding-agent RL deployments ( `verl` and `Slime` ), the
adapter instantiates _T_ ctrl _≡_ _T_ non-env = _T_ actor + _T_ generation + _T_ boundary (with host-side tokenization accounted
separately from remote execution) and _T_ ext _≡_ _T_ env for exposed repository unit-test waits inside a shared external
container pool whose latency fluctuates by over 200% across days. In disaggregated or fully asynchronous RL
pipelines, _Ts_ [exp] attributes each elapsed critical-path interval to the active bottleneck stage (including critic or
