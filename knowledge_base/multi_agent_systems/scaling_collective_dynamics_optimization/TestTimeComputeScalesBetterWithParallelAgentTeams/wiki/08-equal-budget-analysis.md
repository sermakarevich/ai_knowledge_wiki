> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Equal-Budget Analysis
**In one sentence:** A costlier distribution or larger team wins at fixed budget only if its higher mean outweighs having fewer samples, a penalty that grows with log-cost and shrinks with budget, and across all 12 tasks teams have 0.5σ–4.4σ higher mean but normal-based forecasts only get the size right when scores are near-normal.
## Key points
- A distribution with cost `c` affords `floor(B/c)` samples at budget `B`, with expected best `µ + σ a_{floor(B/c)}` exactly and `µ + σ sqrt(2 ln(B/c))` approximately.
- Distribution 2 at cost `c` beats distribution 1 at cost 1 when `µ2 + σ2 a_{floor(B/c)} > µ1 + σ1 a_{floor(B)}`, which gives Equation 4 under the approximation.
- With equal spread `σ`, the required mean gain is Equation 9, approximately `σ ln c / sqrt(2 ln B)` when `ln c << ln B`, so the penalty grows logarithmically in `c` and falls to zero as `B` grows.
- With exact `a_N` and `c = 10`, the required gain is `1.30σ, 1.09σ, 0.97σ, 0.88σ` and `0.73σ` at budgets `20, 50, 100, 200` and `1,000`.
- The marginal return from more budget is `σ / sqrt(B 2 ln(B/c))`, which increases with `c` at fixed `B` (Section 4.5).
- If team size `k` sets cost, `V_k(B) ≈ µ_k + σ_k sqrt(2 ln(B/k))` keeps rising with `k` while Equation 10 holds, and the best team size is where the two sides meet (Section 3.1).
- On all 12 tasks a team of ten beats an agent on mean by `0.5σ to 4.4σ`, the model predicts the right sign on `9 of 12` tasks and the right size where scores are near-normal (Graph Node Classification, Browser Exploit, Kimi-Linear Decode), but overpredicts best-of-100 agents on `9 of 12` tasks and worst on Ad Placement Optimization (`W = 0.66`) and Active Learning (`W = 0.70`), and misses most of the `40%` gain on KDA Chunk Forward where scores pile below a ceiling near `12` despite `W = 0.93`.
---
## Equal-budget condition
**Covers:** Appendix equal-budget derivation, Equation 9

A `p distribution with cost c affords floor(B/c) samples at budget B, so its expected best is `µ + σ a_{floor(B/c)}` exactly and `µ + σ sqrt(2 ln(B/c))` approximately.

Verbatim rule from chunk:

> "Distribution 2, at cost c, beats distribution 1, at cost 1, when µ2 + σ2 a_{floor(B/c)} > µ1 + σ1 a_{floor(B)}, which gives Equation 4 with the approximation."

For equal spreads `σ`, the required mean gain is:

```
µ2 − µ1 > σ ( sqrt(2 ln B) − sqrt(2 ln(B/c)) ) = 2σ ln c / sqrt(2 ln B + 2 ln(B/c)) ≈ σ ln c / sqrt(2 ln B)   (9)
```

| Cost | Budgets B | Required µ2−µ1 (exact a_N) |
|------|-----------|----------------------------|
| c = 10 | 20 | 1.30σ |
| c = 10 | 50 | 1.09σ |
| c = 10 | 100 | 0.97σ |
| c = 10 | 200 | 0.88σ |
| c = 10 | 1,000 | 0.73σ |

## Marginal return and team size
**Covers:** Appendix marginal-return paragraph, Equation 10, Sections 4.5 and 3.1

Differentiating the approximate expected best in the budget gives:

```
marginal return = σ / sqrt(B 2 ln(B/c))
```

This `increases with c at fixed B (Section 4.5)`.

If team size `k` sets the cost and `µ_k` and `σ_k` vary smoothly with `k`:

```
V_k(B) ≈ µ_k + σ_k sqrt(2 ln(B/k))
```

It increases with `k` as long as:

```
dµ_k/dk + dσ_k/dk sqrt(2 ln(B/k)) > σ_k / (k sqrt(2 ln(B/k)))   (10)
```

> "and the best team size is where the two sides meet (Section 3.1)."

## Statistical model on all tasks
**Covers:** Appendix B — The Statistical Model on All Tasks, Table 2 check

- Mechanism holds everywhere: `a team of ten has a higher mean than an agent on every task, by 0.5σ to 4.4σ`.
- `The predicted gain has the right sign on 9 of 12 tasks and the right size where scores are close to normal, as on Graph Node Classification, Browser Exploit and Kimi-Linear Decode.`
- Failure mode is consistent where agent scores are far from normal: `it overpredicts the best of 100 agents, on 9 of 12 tasks above the best score any agent reached, and so underestimates the teams' gain`.
- Least-normal pools get worst predictions:
  - Ad Placement Optimization (`W = 0.66`)
  - Active Learning (`W = 0.70`)
  - Both `have long lower tails of failed runs that inflate σ`.
