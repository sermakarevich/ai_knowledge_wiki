> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Algorithm 1 ETC-m: explore-then-commit under an edit cap
**In one sentence:** ETC-m partitions the pool into batches of size `s = min(floor(m/2), floor(B/cmax))`, plays each batch for `n0` sessions within the per-epoch edit cap, then commits to the estimated best feasible file, with regret split into an unavoidable `(N/m)LΔ`-order edit-cap term plus a `T^(2/3)`-order learning term.
## Key points
- Batch size is `s = min(floor(m/2), floor(B/cmax))` with `cmax = max_i c_i`, and the pool `[N]` is partitioned into `J = ceil(N/s)` batches of at most `s` instructions.
- During exploration each batch `Jj` replaces the loaded batch at the first session of an epoch using at most `2s <= m` edits, is played for `ceil(n0/L)` epochs, and compliance plus realized gains are recorded.
- After exploration the policy estimates load `a_hat_i` and value `beta_hat_i` for every instruction (estimator in Appendix C.5) and commits to `S_hat = arg max{R_hat(S) : C(S) <= B}` with `R_hat(S) = g(A_hat(S)) sum_{i in S} beta_hat_i - kappa C(S)`.
- The move from the last batch `JJ` to `S_hat` does removals first at `m` edits per epoch, then plays `S_hat` until `T`; every played file satisfies `C(St) <= B`.
- Regret is `RegT = sum_{t<=T} (R(S*) - E R(St))` with `Delta_max = max_{C(S)<=B} [R(S*) - R(S)]`; without magnitude feedback every policy has linear regret on some instance (Proposition C.6), so magnitude feedback is assumed.
- Predicting unplayed files needs tied loads (Assumption C.4): `theta_i = lambda a_i` with `lambda` known and loads bounded by known `amax`; `nB` is the largest feasible file size and `p_i >= pmin > 0`.
- Under Theorem 2 (`m >= 2`, `B >= cmax`, `n0 >= 8 ln(6NT)/pmin`) regret is `Delta_max L J` plus a transition term plus learning term `Lambda_T(n0)` (Theorem C.12); `Lambda_T` is order `T^(2/3) (ln NT)^(1/3)` and is not claimed tight.
- Under Theorem 3 (`nm = floor(N/m)`, `T >= L nm`) every policy adding at most `m` instructions per epoch from empty satisfies `max_j RegT(j) >= (Delta L/2)(nm-1) >= Delta L N / 4m` for `N >= 4m`, matching the edit-cap term up to a constant when `kappa B <= Delta` and `m <= 2B/cmax`.
---
## Algorithm 1 ETC-m steps
**Covers:** Section 6 / Algorithm 1 ETC-m: explore-then-commit under an edit cap

Verbatim header and requirements:

> `Algorithm 1 ETC-m: explore-then-commit under an edit cap`
> `Require: pool [N], cap m, epoch length L, budget B, exploration length n0`

| Step | Statement in chunk |
|---|---|
| 1 | `s <- min(floor(m/2), floor(B/cmax)); partition [N] into batches J1,...,JJ of at most s instructions` |
| 2–5 | `for j = 1,...,J do [explore]: at the first session of an epoch, replace the loaded batch by Jj (at most 2s <= m edits); play Jj for ceil(n0/L) epochs; record compliance and realized gains` |
| 6 | `from the records, estimate the load a_hat_i and the value beta_hat_i of every instruction (Appendix C.5)` |
| 7 | `S_hat <- arg max{R_hat(S) : C(S) <= B} with R_hat(S) = g(A_hat(S)) sum_{i in S} beta_hat_i - kappa C(S) [commit]` |
| 8 | `move from JJ to S_hat, removals first, m edits per epoch; then play S_hat until T` |

The chunk states the batching rationale verbatim in Section 4.4:

