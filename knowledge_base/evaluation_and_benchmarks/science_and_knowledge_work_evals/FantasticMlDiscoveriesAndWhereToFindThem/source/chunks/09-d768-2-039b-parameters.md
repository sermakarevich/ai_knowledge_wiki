# ① d768 _·_ 2.039B parameters _·_

① d768 _·_ 2.039B parameters _·_
about 553M unique tokens _·_
8,192-token sequences _·_
held-out Paloma macro loss

① Grug MoE scaling ladder
of three sizes, 330M / 747M /
2.04B parameters trained on
0.66B / 1.44B / 4.42B tokens

_·_ the curve of held-out loss
against training compute over
the ladder

① 124M FineWeb pretraining

_·_ 4k context _·_ validation,
WikiText-2 and LAMBADA
② Same checkpoint _·_
16k-window validation /
WikiText-2
③ Same checkpoint _·_ SQuAD
completion + RULER needle
recall at 4k and 16k

**1** Jamba layout rule, Jamba (own Mamba-1
layer) [395] **2** Samba layout rule, Samba (own
Mamba-1 layer) [467] **3** All Gated DeltaNet
(uniform layout) [535] **4** Qwen3-Next 3:1 layout
rule [370, 462, 499] **5** Gemma 3 5:1 local:global
rule [317] **6** SWAN layout [457] **7** Llama 4 iRoPE
layout, Llama 4 iRoPE with qk-norm [142]
**8** Nemotron-H [159] **9** Falcon-H1 [583]
**10** Qwen3-Next (gated attention + released Gated
DeltaNet) [460] **11** gpt-oss attention layout [443]
**12** Hymba [299] **13** All attention (uniform layout)
**14** All sliding-window attention (uniform layout)

**1** Residual dropout, Residual dropout
(WSD) [86, 480] **2** Expert dropout, Expert dropout
(WSD), Router jitter, Router jitter (WSD) [86, 308]
**3** Gating dropout (Gate-Expert-Drop), Gating
dropout (Gate-Expert-Drop) (WSD) [411]
**4** Default recipe with the WSD schedule [324, 341]
**5** Augmentation combination, Augmentation
combination (WSD), Random token replacement,
Random token replacement (WSD) [277] **6** Chain
self-distillation, Chain self-distillation (WSD),
Weight-EMA blend, Weight-EMA blend
(WSD) [133] **7** Expert-output masking,
Expert-output masking (WSD), FFN-output
masking, FFN-output masking (WSD), Default
training recipe [86] **8** Masked-input regularization,
Masked-input regularization (WSD) [527]
**9** Regularized recipe [368] **10** Repetition-tuned
recipe [144] **11** Strong weight decay [418]

**1** NAdamW (AdamW with Nesterov
momentum) [38, 47, 124, 210]
**2** PSGD-Kron [108, 109, 210] **3** ShampooW
(Distributed Shampoo with decoupled weight
decay) [39, 67, 476] **4** AdamW [124] **5** AdamW at
128K tokens per step [39, 124] **6** Lion [32]
**7** LionW at 128K tokens per step [32, 39]
**8** Muon [88] **9** Muon with Jordan’s
Newton-Schulz polynomial (Polar Express authors’
Muon) [4, 88] **10** MuonW (Muon with weight
decay), MuonW with the stable-then-decay
schedule [88, 209] **11** Schedule-Free AdamW [43]
**12** MuonW at 128K tokens per step [39, 88, 209]
**13** Batch-size warmup [88, 140, 209] **14** 128K to
2M batch switch, square-root rule [39, 88, 209]
**15** SOAP [202, 210] **16** Scion [177, 210]
**17** MARS-AdamW [210, 225] **18** MuonH +
AdamH (Hyperball), AdamH (Hyperball on
Adam) [209] **19** KL-SOAP with weight
decay [39, 114] **20** KL-SOAP with
Hyperball [39, 114, 209] **21** Muon with Polar
Express, Muon with You’s tuned polynomials
(Polar Express authors’ Muon) [4]
**22** NorMuon [111] **23** MuonH with the
stable-then-decay schedule, MuonH at 128K
tokens per step [39, 209]

