> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix — Vocabulary-Size Setting, Decodability Boundary, Training and Sampling Setup
**In one sentence:** The chunk derives the vocabulary-size decodability boundary t-star and its critical log-SNR, validates it by nearest-vertex recovery on 8,192 FineWeb-Edu tokens, and then fixes the appendix training data mixtures, SDE sampler, multiple-choice scoring rule, and one-step DPO energy used for post-training.
## Key points
- Setting the evidence term against vocabulary size |V| and writing r = (1 − t)c/t for the signal-to-noise ratio gives r² = 2 ln |V| (Eq. 19) and the boundary r-star of Eq. 20, yielding t-star of Equation 10.
- For t < t-star the true token wins the readout from the evidence alone, while for t > t-star a random competitor typically outscores it and the language prior must supply the answer.
- The boundary is equivalently a critical log-SNR λ-star = 2 ln r-star, independent of c, which is the horizontal line in Figure 3a.
- Empirical validation in Figure 3b noises 8,192 held-out FineWeb-Edu tokens at different t and decodes by nearest vertex, using learned tables from the c = 1.2 and c = √de runs plus random unit rows as control; recovery collapses in a narrow band around predicted t-star for both scales and both tables.
- All stages use AdamW with β = (0.9, 0.95), weight decay 0.1 and gradient clipping at 1.0; small-scale Section 4 models train on FineWeb-Edu, and the 8B model uses the Table 4 pre-training (≈0.82T tokens) and Table 5 mid-training (200B tokens) plus SFT mixtures.
- Generative evaluation uses 128 steps per block on a linear grid with the SDE sampler (γ = 5, temperature 0.3, top-p 0.9, self-conditioning guidance ω = 1.5; ω = 1 for distilled models), while small-scale ablations use a 64-step Euler ODE on training-noise-distribution timesteps with fitted Gumbel quantiles, plus early stopping after n = 4 unchanged argmax steps.
- Multiple-choice scoring has no tractable token log-likelihood, so each option token wj is scored by log p(wj | w<j) from the log-softmax at the first position of a C-token block held at pure noise (t = 1); the 1B gap to autoregressive and masked diffusion is attributed to this estimate and the Eq. 11 schedule putting about 1% of blocks above t = 0.9 versus 10% for uniform masking.
- Post-training replaces the intractable answer log-likelihood in DPO with the one-step readout energy Êθ(y; t, ε) of Eq. 24–25, drawing one (t, ε) per prompt and reusing it across policy, reference, both DPO answers, or all GRPO rollouts so the noise cancels in differences.

---
**Covers:** Appendix C–E.1, Equations 10 and 19–25, Tables 4–9, Figures 3a–3b; plan covers "Appendix derivations: vocabulary-size setting, decodability proofs and schedule hyperparameters."

## Vocabulary-size setting and t-star (Eqs. 19–20, Eq. 10)
**Covers:** chunk opening through "which is Equation 10" and Figure 3a boundary

Chunk text is partly garbled by PDF extraction; preserved as written:

> "our vocabulary size. Setting (1 − t ) c = √2 ln |V| - t [2] + (1 − t ) [2] c [2] /de and writing r = (1 − t ) c/t for the signal-to-noise ratio gives"

- Eq. 19 gives r² = 2 ln |V| (rendered in the chunk with broken symbols).
- Solving (1 − t)c/t = r-star for t yields Eq. 20 with r-star, and then:

`t-star = B = 1 / (1 + r-star / c) [=] 1 + B [,]`

with √2 ln |V| / c, described as:

> "which is Equation 10."

Verbatim interpretation:

> "For t < t-star the true token wins the readout from the evidence alone. However, for t > t-star a random competitor typically outscores it, and the language prior must supply the answer. Equivalently, the boundary is a critical log-SNR λ-star = 2 ln r-star, independent of c, which is the horizontal line in Figure 3a."

## Empirical validation of the boundary (Figure 3b)
**Covers:** "We validate the boundary empirically in Figure 3b"

- Stated verbatim:

> "We validate the boundary empirically in Figure 3b, without the denoiser. Specifically, we sample 8,192 tokens from held-out FineWeb-Edu text, noise each embedding x0 = c u-star independently to xt at different levels of t, and decode it by the nearest vertex."

- For encoding the tokens, the chunk uses both the learned embedding tables of the c = 1.2 and c = √de runs and, as a control, random unit rows as at initialization.
- Result stated verbatim:

> "For both scales and both tables, recovery collapses within a narrow band around the predicted t-star."

## Training setup and data (Appendix C)
**Covers:** "C. Training", "Data", Tables 4–5

- Optimizer stated verbatim:

> "All stages use AdamW with β = (0.9, 0.95), weight decay 0.1 and gradient clipping at 1.0. Table 3 lists the settings that differ between stages."

- Data stated verbatim:

> "We exclusively rely on open-source data for all training stages of our models. Specifically, the small-scale models of Section 4 train on FineWeb-Edu (Penedo et al., 2024). The 8B model uses a mixture of datasets as depicted in Table 4 and Table 5."

