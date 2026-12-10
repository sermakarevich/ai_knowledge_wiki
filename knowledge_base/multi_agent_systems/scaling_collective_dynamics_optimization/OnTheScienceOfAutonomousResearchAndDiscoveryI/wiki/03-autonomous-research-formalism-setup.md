> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 2 Autonomous research — formalism and setup
**In one sentence:** Autonomous code-optimization research is formalized as an agent-plus-harness sampler over valid programs maximizing a verifier-scored reward, with a Metropolis acceptance rule for continual learning and an N-K binary-string landscape model whose ruggedness parameter K interpolates between sequential (smooth, K≈0) and parallelizable (rugged, K large) search regimes, exemplified by a bin-packing priority-function task.
## Key points
- The task is: agent A (model + harness) generates a valid program x to maximize verifier reward R(x); after each submission it receives reward or error trace and generates a new program x′, while harness-managed context Γ(t) evolves.
- Sampling is formalized as x^(t) ∼ π_A(·|Γ(t−1)) with context update Γ(t) = H(Γ(t−1)); time-independent Γ gives static IID sampling, while time-dependent Γ(t) is continual learning and the source of glassy dynamics.
- Cost is measured as compute C = Σ c(t′), and the optimization objective is the all-time best reward R̂(C) = max_{C′≤C} R(C′).
- The Metropolis harness keeps a reference program x_t with reward R_t and accepts a proposal x_{t+1} with probability p_t = min(1, exp((R(x_{t+1}) − R(x_t))/T)); T = ∞ always accepts (keep most recent, high fluctuations) and T = 0 accepts only improvements (keep all-time best, low fluctuations).
- The NK model reduces programs to fixed-length binary strings of length N (|X| = 2^N), with total reward R(x) = (1/N) Σ_{i=0}^{N−1} R_i(x_i; x_{i_1},…,x_{i_K}) where each local function over K+1 bits is random uniform U[0,1]; K tunes ruggedness and typical random-string reward is 1/2 on average.
- Reward distribution is Gaussian independent of K (Eq. 6), while K controls correlation versus Hamming distance d with correlation length ℓ = N/(K+1); K = 0 gives a single separable global maximum (sequential regime) and K = N−1 gives the Random Energy Model with uncorrelated states (fully parallelizable regime, R̂(C) ∝ √(log C)).
- With Metropolis sampling there is a dynamical glass transition at T_g: T ≪ T_g traps the sampler in isolated local optima for times exponential in N, T ≫ T_g over-explores, and beyond a compute scale C > C_⋆ the reward-optimal temperature T_⋆ lies just above T_g; temperature is reported in dimensionless units θ = T/δR set by typical single-bit reward fluctuation δR.
- The exemplary bin-packing task searches over valid Python priority functions mapping bin capacities to placement scores, scored by R(x) = −100(Σ_s B_s(x)/Σ_s L_s − 1) ≤ 0 with lower bound L_s = (1/Ξ)Σ_t a_{s,t}; most experiments use one fixed OR3-style stream (500 integers from {20,…,100}, capacity Ξ = 150, fixed seed, deterministic landscape prone to overfitting) plus a random-64 variant (S = 64 fresh streams per evaluation).
---
## 2.1 General formulation
**Covers:** Section 2, Section 2.1 (general formulation; Metropolis harness)

The chunk states the goal explicitly:

> "In this section, we will focus on formulating code optimization tasks and formulate the minimal theoretical model that abstracts the key elements allowing us to analyze it in great detail and make predictions."

Three ingredients of autoresearch are named: (i) valid program space X, (ii) abstract landscape R(X) over valid programs, (iii) the agent (LLM model plus harness) viewed as a sampling algorithm over x.

Formal sampling rules (verbatim notation):

| Equation | Statement in chunk |
|---|---|
| (2) | x^(t) ∼ π_A(·\|Γ(t−1)) — new program at step t sampled from agent conditioned on prior context |
| (3) | Γ(t) = H(Γ(t−1)) — harness updates context after feedback R(x) is received |
| Objective | R̂(C) = max_{C′≤C} R(C′) where C = Σ c(t′) is compute |

Additional details preserved:
- Programs are token sequences x = x_0, x_1, …, x_N that must be valid (no errors, actually solves the task); the formulation also covers diffs x − x′.
- The formulation covers FunSearch- and AlphaEvolve-style tasks (Romera-Paredes et al., 2024; Novikov et al., 2025).
- If Γ is time-independent (e.g. IID sampling), the same distribution π_A(·\|Γ) is sampled every step with measurable static mean, variance, and extrema; continual learning is time-dependence of Γ(t), which — with an appropriate harness — yields better rewards over time but also causes glassy dynamics.
- Harness meta-learning generalization H = H(t) is noted but explicitly not considered in this work.