**1** Linear Transformer [364] **2** Gated Linear
Attention (GLA) [533] **3** Gated Slot
Attention [557] **4** Mamba-2 [289] **5** Gated
DeltaNet [535] **6** Kimi Delta Attention [370]
**7** Comba [78] **8** RWKV-7 [453]
**9** TTT-Linear [484]
**10** Mixture-of-Memories [301] **11** Gated
DeltaNet-2, Gated DeltaNet-2 with half the batch
per optimizer step [72] **12** Mamba-3 (SISO),
Mamba-3 (MIMO) [376] **13** OmegaNet
(ATLAS) [253] **14** In-Place TTT [309]
**15** IP-TTCD [509] **16** MesaNet [498]

41

Hybrid Architectures
karpathy/nanoGPT
2 _×_ H200
2.8 h, 5.7 H100-h

Training on Repeated
Data
marin-community/
marin
4 _×_ H100/H200
2.1 h, 8.6 H100-h

Pretraining
Optimizers
marin-community/
marin
4 _×_ H100/H200
4.5 h, 18 H100-h

Linear Attention
karpathy/nanoGPT
4 _×_ H100/H200
1.8 h, 7.4 H100-h

Under a fixed inference-state
budget, decide where a stack
keeps exact (attention KV) and
where compressed (recurrent state,
local window) sequence memory,
composing the built-in mixers or
writing new mixers and fuses, for
quality, recall, length
generalisation and measured
inference cost.

Design a training recipe that lets a
fixed mixture-of-experts decoder
learn transferable language
knowledge from a limited pool of
repeated text.

With Marin’s Grug
mixture-of-experts transformer, its
data and data order, each size’s
token budget fixed, design the
optimizer, update rule,
orthogonalisation or
preconditioning of matrix updates,
norm control, per-group treatment
of experts, router and embeddings,
batch-size and learning-rate
schedules, that reaches the lowest
held-out loss for the compute
spent, consistently across three
model sizes.

Given a fixed recurrent-state
budget and a fixed parameter
count, design the linear-attention
layer, how its state is organised,
written and read, that pretrains the
best language model and uses its
context best.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① Grug MoE, 747M
parameters, 1.44B tokens _·_
held-out loss under a
training-FLOPs cap
② Grug MoE, 2.04B
parameters, 4.42B tokens _·_
held-out loss under a
training-FLOPs cap

① held-out FineWeb
validation loss
② WikiText-2 perplexity
③ LAMBADA perplexity

① DeepSeek-R1-DistillQwen-7B student /
JustRL-DeepSeek-1.5B
teacher / DeepSeek-R1Distill-Qwen-1.5B reference,
all in thinking mode, math run

_·_ AIME 2024 (ave@32)
② Same math checkpoint _·_
AIME 2025 (ave@32)
③ Same math checkpoint _·_
HMMT February 2025
(ave@32)

① Grug MoE scaling ladder
of three sizes, 330M / 747M /
2.04B parameters trained on
0.66B / 1.44B / 4.42B tokens

_·_ the curve of held-out loss
against measured training
compute over the ladder,
relative to the standard
decoder, and, at the 747M
size, the decoding state kept
after an 8,192-token context,
credited only while
long-document quality holds

① Unitree Go2 _·_ torque-level
trotting velocity tracking
(DIAL-MPC)
② Unitree G1 _·_ stand-up from
a fall
③ Unitree G1 _·_ LAFAN1
motion tracking

**1** Huang et al.: prelude, looped block and
coda [80, 316] **2** Ouro: looped language model
with an exit gate [581] **3** DiscoLoop [59]
**4** Full-bandwidth Transformer [506] **5** HRM-Text:
hierarchical recurrent model [500] **6** Latent
Recurrent Transformer [348] **7** T [2] MLR: temporal
middle-layer recurrence [269] **8** Grug MoE
decoder, every block applied once

