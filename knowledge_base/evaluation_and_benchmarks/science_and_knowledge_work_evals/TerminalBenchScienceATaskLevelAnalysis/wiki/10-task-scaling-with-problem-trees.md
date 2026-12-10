> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Scaling with Problem Trees
**In one sentence:** Six nine-level mathematical problem trees catalog 350 leaf records (303 primary candidates) from 17 original tasks, and stepping just one level off TBS-044 yields three distinct Optimization evaluations that separate oracle solutions from frontier-model performance.
## Key points
- Six trees cover Optimization (4 tasks), Dynamical System Identification (3), Sparse Linear Systems (2), Statistical Inference and Prediction (3), Channel Coding (1), and Mathematical Theorem Proving (4), with 350 leaf records of which 303 are primary test candidates.
- Original tasks in the same mathematical domain share one tree, with 17 original tasks marked and one representative root-to-leaf trace per domain; in Optimization, TBS-044 is continuous-optimization, TBS-018 and TBS-034 are discrete optimization, and TBS-009 is mixed-integer optimization.
- Expansion uses bottom-up layer-by-layer task-type growth from Algorithm 1 `Grow(u, d)`, emitting candidate types from nearest to farthest by iterating levels `d = D, D-1, ..., 2` over siblings outside the original path.
- The design rule is mathematical bottleneck first then execution difficulty: early four-round resonator tuning allowed many feedback rounds for trial-and-error, while tightening to four rounds with thousands of parallel evaluations per round made round-1 layout a decisive mathematical choice.
- The Optimization tree contains 172 leaves and 450 nodes across L1–L9, with TBS-044 sharing L1–L8 conditions (zeroth-order, black-box, deterministic perturbations, fixed-precision noisy values, absolute and relative error bound) before branching at L9 budget models.
- Three L9 siblings of TBS-044 each generate 18 official instances: Coupled-Module Tuning (1 module costs 1 unit vs 16 modules 451 units of 1,382 budget), Four-Round Resonator Tuning (128 dimensions, 5,911 parallel measurements per round, only four rounds), and Mobile-Station Calibration (up to 110 stations, budget by travel distance).
- Under the rule requiring accuracy at three budget checkpoints plus at least 15/18 overall and at least 4/6 per tier, all three oracles pass 18/18 while Opus 5.5 initially passes only 1/3 and on Max re-evaluation passes 2/3, still failing Four-Round Resonator Tuning.
---
## Six nine-level mathematical problem trees
**Covers:** Chunk 10, six-tree catalog and Figure 11 (pp. 28–29)

> "six nine-level problem trees covering Optimization (4 tasks), Dynamical System Identification (3), Sparse Linear Systems (2), Statistical Inference and Prediction (3), Channel Coding (1), and Mathematical Theorem Proving (4)."

- Across all six trees: 350 leaf records, of which 303 are designated as primary test candidates.
- Original tasks in the same mathematical domain share one tree.
- Figure 11 marks all 17 original tasks and traces one representative task per domain from root to leaf.
- Within Optimization: TBS-044 lies on the continuous-optimization branch, TBS-018 and TBS-034 on discrete optimization, and TBS-009 on mixed-integer optimization.

![Figure 11 — Six nine-level mathematical problem trees](images/source-p29-1.png)

> Figure 11 caption (verbatim): "Six nine-level mathematical problem trees. Moving outward from the center, each child inherits its parent's conditions and adds a further restriction. Each outer endpoint represents a leaf record, with diamonds marking the 17 original TBS tasks."

| Domain | Original tasks |
|---|---|
| Optimization | 4 |
| Dynamical System Identification | 3 |
| Sparse Linear Systems | 2 |
| Statistical Inference and Prediction | 3 |
| Channel Coding | 1 |
| Mathematical Theorem Proving | 4 |
| Total original tasks | 17 |
| Leaf records | 350 |
| Primary test candidates | 303 |

