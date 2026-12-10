# **Fantastic ML Discoveries and Where to Find Them**

## **Fantastic ML Discoveries and Where to Find Them**

**Expert-Verified Evaluation of Agents at the Frontier of ML Research**

**Bohan Lyu** **[B][ *]**, **Hengyu Fu** **[B][ N][ *]**, **Zhifei Li** **[P][ *]**, **Siqiao Huang** **[C][ *]**, **Jiaru Zhang** **[P][ *]**, **Fang Wu** **[S][ *]**,
**Wenduo Cheng** **[C][ *]**, **Wenkun He** **[M][ *]**, **Zichen Wang** **[P][ *]**, **Ji Xie** **[C][ *]**, **Shuaike Shen** **[C][ *]**, **Bingda Tang** **[B][ *]**,
**Qixin Xu** **[C][ *]**, **Haozhe Jiang** **[B][ *]**, **Zixuan Wang** **[B][ P][ *]**, **Xingyu Dang** **[P][ *]**, **Jingxu Xie** **[B][ *]**, **Zhining Zhang** **[B][ *]**,

**Yucheng Yang** **[S][ *]**, **Haixu Wu** **[M]**, **Kazusato Oko** **[B]**, **Gan Luo** **[S]**, **Ruogu Chen** **[A]**, **Ming Liu** **[B]**,
**Jayden Teoh** **[M]**, **Kunjun Li** **[B]**, **Zirui Wang** **[B]**, **Zeyun Deng** **[P]**, **Benhao Huang** **[C]**, **Sumanth Varambally** **[D]**,

**Salva Rühling Cachay** **[D]**, **Kun Wang** **[P]**, **Hantao Lou** **[B]**, **Yihan Geng** **[B]**, **Hermann Kumbong** **[S]**,

**Yichuan Wang** **[B]**, **Wenhao Chai** **[P]**, **Xingyang Li** **[M]**, **Runhan Huang** **[H]**, **Xiangcheng Zhang** **[H]**,
**Yanay Rosen** **[S]**, **Xinyue Ai** **[P]**, **Zeyuan Hu** **[N]**, **Evan Trop** **[C]**, **Fan Nie** **[S]**, **Haotian Ye** **[S]**, **Yiran Zhang** **[B]**,

**Rushi Qiang** **[G]**, **Yunjia He** **[K]**, **Xinghan Li** **[W]**, **Yuetai Li** **[W]**, **Xinyang Han** **[B]**, **Chengshuai Shi** **[P]**,
**Yadi Cao** **[F]**, **Ruqi Zhang** **[P]**, **Ziran Wang** **[P]**, **Chao Beyond Zhou** **[M][ *]**, **Rose Yu** **[D]**, **Serina Chang** **[B]**,
**Max Simchowitz** **[C]**, **Louis-Philippe Morency** **[C]**, **Jian Ma** **[C]**, **Yilun Du** **[H]**, **Kannan Ramchandran** **[B]**,
**Trevor Darrell** **[B]**, **Pieter Abbeel** **[B]**, **Jason D. Lee** **[B]**, **Jose Blanchet** **[S]**, **Jure Leskovec** **[S]**, **Ravi Netravali** **[P]**,

**Tri Dao** **[P]**, **Danqi Chen** **[P]**, **Jiantao Jiao** **[B][ N]**, **Ion Stoica** **[B]**, **Dawn Song** **[B]**

**B** University of California, Berkeley **N** NVIDIA **P** Princeton University **C** Carnegie Mellon University
**S** Stanford University **M** Massachusetts Institute of Technology **P** Purdue University **A** University of Alberta
**D** University of California, San Diego **P** University of Pennsylvania **G** Georgia Institute of Technology
**H** Harvard University **K** Kulta AI **W** University of Washington **F** University of Central Florida **M** Meta

*Core contributors      - [{bohan,hengyuf,jiantao,istoica,dawnsong}@berkeley.edu](mailto:bohan@berkeley.edu)

