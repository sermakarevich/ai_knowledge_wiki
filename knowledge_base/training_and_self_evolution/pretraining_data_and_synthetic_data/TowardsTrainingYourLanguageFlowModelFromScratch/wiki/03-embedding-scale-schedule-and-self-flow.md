[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Embedding Scale, Schedule and Self-Flow
**In one sentence:** The chunk adopts Self-Flow with default hyperparameters (0.25 dual-timestep probability and 0.8-weighted cosine teacher loss) because the dual timestep lowers gen-PPL and the teacher loss further lowers gen-PPL while improving MAUVE, and it motivates this with a scale-independent log-SNR decodability boundary where `c = sqrt(d_e)` concentrates informative signal in a narrow band near `t = 1`.
## Key points
- Adopts Self-Flow (Chefer et al., 2026) with its default hyperparameters for pre-training.
- Each position takes a second noise level with probability 0.25 (the dual timestep).
- A cosine loss with weight 0.8 aligns the student's features after 30% of the blocks with those of an EMA teacher after 70% of the blocks.
- The EMA teacher only sees the input at the cleaner level.
- Per Figure 4c, the dual timestep lowers gen-PPL without improving MAUVE, while adding the teacher loss improved MAUVE while lowering gen-PPL further, so it was kept for pre-training.
- Decoding succeeds exactly when the log-SNR `λ_t = 2 ln (1 − t) c / t` exceeds `λ_[*] = 2 ln r_[*]`, a threshold that does not depend on `c`.
- For the reported setup, `c = sqrt(d_e)` places the boundary at `t_[*] ≈ 0.85`, whereas `c = 1.2` places it at `t_[*] ≈ 0.19`, and `d_e` barely moves `t_[*]`.
- Recovery by decoding noisy embeddings to their nearest vertex collapses within a narrow band around `t_[*]` for both scales and for both random unit rows and learned rows, so `c = sqrt(d_e)` leaves only a narrow band of informative training signal concentrated in `[t_[*], 1]`.
---
## Self-Flow setup
**Covers:** Decodability boundary t-star, small-radius embeddings, t-star-aligned noise schedule and Self-Flow.

> "Self-flow. We also adopt Self-Flow (Chefer et al., 2026) with its default hyperparameters: each position takes a second noise level with probability 0.25 (the dual timestep), and a cosine loss with weight 0.8 aligns the student's features after 30% of the blocks with those of an EMA teacher after 70% of the blocks, with the teacher only seeing the input at the cleaner level."

Observed effects reported in the chunk:

- Dual timestep: lowers gen-PPL without improving MAUVE (as shown in Figure 4c).
- Adding the teacher loss: improved MAUVE while lowering gen-PPL further.
- Decision: kept for pre-training.

No figures from the chunk (`../images/source-p6-*.png`) are embedded here because the chunk's image references belong to later Figure 5 / Figure 6 material and do not illustrate the Self-Flow claim; Figure 4c and Figure 3a–3b referenced for Self-Flow and the boundary have no corresponding image files in the chunk.

## Decodability boundary and embedding scale
**Covers:** Decodability boundary t-star, small-radius embeddings, t-star-aligned noise schedule and Self-Flow.

Verbatim condition from the chunk:

> "Equivalently, decoding succeeds exactly when the log-SNR λt = 2 ln (1 − t) c/t exceeds λ_[*] = 2 ln r_[*], a threshold that does not depend on c."

Other exact statements preserved from the chunk:

- "We refer to Appendix B for the proof."
- "Note that d_e barely moves t_[*]. Therefore, the same scale applies to a wide range of embedding dimensions."
- "As shown in Figure 3a, for our setup, the intuitive choice c = sqrt(d_e) places the boundary at t_[*] ≈ 0.85, whereas c = 1.2 places it at t_[*] ≈ 0.19."
- "Figure 3b verifies the prediction by decoding noisy embeddings to their nearest vertex."
- "For both scales, recovery collapses within a narrow band around t_[*], both for random unit rows and the learned ones (Appendix B)."
- "Thus, similarly to the unconstrained case, c = sqrt(d_e) only leaves a narrow band of informative training signal concentrated in [t_[*], 1]."