### Metropolis harness
**Covers:** Section 2.1, Metropolis harness definition (Eq. 4)

Context at step t holds a reference program x_t with reward R_t = R(x_t), analogous to the current bit string in Monte Carlo. The LLM proposes x_{t+1}; it replaces x_t with probability:

p_t = min(1, exp((R(x_{t+1}) − R(x_t))/T)) — Eq. (4)

If accepted, R_{t+1} = R(x_{t+1}); otherwise R_{t+1} = R_t. Temperature T controls exploration: T = ∞ makes every proposal the new reference (high reward fluctuations); T = 0 admits only higher-reward programs (very low fluctuations).

## 2.2 NK theory of autoresearch
**Covers:** Section 2.2 (program space; landscape; sampler)

The chunk requires three model ingredients — program space X, reward R(x) for x ∈ X, sampler π_A(·\|Γ(t)) — and introduces the simplest model capturing universal behaviors, with the caveat that determining what it captures and what it does not is a main goal.

### Program space
A program x is a discrete string of strongly correlated tokens. Following Kauffman and Weinberger (1989), each token x_i is 0 or 1, strings have fixed length N ("N" part of NK), so |X| = 2^N (exponentially large in N).

### Landscape
Each index i is assigned K < N neighbor indices i_1,…,i_K sampled uniformly without replacement (a K-regular graph over N bit-nodes). Local reward R_i(x_i; x_{i_1},…,x_{i_K}) is a random function over K+1 bits with each output sampled from U[0,1]. Full reward:

R(x) = (1/N) Σ_{i=0}^{N−1} R_i(x_i; x_{i_1},…,x_{i_K}) — Eq. (5)

K tunes ruggedness:
- K = 0: single (global) maximum, separable problem.
- K ≪ N: smooth landscape, rewards of nearby (Hamming-distance) states strongly correlated ("sequential" regime).
- Large K: rugged landscape with many local optima, rapid decorrelation with Hamming distance ("parallelizable" regime).
- Typical random bit-string reward is 1/2 on average.

### Sampler
Two samplers are used:
- IID / benchmark mode: random bit strings with no conditioning on the previous string; track all-time best R̂^IID(C); essentially pass@t mode; sampled uniformly for simplicity (a prior could model the LLM prior).
- Metropolis single-bit sampler: construct x′ from x by flipping a single (or possibly several) randomly picked bit(s); context Γ(t) is state x(t); update follows Metropolis rule (4) with temperature T, which must be tuned to compute C (number of samples) and landscape complexity K. One sample is one valid program; invalid attempts leave the current program unchanged and for most tasks are not counted (per-task convention in Section C). Metropolis-beats-IID advantage defines continual learning via δ(C) and ℓ(C) in Eq. (1).

The simplest model is fully described by N, K, T; multiagent generalization is n samplers/agents periodically communicating rewards and states. Intuition stated in chunk: K/N characterizes whether iterative refinement is a good strategy, T characterizes willingness to explore new solutions.

## 2.2.1 Some facts about NK theory
**Covers:** Section 2.2.1 (reward distribution; solvable limits; glass transition; dimensionless temperature)

### Reward distribution
The NK reward distribution is Gaussian and independent of K:

P(R) = N(1/2, 1/(12N)) — Eq. (6)

K encodes correlation between rewards at nearby states. Correlation between R(x) and R(x′) at Hamming distance d decays with correlation length ℓ:

⟨R(x)R(x′)⟩ ≈ e^{−d/ℓ}, ℓ = N/(K+1) — Eq. (7)

per Weinberger (1991) and Fontana et al. (1993). When K ∼ N, reward decorrelates rapidly; when K ≪ N, correlation persists even at large distances (smooth at d ∼ ℓ, rugged at larger distances). Correlation can be measured by unbiased (T = ∞) random walks (Weinberger, 1990), with an analogous program-landscape characterization promised below.

### Solvable limits
NK theory is analytically tractable at K = 0 and K = N−1 (Kauffman and Levin, 1987; Kauffman and Weinberger, 1989):
- K = 0: separable single-maximum problem; R̂(C) rises rapidly to the global optimum; sequential case where reward increases stack additively because bits decouple.
- K = N−1: Random Energy Model (REM) (Derrida, 1980, 1981); every new state is uncorrelated with the previous one; fully parallelizable since reward depends only on number of observed states. Metropolis and any nontrivial sampler reduce to IID sampling of the Gaussian reward, so extremal-value statistics give large-C scaling:

R̂(C) ∝ √(log C) — Eq. (8)

