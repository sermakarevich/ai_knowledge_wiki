# representation space using a learned embedding

representation space using a learned embedding table _e_ :
_V_ _→_ R _[d][e]_ and stack their embeddings per position into the
clean state,

_x_ 0 = _e_ ( _w_ ) =

- _e_ ( _w_ [1] ) _, . . ., e_ ( _w_ _[L]_ )

(1)

_[l]_ 0 [=] _[ e]_ [(] _[w][l]_ [)] _[ ∈]_ [R] _[d][e]_ _[.]_

- _∈_ R _[L][×][d][e]_ _,_

_x_ _[l]_

Similarly to flow matching for continuous manifolds, we
seek to learn a denoising model _fθ_ that can invert the noising
process and transport noise _ε_ _∼_ _p_ 1 = _N_ (0 _, I_ ) to a data
point _x_ 0 _∼_ _p_ 0 = _p_ data.

**Noising** **process.** We use the linear (rectified-flow) path
(Liu et al., 2023b; Lipman et al., 2023) that interpolates
between the clean state _x_ 0 and Gaussian noise _ε_ given by

_xt_ = (1 _−_ _t_ ) _x_ 0 + _t ε,_ _ε ∼N_ (0 _, I_ ) _,_ _t ∈_ [0 _,_ 1] _._ (2)

Thus, the noising process can be written in a closed form as
the likelihood

_q_ ( _xt_ _| w_ ) = _N_ - _xt_ ; (1 _−_ _t_ ) _e_ ( _w_ ) _,_ _t_ [2] _I_ - _._ (3)

**Denoising** **process.** To generate, we need to invert the
corruption. By Bayes’ rule, the denoising posterior is

_p_ ( _w_ _| xt_ ) _∝_ _p_ data( _w_ ) _q_ ( _xt_ _| w_ ) _._ (4)

Variational flow matching (Eijkelboom et al., 2024) recasts
flow matching (Lipman et al., 2023) as variational inference
by fitting a variational approximation _pθ_ ( _w_ _|_ _xt, t_ ) to the
denoising posterior of Equation 4. For discrete text, the
natural family is _categorical_ per position. Thus, we use a
bidirectional denoiser _fθ_ that reads the noised state _xt_ and
the time _t_ and emits per-position logits defining

_θ_ [= Cat]

- _**ϕ**_ _[l]_

_θ_

(5)

_pθ_ ( _w_ _| xt, t_ ) =

_L_

_l_ =1

_p_ _[l]_

_[l]_ _θ_ [(] _[w][l]_ _[|][ x][t][, t]_ [)] _[,]_ _p_ _[l]_

- _,_

_**ϕ**_ _[l]_

- _fθ_ ( _xt, t_ ) _[l]_ [�]

_∈_ ∆ _[|V|−]_ [1] _._

_θ_ [= softmax]

The family is trained with the cross-entropy loss to predict
the clean tokens from the noised state, i.e.,

_,_ (6)

_L_ CE( _θ_ ) = _−_ E _t, w, ε_

- _L_

_l_ =1

log _p_ _[l]_

_[l]_ _θ_ [(] _[w][l]_ _[|][ x][t][, t]_ [)]

where _t_ is drawn from a noise schedule _π_ and _ε ∼N_ (0 _, I_ ).

**The mean velocity.** The bridge from the learned posterior
back to a generative process is its _mean_ . The categorical
readout induces an expected clean state given by

_x_ ˆ0 = E _pθ_ [ _e_ ( _w_ ) _| xt_ ] _,_ _x_ ˆ _[l]_ 0 [=]

_v∈V_

_p_ _[l]_ _θ_ [(] _[v]_ _[|][ x][t][, t]_ [)] _[ e]_ [(] _[v]_ [)] _[.]_ (7)

3

(c) argmax flips per step (%)

**Towards Training Your Language Flow Model from Scratch**

(b) recovery and CE at t = 0.9

(a) input scale x0

2/de

10

5

![](../images/source-p4-1.png)

0 5 10 15 20
step (k)

![](../images/source-p4-2.png)

20

0

1.00 0.75 0.50 0.25 0.00
t (sampling runs 1 0)

1.0

0.5

0.0

0

![](../images/source-p4-3.png)

0 2 4 6 8 10
step (k)

5

0

_Figure 2._ **The failure case.** **(a)** Squared embedding norms grow 8 _×_ ; normalization keeps them fixed. **(b)** Recovery at _t_ = 0 _._ 9 rises to

0 _._ 71 as the CE collapses. **(c)** Argmax flips only for _t >_ 0 _._ 85.

Eliminating _ε_ from Equation 2 and differentiating gives the
marginal velocity that transports noise to data

_vθ_ ( _xt, t_ ) = _[x][t][ −]_ _[x]_ [ˆ][0][(] _[x][t][, t]_ [)] _._ (8)

_t_

