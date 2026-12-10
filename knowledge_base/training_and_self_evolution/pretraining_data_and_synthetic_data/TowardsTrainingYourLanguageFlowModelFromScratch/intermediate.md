> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Towards Training Your Language Flow Model from Scratch — Intermediate

## The problem

Image diffusion and flow models succeed because their mean-squared-error objective matches continuous data, where pixels vary smoothly and a Gaussian observation model is a reasonable fit.
Language breaks that assumption because each position draws from a large categorical vocabulary, so predicting a smooth average is the wrong target and the implicit Gaussian model is misspecified for text.
Variational flow matching repairs the mismatch by replacing Gaussian regression with a categorical readout that predicts a distribution over discrete tokens, which lets the sampler keep revising every position until the final step rather than committing early as autoregressive and masked-diffusion models must.
The open question was whether that machinery could grow beyond proofs of concept that optimize unconditional perplexity or narrow tasks like translation and summarization into a general model that answers prompts, follows instructions, reasons through math, and writes code.
Prior language-flow efforts stayed small, borrowed pretrained embeddings or causal initializations, or mixed in auxiliary autoregressive losses, leaving unclear what a from-scratch recipe requires.
This work therefore restricts itself to an open setting trained only on open-source text with no external pretrained weights apart from a standard tokenizer, and asks how to make flow training stable, scalable, and post-trainable for broad capabilities.
The naive transfer from images fails in a specific and instructive way.
With unconstrained learned embeddings and an image-style noise schedule, embedding norms inflate, noisy inputs stay trivially decodable even near pure noise, the cross-entropy training signal collapses, and sampling locks in almost immediately.
The engineering problem is thus to control signal-to-noise geometry, to aim training where the model must actually combine partial evidence with its language prior, to add representation learning that survives that regime, and then to recover sampling speed and instruction-following behavior without reintroducing autoregression.

## Main ideas

1. **Normalized embeddings and the decodability boundary.**
Learned embeddings are kept but length-normalized so the model cannot buy signal-to-noise ratio by growing their norms, and a boundary analysis locates where nearest-vertex decoding stops succeeding from evidence alone and must rely on the prior.
The practical consequence is that a small fixed radius far below the Gaussian typical norm spreads useful learning across noise levels, while the intuitive radius near the typical norm concentrates it in a narrow band near pure noise.
That diagnosis turns an invisible training collapse into a measurable geometric choice.

2. **t-star-aligned noise schedule.**
Training noise is drawn from a logit-normal body centered at the decodability boundary plus thin uniform tails at low and high noise, shifting the body in logit space when the embedding radius changes so training mass follows the boundary.
This fixed schedule outperforms a learned schedule fitted online to per-token loss at the same radius, and both fall well short of the small-radius variant in controlled comparisons.
Tails are kept because they give a small additional gain over the body alone.

3. **Categorical flow setup with Self-Flow.**
Tokens are embedded into a continuous state noised by linear rectified-flow interpolation, denoised by a bidirectional transformer that reads noisy state and noise level and emits per-position logits trained with cross-entropy at every noise level, and generation integrates the posterior-mean velocity backward from noise to data.
Pretraining adds Self-Flow with a second per-position noise level and a cosine feature-alignment loss against an exponential-moving-average teacher seeing the cleaner level, which improves sample quality and lowers generative perplexity in ablations.
The dual timestep alone lowers perplexity without improving sample quality, whereas adding the teacher loss improves both, so the combination is kept.

4. **Distillation to few-step parallel generation.**
The trained flow is distilled into a sampler that jumps directly between timesteps and needs far fewer forward passes than the full model while staying competitive on downstream benchmarks.
Generation proceeds in semi-autoregressive blocks with a stochastic sampler, and early stopping that commits a block once its readout argmax stabilizes for several consecutive steps further raises tokens produced per forward pass while preserving most quality.
The result is parallel generation measured in tokens per forward pass rather than one token per pass.

5. **Energy-based DPO and online RL.**
Because flow models lack a tractable answer log-likelihood, offline preference optimization and online policy optimization replace it with a single-readout cross-entropy energy at a sampled noise level, sharing the same noise draw across policy, reference, and candidate answers so noise cancels in differences and summing over blocks conditioned on clean preceding context above a noise floor.
Preference pairs and rollout rewards cover code unit tests, math correctness, chat quality, factual abstention, fictitious-entity refusal, false-premise correction, and instruction following, first training two preference models whose weights are averaged
and then running online reinforcement learning with calibrated rewards
for abstaining or correcting rather than guessing.

## How it works

Training starts from clean token sequences mapped through a learned normalized embedding table
into a continuous state, one vector per position.
Each state is noised by linear interpolation toward Gaussian noise,
and a bidirectional diffusion transformer reads the noised state together with the noise level
and predicts a categorical distribution per position.
The loss is cross-entropy against the true tokens at whatever noise level was sampled,
so the model learns to fuse weak evidence with context at high noise
and to sharpen precise predictions at low noise.
Self-conditioning feeds the previous readout back as additional context on a fraction of training steps,
which stabilizes iterative refinement at inference time.
Self-Flow regularizes this further by asking features to stay predictive across paired noise levels,
aligning student features partway through the network
against a slowly updated teacher that sees the cleaner of the two levels.
Sampling inverts the learned denoising process.
Starting from pure noise, the model reads out its current best guess over tokens,
forms the expected clean embedding under that distribution,
computes the implied velocity pointing from noise toward data,
and steps backward along the probability-flow path.
Because the observation model is categorical rather than Gaussian,
no position is frozen until the end:
the readout at every step can still change any token,
unlike left-to-right decoding or masked unmasking.
In practice generation runs block by block over the sequence,
denoising one block while conditioning on clean earlier blocks,
with stochastic re-noising between steps and early exit once the block readout stops changing.
That block structure also matches training, which packs each document twice
as a clean copy for context and a noisy copy for supervision,
at roughly twice the token processing per supervised token compared with autoregression.
Post-training reuses the same machinery without requiring likelihoods.
For each prompt the method draws one noise pattern, corrupts each candidate answer block with it,
reads the cross-entropy energy of the model on that single noisy view,
and treats lower energy as higher likelihood.
Using the identical draw for the preferred and dispreferred answers,
or for all rollouts in a group, cancels sampling noise from the comparison,
and summing block energies conditioned on clean prior blocks gives a sequence-level score.
Preference learning pushes the preferred answer to lower energy relative to a frozen reference,
and online learning turns rollout rewards into advantages that weight the same energy gradients,
with extra anchors that keep factual abstention and premise correction from collapsing into blanket refusal.

