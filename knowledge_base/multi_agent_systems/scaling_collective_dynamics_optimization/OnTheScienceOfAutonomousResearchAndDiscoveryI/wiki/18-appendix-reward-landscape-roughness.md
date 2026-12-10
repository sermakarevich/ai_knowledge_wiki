[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Measuring the roughness of the reward landscape
**In one sentence:** This appendix defines reward-landscape roughness via NK correlation lengths and rank-based estimators, and finds bin packing has about two behavioral correlation lengths between unrelated programs with fuzziness and geometry dominated by a broad Best-Fit plateau that semantic distance barely resolves.
## Key points
- Bin packing is the case study because it is the only task with both behavioral and semantic distances; all programs and rewards come from Section 3.2 with no new model calls.
- In the NK reference, per-step decorrelation is `r = 1 − ρ(1) = (K+1)/N`, unrelated states sit at `⟨d⟩ = N/2` so `nℓ = (K+1)/2`, and `E[R(y)|R(x),d]` depends on the same `ρ(d)` at every reward level.
- Estimators use rank-Gaussian scores, symmetrized Pearson correlation per distance bin, `ℓ` as the last `1/e` crossing, `⟨d⟩` as mean pair distance, and `r = 1 − Corr(z(x_{t−1}), z(x'_t))` pooled over current programs and proposals.
- Behaviorally, about two correlation lengths separate unrelated programs (`nℓ = 1.4–2.2` at medium effort, `1.3–2.0` at low effort), `ρ(d_beh)` falls to about `−0.9` for `d_beh > 0.5`, crosses zero near `0.8–1.0 ⟨d_beh⟩`, and is neither exponential nor monotone.
- The residual fuzziness at `d_beh = 0` (`0.91` IID Direct, `0.97` IID Diversity, `0.88–0.95` cold proposals, `0.97–0.98` cold current programs) comes almost entirely from the Best-Fit plateau plus evaluation noise (`SD 0.04–0.07`, 64 fresh streams per evaluation).
- Semantically the landscape starts lower and decays slower (`nℓ = 2.7–3.5`, `ℓ ≈ d_fuzz = 0.27–0.31`); behavioral and semantic distances correlate only `0.07–0.23` Spearman, and reward differences grow with behavioral (`0.44–0.57`) but hardly semantic (`0.02–0.18`) distance.
- Cold-walker proposal steps are about one behavioral correlation length (`⟨s⟩/ℓ = 1.0–1.3`, `r = 0.56–0.66` measured vs `0.66–0.75` from `1 − E[ρ(s)]`), same-walker consecutive proposals correlate `0.36` decaying to `0.12` at lag 256, well above unrelated pairs at the same distance, so lineage carries extra reward information.
---
## D.1 Length scales in the NK model
**Covers:** Appendix D, Section D.1

The appendix states the role of this model calculation:

> "Unrelated states sit at ⟨d⟩ = N/2, so nℓ = (K+1)/2."

Key definitions and results given in the chunk:
- For states differing in `d` bits, the correlation `ρ(d)` is approximately exponential `e^{−(K+1)d/N}`, with length scale `ℓ` from Equation (50).
- For a walker flipping one random bit per step and accepting every move, `ρ(t) ≈ e^{−(K+1)t/N}`, since a term returns to its value only if each bit was flipped an even number of times (Weinberger, 1990).
- With `s = 1`, per-step decorrelation is `r = 1 − ρ(1) = (K+1)/N`, which equals `δR² / (2σR²)` with `δR` the temperature unit and `σR² = 1/(12N)`: the squared reward change of a typical step over landscape variance, in bit-free form.
- `N = 100, K = 4` and `N = 1000, K = 49` have the same one-flip correlation `ρ(1) = 0.95`, but changing 10% of bits leaves `0.59` vs `0.005`, containing `2.5` vs `25` correlation lengths between unrelated states.
- By exchangeability, `E[R(y)|R(x),d]` follows the same `ρ(d)` at every reward level, so in NK correlation does not depend on reward; Hamming distance is not fuzzy, `ρ(d) → 1` as `d → 0`.
- Overlap `q = 1 − d/⟨d⟩` between equal-reward states distinguishes small `K` (good states and local optima overlap strongly) from large `K` (overlaps centered on `q ≈ 0`, as in the random energy model).

## D.2 Estimators
**Covers:** Appendix D, Section D.2

All quantities are computed separately per experiment (effort, prompt or temperature); a repeated program counts once with averaged rewards; only valid programs enter. Rewards are replaced by rank-Gaussian scores:

> `z(x) = Φ^{−1}((rank(x) − 1/2)/n)` (51)

where `n` is distinct programs, ties share mean ranks, and `Φ` is the standard normal CDF.

- This removes heavy tails of broken programs and gaps between program families, makes results invariant under monotone reward reparameterizations, but measures quality relative to the experiment: a narrow high-reward experiment (e.g. Metropolis proposals) spread over the full normal has lowered correlations.
- All distinct-program pairs are binned by distance; symmetrized Pearson correlation of `(z(x), z(y))` per bin gives `ρ`; `ℓ` is the distance beyond which `ρ` stays below `1/e` (last downward crossing among nonzero distances, linear interpolation; for monotone `ρ` the first crossing) and `⟨d⟩` the mean over all pairs; when `ρ < 1/e` at every nonzero distance, `ℓ` and `nℓ` are undefined.
- For semantic distance each experiment is centered on its own programs (Equation (37)); after rescaling by `⟨d⟩`, other reference-set choices change results little.
- Step size compares a walker with itself one step later, measured directly as `r = 1 − Corr(z(x_{t−1}), z(x'_t))`, ranks pooled over current programs and proposals.

## D.3 Bin packing — correlation lengths
**Covers:** Appendix D, Section D.3, correlation lengths; Figure 61 and Table 6

![Reward correlation in bin packing, behavioral and semantic panels](images/source-p113-1.png)

![Reward correlation panels continued](images/source-p113-2.png)

Figure caption in chunk (Figure 61):

> "Reward correlation in bin packing (Muse Spark 1.3, medium effort); top row behavioral distance, bottom row semantic distance. Colors: IID Direct black, IID Diversity gray, Metropolis temperature from blue (T = 0) through lavender (T = 0.4) to orange-red (T = 1)."

Table 6 as given (Muse Spark 1.3, medium effort; behavioral on all 16,000 probe states; `n`: distinct programs; smallest `d`: identical behavior `d_beh = 0` or first semantic bin with ≥300 pairs `d_sem ≈ 0.18–0.24`; `nℓ = ⟨d⟩/ℓ`, NK translation `K+1 = 2nℓ`):

| distance | experiment | n | ρ at smallest d | ⟨d⟩ | ℓ | nℓ |
|---|---|---|---|---|---|---|
| behavioral | IID Direct | 2058 | 0.91 | 0.234 | 0.147 | 1.59 |
| behavioral | IID Diversity | 2782 | 0.97 | 0.304 | 0.178 | 1.70 |
| behavioral | Metropolis proposals, T = 0 | 2769 | 0.95 | 0.210 | 0.127 | 1.66 |
| behavioral | Metropolis proposals, T = 0.2 | 2757 | 0.88 | 0.211 | 0.118 | 1.79 |
| behavioral | Metropolis current programs, T = 0 | 1150 | 0.98 | 0.154 | 0.071 | 2.18 |
| behavioral | Metropolis current programs, T = 0.2 | 1920 | 0.97 | 0.167 | 0.120 | 1.39 |
| semantic | IID Direct | 2058 | 0.67 | 0.998 | 0.286 | 3.49 |
| semantic | IID Diversity | 2782 | 0.84 | 0.999 | 0.376 | 2.66 |
| semantic | Metropolis proposals, T = 0.2 | 2757 | 0.63 | 0.999 | 0.287 | 3.48 |

Additional claims:
- Two programs disagreeing on most probe states are almost always one good and one bad program, so `ρ(d_beh)` falls to about `−0.9` for `d_beh > 0.5`; since mean `ρ` over all pairs vanishes, this negative tail balances short-distance positive correlation and is the reward-informed part of the metric.
- Decay has a dip at `d_beh < 0.01` from the Best-Fit plateau, a shoulder at `0.5–0.9` out to about `0.4 ⟨d_beh⟩`, then roughly linear drop crossing zero near `0.8–1.0 ⟨d_beh⟩`; exponential fits `c+(ρ0−c)e^{−d/ξ}` are degenerate (`c` runs to bound), so `ℓ` uses the last `1/e` crossing, agreeing with the `ρ(0)/e` fuzziness-corrected crossing within `0.07 ⟨d_beh⟩`.
- Warm walkers at medium effort (`T ≥ 0.4`) correlate at most `0.3` (proposals) and `0.1` (current programs) at every nonzero distance because `36–47%` of current programs behave like Best Fit with nearly identical true reward, so ranks are set mostly by evaluation noise.
- Semantic `nℓ = 2.7–3.5` with `ℓ ≈ d_fuzz = 0.27–0.31`, near the resolution limit; behaviorally identical IID programs correlate `0.90` vs `0.92` whether descriptions are close or far, so with 16,000 probes descriptions add little beyond behavior.

## D.3 Bin packing — fuzziness and semantic resolution
**Covers:** Appendix D, Section D.3, fuzziness; Figure 62

![Fuzziness of the semantic distance](images/source-p115-1.png)

Figure caption in chunk (Figure 62):

> "Fuzziness of the semantic distance. (a) d_fuzz, the distance between two independent sets of n_des descriptions of the same program, for bin-packing programs written by Muse Spark 1.3 at low effort with ten descriptions per program: direct measurement (open circles, disjoint sets for n_des ≤ 5) and 1 − n_des c/(1 + (n_des − 1)c) with c the mean cosine between centered descriptions of the same program (lines)."

- With 16,000 probes, distinct behaviorally identical programs correlate `0.91` (IID Direct), `0.97` (IID Diversity), `0.88–0.95` (cold proposals), `0.97–0.98` (cold current; `0.95–0.98` all cold at low effort); pairs both within `0.23 ⟨d_beh⟩_IID` of Best Fit correlate only `−0.04` to `0.2`, while all other identical pairs correlate `0.92–0.99`.
- Plateau programs share expected reward and each evaluation draws 64 fresh streams, so measured rewards differ by evaluation noise (`SD 0.04–0.07` between repeats), setting ranks in the narrow band and producing the `ρ` dip below `d_beh = 0.01` for Metropolis proposals.
- With 96 probes, `d_beh = 0` correlation drops to `0.71` (IID Direct) and `0.41–0.56` (cold proposals) because missed states conflate genuinely different programs.
- On low-effort programs with ten descriptions each, `d_sem` from ten vs five descriptions moves closest pairs from `d_sem ≈ 0.30–0.36` to `0.20–0.28` but raises nearest-neighbor correlation only `0.02–0.04` and changes `nℓ` by ~5%; remaining semantic fuzziness reflects program details descriptions do not encode.

## D.3 Bin packing — reward dependence, walkers, and the Best-Fit plateau
**Covers:** Appendix D, Section D.3, reward dependence / walkers / plateau / step sizes / probes; Figures 63–64

![Equal-reward geometry with behavioral distance](images/source-p116-1.png)

Figure caption in chunk (Figure 63):

> "Bin packing, equal-reward geometry with the behavioral distance on 16,000 probe states (Muse Spark 1.3, medium effort). (a, b) Distribution of the overlap q = 1 − d_beh/⟨d_beh⟩ between programs of the same reward quintile (red: worst; blue: best) for IID Direct and for Metropolis proposals at T = 0.2; the spikes at q = 1 are behaviorally identical programs."

- One-sided correlation differs for top vs bottom anchors (Figure 61d,f): poor Metropolis proposals (mostly failed attempts) have unpredictable neighbors, while good proposals correlate `0.66–0.98` with behavioral neighbors at `d_beh < 0.1`.
- Distinct same-walker proposals correlate `0.36` consecutively at `T = 0.2`, decaying to `0.12` at lag 256; at `d_beh ≳ 0.1` same- vs different-walker pairs correlate equally, at smaller distances same-walker pairs correlate more (`0.8–0.95`) because close different-walker pairs mostly lie on the plateau.
- Neither ruler captures all walker correlation: consecutive proposals at `0.36` vs `0.11` for unrelated pairs at same behavioral distance (`d_beh ≈ 0.15`) and `0.14` at same semantic distance (`d_sem ≈ 0.47`), so shared lineage carries reward information beyond both rulers.
- Semantically, equal-reward programs are no more alike than random at every reward level; clustering at `d < ℓ` finds only small clusters (largest ≤12% of a quintile, ≤3% for IID Direct), while behaviorally the two best IID quintiles have largest clusters holding `90–97%`.
- One cluster holds 921 of 2,058 IID Direct programs (median reward 75th percentile) with shortest members `return -bins` and `return item - bins` — Best Fit in hundreds of semantically different implementations; Best-Fit-like fraction (`within 0.23 ⟨d_beh⟩_IID`) is `20%` IID Direct, `11%` IID Diversity (prompt bans Best Fit), rising for current programs from `4.5%` at `T = 0` and `9%` at `T = 0.2` to `36%` at `T = 0.4` and `45–47%` at `T ≥ 0.6`, while median reward falls from `−3.18` to `−5.08` (Best-Fit value); only `0.5–7%` (IID Direct `3.5%`) match Best Fit exactly on all 16,000 states.
- Proposal step is `⟨s⟩/ℓ = 1.0–1.3` for cold walkers: a fifth to a third move `< ℓ/2` (including `0.3–2%` identical), about half `> ℓ`, `11–21%` `> 2ℓ`; `r ≈ ⟨s⟩/ℓ` fails, `r = 1 − E[ρ(s)]` gives `0.66–0.75` vs measured `0.56–0.66`; accepted proposals are small (`0.20–0.24` of IID random-pair distance); current-program move decays from ~`0.2`/step early to `<0.01` late at `T = 0`; at `T = 0.2` semantic step shrinks from `0.67 ⟨d_sem⟩` (first 64 steps) to `0.31 ⟨d_sem⟩` late.
- Behavioral distance records every state of 32 reference packings (fixed verifier + 7 held-out streams × Best Fit, First Fit, Worst Fit, random placement); replaying 31,376 medium-effort and 29,459 low-effort programs took ~12 CPU hours; from 96 probes up, `nℓ = 1.4–2.4` and `⟨s⟩/ℓ = 0.9–1.1`, while 24–48 probes give unreliable crossings; more probes cut spurious identicals (`3.5%` to `1.0%` IID Direct, `0.6%` to `0.02%` T = 0 proposals), grow distinct IID Direct behaviors from 531 to 1,000, and change Best-Fit-like shares from `32%` vs `20%` (IID Direct) and `23–27%` vs `7%` exact-match warm programs.

## D.4 Other tasks
**Covers:** Appendix D, Section D.4 (chunk ends mid-sentence after matrix-multiplication lead-in)

- For matrix multiplication (Muse Spark 1.3, medium effort), function minimization (GPT-6 Luna and Muse Spark 1.3, medium effort), circle packing and DINOv3 pruning (Muse Spark 1.3, low and high effort), only Metropolis current programs recorded every eight valid steps plus IID programs are described, so there are no behavioral distances and no one-step quantities (Figure 65).
- The chunk as supplied stops at "Matrix-multiplication rewards are" (p. 116) with trailing probe-count panel labels (`96 probes`, `4,000 (8 streams, Best Fit)`, `500 (same packing)`, `16,000 (8 streams × 4 policies)`); no further D.4 claims are present in the provided chunk body.