To generate, we draw _x_ 1 _∼N_ (0 _, I_ ) and integrate the
probability-flow ODE d _xt/_ d _t_ = _vθ_ ( _xt, t_ ) backward from
_t_ = 1 to _t_ = 0. At the last step, we decode each position by
_w_ _[l]_ = arg max _v p_ _[l]_ _θ_ [(] _[v]_ _[|][ x][t][, t]_ [)][.]

**Architecture.** Our denoiser _fθ_ is a standard diffusion transformer (DiT (Peebles & Xie, 2023)) that receives the noise
level _t_ through adaptive layer normalization in every block.

**4. Method**

**Experimental setup.** All experiments in this section use a
DiT with 360M parameters trained on about 10 _._ 5B tokens of
FineWeb-Edu (Penedo et al., 2024), with 12 layers of width
_d_ model = _de_ = 768 and the Qwen3 tokenizer (Yang et al.,
2025a) whose vocabulary has _|V|_ = 151 _,_ 936 tokens. We
adopt self-conditioning from prior work (Chen et al., 2023;
2026) with probability _p_ = 0 _._ 5 during training. For evaluation, we use MAUVE (Pillutla et al., 2021) on 2 _,_ 000 unconditional samples, against 2 _,_ 000 held-out FineWeb-Edu
examples. Where MAUVE cannot separate two variants,
we fall back to generative perplexity (gen-PPL). As in prior
work, both metrics use GPT-2 Large (Radford et al., 2019)
as the judge. We refer to Appendix C and Appendix D for
more details about our setup.

**4.1. Failure Case Analysis**

We start from a training setup inherited directly from image diffusion (Esser et al., 2024) where we draw the flow
time _t_ from the logit-normal distribution _t_ = _σ_ ( _z_ ) with
_z_ _∼N_ (0 _,_ 1). Furthermore, we place no constraint on the
learned embedding table as is common practice in standard
language-model training.

**The embedding norms explode.** As shown in Figure 2a,
the squared norm of the embedding rows grows 8 _×_ when
left unconstrained. Since the likelihood (Equation 3) and the
posterior (Equation 4) are both defined relative to the em

with rows initialized uniformly on the unit sphere. This is
the intuitive choice of CDCD (Dieleman et al., 2022) and
LangFlow (Chen et al., 2026). The normalization enforces
_∥x_ _[l]_ 0 _[∥]_ [=] _[√][d][e]_ [throughout] [training,] [so] [the] [model] [can] [no]

longer buy signal-to-noise ratio by growing its embeddings
as illustrated in Figure 2a.

**4.3. Scaling the Embeddings**

LangFlow (Chen et al., 2026) fixes the scale to _[√]_ _de_ and
RePlaid (Yang et al., 2026b) uses unit-norm rows with a
learned noise schedule. In contrast, spherical approaches
such as Spherical Flows (Chemseddine et al., 2026) and
S-FLM (Deschenaux & Gulcehre, 2026) use non-Gaussian
noise on the unit sphere. Instead, we question the scale _[√]_ _de_
under Gaussian noise. Specifically, we replace it by a free

bedding geometry, inflating row norms raises the model’s effective signal-to-noise ratio at _every_ step _t_ and, thus, makes
the noisy input trivially decodable.

**The** **cross-entropy** **collapses.** As a result, token recovery, i.e., the fraction of noised positions whose readout
arg max _v p_ _[l]_ _θ_ [(] _[v]_ _[|]_ _[x][t][, t]_ [)] [equals] [the] [clean] [token,] [reaches]

_≈_ 0 _._ 71 at _t_ = 0 _._ 9, i.e., on inputs that are almost pure noise
(Figure 2b). The cross-entropy at the same noise level falls
from 7 _._ 6 to 0 _._ 6, which leads to the categorical task providing
little gradient over most of the noise range.

**Sampling locks in early.** At generation, the high signal-tonoise ratio shows up as premature commitment. As shown in
Figure 2c, the fraction of positions whose arg max changes
between consecutive Euler steps spikes in a narrow band
near _t_ = 1 and is essentially zero for _t <_ 0 _._ 85.

**4.2. Normalizing the Embeddings**

To prevent the failure case, we keep the embeddings learned
but normalize them so that they cannot grow uncontrollably. The embedding remains a learned table of width
_de_ = _d_ model but rescaled to the typical norm of a standard
Gaussian sample in _de_ dimensions, giving

_e_ ˜( _v_ )
_∥e_ ˜( _v_ ) _∥_ 2

_,_ _e_ ˜( _v_ ) _∈_ R _[d][e]_ learned _,_ (9)

_e_ ( _v_ ) =

~~�~~ _de_

4

**Towards Training Your Language Flow Model from Scratch**

1.0

0.8

0.6

0.4

0.2

0.0

0.7

0.6

0.5

0.4

0.3

( c) self-flo w, c = 1.2

MAUVE gen-PPL

(b) learned schedule
MAUVE

0.58

(b) nearest-vertex recovery

20