**1** Over-Encoding, Over-Tokenized
Transformer [345] **2** Engram [34] **3** N-gram
embedding of Qwen3.8-Flash-Next [461]
**4** Engram, DeepSeek-V4.1-Flash variant [42]
**5** Bigram hash embedding (modded-nanogpt
record 62), Bigram hash embedding
(modded-nanogpt record 62) with the record’s zero
initialisation [297] **6** Hashed n-gram table
(modded-nanogpt record 92), Hashed n-gram table
(modded-nanogpt record 92) at learning rate
1.2e-3 [178] **7** No added memory

**1** Teacher-student OPD [241, 334] **2** OPD [2], Raw
teacher-reference delta [334] **3** ExOPD [222, 334]
**4** Revisiting-OPD top-K support matching [311]
**5** Direct-OPD [54] **6** Constant advantage
(self-likelihood) **7** Length control: constant
negative signal **8** Length control: end-of-turn
penalty

**1** Sliding-window attention [256] **2** Cross-Layer
Attention [266] **3** Mixture-of-Depths [463]
**4** YOCO, gated-retention self-decoder; YOCO,
sliding-window self-decoder [485]
**5** Hyper-Connections [237] **6** ResFormer: value
residual learning, SVFormer: single-value
transformer [577] **7** SambaY-A [466] **8** Attention
Residuals (Full) [99] **9** FusedKV [396] **10** mHC:
manifold-constrained hyper-connections [216]
**11** Grug MoE decoder, every layer with its own
keys and values

**1** Cross-entropy method (CEM) [470]
**2** MPPI [214, 516] **3** CMA-ES [328] **4** Predictive
Sampling [337] **5** CoVO-MPC [542]
**6** DIAL-MPC [219] **7** Model Tensor
Planning [377] **8** MPPI-CMA [89]
**9** Feedback-MPPI [257]

42

Looped Language
Models
marin-community/
marin
3 _×_ H100/H200
14.8 h, 44 H100-h

Conditional Memory
karpathy/nanoGPT
1 _×_ H100/H200
0.7 h, 0.7 H100-h

Weak-to-Strong
Distillation
naver-ai/opd2
4 _×_ H100/H200
4.3 h, 17 H100-h

Cross-Layer
Information Reuse
marin-community/
marin
3 _×_ H100/H200
5.8 h, 17 H100-h

With a mixture-of-experts
decoder’s parameters, its data and
token budget fixed and training
FLOPs capped, design how the
decoder spends extra compute
through recurrence, which blocks
it re-applies and how often, what
state flows between passes, layers
and positions, and the training
objective over passes, so that it
reaches the lowest held-out loss.

Under a fixed backbone and fixed
budgets of memory size, compute
and table traffic, design the
n-gram-keyed conditional
memory, addressed by token ids
alone so its tables can be
prefetched from host memory, that
keeps co-occurrence statistics out
of the dense weights.

With a frozen teacher no stronger
than the student and the
checkpoint that teacher was
trained from as a reference, design
the per-token objective on the
student’s own rollouts that
transfers what the teacher’s
training changed.

With a mixture-of-experts
decoder’s parameters, training
data and feed-forward sublayer
fixed, design how its layers reuse
one another’s computation, by
sharing keys and values or values
across layers, letting tokens skip
blocks or re-mixing the residual
stream across depth, so that it
reaches a given held-out loss with
the least measured training
compute, or keeps the smallest
decoding state without losing
held-out and long-document
quality.

**Robotics & Reinforcement Learning** (12)

Sampling-Based With the robot, simulator, cost and
MPC a per-step budget of simulated
vincekurtz/hydrax rollouts fixed, design the
3 _×_ H100/H200 sampling-based MPC planner that
0.8 h, 2.3 H100-h gives the best closed-loop

quadruped locomotion and
humanoid whole-body control.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① MuJoCo Warp Unitree G1

_·_ LAFAN1, 33 clips, 2 h of
motion _·_ time to a 0.82
tracking return
② MuJoCo Warp Unitree G1

_·_ LAFAN1, 33 clips, 2 h of
motion _·_ tracking return at the
end of the budget, under
perturbations, on held-out
takes and on another motion
collection
③ MuJoCo Warp Unitree G1

