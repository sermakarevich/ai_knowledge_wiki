> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]

# Semantic vs Behavioral Distance and Roughness of the Reward Landscape

**In one sentence:** Behavioral distance concentrates good programs because it is partly reward-informed while semantic distance does not, and Metropolis trajectories plus correlation-length measurements show both bin packing and pruning landscapes are moderately smooth (NK-like K+1 ≈ 3–5) but differ sharply in sampler step size.

## Key points

- Behavioral distance `d_beh` is partly informed by the reward, so programs sampled at long times by harnesses that produce good programs concentrate in `d_beh` (similar rewards even by different methods), while the same is not true for semantic distance `d_sem` (different methods yield large distances even with identical reward).
- IID programs with and without the Diversity prompt stay at `d_sem ≈ 1` at all times, whereas Metropolis programs change slowly, keep memory of the walk, and have nearby-program `d_sem` well below 1 that shrinks over time.
- At `T = 0` semantic distance decays almost to zero at late times as the walker rarely accepts a proposal, while at the best-reward temperature it levels off at about 0.2–0.3; distance from an earlier program grows with lag `τ` but saturates below 1, so even after hundreds of steps a walker stays closer to its own past than unrelated programs are to each other.
- Behavioral distance in bin packing shows the same temperature ordering and the same growth with lag, showing Metropolis proposals build on the program in the agent's context and approach memory can persist for hundreds of steps.
- Roughness is characterized by three length scales — correlation length `ℓ`, step size `s`, and random-pair distance `⟨d⟩` — with per-step decorrelation `r = 1 − E[ρ(s)]` growing with `s/ℓ` and `nℓ = ⟨d⟩/ℓ` counting correlation lengths between unrelated programs; in the NK single-bit model `ℓ = N/(K+1)`, `s = 1`, `⟨d⟩ = N/2`, so `r` scales as `K/N` and `nℓ` scales as `K`.
- With behavioral distance both landscapes are moderately smooth with about two correlation lengths between unrelated programs — `nℓ = 1.6–1.8` in bin packing and `1.4–2.5` in pruning (`K+1 ≈ 3–5`) — falling below `1/e` once programs differ on 12–15% of bin-packing decisions or 3–7% of mask bits, and `ρ` is strongly negative at large distance because very different behavior mostly means one good and one bad program.
- Samplers differ most in step size: typical bin-packing proposals change 12–13% of decisions (about one correlation length, `⟨s⟩/ℓ ≈ 1.0`, `r = 0.56–0.66`, temperature acting through acceptance with 45–47% of current programs on the Best-Fit plateau at `T ≥ 0.6`), while pruning proposals are local edits (`r = 0.03–0.15`, ~half a correlation length in eight steps at `T ≥ 0.25` with 92–97% acceptance, median 0.5% of mask / `0.1 ℓ` per accepted step at `T = 0`).

---

## Behavioral distance is reward-informed; semantic distance is not

**Covers:** tail of distance discussion leading into Figures 8–9

> "Unlike the semantic distance, the behavioral distance is partly informed by the reward. The programs that are sampled at long times by harnesses that produce good programs thus inevitably concentrate in _d_ beh (since they all achieve similar rewards, even if by different methods), while the same is not true for _d_ sem (since very different methods will yield large distances, even with identical reward)."

## Distance along Metropolis trajectories

**Covers:** Figures 8–9 discussion; five code tasks (`d_sem`) and bin packing (`d_beh`) vs hill-climbing time

- Source states: "In Figures 8 and 9 we show how the semantic distance for five code tasks and the behavioral distance for bin packing behave as a function of hill-climbing time for the Metropolis harness."
- "Programs from IID calls, with and without the Diversity prompt, are unrelated to each other, so their semantic distance stays at _d_ sem _≈_ 1 at all times (Figure 20)."
- "By comparison, in Metropolis harness, we find that programs change slowly and keep a memory of where the walker has been, and temperature sets how fast they change."
- "The semantic distance between nearby programs is well below 1 and shrinks over time: at _T_ = 0 it decays almost to zero at late times, as the walker rarely accepts a proposal, whereas at the best-reward temperature it levels off at about 0 _._ 2–0 _._ 3."
- "The distance from an earlier program grows with the time lag _τ_ but saturates below 1, so even after hundreds of steps a walker stays closer to its own past programs than unrelated programs are to each other."
- "The behavioral distance in bin packing shows the same ordering with temperature and the same growth with lag."
- "These distances show that Metropolis proposals build on the program in the agent's context, and that the memory of an approach can persist for hundreds of steps."

**Figure 9 — Behavioral distance along single-agent trajectories in bin packing (Muse Spark 1.3, low effort; rows `T = 0` (a–c) and best-reward `T = 0.2` (d–f); columns: 8-steps-apart vs `t`, vs first program vs `t`, lag-`τ` apart at `t = 64`; lines mean over runs, bands ±1 standard error):**

