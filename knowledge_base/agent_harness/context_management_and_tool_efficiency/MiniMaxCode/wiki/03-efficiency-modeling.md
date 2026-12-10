> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Efficiency Modeling
**In one sentence:** The chunk formalizes efficiency as delivered accepted work per scarce resource — a ratio of suite totals shared across token, attention, and leverage layers with cross-layer propagation equations — where any harness gain counts only under a pre-specified non-inferiority quality gate.
## Key points
- System evaluated is _s_ = (_m_, _h_) — a single model _m_ or multi-model policy **m** inside harness _h_ — on task suite X with normalized verifier score _q_(_x_;_s_) ∈ [0, 1], binary acceptance _a_(_x_;_s_) ∈ {0, 1}, and weight _w_(_x_) > 0 with _w_(_x_) ≡ 1 in all experiments here.
- Definition 2.1: delivered value _W_(_s_) = Σ _w_(_x_)_a_(_x_;_s_) and resource-efficiency _η_k_(_s_) = _W_(_s_) / (Σ _c_k_(_x_;_s_) + _c_[sh]_k_(_s_)); _η_k_ is a _ratio of totals_, not a mean of per-task ratios, so rejected runs add zero to _W_ and full cost to the denominator and "failing cheaply never looks efficient"; at _w_ ≡ 1, 1/_η_tok_ is tokens per accepted task.
- Token layer normalizes uncached input to _α_u_ = 1 in weighted cost _τ_ (Eq. 3), reported alongside raw components (Σ _L_j_, Σ _κ_j_, Σ _o_j_, per-run request count _N_); multi-model workflows use price-weighted cost _C_cost_ (Eq. 4) whose reciprocal _C_cost_/_W_ is cost per accepted task, with cross-model comparisons as dimensionless ratios normalized to the all-M4 reference (1.00×) alongside API rate-card schedules and CNY totals.
- One run decomposes as _L_j_ = _S_ + _D_j_ + _H_j_ + _u_j_ with _H_j_ ≈ (_j_ − 1)_g_ and suite sum Eq. (5): static prefixes are paid _N_ times and history grows quadratically in _N_; Tool Search shrinks _D_j_, PTC and action batching cut _N_ and _g_, compaction and compact perception bound _g_, and compaction-window freezing preserves cache hits _κ_j_.
- Attention layer counts active goal minutes _A_ = Σ(_A_read,i_ + _A_write,i_) + _A_recap_ (Eq. 6) with on-task share _γ_ = 1 − _A_recap_/_A_, on-task return _Y_, headline _E_ = _η_att_ = _W_/_A_ (plus hourly throughput _E_hr_ = 60_E_), factored as amplification × retention (Eq. 7) bounded at unchanged _Y_ by 1/_γ_0 "as in Amdahl's law (Amdahl, 1967)".
- Leverage layer prices reusable capability _c_ by dimensionless leverage Λ_c = Σ Δ_c,i_ / (_B_c_ + _M_c_), amortized task cost _c̄_c_(_n_), and break-even reuse count _n_*_c_ (Eq. 8); with only fixed revision upkeep _c̄_c_(_n_) approaches _c_0 − Δ̄_c_ past finite _n_*, while per-request token holding cost shifts the asymptote and requires a minimum per-request reuse rate (Section 5.3).
- Propagation (Eqs. 9–11) shares numerator _W_ so _E_ = _γ η_tok ρ_[task]_ with _ρ_[task]_ = _τ_/_A_[task]_ weighted agent tokens per on-task human minute, _A_write_ ≈ _n_int w̄_ and _A_recap_ ≈ _n_sw r̄_ (Eq. 10); freed minutes fund _B_c_ + _M_c_, capabilities with Λ_c_ > 1 compound efficiency and unused ones (Λ_c_ < 1) lower it; every arrow is gated by _Q_(_m_,_h_) ≥ _Q_(_m_,_h_0) − _ε_ with _ε_ = 0.05 fixed _before_ execution and tested via the lower bound of the 95% paired task-bootstrap interval (one-sided _α_ = 0.025).
---
## 2.1 Definition
**Covers:** Section 2, opening and 2.1 Definition (p. 6)

This section "formalizes value, per-layer resource denominators, cross-layer propagation, and the noninferiority quality gate shared across Sections 3–6 (full notation summary in Appendix B, Table 17)."

