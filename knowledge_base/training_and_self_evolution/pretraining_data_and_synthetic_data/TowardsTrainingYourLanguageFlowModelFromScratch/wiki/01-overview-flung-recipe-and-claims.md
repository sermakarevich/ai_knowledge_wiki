[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview: FLUNG Recipe and Claims
**In one sentence:** The chunk gives a scalable recipe for training language flow models from scratch geared to the discrete nature of language, and uses it to train FLUNG 8B with variational flow matching on roughly 1T open-source text tokens that stays competitive with open-source discrete diffusion baselines while holding quality under aggressive parallel decoding and distilling to up to 13× fewer forward passes.
## Key points
- Trains FLUNG 8B with variational flow matching on roughly 1T text tokens and on open-source data only.
- In a controlled 1B-scale comparison with identical data, tokenizer and training budget, the flow model keeps quality under parallel decoding far better than discrete diffusion.
- The 8B model is reported as competitive with open-source discrete diffusion baselines on mathematical reasoning, code generation and instruction following while preserving quality under aggressive parallel decoding.
- Distillation reaches speed-ups of up to 13× compared to the full model, needing 13× fewer forward passes while remaining competitive on downstream benchmarks.
- Replaces the Gaussian/MSE observation model with a categorical one: VFM recasts the regression target as a distribution over discrete outcomes, and unlike autoregressive and masked discrete diffusion models it can keep revising every token until the final sampling step.
- Explains why an image-flow recipe fails for language and gives an alternative centered on the decodability boundary t_[*] as a function of embedding radius c, pairing a small fixed radius well below sqrt(d_e) with a t_[*]-aligned noise schedule.
- Restricts itself to an open setting with no external pre-trained models for initialization, using only a standard pre-trained Qwen3 BPE tokenizer.
---
## Abstract and headline result
**Covers:** Title; Abstract; Figure 1 (benchmarks vs tokens per forward pass)

Verbatim aim and setup:

> "We give a scalable recipe for training language flow models from scratch, geared toward the discrete nature of language and guided by an analysis of the noise level at which a token becomes decodable from its noisy embedding."
> "With this recipe, we train FLUNG 8B with variational flow matching on roughly 1T text tokens and on opensource data only."
> "The aim of this work is to take language flow beyond the proof-of-concept stage and demonstrate that it is a viable option for generalpurpose language modeling."

Exact headline numbers from the chunk:

- Scale: FLUNG 8B, roughly 1T text tokens, open-source data only.
- Controlled comparison: 1B scale, identical data, tokenizer and training budget; flow model keeps quality under parallel decoding far better than discrete diffusion.
- Downstream: competitive with open-source discrete diffusion baselines in mathematical reasoning, code generation and instruction following, while preserving quality under aggressive parallel decoding.
- Distillation: speed-ups of up to 13× compared to the full model.

Figure 1 as captioned in the chunk:

> "FLUNG is competitive with open-source discrete diffusion models of its size while generating more tokens per network forward pass. However, it still trails strong autoregressive models such as OLMo 3 7B on most benchmarks. ES denotes early stopping."

The figure's x-axis is "tokens per forward pass (slow → fast)" and the named comparison points visible in the chunk text are Sigma 8B, LLaMA3 8B, LLaDA 8B, LLaDA 1.5 8B, iLLaDA 8B-thinking, Dream 7B, d1-LLaDA 8B, STP 8B, and OLMo 3 7B (AR reference).

![Figure 1 panel 1](images/source-p2-1.png)
![Figure 1 panel 2](images/source-p2-2.png)
![Figure 1 panel 3](images/source-p2-3.png)
![Figure 1 panel 4](images/source-p2-4.png)
![Figure 1 panel 5](images/source-p2-5.png)
![Figure 1 panel 6](images/source-p2-6.png)
![Figure 1 panel 7](images/source-p2-7.png)
![Figure 1 panel 8](images/source-p2-8.png)

## Introduction: why flow/VFM for language
**Covers:** 1. Introduction (diffusion/flow background; Gaussian mismatch; VFM; scaling gap)

Canonical background given in the chunk:

- Diffusion and flow-based models have become the de facto standard for visual generative modeling, with a canonical mean-squared error (MSE) training objective that implicitly imposes a Gaussian observation model.
- That Gaussian assumption matches continuous manifolds such as images, audio or video but is misspecified for discrete data drawn from a categorical distribution.
- Variational flow matching (VFM) replaced the Gaussian observation model with a categorical one, recasting the regression target as a distribution over discrete outcomes.

Quoted mechanism advantage:

> "Unlike autoregressive and masked discrete diffusion models, which commit irrevocably to emitted tokens, a VFM model can continue revising _every_ token in the sequence up until the final sampling step."
> "Thus, it inherits the distillation machinery of continuous flows, enabling significant sampling speed-ups."

Quoted scaling gap:

> "Existing approaches have largely served as proofs of concept rather than general-purpose language models, in part because the training ingredients, optimization dynamics, and sampling behavior of this new model class are still poorly understood."
> "Current works typically optimize for unconditional generative perplexity and evaluate on narrow downstream tasks such as translation or summarization."
> "Thus, it remains unclear whether language flow models can provide the broad capabilities we expect from a modern language model, i.e., answering prompts, following instructions, reasoning through math problems and writing code."

## Goal, open setting and contributions
**Covers:** 1. Introduction (goal, open setting, contributions 1–5)

Quoted goal and constraint:

> "The main goal of this work is to investigate whether and how language flow models can achieve such capabilities."
> "Concretely, we show how to train flow models from the ground up on natural language, and we deliberately restrict ourselves to an open setting."
> "Specifically, we train exclusively on open-source data and rely on _no_ external pre-trained models, such as pre-trained embedding weights, language encoders or causal models for initialization."

Footnote constraint preserved verbatim:

> "We only use a standard pre-trained Qwen3 BPE tokenizer."

Five contributions as stated in the chunk:

1. Explains why a recipe carried over from image flow fails for language and gives a scalable alternative geared toward the discrete nature of language; characterizes the decodability boundary t_[*] as a function of embedding radius c and shows that pairing a small fixed radius well below sqrt(d_e) with a t_[*]-aligned noise schedule substantially improves sample quality.
2. Distills the model into a sampler that needs 13× fewer forward passes than the full model while still remaining competitive on all downstream benchmarks.
3. Post-trains the distilled model with offline RL (DPO) followed by online RL and uses the flow map's cross-entropy energy as a proxy for its log-likelihood.
4. Trains FLUNG, an 8B model (excluding the embedding and LM-head layers), from scratch on 1T open-source tokens; it matches open-source discrete diffusion models across math, code, and instruction following while retaining quality under aggressive parallel decoding.
5. In a controlled comparison at 1B scale with identical data and training budget, shows that FLUNG keeps its quality under parallel decoding far better than masked and uniform-noise discrete diffusion.

## Related work context given in this chunk
**Covers:** 2. Related Work (continuous diffusion; normalized embeddings; RL; discrete diffusion and autoregressive models)

Continuous diffusion for language:

- Lineage goes back to Diffusion-LM, CDCD and Plaid, with later work revisiting the diffusion space from contextual embeddings over smoothed embeddings to bits of the token ID or beliefs on the simplex.
- LangFlow proposed a learnable Gumbel noise schedule and trained with self-conditioning, while RePlaid showed continuous diffusion scales competitively with discrete diffusion.
- Continuous diffusion can be distilled into flow maps which learn to jump directly between timesteps.
- Sigma scaled continuous diffusion over learned token embeddings to 8B but warm-started from a pre-trained autoregressive model, trained with an auxiliary autoregressive loss, and used an MSE diffusion loss prone to collapsing token embeddings; it observed collapse to a few effective dimensions and countered it with a uniformity regularizer.
- By contrast, the chunk states FLUNG has a simpler objective and is trained from scratch with a cross-entropy loss at every noise level, the natural choice for categorical data; prior models trained from scratch remained small and larger ones such as TESS 2 were adapted from autoregressive models.

Normalized embeddings:

- Length normalization, unit-sphere processes and related variants are common, but the chunk states normalization alone is not enough and finds that under Gaussian noise the radius of the embeddings sets how hard denoising is and is thus a critical hyperparameter.

Reinforcement learning for diffusion models:

- Diffusion models lack a tractable log-likelihood for preference optimization and policy-gradient methods such as GRPO, so masked-diffusion methods use proxies or variational estimates (d1 per-token log-probabilities from one forward pass with a randomly masked prompt; LLaDA 1.5 ELBO variance reduction; wd1 avoiding likelihood ratios; SPG combining bounds by advantage sign).
- For continuous modalities, Diffusion-DPO uses the denoising loss as a likelihood proxy and Flow-GRPO turns the sampler into an SDE with tractable Gaussian-step likelihoods.
- The chunk follows d1 and estimates the log-likelihood of an answer from a single readout of the model for both offline and online RL, stating that computing a masking ELBO for a language flow model is somewhat out of distribution and that the categorical readout in one pass proved more stable than per-step SDE likelihoods.

Discrete diffusion and autoregressive models:

- Autoregressive models remain the reference for general-purpose language modeling with the limitation of generating one token at a time.
- Discrete diffusion generates multiple tokens in parallel by corrupting tokens via masking with a dedicated mask token or replacing them with a random vocabulary token; LLaDA and Dream scaled masked diffusion to 7B–8B, block diffusion denoised blocks semi-autoregressively, and Fast-dLLM committed every sufficiently confident position at each step.
- The chunk states its language flow model keeps the block structure but uses a continuous noise spectrum instead and is less sensitive to more aggressive parallel decoding than the discrete case.

## Background setup fragment
**Covers:** 3. Background: VFM for Language Modeling — Setup (opening line only; chunk truncates here)

The chunk begins the setup as:

> "Setup. We embed tokens _w_ = (_w_[1], ..., _w_[L]_) ... where _V_ = {1, ..., |V|} denotes the vocabulary, into a continuous..."

No further background equations, tables or claims are present in this chunk; the text ends mid-sentence at that embedding definition.
