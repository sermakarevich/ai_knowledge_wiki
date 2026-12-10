# six nine-level problem trees covering Optimization

six nine-level problem trees covering Optimization (4 tasks), Dynamical System Identification (3),
Sparse Linear Systems (2), Statistical Inference and Prediction (3), Channel Coding (1), and Mathematical Theorem Proving (4). Across all six trees, we catalog 350 leaf records, of which 303 are
designated as primary test candidates. Original tasks in the same mathematical domain share one
tree; Figure 11 marks all 17 original tasks and traces one representative task per domain from root
to leaf. Within Optimization, TBS-044 lies on the continuous-optimization branch, TBS-018 and
TBS-034 on discrete optimization, and TBS-009 on mixed-integer optimization.

**Algorithm 1:** **Bottom-Up Layer-by-Layer Task-Type Expansion (** Grow **)**

**Input:** Original condition path _𝑣_ 1 _, . . ., 𝑣𝐷_ ; literature-verified children Children( _𝑢_ ).
**Output:** Candidate task types ordered from nearest to farthest.

**Procedure** Grow( _𝑢, 𝑑_ ):

**if** _𝑑_ = _𝐷_ **then**

Emit candidate task type from the root-to- _𝑢_ path; **return**
**for each** _𝑤_ ∈ Children( _𝑢_ ) **do**

Call Grow( _𝑤, 𝑑_ + 1)

**Main:**

**for** _𝑑_ = _𝐷, 𝐷_     - 1 _, . . .,_ 2 **do**

**for each** _𝑢_ ∈ Children( _𝑣𝑑_ −1) \ { _𝑣𝑑_ } **do**

Call Grow( _𝑢, 𝑑_ )

**(6)** **Designing** **the** **mathematical** **bottleneck** **first,** **then** **calibrating** **execution** **difficulty.** We first
establish what structure the solver must discover, what unknowns it must recover, or what experiment it must design, and only then calibrate scale—enlarging problem dimensions, adding test
points, requiring simultaneous multi-task handling, or tightening time and query budgets—based on
baseline performance. Early versions of four-round resonator tuning allowed many feedback rounds,
letting generic methods inch forward by trial-and-error; tightening feedback to four rounds while
retaining thousands of parallel evaluations per round turned round-1 experimental layout into a
decisive mathematical choice.

**(7)** **Scaling** **test** **instances.** Once a task type and its difficulty tiers are finalized, we freeze generation rules, scale tiers, and passing thresholds, then swap random seeds to generate independent
official and verification suites. A single leaf design thus continuously supplies fresh test data to check
whether a reference solution or model submission passes reliably across instances.

**From** **Six** **Mathematical** **Trees** **to** **the** **Optimization** **Landscape.** Figure 12 situates the four original optimization tasks within the 172 leaves of the optimization tree and zooms into the branch
containing TBS-044 to illustrate how distinct budget models map to distinct task types.

**Expansion Example:** **Branching Along Level-9 Siblings of TBS-044.** To illustrate the full pipeline
from condition-tree expansion to oracle derivation, we present three demonstration tasks branched
from the lowest (level-9) parent of TBS-044. All three share TBS-044’s top eight conditions—solvers
observe only deterministically perturbed function values and aim to measure the best setting achievable within budget—while replacing the fixed query-count limit at level 9 with **how** **much** **each**
**measurement** **costs**, **when** **readings** **become** **available**, and **how** **far** **one** **must** **travel** **from** **the**
**previous** **measurement**, each paired with matching structural design. Even stepping just one level
off an original task produces three distinct mathematical decisions and oracle constructions:

28

Terminal-Bench-Science: A Task-Level Analysis

![](../images/source-p29-1.png)

Figure 11 | Six nine-level mathematical problem trees. Moving outward from the center, each child
inherits its parent’s conditions and adds a further restriction. Each outer endpoint represents a leaf
record, with diamonds marking the 17 original TBS tasks. The table below uses the same level numbering, though different domains may specify distinct mathematical conditions at the same depth.

29

Terminal-Bench-Science: A Task-Level Analysis

**Six nine-level trees of mathematical problems** 17 original tasks · 350 leaves · 303 primary candidates

![](../images/source-p30-1.png)

TBS-044

Noisy black-box optimization

TBS-018
Energy routing

TBS-009

Certified sparse regression

Original TBS task New task tested Other leaves

TBS-034
Linked-table suppression

**Following TBS-044 through the tree** Six task types share levels L1–L8

L1
Optimization›

L2

L3

L4

L5
Values only (zeroth order)›

L6

L7

L8
Absolute and relative error bound

Fixed-precision noisy values›

Continuous optimization›

Unconstrained optimization›

Black-box access›

Deterministic perturbations›

L9 **Fixed query count**

TBS-044

**Variable query cost**

Coupled modules

Fixed time budget Fixed target accuracy

Merged into other types

**Synchronous batches**

Four-round resonator tuning

**Travel budget**

Mobile station calibration

Figure 12 | From six mathematical problem trees to optimization task types. Top-bar numbers show
leaf-record counts per tree. The optimization tree displays all 450 nodes and parent–child edges
across L1–L9; for readability most node labels are omitted, with diamonds marking the four original
TBS tasks and squares marking three demonstration tasks. The lower panel lists TBS-044’s shared
L1–L8 path and six L9 branches, where each of the three demonstration tasks generates 18 official
instances.

