# our vocabulary size. Setting (1 _−_

our vocabulary size. Setting (1 _−_ _t_ ) _c_ = �2 ln _|V|_ - _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de_ and writing _r_ = (1 _−_ _t_ ) _c/t_ for the signal-to-noise

our vocabulary size. Setting (1 _−_ _t_ ) _c_ = �2 ln _|V|_ - _t_ [2] + (1 _−_ _t_ ) [2] _c_ [2] _/de_ and writing _r_ = (1 _−_ _t_ ) _c/t_ for the signal-to-noise

ratio gives

~~�~~ 2 ln _|V|_ 1 _−_ [2 ln] _[ |V|]_
_de_

- _−_ 1 _/_ 2
_._ (19)

_r_ [2] = 2 ln _|V|_

Solving (1 _−_ _t_ ) _c/t_ = _r_ _[⋆]_ for _t_ yields

1 + _[r]_ [2]

_de_

= _⇒_ _r_ _[⋆]_ =

1 _−_ [2 ln] _[ |V|]_
_de_

- _−_ 1 _/_ 2
_,_ (20)

1 1
_t_ _[⋆]_ = _B_ =
1 + _r_ _[⋆]_ _/c_ [=] 1 + _B_ _[,]_

�2 ln _|V|_

_c_

which is Equation 10. For _t < t_ _[⋆]_ the true token wins the readout from the evidence alone. However, for _t > t_ _[⋆]_ a random
competitor typically outscores it, and the language prior must supply the answer. Equivalently, the boundary is a critical
log-SNR _λ_ _[⋆]_ = 2 ln _r_ _[⋆]_, independent of _c_, which is the horizontal line in Figure 3a.

We validate the boundary empirically in Figure 3b, without the denoiser. Specifically, we sample 8 _,_ 192 tokens from held-out
FineWeb-Edu text, noise each embedding _x_ 0 = _c uv_ _[⋆]_ independently to _xt_ at different levels of _t_, and decode it by the
nearest vertex. For encoding the tokens, we used both the learned embedding tables of the _c_ = 1 _._ 2 and _c_ = _[√]_ _de_ runs and,
as a control, random unit rows as at initialization. For both scales and both tables, recovery collapses within a narrow band
around the predicted _t_ _[⋆]_ .

**C. Training**

All stages use AdamW with _β_ = (0 _._ 9 _,_ 0 _._ 95), weight decay 0 _._ 1 and gradient clipping at 1 _._ 0. Table 3 lists the settings that
differ between stages.

**Data.** We exclusively rely on open-source data for all training stages of our models. Specifically, the small-scale models of
Section 4 train on FineWeb-Edu (Penedo et al., 2024). The 8B model uses a mixture of datasets as depicted in Table 4 and
Table 5. It is worth noting that we decontaminated the math and code training data against the test sets of GSM8K, MATH,
HumanEval, and MBPP with 13-gram overlap. Specifically, math rows are dropped when their problem contains at least
50% of the 13-grams of a test problem, whereas code rows are dropped when they share any 13-gram with a benchmark
prompt or solution.

14

**Towards Training Your Language Flow Model from Scratch**

_Table 4._ **Pre-training data mixture** of FLUNG 8B.

**Pre-training (** _≈_ 0 _._ 82 **T tokens)**
Web Nemotron-CC v2, high quality (NVIDIA, 2025a) 36%
Nemotron-CC v2, high-quality synthetic 10%
Nemotron-CC v2, diverse QA 8%
Nemotron-CC v2.1, high quality (NVIDIA, 2025c) 6%
FinePDFs-Edu, English (Hugging Face, 2025) 3%
Code Nemotron-Pretraining-Code v1, synthetic (NVIDIA, 2025a) 15%
Nemotron-Pretraining-Code v2, synthetic (NVIDIA, 2025c) 6%
Nemotron-CC-Code v1 (NVIDIA, 2025c) 3%
Stack-Edu (Ben Allal et al., 2025), from Dolmino 1%
Math Nemotron-CC-Math v1, 4+ (NVIDIA, 2025a) 9%
FineMath-4+ (Ben Allal et al., 2025) 2%
OpenMathInstruct-2 (Toshniwal et al., 2025) 1%

