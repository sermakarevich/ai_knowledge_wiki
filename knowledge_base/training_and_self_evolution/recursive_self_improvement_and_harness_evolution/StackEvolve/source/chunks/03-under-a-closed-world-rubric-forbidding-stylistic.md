# under a closed-world rubric (forbidding stylistic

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