- Decontamination stated verbatim:

> "It is worth noting that we decontaminated the math and code training data against the test sets of GSM8K, MATH, HumanEval, and MBPP with 13-gram overlap. Specifically, math rows are dropped when their problem contains at least 50% of the 13-grams of a test problem, whereas code rows are dropped when they share any 13-gram with a benchmark prompt or solution."

Table 4 — Pre-training data mixture of FLUNG 8B (pre-training ≈ 0.82T tokens):

| Split | Source | Share |
|---|---|---|
| Web | Nemotron-CC v2, high quality (NVIDIA, 2025a) | 36% |
| Web | Nemotron-CC v2, high-quality synthetic | 10% |
| Web | Nemotron-CC v2, diverse QA | 8% |
| Web | Nemotron-CC v2.1, high quality (NVIDIA, 2025c) | 6% |
| Web | FinePDFs-Edu, English (Hugging Face, 2025) | 3% |
| Code | Nemotron-Pretraining-Code v1, synthetic (NVIDIA, 2025a) | 15% |
| Code | Nemotron-Pretraining-Code v2, synthetic (NVIDIA, 2025c) | 6% |
| Code | Nemotron-CC-Code v1 (NVIDIA, 2025c) | 3% |
| Code | Stack-Edu (Ben Allal et al., 2025), from Dolmino | 1% |
| Math | Nemotron-CC-Math v1, 4+ (NVIDIA, 2025a) | 9% |
| Math | FineMath-4+ (Ben Allal et al., 2025) | 2% |
| Math | OpenMathInstruct-2 (Toshniwal et al., 2025) | 1% |

Table 5 — Mid-training (200B tokens) and SFT mixtures (Dolmino sources from Dolma 3 Dolmino mix, Allen Institute for AI, 2025):

Mid-training: Code — Dolmino Stack-Edu Python 2.5%, Dolmino Stack-Edu 5.5%, Dolmino CraneCode 9.0%, Nemotron-Pretraining-Code v1 (replay) 11.4%; Math — Dolmino Math 11.5%, Dolmino CraneMath 5.0%, Dolmino MegaMatt 2.2%, Dolmino TinyMATH, MIND / PoT 1.8%, Nemotron-CC-Math v1 4+ (replay) 3.0%, FineMath-4+ 3.0%, OpenMathInstruct-2 5.0%, Nemotron-Math v2 2.5%; Web — Dolmino CC high quality 3.0%, Dolmino STEM-heavy crawl 3.0%, Nemotron-CC v2 / v2.1 high q. (replay) 12.6%; QA — Nemotron-CC v2.1 diverse QA 9.0%, Dolmino Nemotron synthetic QA 2.5%, Dolmino Wiki-to-RCQA 1.5%; Instr. — Dolmino FLAN 4.5%, Dolmino Tulu 3 SFT 1.5%.

SFT: Code — OpenCodeInstruct (Ahmad et al., 2025a) 35%, OpenCodeReasoning (Ahmad et al., 2025b) 2%; Math — Nemotron-Math v2 21%, OpenMathInstruct-2 11%; Chat — Nemotron Instruction-Following-Chat v1 24%, Tulu 3 SFT mixture (Lambert et al., 2025) 4%, SmolTalk creative writing 1.5%, Nemotron safety 0.2%; Science — Nemotron-Science v1 1%.

## Sampling and evaluation (Appendix D)
**Covers:** "D. Sampling and Evaluation", "Sampler", Table 6, Tables 7–8, SDE sampler Eqs. 21–22

- Default generative evaluation stated verbatim:

> "Unless stated otherwise, the generative evaluations use 128 steps per block on a linear time grid and the SDE sampler from below with γ = 5, temperature 0.3, top-p 0.9 and self-conditioning guidance ω = 1.5. However, distilled models are sampled with ω = 1."

- Small-scale ablations of Section 4 instead use a 64-step Euler ODE whose timesteps are sampled from the training noise distribution so that inference steps shift with the schedule across scales c, and follow the fitted Gumbel quantiles for the learned schedule.
- Early stopping (ES) stated verbatim:

> "a block stops denoising once the argmax of its readout over all C positions does not change for n = 4 consecutive steps. The block then commits that argmax and the next block starts."

Table 6 — Summary of the sampling configuration:

| FLUNG | Sampler | Time grid | Steps / block | Block C | SC-CFG ω | T / top-p | Block ends |
|---|---|---|---|---|---|---|---|
| Small-scale (Section 4) | ODE | training quantiles | 64 | full sequence | 1 | 1.0 / 0.9 | full grid |
| 1B (Section 4.5) | SDE | linear | 128, 64, 32, 16 | 128 | 1 | 0.3 / 0.9 | full grid |
| 8B base (Section 5) | SDE | linear | 128 | 32 | 1.5 | 0.3 / 0.9 | full grid |
| 8B SFT teacher (Section 5.2) | SDE | linear | 128 | 128 | 1.5 | 0.3 / 0.9 | full grid |
| 8B distilled (Section 5.3) | SDE | linear | 64 or 32 | 128 | 1 (distilled) | 0.3 / 0.9 | full grid or ES |