## Bottom-up expansion and difficulty calibration
**Covers:** Chunk 10, Algorithm 1 and design points (6)–(7)

**Algorithm 1: Bottom-Up Layer-by-Layer Task-Type Expansion (Grow)**

- Input: Original condition path `v_1, ..., v_D`; literature-verified children `Children(u)`.
- Output: Candidate task types ordered from nearest to farthest.
- Procedure `Grow(u, d)`:
  - if `d = D` then emit candidate task type from the root-to-`u` path and return;
  - for each `w` in `Children(u)` call `Grow(w, d + 1)`.
- Main: for `d = D, D-1, ..., 2`, for each `u` in `Children(v_{d-1}) \ {v_d}`, call `Grow(u, d)`.

**(6) Designing the mathematical bottleneck first, then calibrating execution difficulty:**

> "We first establish what structure the solver must discover, what unknowns it must recover, or what experiment it must design, and only then calibrate scale—enlarging problem dimensions, adding test points, requiring simultaneous multi-task handling, or tightening time and query budgets—based on baseline performance."

- Example given: early versions of four-round resonator tuning allowed many feedback rounds, letting generic methods inch forward by trial-and-error; tightening feedback to four rounds while retaining thousands of parallel evaluations per round turned round-1 experimental layout into a decisive mathematical choice.

**(7) Scaling test instances:**

> "Once a task type and its difficulty tiers are finalized, we freeze generation rules, scale tiers, and passing thresholds, then swap random seeds to generate independent official and verification suites."

- A single leaf design thus continuously supplies fresh test data to check whether a reference solution or model submission passes reliably across instances.

## From six trees to the Optimization landscape
**Covers:** Chunk 10, Figure 12 and TBS-044 L1–L9 branch (p. 29–30)

> "Figure 12 situates the four original optimization tasks within the 172 leaves of the optimization tree and zooms into the branch containing TBS-044 to illustrate how distinct budget models map to distinct task types."

- The optimization tree displays all 450 nodes and parent–child edges across L1–L9; diamonds mark the four original TBS tasks and squares mark three demonstration tasks.
- Top-bar numbers show leaf-record counts per tree; the header line reads: "Six nine-level trees of mathematical problems — 17 original tasks · 350 leaves · 303 primary candidates".
- Four original optimization tasks shown: TBS-044 (Noisy black-box optimization), TBS-018 (Energy routing), TBS-009 (Certified sparse regression), TBS-034 (Linked-table suppression).
- TBS-044 shared L1–L8 path (six task types share L1–L8): Optimization, Continuous optimization, Unconstrained optimization, Black-box access, Values only (zeroth order), Deterministic perturbations, Fixed-precision noisy values, Absolute and relative error bound.
- L9 branches listed: Fixed query count (TBS-044), Variable query cost (Coupled modules), Fixed time budget, Fixed target accuracy, Merged into other types, Synchronous batches (Four-round resonator tuning), Travel budget (Mobile station calibration).
- Each of the three demonstration tasks generates 18 official instances.

![Figure 12 — From six mathematical problem trees to optimization task types](images/source-p30-1.png)

> Figure 12 caption (verbatim): "From six mathematical problem trees to optimization task types. Top-bar numbers show leaf-record counts per tree. The optimization tree displays all 450 nodes and parent–child edges across L1–L9; for readability most node labels are omitted, with diamonds marking the four original TBS tasks and squares marking three demonstration tasks. The lower panel lists TBS-044's shared L1–L8 path and six L9 branches, where each of the three demonstration tasks generates 18 official instances."

## Expansion example: three Level-9 siblings of TBS-044
**Covers:** Chunk 10, TBS-044 sibling demonstration tasks (pp. 28, 30)

> "All three share TBS-044's top eight conditions—solvers observe only deterministically perturbed function values and aim to measure the best setting achievable within budget—while replacing the fixed query-count limit at level 9 with how much each measurement costs, when readings become available, and how far one must travel from the previous measurement, each paired with matching structural design."