The chunk notes the same extremal-value reasoning models LLM test-time scaling (Li et al., 2026; Wang et al., 2026).

### Glass transition
Under Metropolis exploration there is a dynamical glass transition at T_g (Bouchaud, 1992; Bouchaud et al., 1997): T ≪ T_g eventually traps the sampler in an isolated local optimum or cluster for times exponential in N (no exploration outside the local neighborhood on realistic timescales); T ≫ T_g avoids trapping but struggles to reach tops of local maxima due to exploration derailing. After compute C > C_⋆, the R̂(C)-maximizing optimal temperature T_⋆ lies right above T_g.

Temperature units are fixed by typical reward fluctuation under a randomly proposed update (exactly computable for all K, N for single-bit Metropolis); dimensionless temperature:

θ = T/δR — Eq. (9)

with δR involving √((K+1)/(6N)) (equation extraction is garbled in the chunk). For code tasks δR is not computable a priori and must be measured empirically to fix temperature units. A Kauffman-DNA footnote gives the original genetic-biology motivation of NK; cluster-NK and small-N Edgeworth-correction footnotes are also noted.

## 2.3 Autoresearch tasks: algorithmic search and code optimization
**Covers:** Section 2.3–2.3.1 (task class; bin-packing example; tradeoffs)

The task class: a deterministic evaluator E takes input S (a single file of code) and returns reward R(S). The evaluator may be specified to the agent in language/code or contain hidden data features; in the experiments the agent does not have evaluator code access.

### 2.3.1 An exemplary task: bin packing
High-level task: S streams of integer-sized items from an unknown distribution must be packed online into bins of capacity Ξ; each arrival goes into an existing bin or a newly summoned bin, items cannot be split, and reward is higher when less empty space remains. Implementation follows Romera-Paredes et al. (2024).

Program space: each program x is a valid Python priority-function block with the fixed interface below; the verifier supplies bins, applies the highest-scoring action, and x arbitrates reusing existing capacity versus opening a new bin.

![Bin-packing priority-function interface](images/source-p13-1.png)

Landscape: for stream s with items a_{s,1},…,a_{s,T}, B_s(x) is bins used by x and the volume lower bound is:

L_s = (1/Ξ) Σ_{t=1}^{T} a_{s,t} — Eq. (10)

For S streams:

R(x) = −100(Σ_{s=1}^{S} B_s(x)/Σ_{s=1}^{S} L_s − 1) — Eq. (11)

Higher is better with R(x) ≤ 0; R(x) = 0 exactly when the lower bound is reached on every stream (possibly unachievable). Most experiments use a single fixed stream (S = 1, R = −100(B_1/L_1 − 1)); the random-64 variant draws S = 64 fresh streams per evaluation.

Distribution and evaluation specifics:
- OR3-style streams per Romera-Paredes et al. (2024): 500 integers uniform from {20,…,100}, Ξ = 150, fixed evaluation seed so each x sees the same stream (fixed deterministic landscape, prone to overfitting; best solutions here and in Romera-Paredes et al. overfit; regularized variant in Section C.1.1).
- Verifier initializes B bins at full capacity, processes items online/irreversibly, filters to bins with sufficient remaining capacity, passes capacities to priority, places the item in the highest-scoring bin, and counts every bin whose capacity changed.
- Program x is reused through one stream and may retain internal state (stateful solutions that learn the distribution from early examples); priority is executed anew per stream so no state leaks across streams.

Sampler (Metropolis harness): context Γ(t) = Γ_0 + Γ_feedback(t); constant Γ_0 specifies the task and instructs reward optimization (improve current program or explore anew); time-dependent Γ_feedback(t) holds the most recent accepted attempt. Acceptance follows Eq. (4): T = 0 keeps the all-time best, T → ∞ keeps the most recent attempt, general T interpolates exploitation (T = 0) versus exploration (T ≫ 0).

Tradeoffs (no a priori correct setup):
- Deterministic vs. noisy landscape: fixed seeds cause overfitting/generalization gap; random seeds give noisy reward with implicit SGD-like hill-climbing regularization and change solution types.
- Allowing stateful solutions: models exploit task information gained during evaluation (e.g. logging past-stream information via default latent variables), shifting from simple heuristics to complex ML-driven solutions as evaluator-provided data grows.
- Prompting and anchoring: models are context-sensitive — revealing the item distribution gets used, example solutions anchor search, and improve-only-on-current instructions reduce exploration.

Note: the tail of this chunk file continues into Section 3 single-agent autoresearch (NK coupon-collector/extremal-value dynamics, Figures 2–3, continual-learning crossover Eq. 17); that material belongs to the next wiki page and is not covered here beyond this pointer.