10

0

10

(a) embedding scale c

embedding scale c

![](../images/source-p5-1.png)

fixed
c = 1.2

fixed

learned

![](../images/source-p5-2.png)

baseline + dual

timestep

+ self
flow

|(a) decodability boundary<br>c = 1.2 (ours)<br>c = d (prior work)|Col2|Col3|
|---|---|---|
||t<br>0.19<br>t<br>0.85<br>3.20||

t

![](../images/source-p5-3.png)

0.00 0.25 0.50 0.75 1.00
t

_Figure 3._ **Decodability boundary.** **(a)** Shaded area is

trivially decodable. **(b)** Nearest-vertex token recovery for
learned and random unit embeddings.

![](../images/source-p5-4.png)

_Figure 4._ All values are over three sampling seeds. **(a)** MAUVE _↑_ against

the embedding scale _c_ . **(b)** MAUVE _↑_ for the fixed and the learned noise
schedule. **(c)** MAUVE _↑_ and gen-PPL _↓_ for self-flow with _c_ = 1 _._ 2.

constant _c >_ 0 in Equation 9 such that _∥x_ _[l]_ 0 _[∥]_ [=] _[ c]_ [, and derive]

a decodability boundary _t_ _[⋆]_ as a function of _c_ .

**The decodability boundary.** Our proposition is based on
the observation that if we decode a noisy position to its
nearest vertex, we can recover the clean token as long as
the signal (1 _−_ _t_ ) _c_ outweighs the scaled noise _t ε_ along the
strongest of the _|V| −_ 1 competing directions. Proposition 1
locates the noise level _t_ _[⋆]_ at which the two balance. Below
_t_ _[⋆]_ the noisy input alone determines the token, and above it
the language prior must supply it.

**Proposition** **1** (Decodability boundary) **.** _We_ _consider_ _a_
_position_ _whose_ _clean_ _token_ _is_ _v_ _[⋆]_ _∈V._ _By_ _using_ _uv_ =
_e_ ˜( _v_ ) _/∥e_ ˜( _v_ ) _∥_ 2 _for_ _the_ _unit_ _embedding_ _rows,_ _we_ _can_ _write_
_the clean state as x_ 0 = _c uv⋆_ _and the noisy state at level t_
_as xt_ = (1 _−_ _t_ ) _c uv⋆_ + _t ε,_ _with ε_ _∼N_ (0 _, Ide_ ) _._ _Further,_
_we suppose that (1) the rows_ _uv_ _behave like independent_
_random_ _directions_ _in_ R _[d][e]_ _,_ _(2)_ 2 ln _|V|_ _<_ _de,_ _and_ _(3)_ _we_
_decode to the nearest vertex,_ ˆ _v_ = arg max _v⟨xt, uv⟩._ _Then,_
_to leading order in |V|, decoding recovers the clean token_
_(v_ ˆ = _v_ _[⋆]_ _)_ _at_ _every_ _noise_ _level_ _below_ _t_ _[⋆]_ _and_ _fails_ _at_ _every_

_level above it, where_

**Moving the training mass.** The capacity-hungry regime,
where the readout must fuse partial evidence with the language prior, is the band at and above _t_ _[⋆]_ . We therefore draw
_t_ from a logit-normal body centered there, mixed with two
thin uniform tails

_t ∼_ _α_ b _σ_

- _N_ ( _µ, s_ [2] )� + _α_ hi _U_ [ _t_ hi _,_ 1] + _α_ lo _U_ [0 _, t_ lo] _,_ (11)

where _α_ b = 1 _−_ _α_ hi _−_ _α_ lo is the weight of the body. In
Appendix A, we detail how we shift the body with _t_ _[⋆]_ when
_c_ changes and give the exact schedule hyperparameters we
used. In our preliminary experiments, we observed that
the tails gave a small improvement, so we decided to keep
them for our final schedule. With _c_ = 1 _._ 2 and this schedule,
token recovery at _t_ = 0 _._ 9 stays at _≈_ 0 _._ 04 throughout training
instead of rising to 0 _._ 71 as in Figure 2b, i.e., the noisy input
no longer gives the token away.

**Comparison** **with** **a** **learned** **noise** **schedule.** LangFlow
(Chen et al., 2026) learns the schedule by drawing levels
from a Gumbel distribution over the log noise-to-signal
ratio and fitting its parameters online to the per-token crossentropy so that the density follows the information gained
at each level. We implemented this approach in our model
and compared it with our fixed schedule at _c_ = _[√]_ _de_ . As
illustrated in Figure 4b, the learned schedule scores below
the fixed one at the same radius, and both fall well short of
_c_ = 1 _._ 2, the best scale in our ablation study of Figure 4a. To
keep the ablation cost manageable, we did not run a full grid
search over ( _c, µ_ ) independently of _t_ _[⋆]_ . Instead, we matched
the body’s log-SNR across scales and sampled on each run’s
training-time quantiles.