_Table 5._ **Mid-training and SFT data mixtures** of FLUNG 8B. Dolmino sources are from the Dolma 3 Dolmino mix (Allen Institute for
AI, 2025).

**Mid-training (** 200 **B tokens)**
Code Dolmino Stack-Edu, Python 2 _._ 5%
Dolmino Stack-Edu 5 _._ 5%
Dolmino CraneCode 9 _._ 0%
Nemotron-Pretraining-Code v1 (replay) (NVIDIA, 2025a) 11 _._ 4%
Math Dolmino Math 11 _._ 5%
Dolmino CraneMath 5 _._ 0%
Dolmino MegaMatt 2 _._ 2%
Dolmino TinyMATH, MIND / PoT 1 _._ 8%
Nemotron-CC-Math v1, 4+ (replay) (NVIDIA, 2025a) 3 _._ 0%
FineMath-4+ (Ben Allal et al., 2025) 3 _._ 0%
OpenMathInstruct-2 (Toshniwal et al., 2025) 5 _._ 0%
Nemotron-Math v2 (NVIDIA, 2025b) 2 _._ 5%
Web Dolmino CC, high quality 3 _._ 0%
Dolmino STEM-heavy crawl 3 _._ 0%
Nemotron-CC v2 / v2.1, high q. (replay) (NVIDIA, 2025a;c) 12 _._ 6%
QA Nemotron-CC v2.1, diverse QA (NVIDIA, 2025c) 9 _._ 0%
Dolmino Nemotron synthetic QA 2 _._ 5%
Dolmino Wiki-to-RCQA 1 _._ 5%
Instr. Dolmino FLAN 4 _._ 5%
Dolmino T¨ulu 3 SFT 1 _._ 5%

**D. Sampling and Evaluation**

**SFT**
Code OpenCodeInstruct (Ahmad et al., 2025a) 35%
OpenCodeReasoning (Ahmad et al., 2025b) 2%
Math Nemotron-Math v2 (NVIDIA, 2025b) 21%
OpenMathInstruct-2 (Toshniwal et al., 2025) 11%
Chat Nemotron Instruction-Following-Chat v1 (NVIDIA, 2025b) 24%
T¨ulu 3 SFT mixture (Lambert et al., 2025) 4%
SmolTalk creative writing (Ben Allal et al., 2025) 1 _._ 5%
Nemotron safety (NVIDIA, 2025b) 0 _._ 2%
Science Nemotron-Science v1 (NVIDIA, 2025b) 1%

**Sampler.** Unless stated otherwise, the generative evaluations use 128 steps per block on a linear time grid and the SDE
sampler from below with _γ_ = 5, temperature 0 _._ 3, top- _p_ 0 _._ 9 and self-conditioning guidance _ω_ = 1 _._ 5. However, distilled
models are sampled with _ω_ = 1. For the small-scale ablations of Section 4, we instead use a 64-step Euler ODE whose
timesteps are sampled from the training noise distribution so that the inference steps shift with the schedule across scales _c_,
and follow the fitted Gumbel quantiles for the learned schedule.

We also introduce the idea of early stopping (ES) to further reduce the number of denoising steps. In a nutshell, a block
stops denoising once the argmax of its readout over all _C_ positions does not change for _n_ = 4 consecutive steps. The block
then commits that argmax and the next block starts. We summarize the sampling configuration of every model in Table 6.

_Table 6._ **Summary of the sampling configuration** for every model in the paper. ES stands for early stopping.