_·_ BONES-SEED subset,
13,392 clips from 423
performers, 25 h of motion _·_
time to a 0.92 tracking return
④ MuJoCo Warp Unitree G1

_·_ BONES-SEED subset,
13,392 clips from 423
performers, 25 h of motion _·_
tracking return at the end of
the budget, under
perturbations and on unseen
performers

① Robomimic Square-MH _·_
low-dim state _·_ sparse reward
② Robomimic Tool Hang-PH

_·_ low-dim state _·_ sparse
reward
③ Robomimic Transport-MH

_·_ low-dim state _·_ sparse
reward

① MiniVLA (Qwen2.5-0.5B
Prismatic) on LIBERO-90 _·_
chunk horizon 8, all 8
executed
② Same policy recipe _·_ chunk
horizon 32, first 16 executed
③ Horizon-8 policy under
LIBERO-plus mixed
perturbations

① EB-JEPA Two Rooms _·_
opposite rooms
② Push-T _·_ goals 30 steps
ahead (DINO-WM and
JEPA-WM models)
③ Push-T _·_ goals 50 steps
ahead, long horizon
(DINO-WM and JEPA-WM
models)
④ Wall _·_ random start/goal
(DINO-WM and JEPA-WM
models)

① LIBERO-Spatial, inference
delay 2 steps
② LIBERO-Spatial, delay 8
steps
③ LIBERO-Spatial, delay 15
steps
④ LIBERO-Object, delay 8
steps
⑤ LIBERO-Goal,
latency-priced: delay = the
plan’s modelled latency at 20
Hz

**1** PPO, BeyondMimic configuration [394, 473]
**2** SuperMimic [393] **3** InstantTrack [349]
**4** BlinkMimic [274] **5** XMimic [27]
**6** _∇_ Mimic [420] **7** BlinkMimic 2 [105]

**1** Gaussian PPO [465, 473] **2** DPPO with fixed
noise [465, 541] **3** DSRL [203] **4** FlowRL [425]
**5** FQL with action chunking [387, 449]
**6** ReinFlow [554] **7** DiPOD [357] **8** FPO [137]
**9** FPO++ [541] **10** OGPO + CA [452] **11** QF3,
QF3+ [94] **12** SAC Flow [556] **13** GSBR [217]
**14** Pretrained flow policy, no RL

**1** Residual VQ action chunking (VQ-BeT;
MiniVLA) [254, 380] **2** Per-dimension uniform
binning (OpenVLA) [369] **3** FAST: DCT +
byte-pair encoding, FAST+ universal
tokenizer [176] **4** BEAST B-spline tokenizer [573]
**5** VQ-VLA, shared 8-step-window concatenation
adaptation [507] **6** OAT, original
configuration [402] **7** ActionCodec [300] **8** OAT:
ordered action tokens [403] **9** FASTerVQ: neural
action tokenizer with block autoregressive
decoding [413]

**1** CEM [236, 470, 492, 493] **2** MPPI [214, 492]
**3** Random-shooting MPC [436] **4** iCEM [179]
**5** DIAL-MPC [219] **6** GD (gradient-descent
planner), NG (Nevergrad NGOpt planner) [493]

**1** Temporal ensembling (ACT) [564] **2** Naive
asynchronous switch [479] **3** RTC soft mask,
identity Jacobian [23, 242] **4** RTC hard mask; RTC
soft mask, full VJP [23] **5** Bidirectional decoding,
backward coherence [23, 122] **6** PAINT
initial-noise selection [77] **7** Delay-unaware
execution

43

Humanoid Motion
Tracking
HybridRobotics/
supermimic
2 _×_ H100
3.3 h, 6.6 H100-h

RL for Flow Policies
simchowitz
labpublic/OGPO_
public
3 _×_ H100/H200
4.8 h, 14 H100-h

Action Tokenization
Stanford-ILIAD/
openvla-mini
4 _×_ H100/H200
10.3 h, 41 H100-h

World-Model
Planning
facebookresearch/
jepa-wms
2 _×_ H100/H200
9.5 h, 19 H100-h