- **Coupled-Module** **Tuning.** Along the non-uniform query-cost branch, experimental price grows
sharply with the number of simultaneously active modules. In the hardest tier, testing 1 module
costs 1 unit whereas testing all 16 simultaneously costs 451 units against a total budget of 1,382
units, forcing solvers to infer full-system response from cheap partial tests. The prompt discloses
how modules wire into three shared channels while withholding inter-channel coupling coefficients.
The oracle fits individual module responses via single-module runs, selects module pairs for joint
runs, differences joint minus individual readings to recover shared couplings, and computes the fullsystem optimum locally. Independent per-module optimization concatenated naively scores 0/18 on
the official suite; the shared-channel oracle passes 18/18; Opus 5.5 passes 18/18 in both its initial
run and Max re-evaluation.

- **Four-Round** **Resonator** **Tuning.** Along the synchronous batch-budget branch, the hardest 128dimensional instances allow 5,911 parallel measurements per round, but the entire task offers only
four rounds of feedback. Round-1 point selection must therefore decide which measurements justify spending one of only three remaining adaptive updates. Instrument specs disclose background
stiffness and state that unknown couplings act along a few shared directions. In round 1, the oracle probes gradients around multiple centers simultaneously, subtracts known background, extracts
the shared directions from gradient differences, and focuses later rounds on measuring curvature
along those directions. Full-Hessian estimation passes 6/6 on small instances but 0/6 on medium
and large tiers; the oracle passes all tiers (18/18); Opus 5.5 passes 5/18 initially and 7/18 on Max
re-evaluation (6/6 small, 1/6 medium, 0/6 large), with pass rates dropping sharply as composite
difficulty rises.

- **Mobile-Station Calibration.** Along the cross-location movement-budget branch, a rover searches
for the minimum across up to 110 stations with budget deducted by actual travel distance. In an
early prototype, simply visiting the nearest stations, fitting regression, and predicting the best station passed 17/18. We accordingly adjusted how station features correlate with geography: nearby
stations remain cheap but carry redundant information, whereas slightly farther stations are needed
to span unmeasured feature directions. Coordinates and features are disclosed upfront. The oracle

30

Terminal-Bench-Science: A Task-Level Analysis

calibrates the instrument at the origin, trades off each candidate station’s information gain against
travel cost, and finally travels to measure the predicted optimum. After calibration, nearest-neighbor
regression drops to 9/18 on the official suite while the oracle passes 18/18; Opus 5.5 improves from
10/18 initially to 16/18 on Max re-evaluation, with its two failures missing an intermediate and a
final accuracy checkpoint, respectively.

All three demonstration tasks require every official instance to meet specified accuracy at three budget
checkpoints; passing a task requires completing all 18 instances, passing at least 15 overall, and
passing at least 4 of 6 in each difficulty tier. Under this rule, all three oracles pass 18/18 on the official
suites; Opus 5.5 passes only Coupled-Module Tuning initially (1/3), passes Coupled-Module Tuning
and Mobile-Station Calibration on Max re-evaluation (2/3), and still fails Four-Round Resonator
Tuning. As a microcosm of our scaling framework, stepping even one level away from a single original
task already yields three distinct evaluations targeting recovery of global coupling from local tests,
subspace identification under strictly limited feedback rounds, and active information-versus-travel
trade-offs.

#### **6. Acknowledgements**

Terminal-Bench-Science spans multiple scientific disciplines. To conduct deeper and more accurate
task analyses, we invited collaborators with relevant domain backgrounds and an interest in AI
agents: Jiajun Liu (Institute for Interdisciplinary Information Sciences, Tsinghua University), Jiashen
Wei (School of Physics, Peking University), Jiahao Kong (School of Physics, Renmin University of

China), Haoran Zhang (B.S., School of Statistics, Renmin University of China; Ph.D. student, College
of AI, Tsinghua University), Jinyi Bai (Provincial Team member, Chinese National Biology Olympiad),
and Yi Duan, who submitted three task pull requests to the official TBS repository—covering antiviral
genetic experiments, protein NMR spectroscopy, and inferring _E. coli_ metabolic states—the first two
of which have received official technical approval.

#### **References**

Anthropic. Introducing Claude Opus 5.5. [https://www.anthropic.com/news/claude-opus-5-5,](https://www.anthropic.com/news/claude-opus-5-5)
September 2026.

Artificial Analysis. Artificial analysis intelligence index. [https://artificialanalysis.ai/, 2026.](https://artificialanalysis.ai/) Version

5.0.2, accessed December 2026.

Maciej Buze and James R. Kermode. Numerical-continuation-enhanced flexible boundary condition

scheme applied to mode-I and mode-III fracture. _Physical_ _Review_ _E_, 103(3):033002, 2021. doi:
10.1103/PhysRevE.103.033002.

DeepSeek-AI. DeepSeek-V4.1-Flash: Pushing the limits of KV cache compression, 2026. [URL https:](https://arxiv.org/abs/2609.19969)

[//arxiv.org/abs/2609.19969.](https://arxiv.org/abs/2609.19969)

Qingyun Duan. _A_ _Global_ _Optimization_ _Strategy_ _for_ _Efficient_ _and_ _Effective_ _Calibration_ _of_ _Hydrologic_

_Models_ . PhD thesis, University of Arizona, 1991.

Qiuyu Gong. ambient-rna-correction: Task Documentation. Terminal-Bench-Science,
2026. URL [https://github.com/harbor-framework/terminal-bench-science/tree/main/tasks/](https://github.com/harbor-framework/terminal-bench-science/tree/main/tasks/life-sciences/biology/ambient-rna-correction)
[life-sciences/biology/ambient-rna-correction.](https://github.com/harbor-framework/terminal-bench-science/tree/main/tasks/life-sciences/biology/ambient-rna-correction) Accessed December 5, 2026.

31

Terminal-Bench-Science: A Task-Level Analysis

Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi,