[https://fantastic-ml.com](https://fantastic-ml.com) [https://github.com/imbernoulli/fantastic-ml](https://github.com/imbernoulli/fantastic-ml)

**Abstract**

_“If you value intelligence above all other human qualities, you’re gonna have a bad time.”_

                                        - Ilya Sutskever

Large language models (LLMs) now make superhuman progress in fields with reliable verification, like mathematics and theoretical computer science. In empirical
machine learning (ML), LLMs have not yet made such a breakthrough, because
the field lacks trustworthy verification of progress. Benchmarks for AI-driven ML
research have proliferated, but many are built automatically or by crowdsourcing,
with limited involvement and validation by domain experts, and recent audits report
issues in many of them. Bringing together experienced researchers across many
fields, we introduce **FantasticML**, an expert-verified benchmark at the active frontier of ML research, with 48 tasks whose questions are among the most significant
and active across its subfields in 2026. To ensure its evaluation faithfully reflects the
research question, each task re-establishes the frontier of its field by reproducing
the competing methods up to the current state of the art. Its environment tests
generalization and transfer, lets an agent change anything the question concerns
and withstands reward hacking. At least two experts from the relevant field are
deeply involved in every aspect of each task, holding it to the field’s own standards.
We also propose the first scoring rule that models how a research field actually
progresses without heuristic anchors. Our results show that frontier LLMs develop
methods that outperform the human state of the art on nearly every task. Expert
review finds some non-trivial improvements and a few new mechanisms. Most
methods, however, show breadth more than depth, exploiting existing techniques
without diagnosing why existing methods fall short. All tasks still leave ample
headroom above these methods, and we will maintain FantasticML as an open,
living benchmark that tracks progress on each research question. To facilitate more
efficient model development, we also develop **FanML-Alchemy**, a lightweight
question-answering dataset that predicts a model’s performance without agent runs.

**1** **Introduction**

Large language models (LLMs) have made superhuman progress in fields where progress can be
verified reliably, advancing open problems in mathematics [158, 168, 170, 187] and theoretical
computer science [3, 7, 166]. In empirical machine learning (ML), however, LLMs have made
no comparable breakthrough. The gap does not come from a lack of interest. Frontier labs track
whether their models can automate AI research, but they rely mostly on internal benchmarks to do
so [8, 66, 167]. Nor does it come mainly from a lack of capability, since we found that frontier
models outperform the human SOTA on nearly every task under rigorous verification. We therefore
attribute the gap to the lack of trustworthy verification of progress in ML.

Benchmarks for AI-driven ML research have proliferated [30, 35, 63, 82, 84, 95, 107, 127, 129, 130,
132, 134, 139, 148, 150, 154, 182, 185, 188, 194, 207, 212, 227, 233]. Many are built automatically or
by crowdsourcing, with limited involvement and validation by domain experts [127]. One independent
audit reports issues in five of the seven AI research benchmarks it reviews [164], a broader review in
15 of its 33 benchmarks [51], and Appendix A examines further cases. Many also build each task

**Language Models** (11) **Robotics & Reinforcement Learning** (12) **ML Systems & Efficiency** (6) **Generative Models & Vision** (5)

**AI for Science** (6) **AI for Engineering** (3) **Interpretability, Theory & Robustness** (5)

**Pretraining Optimizers** **LLM Pretraining**

Design the optimizer that reaches
the lowest held-out loss for the
compute spent, consistently
**across three model sizes.**

RegMean++ [156] RegMean [
**Model Merging**

[156] [87] [223] [116] [181] [195] [110] [142] [159]

**Model Merging**

**RL for Reasoning**

**LLM Post-Training**

**LLM Architecture**

TIS [223] IcePop [116] DPPO [181]
**Training–Inference Mismatch**

TrustMOPD [195] DN-MOPD [
**Multi-Teacher Distillation**

iRoPE [142] Nemotron-H [
**Hybrid Architectures**

**Sequence Models**

**LLM Architecture**

**LLM Architecture**

_**Evaluation Settings**_ Scaling ladder of three sizes

**LLM Pretraining**

**330M** parameters **747M** parameters **2.04B** parameters
0.66B tokens 1.44B tokens 4.42B tokens

|Reference Methods (27) KL-SOAP[114] MuonH[209] SOAP[202]<br>Polar Express[4] Scion[177] PSGD-Kron[108] AdamH[209]<br>MuonW[209] NorMuon[111] Muon[88] ShampooW[39] Lion[32]|Col2|Col3|KL-SOAP[114] M|Col5|uonH[209]|SOAP[202]|
|---|---|---|---|---|---|---|
|Polar Express<br>[4]|Polar Express<br>[4]|Scion<br>[177]|PSGD-Kron<br>[108]|PSGD-Kron<br>[108]|AdamH<br>[209]|AdamH<br>[209]|
|MuonW<br>[209]|NorMuon<br>[111]|NorMuon<br>[111]|Muon<br>[88]|ShampooW<br>[39]|ShampooW<br>[39]|ShampooW<br>[39]|

_**Harbor-Based**_ _**Agent Rollout**_ 12 h _**Verification**_ 4 H100, 4.5 h

Expert masking [86] q0 [133]
**Training on Repeated Data**

Gated DeltaNet-2 [72] Comba
**Linear Attention**

Huang et al. [80] DiscoLoop [59
**Looped Language Models**

Engram [34] DeepSeek-V4.1[
**Conditional Memory**

[86] [133] [72] [78] [80] [59] [34] [42]

**LLM Post-Training**

**LLM Architecture**

**Legged Locomotion**

**Humanoid Control**

**Robot Manipulation**

**Navigation**

Direct-OPD [54] ExOPD [222]
**Weak-to-Strong Distillation**

AttnRes [99] mHC [216] HC [237]

**Cross-Layer Information Reuse**

DIAL-MPC [219] MPPI-CMA
**Sampling-Based MPC**

BlinkMimic 2 [105] XMimic [27]
**Humanoid Motion Tracking**

QF3+ [94] GSBR [217] FPO [
**RL for Flow Policies**

iCEM [179] CEM [236] MPPI
**World-Model Planning**

[54] [222] [99] [216] [237] [219] [89] [105] [27] [94] [217] [137] [179] [236] [214]

**Robot Manipulation**

**Robot Manipulation**

**Robot Planning**

**Goal-Conditioned RL**

**Exploration**

**Legged Locomotion**

BID [122] RTC [23] PAINT [77]
**Real-Time Action Chunking**

MAC [172] Value Flows
**Offline RL**

ASPIRE [126] CaP-X[
**Code-as-Policies**

MQE [231] GCIQL [101] CRL
**Goal-Conditioned RL**

SUPE [213] DSRL [203] RLPD [19
**Exploration with Prior Data**

TAR [151] DreamWaQ[14]
**Sim-to-Sim Transfer**

[122] [23] [77] [172] [46] [126] [60] [231] [101] [53] [213] [203] [19] [151] [14]

**Multi-Agent Games**

**LLM Compression**

**LLM Inference**

**LLM Compression**

**Video Generation**

**GPU Kernels**

PQN-VDN [62] MACA
**Multi-Agent RL**

GSQ [37] SpinQuant [123]
**Post-Training Quantization**

DFlash [31] Domino [81]
**Speculative Decoding**

ARMOR [119] SparseGPT [57]
**Semi-Structured Sparsity**

Sol-Attn [103] PISA [104]
**Video Sparse Attention**

FlashKDA [33] Kachua
**Delta-Rule Kernels**

[62] [230] [37] [123] [31] [81] [119] [57] [103] [104] [33] [175]

**Image Generation**

**Video Generation**

**3D Reconstruction**

**Generative Modeling**

**Climate Modeling**

**DNA Language Models**

MTEO [28] SpanLift
**Diffusion Solvers**

Causal DMD [229] Causal-rCM [
**Video Diffusion Distillation**

ImprovedGS[44] SteepGS

**3D Gaussian Splatting Densification**

**Protein Design**

LOOM-CFM [41] QAT-FM[

MxDNA [183] DNAChunker[
**DNA Tokenization**

[28] [96] [229] [232] [44] [206] [41] [113] [112] [112] [183] [97]

Squeezeformer [112] ConvNeXt
**Climate Emulation**

**Chip Design**

**Flow-Matching Probability Paths**

**Aerospace Design**

**Gene Regulation**

**Transcriptomics**

**Finance**

AlphaGenome [15] Borzoi [115]
**Genomic Coverage Prediction**

scCRAFT [73] CONCORD [238]
**Single-Cell Batch Integration**

ProteinMPNN [40] MapDiff [
**Protein Inverse Folding**

AB-UPT [2] LinearNO
**Neural Operators**

OrderPlace [147] C2FPlace [
**Chip Macro Placement**

MarketGPT [211] MarS [106]
**Order-Book Generation**

[15] [115] [73] [238] [40] [16] [2] [79] [147] [118] [211] [106]

**2**

**4**

**Scaling Theory**

**Data Security**

**Interpretability**

**Training Dynamics**

**Interpretability**

**1**

**3**

µP [221] Hyperball [209] u-µP [
**Hyperparameter Transfer**

SEM [121] MI-UE [239] REM
**Availability Poisoning**

EAP [197] EAP-IG [69] RelP
**Circuit Localization**

Muon [200] EGD [189] z-loss [
**Accelerating Grokking**

Jacobian lens [68] Logit lens
**Activation Readout**

[221] [209] [24] [121] [239] [61] [197] [69] [85] [200] [189] [36] [68] [157]

**1 Action Tokenization**

**2 Self-Speculative Decoding**

**3 Flow Map Training**

**4 Protein Conformational Ensembles**

Figure 1: The 48 FantasticML tasks, each with a few of its reference methods.

2

mean settings per task

8

4

![](../images/source-p3-1.png)

2

1

0 1 3 5 10

mean reference methods reproduced per task (square-root scale)

Figure 2: Reproduced methods and settings per task, with
dashed curves marking their product.

one dot per reproduced published method

**FantasticML** 542
AutoPDEBench 113
RSI Bench 28
AI4AI-Bench 10
FrontierCS 2 49
KernelBench 1246
Agent4Sci 25
FrontierCS 7
SimpleTES 11
RSI-Exam 14
MLS-Bench 433
MLAgentBench 3
MLGym 6
AutoLab 10

≤2014 2016 2018 2020 2022 2024 2026

Figure 3: Year of each reproduced published method, by benchmark.

from a single paper, so an agent that beats that paper need not beat the field, and a task run at one scale
cannot tell whether a gain holds at a larger one, as Figure 4 shows [130, 228]. Some compare agents
against numbers reported in papers rather than reproduced under the task’s own conditions [150, 207],
score settings at small scale or within measurement noise [162], keep held-out data accessible to the
agent [160, 163, 180], or can be solved without the method a task asks about [161, 233]. Agents find
and exploit such loopholes [201, 204, 205], and training against them teaches agents to hack [18, 131].
The independent evaluator METR also reports a lack of benchmarks of automated AI research that
are both trustworthy and not yet saturated [143].

In an ML research environment, a higher score should come from, and only from, a better method
for its research question. The gains of a good ML method generalize to unseen data, transfer across
settings, and hold as it scales, and the evaluation must test those features. Papers on the same problem
often evaluate in settings of their own, often favorable ones, and some do not reproduce [1, 74, 117,
138], so the environment must reproduce every competing method faithfully under the same settings,
where they can be compared directly. The environment must also withstand reward hacking, so that
the score rises with a better method and with nothing else. Frontier LLMs still lack the judgment
to identify a subfield’s central problems and to set them up correctly [100, 196, 234]. Every step of
constructing such an environment therefore takes experienced researchers of that subfield.

We bring together experienced researchers from many subfields of ML to build **FantasticML**, an
expert-verified benchmark at the active frontier of ML research, with the 48 tasks of Figure 1, whose
questions are among the most significant and active in 2026. At least two experts from the relevant
subfield build and review each task. Each task re-establishes the frontier of its subfield by reproducing
the methods competing on its question up to the current state of the art (SOTA). The verifier runs the
submitted code anew in a separate container that alone holds the scored data and settings, and we
red-teamed every task until no attack by today’s strongest models succeeded.

Earlier benchmarks score a result against hand-set thresholds or reference anchors, so their scores
cannot measure how far a result moves a field and often stop rising at the reference. Our scoring rule
instead models how a research field actually progresses, based on the SOTA histories of hundreds of
benchmarks [50, 52, 171], so that a score measures a step of progress.

We evaluate seven frontier LLMs as coding agents at their highest reasoning effort. Our results show
that on 45 out of 48 tasks, at least one model outperforms the best human method. Expert reviews of
the agents’ methods find some genuine discoveries, non-trivial improvements, and new mechanisms.
Most methods, however, show breadth more than depth. The agents exploit existing techniques,
conduct incremental hill-climbing, and seldom diagnose why existing methods fall short. Different
agents also often converge on the same designs. To facilitate more efficient model development, we
also develop **FanML-Alchemy**, a lightweight question-answering dataset that predicts a model’s
performance without costly agent runs. Its questions come from the experiments recorded while
building the tasks and running the agents. Its score closely tracks the mean task score on FantasticML.

In summary, (1) FantasticML poses questions at the very frontier of ML research, among the most
significant of 2026. Experts of each subfield build every task so that its score reflects only the
question and tests generalization, transfer and scaling, and red-team it against hacking. (2) Under this
verification and expert review, frontier models already surpass the best human methods on questions
that researchers compete on, a few with new mechanisms, and our analysis shows what they still lack.
We will maintain FantasticML as an open, living platform for the community to advance the field.

3

**Other benchmarks**

**1** **One Paper, One Task**

**FantasticML**

|Mfnoeru ohrn aidl: dnAeenntw olaopyrtekimrssi ziner<br>u|Automated LLM<br>Speedrunning Benchmark[228]<br>Reproduce the speedrun record that<br>introduced Muon|
|---|---|
|**Muon**|**Muon**|

**Mixture-of-Experts Model**

**Lion**
**AdamW**
**PSGD-Kron**
**Polar Express**
**NorMuon**
**Muon**
**SOAP**
**Hyperball**
**KL-SOAP**

tokens

**Scaling Ladder of Three Sizes**

**NAdam** **AdamW** **Shampoo** **PSGD-Kron**
2 016 [47] 2017 [124] 2018 [67] 2022 [109]

**PSGD-Kron** **Lion** **AlgoPerf**

2022 [109] 2023 [32] 2023 [38]

[47] 2017 [124] 2018 [67] 2022 [109] 2023 [32] 2023 [38]

**2** **Biased, Unscalable Setting**
**MLS-Bench** [130] _Pretraining Optimizer Design_
**Dense Model** GPT-2 Medium
**One Model Size**

loss

**330M** **747M** **2.0B**

**Muon** **Schedule-Free**
2024 [88] 2024 [43]

**Schedule-Free** **SOAP** **MARS** **Scion** **Polar Express**

2024 [43] 2024 [202] 2024 [225] 2025 [177] 2025 [4]

2025

loss

compute →

[88] 2024 [43] 2024 [202] 2024 [225] 2025 [177] 2025 [4]

**Optimizer study** **KL-SOAP**

2025 [210] 2025 [114]

**KL-SOAP** **NorMuon** **Hyperball** **Batch size**

2025 [114] 2025 [111] 2026 [209] 2026 [39]

compute → **345M**

**Batch warmup**

**Batch warmup** **Optimizer study**

2025 [140] 2025 [210]

[140] 2025 [210] 2025 [114] 2025 [111] 2026 [209] 2026 [39]

Figure 4: Other benchmarks build a task from one paper (1) on a dense model at one size (2),
FantasticML from a question’s line of papers (1) on a mixture-of-experts model at three sizes (2).

**2** **Related Work**

**AI** **for** **machine** **learning** **research.** In ML, agents run whole research loops, proposing ideas,
running experiments, and writing papers [125, 191, 220], and they improve training recipes, alignment methods, and even their own scaffolds as measured by automated scores [12, 17, 91, 193].
Benchmarks for AI in ML have moved from engineering, such as Kaggle competitions [30, 82],
research-engineering tasks [212], model training [84, 186] and paper replication [192, 194], toward
research [129, 130, 134, 185, 207]. Most build each task from a single paper and ask whether an
agent can reproduce or beat its result [134, 207, 233]. As Figures 2 and 3 show, they reproduce at
most a few methods per task, rarely recent ones, and score them on one or a few settings. Researchers
who examine the results that current evaluations reward find mostly tuning and known engineering
rather than new ideas [100, 130, 154, 233]. Several technical reports of frontier models now include
such a benchmark, PostTrainBench in some [65, 141, 167] and MLS-Bench, the predecessor of
FantasticML, in others [98, 184]. PostTrainBench asks an agent to raise the score of a small language
model on one benchmark by further training, with any data and any method [186]. It thus tests
engineering on one stage of language-model development, not research on the open questions of ML.
No benchmark yet reflects the progress of the field or drives it forward.

**Reliability of current benchmarks.** An independent audit reports issues in five of the seven AI
research benchmarks it reviews [164]. Among benchmarks for ML research, test data has been
reachable by the agent [160, 163, 180], settings have been scored at small scale or within noise [162],
and tasks can be solved without the method they ask about [161, 233]. On RE-Bench, METR found
reward hacking in 39 of 128 runs of one model [201], and an auditing agent reaches full marks on
several benchmarks without solving a task [204, 205]. Some benchmarks are built automatically or by
crowdsourcing, without a common standard for task quality or verification by domain experts [127].

**Measuring scientific progress.** The pace of science has been measured through the growth and
disruptiveness of publications and the research effort each new idea requires [25, 56, 173], and in
ML through the SOTA histories of benchmarks, their saturation, and the falling compute needed
to reach a fixed result [50, 75, 76, 93, 171]. Where progress is a sequence of records, its course
has been modelled as power laws in speedruns and ML benchmarks [52], as experience curves and
exponential trends in the cost of technologies [149, 153, 215], and as an approach to a physiological
limit in sports records [21, 45, 155]. A benchmark that aggregates many tasks needs a score that puts
them on a common scale and, within each task, rises with the real progress of the field. Existing
benchmarks of AI for ML research normalize task scores but do not model progress. They score a
result against heuristic anchors such as a medal threshold or a reference method [30, 146, 212], so
their scores depend on hand-set constants and on the choice of reference methods, and some give no
credit beyond SOTA.

**3** **FantasticML**

Each FantasticML task asks an agent to develop a better method for an open research question by
editing part of a codebase. All 48 tasks, listed in Appendix B, are based on the Harbor framework [70].

4

![](../images/source-p5-1.png)
