# **Self-flow.** We also adopt Self-Flow (Chefer

**Self-flow.** We also adopt Self-Flow (Chefer et al., 2026) with
its default hyperparameters: each position takes a second
noise level with probability 0 _._ 25 (the _dual_ _timestep_ ), and
a cosine loss with weight 0 _._ 8 aligns the student’s features
after 30% of the blocks with those of an EMA teacher after
70% of the blocks, with the teacher only seeing the input at
the cleaner level. As shown in Figure 4c, the dual timestep
lowers gen-PPL without improving MAUVE. Adding the
teacher loss improved MAUVE while lowering gen-PPL
further, so we decided to keep it for pre-training.

- _−_ 1 _/_ 2
_._

1
_t_ _[⋆]_ = _r_ _[⋆]_ =
1 + _r_ _[⋆]_ _/c_ _[,]_

   �2 ln _|V|_ 1 _−_ [2 ln] _[ |V|]_
_de_

(10)
_Equivalently, decoding succeeds exactly when the log-SNR_
_λt_ = 2 ln�(1 _−_ _t_ ) _c/t_ - _exceeds_ _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_ _,_ _a_ _threshold_

_λt_ = 2 ln�(1 _−_ _t_ ) _c/t_ - _exceeds_ _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_ _,_ _a_ _threshold_

_that does not depend on c._

�(1 _−_ _t_ ) _c/t_

We refer to Appendix B for the proof. Note that _de_ barely
moves _t_ _[⋆]_ . Therefore, the same scale applies to a wide range
of embedding dimensions. As shown in Figure 3a, for our
setup, the intuitive choice _c_ = _[√]_ _de_ places the boundary at
_t_ _[⋆]_ _≈_ 0 _._ 85, whereas _c_ = 1 _._ 2 places it at _t_ _[⋆]_ _≈_ 0 _._ 19. Figure 3b
verifies the prediction by decoding noisy embeddings to
their nearest vertex. For both scales, recovery collapses
within a narrow band around _t_ _[⋆]_, both for random unit rows
and the learned ones (Appendix B). Thus, similarly to the
unconstrained case, _c_ = _[√]_ _de_ only leaves a narrow band of
informative training signal concentrated in [ _t_ _[⋆]_ _,_ 1].

5

**Towards Training Your Language Flow Model from Scratch**

FLUNG (ours) MDM UDM AR

Average

HumanEval

GSM8K

16 32 64 128

30

20

10

0

IFEval

16 32 64 128

60

40

20

0

MATH

16 32 64 128

MBPP

16 32 64 128

30

15

0

HumanEval+

16 32 64 128

30

20

10

0

MBPP+

16 32 64 128

45

30

15

0

30

15

0

