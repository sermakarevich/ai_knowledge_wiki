> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Limitations, References and Related Work
**In one sentence:** This chunk is the reference list from Lipman et al. through Zhu et al. plus the start of the appendix, giving the training-noise schedule comparison in Figure 8, its hyperparameters and t-star alignment, and the opening derivation of the decodability boundary with training settings in Table 3.
## Key points
- The chunk lists cited references alphabetically from Lipman et al. (2023) on flow matching through Zhu et al. (2026) on LLaDA 1.5, with no new claims beyond citation metadata.
- Figure 8 compares the image-diffusion logit-normal(0, 1) density against the Equation 11 schedule across ablation scales and the learned LangFlow-style schedule at c = sqrt(de).
- The noise-schedule hyperparameters used throughout are s = 0.40, alpha_hi = alpha_lo = 0.05, t_hi = 0.55 and t_lo = 0.2.
- The logit-normal body mean mu is tied to the decodability boundary t-star so training mass follows t-star when scale c changes, via Equations 15–16.
- Changing scale from the standard sqrt(de) to c shifts the boundary by exactly ln(c / sqrt(de)) in logit space, independently of r-star, and the same shift is applied to the body.
- The same mu is used at all model sizes because t-star barely depends on de at fixed c.
- Table 3 gives per-stage training settings: small-scale 12 x 768 ~360M at 10.5B tokens, pre-training 34 x 3584 8B at 0.82T tokens, mid-training 200B tokens, SFT 4.7B supervised tokens, with block sizes, positions, learning rates, EMA and self-conditioning p = 0.5.
- The decodability-boundary derivation models a single position with clean token v-star as x0 = c u_{v-star} and xt = (1 - t) c u_{v-star} + t epsilon, epsilon ~ N(0, Ide), under random-direction, large-vocabulary and nearest-vertex decoding assumptions, with scores in Equations 17–18.
---
## References cited
**Covers:** Reference list, Lipman, Y., Chen, R. T. Q., … through Zhu, F., …

The chunk contains only bibliographic entries, including:

- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M., and Le, M. Flow matching for generative modeling. In *ICLR*, 2023.
- Liu, X., Gong, C., and Liu, Q. Flow straight and fast: Learning to generate and transfer data with rectified flow. In *ICLR*, 2023b.
- Lou, A., Meng, C., and Ermon, S. Discrete diffusion modeling by estimating the ratios of the data distribution. In *ICML*, 2024.
- Nie, S., Zhu, F., You, Z., Zhang, X., Ou, J., Hu, J., Zhou, J., Lin, Y., Wen, J.-R., and Li, C. Large language diffusion models. In *NeurIPS*, 2025.
- Peebles, W. and Xie, S. Scalable diffusion models with transformers. In *ICCV*, 2023.
- Penedo, G., et al. The FineWeb datasets: Decanting the web for the finest text data at scale. In *NeurIPS Datasets and Benchmarks Track*, 2024.
- Sahoo, S. S., et al. Simple and effective masked diffusion language models. In *NeurIPS*, 2024.
- Sahoo, S. S., Deschenaux, J., et al. The diffusion duality. In *ICML*, 2025.
- Shao, Z., Wang, P., Zhu, Q., et al. DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. *arXiv preprint arXiv:2402.03300*, 2024.
- Wallace, B., et al. Diffusion model alignment using direct preference optimization. In *CVPR*, 2024.
- Yang, Z., et al. CogVideoX: Text-to-video diffusion models with an expert transformer. In *ICLR*, 2025b.
- Ye, J., et al. Dream 7b: Diffusion large language models. *arXiv preprint arXiv:2508.15487*, 2025.
- Zhao, S., Gupta, D., Zheng, Q., and Grover, A. d1: Scaling reasoning in diffusion large language models via reinforcement learning. In *NeurIPS*, 2025.
- Zhu, F., Wang, R., Nie, S., Zhang, X., Wu, C., Zhou, J., Lin, Y., Wen, J.-R., and Li, C. LLaDA 1.5: Variance-reduced preference optimization for large language diffusion models. In *ACL*, 2026.

Full enumeration of every entry is in the chunk; no synthesis or related-work narrative is present in this chunk body.

## A. Noise Schedule
**Covers:** Appendix A, Figure 8 and hyperparameters

Verbatim caption context:

> _Figure 8._ **Training noise-level densities.** Comparison between the image-diffusion logit-normal(0 _,_ 1), our schedule of Equation 11 across the ablation scales _c ∈{_ 1 _,_ 1 _._ 2 _,_ 1 _._ 4 _,_ 1 _._ 6 _,_ 1 _._ 8 _,_ 2 _,_ 5 _,_ 10 _,_ [OCR garbled] _de}_ , and the learned LangFlow-style schedule at _c_ = [OCR garbled] _de_ .

Verbatim framing:

> Figure 8 compares the initial image-diffusion schedule with that of Equation 11 across our ablation scales and with the learned LangFlow-style schedule (Chen et al., 2026).

Hyperparameters (verbatim):

> **Hyperparameters.** We use _s_ = 0 _._ 40, _α_ hi = _α_ lo = 0 _._ 05, _t_ hi = 0 _._ 55 and _t_ lo = 0 _._ 2 throughout.