Each task _x_ ends with normalized verifier score _q_(_x_;_s_) ∈ [0, 1], inducing binary acceptance _a_(_x_;_s_) ∈ {0, 1} ("pass/fail on binary suites, or strict full credit _a_(_x_;_s_) = **1**[_q_(_x_;_s_) = 1] on partial-credit suites; Appendix B.2"), with task weight _w_(_x_) > 0 ("such as professional completion time (Kwa et al., 2025); _w_(_x_) ≡ 1 in all experiments here, summing over scheduled runs").

**Definition 2.1 (Efficiency).** Let _c_k_(_x_;_s_) ≥ 0 be scarce resource _k_ consumed on task _x_ (accepted or not), and _c_[sh]_k_(_s_) ≥ 0 be shared consumption not attributable to a single task ("such as cross-task switching recap or global coordinator overhead"). Delivered value and resource-efficiency are _W_(_s_) = Σ _w_(_x_)_a_(_x_;_s_) and _η_k_(_s_) = _W_(_s_) / (Σ _c_k_ + _c_[sh]_k_), Eq. (1).

Three properties govern all later measurements:

1. "_η_k_ is a _ratio of totals_, not a mean of per-task ratios: rejected runs add zero to" _W_ "and their full cost to the denominator, so failing cheaply never looks efficient; at _w_ ≡ 1, 1/_η_tok_ is tokens per accepted task (on continuous-score suites without a binary pass threshold, we pair mean quality _Q_(_s_) = 1/|X| Σ _q_(_x_;_s_) with per-task spend _C_k_(_s_)/|X|, matching quality-weighted value _W_Q_ = |X|_Q_ via (_C_k_/|X|)/_Q_ = _C_k_/_W_Q_)".
2. "Second, the token and attention layers share the numerator _W_(_s_), while the leverage layer prices reusable capabilities by dimensionless return Λ_c_ in saved tokens or minutes per unit of capability cost, allowing gains across all three layers to compose over a task stream (Section 2.3)."
3. "Third, holding" _m_ "fixed across harnesses" _h_1 "and" _h_0 "defines the harness gain ratio and cross-model interaction:" _G_k_(_h_1_|_h_0;_m_) = _η_k_(_m_,_h_1_)/_η_k_(_m_,_h_0_), _I_k_ = _G_k_(_h_1_|_h_0;_m_new_)/_G_k_(_h_1_|_h_0;_m_old_), Eq. (2), "where _G_k_ > 1 indicates a transferable harness gain and _I_k_ measures whether that gain grows or shrinks on a stronger or external model (Section 6.4)."

## 2.2 Three layers: denominators and metrics
**Covers:** Section 2.2 (pp. 7–8)

### Token layer
**Covers:** Section 2.2, Token layer (pp. 7–8)

"Across all _N_tot_ = Σ _N_x_ model requests of the suite (including any shared coordinator calls), request _j_ reads _L_j_ input tokens (_κ_j_ from prefix cache) and generates _o_j_ output tokens. Single-model weighted token cost normalizes uncached input to _α_u_ = 1:" _η_tok_ = _W_/_τ_, Eq. (3), with _τ_ = Σ [_α_u_(_L_j_ − _κ_j_) + _α_c κ_j_ + _α_o o_j_], "reported alongside raw components (Σ _L_j_, Σ _κ_j_, Σ _o_j_, and per-run request count _N_) so readers can re-weight."

"When a workflow pairs models of different price and capability—such as an M4 coordinator over M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers (Sections 3.5 and 4.4)—let _m_j_ be the model serving request _j_ with unit prices (_p_m_^[u], _p_m_^[c], _p_m_^[o_]):" _C_cost_ = Σ [_p_^[u](_L_j_ − _κ_j_) + _p_^[c]_κ_j_ + _p_^[o]_o_j_], _η_cost_ = _W_/_C_cost_, Eq. (4), "whose reciprocal _C_cost_/_W_ is _cost per accepted task_. Cross-model comparisons report dimensionless cost ratios normalized to the all-M4 reference (1.00×, such as M4 High + M4 Medium in Section 4.4) alongside explicit API rate-card schedules and CNY totals."

Within-run decomposition with system prompt _S_, tool declarations _D_j_, accumulated history _H_j_ ≈ (_j_ − 1)_g_, and turn input _u_j_ (Figure 4): _L_j_ = _S_ + _D_j_ + _H_j_ + _u_j_, and Σ _L_j_ ≈ _N_(_S_ + _D̄_ + _ū_) + _gN_(_N_ − 1)/2, Eq. (5). "_Static prefixes are paid_ _N_ _times and history grows quadratically in_ _N_. Each mechanism in Section 3 targets a distinct term: Tool Search shrinks _D_j_, PTC and action batching cut _N_ and _g_, compaction and compact perception bound _g_, and compaction-window freezing preserves cache hits _κ_j_."

