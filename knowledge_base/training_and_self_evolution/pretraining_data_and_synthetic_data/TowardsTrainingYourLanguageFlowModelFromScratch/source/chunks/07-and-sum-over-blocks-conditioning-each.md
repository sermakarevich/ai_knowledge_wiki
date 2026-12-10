# and sum over blocks, conditioning each

and sum over blocks, conditioning each on its clean preceding blocks and the prompt. In fact, we draw _t_ _≥_ _t_ min to stay
above the decodability boundary below which the noisy state alone determines each token and the energy carries no signal.
Substituting Equation 25 into Equation 23 yields the one-draw margin

_M_ ˆ ( _t, ε_ ) =

- _E_ ˆref _−_ _E_ ˆ _θ_ �( _yw_ ; _t, ε_ ) _−_

- _E_ ˆref _−_ _E_ ˆ _θ_ �( _yl_ ; _t, ε_ ) _,_ (26)

- _M_ ˆ ( _t, ε_ )��, giving the preference term of Equation 13.

and objective E( _yw,yl_ ) _∼D_ E _t,ε_

- _ℓβ_

**E.2. Preference Optimization**

**Preference pairs.** For each prompt, we sample multiple completions from a distilled model using 32 steps per block
and construct at most one pair ( _yw, yl_ ) out of these completions. Specifically, code completions run against unit tests in a
sandbox. We choose _yw_ as the sample that passes all tests, and _yl_ as the failing sample with the highest test-pass fraction.
On the other hand, math completions are checked against the reference answer, requiring _yl_ to reach a parsed but incorrect
final answer. Finally, chat completions are rated by Qwen3.5-122B-A10B (Qwen Team, 2026). We select _yw_ as a model
sample rated _≥_ 7 _/_ 10 (falling back to the reference answer or a judge-verified rewrite), and _yl_ as a sample rated _≤_ 4 _/_ 10, a
judge-verified corrupted edit, or a rule-flagged degeneration. Before training, we decontaminate all candidate pairs against
our downstream and internal evaluation suites using exact and _n_ -gram overlap, MinHash, code-assertion matching, and
dense semantic retrieval.

**Implementation details.** We split a completion _y_ into its blocks _{yi}_ _[B]_ _i_ =1 [and compute the energy as]

_C_

_l_ =1

_Eθ_ ( _y_ ) = _−_ [1]

_BC_

_B_

_b_ =1

log _p_ _[l]_ _θ,skb_

- _yb_ _[l]_ _[|][ x][b]_

- _,_ _xb_ = (1 _−_ _skb_ ) _e_ ( _yb_ ) + _skb εb,_ (27)

evaluated in a single parallel pass across all blocks. We denote by _skb_ = 1 _−_ _akb_ (1 _−_ _tkb_ ) the backtracked node from
_tkb_ _≥_ _t_ min as in the SDE sampler of Equation 21. Taking expectations in Equation 13 over ( _yw, yl_ ) _∼D_ and per-block
draws ( _kb, εb_ ) gives the training objective.

17

**Towards Training Your Language Flow Model from Scratch**

**Algorithm 1** One step of GRPO with the one-step log-likelihood proxy for a language fow model.

**Require:** policy _θ_, frozen reference, environments _e_ with prompt pools _De_, quotas _ne_, rewards _Re_, KL weights _ηe_ and

energy noise floors _t_ [min]

_e_
1: Draw _ne_ prompts from each _De_ _▷_ [�]

1: Draw _ne_ prompts from each _De_ _▷_ [�] _e_ _[n][e]_ [= 512]

2: **for** each prompt _x_ of environment _e_ **do**
3: Sample _y_ 1 _, . . ., yG_ with the policy of the previous step _▷G_ = 8, 32-step SDE sampler
4: _ri_ _←_ _Re_ ( _x, yi_ ), with degenerate answers set to the lowest reward

5: _σ_ _←_ - _G_ _[−]_ [1][ �] _j_ [(] _[r][j]_ _[−]_ _[r]_ [¯][)][2][�][1] _[/]_ [2][;] _[ A][i]_ _[←]_ [(] _[r][i][ −]_ _[r]_ [¯][)] _[/σ]_ [ if] _[ σ]_ _[>]_ [ 10] _[−]_ [6][, else] _[ A][i]_ _[←]_ [0]

6: **end for**
7: Per block _b_, draw grid index _kb_ ( _tkb_ _≥_ _t_ [min] _e_ ) and noise _εb_, shared within each prompt group
8: _Ei_ _←_ _Eθ_ ( _yi_ ) and _Ei_ [ref] _←_ _E_ ref ( _yi_ ) _▷_ Equation 27
9: Take one AdamW step on Equation 14 plus the factual anchor