**FLUNG** **Sampler** **Time grid** **Steps / block** **Block** _C_ **SC-CFG** _ω_ _T_ **/ top-** _p_ **Block ends**
Small-scale (Section 4) ODE training quantiles 64 full sequence 1 1 _._ 0 / 0 _._ 9 full grid
1B (Section 4.5) SDE linear 128, 64, 32, 16 128 1 0 _._ 3 / 0 _._ 9 full grid
8B base (Section 5) SDE linear 128 32 1 _._ 5 0 _._ 3 / 0 _._ 9 full grid
8B SFT teacher (Section 5.2) SDE linear 128 128 1 _._ 5 0 _._ 3 / 0 _._ 9 full grid
8B distilled (Section 5.3) SDE linear 64 or 32 128 1 (distilled) 0 _._ 3 / 0 _._ 9 full grid or ES

15

**Towards Training Your Language Flow Model from Scratch**

_Table_ _7._ **Matched** **1B** **models** on multiple-choice

benchmarks.

Tokens 120B

_Table_ _8._ **Pre-trained** (base) models at the _∼_ 8B scale on multiple-choice

benchmarks.

![](../images/source-p16-1.png)

![](../images/source-p16-2.png)

**SDE sampler.** Each step from grid level _t_ to _t_ _[′]_ _< t_ first moves the state back to a noisier level _ts_ following

_a_ = clip�1 _−_ _γ_ ( _t −_ _t_ _[′]_ ) _,_ 0 _,_ 1� _,_ _ts_ = 1 _−_ _a_ (1 _−_ _t_ ) _,_ _xts_ = _a xt_ +

~~�~~ _t_ [2] _s −_ _a_ [2] _t_ [2] _z,_ _z_ _∼N_ (0 _, I_ ) _,_ (21)

which preserves the marginal of the linear path: _xts_ _| x_ 0 _∼N_ �(1 _−_ _ts_ ) _x_ 0 _,_ _t_ [2] _s_ _[I]_ - whenever _xt_ _| x_ 0 _∼N_ �(1 _−_ _t_ ) _x_ 0 _,_ _t_ [2] _I_ �.

The denoiser then predicts _x_ ˆ0 from ( _xts_ _, ts_ ), and the state arrives at _t_ _[′]_ with fresh noise,

�(1 _−_ _t_ ) _x_ 0 _,_ _t_ [2] _I_

which preserves the marginal of the linear path: _xts_ _| x_ 0 _∼N_

�(1 _−_ _ts_ ) _x_ 0 _,_ _t_ [2] _s_

_s_ _[I]_

- whenever _xt_ _| x_ 0 _∼N_

_xt′_ = (1 _−_ _t_ _[′]_ ) ˆ _x_ 0 + _t_ _[′]_ _ε_ _[′]_ _,_ _ε_ _[′]_ _∼N_ (0 _, I_ ) _,_ (22)

except at the last step, which decodes _x_ ˆ0.

**Multiple-choice benchmarks.** Since a continuous flow model has no tractable token log-likelihood, we leverage our
semi-autoregressive training setup to score multiple-choice options with a chain-rule estimate. For a context _w<P_ and an
option _wP_ : _P_ + _N_, the conditional of each option token _wj_ is read from a forward pass that sees the clean copy of _w<j_ on
the training block grid and a _C_ -token block starting at position _j_ held at pure noise ( _t_ = 1). Then, log _p_ ( _wj_ _| w<j_ ) is the
log-softmax of the readout at the first position of that block, and the option score is [�] _j_ _[P]_ = [ +] _P_ _[N]_ _[−]_ [1] log _p_ ( _wj_ _| w<j_ ).

As can be seen in Table 7, at 1B scale the autoregressive model leads on every task except TruthfulQA, and our model trails
masked diffusion on all of them. We attribute most of this gap to the likelihood estimate rather than to the model. Since each
conditional is read at the first position of a block held at _t_ = 1, the model is asked to predict the next token from the clean
context alone. Whereas an autoregressive model is trained on exactly this query at every position, our model sees it only at
the first position of the block when the latter is close to pure noise. This, however, rarely happens with our noise schedule
of Equation 11, which puts about 1% of the blocks above _t_ = 0 _._ 9. Masked diffusion is less affected, for two reasons. Its
uniform masking rate puts 10% of the blocks above _t_ = 0 _._ 9, and a masked position is the same mask token at every rate.

