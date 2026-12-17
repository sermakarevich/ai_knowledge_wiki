# StackEvolve: Autonomous Optimization of AI Systems with Coding Agents
Source: https://arxiv.org/pdf/2612.16914
Kind: pdf
Fetched: 2026-12-17T09:15:18.792150+00:00
Tool: pdfparse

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

reward-model stages when present), while our zero-sandbox math RL and standalone `vLLM` serving protocols
set _T_ ext = 0. Optimizing raw _T_ wall( _H, t_ ) directly fails for three structural reasons: external pool spikes swamp
multi-fold GPU gains, non-stationary cluster thermal or load drift _δ_ ( _t_ ) biases sequential A-then-B timings, and
a candidate patch ∆ can shrink realized workload volume _N_ ( _H_ _⊕_ ∆)—by skipping zero-advantage tokens,

truncating trajectories, or dropping requests—to fabricate spurious speedups.


StackEvolve enforces three mandatory measurement invariants. First, fixed-work replay stage latency (in
ms) is normalized by the frozen baseline count of original valid tokens _N_ orig _≡_ _N_ ( _H_ ) rather than candidate

counts (serving adapters substitute fixed request-batch volume, while free-running whole-step evaluations

additionally report token-normalized throughput):


_Ts_ ( _t_ )
_us_ ( _t_ ) = (ms per 1k original valid tokens) _._ (2)
_N_ orig _/_ 1000


During merge gating, the kernel verifies workload parity across every declared workload key and all non-rate

numeric counters emitted by parent and candidate (within explicit zero-default tolerances, failing closed

if any counter is omitted or diverges), ensuring a narrow key whitelist can never hide halved token counts.
Second, on the standard timing track, every candidate _B_ = _H_ _⊕_ ∆ is benchmarked back-to-back against its


3

StackEvolve: Autonomous Optimization of AI Systems Technical Report



![](../images/source-p4-1.png)

![](../images/source-p4-2.png)
























|Col1|Author note|
|---|---|
|~~ Dif (±)~~|"+20%· ok"|





































Figure 2: **System overview of StackEvolve.** Coding agents propose diffs inside isolated git worktrees using

read-only context (top). Only the candidate diff crosses the read/write boundary into the frozen four-gate

harness (middle): AST scope guards, same-node paired AB/BA benchmarking with conservative Empirical
Bayes (EB) gating, and evidence-only review. Accepted commits merge onto trunk under periodic whole-step

rollback and offline regression hardening (bottom).



exact parent _A_ = _H_ on the _same_ 8-GPU node in balanced order-reversed pairs ( _n_ AB = _n_ BA _≥_ 1). For block
_b ∈{_ 1 _, . . ., n}_, StackEvolve records the log-runtime ratio _db_ = ln _Tb_ ( _A_ ) _−_ ln _Tb_ ( _B_ ); equal-magnitude opposing
order bias or symmetric temporal drift in log-time adds + _δ_ to an `AB` block and _−δ_ to its paired `BA` block,
cancelling in the block mean _d_ [¯] = _n_ [1] ∑︁ _nb_ =1 _[d][b]_ [.] [Third, while] _[ T]_ [ext] [is logged verbatim in end-to-end profiles, stack]

attribution tracks _T_ ctrl ( _T_ non-env in coding-agent RL), and a rolling _bench-to-whole-step transfer ratio_ over the last
_k_ =4 eligible merges on each instrument, _ρk_ = [∑︁] _i_ _[k]_ =1 [∆] _i_ [realized] _/_ max( _ε,_ [∑︁] _i_ _[k]_ =1 [∆] _i_ [pred] ) (both deltas expressed as



∑︁ _n_



_n_




[realized] _i_ _/_ max( _ε,_ [∑︁] _i_ _[k]_



_i_ =1 [∆] _i_ [realized]



_i_ =1 [∆] _i_ [pred]



_k_ =4 eligible merges on each instrument, _ρk_ = [∑︁] _i_ =1 [∆] _i_ [realized] _/_ max( _ε,_ [∑︁] _i_ =1 [∆] _i_ ) (both deltas expressed as

fractional step-time savings, positive for speedups), flags an instrument as suspect once _k_ samples accumulate
and _ρk_ _<_ 0 _._ 3. In our live `verl` campaign, _ρ_ 4 remained above 1 _._ 0 while actor updates dominated step time,

and automatically signaled diminishing whole-step leverage once actor share shrank, guiding workers to shift

focus to rollout generation (MTP and selective MoE-FP8).



**2.2** **Conservative Empirical-Bayes Sequential Gating**



Full-context multi-GPU benchmarks are expensive: running _n_ =30 paired repeats per candidate would exhaust
cluster budgets, yet standard paired _t_ -tests at _n_ _∈{_ 2 _,_ 4 _}_ suffer near-zero degrees of freedom (df = 1 _,_ 3).
With _n_ =2, two coincidentally aligned blocks yield an artificially tiny sample variance _s_ [2] obs _[≈]_ [0][ and explode]

false positives, whereas modest block-to-block jitter collapses statistical power (for df=1, even a one-sided
Bonferroni threshold at _α/_ 3 with _α_ =0 _._ 05 demands _t >_ 19 _._ 08).


StackEvolve addresses this small-sample regime with a zero-dependency, _Empirical-Bayes (EB) moderated-t_
_sequential gate_ adapted from limma variance shrinkage [6] with a one-sided variance floor. For each benchmark
schema, the kernel estimates a historical noise prior _s_ 0 from recent scale-compatible proposals (with A/A null
calibration fallback; details in Appendix A2). Given _n_ balanced blocks with sample mean _d_ [¯] and variance _s_ [2] obs [,]


4

StackEvolve: Autonomous Optimization of AI Systems Technical Report


StackEvolve computes the Empirical-Bayes posterior scale _s_ ˜ with prior weight _ν_ 0=4 and enforces a one-sided

conservative variance floor:



_s_ ˜ [2] = _[ν]_ [0] _[s]_ 0 [2]




[2] 0 [+ (] _[n][ −]_ [1)] _[s]_ obs [2] _,_ _s_ eff = max(˜ _s,_ _s_ obs) _,_ dfeff = ( _n −_ 1) + _ν_ 0 min

_ν_ 0 + _n −_ 1



_._ (3)



(︃



1 _,_ _[s]_ 0 [2]
_s_ [2] obs



)︃



Taking _s_ eff = max(˜ _s, s_ obs) (clamping _s_ [2] 0 _[/s]_ obs [2] [to][ 1][ when] _[ s]_ [obs] [= 0][) ensures variance shrinkage never pulls scale]

estimates below _s_ obs: when two lucky blocks yield _s_ obs _≪_ _s_ 0, _s_ eff = _s_ ˜ raises the denominator toward the
benchmark’s empirical noise floor; conversely, when an unstable patch exhibits _s_ obs _> s_ 0, the gate keeps _s_ obs
intact and discounts prior degrees of freedom proportionally. Because dfeff is data-dependent, Eq. (3) serves as
an empirical decision rule tested at reachable pre-registered balanced looks _n ∈L ⊆{_ 2 _,_ 4 _,_ 8 _}_ against nominal
Bonferroni tail thresholds _α_ look = _α/|L|_ ( _α_ =0 _._ 05). Non-positive candidates ( _d_ [¯] _≤_ 0) are rejected immediately,

inconclusive positive candidates request additional blocks up to budget, and memory or stability patches use

the same machinery for one-sided non-inferiority testing (Appendix A2). Section 3 empirically validates Eq. (3)

against simpler gating rules across 239 historical multi-block proposals.


**Algorithm 1** Verification and Post-Merge Rollback Loop in StackEvolve

**Require:** Candidate diff ∆ from isolated worktree, frozen contract _C_, current trunk _H_, noise prior ( _s_ 0 _, ν_ 0)

1: **if** _¬_ ASTScopePrecheck(∆ _, C_ ) **then** _▷_ Gate 1: context-sensitive AST & scope guard (0 GPU)
2: **return** Reject( `Gate1`, ∆)

3: **end if**
4: **if** _¬_ UnitSmoke(∆) **then** _▷_ Gate 3 (pre-bench): CPU smoke & scope check
5: **return** Reject( `Gate3`, ∆)

6: **end if**
7: _P_ _←_ RunPairedABBA( _H, H_ _⊕_ ∆ _,_ denom = _N_ orig) _▷_ Gate 2: same-node balanced AB/BA
8: **if** _¬_ WorkloadParity( _P_ ) **then** _▷_ Fail-closed workload conservation
9: **return** Reject( `Gate2-Parity`, _P_ )

10: **end if**
11: _v_ _←_ EBModeratedT( _P, s_ 0 _, ν_ 0) _▷_ Eq. (3); looks _n ∈{_ 2 _,_ 4 _,_ 8 _}_
12: **if** _v_ = `MERGE` **then**
13: **return** RejectOrExtend( _v, P_ ) _▷_ Reject if _d_ [¯] _≤_ 0/budget hit; else queue next look

14: **end if**
15: _F_ _←_ BuildEvidenceBundle( _P,_ ∆) _▷_ Gate 3: bundle measured data; exclude author notes
16: **if** _¬_ FidelitySLOGates( _F,_ ∆) _∨¬_ IsolatedReviewer( _F_ ) **then**
17: **return** Reject( `Gate3`, _F_ )

18: **end if**
19: _H_ _[′]_ _←_ AtomicMergeIfHead( _H,_ ∆) _▷_ Advance trunk only if head = _H_ ; else supersede
20: **if** ShouldRunWholeStepCheck( _H_ _[′]_ ) **then** _▷_ Gate 4: periodic multi-phase full-step guard
21: **if** _¬_ WholeStepCheck( _H_ _[′]_ ) **then**
22: _H_ _[′]_ _←_ AutoRollback( _H_ _[′]_ ) _▷_ Revert commit batch on OOM, crash, or regression

23: **end if**

24: **end if**
25: UpdateSharedContext( _F, H_ _[′]_ ) _▷_ Refresh stage profiles, failure log & read-only mirror


**2.3** **Failure Modes, Static AST Guards, and Evidence Isolation**


Treating coding agents as untrusted proposers does not assume malice; under optimization pressure, accidental

shortcuts, brittle scripts, and unintended side effects produce the same broken patches. Table 1 maps the

six failure modes encountered across our 471 proposals to their enforcement mechanisms inside the frozen

harness (six core modules totaling 3,266 lines of Python paired with thin adapters for `verl`, `vLLM`, and `Slime` ).


Three implementation mechanisms keep this boundary reliable in practice. First, for each optimization task,

StackEvolve refreshes a whitelisted read-only mirror of prior stage profiles, maps, and verdicts using atomic,

symlink-refusing ( `O_NOFOLLOW` ) temporary files (excluding lock files, raw benchmark sandboxes, and evidence

bundles), paired with pre-tool hooks that deny writes to the live run directory. Second, Gate 1 parses modified

Python files with an iterative AST analyzer (avoiding recursion limits on deeply nested attribute chains),

masking only tokens whose runtime values are provably discarded inside pure boolean or identity guards

( `if` / `assert` / `is` `None` ) alongside explicit read-only dtype comparisons, and deterministically rejects escaping


precision downgrades, frozen-path edits, and benchmark-variable leaks before allocating a verification GPU.

Third, after paired timing, Gate 3 packages bounded ground-truth artifacts—git diff (capped at 256 KiB), raw

block timings, statistical summary, deterministic parity/SLO logs, and active invariants—into a checksummed


5

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Table 1: **Observed** **failure** **modes** **and** **enforcement** **layers** **in** **StackEvolve.** Each recurring failure mode

across live RL and serving campaigns maps to a concrete check in the frozen harness.


**Failure Mode** **Observed Mechanism in Live Campaigns** **Primary Enforcement**

**Layer**



Ledger / harness edits Editing benchmarks, following symlinks into run logs, or probing

benchmark environment variables



Ledger / harness edits Editing benchmarks, following symlinks into run logs, or probing Isolated worktree,

benchmark environment variables symlink-safe read-only


mirror, pre-tool hooks

Precision / scope drift Setting `fp32_output=False`, sneaking FP16/FP8 casts, or Gate 1 iterative Python

modifying frozen eval paths AST escape analysis &



Precision / scope drift Setting `fp32_output=False`, sneaking FP16/FP8 casts, or Gate 1 iterative Python

modifying frozen eval paths AST escape analysis &


scope guard (0 GPU)

Order bias & workload Single-block noise (84 order flips) or dropping/truncating tokens Gate 2 balanced AB/BA,

shrink to cut raw seconds fail-closed workload



Single-block noise (84 order flips) or dropping/truncating tokens

to cut raw seconds



Order bias & workload Single-block noise ( order flips) or dropping/truncating tokens Gate 2 balanced AB/BA,

shrink to cut raw seconds fail-closed workload


parity, Eq. (3) EB gate

Permissive check Fast patches exiting with status 0 despite gradient-norm drift or Gate 3 checksummed

scripts collapsed seeds evidence bundle +



Permissive check Fast patches exiting with status 0 despite gradient-norm drift or Gate 3 checksummed

scripts collapsed seeds evidence bundle +


isolated reviewer (notes

excluded)

Colocated cross-phase Single-stage replays missing offload memory retention or erased Gate 4 periodic

OOM MTP drafter weights whole-step check +



Fast patches exiting with status 0 despite gradient-norm drift or

collapsed seeds



Colocated cross-phase Single-stage replays missing offload memory retention or erased Gate 4 periodic

OOM MTP drafter weights whole-step check +


automatic batch rollback



Single-stage replays missing offload memory retention or erased

MTP drafter weights









evidence directory physically separated from untrusted author notes and child logs. Before issuing a verdict, the
independent reviewer checks file digests and path boundaries, inspects _only_ the measured evidence directory

under a closed-world rubric (forbidding stylistic rejections and requiring every veto or follow-up action to cite

sealed evidence or a registered check), and audits runtime reachability so dead wiring bugs are separated
from falsified optimization ideas. For example, an early `verl` proposal accelerated actor updates by 20 _._ 35%
with exit code 0, yet hid a 54% relative gradient-norm deviation behind a permissive branch; reading only the

sealed measurements and diff, the isolated reviewer vetoed the merge. Between runs, each new class of bug

caught during review is converted into a deterministic check plus one of 17 sanitized incident regression tests

(Appendix A4), steadily shrinking what requires LLM judgment.


Finally, single-stage benchmarks cannot fully capture multi-phase distributed lifecycles such as colocated RL:


FSDP Update _→_ Param Offload _→_ Weight Sync _→_ Engine Wake _→_ Multi-Turn Rollout _→_ Sleep _._


Patches that pass isolated replays can still retain gigabytes of staging buffers across offload, erase speculative

drafter weights on sleep/wake, or deadlock 3D-parallel collectives on sparse live microbatches. Gate 4 therefore
runs _after_ patches merge onto trunk: periodic whole-step checks run the full loop and auto-revert the offending

commit batch to the last verified anchor on any OOM, crash, correctness error, or regression.


**2.4** **Autonomous Exploration, Coordination, and Knowledge Compounding**


Strict gating alone cannot sustain discovery: if concurrent coding agents collide on the same files, waste scarce

8-GPU paired benches on unverified guesses, or abandon high-upside directions after a fixable crash, the loop

stalls. StackEvolve therefore pairs the frozen verification core with a stateless, non-blocking exploration plane

designed around four systems abstractions (Figure 3).


**Profile-Guided Asynchronous Steering.** Rather than assigning tasks through a blocking central planner,

a stateless strategist runs asynchronously whenever new whole-step profiles land. Reading de-confounded
stage shares (Eq. (1)) and rolling transfer ratios _ρk_, it refreshes a concise one-page strategic brief highlighting

top exposed bottlenecks and cross-subsystem gaps—naturally shifting attention from actor updates to rollout

generation once actor share shrank. Two anti-stagnation guards govern this brief: subsystems holding

significant step share cannot be closed on inconclusive noise, and no region may be declared hardware-bound
while measured latency remains more than 2 _×_ above its theoretical roofline.


6

StackEvolve: Autonomous Optimization of AI Systems Technical Report



![](../images/source-p7-1.png)

























Primary workers & verifier: DeepSeek-V4.1-Flash-1017 Sparse steering & escalation: GPT-6.2-Sol Trust rule: All diffs verified identically


Figure 3: **Autonomous exploration, coordination, and knowledge-compounding plane of StackEvolve.**

Asynchronous profile-guided steering (1) directs an elastic pool of ephemeral coding agents coordinating

via atomic `(area,` `path-glob)` claim leases and shared subsystem maps (2), which run bounded diagnostic

microprobes (3) before submitting diffs asynchronously across the trust boundary into the frozen four-gate

core and serial head-CAS merge queue. Sealed outcomes return strictly through the read-only mirror (4),

separating verified profiles and repairable crashes from scoped paired-falsified dead ends.


**Asynchronous Scoped Claims and Serial CAS Commits.** A configurable pool of concurrent coding agents

runs short, single-ticket sessions inside isolated git worktrees, avoiding long-context degradation and multi
agent chat overhead. Before editing, each worker acquires an expiring atomic `(area,` `path-glob)` claim

lease. Claiming serves two purposes simultaneously: it prevents concurrent workers from colliding on the

same files, and it automatically returns area-scoped prior art (past merges, rejections, and shared subsystem

code maps) so each worker begins with exact local history. Completed diffs submit asynchronously in under

a second—workers release GPU and claim leases immediately rather than waiting for verification—while a

serial head compare-and-swap (CAS) merge queue commits accepted patches only if trunk head matches the
tested parent _H_, superseding stale overlapping commits cleanly.


**Discriminating Microprobes and Work Audits.** Before committing a candidate to expensive 8-GPU paired
benchmarking, workers audit _submitted →_ _executed →_ _effective_ work along the hot path (checking outputs,

normalization denominators, gradients, and stateful caches) and execute bounded on-node diagnostic microprobes (1–8 GPUs, _≤_ 2 min on committed `HEAD` ). Cheap microprobes falsify microarchitectural hypotheses
directly on target hardware—such as isolating the single _N_ =1024 cuBLASLt projection cliff in nine rapid

sweeps before entering full serving evaluation (Section 5.2).


**Failure-Aware Evidence Handoffs and Tiered Model Roles.** Every verdict serves both as a merge decision

and as structured memory returning across the read-only mirror (Figure 3, bottom). The ledger separates
_repairable_ _engineering_ _failures_ (OOMs, crashes, collective deadlocks, and unreachable wiring bugs), which
remain open for iterative recovery, from _paired-falsified mechanisms_, which record a scoped stop-chasing entry
keyed by `(mechanism,` `parent,` `bench)` so later workers neither repeat disproved ideas nor permanently seal

a direction whose hot-path preconditions later change. To keep exploration economical without weakening

verification, StackEvolve uses a tiered model assignment across the same trust boundary: the parallel coding

workforce and the primary isolated evidence reviewer run on a fast coding model ( **DeepSeek-V4.1-Flash-1017** ),

which authors the large majority of proposals and verified merges across all three stacks, whereas **GPT-6.2-Sol**

serves only in sparse, bounded escalation roles—periodic asynchronous strategic synthesis and stalled multi-file

deep-water cases—whose edits pass through the identical untrusted four-gate harness (campaign setup in


7

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Table 2). Human operator intervention is restricted to two lightweight governance protocols: (i) infrastructure

recovery (re-queuing preempted elastic-queue jobs and sandbox uptime), and (ii) contract-policy ratification

when coding agents propose optimizations that alter precision or decoding contracts—specifically multi-token
prediction (MTP, _k_ =3) and selective routed-expert FP8—which Gate 1 holds until parity and drift checks clear

(Section 4).


**3** **Verification Audit Across Three Systems**


Before examining per-stack speedups, we evaluate StackEvolve’s verification core itself across all three 8-GPU

stacks targeting Qwen3.5-35B-A3B: `verl` coding-agent RL (297 proposals), standalone `vLLM` `0.19.1` serving
(142 proposals), and `Slime` multi-turn RL (32 proposals). Table 2 summarizes the unified campaign setup


and resource footprint across all **471 proposals** . To measure how often each defense layer mattered without

rerunning benchmarks, we ran a zero-GPU offline gate replay across the full 471-proposal cohort; Figure 4a

partitions every proposal into seven mutually exclusive final dispositions summing to 471 (per-stack breakdown

in Appendix A4).


Table 2: **Unified campaign setup and resource summary across three target stacks (December 8, 2026**

**audited cohort).** All stacks ran on 8-GPU nodes using `DeepSeek-V4.1-Flash-1017` for parallel coding workers
and primary isolated verifiers, with sparse `GPT-6.2-Sol` strategic and deep-water escalation (Section 2.4).

Paired Bench GPU-h measures completed paired subsystem benchmark compute under the unified verification

harness.


**Target Stack** **Proposals** **Benchmarked** **Paired Bench GPU-h** _[†]_ **Surviving Merges** **Rollbacks**


`verl` 262k Coding RL 297 223 953.5 28 6

`vLLM` 8-GPU Serving 142 125 409.1 4 0
`Slime` 262k Coding RL 32 18 97.8 4 _[‡]_ 0


**Total (Audited Cohort)** **471** **366** **1,460.4** **36** **6**


_†_ Completed paired subsystem benchmark compute under the unified harness; see Appendix A6 for cluster overhead and
payback scope. _[‡]_ Audit cohort cutoff; `Slime` continued to 10 verified merges across 146 proposals (Section 7.2).



**(c) Gate-2 Empirical Ablation (N = 239)**



**(b) Paired AB vs. BA Replay (N = 239)**

|Ord<br>qua|er-flip<br>drant|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||||||
||||||||||
||||||||s)|s)|
||||||Rejected (n<br>Gate-3 veto|=176; 66 flip<br> ed (n=24)|s)|s)|
||||||~~Rolled back~~<br>Surviving m|~~ (n=6)~~<br> erge (n=33)|||