![Fig 9a](images/source-p24-1.png)

![Fig 9b](images/source-p24-2.png)

![Fig 9c](images/source-p24-3.png)

![Fig 9d](images/source-p24-4.png)

![Fig 9e](images/source-p24-5.png)

![Fig 9f](images/source-p24-6.png)

> "**Figure 9** _Behavioral_ _distance_ _along_ _single-agent_ _trajectories_ _in_ _bin_ _packing._ The rows show the Metropolis harness at _T_ = 0 (a–c) and at the best-reward temperature _T_ = 0 _._ 2 (d–f). The columns show the behavioral distance _d_ beh (Equation (23)) between programs (a, d) that are 8 steps apart versus _t_, (b, e) relative to the first program versus _t_, (c, f) that are time lag _τ_ steps apart but observed at _t_ = 64. Lines show the mean over runs, and bands show _±_ 1 standard error."

## 3.2.2 Measuring the roughness of the reward landscape

**Covers:** Section 3.2.2 through interpretation and limitations

> "The single agent autoresearch harnesses we have investigated so far can be combined with the distance metrics defined above to empirically characterize the roughness of the reward landscape. Doing so is important because it lets us connect autoresearch experiments more directly with NK theory, helps us decide how to navigate the exploration / exploitation tradeoff, and leaves us better-informed about which types of autoresearch harnesses will have the best performance."

### Three length scales

> "Given a distance measure _d_ ( _x, y_ ) between programs, we characterize the roughness of the reward landscape in terms of three length scales."

- Correlation length `ℓ`, a property of the task: distance over which reward stays predictable, via reward correlation between programs at distance `d`:

```text
ρ(d) = Corr(R(x), R(y) | d(x,y) = d),  ℓ = min{r : ρ(r) ≤ 1/e}.  (25)
```

- Step size `s = d(x'_t, x_{t−1})`, a property of the sampler (LLM, effort and harness): distance between a proposal `x'_t` and the current program `x_{t−1}` it was made from.
- Random-pair distance `⟨d⟩`, the mean distance between two independently drawn programs from the same experiment: sets the size of the sampled region of program space.
- Only ratios are metric-independent. Per-step decorrelation:

```text
r = 1 − E[ρ(s)],  (26)
```

which grows with `s/ℓ`, and `nℓ = ⟨d⟩/ℓ`, the number of correlation lengths between unrelated programs.

- NK reference given in chunk: "For single-bit Metropolis sampling of the NK landscape, _ℓ_ = _N/_ ( _K_ + 1)" with "_s_ = 1 and _⟨d⟩_ = _N/_ 2" (Eq. (27) in source; chunk OCR of the resulting `r` and `nℓ` fractions is garbled).
- "The two ratios answer different questions: _r_ ( _K/N_ in the NK model) sets how fast reward information is lost per step, while _nℓ_ ( _K_ in the NK model) sets how many effectively independent regions the landscape contains and how good its local optima are."
- "Landscapes with equal _r_ but different _nℓ_ look equally smooth to a walker with a fixed step size, but the one with larger _K_ has more worse local optima."
- "In autoresearch the step size (and hence the analogue of _N_ ) is set by the LLM and the prompt, so the same task can present a different effective _r_ to different models ( _nℓ_ is also model-dependent, insofar as different models give different distributions used when computing the correlation function in (25))."

### Results for bin packing and pruning

Method note (footnote 10 in chunk): bin packing uses Muse Spark 1.3 at medium effort with IID Direct and Diversity prompts plus Metropolis proposals at `T = 0, 0.2, …, 1`; pruning uses Muse Spark 1.3 at high effort with the same IID prompts plus current programs of Metropolis walkers at `T = 0, 0.25` and `1`, recorded every eight steps. Within each experiment raw rewards are replaced "with their ranks mapped onto a standard normal distribution, which makes correlations invariant under monotone reparameterizations of the reward and matches the Gaussian rewards of the NK model (Equation (6))."

**Figure 10 — Roughness of the reward landscape: bin packing (a–c) and DINOv3 pruning (d–f):**

![Figure 10](images/source-p25-1.png)

> "**Figure 10** _Roughness_ _of_ _the_ _reward_ _landscape_ : bin packing (a–c) and DINOv3 pruning (d–f). (a, d): Reward correlation (Equation (25)) versus behavioral distance. (b, e): Reward correlation versus semantic distance (shaded part denotes semantic fuzziness _d_ fuzz in Section B.1). (c): Behavioral step size between each proposed program and the current parent program. (f): Distance moved by the current program over proposals."

Correlation lengths:

- "With the behavioral distance both landscapes are moderately smooth: about two correlation lengths separate unrelated programs, _nℓ_ = 1 _._ 6–1 _._ 8 in bin packing and 1 _._ 4–2 _._ 5 in pruning, or _K_ + 1 _≈_ 3–5 by Equation (27) (Figure 10a,d)."
- "The correlation falls below 1 _/e_ once two programs differ on 12–15% of their bin-packing decisions or 3–7% of their mask bits."
- "At large distance _ρ_ is strongly negative because the behavioral distance is informed by the reward: programs that behave very differently are mostly one good and one bad program."
- "With the semantic distance the landscapes look somewhat rougher: unrelated programs are separated by _nℓ_ = 2 _._ 7–3 _._ 5 correlation lengths in bin packing ( _K_ + 1 _≈_ 5–7) and 1 _._ 3–1 _._ 9 for pruning Metropolis walkers ( _K_ + 1 _≈_ 3–4) (Figure 10b,e)."
- "One note of caution is that the correlation falls below 1 _/e_ only at _d_ sem _≈_ 0 _._ 3 in bin packing, close to the fuzziness _d_ fuzz of the distance itself, and at _d_ sem _≈_ 0 _._ 5–0 _._ 75 in pruning."
- "Since the semantic distance is blind to the reward, _ρ_ decays to about zero at large distance and is only weakly negative, rather than strongly negative as with the behavioral distance."

Resolution / plateaus:

- "Unlike in the NK model, _ρ_ need not tend to 1 at zero distance."
- "In pruning the mask fixes the reward, so identical masks have identical rewards and the behavioral distance has no fuzziness."
- "In bin packing, distinct programs with identical choices on all 16 _,_ 000 states correlate 0 _._ 88–0 _._ 97; the residual comes from a neutral plateau of Best-Fit-like programs whose expected rewards are so close that evaluation noise sets their ranks (Section D.3)."
- "Pruning has a similar plateau: IID Direct programs collapse onto 385 distinct masks, and nearly identical masks correlate only 0 _._ 43."
- "The semantic distance is fuzzier. In bin packing its correlation length (0 _._ 29–0 _._ 38) is about equal to _d_ fuzz = 0 _._ 27–0 _._ 31, so its _nℓ_ = 2 _._ 7–3 _._ 5 is resolution-limited (Figure 10b)."
- "In pruning it recovers the Metropolis length scale ( _nℓ_ = 1 _._ 3–1 _._ 9) but misses the structure of IID Diversity programs, which correlate only _≈_ 0 _._ 1 even at the smallest semantic distance while being smooth in mask space (Figure 10e)."

Step sizes:

- "A typical bin-packing proposal changes 12–13% of the decisions, about one correlation length ( _⟨s⟩/ℓ_ _≈_ 1 _._ 0) in behavioral distance at every temperature and time (Figure 10c), and the measured per-step decorrelation is _r_ = 0 _._ 56–0 _._ 66, compared with ( _K_ +1) _/N_ _≪_ 1 for a bit flip."
- "Temperature then acts through acceptance rather than step size (Figure 24), and warm walkers keep returning to the Best-Fit plateau, which holds 45–47% of their current programs at _T_ _≥_ 0 _._ 6."
- "Pruning proposals, in contrast, are small edits: at _T_ _≥_ 0 _._ 25, where 92–97% of proposals are accepted, the current program moves only about half a correlation length in eight steps (Figure 10f), and at _T_ = 0 a single accepted step changes a median 0 _._ 5% of the mask (0 _._ 1 _ℓ_ )."
- "Accordingly, _r_ = 0 _._ 03–0 _._ 15, an order of magnitude below bin packing and closer to the single-bit-flip regime of the NK model."
- "Semantic results for the other tasks are in Section D.4."

### Interpretation and limitations

> "In behavior space both tasks are moderately smooth, like NK landscapes with _K_ + 1 _≈_ 3–5, with neutral plateaus populated by the model's prior."

- "What differs is the sampler. Bin-packing proposals are about one correlation length long, so the effective _K/N_ is of order one: a single proposal scrambles more than half of the reward information, the opposite regime from the single-bit NK sampler."
- "Pruning proposals are local edits, so a similar landscape looks smoother to the walker step by step."
- "The code landscape also departs from the NK model in shape, with a shoulder rather than an exponential decay of _ρ_ and neutral plateaus, and it has no metric-free definition: the landscape that matters for search is the one defined by the model's own moves."
- "The behavioral distances are partly informed by the reward, which shortens _ℓ_ by construction, and must be designed task by task; the semantic distance is task-agnostic and independent of the reward, but description noise and blindness to implementation details limit it to idea-level structure."

**Covers:** end of semantic/behavioral trajectory comparison (Figures 8–9) through Section 3.2.2 (three length scales, Eq. 25–27; bin-packing and DINOv3-pruning correlation lengths, resolution/plateaus, step sizes, Figure 10; interpretation and limitations)