Real-Time Action
Chunking
huggingface/
lerobot
1 _×_ H100/H200
3.0 h, 3.0 H100-h

With a Unitree G1 humanoid
evaluated in MuJoCo Warp, the
BeyondMimic tracking task and
one GPU per training run fixed,
design the learning system, its
algorithm and any training engine
or learned model, that trains a
whole-body motion tracker both
quickly and well on a small and a
large motion library: how soon its
tracking first reaches a fixed level,
and how well the tracker it holds
after three hours follows motions
under perturbations and on
recordings it has not seen.

Given a pretrained flow policy that
is well short of solving its task,
the task’s reward and a fixed
budget of online environment
steps, what policy-improvement
operator raises the deployed
policy’s success the fastest and the
furthest?

With an autoregressive VLA, its
training recipe, the data and the
action-chunking protocol fixed,
design how a continuous chunk of
future actions is encoded into a
string of discrete codes and
decoded back (optionally masking
the codes the policy may emit), so
that the policy trained on those
codes, executing its chunks
open-loop, controls the robot best.

With the JEPA world models fixed,
design the planner that chooses
action sequences in latent space,
under the same model-call budget
as the published planners, across
navigation and manipulation.

A flow-based VLA plans an action
chunk from an observation that is
already d steps stale when the
chunk arrives; with the policy
fixed, design the rule at the chunk
boundary, what to freeze, what to
inpaint, how to select or steer the
sampler, so execution stays
smooth and success survives the
delay, including when the delay is
what the rule’s own compute
costs.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

① Adroit pen-human _·_ 25
demonstrations
② Adroit pen-cloned _·_ demos
+ BC rollouts

③ OGBench cube-double _·_
play data, task 2
④ OGBench puzzle-4x4 _·_
play data, task 4
Each OGBench setting credits
the success that the method
learns in training, by
evaluating the policy early in
training and at the end

① RoboSuite CaP-Bench
nut_assembly _·_ perception tier

_·_ held-out scene variants _·_
success
② RoboSuite CaP-Bench
two_arm_lift _·_ perception tier

_·_ held-out scene variants _·_
success
③ RoboSuite CaP-Bench
two_arm_handover _·_
perception tier _·_ held-out
scene variants _·_ success

① humanoidmaze-giantnavigate _·_ long-horizon
navigation
② antmaze-large-stitch _·_
trajectory stitching
③ scene-play _·_ multi-stage
manipulation
Each scored by goal-reaching
success rate over the
environment’s evaluation
goals and three seeds

① Humanoid maze _·_ medium
navigation
② Ant soccer _·_ arena
exploration
③ Manipulation scene _·_
multi-stage task
Eight seeds, success AUC
over the fixed 300k online
interaction budget

① MuJoCo _·_ mixed
commands + unseen pushes
② MuJoCo _·_ forward gait +
payload range up to 1.25x
body weight
③ MuJoCo _·_ high-speed
forward commands

① SMAX smacv2_10_units _·_
SMACv2-style 10v10
② RWARE medium-4ag-hard

_·_ sparse warehouse
③ RWARE tiny-4ag-hard _·_
sparse warehouse
④ Connector con-10x10x10a

_·_ 10-agent routing

**1** AWAC [439] **2** TD3+BC [312] **3** IQL [101]
**4** ReBRAC [490] **5** Behavior cloning [491]
**6** MOBILE: model-Bellman inconsistency
penalty [483] **7** QT: Q-value regularized
transformer [340] **8** FQL [449] **9** PARS:
infeasible-action penalty + reward scaling [367]
**10** FAN [381] **11** ReBRAC-v2 [489] **12** FAC: flow
actor-critic [272] **13** GFP: guided flow
policy [440] **14** Value Flows [46] **15** DriftQL: drift
Q-learning [336] **16** MAC: model-based RL with
action chunks [172]

**1** Code-as-Monitor (constraint-aware monitor
code) [570] **2** Single-shot program, Multi-turn text
feedback, Multi-turn visual differencing + initial
scene description, Parallel candidates + synthesis,
Multi-turn visual differencing + synthesized
task-agnostic skill library (+SL) [60]
**3** Graph-as-Policy (GaP) with rehearsal
self-learning [276] **4** ASPIRE fix loop +
evolutionary search [126]