![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

16 32 64 128 16
max steps / block (fast → slow)

30

15

0

16 32 64 128

30

15

0

![](../images/source-p6-3.png)

![](../images/source-p6-4.png)

![](../images/source-p6-5.png)

![](../images/source-p6-6.png)

![](../images/source-p6-7.png)

![](../images/source-p6-8.png)

_Figure 5._ **Parallel decoding with matched training** shows that FLUNG is more robust to parallel decoding than discrete diffusion

models and tends to better hold its generative quality at lower step budgets.

_Table 1._ **Pre-trained** models on generative benchmarks. Super
scripts give the number of shots.

**4.4. Semi-AR Training with a Variable First Block**

To use FLUNG as a language model, with prompts, answers
of arbitrary length and a natural stopping behavior, we adopt
semi-autoregressive generation as in block diffusion (Arriola
et al., 2025) where sequences are generated in blocks of _C_
tokens. As in block diffusion, we train on a clean and a
noisy copy of each document with block-causal attention,
draw one noise level per block and supervise only the noisy
copy. We add one twist to align training with sampling.
Specifically, the first block holds _r_ _∼U{_ 1 _, . . ., C}_ tokens,
so that a prompt of any length ends on a block boundary
seen in training.

**4.5. Matched Comparison at 1B Scale**

To fairly compare flow matching with discrete diffusion, we
considered four different models at 1B scale. Specifically,
we trained an autoregressive Llama-3-style model (AR), a
masked diffusion model (MDM) with LLaDA’s objective,
the same model with uniform-noise corruption (UDM), and
the VFM trained with our recipe of Section 4. All four
share a transformer with 24 blocks of width 1 _,_ 536 and 24
heads and are pre-trained on 100B tokens, mid-trained on
20B tokens and fine-tuned on the same data. The diffusion models use block size 32 during pre- and mid-training
and 128 during SFT. We sample the discrete variants with
confidence-threshold decoding (Wu et al., 2026) at _τ_ = 0 _._ 9
and VFM according to Table 6.

As shown in Figure 5, the autoregressive model is clearly
ahead of every diffusion model on all seven tasks. With one
token per step, the VFM and MDM are on par on average
(23 _._ 3 and 24 _._ 1). However, the picture changes under aggres

sive parallel decoding, the main motivation for diffusion
language models. As the step budget shrinks, FLUNG loses
far less quality than MDM while remaining well ahead of
UDM. Specifically, at four tokens per step it leads on five of
the seven tasks, and at eight tokens per step on all seven.

**5. Scaling Up**

**5.1. Pre-Training and Mid-Training**

We scale FLUNG to 8B parameters and train with blocks of
_C_ = 32 tokens for 500k steps on about 0 _._ 82T tokens, with
sequences of up to 2048 tokens. We then increase the sequence length to 5120 tokens and continue training for 200B
tokens on a mid-training mix built mostly from the Dolmino
collection (Allen Institute for AI, 2025) with a small replay
of the pre-training data. We refer to Appendix C for the data
mixtures and all training settings.

**Evaluation.** We primarily evaluate FLUNG on generative
tasks and sample it according to Table 6. As shown in Table 1, FLUNG outperforms LLaDA on GSM8K and MATH
and matches Dream on MATH, although Dream is initialized from Qwen2.5 pre-trained on 18T tokens (Ye et al.,
2025). On code, FLUNG leads LLaDA on HumanEval but
trails it on MBPP. Additional evaluations on multiple-choice
tasks can be found in Appendix D.

**5.2. Supervised Fine-Tuning**

We fine-tune FLUNG starting from the mid-trained checkpoint on chat-formatted data covering code, math, general
instruction following and science on 4 _._ 7B tokens. From
here on, we use a bigger block size of _C_ = 128 tokens.
Similarly to pre-training, we follow the semi-AR paradigm
and only duplicate the completion while keeping a variable
first block. We refer to Appendix C for more details about
our data mix and hyperparameter choices.

**5.3. Distillation**

**Guidance distillation.** The SFT teacher needs 256 forward
passes per 128-token block since it uses self-conditioning
guidance during sampling. Therefore, we teach a student

6

![](../images/source-p6-9.png)

**Towards Training Your Language Flow Model from Scratch**

SFT teacher, 128 steps guidance-distilled, 128 steps flow map, 64 steps flow map, 32 steps flow map, 16 steps

GSM8K [4] MATH [0] HumanEval [0] MBPP [4]

GSM8K [4]

MATH [0]

HumanEval [0]

82.3

81.8

1

2

4

55.1

1

2

1

47.6

2

8

4

4

8

0.5

43.3

0.5

8

54.8

0.5

~tok/fwd 0.5 1 2 4 8

0.5

1

2

4

_Figure 6._ Distillation of the SFT model. Bars are means over three sampling seeds and tok/fwd denotes the number of generated tokens

per forward pass. Superscripts give the number of shots.

to reproduce its teacher’s self-conditioned prediction in a
single forward pass in order to halve the cost per step. By
default, the teacher uses 128 denoising steps per block with
guidance scale _ω_ = 1 _._ 5. As seen in Figure 6, the guidancedistilled model matches its teacher within seed noise on all
four math and code benchmarks.

**Flow-map** **distillation.** Subsequently, we follow flowmap distillation (Roos et al., 2026; Potaptchik et al., 2026)
and train a second student initialized from the guidancedistilled model to jump directly between distant nodes of
the teacher’s 128-step trajectory. Specifically, we cache
the teacher’s sampling trajectory and train the student with
a KL divergence to the teacher’s prediction. For grid
nodes _ti_ _>_ _tj_ of the cached trajectory ( _xtk_ ) _k_, the student
_fθ_ ( _·_ ; _ti_ _→_ _tj_ ) is additionally conditioned on the target time
and jumps from _xti_ to _tj_ . Therefore, we minimize

anchor on the chosen answer, resulting in the following loss:

_L_ DPO = _−_ log _σ_

- _β_ [ _δθ_ ( _yw_ ) _−_ _δθ_ ( _yl_ )]� + _λ Eθ_ ( _yw_ ) _,_ (13)

where _δθ_ ( _y_ ) = _E_ ref ( _y_ ) _−_ _Eθ_ ( _y_ ) is the energy margin over
the reference, _β_ scales the preference margin, and the second
term with weight _λ_ anchors the cross-entropy of the chosen
answer. We found the anchor loss necessary in order to
stabilize DPO and avoid the likelihood displacement failure
(Razin et al., 2025). As shown in Figure 7, offline RL raises
the mean of seven code and math benchmarks from 41.4
to 50.8 while improving the instruction following and chat
capabilities of our model. We refer to Appendix E for more
details about our loss derivation and overall setup.

**Stage** **2** **(GRPO).** Although DPO improves performance
substantially, it suffers from the known limitations of offline
RL. As the policy drifts away from the reference during
training, the collected pairs no longer reflect the answers the
policy generates. Reaching the best performance with DPO
alone would require expensive rounds of resampling the
pairs and rerunning DPO. Instead, we add a second, online
stage that samples new rollouts from the policy after each
gradient step. In our experiments, this online stage improves
performance substantially beyond the offline stage as shown
in Figure 7.

Specifically, at each step, we sample a group of rollouts
per prompt and score each with a reward from unit tests,
reference answers, constraint checkers, or an LLM judge.
Since a flow model has no tractable log-likelihood, we
use the negative energy of Equation 27 as its proxy, i.e.,
log _πθ_ ( _y_ ) _≈−Eθ_ ( _y_ ). This results in the following loss:

- [�]
_,_ (12)

�� _plθ,i→j_

_L_ FM = E _i<j_

��

_l_

- _p_ ¯ _[l]_

KL

_j−_ 1

where _p_ _[l]_

_[l]_ _θ,i→j_ [=] _[p][l]_

where _p_ _[l]_ _θ,i→j_ [=] _[p][l]_ _θ_ [(] _[·]_ _[|]_ _[x][t]_ _i_ [;] _[ t][i]_ _[→]_ _[t][j]_ [)][ is the student’s jump]

and _p_ ¯ _j_ _[l]_ _−_ 1 [=] _[p][l]_ _θ_ ¯ [(] _[·]_ _[|]_ _[x]_ _tj−_ 1 _[, t]_ _j−_ 1 [)][ the teacher’s prediction at]

its last step into _tj_ . As seen in Figure 6, the distilled model
keeps most of the full model’s quality at 64 steps and trades
more quality for speed with fewer steps.

_j_ _[l]_ _−_ 1 [=] _[p][l]_

**5.4. Reinforcement Learning**

We split the RL post-training of our distilled model into
two stages. The first trains with DPO on preference pairs
and secures the easy gains. The second applies GRPO-style
online policy optimization across a mix of environments
and further improves performance on the difficult cases.

**Stage 1 (DPO).** For each prompt, we mine a chosen answer
_yw_ and a rejected answer _yl_ from the model’s own samples,
scored by unit tests, a reference answer or an LLM judge.
Then, we train offline similarly to Diffusion-DPO (Wallace et al., 2024), which replaces the log-likelihood ratio
between policy and reference with a difference of their training losses. Contrary to Diffusion-DPO, our model is trained
with the cross-entropy of Equation 6 rather than a denoising
regression. Specifically, we replace the squared error of
Diffusion-DPO by the energy of Equation 27, and add an

where _Ai_ is the advantage of the _i_ -th rollout, _N_ is the number of rollouts, and the second term with weight _η_ and
_k_ ( _d_ ) = _e_ _[d]_ _−_ _d −_ 1 penalizes the energy drift from the reference. In fact, this can be thought of as the one-step estimate
of d1 (Zhao et al., 2025) adapted to a flow model. In our
preliminary experiments, this was more stable and easier
to tune than Flow-GRPO (Liu et al., 2025), which uses the
per-step likelihood of an equivalent SDE sampler. We refer
the reader to Appendix E.3 for the derivation of our loss,
environment details, and filtering pipeline.

_L_ GRPO = [1]

_N_

_i_

- [�]
_,_ (14)

_Ai Eθ_ ( _yi_ ) + _η k_

 - - [�]

_−_ _δθ_ ( _yi_ ) _,_ (14)

7

**Towards Training Your Language Flow Model from Scratch**

Distilled (before RL) After offline RL (DPO) After online RL (final)

Fictitious entity
fabricated (%) ↓

100 100

SimpleQA
wrong (%) ↓

97.0 97.4

Code / math
mean (%) ↑

IFEval
(%) ↑