5: _σ_ _←_

- _G_ _[−]_ [1][ �]

**Training.** We train two DPO models, each initialized from and regularized toward its own frozen flow-map student, and
average their weights uniformly: a general model trained across all categories of Table 9 with a batch size of 1 _,_ 024 and
_λ_ = 0 _._ 3, and a chat-focused model trained on conversational pairs with a smaller batch size of 128 and weaker anchor
_λ_ = 0 _._ 15 to preserve open-ended generation quality. Both use AdamW with learning rate 10 _[−]_ [6], _β_ = 1, and _t_ min = 0 _._ 4 on a
64-step linear grid, and update all parameters except the token embeddings.

**E.3. Reinforcement Learning**

**Objective.** We optimize Equation 14 using REINFORCE (Williams, 1992) with _−Eθ_ in place of log _πθ_ as in Equation 25.
With this proxy, the clipped policy objective of GRPO (Shao et al., 2024) reads

_−_ [1]

_N_

_N_

- min

_i_ =1

- _ρiAi,_ clip( _ρi,_ 1 _−_ _c,_ 1 + _c_ ) _Ai_

- _,_ _ρi_ = exp

- _Eθ_ old( _yi_ ) _−_ _Eθ_ ( _yi_ )� _._

Since we use _θ_ old to generate the rollouts and take a single optimizer step per batch of rollouts, we have _θ_ = _θ_ old and
therefore _ρi_ = 1. As a result, the clipping becomes inactive, and the gradient [1] - _i_ _[A][i][∇][θ][E][θ]_ [(] _[y][i]_ [)][ equals that of the first]

therefore _ρi_ = 1. As a result, the clipping becomes inactive, and the gradient _N_ - _i_ _[A][i][∇][θ][E][θ]_ [(] _[y][i]_ [)][ equals that of the first]

term of Equation 14. The penalty _k_ ( _di_ ) = _e_ _[d][i]_ _−_ _di −_ 1 in the second term of Equation 14 is computed on the energy drift
_di_ = _Eθ_ ( _yi_ ) _−_ _E_ ref ( _yi_ ) and constitutes the _k_ 3 estimator of the KL divergence (Schulman, 2020) with log _π_ _≈−E_ . In
practice, we set its weight _η_ per environment as defined in Table 10. Correct or premise-correcting factual rollouts with
positive advantage additionally receive a cross-entropy anchor _λaEθ_ ( _yi_ ) with _λa_ = 0 _._ 2 (the factual anchor in Algorithm 1).
As in DPO, the energy of Equation 27 uses the 64-step grid with an environment-specific floor _tkb_ _≥_ _t_ [min] _e_ . We share ( _kb, εb_ )

_N_

As in DPO, the energy of Equation 27 uses the 64-step grid with an environment-specific floor _tkb_ _≥_ _te_ . We share ( _kb, εb_ )

across the _G_ = 8 rollouts of a prompt and between _θ_ and ref. Finally, we summarize one step of GRPO in Algorithm 1.

**Training.** We initialize the policy and the frozen reference both from the DPO model and keep the token embeddings
frozen. At each step, we draw a fixed number of prompts per environment for a total of 512 per step. Table 10 lists
the rewards and settings of each environment. All RL prompt pools undergo the same decontamination as DPO, and
unanswerable prompts are paired with answerable counterparts to prevent blanket refusal. We train for 1 _,_ 000 steps with
AdamW using a learning rate of 2 _×_ 10 _[−]_ [6] and sample the rollouts according to Table 6 with 32 steps per block. The reported
model is the checkpoint from the last step without checkpoint selection.

**F. Qualitative Examples**

We show conversations with the final post-trained FLUNG 8B sampled with 64 steps per block and early stopping.

18

**Towards Training Your Language Flow Model from Scratch**

_Table 10._ **RL environments and settings.** The judge is Qwen3.5-122B-A10B (Qwen Team, 2026).

**Environment** **Reward** **RL prompts** **Max tok.** **KL** _η_ _e_ _t_ [min] _e_

Function completion fraction of passing unit tests 64k 512 0.1 0.7
Function synthesis fraction of passing unit tests 64k 256 0.1 0.7
Grade-school math 1 if the answer is correct, else 0 64k 512 0.1 0.7
Competition math 1 if the boxed answer is correct, else 0 129k 1,024 0.1 0.7
General chat judge + reward model (Liu et al., 2026a) + length 72k 1,024 0.15 0.4
reg.