Tables 7–8 — the chunk headers read "Table 7. Matched 1B models on multiple-choice benchmarks. Tokens 120B" and "Table 8. Pre-trained (base) models at the ∼8B scale on multiple-choice benchmarks"; the extracted table bodies are the following images:

![Table 7 matched 1B multiple-choice benchmarks](images/source-p16-1.png)

![Table 8 pre-trained 8B-scale multiple-choice benchmarks](images/source-p16-2.png)

SDE sampler: each step from grid level t to t′ < t first moves back to a noisier level ts following a = clip(1 − γ(t − t′), 0, 1), ts = 1 − a(1 − t), xts = a xt + √(ts² − a²t²) z, z ∼ N(0, I) (Eq. 21), which preserves the linear-path marginal xts | x0 ∼ N((1 − ts)x0, ts²I) whenever xt | x0 ∼ N((1 − t)x0, t²I). The denoiser predicts x̂0 from (xts, ts), and the state arrives at t′ with fresh noise xt′ = (1 − t′)x̂0 + t′ε′, ε′ ∼ N(0, I) (Eq. 22), except at the last step, which decodes x̂0.

Multiple-choice benchmarks:

> "Since a continuous flow model has no tractable token log-likelihood, we leverage our semi-autoregressive training setup to score multiple-choice options with a chain-rule estimate. For a context w<P and an option wP:P+N, the conditional of each option token wj is read from a forward pass that sees the clean copy of w<j on the training block grid and a C-token block starting at position j held at pure noise (t = 1). Then, log p (wj | w<j) is the log-softmax of the readout at the first position of that block, and the option score is Σ_{j=P}^{P+N−1} log p (wj | w<j)."

- At 1B scale the autoregressive model leads on every task except TruthfulQA, and the flow model trails masked diffusion on all of them; the chunk attributes most of this gap to the likelihood estimate rather than the model.
- Reason: each conditional is read at the first position of a block held at t = 1, asking the model to predict the next token from clean context alone; whereas an autoregressive model is trained on exactly this query at every position, this model sees it only at the first position of the block when the latter is close to pure noise, which rarely happens with the Eq. 11 noise schedule putting about 1% of blocks above t = 0.9.
- Masked diffusion is less affected because its uniform masking rate puts 10% of blocks above t = 0.9, and a masked position is the same mask token at every rate.
- At 8B the model is more competitive with discrete diffusion models despite being trained on a significantly smaller amount of data.

## Post-training: offline RL loss (Appendix E.1)
**Covers:** "E. Post-Training", "E.1. Deriving the Offline RL Loss", Table 9, Eqs. 23–25

- Lead stated verbatim:

> "We obtain Equation 13 from DPO by replacing the intractable log-likelihood of an answer with the log-probability of a single readout of the model (Equation 25). Throughout, the prompt and preceding clean answer blocks are held fixed and omitted from the notation, and reference quantities replace θ with ref."

- DPO loss: given preference pairs (yw, yl) ∼ D and ℓβ(z) = −log σ(βz), DPO (Rafailov et al., 2023) minimizes L_DPO(θ) = E_{(yw,yl)∼D}[−ℓβ(mθ)] with margin mθ from log πθ / πref terms (Eq. 23; symbols garbled in extraction).

Table 9 — DPO data (decontaminated preference pairs): Code and math 453k — function completion unit tests in sandbox 44.5k, function synthesis unit tests in sandbox 239k, grade-school math reference answer 48.6k, competition math reference answer 121k; Chat 748k — general chat LLM judge 495k, safety LLM judge 27.0k, factual QA gold answer abstention-aware 189k, fictitious entity / false premise refusal / correction 27.6k / 9.3k.

One-step log-likelihood proxy:

> "Following d1 (Zhao et al., 2025) and Diffusion-DPO (Wallace et al., 2024), we replace the intractable log-likelihood of an answer by a single-pass training loss at a sampled noise level."

For a C-token block y ∈ V^C with frozen embeddings e(y) ∈ R^{C×de} and categorical readout pθ,t(z | x) = ∏_{l=1}^{C} p^l_{θ,t}(z^l | x) at noise level t ∈ (0, 1], the per-block cross-entropy energy at a forward-noised state (Eq. 6) is:

`Êθ(y; t, ε) = −log pθ,t(y | (1 − t)e(y) + tε), ε ∼ N(0, I). (24)`

- One (t, ε) is drawn per prompt and reused for every energy entering the same loss term — policy and reference model, both answers of a DPO pair or all rollouts of a GRPO group — so the noise of the single draw cancels in their differences.
- At this draw, a block's log-likelihood is approximated by:

`log πθ(y) ≈ −Êθ(y; t, ε) = Σ_{l=1}^{C} log p^l_{θ,t}(y^l | (1 − t)e(y) + tε). (25)`