> "Even stepping just one level off an original task produces three distinct mathematical decisions and oracle constructions"

### Coupled-Module Tuning (variable query cost)
- Experimental price grows sharply with simultaneously active modules: testing 1 module costs 1 unit whereas testing all 16 simultaneously costs 451 units against a total budget of 1,382 units.
- Forces solvers to infer full-system response from cheap partial tests.
- Prompt discloses how modules wire into three shared channels while withholding inter-channel coupling coefficients.
- Oracle: fits individual module responses via single-module runs, selects module pairs for joint runs, differences joint minus individual readings to recover shared couplings, and computes the full-system optimum locally.
- Independent per-module optimization concatenated naively scores 0/18; shared-channel oracle passes 18/18; Opus 5.5 passes 18/18 in both its initial run and Max re-evaluation.

### Four-Round Resonator Tuning (synchronous batch budget)
- Hardest 128-dimensional instances allow 5,911 parallel measurements per round, but only four rounds of feedback.
- Round-1 point selection must decide which measurements justify spending one of only three remaining adaptive updates.
- Specs disclose background stiffness and state that unknown couplings act along a few shared directions.
- Oracle: probes gradients around multiple centers simultaneously, subtracts known background, extracts shared directions from gradient differences, focuses later rounds on curvature along those directions.
- Full-Hessian estimation passes 6/6 on small instances but 0/6 on medium and large tiers; oracle passes all tiers (18/18); Opus 5.5 passes 5/18 initially and 7/18 on Max (6/6 small, 1/6 medium, 0/6 large), with pass rates dropping sharply as composite difficulty rises.

### Mobile-Station Calibration (movement / travel budget)
- Rover searches for the minimum across up to 110 stations with budget deducted by actual travel distance.
- Early prototype (visiting nearest stations, fitting regression, predicting best station) passed 17/18, so station-feature versus geography correlation was adjusted: nearby stations remain cheap but carry redundant information, whereas slightly farther stations are needed to span unmeasured feature directions.
- Coordinates and features disclosed upfront.
- Oracle: calibrates instrument at origin, trades off each candidate station's information gain against travel cost, finally travels to measure predicted optimum.
- After calibration, nearest-neighbor regression drops to 9/18 while oracle passes 18/18; Opus 5.5 improves from 10/18 initially to 16/18 on Max, with its two failures missing an intermediate and a final accuracy checkpoint, respectively.

## Passing rule and microcosm result
**Covers:** Chunk 10, official-suite passing criterion and oracle vs Opus 5.5 outcome (p. 30)

- All three demonstration tasks require every official instance to meet specified accuracy at three budget checkpoints.
- Passing a task requires completing all 18 instances, passing at least 15 overall, and passing at least 4 of 6 in each difficulty tier.

| Task | Oracle (official 18) | Naive / alternative baseline | Opus 5.5 initial | Opus 5.5 Max re-evaluation |
|---|---|---|---|---|
| Coupled-Module Tuning | 18/18 | 0/18 (per-module naive) | 18/18 | 18/18 |
| Four-Round Resonator Tuning | 18/18 | 6/6 small, 0/6 medium, 0/6 large (full-Hessian) | 5/18 | 7/18 (6/6 small, 1/6 medium, 0/6 large) |
| Mobile-Station Calibration | 18/18 | 9/18 (nearest-neighbor after fix; 17/18 before fix) | 10/18 | 16/18 |

> "Under this rule, all three oracles pass 18/18 on the official suites; Opus 5.5 passes only Coupled-Module Tuning initially (1/3), passes Coupled-Module Tuning and Mobile-Station Calibration on Max re-evaluation (2/3), and still fails Four-Round Resonator Tuning."

> "As a microcosm of our scaling framework, stepping even one level away from a single original task already yields three distinct evaluations targeting recovery of global coupling from local tests, subspace identification under strictly limited feedback rounds, and active information-versus-travel trade-offs."