On the other hand, as shown in Table 8, our 8B model is more competitive with discrete diffusion models despite being
trained on a significantly smaller amount of data.

**E. Post-Training**

**E.1. Deriving the Offline RL Loss**

We obtain Equation 13 from DPO by replacing the intractable log-likelihood of an answer with the log-probability of a
single readout of the model (Equation 25). Throughout, the prompt and preceding clean answer blocks are held fixed and
omitted from the notation, and reference quantities replace _θ_ with ref.

**The DPO loss.** Given preference pairs ( _yw, yl_ ) _∼D_ and _ℓβ_ ( _z_ ) = _−_ log _σ_ ( _βz_ ), DPO (Rafailov et al., 2023) minimizes

(23)
_π_ ref ( _yl_ ) _[.]_

- _ℓβ_ ( _mθ_ )

_[π][θ]_ [(] _[y][w]_ [)] _[π][θ]_ [(] _[y][l]_ [)]

_π_ ref ( _yw_ ) _[−]_ [log] _π_ ref ( _yl_

_L_ DPO( _θ_ ) = E( _yw,yl_ ) _∼D_

- _,_ _mθ_ = log _[π][θ]_ [(] _[y][w]_ [)]

16

**Towards Training Your Language Flow Model from Scratch**

_Table 9._ **DPO data.** Decontaminated preference pairs of the DPO training stage.

**Environment** **Signal** **DPO pairs**

_Code and math_ 453k
Function completion unit tests in a sandbox 44 _._ 5k
Function synthesis unit tests in a sandbox 239k
Grade-school math reference answer 48 _._ 6k
Competition math reference answer 121k

_Chat_ 748k
General chat LLM judge 495k
Safety LLM judge 27 _._ 0k
Factual QA gold answer, abstention-aware 189k
Fictitious entity / false premise refusal / correction 27 _._ 6k / 9 _._ 3k

**One-step log-likelihood proxy.** Following d1 (Zhao et al., 2025) and Diffusion-DPO (Wallace et al., 2024), we replace the
intractable log-likelihood of an answer by a single-pass training loss at a sampled noise level. For a _C_ -token block _y_ _∈V_ _[C]_

with frozen embeddings _e_ ( _y_ ) _∈_ R _[C][×][d][e]_ and categorical readout _pθ,t_ ( _z_ _| x_ ) = [�] _l_ _[C]_ =1 _[p]_ _θ,t_ _[l]_ [(] _[z][l]_ _[|][ x]_ [)][ at noise level] _[ t][ ∈]_ [(0] _[,]_ [ 1]][, the]

per-block cross-entropy energy at a forward-noised state (Equation 6) is

with frozen embeddings _e_ ( _y_ ) _∈_ R _[C][×][d][e]_ and categorical readout _pθ,t_ ( _z_ _| x_ ) = [�] _l_ _[C]_

_l_ =1 _[p][l]_

_E_ ˆ _θ_ ( _y_ ; _t, ε_ ) = _−_ log _pθ,t_

- _y_ _|_ (1 _−_ _t_ ) _e_ ( _y_ ) + _t ε_

- _,_ _ε ∼N_ (0 _, I_ ) _._ (24)

We draw one ( _t, ε_ ) per prompt and reuse it for every energy that enters the same loss term, i.e., for the policy and the
reference model, and for both answers of a DPO pair or all rollouts of a GRPO group, so that the noise of the single draw
cancels in their differences. At this draw, we approximate a block’s log-likelihood by

log _πθ_ ( _y_ ) _≈−E_ [ˆ] _θ_ ( _y_ ; _t, ε_ ) =

_C_

_l_ =1

log _p_ _[l]_ _θ,t_

- _y_ _[l]_ _|_ (1 _−_ _t_ ) _e_ ( _y_ ) + _t ε_ - _,_ (25)