![Anatomy of the repeated context bill of one run, unbounded loop](images/source-p8-1.png)

![MiniMax Code bounds each term of the repeated context bill](images/source-p8-2.png)

Figure 4 caption as given: "Anatomy of the repeated context bill of one run (schematic), Eq. (5). (a) Without bounding, inline declarations _D_j_ are re-billed across all _N_ requests and raw history _H_j_ ≈ (_j_ − 1)_g_ compounds quadratically. (b) Section 3 bounds each term: compaction-window freezing preserves the byte-identical cached prefix _κ_j_, PTC and compact perception bound per-step growth _g_, Tool Search shrinks _D_j_, and multi-step programs and batches cut request count _N_." Legend transcribed: "_S_: system prompt _D_j_: tool declarations _H_j_: accumulated history _u_j_: turn input"; panels: "(a) Unbounded loop: context tax compounds" with "Request _j_ (_N_ turns)" and "(b) MiniMax Code: bound each term" with "Request _j_ (reduced _N_)" and "_g_" / "_N_".

### Attention layer
**Covers:** Section 2.2, Attention layer (p. 8)

"Human attention _A_ counts active goal minutes across the |X| tasks—on-task reading _A_read,i_, on-task writing _A_write,i_, and between-task recap _A_recap_ (re-orienting, polling, switching, cross-task finding)—excluding passive waiting:" _A_ = Σ(_A_read,i_ + _A_write,i_) + _A_recap_, _γ_ = 1 − _A_recap_/_A_, _Y_ = _W_/Σ(_A_read,i_ + _A_write,i_), _E_ = _η_att_ = _W_/_A_, Eq. (6). "Here _γ_ is on-task share, _Y_ is on-task return, and _E_ is accepted work per attention minute (Section 4 also reports hourly throughput _E_hr_ = 60_E_ in tasks/h)."

"Comparing coordinator harness _h_1_ against single-session baseline _h_0_ at matched worker model" _m_ "factors into amplification and retention:" _G_att_(_h_1_|_h_0;_m_) = _E_1_/_E_0_ = (_γ_1_/_γ_0_)[amplification] × (_Y_1_/_Y_0_)[retention], Eq. (7), "bounded at unchanged _Y_ by 1/_γ_0_ as in Amdahl's law (Amdahl, 1967). Because _γ_ and _Y_ interact—absorbing switches raises _γ_, condensing reports raises _Y_ even if _γ_ falls, whereas lossy relay lowers _Y_—_E_ is the headline metric and (_γ_, _Y_) are read together alongside quality."

### Leverage layer
**Covers:** Section 2.2, Leverage layer (pp. 8–9)

"Evaluated within one resource ledger—either weighted tokens or attention minutes, without adding across units—a reusable capability _c_ (skill, plugin, or Mini App) with build cost _B_c_, cumulative upkeep _M_c_, and per-reuse saving Δ_c,i_ (mean Δ̄_c_) over _n_c_ uses at non-inferior quality has dimensionless leverage, amortized task cost, and break-even reuse count:" Λ_c_ = Σ Δ_c,i_/(_B_c_ + _M_c_), _c̄_c_(_n_) = _c_0_ − Δ̄_c_ + (_B_c_ + _M_c_)/_n_, _n_*_c_ = (_B_c_ + _M_c_)/Δ̄_c_, Eq. (8).

"When _M_c_ consists only of fixed revision upkeep _M_c_^[upkeep] (as on the attention ledger, or for zero-footprint capabilities), _c̄_c_(_n_) approaches _c_0_ − Δ̄_c_ past finite break-even _n_*_c_ (Figure 5); when _M_c_ also accrues per-request token holding cost across unrelated turns, that ongoing tax shifts the asymptote and requires a minimum per-request reuse rate to break even (Section 5.3)."

![Amortized cost per task of a reusable capability](images/source-p9-1.png)

Figure 5 caption as given: "Amortized cost per task of a reusable capability under fixed build and revision upkeep _B_ + _M_, Eq. (8) (ongoing token holding cost shifts the asymptote as derived in Section 5.3). Past break-even _n_*, each further reuse yields a net saving approaching _c_0_ − Δ̄." Axes transcribed: "cost per task" vs "_n_ reuses" with ticks "4 8 12 16 20".

## 2.3 Propagation across layers
**Covers:** Section 2.3 (pp. 9–10)

