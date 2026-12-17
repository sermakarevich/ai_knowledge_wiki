# All four paired whole-step executions passed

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
