[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Numeric thresholds fragment (−0.001 to −0.05 sweep)
**In one sentence:** This chunk is a largely garbled OCR fragment of axis ticks and figure panels from source pages 83–94, whose only fully legible claims concern protein-design Metropolis behavior (models repeating the current sequence, and discovery without retention of poly-leucine) and the function-minimization task setup and IID/Metropolis results.
## Key points
- The chunk body is mostly unreadable axis/panel text (e.g. repeated sweeps "−0.001 −0.002 −0.005 −0.01 −0.02 −0.05", "2 16 128 1,024", reward ticks), so most plotted values cannot be recovered from the chunk alone.
- Legible text states Claude Sonnet 5.5 repeats the current sequence in 97.2%–100% of valid proposals at low to xhigh effort and 94.3% without reasoning, versus 47.9%–92.7% for GPT-6 Luna and 26.2%–55.1% for Muse Spark 1.3.
- At xhigh effort Claude Sonnet 5.5 repeats the current sequence in 97.2% of proposals but copies the source byte-for-byte in only 6.5%, showing source-code changes need not change the sequence; Muse Spark 1.3 accepted proposals change the current sequence in 40.9%–60.2% of decisions depending on effort.
- All 32 Muse Spark 1.3 walkers find poly-leucine at every effort, yet at step 1,024 no high- or xhigh-effort walker retains it; at minimal effort the mean current reward is (−19.3 ± 5.7) × 10⁻³ nats per residue versus mean best-so-far −0.747 × 10⁻³.
- The function-minimization task (C.6) asks for a self-contained `optimize(func, bounds, budget, seed)` using only NumPy and math, scored by R(x) = −log(1 + f(u_x)) on a shifted 4-D chained Rosenbrock function, with 32 runs of 1,024 valid programs per model/effort/prompt and Metropolis temperatures T ∈ {0, 0.2, 0.4, 0.6, 0.8, 1}.
- For memoryless IID function minimization, raising effort raises mean and spread of Direct proposal rewards at several-fold token cost (Muse Spark 1.3 mean −4.88 to −4.47, std 0.68 to 0.91, ~2,300 to ~35,000 tokens; GPT-6 Luna mean −4.92 to −4.70, std 0.71 to 1.04, ~2,200 to ~11,000 tokens), while forbidding differential evolution (Diversity prompt) helps at most early and not at late times.
- For Metropolis function minimization, higher temperature lets the incumbent drift below the best program; best temperature is T = 0.4 (Muse Spark 1.3) and T = 0.2 (GPT-6 Luna) at low effort and T = 0 at high effort for GPT-6 Luna, and even greedy (T = 0) Metropolis beats IID at late times in the stated cases.
---
## Figure 42 — Reasoning and prompt effects in memoryless protein design
**Covers:** source p. 83, Figure 42 caption and surrounding garbled panels (a–l)

Verbatim caption present in the chunk:

> "**Figure 42** Reasoning and prompt effects in memoryless protein design. Rows show Muse Spark 1.3, GPT-6 Luna and Claude Sonnet 5.5. Columns show the mean per-run best reward R[ˆ] (C) versus valid IID requests C (a, e, i) and versus mean cumulative output tokens (b, f, j), and the mean (c, g, k) and standard deviation (d, h, l) of the proposal reward versus mean output tokens per valid request. Color denotes reasoning effort; the Baseline prompt uses solid curves and circles, the Diversity prompt dashed curves and triangles. Dots mark the largest C reached by all 32 Diversity runs. Bars are 95% bootstrap intervals."

The panel text itself is garbled (repeated "−0.001 … −0.05", "Valid IID requests C", "2 16 128 1,024", "Mean output tokens / valid request", "Mean cumulative output tokens"), so no curve values are recoverable from this chunk.

## Figure 43 — Distribution of proposal rewards in protein design
**Covers:** source p. 84, Figure 43 caption and garbled panels (a–f)

Verbatim caption present in the chunk:

> "**Figure 43** Distribution of proposal rewards in protein design, in the format of Figure 25. Columns show Muse Spark 1.3, GPT-6 Luna and Claude Sonnet 5.5. The first row shows Baseline-prompt IID sampling at each reasoning effort, the third row compares the Baseline and Diversity prompts at medium effort, the second row shows Diversity-prompt IID sampling at each effort, and the fourth row shows the proposals of the Metropolis harness at T = 0.1 and medium effort. Each curve pools the valid proposals of 32 runs, and densities are normalized over all valid proposals, including those below the plotted range."

Legible panel fragments include reward axis "−0.08 −0.04 0.00", reasoning efforts "None / Minimal, Low, Medium, High, Xhigh", IID prompts "Baseline, Diversity", and "Metropolis temperature T = 0.1"; histogram values are not recoverable.

## How models use the current program; discovery versus retention
**Covers:** source p. 85 text (Metropolis protein-design behavior, Fig. 44 context)

Verbatim claims (lightly formatted, numbers exact):

- "Claude Sonnet 5.5 at low effort changes the current sequence in only 14 of 32,736 decisions, despite accepting almost every proposal. Its high acceptance rate therefore mostly reflects repeated submissions, not exploration of other sequences."
- "**Models differ in how they use the current program.** Claude Sonnet 5.5 repeats the current sequence in 97.2% to 100% of valid proposals at low to xhigh effort and in 94.3% without reasoning. GPT-6 Luna does so in 47.9% to 92.7% of proposals, and Muse Spark 1.3 in 26.2% to 55.1%."
- "For Muse Spark 1.3, accepted proposals change the current sequence in 40.9% to 60.2% of decisions, depending on effort."
- "Source-code changes need not change the sequence: at xhigh effort, Claude Sonnet 5.5 repeats the current sequence in 97.2% of proposals, but copies the source byte-for-byte in only 6.5%."
- "**Finding a high-reward sequence does not mean retaining it.** All 32 Muse Spark 1.3 walkers find poly-leucine at every effort, while GPT-6 Luna finds it in 11 of 32 walkers at low effort and 30 of 32 at medium effort. Claude Sonnet 5.5 finds it in one walker at low effort and in no walker at medium effort."
- "At step 1,024, however, no Muse Spark 1.3 walker at high or xhigh effort retains poly-leucine, despite every walker having found it."
- "For Muse Spark 1.3 at minimal effort, the mean current reward is (−19.3 ± 5.7) × 10⁻³ nats per residue, compared with a mean best-so-far reward of −0.747 × 10⁻³. Here the uncertainty is one standard error over the 32 walkers."

## Figure 44 — Completed Metropolis dynamics in protein design at T = 0.1
**Covers:** source p. 86, Figure 44 caption and garbled panels (a–i)

Verbatim caption present in the chunk:

> "**Figure 44** Completed Metropolis dynamics in protein design at T = 0.1. Columns show Muse Spark 1.3, GPT-6 Luna and Claude Sonnet 5.5; colors denote reasoning effort. Each curve averages 32 walkers, all of which reach 1,024 valid steps. In panels (a–c), solid lines show the mean reward of the current program and dashed lines the mean best-so-far reward. Panels (d–f) show their difference. Panels (g–i) show the acceptance rate of valid proposals after initialization, including ties, with a 31-step moving average. Current-program rewards and their gaps are smoothed by a centered moving average with a half-width of at most 32 steps. The initial mean rewards for Muse Spark 1.3 at high and xhigh effort lie below the range of panels (a–c); the acceptance axes begin at 0.5."

Panel numbers in the chunk are fragmented (e.g. Metropolis steps t, valid proposal steps 0–1024, acceptance 0.5–1.0) and no curve values are recoverable.

## C.5.3 Prompts (protein design)
**Covers:** source pp. 87–88, section C.5.3 text

Verbatim claim present in the chunk:

> "We give the three task prompts in Prompt C.5.1, Prompt C.5.2 and Prompt C.5.3. The Diversity prompt appends the exploration instruction to the complete Baseline prompt; the task, interface and reward remain unchanged. The Metropolis template inserts the source and measured reward of the current program in place of the two placeholders. Every request also uses the fixed system instruction described above, which asks for complete Python source and states that the agent has no tools or access to the evaluator."

The prompts themselves are images/boxes in this chunk and their text is not recoverable.

## Figure 45 and C.6 Function-minimization task
**Covers:** source pp. 89–90, Figure 45 caption and C.6 program space / landscape / sampler

Verbatim caption present in the chunk:

> "**Figure 45** Function minimization landscapes, colored by log(1 + f). (a) The two-dimensional Rosenbrock function … the white cross marks its global minimum. (b) The four-dimensional task objective (Equation (46)) projected onto (u₁, u₂) by minimizing over u₃ and u₄. The white path is the optimization trajectory of the best program found by Muse Spark 1.3 (medium effort, Metropolis harness), and the star marks its final point."

Task specification as given in the chunk:

| Item | Chunk statement |
|---|---|
| Program | Self-contained module defining `optimize(func, bounds, budget, seed)` returning one point u_x; queries may be adaptive; every call to `func` counts, including malformed/non-finite/out-of-domain queries which return +∞; returned point need not be queried. |
| Limits | Programs limited to 65,536 characters, may import only NumPy and math; deterministic check rejects file access, networking, reflection, dynamic execution and private attributes; each program runs in a fresh subprocess limited to 2 s CPU, 30 s wall-clock, 2 GiB memory. |
| Landscape | Chained Rosenbrock in d = 4 with hidden shift s drawn once from N(0, I_d), fixed across experiments; minimum moved from **1** to u_⋆ = **1** + s with f(u_⋆) = 0; domain u ∈ [−2.048, 2.048]^d is not shifted. |
| Reward | R(x) = −log(1 + f(u_x)), so R ≤ 0 with R = 0 only at the minimum. |
| Sampler | IID harness uses Γ(t) = Γ₀ + Γ_IID (Direct prompt); Diversity prompt (Prompt C.6.3) additionally forbids differential evolution as the main search method; Metropolis harness uses Γ(t) = Γ₀ + Γ_feedback(t) showing current accepted program source, no rewards/decisions/temperature/position, ties accepted, invalid proposals do not count. |
| Setup | Muse Spark 1.3 at minimal/low/medium/high and GPT-6 Luna at low/medium/high; default sampling temperature; 128k output-token cap; 32 runs each with target 1,024 valid programs; Metropolis T ∈ {0, 0.2, 0.4, 0.6, 0.8, 1}. |

## C.6.1 Memoryless IID results (function minimization)
**Covers:** source pp. 90–91, Figure 46 context

Verbatim takeaways present in the chunk:

- "**More reasoning raises the mean and spread of the proposals.** For both models, a higher effort raises the mean and the standard deviation of the Direct proposal rewards, at a several-fold higher token cost. From minimal to high effort, the mean reward of Muse Spark 1.3 rises from −4.88 to −4.47 and its standard deviation from 0.68 to 0.91, while its output grows from about 2,300 to 35,000 tokens per valid request. Meanwhile for GPT-6 Luna, the mean reward rises from −4.92 to −4.70 from low to high effort and its standard deviation increases from 0.71 to 1.04, while its output grows from about 2,200 to 11,000 tokens."
- "**The effect of forbidding the most common Direct prompt solution.** For GPT-6 Luna, the Diversity prompt raises the mean proposal reward at every effort. At medium and high effort it also finds better programs early on, but eventually the Direct prompt overtakes it at late times. Meanwhile, at low effort the two prompts end up about equal. For Muse Spark 1.3, the Diversity prompt barely changes the mean proposal reward, and at late times its best reward is no better than with the Direct prompt at any effort. Forbidding the most common solution therefore helps at most early on and does not lead to better programs at late times."

Figure 46 caption as given: "Reasoning and prompt effects in memoryless function minimization. Rows show Muse Spark 1.3 and GPT-6 Luna. Columns show the mean per-run best reward R[ˆ](C) versus valid IID requests C (a, e) and versus mean cumulative output tokens (b, f), and the mean (c, g) and standard deviation (d, h) of the proposal reward versus mean output tokens per valid request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity prompt dashed curves and triangles."

## C.6.2 Metropolis results and Figures 47–48 (function minimization)
**Covers:** source pp. 91–93, Figures 47–48 captions and C.6.2 text

Verbatim takeaways present in the chunk:

- "**Higher temperature lets the incumbent drift below the best program.** At T = 0 the retained incumbent is always the best program found so far. As T increases, more proposals are accepted and the incumbent falls further below the best program."
- "**The best temperature depends on model and effort.** At low effort, a small positive temperature finds the best programs, T = 0.4 for Muse Spark 1.3 and T = 0.2 for GPT-6 Luna. At high effort, GPT-6 Luna does best at T = 0."
- "**Even greedy Metropolis beats IID sampling.** At late times, Metropolis at T = 0 has found better programs than IID sampling with the same number of valid requests, for Muse Spark 1.3 at low effort and for GPT-6 Luna at low and high effort."

Figure 47 caption as given: "Distribution of proposal rewards in function minimization … Columns show Muse Spark 1.3 and GPT-6 Luna. Rows show Direct IID sampling at each reasoning effort (first row), Direct versus Diversity prompt at medium effort (third row), Diversity-prompt IID sampling at each effort (second row; there is no minimal-effort Diversity run for Muse Spark 1.3), and proposals of the Metropolis harness at medium effort at the coldest and hottest temperature, T = 0 and T = 1 (fourth row). Each histogram pools the first 1024 valid programs of 32 runs. Histograms (density, linear y) share one bin width, 0.1 in reward, and are normalized over all valid programs, including those below the plotted range (at most 9% of an arm) and the few with R = −∞."

Figure 48 caption as given: "Metropolis dynamics in function minimization, in the format of Figure 24. Column pairs show Muse Spark 1.3 and GPT-6 Luna at low and high reasoning effort. Colors denote temperature T, with T = 0 dashed. (a–d) Mean retained-incumbent reward (solid), mean best-so-far reward R[ˆ](t) (dashed, open markers) and their separation (shaded) at T = 0.2, 0.4, 1. (e–h) Best–incumbent gap Δ_inc(t) at all six temperatures. (i–l) Acceptance rate (centered 31-step moving mean) versus submitted proposal steps s."

Note on figures: the chunk references `../images/source-p83-1.png` through `../images/source-p94-1.png`, but these are fragmented OCR sub-panels (single axes/tick labels) rather than readable plots, so none is embedded here; the legible figure captions above carry the chunk's checkable figure information.