> `It tries the candidates in J = ceil(N/s) batches of s = min(floor(m/2), floor(B/cmax)) instructions, where cmax = max_i c_i, so that one batch can be swapped for the next within one epoch's cap. Each batch is played for n0 sessions; then it commits to the file with the largest estimated value.`

## Regret setup under an edit cap
**Covers:** Section 4.4 Regret under an edit cap

- Sessions run `t = 1,...,T`, with epoch `e(t) = ceil(t/L)`.
- The file starts empty, an edit is one addition or one removal, and each epoch has at most `m` edits.
- Every played file satisfies `C(St) <= B`.
- Regret against the best fixed feasible file `S*` is `RegT = sum_{t<=T} (R(S*) - E R(St))`, and `Delta_max = max_{C(S)<=B} [R(S*) - R(S)]` is the largest per-session loss.
- `Without magnitude feedback every policy has linear regret on some instance (Proposition C.6), so we assume it from here on.`
- Value prediction for unplayed files needs tied loads (Assumption C.4): `theta_i = lambda a_i` with `lambda` known, loads bounded by a known `amax`; `nB` is the largest number of instructions a feasible file can hold, and `p_i >= pmin > 0`.

## Theorem 2 — regret bound
**Covers:** Theorem 2 (ETC-m under an edit cap)

> `Theorem 2 (ETC-m under an edit cap). Assumption 4 with magnitude feedback and compliance (2) under tied loads; m >= 2, B >= cmax. For every n0 >= 8 ln(6N T)/pmin, RegT <= Delta_max L J + [transition term] + Lambda_T(n0), where the learning term Lambda_T(n0) is given in Theorem C.12.`

Note: the extracted transition-term fraction in the bound (`l s + n m` over `B m`-type symbols, p. 7) is garbled in this chunk, so only the `Delta_max L J` and `Lambda_T(n0)` components are reproduced exactly.

## Theorem 3 — edit-cap term is unavoidable
**Covers:** Theorem 3 (The edit-cap term is unavoidable)

- Setup: `nm = floor(N/m)`, `T >= L nm`, `N, m >= 1`, `B > 0`.
- Family of `N` instances of Assumption 4 with magnitude feedback and compliance (2); they share `c <= B`, `p`, `theta` and `a`, with noiseless gains and no harm.
- Under instance `j` the optimal file is `{j}`, missing `j` costs at least `Delta = p theta g(a) - kappa c > 0` per session, and `Delta_max <= Delta + kappa B`.
- Bound:

> `max_j RegT(j) >= (Delta L / 2)(nm - 1) >= Delta L N / 4m (N >= 4m).`

- `For N >= 4m, kappa B <= Delta and m <= 2B/cmax, the edit-cap terms of the two theorems match up to a constant factor. Both are of order (N/m)L Delta.`
- `The learning term Lambda_T is of order T^(2/3) (ln N T)^(1/3), the rate of explore-then-commit, and is not claimed tight (Appendix C.5).`
- Distinction from prior bound:

> `This is not the switch-budget bound of Simchi-Levi and Xu (2023), where a global budget leaves regret linear in T. Here the cap renews each epoch, so every candidate is eventually tried.`

## Co-extracted fragments in this chunk
**Covers:** Theorem 1 sightings fragment; Section 5 experiments opening (context only)

- The chunk extraction also contains Theorem 1 (`k = 2 is the unique minimizer of L over k >= 1` under stated `x < omega(2-1/psi_W)` and `omega/psi_W < 1-xT/2-x` conditions) with the verbatim gloss:

> `Two sightings give the lowest expected loss whenever the price of one wait lies between the false-inclusion costs that a third and a second sighting would prevent.`

- It also contains the opening of Section 5 EXPERIMENTS (three-experiment design, size sweep with pool `3,200` items / `2,560` rewritten, `60` ManyIFEval tasks, Figure 1 gross value); those details belong to other chunks and are not restated here beyond noting their presence in the extraction.
