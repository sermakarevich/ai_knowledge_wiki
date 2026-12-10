[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Reward Reparameterization and Start of Single-Agent Code Optimization
**In one sentence:** A monotone reward reparameterization preserves rankings and local-maxima structure but makes all reward-value-based metrics non-universal, so only rank-based measures survive, and single-agent code optimization must therefore be analyzed via IID best-reward empirical distributions where solution diversity drives performance and continual learning is measured as compute efficiency versus IID with semantic and behavioral distances quantifying program differences.
## Key points
- The same optimization problem can be reparameterized as _R_~(_x_) = _F_(_R_(_x_)) with monotone _F_: R → R, preserving reward ranking and local-maxima structure but changing hill-climbing dynamics and continual-learning effects when they depend on reward values.
- Value-based properties such as mean reward across a distribution or reward differences between harnesses are non-universal under reparameterization, while only rank-based properties survive, such as median-solution properties and iterations required for an iso-reward level.
- There is a canonical reward parameterization for NK models but none for code optimization tasks; pre-training has a natural average via next-token cross-entropy loss, whereas autoresearch cannot simply average over tasks.
- Memoryless single-agent optimization uses IID LLM calls as the identity harness _H_(Γ) = Γ, and best-reward _R_^[IID](_C_) follows the extreme-value distribution of the empirical reward distribution, which itself depends on LLM, reasoning effort, and prompt details.
- Larger solution diversity, measured by reward variance and the full reward distribution, usually leads to better all-time-best reward _R_^(_C_); explicitly prohibiting the dominant memorized strategy (Diversity prompt) increases diversity and performance, rescuing models that generate the same solution in 90%+ of attempts.
- Continual learning is quantified as compute efficiency relative to IID calls (Equation (1)) and depends on task, LLM, reasoning effort, and degree of exploration, as shown for Muse models on four tasks and GPT-6 Luna on circle packing.
- Semantic distance _d_sem_ compares centered natural-language description embeddings of programs and resolves only down to fuzziness _d_fuzz_ = E_x_[_d_sem_(_x_,_x_′)], while behavioral distance _d_beh_ compares black-box behavior on the same inputs and must be defined case-by-case.
---
## Reward reparameterization
**Covers:** Reward-reparameterization discussion through Figure 4 (N = 512 NK landscapes)

> "Reward function of the _same_ optimization problem can be prescribed completely _differently_."

The chunk defines:

_R_~(_x_) = _F_(_R_(_x_)).

Applying monotone _F_:

- does not change the structure of local maxima because monotonicity preserves reward ranking, but not values;
- can make hill-climbing dynamics and continual-learning effects quite different if they depend on reward values.

Consequences stated:

- reward reparameterization renders all numerical-value-based properties non-universal, such as mean reward across distribution and differences in rewards from one harness to another;
- only rank-based properties survive, such as properties of the median solution and properties of the number of iterations required for iso-reward level.

Canonical choice:

- natural to analyze NK-model reward via canonical parameterization;
- no such canonical reward exists in code optimization tasks;
- in principle the same issue holds for pre-training, but there every task contributes to the same observable — cross-entropy loss on next-token prediction — so there is natural averaging over tasks;
- for autoresearch tasks cannot simply average, making a "canonical" reward choice unclear.

Footnote in chunk: "During pre-training it is customary to compare compute needed to achieve a certain loss scale when doing A/B testing."

### Figure 4: continual-learning advantage on N = 512 random-partner NK landscapes
**Covers:** Figure 4 panels (a)–(l), K = 8, 64, 256, 448

Columns represent different _K_ values in the model.

- (a–d) Mean best reward _R_^(_C_) of Metropolis at all temperatures _θ_ ∈ [0, 0.8] (color) and of IID sampling (black).
- (e–h) Mean best reward gap _δ_(_C_) = _R_^_Met(_C_, _θ_) − _R_^_IID(_C_) at four fixed temperatures _θ_.
- (i–l) Iso-reward compute efficiency _C_IID_/_C_Met_ versus Metropolis compute, using the compute-wise envelope over temperatures.
- Color denotes the target reward _R_^.
- Chunk directs reader to "See Figure 6 plot for real autoresearch tasks."

![Figure 4 panels for N=512 NK landscapes, K = 8 through 448](images/source-p18-1.png)

## Single-agent code optimization
**Covers:** Section 3.2 introduction and memoryless dynamics through Figure 5

> "In this section we will investigate the details of single agent autoresearch dynamics focusing on best reward and continual learning."

Dependence emphasized on:

1. task,
2. LLM,
3. effort level,
4. harness (including the prompt).

### Memoryless dynamics
**Covers:** IID LLM calls, Direct versus Diversity prompts

Following the NK-model random-program generation without feedback, here IID calls to the LLM are used, described as identity harness:

_H_(Γ) = Γ.

This is noted as the regime for most benchmarks.

Best-reward _R_^[IID](_C_) tracks best attempts and follows the extreme-value distribution of the _empirical_ reward distribution. The empirically measured reward distribution is unknown for real problems and depends on LLM, reasoning effort, and exact prompt details; see Figure 5.

Robust effect across tasks, models, and effort levels:

- main contributor to better performance is diversity of generated solutions;
- one simple measure is reward variance and, more generally, the full reward distribution;
- larger diversity usually leads to better all-time-best rewards _R_^(_C_);
- variance can be controlled by modifying the prompt, although simply asking for diverse solutions does not work;
- agents strongly prefer one or few memorized solutions/approaches; explicitly prohibiting these solutions usually increases diversity and performance.

Terminology:

- _Direct_ prompt: plain task prompt;
- _Diversity_ prompt: prompt that additionally forbids the model's dominant strategy.

Prompt texts and the forbidden strategy for each task, model, and effort are given in Section C (Prompts C.1.1 and C.1.2 for bin packing). Effect is particularly stark in small models such as Sonnet and Luna (for Sonnet, on a single fixed evaluation stream; Figure 26 in the appendix). These models appear diversity-"collapsed," generating the exact same solution in 90%+ of attempts; prohibiting it leads to much more diverse behavior.

### Figure 5: reasoning and prompt effects in memoryless bin packing
**Covers:** Figure 5 with fresh evaluation streams, Muse Spark 1.3, GPT-6 Luna, Claude Opus 5.5

Rows show Muse Spark 1.3, GPT-6 Luna, and Claude Opus 5.5:

- (a, d, g) Mean best reward _R_^(_C_) versus IID proposals _C_;
- (b, e, h) versus mean cumulative output tokens;
- (c, f, i) Reward histograms for Direct and Diversity prompts, with means and standard deviations shown per effort level as dispersion bars.

Color denotes reasoning effort. IID Direct prompt uses solid curves; IID Diversity prompt uses dotted curves.

Further stated:

- effort level also affects diversity, but its relation to reward variance depends on both LLM and prompt, as shown by Muse Spark 1.3, GPT-6 Luna, and Claude Sonnet/Opus 5.5 comparisons;
- Claude Sonnet 5.5 and Claude Opus 5.5 medium-effort comparisons use a single fixed evaluation stream (Figure 26 in the appendix);
- similar plots for other tasks are in Section C.

## Continual learning on code tasks
**Covers:** Continual-learning measurement and Figure 6 (five code tasks)

To quantify continual learning the chunk adopts the Section 3.1.2 strategy: compute efficiency relative to IID calls (Equation (1)). The amount of continual learning depends on task and degree of exploration as anticipated from the NK model, and also on LLM and reasoning effort. Figure 6 shows continual learning of Muse models on four tasks and GPT-6 Luna on circle packing.

Figure 6 layout, per caption:

- Columns show five code tasks with different models and reasoning efforts.
- (a–e) Mean best reward _R_^(_C_) for Metropolis at each temperature _T_ (color) and IID sampling with Direct prompt (black) and Diversity prompt (gray dashed).
- IID Diversity prompt excludes the dominant strategy in each problem: (a) best fit for bin packing, (b) compensated TF32 for square matmul, (c) Wanda for pruning, (d) lattice packings for circle packing, and (e) differential evolution for function minimization.
- (f–j) Mean best reward gap _δ_(_C_) = _R_^_Met(_C_) − _R_^_IID(_C_) between Metropolis and IID Direct prompt.
- Bands in (a–j) show ±1 standard error across runs.
- (k–o) Iso-reward compute efficiency _C_IID_(_R_^)/_C_Met_(_R_^) versus _C_Met_(_R_^), where each _R_^ uses the temperature that reaches it first.
- Red dashed lines show power-law fits _a C_Met_[β][−][1] to the rising part, with 90% interval of _β_ in brackets; black dash-dotted lines are constant fits _A_ to the plateau (k, l, o) or saturation (n).

![Figure 6 panels for continual learning on code tasks with Metropolis versus IID](images/source-p20-1.png)

## Defining distances between programs
**Covers:** Section 3.2.1 through Equation (24) and Figures 7–8

Motivation: observe continual learning directly at the level of averaged agent trajectories by measuring how much the next solution "differs" from the previous one. Bit strings have Hamming distance; code optimization tasks need a careful definition. Chunk states there are several _a priori_ uncorrelated notions of distance and defines two.

### The semantic distance
**Covers:** Equations (18)–(21), semantic space, Figure 7, Figure 8

Semantic distance attempts to quantify how different the ideas underlying two programs are. For NK, it is simply normalized Hamming distance _d_(_x_, _y_). For code, direct source-code comparison can be dominated by implementation details, so each program is represented with embeddings of natural-language descriptions of its source code; full technique is in Section B.

Procedure:

- use _n_des_ descriptions per program; embedding of _m_th description of _x_ is _e_m_(_x_);
- center each embedding by subtracting mean embedding _µ_ of diverse programs for the task:

_e_~_m_(_x_) = _e_m_(_x_) − _µ_. (18)

- semantic similarity is mean pairwise cosine similarity between centered embeddings:

_s_sem_(_x_, _y_) = (1/_n_des_[2]) Σ_m Σ_n [_e_~_m_(_x_)^⊤ _e_~_n_(_y_) / (‖_e_~_m_(_x_)‖_2 ‖_e_~_n_(_y_)‖_2)]. (19)

- because _n_des_ descriptions differ, _s_sem_(_x_, _x_) < 1 in general, so semantic distance is:

_d_sem_(_x_, _y_) = 1 − _s_sem_(_x_, _y_) / √[_s_sem_(_x_, _x_) _s_sem_(_y_, _y_)]. (20)

This vanishes for identical programs described identically (Section B).

Fuzziness:

- every description is a separate stochastic generation, so _d_sem_ vanishes only when a program is compared with itself through the same descriptions;
- two independent sets of _n_des_ descriptions of the same program, denoted _x_ and _x_′_, generically lie at nonzero distance;
- resolution is quantified by mean self-distance:

_d_fuzz_ = E_x_[_d_sem_(_x_, _x_′_)]. (21)

Programs closer than about _d_fuzz_ cannot be told apart.

Centered embeddings place every program in a semantic space. Figure 7 shows this space for bin packing projected onto first two principal components. Programs fall into a few clusters of related strategies identified with _k_-means (Section B.4). The Diversity prompt moves most IID programs into a different cluster (a, b), and Metropolis walkers at _T_ = 0 stay in one cluster while warmer walkers move between clusters (c–e).

Figure 7 details:

- (a, b) PCA maps for Claude Opus 5.5 at medium effort with (a) IID Direct and (b) IID Diversity prompts; colors show reward; light gray dots show the other setting; stars mark five highest-reward programs; labels name three _k_-means clusters with names generated by GPT-6.1 Sol.
- Diversity prompt moves most programs from Conservative Best-Fit cluster to Sequential Score Differencing cluster.
- (c–e) PCA maps for Metropolis walkers of Muse Spark 1.3 at low effort at different temperatures; marker colors denote reward; light gray dots show all walkers at that temperature; line from triangle to star shows trajectory of walker with highest final reward; shaded regions mark _k_-means clusters.
- Walkers at _T_ = 0 rarely move across clusters, whereas higher-temperature walkers keep moving between clusters.

![Bin-packing programs in semantic space, IID and Metropolis walkers](images/source-p22-1.png)

Figure 8 details:

- semantic distance along single-agent trajectories in five code tasks;
- rows show Metropolis at _T_ = 0 (a–c) and at best-reward temperature of each task (d–f);
- columns show _d_sem_ between programs (a, d) 8 steps apart versus _t_, (b, e) relative to first program versus _t_, and (c, f) time lag _τ_ apart but observed at _t_ = 64;
- for IID sampling, _d_sem_ ≈ 1 (Figure 20);
- lines show mean over runs; bands show ±1 standard error.

### The behavioral distance
**Covers:** _d_beh_ definitions, Equations (22)–(24), probe-set note

Behavioral distance _d_beh_ is complementary to _d_sem_: it quantifies how differently _x_ and _y_ behave on the same inputs, treating each program as a black box. Unlike _d_sem_, it must be defined case-by-case, and not all autoresearch tasks admit a natural definition.

- **NK model.** Compare bit-by-bit scores with _R_i_(_x_) the local reward of bit _i_ in Equation (5):

_d_beh_(_x_, _y_) = √[(1/_N_) Σ_{_i_=0}^{_N_−1} (_R_i_(_x_) − _R_i_(_y_))²]. (22)

- **Bin packing.** Program _x_ is a priority function: given next item and remaining capacities of feasible bins, it returns one score per bin and the item goes to highest-scoring bin. Take 8 verifier streams of _L_ = 500 items with bin capacity _C_ = 150 (fixed stream plus seven held-out ones) and pack each with four reference policies (Best Fit, First Fit, Worst Fit, random placement), giving 32 reference packings and _P_ = 32_L_ = 16,000 reference states (_w_l_, _b_l_), where _w_l_ is item size and _b_l_ are remaining capacities. Each program is called on all _L_ states of each packing in order, with fresh namespace per packing, and its signature is chosen bin _σ_x_(_l_) = arg max_j _x_(_w_l_, _b_l_)_j_ at every state _l_ = 1, ..., _P_. Then:

_d_beh_(_x_, _y_) = (1/_P_) Σ_{_l_=1}^{_P_} **1**[_σ_x_(_l_) = _σ_y_(_l_)]. (23)

All bin-packing _d_beh_ results use this definition; Section D.3 compares it with smaller probe sets.

- **DINOv3 pruning.** Program _x_ assigns importance to each of _W_ prunable weights; evaluator keeps highest-scoring half, defining binary mask _m_x_ ∈ {0, 1}[_W_]. Reward is deterministic in the mask, so use normalized Hamming distance between masks:

_d_beh_(_x_, _y_) = (1/_W_) Σ_{_w_=1}^{_W_} **1**[_m_x_(_w_) = _m_y_(_w_)]. (24)

Probe-set footnote: reference states are visited by four simple heuristics rather than the compared programs. On-policy alternatives were also tested: packing distances ignoring bin labels (transfer distance and variation of information) and cross-play distance, the fraction of decisions on which _y_ disagrees with _x_ on states visited by _x_, symmetrized. For 600 IID Direct and 600 Metropolis (_T_ = 0.2) programs at medium effort, cross-play distance correlates with Equation (23) at _r_ ≈ 0.9 with similar reward correlation function, correlation lengths 0.42 and 0.54 of mean pair distance versus 0.62 and 0.51; it places more IID Direct programs near Best Fit (36% versus 21%) and about as many proposals (16% versus 19%); although not strictly a metric, only 0.2–3% of triples violate triangle inequality; packing distances are less useful because one different decision changes the rest of the packing, so nearly all distinct-program pairs lie at 0.7–1.3 times mean distance.
