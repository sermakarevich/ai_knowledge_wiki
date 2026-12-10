> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix F — Multiagent Communications: Initial Examples
**In one sentence:** This appendix gives initial examples of how communication between agents changes the time–compute tradeoff, comparing five NK strategies and a shared-parent LLM collaboration scheme against independent-agent baselines.
## Key points
- The appendix tests NK communication at _N_ = 512 with _K_ = 4, 16, 64, 128, 448, using _n_ agents that each perform one reward evaluation per sequential step, with wall-clock time _t_ and total compute _C_ = _nt_ (idle agents still charged).
- The independent-agents baseline runs _n_ separate single-flip Metropolis chains from one shared random start with no communication, taking the best record among the _n_ chains.
- Speculative Metropolis shares one state _x_ across _n_ agents that each test a different random single-bit flip in parallel, applies the first accepted proposal in fixed agent order, and thereby "reproduces the sequential Metropolis chain exactly while advancing it by up to _n_ steps per round."
- Optimistic parallel flips Metropolis-test _n_ distinct single-bit flips at once, apply a lone acceptance directly, and re-test a jointly flipped state with one extra evaluation and one extra sequential step when several flips are accepted, because "flips of interacting bits do not add" — with no knowledge of which bits interact required.
- Coloring partitions bits into color classes of the interaction graph so no reward contribution depends on two bits of the same class, tests distinct bits of one class in parallel, and applies all acceptances together with no re-check; it requires the interaction graph and its class size caps useful agents, "which removes the speedup at _K_ = 64."
- All strategies start from one shared random state, temperatures are selected on 16 landscapes and reported on 16 held-out landscapes, and Figure 67 compares the five strategies at a fixed target while Figure 68 compares independent versus collaborating LLM agents on DINOv3 pruning at _T_ = 1/16.
- The LLM comparison pits independent Metropolis agents against collaborating agents that "share one parent per round" (generate _n_ children from a common parent), shown for Muse Spark 1.3 and GPT-6 Luna at low and high reasoning effort.
---
## F setup and measures
**Covers:** Appendix F, source pp. 119–122 (chunk 20/20; Figures 67–68)

> "In this Appendix we give initial examples of how communication between agents changes the time-compute tradeoff."

| Item | Specification in chunk |
|---|---|
| Model | NK model at _N_ = 512 and _K_ = 4, 16, 64, 128, 448 |
| Agents and time | _n_ agents; each agent performs one reward evaluation per sequential step; wall-clock time _t_ counts sequential steps; total compute _C_ = _nt_ (an idle agent is still charged) |
| Starts | All strategies, including the independent baseline, start from one shared random state |
| Temperatures | Selected on 16 landscapes, reported on 16 held-out landscapes |
| NK target | _R_ = _r_0 + 0.95(_R_max_ − _r_0), where _r_0 and _R_max_ are the single-walker record reward at _t_ = 1 and _t_ = 2^20 |
| DINOv3 target | _R_ = _r_0 + 0.95(_R_max_ − _r_0), where _r_0 and _R_max_ are the mean best-record reward of a single chain at _t_ = 1 and _t_ = 1024; temperature _T_ = 1/16 |
| DINOv3 columns | Muse Spark 1.3 and GPT-6 Luna at low and high reasoning effort |
| Plotted quantities | Expected wall-clock latency _t_n_ at which an _n_-agent team first reaches the target versus cost _C_n_ = _n t_n_; latency and cost versus _n_; gray lines mark perfect speedup _t_1/_n_ and constant cost _C_1 |

## F.1 NK model communications — the five strategies
**Covers:** Section F.1, source pp. 119–120

| Strategy | Mechanism as stated in chunk |
|---|---|
| Independent agents | "_n_ agents run separate single-flip Metropolis chains from the same shared random state and never communicate. The result is the best record among the _n_ chains. This is the baseline used throughout the paper." |
| Speculative Metropolis | "_n_ agents share one state _x_, and each evaluates a different random single-bit flip of _x_ together with its own Metropolis accept/reject test, all in parallel. The first accepted proposal in a fixed agent order is applied and the later ones are discarded. Because a rejected proposal leaves _x_ unchanged, this reproduces the sequential Metropolis chain exactly while advancing it by up to _n_ steps per round." |
| _n_-neighbor softmax | "_n_ agents evaluate _n_ distinct single-bit flips of a shared state _x_, with reward changes Δ_R_1, …, Δ_R_n_. The next state is drawn from _x_ and its _n_ flipped neighbors with probabilities proportional to 1, e^[ΔR_1/T], …, e^[ΔR_n/T]. For _n_ = 1 this is heat-bath (Glauber) dynamics; for larger _n_ the single trajectory is biased toward the best of the sampled neighbors." |
| Optimistic parallel flips | "_n_ agents Metropolis-test _n_ distinct single-bit flips of a shared state at once. A single accepted flip is applied directly; when several are accepted, the state with all of them flipped is evaluated once more and accepted or rejected by a Metropolis test on its total reward change, because flips of interacting bits do not add. The strategy needs no knowledge of which bits interact, at the expense of one extra evaluation and one extra sequential step whenever a joint move is tested." |
| Coloring (parallel non-interacting flips) | "The bits are partitioned into color classes of the interaction graph, so that no reward contribution depends on two bits of the same class. In each round the _n_ agents Metropolis-test distinct bits of one class, and all accepted flips are applied together; their reward changes add exactly, so no re-check is needed. Unlike the other strategies it requires the interaction graph, and the class size caps the number of useful agents, which removes the speedup at _K_ = 64." |

## Figure 67 — NK communication results (described, not re-estimated)
**Covers:** Figure 67 caption and surrounding text, source p. 121

> "Communication in the _N_ = 512 NK model; columns show _K_ = 4, 16, 64, 128 and 448. Colors denote the five strategies described in the text; the independent baseline is the best of _n_ chains from the same start."

Panels as captioned:

- (a–e) Latency _t_n_ versus computational cost _C_n_ = _n t_n_.
- (f–j) Latency versus agent count _n_ (axis ticks 1, 4, 16, 64, 512).
- (k–o) Computational cost versus _n_, with gray reference lines for _t_1/_n_ and _C_1.

No numeric winners are transcribed here because the chunk preserves only the caption, axis ticks, and the coloring caveat at _K_ = 64 quoted above — not the plotted values. The chunk's image tiles (`../images/source-p121-*.png`, 15 tiles) are fragments of these panels and are not embedded individually because no single tile carries a readable key point on its own.

## Figure 68 — DINOv3 pruning with LLM agents (described, not re-estimated)
**Covers:** Figure 68 caption and surrounding text, source pp. 120–122

> "Communication in DINOv3 pruning (Section C) at _T_ = 1/16: independent agents, the best of _n_ Metropolis chains (black), and collaborating agents that generate _n_ children from a common parent per round (red)."

- Columns show Muse Spark 1.3 and GPT-6 Luna at low and high reasoning effort.
- (a–d) Latency _t_n_ versus cost _C_n_ = _n t_n_.
- (e–h) Latency versus _n_ and (i–l) cost versus _n_ (agent-count ticks 1, 2, 4, 6), with gray _t_1/_n_ and _C_1 lines.
- The chunk's image tiles (`../images/source-p122-*.png`, 12 tiles) are fragments of these panels and are likewise not embedded individually.

## Note on neighboring material in the chunk file
**Covers:** chunk-file boundary after Figure 68

The chunk file continues past Appendix F into the start of Appendix G ("First-passage laws and Weibull scaling") and Figure 69 material; per the plan this wiki page covers only Appendix F, so G content is left for its own page and no G claims are made here.