Placing the body relative to t-star (verbatim, equation numbers preserved; symbols partly garbled in OCR):

> **Placing the body relative to** _t_ _[star]_ **.** We tie the mean _µ_ of the logit-normal body to the decodability boundary, so that the training mass follows _t_ _[star]_ when the scale _c_ changes. By Equation 10,
>
> logit(t-star) = ln[t-star / (1 - t-star)] [=] r-[star] [garbled] (15)
>
> As a result, changing the scale from the standard [sqrt] _de_ to _c_ shifts the boundary by exactly ln(_c_/_[sqrt]_ _de_) in logit space, independently of _r_ _[star]_ . Therefore, we shift the body by the same amount,
>
> _µ_(_c_) = _µ_ ref + ln c / sqrt(de) _,_ (16)
>
> where _µ_ ref is the mean at the reference scale _c_ = _[sqrt]_ _de_ . Since _t_ _[star]_ barely depends on _de_ at a fixed _c_, we use the same _µ_ at all model sizes.

No figure file is embedded because the chunk references Figure 8 only by caption text and does not provide a `../images/*.png` filename; per instructions no filename is invented.

## B. Decodability Boundary — setup, assumptions and scores
**Covers:** Appendix B start, single-position setup through Equations 17–18; Table 3 training settings

Setup (verbatim):

> Consider a single position whose clean token is _v_ _[star]_ . Therefore, we can write _x_ 0 = _c uv-star_ with _uv_ = _e_ ~( _v_ ) _/∥e_ ~( _v_ ) _∥_, and _xt_ = (1 _−_ _t_ ) _c uv-star_ + _t ε_ with _ε ∼N_ (0 _, Ide_ ).

Assumptions (verbatim):

> **Assumptions.** (i) The unit rows _uv_ behave like independent random directions in R _[de]_, so that for _v_ = _v_ _[star]_ the overlap _ρv_ = _⟨uv, uv_ _[star]_ _⟩_ is approximately _N_ (0 _,_ 1 _/de_ ). (ii) The vocabulary is large, _|V| ≫_ 1, and the competitor scores are treated as independent. (iii) Decoding is by the nearest vertex, which, since all rows have norm _c_, is the token with the largest inner product _sv_ = _⟨xt, uv⟩_ .

Scores (verbatim, OCR partly garbled):

> **Scores.** The true token scores _sv-star_ = (1 _−_ _t_ ) _c_ + _t gv-star_ with _gv-star_ = _⟨ε, uv-star⟩∼N_ (0 _,_ 1). A competitor scores
>
> _sv_ = (1 _−_ _t_ ) _c ρv_ + _t gv,_ _gv_ = _⟨ε, uv⟩∼N_ (0 _,_ 1) _,_ (17)
>
> which under (i) is approximately _N_(0 _,_ _t_ [2] + (1 _−_ _t_ )[2] _c_[2] _/de_).

Extreme value and boundary (verbatim as present; derivation cuts off mid-sentence in chunk):

> **Extreme** **value.** The maximum of _n_ independent _N_ (0 _,_ s [2] ) variables concentrates at _s_ sqrt(2 ln _n_) for large _n_ . With _n_ = _|V| −_ 1 _≈|V|_, the strongest competitor scores max_[v != v-star] _[sv]_ ≈ sqrt(2 ln _|V|_ · (_t_[2] + (1 _−_ _t_ )[2] _c_[2] _/de_)) (18)
>
> **Boundary.** Nearest-vertex decoding succeeds when the signal of the true token exceeds the strongest competitor. The true token's own noise _t gv-star_ is of order _t_, whereas the competitor maximum grows as _t_ sqrt(2 ln _|V|_) . Therefore, we neglect it at [chunk ends]

Training settings table (verbatim caption and values):

> _Table 3._ **Training settings per stage.** Positions per sequence count both the clean and the noisy copy under semi-AR packing.

| Setting | Small-scale (Sec. 4) | Pre-training | Mid-training | SFT |
|---|---|---|---|---|
| Model | 12 x 768, ~360M | 34 x 3584, 56 heads, 8B excl. embedding and head | — [not stated in chunk extract] | — [not stated in chunk extract] |
| Block size C | - (full sequence) | 32, variable first block | 32, variable first block | 128 |
| Positions per sequence | 2048 | 4096 | 10,240 | 16,384 |
| Training budget | 10.5B tokens | 0.82T tokens | 200B tokens | 4.7B supervised tokens |
| Learning rate | 3 x 10^-4, warmup–stable–decay | 3 x 10^-4, warmup–stable–decay | 1.5 x 10^-4 → 0, linear | 2 x 10^-5, warmup–stable–decay |
| EMA decay | 0.999 | 0.9999 | 0.9999 | 0.999 |
| Self-conditioning p | 0.5 | 0.5 | 0.5 | 0.5 |
| Self-flow | ablated on | off | off | — [cut off in chunk] |

Note: the chunk OCR is garbled in places (notably Equations 15–16 symbols and Figure 8 scale list); values above reproduce the chunk text without correction or external sourcing.
