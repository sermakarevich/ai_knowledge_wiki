[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Loop lines (AtCoder Heuristic Contest 010) — Appendix C.7
**In one sentence:** AHC010 "Loop lines" is a 30×30 tile-rotation combinatorial-optimization task scored by the product of the two longest closed loops, where more reasoning raises IID proposal quality, forbidding simulated annealing counterintuitively helps (especially GPT-6 Luna), and Metropolis search beats memoryless IID sampling at every temperature by 29×–83× in compute efficiency.
## Key points
- The task is AtCoder Heuristic Contest 010 (AHC010, "Loop lines", 2022, 660 entrants): a 30×30 grid of eight tile types (curves, double curves, straights) where the program chooses one rotation per tile to maximize the product of the two longest closed loops.
- The worked example (Figure 49, public input 0) reaches longest loop L1 = 400 and second loop L2 = 376 after one IID Direct program's rotations (Muse Spark 1.3, high effort), for a case score L1·L2 = 150,400, or 0.74 in reward units.
- Each candidate program is one C++17 file of at most 64 KiB (g++ -std=gnu++17 -O2, standard library only) that prints 900 rotation digits, limited per case to 2.0 CPU-seconds, 4.0 s wall-clock, 1 GiB memory and 1 MiB output, so solutions are time-bounded heuristic searches.
- The case score is sx(gi) = L1·L2 (0 if fewer than two loops; failed compile/crash/timeout/malformed output scores 0) and the reward is the mean over the 5-case public-lite suite G (public seeds 0–4) divided by 202,189.68, the contest winner's mean per case (20,218,968 over 100 official cases), so R ≈ 1 is winner level; the scale is top-heavy (rank 10 ≈ 0.72, rank 50 ≈ 0.17, rank 100 ≈ 0.04, median ≈ 0.0006).
- The sampler shares task context Γ0 (Prompt C.7.1); memoryless IID uses the Direct prompt (short rationale plus one complete C++ program) or the Diversity prompt (same for every model/effort, forbids simulated annealing and simple variants and asks for a genuinely different approach), while Metropolis walkers start from a cold-start request and then see aggregate verifier feedback (reward, mean case score, failure counts, CPU time; no per-case scores) and accept valid proposals by Equation (4) applied to log R.
- The setup runs Muse Spark 1.3 and GPT-6 Luna at low and high effort (default temperature, 128k output-token cap): IID runs 32 independent runs of 1,024 requests per model–effort–prompt (131,072 requests per prompt), and Metropolis runs temperatures T ∈ {0, 0.03, 0.1, 0.3, 1} with 32 trials per temperature, 512 walkers per trial with lengths 512, 256, 2×128, …, 256×1 (2,816 steps per trial; 450,560 per model–effort).
- For memoryless IID, high effort raises mean Direct proposal reward from 0.050 to 0.127 for Muse Spark 1.3 (about 10,000 to 70,000 tokens/request) and from 0.0017 to 0.0075 for GPT-6 Luna (about 2,600 to 13,600 tokens), with mean best after 1,024 requests of 0.40/0.58 (Muse low/high) and 0.14/0.32 (Luna); forbidding annealing raises mean proposal reward in every arm (Muse 0.111/0.231; Luna 0.0085/0.098, a thirteenfold increase at high effort) and best-after-1,024 to 0.46/0.59 (Muse) and 0.28/0.52 (Luna).
- For Metropolis, temperature moves the incumbent but matters less than the harness itself, and Metropolis beats same-request IID sampling from C = 14 onward (gap 0.12–0.30 at C = 512), reaching IID's best-within-4,096-requests reward with 29× (GPT-6 Luna, low effort) to 83× (Muse Spark 1.3, low effort) fewer requests.
---
## Task definition and worked example (Figure 49)
**Covers:** source p. 94, Section C.7 opening and Figure 49 caption

Verbatim task statement present in the chunk:

> "AtCoder Heuristic Contest 010 (AHC010, "Loop lines", 2022, 660 entrants) is a combinatorial optimization problem from a public programming contest. A 30 × 30 grid holds railroad tiles of eight types (curves, double curves and straights). The program chooses a rotation for every tile so that the two longest closed loops of track are as long as possible (Figure 49)."

Verbatim figure caption present in the chunk:

> "**Figure 49** An AHC010 instance. (a) Public input 0: a 30 × 30 grid of track tiles in their given orientations. (b) The same tiles after the rotations printed by one IID Direct program (Muse Spark 1.3, high effort) re-run in the verifier sandbox. The two longest loops have lengths L1 = 400 and L2 = 376, so the case score is L1 L2 = 150,400, or 0.74 in reward units."

![AHC010 instance public input 0 and the same tiles after the program's rotations, with longest loops 400 and 376](images/source-p94-2.png)

Note on images: the chunk references `../images/source-p94-2.png` (heading/Figure 49 instance) plus `../images/source-p94-3.png` and `../images/source-p94-4.png` around the same figure; only the instance illustration above is embedded because it carries the defining input-output example the prose cannot, and the remaining referenced images in this chunk are fragmented OCR plot sub-panels described by their captions below rather than embedded.

## Program space
**Covers:** source p. 94, "Program space" paragraph

| Item | Chunk statement |
|---|---|
| Program | Each candidate program x is one C++17 source file of at most 64 KiB, compiled with `g++ -std=gnu++17 -O2` against the standard library only. |
| I/O | Reads an instance on standard input and prints 900 rotation digits on standard output. |
| Limits | Each case runs in a sandbox with no files or network, limited to 2.0 CPU-seconds, 4.0 s wall-clock, 1 GiB memory and 1 MiB output. |
| Consequence | "Since the submission must run within a strict CPU-time limit, the agent solutions are time-bounded heuristic searches rather than a construction rule." |

## Landscape and reward (Equation 48)
**Covers:** source pp. 94–95, "Landscape" paragraph

Verbatim claims (lightly formatted, numbers exact):

- "Each tile type is drawn independently by the official generator."
- "For a case i with input grid gi, let L1 and L2 be the lengths of the two longest loops after the program's rotations; the case score is sx(gi) = L1 L2, or 0 if there are fewer than two loops, and a failed case (compile error, crash, time limit, malformed output) scores 0 while the other cases still count."
- Reward (Equation 48): R(x) is the sum of sx(g) over g ∈ G divided by 202,189.68·|G|, where "202,189.68 is the contest winner's mean score per case (20,218,968 over the 100 official system cases), so R ≈ 1 is about the winner's level, although G is not the contest's case set."
- "All runs in this section use the 5-case public-lite suite G (public seeds 0–4 of the official generator); the prompt states that there are five fixed cases but does not show them."
- "Rewards on five cases are not comparable one-to-one with contest scores, and the best rewards are selected on these five cases."
- "Programs time their own search and are often stochastic, so evaluations of the same program can differ."
- "All rewards here come from the verifier with one pinned physical core per case and a fixed per-case seed in the environment variable AHC010_SEED; the IID runs, first scored on shared cores, were re-scored this way (every distinct valid program once; the mean reward changed by at most +5% in any arm, +1.4% over the Direct runs and 0.0% over the Diversity runs)."
- "The reward scale is very top-heavy: in the official standings, rank 10 corresponds to R ≈ 0.72, rank 50 to 0.17, rank 100 to 0.04 and the median entrant to 0.0006."

## Sampler (IID and Metropolis harnesses)
**Covers:** source p. 95, "Sampler" paragraph

| Harness | Chunk statement |
|---|---|
| Shared context | "Both harnesses share the task context Γ0 (Prompt C.7.1), which states the problem, the input and output formats, the score, a reference implementation of loop tracing, the limits and the reward. There is no system prompt and no starter program." |
| Memoryless IID | "Γ(t) = Γ0 + ΓIID with the Direct prompt ΓIID (Prompt C.7.2), which asks for a short rationale and one complete C++ program." The Diversity prompt (Prompt C.7.3) "forbids simulated annealing and its simple variants, behaviorally defined, and asks for a genuinely different approach; it is the same for every model and effort." |
| Metropolis | "Each walker starts from one cold-start request Γ0 + Γcold (Prompt C.7.4) and then sends Γ(t) = Γ0 + Γfeedback(t) (Prompt C.7.5), which shows the source of the current accepted program and its aggregate verifier feedback (reward, mean case score, failure counts and CPU time, but no per-case scores)." It "asks the agent to explore near the incumbent without making incremental diffs, and to keep programs under 1,000 lines." |
| Metropolis details | "The cold-start prompt differs from the Direct prompt only in its wording on diversity, a seeding instruction, its response format and a closing reminder of the limits." A valid proposal "is accepted by Equation (4) applied to log R, so a worse proposal is accepted with probability (R(xt+1)/R(xt))1/T and ties are accepted." An invalid proposal "(no code block, compile error or source limit) scores 0, leaves the incumbent unchanged and still counts as a step." The cold start "always becomes the first incumbent, even when it is invalid." |

## Experimental setup
**Covers:** source p. 95, "Experimental setup" paragraph

Verbatim setup present in the chunk:

- "We run Muse Spark 1.3 and GPT-6 Luna at low and high effort, with the provider's default sampling temperature and an output-token cap of 128k."
- "The IID harness runs 32 independent runs of 1,024 requests for every model, effort and prompt (131,072 requests per prompt)."
- "The Metropolis harness uses the same four model–effort pairs at T ∈ {0, 0.03, 0.1, 0.3, 1}, with 32 trials per temperature."
- "Each trial runs 512 independent walkers with fixed lengths of 512, 256, 2 × 128, …, 256 × 1 steps (2,816 steps per trial; 450,560 per model and effort)."
- "Each walker's cold start is shared by all five temperatures."
- "Figures 52 and 53 follow the 32 longest walkers per temperature (512 steps each), and use the 16,384 cold starts of each model and effort as the IID reference: they are independent draws of the cold-start request, scored by the same verifier."

## C.7.1 Results: memoryless IID harness
**Covers:** source pp. 95–97, Section C.7.1 and Figures 50–51 captions/panels

Verbatim caption present in the chunk:

> "**Figure 50** Reasoning and prompt effects in memoryless AHC010 (analog of Figure 28). Rows show Muse Spark 1.3 and GPT-6 Luna. Columns show the mean per-run best reward R[ˆ](C) versus IID requests C (a, e) and versus mean cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the proposal reward versus mean output tokens per request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity prompt (no simulated annealing) dashed curves and triangles. Reward axes are logarithmic. Bars are 95% bootstrap intervals over runs."

> "**Figure 51** Distribution of proposal rewards in AHC010, in the format of Figure 25. Columns show Muse Spark 1.3 and GPT-6 Luna. Rows show Direct IID sampling at each reasoning effort (first row), Diversity-prompt IID sampling at each effort (second row), Direct versus Diversity prompt at high effort (third row), and proposals of the Metropolis harness at high effort at the coldest and hottest temperature, T = 0 and T = 1 (fourth row; continuation proposals of all walkers, without the shared cold starts). Because rewards span four decades, the reward axis is logarithmic and densities are per decade. Histograms share one bin width and are normalized over all valid programs, including those with reward 0 or below the plotted range (at most 12% of an arm)."

Verbatim takeaways present in the chunk:

- "**More reasoning raises the mean proposal reward.** For Muse Spark 1.3, going from low to high effort raises the mean Direct proposal reward from 0.050 to 0.127, while output grows from about 10,000 to 70,000 tokens per request. For GPT-6 Luna, the mean rises from 0.0017 to 0.0075, while output grows from about 2,600 to 13,600 tokens. After 1,024 requests, the mean best reward is 0.40 (low) and 0.58 (high) for Muse Spark 1.3, and 0.14 and 0.32 for GPT-6 Luna."
- "**Forbidding simulated annealing helps.** Unlike in function minimization, the Diversity prompt raises the mean proposal reward for every model and effort: to 0.111 and 0.231 for Muse Spark 1.3 at low and high effort, and to 0.0085 and 0.098 for GPT-6 Luna, which is a thirteenfold increase at high effort. It also raises the best reward after 1,024 requests, slightly for Muse Spark 1.3 (0.46 and 0.59) and strongly for GPT-6 Luna (0.28 and 0.52)."

Note on figures: the chunk references `../images/source-p96-1.png` through `../images/source-p96-8.png` (Figure 50 panels) and `../images/source-p97-1.png` through `../images/source-p97-6.png` (Figure 51 panels), but the extract preserves only fragmented axis/panel text (e.g. "2 16 128 1,024 IID requests C", "Mean cumulative tokens", "5k 10k 20k 50k Mean tokens / request", "10⁻⁴ 10⁻³ 10⁻² 10⁻¹ 1 Reward"), so no curve values beyond the captions and takeaways above are recoverable from this chunk; none of those sub-panels is embedded.

## C.7.2 Results: Metropolis harness
**Covers:** source pp. 97–99, Section C.7.2 and Figures 52–53 captions/panels

Verbatim captions present in the chunk:

> "**Figure 52** Metropolis dynamics in AHC010 (analog of Figure 24) as a function of number of proposals, across model–effort pairs (columns) and harness temperatures (colors), for the 32 longest walkers (512 steps) per temperature. The first row shows reward curves on a logarithmic axis; solid lines show incumbents' mean reward, and dashed lines show the best reward. The second row tracks the gap between the best reward and the incumbent mean, which grows with temperature and with steps. The final row shows acceptance rates (the proportion of proposals that succeed the incumbent, over the trailing 16 steps)."

> "**Figure 53** Metropolis harness vs. memoryless sampling for AHC010 (analog of Figure 6), across model–effort pairs (columns). The IID reference is the run's own pool of 16,384 cold starts, which are independent draws of the first request of every walker. The first row shows the gap between the mean best reward of a Metropolis walker after C steps and the expected best of C IID draws; bands are ±1 standard error across the 32 walkers. The second row shows compute efficiency as a function of reward level, where the optimal-temperature Metropolis walker is chosen separately for each reward level, up to the highest reward IID sampling reaches within 4,096 draws."

Verbatim takeaways present in the chunk:

- "**Higher temperature lets the incumbent drift below the best program.** At T = 0 the incumbent is always the best program so far, and the acceptance rate falls below 10% within 64 steps. At T = 1, 70–90% of proposals are accepted throughout, and after 512 steps the incumbent is 0.16–0.28 below the best program found."
- "**Temperature matters less than the harness.** After 512 steps, the mean best reward of a walker differs by at most 0.07 across temperatures in each column: it is 0.22–0.29 for GPT-6 Luna at low effort, 0.54–0.61 at high effort, and 0.62–0.68 and 0.82–0.83 for Muse Spark 1.3 at low and high effort. The best of 512 IID cold starts is lower in every column: 0.10, 0.31, 0.39 and 0.58 respectively."
- "**Metropolis beats IID sampling at every temperature.** For both models, efforts and temperatures, the reward gap δ(C) to IID sampling with the same number of requests is positive from C = 14 on and keeps growing, to 0.12–0.30 at C = 512."
- "At the highest rewards that IID sampling reaches within 4,096 requests, the best temperature at each reward level needs 29 (GPT-6 Luna, low effort) to 83 (Muse Spark 1.3, low effort) times fewer requests. In circle packing, by contrast, Muse Spark 1.3 stays anchored to its incumbents and falls behind IID sampling (Figure 32)."

Note on figures: the chunk references `../images/source-p98-1.png` through `../images/source-p98-12.png` (Figure 52) and `../images/source-p99-1.png` through `../images/source-p99-8.png` (Figure 53), but the extract preserves only fragmented panel text (proposal counts "8 64 512", acceptance/reward ticks, "Metropolis T", target rewards "0.009 0.172", "0.030 0.399", "0.088 0.447", "0.241 0.707"), so none is embedded; the captions and takeaways above carry the checkable figure information.

## C.7.3 Prompts
**Covers:** source pp. 99–102, Section C.7.3 text

Verbatim claims present in the chunk:

- "Every request begins with the same task context (Prompt C.7.1), which states the public-lite suite."
- "The Direct request appends the IID prompt (Prompt C.7.2)."
- "The Diversity request is the Direct request with its paragraph "Write one complete C++17 program … implement it in full." replaced by Prompt C.7.3."
- "The Metropolis cold start appends Prompt C.7.4 to the task context; every later request of a walker appends the continuation template (Prompt C.7.5) over the walker's own incumbent."

The prompts themselves are boxed images in this chunk (`../images/source-p100-1.png`, `../images/source-p101-1.png` through `../images/source-p101-4.png`, `../images/source-p102-1.png`) and their text is not recoverable here.

## Chunk-tail note (C.8 spillover, not covered here)
**Covers:** source p. 102 onward (chunk lines 745–968, outside Appendix C.7)

The chunk tail begins "**C.8** **Fast solutions to hard Codeforces problems**" (problems 2239F "Colorful Works" and 2223E "Zhily and Permutation", rated 3500) with its own program space, landscape, sampler, experimental setup and C.8.1–C.8.2 results text. That material is outside this page's Appendix C.7 scope and is left to the corresponding Codeforces/results pages; no C.8 claims are used as C.7 evidence above.
