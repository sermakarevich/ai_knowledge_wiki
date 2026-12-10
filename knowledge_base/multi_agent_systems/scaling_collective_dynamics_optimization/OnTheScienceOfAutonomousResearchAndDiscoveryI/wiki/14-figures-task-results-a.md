[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure Variants, Behavioral Memory, and Matrix-Multiplication Spec (Figs. 38–41, C.4–C.5 fragment)
**In one sentence:** This fragment gives the top-1-loss variant of Figure 38, the full Figure 39 two-time behavioral-memory definition and half-memory times for GPT-6 Luna DINOv3-pruning walkers, plus the start of the matrix-multiplication task specification (program space, landscape, sampler) and the Figure 40–41 IID/Metropolis setup with the opening of the protein-design task.
## Key points
- Figure 38 is defined verbatim as "As Figure 34, with top-1 classification loss (one minus accuracy) in place of cross-entropy."
- Figure 39 plots two-time behavioral memory of GPT-6 Luna DINOv3-pruning Metropolis walkers at low (dark purple) and high (yellow-green) reasoning effort versus lag τ in valid responses, with rows for temperature T and columns for waiting time tw.
- Memory is defined as `M(tw, τ) = max(0, Dx − Dself)/Dx(tw, tw)`, where `Dself` is the behavioral distance (Equation 24), i.e. the fraction of mask elements in which a walker differs from itself τ steps later and `Dx` the same fraction between different walkers.
- Shading is a pointwise 95% jackknife band over walkers; horizontal dashed lines mark `M = 1/2` and colored dotted lines mark the first crossing `τ_1/2`, given in panel labels and censored where not reached; gray dashed lines mark the horizon shared by all 32 walkers.
- Extracted `τ_1/2` labels include, for one row, tw = 128: high 380 / low 534; tw = 256: high 551 / low 623; tw = 512: low >505 / high >503, with additional panel groups reaching values such as high 113 / low 541, high 239 / low 759, high 393 / low >508, high 90 / low 177, high 67 / low 287, high 114 / low 310, and a fast-decay group (5.5–16).
- The matrix-multiplication task fixes `Y = AB` for two contiguous 4096 × 4096 float32 matrices on an NVIDIA H100 80GB HBM3 (PyTorch 2.9.1+cu128, Triton 3.5.1), rewarded for beating eager PyTorch while reproducing the FP32 product.
- Valid matmul programs must pass a static source check, compile, finish within the deadline, and satisfy `max|Yx − Yref|/max|Yref| ≤ 10^−4` on five disclosed input families; reward is `R(x) = 1 − tx/tref` (Eq. 44) from median CUDA-event times over 20 timed pairs after 5 warm-up pairs.
- The sampler uses a memoryless IID harness (Γ(t) = Γ0; Direct vs Diversity with model- and effort-specific banned strategy families) and a Metropolis harness (Γ(t) = Γ0 + Γfeedback(t) with current accepted program source and reward, no T/history/errors), with 32 walkers per temperature, T in {0, 0.2, …, 1}, and a 1,024-valid-step target.
---
## Figure 38 — top-1 loss variant
**Covers:** Figure 38 caption and images (source p. 74)

> "**Figure 38** As Figure 34, with top-1 classification loss (one minus accuracy) in place of cross-entropy."

![Figure 38 panel 1](images/source-p74-11.png)

![Figure 38 panel 2](images/source-p74-12.png)

The chunk body consists largely of axis and panel labels from the figure (y-ticks `1.0 / 0.5 / 0.0`, x-label `low reasoning high reasoning`, panels **(d) (g) (j)** and valid-response lag axis `1 16 256 1,024 Valid-response lag τ + 1`), preserved here rather than interpreted.

## Figure 39 — two-time behavioral memory (GPT-6 Luna DINOv3-pruning)
**Covers:** Figure 39 caption and panel τ_1/2 labels (source pp. 74–75)

Verbatim definition:

> "Two-time behavioral memory of GPT-6 Luna DINOv3-pruning Metropolis walkers at low (dark purple) and high (yellow-green) reasoning effort, versus lag _τ_ in valid responses. Rows show temperature _T_ and columns waiting time _tw_. The memory is _M_(_tw, τ_) = max(0, _D× − D_self_) / _D×_(_tw, tw_), with _D_self_ the behavioral distance (Equation (24)), i.e. the fraction of mask elements in which a walker differs from itself _τ_ steps later and _D×_ the same fraction between different walkers. Shading is a pointwise 95% jackknife band over walkers. Horizontal dashed lines mark _M_ = 1/2 and colored dotted lines the first crossing _τ_1/2, given in the panel labels (censored where not reached). Gray dashed lines mark the horizon shared by all 32 walkers."

Extracted panel-label values as they appear in the chunk (grouped by the three `tw` tables in order; row-to-temperature mapping is not stated in this fragment, so no mapping is inferred):

| waiting time | high-effort τ_1/2 | low-effort τ_1/2 |
|---|---|---|
| tw = 128 | 380 | 534 |
| tw = 256 | 551 | 623 |
| tw = 512 | >503 | >505 |

| panel group (order in chunk) | high τ_1/2 | low τ_1/2 |
|---|---|---|
| second group, panel 1 | 113 | 541 |
| second group, panel 2 | 239 | 759 |
| second group, panel 3 | 393 | >508 |
| third group, panel 1 | 90 | 177 |
| third group, panel 2 | 67 | 287 |
| third group, panel 3 | 114 | 310 |
| fourth group, panel 1 | 11 | 5.5 |
| fourth group, panel 2 | 6.9 | 14 |
| fourth group, panel 3 | 16 | 4.1 |

All panels share x-axis `1 16 256 1,024 Valid-response lag τ + 1` and panels **(e) (f) (h) (i) (k) (l)**.

## Prompts note (C.3.1) and matrix-multiplication task (C.4)
**Covers:** C.3.1 Prompts; C.4 Program space / Landscape / Sampler (source pp. 76–78)

C.3.1 verbatim:

> "The Direct (Baseline) request concatenates the task context (Prompt C.3.1) and IID prompt (Prompt C.3.2). The Diversity (Avoid Wanda) request appends Prompt C.3.3 to that complete request. The literal first-proposal chain block is retained in every IID request, including its wording about a single-chain search."

C.4 task statement verbatim:

> "The agent writes GPU code for one fixed problem, _Y_ = _AB_ for two contiguous 4096 _×_ 4096 float32 matrices on an NVIDIA H100 80GB HBM3 (PyTorch 2.9.1+cu128, Triton 3.5.1), and is rewarded for beating eager PyTorch while reproducing the FP32 product."

| element | chunk specification |
|---|---|
| Program space | Self-contained Python module, single code block, defines module-level `ModelNew(torch.nn.Module)` with argument-free constructor and `forward(self, A, B)` returning Y; product must use custom Triton kernels at module scope; PyTorch only for output allocation and tensor metadata; static source check rejects matmul, mm, einsum, linear and related ops, the @ operator, tensor arithmetic methods and dynamic lookup; tiling, layout, launch config, kernel count, autotuning and numerical scheme (plain FP32, or TF32/BF16 tensor-core products with precision splitting) allowed. |
| Validity | Pass source check, compile, finish within deadline, pass correctness test on one fresh hidden input pair from each of five disclosed families: uniform on [0, 1), uniform on [−1, 1) (signed-uniform), standard normal, scale-balanced signed-uniform (A × 10^−2, B × 10^2), and signed-uniform with periodic zero rows of A and columns of B; output must be finite, match shape/dtype/device, use fresh storage, leave inputs unchanged, satisfy `max\|Yx − Yref\|/max\|Yref\| ≤ 10^−4` with TF32-disabled eager `torch.matmul` as reference, repeated on every timed call. |
| Reward | `R(x) = 1 − tx/tref` (44), where tx and tref are median CUDA-event times over 20 timed candidate/reference pairs after 5 warm-up pairs, each pair in randomized order on matched fresh signed-uniform inputs; reference scores R ≈ 0; slower correct programs have arbitrarily negative reward (R = −9 is ten times slower); invalid programs get no reward rather than zero. |
| Sampler | Γ0 is the task prompt plus a response format asking for a short rationale and one Python code block; empty system prompt, no algorithmic hints; memoryless IID harness Γ(t) = Γ0 (Direct = task prompt alone; Diversity forbids one or two named dominant-strategy families); Metropolis harness Γ(t) = Γ0 + Γfeedback(t) with current accepted program source and measured reward, noting the Metropolis rule, that the incumbent need not be best-so-far, and that the agent may improve or diverge; no T, attempt history, or invalid-attempt errors; each seed starts from first valid response to Γ0 shared by all T ∈ {0, 0.2, …, 1}; valid proposals accepted by Equation (4) on raw rewards including ties; 32 walkers per temperature, target 1,024 valid steps. |

Model/effort coverage stated in chunk for Metropolis runs: Muse Spark 1.3 at medium effort, GPT-6 Luna at medium and high effort, Claude Opus 5.5 at low effort (plus Figure 41 details); sampling temperature explicitly 1.0 for Muse Spark 1.3 and omitted for Claude Opus 5.5 and GPT-6 Luna; output-token caps 48k, 128k and 64k respectively.

## Figures 40–41 — IID reasoning/prompt effects and proposal-reward distributions
**Covers:** Figure 40 caption and selection/averaging notes; Figure 41 caption (source pp. 78–79)

Verbatim Figure 40 caption:

> "**Figure 40** Reasoning and prompt effects in memoryless square matrix multiplication. Rows show Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Columns show the mean per-run best reward _R̂_(_C_) versus valid IID requests _C_ (a, e, i) and versus mean cumulative output tokens (b, f, j), and the mean (c, g, k) and standard deviation (d, h, l) of the proposal reward versus mean output tokens per valid request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity prompt dashed curves and triangles. Bars are 95% bootstrap intervals over runs."

Selection and measurement notes (verbatim-compressed, no inference):

- At each effort one whole compatible Diversity family is selected by mean raw best reward at the largest completed-request budget shared by the candidates, ties favoring fewer restrictions; its full horizon is plotted; exploratory selection, not a pointwise envelope or matched-horizon comparison.
- For Luna, the native-TF32x3-only replacement wins at Low, Medium, and High; the original Diversity family wins at no reasoning and XHigh; for Muse Medium a compensated-TF32-only candidate wins; Opus XHigh also has a single-restriction candidate; summary connectors group prompt treatment, not identical restriction text.
- Verified reward is maximized within each run including calibration before averaging; proposal moments exclude calibration and invalid completions, but counts and token costs include invalid completions; token panels reuse the same reward observations at mean cumulative output-token exposure rather than an equal-token stopping rule.
- Displayed proposal moments apply the exploratory lower-tail sensitivity filter `R < min{Q1 − 3(Q3 − Q1), −9}` within each exact model/effort/prompt family; for matmul R < −9 means a correct kernel takes more than ten times the reference runtime; this removes 0.117% of displayed valid proposals.

Verbatim Figure 41 caption:

> "**Figure 41** Distribution of proposal rewards in square matrix multiplication, in the format of Figure 25. Columns show Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Rows show Direct IID sampling at each reasoning effort (first row), Direct versus Diversity prompt at medium effort (third row), Diversity-prompt IID sampling at each effort (second row), and proposals of the Metropolis harness at the coldest and hottest temperature, _T_ = 0 and _T_ = 1, at medium effort (low for Claude Opus 5.5; fourth row). The Diversity prompts are the model- and effort-specific families of Figure 40; xhigh effort is shown for GPT-6 Luna only. IID histograms pool all valid responses of 32 runs over the horizons of Figure 40. Metropolis histograms pool the first 1024 valid steps of 32 runs (Muse Spark 1.3, GPT-6 Luna) or all recorded valid steps of 32 runs that stopped early (Claude Opus 5.5, 93–495 per run). Histograms (density, linear _y_) share one bin width, 0.015 in reward, and are normalized over all valid proposals, including those below the plotted range (at most 27% of an arm)."

Bin-packing cross-note in chunk: below −9 means more than 9% excess bins over the volume lower bound; filtered moments exclude 4.23% overall and up to 16.79% within one displayed family.

## Protein-design opening (C.5, Table 4, C.5.1–C.5.2 start)
**Covers:** C.5 Program space / Landscape / Sampler start; Table 4; Baseline/Diversity/Metropolis result leads (source pp. 81–82)

- Program space: each program is a Python module defining `design(seed: int)` returning a list with one 100-letter string over ACDEFGHIKLMNPQRSTVWY; evaluator calls `design(0)`; static check rejects file access, networking, subprocesses, dynamic execution, reflection, private attributes, classes, decorators, async functions; CPU fresh subprocess without network; limits 30 min CPU, 40 min wall-clock, 16 GiB.
- Landscape: 650M-parameter ESM-2 mean pseudo-log-likelihood `R(x) = (1/L) Σ_i log pθ(si | s\i)`, L = 100 (Eq. 45), over full vocabulary without renormalizing, nats per residue, at most zero, higher better; no diversity/novelty term, so homopolymers and short repeats are valid.
- Sampler start: fixed system instruction plus task prompt, no algorithmic hints; IID harness Γ(t) = Γ0; Baseline Prompt C.5.1, Diversity Prompt C.5.2 appends creative-exploration instruction; models include Muse Spark 1.3 (minimal–xhigh), GPT-6 Luna (low–xhigh), Claude Sonnet 5.5 (no reasoning, low–xhigh); 32 runs × 1,024 proposals per setting; Metropolis continuation Prompt C.5.3 adds current program source and reward, 32 walkers at T = 0.1 with 1,024 valid steps per walker.
- Result leads: Baseline IID proposes mostly homopolymers/short repeats (poly-alanine, (EAAAK)n, (GPP)n); best observed Baseline sequence in every model/effort is poly-leucine with `R = −7.47 × 10^−4`; more reasoning broadens proposals and raises cost without improving best score; Diversity raises distinct-sequence count ~6–10× for Muse Spark 1.3 but lowers mean reward and reaches the same maximum; Metropolis at T = 0.1 completes 458,752 valid proposals and 6,276 invalid attempts with 83.4–100% valid-proposal acceptance.