"Because the token and attention layers share" _W_, "attention efficiency factors through token efficiency (Figure 6):" _E_ = _W_/_A_[task]_ × _A_[task]_/_A_ … = _γ η_tok ρ_[task]_, _G_att_ = (_γ_1_/_γ_0_) × (_G_tok_) × (_ρ_[task],1_/_ρ_[task],0_), Eq. (9), "where _A_[task]_ = Σ(_A_read,i_ + _A_write,i_) and _ρ_[task]_ = _τ_/_A_[task]_ measures weighted agent tokens sustained per on-task human minute."

"With _n_int_ interventions of mean writing time _w̄_ and _n_sw_ switches of resumption cost _r̄_," _A_write,i_ ≈ _n_int w̄_, _A_recap_ ≈ _n_sw r̄_, Eq. (10). "Leaner, cleaner contexts lengthen autonomous spans and reduce lost-in-the-middle constraint drift (Liu et al., 2024), lowering _n_int_, while simply burning more tokens for unchanged _W_ raises _ρ_ and lowers _η_tok_ identically without moving _E_."

"On the attention ledger, freed minutes fund capability creation and revision upkeep (_B_c_ + _M_c_, with attention-layer return Λ_c_), closing the loop over a task stream of value _W_P_ and baseline attention _A_^[0]_P_:" _E_P_ = _W_P_/(_A_^[0]_P_ − Σ(Λ_c_ − 1)(_B_c_ + _M_c_)), Eq. (11). "Capabilities with Λ_c_ > 1 compound efficiency across future tasks; unused capabilities (Λ_c_ < 1) lower it."

![Serial transmission across the three layers](images/source-p10-1.png)

Figure 6 caption as given: "Serial transmission across the three layers, Eqs. (9)–(11). Every transfer must clear the same quality gate (Section 2.4)." Verbatim gate callout on the figure: "**Quality gate on every arrow:** a gain counts only if _Q_(_m_, _h_) ≥ _Q_(_m_, _h_0_) − _ε_ (Section 2.4)".

## 2.4 Quality constraint
**Covers:** Section 2.4 (pp. 10–11)

"Abandoning hard, below-average-efficiency tasks _F_ artificially inflates _W_/_C_ whenever (_W_ − _W_F_)/(_C_ − _C_F_) > _W_/_C_ ⟺ _W_F_/_C_F_ < _W_/_C_," Eq. (12). "Every harness optimization is therefore posed subject to an explicit quality gate:" max_h_ _η_k_(_m_,_h_) subject to _Q_(_m_,_h_) ≥ _Q_(_m_,_h_0_) − _ε_, Eq. (13), "with _ε_ = 0.05 on the native 0–1 scale—equivalent to 5 points on 100-point suites and 5 percentage points on pass-rate suites—fixed _before_ execution and tested via the lower bound of the 95% paired task-bootstrap interval [_ℓ_, _u_] for ΔQ̂ = _Q_(_m_,_h_) − _Q_(_m_,_h_0_) (Efron, 1979) (one-sided _α_ = 0.025; Table 2 and Figure 7). Comparisons run without a pre-specified margin report intervals without claiming a formal optimization verdict, reporting resource savings accompanied by a score drop separately as cost–quality trade-offs."

Table 2 decision rule ("Decision rule for every efficiency claim in this report on the layer's target resource _C_k_ (_τ_, _C_cost_, or _A_), reported alongside task score, success rate, raw/uncached/cached/output tokens, requests, retries, and tokens per accepted task"):

| Quality (ΔQ̂ with 95% CI [_ℓ_, _u_]) | Target resource _C_k_ | Verdict |
|---|---|---|
| Superior (_ℓ_ > 0) | Not higher | Valid optimization |
| Non-inferior (−_ε_ < _ℓ_ ≤ 0) | Lower | Valid optimization |
| Superior (_ℓ_ > 0) | Higher | Quality–cost trade-off; reported separately |
| Inferior (_u_ ≤ −_ε_) | Lower | Cost–quality trade-off (not a valid optimization); reported separately |
| Crosses margin (_ℓ_ ≤ −_ε_ < _u_), or _ℓ_ ≤ 0 without fixed _ε_ | Lower | Inconclusive gate (not claimed as optimization; add runs or report trade-off) |
| Not superior (_ℓ_ ≤ 0) | Not lower | Not an optimization (equal/higher cost or regression) |

![The quality-constrained decision plane](images/source-p11-1.png)

Figure 7 caption as given: "The quality-constrained decision plane (schematic). Savings count as valid optimizations only when the 95% CI stays above _Q_0_ − _ε_." Axes transcribed: "_Q_ quality" (with "_Q_0_" and "_Q_0_ − _ε_") vs. "resource _C_k_ (tokens, requests, minutes)".