−10 0 10 20 30 40
**Block 0 (AB) Speedup (%)**



80


70


60


50


40


30


20


10


0



|77 Surviving merges passed (of 33)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|~~**77**~~<br> <br>~~Non-Gate-3 rejected admitted (of 176)~~|
|||||||||||||||
||||**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|**2.2× higher**<br>|
||||~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|~~**38**~~<br>~~**n=2 recall**~~|
|**33**|**33**||~~**28**~~|~~**28**~~||||||||||
|||||||**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|**20**<br>~~**27**~~|
|||||||**9**|**9**|**9**||**11**|**11**||**11**|
|||||||||**2**||||||


**Block 0**

**> 0%**



**Block 0**

**> 1.5%**



**Gate 2 · Slower / crash**


**Gate 2 · False pos. (AB/BA)**


**Gate 3 · Fidelity / SLO**


**Gate 1 · Static (0 GPU)**


**Other (cluster / rebase)**


**Merged (surviving)**


**Gate 4 · Post-merge rollback**



**(a) 471-Proposal Disposition (3 Stacks)**

|Col1|Col2|120<br>105 (72 Bloc<br>37 timing-win)<br>GPU-h)|k 0+, 84 flip)|Col5|
|---|---|---|---|---|
||||||
||**85 (**<br>**65 (~478.5**<br>54|**85 (**<br>**65 (~478.5**<br>54|**85 (**<br>**65 (~478.5**<br>54|**85 (**<br>**65 (~478.5**<br>54|
||||||
||||||
||||||
||||||
|36<br>**6 (2 events)**|36<br>**6 (2 events)**|36<br>**6 (2 events)**|36<br>**6 (2 events)**|36<br>**6 (2 events)**|



0 50 100 150 200
**Proposals (Mutually Exclusive; N = 471)**



40


30


20


10


0


−10





**Unmod. t**

**(n=2)**



**EB-t**

**(all)**



**EB-t**
**(n=2)**



Figure 4: **Offline verification audit across 471 proposals and Gate 2 validation across 239 multi-block**

**runs.** (a) Mutually exclusive final dispositions summing to 471 (parentheticals denote in-column subsets). (b)
Block 0 ( `AB` ) vs. Block 1 ( `BA` ) speedups across 239 multi-block proposals (axes clipped to [ _−_ 15% _,_ +42%]; 17

outliers clamped): shaded quadrants mark order-flip regressions; red diamonds mark Gate-3 timing-winning

vetoes. (c) Comparison of five Gate-2 decision rules on the same 239 proposals.


Three audit findings establish why verification cannot be collapsed into a single timing check. First, **Gate 1 static**

**prechecks blocked 65 proposals** (frozen-path edits, unauthorized precision switches, telemetry violations,
and duplicate diffs) before allocating a GPU, saving an estimated 478 _._ 5 mean (309 _._ 1 median) GPU-hours

based on per-stack benchmark cost distributions. Second, **Gate** **2** **paired** **statistics** **blocked** **105** **timing**

**false positives** (plus 120 slower or crashing candidates). These three counts inside the 105-proposal Gate-2


8

StackEvolve: Autonomous Optimization of AI Systems Technical Report


false-positive bucket form overlapping subsets of non-crashing rejected runs: all **105** achieved a positive

speedup on at least one block, **72** won their first block (Block 0), and **84** reversed sign when baseline and
candidate execution order was flipped on the same node—for instance, +18 _._ 5% in `AB` order versus _−_ 2 _._ 4% in `BA`

order. Third, **Gate 3 blocked 85 proposals** (13 at pre-benchmark CPU unit smoke and 72 at post-benchmark

fidelity, SLO, or isolated review gates), including **37 proposals that won their timing benchmarks** —such as

the Section 2 gradient-drift veto, a faster `vLLM` patch that collapsed three random seeds to identical outputs,
and two `Slime` patches (+40 _._ 4% and +43 _._ 2%) that failed quality checks. Even among patches clearing all

single-stage checks, **Gate** **4** periodic whole-step verification caught and automatically reverted two faulty
batches (6 patches total): the colocated wake-up OOM analyzed in Section 5.3 and a +8 _._ 96% paired whole-step

regression.


**Empirical** **Validation** **of** **Conservative** **Empirical-Bayes** **Gating** **(Eq.** **(3)).** To test whether conservative

Empirical-Bayes moderation adds measurable value beyond simpler gating rules, we replayed all **239 proposals**
in the audited cohort that completed at least two valid paired blocks (33 of 36 surviving merges completing
_≥_ 2 paired blocks—three entered via single-block or contract-ratified tracks—24 Gate-3 timing-winning
vetoes, 6 Gate-4 rollbacks, and 176 proposals rejected outside Gate 3; Figure 4b–c). In Figure 4b, surviving
merges cluster tightly along the positive diagonal (only 1 _/_ 33 flipped sign between Block 0 and Block 1),
whereas 66 _/_ 176 (37 _._ 5%) of proposals rejected outside Gate 3 fall in the shaded sign-flip quadrants. Figure 4c
compares five Gate-2 rules on the exact same 239 proposals: accepting any positive first block (Block 0 _>_ 0%)
passes all 33 _/_ 33 merges but admits **77** historically rejected proposals outside Gate 3; raising the single-block
threshold to the calibrated A/A 95th-percentile log-ratio floor ( _d_ 0 _>_ 0 _._ 015, _≈_ 1 _._ 5% latency reduction) still
admits **38** while dropping five merges (28 _/_ 33). Conversely, applying an unmoderated paired- _t_ test at the same
sequential Bonferroni level ( _α/_ 3, _α_ =0 _._ 05, df=1, _t_ crit=19 _._ 08) suppresses spurious passes (2 admitted) but is
severely underpowered at _n_ =2, passing only **9/33 (** 27% **)** of surviving merges (and 20 _/_ 33 across all collected
blocks). Our Empirical-Bayes moderated- _t_ rule (Eq. (3)) bridges this small-sample gap: at _n_ =2, it passes
**20/33** surviving merges (2 _._ 2 _×_ unmoderated paired- _t_ recall) while admitting only **11/176** historically rejected
proposals into review—7 _._ 0 _×_ fewer than Block 0 _>_ 0%; in a separate fixed-horizon evaluation over all collected
blocks, recall rises to **27/33 (** 82% **)** (the remaining six entered via non-inferiority or contract-ratified tracks)

with **11/176** admissions.


**Adapter** **Granularity** **Lessons.** Operating the same verification core across three engines clarified two

adapter-design rules. First, serving adapters separate warm steady-state evaluation from cold-start startup

optimization so persistent-cache warmup does not confound steady-state throughput. Second, colocated RL

adapters enforce multi-phase sleep/wake windows and paired relative KL checks as minimum fidelity units,

preserving cross-phase drafter state and hybrid-attention scheduling (Appendix A2).


**Cross-Worker Context Reuse Across Campaigns.** Across the 471-proposal corpus, workers accumulated
7,612 structured knowledge entries and 1,213 dead-end warnings, with 80 _._ 1%–81 _._ 5% of parseable citations

referencing findings authored by a different worker. In a first-half versus second-half split, crash and unit-test
failure rates dropped sharply on both `verl` (23 _._ 0% _→_ 11 _._ 4%) and `vLLM` (14 _._ 1% _→_ 0 _._ 0%), alongside lower
duplicate and contract rejections (10 _._ 1% _→_ 2 _._ 7% on `verl` ; 14 _._ 1% _→_ 8 _._ 4% on `vLLM` ; Appendix A4). While these

campaign-level trends are observational rather than controlled ablations of individual exploration components,

they align directly with the read-only handoff and claim-time prior-art loop in Section 2.4.


**4** **Primary Evaluation:** **Long-Context Coding-Agent RL**


Our deepest end-to-end test of StackEvolve targets an 8-GPU `verl` coding-agent RL stack running **Qwen3.5-**

**35B-A3B** (a hybrid Gated DeltaNet (GDN) plus 256-expert MoE architecture) at full 262,144-token context

with zero truncation. The frozen starting baseline already incorporates vLLM decode CUDA graphs, aligned

Mamba prefix caching, one-step asynchronous (lag-1) partial rollout with stale dropping, 192-way sandbox

concurrency, Flash Linear Attention (FLA) autotuning, and incremental gateway tokenization, establishing a

strong reference before StackEvolve makes its first edit.


**4.1** **End-to-End Speedups and Layer-by-Layer Attribution**


Table 3 and Figure 1a summarize the end-to-end progression from the frozen tuned baseline to the final

evolved `verl` stack across both balanced same-window pairing and cross-time campaign snapshots (milestone

scope in Appendix A1). In controlled balanced same-window AB/BA whole-step pairing on identical 8-GPU


9

StackEvolve: Autonomous Optimization of AI Systems Technical Report


hardware and input streams (reporting mean wall times across blocks and geometric-mean paired speedups),
the final release stack cuts non-environment stage time by **2.47** _×_ (1 _,_ 297 _._ 9 _→_ 526 _._ 0 s; 2 _._ 32 _×_ token-normalized),
whole-step wall time by **2.32** _×_ (1 _,_ 715 _._ 3 _→_ 731 _._ 3 s; 2 _._ 18 _×_ token-normalized, raising effective throughput
from 4 _._ 55M to 9 _._ 84M tok/h), actor-update wall time by **5.06** _×_ (872 _._ 1 _→_ 174 _._ 1 s), and rollout generation time
by **1.20** _×_ (410 _._ 2 _→_ 336 _._ 6 s). Across cross-time campaign snapshots, the full evolved stack reaches **3.81** _×_
non-environment (1 _,_ 467 _._ 2 _→_ 385 _._ 3 s), **3.09** _×_ whole-step wall time (1 _,_ 986 _._ 2 _→_ 642 _._ 0 s), **5.14** _×_ actor-update
wall time (928 _._ 8 _→_ 180 _._ 6 s), and **2.75** _×_ rollout generation (523 _._ 9 _→_ 190 _._ 3 s).


This progression spans three autonomous optimization waves: BF16 kernel and scheduling patches, followed—

once kernel headroom narrowed—by agent-engineered multi-token prediction (MTP) and selective routed
expert FP8, both ratified through Gate 1’s contract-change protocol after passing parity and drift checks. In
the first wave, **25** **AI-authored** **patches** compressed actor-update wall time from 928 _._ 8 to 195 _._ 1 s and cut
non-environment stage time **2.89** _×_ (1 _,_ 467 _._ 2 _→_ 507 _._ 6 s; whole-step 2 _._ 34 _×_ ). These patches spanned the full

software stack: FlashAttention-3 (FA3) enablement, GPU-resident boundary tensors, 1024-row FP32 LM-head

chunking, fused FP32 RMSNorm, folding routing scales ahead of the MoE down-projection general matrix

multiplication (GEMM), finer-grained CUDA graph batch-size capture schedules, zero-copy GDN weight views,

and three-stage lockstep FSDP scheduling.


Once kernel headroom narrowed, coding agents isolated rollout decode throughput and engineered **native**
**speculative decoding (MTP,** _k_ =3 **)** —with co-tuned memory utilization, batched-token cap, and safe drafter
state snapshot/restore across colocated sleep cycles—winning 8/8 paired multi-phase rollout blocks (+5 _._ 36%
end-to-end across wake, rollout, and sleep phases, _p_ =0 _._ 00155) and accelerating direct rollout generation by
1 _._ 33 _×_ (66 _._ 1%–66 _._ 7% acceptance).


Next, coding agents developed **selective routed-expert MoE-FP8 rollout** to relieve MoE weight bandwidth

and KV-cache pressure, clearing contract ratification once agent diagnostics, gradient parity, and drift gates
passed. Quantizing _only_ inference-side 3D routed-expert GEMMs to blockwise 128 _×_ 128 E4M3 cut per-GPU
model memory from 67 _._ 10 to 36 _._ 36 GiB ( _−_ 45 _._ 8%) and expanded KV-cache capacity by +57 _._ 8% (614k _→_ 969k

tokens). All numerically sensitive components—Attention, GDN, MoE routers, LM head, KV cache, the MTP

drafter (guarded against config leakage), and the entire FSDP learner—remained in BF16/FP32. Because each

weight sync re-quantizes FP8 scales directly from BF16 master weights rather than compounding quantized

copies, rollout precision stays anchored to the BF16 learner. Parity checks confirmed exact loss agreement
(0 _._ 0), gradient-norm relative difference 0 _._ 00157, and 3/3 contract-ratification Proximal Policy Optimization
(PPO) Kullback–Leibler (KL) divergence gates (KLmax _≤_ 0 _._ 010; clip fraction 0 _._ 0073–0 _._ 0090 _≪_ 0 _._ 030). On

the full-context snapshot, non-environment time fell to 385 _._ 3 s ( **3.81** _×_ ) and whole-step wall time reached
642 _._ 0 s ( **3.09** _×_ ). Finally, an autonomous sticky least-loaded episode router (eliminating replica skew from 1 _._ 75
to 1 _._ 00) and an asynchronous local-NVMe checkpointer (cutting foreground save stalls from 970 to 41–55 s;

Appendix A6) complete the release stack.


**4.2** **Same-Node Paired Ablation, Whole-Step Pairing, and Sandbox Boundary**


Cross-time snapshots reflect live campaign behavior, including external sandbox drift (Figure 5a). To separate

genuine kernel and scheduling gains from cross-day cluster variance, we conducted two complementary

same-node AB/BA evaluations at full context: a five-stage isolated ablation (two blocks per stage, 10/10 blocks

complete with runtime activation checks) and the balanced two-block same-window whole-step comparison

(Block 0 AB + Block 1 BA) reported in Table 3 (per-block receipts in Appendix A2).


Figure 5b reports each stage transition strictly in its native protocol alongside end-to-end whole-step measurements. In _isolated update-only AB/BA pairing_, the evolved learner achieves **5.95** _×_ speedup (408 _._ 30 _→_ 68 _._ 57 ms
per 1k original valid tokens, _−_ 83 _._ 2%), combining standalone stage gains of **2.12** _×_ from compute and memory
kernels (397 _._ 50 _→_ 187 _._ 18 ms/1k tok) and **3.21** _×_ from cross-rank lockstep scheduling and zero-advantage
folding (Section 5.1). On _isolated rollout replay_ (median aggregate request-ms per 1k tokens), speculative
MTP yields **1.33** _×_ (11 _,_ 034 _._ 1 _→_ 8 _,_ 294 _._ 2 ms; acceptance 66 _._ 1%–66 _._ 7%) and selective MoE-FP8 adds **1.12** _×_
(8 _,_ 249 _._ 8 _→_ 7 _,_ 357 _._ 9 ms; acceptance 66 _._ 4%–67 _._ 0%). Comparing the two whole-step regimes highlights why


same-window controls complement longitudinal snapshots: baseline non-environment time ran faster during
the paired window (1 _,_ 297 _._ 9 vs. 1 _,_ 467 _._ 2 s) alongside natural multi-turn trajectory variation across two-step
steady-state blocks, while actor compression reached 5 _._ 06 _×_ geomean (4 _._ 35 _×_ –5 _._ 88 _×_ across blocks).


All four paired whole-step executions passed evidence, sandbox cleanup, finite-gradient, and clip-fraction
bounds (0 _._ 0086–0 _._ 0092 _≪_ 0 _._ 030; gradient norm 0 _._ 102–0 _._ 116 vs. 0 _._ 094–0 _._ 095; per-block KL diagnostics and an
upstream `vLLM` `0.19.1` multi-turn alignment fix appear in Appendix A2).


10

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Table 3: **End-to-end 262k** `verl` **progression (8-GPU node, Qwen3.5-35B-A3B).** Top rows report cross-time

whole-step snapshots across major milestones; the bottom row reports balanced 2-block same-window AB/BA

pairing on the final release stack (mean wall times across blocks with geometric-mean paired speedups;

per-block receipts in Appendix A2). Non-environment time sums actor, generation, and boundary stages.


**System Milestone** **Scope / Gate** **Key Mechanism Additions** **Measured Readings**



Frozen baseline Tuned BF16 CUDA graphs, prefix caching, lag-1 rollout, Step 1 _,_ 986 _._ 2 s; non-env.
192 concurrency 1 _,_ 467 _._ 2 s (actor 928 _._ 8 s)
+ Kernel & sched. 25 AI patches FA3, GPU boundaries, LM-head, fused norm, Actor 195 _._ 1 s; non-env.

(BF16) lockstep FSDP, zero-copy views s ( **2.89** ); step



+ Kernel & sched. 25 AI patches FA3, GPU boundaries, LM-head, fused norm, Actor 195 _._ 1 s; non-env.
(BF16) lockstep FSDP, zero-copy views 507 _._ 6 s ( **2.89** _×_ ); step

848 _._ 4 s (2 _._ 34 _×_ )
+ Speculative MTP AI MTP (contract- Native _k_ =3 MTP, drafter sleep/restore Multi-phase 8/8 wins

ratified) guard ( ); paired rollout



FA3, GPU boundaries, LM-head, fused norm,

lockstep FSDP, zero-copy views



Native _k_ =3 MTP, drafter sleep/restore

guard



+ Speculative MTP AI MTP (contract- Native MTP, drafter sleep/restore Multi-phase 8/8 wins
ratified) guard (+5 _._ 36%); paired rollout

1 _._ 33 _×_ (acc. 66 _._ 4%)
**Full evolved stack** **AI MoE-FP8** **Inference routed-expert FP8 only;** **Non-env.** 385 _._ 3 **s (3.81** _×_

**(contract-** **learner/attn/GDN/KV/drafter BF16** **step** **s (3.09** **);**



**Full evolved stack** **AI MoE-FP8** **Inference routed-expert FP8 only;** **Non-env.** 385 _._ 3 **s (3.81** _×_ **);**
**(contract-** **learner/attn/GDN/KV/drafter BF16** **step** 642 _._ 0 **s (3.09** _×_ **);**

**ratified)** **actor 5.14** _×_

Release hardening Routing + async Sticky least-loaded episode routing; async Replica skew 1 _._ 75 _→_ 1 _._ 00;

checkpoint local-NVMe checkpointing save stall            - s



**Inference routed-expert FP8 only;**

**learner/attn/GDN/KV/drafter BF16**



**ratified)**



Sticky least-loaded episode routing; async

local-NVMe checkpointing



Replica skew 1 _._ 75 _→_ 1 _._ 00;
save stall 970 _→_ 41–55 s



**Same-window**

**paired end-to-end**



**2 balanced**

**blocks (AB+BA)**



**Frozen Baseline vs. Release Stack on**

**identical node & window**



**Non-env.**
1 _,_ 297 _._ 9 _→_ 526 _._ 0 **s (2.47** _×_ **);**
**step 2.32** _×_ **(2.18** _×_
**norm); actor 5.06** _×_



**Learner compute & mem.**


**Lockstep sched. + fold**


**Direct update full***


**Rollout BF16 + MTP**


**Rollout MoE-FP8†**


**Whole-step Non-Env‡**


**Whole-step Raw Wall‡**



**(b) Same-Node AB/BA Paired Ablation & Whole-Step (12/12 Blocks)**







6×


5×


4×


3×


2×


1×








|(a) Continuous 262k Evolution Under Sandbox Drift|Col2|Col3|
|---|---|---|
||||
|**Lockstep packing**<br>**& FA3 / LM-head**<br>~~**5.67×**~~<br>~~**5.95× paire**~~|**Lockstep packing**<br>**& FA3 / LM-head**<br>~~**5.67×**~~<br>~~**5.95× paire**~~|**Lockstep packing**<br>**& FA3 / LM-head**<br>~~**5.67×**~~<br>~~**5.95× paire**~~|
||||
|**Sandbox-drift paradox:**<br>~~**4.48× norm. actor (3.32× non-env),**~~|**Sandbox-drift paradox:**<br>~~**4.48× norm. actor (3.32× non-env),**~~|**3.09× step**|
||<br>**0.91× raw step (+235% env)**||
||||
|_Frozen baseline (1.0×)_|_Frozen baseline (1.0×)_|_Frozen baseline (1.0×)_|


|Col1|Col2|2.12×|Col4|3.21×|Col6|5.95×<br>t (req-ms/1k) ↓|
|---|---|---|---|---|---|---|
||||||||
||||||||
|||||_↑ Update (m_|_  s/1k)  |  Rollou_|_  s/1k)  |  Rollou_|
||**1.33×**<br>**1.12× re**|** req-ms**<br>** q-ms**|||||
|||<br>**2.**|_↓ Sam_<br>**2.47× (2.32×**<br>**32× (2.18× n**|_ e-Window Wh_<br>**  norm)**<br>**  orm)**|_  ole-Step (geo_|_   mean, AB+BA)_|
||||||||
||||||||



0 50 100 150 200 250 305
**Campaign Proposal Index (297 Audited Cohort + Late Integration)**


Raw whole-step speedup (incl. shared sandbox; ends at 3.09× peak)
Token-normalized actor speedup (ms/1k valid tok; reaches 5.67×)

Controlled fixed-batch paired learner (5.95×, Panel b)



1× 2× 3× 4× 5× 6×

**Paired Block Speedup (hollow = Blocks 1/2, solid = aggregate)**


_*BF16+MTP update-only. †Isolated per-token replay. ‡Base vs. Final release (actor 5.06×, rollout 1.20×)._



Figure 5: **Continuous long-context** `verl` **evolution under sandbox drift and controlled same-node paired**
**evaluations.** (a) Token-normalized actor-update speedup (ms/1k valid tokens) across the 297-proposal `verl`
campaign climbs smoothly to 5 _._ 67 _×_ and connects to the controlled fixed-batch paired learner anchor (5 _._ 95 _×_,
star), while raw whole-step speedup dips to 0 _._ 91 _×_ under a +235% external sandbox spike before reaching its
campaign peak of 3 _._ 09 _×_ (3 _._ 81 _×_ non-env). (b) Controlled same-node AB/BA paired ablation (10/10 blocks;

aggregate request-ms per 1k tokens for rollout rows) and balanced same-window whole-step pairing (2/2

blocks, AB+BA).


11

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Finally, Figure 1a and Table 3 explain why external environment execution grows from 26% to 40% of step
wall time. Task Docker images and repository `pytest` suites are scientifically frozen so RL rewards cannot

drift; shared container pools add independent tail variance; and the starting baseline already overlapped

rollouts via lag-1 scheduling and 192-way concurrency. Once GPU compute falls nearly fourfold, immutable

unit-test execution and shared-pool variance naturally dominate the remaining wall clock.


**5** **Three Optimizations in Detail**


In live campaigns, evolution naturally closes remaining baseline configuration gaps first (enabling FA3, ex
panding CUDA graph batch schedules, tuning chunk sizes) before tackling stack- and hardware-specific

bottlenecks where no external recipe applies. Below we examine three verified pure-AI optimizations in detail

(Figure 6)—each illustrating a concrete systems mechanism, a controlled measurement, and a sharp boundary


condition. Two additional cases (compiler de-fusion under piecewise tracing and multi-turn tokenization on

`Slime` ) appear in Section 7 and Appendix A5, and five sanitized proposal lifecycles—merged wins and ideas

blocked at Gates 2–4—appear in Appendix A7.



![](../images/source-p12-1.png)





**(c) Zero-Copy Weight Views in Colocated RL**


**Naive fusion (separate copy):**





















**Zero-copy contiguous buffer (7.5 MB):**









![](../images/source-p12-2.png)








|855 GiB/s<br>(4.6 µs)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**855 GiB/s**<br>**(4.6 µs)**|**855 GiB/s**<br>**(4.6 µs)**|**855 GiB/s**<br>**(4.6 µs)**|||
|**2.90× jump**<br>**(+1 column)**|**2.90× jump**<br>**(+1 column)**|**2.90× jump**<br>**(+1 column)**|||
|~~**295 GiB/s**~~|~~**295 GiB/s**~~|~~**295 GiB/s**~~|||
|<br>**(13.2 µs)**|<br>**(13.2 µs)**|<br>**(13.2 µs)**|||
|<br>**(13.2 µs)**|||||
||||||





















_After OOM batch rollback: ledger isolated sibling_
_35.95 GB/rank vs. 7.5 MB views → cleanly re-landed._





Figure 6: **Autonomous patches cut lockstep FSDP update latency** 3 _._ 21 _×_ **, exposed a** 2 _._ 90 _×_ **GEMV shape cliff,**
**and recovered a** _−_ 3 _._ 0% **zero-copy rollout fusion after batch rollback.** (a) Illustrative four-rank schedule
showing how lockstep FSDP barriers pay [∑︁] _j_ [max] _[r][ c][r,j]_ [even] [when] [per-rank] [token] [totals] [match;] [aligning,]

folding zero-advantage segments, and re-dealing active work cuts paired update latency 3 _._ 21 _×_ . (b) Measured
cuBLASLt bandwidth cliff between adjacent general matrix-vector multiplication (GEMV) widths _N_ =1024
and _N_ =1025 (both under default transpose-layout `TN` ; a whitelisted transposed-weight `NNT` kernel recovers

the cliff). (c) Zero-copy contiguous weight views keep fused projections automatically synchronized across

colocated RL weight updates.


**5.1** **The Slowest Rank Sets the Price of Every Round**



Pretraining pipelines balance total tokens per GPU (max _r_



Pretraining pipelines balance total tokens per GPU (max _r_ ∑︁ _j_ _[c][r,j]_ [), and dynamic-sampling RL pipelines such]


as DAPO filter out zero-advantage groups by resampling, which alters the training data distribution. Under

non-packed, fixed-denominator long-context FSDP training, neither recipe suffices. Because every FSDP

backward round synchronizes gradients across all eight ranks, the wall clock of a step is governed not by
each rank’s total tokens, but by the sum of per-round stragglers, [∑︁] _j_ [max] _[r][ c][r,j]_ [(Figure] [6][a).] [When] [an] [early]



∑︁



each rank’s total tokens, but by the sum of per-round stragglers, [∑︁] _j_ [max] _[r][ c][r,j]_ [(Figure] [6][a).] [When] [an] [early]

worker swapped zero-advantage segments locally for a minimal 4-token dummy input without changing round
structure, update latency dropped by only 12 _._ 2% (590 _._ 0 _→_ 518 _._ 2 s): skipping work on fast ranks left the slowest

rank in each lockstep round unchanged.



Across a four-agent handoff through the read-only verdict mirror without web search, StackEvolve workers

composed three scheduling transformations inside the segmented learner while keeping the global loss
denominator _N_ orig fixed (Algorithm 2). First, _longest-first per-round alignment_ ( _−_ 29 _._ 8%, 772 _._ 1 _→_ 541 _._ 9 s) sorts


12

StackEvolve: Autonomous Optimization of AI Systems Technical Report


segments so heavy sequences co-execute across ranks in the same round with zero skipping and bit-exact
loss. Second, _zero-advantage slot folding_ ( _−_ 39 _._ 6%, 520 _._ 9 _→_ 314 _._ 4 s) removes scattered zero-advantage dummy
slots from the lockstep plan while preserving _N_ orig. Third, _cross-rank_ _active_ _segment_ _re-dealing_ ( _−_ 21 _._ 7%,
320 _._ 5 _→_ 251 _._ 1 s) gathers active segments across all _W_ ranks, sorts globally longest-first, and deals them
round-robin over _⌈|S_ act _|/W_ _⌉_ rounds.


**Algorithm 2** AI-Discovered Three-Stage Lockstep FSDP Scheduler



**Require:** Per-rank causal segments _{Sr}_ _[W][ −]_ [1]



**Require:** Per-rank causal segments _{Sr}r_ =0 [,] [token] [advantages] _[A][t]_ [,] [global] [original] [valid] [token] [count] _[N]_ [orig][,] [weights]

( _β_ KL _, β_ ent)
1: _Sr_ _←_ SortDescendingByLength( _Sr_ ) _▷_ Stage 1: align stragglers (exact for all _β_ KL _, β_ ent)
2: **if** _β_ KL = 0 _∧_ _β_ ent = 0 **then** _▷_ Precondition: zero-advantage tokens have bitwise-zero gradient
3: _Sr_ [act] _←{s ∈Sr_ : _∃_ _t ∈_ _s,_ _At_ = 0 _}_ _▷_ Stage 2: fold zero-advantage dummy rounds

4: _S_ global _←_ SortDescendingByLength(AllGather( _Sr_ [act][))]



4: _S_ global _←_ SortDescendingByLength(AllGather( _Sr_ [act][))]

5: _R ←_ max(1 _, ⌈|S_ global _|/W_ _⌉_ ) _▷_ Stage 3: compress rounds to max(1 _, ⌈_ [∑︁]



_r_ _[|S]_ _r_ [act]



5: _R ←_ max(1 _, ⌈|S_ global _|/W_ _⌉_ ) _▷_ Stage 3: compress rounds to max(1 _, ⌈_ [∑︁] _r_ _[|S]_ _r_ [act] _[|][/W]_ _[⌉]_ [)]

6: _Pr_ _←_ [ _S_ global[ _j · W_ + _r_ ] if _j · W_ + _r_ _< |S_ global _|_ else Dummy4TokenSeg() for _j_ _∈_ [0 _, R_ ) ]

7: **else**
8: _Pr_ _←_ PadToMaxRankLength( _Sr,_ Dummy4TokenSeg()) _▷_ Exact fallback (zero-loss-masked dummy)

9: **end if**
10: **for** _j_ = 0 _. . . |Pr| −_ 1 **do**
11: _∇θ_ _←∇θ_ + FSDPForwardBackward( _Pr_ [ _j_ ]) _/N_ orig _▷_ Fixed global denominator _N_ orig unchanged

12: **end for**



In our same-node paired ablation (identical original valid tokens), the combined scheduler reduced update
latency from 185 _._ 50 to 57 _._ 82 ms per thousand tokens ( **3.21** _×_ ; individual paired blocks 3 _._ 86 _×_ and 2 _._ 71 _×_ ).
_Contract boundary:_ folding and re-dealing require _β_ KL = _β_ ent = 0 so zero-advantage tokens contribute strictly
zero gradient; when _β_ KL _>_ 0 or _β_ ent _>_ 0, Stage 1 alignment ( _−_ 29 _._ 8%) remains exact via the explicit fallback

branch.


**5.2** **One Extra Column Changes the Kernel**


On standalone `vLLM` serving for Qwen3.5-35B-A3B, a worker used nine bounded diagnostic microprobes

(Section 2.4) and uncovered a sharp hardware dispatch anomaly on the MoE shared-expert gate/up projection
( `shared_expert.gate_up_proj` ). At _N_ =1024, cuBLASLt’s default transpose-layout ( `TN` ) general matrix-vector

multiplication (GEMV) kernel achieved only **295 GiB/s** (13 _._ 24 _µ_ s), whereas adding a single column ( _N_ =1025)
jumped effective bandwidth 2 _._ 90 _×_ to **855 GiB/s** (4 _._ 58 _µ_ s; Figure 6b). Padding or concatenating weights

introduced numerical drift and was discarded. Instead, the worker retained a transposed weight view exclusively
for that projection at small batch sizes ( _M_ _≤_ 4, costing 160 MiB per replica) to dispatch a bit-exact transposedweight ( `NNT` ) kernel.


Table 4: **Whitelisted GEMV shape-cliff fix vs. failed blind generalization across GEMV families on** `vLLM` **.** The
exact same bit-exact transpose mechanism wins when scoped to the _N_ =1024 cliff and fails when generalized

without per-layer measurement.



**Candidate Scope** **Microkernel /**

**Cost**



**Paired End-to-End**

**Effect**



**Verification Verdict**



Whitelisted projection

( `shared_expert.gate_up_proj`,

_M_ _≤_ 4)


Generalized to 5 additional GEMV

families (variant A)


Generalized to 5 additional GEMV

families (variant B)



1 _._ 96–2 _._ 49 _×_
(160 MiB/replica)


Extra transpose

views


Startup layout

error



+2 _._ 65% **throughput** **Merged** (bit-exact parity)


_−_ 8 _._ 90% regression **Rejected** (Gate 2 paired stats)


Startup crash **Rejected** (Gate 2 crash guard)



Table 4 shows why verification matters as much as discovery: scoping the transposed view strictly to the
measured _N_ =1024 cliff delivered a bit-exact end-to-end gain, whereas two attempts to generalize it across

five additional GEMV families regressed throughput or crashed and were blocked by Gate 2.


13

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**5.3** **Recovering Valid Kernel Gains After a Batch Rollback**


In colocated RL, rollout weights refresh in place after every policy update. Naive fusion of the linear-attention
query-key-value-gate ( `QKVZ` ) and recurrent-decay ( _β_ / _α_ ) projections copied parameters into a fused matrix

that silently went stale on step 1 (producing large logprob drift) or broke CUDA graph capture. After two

rejected attempts, a worker allocated a single contiguous weight buffer and pointed the original parameter

tensors to zero-copy row views (Figure 6c), so in-place weight synchronization refreshed the fused GEMM
transparently at every step for only 7 _._ 5 MB of metadata overhead.


Shortly after merging alongside two other patches, Gate 4’s periodic whole-step check hit a `CUDA` out-of-memory

failure during colocated engine wake-up, and StackEvolve automatically reverted the entire three-patch batch.

Rather than abandoning the kernel work—reflecting StackEvolve’s separation between repairable engineering

crashes and falsified mechanisms (Section 2.4)—a different worker audited the rollback ledger and separated
each patch’s memory footprint: the zero-copy rollout kernels added only 7 _._ 5 MB, whereas a sibling optimizeroffload patch had retained 35 _._ 95 GB per rank of GPU staging buffers past phase offload. Stripping the offending
offload patch allowed the zero-copy fusion to re-land cleanly, reducing paired rollout latency by 3 _._ 0% and

passing subsequent whole-step checks without error.


**6** **Long-Horizon Learning Parity**


Our optimization goal is systems speedup with _no measurable learning degradation_ . Because short-window

gradient and logprob checks can miss slow drift that compounds over dozens or hundreds of RL updates, we

verify long-horizon learning outcomes across matched baseline-versus-evolved pairs on both **long-context**

**multi-turn coding-agent RL** ( `SWE-Smith` ) and a zero-sandbox **200-step math RL** control (Table 5; multi-turn

rollout KL diagnostics appear in Appendix A2).


**6.1** **Multi-Turn Coding-Agent RL Parity and Stability**


Table 5A–B reports fixed-denominator evaluations across five software-engineering ( `SWE-bench` variants)
and algorithmic suites—including `LiveCodeBench` `Lite` `(LCB-test6)` and `LeetCode-228` (protocol in Appendix A3). On our primary matched **Qwen3.5-35B-A3B** comparison, 4-run fixed-denominator `SWE-Pro` `730`
evaluations show that the evolved `verl` stack matches the frozen baseline at Step 66 (44 _._ 32% vs. 44 _._ 42%,

_−_ 0 _._ 10 percentage points (pp); +11 _._ 00 pp over Step-0 initialization). In addition, rollout-side speculative MTP
( _k_ =3) and selective routed-expert FP8 preserve BF16 rollout-to-actor alignment (0 _._ 00128 vs. 0 _._ 00132 mean

multi-turn PPO KL, zero ratio _>_ 3 outliers; Appendix A2) with the learner in BF16/FP32.


As an additional multi-turn stability check under MTP ( _k_ =3), 66 full-context coding-agent steps on dense

**Qwen3.5-9B** using preserve-thinking chat formatting (template protocol and Step-0 SWE reference scores

in Appendix A3) achieve strong Step-66 accuracy across all five suites—climbing from Step-0 initialization
to 30 _._ 27% (+16 _._ 3 pp) on `SWE-Pro` `730`, 56 _._ 60% (+18 _._ 6 pp) on `SWE-Verified` `500`, and 39 _._ 33% (+24 _._ 7 pp) on
`SWE-Multilingual` `300`, alongside 48 _._ 00% on `LCB-test6` and 48 _._ 68% on `LeetCode-228` .


**6.2** **Cross-Domain Long-Horizon Control:** **200-Step 32k Math RL**


To test whether the evolved `verl` stack also sustains matched-accuracy convergence over 200 continuous

Group Relative Policy Optimization (GRPO) updates without external sandbox confounding, we compare the
frozen baseline against the evolved MTP ( _k_ =3) stack on `DAPO-Math-17k` (32k response horizon) using dense

**Qwen3.5-9B** on an 8-GPU node (routed-expert FP8 is inactive on dense models). Across three competition

mathematics benchmarks— `AIME` `2024` (30), `AIME` `2025` (30), and `HMMT` `Feb` `2025` (30)—with 64 deduplicated

rollouts per problem (1,920 distinct responses per benchmark; Figure 7 and Table 5C), mean step wall time
drops from 374 _._ 53 to 227 _._ 28 s ( **1.65** _×_, saving 65 _._ 4 GPU-hours: 166 _._ 5 _→_ 101 _._ 0 GPU-h; effective throughput
1 _._ 81 _×_, 8 _,_ 169 _→_ 14 _,_ 759 tok/s). Training reward tracks closely across all 200 steps (0 _._ 7375 baseline vs. 0 _._ 7355
evolved; final 20 steps 0 _._ 7754 vs. 0 _._ 7914), and Step-200 deduplicated Macro Avg@64 converges to **75.36%**
evolved versus **75.40%** baseline (a difference of two responses out of 5,760, _−_ 0 _._ 035 pp; Macro Maj@64 88 _._ 89%
vs. 87 _._ 78%). Across all 200 training steps, mean truncation matches closely (5 _._ 72% evolved vs. 5 _._ 74% baseline;
final 20 steps 1 _._ 95% vs. 1 _._ 78%; decoding protocol in Appendix A3), confirming matched training truncation

behavior and evaluation accuracy.


14

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Table 5: **Long-horizon learning outcomes across multi-turn coding-agent RL and a 200-step zero-sandbox**

**math** **RL** **control.** Coding suites use fixed full denominators and are reported per suite (overlap audit in

Appendix A3). Math scores use 64 distinct responses per problem (1,920/suite).


**A. 35B-A3B Matched Long-Horizon Coding Trajectory (** `SWE-Pro` `730` **, 4-Run Fixed Denominator)**


**System** **Step 0 (Init)** **Step 66** ∆ **vs. Base** **66-Step Evaluation Summary**


35B-A3B Baseline 33.32% 44.42% Ref. Matched 66-step baseline control (+11 _._ 10 pp vs. init)
**35B-A3B Evolved** **33.32%** **44.32%** _−_ **0.10 pp** **Matches baseline at Step 66 (** +11 _._ 00 **pp vs. init)**


**B. Full Five-Suite Coding Coverage (** `SWE-Smith` **; Fixed Full Denominators)**


**Model / System** **Step** **SWE-Pro (730)** **SWE-Ver. (500)** **Multiling. (300)** **LCB-test6 (175)** **LeetCode-228** **Coverage / Role**


35B-A3B Base init 0 33.32% 56.80% 38.33% 62.86% 58.77% Full 5/5 init reference

35B-A3B Baseline 66 44.42% 62.60% 52.33% 63.43% 60.53% Full 5/5 baseline control
**9B (think-fmt.)** _[‡]_ **+ MTP** **66** **30.27%** **56.60%** **39.33%** **48.00%** **48.68%** **Stable 5/5 MTP convergence**


**C. Cross-Domain Long-Horizon Control:** **200-Step Dense Math RL (Qwen3.5-9B,** `DAPO-Math-17k` **, 32k, MTP** _k_ =3 **)**


**System / Checkpoint** **Run Mean Step** **Eff. Tok/s** **AIME 24** **AIME 25** **HMMT 25** **Macro Avg@64** **Macro Maj@64**


Base init (Step 0) Init Init 71.82% 65.36% 55.00% 64.06% 87.78%

Baseline (Step 200) 374.5 s 8,169 83.85% 76.61% 65.73% **75.40%** 87.78%

**Evolved + MTP (Step 200)** **227.3 s (1.65** _×_ **)** **14,759 (1.81** _×_ **)** **84.69%** **75.99%** **65.42%** **75.36%** **88.89%**

_‡_ Dense Qwen3.5-9B using preserve-thinking chat formatting (Appendix A3). 200-step mean training truncation is 5 _._ 74%

Baseline vs. 5 _._ 72% Evolved (protocol in Appendix A3).



**(a) 200-Step 9B Math RL Training Dynamics (10-Step Rolling Mean)**



500


400


300


200


0.8


0.6


0.4


0.2



![](../images/source-p15-1.png)



**(b) Step-200 Competition Math Parity (5,760 Responses)**



|Col1|Col2|Step 0 → 120 → 200 Macro Avg@64:<br>Base: 64.06% → 74.79% → 75.40% | Evolved: 64.06% → 73.61% → 75.36%<br>(Base 4,343 vs. Evolved 4,341 / 5,760 correct; train trunc. 5.74% vs. 5.72%)|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|
|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|**83.9**<br>**84.7**<br>~~**76.6**~~<br><br><br><br>**87.8**<br>**88.9**|||||
|||||~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|||||
|||||~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|~~**76.0**~~<br>**65.7**<br>**65.4**<br>~~**75.4**~~<br>~~**75.4**~~|||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||Ba<br>Evo|eline<br>lved (|Step<br> Step 2|200;<br> 00; 1|166.5<br>  01.0|GPU-<br>  GPU-h|GPU-<br>  GPU-h|h)<br>  )|


**AIME 24**
**Avg@64**



**AIME 25**
**Avg@64**





**HMMT 25**

**Avg@64**





**Macro**
**Avg@64**



![](../images/source-p15-2.png)



25 50 75 100 125 150 175 200
**RL Training Step (Qwen3.5-9B, 32k Context, 8-GPU)**



100


80


60


40


20


0



**Macro**
**Maj@64**



Figure 7: **Cross-domain** **200-step** **9B** **math** **RL** **control** **dynamics** **and** **Step-200** **parity** **(5,760** **graded**

**responses).** (a) Ten-step rolling means (with raw per-step traces) of step wall time (top) and training

reward (bottom) across 200 steps on an 8-GPU node. (b) Step-200 deduplicated evaluation accuracy across

AIME 2024/2025, HMMT Feb 2025, Macro Avg@64, and Macro Maj@64.


**7** **Cross-Stack Transfer of the Verification Core**


We deployed the same frozen verification core across two additional Qwen3.5-35B-A3B stacks: standalone

`vLLM` `0.19.1` serving (142 proposals) and `Slime` multi-turn coding RL pairing Megatron-LM with SGLang (32

audited proposals; 146 proposals and 10 merges overall).


**7.1** **Standalone** `vLLM` **Serving and 65K Numerical Parity Attribution**


On mature stock `vLLM`, steady-state serving gains came from three landed optimizations: two pure-AI kernel
patches (axis-corrected MoE Triton tiles, +1 _._ 18% paired; and the _N_ =1024 cuBLASLt GEMV fix from Section 5.2,
+2 _._ 65% paired) and a piecewise compilation bundle (+12 _._ 90% paired). That bundle combines an AI-authored

opaque PyTorch custom-operator wrapper for `GemmaRMSNorm` (preventing a compile-time fallback that silently
de-fused _∼_ 81 norms into _∼_ 800 eager ops; Appendix A5) with an upstream FLA tracing backport and piecewise
compilation configuration. Together, these changes lifted warm steady-state throughput by **1.214** _×_ (1 _,_ 772 _._ 6 _→_


15

StackEvolve: Autonomous Optimization of AI Systems Technical Report


2 _,_ 152 _._ 4 tok/s; 1 _._ 194 _×_ paired), cutting prefill time 2 _._ 36 _×_ and median (p50) time-to-first-token (TTFT) at
concurrency _C_ =1 by 3 _._ 03 _×_ .


To test external generalization cleanly, we evaluated five public serving workloads plus the auxiliary search

workload with explicit `POST` `/reset_prefix_cache` flushes between concurrency tiers (preventing cross-tier

cache carryover; five-workload serving matrix in Appendix A5). Under matched eight single-GPU replicas
(8 _×_ TP1, tensor parallelism TP=1, automatic prefix caching (APC) disabled; Figure 8a), the evolved configura
tion won **5/5 standard workloads** (1 _._ 029 _×_ –1 _._ 071 _×_, geomean **1.041** _×_ : 60 _._ 245 _→_ 57 _._ 878 s) and **1.277** _×_ on
the auxiliary search workload (8 _._ 964 _→_ 7 _._ 022 s). Even against an unmatched cross-topology baseline running
four two-GPU replicas (4 _×_ TP2) with APC enabled (58 _._ 892 s geomean), the evolved 8 _×_ TP1 (APC-off) stack still
leads overall (1 _._ 018 _×_, 57 _._ 878 s), while recovering +4 _._ 0% over matched APC-off stock `vLLM` on shared-prefix
65K `SWE-Pro` (55 _._ 29 _→_ 53 _._ 17 s; Table 12).



**ShareGPT mixed**


**SWE-Pro 65K**


**Input/output length grid**


**Coding long-prefix**


**Math long-CoT**


**5-Workload Geomean**


**Auxiliary search load***


**SWE-65K vs. 4×TP2+APC†**



**(a) vLLM Generalization & Cross-Topology Boundary**

|Col1|Col2|1.0<br>1.040×<br>1.036×<br>1.030×<br>1.029×<br>1.041×|71×|Col5|Col6|
|---|---|---|---|---|---|
|**0.9**|**35×**|||**1.**|**277×**|
|**0.9**|**35×**|||||



0.90× 1.00× 1.10× 1.20× 1.30×
**Workload Speedup (Stock Time ÷ Evolved Time)**


_*Aux. search load excl. from 5-suite geomean. †Cross-topology comparator (stock 4×TP2+APC)._



**Stock repeat / restart**

**(same config)**



**Custom BF16 kernels**

**(torch.compile off)**



**Stock vLLM batching**

**(C=8 vs. C=1)**



**Custom + torch.compile**

**(same topology)**



**Stock topology + APC**

**(TP1 off vs. TP2 on)**



**(b) 65K Execution-Path Numerical Parity Attribution**

|0.000 (<br>0.000 (|bit-exact ·<br>bit-exact ·|Top-1 100<br>Top-1 100|.0%)<br>.0%)|22.<br>2<br>2|82 (Top-1 96.3% all / 93.0% >16k)<br>3.70 (Top-1 90.3%)<br>4.14 (Top-1 90.2%)|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||



0 5 10 15 20 25
**Max |Δ logprob| Across 71,971 Tokens (16 65K Probes)**



Figure 8: **On mature** `vLLM` **, StackEvolve wins 6/6 matched-topology workloads and isolates 65K logprob**

**drift** **to** **batching,** **topology/APC,** **and** **compilation** **rather** **than** **custom** **kernels.** (a) Matched-topology
(8 _×_ TP1, APC-off) workload speedups (stock time _÷_ evolved time) after prefix-cache resets alongside the

cross-topology 4 _×_ TP2+APC comparator (where APC-on favors shared-prefix SWE-65K while our patches still
gain +4 _._ 0% over matched APC-off; `Math` `long-CoT` uses chain-of-thought prompts). (b) Maximum absolute

logprob difference and top-1 agreement across 16 teacher-forced 65K probes (71,971 tokens, BF16).


**Execution-Path** **Numerical** **Parity** **at** **65K** **Context.** Infrastructure teams often treat batch concurrency,

tensor/data parallelism (TP/DP) topology, prefix caching, and compilation as semantics-invariant switches

once BF16 weights match. Testing 16 fixed-token teacher-forced 65K `SWE-Pro` probes (71,971 tokens total,
Figure 8b) reveals a sharper picture. Within a single stock `vLLM` configuration, repeated runs are bit-exact
(0 _._ 000000). Disabling `torch.compile` while keeping our custom MoE and GEMV BF16 kernels is also **bit-exact**
**(** `0.000000` **, 100.0% top-1 match)** across all 16 probes. By contrast, raising concurrency from _C_ =1 to _C_ =8

on _unmodified stock_ `vLLM` produces max _|_ ∆logprob _|_ = 22 _._ 82 (96 _._ 3% overall top-1 agreement; 93 _._ 03% on longhistory tokens _>_ 16k). Jointly switching topology and prefix caching produces 24 _._ 14 (90 _._ 18% overall top-1;
88 _._ 91% shared-prefix), and enabling `torch.compile` in the evolved stack stays within the same divergence
envelope (23 _._ 70, 90 _._ 34% top-1) as stock `vLLM` ’s own concurrency and topology switches (22 _._ 82–24 _._ 14).


**7.2** **Cross-Architecture Transfer to** `Slime` **(Megatron + SGLang)**


Porting StackEvolve to `Slime` (3D-parallel Megatron-LM plus SGLang) on full-context multi-turn coding tests

whether the unchanged verification core generalizes across structurally distinct training and serving engines.
In the initial profiling snapshot (5 _,_ 462 _._ 2 s/step), actor updates consume 47 _._ 9% (2 _,_ 616 _._ 8 s), external sandboxes
26 _._ 4% (1 _,_ 444 _._ 4 s), and rollout generation 23 _._ 3% (1 _,_ 274 _._ 7 s), whereas weight synchronization takes just 0 _._ 9%
(47 _._ 7 s). Across this rapid transfer campaign, StackEvolve landed **10** **verified** **merges** **spanning** **all** **three**


**subsystems** (8 Megatron actor, 1 SGLang rollout, and 1 environment adapter; initial 4-merge audit cutoff in

Table 2 and full per-merge breakdown in Appendix A1).


The verified optimizations span all three stages: in the environment adapter, a host-side incremental suffix
byte-pair encoding (BPE) tokenizer cut 213k-history re-tokenization **255** _×_ (562 _→_ 2 _._ 2 ms; _−_ 84 _._ 0% paired


16

StackEvolve: Autonomous Optimization of AI Systems Technical Report


environment latency, 6 _._ 23 _×_ ) without touching frozen containers; in SGLang rollout replay, enabling longestprefix-match routing ( `–sglang-schedule-policy` `lpm` ) cut generation latency **13.1%** (139 _._ 4 _→_ 121 _._ 1 s; 1 _._ 15 _×_

throughput); and in Megatron actor updates, tensor- and context-parallel (TP+CP) zero-loss-mask compaction

(with a zero-contribution autograd guard preventing empty-CP-rank collective deadlocks), zero-advantage


forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and a compact LM
head compressed 8-GPU actor replay (2 _._ 89M tokens) by **6.58** _×_ (118 _._ 1 _→_ 17 _._ 94 s) while cutting peak VRAM by
24 _._ 6 GiB/GPU (70 _._ 4 _→_ 45 _._ 8 GiB). In same-node colocated paired whole-step verification after merge 6 (128
multi-turn episodes, all evidence and parity checks passing), StackEvolve achieved **1.40** _×_ whole-step speedup
(4 _,_ 135 _._ 5 _→_ 2 _,_ 951 _._ 7 s), **1.53** _×_ non-environment speedup (3 _,_ 803 _._ 7 _→_ 2 _,_ 487 _._ 8 s), and **1.71** _×_ Megatron actor

speedup (3 _,_ 257 _._ 3 _→_ 1 _,_ 901 _._ 7 s; 18 _._ 8k _→_ 31 _._ 5k tok/s); the next four merges further trimmed VRAM and lifted
actor throughput to 33 _._ 1k tok/s (2 _,_ 928 _._ 2 s/step; recurring cross-stack lessons in Appendix A5).


**7.3** **Search Compute Economics and Fleet Payback**


Autonomous systems optimization only pays off if verified end-to-end speedups amortize the GPU compute

spent searching and benchmarking. Under the paired-benchmark accounting in Table 2 (Appendix A6), search

consumed **953.5 GPU-h** on `verl`, **409.1 GPU-h** on `vLLM`, and **97.8 GPU-h** on `Slime` ( **1,460.4 GPU-h** total,
alongside 478 _._ 5 mean GPU-hours avoided by Gate 1 static prechecks; Figure 9a). On the unified `Slime` harness,
queue-wall overhead above paired subsystem compute fell below 2% (99 _._ 3 vs. 97 _._ 8 GPU-h), and `verl` hit 4 _._ 04 _×_
learner speedup within _∼_ 298 GPU-h (proposal 54), with subsequent budget compounding rollout-stage gains

across MTP, selective MoE-FP8, and serving kernels.


To evaluate amortization independently of cluster size, every GPU-hour spent running an evolved stack at
speedup _S_ _>_ 1 avoids ( _S −_ 1) baseline GPU-hours, so search breaks even after _C_ break = _C_ search _/_ ( _S −_ 1) evolved
GPU-hours—or _D_ break( _N_ ) = _C_ search _/_ (24 _N_ ( _S −_ 1)) days on an _N_ -GPU fleet assuming identical per-GPU savings
(Figure 9b). On our primary **coding-agent RL** workload at the balanced paired whole-step speedup ( _S_ =2 _._ 32 _×_

per training step; 2 _._ 18 _×_ token-normalized), paired-benchmark search compute (953 _._ 5 GPU-h) breaks even
after **722 GPU-hours** of evolved training— **3.76 days on a single 8-GPU node** ( **2.37 days** at the 3 _._ 09 _×_ snapshot
speedup), or **0.47 days** on a 64-GPU cluster (and under one day on 64 GPUs at _S_ =2 _._ 32 _×_ even under the
broader queue-wall estimate in Appendix A6). On `vLLM` (409 _._ 1 GPU-h), warm steady-state _S_ =1 _._ 214 _×_ breaks
even after 1 _,_ 912 GPU-hours ( **9.96 days** on one 8-GPU node; **1.24 days** on 64 GPUs). An evolved training or
serving stack acts as _reusable infrastructure_ rather than a one-off job tune: once initial search breaks even,

verified stack optimizations transfer across runs and models at zero marginal search cost, as directly observed

when reusing the evolved `verl` stack unchanged on dense 9B coding RL and 200-step dense 9B math RL
( _S_ =1 _._ 65 _×_, saving 65 _._ 4 GPU-h per 8-GPU run).



50


20


10


5


2


1


0.5


0.2


0.1



**(b) Fleet Compute Payback Break-Even Curve**

|Col1|Col2|Col3|Col4|Col5|Coding RL brea|ak-even = 722 GPU-|-h|
|---|---|---|---|---|---|---|---|
||||||~~**Coding RL bre**~~<br>**• 1× 8-**<br>**• 8 nodes (**|~~** k-even = 722 GPU**~~<br>** GPU node: 3.76 day**<br>**  64 GPUs): 0.47 day**|~~**   h**~~<br>**   s**<br>**   s**|
|||||||||
|||||||||
|||||||||
|||||||||
||verl 262k RL · 95<br>verl 262k RL · 95<br>vLLM warm · 409<br>vLLM 5-suite geo|h (S=3.09× snapsho<br>  4h (S=2.32× paired; 3<br>  h (S=1.21×; 9.96 d @<br> mean · 409h (S=1.04|t; 2.37 d @ 8 GPUs)<br>    .76 d @ 8 GPUs)<br>    8 GPUs)<br>   1×; 6.51 d @ 64 GP|s)||||



8 16 32 64 128 256
**Fleet Size** _N_ **(GPUs,** log2 **Scale)**



1000


800


600


400


200


0



**(a) Paired Search Compute vs. Static Filtering Savings**


|Paired benchmark GPU-h (Table 2)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|
|||||||
|||||||
|||**409.1**|**409.1**|**409.1**|**409.1**|
|||~~**352**~~|~~**352**~~|||
||||||**77**<br>**97.8**<br>**50**|



**verl 262k RL**
**(297 proposals)**



**vLLM 8-GPU**
**(142 proposals)**



**Slime 262k RL**
**(32 proposals)**



Figure 9: **Paired search compute versus static filtering savings and fleet payback scaling.** (a) Completed

paired subsystem benchmark GPU-hours across all three stacks (Table 2; Appendix A6) alongside mean GPUhours saved by Gate 1 zero-GPU static prechecks. (b) Fleet break-even days _D_ break( _N_ ) = _C_ search _/_ (24 _N_ ( _S −_ 1))
across 8 to 256 GPUs.


17

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**8** **Related Work and Conclusion**


**8.1** **Related Work**


We position StackEvolve along three axes that distinguish autonomous infrastructure systems: _what is evaluated_,
_who controls the evaluator_, and _what updates during a run_ (Table 6).


Table 6: **Comparison of StackEvolve with autonomous code, kernel, and self-improving agent frameworks.**


**Framework** **Target Scale** **What Evolves** **Evaluator Control** **Drift / Rollback Guard** **Long-Horizon RL Eval**


FunSearch / AlphaEvolve [1, 7] Algorithms, isolated kernels Target functions Frozen deterministic Single-node deterministic Not applicable

ADRS / KernelAgent [2, 3] Systems algorithms, GPU kernels Target code / kernels Frozen benchmark Fixed harness Isolated / short-horizon

GLM Infra Agent [8] Serving Serving code Harness-gated Single-stack Serving only

EvoTrainer [9] RL training capability Policy + RL harness Co-evolved Task reward Capability-focused

DGM / Hyperagents [10, 11] Agent coding benchmarks Agent code / meta-loop Benchmark harness Archive selection Coding benchmarks

PACEvolve / ACE [12, 13] Context / search evolution Non-parametric memory Fixed benchmark Search regularization Short-horizon / non-RL

**StackEvolve (this work)** **Long-ctx RL + 8-GPU serving** **Target code + read-only context** **Frozen harness + isolated review** **AB/BA EB-** _t_ **+ Gate-4 rollback** **200-step 9B math + 35B coding**


**Autonomous** **Optimization** **of** **Code** **and** **AI** **Systems.** FunSearch [7], AlphaEvolve [1], ADRS [2], Ker
nelAgent [3], and GLM’s Infra Agent [8] demonstrate that LLM-guided search can accelerate algorithms,

isolated GPU kernels, and serving components under executable evaluators, while EvoTrainer [9] co-evolves RL

policies and harnesses to improve task capability. StackEvolve extends autonomous code search to sustained,

semantics-preserving efficiency evolution across live, untruncated long-context distributed RL training stacks

( `verl` [4], `Slime` ) and multi-GPU serving ( `vLLM` ), where external sandbox drift, colocated phase transitions,


and long-horizon RL convergence dominate.


**Autonomous Experimentation, Self-Improvement, and Memory.** AI Scientist-v2 [14], AIDE [15], Curie

[16], RSI-Master [17], AutoScientists [18], and EvoScientist [19] structure automated research via tree search,

controlled transitions, and multi-agent graphs, building on classical multi-fidelity screening [20–22] alongside

recent multi-fidelity LLM configuration search [23] and simulator-assisted exploration [24]. Self-modifying
agent lines—STOP [25], SICA [26], the Darwin Gödel Machine [10], Hyperagents [11], AIDE [2] [27], and
R [2] Flow [28]—allow agents to modify their own code or meta-procedures, while Reflexion, AWM, ACE,

ReasoningBank, PACEvolve, PACEvolve++, and RRSI adapt base models through non-parametric memory,

search regularization, or test-time advisor learning [12, 13, 29–33]. In StackEvolve, agent weights and the

verification kernel stay fixed within a run; only target code and read-only context evolve.


**Reliable** **Evaluation** **and** **Anti-Exploitation.** Methodological work in systems benchmarking [34], few
run RL evaluation [35], and adaptive data analysis [36] warns against noisy point estimates and repeated

holdout queries. More recently, PaperBench [37] and RSIGym [38] advance rubric-validated and permission
controlled agent evaluation environments, while PostTrainBench [39], BenchGuard [40], and Rollout Cards

[41] document evaluator exploitation and advocate provenance auditing. StackEvolve operationalizes these

principles in executable code through isolated agent worktrees, evidence-only review, fixed-denominator

AB/BA testing, and post-merge rollback.


**8.2** **Future Work**


Building on our 8-GPU deployments across three target stacks, two directions naturally extend StackEvolve.

First, applying the same frozen verification core to multi-node RL clusters, additional training and serving

engines, and broader model families will test how verification contracts scale across inter-node collectives

and heterogeneous hardware. Second, training specialized systems-optimization agents on verified evolution

trajectories alongside automated adapter synthesis can turn accumulated optimization experience into reusable

capability across future AI infrastructure.


**8.3** **Conclusion**


Can coding agents autonomously optimize real-world AI systems without chasing cluster noise or introducing

silent regressions? Our evidence across 471 proposals on three live 8-GPU stacks demonstrates that they

can—provided the loop treats every proposed patch as untrusted until proven under frozen contracts. When

shared infrastructure drifts across runs and dozens of patches win timing benchmarks while silently violating

numerical or service invariants, sustained progress depends less on prompting smarter code generators


18

StackEvolve: Autonomous Optimization of AI Systems Technical Report


than on building a disciplined, isolated measurement and verification substrate around them. By coupling

profile-guided, failure-aware multi-agent exploration with an isolated four-gate verification core, empirically

validating small-sample sequential statistics against real multi-block replays, turning every verified outcome

into read-only search context, and reporting each gain under its exact measurement protocol, StackEvolve

turns autonomous code search into a practical, reusable systems-engineering framework across distributed RL

training and multi-GPU serving.


**References**


[1] Alexander Novikov, Ngân Vu, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner,˜


Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail

See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej

Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery, 2025. URL `[https://](https://arxiv.org/abs/2506.13131)`
`arxiv` _._ `[org/abs/2506](https://arxiv.org/abs/2506.13131)` _._ `13131` . arXiv preprint arXiv:2506.13131.

[2] Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, Shubham Agarwal, Mert Cemri, Bowen Wang, Alexander


Krentsel, Tian Xia, Jongseok Park, Shuo Yang, Jeff Chen, Lakshya Agrawal, Ashwin Naren, Shulu Li,

Ruiying Ma, Aditya Desai, Jiarong Xing, Koushik Sen, Matei Zaharia, and Ion Stoica. Let the Barbarians In:
How AI Can Accelerate Systems Performance Research, 2025. URL `https://arxiv` _._ `[org/abs/2512](https://arxiv.org/abs/2512.14806)` _._ `14806` .

arXiv preprint arXiv:2512.14806.

[3] Kaiming Cheng, Laura Wang, Jack Khuu, Mark Saroufim, Wenyuan Chi, Jiannan Wang, and Joe Isaac

son. KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration, 2026.
URL `https://pytorch` _._ `[org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)`
`[multi-agent-orchestration/](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)` . PyTorch Blog, March 2026.

[4] Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin


Lin, and Chuan Wu. HybridFlow: A Flexible and Efficient RLHF Framework, 2024. URL `[https:](https://arxiv.org/abs/2409.19256)`
`//arxiv` _._ `[org/abs/2409](https://arxiv.org/abs/2409.19256)` _._ `19256` . arXiv preprint arXiv:2409.19256.

[5] Wei Fu, Jiaxuan Gao, Xujie Shen, Chen Zhu, Zhiyu Mei, Chuyi He, Shusheng Xu, Guo Wei, Jun Mei, Jiashu


Wang, Tongkai Yang, Binhang Yuan, and Yi Wu. AReaL: A Large-Scale Asynchronous Reinforcement
Learning System for Language Reasoning, 2025. URL `https://arxiv` _._ `[org/abs/2505](https://arxiv.org/abs/2505.24298)` _._ `24298` . arXiv

preprint arXiv:2505.24298.

[6] Gordon K. Smyth. Linear Models and Empirical Bayes Methods for Assessing Differential Expression in

Microarray Experiments. _Statistical Applications in Genetics and Molecular Biology_, 3(1):1–25, 2004. doi:
10 _._ 2202/1544-6115 _._ 1027.

[7] Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog, M. Pawan


Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming Wang, Omar Fawzi, Pushmeet

Kohli, and Alhussein Fawzi. Mathematical discoveries from program search with large language models.
_Nature_, 625:468–475, 2024. doi: 10 _._ 1038/s41586-023-06924-6. URL `[https://www](https://www.nature.com/articles/s41586-023-06924-6)` _._ `nature` _._ `com/`
`[articles/s41586-023-06924-6](https://www.nature.com/articles/s41586-023-06924-6)` .

[8] Z.ai. Toward Recursive Self-Improvement: How GLM Built Its Own Inference Infrastructure, 2026. URL

`https://z` _._ `[ai/blog/glm-built-its-inference-infrastructure](https://z.ai/blog/glm-built-its-inference-infrastructure)` . Z.ai Blog, September 2026.

[9] Guhong Chen, Yingcheng Shi, Yongbin Li, Binhua Li, Xander Xu, Hu Wei, Shiwen Ni, Min Yang, and Jieping


Ye. EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement
Learning, 2026. URL `https://arxiv` _._ `[org/abs/2606](https://arxiv.org/abs/2606.03108)` _._ `03108` . arXiv preprint arXiv:2606.03108.

[10] Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel Machine: Open-Ended

Evolution of Self-Improving Agents, 2025. URL `https://arxiv` _._ `[org/abs/2505](https://arxiv.org/abs/2505.22954)` _._ `22954` . arXiv preprint

arXiv:2505.22954.

[11] Jenny Zhang, Bingchen Zhao, Wannan Yang, Jakob Foerster, Jeff Clune, Minqi Jiang, Sam Devlin,

and Tatiana Shavrina. Hyperagents, 2026. URL `https://arxiv` _._ `[org/abs/2603](https://arxiv.org/abs/2603.19461)` _._ `19461` . arXiv preprint

arXiv:2603.19461.

[12] Minghao Yan, Bo Peng, Benjamin Coleman, Ziqi Chen, Zhouhang Xie, Shuo Chen, Zhankui He,


Noveen Sachdeva, Isabella Ye, Weili Wang, Chi Wang, Ed H. Chi, Fernando Pereira, Wang-Cheng Kang,

Derek Zhiyuan Cheng, and Beidou Wang. PACEvolve: Enabling Progress-Aware Consistent Evolution,
2026. URL `https://arxiv` _._ `[org/abs/2601](https://arxiv.org/abs/2601.10657)` _._ `10657` . arXiv preprint arXiv:2601.10657.

[13] Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru,


Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun.


19

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models, 2025. URL
`https://arxiv` _._ `[org/abs/2510](https://arxiv.org/abs/2510.04618)` _._ `04618` . arXiv preprint arXiv:2510.04618.

[14] Yutaro Yamada, Robert Tjarko Lange, Cong Lu, Shengran Hu, Chris Lu, Jakob Foerster, Jeff Clune, and


David Ha. The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search,
2025. URL `https://arxiv` _._ `[org/abs/2504](https://arxiv.org/abs/2504.08066)` _._ `08066` . arXiv preprint arXiv:2504.08066.

[15] Zhengyao Jiang, Dominik Schmidt, Dhruv Srikanth, Dixing Xu, Ian Kaplan, Deniss Jacenko, and Yuxiang

Wu. AIDE: AI-Driven Exploration in the Space of Code, 2025. URL `https://arxiv` _._ `[org/abs/2502](https://arxiv.org/abs/2502.13138)` _._ `13138` .

arXiv preprint arXiv:2502.13138.

[16] Patrick Tser Jern Kon, Jiachen Liu, Qiuyi Ding, Yiming Qiu, Zhenning Yang, Yibo Huang, Jayanth


Srinivasa, Myungjin Lee, Mosharaf Chowdhury, and Ang Chen. Curie: Toward Rigorous and Automated
Scientific Experimentation with AI Agents, 2025. URL `https://arxiv` _._ `[org/abs/2502](https://arxiv.org/abs/2502.16069)` _._ `16069` . arXiv

preprint arXiv:2502.16069.

[17] Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, Jiajun Wang, Sijie Chen, Zehui Liu, Yuxin


Zhang, Weicheng Gu, Julian Zhang, Zixing Lei, and Siheng Chen. RSI-Master: Structuring Experiments
to Guide Autonomous Model Improvement, 2026. URL `https://arxiv` _._ `[org/abs/2609](https://arxiv.org/abs/2609.35561)` _._ `35561` . arXiv

preprint arXiv:2609.35561.

[18] Shanghua Gao, Ada Fang, and Marinka Zitnik. AutoScientists: Self-Organizing Agent Teams for Long
Running Scientific Experimentation, 2026. URL `https://arxiv` _._ `[org/abs/2605](https://arxiv.org/abs/2605.28655)` _._ `28655` . arXiv preprint

arXiv:2605.28655.

[19] Yougang Lyu, Xi Zhang, Yuyue Zhao, Konstantinos Papakostas, Xinhao Yi, Shuyu Guo, Wenxiang Hu, Jan


Piotrowski, Jakub Kaliski, Jacopo Urbani, Zaiqiao Meng, Lun Zhou, Zhaochun Ren, and Xiaohui Yan.

EvoScientist: Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery, 2026. URL
`https://arxiv` _._ `[org/abs/2603](https://arxiv.org/abs/2603.08127)` _._ `08127` . arXiv preprint arXiv:2603.08127.

[20] Jasper Snoek, Hugo Larochelle, and Ryan P. Adams. Practical Bayesian Optimization of Machine Learning

Algorithms, 2012. URL `https://arxiv` _._ `[org/abs/1206](https://arxiv.org/abs/1206.2944)` _._ `2944` . arXiv preprint arXiv:1206.2944.

[21] Lisha Li, Kevin Jamieson, Giulia DeSalvo, Afshin Rostamizadeh, and Ameet Talwalkar. Hyperband: A

Novel Bandit-Based Approach to Hyperparameter Optimization, 2016. URL `[https://arxiv](https://arxiv.org/abs/1603.06560)` _._ `org/abs/`
`1603` _._ `[06560](https://arxiv.org/abs/1603.06560)` . arXiv preprint arXiv:1603.06560.

[22] Liam Li, Kevin Jamieson, Afshin Rostamizadeh, Ekaterina Gonina, Moritz Hardt, Benjamin Recht,


and Ameet Talwalkar. A System for Massively Parallel Hyperparameter Tuning, 2018. URL `[https:](https://arxiv.org/abs/1810.05934)`
`//arxiv` _._ `[org/abs/1810](https://arxiv.org/abs/1810.05934)` _._ `05934` . arXiv preprint arXiv:1810.05934.

[23] Taicheng Guo, Nitesh V. Chawla, Olaf Wiest, and Xiangliang Zhang. AutoLLMResearch: Training Research


Agents for Automating LLM Experiment Configuration - Learning from Cheap, Optimizing Expensive,
2026. URL `https://arxiv` _._ `[org/abs/2605](https://arxiv.org/abs/2605.11518)` _._ `11518` . arXiv preprint arXiv:2605.11518.

[24] Tong Zheng, Xidong Wu, Zheng Zhang, Zhankui He, Chaoyi Zhang, Benjamin Coleman, Ruoqiao Wei,


Di Bai, Haolin Liu, Rui Liu, Xue Wang, Yue Zhuan, Wang-Cheng Kang, Renkai Xiang, Heng Huang, Xinwu

Cheng, and Yunsong Guo. Dream-RSI: Recursive Self-Improvement through Evolving Worlds, 2026. URL
`https://arxiv` _._ `[org/abs/2609](https://arxiv.org/abs/2609.14858)` _._ `14858` . arXiv preprint arXiv:2609.14858.

[25] Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. Self-Taught Optimizer (STOP):

Recursively Self-Improving Code Generation, 2023. URL `https://arxiv` _._ `[org/abs/2310](https://arxiv.org/abs/2310.02304)` _._ `02304` . arXiv

preprint arXiv:2310.02304.

[26] Maxime Robeyns, Martin Szummer, and Laurence Aitchison. A Self-Improving Coding Agent, 2025. URL

`https://arxiv` _._ `[org/abs/2504](https://arxiv.org/abs/2504.15228)` _._ `15228` . arXiv preprint arXiv:2504.15228.

[27] Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu, and Zhengyao Jiang. Recursive selfimprovement of AI research agents, 2026. URL `https://arxiv` _._ `[org/abs/2609](https://arxiv.org/abs/2609.26457)` _._ `26457` . arXiv preprint

arXiv:2609.26457.

[28] Mingda Zhang, Qiang Huang, Yanjin Li, Zijia Wang, Qika Lin, Xiaoying Tang, and Tiesunlong Shen. R [2]

Flow: Recursive Self-Improvement via Recursive Skill Evolution, 2026. URL `[https://arxiv](https://arxiv.org/abs/2609.33867)` _._ `org/abs/`
`2609` _._ `[33867](https://arxiv.org/abs/2609.33867)` . arXiv preprint arXiv:2609.33867.

[29] Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, and Shunyu

Yao. Reflexion: Language Agents with Verbal Reinforcement Learning, 2023. URL `[https://arxiv](https://arxiv.org/abs/2303.11366)` _._ `org/`
`[abs/2303](https://arxiv.org/abs/2303.11366)` _._ `11366` . arXiv preprint arXiv:2303.11366.

[30] Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent Workflow Memory, 2024.

URL `https://arxiv` _._ `[org/abs/2409](https://arxiv.org/abs/2409.07429)` _._ `07429` . arXiv preprint arXiv:2409.07429.


20

StackEvolve: Autonomous Optimization of AI Systems Technical Report


[31] Siru Ouyang, Jun Yan, I-Hung Hsu, Yanfei Chen, Ke Jiang, Zifeng Wang, Rujun Han, Long T. Le, Samira


Daruki, Xiangru Tang, Vishy Tirumalashetty, George Lee, Mahsan Rofouei, Hangfei Lin, Jiawei Han,

Chen-Yu Lee, and Tomas Pfister. ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory,
2025. URL `https://arxiv` _._ `[org/abs/2509](https://arxiv.org/abs/2509.25140)` _._ `25140` . arXiv preprint arXiv:2509.25140.

[32] Minghao Yan, Bo Peng, Benjamin Coleman, Ziqi Chen, Zhouhang Xie, Shuo Chen, Zhankui He, Noveen


Sachdeva, Weili Wang, Ed H. Chi, Shivaram Venkataraman, Wang-Cheng Kang, Derek Zhiyuan Cheng,

and Beidou Wang. PACEvolve++: Improving Test-time Learning for Evolutionary Search Agents, 2026.
URL `https://arxiv` _._ `[org/abs/2605](https://arxiv.org/abs/2605.07039)` _._ `07039` . arXiv preprint arXiv:2605.07039.

[33] Peng Xia, Rujun Han, Zifeng Wang, Yanfei Chen, Yufan Zhuang, Yoonho Lee, Chengsong Huang, Han


Yu, Zhongying CuiZhu, Yifei Ming, Huaxiu Yao, Burak Gokturk, Tomas Pfister, and Chen-Yu Lee. RRSI:
Regularized Recursive Self-Improvement of Agent Harnesses, 2026. URL `[https://arxiv](https://arxiv.org/abs/2609.24972)` _._ `org/abs/`
`2609` _._ `[24972](https://arxiv.org/abs/2609.24972)` . arXiv preprint arXiv:2609.24972.

[34] Tomas Kalibera and Richard Jones. Rigorous Benchmarking in Reasonable Time. In _Proceedings of the 2013_

_International Symposium on Memory Management_, pages 63–74, 2013. doi: 10 _._ 1145/2464157 _._ 2464160.
URL `https://kar` _._ `[kent](https://kar.kent.ac.uk/33611/)` _._ `ac` _._ `uk/33611/` .

[35] Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, and Marc G. Bellemare. Deep

Reinforcement Learning at the Edge of the Statistical Precipice, 2021. URL `[https://arxiv](https://arxiv.org/abs/2108.13264)` _._ `org/abs/`
`2108` _._ `[13264](https://arxiv.org/abs/2108.13264)` . arXiv preprint arXiv:2108.13264.

[36] Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth. General
ization in Adaptive Data Analysis and Holdout Reuse, 2015. URL `https://arxiv` _._ `[org/abs/1506](https://arxiv.org/abs/1506.02629)` _._ `02629` .

arXiv preprint arXiv:1506.02629.

[37] Giulio Starace, Oliver Jaffe, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin, Rachel Dias, Evan


Mays, Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan.
PaperBench: Evaluating AI’s Ability to Replicate AI Research, 2025. URL `[https://arxiv](https://arxiv.org/abs/2504.01848)` _._ `org/abs/`
`2504` _._ `[01848](https://arxiv.org/abs/2504.01848)` . arXiv preprint arXiv:2504.01848.

[38] Fanqing Meng, Lingxiao Du, Haocheng Lu, Qiguang Chen, Ziqi Zhao, Zijian Wu, Jiayuan Zhuo, Mengkang


Hu, and Michael Qizhe Shieh. RSIGym: A Flexible Environment for Recursive Self-Improvement, 2026.
URL `https://arxiv` _._ `[org/abs/2610](https://arxiv.org/abs/2610.10310)` _._ `10310` . arXiv preprint arXiv:2610.10310.

[39] Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, and


Maksym Andriushchenko. PostTrainBench: Can LLM Agents Automate LLM Post-Training?, 2026. URL
`https://arxiv` _._ `[org/abs/2603](https://arxiv.org/abs/2603.08640)` _._ `08640` . arXiv preprint arXiv:2603.08640.

[40] Xinming Tu, Tianze Wang, Yingzhou Lu, Kexin Huang, Yuanhao Qu, and Sara Mostafavi. Who Guards

the Benchmarks? Automated Auditing of LLM Agent Benchmarks, 2026. URL `[https://arxiv](https://arxiv.org/abs/2604.24955)` _._ `org/abs/`
`2604` _._ `[24955](https://arxiv.org/abs/2604.24955)` . arXiv preprint arXiv:2604.24955.

[41] Charlie Masters, Ziyuan Liu, and Stefano V. Albrecht. Rollout Cards: A Reproducibility Standard for

Agent Research, 2026. URL `https://arxiv` _._ `[org/abs/2605](https://arxiv.org/abs/2605.12131)` _._ `12131` . arXiv preprint arXiv:2605.12131.


21

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**A1** **System Configurations and Verification Modules**


 - **Target Models and Hardware:** All training and serving runs execute on 8-GPU nodes evaluating **Qwen3.5-**

**35B-A3B** (hybrid Gated DeltaNet + 256 routed experts) and **Qwen3.5-9B** (dense, with preserve-thinking

chat formatting for multi-turn coding). Default milestones keep full BF16 precision across all modules,
while selective MoE-FP8 applies blockwise 128 _×_ 128 E4M3 quantization exclusively to inference-side 3D
routed `FusedMoE` GEMMs while keeping Learner, Attention, GDN, MoE routers, LM head, KV cache, and

the MTP drafter (explicitly guarded against quantization) in BF16/FP32. On dense Qwen3.5-9B RL, the
evolved stack executes in BF16 with native MTP ( _k_ =3).

 - `verl` **Milestone Progression:** Frozen tuned BF16 baseline _→_ Kernel & Scheduling Stage (25 AI-authored
BF16 patches) _→_ + Native MTP ( _k_ =3, contract-ratified) _→_ + Selective MoE-FP8 (contract-ratified; perblock replay receipts in Table 7) _→_ Final Release Stack (+ sticky least-loaded episode router + async

local-NVMe checkpointing).

 - **Cross-Stack Scope and** `Slime` **Per-Merge Breakdown:** Standalone `vLLM` `0.19.1` warm baseline _→_ evolved
trunk (4 verified merges: 3 steady-state serving plus 1 persistent-cache startup); `Slime` long-context multi
turn trunk (audit cohort: 32 proposals, 4 merges; extended campaign: 146 proposals, 10 merges): first-fit
decreasing (FFD) packing (+4 _._ 1%), TP+CP compaction (+2 _._ 6%), capacity-bounded bin packing (+9 _._ 4%),
suffix BPE tokenizer ( _−_ 84 _._ 0% env latency / 255 _×_ re-tokenization), zero-advantage backward skip (+45 _._ 3%),
runtime microbatch regrouping (+24 _._ 6%), shared-expert overlap (+4 _._ 5%), compact LM-head (+7 _._ 7% /

_−_ 24 _._ 6 GiB VRAM), SGLang `lpm` rollout ( _−_ 13 _._ 1% latency), and isolated forward skip (+62 _._ 5%; final trunk
max _|_ ∆logprob _|_ = 0 _._ 0158 _≤_ 0 _._ 15).

 - **Verification Core Modules:** The frozen verification core spans 6 modules totaling 3,266 lines of Python:
static AST invariants, zero-dependency Empirical-Bayes moderated- _t_ sequential AB/BA statistics, checksummed evidence bundling isolated from untrusted author notes, symlink-refusing ( `O_NOFOLLOW` ) read-only

mirroring and pre-tool hooks, post-merge whole-step accounting and rollback, and an offline incident

regression suite (17 sanitized fixtures).

 - **Project Page and Artifact Release:** [An interactive project page accompanies this preprint with sanitized](https://chihaya-anon-chan.github.io/StackEvolve/)

case walkthroughs, the 471-proposal audit explorer, and key AI-discovered patch summaries. Subsequent

open-source releases will package the cluster-agnostic StackEvolve verification harness, 3-stack adapters,

and incident regression fixtures alongside the evolved `verl` Qwen3.5 training recipes, the 5-stage ablation
harness, and the upstream `vLLM` `0.19.1` multi-turn alignment guard.


**A2** **Statistical Calibration, Per-Block Ablation Receipts, and FP8 Checks**



**Prior Calibration and Non-Inferiority Variant.** For each benchmark schema, StackEvolve estimates the
empirical noise scale _s_ 0 across recent scale-compatible historical proposals (excluding the candidate under test)
by normalizing each proposal’s within-batch log-ratio variance _s_ [2] [by the exact median] _[ m][χ]_ [2][(][df] _[j]_ [)][ of] _[ χ]_ [2] _[/]_ [df] _[j]_ [—a]




[2] _j_ [by the exact median] _[ m][χ]_ [2][(][df] _[j]_ [)][ of] _[ χ]_ [2]



df _j_ _[/]_ [df] _[j]_ [—a]



median _j_ ( _s_ [2] _j_ _[/m][χ]_ [2][(][df] _[j]_ [))][ (falling]



_χ_ [2] median correction keeping small-df scale estimates well-calibrated: _s_ 0 =



√︂



back to registered A/A null calibration when fewer than three historical anchors exist). Candidates clearing
_t_ eff _>_ 0 and _p_ one _<_ _α/|L|_ ( _α_ =0 _._ 05, nominal tail evaluated via the regularized incomplete-beta Student- _t_
CDF) advance with a Bayes-shrunk gain estimate ( _e_ _[d]_ [¯] _−_ 1) _t_ [2] ef [For memory or stability patches, the same]

1+ _t_ [2] eff [.]
moderated- _t_ machinery supports one-sided non-inferiority testing ( _H_ 0 : _µ_ _≤−δ_ NI vs. _H_ 1 : _µ_ _> −δ_ NI) using
smooth prior-df weighting dfeff = ( _n −_ 1) + _ν_ 0 _s_ [2] 0 _[/]_ [(] _[s]_ [2] 0 [+] _[ s]_ obs [2] [)][.]


**Per-Block Paired Ablation Receipts.** Each paired AB/BA block executes parent ( `A` ) and candidate ( `B` ) backto-back on the identical 8-GPU node with balanced order reversal (one `AB` and one `BA` block per stage), exact

workload conservation, and runtime activation checks. Table 7 records all 10/10 completed 262k-context

ablation blocks, original valid token denominators, and observed MTP acceptance rates; Table 8 records the

balanced 2-block (Block 0 AB + Block 1 BA) same-window whole-step comparison between the frozen BF16

baseline and the final release stack, including full per-block PPO KL and clip-fraction diagnostics; and Table 9

documents the follow-up deterministic 8-GPU multi-turn KL probe.


**Multi-Turn** **Rollout-to-Actor** **KL** **Probe** **(Upstream** `vLLM` `0.19.1` **Concurrency** **Guard).** Following the

Block 1 KL alert above, we audited why single-turn 9B math RL sustained low PPO KL while continuous multi
turn batching elevated rollout-to-actor KL. Code inspection identified an upstream `vLLM` `0.19.1` concurrency

bug under aligned Mamba caching with asynchronous scheduling and MTP: the accepted-token count buffer


22

StackEvolve: Autonomous Optimization of AI Systems Technical Report


Table 7: **Per-Block Full-Context (262k) Paired Ablation Receipts (8-GPU Node, 10/10 Blocks Complete).**

Update rows report actor-update wall time and median normalized latency (ms per 1k original valid tokens);

rollout rows report aggregate request-seconds and observed MTP acceptance rate.


**Ablation Stage** **Phase** **Block (Ord.)** **Orig. Valid Tok** **Parent (s)** **Cand (s)** **Speedup** **Runtime Activation / Median Norm. Latency**


**Compute & mem.** Update Block 1 (AB) 2,133,696 891.065 413.673 2.154 _×_ PASS; FA3 hit, 0 zero-adv skips
Block 2 (BA) 2,389,775 901.868 431.322 2.091 _×_ PASS; median 397 _._ 50 _→_ 187 _._ 18 ms/1k ( **2.124** _×_ )


**Lockstep sched.** Update Block 1 (AB) 2,133,696 412.582 106.911 3.859 _×_ PASS; zero-adv fold & redeal active
Block 2 (BA) 2,389,775 424.497 156.629 2.710 _×_ PASS; median 185 _._ 50 _→_ 57 _._ 82 ms/1k ( **3.208** _×_ )


**Direct update E2E** Update Block 1 (AB) 2,133,696 939.517 154.959 6.063 _×_ PASS; Base _→_ Evolved Learner (BF16+MTP)
Block 2 (BA) 2,389,775 899.197 154.166 5.833 _×_ PASS; median 408 _._ 30 _→_ 68 _._ 57 ms/1k ( **5.955** _×_ )


**BF16 + MTP** Rollout Block 1 (AB) 1,312,277 14487.190 10897.967 1.329 _×_ PASS; MTP acc 66.11%
Block 2 (BA) 1,311,653 14465.505 10865.363 1.331 _×_ PASS; median 11034 _._ 1 _→_ 8294 _._ 2 ms/1k ( **1.330** _×_ ), acc 66.67%


**MoE-FP8 replay** Rollout Block 1 (BA) 1,364,392 11227.421 10052.342 1.117 _×_ PASS; MTP acc 66.37%
Block 2 (AB) 1,364,695 11287.135 10027.922 1.126 _×_ PASS; median 8249 _._ 8 _→_ 7357 _._ 9 ms/1k ( **1.121** _×_ ), acc 66.95%


Table 8: **Balanced Same-Window Paired Whole-Step Evaluation (8-GPU Node, 262k Context, 192 Concur-**

**rency; Frozen Baseline vs. Release Stack).** Both blocks pass evidence, sandbox cleanup, identical input-stream
digest, and finite-gradient checks. Aggregate ratios report cross-block geometric means ( _A/B_ for timings;
_B/A_ for effective throughput).


**Block** **Arm** **Step (s)** **Non-Env (s)** **Actor (s)** **Gen (s)** **Env (s)** **ms/1k Non-Env** **Eff. Tok/h** **KL** max **/ Clip** max **Grad Norm**


Base BF16 1,950.9 1,374.5 881.3 477.7 576.4 636.8 3.98M 0.00190 / 0.00651 0.094
Block 0 (AB)
Release Stack 724.0 490.0 150.0 323.9 234.0 249.5 9.77M 0.00979 / 0.00861 0.116


Base BF16 1,479.7 1,221.3 862.8 342.7 258.5 581.5 5.11M 0.00211 / 0.00548 0.095
Block 1 (BA)
Release Stack 738.6 562.0 198.3 349.3 176.6 276.4 9.91M 0.01314 _[†]_ / 0.00917 0.102


**Geomean Speedup (A / B)** **2.32** _×_ **2.47** _×_ **5.06** _×_ **1.20** _×_ **(external)** **2.32** _×_ **2.18** _×_ **Clip** _≤_ 0 _._ 0092 _≪_ 0 _._ 030 **All fnite**

_†_ On Block 1, evidence, clip-fraction (0 _._ 00917 _≪_ 0 _._ 030), and finite-gradient checks passed (gradient norm 0 _._ 102 vs. 0 _._ 095
baseline), while KLmax = 0 _._ 01314 _>_ 0 _._ 010 triggered the KL monitor and traced to an upstream `vLLM` `0.19.1`

async-scheduling double-remap bug; the one-line alignment guard restores multi-turn mean PPO KL to BF16+MTP sync
parity (0 _._ 00128 vs. 0 _._ 00132, Table 9).


is already reordered during batch condensation and state swapping, then re-indexed a second time during

input preparation before updating the GPU buffer. Table 9 evaluates a one-line alignment guard preventing
that duplicate remap across 16 deterministic multi-turn coding episodes ( _×_ 3 turns, _≈_ 7 _._ 7k tokens): mean
PPO KL drops 19 _._ 1 _×_ on 9B (0 _._ 007165 _→_ 0 _._ 000375; generation 8 _._ 61 _→_ 8 _._ 42 s) and 11 _._ 0 _×_ on 35B Selective
MoE-FP8+MTP (0 _._ 014100 _→_ 0 _._ 001284, matching pure-BF16+MTP synchronous mean KL 0 _._ 001315; generation
9 _._ 81 _→_ 9 _._ 98 s across 7 _,_ 556 vs. 7 _,_ 672 scored tokens), eliminating tokens with an importance ratio above 3 while

keeping MTP, async scheduling, and selective MoE-FP8 intact.


Table 9: **Deterministic** **8-GPU** **Multi-Turn** **Coding** **KL** **Probe** **(16** **Episodes** _×_ **3** **Turns,** _≈_ 7 _._ 7 **k** **Tokens,**
**Aligned** **Mamba** **Caching).** Compares `vLLM` rollout logprobs against BF16 actor logprobs across BF16 and
selective MoE-FP8 arms with and without the alignment guard. `Ratio` _>_ 3 reports the fraction of tokens
whose actor/rollout importance ratio exceeds 3; `TIS` `ESS` denotes Truncated Importance Sampling effective

sample size.


**Model** **Rollout Configuration** **Tokens** **Mean PPO KL** **p99** _|_ ∆ _|_ **Max** _|_ ∆ _|_ **Clip (** 0 _._ 2 **)** **Ratio** _>_ 3 **TIS ESS**


9B (BF16) Frozen Baseline (no MTP) 7,672 0.000711 0.1164 0.3033 0.0008 0.00000 0.9994

9B (BF16) Evolved GDN kernels (no MTP) 7,672 0.000496 0.1156 0.3443 0.0007 0.00000 0.9993

9B (BF16) + MTP ( _k_ =3), Async (unpatched) 7,672 0.007165 0.1467 12.1247 0.0066 0.00013 0.9969
9B (BF16) + MTP ( _k_ =3), Sync 7,672 0.000636 0.1194 0.2765 0.0008 0.00000 0.9993
**9B (BF16)** **+ MTP (** _k_ =3 **), Async + alignment guard** **7,672** **0.000375 (** _↓_ **19.1** _×_ **)** **0.1179** **0.2765** **0.0007** **0.00000** **0.9994**


35B (BF16) Evolved BF16 + MTP ( _k_ =3), Sync 7,502 0.001315 0.2500 1.4885 0.0181 0.00027 0.9964

35B (MoE-FP8) Evolved MoE-FP8 (no MTP) 7,446 0.003449 0.2939 1.1329 0.0283 0.00000 0.9951

35B (MoE-FP8) + MTP ( _k_ =3), Sync 7,672 0.002723 0.3635 4.3445 0.0322 0.00000 0.9937
35B (MoE-FP8) + MTP ( _k_ =3), Async (unpatched) 7,556 0.014100 0.4483 15.9016 0.0389 0.00026 0.9901
**35B (MoE-FP8)** **+ MTP (** _k_ =3 **), Async + alignment guard** **7,672** **0.001284 (** _↓_ **11.0** _×_ **)** **0.3284** **1.0407** **0.0289** **0.00000** **0.9943**


23

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**A3** **Evaluation Protocols and Coding Suites**


 - **9B Math Decoding and Deduplication:** Evaluation on `AIME` `2024` `(30)`, `AIME` `2025` `(30)`, and `HMMT` `Feb`
`2025` `(30)` uses maximum response length 32 _,_ 768 tokens, _T_ =0 _._ 6, nucleus _p_ =0 _._ 95, top- _k_ =20, thinking

enabled, graded via symbolic math verification, audited for 1,920 distinct response texts per benchmark
across all 64 sample indices. Exact Step-200 difference is 4 _,_ 341 _/_ 5 _,_ 760 _−_ 4 _,_ 343 _/_ 5 _,_ 760 = _−_ 0 _._ 0347 pp; across
all 200 training steps, mean training truncation is 5 _._ 74% (baseline) versus 5 _._ 72% (evolved).

 - **Coding** **Suite** **Reporting** **Protocol:** Static manifest inspection confirms `LiveCodeBench` `Lite` `test6`
(175 tasks) and `LeetCode-Test` (228 tasks) share 60 LeetCode problem IDs (60/63 LeetCode items

in `test6` ); suites are therefore reported individually rather than macro-averaged. On 35B Baseline Step 66,
`LeetCode-Test` rises 134 _→_ 138 _/_ 228 (+1 _._ 75 pp, Hard +7 _._ 60 pp).

 - **Qwen3.5-9B Preserve-Thinking Template:** Multi-turn coding evaluations on dense `Qwen3.5-9B` enable
preserve-thinking chat formatting so reasoning traces persist cleanly across tool turns (Step-0 init: 13 _._ 97%
`SWE-Pro` `730`, 38 _._ 00% `SWE-Verified` `500`, 14 _._ 67% `SWE-Multilingual` `300` ; infrastructure error rate _≤_
0 _._ 27%).


**A4** **471-Proposal Audit Breakdown, Complete Memory Telemetry, and 17 Fixtures**


Tables 10 and 11 report the per-stack audit for the 471-proposal audited cohort (December 8, 2026 cutoff)

and the full first-to-second-half memory table across declining and rising categories.


Table 10: **Per-Stack** **471-Proposal** **4-Gate** **Offline** **Audit** **(December** **8,** **2026** **Cutoff).** Seven mutually
exclusive disposition columns sum identically to Total Proposals (65 + 105 + 120 + 85 + 6 + 36 + 54 = 471).
`AB/BA` `Flip` (84) and `G3` `Fast` `Veto` (37) are in-column subsets.


**Target Stack** **Total** **Gate 1 Block** **G1 Saved (h)** **Gate 2 Noise** **AB/BA Flip** **G2 Slow/Crash** **Gate 3 Block** **G3 Fast Veto** **Gate 4 Rollback** **Merged** **Superseded / Preempt.**


`verl` (262k) 297 40 352.2 / 219.0 71 55 83 25 **7** 6 28 44

`vLLM` (8-GPU) 142 16 76.6 / 50.8 31 26 32 58 **28** 0 4 1

`Slime` (262k) 32 9 49.6 / 39.3 3 3 5 2 **2** 0 4 9


**Primary Total** **471** **65** **478.5 / 309.1** **105** **84** **120** **85** **37** **6** **36** **54**

`G1` `Saved` reports Mean / Median GPU-h (totals sum unrounded values); `Superseded` `/` `Preempt.` = proposals

invalidated by concurrent trunk merges (stale rebase), cancelled on elastic-queue preemption, or shelved prior to

completion.


Table 11: **Shared-Context** **Telemetry** **(471-Proposal** **Cohort).** Knowledge-base ( `KB` ) cross-agent rate is
cross-agent divided by parseable structured citations (1 _,_ 022 _/_ 1 _,_ 254, 874 _/_ 1 _,_ 073, 133 _/_ 166). Total non-empty
context recalls: 1,464. First-half to second-half splits are omitted for `Slime` ’s _n_ =32 audit cohort.


**Target Stack** **Knowledge** **Dead-Ends** **Recall Hits (Cross-Run)** **Cross-Agent KB** **Cross-Agent Patch** **Duplicate/Contract (1st** _→_ **2nd)** **Crash/Unit (1st** _→_ **2nd)**


`verl` (262k) 4,321 642 739 (562) 81.5% 51.8% 10.1% _→_ 2.7% 23.0% _→_ 11.4%
`vLLM` (8-GPU) 2,934 525 454 (370) 81.5% 74.6% 14.1% _→_ 8.4% 14.1% _→_ 0.0%

`Slime` (262k) 357 46 271 (single run) 80.1% 83.3%  -  

**17** **Incident** **Regression** **Fixtures.** The offline regression suite replays 17 sanitized fixtures across four
decision surfaces (4 / 4 / 4 / 5): (1) _whole-step_ _failure_ _classification_ (4): transient sandbox teardown and
SSH disconnects (exit code 255) vs. masked candidate `CUDA` `OOM` or Python crashes; (2) _static diff prechecks_
(4): blocking `fp32_output=False` via keyword or dict assignment plus frozen-path edits while passing benign

`fp32_output=True` ; (3) _merge blockers_ (4): blocking failed FP8 drift gates, insufficient-block SLO verdicts,
and opaque diffs missing bound numerical parity; (4) _infrastructure error classification_ (5): retrying busy-pool
signals and SSH drops while rejecting spoofed timeout kills ( `SIGKILL` ) or forged infra-error flags on parity

failures.


**A5** **Additional Cases and Five-Workload Serving Matrix**


**Silent De-Fusion Under** `torch.compile` **(** `vLLM` **).** Enabling piecewise compilation ( `vLLM` mode 3) initially
slowed decode and expanded GPU kernel launches from 1 _,_ 759 _→_ 2 _,_ 752/step because `GemmaRMSNorm` fell back


24

StackEvolve: Autonomous Optimization of AI Systems Technical Report


from fused `forward_cuda` to eager `forward_native` during tracing, expanding _∼_ 81 fused norms across 40 layers into _∼_ 800 eager PyTorch (ATen) ops. Wrapping the fused kernel as an opaque `torch.library.custom_op`
with a fake tensor registration—bundled with the upstream `vLLM` `#40921` Flash Linear Attention (FLA)
`input_guard` backport—cut _C_ =1 median TTFT from 89 _._ 1 to 29 _._ 4 ms (3 _._ 03 _×_ ) alongside +12 _._ 90% warm paired

throughput.


**Four** **Recurring** **Cross-Stack** **Infrastructure** **Lessons.** Across our 471-proposal cohort on hybrid linearattention + MoE stacks, four cross-stack patterns recurred: (i) _execution-path_ _numerical_ _sensitivity_ at 65K
context (Figure 8b); (ii) _single-replica cache cliffs_ under speculative decoding, where raising MTP depth to
_k_ =6 trimmed single-GPU KV capacity by 9 _._ 95% yet dropped hotspot replica prefix hits from 96 _._ 2% to 57 _._ 1%
and spiked queue delay _∼_ 210 _×_ (0 _._ 045 _→_ 9 _._ 48 ms/tok) until co-tuned to _k_ =3; (iii) _colocated phase-ownership_
_leaks_ across train, offload, weight-sync, wake, and sleep transitions (zeroed drafter weights, 35 _._ 95 GB/rank
OOMs, and leaked FP8 configs); and (iv) _3D-parallel collective deadlocks_ under sparse RL skipping, where an
earlier multi-turn trial passed isolated replay (+57 _._ 1%) yet deadlocked for 600 _._ 0 s in an all-to-all collective
( `ALLTOALL_BASE` ) during live multi-turn training because static replay traces had a higher zero-advantage

microbatch share than live multi-turn batches (89 _._ 7% vs. 49 _._ 6%) and contained no empty-CP-rank prompt-only

microbatch.


Table 12: **Five-Workload** `vLLM` `0.19.1` **Serving Matrix (Qwen3.5-35B-A3B, BF16, 8-GPU Node, Post Prefix-**
**Cache Reset, 0 Errors).** Input/output sequence length ( `ISL/OSL` ) grid and Math chain-of-thought ( `Math-CoT` )
are reported alongside three standard suites; the auxiliary search workload (8 _._ 964 _→_ 7 _._ 022 s = 1 _._ 277 _×_ matched

topology) is excluded from the 5-suite geomean.


**Engine / Config** **Topology** **ShareGPT** **Coding Prefix** **Length Grid (ISL/OSL)** **Math-CoT** **SWE-65K** **5-Suite Geo.** **vs. TP2+APC** **Matched Topo.**


Stock `vLLM` (APC on) 4 _×_ TP2 37.98 s 34.72 s 41.59 s 259.76 s 49.73 s 58.892 s 1.000 _×_ Ref. (TP2)
Stock `vLLM` (APC off) 8 _×_ TP1 36.94 s 33.06 s 42.95 s 273.63 s 55.29 s 60.245 s 0.978 _×_ 1.000 _×_
**Evolved** `vLLM` **(APC of** **)** 8 _×_ TP1 **34.50 s** **32.11 s** **41.45 s** **265.99 s** **53.17 s** **57.878 s** **1.018** _×_ **1.041** _×_


**A6** **Operational Costs:** **Async Checkpointing and Payback Scope**


**Async Local-NVMe Checkpointing.** Synchronous shared-filesystem saves stalled preemptible training for
965 _._ 9–970 _._ 4 s on 35B (milestone export up to 2 _,_ 111 s) and 261 _._ 5–671 _._ 1 s on 9B. Our standard-library asyn
chronous checkpointer writes atomically to local NVMe first and streams verified replicas to shared storage in

the background (retaining the latest two full checkpoints). Accounting foreground and background times separately: on 35B, foreground stalls fell to 41 _._ 3–55 _._ 2 s; on 9B Math, to 14 _._ 3–17 _._ 6 s (background sync 237 _._ 6–238 _._ 5 s);
on 9B Coding, to 14 _._ 6–16 _._ 2 s (sync 232 _._ 8 s, BF16 export 152 _._ 5 s).


**Payback Scope and Cluster Overhead.** Table 2 reports completed paired subsystem benchmark compute
under the unified verification harness (953 _._ 5 GPU-h on `verl`, 409 _._ 1 GPU-h on `vLLM`, and 97 _._ 8 GPU-h on `Slime` ;

**1,460.4 GPU-h** total), measuring actual GPU verification cost separately from periodic checkpoints and API

tokens. On the mature unified harness ( `Slime` ), total cluster queue-wall overhead above paired benchmark
compute fell below 2% (99 _._ 3 vs. 97 _._ 8 GPU-h). Earlier elastic-queue `verl` runs incurred additional wall time

from per-proposal whole-step checks and elastic-queue preemptions; even including that broader cluster
overhead, 35B coding-agent RL ( _S_ =2 _._ 32 _×_ ) breaks even in under one day (0 _._ 97 days) on a 64-GPU cluster.


25

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**A7** **Sanitized End-to-End Proposal Lifecycles**


To illustrate how StackEvolve operates end to end in practice, we trace five detailed, sanitized proposal

lifecycles across `verl`, `vLLM`, and `Slime` —covering a four-agent optimization relay, a post-rollback memory

recovery, a scoped hardware-cliff win paired with blocked blind generalizations, a fast-yet-invalid patch

caught by evidence isolation, and a 3D-parallel collective deadlock turned into a verified autograd guard.

Each dossier separates (1) the bottleneck signal and prior read-only context, (2) the sanitized core patch or

failure mechanism, (3) gate-by-gate verification receipts across Gates 1–4, and (4) the trunk outcome and

shared-context writeback. All internal identifiers, repository paths, and host details are omitted.


**[CASE** **1** _·_ **MERGED** _·_ **4-AGENT** **RELAY]** **Three-Stage** **Lockstep** **FSDP** **Scheduler** **(** `verl` **262k** **RL;**
3 _._ 21 _×_ **Paired** **Update** **Speedup)**


**1.** **Bottleneck** **Signal** **&** **Shared** **Context:** Initial stage profiles showed actor updates consuming 928 _._ 8 s (47% of

step wall time). Worker 1 locally replaced zero-advantage segments with minimal 4-token dummy inputs, yet
update latency dropped by only 12 _._ 2% (590 _._ 0 _→_ 518 _._ 2 s). Reading Worker 1’s profile receipt and dead-end note

through the read-only mirror, three subsequent workers diagnosed the structural cause: every FSDP backward
round synchronizes across all 8 ranks, so step wall clock obeys [∑︁] _j_ [max] _[r][ c][r,j]_ [rather] [than] [per-rank] [token] [totals.]

**2.** **Multi-Agent** **Composition** **&** **Sanitized** **Mechanism:** Worker 2 introduced _longest-first_ _per-round_ _align-_
_ment_ (772 _._ 1 _→_ 541 _._ 9 s, _−_ 29 _._ 8%, exact up to floating-point reduction order for all _β_ KL _, β_ ent); Worker 3 added
_zero-advantage_ _slot_ _folding_ (520 _._ 9 _→_ 314 _._ 4 s, _−_ 39 _._ 6%); and Worker 4 added _cross-rank_ _active_ _re-dealing_
(320 _._ 5 _→_ 251 _._ 1 s, _−_ 21 _._ 7%) while locking the global valid token denominator _N_ orig and preserving an exact

fallback whenever _β_ KL _>_ 0 or _β_ ent _>_ 0:


**Sanitized** **Core** **Diff** _·_ **Segmented** **FSDP** **Learner** **(Fixed** _N_ **orig;** **Exact** **Fallback)**

```
  - for seg in rank_segments[r]: grad += fsdp_fwd_bwd(seg) / N_orig
  + S_r = sort_desc_by_len(rank_segments[r]) # Stage 1 (-29.8%): align stragglers
  + if beta_kl == 0 and beta_ent == 0: # Zero-adv tokens have bitwise-zero grad
  + S_all = sort_desc_by_len(all_gather_object([s for s in S_r if has_nz_adv(s)]))
  + R = max(1, ceil(len(S_all) / W)) # Round-robin deal + dummy4tok() tail pad
  + plan_r = [S_all[j*W+r] if j*W+r < len(S_all) else dummy4tok() for j in range(R)]
  + else: plan_r = pad_to_max_rank(S_r, dummy4tok()) # Exact KL/entropy fallback

  + for seg in plan_r: grad += fsdp_fwd_bwd(seg) / N_orig # Denominator unchanged

```

**3.** **Gate-by-Gate** **Verification** **Trace:**



**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; no precision or PASS: 185 _._ 50 _→_ 57 _._ 82 ms/1k PASS: gradient-norm parity PASS: cleared

frozen-path edits) tok ( ; blocks, verified; isolated reviewer whole-step check with



PASS: 185 _._ 50 _→_ 57 _._ 82 ms/1k
tok (3 _._ 21 _×_ ; blocks 3 _._ 86 _×_,
2 _._ 71 _×_ ); exact _N_ orig parity



PASS: gradient-norm parity

verified; isolated reviewer

confirmed fallback contract



PASS: cleared colocated

whole-step check with zero

errors



**4.** **Outcome** **&** **Shared-Context** **Writeback:** Primary driver of the 25-patch BF16 actor-update compression
(928 _._ 8 _→_ 195 _._ 1 s; 5 _._ 95 _×_ paired learner); knowledge base recorded the _β_ KL= _β_ ent=0 precondition so downstream

workers preserved the exact fallback across subsequent actor patches.


26

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**[CASE** **2** _·_ **ROLLED** **BACK** _→_ **RE-LANDED]** **Zero-Copy** **GDN** **Weight** **Views** **&** **Gate-4** **OOM** **Isolation**
**(** `verl` **262k** **RL;** _−_ 3 _._ 0% **Rollout)**


**1.** **Bottleneck** **Signal** **&** **Prior** **Dead-Ends:** Separate linear-attention `QKVZ` and decay ( _β_ / _α_ ) projections added

rollout launch overhead across 40 hybrid layers. Two earlier naive copy-fusion patches were blocked and

logged in the read-only failure ledger: copying weights into a separate fused matrix went stale immediately

after step-0 in-place `update_weights()` (large logprob drift) or invalidated CUDA graph capture.

**2.** **Sanitized** **Mechanism** **&** **Post-Rollback** **Memory** **Attribution:** Reading both dead-end entries, a worker
allocated one contiguous buffer (7 _._ 5 MB metadata) and rebound the original `Parameter` tensors as zero-copy

row views so in-place weight sync refreshed the fused GEMM automatically:


**Sanitized** **Core** **Diff** _·_ **Zero-Copy** **Contiguous** **Parameter** **Views** **(7.5 MB** **Overhead)**

```
 - W_fused = torch.cat([qkvz.weight, ba.weight], dim=0).clone() # Stale after step-0 sync!
 + buf = torch.empty((r_qkvz + r_ba, hidden), dtype=w.dtype, device=w.device)
 + buf[:r_qkvz].copy_(qkvz.weight.data); buf[r_qkvz:].copy_(ba.weight.data)
 + qkvz.weight.data = buf[:r_qkvz]; ba.weight.data = buf[r_qkvz:] # Live zero-copy views

 + out = F.linear(x, buf) # Single fused GEMM; CUDA-graph and in-place sync safe

```

After landing alongside two sibling patches, Gate 4’s periodic whole-step check hit a colocated engine wake-up

`CUDA` `OOM` and auto-reverted the entire 3-patch batch. A follow-up worker audited the rollback ledger, separated per-patch footprints (7 _._ 5 MB zero-copy views vs. 35 _._ 95 GB/rank retained past phase offload by a sibling

optimizer-offload patch), and re-submitted the view patch alone.

**3.** **Gate-by-Gate** **Verification** **Trace:**



**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; BF16 views only; PASS: _−_ 3 _._ 0% paired rollout PASS: step-0 and step-1 Batch 1: OOM _→_

scope clean) latency across balanced AB/BA weight-sync logprob parity Re-submit alone:



PASS: _−_ 3 _._ 0% paired rollout

latency across balanced AB/BA

blocks



PASS: step-0 and step-1

weight-sync logprob parity

confirmed; CUDA graph intact



Batch 1: OOM _→_ Auto-Revert.

Re-submit alone: PASS (0

OOM)



**4.** **Outcome** **&** **Shared-Context** **Writeback:** Valid kernel optimization recovered cleanly without keeping the

leaking sibling patch; failure log recorded the 35 _._ 95 GB/rank offload-retention trap and the zero-copy view

pattern for future colocated fusions.


**[CASE** **3** _·_ **SCOPED** **MERGE** **vs.** **GATE-2** **BLOCK]** **cuBLASLt** _N_ =1024 _→_ 1025 **GEMV** **Shape** **Cliff** **&**
**Anti-Generalization** **Guard** **(** `vLLM` **;** +2 _._ 65% **vs.** _−_ 8 _._ 90% **)**


**1.** **Microprobe** **Diagnosis:** Nine targeted GPU microbenchmarks on `shared_expert.gate_up_proj`
( _K_ =2048 _, N_ =1024) exposed a sharp cuBLASLt dispatch cliff: default `TN` GEMV achieved only 295 GiB/s
(13 _._ 24 _µ_ s) at _N_ =1024, whereas adding one column ( _N_ =1025) jumped 2 _._ 90 _×_ to 855 GiB/s (4 _._ 58 _µ_ s). Weight


padding introduced numerical drift and was discarded before submission.

**2.** **Sanitized** **Whitelisted** **Fix** **vs.** **Blind** **Generalization** **Attempts:** The worker instead cached a bit-exact contiguous transpose (4 MiB/layer _×_ 40 = 160 MiB/replica) dispatched strictly at 1 _≤_ _M_ _≤_ 4 on the measured cliff

layer. Two follow-up workers then tried generalizing the identical transpose across five additional GEMV layer

families:


**Sanitized** **Core** **Diff** _·_ **Whitelisted** **Contiguous** **NNT** **Dispatch** **(Bit-Exact** **Parity)**

```
 - out = F.linear(x, weight) # Default TN at N=1024 hits 295 GiB/s kernel cliff
 + weight_t = weight.t().contiguous() # Load-time exact copy; 160 MiB/replica total
 + if is_shared_expert_gate_up and 1 <= x.shape[0] <= 4 and x.ndim == 2:
 + out = torch.mm(x, weight_t) # NNT dispatch: 1.96–2.49x microkernel speedup

 + else: out = F.linear(x, weight) # Untouched for M > 4 and all other GEMV layers

```

**3.** **Gate-by-Gate** **Verification** **Trace** **(Scoped** **Candidate** **vs.** **2** **Generalized** **Follow-Ups):**



**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

All 3 PASS (0 GPU; BF16 Scoped: PASS (+2 _._ 65% E2E). Scoped: PASS (0 _._ 000000 65K Scoped: PASS

bit-exact transpose, valid scope) Gen. A: FAIL ( ). Gen. parity, no compile). Gen. A/B: clears serving eval)



Scoped: PASS (+2 _._ 65% E2E).
Gen. A: FAIL ( _−_ 8 _._ 90%). Gen.

B: FAIL (crash)



Scoped: PASS (0 _._ 000000 65K

parity, no compile). Gen. A/B:

skipped



Scoped: PASS (merged; stack

clears serving eval)



**4.** **Outcome** **&** **Shared-Context** **Writeback:** Preserved the bit-exact +2 _._ 65% single-layer win (contributing to the evolved `vLLM` stack winning 6/6 matched-topology workloads) while Gate 2 blocked both overgeneralizations; dead-end ledger recorded the exact _N_ =1024 _, M_ _≤_ 4 scope boundary, halting wasted GEMV

sweeps.


27

StackEvolve: Autonomous Optimization of AI Systems Technical Report


**[CASE** **4** _·_ **VETOED** **AT** **GATE** **3** _·_ **FAST-YET-INVALID]** +20 _._ 35% **Actor** **Speedup** **Masking** 0 _._ 5396 **Gra-**
**dient** **Drift** **(** `verl` **262k** **RL)**


**1.** **Proposal** **Submission:** An autonomous worker submitted a learner refactor that accelerated actor updates by
+20 _._ 35% in paired same-node timing. Its self-authored local check script exited with status 0, and its accompa

nying author notes asserted full numerical parity with the parent trunk.

**2.** **Why** **Timing** **&** **Exit-0** **Checks** **Missed** **It** **(Sanitized** **Failure** **Mechanism):** Because the patch touched only

editable learner modules with no forbidden dtype casts, Gate 1 passed, and because the optimization genuinely

ran faster, Gate 2’s order-balanced AB/BA test legitimately passed. However, a permissive branch inside the

candidate’s check script masked a severe backward-pass discrepancy:


**Sanitized** **Evidence** **Contrast** _·_ **Untrusted** **Author** **Claim** **vs.** **Sealed** **Evidence** **Bundle**

```
 # Excluded from Gate-3 reviewer (untrusted proposer workspace):
 - author_notes: "Actor +20.35% faster; local_check.py exited 0; full parity confirmed."
 # Delivered to Gate-3 isolated reviewer (checksummed harness evidence directory):
 + paired_timing: +20.35% (AB/BA balanced, workload keys matched)

 ! parity_receipt: rel_grad_norm_diff = 0.5396 [SEVERE GRADIENT DRIFT – masked in branch]

```

**3.** **Gate-by-Gate** **Verification** **Trace:**



**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; no forbidden PASS: +20 _._ 35% paired AB/BA VETO: author prose excluded; Not reached (blocked

casts or frozen-path edits) speedup (real timing gain) sealed bundle exposed trunk merge)



PASS: +20 _._ 35% paired AB/BA

speedup (real timing gain)



VETO: author prose excluded;

sealed bundle exposed 0 _._ 5396

grad drift



Not reached (blocked before

trunk merge)



**4.** **Outcome** **&** **Regression** **Hardening:** Blocked cleanly before touching trunk; the failure signature (exit-0

permissive check masking out-of-bound gradient drift) was encoded into the 17-fixture offline regression suite

so future checks catch it deterministically.


**[CASE** **5** _·_ **REJECTED** **AT** **INTEGRATION** _→_ **RECOVERED]** +57 _._ 1% **Sparse** **Skipping** **Deadlock** _→_
**Empty-CP** **Autograd** **Guard** **(** `Slime` **Megatron** **+** **SGLang)**


**1.** **The** **Isolated** **Replay** **Trap:** An early `Slime` worker eliminated zero-advantage microbatches during actor
updates and measured a +57 _._ 1% speedup on isolated replay fixtures. However, replay fixtures over-represented
zero-advantage microbatches by 1 _._ 81 _×_ (89 _._ 7% vs. 49 _._ 6% in live training) and lacked full 3D-parallel micro
batch diversity. During pre-merge colocated multi-turn integration, an entire context-parallel (CP) rank emptied on a prompt-only microbatch while peer ranks entered collective synchronization, triggering a 600 _._ 0 s
`ALLTOALL_BASE` deadlock.

**2.** **Dead-End** **Recall** **&** **Verified** **Autograd-Guard** **Recovery:** The rejected proposal and its exact collective
deadlock root cause were written to the read-only failure ledger. Reading that warning, a later worker imple
mented TP+CP zero-loss-mask compaction with a graph-connected zero-contribution autograd guard so empty

CP ranks still execute identical backward collectives with zero numerical contribution:


**Sanitized** **Recovery** **Diff** _·_ **Megatron** **TP+CP** **Empty-Rank** **Autograd** **Guard**

```
 + keep_rows = torch.nonzero(flat_mask != 0, as_tuple=False).squeeze(-1)
 + log_prob = torch.zeros(flat_mask.shape[0], dtype=torch.float32, device=logits.device)
 + if keep_rows.numel() == 0: # Empty CP rank on prompt-only microbatch
 + log_prob = log_prob + 0 * logits[:1, :1].sum() # Zero grad; keeps bwd ALLTOALL_BASE!

 + else: log_prob[keep_rows] = vocab_parallel_logprobs(logits[keep_rows], targets[keep_rows])

```

**3.** **Gate-by-Gate** **Verification** **Trace** **(Early** **Naive** **Skip** **vs.** **Guarded** **TP+CP** **Compaction):**



**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

Both PASS (0 GPU; valid Early: +57 _._ 1% replay. Guarded: PASS (logprob parity Early: blocked at

Megatron learner scope) Guarded: PASS ( ; zero integration (600 s



Early: +57 _._ 1% replay.
Guarded: PASS (+2 _._ 6%

compaction)



Guarded: PASS (logprob parity
max 0 _._ 0158 _≤_ 0 _._ 15; zero

deadlock)



Early: blocked at pre-merge

integration (600 s deadlock; 0

rollbacks). Guarded: PASS



**4.** **Outcome** **&** **Shared-Context** **Writeback:** Converted an isolated-replay artifact (blocked pre-merge, thus zero

post-merge rollbacks on `Slime` ) into a verified autograd guard contributing to the 6-merge paired whole-step
speedup (1 _._ 40 _×_ step / 1 _._ 53 _×_ non-env) and the 10-merge stack’s 6 _._ 58 _×_ Megatron actor replay (118 _._ 1 _→_ 17 _._ 94 s,
peak VRAM 70 _._ 4 _→_ 45 _._ 8 GiB, _−_ 24 _._ 6 GiB) and 2 _,_ 928 _._ 2 s whole-step.


28