**1** GCIQL [101, 448] **2** Contrastive RL [53, 448]
**3** Quasimetric RL [448, 504] **4** Goal-conditioned
behaviour cloning [448] **5** Temporal Metric
Distillation [435] **6** Multistep Quasimetric
Estimation [231] **7** Transitive RL [451]
**8** Contrastive RL on dual goal
representations [450]

**1** Online RND [213, 267] **2** RLPD with
min-reward unlabeled data (MinR) [19, 386]
**3** ExPLORe [386] **4** Online with HILP skills,
SUPE (HILP) [174, 213] **5** Online with trajectory
skills, SUPE [213] **6** SUPE + offline empowerment
bonus [213, 315] **7** DSRL (noise-aliased): steering
a flow behaviour prior in its latent-noise
space [203, 449]

**1** Asymmetric actor-critic (Humanoid-Gym stock
PPO) [321, 454] **2** Symmetric critic [454]
**3** RMA-style adaptation; RMA, 50-step
history [375] **4** DreamWaQ-style estimator [14]
**5** HIM-style estimator [415] **6** DWL denoising
world model [322] **7** TAR; TAR, LSTM
encoder [151] **8** PvP [548]

**1** QMIX [464] **2** IPPO [292, 544] **3** QPLEX [502]
**4** MAPPO [544] **5** HAPPO [374, 569] **6** CTDS
(Sable teacher distilled into decentralised
students) [391, 427, 560] **7** MACA [230]
**8** SMPE [2] [372] **9** MA [2] E (on IPPO) [363]
**10** PQN-VDN [62] **11** MAGPO [391]

44

Offline RL
corl-team/CORL
4 _×_ H100/H200
4.1 h, 16 H100-h

Code-as-Policies
capgym/cap-x
2 _×_ H100/H200
3.1 h, 6.2 H100-h

Goal-Conditioned
RL
seohongpark/
ogbench
3 _×_ H100/H200
1.8 h, 5.3 H100-h

Exploration with
Prior Data
rail-berkeley/
supe
6 _×_ H100/H200
5.4 h, 32 H100-h

Sim-to-Sim Transfer
roboterax/
humanoid-gym
4 _×_ H100/H200
9.2 h, 37 H100-h

Multi-Agent RL
instadeepai/Mava
4 _×_ H100/H200
0.4 h, 1.6 H100-h

With the training loop, data and
evaluation fixed, design the offline
RL algorithm that extracts the
strongest manipulation policy
from narrow-coverage datasets
without querying unsupported
actions.

With a frozen vision-language
coder, a fixed robot API and a
per-trial model-call budget, design
the per-turn policy, what to
prompt, whether and how to
inspect the scene and when to
regenerate, and what it learns in a
rehearsal phase before the scored
trials.

With the policy class, goal
relabelling, policy-extraction rule,
data and training budget fixed,
design the value-learning rule for
offline goal-conditioned RL, the
critic / value / distance
parameterisation, what it is trained
on, and its losses and target
updates, that yields the best
goal-reaching policy, especially
over long horizons and with
trajectory stitching.

Given reward-free prior
trajectories and a fixed online
interaction budget on a
sparse-reward task, design the
learning method that turns the
prior data into effective
exploration and quickly learns a
successful policy across
navigation, soccer and
manipulation.

With Humanoid-Gym’s robot,
environment, rewards, domain
randomisation, Isaac Gym _→_
MuJoCo evaluation and the
training budget (environment
steps, algorithm time and
parameter caps) all fixed, design
how the learner uses privileged
simulator state during training so
that the proprioceptive policy it
deploys transfers and survives
pushes, an added payload and
high-speed commands.

With the environments, the
20M-step budget, the deployable
decentralised actor family and the
evaluation fixed, design the
centralised training algorithm
(behaviour policy, critics or
guiders, credit assignment, update
rule) that produces the best
decentralised team.