Factual QA _±_ 1 for correct / wrong, 0 for abstaining 13.5k 1,024 1.0 0.4
Fictitious entity +1 abstain, _−_ 1 fabricate 6.7k 1,024 0.5 0.4
False premise +1 correct the premise, 0 abstain, _−_ 1 accept 2.5k 1,024 0.5 0.4
Instruction following 0 _._ 7 _×_ satisfied constraints + 0 _._ 3 _×_ judge score 19.6k 1,024 0.5 0.4

Prove that

~~_√_~~

2 is not a rational number.

To prove that

~~_√_~~

2 is not a rational number, we can use a proof by contradiction.

Assume 2 is a rational number, which means it can be expressed as a fraction _a/b_, where _a_ and _b_ are integers with no common

~~_√_~~

factors other than 1 (i.e., the fraction is in lowest terms). Then, 2 = _a/b_ . Squaring both sides gives 2 = _a_ [2] _/b_ [2], and multiplying

Assume

~~_√_~~

~~_√_~~

factors other than 1 (i.e., the fraction is in lowest terms). Then, 2 = _a/b_ . Squaring both sides gives 2 = _a_ [2] _/b_ [2], and multiplying

both sides by _b_ [2] gives

2 _b_ [2] = _a_ [2] _._

This implies that _a_ [2] is even, which means _a_ is even (since the square of an odd number is odd). Let _a_ = 2 _k_ for some integer _k_ .
Substituting _a_ = 2 _k_ into the equation 2 _b_ [2] = _a_ [2] gives 2 _b_ [2] = (2 _k_ ) [2] = 4 _k_ [2], and dividing both sides by 2 gives

_b_ [2] = 2 _k_ [2] _._

This implies that _b_ [2] is even, which means _b_ is even. Let _b_ = 2 _m_ for some integer _m_ .

Now, we have shown that both _a_ and _b_ are even, which means they have a common factor of 2. This contradicts our assumption
that the fraction _a/b_ is in lowest terms.

2 is not a rational number.

Therefore, our assumption that

~~_√_~~

~~_√_~~
2 is a rational number must be false, and

_Figure 9._ **A short proof** of the irrationality of

~~_√_~~

2.

Who is the current king of the City of Freiburg, Germany?

The current king of the City of Freiburg, Germany, does not exist, as Freiburg is not a city with a royal status.

_Figure 10._ **A false-premise question.** FLUNG rejects the premise instead of inventing an answer.

19

**Towards Training Your Language Flow Model from Scratch**

What are the roots of a generic second degree polynomial?

Humm, can you make sure the code does not fail for
all coefficients?

A generic second degree polynomial is of the form _ax_ [2] +
_bx_ + _c_ = 0, where _a_, _b_, and _c_ are constants, and _a_ = 0. The
roots of this polynomial can be found using the quadratic
formula: ~~_√_~~

_x_ = _[−][b][ ±]_

~~_√_~~

_b_ [2] _−_ 4 _ac_
2 _a_

The term under the square root, _b_ [2] _−_ 4 _ac_, is called the
discriminant. It determines the nature of the roots:

  - If _b_ [2] _−_ 4 _ac >_ 0, the polynomial has two distinct real
roots.

  - If _b_ [2] _−_ 4 _ac_ = 0, the polynomial has one real root, also
known as a repeated root.

  - If _b_ [2] _−_ 4 _ac_ _<_ 0, the polynomial has two complex
conjugate roots.

Write a python program that computes these.

![](../images/source-p20-1.png)

![](../images/source-p20-2.png)

_Figure 11._ **A multi-turn conversation** about the roots of a second-degree polynomial.

20

**Towards Training Your Language Flow Model from Scratch**

A train leaves at 9:40 and arrives at 13:15. How long is the trip
in minutes?

To find the duration of the train trip in minutes, we need to calculate the difference between the arrival time and the departure
time.

Departure time: 9:40 Arrival time: 13:15

First, let’s convert both times to minutes past midnight:
9:40 = (9 _×_ 60) + 40 = 540 + 40 = 580 minutes
13:15 = (13 _×_ 60) + 15 = 780 + 15 = 795 minutes

Now, subtract the departure time from the arrival time:
795 _−_ 580 = 215 minutes

So, the train trip is 215 minutes long.

Write me a four-verse poem about the black forest.

In the hush of the night,
The black forest breathes deep.
Leaves cling like ancient fingers,
Whispers echo through the air.

![](../images/source-p21-1.png)

Shadows dance across the floor,
Carrying secrets of the past.
No path leads, only silence calls,
To a place where the soul is still.

Write a Python function that checks whether a string is a palindrome, ignoring case and punctuation.

_Figure 12._ **Short conversations** on math, code and creative writing.

21