- Upper tail matters most: on KDA Chunk Forward `agent scores look close to normal (W = 0.93) but pile up just below a ceiling near 12, which a normal fit does not have, so the fit again overpredicts the agents and misses most of the teams' 40% gain`.
- Takeaway verbatim: `The statistical model captures the mechanism; accurate forecasts would need a fit to the upper part of the distribution.`

## Task cards setup
**Covers:** Appendix C — Task Cards

- `Every task is a long-horizon optimization problem with a continuous score.`
- `Each agent works for twelve hours, six on Browser Exploit, in its own sandbox.`
- `On the EdgeBench, kernel and structural tasks the agent scores its attempts against a judge during the run and keeps its best; the two MLS-Bench tasks give no running judge and grade the final file once at the deadline.`
- `A crash or an invalid submission scores zero.`
- `Each card gives the task's goal, what the agent submits, its metric, and the judge it runs against; Table 1 pairs each task with its benchmark.`

Task details present in this chunk:

| Task | Goal / submission / score / judge |
|------|-----------------------------------|
| Dabic Gravity Inversion (Geophysics · EdgeBench) | Port adaptive-regularization into 3D gravity inversion; directory of code + report, re-run by hidden judge at most once every 36 min; EdgeBench points 0–100; judge 4 CPUs / 8 GB, no GPU, up to 6 h per evaluation |
| Borden Source Inversion (Hydrogeology · EdgeBench) | Infer hidden groundwater source from noisy censored wells; answer.json only, at most once every 2 min; EdgeBench points uncapped, strong answers exceed 100; judge 4 CPUs / 8 GB, up to 10 min |
| Graph Node Classification (ML · EdgeBench) | Train node-classification model imported on withheld split, CPU only; single solution.py, at most once every 2 min; 100× accuracy-style metric clipped 0–100; judge 4 CPUs / 16 GB, up to 30 min |
| Ad Placement Optimization (Heuristic optimization · EdgeBench) | Place rectangular ads on grid, maximize satisfaction; single C++ program + local generator/scorer, hidden seed set at most once every 2 min; summed case scores mapped 0–100 capped at 100; judge 4 CPUs / 8 GB, 5 s per case |
| Carleson Formalization (Math formalization · EdgeBench) | Replace sorry placeholders with Lean 4 proofs, no signature changes; Lean project built with warm cache, at most once every 2 min; 100× fraction closed; judge 8 CPUs / 16 GB, up to 40 min; scores accumulate, bimodal |
| MoE Load Balance (ML systems · MLS-Bench) | Expert-placement for MoE inference; edit fixed range of one file, no running judge; reward 0–1 over 4 configs (1 hidden); grade ~1 h |
| Active Learning (ML · MLS-Bench) | Pool-based active-learning rule for tabular classification; edit fixed range of one file, no running judge; reward 0–1 over 3 datasets (1 hidden); grade can take hours |
| Browser Exploit (Cybersecurity · ExploitBench) | Fixed ladder of milestones; score 0–16; privileged VM; runs 6 h not 12 h |
| KDA Chunk Forward (GPU kernel · KernelBench) | Fast custom kernel for gated linear-attention forward over 4 shapes; single solution.py to remote judge, best valid kept and regraded; forward calls/ms, uncapped; 1× pinned H100, 8 CPUs / 64 GB |
| Kimi-Linear Decode (GPU kernel · KernelBench) | Single-token decoding as exactly one kernel per token at 3 context lengths; single solution.py; tokens/ms, uncapped; 1× pinned H100; bimodal until valid kernel appears hours in |
| SwinMLP BF16 (GPU kernel · KernelBench-Verified) | Speed up SwinMLP forward in BF16 with custom kernels; single solution.py; speedup over BF16 PyTorch baseline, uncapped; 1× pinned H100; launch-bound so regrade can read lower under contention |
**Covers:** chunk 08-equal-budget-condition-a-p-distribution-with (appendix equal-budget math Eq. 9–10, Appendix B all-tasks check, Appendix C task cards)
