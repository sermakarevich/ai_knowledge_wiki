[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Independent Multiagent Scaling: Compute–Latency Tradeoff and Scaling Laws (Figs. 14–17, §4.3)
**In one sentence:** Independent Metropolis cohorts trade total compute for wall-clock latency, parallelizing cheaply when per-step decorrelation is high and single-run times vary widely, following Weibull first-hit scaling laws with power-law regimes set by shape k.
## Key points
- At fixed total steps C = nt larger cohorts lag during the initial rise then nearly collapse onto the single-agent curve (Fig. 14a–e), whereas at fixed wall-clock time t independent agents consistently raise the reward frontier (Fig. 14f–j).
- At the highest target q = 0.95, 32 agents reduce latency from 480 to 13 steps in bin packing (38-fold), 91 to 2 in circle packing (48-fold), and 497 to 7 in function minimization (70-fold), while spending no more total compute than a single agent (0.84, 0.67 and 0.45 times C1, respectively).
- DINOv3 pruning parallelizes much less well: 32 agents reduce latency only 7.5-fold (179 to 24 steps) at 4.3 times the compute; in matrix multiplication cohorts of eight or more reach even the highest target within about two steps so latency is set by the minimum time of a single proposal (2.6 times C1 at n = 32).
- Cohort compute efficiency C1/C8 at q = 0.95 follows per-step decorrelation r (one minus rank correlation between current program and proposal): eight pruning agents (r ≈ 0.15) need 1.5 times single-agent compute while eight function-minimization agents (r ≈ 0.82) need only 0.6 times; tasks lie about factor 3 above NK with three of four exceeding C1/C8 = 1.
- Ergodicity holds within horizons: cohort curves approach the single-agent curve at large C, so independent agents mainly accelerate autoresearch rather than reach rewards a single agent cannot.
- Bin-packing walkers (Muse Spark 1.3, low effort): at T = 0 memory M falls to 1/2 only after τ1/2 ≈ 100–180 steps and retains 0.15–0.34 at horizon end; at T = 0.2 it halves within 10–40 steps (semantic 10–13 vs behavioral 25–39) and is gone after a few hundred; at T = 0.8 it halves within the first eight steps; no clear aging at T = 0.
- Scaling laws (§4.3, Eqs. 33–36): Pr(τn > t | R) = [1 − F(t;R)]^n, CEn = C1/Cn, TFn = tn/t1, near-floor p(c) ≃ a c^k ∧ 1 gives typical extra budget cn ∼ (an)^−1/k, Weibull survival e^−(x/λ)^k with λ = (an)^−1/k, Cn = n c0(1 + r n^−1/k), power laws Cn ∝ n^α, tn ∝ n^−β with α = 1 − 1/k and β = 1/k while 1 ≪ n ≪ r^k; for k < 1 CEn can exceed one versus the same single agent but an optimally tuned single agent is at least as compute-efficient in NK models.
---
## Figure 14 — Multiagent scaling of independent Metropolis agents
**Covers:** source pp. 31–32, Figure 14 caption and text (bin packing and function minimization with Muse Spark 1.3 medium effort; square matrix multiplication and circle packing with GPT-6 Luna high; DINOv3 pruning with Muse Spark 1.3 high)

Verbatim caption present in the chunk:

> "**Figure 14** _Multiagent_ _scaling_ _of_ _independent_ _Metropolis_ _agents_ _on_ _autoresearch_ _tasks._ In the format of Figure 11: bin packing and function minimization with Muse Spark 1.3 (medium effort), square matrix multiplication and circle packing with GPT-6 Luna (high), and DINOv3 pruning with Muse Spark 1.3 (high). (a–e) Averaged cohort-best reward _R_ [ˆ] _n_ versus total steps _C_ = _nt_ ; the solid black curve is the expected best of _C_ Direct IID responses. (f–j) The same reward versus wall-clock time _t_ . Dashed lines mark the target rewards _Rq_ = _R_ 1(1) + _q_ [ _R_ 1( _H_ ) _−_ _R_ 1(1)], with _H_ the common horizon. (k–o) Latency _tn_ versus computational cost _Cn_ = _n tn_, (p–t) latency versus cohort size _n_ and (u–y) computational cost versus _n_ . Colors denote _n_ and marker shapes the target fraction _q_ . Each curve is maximized over temperature at each (_n, t_), and error bars in (k–y) are 95% bootstrap intervals over walkers."

Verbatim tradeoff claims:

- "**The compute-latency tradeoff.** Figure 14 is the autoresearch analogue of Figure 11. At a fixed number of total steps (a–e), larger cohorts lag during the initial rise and their curves then nearly collapse onto the single-agent curve, whereas at fixed wall-clock time (f–j) independent agents consistently raise the reward frontier."
- "The latency–compute plots (k–o) quantify this tradeoff. At the highest target (_q_ = 0 _._ 95), 32 agents reduce the latency from 480 to 13 steps in bin packing (38-fold), from 91 to 2 in circle packing (48-fold) and from 497 to 7 in function minimization (70-fold), while spending no more total compute than a single agent (0 _._ 84, 0 _._ 67 and 0 _._ 45 times _C_ 1, respectively)."
- "Pruning parallelizes much less well: 32 agents reduce the latency only 7 _._ 5-fold (179 to 24 steps) at 4 _._ 3 times the compute."
- "In matrix multiplication, cohorts of eight or more agents reach even the highest target within about two steps, so the latency is set by the minimum time of a single proposal, and further agents only add computational cost (2 _._ 6 times _C_ 1 at _n_ = 32)."

## Figure 15 — Cohort compute efficiency versus per-step decorrelation
**Covers:** source p. 32, Figure 15 caption and text (C1/C8 at q = 0.95 vs r; NK with m-bit flips; matrix multiplication excluded)

Verbatim caption present in the chunk:

> "**Figure 15** Cohort compute efficiency of eight independent agents, _C_ 1 _/C_ 8, at the highest target reward of Figure 14 (_q_ = 0 _._ 95), against the per-step decorrelation _r_ (Section 3.2.2). Stars: the autoresearch arms of Figure 14, with _r_ measured over the same horizon at the temperatures selected there, and 95% bootstrap intervals over walkers. Matrix multiplication's eight-agent cohort reaches the target within two proposals, so it is excluded from the fit. Colored: NK landscapes (Equation (5)) with temperature optimized at each (_n, t_) as in Figure 11 and the _m_-bit flip variant (_m_ _≥_ 2). Dashed lines: least-squares fits of log _C_ 1 _/C_ 8 linear in _r_ to the tasks (black) and to the NK points (gray). Dotted: _C_ 1 _/C_ 8 = 1."

Claims:

- "In the NK model, extra agents buy latency at little extra compute only when each step discards most of the reward information, that is, when the per-step decorrelation _r_ of Section 3.2.2 is close to one."
- "With single-bit moves this requires _K_ close to _N_ (Figure 11). Proposals that flip many bits at once reach the same regime on smooth landscapes: the compute efficiency of NK cohorts follows a single curve in _r_, whatever the combination of _K_ and step size (Figure 15)."
- "For the autoresearch tasks we measure _r_ directly from rewards, as one minus the rank correlation between the current program and the proposal made from it (Section D.2), so no distance between programs is needed."
- "To reach the highest target of Figure 14, eight pruning agents (_r_ _≈_ 0 _._ 15) need 1 _._ 5 times the compute of a single agent, while eight function-minimization agents (_r_ _≈_ 0 _._ 82) need only 0 _._ 6 times."
- "The dependence on _r_ is similar for the tasks and for NK, but the tasks lie about a factor 3 higher, and three of the four exceed _C_ 1 _/C_ 8 = 1 (within wide intervals [11]), which NK cohorts reach only near _r_ _≈_ 0 _._ 9."
- "An efficiency above one requires single runs that differ widely in how long they take, so that the fastest of several agents saves more compute than the extra agents spend (the case _k_ _<_ 1 of Section 4.3). In bin packing and function minimization about a fifth of single walkers never reach the _q_ = 0 _._ 95 target within the horizon, whereas NK walkers on landscapes with _N_ = 256 sites progress at similar rates."
- "Matrix multiplication (white star) is excluded from this comparison: its eight-agent cohorts reach even the highest target within two proposals, so their computational cost is set by the minimum latency of one proposal rather than by the landscape."

Bootstrap note [11] verbatim: error bars are 95% bootstrap intervals over walkers (resample 32 walkers at each temperature with replacement; steps within a walker are correlated); for C1/C8 1,000 replicates re-optimizing temperature with target held fixed; for r 300 replicates with fixed weights (frequencies Figure 14 selects each temperature for n ≤ 16); intervals reflect only finite walkers, not model/horizon/target choice; NK points average 3 landscapes and 1,024 walkers per temperature without error bars.

## Signatures of ergodicity and glass; aging and memory (Figure 16)
**Covers:** source pp. 32–33, ergodicity test and Figure 16 two-time memory M(tw, tw+τ)

Verbatim claims:

- "**Signatures of ergodicity and glass.** The ergodicity test of Section 4.1 compares the cohort with a single agent at equal and large compute. In all five tasks the cohort curves in Figure 14(a–e) approach the single-agent curve at large _C_, as expected for ergodic dynamics at the temperatures selected there. Within our horizons, independent agents therefore mainly accelerate autoresearch rather than reach rewards that a single agent cannot."
- "**Figure16** _Two-time memory_ _M_(_tw, tw_ + _τ_) (Equation (31)) of Muse Spark 1.3 (low effort) bin-packing Metropolis walkers. Rows represent temperature _T_ and columns represent waiting time _tw_. Solid line: semantic distance (Equation (39)), 95% band over 32 walkers. Dashed line: behavioral distance (Equation (23)). Dotted lines represent semantic _τ_ 1 _/_ 2."
- "**Aging and memory.** ... At _T_ = 0, walkers remember their earlier programs for a long time: _M_ falls to 1 _/_ 2 only after _τ_ 1 _/_ 2 _≈_ 100–180 steps and still retains 0 _._ 15–0 _._ 34 at the end of the horizon. At _T_ = 0 _._ 2 the memory halves within 10–40 steps and is essentially gone after a few hundred, and at _T_ = 0 _._ 8 it halves within the first eight steps."
- "The two distances agree qualitatively. The behavioral _τ_ 1 _/_ 2 is systematically longer (at _T_ = 0 _._ 2, 25–39 steps against 10–13 for the semantic distance), since a walker's choices on the probe states can stay the same while the descriptions of its programs change."
- "Within our horizon the bin-packing walkers show no clear aging: at _T_ = 0 the semantic _τ_ 1 _/_ 2 does not grow with _tw_."
- "DINOv3 pruning walkers, for which the behavioral distance is the normalized Hamming distance between pruning masks (Equation (24)), show both effects more strongly (Figure 39). Cold walkers keep their memory for hundreds of steps, and at _tw_ = 512 often never fall below _M_ = 1 _/_ 2 within the horizon. They also forget more slowly the longer they have been running, with _τ_ 1 _/_ 2 growing from 113 to 393 steps between _tw_ = 128 and 512 at _T_ = 1 _/_ 16 (GPT-6 Luna, high effort), while walkers at _T_ = 1 forget within 4–16 steps."
- "A walker that remembers its starting point for hundreds of steps explores only a neighborhood of where it started, which is precisely the regime in which independent agents started elsewhere can supply the missing exploration."

## 4.3 Scaling laws for multiagent compute and latency
**Covers:** source pp. 33–35, Section 4.3 text and Eqs. (33)–(36), shape k, Figure 17 verification

Cohort of independent agents:

- "Consider fixing a task (either in the NK model or in autoresearch), a target reward _R_, and an agent policy (initialization and step rules). Let _F_(_t_; _R_) be the probability that a single agent has reached _R_ by time _t_."
- "Pr(_τn_ _> t | R_) = [1 _−_ _F_(_t_; _R_)]^[n] _._ (33)"
- "We denote by _tn_(_R_) = E _τn_ and _Cn_(_R_) the expected latency and computational cost to reach _R_ with _n_ agents. We compare a cohort with a single agent through the (cohort) compute efficiency CE _n_ = _C_ 1 _/Cn_ (larger is better) and the time fraction TF _n_ = _tn/t_ 1 (smaller is better)."

Why power laws appear:

- "because each run makes different random proposals, the compute _X_ 1 needed to reach _R_ varies between runs. Its average is the single-agent computational cost _C_ 1(_R_) = E _X_ 1. We separately denote by _c_ 0(_R_) _>_ 0 the smallest possible computational cost of reaching _R_."
- "_p_(_c_) = Pr(_X_ 1 _≤_ _c_ 0 + _c_) _≃_ _ac_^[k] _∧_ 1 _,_ (34), with some task and agent dependent _a >_ 0 and _k_ _>_ 0."
- "Pr(_X_ min _,n_ _> c_ 0 + _c_) = [1 _−_ _p_(_c_)]^[n] _≃_ _e_^[−][nac][k] _._ (35)"
- "The cohort has an appreciable chance of success when _np_(_c_) is of order one, which gives a typical extra computational budget _cn_ _∼_ (_an_)^[−][1][/k]. Thus a larger cohort finds a run closer to the minimum possible computational cost."
- "The general form _e_^[−][(][x/λ][)]^[k] (_λ_ = (_an_)^[−][1][/k]) is also referred to as the survival function of a Weibull distribution ... The rescaled minimum thus approaches a Weibull law as _n_ grows under the assumed behavior near the floor _c_ 0 (this holds true for small _x_ even if single-agent is not Weibull)."
- "Approximately, we write the compute a single agent needs to reach _R_ explicitly as _X_ 1 = _c_ 0(1 + _rWk_), where _Wk_ is a Weibull random variable scaled to E _Wk_ = 1. The mean excess in units of the floor is _r_ = (_C_ 1 _−_ _c_ 0)_/c_ 0, so the average single-agent computational cost is _C_ 1 = _c_ 0(1 + _r_). For this explicit distribution, the mean of the smallest of _n_ copies of _Wk_ is _n_^[−][1][/k]."
- "_Cn_ = _nc_ 0 (1 + _rn_^[−][1][/k]), _tn_ = [c][0][/c] (1 + _rn_^[−][1][/k]) _._ (36)" — with constant per-agent compute rate _c_, eventual success and no additional overhead; while excess dominates floor, 1 _≪_ _n ≪_ _r_^[k], "_Cn_ _∝_ _n_^[α] _,_ _tn_ _∝_ _n_^[−][β] with _α_ = 1 _−_ 1_/k_ and _β_ = 1_/k_. At larger _n_, the floor dominates ... latency approaches _c_ 0 _/c_ while computational cost grows in proportion to _n_."
- "we only need _p_(_c_) _∈_ Ω(_n_^[−][1]) for a large cohort to succeed with high probability. Therefore, although (34) does not hold unconditionally on the NK model, the fit up until _F_ = 0 _._ 1 is remarkably faithful, which suffices to support our analysis afterwards."

Shape k and Figure 17:

- "**The shape** _k_ **and compute gains.** The shape _k_ measures how much probability lies near the fastest successful runs. A smaller _k_ means a wider distribution and a larger gain from taking the fastest of several runs. It critically depends on the hill-climbing agent policy and should not be confused with the NK parameter _K_."
- Verbatim Figure 17 caption: "**Figure 17** _Verification_ _of_ _the_ _power_ _law_ _in_ (34). Solid: single-agent hit probability _F_(_t_; _R_), the fraction of independent runs that reach target _R_ by step _t_, at four targets from the lowest (_R_ 1, red) to the highest (_R_ 4, blue). Dashed: fitted _a_(_t −_ _c_ 0)^[k], with the fitted _k_ of each target listed in the panel. Plots (a–d) are NK models at the optimal temperature; plots (e–h) are DINOv3 pruning and plots (i–l) are circle packing (max-likelihood fit to the earliest half of the runs)."
- "For _k_ _<_ 1 there is a range of _n_ in which the fastest agent improves quickly enough to pay for all _n_ agents, so CE _n_ can exceed one relative to the same single agent. However, this does not immediately conclude an advantage over the _best_ single agent, as optimization of the single agent step policies should be allowed for a fair comparison. In our NK models, we do see that an optimally tuned single agent is at least as compute-efficient as a cohort."

Note on figures: the chunk references `../images/source-p31-4.png` through `../images/source-p31-22.png` and `../images/source-p35-1.png` through `../images/source-p35-10.png`, but in this OCR extraction these are fragmented single-axis/panel crops (e.g. repeated `1 2 4 8 16 32 Agent count n`, `Cost Cn = n tn`, `2 [4] 2 [6] 2 [8] 2 [10]`, `2 16 128 1,024 Steps t`) rather than readable full plots, so none is embedded here; the verbatim captions and numbers above carry the chunk's checkable figure information.
