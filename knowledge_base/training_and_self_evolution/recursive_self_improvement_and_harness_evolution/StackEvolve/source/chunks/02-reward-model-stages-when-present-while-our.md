# reward-model stages when present), while our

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
