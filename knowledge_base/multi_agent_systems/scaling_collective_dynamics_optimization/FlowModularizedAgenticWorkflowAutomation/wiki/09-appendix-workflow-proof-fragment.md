> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Proof Fragment: Workflow A vs B Success Expectations
**In one sentence:** Adding one extra dependency d to subtask v* in Workflow B multiplies its success probability by P(d) < 1, so its expected number of successfully completed subtasks is strictly lower than Workflow A's by ΔP > 0.
## Key points
- Workflow B success probability follows `P_B(v) = (1 − p_f) × ∏_{i∈D_B(v)} P_B(i)` (equation 2), where p_f is the per-subtask failure factor.
- Base case: subtasks with no dependencies (`D_A(v) = D_B(v) = ∅`) have identical success probability `P_A(v) = P_B(v) = 1 − p_f` in both workflows.
- Inductive setup: the distinguished subtask v* has exactly one additional dependency d in Workflow B, so `D_B(v*) = D_A(v*) ∪ {d}`.
- Factoring the product over `D_B(v*)` gives `P_B(v*) = P_A(v*) × P_B(d)`, using `P_A(i) = P_B(i)` for all other predecessors i ≠ v*.
- Because `0 < P_B(d) = P_A(d) < 1` (since p_f > 0), it follows that `P_B(v*) = P_A(v*) × P_A(d) < P_A(v*)`.
- All other subtasks (v ≠ v*) have identical dependency sets and hence identical probabilities: `P_A(v) = P_B(v)`.
- Expected successes `E[S_A] = Σ_{v∈T} P_A(v)` and `E[S_B] = Σ_{v∈T} P_B(v)` differ only at v*, yielding `E[S_B] = E[S_A] − ΔP < E[S_A]` with `ΔP = P_A(v*) − P_B(v*) > 0`.
---
## Workflow B success formula
**Covers:** chunk lines 3–6 (equation 2)

Similarly, in Workflow B:

> `P_B(v) = (1 − p_f) × ∏_{i∈D_B(v)} P_B(i).   (2)`

## Base case
**Covers:** chunk lines 8–11

Since the subtasks v with no dependencies (i.e., `D_A(v) = D_B(v) = ∅`) have the same success probability in both workflows:

> `P_A(v) = P_B(v) = 1 − p_f.`

## Inductive step: extra dependency on v*
**Covers:** chunk lines 13–17

Inductive step proceeds by induction on the subtasks' dependency levels. Comparison for subtask v*: subtask v* has an additional dependency d in Workflow B. Therefore:

> `D_B(v*) = D_A(v*) ∪ {d}.`

## Expanding P_A(v*) and P_B(v*)
**Covers:** chunk lines 19–32

Using equations (1) and (2):

> `P_A(v*) = (1 − p_f) × ∏_{i∈D_A(v*)} P_A(i),`
> `P_B(v*) = (1 − p_f) × ∏_{i∈D_B(v*)} P_B(i) = (1 − p_f) × P_B(d) × ∏_{i∈D_A(v*)} P_B(i).`

Since `D_A(v*) = D_B(v*) \ {d}`, and `P_A(i) = P_B(i)` for all i ≠ v* (because their dependencies are the same), it follows that:

> `P_B(v*) = P_A(v*) × P_B(d).`

Because `0 < P_B(d) = P_A(d) < 1` (since p_f > 0):

> `P_B(v*) = P_A(v*) × P_A(d) < P_A(v*).`

## Success probabilities for other subtasks
**Covers:** chunk lines 34–36

For all subtasks v ≠ v*, `D_A(v) = D_B(v)`, so:

> `P_A(v) = P_B(v).`

## Expected number of successfully completed subtasks
**Covers:** chunk lines 38–66

The expected number of successfully completed subtasks in each workflow is:

> `E[S_A] = Σ_{v∈T} P_A(v),`
> `E[S_B] = Σ_{v∈T} P_B(v).`

Substituting the above findings:

> `E[S_B] = Σ_{v≠v*} P_B(v) + P_B(v*)`
> `= Σ_{v≠v*} P_A(v) + P_B(v*)`
> `= (Σ_{v∈T} P_A(v) − P_A(v*)) + P_B(v*)`
> `= E[S_A] − (P_A(v*) − P_B(v*)).`

Since `P_B(v*) < P_A(v*)`, the difference `ΔP = P_A(v*) − P_B(v*) > 0`. Thus:

> `E[S_B] = E[S_A] − ΔP < E[S_A].`

Therefore, the expected number of successfully completed subtasks in Workflow A is strictly greater than in Workflow B:

> `E[S_A] > E[S_B].`