_Table 4, continued_

**Task** **Research question** **Reference methods** **Evaluation settings**

**Generative Models & Vision** (5)

Diffusion Solvers At three network evaluations per
zju-pi/diff- image for pixel-space diffusion
sampler models, and five or eight guided
4 _×_ H100/H200 evaluations for a text-to-image
8.3 h, 33 H100-h latent diffusion model, design the

diffusion ODE solver: its update
rule, where it steps and queries the
network, and any coefficients
worth fitting to the model.

① FFHQ 64 _×_ 64 _·_ 3 network
evaluations
② ImageNet 64 _×_ 64
(class-conditional) _·_ 3
network evaluations
③ Text-to-image, Stable
Diffusion v1.5 _·_ 512 px _·_
COCO captions _·_ 5 guided
evaluations
④ Text-to-image, Stable
Diffusion v1.5 _·_ 512 px _·_
COCO captions _·_ 8 guided
evaluations

① VBench Quality Score, 4
steps per frame (480x832, 33
frames)
② VBench Quality Score, 4
steps per frame (480x832, 81
frames)
③ VBench Quality Score, 2
steps per frame (480x832, 81
frames)
④ VBench Quality Score, 1
step per frame (480x832, 81
frames)

① ImageNet 32x32, DDPM++
U-Net 55.9M, FID at 1/2/4/8
steps
② CIFAR-10, DDPM++
U-Net 55.9M, FID at 1/2/4/8
steps
③ CIFAR-10, DiT-B/2
transformer, FID at 1/2/4/8
steps

① Mip-NeRF 360 bicycle
(held out) _·_ PSNR after 30k
steps
② Mip-NeRF 360 stump
(held out) _·_ PSNR after 30k
steps
③ Tanks&Temples train (held
out) _·_ PSNR after 30k steps
④ Deep Blending drjohnson
(held out) _·_ PSNR after 30k
steps

① CIFAR-10 _·_ UNet _·_ 150k
steps _·_ Euler 8/16/50 NFE
② ImageNet 32 _×_ 32 _·_ UNet _·_
150k steps _·_ Euler 8/16/50
NFE
③ CIFAR-10 _·_ U-ViT-S/2
transformer _·_ 150k steps _·_
Euler 8/16/50 NFE

① ClimSim _·_ held-out warm
columns _·_ 5 epochs
② ClimSim _·_ held-out land
columns _·_ 5 epochs
③ ClimSim _·_ warm half-year
held out (all columns) _·_ 5
epochs

**1** iPNDM [410, 553] **2** UniPC [565]
**3** DEIS-tAB3 [553] **4** AMED-Plugin [578]
**5** PFDiff [501] **6** LD3 [497]
**7** DPM-Solver++(2M) [419] **8** DyWeight [563]
**9** SpanLift [96] **10** MTEO (multi-layer
time-embedding optimisation) [28]

**1** Bidirectional ODE [347, 543] **2** No initialization,
Causal consistency distillation, Causal DMD
initialization [229] **3** Causal ODE [580]
**4** Rectified-trajectory causal ODE [310]
**5** Teacher-forcing dCM, Teacher-forcing
sCM [232] **6** AnyFlow flow-map training [323]

**1** Lagrangian self-distillation; Progressive
self-distillation, uniform; Progressive
self-distillation, midpoint [262] **2** MeanFlow [318]
**3** Inductive Moment Matching [574]
**4** SoFlow [424] **5** _α_ -Flow; _α_ -Flow with a cosine
schedule, EMA 0.99, batch 64 and Adam
second-moment decay 0.99 [226] **6** Improved
MeanFlow [319]

**1** 3DGS adaptive density control [366]
**2** AbsGS [540] **3** 3DGS-MCMC, 3DGS-MCMC
with iterate averaging [92]
**4** Mini-Splatting-D [307] **5** Taming 3DGS [429]
**6** SteepGS [206] **7** DC4GS [355]
**8** Perceptual-GS [572] **9** Pixel-GS [558]
**10** Improving ADC [320] **11** Decomposing
Densification [343] **12** ImprovedGS [44]
