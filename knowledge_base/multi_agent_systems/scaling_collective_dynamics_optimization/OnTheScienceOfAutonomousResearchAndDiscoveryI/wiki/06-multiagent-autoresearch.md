[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Multiagent autoresearch
**In one sentence:** Non-communicating cohorts of n parallel agents that report only the population-best solution do not beat an optimally tuned single agent on total compute, but buy wall-clock speedup whose price depends on landscape ruggedness, with ergodicity versus glassy memory explaining when multiagency helps.
## Key points
- Cohorts are defined as many agents working on the same task in parallel with no communication, and system performance is the all-time best reward `R̂(C)` over all agents — the baseline for all communicating teams.
- Total compute grows as `C = nct` (with `cn = nc`), so an n-agent system spends compute n times faster; per-compute performance may not rival a single agent, but per-unit-time performance in a well-tuned system is expected to be better.
- When temperature T is fixed to the optimal temperature, a single agent is at least as compute-efficient as any non-communicating cohort for all K: cohort curves versus total compute never rise above the single-agent curve and cost `Cn = n·tn` stays at or above `C1` to within about 10%.
- What a cohort buys is speed, and ruggedness controls its price: at the highest target (q = 0.95), 256 agents reduce latency only 5.4-fold at K = 4 (`tn ∝ n^-0.3`) while spending 48× the compute, reduce latency 40-fold for 6.3× the compute at K = 64, and achieve `t1/n` perfect speedup at essentially unchanged cost at K = 448.
- Lower targets parallelize less: at K = 4 and q = 0.5, 256 agents reduce latency only 1.5-fold; sequential versus parallelizable tasks are thus distinguished by the slope of the latency–compute curve, steep on smooth landscapes and flat on rugged ones.
- Under-exploration at low temperature is compensated by extra decoupled agents, while at high temperature the system explores too much and multiagency has little effect; the optimal temperature `T⋆(C)` sits on the boundary between these regimes.
- Ergodicity means `⟨R̂n(t)⟩ ≈ R̂(n·t)` at large t (equal compute); in glassy systems this equality is never achieved or only after exponentially long times, so the main role of multiagency is to *accelerate* autoresearch rather than find solutions unavailable to a single agent.
- Glassy memory is quantified by agent-identity memory `M = [Dcross − Dself]/Dcross` with relaxation time defined by `M(tw,tw+τr) = 1/2`; ergodic systems forget rapidly with tw-independent shape, while glassy systems freeze (M never reaches 0) or show tw-dependent relaxation.
---
## 4.1 Multiagent NK theory
**Covers:** Section 4, through Section 4.1 (multiagent NK theory, compute–latency tradeoff, ergodicity/glass and memory observables)

The NK landscape and sampler are the same as in the single-agent case; the change is n independent climbers each following single-bit-flip Monte Carlo sampling. The quantities of interest are best reward versus wall-clock time t and versus compute `C = nct`.

### The compute-latency tradeoff

> "This latency–compute tradeoff is the central quantity we use to characterize a multiagent system, both here and for the autoresearch tasks of Section 4.2."

Method, per the chunk:

| Symbol | Definition in chunk |
|---|---|
| `R̂n` | Averaged cohort-best reward for cohort size n |
| `C = nt` | Total compute plotted in Figure 11 (a–e) |
| `t` | Wall-clock time plotted in Figure 11 (f–j) |
| `Rq = R1(1) + q[R1(2^24) − R1(1)]` | Target rewards marked by dashed lines, where R1 is the single-agent curve |
| `tn` | Expected wall-clock time at which an n-agent cohort first reaches Rq (latency) |
| `Cn = n·tn` | Computational cost spent until then; `tn` versus `Cn` plotted in (k–o); latency and cost versus n in (p–t) and (u–y) |

Setup for Figure 11: `N = 512` random-partner NK landscapes; columns show different K values; temperature is optimized at each (K, n, t); error bars are 95% bootstrapped over landscapes and mostly smaller than markers.

Findings at optimal temperature:

| K | Target | n = 256 latency reduction | Compute cost vs single agent |
|---|---|---|---|
| 4 | q = 0.95 (highest target) | 5.4-fold (`tn ∝ n^-0.3`) | 48× the compute of a single agent |
| 64 | q = 0.95 | 40-fold | 6.3× the compute |
| 448 | q = 0.95 | falls as `t1/n` (perfect speedup) | essentially unchanged cost |
| 4 | q = 0.5 (lower target) | 1.5-fold | (parallelizes less; sequential-like) |

The chunk states the approximate power laws `tn ∝ n^-β` and `Cn ∝ n^α` are explained in Section 4.3 from the distribution of the time at which a single agent first reaches the target.

### Signatures of ergodicity and glass

Qualitative picture given in the chunk: at low temperatures each agent under-explores and multiagent performance (versus computational cost) improves over a single agent because decoupled agents supply missing exploration; at larger temperatures the system explores too much and multiagency has little to no effect.

Ergodic expectation (Eq. 28 in chunk):

> `⟨R̂n(t)⟩ ≈ R̂(n·t)` for large t.

That is, n-agent performance coincides with single-agent performance at equal (and large) compute `C = nt`. In a glassy system this equality is never achieved (or achieved after exponentially long times).

> "We emphasize that ergodicity of autoresearch is an extremely strong property. If we have a reason to believe that autoresearch dynamics is ergodic then we _do not_ expect multiagent system to do better than a single agent system after sufficiently long times."

> "If this is indeed the generic situation … then the main role of multiagency is to _accelerate_ the autoresearch, rather than to find solutions that are unavailable to a single agent system."

The chunk notes glass and ergodicity are strictly defined only in infinite size/time limits (glass transition characterized by replica symmetry breaking, Bouchaud et al., 1997), so the discussion here is of finite-size/finite-time numerical signatures that generalize to code optimization, and that these observables are inherently multiagent properties.

Low-temperature example (Figure 12, `N = 512, K = 64` NK model at `θ = 0.025`):

- (a) Averaged cohort-best reward `R̂n` versus total compute `C = n(t+1)`, colors denote cohort size n.
- (b) Near-zero region of the equal-compute gap `ΔR̂n(C) = R̂n(C) − R̂1(C)`.
- (c) Cohort size `n⋆(C)` maximizing mean reward at each compute.
- (d) Mean Hamming distance from the shared start state, `d(xt,x0)/N`, versus wall-clock time t.
- (e) Mean pairwise Hamming distance between walkers at the same time, versus wall-clock time t, at `θ = 0.025` (cold), reward-optimal `θ⋆ = 0.175`, and `θ = 0.8` (warm); dashed line marks 0.5, the distance between unrelated random states.
- Panels (d, e) average 1024 walkers in each of 16 landscapes; bands (one standard error across landscapes) are thinner than the lines.
- At late times the multiagent system outperforms the single-agent system precisely because of ergodicity breaking.

![Multiagent dynamics at low temperature, N=512 K=64, showing cohort-best reward versus compute, equal-compute gap, optimal team size, and Hamming distances from start and between walkers](images/source-p29-1.png)

### Aging and memory: Dself, Dcross, and agent-identity memory

> "The main signature of glass is trajectory dependence of the current state."

It manifests as _aging_ and emergent _memory_. With a distance notion (any notion may be used), the chunk defines:

- Distance between past and future versions of the same agent (Eq. 29):

> `Dself(tw,tw+t) = (1/n) Σi=1^n d(xi(tw), xi(tw+t))`

This tells how much each agent's solutions differ on average after lag t following waiting time tw; at `tw = 0` it measures distance from the initial (random in NK) solution; plotted already in Figure 8 of the source.

- Cross-agent distance (Eq. 30):

> `Dcross(tw,tw+t) = 1/[n(n−1)] Σi≠j d(xi(tw), xj(tw+t))`

- Agent-identity memory AIM (Eq. 31):

> `M(tw,tw+t) = [Dcross(tw,tw+t) − Dself(tw,tw+t)] / Dcross(tw,tw+t)`

Since `Dself(tw,tw) = 0`, `M(tw,tw) = 1` for every tw, and `M → 0` when agents forget identities (an agent no closer to its own past than to other agents' pasts). This is described as a normalized "program" autocorrelation function. Relaxation time τr is conventionally the smallest τr with (Eq. 32):

> `M(tw,tw+τr) = 2^-1`

Ergodic versus glassy reading:

- Ergodic: AIM rapidly reaches 0 and curve shape does not depend on tw (past rapidly forgotten); relaxation time independent of tw.
- Glassy, two possibilities: (1) _freezing_ — dynamics so slow that M never reaches 0, so relaxation time undefined (or exponentially large) and agents have permanent memory; (2) if M reaches 0, check whether τr depends on tw.
- At short waiting times, when agents from a shared start are still spreading apart, `Dcross(tw,tw+t)` itself grows with t and lowers M beyond genuine forgetting; in the NK model this makes τr only about twice tw for `tw ≤ 16` at every temperature and shortens it by about a quarter at `tw = 256, θ = 0.225` (see Figure 13).
- The chunk reports that, at least in the NK model, these behaviors do not depend qualitatively on semantic versus behavioral distance.

Figure 13 setting (reported, not embedded because the extracted panels are fragmented): two-time incumbent memory `M(tw,tw+τ)` for `N = 128, K = 8` NK model; rows are temperature θ, columns waiting time tw; solid is semantic (Hamming) distance with 95% band over 9 landscapes; dashed gray is behavioral distance (Eq. 22); dotted lines/labels mark first `M = 1/2` crossing, `τ1/2^s` (semantic) and `τ1/2^b` (behavioral).

## 4.2 Multiagent code optimization
**Covers:** Section 4.2 (multiagent code optimization on autoresearch tasks; chunk text breaks off mid-figure)

> "We now apply the same analysis to cohorts of independent Metropolis agents on five of the autoresearch tasks of Section C, with time measured in steps and the cohort reward again the best reward found by any of its agents."

What the chunk preserves:

- Cohort sizes shown: `n = 1, 2, 4, 8, 16, 32`, plus IID best-of-C and target Rq references.
- Tasks named in the visible panels: bin packing, matmul, circle packing, pruning, and function minimization.
- Axes follow the same Section 4.1 logic: steps `C = nt` (equal compute), wall-clock time t, cost `Cn = n·tn`, and latency/cost versus agent count n; target fractions q = 0.95, 0.7, 0.5 appear in the garbled panel text.
- The extracted figure text for this section (source p.31 panels a–x) is truncated in the chunk at panel (q); no complete numeric latency/cost claims for the code tasks survive in the readable text, so no code-task speedup numbers are stated here.

**Covers:** Section 4 (4 Multiagent autoresearch) through 4.1–4.2 as preserved in the chunk: non-communicating cohorts, compute `C = nct`, Figure 11 N = 512 K = 4/16/64/128/448 scaling with `Rq` targets, Figure 12 N = 512 K = 64 low-temperature (`θ = 0.025`, `θ⋆ = 0.175`, `θ = 0.8`) ergodicity-breaking example, AIM/memory Eqs. 29–32 with Figure 13 N = 128 K = 8 setting, and opening of 4.2 on five Section C code tasks with n = 1–32.