## Evidence

Small-scale ablations show why geometry control matters.
With unconstrained embeddings under an image-style schedule,
squared embedding norms grow by a factor of about eight relative to their fixed normalized value,
token recovery at near-pure noise rises to about seven tenths
compared with about four hundredths under the small-radius schedule,
and cross-entropy falls from roughly seven and six tenths to roughly six tenths
compared with a healthy sustained loss, leaving little gradient over most of the noise range.
Sampling reflects the same pathology:
argmax flips concentrate above about eighty-five hundredths of the noise range
and are essentially zero below it,
versus broadly distributed revision under the fixed recipe,
meaning the model commits prematurely when signal-to-noise is inflated.
The boundary analysis predicts where that informative regime should be.
The standard radius near the Gaussian typical norm places the decodability boundary
at about eighty-five hundredths of the noise range,
versus about nineteen hundredths for the small-radius setting,
leaving only a narrow band of capacity-hungry training signal near pure noise in the former case
and spreading useful learning across levels in the latter.
Consistent with that picture, token recovery at high noise stays near chance throughout training
under the small-radius schedule
instead of climbing toward seven tenths as in the failure case,
and the fixed boundary-aligned schedule scores above the learned schedule at the same standard radius
while both fall well short of the small-radius variant on sample quality.
Adding the Self-Flow teacher loss on top of the dual timestep improves sample quality
while lowering generative perplexity further,
versus the dual timestep alone which lowers perplexity without improving sample quality,
so the full combination was kept for pretraining.
At matched scale with identical data, tokenizer, and budget,
the flow model retains quality under parallel decoding far better
than masked and uniform-noise discrete diffusion, whose quality degrades as parallelism increases.
Multiple-choice gaps at that scale owe much to scoring rather than modeling:
the flow likelihood estimate queries the near-clean regime in only about one percent of blocks
under the new schedule compared with about ten percent for uniform masking,
so the model is asked for a clean-context prediction it rarely saw in training.
The full model trained on roughly one trillion open-source tokens
matches or exceeds prior open-source discrete-diffusion baselines
across math, code, and instruction following,
performing on par with comparable diffusion models on chat
while trailing stronger post-trained variants on some math and chat measures,
and it tolerates aggressive parallel decoding where the concurrent warm-started model degrades sharply.
Distillation and post-training preserve those gains while cutting cost and fixing behavior.
The distilled sampler needs up to about thirteen times fewer forward passes than the full model
while remaining competitive on downstream benchmarks,
generating about two tokens per forward pass at many steps per block
compared with about four at fewer steps,
and early stopping raises this further to about five
and then about six and one half tokens per forward pass
compared with the non-early-stopped settings while preserving most quality.
Online reinforcement learning raises the code and math mean from about fifty and eight tenths
to about fifty-six and eight tenths compared with the pre-RL checkpoint
and instruction following from about sixty-eight and six tenths to about seventy-seven and one tenth,
while improving both chat scores.
The largest gains are factual:
wrong short-answer responses fall from about ninety-seven percent to about thirty-four percent
compared with guessing,
fabrications about fictitious entities fall from about one hundred percent to about ten percent,
wrong open-domain answers fall from about eighty-five percent to about eighteen percent
while preserving most correct answers,
and nearly all false premises are corrected rather than accepted.
Despite this, the model still trails compute-heavy autoregressive references
trained on several times more tokens on most benchmarks by a clear gap,
underscoring viable general-purpose flow modeling without parity at the frontier.

## How to apply it

If you train a continuous language model from scratch, normalize the embedding table
and treat its radius as a first-class hyperparameter rather than inheriting the image default.
Pick a small fixed radius, compute where decodability breaks down for your vocabulary size and dimension,
and center the training-noise body there with small uniform tails
so capacity goes to fusing evidence with prior rather than memorizing leaked answers.
Monitor token recovery at high noise as a leak detector:
if near-pure-noise inputs become decodable,
norms or schedule rather than model size are the likely culprit.
Keep the categorical cross-entropy at every noise level,
use bidirectional conditioning with self-conditioning,
and add the paired-noise teacher loss if sample quality matters more than raw perplexity.
Generate in blocks with a stochastic sampler,
measure tokens per forward pass against quality as you reduce steps per block,
and stop a block early once its readout stabilizes.
For preference tuning and reinforcement learning,
score answers with the single-draw noisy energy summed over blocks conditioned on clean context,
share noise draws within each comparison so noise cancels,
keep noise floors above the decodable regime,
and reward abstention and premise correction explicitly
so factuality improves through calibration rather than silence.
Expect strong parallelism tolerance and competitive diffusion-baseline quality at moderate token budgets,
but budget substantially more data and post-training
if the target is parity with the strongest autoregressive systems.
