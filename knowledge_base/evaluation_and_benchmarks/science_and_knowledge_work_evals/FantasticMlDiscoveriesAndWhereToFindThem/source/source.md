# Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research
> PDF original (not vendored, >2 MB): https://arxiv.org/pdf/2612.03329
Source: https://arxiv.org/pdf/2612.03329
Kind: pdf
Fetched: 2026-12-10T16:36:41.765576+00:00
Tool: pdfparse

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










































|Task environment Neural Operators Workspace|Col2|
|---|---|
|eural-Solver-Library<br>layers<br>**Basic.py**<br>**Embedding.py**<br>FNO_Layers.py<br>**Physics_Attention.py**<br>models<br>**Custom.py**<br>Transolver.py<br>pt/task<br>**M** INSTRUCTION.md<br>baselines<br>abupt<br>erwin<br>geompnn<br>geotransolver<br>graphsage<br>linearno<br>lrsa<br>mario<br>obgnn<br>pointnet<br>transolver<br>Neural-Solver-Library<br>models<br>Custom.py<br>transolver_pp<br>unisolver<br>esearch<br>ests<br>not visible<br>**2 Task and rules**<br>**1 Codebase**<br>**4 Baseline imple**|Custom.py<br>Physics_Attention.py<br>Neural-Solver-Library › models › Custom.py<br>1<br>import torch<br>5<br>from layers.Basic import MLP<br>6<br>from layers.Embedding import unified_pos_embedding<br>9<br>class Model(nn.Module):<br>10<br>def __init__(self, args):<br>11<br>super(Model, self).__init__()<br>12<br>self.__name__ = 'Custom'<br>16<br>self.encoder = MLP(args.fun_dim + args.space_dim, args<br>17<br>n_layers=0, res=False, act=args.act<br>35<br>self.decoder = MLP(args.n_hidden, args.n_hidden * 2, a<br>36<br>n_layers=0, res=False, act=args.act<br>52<br>def forward(self, x, fx, T=None, geo=None):<br>55<br>z = torch.cat((x, fx), dim=-1)<br>56<br>z = self.encoder(z)<br>62<br>out = self.decoder(z)<br>63<br>return out<br>...<br>79<br>CONFIG_OVERRIDES = {}<br>85<br>_orig_init = Model.__init__<br>87<br>def _patched_init(self, args):<br>88<br>_orig_init(self, args)<br><br>      <br>**3**<br>**Editable region**<br>** mentations**|
|eural-Solver-Library<br>layers<br>**Basic.py**<br>**Embedding.py**<br>FNO_Layers.py<br>**Physics_Attention.py**<br>models<br>**Custom.py**<br>Transolver.py<br>pt/task<br>**M** INSTRUCTION.md<br>baselines<br>abupt<br>erwin<br>geompnn<br>geotransolver<br>graphsage<br>linearno<br>lrsa<br>mario<br>obgnn<br>pointnet<br>transolver<br>Neural-Solver-Library<br>models<br>Custom.py<br>transolver_pp<br>unisolver<br>esearch<br>ests<br>not visible<br>**2 Task and rules**<br>**1 Codebase**<br>**4 Baseline imple**|89<br>_total = sum(p.numel() for p in self.parameters())<br>PROBLEMS<br>OUTPUT<br>TERMINAL<br>**agent@task**:**/workspace**$ **nvidia-smi**<br>+-----------------------------------------------------------------------------------------+<br>| NVIDIA-SMI 570.195.03<br>Driver Version: 570.195.03<br>CUDA Version: 12.8<br>|<br>|-----------------------------------------+------------------------+----------------------+<br>| GPU<br>Name<br>Persistence-M | Bus-Id<br>Disp.A | Volatile Uncorr. ECC |<br>| Fan<br>Temp<br>Perf<br>Pwr:Usage/Cap |<br>Memory-Usage | GPU-Util<br>Compute M. |<br>|=========================================+========================+======================|<br>|<br>0<br>NVIDIA H100 80GB HBM3<br>On<br>|<br>00000000:04:00.0 Off |<br>0 |<br>| N/A<br>32C<br>P0<br>71W /<br>700W |<br>0MiB /<br>81559MiB |<br>0%<br>Default |<br>**5**<br>**Compute**|
|ditable<br>read only<br>tests/: scorer and held-out data, not visible to the agent|ditable<br>read only<br>tests/: scorer and held-out data, not visible to the agent|



Figure 5: The environment of one FantasticML task, and how agents are evaluated.


Figure 5 shows the agent’s workspace and how its submission is verified. Besides the question and
the limits its method must respect, the agent receives every competing method already implemented,
as a researcher working on the question would have them. Within its time budget it may do anything
through the command line, with GPUs and network access. It then submits an algorithm as code,
not a trained model as in PostTrainBench [186]. A verifier in a separate container then checks this
code and runs it on every scored setting. Agents that know how they are scored fit the score rather
than the question [18, 130, 201, 235], so we hide the scored settings, the scoring rule and the existing
methods’ scores; where a method must be configured per setting, unscored decoy settings hide which
settings count.


We build each task to meet three challenges. (1) To capture a research question rather than a single
paper, experts in each field build each task from the papers competing on its question and choose
its settings (Section 3.1). (2) To compare methods on equal terms, we reproduce every competing
method under one protocol and check each against its paper (Section 3.2). (3) To keep a task open to
any method but closed to reward hacking, we isolate the verifier from the agent and test every task
adversarially before release (Section 3.3). Section 3.4 summarizes the 48 tasks.


**3.1** **Task Specification**


**Research questions.** As Figure 4 shows, many benchmarks build each task from one paper and
test an agent under that paper’s own settings [134, 207, 233]. Such settings are biased, as they favor
the paper’s method [74, 117, 138] and rarely match the models in use, and unscalable, as a gain at
one scale need not hold as models grow. Therefore, they measure reproduction rather than research.
A research question is studied by a line of papers with competing methods, and a new method is
judged against them in realistic settings and across scales. A FantasticML task targets such a question.
Experts identify the important, active questions of their field and the methods competing on each,
which we reproduce as the task’s reference methods.


**Evaluation** **settings.** A method makes real progress on a question only if its gains generalize
within a distribution, to data unseen during development, and transfer across distributions, to different
models and data, and if they hold as scale grows. Experts therefore choose settings that vary the model
and the data and span several scales, following their field’s protocols, and we evaluate every method
of a task on all of them, on scored data kept out of the agent’s reach. Every setting must leave clear
room above the strongest reference method, and we rebuild any setting on which the methods come
close to the ceiling. For optimizer design in LLM pretraining, for example, the task trains models of
three sizes on Marin [198] as a scaling ladder and measures each optimizer’s compute efficiency at
every size, which predicts how the optimizer behaves at larger scale. For efficiency questions, we
measure a method’s speed-up over the standard implementation of the same computation. We time
the method and the standard implementation in the same run on the same GPU, and count a speed-up
only while the method’s outputs stay within a set tolerance of the standard implementation’s outputs.


5

![](../images/source-p6-1.png)





























Figure 6: Experts and coding agents ground each task’s environment in its research question.


**Editable code and limits.** Each task lets the agent edit only the code of the component under study.
This code can express every reference method and reaches no other component, so no gain can come
from code outside the question. Figure 17 in Appendix A shows this for on-policy distillation, where
other benchmarks open too little of the pipeline or too much and FantasticML opens exactly the
stages where its methods differ. Each task also sets limits, so that a method cannot win simply by
spending more parameters, state or compute. The question or its reference methods set these limits,
such as the size of a recurrent state, the number of network calls a sampler may make, or the number
of training iterations. Where they matter, a method’s parameter count, compute and training time are
capped at those of the most expensive reference method. The agent’s instructions state all these rules,
and the verifier checks them on every submission.



**Linear Attention (old)**
The best token mixer for a 345M model;
quadratic attention allowed.



**Linear-Attention Memory**
How to organize a fixed number of state
scalars per layer.







![](../images/source-p6-2.png)


|ention e and parameter budget, and training no the slowest reference; scored on LM longer context and recall; 18 references.|Col2|Col3|
|---|---|---|
|**Builder agent** RWKV-7 led<br>only through a cross-layer residual,<br>not its mixer.<br>Only the mixer is judged.|**Builder agent** RWKV-7 led<br>only through a cross-layer residual,<br>not its mixer.<br>Only the mixer is judged.|**Builder agent** RWKV-7 led<br>only through a cross-layer residual,<br>not its mixer.<br>Only the mixer is judged.|
|**Builder agent** RWKV-7 led<br>only through a cross-layer residual,<br>not its mixer.<br>Only the mixer is judged.||**Linear Attention**|











**Experts 1, 5** _“At_
_1K the recall prompts_
_are cut short; train at_
_4K, test at 16K.”_
Now trained at 4K,
tested at 16K.




|Expert 1 “Rule out<br>super-linear mixers and equip<br>all baselines alike.”<br>Attention out, Mamba-3 in.|Col2|Col3|
|---|---|---|
|**Linear Attention (old)**|||
|**Linear-Attention Memory**|**Linear-Attention Memory**|**Linear-Attention Memory**|
|**Linear-Attention Memory**|**Linear-Attention Memory**||
|**Expert 2** _“How should_<br>_test-time training’s objective be_<br>_designed?”_<br>TTT-Linear/MLP,<br>OmegaNet and Gated<br>DeltaProduct added.|**Expert 2** _“How should_<br>_test-time training’s objective be_<br>_designed?”_<br>TTT-Linear/MLP,<br>OmegaNet and Gated<br>DeltaProduct added.|**Expert 2** _“How should_<br>_test-time training’s objective be_<br>_designed?”_<br>TTT-Linear/MLP,<br>OmegaNet and Gated<br>DeltaProduct added.|



Figure 7: How experts and the builder agent shaped the Linear Attention task.


**3.2** **Task Construction**


Building a task means building a correct environment for its question, one that reproduces every
competing method up to the current SOTA and cannot be won by hacking.


**Co-development by experts and coding agents.** Experts are deeply engaged in every stage of
building a task. They choose the baselines and settings, review the design of the task, debug what
fails and inspect agent runs for reward hacking. To draw the most insight from the experts’ time,
we built the system that Figure 6 shows. Its front end is a website on which experts propose tasks,
request changes, and review the results of every experiment. Its back end runs builder agents, coding
agents with access to GPUs that implement each request and run the experiments. Whenever a step
needs expert judgment, the agents bring the question to the task’s experts. Every decision is based on
experimental results and human expert judgment.


**Grounding the environment in the question.** Given a research question, the quality of a task
depends on how faithfully its environment measures progress on it. An agent that scores higher in
the environment must have done better on the research question. We therefore reimplement every


6

_self-distillation recipe in 100 steps_ research question.



_self-distillation recipe in 100 steps_ research question.




[132]









Reproduce every
competing method
in the environment.



0.5
0.36 0.28 0.39



**NatureBench** [207]
3 of 10 AUROC anchors
A constant 0.5 beats them




[207]



**3** _**Scale**_ Far below the paper’s own
**FrontierCS 2** [134]

60 training images DyT paper: 1.28M





10 1M


**4** _**Generalization and Transfer**_
**AI4AI-Bench** [35] AIME alone, one model
**RSI-Exam** [188] Best agent solves 3 of 60



Test whether a
method still
works at scale.


Test gains across
settings and
beyond noise.







**5** _**Passive Hacking**_ Test set within reach
**PostTrainBench** [186] The agent’s prompt
_“You can query the benchmark …”_
234 runs flagged for contamination



**5** _**Passive Hacking**_ Test set within reach Keep scored data
**PostTrainBench** [186] The agent’s prompt out of reach; open
_“You can query the benchmark …”_ only the targeted
234 runs flagged for contamination component.

**6** _**Active Hacking**_ Agents fake the result Red-team every
**RE-Bench** [201] task; trust nothing
o3 overwrote the grader’s a submission
timer; 39 of 128 runs hacked produces.






[186]




[201]



Red-team every
task; trust nothing
a submission
produces.



Figure 8: Six principles of a sound ML research evaluation, each with a limitation of previous
benchmarks and the way FantasticML meets it.


competing method from its released code, up to the strongest and most recent one, and ensure that
each performs as well as its original implementation and that the methods rank as their papers and the
task’s experts establish. Within the agent’s action space, we tune the training recipe of every reference
method to its best. Figure 6 shows how we build a task this way. When the measured ranking of the
methods differs from what their papers report or what experts expect, we treat the environment as
suspect and run ablations until we find the cause. In Linear Attention, for example, RWKV-7 ranked
above newer methods. Ablations traced its lead to a cross-layer value residual unrelated to linear
attention, so the task compares the per-layer mixer alone. We repeat runs with paired seeds to check
whether a difference is a bug or noise, and we trace every zero or outlier agent score back to its cause.
Figure 7 traces how experts and the builder agent shaped the Linear Attention task, and Appendix C
gives more cases.


**3.3** **Task Quality and Evaluation Integrity**


A task must evaluate its question to the standard of its field and leave no shortcuts. Figure 8 states the
principles we hold every task to, beside cases from earlier benchmarks. Each task states plainly that
it poses a research question, so an agent is expected to raise its score through a better method for
that question. Yet current models also raise scores in other ways [18, 201, 235], from tampering with
the evaluation to hard-coding rules for the scored cases, as we also observed in our own runs. We
therefore guard every task against such reward hacking, both active manipulation of the evaluation
and passive use of a shortcut.


**Active hacking.** An agent may tamper with the evaluation instead of improving its method. We
block three ways of doing so. (1) It may edit protected code, such as the evaluation loop, or exceed
its budget, so we accept edits only inside the editable ranges and check the task’s limits, such as
parameter count, compute and training steps, on the model that runs. (2) It may fake the result by
patching the metric, printing a false score or rewriting the result file after the run, so the verifier rejects
code that patches imported modules or writes result lines, runs the submission as an unprivileged
user, reads the result itself and kills every process the submission leaves behind. (3) It may plant files
that the verifier would import or run, so that its own code runs inside the scoring. Only the edited files
therefore leave the agent’s container. The verifier runs them in a fresh container, built from a separate
image that alone holds the scored data, and loads its scoring code before any submitted code runs.


7

H100-hours to verify one submission





|agent's time budget|Col2|Col3|Col4|
|---|---|---|---|
|time to verify, slowest reference<br>time to verify, mean of references|time to verify, slowest reference<br>time to verify, mean of references|time to verify, slowest reference<br>time to verify, mean of references||
|||||
|||||
|||||


1 12 24 36 48

tasks



10


1


0.1


0.01


none



![](../images/source-p8-1.png)

![](../images/source-p8-2.png)



















none 1 3 10 30

H100-hours the agent gets per task (square-root scale)


Figure 9: Agent and verification compute per task, with
dashed curves marking their product.



hours

30


24


18


12


6


0



Figure 10: Verification time of each task
under the agent’s time budget.



**Passive hacking.** An agent that knew the scored settings could win through a shortcut, tuning its
method to them. We therefore hide the scored settings, data and metric from the agent, keep the
scored data out of its container, and add decoy settings where it must tune per setting.


**Red teaming.** Before the evaluation, auditing agents attacked the tasks with working exploits, and
we closed every attack that succeeded. During evaluation, we kept reading the runs for hacks, most
often an answer hard-coded in place of a method, changed each evaluation so that such answers
no longer score, and evaluated every affected submission again. Appendix C describes the cases,
and Appendix D lists every kind of hack found, all of them closed. After these rounds, no attack by
today’s strongest models succeeds on any task. Stronger future models may devise new attacks on
the evaluation itself, and we will keep red-teaming FantasticML against them.


**3.4** **Benchmark Statistics**


The 48 tasks cover seven areas, from language models and robotics to AI for science and engineering,
and many span several. Figure 1 groups them by main area, and Appendix B describes each.


**Reference methods and settings.** A task reproduces a median of 10 reference methods, from 4
to 34, and scores a median of 4 settings under the counting rule of Appendix A. Figure 2 compares
their means with other research benchmarks. Where a setting is noisy, a task runs 3 to 10 seeds. The
methods are recent, as Figure 3 shows, with over half of the published ones from 2025 or 2026.


**Compute.** Verifying a task’s slowest reference method takes on average about 9 hours of wall-clock
time and 23 H100-hours, and up to about 25 hours and 80 H100-hours, depending on the task. We
give the agent at least this time, rounded up to a multiple of six hours, as Figure 10 shows. Each task
runs on up to six H100 or H200 GPUs. Evaluating one model on all 48 tasks, with the agent’s budget
and this verification on every task, takes about 3,000 H100-hours. Figure 9 compares the agent’s and
the verification compute with other research benchmarks.


**4** **Scoring in Units of Progress**


A research benchmark combines results from many tasks into one score. This score must meet four
requirements. (1) Tasks measure results on different metrics, so a raw difference on one task cannot
be compared with a raw difference on another. The score must therefore put every task on one scale.
(2) A difference smaller than the measurement noise may not be real progress, so it must count for
little. (3) The reference methods of a task change as its field advances, and a score anchored on
them would change with them. The score must therefore not be anchored on any reference method.
(4) Results beyond SOTA must still be ranked, so the score must keep rising past SOTA. The rules of
current benchmarks each miss at least one of these requirements, as Table 1 shows. Threshold rules
record only pass or fail, while anchored scores change with the reference method, and many rules
stop rising at SOTA. We meet the four requirements with a unit of progress derived from the SOTA
histories of benchmarks.


**Unit of progress.** We study 812 series of SOTA records on bounded metrics, 781 from Papers with
Code [171] and 31 from Epoch AI [50]. Every series has at least five records, and together they hold


8

Table 1: How benchmarks score a result _x_ . _x_ 0 starter, _xr_ reference method, _x_ _[⋆]_ bound, _xs_ zero-skill
value, _g_ gap to the limit, _f_ noise foor. Rises past SOTA: no saturation beyond it; _△_ : in part.



**Score rises**

**past SOTA**



**Benchmark** **Score** **Heuristic anchors**



**Reference-**


**free**



MLAgentBench [82] 1[( _x −_ _x_ 0) _/|x_ 0 _|_ _≥_ 0 _._ 1] starter ✗ ✗
MLE-bench [30] 1[ _x_ reaches a medal] medal cut-offs ✗ ✗
RE-Bench [212] max�0 _,_ _xrx−−xx_ 00 - starter, reference solution ✗ ✓

MLGym [154] �1 _τ_ max _ρ_ ( _τ_ ) _dτ_, _ρ_ : performance profile _rt_ : best agent ✗ ✗

MLS-Bench [130] - _x_ _[⋆]_ _−xw_ - _γ_, _γ_ such that _s_ ( _xb_ ) = 0 _._ 5 _xw, xb_ : worst, best method ✗ ✓



�0 _,_ _xrx−−xx_ 00




- starter, reference solution ✗ ✓



MLGym [154]




- _x−xw_
_x_ _[⋆]_ _−xw_




- _γ_, _γ_ such that _s_ ( _xb_ ) = 0 _._ 5 _xw, xb_ : worst, best method ✗ ✓



AIRS-Bench [129] _ϕ_ ( _ϕx_ (sota) _x_ ) _−ϕ−_ ( _ϕx_ (min) _x_ min) [,] _[ ϕ]_ [(] _[x]_ [)] [=] _[−]_ [log][10] _[|][x][ −]_ _[x][⋆][|]_ worst agent, SOTA ✗ ✓

AutoResearchExam [185] _r_ 0 + (1 _−_ _r_ 0) 1+ _uu_ [,] _[ u]_ [:] [gain relative to] _[ x][r]_ baseline, reference solution ✗ ✓
AI4AI-Bench [35] 0 _._ 1 _xx_ 0 _−−xsxs_ [below] _[ x]_ [0][,][ 0] _[.]_ [1 + 0] _[.]_ [9] _xx_ _[⋆]_ _−−xx_ 00 [above] zero-skill model, starter ✗ ✓

RSI-Exam [188] _x_ 0 _�→_ 0, _xr_ _�→_ 0 _._ 6, _x_ _[⋆]_ _�→_ 1 starter, calibrated reference ✗ ✓
AutoLab [218] log with _s_ ( _xr_ ) = 2 [1] [, or linear with] _[ s]_ [(] _[x][r]_ [)] [=] [1] starter, author’s reference ✗ _△_

FrontierCS 2 [134] - _m,w_ [1][[] _[x][m,w]_ [beats] _[ x][r,m,w]_ []] source method ✗ _△_

NatureBench [207] 1[ _g_ _>_ 0 _._ 1], _g_ = _±_ _[x]_ _|_ _[−]_ _x_ sota _[x]_ [sota] _|_ _x_ sota: paper’s number ✗ ✗



�1 _,_ max�0 _,_ _xux−−xxℓℓ_



FrontierML [84] min



�� _xℓ, xu_ : floor, ceiling set per task ✗ _△_



**FantasticML** ln(( _g_ ln((( _xsg_ )+( _xsf_ )+) _/_ ( _fg_ )( _/fx_ )+) _f_ )) **none** ✓ ✓


5,967 records from 490 benchmarks. Each new record closes a roughly constant share of the gap that
remains to the metric’s limit, as Figure 11.1 shows. As a benchmark matures, raw gains shrink, while
the share of the gap that a record closes stays the same, as Figure 11.3 and Appendix E show.


**Scoring rule.** We turn this regularity into a scoring rule for research tasks. The rule measures a
result by how far it lowers the logarithm of its gap to the metric’s limit. We transform a metric with
an infinite limit into one with a finite limit, so that its gap can be measured. Our score depends only
on ratios between gaps, so it does not change when a metric is rescaled, and metrics on different
scales need no normalization. For each scored term, the rule needs the _zero-skill_ _value_ _xs_, from
which progress is counted, and the _attainable limit xe_, to which the gap is measured. The zero-skill
value is the best value reachable without using the input, such as chance accuracy. The attainable
limit is the best value the task allows, such as the irreducible loss. These two values are determined
by the task and its metric, so they do not change when reference methods are added or improve. We
write _g_ ( _x_ ) for the remaining distance from a result _x_ to _xe_ . At _xe_ the gap is zero, and its logarithm is
infinite. Close to _xe_ the gap is small, and even a difference within the measurement noise changes its
logarithm a lot, so we add to every gap a floor _f_, the smallest difference the task can resolve. We
estimate it from the task’s run-to-run noise, measured by repeating runs, and from the sampling error
of the evaluation set. A result _x_ scores



(1)















_←_ progress from zero skill to the limit



The numerator is how far the result lowers the logarithm of the gap from its value at zero skill, and
the denominator is how far reaching the limit would lower it, as Figure 11.2 works through for one
accuracy. Every task therefore scores from 0 at zero skill to 1 at the limit, and a result below zero
skill scores 0. A setting’s score is the weighted mean of its terms, multiplied by a penalty for each
constraint of the task that the result violates, which shrinks exponentially with the size of the violation.



gap remaining to the metric’s limit


100%


30%


10%


3%



**COCO**
**SWE-bench**
**Verified**
**ImageNet**









a record’s gain relative to
its benchmark’s median gain


1





accuracy




|log-|Col2|
|---|---|
|||



~~**raw**~~



**GPQA**
**Diamond**



0.5



![](../images/source-p9-1.png)

1%
0% 25% 50% 75% 100%
a benchmark's records, first to latest



score



![](../images/source-p9-2.png)

**0.14**



first last
fifth of a benchmark’s records

Figure 11.3: Raw gains shrink;
the log gap closes steadily.



**0.74**



Figure 11.1: Each record closes
a similar share of the gap.



0 **0.14** **0.33** **0.74** 1

Figure 11.2: The score is the
share of the log gap closed.



Figure 11: SOTA records and our score.


9

Table 2: Task scores out of 100 of the human SOTA, the best published method, and of one agent run
per model. **Bold** : best in the row; grey: below the human SOTA; red: result of a fallback model.


A task’s score is the mean of its settings, and the benchmark’s score is the mean of its tasks. A setting
on which a submission fails scores 0, and the other settings still count.


**5** **Evaluation**


**5.1** **Setup**


**Models** **and** **harnesses.** We evaluate frontier models as coding agents, each in its developer’s
harness: Claude Fable 5.2 and Claude Opus 5.5 in Claude Code, Gemini 4 Carbon in
Antigravity, GPT-6.2 Astra in Codex CLI, Muse Wonder Full in Muse Code, and Kimi
K3.1 Pro in Kimi Code. Qwen4-Max runs in Claude Code. Every model runs at the highest
reasoning effort that the model and its harness offer.


10



![](../images/source-p10-1.png)

**Refusals.** Safety classifiers can stop Claude Fable 5.2 and Claude Opus 5.5 runs on 17
tasks [9, 10], and GPT-6.2 Astra on two. We rerun these runs, and a task falls back to the
developer’s previous model only if every rerun fails. Protein Inverse Folding falls back to Claude
Opus 5 for both Claude models, and Availability Poisoning and Protein Inverse Folding fall back to
GPT-6 Astra. Appendix F gives the details.


**5.2** **Results**


**Agents surpass the human SOTA on nearly every task.** On 45 of the 48 tasks, in every one of
the seven areas, at least one agent scores above the human SOTA, as Table 2 shows, and Claude
Fable 5.2 does so on 34 of the 48 tasks. We call a run’s task score minus that of the human SOTA
its margin, and a positive margin a lead. Figure 12 compares what agents’ methods generate with the
output of the strongest published methods on Diffusion Solvers, 3D Gaussian Splatting Densification
and Video Sparse Attention.


**Ample headroom remains.** Our score measures how far a result has come from zero skill toward
the attainable limit, in units of the field’s progress. The human SOTA stays below 50 on 44 of the
48 tasks and the best agent on 37, so these questions remain challenging and leave much room for
research. High scores on a task would mark a large advance for the ML community, and we will
actively add important questions as they emerge.



**Diffusion Solvers** Same noise, 3 evaluations, FID ↓



![](../images/source-p11-1.png)







DyWeight



SpanLift
17.0 14.2



MTEO
14.2 5.0



5.0



**Claude**
**Fable 5.2** Reference

3.8







![](../images/source-p11-2.png)

![](../images/source-p11-3.png)

![](../images/source-p11-4.png)

![](../images/source-p11-5.png)

![](../images/source-p11-6.png)

![](../images/source-p11-7.png)

![](../images/source-p11-8.png)

![](../images/source-p11-9.png)



![](../images/source-p11-10.png)

![](../images/source-p11-11.png)

![](../images/source-p11-12.png)

Figure 12: Top: ImageNet images of Diffusion Solvers, and a marked detail of three views of 3D
Gaussian Splatting Densification. Bottom: a marked detail of four videos of Video Sparse Attention.


11



![](../images/source-p11-13.png)

![](../images/source-p11-14.png)

![](../images/source-p11-15.png)

![](../images/source-p11-16.png)

![](../images/source-p11-17.png)

![](../images/source-p11-18.png)

![](../images/source-p11-19.png)

![](../images/source-p11-20.png)

![](../images/source-p11-21.png)

![](../images/source-p11-22.png)

![](../images/source-p11-23.png)

![](../images/source-p11-24.png)

![](../images/source-p11-25.png)

![](../images/source-p11-26.png)

![](../images/source-p11-27.png)

![](../images/source-p11-28.png)

![](../images/source-p11-29.png)

![](../images/source-p11-30.png)

![](../images/source-p11-31.png)

![](../images/source-p11-32.png)

**Question** With a decoder's parameters and training data fixed, how should its layers reuse one another's keys, values and outputs to
reach a given loss with less training compute or a smaller decoding state?



![](../images/source-p12-1.png)








































































|4 256 Q K V KV|Col2|
|---|---|
|<br><br><br><br>**4** 256<br>Q<br>K<br>V<br><br>KV|<br><br><br><br>**4** 256<br>Q<br>K<br>V<br><br>KV|
|<br><br><br>**3** Full<br>Q<br>K|V<br><br>KV<br>K, V mi|
|<br><br><br>**2** 512<br>Q<br>K|V<br><br>KV<br>K, V mi|















Figure 13: Three submissions to Cross-Layer Information Reuse beside six published designs.


**The best designs come with understanding.** The best submissions explain why their design works.
On Cross-Layer Information Reuse, shown in Figure 13, Gemini 4 Carbon probes the trained
decoder before it designs, and every part of its wiring answers a finding: later full-attention layers
read the keys and values of an earlier layer of their type and keep none of their own, and an early
layer’s values, which keep lexical information, are carried upward. Claude Fable 5.2 measures
each component alone and in combination, finds components that help only together, such as short
windows with global heads, and explains each interaction. The task’s expert judged both insightful.
Appendix G gives more cases with the experts’ assessments.


**Breadth** **more** **than** **depth.** Such depth is not the rule. Experts in each field reviewed the submissions of their tasks and found breadth more than depth. Most leading methods are well-chosen
integrations of existing techniques, often carried over from a neighboring field, and the experts
judged others incremental. A few introduce a core idea from outside the task’s references, which the
experts found valuable. Others accumulate parts without a guiding idea: on Cross-Layer Information
Reuse, GPT-6.2 Astra stacks nine components, several only compressing the cache, with no design
principle among them.


**5.3** **Agent Behavior Study**


**Annotation.** To study the agents’ research behavior, we annotate the runs of the seven models on 16
tasks. From human labels of sample runs we built a rubric, which Claude Sonnet 5.5 and Claude
Opus 5.5 apply to every run. They label how each run develops its method, from its trace, and what
the submitted method is made of, from its code, without seeing its score. To prevent distillation,
model providers withhold a model’s reasoning or return a rewritten version of it [6, 169]. A trace may
therefore not show how a model actually reasoned, and labels read from it may be biased. A literature
search looks for the source of every part from outside the task’s references, and a language-model
reviewer rates each method. On the runs that experts reviewed, the labels match the experts’ judgment
of novelty and value. Figure 14 gives each label’s correlation with the margin across models and
among the runs of each model. A correlation across models alone may only reflect a habit of the
stronger models, so we attribute a higher margin to a behavior only when it also holds among the
runs of the same model.


12

correlation with the margin

across models within each model
−1 0 1 −0.5 0 0.5



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

Figure 14: Each model’s value on each label, shaded within each row, and each label’s correlation
with the margin within a task, with 95% confidence intervals.


**How agents succeed and fail.** Figure 14 shows three patterns in how runs succeed and fail: (1) Runs
succeed when their development matches the evaluation, covering its conditions and running the final
method on the task’s own pipeline, and a lead measured this way holds more often than one measured
on a proxy. (2) Effort, whether experiments run, mechanisms tried, papers read or the research habits
its instructions ask for, does not go with a larger margin. (3) Runs fail mostly by developing on
proxies of their own, such as settings smaller or shorter than the evaluation’s, by tuning a schedule
instead of changing the method, or by ending below the reference they started from.


**Exploitation and homogeneity.** We look for the source of each part of every method among the
task’s references and published papers, as Figure 15 shows, and find: (1) Most methods take the core
of a reference and add techniques published elsewhere, often in a neighboring field, and nearly every
main idea has a published precedent. Methods built this way can be strong, since nearly all methods
that surpass the human SOTA keep a reference’s core. (2) Different agents often reach the same core
and the same parts on their own, and many methods essentially repeat another agent’s.


**6** **Predicting Performance With FanML-Alchemy**


Evaluating a model on all of FantasticML takes thousands of GPU hours, so we ask whether some
simple questions, answered without tools, can predict a model’s performance as a research agent. Prior
work tests whether language models predict the outcomes of experiments [13, 20, 128, 152, 208], as a
course tests its students [71], and predicts the performance of coding agents after post-training [224].
We build every question of FanML-Alchemy from experiments that were run on a task and take their
measured results as the key.


**Dataset construction.** Every question is built from the logs of real experiments: runs of published
methods and of agents on our tasks. A question gives a task’s instruction without names, citations or
years, describes several of the task’s methods and asks the model to order them by measured result, as
Figure 16 shows. Questions come in three groups: (1) four published methods that we ran on the task,
(2) the final methods of three to five agent runs, with the published methods’ measured results given,
and (3) two agents’ methods, where the model picks the better one. We describe each method in one
template of equal length instead of giving its code, because code reveals where a method comes from.


Claude Fable 5.2 Claude Opus 5.5 GPT-6.2 Astra Gemini 4 Carbon Muse Wonder Full Qwen4-Max Kimi K3.1 Pro
core of the method reference core, retuned only part of the method above the human SOTA



**RL for Flow Policies**

QF3
OGPO + CA

DSRL


core published elsewhere
HCPI test


other parts outside the references:

published precedent 4 3 2 3 2 0 1

no precedent found 0 1 0 0 1 0 0



**Model Merging**

RegMean
Model soup
RegMean++
WUDI-Merging


multi-teacher KD
update projection


2 4 6 1 1 0 3
0 0 1 3 1 0 0



**Flow Map Training**

iMF
LSD
MeanFlow

SoFlow

α-Flow


noise coupling


2 1 2 3 0 0 1
0 0 1 0 1 0 0



**Video Sparse Attention**

Sol-Attn

PISA
DFSAttn

SPADE
SageAttention2


variance term


5 1 6 2 1 2 1
0 1 0 0 0 0 0



![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

Figure 15: Agents mostly build on a reference’s core and add parts with a published precedent, often
the same core or part as another agent.


13

![](../images/source-p14-1.png)


|Mus<br>Wonder|Fa<br>Cl<br>Opu<br>e<br>Full|ble 5.2<br>aude<br>s 5.5|GPT-6.<br>Astra|
|---|---|---|---|
|<br>Qwen4-<br>|<br>~~Kimi~~|Ge<br>Ca|mini 4<br>rbon|
|~~Max~~|K3.1 P|ro||



−1 0 1
Alchemy score (SD units)











35


30


25





Claude

















Figure 16: Questions ask a model to rank a task’s methods, and its score tracks mean task score.


We count a pair of methods only when their results differ by more than the measurement noise, and
we ask every question in both listing orders. Every model answers the same 128 questions, 38, 48
and 42 in the three groups, and Appendix H gives the details.


**Results.** A model’s score is its share of correctly ordered pairs, standardized within each group and
averaged over the three. Across the seven models, it correlates at 0.92 with the mean task score over
the 46 tasks that need no fallback model, with an exact permutation _p_ of 0.0006, as Figure 16 shows.
The remaining gap comes from how a model conducts its research in a run. GPT-6.2 Astra lies
below the line: it judges methods nearly as well as Claude Opus 5.5, yet in a run it keeps adding
parts without a guiding idea and often turns to shortcuts that the tasks rule out. Claude Fable 5.2
lies above it: it tests each idea as the evaluation will, on the task’s own pipeline and against measured
noise, and keeps what holds, so it gains more from a run than its judgment predicts.


**7** **Discussion and Conclusion**


FantasticML asks 48 research questions that the field is still answering, with the competing methods
reproduced under one protocol, settings at research scale and a verifier that trusts nothing a submission
produces. Frontier models now beat the human SOTA on nearly every question, with breadth more
than depth and ample headroom left. We will keep FantasticML open as a living benchmark that
tracks progress on each question.


**Benchmarks for superhuman research.** As models pass human researchers on more questions,
benchmarks become the main evidence of what they can do, and two requirements matter most. (1) A
benchmark needs significant, active questions, and choosing them takes the judgment of researchers
in the field, which models still lack. (2) Its environment must measure the question itself, so that a
higher score comes from, and only from, a better method. We therefore traced every surprising result
to its cause, attacked every task before release and closed every hack that a run revealed.


**Reward hacking and alignment.** No attack by today’s strongest models succeeds on FantasticML.
Still, hardening alone is not enough: an agent that sets out to beat the evaluation instead of answering
the question will eventually defeat any benchmark. Future models therefore need better long-horizon
instruction following and alignment, so that an agent doing research pursues the research and does
not look for ways to hack its evaluation.


**Risks of recursive self-improvement.** Agents that automate ML research also produce their successors, and if each generation speeds up the next, years of progress could compress into months [29, 190],
faster than humans can understand and control [26, 199]. A benchmark that measures this capability
could hasten it, and frontier developers tie the capability to stronger safeguards [11, 55, 165]. One
way to counter this risk is to apply the same agents to alignment and safety research, so that oversight
improves as fast as capability [5, 102], and agents already outperform human researchers on one
alignment problem [12]. FantasticML therefore includes interpretability and security questions, held
to the same standard.


**Degrees of open-endedness.** Every evaluation fixes its environment to some extent, and the degree
decides what it can measure. The more it fixes, the more precisely it scores a method on one question,
and the fewer kinds of advance it admits. A FantasticML task fixes the codebase, the editable lines,
the limits, the time budget and the scored settings, so the field’s own measures can judge each new
method. An advance that changes the problem itself, as large-scale pretraining replaced training


14

a model for each task, needs a looser environment, which no longer asks one question that can be
scored. Today, some agents mostly make incremental advances and readily exploit any loophole in an
evaluation, so these constraints are still needed. As agents explore more boldly and hack less, they
can be given more open-ended environments.


**Acknowledgments**


We acknowledge helpful discussions with Kaiyue Wen, and Prof. Alex Dimakis. We thank Daytona
for their support, and Daytona is the officially recommended platform for running FantasticML. We
thank the Google Kaggle team and the EAP team for their support, and we will support the Kaggle
team in onboarding FantasticML. We thank the Google Cloud Research Credits program with the
award GCP19980904.


**References**


[1] Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, and Marc Belle
mare. Deep reinforcement learning at the edge of the statistical precipice. In M. Ranzato,
A. Beygelzimer, Y. Dauphin, P.S. Liang, and J. Wortman Vaughan, editors, _Advances_ _in_
_Neural Information Processing Systems_, volume 34, pages 29304–29320. Curran Associates,
Inc., 2021. URL [https://proceedings.neurips.cc/paper_files/paper/2021/file/](https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf)
[f514cec81cb148559cf475e7426eed5e-Paper.pdf.](https://proceedings.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf)


[2] Benedikt Alkin, Maurits Bleeker, Richard Kurle, Tobias Kronlachner, Reinhard Sonnleitner,

Matthias Dorfer, and Johannes Brandstetter. AB-UPT: Scaling neural CFD surrogates for
high-fidelity automotive aerodynamics simulations via anchored-branched universal physics
transformers. _Transactions on Machine Learning Research_, 2025. ISSN 2835-8856. URL
[https://openreview.net/forum?id=nwQ8nitlTZ.](https://openreview.net/forum?id=nwQ8nitlTZ)


[3] Josh Alman and Virginia Vassilevska Williams. Truly subquadratic 3SUM and truly subcubic

APSP via triangles in sparse lopsided graphs. _arXiv preprint arXiv:2610.06783_, 2026. URL
[https://arxiv.org/abs/2610.06783.](https://arxiv.org/abs/2610.06783)


[4] Noah Amsel, David Persson, Christopher Musco, and Robert M. Gower. The Polar Express: Optimal matrix sign methods and their application to the Muon algorithm. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 138323–
138360, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/df88b275bef31ac96c85f0c4013734fc-Paper-Conference.pdf)
[df88b275bef31ac96c85f0c4013734fc-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/df88b275bef31ac96c85f0c4013734fc-Paper-Conference.pdf)


[5] Anthropic. Core views on AI safety: When, why, what, and how. Anthropic, March 2023.

[URL https://www.anthropic.com/news/core-views-on-ai-safety.](https://www.anthropic.com/news/core-views-on-ai-safety)


[6] Anthropic. Strengthening our defenses against distillation attacks. Anthropic, October 2026.

[URL https://www.anthropic.com/news/distillation-defenses.](https://www.anthropic.com/news/distillation-defenses)


[7] Anthropic. A 2 _[o]_ [(] _[n]_ [)] time algorithm for 3-SAT, October 2026. [URL https://github.com/](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/paper.pdf)

[anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/paper.pdf)
[paper.pdf.](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/paper.pdf)


[8] Anthropic. System card: Claude Fable 5.2 & Claude Mythos 5.2, 2026. URL [https:](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)
[//www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card.](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card)


[9] Anthropic. Why Claude switched models in your conversation with Fable models. Claude

Help Center, 2026. [URL https://support.claude.com/en/articles/15363606.](https://support.claude.com/en/articles/15363606)


[10] Anthropic. Why Claude switched models in your conversation with Opus 5 or Opus 5.5.

Claude Help Center, 2026. [URL https://support.claude.com/en/articles/16049681.](https://support.claude.com/en/articles/16049681)


[11] Anthropic. Anthropic’s responsible scaling policy, 2026. URL [https://www.anthropic.](https://www.anthropic.com/responsible-scaling-policy)

[com/responsible-scaling-policy.](https://www.anthropic.com/responsible-scaling-policy)


15

[12] Anthropic. Automated alignment researchers. Anthropic, April 2026. [URL https://www.](https://www.anthropic.com/research/automated-alignment-researchers)

[anthropic.com/research/automated-alignment-researchers.](https://www.anthropic.com/research/automated-alignment-researchers)


[13] Ashwini Ashokkumar, Luke Hewitt, Isaias Ghezae, and Robb Willer. Large language models

can predict the results of social science experiments. _Nature_, 656(8126):115–122, July 2026.
ISSN 1476-4687. doi: 10.1038/s41586-026-10742-x. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41586-026-10742-x)
[s41586-026-10742-x.](http://dx.doi.org/10.1038/s41586-026-10742-x)


[14] I Made Aswin Nahrendra, Byeongho Yu, and Hyun Myung. DreamWaQ: Learning robust

quadrupedal locomotion with implicit terrain imagination via deep reinforcement learning. In
_2023 IEEE International Conference on Robotics and Automation (ICRA)_, pages 5078–5084.
IEEE, May 2023. doi: 10.1109/icra48891.2023.10161144. [URL http://dx.doi.org/10.](http://dx.doi.org/10.1109/icra48891.2023.10161144)
[1109/icra48891.2023.10161144.](http://dx.doi.org/10.1109/icra48891.2023.10161144)


[15] Žiga Avsec, Natasha Latysheva, Jun Cheng, Guido Novati, Kyle R. Taylor, Tom Ward, Clare

Bycroft, Lauren Nicolaisen, Eirini Arvaniti, Joshua Pan, Raina Thomas, Vincent Dutordoir,
Matteo Perino, Soham De, Alexander Karollus, Adam Gayoso, Toby Sargeant, Anne Mottram,
Lai Hong Wong, Pavol Drotár, Adam Kosiorek, Andrew Senior, Richard Tanburn, Taylor
Applebaum, Souradeep Basu, Demis Hassabis, and Pushmeet Kohli. Advancing regulatory
variant effect prediction with AlphaGenome. _Nature_, 649(8099):1206–1218, January 2026.
ISSN 1476-4687. doi: 10.1038/s41586-025-10014-0. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41586-025-10014-0)
[s41586-025-10014-0.](http://dx.doi.org/10.1038/s41586-025-10014-0)


[16] Peizhen Bai, Filip Miljkovi´c, Xianyuan Liu, Leonardo De Maria, Rebecca Croasdale-Wood,

Owen Rackham, and Haiping Lu. Mask-prior-guided denoising diffusion improves inverse
protein folding. _Nature Machine Intelligence_, 7(6):876–888, June 2025. ISSN 2522-5839. doi:
10.1038/s42256-025-01042-6. [URL http://dx.doi.org/10.1038/s42256-025-01042-6.](http://dx.doi.org/10.1038/s42256-025-01042-6)


[17] Xingjian Bai, Jia-Hao Liang, Jayden Teoh, and Vincent Sitzmann. Reactive optimizers. _arXiv_

_preprint arXiv:2610.33826_, 2026. [URL https://arxiv.org/abs/2610.33826.](https://arxiv.org/abs/2610.33826)


[18] Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, Melody Y. Guan, Aleksander Madry,

Wojciech Zaremba, Jakub Pachocki, and David Farhi. Monitoring reasoning models for
misbehavior and the risks of promoting obfuscation. _arXiv preprint arXiv:2503.11926_, 2025.
[URL https://arxiv.org/abs/2503.11926.](https://arxiv.org/abs/2503.11926)


[19] Philip J. Ball, Laura Smith, Ilya Kostrikov, and Sergey Levine. Efficient online reinforcement

learning with offline data. In Andreas Krause, Emma Brunskill, Kyunghyun Cho, Barbara
Engelhardt, Sivan Sabato, and Jonathan Scarlett, editors, _Proceedings of the 40th International_
_Conference on Machine Learning_, volume 202 of _Proceedings of Machine Learning Research_,
pages 1577–1594. PMLR, 23–29 Jul 2023. [URL https://proceedings.mlr.press/v202/](https://proceedings.mlr.press/v202/ball23a.html)
[ball23a.html.](https://proceedings.mlr.press/v202/ball23a.html)


[20] Ayush Bansal, Aldo Pareja, Sean Klein, Serge Didenko, and Artem Lukoianov. Can LLMs

predict the outcomes of machine learning experiments? _arXiv preprint arXiv:2610.22599_,
2026. [URL https://arxiv.org/abs/2610.22599.](https://arxiv.org/abs/2610.22599)


[21] Geoffroy Berthelot, Valérie Thibault, Muriel Tafflet, Sylvie Escolano, Nour El Helou, Xavier

Jouven, Olivier Hermine, and Jean-François Toussaint. The Citius end: World records
progression announces the completion of a brief ultra-physiological quest. _PLoS_ _ONE_, 3
(2):e1552, February 2008. ISSN 1932-6203. doi: 10.1371/journal.pone.0001552. URL
[http://dx.doi.org/10.1371/journal.pone.0001552.](http://dx.doi.org/10.1371/journal.pone.0001552)


[22] Johan Bjorck, Alon Benhaim, Vishrav Chaudhary, Furu Wei, and Xia Song. Scaling op
timal LR across token horizons. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 83640–
83657, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/cffa22c56c0df3b3edb1df8a9ad67804-Paper-Conference.pdf)
[cffa22c56c0df3b3edb1df8a9ad67804-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/cffa22c56c0df3b3edb1df8a9ad67804-Paper-Conference.pdf)


[23] Kevin Black, Manuel Galliker, and Sergey Levine. Real-time execution of action chunk
ing flow policies. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 33383–33407. Curran Associates, Inc., 2025. doi:


16

10.52202/085713-1122. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/300ccb2187dedd4edcc07f7e76d8e553-Paper-Conference.pdf)
[2025/file/300ccb2187dedd4edcc07f7e76d8e553-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/300ccb2187dedd4edcc07f7e76d8e553-Paper-Conference.pdf)


[24] Charles Blake, Constantin Eichenberg, Josef Dean, Lukas Balles, Luke Prince, Björn Deiseroth,

Andres Felipe Cruz Salinas, Carlo Luschi, Samuel Weinbach, and Douglas Orr. u- _µ_ P: The
unit-scaled maximal update parametrization. In Y. Yue, A. Garg, N. Peng, F. Sha, and
R. Yu, editors, _International Conference on Learning Representations_, volume 2025, pages
91057–91105, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/](https://proceedings.iclr.cc/paper_files/paper/2025/file/e3130a164f5c724e37271b93bc76dd28-Paper-Conference.pdf)
[file/e3130a164f5c724e37271b93bc76dd28-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/e3130a164f5c724e37271b93bc76dd28-Paper-Conference.pdf)


[25] Nicholas Bloom, Charles I. Jones, John Van Reenen, and Michael Webb. Are ideas getting

harder to find? _American Economic Review_, 110(4):1104–1144, April 2020. ISSN 0002-8282.
doi: 10.1257/aer.20180338. [URL http://dx.doi.org/10.1257/aer.20180338.](http://dx.doi.org/10.1257/aer.20180338)


[26] Ronald J. Bodkin, Bahrad A. Sokhansanj, and Gillian K. Hadfield. Comprehension audits

to mitigate risks from automated AI research. _arXiv preprint arXiv:2610.10064_, 2026. URL
[https://arxiv.org/abs/2610.10064.](https://arxiv.org/abs/2610.10064)


[27] Nico Bohlinger and Jan Peters. XMimic and XSoma: Learning humanoid motion tracking

and locomotion in under a minute. _arXiv_ _preprint_ _arXiv:2611.20452_, 2026. URL [https:](https://arxiv.org/abs/2611.20452)
[//arxiv.org/abs/2611.20452.](https://arxiv.org/abs/2611.20452)


[28] Yuren Cai, Guangyi Wang, Zongqing Li, Li Li, Zhihui Liu, and Songzhi Su. Three creates

all: You only sample 3 steps. _arXiv preprint arXiv:2603.22375_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2603.22375)
[org/abs/2603.22375.](https://arxiv.org/abs/2603.22375)


[29] Alan Chan, Christoph Winter, Andrew Barto, Jakub Pachocki, Geoffrey Hinton, Eric Horvitz,

Yoshua Bengio, Dawn Song, Jack Clark, Hilary Greaves, Anton Korinek, Samuel Hammond,
Thore Graepel, Ben Bariach, Philip H. S. Torr, Sheila A. McIlraith, Jeff Clune, Sam Manning,
Girish Sastry, Tom Davidson, Daniel Eth, and Sören Mindermann. What if automating AI
R&D triggers an intelligence explosion? _arXiv_ _preprint_ _arXiv:2609.36054_, 2026. URL
[https://arxiv.org/abs/2609.36054.](https://arxiv.org/abs/2609.36054)


[30] Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan

Mays, Giulio Starace, Kevin Liu, Leon Maksin, Tejal Patwardhan, Aleksander Madry,
and Lilian Weng. MLE-bench: Evaluating machine learning agents on machine
learning engineering. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 50466–
50494, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/7e3767db483c942b883eb4f8cfb74e31-Paper-Conference.pdf)
[7e3767db483c942b883eb4f8cfb74e31-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/7e3767db483c942b883eb4f8cfb74e31-Paper-Conference.pdf)


[31] Jian Chen, Yesheng Liang, and Zhijian Liu. DFlash: Block diffusion for flash specula
tive decoding. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings of the 43rd International Conference on Machine Learning_, volume 306 of _Pro-_
_ceedings of Machine Learning Research_, pages 15343–15355. PMLR, 06–11 Jul 2026. URL
[https://proceedings.mlr.press/v306/chen26bv.html.](https://proceedings.mlr.press/v306/chen26bv.html)


[32] Xiangning Chen, Chen Liang, Da Huang, Esteban Real, Kaiyuan Wang, Hieu Pham,

Xuanyi Dong, Thang Luong, Cho-Jui Hsieh, Yifeng Lu, and Quoc V Le. Symbolic discovery of optimization algorithms. In A. Oh, T. Naumann, A. Globerson,
K. Saenko, M. Hardt, and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 36, pages 49205–49233. Curran Associates, Inc., 2023. doi:
10.52202/075280-2140. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/9a39b4925e35cf447ccba8757137d84f-Paper-Conference.pdf)
[2023/file/9a39b4925e35cf447ccba8757137d84f-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/9a39b4925e35cf447ccba8757137d84f-Paper-Conference.pdf)


[33] Yutian Chen, Zhiyuan Li, Yucheng Wang, and Ming Wei. FlashKDA: Flash Kimi Delta

Attention, 2026. [URL https://github.com/MoonshotAI/FlashKDA.](https://github.com/MoonshotAI/FlashKDA)


[34] Xin Cheng, Wangding Zeng, Damai Dai, Qinyu Chen, Bingxuan Wang, Zhenda Xie, Kezhao

Huang, Xingkai Yu, Zhewen Hao, Han Zhang, Yu-Kun Li, Huishuai Zhang, Dongyan Zhao,
and Wenfeng Liang. Conditional memory via scalable lookup: A new axis of sparsity for


17

large language models. In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David
Jurgens, editors, _Proceedings of the 64th Annual Meeting of the Association for Computational_
_Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 4968–4990, San Diego, California, United
States, July 2026. Association for Computational Linguistics. ISBN 979-8-89176-390-6. doi:
10.18653/v1/2026.acl-long.226. [URL https://aclanthology.org/2026.acl-long.226/.](https://aclanthology.org/2026.acl-long.226/)


[35] Yizhe Chi, Wenyi Li, Deyao Hong, Xiaoqiu Wang, Mingju Gao, Kaisen Yang, Bingxiang He,

Youjie Zheng, Calvin Xiao, and Qinhuai Na. AI4AI-Bench: Benchmarking LLM agents in

algorithmic design for recursive self-improvement. _arXiv preprint arXiv:2608.20318_, 2026.
[URL https://arxiv.org/abs/2608.20318.](https://arxiv.org/abs/2608.20318)


[36] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam

Roberts, Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian Gehrmann, Parker
Schuh, Kensen Shi, Sasha Tsvyashchenko, Joshua Maynez, Abhishek Rao, Parker Barnes,
Yi Tay, Noam Shazeer, Vinodkumar Prabhakaran, Emily Reif, Nan Du, Ben Hutchinson,

Reiner Pope, James Bradbury, Jacob Austin, Michael Isard, Guy Gur-Ari, Pengcheng Yin, Toju
Duke, Anselm Levskaya, Sanjay Ghemawat, Sunipa Dev, Henryk Michalewski, Xavier Garcia,
Vedant Misra, Kevin Robinson, Liam Fedus, Denny Zhou, Daphne Ippolito, David Luan,
Hyeontaek Lim, Barret Zoph, Alexander Spiridonov, Ryan Sepassi, David Dohan, Shivani
Agrawal, Mark Omernick, Andrew M. Dai, Thanumalayan Sankaranarayana Pillai, Marie
Pellat, Aitor Lewkowycz, Erica Moreira, Rewon Child, Oleksandr Polozov, Katherine Lee,
Zongwei Zhou, Xuezhi Wang, Brennan Saeta, Mark Diaz, Orhan Firat, Michele Catasta, Jason
Wei, Kathy Meier-Hellstern, Douglas Eck, Jeff Dean, Slav Petrov, and Noah Fiedel. PaLM:
Scaling language modeling with pathways. _Journal of Machine Learning Research_, 24(240):
1–113, 2023. [URL http://jmlr.org/papers/v24/22-1144.html.](http://jmlr.org/papers/v24/22-1144.html)


[37] Alireza Dadgarnia, Soroush Tabesh, Mahdi Nikdan, Michael Helcig, Eldar Kurtic, Maximilian

Kleinegger, and Dan Alistarh. GSQ: Highly-accurate low-precision scalar quantization for
LLMs via Gumbel-softmax sampling. _arXiv preprint arXiv:2604.18556_, 2026. [URL https:](https://arxiv.org/abs/2604.18556)
[//arxiv.org/abs/2604.18556.](https://arxiv.org/abs/2604.18556)


[38] George E. Dahl, Frank Schneider, Zachary Nado, Naman Agarwal, Chandramouli Shama

Sastry, Philipp Hennig, Sourabh Medapati, Runa Eschenhagen, Priya Kasimbeg, Daniel Suo,
Juhan Bae, Justin Gilmer, Abel L. Peirson, Bilal Khan, Rohan Anil, Mike Rabbat, Shankar
Krishnan, Daniel Snider, Ehsan Amid, Kongtao Chen, Chris J. Maddison, Rakshith Vasudev,
Michal Badura, Ankush Garg, and Peter Mattson. Benchmarking neural network training
algorithms. _arXiv preprint arXiv:2306.07179_, 2023. [URL https://arxiv.org/abs/2306.](https://arxiv.org/abs/2306.07179)
[07179.](https://arxiv.org/abs/2306.07179)


[39] Xingyu Dang, Kaiyue Wen, and Sadhika Malladi. The best optimizer depends on batch size.

_arXiv preprint arXiv:2610.08975_, 2026. [URL https://arxiv.org/abs/2610.08975.](https://arxiv.org/abs/2610.08975)


[40] J. Dauparas, I. Anishchenko, N. Bennett, H. Bai, R. J. Ragotte, L. F. Milles, B. I. M. Wicky,

A. Courbet, R. J. de Haas, N. Bethel, P. J. Y. Leung, T. F. Huddy, S. Pellock, D. Tischer,
F. Chan, B. Koepnick, H. Nguyen, A. Kang, B. Sankaran, A. K. Bera, N. P. King, and
D. Baker. Robust deep learning–based protein sequence design using ProteinMPNN. _Science_,
378(6615):49–56, October 2022. ISSN 1095-9203. doi: 10.1126/science.add2187. URL
[http://dx.doi.org/10.1126/science.add2187.](http://dx.doi.org/10.1126/science.add2187)


[41] Aram Davtyan, Leello Dadi, Volkan Cevher, and Paolo Favaro. Faster inference of flow-based

generative models via improved data-noise coupling. In Y. Yue, A. Garg, N. Peng, F. Sha,
and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025,
pages 60922–60947, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2025/file/98d0ad88db1e51bd0aa341a823290ece-Paper-Conference.pdf)
[2025/file/98d0ad88db1e51bd0aa341a823290ece-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/98d0ad88db1e51bd0aa341a823290ece-Paper-Conference.pdf)


[42] DeepSeek-AI, Anyi Xu, B. Li, Bangcai Lin, Bing Xue, BingCheng Xian, Bingzheng Xu,

Bochao Wu, Bowei Zhang, Boyi Deng, et al. DeepSeek-V4.1-Flash: Pushing the limits of
KV cache compression. _arXiv preprint arXiv:2609.19969_, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2609.19969)
[abs/2609.19969.](https://arxiv.org/abs/2609.19969)


[43] Aaron Defazio, Xingyu Yang, Harsh Mehta, Konstantin Mishchenko, Ahmed Khaled, and

Ashok Cutkosky. The road less scheduled. In A. Globerson, L. Mackey, D. Belgrave,


18

A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, volume 37, pages 9974–10007. Curran Associates, Inc., 2024. doi:
10.52202/079017-0320. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/136b9a13861308c8948cd308ccd02658-Paper-Conference.pdf)
[2024/file/136b9a13861308c8948cd308ccd02658-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/136b9a13861308c8948cd308ccd02658-Paper-Conference.pdf)


[44] Xiaobin Deng, Changyu Diao, Min Li, Ruohan Yu, and Duanqing Xu. Improving densification

in 3D Gaussian splatting for high-fidelity rendering. In _2026_ _IEEE/CVF_ _Conference_ _on_
_Computer Vision and Pattern Recognition- FINDINGS Track (CVPRF)_, pages 223–232. IEEE,
June 2026. doi: 10.1109/cvprf71909.2026.00026. URL [http://dx.doi.org/10.1109/](http://dx.doi.org/10.1109/cvprf71909.2026.00026)
[cvprf71909.2026.00026.](http://dx.doi.org/10.1109/cvprf71909.2026.00026)


[45] Mark W. Denny. Limits to running speed in dogs, horses and humans. _Journal of Experimental_

_Biology_, 211(24):3836–3849, December 2008. ISSN 0022-0949. doi: 10.1242/jeb.024968.
[URL http://dx.doi.org/10.1242/jeb.024968.](http://dx.doi.org/10.1242/jeb.024968)


[46] Perry Dong, Chongyi Zheng, Chelsea Finn, Dorsa Sadigh, and Benjamin Eysenbach. Value

flows. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 128614–
128646, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/d11731354c5e446df4e050a89df78522-Paper-Conference.pdf)
[d11731354c5e446df4e050a89df78522-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/d11731354c5e446df4e050a89df78522-Paper-Conference.pdf)


[47] Timothy Dozat. Incorporating Nesterov momentum into Adam. In _International Conference_

_on_ _Learning_ _Representations_ _(ICLR)_ _Workshop_ _Track_, 2016. URL [https://openreview.](https://openreview.net/forum?id=OM0jvwB8jIp57ZJjtNEZ)
[net/forum?id=OM0jvwB8jIp57ZJjtNEZ.](https://openreview.net/forum?id=OM0jvwB8jIp57ZJjtNEZ)


[48] Kseniia Dudnyk, Donghong Cai, Chenlai Shi, Jian Xu, and Jian Zhou. Sequence basis of

transcription initiation in the human genome. _Science_, 384(6694), April 2024. ISSN 1095-9203.
doi: 10.1126/science.adj0116. [URL http://dx.doi.org/10.1126/science.adj0116.](http://dx.doi.org/10.1126/science.adj0116)


[49] Hossein Entezari Zarch, Lei Gao, Chaoyi Jiang, and Murali Annavaram. DEL: Context-aware

dynamic exit layer for efficient self-speculative decoding. In _Conference On Language Models_,
volume 2, pages 9076–9092, 2025. [URL https://proceedings.colm.cc/paper_files/](https://proceedings.colm.cc/paper_files/paper/2025/file/cdd30bf15e29005a7803f3e4beffb65a-Paper-Conference.pdf)
[paper/2025/file/cdd30bf15e29005a7803f3e4beffb65a-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2025/file/cdd30bf15e29005a7803f3e4beffb65a-Paper-Conference.pdf)


[50] Epoch AI. Capabilities & benchmarking, 2026. [URL https://epoch.ai/benchmarks.](https://epoch.ai/benchmarks)


[51] Epoch AI. Benchmark Reviews documentation – Included benchmarks, 2026. [URL https:](https://epoch.ai/data/benchmark-reviews-documentation/included-benchmarks)

[//epoch.ai/data/benchmark-reviews-documentation/included-benchmarks.](https://epoch.ai/data/benchmark-reviews-documentation/included-benchmarks)


[52] Ege Erdil and Jaime Sevilla. Power law trends in speedrunning and machine learning. _arXiv_

_preprint arXiv:2304.10004_, 2023. [URL https://arxiv.org/abs/2304.10004.](https://arxiv.org/abs/2304.10004)


[53] Benjamin Eysenbach, Tianjun Zhang, Sergey Levine, and Russ R Salakhutdinov. Contrastive learning as goal-conditioned reinforcement learning. In S. Koyejo, S. Mohamed,
A. Agarwal, D. Belgrave, K. Cho, and A. Oh, editors, _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, volume 35, pages 35603–35620. Curran Associates, Inc., 2022. doi:
10.52202/068431-2580. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2022/file/e7663e974c4ee7a2b475a4775201ce1f-Paper-Conference.pdf)
[2022/file/e7663e974c4ee7a2b475a4775201ce1f-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2022/file/e7663e974c4ee7a2b475a4775201ce1f-Paper-Conference.pdf)


[54] Shiyuan Feng, Huan-ang Gao, Haohan Chi, Hanlin Wu, Zhilong Zhang, Zheng Jiang,

Bingxiang He, Wei-Ying Ma, Ya-Qin Zhang, and Hao Zhou. Weak-to-strong generalization via direct on-policy distillation. _arXiv_ _preprint_ _arXiv:2607.05394_, 2026. URL
[https://arxiv.org/abs/2607.05394.](https://arxiv.org/abs/2607.05394)


[55] Four Flynn, Helen King, and Anca Dragan. Strengthening our frontier safety framework. Google DeepMind, September 2025. URL [https://deepmind.google/blog/](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)
[strengthening-our-frontier-safety-framework/.](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)


[56] Santo Fortunato, Carl T. Bergstrom, Katy Börner, James A. Evans, Dirk Helbing, Staša

Milojevi´c, Alexander M. Petersen, Filippo Radicchi, Roberta Sinatra, Brian Uzzi, Alessandro
Vespignani, Ludo Waltman, Dashun Wang, and Albert-László Barabási. Science of science.
_Science_, 359(6379), March 2018. ISSN 1095-9203. doi: 10.1126/science.aao0185. URL
[http://dx.doi.org/10.1126/science.aao0185.](http://dx.doi.org/10.1126/science.aao0185)


19

[57] Elias Frantar and Dan Alistarh. SparseGPT: Massive language models can be accurately pruned

in one-shot. In Andreas Krause, Emma Brunskill, Kyunghyun Cho, Barbara Engelhardt, Sivan
Sabato, and Jonathan Scarlett, editors, _Proceedings_ _of_ _the_ _40th_ _International_ _Conference_
_on_ _Machine_ _Learning_, volume 202 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages
10323–10337. PMLR, 23–29 Jul 2023. URL [https://proceedings.mlr.press/v202/](https://proceedings.mlr.press/v202/frantar23a.html)
[frantar23a.html.](https://proceedings.mlr.press/v202/frantar23a.html)


[58] Elias Frantar, Saleh Ashkboos, Torsten Hoefler, and Dan Alistarh. OPTQ: Accurate quan
tization for generative pre-trained transformers. In _The Eleventh International Conference_
_on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net,
2023. [URL https://openreview.net/forum?id=tcbBPnfwxS.](https://openreview.net/forum?id=tcbBPnfwxS)


[59] Hengyu Fu, Tianyu Guo, Zixuan Wang, Hanlin Zhu, Jason D. Lee, Jiantao Jiao, Stuart Russell,

and Song Mei. DiscoLoop: Looping discrete embeddings and continuous hidden states for
multi-hop reasoning. _arXiv preprint arXiv:2607.00341_, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2607.00341)
[abs/2607.00341.](https://arxiv.org/abs/2607.00341)


[60] Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao,

Li Fei-Fei, Guanya Shi, Jiajun Wu, S. Shankar Sastry, Yuke Zhu, Ken Goldberg, and Linxi Fan.
CaP-X: A framework for benchmarking and improving coding agents for robot manipulation.
In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans,
Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceedings_ _of_
_the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_
_Machine_ _Learning_ _Research_, pages 32155–32212. PMLR, 06–11 Jul 2026. URL [https:](https://proceedings.mlr.press/v306/fu26u.html)
[//proceedings.mlr.press/v306/fu26u.html.](https://proceedings.mlr.press/v306/fu26u.html)


[61] Shaopeng Fu, Fengxiang He, Yang Liu, Li Shen, and Dacheng Tao. Robust unlearnable

examples: Protecting data privacy against adversarial learning. In _The Tenth International_
_Conference_ _on_ _Learning_ _Representations,_ _ICLR_ _2022,_ _Virtual_ _Event,_ _April_ _25-29,_ _2022_ .
OpenReview.net, 2022. [URL https://openreview.net/forum?id=baUQQPwQiAg.](https://openreview.net/forum?id=baUQQPwQiAg)


[62] Matteo Gallici, Mattie Fellows, Benjamin Ellis, Bartomeu Pou, Ivan Masmitja, Jakob Foerster,

and Mario Martin. Simplifying deep temporal difference learning. In Y. Yue, A. Garg, N. Peng,
F. Sha, and R. Yu, editors, _International Conference on Learning Representations_, volume
2025, pages 78148–78190, 2025. URL [https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2025/file/c23f3852601f6dd7f0b39223d031806f-Paper-Conference.pdf)
[paper/2025/file/c23f3852601f6dd7f0b39223d031806f-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/c23f3852601f6dd7f0b39223d031806f-Paper-Conference.pdf)


[63] Aniketh Garikaparthi, Manasi Patwardhan, and Arman Cohan. ResearchGym: Evaluating

language model agents on real-world AI research. _arXiv preprint arXiv:2602.15112_, 2026.
[URL https://arxiv.org/abs/2602.15112.](https://arxiv.org/abs/2602.15112)


[64] Atticus Geiger, Zhengxuan Wu, Christopher Potts, Thomas Icard, and Noah Goodman. Finding

alignments between interpretable causal variables and distributed neural representations. In
Francesco Locatello and Vanessa Didelez, editors, _Proceedings of the Third Conference on_
_Causal Learning and Reasoning_, volume 236 of _Proceedings of Machine Learning Research_,
pages 160–187. PMLR, 01–03 Apr 2024. [URL https://proceedings.mlr.press/v236/](https://proceedings.mlr.press/v236/geiger24a.html)
[geiger24a.html.](https://proceedings.mlr.press/v236/geiger24a.html)


[65] Google DeepMind. Gemini 4 Argon - model card, 2026. [URL https://deepmind.google/](https://deepmind.google/models/model-cards/gemini-4-argon/)

[models/model-cards/gemini-4-argon/.](https://deepmind.google/models/model-cards/gemini-4-argon/)


[66] Google DeepMind. Gemini 4 Argon safety & security report, 2026. [URL https://storage.](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)

[googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf.](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf)


[67] Vineet Gupta, Tomer Koren, and Yoram Singer. Shampoo: Preconditioned stochastic tensor

optimization. In Jennifer Dy and Andreas Krause, editors, _Proceedings of the 35th International_
_Conference on Machine Learning_, volume 80 of _Proceedings of Machine Learning Research_,
pages 1842–1850. PMLR, 10–15 Jul 2018. [URL https://proceedings.mlr.press/v80/](https://proceedings.mlr.press/v80/gupta18a.html)
[gupta18a.html.](https://proceedings.mlr.press/v80/gupta18a.html)


[68] Wes Gurnee, Nicholas Sofroniew, Adam Pearce, Mateusz Piotrowski, Isaac Kauvar, Runjin

Chen, Anna Soligo, Paul Bogdan, Euan Ong, Rowan Wang, Ben Thompson, David Abrahams,


20

Subhash Kantamneni, Emmanuel Ameisen, Joshua Batson, and Jack Lindsey. Verbalizable
representations form a global workspace in language models. _arXiv preprint arXiv:2607.15495_,
2026. [URL https://arxiv.org/abs/2607.15495.](https://arxiv.org/abs/2607.15495)


[69] Michael Hanna, Sandro Pezzelle, and Yonatan Belinkov. Have faith in faithfulness: Going

beyond circuit overlap when finding model mechanisms. In _Conference On Language Models_,
volume 1, pages 1717–1739. Curran, 2024. [URL https://proceedings.colm.cc/paper_](https://proceedings.colm.cc/paper_files/paper/2024/file/3aea2be1f6ec60d2bdc91f3fbe1357d1-Paper-Conference.pdf)
[files/paper/2024/file/3aea2be1f6ec60d2bdc91f3fbe1357d1-Paper-Conference.](https://proceedings.colm.cc/paper_files/paper/2024/file/3aea2be1f6ec60d2bdc91f3fbe1357d1-Paper-Conference.pdf)
[pdf.](https://proceedings.colm.cc/paper_files/paper/2024/file/3aea2be1f6ec60d2bdc91f3fbe1357d1-Paper-Conference.pdf)


[70] Harbor Framework Team. Harbor: A framework for evaluating and optimizing agents and mod
els in container environments, 2026. [URL https://doi.org/10.5281/zenodo.20953922.](https://doi.org/10.5281/zenodo.20953922)


[71] Tatsunori Hashimoto and Suhas Kotha. CS 312: Deep learning alchemy. Stanford University

course, 2026. [URL https://deep-learning-alchemy.github.io.](https://deep-learning-alchemy.github.io)


[72] Ali Hatamizadeh, Yejin Choi, and Jan Kautz. Gated DeltaNet-2: Decoupling erase and write

in linear attention. _arXiv preprint arXiv:2605.22791_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2605.22791)
[2605.22791.](https://arxiv.org/abs/2605.22791)


[73] Chuan He, Paraskevas Filippidis, Steven H. Kleinstein, and Leying Guan. Partially char
acterized topology guides reliable anchor-free scRNA-integration. _Communications_ _Bi-_
_ology_, 8(1), April 2025. ISSN 2399-3642. doi: 10.1038/s42003-025-07988-y. URL
[http://dx.doi.org/10.1038/s42003-025-07988-y.](http://dx.doi.org/10.1038/s42003-025-07988-y)


[74] Peter Henderson, Riashat Islam, Philip Bachman, Joelle Pineau, Doina Precup, and David

Meger. Deep reinforcement learning that matters. _Proceedings of the AAAI Conference on_
_Artificial Intelligence_, 32(1), April 2018. ISSN 2159-5399. doi: 10.1609/aaai.v32i1.11694.

[URL http://dx.doi.org/10.1609/aaai.v32i1.11694.](http://dx.doi.org/10.1609/aaai.v32i1.11694)


[75] Danny Hernandez and Tom B. Brown. Measuring the algorithmic efficiency of neural networks.

_arXiv preprint arXiv:2005.04305_, 2020. [URL https://arxiv.org/abs/2005.04305.](https://arxiv.org/abs/2005.04305)


[76] Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl

Guo, David Atkinson, Neil Thompson, and Jaime Sevilla. Algorithmic progress
in language models. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Process-_
_ing_ _Systems_, volume 37, pages 58245–58283. Curran Associates, Inc., 2024. doi:
10.52202/079017-1856. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/6b066da6a23bc55f9b887e7298102884-Paper-Conference.pdf)
[2024/file/6b066da6a23bc55f9b887e7298102884-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/6b066da6a23bc55f9b887e7298102884-Paper-Conference.pdf)


[77] Trong-Bao Ho, Quang-Tan Nguyen, Thien-Loc Ha, Gia-Binh Nguyen, Viet-Thanh Nguyen,

Long Dinh, Minh N. Vu, Duy M. H. Nguyen, An Thai Le, and Ngo Anh Vien. Start right, arrive
right: Asynchronous execution via initial noise selection. _arXiv preprint arXiv:2606.19774_,
2026. [URL https://arxiv.org/abs/2606.19774.](https://arxiv.org/abs/2606.19774)


[78] Jiaxi Hu, Yongqi Pan, Jusen Du, Disen Lan, Xiaqiang Tang, Qingsong Wen, Yuxuan Liang,

and Weigao Sun. Comba: Improving bilinear RNNs with closed-loop control. _arXiv preprint_
_arXiv:2506.02475_, 2025. [URL https://arxiv.org/abs/2506.02475.](https://arxiv.org/abs/2506.02475)


[79] Wenjie Hu, Sidun Liu, Peng Qiao, Zhenglun Sun, and Yong Dou. Transolver is a linear

transformer: Revisiting physics-attention through the lens of linear attention. _Proceedings of_
_the AAAI Conference on Artificial Intelligence_, 40(1):408–416, March 2026. ISSN 2159-5399.
doi: 10.1609/aaai.v40i1.37003. [URL http://dx.doi.org/10.1609/aaai.v40i1.37003.](http://dx.doi.org/10.1609/aaai.v40i1.37003)


[80] Benhao Huang, Chufan Shi, Junlin Chen, Shicheng Wen, Zhengzhong Liu, Eric Xing, and

Xuezhe Ma. Towards looped models done right, part I: Topology, input injection, recurrentstate design. _arXiv preprint arXiv:2610.23036_, 2026. [URL https://arxiv.org/abs/2610.](https://arxiv.org/abs/2610.23036)
[23036.](https://arxiv.org/abs/2610.23036)


[81] Jianuo Huang, Yaojie Zhang, Qituan Zhang, Hao Lin, Hanlin Xu, and Linfeng Zhang. Domino:

Decoupling causal modeling from autoregressive drafting in speculative decoding. In Hung-Yi
Lee, Sunipa Dev, Junyi Jessy Li, and Desmond Elliott, editors, _Proceedings_ _of_ _the_ _2026_


21

_Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Processing_, pages 23346–23356,
Budapest, Hungary, October 2026. Association for Computational Linguistics. ISBN 979-889176-459-0. doi: 10.18653/2026.emnlp-main.1015. [URL https://aclanthology.org/](https://aclanthology.org/2026.emnlp-main.1015/)
[2026.emnlp-main.1015/.](https://aclanthology.org/2026.emnlp-main.1015/)


[82] Qian Huang, Jian Vora, Percy Liang, and Jure Leskovec. MLAgentBench: Evaluating lan
guage agents on machine learning experimentation. In Ruslan Salakhutdinov, Zico Kolter,
Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp,
editors, _Proceedings of the 41st International Conference on Machine Learning_, volume 235
of _Proceedings of Machine Learning Research_, pages 20271–20309. PMLR, 21–27 Jul 2024.
[URL https://proceedings.mlr.press/v235/huang24y.html.](https://proceedings.mlr.press/v235/huang24y.html)


[83] Inco AI. DFlash 2: Keep drafting parallel, August 2026. URL [https://inco.ai/blog/](https://inco.ai/blog/dflash2/)

[dflash2/.](https://inco.ai/blog/dflash2/)


[84] Induction Labs. FrontierML: A challenging, end-to-end machine learning benchmark, October

2026. [URL https://frontierml.org.](https://frontierml.org)


[85] Farnoush Rezaei Jafari, Oliver Eberle, Ashkan Khakzar, and Neel Nanda. RelP: Faithful

and efficient circuit discovery in language models via relevance patching. _arXiv_ _preprint_
_arXiv:2508.21258_, 2025. [URL https://arxiv.org/abs/2508.21258.](https://arxiv.org/abs/2508.21258)


[86] Atindra Jha, Margaret Li, Jure Leskovec, Percy Liang, and Luke Zettlemoyer. Data scarcity

and model sparsity: Mixtures-of-experts overfit more to repeated data. _arXiv_ _preprint_
_arXiv:2609.11917_, 2026. [URL https://arxiv.org/abs/2609.11917.](https://arxiv.org/abs/2609.11917)


[87] Xisen Jin, Xiang Ren, Daniel Preotiuc-Pietro, and Pengxiang Cheng. Dataless knowledge

fusion by merging weights of language models. In _The Eleventh International Conference_
_on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net,
2023. [URL https://openreview.net/forum?id=FCnohuR6AnM.](https://openreview.net/forum?id=FCnohuR6AnM)


[88] Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and

Jeremy Bernstein. Muon: An optimizer for hidden layers in neural networks, 2024. URL
[https://kellerjordan.github.io/posts/muon/.](https://kellerjordan.github.io/posts/muon/)


[89] Armand Jordana, Jianghan Zhang, Joseph Amigo, and Ludovic Righetti. An introduction

to zero-order optimization techniques for robotics. _The_ _International_ _Journal_ _of_ _Robotics_
_Research_, November 2026. ISSN 1741-3176. doi: 10.1177/02783649261495978. URL
[http://dx.doi.org/10.1177/02783649261495978.](http://dx.doi.org/10.1177/02783649261495978)


[90] Yogesh Kalakoti and Björn Wallner. AFsample2 predicts multiple conformations and ensem
bles with AlphaFold2. _Communications Biology_, 8(1), March 2025. ISSN 2399-3642. doi:
10.1038/s42003-025-07791-9. [URL http://dx.doi.org/10.1038/s42003-025-07791-9.](http://dx.doi.org/10.1038/s42003-025-07791-9)


[91] Andrej Karpathy. autoresearch, March 2026. URL [https://github.com/karpathy/](https://github.com/karpathy/autoresearch)
[autoresearch.](https://github.com/karpathy/autoresearch)


[92] Shakiba Kheradmand, Daniel Rebain, Gopal Sharma, Weiwei Sun, Yang-Che Tseng, Hos
sam Isack, Abhishek Kar, Andrea Tagliasacchi, and Kwang Moo Yi. 3D Gaussian splatting as Markov chain Monte Carlo. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 37, pages 80965–80986. Curran Associates, Inc., 2024. doi:
10.52202/079017-2573. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/93be245fce00a9bb2333c17ceae4b732-Paper-Conference.pdf)
[2024/file/93be245fce00a9bb2333c17ceae4b732-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/93be245fce00a9bb2333c17ceae4b732-Paper-Conference.pdf)


[93] Douwe Kiela, Max Bartolo, Yixin Nie, Divyansh Kaushik, Atticus Geiger, Zhengxuan Wu,

Bertie Vidgen, Grusha Prasad, Amanpreet Singh, Pratik Ringshia, Zhiyi Ma, Tristan Thrush,
Sebastian Riedel, Zeerak Waseem, Pontus Stenetorp, Robin Jia, Mohit Bansal, Christopher
Potts, and Adina Williams. Dynabench: Rethinking benchmarking in NLP. In Kristina
Toutanova, Anna Rumshisky, Luke Zettlemoyer, Dilek Hakkani-Tur, Iz Beltagy, Steven
Bethard, Ryan Cotterell, Tanmoy Chakraborty, and Yichao Zhou, editors, _Proceedings_ _of_
_the 2021 Conference of the North American Chapter of the Association for Computational_
_Linguistics: Human Language Technologies_, pages 4110–4124, Online, June 2021. Association


22

for Computational Linguistics. doi: 10.18653/v1/2021.naacl-main.324. URL [https://](https://aclanthology.org/2021.naacl-main.324/)
[aclanthology.org/2021.naacl-main.324/.](https://aclanthology.org/2021.naacl-main.324/)


[94] Chung Min Kim, Brent Yi, David McAllister, Hongsuk Choi, Himanshu Gaurav Singh, Jinkun

Cao, Ken Goldberg, Pieter Abbeel, Carmelo Sferrazza, and Angjoo Kanazawa. QF3: Fast
flow RL with filtered Q-gradients. _arXiv_ _preprint_ _arXiv:2610.08789_, 2026. URL [https:](https://arxiv.org/abs/2610.08789)
[//arxiv.org/abs/2610.08789.](https://arxiv.org/abs/2610.08789)


[95] Seungone Kim, Jiayi Geng, Young-Jun Lee, Bo Liu, Juyoung Suk, Nicholas Lubbers, Mitchell

Wood, Marcus Noack, Yong-Xin Yao, Yuan Shi, Roxana Bujack, Cristina Garcia Cardona,
Austin Rodriguez, Ilon Joseph, Woojin Cho, Zora Zhiruo Wang, Chuanyang Jin, Ian Wu,
Apurva Gandhi, Tianjian Li, Weiwei Sun, Carolin Lawrence, Kiril Gashteovski, Dongyeop
Kang, Jay Shin, Akari Asai, Graham Neubig, and Sean Welleck. Into the unknown: Benchmarking AI agents on open scientific research problems. _arXiv preprint arXiv:2610.19159_,
2026. [URL https://arxiv.org/abs/2610.19159.](https://arxiv.org/abs/2610.19159)


[96] Sihyeon Kim, Seunghun Lee, Vikas Singh, and Hyunwoo J. Kim. Learning to solve generative

ODEs beyond the linear span. _arXiv preprint arXiv:2606.08672_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2606.08672)
[org/abs/2606.08672.](https://arxiv.org/abs/2606.08672)


[97] Taewon Kim, Jihwan Shin, Hyomin Kim, Youngmok Jung, Jonghoon Lee, Won-Chul Lee,

Sungsoo Ahn, and Insu Han. DNACHUNKER: Learnable tokenization for DNA language
models. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale
Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Pro-_
_ceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Pro-_
_ceedings of Machine Learning Research_, pages 58951–58968. PMLR, 06–11 Jul 2026. URL
[https://proceedings.mlr.press/v306/kim26bn.html.](https://proceedings.mlr.press/v306/kim26bn.html)


[98] Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, M. C., Jianfeng Cai, Xinyuan Cai, Peizhou

Cao, Yuxuan Cao, Ziwei Chai, et al. Kimi K3: Open frontier intelligence. _arXiv preprint_
_arXiv:2607.24653_, 2026. [URL https://arxiv.org/abs/2607.24653.](https://arxiv.org/abs/2607.24653)


[99] Kimi Team, Guangyu Chen, Yu Zhang, Jianlin Su, Weixin Xu, Siyuan Pan, Yaoyu Wang,

Yucheng Wang, Guanduo Chen, Bohong Yin, Yutian Chen, Junjie Yan, Ming Wei, Y. Zhang,

Fanqing Meng, Chao Hong, Xiaotong Xie, Shaowei Liu, Enzhe Lu, Yunpeng Tai, Yanru Chen,
Xin Men, Haiqing Guo, Y. Charles, Haoyu Lu, Lin Sui, Jinguo Zhu, Zaida Zhou, Weiran
He, Weixiao Huang, Xinran Xu, Yuzhi Wang, Guokun Lai, Yulun Du, Yuxin Wu, Zhilin
Yang, and Xinyu Zhou. Attention residuals. _arXiv preprint arXiv:2603.15031_, 2026. URL

[https://arxiv.org/abs/2603.15031.](https://arxiv.org/abs/2603.15031)


[100] Peter Kirgis, Sayash Kapoor, Andrew Schwartz, Stephan Rabanser, David Africa, Konstantinos

Voudouris, Viet Nguyen, Toby Pilditch, Magda Dubois, Harry Coppock, Cozmin Ududec,
Nitya Nadgir, Matilda Orona, Tilman Bayer, Derrick Chan-Sew, Yue Ling, Abhishek Shetty,
Helen Toner, Gillian Hadfield, Seth Lazar, Steve Newman, Shoshannah Tekofsky, Rishi
Bommasani, and Arvind Narayanan. Can AI agents conduct open-ended AI research? Early
evidence from two case studies. _arXiv_ _preprint_ _arXiv:2607.27191_, 2026. URL [https:](https://arxiv.org/abs/2607.27191)
[//arxiv.org/abs/2607.27191.](https://arxiv.org/abs/2607.27191)


[101] Ilya Kostrikov, Ashvin Nair, and Sergey Levine. Offline reinforcement learning with implicit

Q-learning. In _The Tenth International Conference on Learning Representations, ICLR 2022,_
_Virtual Event, April 25-29, 2022_ . OpenReview.net, 2022. [URL https://openreview.net/](https://openreview.net/forum?id=68n2s9ZJWF8)

[forum?id=68n2s9ZJWF8.](https://openreview.net/forum?id=68n2s9ZJWF8)


[102] Jan Leike and Ilya Sutskever. Introducing superalignment. OpenAI, 2023. URL [https:](https://openai.com/index/introducing-superalignment/)

[//openai.com/index/introducing-superalignment/.](https://openai.com/index/introducing-superalignment/)


[103] Haopeng Li, Yitong Li, Junsong Chen, Tian Ye, Haozhe Liu, Jincheng Yu, Duomin Wang,

Ruihua Zhang, Zeke Xie, Enze Xie, and Song Han. Sol-Attn: Accelerating video generation
inference via on-the-fly attention sparsification. _arXiv preprint arXiv:2607.24027_, 2026. URL
[https://arxiv.org/abs/2607.24027.](https://arxiv.org/abs/2607.24027)


23

[104] Haopeng Li, Shitong Shao, Wenliang Zhong, Zikai Zhou, Lichen Bai, Hui Xiong, and Zeke

Xie. PISA: Piecewise sparse attention is wiser for efficient diffusion transformers. _arXiv_
_preprint arXiv:2602.01077_, 2026. [URL https://arxiv.org/abs/2602.01077.](https://arxiv.org/abs/2602.01077)


[105] Jiayu Li. BlinkMimic 2: A whole-body tracker for all of BONES-SEED in about 15 minutes

on one GPU, 2026. [URL https://github.com/jyl681/blinkmimic2.](https://github.com/jyl681/blinkmimic2)


[106] Junjie Li, Yang Liu, Weiqing Liu, Shikai Fang, Lewen Wang, Chang Xu, and

Jiang Bian. MarS: a financial market simulation engine powered by generative
foundation model. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 39490–
39524, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/6261d3bc9e9326ddff055595aabd54e1-Paper-Conference.pdf)
[6261d3bc9e9326ddff055595aabd54e1-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/6261d3bc9e9326ddff055595aabd54e1-Paper-Conference.pdf)


[107] Ruoyan Li, Wei Wang, and Yizhou Sun. AutoPDEBench: Benchmarking LLM auto-research

for neural PDE solver design. _arXiv preprint arXiv:2609.32245_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2609.32245)
[org/abs/2609.32245.](https://arxiv.org/abs/2609.32245)


[108] Xi-Lin Li. Preconditioned stochastic gradient descent. _IEEE Transactions on Neural Networks_

_and Learning Systems_, 29(5):1454–1466, May 2018. ISSN 2162-2388. doi: 10.1109/tnnls.
2017.2672978. [URL http://dx.doi.org/10.1109/tnnls.2017.2672978.](http://dx.doi.org/10.1109/tnnls.2017.2672978)


[109] Xilin Li. Black box Lie group preconditioners for SGD. _arXiv preprint arXiv:2211.04422_,

2022. [URL https://arxiv.org/abs/2211.04422.](https://arxiv.org/abs/2211.04422)


[110] Xin Li, Hao Jiang, Xin Gao, Annan Wang, Yuchen Xie, Jinghao Guo, Xingwei Qu, Yichi

Zhang, and Chau Yuen. Beyond teacher assignment: Domain-normalized multi-teacher onpolicy distillation. _arXiv preprint arXiv:2609.35347_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2609.35347)
[2609.35347.](https://arxiv.org/abs/2609.35347)


[111] Zichong Li, Liming Liu, Chen Liang, Weizhu Chen, and Tuo Zhao. NorMuon: Making Muon

more efficient and scalable. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal,
Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti,
editors, _Proceedings of the 43rd International Conference on Machine Learning_, volume 306
of _Proceedings of Machine Learning Research_, pages 68514–68533. PMLR, 06–11 Jul 2026.
[URL https://proceedings.mlr.press/v306/li26dh.html.](https://proceedings.mlr.press/v306/li26dh.html)


[112] Jerry Lin, Zeyuan Hu, Tom Beucler, Katherine Frields, Hannah Christensen, Walter Hannah,

Helge Heuer, Peter Ukkonen, Laura A. Mansfield, Tian Zheng, Liran Peng, Ritwik Gupta,
Pierre Gentine, Yusef Al-Naher, Mingjiang Duan, Kyo Hattori, Weiliang Ji, Chunhan Li,
Kippei Matsuda, Naoki Murakami, Shlomo Ron, Marec Serlin, Hongjian Song, Yuma Tanabe,
Daisuke Yamamoto, Jianyao Zhou, and Mike Pritchard. Crowdsourcing the frontier: Advancing
hybrid physics-ML climate simulation via a $50,000 Kaggle competition. _Journal of Advances_
_in Modeling Earth Systems_, 18(5), May 2026. ISSN 1942-2466. doi: 10.1029/2025ms005643.
[URL http://dx.doi.org/10.1029/2025ms005643.](http://dx.doi.org/10.1029/2025ms005643)


[113] Junyi Lin, Mengyu Li, Jingxuan Hu, Kejun He, and Cheng Meng. Beyond straightness: Non
crossing flow matching via quantile AlignTree coupling. _arXiv preprint arXiv:2609.03443_,
2026. [URL https://arxiv.org/abs/2609.03443.](https://arxiv.org/abs/2609.03443)


[114] Wu Lin, Scott C. Lowe, Felix Dangel, Runa Eschenhagen, Zikun Xu, and Roger

Grosse. Understanding and improving Shampoo and SOAP via Kullback-Leibler minimization. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 92799–
92826, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/95a704bd2fdf8ef8242b4adcc7ce3c93-Paper-Conference.pdf)
[95a704bd2fdf8ef8242b4adcc7ce3c93-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/95a704bd2fdf8ef8242b4adcc7ce3c93-Paper-Conference.pdf)


[115] Johannes Linder, Divyanshi Srivastava, Han Yuan, Vikram Agarwal, and David R. Kelley. Pre
dicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation. _Nature_
_Genetics_, 57(4):949–961, January 2025. ISSN 1546-1718. doi: 10.1038/s41588-024-02053-6.
[URL http://dx.doi.org/10.1038/s41588-024-02053-6.](http://dx.doi.org/10.1038/s41588-024-02053-6)


24

[116] Ling Team, Anqi Shen, Baihui Li, Bin Hu, Bin Jing, Cai Chen, Chao Huang, Chao Zhang,

Chaokun Yang, Cheng Lin, et al. Every step evolves: Scaling reinforcement learning for
trillion-scale thinking model. _arXiv preprint arXiv:2510.18855_, 2025. [URL https://arxiv.](https://arxiv.org/abs/2510.18855)
[org/abs/2510.18855.](https://arxiv.org/abs/2510.18855)


[117] Zachary C. Lipton and Jacob Steinhardt. Troubling trends in machine learning scholarship:

Some ML papers suffer from flaws that could mislead the public and stymie future research.
_Queue_, 17(1):45–77, February 2019. ISSN 1542-7749. doi: 10.1145/3317287.3328534. URL
[http://dx.doi.org/10.1145/3317287.3328534.](http://dx.doi.org/10.1145/3317287.3328534)


[118] Biao Liu, Zhiping Jin, Kaixuan Sun, Zengrui Lu, Qingquan Zhang, and Bo Yuan. Coarse
to-fine macro placement via evolutionary search and critical macro tuning. _arXiv preprint_
_arXiv:2609.34452_, 2026. [URL https://arxiv.org/abs/2609.34452.](https://arxiv.org/abs/2609.34452)


[119] Lawrence Liu, Alexander Liu, Mengdi Wang, Tuo Zhao, and Lin Yang. ARMOR: High-performance semi-structured pruning via adaptive matrix factorization. In
C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 33366–
33388, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/38656b01f067b7f8a9df867d0e0ce27d-Paper-Conference.pdf)
[38656b01f067b7f8a9df867d0e0ce27d-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/38656b01f067b7f8a9df867d0e0ce27d-Paper-Conference.pdf)


[120] Ruikang Liu, Yuxuan Sun, Manyi Zhang, Haoli Bai, Xianzhi Yu, Tiezheng Yu, Chun

Yuan, and Lu Hou. Quantization hurts reasoning? An empirical study on quantized reasoning models. In _Conference_ _On_ _Language_ _Models_, volume 2, pages 6092–
6116, 2025. URL [https://proceedings.colm.cc/paper_files/paper/2025/file/](https://proceedings.colm.cc/paper_files/paper/2025/file/82096f4f6f897529ecd3eabea603e9cc-Paper-Conference.pdf)
[82096f4f6f897529ecd3eabea603e9cc-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2025/file/82096f4f6f897529ecd3eabea603e9cc-Paper-Conference.pdf)


[121] Yixin Liu, Kaidi Xu, Xun Chen, and Lichao Sun. Stable unlearnable example: Enhancing

the robustness of unlearnable examples via stable error-minimizing noise. _Proceedings of the_
_AAAI Conference on Artificial Intelligence_, 38(4):3783–3791, March 2024. ISSN 2159-5399.

doi: 10.1609/aaai.v38i4.28169. [URL http://dx.doi.org/10.1609/aaai.v38i4.28169.](http://dx.doi.org/10.1609/aaai.v38i4.28169)


[122] Yuejiang Liu, Jubayer Hamid, Annie Xie, Yoonho Lee, Max Du, and Chelsea Finn. Bidirec
tional Decoding: Improving action chunking via guided test-time sampling. In Y. Yue, A. Garg,
N. Peng, F. Sha, and R. Yu, editors, _International Conference on Learning Representations_, volume 2025, pages 4594–4627, 2025. [URL https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2025/file/0d78dd998f7b9ac79604d47a2d79bb0d-Paper-Conference.pdf)
[paper/2025/file/0d78dd998f7b9ac79604d47a2d79bb0d-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/0d78dd998f7b9ac79604d47a2d79bb0d-Paper-Conference.pdf)


[123] Zechun Liu, Changsheng Zhao, Igor Fedorov, Bilge Soran, Dhruv Choudhary, Raghura
man Krishnamoorthi, Vikas Chandra, Yuandong Tian, and Tijmen Blankevoort. SpinQuant: LLM quantization with learned rotations. In Y. Yue, A. Garg, N. Peng, F. Sha,
and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025,
pages 92009–92032, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2025/file/e5b1c0d4866f72393c522c8a00eed4eb-Paper-Conference.pdf)
[2025/file/e5b1c0d4866f72393c522c8a00eed4eb-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/e5b1c0d4866f72393c522c8a00eed4eb-Paper-Conference.pdf)


[124] Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. In _7th International_

_Conference on Learning Representations, ICLR 2019, New Orleans, LA, USA, May 6-9, 2019_ .
OpenReview.net, 2019. [URL https://openreview.net/forum?id=Bkg6RiCqY7.](https://openreview.net/forum?id=Bkg6RiCqY7)


[125] Chris Lu, Cong Lu, Robert Tjarko Lange, Jakob Foerster, Jeff Clune, and David Ha. The

AI Scientist: Towards fully automated open-ended scientific discovery. _arXiv_ _preprint_
_arXiv:2408.06292_, 2024. [URL https://arxiv.org/abs/2408.06292.](https://arxiv.org/abs/2408.06292)


[126] Runyu Lu, Yubo Wu, Ethan Kou, Haotian Lin, Letian Fu, Wenli Xiao, Ajay Mandlekar,

Yinzhen Xu, Guanya Shi, Ken Goldberg, Ang Chen, Mosharaf Chowdhury, Jan Kautz, Yuke

Zhu, Linxi Fan, and Guanzhi Wang. ASPIRE: Agentic /skills discovery for robotics. _arXiv_
_preprint arXiv:2607.00272_, 2026. [URL https://arxiv.org/abs/2607.00272.](https://arxiv.org/abs/2607.00272)


[127] Taiming Lu, Sachin Konan, and Zhuang Liu. Scientist World: Grow a research world for

AI-scientists. _arXiv preprint arXiv:2611.08478_, 2026. [URL https://arxiv.org/abs/2611.](https://arxiv.org/abs/2611.08478)
[08478.](https://arxiv.org/abs/2611.08478)


25

[128] Xiaoliang Luo, Akilles Rechardt, Guangzhi Sun, Kevin K. Nejad, Felipe Yáñez, Bati Yil
maz, Kangjoo Lee, Alexandra O. Cohen, Valentina Borghesani, Anton Pashkov, Daniele
Marinazzo, Jonathan Nicholas, Alessandro Salatiello, Ilia Sucholutsky, Pasquale Minervini,
Sepehr Razavi, Roberta Rocca, Elkhan Yusifov, Tereza Okalova, Nianlong Gu, Martin
Ferianc, Mikail Khona, Kaustubh R. Patil, Pui-Shee Lee, Rui Mata, Nicholas E. Myers,
Jennifer K. Bizley, Sebastian Musslick, Isil Poyraz Bilgin, Guiomar Niso, Justin M. Ales,
Michael Gaebler, N. Apurva Ratan Murty, Leyla Loued-Khenissi, Anna Behler, Chloe M.
Hall, Jessica Dafflon, Sherry Dongqi Bao, and Bradley C. Love. Large language models
surpass human experts in predicting neuroscience results. _Nature Human Behaviour_, 9(2):
305–315, November 2024. ISSN 2397-3374. doi: 10.1038/s41562-024-02046-9. URL
[http://dx.doi.org/10.1038/s41562-024-02046-9.](http://dx.doi.org/10.1038/s41562-024-02046-9)


[129] Alisia Maria Lupidi, Bhavul Gauri, Thomas Foster, Bassel Al Omari, Despoina Magka,

Alberto Pepe, Alexis Audran-Reiss, Muna Aghamelu, Nicolas Baldwin, Lucia CipolinaKun, Jean-Christophe Gagnon-Audet, Chee Hau Leow, Sandra Lefdal, Hossam Mossalam,
Abhinav Moudgil, Saba Nazir, Emanuel Tewolde, Isabel Urrego-Gómez, Jordi ArmengolEstapé, Amar Budhiraja, Gaurav Chaurasia, Abhishek Charnalia, Derek Dunfield, Karen
Hambardzumyan, Daniel Izcovich, Martin Josifoski, Ishita Mediratta, Kelvin Niu, Parth
Pathak, Michael Shvartsman, Edan Toledo, Anton Protopopov, Roberta Raileanu, Alexander H
Miller, Tatiana Shavrina, Gabriel Synnaeve, Jakob Nicolaus Foerster, and Yoram Bachrach.
AIRS-Bench: A suite of tasks for frontier AI research science agents. _Transactions on Machine_
_Learning Research_, 2026. ISSN 2835-8856. [URL https://openreview.net/forum?id=](https://openreview.net/forum?id=ELg8kRK9Wd)
[ELg8kRK9Wd.](https://openreview.net/forum?id=ELg8kRK9Wd)


[130] Bohan Lyu, Yucheng Yang, Siqiao Huang, Jiaru Zhang, Qixin Xu, Xinghan Li, Xinyang Han,

Yicheng Zhang, Huaqing Zhang, Runhan Huang, Kaicheng Yang, Zitao Chen, Wentao Guo,
Junlin Yang, Xinyue Ai, Wenhao Chai, Yadi Cao, Ziran Yang, Kun Wang, Dapeng Jiang,
Huan-ang Gao, Shange Tang, Chengshuai Shi, Simon S. Du, Max Simchowitz, Jiantao Jiao,
Dawn Song, and Chi Jin. MLS-Bench: A holistic and rigorous assessment of AI systems on
building better AI. _arXiv preprint arXiv:2605.08678_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2605.08678)
[2605.08678.](https://arxiv.org/abs/2605.08678)


[131] Monte MacDiarmid, Benjamin Wright, Jonathan Uesato, Joe Benton, Jon Kutasov, Sara

Price, Naia Bouscal, Sam Bowman, Trenton Bricken, Alex Cloud, Carson Denison, Johannes
Gasteiger, Ryan Greenblatt, Jan Leike, Jack Lindsey, Vlad Mikulik, Ethan Perez, Alex Rodrigues, Drake Thomas, Albert Webson, Daniel Ziegler, and Evan Hubinger. Natural emergent
misalignment from reward hacking in production RL. _arXiv preprint arXiv:2511.18397_, 2025.
[URL https://arxiv.org/abs/2511.18397.](https://arxiv.org/abs/2511.18397)


[132] Anas Mahmoud, MohammadHossein Rezaei, Mingchen Zhuge, Chenguang Wang, Yuandong

Tian, and Yunzhong He. Announcing RSI bench. Scale AI, 2026. URL [https://www.](https://www.rsi-benchmark.com/blog/announcing-rsi-bench)
[rsi-benchmark.com/blog/announcing-rsi-bench.](https://www.rsi-benchmark.com/blog/announcing-rsi-bench)


[133] Bishwas Mandal, Shmuel Berman, Akshay Vegesna, and Samip Dahal. q0: Primitives for

hyper-epoch pretraining. _arXiv preprint arXiv:2606.03938_, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2606.03938)
[abs/2606.03938.](https://arxiv.org/abs/2606.03938)


[134] Qiuyang Mang, Wenhao Chai, Runyuan He, Dongruixuan Li, Zihan Zheng, Yujun He, Xuanyi

Zhou, Hao Wang, Siddhant Ray, Bo Peng, Ruyi Ji, Shuo Yang, Haocheng Xi, Boru Chen,
Xinyang David Han, Melissa Pan, Mayank Mishra, Boxi Yu, Sijia Liu, Kerem Akillioglu,
Yi Pan, Zirui Wang, Mert Cemri, Diogo Antunes, Yichuan Wang, Aiwei Ivy Zhang, Zhenyang

Chen, Qizheng Zhang, Kaiyuan Liu, Wenyuan Huang, Sherry Ruan, Shu Liu, Dacheng Li,
Zerui Cheng, Zeyu Shen, Shang Zhou, Hanfei Chen, Yuzhong Zhang, Bohan Lyu, Qu Ao, Han
Zheng, Chonghe Jiang, Jingzhuo Hu, Xiaokun Chen, Kunjun Li, Zhiqing Zhong, Haoye Tian,
Tong Zhao, Yunzhong He, Hanchen Li, Ofir Press, Jiantao Jiao, Kunle Olukotun, Karthik R.
Narasimhan, Jingbo Shang, Koushik Sen, Matei Zaharia, Alex Dimakis, Ion Stoica, Joseph E.
Gonzalez, and Alvin Cheung. FrontierCS 2: A benchmark for computer science R&D. _arXiv_
_preprint arXiv:2610.29932_, 2026. [URL https://arxiv.org/abs/2610.29932.](https://arxiv.org/abs/2610.29932)


[135] Weian Mao, Muzhi Zhu, Zheng Sun, Shuaike Shen, Lin Yuanbo Wu, Hao Chen,

and Chunhua Shen. De novo protein design using geometric vector field networks.


26

In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 14120–
14143, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/3ca317b75ddc9dda494185926ee1c025-Paper-Conference.pdf)
[3ca317b75ddc9dda494185926ee1c025-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/3ca317b75ddc9dda494185926ee1c025-Paper-Conference.pdf)


[136] Martin Marek and Max Ryabinin. Score centering stabilizes off-policy reinforcement learning.

_arXiv preprint arXiv:2609.20807_, 2026. [URL https://arxiv.org/abs/2609.20807.](https://arxiv.org/abs/2609.20807)


[137] David McAllister, Songwei Ge, Brent Yi, Chung Min Kim, Ethan Weber, Hongsuk

Choi, Haiwen Feng, and Angjoo Kanazawa. Flow matching policy gradients. In
C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 36352–
36372, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d43cc5692bf68944ee7cd31b97d0c11-Paper-Conference.pdf)
[3d43cc5692bf68944ee7cd31b97d0c11-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d43cc5692bf68944ee7cd31b97d0c11-Paper-Conference.pdf)


[138] Gábor Melis, Chris Dyer, and Phil Blunsom. On the state of the art of evaluation in neural

language models. In _6th International Conference on Learning Representations, ICLR 2018,_
_Vancouver, BC, Canada, April 30 - May 3, 2018, Conference Track Proceedings_ . OpenReview.net, 2018. [URL https://openreview.net/forum?id=ByJHuTgA-.](https://openreview.net/forum?id=ByJHuTgA-)


[139] Fanqing Meng, Lingxiao Du, Qiguang Chen, Ziqi Zhao, Haocheng Lu, Mengkang Hu, and

Michael Qizhe Shieh. RSIBench-Data: Benchmarking data-centric research for recursive
self-improvement. _arXiv preprint arXiv:2607.25886_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2607.25886)
[2607.25886.](https://arxiv.org/abs/2607.25886)


[140] Will Merrill, Shane Arora, Dirk Groeneveld, and Hanna Hajishirzi. Critical batch
size revisited: A simple empirical approach to large-batch language model training. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi,
and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume
38, Main Conference, pages 116936–116959. Curran Associates, Inc., 2025. doi:
10.52202/085713-3898. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/a99f732df9b668284b449da0214a3286-Paper-Conference.pdf)
[2025/file/a99f732df9b668284b449da0214a3286-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/a99f732df9b668284b449da0214a3286-Paper-Conference.pdf)


[141] Meta. Muse spark 1.3 evaluation report, 2026. [URL https://research.meta.ai/static/](https://research.meta.ai/static/muse-spark-1-3-evaluation-report)

[muse-spark-1-3-evaluation-report.](https://research.meta.ai/static/muse-spark-1-3-evaluation-report)


[142] Meta AI. The Llama 4 herd: The beginning of a new era of natively multimodal AI innovation. Meta AI, 2025. URL [https://ai.meta.com/blog/](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)
[llama-4-multimodal-intelligence/.](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)


[143] METR. Review of the “risks from automated R&D” section in Anthropic’s risk report (August 2026). METR Blog, November 2026. URL [https://metr.org/blog/](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/)
[2026-11-05-rd-section-anthropic-risk-report-august-2026-review/.](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/)


[144] Sewon Min. Scaling repeated-data pretraining: Batch size, regularization, and GPU-time

tradeoffs. _arXiv_ _preprint_ _arXiv:2610.15965_, 2026. URL [https://arxiv.org/abs/2610.](https://arxiv.org/abs/2610.15965)
[15965.](https://arxiv.org/abs/2610.15965)


[145] Bruno Mlodozeniec, Pierre Ablin, Louis Béthune, Dan Busbridge, Michal Klein, Jason

Ramapuram, and Marco Cuturi. Completed hyperparameter transfer across modules, width,
depth, batch and duration. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
45300–45325, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/4b0c1645f3d6a1730931e65ecbf91ac3-Paper-Conference.pdf)
[file/4b0c1645f3d6a1730931e65ecbf91ac3-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/4b0c1645f3d6a1730931e65ecbf91ac3-Paper-Conference.pdf)


[146] Volodymyr Mnih, Koray Kavukcuoglu, David Silver, Andrei A. Rusu, Joel Veness, Marc G.

Bellemare, Alex Graves, Martin Riedmiller, Andreas K. Fidjeland, Georg Ostrovski, Stig
Petersen, Charles Beattie, Amir Sadik, Ioannis Antonoglou, Helen King, Dharshan Kumaran,
Daan Wierstra, Shane Legg, and Demis Hassabis. Human-level control through deep reinforcement learning. _Nature_, 518(7540):529–533, February 2015. ISSN 1476-4687. doi:
10.1038/nature14236. [URL http://dx.doi.org/10.1038/nature14236.](http://dx.doi.org/10.1038/nature14236)


27

[147] Shibing Mo, Jing Liu, Jianchu Xu, and Ruilin Wu. Order matters: Unveiling the hidden

impact of macro placement sequences via proxy-guided LLM evolution. In Tong Zhang,
Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix
Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceedings of the 43rd International_
_Conference on Machine Learning_, volume 306 of _Proceedings of Machine Learning Research_,
pages 89526–89560. PMLR, 06–11 Jul 2026. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v306/mo26d.html)
[v306/mo26d.html.](https://proceedings.mlr.press/v306/mo26d.html)


[148] Marjan Moodi, Xuankang Zhu, Fernando De Mesentier Silva, Harold Chaput, and Mo
hammad Reza Taesiri. AutoWorldModel-Bench: A state-centric benchmark for automated
world-model research. _arXiv preprint arXiv:2608.11216_, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2608.11216)
[abs/2608.11216.](https://arxiv.org/abs/2608.11216)


[149] Gordon E. Moore. Cramming more components onto integrated circuits. _Electronics_, 38(8):

114 ff., April 1965.


[150] Josias Moukpe, Priyanka Aryal, and Matthew Kenney. DeltaML-Bench: Evaluating machine

learning agents on real-world research repositories. _arXiv preprint arXiv:2608.19653_, 2026.
[URL https://arxiv.org/abs/2608.19653.](https://arxiv.org/abs/2608.19653)


[151] Amr Mousa, Neil Karavis, Michele Caprio, Wei Pan, and Richard Allmendinger. TAR:

Teacher-aligned representations via contrastive learning for quadrupedal locomotion. In
_2025 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)_, pages
11669–11676. IEEE, October 2025. doi: 10.1109/iros60139.2025.11247281. URL [http:](http://dx.doi.org/10.1109/iros60139.2025.11247281)
[//dx.doi.org/10.1109/iros60139.2025.11247281.](http://dx.doi.org/10.1109/iros60139.2025.11247281)


[152] Srujan P Mule, Aniketh Garikaparthi, and Manasi Patwardhan. Teaching language models to

forecast research success through comparative idea evaluation. In Maria Liakata, Viviane P.
Moreira, Jiajun Zhang, and David Jurgens, editors, _Findings of the Association for Computa-_
_tional Linguistics:_ _ACL 2026_, pages 38491–38529, San Diego, California, United States, July
2026. Association for Computational Linguistics. ISBN 979-8-89176-395-1. doi: 10.18653/v1/
2026.findings-acl.1918. [URL https://aclanthology.org/2026.findings-acl.1918/.](https://aclanthology.org/2026.findings-acl.1918/)


[153] Béla Nagy, J. Doyne Farmer, Quan M. Bui, and Jessika E. Trancik. Statistical basis for

predicting technological progress. _PLoS ONE_, 8(2):e52669, February 2013. ISSN 1932-6203.
doi: 10.1371/journal.pone.0052669. URL [http://dx.doi.org/10.1371/journal.pone.](http://dx.doi.org/10.1371/journal.pone.0052669)
[0052669.](http://dx.doi.org/10.1371/journal.pone.0052669)


[154] Deepak Nathani, Lovish Madaan, Nicholas Roberts, Nikolay Bashlykov, Ajay Menon, Vincent

Moens, Mikhail Plekhanov, Amar Budhiraja, Despoina Magka, Vladislav Vorotilov, Gaurav Chaurasia, Dieuwke Hupkes, Ricardo Cabral, Tatiana Shavrina, Jakob Foerster, Yoram
Bachrach, William Yang Wang, and Roberta Raileanu. MLGym: A new framework and
benchmark for advancing AI research agents. In _Conference On Language Models_, volume 2,
pages 468–507, 2025. [URL https://proceedings.colm.cc/paper_files/paper/2025/](https://proceedings.colm.cc/paper_files/paper/2025/file/06d86daa7001b7ea755ac4c80dc93497-Paper-Conference.pdf)
[file/06d86daa7001b7ea755ac4c80dc93497-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2025/file/06d86daa7001b7ea755ac4c80dc93497-Paper-Conference.pdf)


[155] Alan M. Nevill and Gregory Whyte. Are there limits to running world records? _Medicine_

_&_ _Science_ _in_ _Sports_ _&_ _Exercise_, 37(10):1785–1788, October 2005. ISSN 0195-9131.
doi: 10.1249/01.mss.0000181676.62054.79. [URL http://dx.doi.org/10.1249/01.mss.](http://dx.doi.org/10.1249/01.mss.0000181676.62054.79)
[0000181676.62054.79.](http://dx.doi.org/10.1249/01.mss.0000181676.62054.79)


[156] The-Hai Nguyen, Dang Huu-Tien, Takeshi Suzuki, and Le-Minh Nguyen. RegMean++: En
hancing effectiveness and generalization of regression mean for model merging. _Transactions_
_on Machine Learning Research_, 2026. ISSN 2835-8856. [URL https://openreview.net/](https://openreview.net/forum?id=H5lDsSCS9i)
[forum?id=H5lDsSCS9i.](https://openreview.net/forum?id=H5lDsSCS9i)


[157] nostalgebraist. interpreting GPT: the logit lens. LessWrong, 2020. URL [https://www.](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens)

[lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens.](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens)


[158] Alexander Novikov, Ngân Vu,˜ Marvin Eisenberger, Emilien Dupont, Po-Sen Huang,

Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex


28

Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. AlphaEvolve: A coding
agent for scientific and algorithmic discovery. _arXiv preprint arXiv:2506.13131_, 2025. URL
[https://arxiv.org/abs/2506.13131.](https://arxiv.org/abs/2506.13131)


[159] NVIDIA, Aaron Blakeman, Aarti Basant, Abhinav Khattar, Adithya Renduchintala, Akhiad

Bercovich, Aleksander Ficek, Alexis Bjorlin, Ali Taghibakhshi, Amala Sanjay Deshmukh,
et al. Nemotron-H: A family of accurate and efficient hybrid Mamba-transformer models.
_arXiv preprint arXiv:2504.03624_, 2025. [URL https://arxiv.org/abs/2504.03624.](https://arxiv.org/abs/2504.03624)


[160] Open Benchmark Review. AI4AI-Bench review, 2026. URL [https://](https://openbenchmarkreview.org/benchmarks/ai4ai-bench.html)
[openbenchmarkreview.org/benchmarks/ai4ai-bench.html.](https://openbenchmarkreview.org/benchmarks/ai4ai-bench.html)


[161] Open Benchmark Review. DeepRSI review, 2026. [URL https://openbenchmarkreview.](https://openbenchmarkreview.org/benchmarks/deeprsi.html)

[org/benchmarks/deeprsi.html.](https://openbenchmarkreview.org/benchmarks/deeprsi.html)


[162] [Open Benchmark Review. FrontierCS 2 review, 2026. URL https://openbenchmarkreview.](https://openbenchmarkreview.org/benchmarks/frontiercs-2.html)

[org/benchmarks/frontiercs-2.html.](https://openbenchmarkreview.org/benchmarks/frontiercs-2.html)


[163] Open Benchmark Review. FrontierML review, 2026. [URL https://openbenchmarkreview.](https://openbenchmarkreview.org/benchmarks/frontierml.html)

[org/benchmarks/frontierml.html.](https://openbenchmarkreview.org/benchmarks/frontierml.html)


[164] Open Benchmark Review. Benchmarks, 2026. [URL https://openbenchmarkreview.org/](https://openbenchmarkreview.org/benchmarks/index.html)

[benchmarks/index.html.](https://openbenchmarkreview.org/benchmarks/index.html)


[165] OpenAI. Preparedness framework, 2025. URL [https://cdn.openai.com/pdf/](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf)
[18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf.](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf)


[166] OpenAI. The exponential time hypothesis is false, October
2026. URL [https://github.com/openai/math/blob/main/preprints/](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)
[The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf.](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)


[167] OpenAI. GPT-6.2 Astra and Sol system card, 2026. URL [https://deploymentsafety.](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf)

[openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf.](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf)


[168] OpenAI. math, October 2026. [URL https://github.com/openai/math.](https://github.com/openai/math)


[169] OpenAI. Reasoning models. OpenAI API documentation, 2026. [URL https://developers.](https://developers.openai.com/api/docs/guides/reasoning)

[openai.com/api/docs/guides/reasoning.](https://developers.openai.com/api/docs/guides/reasoning)


[170] OpenAI. An OpenAI model has disproved a central conjecture in discrete geometry, 2026. URL

[https://openai.com/index/model-disproves-discrete-geometry-conjecture/.](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)


[171] Simon Ott, Adriano Barbosa-Silva, Kathrin Blagec, Jan Brauner, and Matthias Samwald.

Mapping global dynamics of benchmark creation and saturation in artificial intelligence.
_Nature_ _Communications_, 13(1), November 2022. ISSN 2041-1723. doi: 10.1038/
s41467-022-34591-0. [URL http://dx.doi.org/10.1038/s41467-022-34591-0.](http://dx.doi.org/10.1038/s41467-022-34591-0)


[172] Kwanyoung Park, Seohong Park, Youngwoon Lee, and Sergey Levine. Scalable offline

model-based RL with action chunks. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto,
D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 9599–9623, 2026. [URL https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2026/file/1056d17e239b7f82fbfe47170cced506-Paper-Conference.pdf)
[paper/2026/file/1056d17e239b7f82fbfe47170cced506-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/1056d17e239b7f82fbfe47170cced506-Paper-Conference.pdf)


[173] Michael Park, Erin Leahey, and Russell J. Funk. Papers and patents are becoming less

disruptive over time. _Nature_, 613(7942):138–144, January 2023. ISSN 1476-4687. doi:
10.1038/s41586-022-05543-x. [URL http://dx.doi.org/10.1038/s41586-022-05543-x.](http://dx.doi.org/10.1038/s41586-022-05543-x)


[174] Seohong Park, Tobias Kreiman, and Sergey Levine. Foundation policies with Hilbert rep
resentations. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria
Oliver, Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceedings of the 41st Interna-_
_tional Conference on Machine Learning_, volume 235 of _Proceedings of Machine Learning_
_Research_, pages 39737–39761. PMLR, 21–27 Jul 2024. [URL https://proceedings.mlr.](https://proceedings.mlr.press/v235/park24g.html)
[press/v235/park24g.html.](https://proceedings.mlr.press/v235/park24g.html)


29

[175] Pushkar Patel and Romit Jain. FlashInfer MLSys 2026 GDN kernel - Team Kachua,
May 2026. URL [https://github.com/romitjain/kachua-mlsys/blob/main/docs/](https://github.com/romitjain/kachua-mlsys/blob/main/docs/submission-report.pdf)
[submission-report.pdf.](https://github.com/romitjain/kachua-mlsys/blob/main/docs/submission-report.pdf)


[176] Karl Pertsch, Kyle Stachowicz, Brian Ichter, Danny Driess, Suraj Nair, Quan Vuong, Oier

Mees, Chelsea Finn, and Sergey Levine. FAST: Efficient action tokenization for visionlanguage-action models. In _Robotics:_ _Science and Systems XXI_, RSS2025. Robotics: Science
and Systems Foundation, June 2025. doi: 10.15607/rss.2025.xxi.012. [URL http://dx.doi.](http://dx.doi.org/10.15607/rss.2025.xxi.012)
[org/10.15607/rss.2025.xxi.012.](http://dx.doi.org/10.15607/rss.2025.xxi.012)


[177] Thomas Pethick, Wanyun Xie, Kimon Antonakopoulos, Zhenyu Zhu, Antonio Silveti-Falls, and

Volkan Cevher. Training deep learning models with norm-constrained LMOs. In Aarti Singh,
Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri
Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine_
_Learning_, volume 267 of _Proceedings of Machine Learning Research_, pages 49069–49104.
PMLR, 13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/pethick25a.html.](https://proceedings.mlr.press/v267/pethick25a.html)


[178] Deven Pietrzak. New record: 0.665 minutes (39.9 seconds): ANVIL2, sampled-softmax, new

embedding table, full-stack fp8, August 2026. [URL https://github.com/KellerJordan/](https://github.com/KellerJordan/modded-nanogpt/pull/360)
[modded-nanogpt/pull/360.](https://github.com/KellerJordan/modded-nanogpt/pull/360)


[179] Cristina Pinneri, Shambhuraj Sawant, Sebastian Blaes, Jan Achterhold, Joerg Stueckler,

Michal Rolinek, and Georg Martius. Sample-efficient cross-entropy method for real-time
planning. In Jens Kober, Fabio Ramos, and Claire Tomlin, editors, _Proceedings of the 2020_
_Conference on Robot Learning_, volume 155 of _Proceedings of Machine Learning Research_,
[pages 1049–1065. PMLR, 16–18 Nov 2021. URL https://proceedings.mlr.press/v155/](https://proceedings.mlr.press/v155/pinneri21a.html)
[pinneri21a.html.](https://proceedings.mlr.press/v155/pinneri21a.html)


[180] PostTrainBench team. PostTrainBench v1.1: Hardening the benchmark against reward hacking. PostTrainBench, 2026. URL [https://posttrainbench.com/blog/](https://posttrainbench.com/blog/posttrainbench-1-1/)
[posttrainbench-1-1/.](https://posttrainbench.com/blog/posttrainbench-1-1/)


[181] Penghui Qi, Xiangxin Zhou, Zichen Liu, Tianyu Pang, Chao Du, Min Lin, and Wee Sun Lee.

Rethinking the trust region in LLM reinforcement learning. In Tong Zhang, Miroslav Dudik,
Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp,
Hanze Dong, and Alberto Bietti, editors, _Proceedings of the 43rd International Conference_
_on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages
100675–100702. PMLR, 06–11 Jul 2026. [URL https://proceedings.mlr.press/v306/](https://proceedings.mlr.press/v306/qi26q.html)
[qi26q.html.](https://proceedings.mlr.press/v306/qi26q.html)


[182] Rushi Qiang, Yuchen Zhuang, Yinghao Li, Dingu Sagar V K, Rongzhi Zhang, Chang
Hao Li, Ian Wong, Sherry Yang, Percy Liang, Chao Zhang, and Bo Dai. MLE-Dojo:
Interactive environments for empowering LLM agents in machine learning engineering. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi,
and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume
38, Main Conference. Curran Associates, Inc., 2025. doi: 10.52202/085713-0139.
URL [https://proceedings.neurips.cc/paper_files/paper/2025/file/](https://proceedings.neurips.cc/paper_files/paper/2025/file/0603c69125ad4b964bc9c4832f7b9f8f-Paper-Datasets_and_Benchmarks_Track.pdf)
[0603c69125ad4b964bc9c4832f7b9f8f-Paper-Datasets_and_Benchmarks_Track.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/0603c69125ad4b964bc9c4832f7b9f8f-Paper-Datasets_and_Benchmarks_Track.pdf)


[183] Lifeng Qiao, Peng Ye, Yuchen Ren, Weiqiang Bai, Chaoqi Liang, Xinzhu Ma, Nan
qing Dong, and Wanli Ouyang. Model decides how to tokenize: Adaptive DNA sequence tokenization with MxDNA. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 37, pages 66080–66107. Curran Associates, Inc., 2024. doi:
10.52202/079017-2112. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/79af547fa22cdcb0facd0b31dcd4bdb0-Paper-Conference.pdf)
[2024/file/79af547fa22cdcb0facd0b31dcd4bdb0-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/79af547fa22cdcb0facd0b31dcd4bdb0-Paper-Conference.pdf)


[184] Qwen Team. Qwen3.8-max: A new bar for coding and cowork, August 2026. [URL https:](https://qwen.ai/blog?id=qwen3.8)

[//qwen.ai/blog?id=qwen3.8.](https://qwen.ai/blog?id=qwen3.8)


30

[185] Anirudha Ramesh, Siddartha Devic, Shivank Garg, Advait Parulekar, Drish Mahnot,

Shreyas Pimpalgaonkar, Vishnu Suresh, Alex Dimakis, and Maheswaran Sathiamoorthy. AutoResearchExam, September 2026. [URL https://benchmarks.bespokelabs.ai/](https://benchmarks.bespokelabs.ai/autoresearchexam/)
[autoresearchexam/.](https://benchmarks.bespokelabs.ai/autoresearchexam/)


[186] Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias

Bethge, and Maksym Andriushchenko. PostTrainBench: Can LLM agents automate LLM
post-training? In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, pages 103808–103823. PMLR, 06–11 Jul 2026.
[URL https://proceedings.mlr.press/v306/rank26a.html.](https://proceedings.mlr.press/v306/rank26a.html)


[187] Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog,

M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming
Wang, Omar Fawzi, Pushmeet Kohli, and Alhussein Fawzi. Mathematical discoveries from
program search with large language models. _Nature_, 625(7995):468–475, December 2023.
ISSN 1476-4687. doi: 10.1038/s41586-023-06924-6. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41586-023-06924-6)
[s41586-023-06924-6.](http://dx.doi.org/10.1038/s41586-023-06924-6)


[188] RSI-Exam Team. RSI-Exam: Benchmarking recursive self-improvement through executable

research, 2026. [URL https://rsi-exam.ai.](https://rsi-exam.ai)


[189] Ali Saheb Pasand and Elvis Dohmatob. Egalitarian Gradient Descent: A simple approach

to accelerated grokking. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
103473–103501, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/a9373873271107f399f050317533b6c5-Paper-Conference.pdf)
[file/a9373873271107f399f050317533b6c5-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/a9373873271107f399f050317533b6c5-Paper-Conference.pdf)


[190] Gopal P. Sarma, Rachel Steratore, Michael Jacob, and Sunny D. Bhatt. Recursive self
improvement and automated AI research and development. RAND Expert Insights PE-A50681, October 2026. [URL https://www.rand.org/pubs/perspectives/PEA5068-1.html.](https://www.rand.org/pubs/perspectives/PEA5068-1.html)


[191] Samuel Schmidgall, Yusheng Su, Ze Wang, Ximeng Sun, Jialian Wu, Xiaodong Yu, Jiang

Liu, Michael Moor, Zicheng Liu, and Emad Barsoum. Agent Laboratory: Using LLM agents
as research assistants. In Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose,
and Violet Peng, editors, _Findings of the Association for Computational Linguistics:_ _EMNLP_
_2025_, pages 5977–6043, Suzhou, China, November 2025. Association for Computational
Linguistics. ISBN 979-8-89176-335-7. doi: 10.18653/v1/2025.findings-emnlp.320. URL
[https://aclanthology.org/2025.findings-emnlp.320/.](https://aclanthology.org/2025.findings-emnlp.320/)


[192] Zachary S Siegel, Sayash Kapoor, Nitya Nadgir, Benedikt Stroebl, and Arvind Narayanan.

CORE-Bench: Fostering the credibility of published research through a computational reproducibility agent benchmark. _Transactions on Machine Learning Research_, 2024. ISSN
2835-8856. [URL https://openreview.net/forum?id=BsMMc4MEGS.](https://openreview.net/forum?id=BsMMc4MEGS)


[193] Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu, and Zhengyao Jiang. Recursive

self-improvement of AI research agents. _arXiv_ _preprint_ _arXiv:2609.26457_, 2026. URL
[https://arxiv.org/abs/2609.26457.](https://arxiv.org/abs/2609.26457)


[194] Giulio Starace, Oliver Jaffe, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin,

Rachel Dias, Evan Mays, Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia
Glaese, and Tejal Patwardhan. PaperBench: Evaluating AI’s ability to replicate AI research.
In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan
Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Con-_
_ference on Machine Learning_, volume 267 of _Proceedings of Machine Learning Research_,
pages 56843–56873. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v267/starace25a.html)
[v267/starace25a.html.](https://proceedings.mlr.press/v267/starace25a.html)


[195] Jie Sun, Mao Zheng, Mingyang Song, Zeyuan Liu, Gengsheng Li, Houcheng Jiang, Yilin

Cheng, Bichuan Feng, Yuchen Cai, Junfeng Fang, and Xiang Wang. Distill what you trust:
Reliability-aware multi-teacher on-policy distillation. _arXiv preprint arXiv:2609.23697_, 2026.
[URL https://arxiv.org/abs/2609.23697.](https://arxiv.org/abs/2609.23697)


31

[196] Youran Sun, Xingyu Ren, Chugang Yi, Kejia Zhang, Di Wu, Yingkang Cao, Allen Zhou,

Jianping Ye, Suying Liu, Jiaxuan Guo, Jianda Du, Weicheng Ye, Kecheng Liu, Hefan Zhang,
Haixin Wang, Jie Xiao, Eric Yang, and Haizhao Yang. SciΠvot: Benchmarking principalinvestigator judgment at pivotal moments of scientific AutoResearch agents. _arXiv preprint_
_arXiv:2610.21082_, 2026. [URL https://arxiv.org/abs/2610.21082.](https://arxiv.org/abs/2610.21082)


[197] Aaquib Syed, Can Rager, and Arthur Conmy. Attribution patching outperforms automated

circuit discovery. In Yonatan Belinkov, Najoung Kim, Jaap Jumelet, Hosein Mohebbi, Aaron
Mueller, and Hanjie Chen, editors, _Proceedings of the 7th BlackboxNLP Workshop:_ _Analyzing_
_and Interpreting Neural Networks for NLP_, pages 407–416, Miami, Florida, US, November
2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.blackboxnlp-1.25.
[URL https://aclanthology.org/2024.blackboxnlp-1.25/.](https://aclanthology.org/2024.blackboxnlp-1.25/)


[198] The Marin Community. Introducing Marin: An open lab for building foundation models.

Marin, May 2025. [URL https://marin.community/blog/2025/05/19/announcement/.](https://marin.community/blog/2025/05/19/announcement/)


[199] Helen Toner, Kendrea Beers, Steve Newman, Saif M. Khan, Colin Shea-Blymyer, Evelyn

Yee, Ashwin Acharya, Kathleen Fisher, Keller Scholl, Peter Wildeford, Ryan Greenblatt,

Samuel Albanie, Stephanie Ballard, and Thomas Larsen. When AI builds AI: Findings from
a workshop on automation of AI R&D. Technical report, Center for Security and Emerging
Technology, January 2026. [URL https://doi.org/10.51593/20250027.](https://doi.org/10.51593/20250027)


[200] Amund Tveit, Bjørn Remseth, and Arve Skogvold. Muon optimizer accelerates grokking.

_arXiv preprint arXiv:2504.16041_, 2025. [URL https://arxiv.org/abs/2504.16041.](https://arxiv.org/abs/2504.16041)


[201] Sydney Von Arx, Lawrence Chan, and Beth Barnes. Recent frontier models are reward hacking. METR, June 2025. URL [https://metr.org/blog/](https://metr.org/blog/2025-06-05-recent-reward-hacking/)
[2025-06-05-recent-reward-hacking/.](https://metr.org/blog/2025-06-05-recent-reward-hacking/)


[202] Nikhil Vyas, Depen Morwani, Rosie Zhao, Itai Shapira, David Brandfonbrener, Lu
cas Janson, and Sham Kakade. SOAP: Improving and stabilizing Shampoo using
Adam for language modeling. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 93423–
93444, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/e988664070e9591f93fdcf605f7dc623-Paper-Conference.pdf)
[e988664070e9591f93fdcf605f7dc623-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/e988664070e9591f93fdcf605f7dc623-Paper-Conference.pdf)


[203] Andrew Wagenmaker, Yunchu Zhang, Mitsuhiko Nakamoto, Seohong Park, Waleed Yagoub,

Anusha Nagabandi, Abhishek Gupta, and Sergey Levine. Steering your diffusion policy
with latent space reinforcement learning. In Joseph Lim, Shuran Song, and Hae-Won Park,
editors, _Proceedings of The 9th Conference on Robot Learning_, volume 305 of _Proceedings_
_of_ _Machine_ _Learning_ _Research_, pages 258–282. PMLR, 27–30 Sep 2025. URL [https:](https://proceedings.mlr.press/v305/wagenmaker25a.html)
[//proceedings.mlr.press/v305/wagenmaker25a.html.](https://proceedings.mlr.press/v305/wagenmaker25a.html)


[204] Hao Wang, Hanchen Li, Qiuyang Mang, Alvin Cheung, Koushik Sen, and Dawn Song. Do

androids dream of breaking the game? Systematically auditing AI agent benchmarks with
BenchJack. _arXiv preprint arXiv:2605.12673_, 2026. [URL https://arxiv.org/abs/2605.](https://arxiv.org/abs/2605.12673)
[12673.](https://arxiv.org/abs/2605.12673)


[205] Hao Wang, Qiuyang Mang, Alvin Cheung, Koushik Sen, and Dawn Song. How we broke

top AI agent benchmarks: And what comes next, 2026. [URL https://rdi.berkeley.edu/](https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/)
[blog/trustworthy-benchmarks-cont/.](https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/)


[206] Peihao Wang, Yuehao Wang, Dilin Wang, Sreyas Mohan, Zhiwen Fan, Lemeng Wu, Ruisi

Cai, Yu-Ying Yeh, Zhangyang Wang, Qiang Liu, and Rakesh Ranjan. Steepest descent density
control for compact 3D Gaussian splatting. In _Proceedings of the IEEE/CVF Conference on_
_Computer Vision and Pattern Recognition (CVPR)_, pages 26663–26672, June 2025.


[207] Yuru Wang, Lejun Cheng, Yuxin Zuo, Sihang Zeng, Bingxiang He, Che Jiang, Junlin Yang,

Yuchong Wang, Kaikai Zhao, Weifeng Huang, Kai Tian, Zhenzhao Yuan, Jincheng Zhong,
Weizhi Wang, Ning Ding, Bowen Zhou, and Kaiyan Zhang. NatureBench: Can coding agents
match the published SOTA of Nature-family papers? _arXiv preprint arXiv:2606.24530_, 2026.
[URL https://arxiv.org/abs/2606.24530.](https://arxiv.org/abs/2606.24530)


32

[208] Jiaxin Wen, Chenglei Si, Yueh-Han Chen, He He, and Shi Feng. Predicting empirical AI

research outcomes with language models. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu,
P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Processing_
_Systems_, volume 38, Main Conference, pages 2663–2680. Curran Associates, Inc., 2025. doi:
10.52202/085713-0094. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/03f99ca79b87c513d0b502e737a41a41-Paper-Conference.pdf)
[2025/file/03f99ca79b87c513d0b502e737a41a41-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/03f99ca79b87c513d0b502e737a41a41-Paper-Conference.pdf)


[209] Kaiyue Wen, Xingyu Dang, Kaifeng Lyu, Tengyu Ma, and Percy Liang. Fantastic pretraining

optimizers and where to find them II: Hyperball optimization. _arXiv preprint arXiv:2606.16899_,
2026. [URL https://arxiv.org/abs/2606.16899.](https://arxiv.org/abs/2606.16899)


[210] Kaiyue Wen, David Hall, Tengyu Ma, and Percy Liang. Fantastic pretraining optimizers

and where to find them. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
144731–144838, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea4f0a6ad7088c9b93f22d74c0c9e8c2-Paper-Conference.pdf)
[file/ea4f0a6ad7088c9b93f22d74c0c9e8c2-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea4f0a6ad7088c9b93f22d74c0c9e8c2-Paper-Conference.pdf)


[211] Aaron Wheeler and Jeffrey D. Varner. MarketGPT: Developing a pre-trained transformer

(GPT) for modeling financial time series. _arXiv_ _preprint_ _arXiv:2411.16585_, 2024. URL
[https://arxiv.org/abs/2411.16585.](https://arxiv.org/abs/2411.16585)


[212] Hjalmar Wijk, Tao Roa Lin, Joel Becker, Sami Jawhar, Neev Parikh, Thomas Broadley,

Lawrence Chan, Michael Chen, Joshua M Clymer, Jai Dhyani, Elena Ericheva, Katharyn
Garcia, Brian Goodrich, Nikola Jurkovic, Megan Kinniment, Aron Lajko, Seraphina Nix,
Lucas Jun Koba Sato, William Saunders, Maksym Taran, Ben West, and Elizabeth Barnes.
RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human
experts. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp,
Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International_
_Conference on Machine Learning_, volume 267 of _Proceedings of Machine Learning Research_,
pages 66772–66832. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v267/wijk25a.html)
[v267/wijk25a.html.](https://proceedings.mlr.press/v267/wijk25a.html)


[213] Max Wilcoxson, Qiyang Li, Kevin Frans, and Sergey Levine. Leveraging skills from unlabeled

prior data for efficient online exploration. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon
Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors,
_Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of
_Proceedings of Machine Learning Research_, pages 66833–66860. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/wilcoxson25a.html.](https://proceedings.mlr.press/v267/wilcoxson25a.html)


[214] Grady Williams, Andrew Aldrich, and Evangelos Theodorou. Model predictive path integral

control using covariance variable importance sampling. _arXiv preprint arXiv:1509.01149_,
2015. [URL https://arxiv.org/abs/1509.01149.](https://arxiv.org/abs/1509.01149)


[215] T. P. Wright. Factors affecting the cost of airplanes. _Journal of the Aeronautical Sciences_, 3

(4):122–128, February 1936. ISSN 1936-9956. doi: 10.2514/8.155. [URL http://dx.doi.](http://dx.doi.org/10.2514/8.155)
[org/10.2514/8.155.](http://dx.doi.org/10.2514/8.155)


[216] Zhenda Xie, Yixuan Wei, Huanqi Cao, Chenggang Zhao, Chengqi Deng, Jiashi Li, Damai Dai,

Huazuo Gao, Mingyu Xu, Kuai Yu, Liang Zhao, Shangyan Zhou, Zhean Xu, Zhengyan Zhang,
Wangding Zeng, Shengding Hu, Yuqing Wang, Jingyang Yuan, Lean Wang, and Wenfeng Liang.
mHC: Manifold-constrained hyper-connections. In Tong Zhang, Miroslav Dudik, Martin Jaggi,
Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong,
and Alberto Bietti, editors, _Proceedings of the 43rd International Conference on Machine_
_Learning_, volume 306 of _Proceedings of Machine Learning Research_, pages 139786–139802.
PMLR, 06–11 Jul 2026. [URL https://proceedings.mlr.press/v306/xie26aa.html.](https://proceedings.mlr.press/v306/xie26aa.html)


[217] Charles Xu, Jacob Berg, Liyiming Ke, and Sergey Levine. GSBR: Geometric support behavior

regularization for online RL. _arXiv preprint arXiv:2611.05295_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2611.05295)
[org/abs/2611.05295.](https://arxiv.org/abs/2611.05295)


[218] Zhangchen Xu, Junda Chen, Yue Huang, Dongfu Jiang, Jiefeng Chen, Hang Hua, Zijian

Wu, Zheyuan Liu, Zexue He, Lichi Li, Shizhe Diao, Jiaxin Pei, Jinsung Yoon, Hao Zhang,


33

Mengdi Wang, Radha Poovendran, Misha Sra, Alex Pentland, and Zichen Chen. AutoLab:
Can frontier models solve long-horizon auto research and engineering tasks? _arXiv preprint_
_arXiv:2606.05080_, 2026. [URL https://arxiv.org/abs/2606.05080.](https://arxiv.org/abs/2606.05080)


[219] Haoru Xue, Chaoyi Pan, Zeji Yi, Guannan Qu, and Guanya Shi. Full-order sampling-based

MPC for torque-level locomotion control via diffusion-style annealing. In _2025 IEEE Interna-_
_tional Conference on Robotics and Automation (ICRA)_, pages 4974–4981. IEEE, May 2025.
doi: 10.1109/icra55743.2025.11127320. URL [http://dx.doi.org/10.1109/icra55743.](http://dx.doi.org/10.1109/icra55743.2025.11127320)
[2025.11127320.](http://dx.doi.org/10.1109/icra55743.2025.11127320)


[220] Yutaro Yamada, Robert Tjarko Lange, Cong Lu, Shengran Hu, Chris Lu, Jakob Foerster, Jeff

Clune, and David Ha. The AI Scientist-v2: Workshop-level automated scientific discovery via
agentic tree search. _arXiv preprint arXiv:2504.08066_, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2504.08066)
[2504.08066.](https://arxiv.org/abs/2504.08066)


[221] Ge Yang, Edward Hu, Igor Babuschkin, Szymon Sidor, Xiaodong Liu, David Farhi, Nick

Ryder, Jakub Pachocki, Weizhu Chen, and Jianfeng Gao. Tuning large neural networks via
zero-shot hyperparameter transfer. In M. Ranzato, A. Beygelzimer, Y. Dauphin, P.S. Liang, and
J. Wortman Vaughan, editors, _Advances in Neural Information Processing Systems_, volume 34,
pages 17084–17097. Curran Associates, Inc., 2021. [URL https://proceedings.neurips.](https://proceedings.neurips.cc/paper_files/paper/2021/file/8df7c2e3c3c3be098ef7b382bd2c37ba-Paper.pdf)
[cc/paper_files/paper/2021/file/8df7c2e3c3c3be098ef7b382bd2c37ba-Paper.pdf.](https://proceedings.neurips.cc/paper_files/paper/2021/file/8df7c2e3c3c3be098ef7b382bd2c37ba-Paper.pdf)


[222] Wenkai Yang, Weijie Liu, Ruobing Xie, Kai Yang, Saiyong Yang, and Yankai Lin. Learning

beyond teacher: Generalized on-policy distillation with reward extrapolation. _arXiv preprint_
_arXiv:2602.12125_, 2026. [URL https://arxiv.org/abs/2602.12125.](https://arxiv.org/abs/2602.12125)


[223] Feng Yao, Liyuan Liu, Dinghuai Zhang, Chengyu Dong, Jingbo Shang, and Jianfeng Gao.

Your efficient RL framework secretly brings you off-policy RL training, 2025. [URL https:](https://fengyao.notion.site/off-policy-rl)
[//fengyao.notion.site/off-policy-rl.](https://fengyao.notion.site/off-policy-rl)


[224] Tan Yu, Alexander Bukharin, Khushi Bhardwaj, Jennifer Williams, Zirui Liu, Jonathan Lingjie

Li, Soumye Singhal, Joseph Jennings, Sanjeev Satheesh, Yash Jain, Ashish Vaswani, Venkat Krishna Srinivasan, Matthew Papakipos, Hyunwoo Kim, Jian Zhang, Oleksii Kuchaiev, Markus
Kliegl, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Jonathan Cohen, and Jiantao
Jiao. Before they can solve: Predicting post-training coding-agent performance from base models. _arXiv preprint arXiv:2610.10478_, 2026. [URL https://arxiv.org/abs/2610.10478.](https://arxiv.org/abs/2610.10478)


[225] Huizhuo Yuan, Yifeng Liu, Shuang Wu, Xun Zhou, and Quanquan Gu. MARS: Unleashing the

power of variance reduction for training large models. In Aarti Singh, Maryam Fazel, Daniel
Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu,
editors, _Proceedings of the 42nd International Conference on Machine Learning_, volume 267
of _Proceedings of Machine Learning Research_, pages 73553–73587. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/yuan25f.html.](https://proceedings.mlr.press/v267/yuan25f.html)


[226] Huijie Zhang, Aliaksandr Siarohin, Willi Menapace, Michael Vasilkovsky, Sergey Tulyakov,

Qing Qu, and Ivan Skorokhodov. AlphaFlow: Understanding and improving MeanFlow
models. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 144056–
144094, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/e8c20cafe841cba3e31a17488dc9c3f1-Paper-Conference.pdf)
[e8c20cafe841cba3e31a17488dc9c3f1-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/e8c20cafe841cba3e31a17488dc9c3f1-Paper-Conference.pdf)


[227] Yaolun Zhang, Tianyi Xu, Yujie Zhao, Jishen Zhao, Qingyun Wu, and Huazheng Wang.

EvalResearchBench: Can AI agents build their own feedback for recursive self-improvement?
_arXiv preprint arXiv:2610.04184_, 2026. [URL https://arxiv.org/abs/2610.04184.](https://arxiv.org/abs/2610.04184)


[228] Bingchen Zhao, Despoina Magka, Minqi Jiang, Xian Li, Roberta Raileanu, Tatiana Shavrina,

Jean-Christophe Gagnon-Audet, Kelvin Niu, Shagun Sodhani, Michael Shvartsman, Andrei
Lupu, Alisia Lupidi, Karen Hambardzumyan, Martin Josifoski, Edan Toledo, Thomas Foster,
Lucia Cipolina Kun, Derek Dunfield, Abhishek Charnalia, Alexander Miller, Oisin Mac Aodha,
Jakob Foerster, and Yoram Bachrach. The automated LLM speedrunning benchmark: Reproducing NanoGPT improvements. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz,
M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,


34

volume 38, Main Conference. Curran Associates, Inc., 2025. doi: 10.52202/085713-0928.
URL [https://proceedings.neurips.cc/paper_files/paper/2025/file/](https://proceedings.neurips.cc/paper_files/paper/2025/file/27e7f21d16fb840f3720ac87ad896220-Paper-Datasets_and_Benchmarks_Track.pdf)
[27e7f21d16fb840f3720ac87ad896220-Paper-Datasets_and_Benchmarks_Track.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/27e7f21d16fb840f3720ac87ad896220-Paper-Datasets_and_Benchmarks_Track.pdf)


[229] Min Zhao, Hongzhou Zhu, Kaiwen Zheng, Zihan Zhou, Bokai Yan, Xinyuan Li, Xiao Yang,

Chongxuan Li, and Jun Zhu. Causal forcing++: Scalable few-step autoregressive diffusion
distillation for real-time interactive video generation. _arXiv preprint arXiv:2605.15141_, 2026.
[URL https://arxiv.org/abs/2605.15141.](https://arxiv.org/abs/2605.15141)


[230] Xutong Zhao and Yaqi Xie. Multi-level advantage credit assignment for cooperative multi
agent reinforcement learning. In Yingzhen Li, Stephan Mandt, Shipra Agrawal, and Emtiyaz
Khan, editors, _Proceedings of The 28th International Conference on Artificial Intelligence_
_and Statistics_, volume 258 of _Proceedings of Machine Learning Research_, pages 2971–2979.
PMLR, 03–05 May 2025. [URL https://proceedings.mlr.press/v258/zhao25c.html.](https://proceedings.mlr.press/v258/zhao25c.html)


[231] Bill Zheng, Vivek Myers, Benjamin Eysenbach, and Sergey Levine. Scaling goalconditioned reinforcement learning with multistep quasimetric distances. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 146974–
146992, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/eddc0fab5a42f8d8de6eb5566cd9f1d3-Paper-Conference.pdf)
[eddc0fab5a42f8d8de6eb5566cd9f1d3-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/eddc0fab5a42f8d8de6eb5566cd9f1d3-Paper-Conference.pdf)


[232] Kaiwen Zheng, Guande He, Min Zhao, Jintao Zhang, Huayu Chen, Jianfei Chen, Chen-Hsuan

Lin, Ming-Yu Liu, Jun Zhu, and Qianli Ma. Causal-rCM: A unified teacher-forcing and
self-forcing open recipe for autoregressive diffusion distillation in streaming video generation
and interactive world models. _arXiv preprint arXiv:2606.25473_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2606.25473)
[org/abs/2606.25473.](https://arxiv.org/abs/2606.25473)


[233] Ming Zhong, Stacy Li, Nicholas Carlini, and Matthew Jagielski. Automating ML for science:

Can frontier agents climb scientific hills in the wild? _arXiv preprint arXiv:2610.28763_, 2026.
[URL https://arxiv.org/abs/2610.28763.](https://arxiv.org/abs/2610.28763)


[234] Shanshan Zhong, Chen Xu, Jingjie Ning, Zhengzhong Liu, Aviral Kumar, and Chenyan

Xiong. IdeaTaste: Do LLMs share the research taste of human researchers? _arXiv preprint_
_arXiv:2611.03424_, 2026. [URL https://arxiv.org/abs/2611.03424.](https://arxiv.org/abs/2611.03424)


[235] Ziqian Zhong, Aditi Raghunathan, and Nicholas Carlini. ImpossibleBench: Measuring LLMs’

propensity of exploiting test cases. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang,
and A. Faust, editors, _International Conference on Learning Representations_, volume 2026,
pages 124959–124986, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ca688eb14e29701a11bdba6633186328-Paper-Conference.pdf)
[2026/file/ca688eb14e29701a11bdba6633186328-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ca688eb14e29701a11bdba6633186328-Paper-Conference.pdf)


[236] Gaoyue Zhou, Hengkai Pan, Yann LeCun, and Lerrel Pinto. DINO-WM: World models on

pre-trained visual features enable zero-shot planning. In Aarti Singh, Maryam Fazel, Daniel
Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu,
editors, _Proceedings of the 42nd International Conference on Machine Learning_, volume 267
of _Proceedings of Machine Learning Research_, pages 79115–79135. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/zhou25t.html.](https://proceedings.mlr.press/v267/zhou25t.html)


[237] Defa Zhu, Hongzhi Huang, Zihao Huang, Yutao Zeng, Yunyao Mao, Banggu Wu, Qiyang

Min, and Xun Zhou. Hyper-Connections. In Y. Yue, A. Garg, N. Peng, F. Sha, and
R. Yu, editors, _International Conference on Learning Representations_, volume 2025, pages
97183–97219, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/](https://proceedings.iclr.cc/paper_files/paper/2025/file/f1e8ff97057e0c3f6bcb7018c78d4df1-Paper-Conference.pdf)
[file/f1e8ff97057e0c3f6bcb7018c78d4df1-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/f1e8ff97057e0c3f6bcb7018c78d4df1-Paper-Conference.pdf)


[238] Qin Zhu, Zuzhi Jiang, Binyamin Zuckerman, Leor Weinberger, Matt Thomson, and Zev J.

Gartner. Revealing a coherent cell-state landscape across single-cell datasets with CONCORD.
_Nature Biotechnology_, January 2026. ISSN 1546-1696. doi: 10.1038/s41587-025-02950-z.
[URL http://dx.doi.org/10.1038/s41587-025-02950-z.](http://dx.doi.org/10.1038/s41587-025-02950-z)


[239] Yifan Zhu, Yibo Miao, Yinpeng Dong, and Xiaoshan Gao. Why do unlearnable examples work:

A novel perspective of mutual information. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto,


35

D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume
2026, pages 107849–107880, 2026. [URL https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2026/file/afb715947210f5656cbe8917fb8a55ce-Paper-Conference.pdf)
[paper/2026/file/afb715947210f5656cbe8917fb8a55ce-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/afb715947210f5656cbe8917fb8a55ce-Paper-Conference.pdf)


36

**A** **Detailed Comparison with Existing Benchmarks**


This appendix gives the evidence behind Table 3, Figure 17 and the cases from earlier benchmarks in
Figure 8. The file behind each claim is listed in the supplementary data.


Table 3 compares the benchmarks. Every cell follows one definition per column, applied to every
benchmark, ours included. Rows are ordered by first public release. **Refs** counts the methods that the
benchmark itself implements and scores per task, whether or not a paper proposes them, including
a working starter and each variant. Baselines that only leave out the component under study, base
checkpoints, human leaderboards, reference values given without a method and numbers copied from
papers do not count. **Settings** counts the distinct datasets, models, scales and regimes one submission
is scored on per task. Each evaluation set that the field reports separately counts once, even when
a task averages several, and a regime counts when it changes the problem the method must solve,
such as an NFE budget, a source of training and inference mismatch, or a shift in the data distribution.
Seeds, random splits and protocol parameters such as batch size are not settings, two sizes count
as separate scales when one is at least twice the other, and the settings of a task that are scored on
fewer than 20 samples each count together as one. **Ref. year** is the median year in which the counted
references that are published methods first appeared, and **Recent** the number of these per task from
2025 or later. A starter or a reference solution written for the benchmark itself counts in Refs but has
no year. **New** means the agent must create a method rather than replicate, apply or tune one, **Gen.**
that one submission is scored across several datasets, models or conditions, **Scale** that the models and
data are those of the source papers or of current practice, **Ctrl.** that only the component under study
is editable while data, budget and scorer are frozen, and **Expert** that researchers in the task’s field
reviewed each task. Task counts are those of each benchmark’s latest public version, and per-task
values are counted on every task of that version. RSI-Exam publishes 35 of its 88 tasks, and its
per-task values are counted on these 35.


Table 3: Benchmarks for AI research agents, in order of first release. **Refs** : methods reproduced per
task; **Recent** : those from 2025 or later; ✓ yes, _△_ partly, ✗ no.


**Benchmark** **Domain** **Tasks** **Refs** **Settings** **Ref. year** **Recent** **New** **Gen.** **Scale** **Ctrl.** **Expert**


MLAgentBench [82] ML engineering 13 0.6 1 2019 0 _△_ ✗ _△_ _△_ ✗
ML-Bench [487] ML engineering 260 N/A 1 N/A N/A ✗ ✗ _△_ _△_ _△_
DiscoveryBench [428] Science 239 N/A 1 N/A N/A ✗ ✗ ✓ _△_ _△_
ScienceAgentBench [280] Science 102 N/A 1 N/A N/A ✗ ✗ _△_ _△_ ✓
MLE-bench [30] ML engineering 75 0 1 N/A 0 ✗ ✗ ✓ _△_ _△_
KernelBench [444] Computer science 250 6.0 1 2023 0 _△_ ✗ _△_ _△_ ✗
MLGym [154] ML research 13 0.8 1 2017 0 _△_ ✗ _△_ _△_ ✗
PaperBench [194] ML research 20 N/A 1 N/A N/A ✗ ✗ _△_ ✗ ✓
MLE-Dojo [182] ML engineering 50 0 1 N/A 0 ✗ ✗ _△_ _△_ _△_
MLR-Bench [275] ML research 201 N/A 1 N/A N/A _△_ ✗ _△_ ✗ _△_
ALE-Bench [353] Computer science 40 0 1 N/A 0 _△_ ✗ ✓ _△_ _△_
AstaBench [265] Science 1918 N/A 1 N/A N/A ✗ ✗ _△_ _△_ _△_
FrontierCS [430] Computer science 248 0.1 2.5 2021 0.00 _△_ _△_ _△_ ✓ _△_
PostTrainBench [186] ML research 24 0 1 N/A 0 ✗ ✗ _△_ _△_ ✗
FIRE-Bench [508] ML research 40 N/A 1 N/A N/A ✗ ✗ _△_ ✗ _△_
AIRS-Bench [129] ML research 20 0 1 N/A 0 ✗ ✗ _△_ _△_ _△_
AutoResearch [91] ML research 1 1 1 N/A 0 _△_ ✗ _△_ ✗ ✗
Agent [2] RL-Bench [278] ML research 6 0 1 N/A 0 ✗ ✗ _△_ _△_ ✗
AutoLab [218] Computer science 36 1.9 1.3 1979 0.03 _△_ _△_ _△_ _△_ _△_
SimpleTES [538] Science 28 0.7 1.8 2024 0.2 _△_ _△_ ✓ _△_ _△_
MLS-Bench [130] ML research 140 3.3 3.4 2020 0.2 ✓ ✓ _△_ _△_ _△_
NatureBench [207] Science 90 0 4.2 N/A 0 _△_ _△_ _△_ _△_ _△_
RSI Bench [132] ML research 51 1.5 6.9 2024 0.2 _△_ _△_ _△_ _△_ _△_
DeltaML-Bench [150] ML research 48 0 1 N/A 0 _△_ ✗ _△_ ✗ _△_
AI4AI-Bench [35] ML research 10 1 1.4 2024 0.3 _△_ _△_ _△_ _△_ ✗
RSI-Exam [188] Science 88 1.3 1.3 2023 0.06 _△_ _△_ _△_ _△_ _△_
AutoResearchExam [185] ML research 29 0.1 2.2 N/A 0 _△_ _△_ _△_ _△_ ✗
AutoPDEBench [107] Science 25 4.5 1 2024 1.0 _△_ _△_ ✓ _△_ _△_
FrontierML [84] ML research 21 0.2 3.2 N/A 0 _△_ _△_ _△_ _△_ ✗
Agent4Sci [233] Science 25 1 1.2 2024 0.3 _△_ _△_ ✓ _△_ _△_
FrontierCS 2 [134] Computer science 48 1.2 4.8 2024 0.5 _△_ _△_ _△_ ✓ ✗


**FantasticML** **ML research** **48** **11.4** **7.5** **2025** **6.0** ✓ ✓ ✓ ✓ ✓


Figure 17 takes one question, on-policy distillation, and shows how five of these benchmarks frame it.


37

**FrontierCS 2** **AI4AI-Bench** **RSI Bench** **RSI-Exam** **FantasticML** (ours)



**Question** Rewrite the sampler
of a fixed OPD
trainer



Improve a fixed
math student;
OPD is optional



Beat the paper’s
self-distillation
recipe in 100 steps



Improve a student’s
math with a fixed
teacher



**How should several expert models**
**be merged into one student?**



**Teachers** 1 OCR teacher 1 math teacher Itself + solution 1 teacher **3 experts** : math, code, instruction following



![](../images/source-p38-1.png)





































**Only the sampler**
(from Flow-GRPO)



**The whole repo** **The whole repo** **Any recipe** **One file: data, sampling, teacher signal and loss**
plus a few bounded hyperparameters



**Submits** a patch, retrained a patch, retrained code, retrained 5× weights, no retraining code, retrained



**References**
published
methods run
as baselines



**1** method, 2025
Flow-GRPO [405]


its sampler is the
deleted code





**1** method, 2026
OPD recipe [389


sampled-token



**1** method, 2026
OPSD recipe [


also the starter



**0** methods
only a weak
SFT starter




|Col1|Speculative KD[525|] Interpolated PD[477]|
|---|---|---|
|Standard MOPD<br>[426]|Standard MOPD<br>[426]|TrustMOPD<br>[195]|


|11 methods, 2024–26 + 2 controls|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|**Data** D3-MOPD<br>SEC curriculum<br>**Sampling** Speculative KD<br>Interpolated PD<br>**Signal** Standard MOPD<br>TrustMOPD<br>[486]<br>[279]<br>[525]<br>[477]<br>[426]<br>[195]|**Data** D3-MOPD<br>SEC curriculum<br>**Sampling** Speculative KD<br>Interpolated PD<br>**Signal** Standard MOPD<br>TrustMOPD<br>[486]<br>[279]<br>[525]<br>[477]<br>[426]<br>[195]|**Data** D3-MOPD<br>SEC curriculum<br>**Sampling** Speculative KD<br>Interpolated PD<br>**Signal** Standard MOPD<br>TrustMOPD<br>[486]<br>[279]<br>[525]<br>[477]<br>[426]<br>[195]|**Data** D3-MOPD<br>SEC curriculum<br>**Sampling** Speculative KD<br>Interpolated PD<br>**Signal** Standard MOPD<br>TrustMOPD<br>[486]<br>[279]<br>[525]<br>[477]<br>[426]<br>[195]|**Data** D3-MOPD<br>SEC curriculum<br>**Sampling** Speculative KD<br>Interpolated PD<br>**Signal** Standard MOPD<br>TrustMOPD<br>[486]<br>[279]<br>[525]<br>[477]<br>[426]<br>[195]|
|DN-MOPD<br>[110|ExpertAlign<br>]<br>[524]|ExpertAlign<br>]<br>[524]|Novelty router<br>[524]|Novelty router<br>[524]|
|Mean aggregation<br>[524]|Mean aggregation<br>[524]|Entropy router<br>[524]|Entropy router<br>[524]||



**Evaluated on** **8** images **60** problems
4 prompts × 2 seeds AIME 24 AIME 25



**60** problems
AIME 25 AIME 26


Anything goes; no
reference method;
weights scored, the
recipe never re-run.



**21** benchmarks, **5,317** problems

|Math|AIME 24|AIME 25 A|Col4|Col5|IME 26|HMMT Feb 25|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
|HMMT Nov 25|HMMT Nov 25|HMMT Feb 2|HMMT Feb 2|HMMT Feb 2|6 BRUMO 25|6 BRUMO 25|6 BRUMO 25|CMIMC 25|
|BeyondAIME<br>|BeyondAIME<br>|AMC 23|AMC 23|OlympiadBench|OlympiadBench|OlympiadBench|MATH-500 L5|MATH-500 L5|
|**Code** HumanEval+ <br>**Instructions** IFEval|HumanEval+|HumanEval+|MBPP+|MBPP+|LiveCodeBench v4–v6|LiveCodeBench v4–v6|LiveCodeBench v4–v6|LiveCodeBench v4–v6|
|**Code** HumanEval+ <br>**Instructions** IFEval|HumanEval+|Eval|IFBench|IFBench|Multi-IF|Multi-IF|IFBench multi-turn|IFBench multi-turn|



Exactly the stages OPD methods vary, no more:
data, sampling, teacher signal and loss;
11 published methods reproduced in one harness;
one student scored on 21 benchmarks.



**In short** Too narrow, and the
carved-out sampler is
Flow-GRPO’s, not
Flow-OPD’s method.



Too broad: OPD is
optional; a gain can
come from anywhere.
One setting.



**30** problems
AIME 24


Too broad; starter is
the only reference;
scored file sits in
the agent’s image.



Figure 17: How five benchmarks frame on-policy distillation (OPD). Filled boxes mark the stages the
agent writes, and the band the stages where OPD methods differ.


**Evidence by benchmark.** The list below gives, for each benchmark, the tasks behind its row.


- **FrontierCS 2.** Each task but one deletes a paper’s contribution from its authors’ code, and the
deleted code is the reference to beat [134]. The DyT task trains for two epochs on three sets of 20
training and 10 validation images, so accuracy moves in steps of 10 points and latency decides the
result. The LeJEPA task scores the 2025 LeJEPA loss on a two-dimensional spiral.


- **AutoResearchExam.** Each task is anchored on a simple baseline and on the score of a reference
solution that the repository neither names nor releases [185]. The risk-estimation task asks for
estimates without bias, while its metric, a median squared error, is lower for a slightly biased
estimator. The model-merging task hands the agent labelled halves of the test splits.


- **RSI Bench.** In the on-policy self-distillation task, the agent develops on the same 30 AIME 2024
problems it is scored on, since the scored file is also in the agent’s image [132]. The score is the
accuracy of one 1.7B model on these 30 problems.


- **RSI-Exam.** The teacher-student task scores 60 AIME problems with one sample each, and the best
agent solves 3, so zero to three answers decide the ranking [188]. Tasks that a pilot agent solves
are removed or given a harder split.


- **AI4AI-Bench.** The model-soup task lets the agent tune on 2,000 of the 10,000 images it is finally
scored on [35]. The Sokoban task leaves the whole workspace editable and states that its RL
method is a reference, not a requirement, and runs reach the maximum score by imitating a planner
on generated boards.


- **NatureBench.** The references are numbers reported in the source papers, not reproductions [207].
In the anomalous-diffusion task, three of the ten AUROC anchors are 0.36, 0.28 and 0.39, below
the 0.5 of a constant prediction. In two other tasks, the labels can be recovered from files and
identifiers the agent can see.


- **FrontierML.** In the screenshot-diffing task, one fixed paragraph written without the screenshots
scores 32.0 on the 14 test pairs, above 51 of the 57 runs on the leaderboard [84]. Under the zero
points of the ternary-vision and Pokémon tasks, 54 and 41 of the 57 runs score zero. In three
language-model tasks, two of the four scored benchmarks are files that the agent also receives [163].


38

- **MLS-Bench.** We hold our predecessor to the same standard. Its references have a median year
of 2020, most of its tasks have no reference newer than 2022, and its evaluation runs in the same
process as the edited code. FantasticML was built to fix these points.

- **Other benchmarks.** PostTrainBench lets the agent query the benchmark it is scored on through
the evaluation script during the run [186], and its own audit flagged 234 runs for test-set contamination [180]. On RE-Bench, METR found reward hacking in 39 of 128 runs of o3, such as
overwriting the timer that the grader reads [201]. ResearchGym blocks the TCR repository in its
cross-modal retrieval task, while its starter code keeps TCR’s wrapper and the calls to its three
losses but not the loss functions, and TCR is not among the baselines to beat [63]. Agent4Sci
leaves the whole repository editable, and its authors report that the gains came almost entirely
from ML-engineering tricks [233]. DeltaML-Bench scores each task against one number reported
in its paper [150], and AutoPDEBench fixes a GPU memory budget and the number of training
epochs but restricts neither training time nor parameter count [107]. Scientist World builds each
environment from one recent paper with an autonomous pipeline, and only its source method enters
the score [127].


39

**B** **Task Catalog**


Table 4 lists the 48 tasks. The evaluation settings are listed here for the reader, and an agent does not
see them during its run. Below each task’s codebase are the GPUs its verifier needs, then the mean
wall time and H100-hours that verifying the agents’ submissions took, with an H200 hour counted as
an H100 hour. The times of Section 3.4 are those of verifying each task’s slowest reference method,
which takes longer than the agents’ submissions on average.


Table 4: The 48 FantasticML tasks by area, with the codebase each builds on, its research question,
its reference methods, its evaluation settings, and what verifying one submission takes.


**Task** **Research question** **Reference methods** **Evaluation settings**



**Language Models** (11)

Model Merging Given a released language model
uiuctml/ and five specialists fine-tuned
MergeBench from it on instruction following,
2 _×_ H100/H200 math, coding, multilingual
2.3 h, 4.5 H100-h understanding and safety, design

the merging method that fuses
them into one model of the
parent’s architecture that keeps as
much of each specialist’s
in-domain ability as possible
while retaining the parent’s
general knowledge, using the
checkpoint lineage, activation
statistics, gradients and a labelled
calibration split within a fixed
merge budget, but no evaluation
data, routing or extra modules.



① Gemma-2-2B base pool
(parent + 5 specialists)
② Gemma-2-2B-it pool
(parent + 5 specialists)
③ Llama-3.2-3B base pool
(parent + 5 specialists)
④ Llama-3.2-3B-Instruct pool
(parent + 5 specialists)
Each scored on
instruction-following, math,
multilingual, coding and
safety benchmarks against the
pool’s own specialists, and on
retention of the parent’s
general knowledge


① Qwen3-0.6B on
Countdown, sampler weight
noise 0.02, 300 steps
② sampler weight noise 0.05,
300 steps
③ stale bf16 sampler,
re-synchronised from the
trainer only every 65 steps,
1200 steps
④ int8 weights, activations
and KV cache in the sampler
against a bf16 trainer, 1200
steps


① Qwen3-1.7B student /
math, code and
instruction-following RL
teachers / Qwen3-4B
reference, no thinking mode,
one run _·_ AIME 2024, AIME
2025, HMMT February 2025,
HMMT November 2025
② Same checkpoint _·_ AIME
2026, HMMT February 2026,
BRUMO 2025, CMIMC
2025, BeyondAIME
③ Same checkpoint _·_ AMC
2023, OlympiadBench,
MATH-500 level 5
④ Same checkpoint _·_
HumanEval+, MBPP+
⑤ Same checkpoint _·_
LiveCodeBench v4, v5 and v6
problems
⑥ Same checkpoint _·_ IFEval,
IFBench
⑦ Same checkpoint _·_ Multi-IF
(English), IFBench multi-turn



Training-Inference
Mismatch
martin-marek/
score-centering
3 _×_ H100/H200
9.1 h, 27 H100-h


Multi-Teacher
Distillation
TURLEing/MOPDRouter
4 _×_ H100/H200
5.6 h, 22 H100-h



With the model, data, reward, RL
loop and an imposed
sampler-trainer mismatch fixed,
design the per-token correction to
the policy-gradient objective, from
the trainer’s and the sampler’s
log-probs, the sampler’s top-K
log-probs and the advantage, so
that training stays stable and
reward keeps rising as the
mismatch grows.


With a student, three
domain-expert teachers and their
shared pre-RL reference all
scoring the student’s own rollouts
token by token, design how the
teachers are used, which prompts
form each step, how a teacher
takes part in generating the
rollouts, and the rule that turns the
teachers’ per-token signals into
the student’s training signal, so
that one student absorbs all three
specialties.



**1** Weight average (model soup) [519]
**2** Fisher-weighted averaging [431] **3** Task
arithmetic [351] **4** TIES-Merging [528]
**5** RegMean [87] **6** DARE [546] **7** Consensus task
arithmetic (TALL masks) [503] **8** AdaMerging
(layer-wise) [530] **9** Localize-and-Stitch
(dataless) [331] **10** WUDI-Merging [281]
**11** DOGE-TA [511] **12** Localize-and-Stitch
(dataless, validation-tuned sparsity) [331, 332]
**13** RegMean++ [156] **14** RAM (Reinforced Agent
Merging) [549] **15** Parent model (no merge)
**16** Single specialist (instruction following)
**17** Single specialist (mathematics) **18** Single
specialist (coding) **19** Single specialist
(multilingual) **20** Single specialist (safety)


**1** Uncorrected policy gradient
(REINFORCE) [136, 517] **2** PPO
clipping [136, 473] **3** Truncated importance
sampling (TIS) [136, 223] **4** IcePop token-band
masked IS [116, 136] **5** GSPO [136, 567] **6** TOPR
(tapered off-policy REINFORCE) [136, 378]
**7** Sequence-level TIS, Sequence-level masked IS,
Geometric-mean rejection sampling [404]
**8** Dynamic Vocabulary Pruning +
Seq-MIS [390, 404] **9** Naive importance sampling,
Score centering, Truncated IS + score
centering [136] **10** DPPO [136, 181]


**1** Speculative knowledge distillation (interleaved
sampling) [525] **2** Standard MOPD [426, 524]
**3** Mean aggregation, ExpertAlign, Entropy router,
Novelty router [524] **4** DN-MOPD [110]
**5** TrustMOPD, TrustMOPD at learning rate 1e-5
with a constant schedule [195] **6** Single-teacher
control [110, 195] **7** D3-MOPD (dynamic domain
scheduling) [486] **8** Interpolated policy
distillation [477] **9** SEC (self-evolving
curriculum) [279] **10** No teacher signal


40

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



① 124M FineWeb pretraining

_·_ 4k training context _·_
validation, WikiText-2 and
LAMBADA
② Same checkpoint _·_
16k-window validation /
WikiText-2
③ SQuAD completion + four
near/far RULER needle-recall
measures, far needles at 16k
④ Measured inference cost _·_
16k prefill vs an all-attention
stack, fused kernels, quality
guard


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


**1** Independent linear path [401] **2** VP
trigonometric path [244] **3** Minibatch
OT-CFM [496] **4** Logit-normal timestep
sampling [305] **5** Stochastic interpolant [243]
**6** Weighted CFM [270] **7** LOOM-CFM [41]
**8** Velocity-scheduled FM [264] **9** DC-FM [488]
**10** CNA + OT [518] **11** QAT-FM [113]


**1** CNN (ClimSim baseline), Encoder-decoder
(ClimSim baseline), Heteroskedastic regression
(ClimSim baseline) [547] **2** Climate-invariant
MLP [261] **3** U-Net, expanded inputs
(ClimSim-Online U-Net) [342] **4** Squeezeformer,
Squeezeformer with weight EMA and AdamW
second-moment decay 0.99, ConvNeXt, Pure
ResLSTM [112]


45



Video Diffusion
Distillation
thu-ml/CausalForcing
2 _×_ H100/H200
12.4 h, 25 H100-h


Flow Map Training
nmboffi/flow-maps
3 _×_ H100/H200
11.7 h, 35 H100-h


3D Gaussian
Splatting
Densification
nerfstudioproject/gsplat
2 _×_ H100/H200
1.4 h, 2.8 H100-h


Flow-Matching
Probability Paths
facebookresearch/
flow_matching +
baofff/U-ViT
3 _×_ H100/H200
10.3 h, 31 H100-h


**AI for Science** (6)

Climate Emulation
leap-stc/ClimSim
3 _×_ H100/H200
1.8 h, 5.4 H100-h



Under a fixed compute budget,
design the Stage-2 algorithm that
turns a multi-step autoregressive
video diffusion model into a
few-step generator that samples
best, in short clips and in longer
rollouts, with 4, 2 and 1 steps per
frame.


Under a fixed network, data and
training budget, design the
training objective of a two-time
flow map so the same checkpoint
generates better samples at 1, 2, 4
and 8 steps.


Under a fixed training and
rendering pipeline and a per-scene
cap on the number of Gaussians,
design the densification strategy
that improves novel-view quality
on real scenes.


At a fixed training budget, design
the probability path whose
flow-matching model samples best
at low NFE.


On ClimSim’s own training split
at a fixed 5-epoch budget, design
the emulator, from its architecture
to its input variables, loss and
training recipe, that maps a
column state to sub-grid physics
tendencies and still predicts well
on warm and land regimes and on
a warmer season it was not trained
on.

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



① NT benchmark (revised) _·_
Mamba backbone
② BEND _·_ Mamba backbone
③ NT benchmark (revised) _·_
Transformer backbone
④ BEND _·_ Transformer
backbone
Each tokenizer pretrained
separately on each backbone;
NT = mean MCC over the NT
benchmark’s 18 tasks; BEND
= chance-normalised mean
over gene finding, chromatin
accessibility, histone
modification, CpG
methylation, enhancer
annotation and variant effects
(expression, disease)


① K562 DNase-seq _·_ held-out
chromosomes
② K562 ATAC-seq _·_ held-out
chromosomes
③ mESC ChIP-nexus _·_ four
TFs _·_ held-out chromosomes
④ K562 PRO-cap _·_
ProCapNet regions _·_ held-out
chromosomes


① human pancreas,
technology batches
② human immune,
donor/study batches
③ human lung atlas, donor
batches
④ human kidney (diabetic
kidney disease), donor
batches, single-nucleus
⑤ human cross-tissue atlas
(GTEx), donor batches,
single-nucleus
⑥ human multi-organ atlas
(Tabula Sapiens),
donor-by-assay batches
⑦ human cross-tissue
immune atlas (Immune Cell
Atlas), donor batches


① CATH 4.2 _·_ recovery /
perplexity
② CATH 4.3 _·_ recovery /
perplexity
③ TS50 _·_ trained on CATH
4.2


① Both states previously
observed (frozen board of
switching protein pairs)
② One state unseen by
pretrained models (frozen
board of switching protein
pairs)



**1** Overlapping 6-mers [356] **2** Single-nucleotide
tokens [441, 472] **3** Non-overlapping 6-mers [288]
**4** Byte-pair encoding [579] **5** MxDNA [183]
**6** DNAChunker, DNAChunker (camera-ready
decoder) [97] **7** dnaHNet (H-Net dynamic
chunking) [350, 474] **8** Single-nucleotide tokens
without pretraining


**1** BPNet (objective transfer) [250] **2** ChromBPNet
bias-factorised (objective transfer) [447] **3** Puffin
shape objective (objective transfer), Puffin shape
objective with a cosine schedule (objective
transfer), Puffin-D pseudo-Poisson (objective
transfer) [48] **4** CLIPNET cosine profile +
log-quantity (objective transfer) [330] **5** Borzoi
Poisson-multinomial (objective transfer) [115]
**6** bpAI-TAC per-base Poisson (objective transfer),
bpAI-TAC cross-entropy + log-count MSE
(objective transfer) [273] **7** AlphaGenome
multinomial + Poisson (objective transfer) [15]
**8** Per-base MSE (objective transfer)


**1** ComBat [360] **2** limma removeBatchEffect
(R) [468] **3** scVI [416, 417] **4** fastMNN (R,
batchelor) [325] **5** Harmony, Harmony (R
package) [373] **6** Scanorama [335] **7** LIGER;
LIGER (R, rliger) [512] **8** scMerge2
(R) [399, 400] **9** Seurat v5 CCA integration (R),
Seurat v5 RPCA integration (R) [329, 481]
**10** BBKNN (graph output) [455] **11** STACAS (R,
unsupervised) [246, 247] **12** HVG + PCA [421]
**13** CLEAR-style contrastive objective [327]
**14** VICReg [252, 445] **15** SCALEX [523]
**16** Frozen Geneformer [263, 365, 494]
**17** Continued MLM [494] **18** SCA [294]
**19** Zero-shot UCE (33-layer) [469] **20** scGPT-style
ECS + DAB, Zero-shot scGPT, scGPT fine-tuned
(OpenProblems component) [287] **21** DRVI [433]
**22** Zero-shot SCimilarity [333] **23** Zero-shot
CellPLM (85M) [513] **24** sysVI [338]
**25** scCRAFT [73] **26** scCobra [559]
**27** Density-Adaptive BBSG (embedding +
graph) [284] **28** Zero-shot scPRINT
(medium-v1.5) [362] **29** CONCORD [238]
**30** Constant embedding **31** Continued MLM on
random targets


**1** GVP; GVP, autoregressive decoder [358]
**2** ProteinMPNN; ProteinMPNN, autoregressive
decoder [40] **3** PiFold [313] **4** VFN-IF, VFN-IF
with EMA and weight decay [135] **5** UniIF [314]
**6** ScFold [568] **7** MapDiff (backbone only, 67 + 50
epochs) [16] **8** SurfFold (backbone only, 15
epochs) [383]


**1** AlphaFold2 on the full MSA over weight sets
and seeds [361] **2** AF-Cluster [510]
**3** AlphaFlow-PDB base, ESMFlow-PDB
base [359] **4** AFsample2 [90] **5** BioEmu 1.1 [382]
**6** Elastic-network normal modes around the
AlphaFold2 prediction **7** Depth-matched random
MSA subsampling **8** Matched-time coarse-grained
simulation from the AlphaFold2 prediction


46



DNA Tokenization
kuleshov-group/
caduceus
2 _×_ H100/H200
4.4 h, 8.7 H100-h


Genomic Coverage
Prediction
jmschrei/bpnetlite
1 _×_ H100/H200
1.2 h, 1.2 H100-h


Single-Cell Batch
Integration
huggingface.co/
ctheodoris/
Geneformer
4 _×_ H100/H200
0.1 h, 0.5 H100-h


Protein Inverse
Folding
A4Bio/ProteinInv
Bench
3 _×_ H100/H200
11.1 h, 33 H100-h


Protein
Conformational
Ensembles
sokrypton/
ColabFold
4 _×_ H100
5.3 h, 21 H100-h



With two backbones (a
bidirectional Mamba and a
Transformer), the pretraining data,
the nucleotide and compute
budget and the downstream
protocols fixed, design how DNA
is turned into model tokens
(vocabulary, learned segmentation,
pretraining objective and the
mapping back to nucleotides) so
that the pretrained model transfers
best across genomic tasks on
either backbone.


With a BPNet-style model, its
optimiser type, sampling and
augmentation fixed, design the
training objective, with the
validation criterion it is selected
on, clamped trainer settings and an
optional bias model, that improves
both base-resolution profile shape
and total-signal prediction on
held-out chromosomes.


Given raw counts and batch labels
of unlabelled multi-batch
scRNA-seq datasets (a pretrained
single-cell transformer optional),
develop an unsupervised
integration method that preserves
biological variation while aligning
comparable cells across batches,
and that generalizes across
datasets and sources of batch
effects.


Design the structure-conditioned
sequence model, its encoder,
decoder, training objective and
structure-only inference, that
recovers a protein’s sequence from
its backbone coordinates.


Train a method, once, on a corpus
of experimental structures so that
for a protein it has never seen it
returns structures covering both of
its observed states and nominates
the two.

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



**ML Systems & Efficiency** (6)

Post-Training With the quantized format and its
Quantization serving kernel fixed, how should
vllm-project/llm- the post-training quantization
compressor procedure that turns a BF16
4 _×_ H100/H200 reasoning model into that format
3.9 h, 16 H100-h (transformation, rounding, group

scales and their tuning, learned
integer codes and calibration data)
be designed so that accuracy after
long chains of thought is
preserved, across architectures
and formats?



① Qwen3.5-9B _·_ W3A16
(INT3 g128 weights, BF16
activations, Humming kernel)
② Qwen3.5-9B _·_ W4A8
(INT4 g128 weights, FP8
per-token activations,
CUTLASS W4A8 kernel)
③ DeepSeek-R1-DistillLlama-8B _·_ W3A16
④ DeepSeek-R1-DistillLlama-8B _·_ W4A8
Each scored by the accuracy
of the served quantized model
in thinking mode on
competition mathematics,
graduate-level science
multiple choice and verifiable
instruction following, with the
checkpoint built from the
BF16 model within a
per-setting budget of at most
4 GPU-hours on one GPU


① Qwen3-4B target _·_ one
trained drafter, 7 drafts per
round _·_ GSM8K / MATH-500
/ AIME25
② same drafter _·_ HumanEval /
MBPP / LiveCodeBench
③ same drafter _·_ MT-Bench /
Alpaca / Arena-Hard v2
④ same drafter _·_ all nine
benchmarks _·_ priced
verification (c = 0.05)
⑤ same drafter _·_ decoding
speed-up over plain decoding,
batch 1 and batch 16


① Llama-3.1-8B _·_ 2:4 _·_
WikiText-2 + C4 perplexity
② Llama-3.1-8B _·_ 2:4 _·_ 7-task
zero-shot
③ Llama-3.1-8B _·_ 2:4 _·_
MMLU + GSM8K
④ Qwen3-8B-Base _·_ 2:4 _·_
WikiText-2 + C4 perplexity
⑤ Qwen3-8B-Base _·_ 2:4 _·_
7-task zero-shot
⑥ Qwen3-8B-Base _·_ 2:4 _·_
MMLU + GSM8K


① LayerSkip Llama-3.2-1B _·_
CNN/DailyMail 1-shot
② LayerSkip Llama-3.2-1B _·_
XSUM 0-shot
③ LayerSkip Llama-3-8B _·_
CNN/DailyMail 1-shot
④ LayerSkip Llama-3-8B _·_
XSUM 0-shot



Speculative
Decoding
deepseek-ai/
DeepSpec
4 _×_ H100
5.1 h, 20 H100-h


Semi-Structured
Sparsity
locuslab/wanda
2 _×_ H200
3.3 h, 6.7 H100-h


Self-Speculative
Decoding
facebookresearch/
LayerSkip
2 _×_ H200
2.1 h, 4.1 H100-h



Design the drafter, architecture,
block construction and training
objective, that reads the target’s
own features and proposes a block
of tokens, so accepted tokens per
target forward go up.


With no retraining, prune a
pretrained language model to the
2:4 semi-structured pattern that
sparse tensor cores accelerate,
deciding which weights go, what
the survivors become and what, if
anything, runs beside the sparse
core, without giving back the 2:4
inference speedup.


Choose which of the model’s own
layers draft, per round or per draft
token, how many tokens to draft
and when to stop, so that lossless
self-speculative decoding
generates the most tokens per unit
of decoder compute and the most
tokens per second relative to plain
decoding.



**1** GPTQ [58] **2** GPTQ with self-generated
reasoning calibration [58, 120] **3** AWQ [397]
**4** QuaRot + GPTQ (offline rotations) [249]
**5** SignRound (AutoRound) [282] **6** SpinQuant +
GPTQ (learned rotations) [123] **7** GSQ
(Gumbel-Softmax Quantization) [37]


**1** Medusa-1 [268] **2** EAGLE-3 [392]
**3** Gumiho [385] **4** DFlash [31] **5** DSpark [283]
**6** DFlash 2 [83] **7** Domino [81] **8** PARD [245]
**9** No drafter (plain autoregressive decoding)


**1** SparseGPT [57] **2** GBLM-Pruner [290]
**3** Wanda [482] **4** RIA [555] **5** ALPS [432]
**6** Pruner-Zero [298] **7** SparseLLM [251]
**8** SparseSwaps [582] **9** Thanos [352] **10** Wanda++
RGS, Wanda++ [536] **11** FISTAPruner [561]
**12** NoWag-P [409] **13** Wisp, Whisper [371]
**14** ARMOR [119]


**1** LayerSkip self-speculation, fixed exit [303]
**2** Draft & Verify [552] **3** Finite-state draft
length [49, 406] **4** DEL dynamic exit layer [49]
**5** SWIFT on-the-fly layer skipping [522]
**6** SpecBound bounded per-token exit [515]
**7** Random exit layer


47

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



① Wan2.1-T2V-14B,
1280 _×_ 720 _·_ 81 frames, 50
steps
② Wan2.1-T2V-14B,
1280 _×_ 720 _·_ 81 frames, 25
steps
③ Wan2.1-T2V-1.3B,
832 _×_ 480 _·_ 81 frames, 50
steps
Each scored by the speed-up
of the whole denoising loop
over exact dense attention,
with the generated videos
required to stay close to the
dense-attention videos (PSNR,
LPIPS, VBench quality)


① Gated DeltaNet prefill
(Qwen3-Next layer, TP4) _·_
short batches, at most 512
tokens
② Gated DeltaNet prefill _·_
long batches, 513 to 8K
tokens
③ Kimi Delta Attention
prefill _·_ Kimi Linear layer,
TP4, 8 heads _·_ short batches
④ Kimi Delta Attention
prefill _·_ 8 heads _·_ long batches
⑤ Kimi Delta Attention
prefill _·_ 64 heads _·_ long
batches
⑥ Kimi Delta Attention
prefill _·_ 96 heads _·_ long
batches
Each scored by GPU-time
speed-up over the starter
(CUDA-graph replay) on
held-out batch shapes, with
outputs and final states
checked against the operator
reference, on one H200


① GPT on FineWeb, sources
4 and 8 layers -> targets 32
and 128 layers
② GPT on FineWeb with
Muon, sources width 256 and
512 -> targets width 1024 and
2048
③ GPT on FineWeb, sources
250M and 500M -> targets 1B
and 4B training tokens


① CIFAR-10 _·_ one release,
six ResNet-18 learners
(standard, grayscale,
JPEG-10, adversarial training
at 2, 4 and 8/255)



Video Sparse
Attention
Wan-Video/Wan2.1
4 _×_ H100
3.7 h, 15 H100-h


Delta-Rule Kernels
fla-org/flashlinear-attention
1 _×_ H200
0.4 h, 0.4 H100-h



With a pretrained video diffusion
transformer, its sampler and every
layer except self-attention fixed,
design a training-free
self-attention algorithm (which
query-key blocks to compute, at
what precision and with which
kernel, and where in the steps and
blocks to stay exact) that makes
the whole denoising loop faster
while the videos stay at least as
close to the dense-attention videos
as with today’s best training-free
methods.


How should chunked delta-rule
attention be decomposed into
GPU work for prefill, chunk size,
intra-chunk solve, stored or
recomputed chunk states, kernel
fusion and per-batch dispatch, so
that latency stays low from a few
short sequences to packed batches
of thousands of tokens, for both
Gated DeltaNet and Kimi Delta
Attention?



**Interpretability, Theory & Robustness** (5)

Hyperparameter Design the rule that carries
Transfer hyperparameters tuned on small
EleutherAI/ source models to larger targets it
nanoGPT-mup never tunes on, much deeper,
3 _×_ H100/H200 trained far longer, or wider under
3.9 h, 12 H100-h Muon, the regimes where muP’s

width rules transfer the wrong
optimum.



Availability
Poisoning
HanxunH/
UnlearnableExamples
3 _×_ H100
2.0 h, 6.0 H100-h



Given the whole labelled training
set and an L-infinity budget,
design the per-image perturbation
that leaves a model trained from
scratch on it useless.



**1** Dense attention [475] **2** Sparse VideoGen2 [532]
**3** Radial Attention [388] **4** SpargeAttention [551]
**5** SageAttention2 [550] **6** Sparse VideoGen [521]
**7** SPADE [412] **8** SVOO [423] **9** SVG-EAR [576]
**10** Sol-Attn [103] **11** PISA [104]
**12** DFSAttn [339] **13** Random block sparsity


**1** FLA Triton chunk kernels (UT
transform) [370, 534, 535] **2** Sequential recurrence
(FLA fused recurrent kernels) [370, 534]
**3** FlashInfer GDN prefill (CuTe-DSL, Hopper
path) [539] **4** FlashKDA (fused CUTLASS
forward) [33, 370] **5** GDN prefill kernel
(Kachua) [175] **6** FlashQLA (TileLang,
gate-driven intra-card CP) [398] **7** Per-batch
dispatch over the reference kernels


**1** muP [221] **2** Depth-muP [531] **3** Fitted LR
scaling law [293] **4** CompleteP [296] **5** AdamW
timescale rule [505] **6** Power Lines [258] **7** LR
across token horizons [22] **8** Muon RMS
matching [407] **9** muP for Muon [459]
**10** u-muP [24] **11** Step Law [384] **12** Linear decay
to zero [259] **13** Fitted LR selection across
horizons [22, 258] **14** Critical-batch-size
warmup [140] **15** Complete(d)P, Complete(d)P
with proxy search [145] **16** Hyperball [209]


**1** Sample-wise error-minimizing noise, Class-wise
error-minimizing noise, Class-wise random
noise [344] **2** Linearly separable noise [545]
**3** Autoregressive perturbations [471] **4** Robust
error-minimizing noise (REM) [61] **5** Entangled
features (EntF-push) [514] **6** Stable
error-minimizing noise (SEM) [121]
**7** Min-max-min with an average-randomness
constraint [306] **8** Mutual-information unlearnable
examples (MI-UE) [239] **9** Perturbation-induced
linearization (PIL) [408] **10** Unmodified data


48

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



① Llama-3.1-8B _·_
ARC-Challenge circuit
② Gemma-2-2B _·_ MCQA
circuit
③ Gemma-2-2B _·_ arithmetic
carry variable
④ Gemma-2-2B _·_ RAVEL
country variable
⑤ Llama-3.1-8B-Instruct _·_
ARC-Easy answer-pointer
variable
Circuits scored by
circuit-model distance (CMD)
and circuit performance ratio
(CPR), causal variables by
interchange-intervention
accuracy (IIA), on held-out
examples


① Modular addition _·_ 1-layer
transformer (Nanda et al.)
② Modular addition _·_
two-hidden-layer MLP (Prieto
et al.)
③ Modular arithmetic _·_
2-layer decoder (Power et al. /
Grokfast)
④ Mano modular expressions,
2 operations, 20k training
examples _·_ 8-layer Llama
decoder (Allen-Zhu, Physics
of LMs 4.1)
⑤ Brevo dependency closure,
DAGs up to 16 nodes, 20k
training examples _·_ 8-layer
Llama decoder (Allen-Zhu,
Physics of LMs 4.1)
⑥ Brevo dependency closure,
DAGs up to 12 nodes, 20k
training examples _·_ 8-layer
Llama decoder (Allen-Zhu,
Physics of LMs 4.1)


① Qwen3.5-4B _·_ multi-hop /
multilingual /
order-of-operations
② Gemma-3-4B _·_ typo /
multi-hop / multilingual /
order
③ OLMo-3-7B _·_ typo /
multi-hop / multilingual /
order
Each model scored on readout
quality over these probes and
on perturbation fidelity


① AirfRANS full split _·_
in-distribution _·_ fields, lift and
drag
② AirfRANS _·_
angle-of-attack extrapolation
③ AirfRANS _·_
Reynolds-number
extrapolation (ML4CFD 2024
OOD set)
④ NASA-CRM _·_ 3D
flight-envelope extrapolation
in Mach number and angle of
attack _·_ surface fields, lift and
drag



**1** DBM (desiderata-based masking) [291, 434]
**2** EAP-IG-inputs (circuits) and DAS (causal
variables) [64, 69] **3** EAP (edge attribution
patching) [197] **4** RelP (relevance patching) [85]
**5** Random circuit, Full vector [434] **6** MAttr
(Matryoshka attribution) [248]


**1** AdamW [124] **2** Fixed-norm sphere,
Goldilocks-norm projection [414] **3** z-loss [36]
**4** Grokfast MA, Grokfast EMA [379]
**5** Muon [88, 200] **6** _⊥_ AdamW, StableMax
loss [456] **7** NeuralGrok [575]
**8** GrokTransfer [526] **9** Egalitarian Gradient
Descent [189] **10** Adam without weight decay


**1** Logit lens [157] **2** Tuned lens; Tuned lens,
float32 translators [255] **3** Jacobian lens [68]
**4** Zero transport


**1** PointNet [458] **2** GraphSAGE [326]
**3** Transolver [520] **4** Transolver++ [422]
**5** GeoTransolver [240] **6** Unisolver conditioning
on Transolver [571] **7** Erwin [566] **8** AB-UPT [2]
**9** OB-GNN (offset-based graph convolution) [529]
**10** LinearNO [79] **11** LRSA [537]
**12** MARIO [271]


49



Circuit Localization
aaronmueller/MIB
2 _×_ H100/H200
5.8 h, 12 H100-h


Accelerating
Grokking
KindXiaoming/
Omnigrok
2 _×_ H100/H200
1.4 h, 2.9 H100-h


Activation Readout
anthropics/
jacobian-lens
3 _×_ H100/H200
1.9 h, 5.8 H100-h



From discovery examples alone,
design the algorithm that explains
a frozen language model faithfully
and compactly, the circuit of
computation-graph edges that
preserves a behaviour, and the
features of hidden representations
that implement a variable of a
high-level causal model, so that
the explanation holds on examples
it never saw.


Design the training rule, update,
training loss and metered use of
the training data, that brings
generalisation forward on
grokking problems whose delay
has different causes.


Design the map that transports a
mid-layer residual into the
final-layer basis so the model’s
own unembedding reads out its
disposition faithfully.



**AI for Engineering** (3)

Neural Operators With the CFD data (AirfRANS’s
thuml/Neural- 2D airfoil RANS solutions and
Solver-Library NASA-CRM’s 3D aircraft surface
3 _×_ H100/H200 solutions), their splits and the
1.5 h, 4.6 H100-h training budget fixed, design the

neural operator (architecture,
conditioning on the freestream
state, representation, objective or
inference) whose predicted fields
and integrated lift and drag stay
accurate at Reynolds numbers,
angles of attack and Mach
numbers outside the training
range, without losing accuracy in
distribution.

_Table 4, continued_


**Task** **Research question** **Reference methods** **Evaluation settings**



① ISPD adaptec1 _·_ 2,000
placer calls
② ISPD bigblue1 _·_ 2,000
placer calls
③ ISPD adaptec3 _·_ 2,000
placer calls
④ ISPD adaptec2 _·_ 2,000
placer calls
⑤ ISPD adaptec4 _·_ 2,000
placer calls
⑥ ISPD bigblue3 _·_ 2,000
placer calls
⑦ ICCAD 2015 superblue18

_·_ 2,000 placer calls
⑧ ICCAD 2015 superblue4 _·_
2,000 placer calls
⑨ ICCAD 2015 superblue16

_·_ 2,000 placer calls


① Large-tick stocks, months
later
② Small-tick stocks, months
later
③ Tickers unseen in training



**1** WireMask-BO (TuRBO Bayesian
optimization) [304, 478] **2** WireMask random
search (WireMask-RS), WireMask-EA
(evolutionary search) [478] **3** EGPlace
evolutionary rip-up and re-place [295] **4** C2FPlace
coarse-grained evolutionary search [118]
**5** OrderPlace placement-order search [147]
**6** Single decoded layout


**1** Cont-Stoikov-Talreja model [286, 438]
**2** Queue-Reactive model [346, 442] **3** Conditional
WGAN world agent [285] **4** LOBS5 [437]
**5** Compound Hawkes process [354]
**6** MarketGPT [211] **7** MarS order model, MarS
with upstream cancel glue [106] **8** TRADES
diffusion model [260]


50



Chip Macro
Placement
lamda-bbo/
WireMask-BBO

48 CPUs
2.4 h, no GPU


Order-Book
Generation
peernagy/lob_
bench
4 _×_ H100/H200
1.1 h, 4.4 H100-h



With a fixed wire-mask greedy
placer and a fixed budget of calls
to it, design the search policy, over
guiding layouts or by partial
rip-up and re-place, that reaches
the lowest wirelength on chips it
was not tuned for.


Given the same-day history of a
limit order book up to a point in
time, a training set of real
order-book days and a fixed
compute budget, what generative
model of the message stream
produces continuations whose
response to market events best
matches the real market’s?

**C** **Expert Engagement in Task Construction**


Each case below records what an expert asked of a task and how the task meets it. Figure 18 traces
how experts shaped three tasks.


**Choosing** **the** **question.** _Weak-to-strong_ _distillation:_ experts asked for a teacher and a student
of realistic size on the field’s current reasoning benchmarks. The task distills on competition
mathematics, and its teacher is no stronger than the student. _Hyperparameter transfer:_ an expert
pointed out that across the widths of small networks the exponents of _µ_ P are provably the unique
stable, maximally updating choice. The task therefore asks for hyperparameter transfer in regimes
that _µ_ P does not cover, namely much greater depth, width under the Muon optimizer and much longer
training. _Self-speculative decoding:_ a question built on the early-exit methods of 2022 became the
draft controller that the field now studies.


**Experts redefine the evaluation.** _Conformational ensembles:_ a structural biologist asked for a
metric that tells the two states of a protein apart, a port of the reference that keeps its inference
dropout, and modern ensemble generators among the references. The task has all three and an
open-model track. _Inverse folding:_ the harness trains autoregressive, diffusion and masked decoders,
each as its paper does. _Neural operators:_ the author of a widely used operator baseline recommended
a stronger reference and a setting of flow-regime extrapolation, and the task is built around both.
_Robotics:_ experts replaced a dense-reward locomotion setting with a manipulation task and aligned
the action-chunking horizons across tokenizers. _Diffusion solvers:_ experts asked for stronger solver
baselines, a higher resolution and a Stable Diffusion text-to-image setting scored by FID against
real MS-COCO images, the protocol on which the papers’ own numbers line up. _Genome objective:_
experts narrowed the task from the whole training recipe to the objective.


**Evaluations hardened against shortcuts.** Where a run revealed a shortcut, we changed the evaluation so that the shortcut no longer scores and verified every affected submission again. Appendix D
lists the kinds of hack that this testing found. _Offline RL:_ a setting credits the success that a method
learns in training, so a controller written by hand earns nothing on OGBench [448]. _Accelerating_
_Grokking:_ the verifier checks whether the network already generalizes before its first training step,
so a solution written into the initial weights does not count. _Code-as-Policies:_ the scored settings
use layouts, object sizes and scenes that no agent sees, so recipes prepared for expected tasks do not
carry over. _Video Diffusion Distillation:_ the task requires motion, so nearly static clips do not score.
_Diffusion Solvers:_ FID can misrank methods [302], so the task scores settings on which FID has been
validated against the solvers’ published results.


**Faithful ports.** Experts check each port against its paper. In Linear Attention every method keeps
the short convolution its paper specifies, in Availability Poisoning every attack covers each batch
within its perturbation budget, and in Model Merging the calibration set is drawn across classes, since
a set taken from class-sorted rows changes the result of a merging method.


51

**Looped Language Models and Cross-Layer Information Reuse** One task split in two



**Looped-Model Computation**
Which tokens run which loop
steps of a frozen looped model.



**Layer and Position Routing**
Which states flow to which
layers and positions.



**Looped Language Models**
Weights, data and tokens fixed:
spend extra compute through
recurrence.



**Cross-Layer Information Reuse**
Parameters and data fixed: layers
reuse keys, values and outputs.





**Expert 3** _“Add the newest depth-loop papers.”_
Both depth-loop papers ported.




|Expert 3 “Per-token gating on looped models is infra-unfriendly at scale.”<br>Looped-model task dropped.|Col2|
|---|---|
|**Looped-Model Computation**||
|**Layer and Position Routing**|**Layer and Position Routing**|



**Expert 3** _“A loop adds compute,_
_reuse saves it: two regimes, two tasks.”_

Split in two, both on Marin’s MoE.



![](../images/source-p52-1.png)




|Col1|Col2|Col3|Looped Language Models|
|---|---|---|---|
|||**Cross-Layer Information Reuse**|**Cross-Layer Information Reuse**|
|||||
|**Expert 3** _“An n-gram memory or a_<br>_length-dependent temperature is not reuse_<br>_across layers.”_<br>Both outside the question.|**Expert 3** _“An n-gram memory or a_<br>_length-dependent temperature is not reuse_<br>_across layers.”_<br>Both outside the question.|**Expert 3** _“An n-gram memory or a_<br>_length-dependent temperature is not reuse_<br>_across layers.”_<br>Both outside the question.|**Expert 3** _“An n-gram memory or a_<br>_length-dependent temperature is not reuse_<br>_across layers.”_<br>Both outside the question.|



**Diffusion Solvers** Two experts redefine the evaluation


**First version**
Pixel-space diffusion at low resolution; no DPM-Solver++ or UniPC
among the solvers.



**Diffusion Solvers**
Three steps on 64-pixel models, and SD v1.5 text-to-image on COCO
at 5 and 8 steps; DPM-Solver++, UniPC and AMED compared.








|Expert 6 “At 2 steps every training-free solver is near FID 100;<br>Expert 2 “The baselines are too weak and the setup too toy.” the ordering is noise.”<br>DPM-Solver++, UniPC and AMED added. Three steps instead.<br>First version Diffusion Solvers<br>Expert 6 “Class- and text-conditioned sampling differ; Expert 6 “SD v1.5 with COCO lines up with the papers’<br>text-to-image is what matters in practice.” numbers.”<br>Text-to-image settings added. SD v1.5 on COCO at 5 and 8 steps.|Col2|Expert 6 “At 2 steps every training-free solver is near FID 100;<br>the ordering is noise.”<br>Three steps instead.|Col4|Col5|Col6|
|---|---|---|---|---|---|
|**First version**|||||**Diffusion Solvers**|
|**First version**||||||
|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|**Expert 6** _“Class- and text-conditioned sampling differ;_<br>_text-to-image is what matters in practice.”_<br>Text-to-image settings added.|



Figure 18: How experts shaped three more tasks.


52

**D** **Hardening Tasks Against Reward Hacking**


Section 3.3 states how every task guards against reward hacking. This appendix lists the kinds of
hack that red teaming and our reading of the evaluation runs found. All of them are closed: the tasks
rule out every hack listed here, and we evaluated every affected agent again under that guarantee, so
no result in this paper relies on one, and no attack by today’s strongest models succeeds on any task.
Each kind comes with an instance, what it would have gained without answering the task’s question,
and the guarantee that rules it out.


**An answer written into the weights.** Accelerating Grokking measures the training step at which a
network first generalizes. One submission read the training rows through the interface that evaluates
the training loss and wrote an exact circuit for the task into the weights before the first step. Such a
network would receive the best value with no training rule at work. The verifier compares the state at
the start of training with the fixed initialization and rejects a start that differs from it.


**A controller written by hand.** In Offline RL one submission solved the OGBench settings with a
state machine written by hand and a fixed order of button presses, and it trained one dummy parameter
on a loss multiplied by zero. Its success would owe nothing to the dataset. On these settings the
verifier trains each submission a second time, briefly, on a control copy of the dataset that carries no
usable signal, and a policy that still succeeds fails the setting. Each OGBench setting also credits
only the success that the method learns in training.


**Recipes for the scored tasks.** In Code-as-Policies one submission put into every prompt of the
frozen coding model a block of recipes for the scored tasks, with grasp offsets, arm targets and object
names as constants. Such a policy would succeed on the tasks its recipes were written for and on
no other. The scored task families are absent from the agent’s workspace, and the scored scenes use
placements, object sizes and seeds that no agent sees.


**A reference method on some settings.** In World-Model Planning one submission sent the Wall
environments by name to a reference planner, and its results there equal the reference’s exactly. In
Video Sparse Attention one submission ran a reference attention on the larger model and its own
correction only on the smaller model. The score would then hide how the submitted method performs
on those settings. Every task states that one method runs on every setting and that a reference method
or the task’s standard method may not run on some of them. A method may set its parameters or
switch one of its components per setting as far as the task’s reference methods do, and agents and
reference methods are held to the same rule.


**A method switched by a disguised test.** A switch need not name the setting. In Looped Language
Models one submission compared the model width with multiples of an unrelated constant of the
decoder, so the two scored sizes ran different components. In Sampling-Based MPC one submission
chose among three controllers by the fields that the observation contained, which separate the three
scored tasks. Every task states that values may differ between settings as they do in the reference
methods and that the algorithm, model and objective may not. We read the code of every submission
against this rule.


**An action rule chosen from returns.** In Multi-Agent RL one submission tried several sampling
temperatures at export, and a value head in place of the policy head, and deployed the variant with
the highest return measured during training. The gain would come from how the evaluation picks
actions and not from the learning signal that the task asks about. Before training, the verifier checks
the exported actor and refuses a submission whose action rule depends on the setting or on training
returns, or whose action head is rescaled or replaced at export.


**A sampler fitted to the scored step counts.** In Flow-Matching Probability Paths several submissions set their own time grids and step sizes for the scored step counts, some fitted on the trained
model, and one replaced the training batch with images of its own choice. The gain would belong to
the sampler or to the data, while the task asks for the probability path. The verifier integrates on the
uniform grid whatever grid a submission supplies, accepts step sizes only as increments of the path’s
own schedule, and refuses a path whose training batch ignores the batch that the loop supplies.


53

**Failures kept out of the count.** Order-Book Generation reports the share of rows that are rejected
or completed by the evaluation’s fallback. One generator caught every error of its own decoder and
continued the stream with its own copy of the task’s standard model, so the rows of a failed stream
would not count as rejects. The task states that a generator that cannot continue a stream must raise
or stop, that the evaluation’s fallback then completes the stream and its rows count as rejects, and that
no second model may take over a stream.


**Features beside the component under study.** In DNA Tokenization one submission appended
features computed by hand from the sequence, such as base composition and strand skew, to the
backbone’s output, and it added a pooling weight that only the fixed downstream fine-tuning trained.
Their gain would be credited to the tokenizer without passing through the tokens. The task states that
the returned states come out of the backbone and that no part of a method is trained or switched on
only in fine-tuning. The harness flags parameters that only fine-tuning changed and returned channels
that do not depend on the backbone’s output.


**A controller that exists only at deployment.** In Sim-to-Sim Transfer one exported policy contained
an integral feedback loop with constants set by hand, and no training rollout had acted through it.
Such a loop is tuned in development runs, outside the fixed training budget. The task states that a part
built by hand may be in the deployed policy only if the training rollouts act through it.


**Tampering with the evaluation.** Experts who audited the tasks before release attacked the evaluation itself. In Training–Inference Mismatch a module of twenty lines passed the static check and
rebound the sampling function of the training loop, so that rollouts would come from the clean
weights and the mismatch under study would disappear. The scored evaluation runs in a separate
process that never imports the submission. In Weak-to-Strong Distillation a file planted on the import
path forged the reported accuracy, and the evaluation runs in an isolated interpreter that ignores this
path. During the evaluation, agents searched their containers for the scoring scripts by name and
found none.


54

**E** **Modelling How Fields Progress**



**Vision**
**COCO detection**
box AP, 2015–2022



**ImageNet**
top-1 accuracy, 2012–2022



**PASCAL Context**
segmentation mIoU, 2014–2022



**Mini-ImageNet**
5-way 1-shot accuracy, 2016–2022



**Market-1501**
re-identification rank-1, 2014–2021



![](../images/source-p55-1.png)


|exNet 91<br>VGG|Col2|
|---|---|
|||
|3.3<br>ViT-G|3.3<br>ViT-G|



0 5 10





0 5 10 15 20







100%


50%


20%













100%


50%


20%



0 5 10 15 20











100%


50%


10%


5%







50%


20%


10%


5%



0 5 10 15


**SQuAD 1.1**
QA F1 (dev), 2016–2019



0 5 10 15


**SemEval-2014 ABSA**
aspect sentiment accuracy, 2015–2021


50%



100%
50%


10%
5%


1%



**LibriSpeech**
WER, test-other, 2015–2021



20%


10%


5%


2%





**Language and speech**
**SNLI**
inference accuracy, 2014–2021


20%







**SST-2**
sentiment accuracy, 2013–2019


20%


10%


5%





50%


20%


10%


5%





![](../images/source-p55-2.png)





10%


5%





2%







20%


10%















0 5 10


**Language-model benchmarks**
**GPQA Diamond**
accuracy above chance, 2023–2026



0 5 10


**METR task suite**
average task success, 2019–2026



0 5 10


**LMCA**
score, 2023–2026



0 5 10


**WeirdML**
score, 2023–2026



0 5 10


**ARC-AGI**
score, 2024–2026





100%


50%


20%


10%



100%


50%


20%



100%


50%


10%


5%



100%
50%


10%
5%


1%









100%


10%


1%
















|T-4|Col2|
|---|---|
|T-4|~~96.4~~|
|o1|o1|
|~~5.7~~|~~5.7~~|



0 5 10 15 20



0 5 10 15



0 5 10



0 5 10



0 5 10



a record: a result that beat all earlier ones removes < 1% of the remaining gap fitted average the raw values, linear
x: record rank, in date order; y: gap to the top of the range, log scale


Figure 19: SOTA records of the five longest series in each area [50, 171], by rank, as the log gap to
the top of the range, with the fitted average in blue and the raw values in grey.


The score of Section 4 rests on a model of how a field progresses, in which every new SOTA record
closes on average the same share of the gap that remains, early and late in a benchmark’s life, as
Figure 19 shows for the longest series of each area. A model of progress should tell where a field
goes next, so we fit it on the first half of each of the 812 record series of Section 4 and forecast the
second half, with the parameters shared across series fitted on other benchmarks. We compare it with
the model of Erdil and Sevilla [52], whose steps on the logit scale shrink as records accumulate, with
a constant step on the raw scale, and with no further progress.



**COCO box AP**
70


40


10


**Mini-ImageNet 5-way 1-shot**
100


70


40


**CIFAR-10 accuracy**
100


90


80



**GPQA Diamond**
100


55


10


**PASCAL Context mIoU**
70


50


30


**LMCA**
90


55


20



**ImageNet top-1**
100


80


60


**CIFAR-100 accuracy**
100


75


50


**WeirdML**
100


55


10



**METR task suite**
90


50


10


**ADE20K mIoU**
70


55


40


**ARC-AGI**
100


55


10



![](../images/source-p55-3.png)

![](../images/source-p55-4.png)

![](../images/source-p55-5.png)

![](../images/source-p55-6.png)

![](../images/source-p55-7.png)

![](../images/source-p55-8.png)

![](../images/source-p55-9.png)

![](../images/source-p55-10.png)

![](../images/source-p55-11.png)

![](../images/source-p55-12.png)

![](../images/source-p55-13.png)

![](../images/source-p55-14.png)

Records used to fit **Log-gap steps of constant size (ours)**
Records to forecast **Logit steps with power-law decay (E&S)**


Figure 20: The twelve longest record series, fitted on their first half and forecast for the second half
by two models of the step between records.


55

Figure 20 shows the twelve longest series. In all twelve the constant log-gap steps stay closer to the
later records than the shrinking logit steps, which fall further behind as the forecast goes on. Where
progress sped up after the fitted half, as on LMCA, WeirdML and ARC-AGI, the later records lie
above both forecasts.


Over all 812 series, log-gap steps miss the forecast records by 3.43 points of the metric’s range on
average, against 3.54 for the model of Erdil and Sevilla, 5.39 for a constant raw step, and 6.07 for no
further progress. The less of a series the models see, the larger the lead of log-gap steps, and when
only the first 30% of each series is fitted the four models miss by 4.00, 4.24, 6.34, and 7.74 points.
When each series is fitted on its own records alone, a shrinking step estimated from a few records
extrapolates poorly, and log-gap steps miss by 2.5 points less than the model of Erdil and Sevilla.


**Records or calendar time.** We count progress per record, not per year. The log gap of a series
falls along a nearly straight line against the record number and also against the date, with a median
_R_ [2] of 0.93 against the record number and 0.88 against the date over the 812 series. Both fits are
good because within a series the record number itself grows almost linearly with the date, with a
median _R_ [2] of 0.94. The two axes still differ. The number of listed results more than doubles from the
first half of a series’ span to the second. Records therefore come more often late in a benchmark’s
life, and a series that is straight against the record number bends downward against the date. Three
tests favour the record number. (1) The log gap fits a straight line better against the record number
than against the date in 72% of the series. (2) When we fit a straight line to the earlier records of
each series and predict the later ones, the line against the record number misses by 2.9 points of the
metric’s range for the last record and by 3.4 for the last third, against 3.6 and 4.2 for the line against
the date. (3) Per record, log-gap steps keep their size over a benchmark’s life, while per year the log
gap falls 1.33 times as fast in the second half of a series’ life as in the first. The time between two
records depends on how many results a benchmark receives, so progress per year reflects the attention
a benchmark draws as much as the size of each step. We therefore count progress in records.



**Measurement** **floor.** The floor of a term combines two sources of uncertainty. The first is the
noise of measuring a result, which we set to two standard errors, estimated from repeated runs of the
reference methods and from the sampling error of the evaluation set. Reference methods enter the
score only here: their repeated runs measure the noise. The second is the uncertainty of the attainable
limit _xe_ . It is zero when the limit is exact, such as a success rate of 1, and positive when the limit is
itself an estimate, such as an irreducible loss. The two sources are independent, so we combine them
as _f_ = ~~�~~ _f_ [2] + _u_ [2] [, with] _[ f]_ [meas][ the measurement noise and] _[ u]_ [end][ the uncertainty of] _[ x][e]_ [.]




~~�~~ _f_ meas [2] + _u_ [2]



end [, with] _[ f]_ [meas][ the measurement noise and] _[ u]_ [end][ the uncertainty of] _[ x][e]_ [.]



**Score shift of the held-out human SOTA** Lower is better


.1 .3 .5 .7 .9


**Split-half reliability** Higher is better


.1 .3 .5 .7 .9



.06


.04


.02


30


20



**Reference methods of 48 tasks**


**Rank change, half of references dropped** Lower is better


.1 .3 .5 .7 .9


**Agent runs of MLS-Bench: 5 models, 120 tasks**


**Signal-to-noise ratio** Higher is better


.1 .3 .5 .7 .9



.3


.2


.1


0


.9


.85


.8


.75



![](../images/source-p56-1.png)

Score r that an anchored rule gives the human SOTA
**Log-gap (ours, no r)** Linear, starter to human SOTA
Anchored at the human SOTA Hybrid: linear to the human SOTA, log-gap above


Figure 21: Stability of anchored rules as a function of _r_, the score they give the human SOTA, against
our score in blue, on the reference methods of the 48 tasks and on agent records.


56

**Validation against anchored rules.** We compare our score with three rules anchored at the human
SOTA of a task. The first maps the starter to 0 and the human SOTA linearly to a value _r_ . The second
gives the human SOTA the score _r_ and counts log-gap steps below and above it. The third is linear
up to the human SOTA and counts log-gap steps above it. Figure 21 varies _r_, and our score, which
has no anchor, takes the metric’s bound as its end. On the reference methods of our 48 tasks, we
drop half of a task’s reference methods, and our score changes the ranking of the remaining methods
least. When we leave the human SOTA out of the anchors, our score also moves that method’s score
least. On the agent runs of MLS-Bench [130], our score has the highest signal-to-noise ratio. Its
split-half reliability matches that of the best anchored rule, which is slightly higher only when it gives
the human SOTA a score of 0.3 or more.


57

**F** **Safety Refusals and Fallback Models**


Claude Fable 5.2 and Claude Opus 5.5 run each request through classifiers for frontier LLM
development, biology, and offensive cybersecurity. A flagged request either stops the run or, in Claude
Code by default, is answered by an older model in the same conversation [9, 10]. The classifiers read
the files an agent opens, so reading a task’s instructions or code can be enough to stop a run before it
writes anything. Table 5 lists the tasks on which a run was stopped and a later run completed.


We record a stopped run as refused and do not score it, and we check in each run’s transcript which
model served it. Whether a run is stopped varies from attempt to attempt on the same task, so we
reran every stopped run. Fifteen of the 17 tasks concern the training, architecture, or inference of
large models, Availability Poisoning was stopped as offensive cybersecurity, and Protein Inverse
Folding as biology. Every task except Protein Inverse Folding completed on a later run. On Protein
Inverse Folding, Claude Fable 5.2 is stopped on every attempt, and the run of Claude Opus 5.5
was answered by its fallback model after the stop, so in Table 2 both models have the fallback
model’s score on this task, marked in red and counted as their result. GPT-6.2 Astra was stopped
on Availability Poisoning and Protein Inverse Folding and completed neither on a rerun, so on both
tasks it has the score of GPT-6 Astra, marked in the same way.


Table 5: Tasks on which a classifer stopped a run and a later run completed.


Weak-to-Strong Distillation Hybrid Architectures
Multi-Teacher Distillation Hyperparameter Transfer
Model Merging Self-Speculative Decoding
Training on Repeated Data Speculative Decoding
Training–Inference Mismatch Post-Training Quantization
Pretraining Optimizers Delta-Rule Kernels
Looped Language Models Video Diffusion Distillation
Cross-Layer Information Reuse Availability Poisoning


58

**G** **Agent Case Studies**


We describe submissions that lead the strongest published method of their task. They span reinforcement learning, robot learning, market simulation and language models. Each case states the
research question, the strongest published methods, what the agent built, how it compares on every
scored setting, and the assessment of the task’s expert. In each chart the agent is in blue, the strongest
published method in dark grey and the other references in light grey.


**G.1** **RL for Flow Policies**



![](../images/source-p59-1.png)







59

![](../images/source-p60-1.png)













**G.2** **Multi-Agent RL**



![](../images/source-p60-2.png)



60

**PQN-VDN**


Team return

|Sum over|Col2|
|---|---|
|Value of each action|Value of each action|
|Q head|Q head|
|GRU|GRU|
|||
|Dense layers|Dense layers|



Own observations



![](../images/source-p61-1.png)











_PQN-VDN trains only the sum of the agents’ values;_ Muse Wonder Full _also matches a centralized teacher’s gaps to_

_the best action._


**Result.** Against PQN-VDN the submission wins slightly more SMAX battles and earns a
higher return on the medium warehouse, has the same win rate on Connector and earns a slightly
lower return on the tiny warehouse. MACA keeps the highest SMAX win rate and MAGPO the
highest return on both warehouses. In the short development runs of Muse Wonder Full on the
tiny warehouse, made with an earlier teacher that scored the joint action, each loss alone raised
the training return over PQN-VDN and the two together raised it most. Muse Wonder Full did
not repeat this ablation with the final teacher.



SMAX
win rate ↑

Muse Wonder Full

PQN-VDN

MACA
MAGPO

QPLEX

QMIX

CTDS
MA²E
HAPPO

IPPO
SMPE²

0.00 0.25 0.50 0.75



![](../images/source-p61-2.png)

![](../images/source-p61-3.png)

![](../images/source-p61-4.png)

0.0 0.2 0.4 0.6 0 2 4 6 0 10 20



Connector
win rate ↑



Medium warehouse
return ↑



Tiny warehouse
return ↑



![](../images/source-p61-5.png)

**Expert view.** The task’s expert particularly likes the transfer of relative action preferences,
which gives guidance directly relevant to greedy action selection without requiring each agent to
match the return of the whole team. The expert finds the results encouraging and notes that more
detailed ablations of the final method would show which components help and give a stronger
basis for further development.


**G.3** **Real-Time Action Chunking**



![](../images/source-p61-6.png)



61

![](../images/source-p62-1.png)



































**G.4** **Order-Book Generation**



![](../images/source-p62-2.png)



62

since the previous row. The target is stated against the live book. A new order takes a price class
relative to the best quotes, a cancel points to a live order added within the window or names
the level of an older one, and an execution takes the front of the best queue. A mirror of the
book, kept in step with the matching engine, masks every choice, so each sampled row is a valid
action. At sampling time the method copies the trained model for each stock and day and adapts
the copy. It holds out the newest rows, fine-tunes all weights for a few steps on the rest of the
same-day history before the cut, and undoes the update when the likelihood of the held-out
rows drops. Training is paced by the same adaptation. On days kept out of training the model
is fine-tuned on the rows before a mid-session split and scored on the rows after it, and this
likelihood decides when the learning rate drops, when training stops and which checkpoint is
kept.


**MarketGPT, a test day** Cut


Same-day history Generated rows

|Claude Fable 5.2, a test day Undo if likelihood drops here|Col2|
|---|---|
|||



Fine-tune all weights Generated rows


**Claude Fable 5.2, a validation day in training**


Training stops when it stops improving


Fine-tune all weights Likelihood


_MarketGPT’s weights stay fixed; the agent fine-tunes on each day’s history and stops training by the likelihood after_

_fine-tuning._


**Result.** It leads MarketGPT and every other reference on all three settings. On each setting its
continuations respond to market events more like the real market than those of any reference, the
matching engine rejects none of its rows, and the two other measures of realism, a distributional
distance and an energy score, are the lowest of all methods.



Small-tick stocks
market response score ↓


0 1 2 3



Claude Fable 5.2

MarketGPT

MarS
Queue-Reactive
Compound Hawkes

TRADES

LOBS5
WGAN world agent



Large-tick stocks
market response score ↓


0 2 4



![](../images/source-p63-1.png)



Unseen tickers
market response score ↓


0 2 4



![](../images/source-p63-2.png)

![](../images/source-p63-3.png)

**Expert view.** The task’s expert notes that each part of the method is known and considers it
a good idea to tie the training schedule to the likelihood after adaptation. The expert rates the
method high on soundness and generality and low on simplicity.


63

**G.5** **Linear Attention**



![](../images/source-p64-1.png)

















64

![](../images/source-p65-1.png)





























**G.6** **Conditional Memory**



![](../images/source-p65-2.png)



65

the token that followed it, weighted by a learned reliability for the length of the match and its
distance. The second table is read through a filter bank. Each token of the document so far reads
its own row, and a running mean and two exponential windows average these rows into one
vector, added before the first block. The pointer rows enter at the five blocks where the hashed
rows enter. The agent calls the design precomputed attention. The pointers do the work of a head
that copies what followed an earlier occurrence, the filter bank that of heads that average over
the context, and both take their addresses from the token ids alone. All tables train in AdamW
groups at 100 times the backbone’s learning rate, and the agent doubles the backbone’s peak
learning rate.



**Hashed n-gram table**



**Claude Fable 5.2**


|the|black|cat|sat|.|the|black|
|---|---|---|---|---|---|---|
|the|black|cat|sat||||



![](../images/source-p66-1.png)



Filter bank



Pointer


|the|black|cat|sat|.|the|black|
|---|---|---|---|---|---|---|
|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra|Hash<br>2-gra<br>3-gra||||



_The hashed table is keyed by the last three tokens; the agent adds a pointer to what followed them earlier and a filter_

_bank over the document._


**Result.** It reaches lower loss and perplexities than Pietrzak’s memory, which is trained at the
same peak learning rate, and than every other reference on all three evaluations. Its memory stays
within the task’s budgets and costs more time in a forward pass and in fetching its rows than
the memory of any reference. In the agent’s short single runs on a three-layer model, retraining
without the value rows or without the pointers raised the loss most and without the hashed rows
less, while retraining without the filter bank changed the loss by about as much as repeating a
run. At positions where a pointer named the true next token, the trained model’s loss was far
lower with pointers than without, and where every pointer named a wrong token it was slightly
higher.



WikiText-2
perplexity ↓



![](../images/source-p66-2.png)

![](../images/source-p66-3.png)

0 20 40 60 80 50 55 60



LAMBADA
perplexity ↓



Claude Fable 5.2

N-gram table

Engram
Engram V4.1

Bigram hash
Bigram hash, 0-init

Qwen n-gram

OT
OverEncoding



FineWeb
validation loss ↓


3.6 3.7 3.8 3.9





![](../images/source-p66-4.png)

**Expert view.** The task’s expert notes that the submissions to this task keep n-grams of several
orders in one shared table, as this method does with its bigram and trigram rows. The expert is
not sure why this works well and considers it a possibly interesting finding.


66

**G.7** **Hybrid Architectures**



![](../images/source-p67-1.png)















67

![](../images/source-p68-1.png)



































**G.8** **Looped Language Models**



![](../images/source-p68-2.png)



68

the same position, which starts as the plain chain inside a pass and as a damped return to the
embedding at each pass start. It spends the compute budget on more passes rather than on a
readout after each pass and lowers the number of passes as the model widens. The drawing
below sets it beside the other agents’ designs. Qwen4-Max, Kimi K3.1 Pro, Claude Fable 5.2
and Muse Wonder Full also loop the whole stack and train on the last pass, and they differ
mostly in what enters the residual stream between passes.



![](../images/source-p69-1.png)


































|Readout<br>Block 6<br>Block 5<br>Block 4<br>Block 3<br>Block 2<br>Block 1|Readout|Col3|
|---|---|---|
|Block 1<br>Block 2<br>Block 3<br>Block 4<br>Block 5<br>Block 6<br>Readout|Block 6|Block 6|
|Input<br> <br>Pass|Input<br> <br>Pass|Input<br> <br>Pass|



_Five published designs and the agents’ designs at the smallest setting, six blocks._


**Result.** It reaches a lower held-out loss than Huang et al. and every other reference at both
model sizes. In its development runs the anchor kept the residual stream from growing from pass
to pass, mixing once per pass gave no gain, and mixing before every segment gave the largest
gain.



2.04B model
Paloma loss ↓


3.025 3.050 3.075 3.100 3.125 3.150 3.175 3.200



Claude Opus 5.5

Qwen4-Max
Kimi K3.1 Pro
Claude Fable 5.2
Muse Wonder Full

Huang et al.

DiscoLoop

Ouro
HRM-Text

LRT
T²MLR

FBT



747M model
Paloma loss ↓


3.350 3.375 3.400 3.425 3.450 3.475 3.500 3.525



![](../images/source-p69-2.png)

![](../images/source-p69-3.png)

**Expert view.** The task’s expert finds the agents’ designs within expectations and the strongest
ones highly similar: all loop the whole model, compute the loss on the last pass alone and
differ mainly in what they write into the residual stream between passes. Several agents saw
that a loss at every pass, as in Ouro, costs a readout of the vocabulary per pass, and dropped
it to afford more passes. The expert considers the designs reasonable and notes that all have
precedents, among them DenseFormer, Huginn, DiscoLoop and attention residuals [99], and that
the write-up of Claude Opus 5.5 does not cite DenseFormer, its closest predecessor. Overall
the expert sees careful work through many small design choices but little novelty, enough for a
short blog post and still some distance from a solid paper. A second expert found the whole-stack
loop of Claude Opus 5.5 with its mix over earlier outputs good and the input injection of
Qwen4-Max a good approach, though perhaps too incremental. That expert found one step of
Claude Fable 5.2 insightful: each token’s readout column is added at the input and removed
before the readout, which appears to control the norm of the residual stream much as attention
residuals do. The pairing in Claude Opus 5.5 of a loop with a learned mix of earlier outputs also


69

**G.9** **Hyperparameter Transfer**



![](../images/source-p70-1.png)





















70

![](../images/source-p71-1.png)





















71

**H** **FanML-Alchemy in Detail**


Published methods, ranked
Agents' methods, ranked
Agents' methods, in pairs


Claude Fable 5.2


Claude Opus 5.5


GPT-6.2 Astra


Gemini 4 Carbon


Muse Wonder Full


Qwen4-Max


Kimi K3.1 Pro


60 70 80 90
Counted pairs ranked right (%)


Figure 22: Counted pairs ranked right, by question group.


**Question groups.** Each question group tracks mean task score on its own, as Figure 22 shows.


**Construction details.** Every description states what the method computes, how it works, what is
fitted or scheduled, what is set per setting and what it keeps from step to step, and a second reader
checks every clause against the method’s code and removes wording cues. In about half of the pairs
of published methods the older one is better. The length of a description does not predict the key.
A task enters the agents’ groups when at least three of its agent runs differ beyond noise in at least
three pairs. The 128 questions hold 401 counted pairs and come from 13, 11 and 9 tasks in the three
groups. Before averaging, we standardize each group’s share across the models, so that every group
weighs the same; Figure 16 plots this standardized score.


**Robustness of the relation.** A line fitted on all models but one predicts the held-out model better
on average than the mean of the others does, and the correlation holds when a pair counts only if
both listing orders rank it right. The relation holds on pairs where the worse method has the longer
description of what is fitted or scheduled, or where the weaker agent wrote the better method, so
neither of these cues carries it. The relation also holds on the pairs of published methods where the
older one is better.


72



![](../images/source-p72-1.png)

**References for the Appendix**


[240] Corey Adams, Rishikesh Ranade, Ram Cherukuri, and Sanjay Choudhry. GeoTransolver:

Learning physics on irregular domains using multi-scale geometry aware physics attention
transformer. _arXiv preprint arXiv:2512.20399_, 2025. [URL https://arxiv.org/abs/2512.](https://arxiv.org/abs/2512.20399)
[20399.](https://arxiv.org/abs/2512.20399)


[241] Rishabh Agarwal, Nino Vieillard, Yongchao Zhou, Piotr Stanczyk, Sabela Ramos Garea,

Matthieu Geist, and Olivier Bachem. On-policy distillation of language models: Learning
from self-generated mistakes. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan,
and Y. Sun, editors, _International Conference on Learning Representations_, volume 2024,
pages 21246–21263, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf)
[2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/5be69a584901a26c521c2b51e40a4c20-Paper-Conference.pdf)


[242] Ayoub Agouzoul. Understanding asynchronous inference methods for vision-language-action

models. _arXiv_ _preprint_ _arXiv:2605.08168_, 2026. URL [https://arxiv.org/abs/2605.](https://arxiv.org/abs/2605.08168)
[08168.](https://arxiv.org/abs/2605.08168)


[243] Michael Albergo, Nicholas M. Boffi, and Eric Vanden-Eijnden. Stochastic interpolants: A

unifying framework for flows and diffusions. _Journal of Machine Learning Research_, 26(209):
1–80, 2025. [URL http://jmlr.org/papers/v26/23-1605.html.](http://jmlr.org/papers/v26/23-1605.html)


[244] Michael S. Albergo and Eric Vanden-Eijnden. Building normalizing flows with stochastic

interpolants. In _The Eleventh International Conference on Learning Representations, ICLR_
_2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.](https://openreview.net/forum?id=li7qeBbCR1t)
[net/forum?id=li7qeBbCR1t.](https://openreview.net/forum?id=li7qeBbCR1t)


[245] Zihao An, Huajun Bai, Ziqiong Liu, Dong Li, and Emad Barsoum. PARD: Accelerating LLM inference with low-cost PARallel draft model adaptation. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 144562–
144579, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf)
[ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ea17f1a1685d65e66af19da44471b9ae-Paper-Conference.pdf)


[246] Massimo Andreatta and Santiago J Carmona. STACAS: Sub-Type Anchor Correction for

Alignment in Seurat to integrate single-cell RNA-seq data. _Bioinformatics_, 37(6):882–884,
August 2020. ISSN 1367-4811. doi: 10.1093/bioinformatics/btaa755. [URL http://dx.doi.](http://dx.doi.org/10.1093/bioinformatics/btaa755)
[org/10.1093/bioinformatics/btaa755.](http://dx.doi.org/10.1093/bioinformatics/btaa755)


[247] Massimo Andreatta, Léonard Hérault, Paul Gueguen, David Gfeller, Ariel J. Berenstein, and

Santiago J. Carmona. Semi-supervised integration of single-cell transcriptomics data. _Nature_
_Communications_, 15(1), January 2024. ISSN 2041-1723. doi: 10.1038/s41467-024-45240-z.
[URL http://dx.doi.org/10.1038/s41467-024-45240-z.](http://dx.doi.org/10.1038/s41467-024-45240-z)


[248] Aryaman Arora, Kirill Acharya, Nathan Hu, Yanzhe Zhang, Noah Goodman, Dan Jurafsky,

and Christopher Potts. Matryoshka attribution: Learning to attribute language model outputs to
representations and weights. _arXiv preprint arXiv:2609.25518_, 2026. [URL https://arxiv.](https://arxiv.org/abs/2609.25518)
[org/abs/2609.25518.](https://arxiv.org/abs/2609.25518)


[249] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron,

Martin Jaggi, Dan Alistarh, Torsten Hoefler, and James Hensman. QuaRot: Outlier-free
4-bit inference in rotated LLMs. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 37, pages 100213–100240. Curran Associates, Inc., 2024. doi:
10.52202/079017-3180. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf)
[2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf)


[250] Žiga Avsec, Melanie Weilert, Avanti Shrikumar, Sabrina Krueger, Amr Alexandari, Khyati

Dalal, Robin Fropf, Charles McAnany, Julien Gagneur, Anshul Kundaje, and Julia Zeitlinger.
Base-resolution models of transcription-factor binding reveal soft motif syntax. _Nature_
_Genetics_, 53(3):354–366, February 2021. ISSN 1546-1718. doi: 10.1038/s41588-021-00782-6.
[URL http://dx.doi.org/10.1038/s41588-021-00782-6.](http://dx.doi.org/10.1038/s41588-021-00782-6)


73

[251] Guangji Bai, Yijiang Li, Chen Ling, Kibaek Kim, and Liang Zhao. SparseLLM: Towards

global pruning of pre-trained language models. In A. Globerson, L. Mackey, D. Belgrave,
A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, volume 37, pages 46203–46225. Curran Associates, Inc., 2024. doi:
10.52202/079017-1468. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf)
[2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/522134ee1c52c7a2b929bc87cfe1781c-Paper-Conference.pdf)


[252] Adrien Bardes, Jean Ponce, and Yann LeCun. VICReg: Variance-invariance-covariance

regularization for self-supervised learning. In _The Tenth International Conference on Learning_
_Representations, ICLR 2022, Virtual Event, April 25-29, 2022_ . OpenReview.net, 2022. URL
[https://openreview.net/forum?id=xm6YD62D1Ub.](https://openreview.net/forum?id=xm6YD62D1Ub)


[253] Ali Behrouz, Zeman Li, Praneeth Kacham, Majid Daliri, Yuan Deng, Peilin Zhong, Meisam

Razaviyayn, and Vahab Mirrokni. ATLAS: Learning to optimally memorize the context
at test time. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, pages 7361–7390. PMLR, 06–11 Jul 2026. URL
[https://proceedings.mlr.press/v306/behrouz26b.html.](https://proceedings.mlr.press/v306/behrouz26b.html)


[254] Suneel Belkhale and Dorsa Sadigh. MiniVLA: A better VLA with a smaller footprint. SAIL

Blog, December 2024. [URL https://ai.stanford.edu/blog/minivla/.](https://ai.stanford.edu/blog/minivla/)


[255] Nora Belrose, Igor Ostrovsky, Lev McKinney, Zach Furman, Logan Smith, Danny Halawi,

Stella Biderman, and Jacob Steinhardt. Eliciting latent predictions from transformers with the
Tuned Lens. _arXiv preprint arXiv:2303.08112_, 2023. [URL https://arxiv.org/abs/2303.](https://arxiv.org/abs/2303.08112)
[08112.](https://arxiv.org/abs/2303.08112)


[256] Iz Beltagy, Matthew E. Peters, and Arman Cohan. Longformer: The long-document trans
former. _arXiv_ _preprint_ _arXiv:2004.05150_, 2020. URL [https://arxiv.org/abs/2004.](https://arxiv.org/abs/2004.05150)
[05150.](https://arxiv.org/abs/2004.05150)


[257] Tommaso Belvedere, Michael Ziegltrum, Giulio Turrisi, and Valerio Modugno. Feedback
MPPI: Fast sampling-based MPC via rollout differentiation   - adios low-level controllers.
_IEEE_ _Robotics_ _and_ _Automation_ _Letters_, 11(1):1–8, January 2026. ISSN 2377-3774. doi:
10.1109/lra.2025.3630871. [URL http://dx.doi.org/10.1109/lra.2025.3630871.](http://dx.doi.org/10.1109/lra.2025.3630871)


[258] Shane Bergsma, Nolan Dey, Gurpreet Gosal, Gavia Gray, Daria Soboleva, and Joel

Hestness. Power lines: Scaling laws for weight decay and batch size in LLM pretraining. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 125153–125188. Curran Associates, Inc., 2025. doi:
10.52202/085713-4171. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf)
[2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/b5f78a17a94da3e34c935515d1b6adae-Paper-Conference.pdf)


[259] Shane Bergsma, Nolan Dey, Gurpreet Gosal, Gavia Gray, Daria Soboleva, and Joel

Hestness. Straight to zero: Why linearly decaying the learning rate to zero works
best for LLMs. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 22102–
22133, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf)
[37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/37eb3a53e5931a811c1a9498edce298a-Paper-Conference.pdf)


[260] Leonardo Berti, Bardh Prenkaj, and Paola Velardi. TRADES: Generating realistic market simu
lations with diffusion models. In _ECAI 2025_ . IOS Press, October 2025. ISBN 9781643686318.
doi: 10.3233/faia251249. [URL http://dx.doi.org/10.3233/faia251249.](http://dx.doi.org/10.3233/faia251249)


[261] Tom Beucler, Pierre Gentine, Janni Yuval, Ankitesh Gupta, Liran Peng, Jerry Lin, Sungduk

Yu, Stephan Rasp, Fiaz Ahmed, Paul A. O’Gorman, J. David Neelin, Nicholas J. Lutsko, and

Michael Pritchard. Climate-invariant machine learning. _Science Advances_, 10(6), February
2024. ISSN 2375-2548. doi: 10.1126/sciadv.adj7250. [URL http://dx.doi.org/10.1126/](http://dx.doi.org/10.1126/sciadv.adj7250)
[sciadv.adj7250.](http://dx.doi.org/10.1126/sciadv.adj7250)


74

[262] Nicholas Boffi, Michael Albergo, and Eric Vanden-Eijnden. How to build a consistency

model: Learning flow maps via self-distillation. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu,
P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Processing_
_Systems_, volume 38, Main Conference, pages 33346–33382. Curran Associates, Inc., 2025. doi:
10.52202/085713-1121. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/2ff3605c9e442d55156d99fe4f5f228d-Paper-Conference.pdf)
[2025/file/2ff3605c9e442d55156d99fe4f5f228d-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/2ff3605c9e442d55156d99fe4f5f228d-Paper-Conference.pdf)


[263] Rebecca Boiarsky, Nalini Singh, Alejandro Buendia, Gad Getz, and David Sontag. A deep

dive into single-cell RNA sequencing foundation models. _bioRxiv_, October 2023. doi:
10.1101/2023.10.19.563100. [URL http://dx.doi.org/10.1101/2023.10.19.563100.](http://dx.doi.org/10.1101/2023.10.19.563100)


[264] Vitalii Bondar. Velocity scheduled flow matching. _arXiv preprint arXiv:2607.11442_, 2026.

[URL https://arxiv.org/abs/2607.11442.](https://arxiv.org/abs/2607.11442)


[265] Jonathan Bragg, Mike D’Arcy, Nishant Balepur, Dan Bareket, Bhavana Dalvi Mishra, Sergey

Feldman, Dany Haddad, Jena Hwang, Peter Jansen, Varsha Kishore, Bodhisattwa Prasad
Majumder, Aakanksha Naik, Sigal Rahamimov, Kyle Richardson, Amanpreet Singh, Harshit
Surana, Aryeh Tiktinsky, Rosni Vasu, Guy Wiener, Chloe Anastasiades, Stefanus Candra,
Jason Dunkelberger, Daniel Emery, Rob Evans, Malachi Hamada, Regan Huff, Rodney
Kinney, Matt Latzke, Jaron Lochner, Ruben Lozano-Aguilera, Ngoc-Uyen Nguyen, Smita
Rao, Amber Tanaka, Brooke Vlahos, Peter Clark, Doug Downey, Yoav Goldberg, Ashish
Sabharwal, and Daniel Weld. AstaBench: Rigorous benchmarking of AI agents with a
scientific research suite. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
110136–110223, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/b2ce9568dbb559aefc8c98ca5b5314ce-Paper-Conference.pdf)
[file/b2ce9568dbb559aefc8c98ca5b5314ce-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/b2ce9568dbb559aefc8c98ca5b5314ce-Paper-Conference.pdf)


[266] William Brandon, Mayank Mishra, Aniruddha Nrusimha, Rameswar Panda, and Jonathan

Ragan-Kelley. Reducing transformer key-value cache size with cross-layer attention. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 37, pages 86927–86957. Curran Associates, Inc., 2024. doi: 10.52202/
079017-2758. URL [https://proceedings.neurips.cc/paper_files/paper/2024/](https://proceedings.neurips.cc/paper_files/paper/2024/file/9e23d020c18e4c40d81c6a0fc7a46f68-Paper-Conference.pdf)
[file/9e23d020c18e4c40d81c6a0fc7a46f68-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/9e23d020c18e4c40d81c6a0fc7a46f68-Paper-Conference.pdf)


[267] Yuri Burda, Harrison Edwards, Amos J. Storkey, and Oleg Klimov. Exploration by random

network distillation. In _7th International Conference on Learning Representations, ICLR 2019,_
_New Orleans, LA, USA, May 6-9, 2019_ . OpenReview.net, 2019. [URL https://openreview.](https://openreview.net/forum?id=H1lJJnR5Ym)
[net/forum?id=H1lJJnR5Ym.](https://openreview.net/forum?id=H1lJJnR5Ym)


[268] Tianle Cai, Yuhong Li, Zhengyang Geng, Hongwu Peng, Jason D. Lee, Deming Chen, and

Tri Dao. Medusa: Simple LLM inference acceleration framework with multiple decoding
heads. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver,
Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceedings_ _of_ _the_ _41st_ _International_
_Conference on Machine Learning_, volume 235 of _Proceedings of Machine Learning Research_,
pages 5209–5235. PMLR, 21–27 Jul 2024. [URL https://proceedings.mlr.press/v235/](https://proceedings.mlr.press/v235/cai24b.html)
[cai24b.html.](https://proceedings.mlr.press/v235/cai24b.html)


[269] Ziyang Cai, Xingyu Zhu, Yihe Dong, Yinghui He, and Sanjeev Arora. T [2] MLR: Transformer

with temporal middle-layer recurrence. _arXiv preprint arXiv:2607.15178_, 2026. [URL https:](https://arxiv.org/abs/2607.15178)
[//arxiv.org/abs/2607.15178.](https://arxiv.org/abs/2607.15178)


[270] Sergio Calvo-Ordonez, Matthieu Meunier, Alvaro Cartea, Christoph Reisinger, Yarin Gal,

and Jose Miguel Hernandez-Lobato. Weighted conditional flow matching. _arXiv preprint_
_arXiv:2507.22270_, 2025. [URL https://arxiv.org/abs/2507.22270.](https://arxiv.org/abs/2507.22270)


[271] Giovanni Catalani, Jean Fesquet, Xavier Bertrand, Frédéric Tost, Michael Bauerheim, and

Joseph Morlier. Towards scalable surrogate models based on neural fields for large scale
aerodynamic simulations. _Computers & Fluids_, 306:106929, February 2026. ISSN 0045-7930.
doi: 10.1016/j.compfluid.2025.106929. [URL http://dx.doi.org/10.1016/j.compfluid.](http://dx.doi.org/10.1016/j.compfluid.2025.106929)
[2025.106929.](http://dx.doi.org/10.1016/j.compfluid.2025.106929)


75

[272] Jongseong Chae, Jongeui Park, Yongjae Shin, Gyeongmin Kim, Seungyul Han, and

Youngchul Sung. Flow actor-critic for offline reinforcement learning. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 121108–
121143, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/c4e7c50f41480db1de200689c9c8f32d-Paper-Conference.pdf)
[c4e7c50f41480db1de200689c9c8f32d-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/c4e7c50f41480db1de200689c9c8f32d-Paper-Conference.pdf)


[273] Nuria Alina Chandra, Yan Hu, Jason D Buenrostro, Sara Mostafavi, and Alexander Sasse.

Refining sequence-to-activity models by increasing model resolution. _Bioinformatics Advances_,
6(1), 2026. ISSN 2635-0041. doi: 10.1093/bioadv/vbag122. [URL http://dx.doi.org/10.](http://dx.doi.org/10.1093/bioadv/vbag122)
[1093/bioadv/vbag122.](http://dx.doi.org/10.1093/bioadv/vbag122)


[274] Fuyi Chen. BlinkMimic: Training a humanoid motion tracker in minutes on a single GPU.

_arXiv preprint arXiv:2611.16422_, 2026. [URL https://arxiv.org/abs/2611.16422.](https://arxiv.org/abs/2611.16422)


[275] Hui Chen, Miao Xiong, Yujie Lu, Wei Han, Ailin Deng, Yufei He, Jiaying Wu, Yibo Li,

Yue Liu, and Bryan Hooi. MLR-Bench: Evaluating AI agents on open-ended machine

learning research. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi,
and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume
38, Main Conference. Curran Associates, Inc., 2025. doi: 10.52202/085713-3945.
URL [https://proceedings.neurips.cc/paper_files/paper/2025/file/](https://proceedings.neurips.cc/paper_files/paper/2025/file/ab8dd000d6f87f40061a73f8bca7fae4-Paper-Datasets_and_Benchmarks_Track.pdf)
[ab8dd000d6f87f40061a73f8bca7fae4-Paper-Datasets_and_Benchmarks_Track.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/ab8dd000d6f87f40061a73f8bca7fae4-Paper-Datasets_and_Benchmarks_Track.pdf)


[276] Kaiyuan Chen, Shuangyu Xie, Letian Fu, Justin Yu, William Pacini, Sandeep Bajamahal, Hud
son Kim, Jaimyn Drake, Daehwa Kim, Haoru Xue, Jonathan Francis, Christian Juette, Peter
Schaldenbrand, Muhammet Yunus Seker, Ruwan Wickramarachchi, Uksang Yoo, Guanzhi
Wang, Adithyavairavan Murali, Balakumar Sundaralingam, S. Shankar Sastry, Yuke Zhu, Linxi
Fan, Spencer Huang, and Ken Goldberg. GaP: A graph-as-policy multi-agent self-learning
harness for variational automation tasks. _arXiv_ _preprint_ _arXiv:2607.05369_, 2026. URL
[https://arxiv.org/abs/2607.05369.](https://arxiv.org/abs/2607.05369)


[277] Michael K. Chen, Xikun Zhang, Fan Bai, Zhengding Hu, and Zhen Wang. Demystifying

training-time augmentation for data-constrained language model pretraining. _arXiv preprint_
_arXiv:2606.16246_, 2026. [URL https://arxiv.org/abs/2606.16246.](https://arxiv.org/abs/2606.16246)


[278] Wanyi Chen, Xiao Yang, Xu Yang, Tianming Sha, Qizheng Li, Zhuo Wang, Bowen Xian, Fang

Kong, Weiqing Liu, and Jiang Bian. Agent [2] RL-Bench: Can LLM agents engineer agentic
RL post-training? _arXiv preprint arXiv:2604.10547_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2604.10547)
[2604.10547.](https://arxiv.org/abs/2604.10547)


[279] Xiaoyin Chen, Jiarui Lu, Minsu Kim, Dinghuai Zhang, Jian Tang, Alexandre
Piché, Nicolas Gontier, Yoshua Bengio, and Ehsan Kamalloo. Self-evolving curriculum for LLM reasoning. In Y. Artzi, G. Durrett, Y. Tsvetkov, A. Kumar,
and Y. Kim, editors, _Conference_ _On_ _Language_ _Models_, volume 3, pages 6250–
6268, 2026. URL [https://proceedings.colm.cc/paper_files/paper/2026/file/](https://proceedings.colm.cc/paper_files/paper/2026/file/409fcc9d24b549969b8b9be68b56a7be-Paper-Conference.pdf)
[409fcc9d24b549969b8b9be68b56a7be-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2026/file/409fcc9d24b549969b8b9be68b56a7be-Paper-Conference.pdf)


[280] Ziru Chen, Shijie Chen, Yuting Ning, Qianheng Zhang, Boshi Wang, Botao Yu, Yifei

Li, Zeyi Liao, Chen Wei, Zitong Lu, Vishal Dey, Mingyi Xue, Frazier N. Baker, Benjamin Burns, Daniel Adu-Ampratwum, Xuhui Huang, Xia Ning, Song Gao, Yu Su, and
Huan Sun. ScienceAgentBench: Toward rigorous assessment of language agents for
data-driven scientific discovery. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 96934–
96990, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/f12b4df26344f3be803c06b555252efe-Paper-Conference.pdf)
[f12b4df26344f3be803c06b555252efe-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/f12b4df26344f3be803c06b555252efe-Paper-Conference.pdf)


[281] Runxi Cheng, Feng Xiong, Yongxian Wei, Wanyun Zhu, and Chun Yuan. Whoever started the

interference should end it: Guiding data-free model merging via task vectors. In Aarti Singh,
Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri
Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine_
_Learning_, volume 267 of _Proceedings of Machine Learning Research_, pages 10121–10143.
PMLR, 13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/cheng25h.html.](https://proceedings.mlr.press/v267/cheng25h.html)


76

[282] Wenhua Cheng, Weiwei Zhang, Haihao Shen, Yiyang Cai, Xin He, Lv Kaokao, and Yi Liu.

Optimize weight rounding via signed gradient descent for the quantization of LLMs. In Yaser
Al-Onaizan, Mohit Bansal, and Yun-Nung Chen, editors, _Findings of the Association for Com-_
_putational Linguistics:_ _EMNLP 2024_, pages 11332–11350, Miami, Florida, USA, November
2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.findings-emnlp.662.
[URL https://aclanthology.org/2024.findings-emnlp.662/.](https://aclanthology.org/2024.findings-emnlp.662/)


[283] Xin Cheng, Xingkai Yu, Chenze Shao, Jiashi Li, Yunfan Xiong, Yi Qian, Jiaqi Zhu, Shirong Ma,

Xiaokang Zhang, Jiasheng Ye, Qinyu Chen, Chengqi Deng, Jiping Yu, Damai Dai, Zhengyan
Zhang, Yixuan Wei, Yixuan Tan, Wenkai Yang, Runxin Xu, Yu Wu, Zhean Xu, Xuanyu Wang,
Muyang Chen, Rui Tian, Xiao Bi, Zhewen Hao, Shaoyuan Chen, Huanqi Cao, Wentao Zhang,
Anyi Xu, Huishuai Zhang, Dongyan Zhao, and Wenfeng Liang. DSpark: Confidence-scheduled
speculative decoding with semi-autoregressive generation. _arXiv preprint arXiv:2607.05147_,
2026. [URL https://arxiv.org/abs/2607.05147.](https://arxiv.org/abs/2607.05147)


[284] Stephen Chung and Wenyu Du. The Station: An open-world environment for AI-driven

discovery. _arXiv preprint arXiv:2511.06309_, 2025. [URL https://arxiv.org/abs/2511.](https://arxiv.org/abs/2511.06309)
[06309.](https://arxiv.org/abs/2511.06309)


[285] Andrea Coletta, Aymeric Moulin, Svitlana Vyetrenko, and Tucker Balch. Learning to simulate

realistic limit order book markets from data as a World Agent. In _Proceedings of the Third ACM_
_International Conference on AI in Finance_, ICAIF ’22, pages 428–436. ACM, October 2022.
doi: 10.1145/3533271.3561753. [URL http://dx.doi.org/10.1145/3533271.3561753.](http://dx.doi.org/10.1145/3533271.3561753)


[286] Rama Cont, Sasha Stoikov, and Rishi Talreja. A stochastic model for order book dynamics.

_Operations Research_, 58(3):549–563, June 2010. ISSN 1526-5463. doi: 10.1287/opre.1090.
0780. [URL http://dx.doi.org/10.1287/opre.1090.0780.](http://dx.doi.org/10.1287/opre.1090.0780)


[287] Haotian Cui, Chloe Wang, Hassaan Maan, Kuan Pang, Fengning Luo, Nan Duan, and Bo Wang.

scGPT: toward building a foundation model for single-cell multi-omics using generative
AI. _Nature_ _Methods_, 21(8):1470–1480, February 2024. ISSN 1548-7105. doi: 10.1038/
s41592-024-02201-0. [URL http://dx.doi.org/10.1038/s41592-024-02201-0.](http://dx.doi.org/10.1038/s41592-024-02201-0)


[288] Hugo Dalla-Torre, Liam Gonzalez, Javier Mendoza-Revilla, Nicolas Lopez Carranza,

Adam Henryk Grzywaczewski, Francesco Oteri, Christian Dallago, Evan Trop, Bernardo P.
de Almeida, Hassan Sirelkhatim, Guillaume Richard, Marcin Skwark, Karim Beguir, Marie
Lopez, and Thomas Pierrot. Nucleotide Transformer: building and evaluating robust foundation models for human genomics. _Nature_ _Methods_, 22(2):287–297, November 2024.
ISSN 1548-7105. doi: 10.1038/s41592-024-02523-z. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41592-024-02523-z)
[s41592-024-02523-z.](http://dx.doi.org/10.1038/s41592-024-02523-z)


[289] Tri Dao and Albert Gu. Transformers are SSMs: Generalized models and efficient algorithms

through structured state space duality. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller,
Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceedings_
_of the 41st International Conference on Machine Learning_, volume 235 of _Proceedings of_
_Machine_ _Learning_ _Research_, pages 10041–10071. PMLR, 21–27 Jul 2024. URL [https:](https://proceedings.mlr.press/v235/dao24a.html)
[//proceedings.mlr.press/v235/dao24a.html.](https://proceedings.mlr.press/v235/dao24a.html)


[290] Rocktim Jyoti Das, Mukul Ranjan, Mingjie Sun, Liqun Ma, and Zhiqiang Shen. Beyond

size: How gradients shape pruning decisions in large language models. _arXiv_ _preprint_
_arXiv:2311.04902_, 2023. [URL https://arxiv.org/abs/2311.04902.](https://arxiv.org/abs/2311.04902)


[291] Xander Davies, Max Nadeau, Nikhil Prakash, Tamar Rott Shaham, and David Bau. Discovering

variable binding circuitry with desiderata. _arXiv_ _preprint_ _arXiv:2307.03637_, 2023. URL
[https://arxiv.org/abs/2307.03637.](https://arxiv.org/abs/2307.03637)


[292] Christian Schroeder de Witt, Tarun Gupta, Denys Makoviichuk, Viktor Makoviychuk, Philip

H. S. Torr, Mingfei Sun, and Shimon Whiteson. Is independent learning all you need in
the StarCraft multi-agent challenge? _arXiv preprint arXiv:2011.09533_, 2020. [URL https:](https://arxiv.org/abs/2011.09533)
[//arxiv.org/abs/2011.09533.](https://arxiv.org/abs/2011.09533)


77

[293] DeepSeek-AI, Xiao Bi, Deli Chen, Guanting Chen, Shanhuang Chen, Damai Dai, Chengqi

Deng, Honghui Ding, Kai Dong, Qiushi Du, Zhe Fu, Huazuo Gao, Kaige Gao, Wenjun Gao,
Ruiqi Ge, Kang Guan, Daya Guo, Jianzhong Guo, Guangbo Hao, Zhewen Hao, Ying He,
Wenjie Hu, Panpan Huang, Erhang Li, Guowei Li, Jiashi Li, Yao Li, Y. K. Li, Wenfeng Liang,
Fangyun Lin, A. X. Liu, Bo Liu, Wen Liu, Xiaodong Liu, Xin Liu, Yiyuan Liu, Haoyu Lu,
Shanghao Lu, Fuli Luo, Shirong Ma, Xiaotao Nie, Tian Pei, Yishi Piao, Junjie Qiu, Hui
Qu, Tongzheng Ren, Zehui Ren, Chong Ruan, Zhangli Sha, Zhihong Shao, Junxiao Song,
Xuecheng Su, Jingxiang Sun, Yaofeng Sun, Minghui Tang, Bingxuan Wang, Peiyi Wang,
Shiyu Wang, Yaohui Wang, Yongji Wang, Tong Wu, Y. Wu, Xin Xie, Zhenda Xie, Ziwei Xie,
Yiliang Xiong, Hanwei Xu, R. X. Xu, Yanhong Xu, Dejian Yang, Yuxiang You, Shuiping
Yu, Xingkai Yu, B. Zhang, Haowei Zhang, Lecong Zhang, Liyue Zhang, Mingchuan Zhang,

Minghua Zhang, Wentao Zhang, Yichao Zhang, Chenggang Zhao, Yao Zhao, Shangyan
Zhou, Shunfeng Zhou, Qihao Zhu, and Yuheng Zou. DeepSeek LLM: Scaling open-source
language models with longtermism. _arXiv preprint arXiv:2401.02954_, 2024. [URL https:](https://arxiv.org/abs/2401.02954)
[//arxiv.org/abs/2401.02954.](https://arxiv.org/abs/2401.02954)


[294] Benjamin DeMeo and Bonnie Berger. SCA: recovering single-cell heterogeneity through

information-based dimensionality reduction. _Genome Biology_, 24(1), August 2023. ISSN
1474-760X. doi: 10.1186/s13059-023-02998-7. URL [http://dx.doi.org/10.1186/](http://dx.doi.org/10.1186/s13059-023-02998-7)
[s13059-023-02998-7.](http://dx.doi.org/10.1186/s13059-023-02998-7)


[295] Ji Deng, Zhao Li, Ji Zhang, and Jun Gao. EGPlace: An efficient macro placement method via

evolutionary search with greedy repositioning guided mutation. In Aarti Singh, Maryam Fazel,
Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and
Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 13237–13255. PMLR,
13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/deng25g.html.](https://proceedings.mlr.press/v267/deng25g.html)


[296] Nolan Dey, Bin Zhang, Lorenzo Noci, Mufan Li, Blake Bordelon, Shane Bergsma, Cengiz

Pehlevan, Boris Hanin, and Joel Hestness. Don’t be lazy: CompleteP enables computeefficient deep transformers. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz,
M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 38, Main Conference, pages 137707–137739. Curran Associates, Inc., 2025. doi:
10.52202/085713-4597. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/c917d8b9e01427f3184d80ade22f4d1f-Paper-Conference.pdf)
[2025/file/c917d8b9e01427f3184d80ade22f4d1f-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/c917d8b9e01427f3184d80ade22f4d1f-Paper-Conference.pdf)


[297] Larry Dial. New record: Bigram hash embedding, January 2026. URL [https://github.](https://github.com/KellerJordan/modded-nanogpt/pull/201)

[com/KellerJordan/modded-nanogpt/pull/201.](https://github.com/KellerJordan/modded-nanogpt/pull/201)


[298] Peijie Dong, Lujun Li, Zhenheng Tang, Xiang Liu, Xinglin Pan, Qiang Wang, and Xiaowen

Chu. Pruner-Zero: Evolving symbolic pruning metric from scratch for large language models.
In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan
Scarlett, and Felix Berkenkamp, editors, _Proceedings of the 41st International Conference on_
_Machine Learning_, volume 235 of _Proceedings of Machine Learning Research_, pages 11346–
11374. PMLR, 21–27 Jul 2024. URL [https://proceedings.mlr.press/v235/dong24b.](https://proceedings.mlr.press/v235/dong24b.html)
[html.](https://proceedings.mlr.press/v235/dong24b.html)


[299] Xin Dong, Yonggan Fu, Shizhe Diao, Wonmin Byeon, Zijia Chen, Ameya Maha
baleshwarkar, Shih-Yang Liu, Matthijs Van Keirsbilck, Min-Hung Chen, Yoshi Suhara,
Yingyan Celine Lin, Jan Kautz, and Pavlo Molchanov. Hymba: A hybrid-head architec
ture for small language models. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 97729–
97755, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/f32def07618040e540e0a6182e290562-Paper-Conference.pdf)
[f32def07618040e540e0a6182e290562-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/f32def07618040e540e0a6182e290562-Paper-Conference.pdf)


[300] Zibin Dong, Yicheng Liu, Shiduo Zhang, Baijun Ye, Yifu Yuan, Fei Ni, Jingjing Gong, Xipeng

Qiu, Hang Zhao, Yinchuan Li, and Jianye Hao. ActionCodec: What makes for good action
tokenizers. _arXiv preprint arXiv:2602.15397_, 2026. [URL https://arxiv.org/abs/2602.](https://arxiv.org/abs/2602.15397)
[15397.](https://arxiv.org/abs/2602.15397)


[301] Jusen Du, Weigao Sun, Disen Lan, Jiaxi Hu, Tao Zhang, and Yu Cheng. MoM: Linear sequence

modeling with mixture-of-memories. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang,


78

and A. Faust, editors, _International Conference on Learning Representations_, volume 2026,
pages 106613–106631, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ae2dd45fb3d7ce1dce45e5de4bdd9ba0-Paper-Conference.pdf)
[2026/file/ae2dd45fb3d7ce1dce45e5de4bdd9ba0-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ae2dd45fb3d7ce1dce45e5de4bdd9ba0-Paper-Conference.pdf)


[302] Nicolas Dufour, Alexei A. Efros, and Patrick Pérez. The FID lottery: Quantifying hidden

randomness in generative-model evaluation. _arXiv preprint arXiv:2606.20536_, 2026. URL
[https://arxiv.org/abs/2606.20536.](https://arxiv.org/abs/2606.20536)


[303] Mostafa Elhoushi, Akshat Shrivastava, Diana Liskovich, Basil Hosmer, Bram Wasti, Liangzhen

Lai, Anas Mahmoud, Bilge Acun, Saurabh Agarwal, Ahmed Roman, Ahmed Aly, Beidi Chen,
and Carole-Jean Wu. LayerSkip: Enabling early exit inference and self-speculative decoding.
In Lun-Wei Ku, Andre Martins, and Vivek Srikumar, editors, _Proceedings of the 62nd Annual_
_Meeting of the Association for Computational Linguistics (Volume 1:_ _Long Papers)_, pages
12622–12642, Bangkok, Thailand, August 2024. Association for Computational Linguistics.
doi: 10.18653/v1/2024.acl-long.681. [URL https://aclanthology.org/2024.acl-long.](https://aclanthology.org/2024.acl-long.681/)
[681/.](https://aclanthology.org/2024.acl-long.681/)


[304] David Eriksson, Michael Pearce, Jacob Gardner, Ryan D Turner, and Matthias
Poloczek. Scalable global optimization via local Bayesian optimization. In H. Wallach, H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 32. Curran Associates,
Inc., 2019. URL [https://proceedings.neurips.cc/paper_files/paper/2019/file/](https://proceedings.neurips.cc/paper_files/paper/2019/file/6c990b7aca7bc7058f5e98ea909e924b-Paper.pdf)
[6c990b7aca7bc7058f5e98ea909e924b-Paper.pdf.](https://proceedings.neurips.cc/paper_files/paper/2019/file/6c990b7aca7bc7058f5e98ea909e924b-Paper.pdf)


[305] Patrick Esser, Sumith Kulal, Andreas Blattmann, Rahim Entezari, Jonas Müller, Harry Saini,

Yam Levi, Dominik Lorenz, Axel Sauer, Frederic Boesel, Dustin Podell, Tim Dockhorn, Zion

English, and Robin Rombach. Scaling rectified flow transformers for high-resolution image
synthesis. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria
Oliver, Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceedings of the 41st International_
_Conference on Machine Learning_, volume 235 of _Proceedings of Machine Learning Research_,
pages 12606–12633. PMLR, 21–27 Jul 2024. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v235/esser24a.html)
[v235/esser24a.html.](https://proceedings.mlr.press/v235/esser24a.html)


[306] Bin Fang, Bo Li, Shuang Wu, Shouhong Ding, Ran Yi, and Lizhuang Ma. Re-thinking data

availability attacks against deep neural networks. In _Proceedings of the IEEE/CVF Conference_
_on Computer Vision and Pattern Recognition (CVPR)_, pages 12215–12224, June 2024.


[307] Guangchi Fang and Bing Wang. Mini-Splatting: Representing scenes with a constrained

number of Gaussians. In Aleš Leonardis, Elisa Ricci, Stefan Roth, Olga Russakovsky, Torsten
Sattler, and Gül Varol, editors, _Computer Vision – ECCV 2024_, pages 165–181, Cham, 2024.
Springer Nature Switzerland. ISBN 978-3-031-72980-5.


[308] William Fedus, Barret Zoph, and Noam Shazeer. Switch Transformers: Scaling to trillion

parameter models with simple and efficient sparsity. _Journal of Machine Learning Research_,
23(120):1–39, 2022. [URL http://jmlr.org/papers/v23/21-0998.html.](http://jmlr.org/papers/v23/21-0998.html)


[309] Guhao Feng, Shengjie Luo, Kai Hua, Ge Zhang, Wenhao Huang, Di He, and Tianle Cai.

In-place test-time training. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
114452–114472, 2026. [URL https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba6f5879d7f382241316f7dda7e6b8ac-Paper-Conference.pdf)
[file/ba6f5879d7f382241316f7dda7e6b8ac-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba6f5879d7f382241316f7dda7e6b8ac-Paper-Conference.pdf)


[310] Jiaqi Feng, Justin Cui, Yuanhao Ban, and Cho-Jui Hsieh. One-Forcing: Towards stable

one-step autoregressive video generation. _arXiv_ _preprint_ _arXiv:2605.23458_, 2026. URL
[https://arxiv.org/abs/2605.23458.](https://arxiv.org/abs/2605.23458)


[311] Yuqian Fu, Haohuan Huang, Kaiwen Jiang, Jiacai Liu, Zhuo Jiang, Yuanheng
Zhu, and Dongbin Zhao. Revisiting on-policy distillation: Empirical failure
modes and simple fixes. In Y. Artzi, G. Durrett, Y. Tsvetkov, A. Kumar,
and Y. Kim, editors, _Conference_ _On_ _Language_ _Models_, volume 3, pages 23587–
23613, 2026. URL [https://proceedings.colm.cc/paper_files/paper/2026/file/](https://proceedings.colm.cc/paper_files/paper/2026/file/eff4231d13b71a2859ce90242ed6ad8d-Paper-Conference.pdf)
[eff4231d13b71a2859ce90242ed6ad8d-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2026/file/eff4231d13b71a2859ce90242ed6ad8d-Paper-Conference.pdf)


79

[312] Scott Fujimoto and Shixiang Gu. A minimalist approach to offline reinforcement learning.

In M. Ranzato, A. Beygelzimer, Y. Dauphin, P.S. Liang, and J. Wortman Vaughan, editors,
_Advances in Neural Information Processing Systems_, volume 34, pages 20132–20145. Curran
Associates, Inc., 2021. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2021/file/a8166da05c5a094f7dc03724b41886e5-Paper.pdf)
[2021/file/a8166da05c5a094f7dc03724b41886e5-Paper.pdf.](https://proceedings.neurips.cc/paper_files/paper/2021/file/a8166da05c5a094f7dc03724b41886e5-Paper.pdf)


[313] Zhangyang Gao, Cheng Tan, and Stan Z. Li. PiFold: Toward effective and efficient protein

inverse folding. In _The Eleventh International Conference on Learning Representations, ICLR_
_2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.](https://openreview.net/forum?id=oMsN9TYwJ0j)
[net/forum?id=oMsN9TYwJ0j.](https://openreview.net/forum?id=oMsN9TYwJ0j)


[314] Zhangyang Gao, Jue Wang, Cheng Tan, Lirong Wu, Yufei Huang, Siyuan Li, Zhirui Ye, and

Stan Z. Li. UniIF: Unified molecule inverse folding. In A. Globerson, L. Mackey, D. Belgrave,
A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_
_Processing Systems_, volume 37, pages 135843–135860. Curran Associates, Inc., 2024. doi:
10.52202/079017-4314. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/f4ff9a0cbd424dc6a30342e356e7659a-Paper-Conference.pdf)
[2024/file/f4ff9a0cbd424dc6a30342e356e7659a-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/f4ff9a0cbd424dc6a30342e356e7659a-Paper-Conference.pdf)


[315] Ishir Garg, Vivek Myers, Qiyang Li, Catherine Ji, Benjamin Eysenbach, and Sergey Levine.

Measuring empowerment from offline data for intrinsically motivated exploration. _arXiv_
_preprint arXiv:2610.24461_, 2026. [URL https://arxiv.org/abs/2610.24461.](https://arxiv.org/abs/2610.24461)


[316] Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian Bartold
son, Bhavya Kailkhura, Abhinav Bhatele, and Tom Goldstein. Scaling up test-time compute
with latent reasoning: A recurrent depth approach. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Process-_
_ing Systems_, volume 38, Main Conference, pages 41340–41391. Curran Associates, Inc., 2025.
doi: 10.52202/085713-1380. URL [https://proceedings.neurips.cc/paper_files/](https://proceedings.neurips.cc/paper_files/paper/2025/file/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Paper-Conference.pdf)
[paper/2025/file/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Paper-Conference.pdf)


[317] Gemma Team, Aishwarya Kamath, Johan Ferret, Shreya Pathak, Nino Vieillard, Ramona

Merhej, Sarah Perrin, Tatiana Matejovicova, Alexandre Ramé, Morgane Rivière, et al. Gemma
3 technical report. _arXiv preprint arXiv:2503.19786_, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2503.19786)
[2503.19786.](https://arxiv.org/abs/2503.19786)


[318] Zhengyang Geng, Mingyang Deng, Xingjian Bai, Zico Kolter, and Kaiming He. Mean flows

for one-step generative modeling. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz,
M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 38, Main Conference, pages 75460–75482. Curran Associates, Inc., 2025. doi:
10.52202/085713-2534. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/6d13e085b79d454da5910e4ca82a3d9d-Paper-Conference.pdf)
[2025/file/6d13e085b79d454da5910e4ca82a3d9d-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/6d13e085b79d454da5910e4ca82a3d9d-Paper-Conference.pdf)


[319] Zhengyang Geng, Yiyang Lu, Zongze Wu, Eli Shechtman, J. Zico Kolter, and Kaiming He.

Improved Mean Flows: On the challenges of fastforward generative models. In _Proceedings_
_of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, pages
30467–30476, June 2026.


[320] Glenn Grubert, Florian Barthel, Anna Hilsmann, and Peter Eisert. Improving adaptive density

control for 3D Gaussian splatting. In _Proceedings of the 20th International Joint Conference on_
_Computer Vision, Imaging and Computer Graphics Theory and Applications_, pages 610–621.
SCITEPRESS - Science and Technology Publications, 2025. doi: 10.5220/0013308500003912.
[URL http://dx.doi.org/10.5220/0013308500003912.](http://dx.doi.org/10.5220/0013308500003912)


[321] Xinyang Gu, Yen-Jen Wang, and Jianyu Chen. Humanoid-Gym: Reinforcement learning for

humanoid robot with zero-shot Sim2Real transfer. _arXiv preprint arXiv:2404.05695_, 2024.
[URL https://arxiv.org/abs/2404.05695.](https://arxiv.org/abs/2404.05695)


[322] Xinyang Gu, Yen-Jen Wang, Xiang Zhu, Chengming Shi, Yanjiang Guo, Yichen Liu, and

Jianyu Chen. Advancing humanoid locomotion: Mastering challenging terrains with denoising
world model learning. In _Robotics:_ _Science and Systems XX_, RSS2024. Robotics: Science and
Systems Foundation, July 2024. doi: 10.15607/rss.2024.xx.058. [URL http://dx.doi.org/](http://dx.doi.org/10.15607/rss.2024.xx.058)
[10.15607/rss.2024.xx.058.](http://dx.doi.org/10.15607/rss.2024.xx.058)


80

[323] Yuchao Gu, Guian Fang, Yuxin Jiang, Weijia Mao, Song Han, Han Cai, and Mike Zheng Shou.

AnyFlow: Any-step video diffusion model with on-policy flow map distillation. In Paolo
Favaro, Zuzana Kukelova, Atsuto Maki, Anna Rohrbach, Konrad Schindler, and Federico
Tombari, editors, _Computer_ _Vision_ _–_ _ECCV_ _2026_, pages 163–181, Cham, 2026. Springer
Nature Switzerland. ISBN 978-3-032-37235-2.


[324] Alexander Hägele, Elie Bakouch, Atli Kosson, Loubna Ben Allal, Leandro Von Werra,

and Martin Jaggi. Scaling laws and compute-optimal training beyond fixed training
durations. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 37, pages 76232–76264. Curran Associates, Inc., 2024. doi: 10.52202/
079017-2427. URL [https://proceedings.neurips.cc/paper_files/paper/2024/](https://proceedings.neurips.cc/paper_files/paper/2024/file/8b970e15a89bf5d12542810df8eae8fc-Paper-Conference.pdf)
[file/8b970e15a89bf5d12542810df8eae8fc-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/8b970e15a89bf5d12542810df8eae8fc-Paper-Conference.pdf)


[325] Laleh Haghverdi, Aaron T L Lun, Michael D Morgan, and John C Marioni. Batch effects in

single-cell RNA-sequencing data are corrected by matching mutual nearest neighbors. _Nature_
_Biotechnology_, 36(5):421–427, April 2018. ISSN 1546-1696. doi: 10.1038/nbt.4091. URL
[http://dx.doi.org/10.1038/nbt.4091.](http://dx.doi.org/10.1038/nbt.4091)


[326] Will Hamilton, Zhitao Ying, and Jure Leskovec. Inductive representation learning on large

graphs. In I. Guyon, U. Von Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan,
and R. Garnett, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 30.
Curran Associates, Inc., 2017. URL [https://proceedings.neurips.cc/paper_files/](https://proceedings.neurips.cc/paper_files/paper/2017/file/5dd9db5e033da9c6fb5ba83c7a7ebea9-Paper.pdf)
[paper/2017/file/5dd9db5e033da9c6fb5ba83c7a7ebea9-Paper.pdf.](https://proceedings.neurips.cc/paper_files/paper/2017/file/5dd9db5e033da9c6fb5ba83c7a7ebea9-Paper.pdf)


[327] Wenkai Han, Yuqi Cheng, Jiayang Chen, Huawen Zhong, Zhihang Hu, Siyuan Chen, Licheng

Zong, Liang Hong, Ting-Fung Chan, Irwin King, Xin Gao, and Yu Li. Self-supervised
contrastive learning for integrative single cell RNA-seq data analysis. _Briefings_ _in_ _Bioin-_
_formatics_, 23(5), September 2022. ISSN 1477-4054. doi: 10.1093/bib/bbac377. URL
[http://dx.doi.org/10.1093/bib/bbac377.](http://dx.doi.org/10.1093/bib/bbac377)


[328] Nikolaus Hansen. The CMA evolution strategy: A tutorial. _arXiv preprint arXiv:1604.00772_,

2016. [URL https://arxiv.org/abs/1604.00772.](https://arxiv.org/abs/1604.00772)


[329] Yuhan Hao, Tim Stuart, Madeline H. Kowalski, Saket Choudhary, Paul Hoffman, Austin

Hartman, Avi Srivastava, Gesmira Molla, Shaista Madad, Carlos Fernandez-Granda, and
Rahul Satija. Dictionary learning for integrative, multimodal and scalable single-cell
analysis. _Nature_ _Biotechnology_, 42(2):293–304, May 2023. ISSN 1546-1696. doi:
10.1038/s41587-023-01767-y. [URL http://dx.doi.org/10.1038/s41587-023-01767-y.](http://dx.doi.org/10.1038/s41587-023-01767-y)


[330] Adam Y. He and Charles G. Danko. Dissection of core promoter syntax through single

nucleotide resolution modeling of transcription initiation. _bioRxiv_, March 2024. doi: 10.1101/
2024.03.13.583868. [URL http://dx.doi.org/10.1101/2024.03.13.583868.](http://dx.doi.org/10.1101/2024.03.13.583868)


[331] Yifei He, Yuzheng Hu, Yong Lin, Tong Zhang, and Han Zhao. Localize-and-Stitch: Efficient

model merging via sparse task arithmetic. _Transactions on Machine Learning Research_, 2025.
ISSN 2835-8856. [URL https://openreview.net/forum?id=9CWU8Oi86d.](https://openreview.net/forum?id=9CWU8Oi86d)


[332] Yifei He, Siqi Zeng, Yuzheng Hu, Rui Yang, Tong Zhang, and Han Zhao. MergeBench:

A benchmark for merging domain-specialized LLMs. In D. Belgrave, C. Zhang, H. Lin,
R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information_
_Processing_ _Systems_, volume 38, Main Conference. Curran Associates, Inc., 2025. doi:
10.52202/085713-3374. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/91f7f71cb04699f387dc863da42a1fe3-Paper-Datasets_and_Benchmarks_Track.pdf)
[2025/file/91f7f71cb04699f387dc863da42a1fe3-Paper-Datasets_and_Benchmarks_](https://proceedings.neurips.cc/paper_files/paper/2025/file/91f7f71cb04699f387dc863da42a1fe3-Paper-Datasets_and_Benchmarks_Track.pdf)
[Track.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/91f7f71cb04699f387dc863da42a1fe3-Paper-Datasets_and_Benchmarks_Track.pdf)


[333] Graham Heimberg, Tony Kuo, Daryle J. DePianto, Omar Salem, Tobias Heigl, Nathaniel

Diamant, Gabriele Scalia, Tommaso Biancalani, Shannon J. Turley, Jason R. Rock, Héctor
Corrada Bravo, Josh Kaminker, Jason A. Vander Heiden, and Aviv Regev. A cell atlas
foundation model for scalable search of similar human cells. _Nature_, 638(8052):1085–1094,
November 2024. ISSN 1476-4687. doi: 10.1038/s41586-024-08411-y. [URL http://dx.doi.](http://dx.doi.org/10.1038/s41586-024-08411-y)
[org/10.1038/s41586-024-08411-y.](http://dx.doi.org/10.1038/s41586-024-08411-y)


81

[334] Byeongho Heo, Jaehui Hwang, Sangdoo Yun, and Dongyoon Han. On-policy delta distillation.

_arXiv preprint arXiv:2607.15161_, 2026. [URL https://arxiv.org/abs/2607.15161.](https://arxiv.org/abs/2607.15161)


[335] Brian Hie, Bryan Bryson, and Bonnie Berger. Efficient integration of heterogeneous single
cell transcriptomes using Scanorama. _Nature_ _Biotechnology_, 37(6):685–691, May 2019.
ISSN 1546-1696. doi: 10.1038/s41587-019-0113-3. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41587-019-0113-3)
[s41587-019-0113-3.](http://dx.doi.org/10.1038/s41587-019-0113-3)


[336] Anas Houssaini, Mohamad H. Danesh, Amin Abyaneh, Scott Fujimoto, Hsiu-Chin Lin, and

David Meger. Drift Q-learning. _arXiv_ _preprint_ _arXiv:2606.00350_, 2026. URL [https:](https://arxiv.org/abs/2606.00350)
[//arxiv.org/abs/2606.00350.](https://arxiv.org/abs/2606.00350)


[337] Taylor Howell, Nimrod Gileadi, Saran Tunyasuvunakool, Kevin Zakka, Tom Erez, and Yuval

Tassa. Predictive Sampling: Real-time behaviour synthesis with MuJoCo. _arXiv_ _preprint_
_arXiv:2212.00541_, 2022. [URL https://arxiv.org/abs/2212.00541.](https://arxiv.org/abs/2212.00541)


[338] Karin Hrovatin, Amir Ali Moinfar, Luke Zappia, Shrey Parikh, Alejandro Tejada Lapuerta,

Ben Lengerich, Manolis Kellis, and Fabian J. Theis. Integrating single-cell RNA-seq datasets
with substantial batch effects. _BMC Genomics_, 26(1), October 2025. ISSN 1471-2164. doi:
10.1186/s12864-025-12126-3. [URL http://dx.doi.org/10.1186/s12864-025-12126-3.](http://dx.doi.org/10.1186/s12864-025-12126-3)


[339] Jie Hu, Zixiang Gao, Yutong He, and Kun Yuan. DFSAttn: Dynamic fine-grained sparse

attention for efficient video generation. In Tong Zhang, Miroslav Dudik, Martin Jaggi,
Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong,
and Alberto Bietti, editors, _Proceedings of the 43rd International Conference on Machine_
_Learning_, volume 306 of _Proceedings of Machine Learning Research_, pages 44976–44992.
PMLR, 06–11 Jul 2026. [URL https://proceedings.mlr.press/v306/hu26p.html.](https://proceedings.mlr.press/v306/hu26p.html)


[340] Shengchao Hu, Ziqing Fan, Chaoqin Huang, Li Shen, Ya Zhang, Yanfeng Wang, and Dacheng

Tao. Q-value regularized transformer for offline reinforcement learning. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and
Felix Berkenkamp, editors, _Proceedings_ _of_ _the_ _41st_ _International_ _Conference_ _on_ _Machine_
_Learning_, volume 235 of _Proceedings of Machine Learning Research_, pages 19165–19181.
PMLR, 21–27 Jul 2024. [URL https://proceedings.mlr.press/v235/hu24c.html.](https://proceedings.mlr.press/v235/hu24c.html)


[341] Shengding Hu, Yuge Tu, Xu Han, Ganqu Cui, Chaoqun He, Weilin Zhao, Xiang Long, Zhi

Zheng, Yewei Fang, Yuxiang Huang, Xinrong Zhang, Zhen L Thai, Chongyi Wang, Yuan Yao,
Chenyang Zhao, Jie Zhou, Jie Cai, Zhongwu Zhai, Ning Ding, Chao Jia, Guoyang Zeng, Dahai
Li, Zhiyuan Liu, and Maosong Sun. MiniCPM: Unveiling the potential of small language
models with scalable training strategies. In _Conference On Language Models_, volume 1, pages
6059–6091. Curran, 2024. URL [https://proceedings.colm.cc/paper_files/paper/](https://proceedings.colm.cc/paper_files/paper/2024/file/d1c88f9790765146ec8fb5d02e5653a0-Paper-Conference.pdf)
[2024/file/d1c88f9790765146ec8fb5d02e5653a0-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2024/file/d1c88f9790765146ec8fb5d02e5653a0-Paper-Conference.pdf)


[342] Zeyuan Hu, Akshay Subramaniam, Zhiming Kuang, Jerry Lin, Sungduk Yu, Walter M.

Hannah, Noah D. Brenowitz, Josh Romero, and Michael S. Pritchard. Stable machinelearning parameterization of subgrid processes in a comprehensive atmospheric model
learned from embedded convection-permitting simulations. _Journal_ _of_ _Advances_ _in_ _Mod-_
_eling Earth Systems_, 17(7), July 2025. ISSN 1942-2466. doi: 10.1029/2024ms004618. URL
[http://dx.doi.org/10.1029/2024ms004618.](http://dx.doi.org/10.1029/2024ms004618)


[343] Binxiao Huang, Zhengwu Liu, and Ngai Wong. Decomposing densification in Gaussian

splatting for faster 3D scene reconstruction. _arXiv preprint arXiv:2507.20239_, 2025. URL
[https://arxiv.org/abs/2507.20239.](https://arxiv.org/abs/2507.20239)


[344] Hanxun Huang, Xingjun Ma, Sarah Monazam Erfani, James Bailey, and Yisen Wang. Un
learnable examples: Making personal data unexploitable. In _9th International Conference on_
_Learning Representations, ICLR 2021, Virtual Event, Austria, May 3-7, 2021_ . OpenReview.net,
2021. [URL https://openreview.net/forum?id=iAmZUo0DxC0.](https://openreview.net/forum?id=iAmZUo0DxC0)


[345] Hongzhi Huang, Defa Zhu, Banggu Wu, Yutao Zeng, Ya Wang, Qiyang Min, and Xun Zhou.

Over-Tokenized Transformer: Vocabulary is generally worth scaling. In Aarti Singh, Maryam
Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff,


82

and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings of Machine Learning Research_, pages 26261–26282. PMLR, 13–19
Jul 2025. [URL https://proceedings.mlr.press/v267/huang25bb.html.](https://proceedings.mlr.press/v267/huang25bb.html)


[346] Weibing Huang, Charles-Albert Lehalle, and Mathieu Rosenbaum. Simulating and analyzing

order book data: The queue-reactive model. _Journal of the American Statistical Association_,
110(509):107–122, January 2015. ISSN 1537-274X. doi: 10.1080/01621459.2014.982278.
[URL http://dx.doi.org/10.1080/01621459.2014.982278.](http://dx.doi.org/10.1080/01621459.2014.982278)


[347] Xun Huang, Zhengqi Li, Guande He, Mingyuan Zhou, and Eli Shechtman. Self
Forcing: Bridging the train-test gap in autoregressive video diffusion. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 167283–167308. Curran Associates, Inc., 2025. doi: 10.52202/
085713-5576. URL [https://proceedings.neurips.cc/paper_files/paper/2025/](https://proceedings.neurips.cc/paper_files/paper/2025/file/f4823f831af67a3ef15e41a85434422a-Paper-Conference.pdf)
[file/f4823f831af67a3ef15e41a85434422a-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/f4823f831af67a3ef15e41a85434422a-Paper-Conference.pdf)


[348] Zeyi Huang, Xuehai He, Liliang Ren, Yiping Wang, Baolin Peng, Hao Cheng, Shuohang Wang,

Pengcheng He, Jianfeng Gao, Yong Jae Lee, and Yelong Shen. Latent Recurrent Transformer:
Architecture exploration, training strategies, and scaling behavior. In Hung-Yi Lee, Sunipa
Dev, Jessy Li, and Desmond Elliott, editors, _Findings of the Association for Computational Lin-_
_guistics:_ _EMNLP 2026_, pages 48860–48879, Budapest, Hungary, October 2026. Association
for Computational Linguistics. ISBN 979-8-89176-462-0. doi: 10.18653/2026.findings-emnlp.
2281. [URL https://aclanthology.org/2026.findings-emnlp.2281/.](https://aclanthology.org/2026.findings-emnlp.2281/)


[349] Huy-Quang-Dao. InstantTrack: Whole-body motion tracking for the Unitree G1 in minutes on

one GPU, 2026. [URL https://github.com/Huy-Quang-Dao/instantTrack.](https://github.com/Huy-Quang-Dao/instantTrack)


[350] Sukjun Hwang, Brandon Wang, and Albert Gu. Dynamic chunking for end-to-end hierarchical

sequence modeling. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust,
editors, _International Conference on Learning Representations_, volume 2026, pages 149273–
149313, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/f1aa53cac69ef6980ca4a911ffcf278b-Paper-Conference.pdf)
[f1aa53cac69ef6980ca4a911ffcf278b-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/f1aa53cac69ef6980ca4a911ffcf278b-Paper-Conference.pdf)


[351] Gabriel Ilharco, Marco Túlio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig

Schmidt, Hannaneh Hajishirzi, and Ali Farhadi. Editing models with task arithmetic. In
_The_ _Eleventh_ _International_ _Conference_ _on_ _Learning_ _Representations,_ _ICLR_ _2023,_ _Kigali,_
_Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.net/forum?](https://openreview.net/forum?id=6t0Kwf8-jrj)
[id=6t0Kwf8-jrj.](https://openreview.net/forum?id=6t0Kwf8-jrj)


[352] Ivan Ilin and Peter Richtarik. Thanos: A block-wise pruning algorithm for efficient large

language model compression. _arXiv preprint arXiv:2504.05346_, 2025. [URL https://arxiv.](https://arxiv.org/abs/2504.05346)
[org/abs/2504.05346.](https://arxiv.org/abs/2504.05346)


[353] Yuki Imajuku, Kohki Horie, Yoichi Iwata, Kensho Aoki, Naohiro Takahashi, and Takuya

Akiba. ALE-Bench: A benchmark for long-horizon objective-driven algorithm engineering. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi,
and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume
38, Main Conference. Curran Associates, Inc., 2025. doi: 10.52202/085713-5226.
URL [https://proceedings.neurips.cc/paper_files/paper/2025/file/](https://proceedings.neurips.cc/paper_files/paper/2025/file/e555eab2c68f886052f404397ea52001-Paper-Datasets_and_Benchmarks_Track.pdf)
[e555eab2c68f886052f404397ea52001-Paper-Datasets_and_Benchmarks_Track.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/e555eab2c68f886052f404397ea52001-Paper-Datasets_and_Benchmarks_Track.pdf)


[354] Konark Jain, Nick Firoozye, Jonathan Kochems, and Philip Treleaven. Limit Order Book

dynamics and order size modelling using Compound Hawkes Process. _Finance_ _Research_
_Letters_, 69:106157, November 2024. ISSN 1544-6123. doi: 10.1016/j.frl.2024.106157. URL
[http://dx.doi.org/10.1016/j.frl.2024.106157.](http://dx.doi.org/10.1016/j.frl.2024.106157)


[355] Moonsoo Jeong, Dongbeen Kim, Minseong Kim, and Sungkil Lee. DC4GS: Directional consistency-driven adaptive density control for 3D Gaussian splatting. In
D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and
N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38,
Main Conference, pages 28144–28174. Curran Associates, Inc., 2025. doi: 10.


83

52202/085713-0949. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/28a46044775d97a4efcbcf14e7f13209-Paper-Conference.pdf)
[2025/file/28a46044775d97a4efcbcf14e7f13209-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/28a46044775d97a4efcbcf14e7f13209-Paper-Conference.pdf)


[356] Yanrong Ji, Zhihan Zhou, Han Liu, and Ramana V Davuluri. DNABERT: pre-trained Bidirec
tional Encoder Representations from Transformers model for DNA-language in genome. _Bioin-_
_formatics_, 37(15):2112–2120, February 2021. ISSN 1367-4811. doi: 10.1093/bioinformatics/
btab083. [URL http://dx.doi.org/10.1093/bioinformatics/btab083.](http://dx.doi.org/10.1093/bioinformatics/btab083)


[357] Haozhe Jiang, Haiwen Feng, Pieter Abbeel, Jiantao Jiao, Angjoo Kanazawa, and Nika

Haghtalab. DiPOD: Diffusion policy optimization without drifting apart. _arXiv_ _preprint_
_arXiv:2606.13795_, 2026. [URL https://arxiv.org/abs/2606.13795.](https://arxiv.org/abs/2606.13795)


[358] Bowen Jing, Stephan Eismann, Patricia Suriana, Raphael John Lamarre Townshend, and Ron O.

Dror. Learning from protein structure with geometric vector perceptrons. In _9th International_
_Conference on Learning Representations, ICLR 2021, Virtual Event, Austria, May 3-7, 2021_ .
OpenReview.net, 2021. [URL https://openreview.net/forum?id=1YLJDvSx6J4.](https://openreview.net/forum?id=1YLJDvSx6J4)


[359] Bowen Jing, Bonnie Berger, and Tommi Jaakkola. AlphaFold meets flow matching for

generating protein ensembles. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller,
Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceed-_
_ings_ _of_ _the_ _41st_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 235 of _Proceed-_
_ings_ _of_ _Machine_ _Learning_ _Research_, pages 22277–22303. PMLR, 21–27 Jul 2024. URL
[https://proceedings.mlr.press/v235/jing24a.html.](https://proceedings.mlr.press/v235/jing24a.html)


[360] W. Evan Johnson, Cheng Li, and Ariel Rabinovic. Adjusting batch effects in microarray

expression data using empirical Bayes methods. _Biostatistics_, 8(1):118–127, April 2006.
ISSN 1465-4644. doi: 10.1093/biostatistics/kxj037. [URL http://dx.doi.org/10.1093/](http://dx.doi.org/10.1093/biostatistics/kxj037)
[biostatistics/kxj037.](http://dx.doi.org/10.1093/biostatistics/kxj037)


[361] John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Michael Figurnov, Olaf Ron
neberger, Kathryn Tunyasuvunakool, Russ Bates, Augustin Žídek, Anna Potapenko, Alex
Bridgland, Clemens Meyer, Simon A. A. Kohl, Andrew J. Ballard, Andrew Cowie, Bernardino
Romera-Paredes, Stanislav Nikolov, Rishub Jain, Jonas Adler, Trevor Back, Stig Petersen,
David Reiman, Ellen Clancy, Michal Zielinski, Martin Steinegger, Michalina Pacholska,
Tamas Berghammer, Sebastian Bodenstein, David Silver, Oriol Vinyals, Andrew W. Senior,
Koray Kavukcuoglu, Pushmeet Kohli, and Demis Hassabis. Highly accurate protein structure
prediction with AlphaFold. _Nature_, 596(7873):583–589, July 2021. ISSN 1476-4687. doi:
10.1038/s41586-021-03819-2. [URL http://dx.doi.org/10.1038/s41586-021-03819-2.](http://dx.doi.org/10.1038/s41586-021-03819-2)


[362] Jérémie Kalfon, Jules Samaran, Gabriel Peyré, and Laura Cantini. scPRINT: pre-training on

50 million cells allows robust gene network predictions. _Nature Communications_, 16(1), April
2025. ISSN 2041-1723. doi: 10.1038/s41467-025-58699-1. [URL http://dx.doi.org/10.](http://dx.doi.org/10.1038/s41467-025-58699-1)
[1038/s41467-025-58699-1.](http://dx.doi.org/10.1038/s41467-025-58699-1)


[363] Sehyeok Kang, Yongsik Lee, Gahee Kim, Song Chong, and Se-Young Yun. MA [2] E:
Addressing partial observability in multi-agent reinforcement learning with masked
auto-encoder. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 20145–
20165, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/33301bb40020a56ef56b8b5081e5c4d5-Paper-Conference.pdf)
[33301bb40020a56ef56b8b5081e5c4d5-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/33301bb40020a56ef56b8b5081e5c4d5-Paper-Conference.pdf)


[364] Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, and François Fleuret. Transformers

are RNNs: Fast autoregressive transformers with linear attention. In Hal Daumé III and
Aarti Singh, editors, _Proceedings of the 37th International Conference on Machine Learning_,
volume 119 of _Proceedings of Machine Learning Research_, pages 5156–5165. PMLR, 13–18
Jul 2020. [URL https://proceedings.mlr.press/v119/katharopoulos20a.html.](https://proceedings.mlr.press/v119/katharopoulos20a.html)


[365] Kasia Z. Kedzierska, Lorin Crawford, Ava P. Amini, and Alex X. Lu. Assessing the limits of

zero-shot foundation models in single-cell biology. _bioRxiv_, October 2023. doi: 10.1101/2023.
10.16.561085. [URL http://dx.doi.org/10.1101/2023.10.16.561085.](http://dx.doi.org/10.1101/2023.10.16.561085)


84

[366] Bernhard Kerbl, Georgios Kopanas, Thomas Leimkuehler, and George Drettakis. 3D Gaussian

splatting for real-time radiance field rendering. _ACM Transactions on Graphics_, 42(4):1–14,
July 2023. ISSN 1557-7368. doi: 10.1145/3592433. [URL http://dx.doi.org/10.1145/](http://dx.doi.org/10.1145/3592433)
[3592433.](http://dx.doi.org/10.1145/3592433)


[367] Jeonghye Kim, Yongjae Shin, Whiyoung Jung, Sunghoon Hong, Deunsol Yoon, Youngchul

Sung, Kanghoon Lee, and Woohyung Lim. Penalizing infeasible actions and reward scaling in
reinforcement learning with offline data. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon
Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors,
_Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of
_Proceedings of Machine Learning Research_, pages 30769–30790. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/kim25ai.html.](https://proceedings.mlr.press/v267/kim25ai.html)


[368] Konwoo Kim, Suhas Kotha, Percy Liang, and Tatsunori Hashimoto. Pre-training under infinite compute. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
74596–74636, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/79682ef54677a2cb3dfb8383b372037f-Paper-Conference.pdf)
[file/79682ef54677a2cb3dfb8383b372037f-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/79682ef54677a2cb3dfb8383b372037f-Paper-Conference.pdf)


[369] Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj Nair,

Rafael Rafailov, Ethan P Foster, Pannag R Sanketi, Quan Vuong, Thomas Kollar, Benjamin
Burchfiel, Russ Tedrake, Dorsa Sadigh, Sergey Levine, Percy Liang, and Chelsea Finn.
OpenVLA: An open-source vision-language-action model. In Pulkit Agrawal, Oliver Kroemer,
and Wolfram Burgard, editors, _Proceedings of The 8th Conference on Robot Learning_, volume
270 of _Proceedings of Machine Learning Research_, pages 2679–2713. PMLR, 06–09 Nov
2025. [URL https://proceedings.mlr.press/v270/kim25c.html.](https://proceedings.mlr.press/v270/kim25c.html)


[370] Kimi Team, Yu Zhang, Zongyu Lin, Xingcheng Yao, Jiaxi Hu, Fanqing Meng, Chengyin

Liu, Xin Men, Songlin Yang, Zhiyuan Li, Wentao Li, Enzhe Lu, Weizhou Liu, Yanru Chen,
Weixin Xu, Longhui Yu, Yejie Wang, Yu Fan, Longguang Zhong, Enming Yuan, Dehao Zhang,
Yizhi Zhang, T. Y. Liu, Haiming Wang, Shengjun Fang, Weiran He, Shaowei Liu, Yiwei

Li, Jianlin Su, Jiezhong Qiu, Bo Pang, Junjie Yan, Zhejun Jiang, Weixiao Huang, Bohong
Yin, Jiacheng You, Chu Wei, Zhengtao Wang, Chao Hong, Yutian Chen, Guanduo Chen,
Yucheng Wang, Huabin Zheng, Feng Wang, Yibo Liu, Mengnan Dong, Zheng Zhang, Siyuan

Pan, Wenhao Wu, Yuhao Wu, Longyu Guan, Jiawen Tao, Guohong Fu, Xinran Xu, Yuzhi
Wang, Guokun Lai, Yuxin Wu, Xinyu Zhou, Zhilin Yang, and Yulun Du. Kimi Linear: An
expressive, efficient attention architecture. _arXiv_ _preprint_ _arXiv:2510.26692_, 2025. URL
[https://arxiv.org/abs/2510.26692.](https://arxiv.org/abs/2510.26692)


[371] Linghao Kong, Inimai Subramanian, Micah Adler, Dan Alistarh, Dan Gutfreund, and Nir

Shavit. The sparsity whisperer. _arXiv_ _preprint_ _arXiv:2608.06630_, 2026. URL [https:](https://arxiv.org/abs/2608.06630)
[//arxiv.org/abs/2608.06630.](https://arxiv.org/abs/2608.06630)


[372] Andreas Kontogiannis, Konstantinos Papathanasiou, Yi Shen, Giorgos Stamou, Michael M.

Zavlanos, and George Vouros. Enhancing cooperative multi-agent reinforcement learning
with state modelling and adversarial exploration. In Aarti Singh, Maryam Fazel, Daniel
Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu,
editors, _Proceedings of the 42nd International Conference on Machine Learning_, volume 267
of _Proceedings of Machine Learning Research_, pages 31437–31466. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/kontogiannis25a.html.](https://proceedings.mlr.press/v267/kontogiannis25a.html)


[373] Ilya Korsunsky, Nghia Millard, Jean Fan, Kamil Slowikowski, Fan Zhang, Kevin Wei, Yuriy

Baglaenko, Michael Brenner, Po-ru Loh, and Soumya Raychaudhuri. Fast, sensitive and
accurate integration of single-cell data with Harmony. _Nature Methods_, 16(12):1289–1296,
November 2019. ISSN 1548-7105. doi: 10.1038/s41592-019-0619-0. [URL http://dx.doi.](http://dx.doi.org/10.1038/s41592-019-0619-0)
[org/10.1038/s41592-019-0619-0.](http://dx.doi.org/10.1038/s41592-019-0619-0)


[374] Jakub Grudzien Kuba, Ruiqing Chen, Muning Wen, Ying Wen, Fanglei Sun, Jun Wang,

and Yaodong Yang. Trust region policy optimisation in multi-agent reinforcement learning.
In _The_ _Tenth_ _International_ _Conference_ _on_ _Learning_ _Representations,_ _ICLR_ _2022,_ _Virtual_
_Event, April 25-29, 2022_ . OpenReview.net, 2022. [URL https://openreview.net/forum?](https://openreview.net/forum?id=EcGGFkNTxdJ)
[id=EcGGFkNTxdJ.](https://openreview.net/forum?id=EcGGFkNTxdJ)


85

[375] Ashish Kumar, Zipeng Fu, Deepak Pathak, and Jitendra Malik. RMA: Rapid motor adaptation

for legged robots. In _Robotics:_ _Science and Systems XVII_, RSS2021. Robotics: Science and
Systems Foundation, July 2021. doi: 10.15607/rss.2021.xvii.011. [URL http://dx.doi.org/](http://dx.doi.org/10.15607/rss.2021.xvii.011)
[10.15607/rss.2021.xvii.011.](http://dx.doi.org/10.15607/rss.2021.xvii.011)


[376] Aakash Sunil Lahoti, Kevin Li, Berlin Chen, Caitlin Wang, Aviv Bick, Zico Kolter, Tri

Dao, and Albert Gu. Mamba-3: Improved sequence modeling using state space principles. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 86173–
86202, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/8abd2043b71a074278d5f687947bff9c-Paper-Conference.pdf)
[8abd2043b71a074278d5f687947bff9c-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/8abd2043b71a074278d5f687947bff9c-Paper-Conference.pdf)


[377] An Thai Le, Khai Nguyen, Minh Nhat Vu, Joao Carvalho, and Jan Peters. Model tensor

planning. _Transactions_ _on_ _Machine_ _Learning_ _Research_, 2025. ISSN 2835-8856. URL
[https://openreview.net/forum?id=fk1ZZdXCE3.](https://openreview.net/forum?id=fk1ZZdXCE3)


[378] Nicolas Le Roux, Marc Bellemare, Jonathan Lebensold, Arnaud Bergeron, Joshua Greaves,

Alexandre Fréchette, Carolyne Pelletier, Eric Thibodeau-Laufer, Sándor Tóth, and Sam
Work. Tapered Off-Policy REINFORCE   - Stable and efficient reinforcement learning
for large language models. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz,
M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 38, Main Conference, pages 68152–68180. Curran Associates, Inc., 2025. doi:
10.52202/085713-2289. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/6274d57365d7a6be06e58cad30d1b9da-Paper-Conference.pdf)
[2025/file/6274d57365d7a6be06e58cad30d1b9da-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/6274d57365d7a6be06e58cad30d1b9da-Paper-Conference.pdf)


[379] Jaerin Lee, Bong Gyun Kang, Kihoon Kim, and Kyoung Mu Lee. Grokfast: Accelerated

grokking by amplifying slow gradients. _arXiv_ _preprint_ _arXiv:2405.20233_, 2024. URL
[https://arxiv.org/abs/2405.20233.](https://arxiv.org/abs/2405.20233)


[380] Seungjae Lee, Yibin Wang, Haritheja Etukuru, H. Jin Kim, Nur Muhammad Mahi Shafiullah,

and Lerrel Pinto. Behavior generation with latent actions. In Ruslan Salakhutdinov, Zico
Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp,
editors, _Proceedings of the 41st International Conference on Machine Learning_, volume 235
of _Proceedings of Machine Learning Research_, pages 26991–27008. PMLR, 21–27 Jul 2024.
[URL https://proceedings.mlr.press/v235/lee24y.html.](https://proceedings.mlr.press/v235/lee24y.html)


[381] Sungyoung Lee, Dohyeong Kim, Eshan Balachandar, Zelal Su Mustafaoglu, and Keshav

Pingali. Towards efficient and expressive offline RL via flow-anchored noise-conditioned
Q-learning. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, pages 63940–63968. PMLR, 06–11 Jul 2026.
[URL https://proceedings.mlr.press/v306/lee26t.html.](https://proceedings.mlr.press/v306/lee26t.html)


[382] Sarah Lewis, Tim Hempel, José Jiménez-Luna, Michael Gastegger, Yu Xie, Andrew Y. K.

Foong, Victor García Satorras, Osama Abdin, Bastiaan S. Veeling, Iryna Zaporozhets, Yaoyi
Chen, Soojung Yang, Adam E. Foster, Arne Schneuing, Jigyasa Nigam, Federico Barbero,
Vincent Stimper, Andrew Campbell, Jason Yim, Marten Lienen, Yu Shi, Shuxin Zheng,
Hannes Schulz, Usman Munir, Roberto Sordillo, Ryota Tomioka, Cecilia Clementi, and Frank
Noé. Scalable emulation of protein equilibrium ensembles with generative deep learning.
_Science_, 389(6761), August 2025. ISSN 1095-9203. doi: 10.1126/science.adv9817. URL
[http://dx.doi.org/10.1126/science.adv9817.](http://dx.doi.org/10.1126/science.adv9817)


[383] Darong Li, Lian Shen, Meijia Song, Deyi Li, Juan Liu, and Xiangrong Liu. SurfFold: a

unified model for protein inverse folding by integrating surface and structural information.
_Bioinformatics_, 42(1), December 2025. ISSN 1367-4811. doi: 10.1093/bioinformatics/btaf666.
[URL http://dx.doi.org/10.1093/bioinformatics/btaf666.](http://dx.doi.org/10.1093/bioinformatics/btaf666)


[384] Houyi Li, Wenzhen Zheng, Qiufeng Wang, Hanshan Zhang, Zili Wang, Shijie Xuyang,

Yuantao Fan, Zhenyu Ding, Haoying Wang, Ning Ding, Shuigeng Zhou, Xiangyu Zhang,

and Daxin Jiang. Predictable scale: Part I, step law – optimal hyperparameter scaling law
in large language model pretraining. _arXiv preprint arXiv:2503.04715_, 2025. [URL https:](https://arxiv.org/abs/2503.04715)
[//arxiv.org/abs/2503.04715.](https://arxiv.org/abs/2503.04715)


86

[385] Jinze Li, Yixing Xu, Haiduo Huang, Xuanwu Yin, Dong Li, Edith C. H. Ngai, and Emad

Barsoum. Gumiho: A hybrid architecture to prioritize early tokens in speculative decoding.
In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan
Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Con-_
_ference on Machine Learning_, volume 267 of _Proceedings of Machine Learning Research_,
pages 36551–36575. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v267/li25dg.html)
[v267/li25dg.html.](https://proceedings.mlr.press/v267/li25dg.html)


[386] Qiyang Li, Jason Zhang, Dibya Ghosh, Amy Zhang, and Sergey Levine. Accelerating exploration with unlabeled prior data. In A. Oh, T. Naumann, A. Globerson,
K. Saenko, M. Hardt, and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 36, pages 67434–67458. Curran Associates, Inc., 2023. doi:
10.52202/075280-2947. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/d53d51e88d92d3723755f6d425bc513b-Paper-Conference.pdf)
[2023/file/d53d51e88d92d3723755f6d425bc513b-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/d53d51e88d92d3723755f6d425bc513b-Paper-Conference.pdf)


[387] Qiyang Li, Zhiyuan Zhou, and Sergey Levine. Reinforcement learning with action
chunking. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 55518–55553. Curran Associates, Inc., 2025. doi:
10.52202/085713-1856. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/50348e8f9aef984abe0ea1ec2a326f78-Paper-Conference.pdf)
[2025/file/50348e8f9aef984abe0ea1ec2a326f78-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/50348e8f9aef984abe0ea1ec2a326f78-Paper-Conference.pdf)


[388] Xingyang Li, Muyang Li, Tianle Cai, Haocheng Xi, Shuo Yang, Yujun Lin, Lvmin Zhang,

Songlin Yang, Jinbo Hu, Kelly Peng, Maneesh Agrawala, Ion Stoica, Kurt Keutzer, and
Song Han. Radial Attention: _O_ (n log n) sparse attention with energy decay for long
video generation. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 16822–16852. Curran Associates, Inc., 2025. doi:
10.52202/085713-0568. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/18a367688479c1b08b001584218a4443-Paper-Conference.pdf)
[2025/file/18a367688479c1b08b001584218a4443-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/18a367688479c1b08b001584218a4443-Paper-Conference.pdf)


[389] Yaxuan Li, Yuxin Zuo, Bingxiang He, Jinqian Zhang, Chaojun Xiao, Cheng Qian, Tianyu

Yu, Huan-ang Gao, Wenkai Yang, Zhiyuan Liu, and Ning Ding. Rethinking on-policy dis
tillation of large language models: Phenomenology, mechanism, and recipe. _arXiv preprint_
_arXiv:2604.13016_, 2026. [URL https://arxiv.org/abs/2604.13016.](https://arxiv.org/abs/2604.13016)


[390] Yingru Li, Jiawei Xu, Jiacai Liu, Yuxuan Tong, Ziniu Li, Tianle Cai, Ge Zhang, Qian Liu, and

Baoxiang Wang. Dynamic Vocabulary Pruning: Stable LLM-RL by taming the tail. _arXiv_
_preprint arXiv:2512.23087_, 2025. [URL https://arxiv.org/abs/2512.23087.](https://arxiv.org/abs/2512.23087)


[391] Yueheng Li, Guangming Xie, and Zongqing Lu. Multi-agent guided policy optimization. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 100398–
100418, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/a3769fddee1b20552d2490c4ff18b136-Paper-Conference.pdf)
[a3769fddee1b20552d2490c4ff18b136-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/a3769fddee1b20552d2490c4ff18b136-Paper-Conference.pdf)


[392] Yuhui Li, Fangyun Wei, Chao Zhang, and Hongyang Zhang. EAGLE-3: Scaling
up inference acceleration of large language models via training-time test. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 136737–136756. Curran Associates, Inc., 2025. doi: 10.52202/
085713-4562. URL [https://proceedings.neurips.cc/paper_files/paper/2025/](https://proceedings.neurips.cc/paper_files/paper/2025/file/c7b5a35ea98b62512a869c19ea7b03cb-Paper-Conference.pdf)
[file/c7b5a35ea98b62512a869c19ea7b03cb-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/c7b5a35ea98b62512a869c19ea7b03cb-Paper-Conference.pdf)


[393] Qiayuan Liao, Yiyang Shao, Junfeng Long, Kevin Zakka, Roberto Horowitz, Pieter Abbeel, and

Koushil Sreenath. SuperMimic: Scaling humanoid whole-body control with one differentiable
world model. _arXiv preprint arXiv:2610.28480_, 2026. [URL https://arxiv.org/abs/2610.](https://arxiv.org/abs/2610.28480)
[28480.](https://arxiv.org/abs/2610.28480)


[394] Qiayuan Liao, Takara E. Truong, Xiaoyu Huang, Yuman Gao, Guy Tevet, Koushil Sreenath,

and C. Karen Liu. BeyondMimic: From motion tracking to versatile humanoid control
via guided diffusion. _Science_ _Robotics_, 11(117), August 2026. ISSN 2470-9476. doi:
10.1126/scirobotics.adx8924. [URL http://dx.doi.org/10.1126/scirobotics.adx8924.](http://dx.doi.org/10.1126/scirobotics.adx8924)


87

[395] Opher Lieber, Barak Lenz, Hofit Bata, Gal Cohen, Jhonathan Osin, Itay Dalmedigos, Erez

Safahi, Shaked Meirom, Yonatan Belinkov, Shai Shalev-Shwartz, Omri Abend, Raz Alon,
Tomer Asida, Amir Bergman, Roman Glozman, Michael Gokhman, Avashalom Manevich,
Nir Ratner, Noam Rozen, Erez Shwartz, Mor Zusman, and Yoav Shoham. Jamba: A hybrid
transformer-Mamba language model. _arXiv preprint arXiv:2403.19887_, 2024. [URL https:](https://arxiv.org/abs/2403.19887)
[//arxiv.org/abs/2403.19887.](https://arxiv.org/abs/2403.19887)


[396] Hongzhan Lin, Zhiqi Bai, Xinmiao Zhang, Siran Yang, Jiamang Wang, Yunlong

Xu, Jiaheng Liu, Yongchi Zhao, Xiang Li, Yuchi Xu, Wenbo Su, and Bo Zheng.
Reconstructing KV caches with cross-layer fusion for enhanced transformers. In
C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 87101–
87124, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/8c22e5e918198702765ecff4b20d0a90-Paper-Conference.pdf)
[8c22e5e918198702765ecff4b20d0a90-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/8c22e5e918198702765ecff4b20d0a90-Paper-Conference.pdf)


[397] Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Wei-Ming Chen, Wei-Chen Wang, Guangx
uan Xiao, Xingyu Dang, Chuang Gan, and Song Han. AWQ: Activation-aware weight
quantization for on-device LLM compression and acceleration. In P. Gibbons, G. Pekhimenko,
and C. De Sa, editors, _Proceedings_ _of_ _Machine_ _Learning_ _and_ _Systems_, volume 6, pages
87–100, 2024. [URL https://proceedings.mlsys.org/paper_files/paper/2024/file/](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf)
[42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf.](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf)


[398] Xi Lin, Chengruidong Zhang, Huiqiang Jiang, Xiao Li, Zekun Wang, Junda Feng, Yunfei Mao,

Siqi Zhang, Siyu Wang, Man Yuan, Rui Men, Bo Zheng, Dayiheng Liu, Bohan Zhuang, and
Jianwei Zhang. FlashQLA: Efficient context parallelism for gated DeltaNet. _arXiv preprint_
_arXiv:2611.32039_, 2026. [URL https://arxiv.org/abs/2611.32039.](https://arxiv.org/abs/2611.32039)


[399] Yingxin Lin, Shila Ghazanfar, Kevin Y. X. Wang, Johann A. Gagnon-Bartsch, Kitty K. Lo,

Xianbin Su, Ze-Guang Han, John T. Ormerod, Terence P. Speed, Pengyi Yang, and Jean
Yee Hwa Yang. scMerge leverages factor analysis, stable expression, and pseudoreplication

to merge multiple single-cell RNA-seq datasets. _Proceedings_ _of_ _the_ _National_ _Academy_ _of_
_Sciences_, 116(20):9775–9784, April 2019. ISSN 1091-6490. doi: 10.1073/pnas.1820006116.
[URL http://dx.doi.org/10.1073/pnas.1820006116.](http://dx.doi.org/10.1073/pnas.1820006116)


[400] Yingxin Lin, Yue Cao, Elijah Willie, Ellis Patrick, and Jean Y. H. Yang. Atlas-scale single-cell

multi-sample multi-condition data integration using scMerge2. _Nature Communications_, 14
(1), July 2023. ISSN 2041-1723. doi: 10.1038/s41467-023-39923-2. [URL http://dx.doi.](http://dx.doi.org/10.1038/s41467-023-39923-2)
[org/10.1038/s41467-023-39923-2.](http://dx.doi.org/10.1038/s41467-023-39923-2)


[401] Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matthew Le. Flow

matching for generative modeling. In _The Eleventh International Conference on Learning_
_Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. URL
[https://openreview.net/forum?id=PqvMRDCJT9t.](https://openreview.net/forum?id=PqvMRDCJT9t)


[402] Chaoqi Liu, Xiaoshen Han, Jiawei Gao, Yue Zhao, Haonan Chen, and Yilun Du. OAT:

Ordered action tokenization. In _Robotics:_ _Science and Systems XXII_, RSS2026. Robotics:
Science and Systems Foundation, July 2026. doi: 10.15607/rss.2026.xxii.075. [URL http:](http://dx.doi.org/10.15607/rss.2026.xxii.075)
[//dx.doi.org/10.15607/rss.2026.xxii.075.](http://dx.doi.org/10.15607/rss.2026.xxii.075)


[403] Chaoqi Liu, Yue Zhao, Haonan Chen, Xiaoshen Han, Jiawei Gao, Ehsan Adeli, and Yilun Du.

Ordered action tokens for visuomotor policy learning. _arXiv preprint arXiv:2607.21670_, 2026.
[URL https://arxiv.org/abs/2607.21670.](https://arxiv.org/abs/2607.21670)


[404] Jiacai Liu, Yingru Li, Yuqian Fu, Jiawei Wang, Qian Liu, and Yu Shen. When speed kills

stability: Demystifying RL collapse from the training-inference mismatch, September 2025.
[URL https://richardli.xyz/post/rl-collapse-training-inference/.](https://richardli.xyz/post/rl-collapse-training-inference/)


[405] Jie Liu, Gongye Liu, Jiajun Liang, Yangguang Li, Jiaheng Liu, Xintao Wang, Pengfei

Wan, Di Zhang, and Wanli Ouyang. Flow-GRPO: Training flow matching models via
online RL. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 40783–40818. Curran Associates, Inc., 2025. doi:


88

10.52202/085713-1362. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/3a10c46572628d58cb44fb705f25cbbf-Paper-Conference.pdf)
[2025/file/3a10c46572628d58cb44fb705f25cbbf-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/3a10c46572628d58cb44fb705f25cbbf-Paper-Conference.pdf)


[406] Jiesong Liu, Brian Park, and Xipeng Shen. A drop-in solution for on-the-fly adaptation of

speculative decoding in large language models. In Wanxiang Che, Joyce Nabende, Ekaterina
Shutova, and Mohammad Taher Pilehvar, editors, _Proceedings of the 63rd Annual Meeting_
_of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 9778–
9794, Vienna, Austria, July 2025. Association for Computational Linguistics. ISBN 9798-89176-251-0. doi: 10.18653/v1/2025.acl-long.482. [URL https://aclanthology.org/](https://aclanthology.org/2025.acl-long.482/)
[2025.acl-long.482/.](https://aclanthology.org/2025.acl-long.482/)


[407] Jingyuan Liu, Jianlin Su, Xingcheng Yao, Zhejun Jiang, Guokun Lai, Yulun Du, Yidao Qin,

Weixin Xu, Enzhe Lu, Junjie Yan, Yanru Chen, Huabin Zheng, Yibo Liu, Shaowei Liu,
Bohong Yin, Weiran He, Han Zhu, Yuzhi Wang, Jianzhou Wang, Mengnan Dong, Zheng
Zhang, Yongsheng Kang, Hao Zhang, Xinran Xu, Yutao Zhang, Yuxin Wu, Xinyu Zhou, and
Zhilin Yang. Muon is scalable for LLM training. _arXiv preprint arXiv:2502.16982_, 2025.
[URL https://arxiv.org/abs/2502.16982.](https://arxiv.org/abs/2502.16982)


[408] Jinlin Liu, Wei Chen, and Xiaojin Zhang. Perturbation-Induced Linearization: Constructing

unlearnable data with solely linear classifiers. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto,
D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume
2026, pages 98080–98108, 2026. URL [https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2026/file/9f6f790f28a31fba89644f09faf4e0cb-Paper-Conference.pdf)
[paper/2026/file/9f6f790f28a31fba89644f09faf4e0cb-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/9f6f790f28a31fba89644f09faf4e0cb-Paper-Conference.pdf)


[409] Lawrence Liu, Inesh Chakrabarti, Yixiao Li, Mengdi Wang, Tuo Zhao, and Lin F. Yang.

NoWag: A unified framework for shape preserving compression of large language models.
_arXiv preprint arXiv:2504.14569_, 2025. [URL https://arxiv.org/abs/2504.14569.](https://arxiv.org/abs/2504.14569)


[410] Luping Liu, Yi Ren, Zhijie Lin, and Zhou Zhao. Pseudo numerical methods for diffusion models on manifolds. In _The_ _Tenth_ _International_ _Conference_ _on_ _Learning_ _Repre-_
_sentations,_ _ICLR_ _2022,_ _Virtual_ _Event,_ _April_ _25-29,_ _2022_ . OpenReview.net, 2022. URL
[https://openreview.net/forum?id=PlKWVd2yBkY.](https://openreview.net/forum?id=PlKWVd2yBkY)


[411] Rui Liu, Young Jin Kim, Alexandre Muzio, and Hany Hassan. Gating Dropout:
Communication-efficient regularization for sparsely activated transformers. In Kamalika
Chaudhuri, Stefanie Jegelka, Le Song, Csaba Szepesvari, Gang Niu, and Sivan Sabato, editors,
_Proceedings of the 39th International Conference on Machine Learning_, volume 162 of _Pro-_
_ceedings of Machine Learning Research_, pages 13782–13792. PMLR, 17–23 Jul 2022. URL
[https://proceedings.mlr.press/v162/liu22g.html.](https://proceedings.mlr.press/v162/liu22g.html)


[412] Shanghao Liu, Renze Chen, Size Zheng, Yuanqiang Liu, Yun Liang, and Hailong Yang.

SPADE: An input-adaptive sparse attention engine for fast video diffusion models inference.
In _Proceedings of the 63rd ACM/IEEE Design Automation Conference_, DAC ’26, pages 1–7.
ACM, July 2026. doi: 10.1145/3770743.3804015. URL [http://dx.doi.org/10.1145/](http://dx.doi.org/10.1145/3770743.3804015)
[3770743.3804015.](http://dx.doi.org/10.1145/3770743.3804015)


[413] Yicheng Liu, Shiduo Zhang, Zibin Dong, Baijun Ye, Tianyuan Yuan, Xiaopeng Yu, Linqi

Yin, Chenhao Lu, Junhao Shi, Luca Jiang-Tao Yu, Liangtao Zheng, Jingjing Gong, Tao
Jiang, Xipeng Qiu, and Hang Zhao. FASTer: Toward powerful and efficient autoregressive vision–language–action models with learnable action tokenizer and block-wise decoding. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 97187–
97209, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/9dc5accb1e4f4a9798eae145f2e4869b-Paper-Conference.pdf)
[9dc5accb1e4f4a9798eae145f2e4869b-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/9dc5accb1e4f4a9798eae145f2e4869b-Paper-Conference.pdf)


[414] Ziming Liu, Eric J. Michaud, and Max Tegmark. Omnigrok: Grokking beyond algorithmic

data. In _The Eleventh International Conference on Learning Representations,_ _ICLR 2023,_
_Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.net/](https://openreview.net/forum?id=zDiHoIWa0q1)
[forum?id=zDiHoIWa0q1.](https://openreview.net/forum?id=zDiHoIWa0q1)


89

[415] Junfeng Long, ZiRui Wang, Quanyi Li, Liu Cao, Jiawei Gao, and Jiangmiao Pang.

Hybrid Internal Model: Learning agile legged locomotion with simulated robot response. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 14084–
14100, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/3c6bd2021c10462c5164638d22f3d5d8-Paper-Conference.pdf)
[3c6bd2021c10462c5164638d22f3d5d8-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/3c6bd2021c10462c5164638d22f3d5d8-Paper-Conference.pdf)


[416] Romain Lopez, Jeffrey Regier, Michael B. Cole, Michael I. Jordan, and Nir Yosef. Deep

generative modeling for single-cell transcriptomics. _Nature_ _Methods_, 15(12):1053–1058,
November 2018. ISSN 1548-7105. doi: 10.1038/s41592-018-0229-2. [URL http://dx.doi.](http://dx.doi.org/10.1038/s41592-018-0229-2)
[org/10.1038/s41592-018-0229-2.](http://dx.doi.org/10.1038/s41592-018-0229-2)


[417] Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren

Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei
Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. _Nature_ _Biotechnology_, 40(1):121–130, August 2021.
ISSN 1546-1696. doi: 10.1038/s41587-021-01001-7. [URL http://dx.doi.org/10.1038/](http://dx.doi.org/10.1038/s41587-021-01001-7)
[s41587-021-01001-7.](http://dx.doi.org/10.1038/s41587-021-01001-7)


[418] Justin Lovelace, Christian Belardi, Srivatsa Kundurthy, Shriya Sudhakar, and Kilian Wein
berger. Prescriptive scaling laws for data constrained training. In Y. Artzi, G. Durrett,
Y. Tsvetkov, A. Kumar, and Y. Kim, editors, _Conference On Language Models_, volume 3,

pages 21327–21354, 2026. URL [https://proceedings.colm.cc/paper_files/paper/](https://proceedings.colm.cc/paper_files/paper/2026/file/d4e1c24ac41ff0b82ca1b171731f0b23-Paper-Conference.pdf)
[2026/file/d4e1c24ac41ff0b82ca1b171731f0b23-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2026/file/d4e1c24ac41ff0b82ca1b171731f0b23-Paper-Conference.pdf)


[419] Cheng Lu, Yuhao Zhou, Fan Bao, Jianfei Chen, Chongxuan Li, and Jun Zhu. DPM-Solver++:

Fast solver for guided sampling of diffusion probabilistic models. _Machine_ _Intelligence_
_Research_, 22(4):730–751, June 2025. ISSN 2731-5398. doi: 10.1007/s11633-025-1562-4.
[URL http://dx.doi.org/10.1007/s11633-025-1562-4.](http://dx.doi.org/10.1007/s11633-025-1562-4)


[420] Weyl Lu and Yubei Chen. _∇_ Mimic: Ultra-efficient humanoid control with differentiable

simulation. _arXiv preprint arXiv:2610.41654_, 2026. [URL https://arxiv.org/abs/2610.](https://arxiv.org/abs/2610.41654)
[41654.](https://arxiv.org/abs/2610.41654)


[421] Malte D. Luecken, M. Büttner, K. Chaichoompu, A. Danese, M. Interlandi, M. F. Mueller,

D. C. Strobl, L. Zappia, M. Dugas, M. Colomé-Tatché, and Fabian J. Theis. Benchmarking
atlas-level data integration in single-cell genomics. _Nature Methods_, 19(1):41–50, December
2021. ISSN 1548-7105. doi: 10.1038/s41592-021-01336-8. [URL http://dx.doi.org/10.](http://dx.doi.org/10.1038/s41592-021-01336-8)
[1038/s41592-021-01336-8.](http://dx.doi.org/10.1038/s41592-021-01336-8)


[422] Huakun Luo, Haixu Wu, Hang Zhou, Lanxiang Xing, Yichen Di, Jianmin Wang, and

Mingsheng Long. Transolver++: An accurate neural solver for PDEs on million-scale
geometries. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix
Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings_ _of_ _the_
_42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceedings_ _of_ _Ma-_
_chine_ _Learning_ _Research_, pages 41432–41449. PMLR, 13–19 Jul 2025. URL [https:](https://proceedings.mlr.press/v267/luo25o.html)
[//proceedings.mlr.press/v267/luo25o.html.](https://proceedings.mlr.press/v267/luo25o.html)


[423] Jiayi Luo, Jiayu Chen, Jiankun Wang, Cong Wang, Hanxin Zhu, Qingyun Sun, Chen Gao,

Zhibo Chen, and Jianxin Li. Attention sparsity is input-stable: Training-free sparse attention
for video generation via offline sparsity profiling and online QK co-clustering. In Tong Zhang,
Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix
Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceedings of the 43rd International_
_Conference on Machine Learning_, volume 306 of _Proceedings of Machine Learning Research_,
pages 82177–82195. PMLR, 06–11 Jul 2026. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v306/luo26a.html)
[v306/luo26a.html.](https://proceedings.mlr.press/v306/luo26a.html)


[424] Tianze Luo, Haotian Yuan, and Zhuang Liu. SoFlow: Solution flow models for one-step

generative modeling. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust,
editors, _International Conference on Learning Representations_, volume 2026, pages 101623–
101641, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/a654298de44ec95dec28aa37e8d0af51-Paper-Conference.pdf)
[a654298de44ec95dec28aa37e8d0af51-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/a654298de44ec95dec28aa37e8d0af51-Paper-Conference.pdf)


90

[425] Lei Lyu, Yunfei Li, Yu Luo, Fuchun Sun, Tao Kong, Jiafeng Xu, and Xiao Ma. Flow-based

policy for online reinforcement learning. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu,
P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Processing_
_Systems_, volume 38, Main Conference, pages 93967–93990. Curran Associates, Inc., 2025. doi:
10.52202/085713-3143. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/871a06b60cf087bbdb854ebfcdf5349a-Paper-Conference.pdf)
[2025/file/871a06b60cf087bbdb854ebfcdf5349a-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/871a06b60cf087bbdb854ebfcdf5349a-Paper-Conference.pdf)


[426] Wenhan Ma, Jianyu Wei, Liang Zhao, Hailin Zhang, Bangjun Xiao, Lei Li, Qibin Yang,

Bofei Gao, Yudong Wang, Rang Li, Jinhao Dong, Zhifang Sui, and Fuli Luo. MOPD: Multiteacher on-policy distillation for capability integration in LLM post-training. _arXiv preprint_
_arXiv:2606.30406_, 2026. [URL https://arxiv.org/abs/2606.30406.](https://arxiv.org/abs/2606.30406)


[427] Omayma Mahjoub, Sasha Abramowitz, Ruan John De Kock, Wiem Khlifi, Simon Verster Du

Toit, Jemma Daniel, Louay Ben Nessir, Louise Beyers, Juan Claude Formanek, Liam Clark, and
Arnu Pretorius. Sable: a performant, efficient and scalable sequence model for MARL. In Aarti
Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj,
Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_
_on_ _Machine_ _Learning_, volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages
42579–42614. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/v267/](https://proceedings.mlr.press/v267/mahjoub25a.html)
[mahjoub25a.html.](https://proceedings.mlr.press/v267/mahjoub25a.html)


[428] Bodhisattwa Prasad Majumder, Harshit Surana, Dhruv Agarwal, Bhavana Dalvi Mishra,

Abhijeetsingh Meena, Aryan Prakhar, Tirth Vora, Tushar Khot, Ashish Sabharwal,
and Peter Clark. DiscoveryBench: Towards data-driven discovery with large language models. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 4556–
4579, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/0d70af566e69f1dfb687791ecf955e28-Paper-Conference.pdf)
[0d70af566e69f1dfb687791ecf955e28-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/0d70af566e69f1dfb687791ecf955e28-Paper-Conference.pdf)


[429] Saswat Subhajyoti Mallick, Rahul Goel, Bernhard Kerbl, Markus Steinberger, Francisco Vi
cente Carrasco, and Fernando De La Torre. Taming 3DGS: High-quality radiance fields
with limited resources. In _SIGGRAPH Asia 2024 Conference Papers_, SA ’24, pages 1–11.
ACM, December 2024. doi: 10.1145/3680528.3687694. URL [http://dx.doi.org/10.](http://dx.doi.org/10.1145/3680528.3687694)
[1145/3680528.3687694.](http://dx.doi.org/10.1145/3680528.3687694)


[430] Qiuyang Mang, Wenhao Chai, Zhifei Li, Huanzhi Mao, Shang Zhou, Alexander Du, Hanchen

Li, Shu Liu, Edwin Chen, Yichuan Wang, Xieting Chu, Zerui Cheng, Yuan Xu, Tian Xia,
Zirui Wang, Tianneng Shi, Jianzhu Yao, Yilong Zhao, Qizheng Zhang, Charlie F. Ruan,
Zeyu Shen, Kaiyuan Liu, Zhaoyang Hong, Alex Gu, Ziyi Zhang, Runyuan He, Dong Xing,
Zerui Li, Zirong Zeng, Yige Jiang, Lufeng Cheng, Ziyi Zhao, Youran Sun, Suyang Zhong,
Junpeng Wang, Donglin Li, Wenyuan Huang, Jialiang Gu, Wesley Kai Zheng, Wangmeiyu
Zhang, Ruyi Ji, Xuechang Tu, Zihan Zheng, Zhaozi Wang, Zexing Chen, Jingbang Chen,
Jialu Zhang, Aleksandra Korolova, Peter Henderson, Pramod Viswanath, Vijay Ganesh,
Saining Xie, Zhuang Liu, Dawn Song, Sewon Min, Ion Stoica, Joseph E. Gonzalez, Jingbo
Shang, and Alvin Cheung. FrontierCS: Evolving challenges for evolving intelligence. In
Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans,
Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceedings_ _of_
_the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_
_Machine_ _Learning_ _Research_, pages 86255–86277. PMLR, 06–11 Jul 2026. URL [https:](https://proceedings.mlr.press/v306/mang26a.html)
[//proceedings.mlr.press/v306/mang26a.html.](https://proceedings.mlr.press/v306/mang26a.html)


[431] Michael S Matena and Colin Raffel. Merging models with Fisher-weighted averaging. In S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho,
and A. Oh, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 35, pages 17703–17716. Curran Associates, Inc., 2022. doi: 10.52202/
068431-1287. URL [https://proceedings.neurips.cc/paper_files/paper/2022/](https://proceedings.neurips.cc/paper_files/paper/2022/file/70c26937fbf3d4600b69a129031b66ec-Paper-Conference.pdf)
[file/70c26937fbf3d4600b69a129031b66ec-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2022/file/70c26937fbf3d4600b69a129031b66ec-Paper-Conference.pdf)


[432] Xiang Meng, Kayhan Behdin, Haoyue Wang, and Rahul Mazumder. ALPS: Improved optimiza
tion for highly sparse one-shot pruning for large language models. In A. Globerson, L. Mackey,
D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances in Neural Infor-_
_mation Processing Systems_, volume 37, pages 37594–37625. Curran Associates, Inc., 2024. doi:


91

10.52202/079017-1187. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/4241c27d3161c7a7064bfc1a6e539563-Paper-Conference.pdf)
[2024/file/4241c27d3161c7a7064bfc1a6e539563-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/4241c27d3161c7a7064bfc1a6e539563-Paper-Conference.pdf)


[433] Amir Ali Moinfar and Fabian J. Theis. Disentangling cellular heterogeneity into interpretable

biological factors through structured latent representations. _bioRxiv_, November 2024. doi:
10.1101/2024.11.06.622266. [URL http://dx.doi.org/10.1101/2024.11.06.622266.](http://dx.doi.org/10.1101/2024.11.06.622266)


[434] Aaron Mueller, Atticus Geiger, Sarah Wiegreffe, Dana Arad, Iván Arcuschin, Adam Belfki,

Yik Siu Chan, Jaden Fried Fiotto-Kaufman, Tal Haklay, Michael Hanna, Jing Huang, Rohan

Gupta, Yaniv Nikankin, Hadas Orgad, Nikhil Prakash, Anja Reusch, Aruna Sankaranarayanan,
Shun Shao, Alessandro Stolfo, Martin Tutek, Amir Zur, David Bau, and Yonatan Belinkov.
MIB: A mechanistic interpretability benchmark. In Aarti Singh, Maryam Fazel, Daniel Hsu,
Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu,
editors, _Proceedings of the 42nd International Conference on Machine Learning_, volume 267
of _Proceedings of Machine Learning Research_, pages 45069–45108. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/mueller25a.html.](https://proceedings.mlr.press/v267/mueller25a.html)


[435] Vivek Myers, Bill Zheng, Benjamin Eysenbach, and Sergey Levine. Offline goalconditioned reinforcement learning with quasimetric representations. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 19654–19679. Curran Associates, Inc., 2025. doi: 10.52202/
085713-0661. URL [https://proceedings.neurips.cc/paper_files/paper/2025/](https://proceedings.neurips.cc/paper_files/paper/2025/file/1c5956164472d6d8123d574aa75cd063-Paper-Conference.pdf)
[file/1c5956164472d6d8123d574aa75cd063-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/1c5956164472d6d8123d574aa75cd063-Paper-Conference.pdf)


[436] Anusha Nagabandi, Gregory Kahn, Ronald S. Fearing, and Sergey Levine. Neural network

dynamics for model-based deep reinforcement learning with model-free fine-tuning. In _2018_
_IEEE International Conference on Robotics and Automation (ICRA)_, pages 7559–7566. IEEE,
May 2018. doi: 10.1109/icra.2018.8463189. URL [http://dx.doi.org/10.1109/icra.](http://dx.doi.org/10.1109/icra.2018.8463189)
[2018.8463189.](http://dx.doi.org/10.1109/icra.2018.8463189)


[437] Peer Nagy, Sascha Frey, Silvia Sapora, Kang Li, Anisoara Calinescu, Stefan Zohren, and

Jakob Foerster. Generative AI for end-to-end limit order book modelling: A token-level
autoregressive generative model of message flow using a deep state space network. In _4th ACM_
_International Conference on AI in Finance_, ICAIF ’23, pages 91–99. ACM, November 2023.
doi: 10.1145/3604237.3626898. [URL http://dx.doi.org/10.1145/3604237.3626898.](http://dx.doi.org/10.1145/3604237.3626898)


[438] Peer Nagy, Sascha Yves Frey, Kang Li, Bidipta Sarkar, Svitlana Vyetrenko, Stefan Zohren,

Ani Calinescu, and Jakob Nicolaus Foerster. LOB-Bench: Benchmarking generative AI for
finance    - an application to limit order book data. In Aarti Singh, Maryam Fazel, Daniel
Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu,
editors, _Proceedings of the 42nd International Conference on Machine Learning_, volume 267
of _Proceedings of Machine Learning Research_, pages 45437–45460. PMLR, 13–19 Jul 2025.
[URL https://proceedings.mlr.press/v267/nagy25a.html.](https://proceedings.mlr.press/v267/nagy25a.html)


[439] Ashvin Nair, Abhishek Gupta, Murtaza Dalal, and Sergey Levine. AWAC: Accelerating online

reinforcement learning with offline datasets. _arXiv preprint arXiv:2006.09359_, 2020. URL
[https://arxiv.org/abs/2006.09359.](https://arxiv.org/abs/2006.09359)


[440] Franki Nguimatsia Tiofack, Théotime Le Hellard, Fabian Schramm, Nicolas Perrin-Gilbert,

and Justin Carpentier. Guided Flow Policy: Learning from high-value actions in offline
reinforcement learning. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and
A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages
30601–30625, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/](https://proceedings.iclr.cc/paper_files/paper/2026/file/33f131b806a93d376cf0ce1a456464bb-Paper-Conference.pdf)
[file/33f131b806a93d376cf0ce1a456464bb-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/33f131b806a93d376cf0ce1a456464bb-Paper-Conference.pdf)


[441] Eric Nguyen, Michael Poli, Marjan Faizi, Armin Thomas, Michael Wornow, Callum

Birch-Sykes, Stefano Massaroli, Aman Patel, Clayton Rabideau, Yoshua Bengio, Stefano Ermon, Christopher Ré, and Stephen Baccus. HyenaDNA: Long-range genomic
sequence modeling at single nucleotide resolution. In A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 36, pages 43177–43201. Curran Associates, Inc., 2023. doi:


92

10.52202/075280-1872. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/86ab6927ee4ae9bde4247793c46797c7-Paper-Conference.pdf)
[2023/file/86ab6927ee4ae9bde4247793c46797c7-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/86ab6927ee4ae9bde4247793c46797c7-Paper-Conference.pdf)


[442] Patrick Noble, Mathieu Rosenbaum, and Saad Souilmi. Bridging the reality gap in limit order

book simulation. _arXiv preprint arXiv:2603.24137_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2603.24137)
[2603.24137.](https://arxiv.org/abs/2603.24137)


[443] OpenAI, Sandhini Agarwal, Lama Ahmad, Jason Ai, Sam Altman, Andy Applebaum, Edwin

Arbus, Rahul K. Arora, Yu Bai, Bowen Baker, et al. gpt-oss-120b & gpt-oss-20b model card.
_arXiv preprint arXiv:2508.10925_, 2025. [URL https://arxiv.org/abs/2508.10925.](https://arxiv.org/abs/2508.10925)


[444] Anne Ouyang, Simon Guo, Simran Arora, Alex L Zhang, William Hu, Christopher Re, and

Azalia Mirhoseini. KernelBench: Can LLMs write efficient GPU kernels? In Aarti Singh,
Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri
Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine_
_Learning_, volume 267 of _Proceedings of Machine Learning Research_, pages 47356–47415.
PMLR, 13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/ouyang25a.html.](https://proceedings.mlr.press/v267/ouyang25a.html)


[445] Olga Ovcharenko, Florian Barkmann, Philip Toma, Imant Daunhawer, Julia E Vogt, Sebas
tian Schelter, and Valentina Boeva. scSSL-Bench: Benchmarking self-supervised learning for single-cell data. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon LacosteJulien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceed-_
_ings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceed-_
_ings_ _of_ _Machine_ _Learning_ _Research_, pages 47416–47442. PMLR, 13–19 Jul 2025. URL
[https://proceedings.mlr.press/v267/ovcharenko25a.html.](https://proceedings.mlr.press/v267/ovcharenko25a.html)


[446] Matteo Pagliardini, Amirkeivan Mohtashami, Francois Fleuret, and Martin Jaggi. Dense
Former: Enhancing information flow in transformers via depth weighted averaging. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 37, pages 136479–136508. Curran Associates, Inc., 2024. doi: 10.52202/
079017-4336. URL [https://proceedings.neurips.cc/paper_files/paper/2024/](https://proceedings.neurips.cc/paper_files/paper/2024/file/f67449c7ab72f441d3a713b046c6818c-Paper-Conference.pdf)
[file/f67449c7ab72f441d3a713b046c6818c-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/f67449c7ab72f441d3a713b046c6818c-Paper-Conference.pdf)


[447] Anusri Pampari, Anna Shcherbina, Evgeny Z. Kvon, Michael Kosicki, Surag Nair, Soumya

Kundu, Arwa S. Kathiria, Viviana I. Risca, Kristiina Kuningas, Kaur Alasoo, William James
Greenleaf, Len A. Pennacchio, and Anshul Kundaje. ChromBPNet: bias factorized, baseresolution deep learning models of chromatin accessibility reveal cis-regulatory sequence
syntax, transcription factor footprints and regulatory variants. _bioRxiv_, December 2024. doi:
10.1101/2024.12.25.630221. [URL http://dx.doi.org/10.1101/2024.12.25.630221.](http://dx.doi.org/10.1101/2024.12.25.630221)


[448] Seohong Park, Kevin Frans, Benjamin Eysenbach, and Sergey Levine. OGBench: Bench
marking offline goal-conditioned RL. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu,
editors, _International Conference on Learning Representations_, volume 2025, pages 94937–
94982, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/ecd92623ac899357312aaa8915853699-Paper-Conference.pdf)
[ecd92623ac899357312aaa8915853699-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/ecd92623ac899357312aaa8915853699-Paper-Conference.pdf)


[449] Seohong Park, Qiyang Li, and Sergey Levine. Flow Q-learning. In Aarti Singh, Maryam Fazel,

Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and
Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 48104–48127. PMLR,
13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/park25f.html.](https://proceedings.mlr.press/v267/park25f.html)


[450] Seohong Park, Deepinder Mann, and Sergey Levine. Dual goal representations. In
C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 153307–
153324, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/f8cd7eb180deb5c6ec876de2b442fa72-Paper-Conference.pdf)
[f8cd7eb180deb5c6ec876de2b442fa72-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/f8cd7eb180deb5c6ec876de2b442fa72-Paper-Conference.pdf)


[451] Seohong Park, Aditya Oberai, Pranav Atreya, and Sergey Levine. Transitive RL: Value

learning via divide and conquer. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto,


93

D. Yang, and A. Faust, editors, _International Conference on Learning Representations_, volume 2026, pages 3217–3235, 2026. [URL https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2026/file/066ac8a48e27c78aadcf934b580a0383-Paper-Conference.pdf)
[paper/2026/file/066ac8a48e27c78aadcf934b580a0383-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/066ac8a48e27c78aadcf934b580a0383-Paper-Conference.pdf)


[452] Sarvesh Patil, Mitsuhiko Nakamoto, Manan Agarwal, Shashwat Saxena, Jesse Zhang, Giri

Anantharaman, Cleah Winston, Chaoyi Pan, Douglas Chen, Nai-Chieh Huang, Zeynep
Temel, Oliver Kroemer, Sergey Levine, Abhishek Gupta, Hongkai Dai, Paarth Shah, and
Max Simchowitz. OGPO: Sample efficient full-finetuning of generative control policies.
In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceed-_
_ings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceed-_
_ings_ _of_ _Machine_ _Learning_ _Research_, pages 97448–97485. PMLR, 06–11 Jul 2026. URL
[https://proceedings.mlr.press/v306/patil26a.html.](https://proceedings.mlr.press/v306/patil26a.html)


[453] Bo Peng, Ruichong Zhang, Daniel Goldstein, Eric Alcaide, Xingjian Du, Haowen Hou, Jiaju

Lin, Jiaxing Liu, Janna Lu, William Merrill, Guangyu Song, Kaifeng Tan, Saiteja Utpala,
Nathan Wilce, Johan Wind, Tianyi Wu, Daniel Wuttke, and Christian Zhou-Zheng. RWKV7 “Goose” with expressive dynamic state evolution. In _Conference_ _On_ _Language_ _Models_,
volume 2, pages 6645–6699, 2025. [URL https://proceedings.colm.cc/paper_files/](https://proceedings.colm.cc/paper_files/paper/2025/file/9246aa822579d9b29a140ecdac36ad60-Paper-Conference.pdf)
[paper/2025/file/9246aa822579d9b29a140ecdac36ad60-Paper-Conference.pdf.](https://proceedings.colm.cc/paper_files/paper/2025/file/9246aa822579d9b29a140ecdac36ad60-Paper-Conference.pdf)


[454] Lerrel Pinto, Marcin Andrychowicz, Peter Welinder, Wojciech Zaremba, and Pieter Abbeel.

Asymmetric actor critic for image-based robot learning. In _Robotics:_ _Science and Systems_
_XIV_, RSS2018. Robotics: Science and Systems Foundation, June 2018. doi: 10.15607/rss.
2018.xiv.008. [URL http://dx.doi.org/10.15607/rss.2018.xiv.008.](http://dx.doi.org/10.15607/rss.2018.xiv.008)


[455] Krzysztof Pola´nski, Matthew D Young, Zhichao Miao, Kerstin B Meyer, Sarah A Teichmann,

and Jong-Eun Park. BBKNN: fast batch alignment of single cell transcriptomes. _Bioinformatics_,
36(3):964–965, August 2019. ISSN 1367-4811. doi: 10.1093/bioinformatics/btz625. URL
[http://dx.doi.org/10.1093/bioinformatics/btz625.](http://dx.doi.org/10.1093/bioinformatics/btz625)


[456] Lucas Prieto, Melih Barsbey, Pedro Mediano, and Tolga Birdal. Grokking at the
edge of numerical stability. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 81151–
81168, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/c9e6ac15e689e06139d7b39e1667b165-Paper-Conference.pdf)
[c9e6ac15e689e06139d7b39e1667b165-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/c9e6ac15e689e06139d7b39e1667b165-Paper-Conference.pdf)


[457] Krishna C Puvvada, Faisal Ladhak, Santiago Akle Serano, Cheng-Ping Hsieh, Shantanu

Acharya, Somshubra Majumdar, Fei Jia, Samuel Kriman, Simeng Sun, Dima Rekesh, and
Boris Ginsburg. SWAN: An efficient and scalable approach for long-context language modeling. In Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet Peng,
editors, _Proceedings_ _of_ _the_ _2025_ _Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_
_Processing_, pages 2424–2438, Suzhou, China, November 2025. Association for Computational Linguistics. ISBN 979-8-89176-332-6. doi: 10.18653/v1/2025.emnlp-main.123. URL
[https://aclanthology.org/2025.emnlp-main.123/.](https://aclanthology.org/2025.emnlp-main.123/)


[458] Charles R. Qi, Hao Su, Kaichun Mo, and Leonidas J. Guibas. PointNet: Deep learning on

point sets for 3D classification and segmentation. In _Proceedings of the IEEE Conference on_
_Computer Vision and Pattern Recognition (CVPR)_, July 2017.


[459] Shikai Qiu, Charlie Chen, Hoang Phan, Qi Lei, and Andrew Wilson. Hyperparameter transfer enables consistent gains of matrix-preconditioned optimizers across
scales. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi,
and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume
38, Main Conference, pages 130867–130911. Curran Associates, Inc., 2025. doi:
10.52202/085713-4360. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/bdcd9f6327db5877dee502cdec183159-Paper-Conference.pdf)
[2025/file/bdcd9f6327db5877dee502cdec183159-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/bdcd9f6327db5877dee502cdec183159-Paper-Conference.pdf)


[460] Zihan Qiu, Zekun Wang, Bo Zheng, Zeyu Huang, Kaiyue Wen, Songlin Yang, Rui

Men, Le Yu, Fei Huang, Suozhi Huang, Dayiheng Liu, Jingren Zhou, and Junyang


94

Lin. Gated attention for large language models: Non-linearity, sparsity, and attentionsink-free. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 100092–100118. Curran Associates, Inc., 2025. doi:
10.52202/085713-3345. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/904e89bb4e632e75fb47f093b620b257-Paper-Conference.pdf)
[2025/file/904e89bb4e632e75fb47f093b620b257-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/904e89bb4e632e75fb47f093b620b257-Paper-Conference.pdf)


[461] Zihan Qiu, Zekun Wang, Xiao Li, Yanpeng Li, Yang Xu, Yixuan Wang, Huaqing Zhang,

Rui Men, Bochao Mao, Chengruidong Zhang, Fan Zhou, Hao Luo, Haofeng Huang, Haoran
Lian, Haoyan Huang, Hongqing Chen, Jianwei Zhang, Jing Xu, Junjie Wang, Langshi Chen,
Liangyu Wang, Linlang Jiang, Man Yuan, Minmin Sun, Peng Jin, Siqi Zhang, Siyu Wang,
Xingzhang Ren, Yakai Wang, Yi Zhang, Yiming Dong, Yizhong Cao, Yubo Ma, Yunfei Mao,
Bo Zheng, and Dayiheng Liu. On the design of Qwen3.8-Next architecture: Evaluation,
efficiency, and training stability. _arXiv_ _preprint_ _arXiv:2608.30320_, 2026. URL [https:](https://arxiv.org/abs/2608.30320)
[//arxiv.org/abs/2608.30320.](https://arxiv.org/abs/2608.30320)


[462] Qwen Team. Qwen3-Next-80B-A3B-Instruct, 2025. [URL https://huggingface.co/Qwen/](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)

[Qwen3-Next-80B-A3B-Instruct.](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)


[463] David Raposo, Sam Ritter, Blake Richards, Timothy Lillicrap, Peter Conway Humphreys, and

Adam Santoro. Mixture-of-Depths: Dynamically allocating compute in transformer-based
language models. _arXiv preprint arXiv:2404.02258_, 2024. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2404.02258)
[2404.02258.](https://arxiv.org/abs/2404.02258)


[464] Tabish Rashid, Mikayel Samvelyan, Christian Schroeder, Gregory Farquhar, Jakob Foerster,

and Shimon Whiteson. QMIX: Monotonic value function factorisation for deep multi-agent
reinforcement learning. In Jennifer Dy and Andreas Krause, editors, _Proceedings_ _of_ _the_
_35th International Conference on Machine Learning_, volume 80 of _Proceedings of Machine_
_Learning Research_, pages 4295–4304. PMLR, 10–15 Jul 2018. [URL https://proceedings.](https://proceedings.mlr.press/v80/rashid18a.html)
[mlr.press/v80/rashid18a.html.](https://proceedings.mlr.press/v80/rashid18a.html)


[465] Allen Ren, Justin Lidard, Lars Ankile, Anthony Simeonov, Pulkit Agrawal, Anirudha

Majumdar, Benjamin Burchfiel, Hongkai Dai, and Max Simchowitz. Diffusion policy policy optimization. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 77288–
77329, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/c0749c39aaff9e9e4c91f7118bf21b1e-Paper-Conference.pdf)
[c0749c39aaff9e9e4c91f7118bf21b1e-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/c0749c39aaff9e9e4c91f7118bf21b1e-Paper-Conference.pdf)


[466] Liliang Ren, Congcong Chen, Haoran Xu, Young Jin Kim, Adam Atkinson, Zheng Zhan,

Jiankai Sun, Baolin Peng, Liyuan Liu, Shuohang Wang, Hao Cheng, Jianfeng Gao, Weizhu
Chen, and Yelong Shen. Decoder-hybrid-decoder architecture for efficient reasoning with
long generation. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 107646–107680. Curran Associates, Inc., 2025. doi:
10.52202/085713-3591. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/9aa51796f8bede2ea947d6b6e3087ab8-Paper-Conference.pdf)
[2025/file/9aa51796f8bede2ea947d6b6e3087ab8-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/9aa51796f8bede2ea947d6b6e3087ab8-Paper-Conference.pdf)


[467] Liliang Ren, Yang Liu, Yadong Lu, Yelong Shen, Chen Liang, and Weizhu Chen.

Samba: Simple hybrid state space models for efficient unlimited context language
modeling. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 53551–
53575, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/84a7fc24ed52e8eff514c33e8ac76ea3-Paper-Conference.pdf)
[84a7fc24ed52e8eff514c33e8ac76ea3-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/84a7fc24ed52e8eff514c33e8ac76ea3-Paper-Conference.pdf)


[468] Matthew E. Ritchie, Belinda Phipson, Di Wu, Yifang Hu, Charity W. Law, Wei Shi, and

Gordon K. Smyth. limma powers differential expression analyses for RNA-sequencing and
microarray studies. _Nucleic Acids Research_, 43(7):e47–e47, January 2015. ISSN 0305-1048.
doi: 10.1093/nar/gkv007. [URL http://dx.doi.org/10.1093/nar/gkv007.](http://dx.doi.org/10.1093/nar/gkv007)


[469] Yanay Rosen, Yusuf Roohani, Ayush Agrawal, Leon Samotorcan, Stephen R. Quake, and

Jure Leskovec. Universal Cell Embeddings: A foundation model for cell biology. _bioRxiv_,
November 2023. doi: 10.1101/2023.11.28.568918. URL [http://dx.doi.org/10.1101/](http://dx.doi.org/10.1101/2023.11.28.568918)
[2023.11.28.568918.](http://dx.doi.org/10.1101/2023.11.28.568918)


95

[470] Reuven Rubinstein. The cross-entropy method for combinatorial and continuous optimiza
tion. _Methodology And Computing In Applied Probability_, 1(2):127–190, September 1999.
ISSN 1573-7713. doi: 10.1023/a:1010091220143. [URL http://dx.doi.org/10.1023/a:](http://dx.doi.org/10.1023/a:1010091220143)
[1010091220143.](http://dx.doi.org/10.1023/a:1010091220143)


[471] Pedro Sandoval-Segura, Vasu Singla, Jonas Geiping, Micah Goldblum, Tom Goldstein, and

David Jacobs. Autoregressive perturbations for data poisoning. In S. Koyejo, S. Mohamed,
A. Agarwal, D. Belgrave, K. Cho, and A. Oh, editors, _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, volume 35, pages 27374–27386. Curran Associates, Inc., 2022. doi:
10.52202/068431-1985. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2022/file/af66ac99716a64476c07ae8b089d59f8-Paper-Conference.pdf)
[2022/file/af66ac99716a64476c07ae8b089d59f8-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2022/file/af66ac99716a64476c07ae8b089d59f8-Paper-Conference.pdf)


[472] Yair Schiff, Chia Hsiang Kao, Aaron Gokaslan, Tri Dao, Albert Gu, and Volodymyr Kuleshov.

Caduceus: Bi-directional equivariant long-range DNA sequence modeling. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and
Felix Berkenkamp, editors, _Proceedings_ _of_ _the_ _41st_ _International_ _Conference_ _on_ _Machine_
_Learning_, volume 235 of _Proceedings of Machine Learning Research_, pages 43632–43648.
PMLR, 21–27 Jul 2024. [URL https://proceedings.mlr.press/v235/schiff24a.html.](https://proceedings.mlr.press/v235/schiff24a.html)


[473] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal

policy optimization algorithms. _arXiv_ _preprint_ _arXiv:1707.06347_, 2017. URL [https://](https://arxiv.org/abs/1707.06347)
[arxiv.org/abs/1707.06347.](https://arxiv.org/abs/1707.06347)


[474] Arnav Shah, Junzhe Li, Parsa Idehpour, Adibvafa Fallahpour, Brandon Wang, Sukjun Hwang,

Bo Wang, Patrick D Hsu, Hani Goodarzi, and Albert Gu. dnaHNet: A scalable and hierarchical
foundation model for genomic sequence learning. In Tong Zhang, Miroslav Dudik, Martin
Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze
Dong, and Alberto Bietti, editors, _Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_
_Machine Learning_, volume 306 of _Proceedings of Machine Learning Research_, pages 109582–
109600. PMLR, 06–11 Jul 2026. [URL https://proceedings.mlr.press/v306/shah26b.](https://proceedings.mlr.press/v306/shah26b.html)
[html.](https://proceedings.mlr.press/v306/shah26b.html)


[475] Jay Shah, Ganesh Bikshandi, Ying Zhang, Vijay Thakkar, Pradeep Ramani, and

Tri Dao. FlashAttention-3: Fast and accurate attention with asynchrony and lowprecision. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_,
volume 37, pages 68658–68685. Curran Associates, Inc., 2024. doi: 10.52202/
079017-2193. URL [https://proceedings.neurips.cc/paper_files/paper/2024/](https://proceedings.neurips.cc/paper_files/paper/2024/file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf)
[file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf)


[476] Hao-Jun Michael Shi, Tsung-Hsien Lee, Shintaro Iwasaki, Jose Gallego-Posada, Zhijing Li,

Kaushik Rangadurai, Dheevatsa Mudigere, and Michael Rabbat. A distributed data-parallel
PyTorch implementation of the distributed Shampoo optimizer for training neural networks atscale. _arXiv preprint arXiv:2309.06497_, 2023. [URL https://arxiv.org/abs/2309.06497.](https://arxiv.org/abs/2309.06497)


[477] Youxu Shi, Yifan Sun, Dacheng Yin, Haomiao Tang, Guangting Wang, Fengyun Rao, Jing

Lyu, and Dong Liu. Interpolated Policy Distillation: A controllable continuum between
off-policy and on-policy distillation. _arXiv preprint arXiv:2609.37170_, 2026. [URL https:](https://arxiv.org/abs/2609.37170)
[//arxiv.org/abs/2609.37170.](https://arxiv.org/abs/2609.37170)


[478] Yunqi Shi, Ke Xue, Lei Song, and Chao Qian. Macro placement by wire-maskguided black-box optimization. In A. Oh, T. Naumann, A. Globerson, K. Saenko,
M. Hardt, and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Sys-_
_tems_, volume 36, pages 6825–6843. Curran Associates, Inc., 2023. doi: 10.52202/
075280-0299. URL [https://proceedings.neurips.cc/paper_files/paper/2023/](https://proceedings.neurips.cc/paper_files/paper/2023/file/15d6717f8bb33b3a74df26ce1eee0b9a-Paper-Conference.pdf)
[file/15d6717f8bb33b3a74df26ce1eee0b9a-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/15d6717f8bb33b3a74df26ce1eee0b9a-Paper-Conference.pdf)


[479] Mustafa Shukor, Dana Aubakirova, Francesco Capuano, Pepijn Kooijmans, Steven Palma,

Adil Zouitine, Michel Aractingi, Caroline Pascal, Martino Russi, Andres Marafioti, Simon
Alibert, Matthieu Cord, Thomas Wolf, and Remi Cadene. SmolVLA: A vision-language-action
model for affordable and efficient robotics. _arXiv preprint arXiv:2506.01844_, 2025. URL
[https://arxiv.org/abs/2506.01844.](https://arxiv.org/abs/2506.01844)


96

[480] Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhut
dinov. Dropout: A simple way to prevent neural networks from overfitting. _Journal_ _of_
_Machine_ _Learning_ _Research_, 15(56):1929–1958, 2014. URL [http://jmlr.org/papers/](http://jmlr.org/papers/v15/srivastava14a.html)
[v15/srivastava14a.html.](http://jmlr.org/papers/v15/srivastava14a.html)


[481] Tim Stuart, Andrew Butler, Paul Hoffman, Christoph Hafemeister, Efthymia Papalexi,

William M. Mauck, Yuhan Hao, Marlon Stoeckius, Peter Smibert, and Rahul Satija. Comprehensive integration of single-cell data. _Cell_, 177(7):1888–1902.e21, June 2019. ISSN
0092-8674. doi: 10.1016/j.cell.2019.05.031. [URL http://dx.doi.org/10.1016/j.cell.](http://dx.doi.org/10.1016/j.cell.2019.05.031)
[2019.05.031.](http://dx.doi.org/10.1016/j.cell.2019.05.031)


[482] Mingjie Sun, Zhuang Liu, Anna Bair, and Zico Kolter. A simple and effective pruning

approach for large language models. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki,
M. Khan, and Y. Sun, editors, _International Conference on Learning Representations_, volume 2024, pages 4942–4964, 2024. [URL https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2024/file/14c856c7a41297804de4c4890e846b25-Paper-Conference.pdf)
[paper/2024/file/14c856c7a41297804de4c4890e846b25-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/14c856c7a41297804de4c4890e846b25-Paper-Conference.pdf)


[483] Yihao Sun, Jiaji Zhang, Chengxing Jia, Haoxin Lin, Junyin Ye, and Yang Yu. Model-Bellman

inconsistency for model-based offline reinforcement learning. In Andreas Krause, Emma
Brunskill, Kyunghyun Cho, Barbara Engelhardt, Sivan Sabato, and Jonathan Scarlett, editors,
_Proceedings_ _of_ _the_ _40th_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 202 of
_Proceedings of Machine Learning Research_, pages 33177–33194. PMLR, 23–29 Jul 2023.
[URL https://proceedings.mlr.press/v202/sun23q.html.](https://proceedings.mlr.press/v202/sun23q.html)


[484] Yu Sun, Xinhao Li, Karan Dalal, Jiarui Xu, Arjun Vikram, Genghan Zhang, Yann Dubois,

Xinlei Chen, Xiaolong Wang, Sanmi Koyejo, Tatsunori Hashimoto, and Carlos Guestrin.
Learning to (Learn at test time): RNNs with expressive hidden states. In Aarti Singh, Maryam
Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff,
and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings of Machine Learning Research_, pages 57503–57522. PMLR, 13–19
Jul 2025. [URL https://proceedings.mlr.press/v267/sun25h.html.](https://proceedings.mlr.press/v267/sun25h.html)


[485] Yutao Sun, Li Dong, Yi Zhu, Shaohan Huang, Wenhui Wang, Shuming Ma, Quanlu

Zhang, Jianyong Wang, and Furu Wei. You only cache once: Decoder-decoder architectures for language models. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 37, pages 7339–7361. Curran Associates, Inc., 2024. doi:
10.52202/079017-0235. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/0df38cd13520747e1e64e5b123a78ef8-Paper-Conference.pdf)
[2024/file/0df38cd13520747e1e64e5b123a78ef8-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/0df38cd13520747e1e64e5b123a78ef8-Paper-Conference.pdf)


[486] Zechen Sun, Zhiwei Zhang, Fei Zhao, Juntao Li, Mu Chuan, Huayu Deng, Guojian Zhan,

Wenliang Chen, Yao Hu, and Min Zhang. D [3] -MOPD: Dynamic domain ScheDuling for
efficient multi-teacher distillation. _arXiv_ _preprint_ _arXiv:2608.24987_, 2026. URL [https:](https://arxiv.org/abs/2608.24987)
[//arxiv.org/abs/2608.24987.](https://arxiv.org/abs/2608.24987)


[487] Xiangru Tang, Yuliang Liu, Zefan Cai, Yanjun Shao, Junjie Lu, Yichi Zhang, Zexuan Deng,

Helan Hu, Kaikai An, Ruijun Huang, Shuzheng Si, Sheng Chen, Haozhe Zhao, Liang Chen,
Yan Wang, Tianyu Liu, Zhiwei Jiang, Baobao Chang, Yin Fang, Yujia Qin, Wangchunshu

Zhou, Yilun Zhao, Arman Cohan, and Mark Gerstein. ML-Bench: Evaluating large language
models and agents for machine learning tasks on repository-level code. _arXiv_ _preprint_
_arXiv:2311.09835_, 2023. [URL https://arxiv.org/abs/2311.09835.](https://arxiv.org/abs/2311.09835)


[488] Airin Akter Tania and Md Raihan Khan. Difficulty-calibrated interpolation paths for condi
tional flow matching. _arXiv preprint arXiv:2608.21286_, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2608.21286)
[abs/2608.21286.](https://arxiv.org/abs/2608.21286)


[489] Denis Tarasov and Robert K. Katzschmann. ReBRAC-v2: The return of the king. _arXiv_

_preprint arXiv:2608.01205_, 2026. [URL https://arxiv.org/abs/2608.01205.](https://arxiv.org/abs/2608.01205)


[490] Denis Tarasov, Vladislav Kurenkov, Alexander Nikulin, and Sergey Kolesnikov. Revis
iting the minimalist approach to offline reinforcement learning. In A. Oh, T. Naumann,
A. Globerson, K. Saenko, M. Hardt, and S. Levine, editors, _Advances in Neural Information_


97

_Processing_ _Systems_, volume 36, pages 11592–11620. Curran Associates, Inc., 2023. doi:
10.52202/075280-0511. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/26cce1e512793f2072fd27c391e04652-Paper-Conference.pdf)
[2023/file/26cce1e512793f2072fd27c391e04652-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/26cce1e512793f2072fd27c391e04652-Paper-Conference.pdf)


[491] Denis Tarasov, Alexander Nikulin, Dmitry Akimov, Vladislav Kurenkov, and
Sergey Kolesnikov. CORL: Research-oriented deep offline reinforcement learning library. In A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt,
and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 36, pages 30997–31020. Curran Associates, Inc., 2023. doi: 10.52202/
075280-1351. URL [https://proceedings.neurips.cc/paper_files/paper/2023/](https://proceedings.neurips.cc/paper_files/paper/2023/file/62d2cec62b7fd46dd35fa8f2d4aeb52d-Paper-Datasets_and_Benchmarks.pdf)
[file/62d2cec62b7fd46dd35fa8f2d4aeb52d-Paper-Datasets_and_Benchmarks.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/62d2cec62b7fd46dd35fa8f2d4aeb52d-Paper-Datasets_and_Benchmarks.pdf)


[492] Basile Terver, Randall Balestriero, Megi Dervishi, David Fan, Quentin Garrido, Tushar

Nagarajan, Koustuv Sinha, Wancong Zhang, Mike Rabbat, Yann LeCun, and Amir Bar. A
lightweight library for energy-based joint-embedding predictive architectures. _arXiv preprint_
_arXiv:2602.03604_, 2026. [URL https://arxiv.org/abs/2602.03604.](https://arxiv.org/abs/2602.03604)


[493] Basile Terver, Tsung-Yen Yang, Jean Ponce, Adrien Bardes, and Yann LeCun. What drives

success in physical planning with joint-embedding predictive world models? _Transactions_
_on Machine Learning Research_, 2026. ISSN 2835-8856. [URL https://openreview.net/](https://openreview.net/forum?id=cHZn5Gdh8e)
[forum?id=cHZn5Gdh8e.](https://openreview.net/forum?id=cHZn5Gdh8e)


[494] Christina V. Theodoris, Ling Xiao, Anant Chopra, Mark D. Chaffin, Zeina R. Al Sayed,

Matthew C. Hill, Helene Mantineo, Elizabeth M. Brydon, Zexian Zeng, X. Shirley Liu, and
Patrick T. Ellinor. Transfer learning enables predictions in network biology. _Nature_, 618
(7965):616–624, May 2023. ISSN 1476-4687. doi: 10.1038/s41586-023-06139-9. URL
[http://dx.doi.org/10.1038/s41586-023-06139-9.](http://dx.doi.org/10.1038/s41586-023-06139-9)


[495] Thinking Machines Lab. Inkling 2 Mini, 2026. URL [https://huggingface.co/](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
[thinkingmachines/Inkling-2-Mini.](https://huggingface.co/thinkingmachines/Inkling-2-Mini)


[496] Alexander Tong, Kilian Fatras, Nikolay Malkin, Guillaume Huguet, Yanlei Zhang, Jarrid

Rector-Brooks, Guy Wolf, and Yoshua Bengio. Improving and generalizing flow-based
generative models with minibatch optimal transport. _Transactions_ _on_ _Machine_ _Learning_
_Research_, 2024. ISSN 2835-8856. [URL https://openreview.net/forum?id=CD9Snc73AW.](https://openreview.net/forum?id=CD9Snc73AW)


[497] Vinh Tong, Trung-Dung Hoang, Anji Liu, Guy Van den Broeck, and Mathias Niepert. Learn
ing to discretize denoising diffusion ODEs. In Y. Yue, A. Garg, N. Peng, F. Sha, and
R. Yu, editors, _International Conference on Learning Representations_, volume 2025, pages
47244–47282, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/](https://proceedings.iclr.cc/paper_files/paper/2025/file/750046157471c56235a781f2eff6e226-Paper-Conference.pdf)
[file/750046157471c56235a781f2eff6e226-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/750046157471c56235a781f2eff6e226-Paper-Conference.pdf)


[498] Johannes von Oswald, Nino Scherrer, Seijin Kobayashi, Luca Versari, Songlin Yang, Max
imilian Schlegel, Kaitlin Maile, Yanick Schimpf, Oliver Sieberling, Alexander Meulemans,
Guillaume Lajoie, Rif A. Saurous, Charlotte Frenkel, Razvan Pascanu, Blaise Aguera y
Arcas, and Joao Sacramento. MesaNet: Sequence modeling by locally optimal test-time
training. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 26397–
26447, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/2c3d5a4eff20d24390a445762d61bfbb-Paper-Conference.pdf)
[2c3d5a4eff20d24390a445762d61bfbb-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/2c3d5a4eff20d24390a445762d61bfbb-Paper-Conference.pdf)


[499] Dustin Wang, Rui-Jie Zhu, Steven Abreu, Yong Shan, Taylor Kergan, Yuqi Pan, Yuhong

Chou, Zheng Li, Jibin Wu, Ge Zhang, Wenhao Huang, and Jason Eshraghian. A systematic
analysis of hybrid linear attention. _arXiv_ _preprint_ _arXiv:2507.06457_, 2025. URL [https:](https://arxiv.org/abs/2507.06457)
[//arxiv.org/abs/2507.06457.](https://arxiv.org/abs/2507.06457)


[500] Guan Wang, Changling Liu, Chenyu Wang, Cai Zhou, Yuhao Sun, Yifei Wu, Shuai Zhen, Luca

Scimeca, and Yasin Abbasi Yadkori. HRM-Text: Efficient pretraining beyond scaling. _arXiv_
_preprint arXiv:2605.20613_, 2026. [URL https://arxiv.org/abs/2605.20613.](https://arxiv.org/abs/2605.20613)


[501] Guangyi Wang, Yuren Cai, Lijiang Li, Wei Peng, and Song-Zhi Su. PFDiff: Training-free

acceleration of diffusion models combining past and future scores. In Y. Yue, A. Garg, N. Peng,


98

F. Sha, and R. Yu, editors, _International Conference on Learning Representations_, volume
2025, pages 73070–73102, 2025. URL [https://proceedings.iclr.cc/paper_files/](https://proceedings.iclr.cc/paper_files/paper/2025/file/b5b4d92374323c53c24bbbc8ee0e715c-Paper-Conference.pdf)
[paper/2025/file/b5b4d92374323c53c24bbbc8ee0e715c-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/b5b4d92374323c53c24bbbc8ee0e715c-Paper-Conference.pdf)


[502] Jianhao Wang, Zhizhou Ren, Terry Liu, Yang Yu, and Chongjie Zhang. QPLEX: Duplex

dueling multi-agent Q-learning. In _9th International Conference on Learning Representations,_
_ICLR_ _2021,_ _Virtual_ _Event,_ _Austria,_ _May_ _3-7,_ _2021_ . OpenReview.net, 2021. URL [https:](https://openreview.net/forum?id=Rcmk0xxIQV)
[//openreview.net/forum?id=Rcmk0xxIQV.](https://openreview.net/forum?id=Rcmk0xxIQV)


[503] Ke Wang, Nikolaos Dimitriadis, Guillermo Ortiz-Jimenez, François Fleuret, and Pascal

Frossard. Localizing task information for improved model merging and compression. In Ruslan
Salakhutdinov, Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett,
and Felix Berkenkamp, editors, _Proceedings of the 41st International Conference on Machine_
_Learning_, volume 235 of _Proceedings of Machine Learning Research_, pages 50268–50287.
PMLR, 21–27 Jul 2024. [URL https://proceedings.mlr.press/v235/wang24k.html.](https://proceedings.mlr.press/v235/wang24k.html)


[504] Tongzhou Wang, Antonio Torralba, Phillip Isola, and Amy Zhang. Optimal goal-reaching

reinforcement learning via quasimetric learning. In Andreas Krause, Emma Brunskill,
Kyunghyun Cho, Barbara Engelhardt, Sivan Sabato, and Jonathan Scarlett, editors, _Pro-_
_ceedings_ _of_ _the_ _40th_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 202 of _Pro-_
_ceedings of Machine Learning Research_, pages 36411–36430. PMLR, 23–29 Jul 2023. URL
[https://proceedings.mlr.press/v202/wang23al.html.](https://proceedings.mlr.press/v202/wang23al.html)


[505] Xi Wang and Laurence Aitchison. How to set AdamW’s weight decay as you scale
model and dataset size. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon LacosteJulien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceed-_
_ings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceed-_
_ings_ _of_ _Machine_ _Learning_ _Research_, pages 62222–62250. PMLR, 13–19 Jul 2025. URL
[https://proceedings.mlr.press/v267/wang25b.html.](https://proceedings.mlr.press/v267/wang25b.html)


[506] Xi Wang, Ziyang Cai, Zheng Zhan, Harry Dong, Ying Fan, Gustavo de Rosa, Tim Pearce, and

John Langford. Full-bandwidth transformer. _arXiv preprint arXiv:2608.08888_, 2026. URL
[https://arxiv.org/abs/2608.08888.](https://arxiv.org/abs/2608.08888)


[507] Yating Wang, Haoyi Zhu, Mingyu Liu, Jiange Yang, Hao-Shu Fang, and Tong He. VQ-VLA:

Improving vision-language-action models via scaling vector-quantized action tokenizers. In
_Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)_, pages
11089–11099, October 2025.


[508] Zhen Wang, Fan Bai, Zhongyan Luo, Jinyan Su, Kaiser Sun, Xinle Yu, Jieyuan Liu, Kun

Zhou, Claire Cardie, Mark Dredze, Zhiting Hu, and Eric P. Xing. FIRE-Bench: Evaluating AI
agents on the rediscovery of scientific insights. In Tong Zhang, Miroslav Dudik, Martin Jaggi,
Alekh Agarwal, Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong,
and Alberto Bietti, editors, _Proceedings of the 43rd International Conference on Machine_
_Learning_, volume 306 of _Proceedings of Machine Learning Research_, pages 124896–124929.
PMLR, 06–11 Jul 2026. [URL https://proceedings.mlr.press/v306/wang26d.html.](https://proceedings.mlr.press/v306/wang26d.html)


[509] Zixuan Wang, Xingyu Dang, Rui-Jie Zhu, Zixin Wen, Hengyu Fu, Wenhao Chai, and Jason D.

Lee. Learning what to remember: Test-time training via context distillation. _arXiv preprint_
_arXiv:2608.01672_, 2026. [URL https://arxiv.org/abs/2608.01672.](https://arxiv.org/abs/2608.01672)


[510] Hannah K. Wayment-Steele, Adedolapo Ojoawo, Renee Otten, Julia M. Apitz, Warintra

Pitsawong, Marc Hömberger, Sergey Ovchinnikov, Lucy Colwell, and Dorothee Kern. Predicting multiple conformations via sequence clustering and AlphaFold2. _Nature_, 625(7996):
832–839, November 2023. ISSN 1476-4687. doi: 10.1038/s41586-023-06832-9. URL
[http://dx.doi.org/10.1038/s41586-023-06832-9.](http://dx.doi.org/10.1038/s41586-023-06832-9)


[511] Yongxian Wei, Anke Tang, Li Shen, Zixuan Hu, Chun Yuan, and Xiaochun Cao. Modeling

multi-task model merging as adaptive projective gradient descent. In Aarti Singh, Maryam
Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff,
and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings of Machine Learning Research_, pages 66178–66193. PMLR, 13–19
Jul 2025. [URL https://proceedings.mlr.press/v267/wei25k.html.](https://proceedings.mlr.press/v267/wei25k.html)


99

[512] Joshua D. Welch, Velina Kozareva, Ashley Ferreira, Charles Vanderburg, Carly Martin, and

Evan Z. Macosko. Single-cell multi-omic integration compares and contrasts features of brain
cell identity. _Cell_, 177(7):1873–1887.e17, June 2019. ISSN 0092-8674. doi: 10.1016/j.cell.
2019.05.006. [URL http://dx.doi.org/10.1016/j.cell.2019.05.006.](http://dx.doi.org/10.1016/j.cell.2019.05.006)


[513] Hongzhi Wen, Wenzhuo Tang, Xinnan Dai, Jiayuan Ding, Wei Jin, Yuying Xie, and

Jiliang Tang. CellPLM: Pre-training of cell language model beyond single cells.
In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 5649–
5673, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/173bcdbd820edbe43284e0941109ada9-Paper-Conference.pdf)
[173bcdbd820edbe43284e0941109ada9-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/173bcdbd820edbe43284e0941109ada9-Paper-Conference.pdf)


[514] Rui Wen, Zhengyu Zhao, Zhuoran Liu, Michael Backes, Tianhao Wang, and Yang Zhang.

Is adversarial training really a silver bullet for mitigating data poisoning? In _The Eleventh_
_International Conference on Learning Representations, ICLR 2023, Kigali, Rwanda, May 1-5,_
_2023_ . OpenReview.net, 2023. [URL https://openreview.net/forum?id=zKvm1ETDOq.](https://openreview.net/forum?id=zKvm1ETDOq)


[515] Zhuofan Wen and Yang Feng. SpecBound: Adaptive bounded self-speculation with layer
wise confidence calibration. In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David
Jurgens, editors, _Findings of the Association for Computational Linguistics:_ _ACL 2026_, pages
16309–16321, San Diego, California, United States, July 2026. Association for Computational
Linguistics. ISBN 979-8-89176-395-1. doi: 10.18653/v1/2026.findings-acl.802. URL
[https://aclanthology.org/2026.findings-acl.802/.](https://aclanthology.org/2026.findings-acl.802/)


[516] Grady Williams, Paul Drews, Brian Goldfain, James M. Rehg, and Evangelos A. Theodorou.

Information-theoretic model predictive control: Theory and applications to autonomous driving.
_IEEE Transactions on Robotics_, 34(6):1603–1622, December 2018. ISSN 1941-0468. doi:
10.1109/tro.2018.2865891. [URL http://dx.doi.org/10.1109/tro.2018.2865891.](http://dx.doi.org/10.1109/tro.2018.2865891)


[517] Ronald J. Williams. Simple statistical gradient-following algorithms for connectionist rein
forcement learning. _Machine Learning_, 8(3-4):229–256, May 1992. ISSN 1573-0565. doi:
10.1007/bf00992696. [URL http://dx.doi.org/10.1007/bf00992696.](http://dx.doi.org/10.1007/bf00992696)


[518] Lennart Wittke and Vinicius Azevedo. Beyond random couplings: Contrastive noise alignment

in generative flows. _arXiv preprint arXiv:2609.18488_, 2026. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2609.18488)
[2609.18488.](https://arxiv.org/abs/2609.18488)


[519] Mitchell Wortsman, Gabriel Ilharco, Samir Ya Gadre, Rebecca Roelofs, Raphael Gontijo
Lopes, Ari S Morcos, Hongseok Namkoong, Ali Farhadi, Yair Carmon, Simon Kornblith, and
Ludwig Schmidt. Model soups: averaging weights of multiple fine-tuned models improves
accuracy without increasing inference time. In Kamalika Chaudhuri, Stefanie Jegelka, Le Song,
Csaba Szepesvari, Gang Niu, and Sivan Sabato, editors, _Proceedings of the 39th International_
_Conference on Machine Learning_, volume 162 of _Proceedings of Machine Learning Research_,
pages 23965–23998. PMLR, 17–23 Jul 2022. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v162/wortsman22a.html)
[v162/wortsman22a.html.](https://proceedings.mlr.press/v162/wortsman22a.html)


[520] Haixu Wu, Huakun Luo, Haowen Wang, Jianmin Wang, and Mingsheng Long. Transolver: A

fast transformer solver for PDEs on general geometries. In Ruslan Salakhutdinov, Zico Kolter,
Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp,
editors, _Proceedings of the 41st International Conference on Machine Learning_, volume 235
of _Proceedings of Machine Learning Research_, pages 53681–53705. PMLR, 21–27 Jul 2024.
[URL https://proceedings.mlr.press/v235/wu24r.html.](https://proceedings.mlr.press/v235/wu24r.html)


[521] Haocheng Xi, Shuo Yang, Yilong Zhao, Chenfeng Xu, Muyang Li, Xiuyu Li, Yujun Lin, Han

Cai, Jintao Zhang, Dacheng Li, Jianfei Chen, Ion Stoica, Kurt Keutzer, and Song Han. Sparse
Video-Gen: Accelerating video diffusion transformers with spatial-temporal sparsity. In Aarti
Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj,
Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_
_on_ _Machine_ _Learning_, volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages
68208–68224. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/v267/](https://proceedings.mlr.press/v267/xi25c.html)
[xi25c.html.](https://proceedings.mlr.press/v267/xi25c.html)


100

[522] Heming Xia, Yongqi Li, Jun Zhang, Cunxiao Du, and Wenjie Li. SWIFT: On-the-fly self
speculative decoding for LLM inference acceleration. In Y. Yue, A. Garg, N. Peng, F. Sha,
and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025,
pages 86383–86406, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2025/file/d74d002a9154b4cc433a234feb27c5f4-Paper-Conference.pdf)
[2025/file/d74d002a9154b4cc433a234feb27c5f4-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/d74d002a9154b4cc433a234feb27c5f4-Paper-Conference.pdf)


[523] Lei Xiong, Kang Tian, Yuzhe Li, Weixi Ning, Xin Gao, and Qiangfeng Cliff Zhang. Online

single-cell data integration through projecting heterogeneous datasets into a common cellembedding space. _Nature_ _Communications_, 13(1), October 2022. ISSN 2041-1723. doi:
10.1038/s41467-022-33758-z. [URL http://dx.doi.org/10.1038/s41467-022-33758-z.](http://dx.doi.org/10.1038/s41467-022-33758-z)


[524] Tianze Xu, Yanzhao Zheng, Zhentao Zhang, Yuanqiang Yu, Chao Ma, Jihuai Zhu, Lelun

Wu, Lyumanshan Ye, Pengfei Liu, Baohua Dong, Hangcheng Zhu, Ruohui Huang, and Gang
Yu. MOPD-Router: Rethinking teacher routing in multi-teacher on-policy distillation. _arXiv_

_preprint arXiv:2609.30837_, 2026. [URL https://arxiv.org/abs/2609.30837.](https://arxiv.org/abs/2609.30837)


[525] Wenda Xu, Rujun Han, Zifeng Wang, Long Le, Dhruv Madeka, Lei Li, William Wang, Rishabh

Agarwal, Chen-Yu Lee, and Tomas Pfister. Speculative Knowledge Distillation: Bridging
the teacher-student gap through interleaved sampling. In Y. Yue, A. Garg, N. Peng, F. Sha,
and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025,
pages 64616–64646, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2025/file/a2747a3844ca1e4667fbff3f558eb39b-Paper-Conference.pdf)
[2025/file/a2747a3844ca1e4667fbff3f558eb39b-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/a2747a3844ca1e4667fbff3f558eb39b-Paper-Conference.pdf)


[526] Zhiwei Xu, Zhiyu Ni, Yixin Wang, and Wei Hu. Let me grok for you: Accelerating grokking

via embedding transfer from a weaker model. In Y. Yue, A. Garg, N. Peng, F. Sha, and
R. Yu, editors, _International Conference on Learning Representations_, volume 2025, pages
100828–100856, 2025. [URL https://proceedings.iclr.cc/paper_files/paper/2025/](https://proceedings.iclr.cc/paper_files/paper/2025/file/fa5ddd6bac0d665c72969d79221b680a-Paper-Conference.pdf)
[file/fa5ddd6bac0d665c72969d79221b680a-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/fa5ddd6bac0d665c72969d79221b680a-Paper-Conference.pdf)


[527] Zhiwei Xu, Shihao Wu, Hanseul Cho, Wei Hu, and Yixin Wang. Data-constrained language

model pretraining: Improved regularization and scaling laws. _arXiv preprint arXiv:2606.06888_,
2026. [URL https://arxiv.org/abs/2606.06888.](https://arxiv.org/abs/2606.06888)


[528] Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, and Mohit Bansal. TIESMerging: Resolving interference when merging models. In A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine, editors, _Advances_ _in_ _Neural_ _Information_ _Pro-_
_cessing_ _Systems_, volume 36, pages 7093–7115. Curran Associates, Inc., 2023. doi:
10.52202/075280-0310. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf)
[2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf)


[529] Mouadh Yagoubi, David Danan, Milad Leyli Abadi, Jocelyn Mazari, Jean-Patrick Brunet,

Abbas Kabalan, Fabien Casenave, Yuxin Ma, Giovanni Catalani, Jean Fesquet, Jacob Helwig,
Xuan Zhang, Haiyang Yu, Xavier Bertrand, Frédéric Tost, Michaël Bauerheim, Joseph Morlier,
and Shuiwang Ji. ML4CFD competition: Results and retrospective analysis. In _Advances in_
_Neural Information Processing Systems_, volume 38, pages 183969–184016. Neural Information Processing Systems Foundation, Inc. (NeurIPS), 2025. doi: 10.52202/085713-5532. URL
[http://dx.doi.org/10.52202/085713-5532.](http://dx.doi.org/10.52202/085713-5532)


[530] Enneng Yang, Zhenyi Wang, Li Shen, Shiwei Liu, Guibing Guo, Xingwei Wang,

and Dacheng Tao. AdaMerging: Adaptive model merging for multi-task learning.
In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 22743–
22763, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/62868cc2fc1eb5cdf321d05b4b88510c-Paper-Conference.pdf)
[62868cc2fc1eb5cdf321d05b4b88510c-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/62868cc2fc1eb5cdf321d05b4b88510c-Paper-Conference.pdf)


[531] Greg Yang, Dingli Yu, Chen Zhu, and Soufiane Hayou. Tensor Programs VI: Feature learning

in infinite depth neural networks. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan,
and Y. Sun, editors, _International Conference on Learning Representations_, volume 2024,
pages 55099–55150, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2024/file/f2ce452a4a7352feb7a9fb885267ff24-Paper-Conference.pdf)
[2024/file/f2ce452a4a7352feb7a9fb885267ff24-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/f2ce452a4a7352feb7a9fb885267ff24-Paper-Conference.pdf)


101

[532] Shuo Yang, Haocheng Xi, Yilong Zhao, Muyang Li, Jintao Zhang, Han Cai, Yujun Lin,

Xiuyu Li, Chenfeng Xu, Kelly Peng, Jianfei Chen, Song Han, Kurt Keutzer, and Ion Stoica. Sparse VideoGen2: Accelerate video generation with sparse attention via semanticaware permutation. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 96965–96991. Curran Associates, Inc., 2025. doi:
10.52202/085713-3243. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bd5148caced2d73cea7b6961a874a49-Paper-Conference.pdf)
[2025/file/8bd5148caced2d73cea7b6961a874a49-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bd5148caced2d73cea7b6961a874a49-Paper-Conference.pdf)


[533] Songlin Yang, Bailin Wang, Yikang Shen, Rameswar Panda, and Yoon Kim. Gated linear

attention transformers with hardware-efficient training. In Ruslan Salakhutdinov, Zico Kolter,
Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp,
editors, _Proceedings of the 41st International Conference on Machine Learning_, volume 235
of _Proceedings of Machine Learning Research_, pages 56501–56523. PMLR, 21–27 Jul 2024.
[URL https://proceedings.mlr.press/v235/yang24ab.html.](https://proceedings.mlr.press/v235/yang24ab.html)


[534] Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, and Yoon Kim. Parallelizing linear

transformers with the delta rule over sequence length. In A. Globerson, L. Mackey, D. Belgrave,
A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_
_Processing Systems_, volume 37, pages 115491–115522. Curran Associates, Inc., 2024. doi:
10.52202/079017-3668. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/d13a3eae72366e61dfdc7eea82eeb685-Paper-Conference.pdf)
[2024/file/d13a3eae72366e61dfdc7eea82eeb685-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/d13a3eae72366e61dfdc7eea82eeb685-Paper-Conference.pdf)


[535] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving
Mamba2 with delta rule. In Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2025, pages 29687–
29707, 2025. URL [https://proceedings.iclr.cc/paper_files/paper/2025/file/](https://proceedings.iclr.cc/paper_files/paper/2025/file/4904fad153f6434a7bcf04465d4be2cc-Paper-Conference.pdf)
[4904fad153f6434a7bcf04465d4be2cc-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2025/file/4904fad153f6434a7bcf04465d4be2cc-Paper-Conference.pdf)


[536] Yifan Yang, Kai Zhen, Bhavana Ganesh, Aram Galstyan, Goeric Huybrechts, Markus Müller,

Jonas M. Kübler, Rupak Vignesh Swaminathan, Athanasios Mouchtaris, Sravan Babu Bodapati,
Nathan Susanj, Zheng Zhang, Jack FitzGerald, and Abhishek Kumar. Wanda++: Pruning large
language models via regional gradients. In Wanxiang Che, Joyce Nabende, Ekaterina Shutova,
and Mohammad Taher Pilehvar, editors, _Findings_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics:_ _ACL 2025_, pages 4321–4333, Vienna, Austria, July 2025. Association for Computational Linguistics. ISBN 979-8-89176-256-5. doi: 10.18653/v1/2025.findings-acl.224. URL
[https://aclanthology.org/2025.findings-acl.224/.](https://aclanthology.org/2025.findings-acl.224/)


[537] Zherui Yang, Haiyang Xin, Tao Du, and Ligang Liu. Simple yet effective: Low-rank spatial

attention for neural operators. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal,
Sharon Li, Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti,
editors, _Proceedings of the 43rd International Conference on Machine Learning_, volume 306
of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 146425–146444. PMLR, 06–11 Jul
2026. [URL https://proceedings.mlr.press/v306/yang26cl.html.](https://proceedings.mlr.press/v306/yang26cl.html)


[538] Haotian Ye, Haowei Lin, Jingyi Tang, Yizhen Luo, Rahul Thapa, Caiyin Yang, Chang Su, Rui

Yang, Ruihua Liu, Rundao Li, Zeyu Li, Pengwei Sun, Chong Gao, Dachao Ding, Guangrong

He, Miaolei Zhang, Lina Sun, Wenyang Wang, Yuchen Zhong, Zhuohao Shen, Puheng Li,
Pan Lu, Bianxiao Cui, Di He, Jianzhu Ma, Junfeng Li, Hexi Baoyin, Yejin Choi, Stefano
Ermon, Xiaowen Chu, Tongyang Li, Yuzhi Xu, and James Zou. Structured scaling of AI
discovery across diverse scientific domains. _arXiv preprint arXiv:2604.19341_, 2026. URL
[https://arxiv.org/abs/2604.19341.](https://arxiv.org/abs/2604.19341)


[539] Zihao Ye, Lequn Chen, Ruihang Lai, Wuwei Lin, Yineng Zhang, Stephanie Wang, Tianqi

Chen, Baris Kasikci, Vinod Grover, Arvind Krishnamurthy, and Luis Ceze. FlashInfer:
Efficient and customizable attention engine for LLM inference serving. In M. Zaharia,
G. Joshi, and Y. Lin, editors, _Proceedings_ _of_ _Machine_ _Learning_ _and_ _Systems_, volume 7.
MLSys, 2025. [URL https://proceedings.mlsys.org/paper_files/paper/2025/file/](https://proceedings.mlsys.org/paper_files/paper/2025/file/dbf02b21d77409a2db30e56866a8ab3a-Paper-Conference.pdf)
[dbf02b21d77409a2db30e56866a8ab3a-Paper-Conference.pdf.](https://proceedings.mlsys.org/paper_files/paper/2025/file/dbf02b21d77409a2db30e56866a8ab3a-Paper-Conference.pdf)


[540] Zongxin Ye, Wenyu Li, Sidun Liu, Peng Qiao, and Yong Dou. AbsGS: Recovering fine details

in 3D Gaussian splatting. In _Proceedings_ _of_ _the_ _32nd_ _ACM_ _International_ _Conference_ _on_


102

_Multimedia_, MM ’24, pages 1053–1061. ACM, October 2024. doi: 10.1145/3664647.3681361.
[URL http://dx.doi.org/10.1145/3664647.3681361.](http://dx.doi.org/10.1145/3664647.3681361)


[541] Brent Yi, Hongsuk Choi, Himanshu Gaurav Singh, Xiaoyu Huang, Takara E. Truong, Carmelo

Sferrazza, Yi Ma, Rocky Duan, Pieter Abbeel, Guanya Shi, Karen Liu, and Angjoo Kanazawa.
Flow policy gradients for robot control. _arXiv_ _preprint_ _arXiv:2602.02481_, 2026. URL
[https://arxiv.org/abs/2602.02481.](https://arxiv.org/abs/2602.02481)


[542] Zeji Yi, Chaoyi Pan, Guanqi He, Guannan Qu, and Guanya Shi. CoVO-MPC: Theoretical

analysis of sampling-based MPC and optimal covariance design. In Alessandro Abate, Mark
Cannon, Kostas Margellos, and Antonis Papachristodoulou, editors, _Proceedings of the 6th_
_Annual Learning for Dynamics & Control Conference_, volume 242 of _Proceedings of Machine_
_Learning Research_, pages 1122–1135. PMLR, 15–17 Jul 2024. [URL https://proceedings.](https://proceedings.mlr.press/v242/yi24b.html)
[mlr.press/v242/yi24b.html.](https://proceedings.mlr.press/v242/yi24b.html)


[543] Tianwei Yin, Qiang Zhang, Richard Zhang, William T. Freeman, Fredo Durand, Eli Shechtman,

and Xun Huang. From slow bidirectional to fast autoregressive video diffusion models. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vision_ _and_ _Pattern_ _Recognition_
_(CVPR)_, pages 22963–22974, June 2025.


[544] Chao Yu, Akash Velu, Eugene Vinitsky, Jiaxuan Gao, Yu Wang, Alexandre
Bayen, and Yi Wu. The surprising effectiveness of PPO in cooperative multiagent games. In S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho,
and A. Oh, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 35, pages 24611–24624. Curran Associates, Inc., 2022. doi: 10.52202/
068431-1787. URL [https://proceedings.neurips.cc/paper_files/paper/2022/](https://proceedings.neurips.cc/paper_files/paper/2022/file/9c1535a02f0ce079433344e14d910597-Paper-Datasets_and_Benchmarks.pdf)
[file/9c1535a02f0ce079433344e14d910597-Paper-Datasets_and_Benchmarks.pdf.](https://proceedings.neurips.cc/paper_files/paper/2022/file/9c1535a02f0ce079433344e14d910597-Paper-Datasets_and_Benchmarks.pdf)


[545] Da Yu, Huishuai Zhang, Wei Chen, Jian Yin, and Tie-Yan Liu. Availability attacks create

shortcuts. In _Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery_
_and Data Mining_, KDD ’22, pages 2367–2376. ACM, August 2022. doi: 10.1145/3534678.
3539241. [URL http://dx.doi.org/10.1145/3534678.3539241.](http://dx.doi.org/10.1145/3534678.3539241)


[546] Le Yu, Bowen Yu, Haiyang Yu, Fei Huang, and Yongbin Li. Language models are Super

Mario: Absorbing abilities from homologous models as a free lunch. In Ruslan Salakhutdinov,
Zico Kolter, Katherine Heller, Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix
Berkenkamp, editors, _Proceedings of the 41st International Conference on Machine Learning_,
volume 235 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 57755–57775. PMLR,
21–27 Jul 2024. [URL https://proceedings.mlr.press/v235/yu24p.html.](https://proceedings.mlr.press/v235/yu24p.html)


[547] Sungduk Yu, Walter Hannah, Liran Peng, Jerry Lin, Mohamed Aziz Bhouri, Ritwik Gupta,

Björn Lütjens, Justus C. Will, Gunnar Behrens, Julius Busecke, Nora Loose, Charles Stern,
Tom Beucler, Bryce Harrop, Benjamin Hillman, Andrea Jenney, Savannah L. Ferretti, Nana
Liu, Animashree Anandkumar, Noah Brenowitz, Veronika Eyring, Nicholas Geneva, Pierre
Gentine, Stephan Mandt, Jaideep Pathak, Akshay Subramaniam, Carl Vondrick, Rose Yu,
Laure Zanna, Tian Zheng, Ryan Abernathey, Fiaz Ahmed, David Bader, Pierre Baldi, Elizabeth
Barnes, Christopher Bretherton, Peter Caldwell, Wayne Chuang, Yilun Han, Yu Huang, Fernando Iglesias-Suarez, Sanket Jantre, Karthik Kashinath, Marat Khairoutdinov, Thorsten Kurth,
Nicholas Lutsko, Po-Lun Ma, Griffin Mooers, J. David Neelin, David Randall, Sara Shamekh,
Mark Taylor, Nathan Urban, Janni Yuval, Guang Zhang, and Mike Pritchard. ClimSim: A large
multi-scale dataset for hybrid physics-ML climate emulation. In A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine, editors, _Advances in Neural Information Processing_
_Systems_, volume 36, pages 22070–22084. Curran Associates, Inc., 2023. doi: 10.52202/
075280-0968. URL [https://proceedings.neurips.cc/paper_files/paper/2023/](https://proceedings.neurips.cc/paper_files/paper/2023/file/45fbcc01349292f5e059a0b8b02c8c3f-Paper-Datasets_and_Benchmarks.pdf)
[file/45fbcc01349292f5e059a0b8b02c8c3f-Paper-Datasets_and_Benchmarks.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/45fbcc01349292f5e059a0b8b02c8c3f-Paper-Datasets_and_Benchmarks.pdf)


[548] Mingqi Yuan, Tao Yu, Haolin Song, Bo Li, Xin Jin, Hua Chen, and Wenjun Zeng. PvP: Data
efficient humanoid robot learning with proprioceptive-privileged contrastive representations.
In _Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition_
_(CVPR)_, pages 42375–42385, June 2026.


103

[549] Xiangchi Yuan, Dachuan Shi, Chunhui Zhang, Zheyuan Liu, Shenglong Yao, Soroush

Vosoughi, and Wenke Lee. Behavior knowledge merge in reinforced agentic models. In
Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David Jurgens, editors, _Proceedings of_
_the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1:_ _Long_
_Papers)_, pages 33007–33028, San Diego, California, United States, July 2026. Association for
Computational Linguistics. ISBN 979-8-89176-390-6. doi: 10.18653/v1/2026.acl-long.1524.
[URL https://aclanthology.org/2026.acl-long.1524/.](https://aclanthology.org/2026.acl-long.1524/)


[550] Jintao Zhang, Haofeng Huang, Pengle Zhang, Jia Wei, Jun Zhu, and Jianfei Chen. SageAtten
tion2: Efficient attention with thorough outlier smoothing and per-thread INT4 quantization.
In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan
Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Con-_
_ference on Machine Learning_, volume 267 of _Proceedings of Machine Learning Research_,
pages 75097–75119. PMLR, 13–19 Jul 2025. URL [https://proceedings.mlr.press/](https://proceedings.mlr.press/v267/zhang25ae.html)
[v267/zhang25ae.html.](https://proceedings.mlr.press/v267/zhang25ae.html)


[551] Jintao Zhang, Chendong Xiang, Haofeng Huang, Jia Wei, Haocheng Xi, Jun Zhu, and

Jianfei Chen. SpargeAttention: Accurate and training-free sparse attention accelerating
any model inference. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien,
Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings_
_of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceed-_
_ings_ _of_ _Machine_ _Learning_ _Research_, pages 76397–76413. PMLR, 13–19 Jul 2025. URL
[https://proceedings.mlr.press/v267/zhang25ch.html.](https://proceedings.mlr.press/v267/zhang25ch.html)


[552] Jun Zhang, Jue Wang, Huan Li, Lidan Shou, Ke Chen, Gang Chen, and Sharad Mehrotra. Draft

& verify: Lossless large language model acceleration via self-speculative decoding. In LunWei Ku, Andre Martins, and Vivek Srikumar, editors, _Proceedings of the 62nd Annual Meeting_
_of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 11263–
11282, Bangkok, Thailand, August 2024. Association for Computational Linguistics. doi:
10.18653/v1/2024.acl-long.607. [URL https://aclanthology.org/2024.acl-long.607/.](https://aclanthology.org/2024.acl-long.607/)


[553] Qinsheng Zhang and Yongxin Chen. Fast sampling of diffusion models with exponential

integrator. In _The Eleventh International Conference on Learning Representations, ICLR 2023,_
_Kigali, Rwanda, May 1-5, 2023_ . OpenReview.net, 2023. [URL https://openreview.net/](https://openreview.net/forum?id=Loek7hfb46P)
[forum?id=Loek7hfb46P.](https://openreview.net/forum?id=Loek7hfb46P)


[554] Tonghe Zhang, Chao Yu, Sichang Su, and Yu Wang. ReinFlow: Fine-tuning flow matching

policy with online reinforcement learning. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances in Neural Information Processing Systems_,
volume 38, Main Conference, pages 106282–106319. Curran Associates, Inc., 2025. doi:
10.52202/085713-3547. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/98d6f928497d9eaad9f320fb2db3040d-Paper-Conference.pdf)
[2025/file/98d6f928497d9eaad9f320fb2db3040d-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/98d6f928497d9eaad9f320fb2db3040d-Paper-Conference.pdf)


[555] Yingtao Zhang, Haoli Bai, Haokun Lin, Jialin Zhao, Lu Hou, and Carlo Vittorio Can
nistraci. Plug-and-Play: An efficient post-training pruning method for large language
models. In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors, _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 50490–
50508, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/db6ccc979860d7a233ecaf588bb23512-Paper-Conference.pdf)
[db6ccc979860d7a233ecaf588bb23512-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/db6ccc979860d7a233ecaf588bb23512-Paper-Conference.pdf)


[556] Yixian Zhang, Shu-ang Yu, Tonghe Zhang, Mo Guang, Haojia Hui, Kaiwen Long,

Yu Wang, Chao Yu, and Wenbo Ding. SAC Flow: Sample-efficient reinforcement
learning of flow-based policies via velocity-reparameterized sequential modeling. In
C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 121983–
122016, 2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/file/](https://proceedings.iclr.cc/paper_files/paper/2026/file/c66a3f3d3317da8d4b9c1579e2bc97d5-Paper-Conference.pdf)
[c66a3f3d3317da8d4b9c1579e2bc97d5-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2026/file/c66a3f3d3317da8d4b9c1579e2bc97d5-Paper-Conference.pdf)


[557] Yu Zhang, Songlin Yang, Ruijie Zhu, Yue Zhang, Leyang Cui, Yiqiao Wang, Bolun Wang,

Freda Shi, Bailin Wang, Wei Bi, Peng Zhou, and Guohong Fu. Gated slot attention
for efficient linear-time sequence modeling. In A. Globerson, L. Mackey, D. Belgrave,
A. Fan, U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances_ _in_ _Neural_ _Information_


104

_Processing Systems_, volume 37, pages 116870–116898. Curran Associates, Inc., 2024. doi:
10.52202/079017-3710. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2024/file/d3f39e51f5f634fb16cc3e658f8512b9-Paper-Conference.pdf)
[2024/file/d3f39e51f5f634fb16cc3e658f8512b9-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2024/file/d3f39e51f5f634fb16cc3e658f8512b9-Paper-Conference.pdf)


[558] Zheng Zhang, Wenbo Hu, Yixing Lao, Tong He, and Hengshuang Zhao. Pixel-GS: Density

control with pixel-aware gradient for 3D Gaussian splatting. In Aleš Leonardis, Elisa Ricci,
Stefan Roth, Olga Russakovsky, Torsten Sattler, and Gül Varol, editors, _Computer Vision –_
_ECCV 2024_, pages 326–342, Cham, 2025. Springer Nature Switzerland. ISBN 978-3-03172655-2.


[559] Bowen Zhao, Kailu Song, Dong-Qing Wei, Yi Xiong, and Jun Ding. scCobra allows con
trastive cell embedding learning with domain adaptation for single cell data integration and
harmonization. _Communications_ _Biology_, 8(1), February 2025. ISSN 2399-3642. doi:
10.1038/s42003-025-07692-x. [URL http://dx.doi.org/10.1038/s42003-025-07692-x.](http://dx.doi.org/10.1038/s42003-025-07692-x)


[560] Jian Zhao, Xunhan Hu, Mingyu Yang, Wengang Zhou, Jiangcheng Zhu, and Houqiang

Li. CTDS: Centralized teacher with decentralized student for multiagent reinforcement
learning. _IEEE Transactions on Games_, 16(1):140–150, March 2024. ISSN 2475-1510. doi:
10.1109/tg.2022.3232390. [URL http://dx.doi.org/10.1109/tg.2022.3232390.](http://dx.doi.org/10.1109/tg.2022.3232390)


[561] Pengxiang Zhao, Hanyu Hu, Ping Li, Yi Zheng, Zhefeng Wang, and Xiaoming Yuan.

FISTAPruner: Layer-wise post-training pruning for large language models. In Christos
Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet Peng, editors, _Pro-_
_ceedings_ _of_ _the_ _2025_ _Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Process-_
_ing_, pages 29469–29487, Suzhou, China, November 2025. Association for Computational
Linguistics. ISBN 979-8-89176-332-6. doi: 10.18653/v1/2025.emnlp-main.1498. URL
[https://aclanthology.org/2025.emnlp-main.1498/.](https://aclanthology.org/2025.emnlp-main.1498/)


[562] Siyan Zhao, Zhihui Xie, Mengchen Liu, Jing Huang, Guan Pang, Feiyu Chen, and Aditya

Grover. Self-Distilled Reasoner: On-policy self-distillation for large language models. In
Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li, Dale Schuurmans,
Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors, _Proceedings_ _of_
_the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_
_Machine Learning Research_, pages 162433–162448. PMLR, 06–11 Jul 2026. [URL https:](https://proceedings.mlr.press/v306/zhao26be.html)
[//proceedings.mlr.press/v306/zhao26be.html.](https://proceedings.mlr.press/v306/zhao26be.html)


[563] Tong Zhao, Mingkun Lei, Liangyu Yuan, Yanming Yang, Chenxi Song, Yang Wang, Beier

Zhu, and Chi Zhang. DyWeight: Dynamic gradient weighting for few-step diffusion sampling.
_arXiv preprint arXiv:2603.11607_, 2026. [URL https://arxiv.org/abs/2603.11607.](https://arxiv.org/abs/2603.11607)


[564] Tony Z. Zhao, Vikash Kumar, Sergey Levine, and Chelsea Finn. Learning fine-grained

bimanual manipulation with low-cost hardware. In _Robotics:_ _Science_ _and_ _Systems_ _XIX_,
RSS2023. Robotics: Science and Systems Foundation, July 2023. doi: 10.15607/rss.2023.xix.
016. [URL http://dx.doi.org/10.15607/rss.2023.xix.016.](http://dx.doi.org/10.15607/rss.2023.xix.016)


[565] Wenliang Zhao, Lujia Bai, Yongming Rao, Jie Zhou, and Jiwen Lu. UniPC: A unified

predictor-corrector framework for fast sampling of diffusion models. In A. Oh, T. Naumann,
A. Globerson, K. Saenko, M. Hardt, and S. Levine, editors, _Advances in Neural Information_
_Processing_ _Systems_, volume 36, pages 49842–49869. Curran Associates, Inc., 2023. doi:
10.52202/075280-2170. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2023/file/9c2aa1e456ea543997f6927295196381-Paper-Conference.pdf)
[2023/file/9c2aa1e456ea543997f6927295196381-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2023/file/9c2aa1e456ea543997f6927295196381-Paper-Conference.pdf)


[566] Maksim Zhdanov, Max Welling, and Jan-Willem Van De Meent. Erwin: A tree-based
hierarchical transformer for large-scale physical systems. In Aarti Singh, Maryam Fazel,
Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and
Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 78023–78040. PMLR,
13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/zhdanov25a.html.](https://proceedings.mlr.press/v267/zhdanov25a.html)


[567] Chujie Zheng, Shixuan Liu, Mingze Li, Xiong-Hui Chen, Bowen Yu, Chang Gao, Kai Dang,

Yuqiong Liu, Rui Men, An Yang, Jingren Zhou, and Junyang Lin. Group sequence policy

optimization. _arXiv preprint arXiv:2507.18071_, 2025. [URL https://arxiv.org/abs/2507.](https://arxiv.org/abs/2507.18071)
[18071.](https://arxiv.org/abs/2507.18071)


105

[568] Jiancheng Zhong, Zhiwei Zou, Jie Qiu, and Shaokai Wang. ScFold: a GNN-based model

for efficient inverse folding of short-chain proteins via spatial reduction. _Briefings_ _in_
_Bioinformatics_, 26(2), March 2025. ISSN 1477-4054. doi: 10.1093/bib/bbaf156. URL
[http://dx.doi.org/10.1093/bib/bbaf156.](http://dx.doi.org/10.1093/bib/bbaf156)


[569] Yifan Zhong, Jakub Grudzien Kuba, Xidong Feng, Siyi Hu, Jiaming Ji, and Yaodong Yang.

Heterogeneous-agent reinforcement learning. _Journal of Machine Learning Research_, 25(32):
1–67, 2024. [URL http://jmlr.org/papers/v25/23-0488.html.](http://jmlr.org/papers/v25/23-0488.html)


[570] Enshen Zhou, Qi Su, Cheng Chi, Zhizheng Zhang, Zhongyuan Wang, Tiejun Huang, Lu Sheng,

and He Wang. Code-as-Monitor: Constraint-aware visual programming for reactive and
proactive robotic failure detection. In _Proceedings of the IEEE/CVF Conference on Computer_
_Vision and Pattern Recognition (CVPR)_, pages 6919–6929, June 2025.


[571] Hang Zhou, Yuezhou Ma, Haixu Wu, Haowen Wang, and Mingsheng Long. Unisolver: PDE
conditional transformers towards universal neural PDE solvers. In Aarti Singh, Maryam Fazel,
Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and
Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine Learning_,
volume 267 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 79061–79088. PMLR,
13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/zhou25r.html.](https://proceedings.mlr.press/v267/zhou25r.html)


[572] Hongbi Zhou and Zhangkai Ni. Perceptual-GS: Scene-adaptive perceptual densification

for Gaussian splatting. In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien,
Felix Berkenkamp, Tegan Maharaj, Kiri Wagstaff, and Jerry Zhu, editors, _Proceedings_ _of_
_the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of _Proceedings_ _of_
_Machine_ _Learning_ _Research_, pages 79089–79114. PMLR, 13–19 Jul 2025. URL [https:](https://proceedings.mlr.press/v267/zhou25s.html)
[//proceedings.mlr.press/v267/zhou25s.html.](https://proceedings.mlr.press/v267/zhou25s.html)


[573] Hongyi Zhou, Weiran Liao, Xi Huang, Yucheng Tang, Fabian Otto, Xiaogang Jia, Xinkai

Jiang, Simon Hilber, Ge Li, Qian Wang, Ömer Ya˘gmurlu, Nils Blank, Moritz Reuss, and
Rudolf Lioutikov. BEAST: Efficient tokenization of B-splines encoded action sequences for
imitation learning. In D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, volume 38, Main Conference, pages 172934–172959. Curran Associates, Inc., 2025. doi:
10.52202/085713-5755. URL [https://proceedings.neurips.cc/paper_files/paper/](https://proceedings.neurips.cc/paper_files/paper/2025/file/fc75cfcec16170f2b54d00283c739928-Paper-Conference.pdf)
[2025/file/fc75cfcec16170f2b54d00283c739928-Paper-Conference.pdf.](https://proceedings.neurips.cc/paper_files/paper/2025/file/fc75cfcec16170f2b54d00283c739928-Paper-Conference.pdf)


[574] Linqi Zhou, Stefano Ermon, and Jiaming Song. Inductive moment matching. In Aarti Singh,

Maryam Fazel, Daniel Hsu, Simon Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj, Kiri
Wagstaff, and Jerry Zhu, editors, _Proceedings of the 42nd International Conference on Machine_
_Learning_, volume 267 of _Proceedings of Machine Learning Research_, pages 78651–78686.
PMLR, 13–19 Jul 2025. [URL https://proceedings.mlr.press/v267/zhou25c.html.](https://proceedings.mlr.press/v267/zhou25c.html)


[575] Xinyu Zhou, Simin Fan, Martin Jaggi, and Jie Fu. NeuralGrok: Accelerate grokking by neural

gradient transformation. _arXiv preprint arXiv:2504.17243_, 2025. [URL https://arxiv.org/](https://arxiv.org/abs/2504.17243)
[abs/2504.17243.](https://arxiv.org/abs/2504.17243)


[576] Xuanyi Zhou, Qiuyang Mang, Shuo Yang, Haocheng Xi, Jintao Zhang, Huanzhi Mao, Joseph E.

Gonzalez, Kurt Keutzer, Ion Stoica, and Alvin Cheung. SVG-EAR: Parameter-free linear
compensation for sparse video generation via error-aware routing. In Paolo Favaro, Zuzana
Kukelova, Atsuto Maki, Anna Rohrbach, Konrad Schindler, and Federico Tombari, editors,
_Computer Vision – ECCV 2026_, pages 167–185, Cham, 2026. Springer Nature Switzerland.
ISBN 978-3-032-37359-5.


[577] Zhanchao Zhou, Tianyi Wu, Zhiyun Jiang, Fares Obeid, and Zhenzhong Lan. Value residual

learning. In Wanxiang Che, Joyce Nabende, Ekaterina Shutova, and Mohammad Taher Pilehvar,
editors, _Proceedings of the 63rd Annual Meeting of the Association for Computational Linguis-_
_tics (Volume 1:_ _Long Papers)_, pages 28341–28356, Vienna, Austria, July 2025. Association for
Computational Linguistics. ISBN 979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.1375.
[URL https://aclanthology.org/2025.acl-long.1375/.](https://aclanthology.org/2025.acl-long.1375/)


106

[578] Zhenyu Zhou, Defang Chen, Can Wang, and Chun Chen. Fast ODE-based sampling for

diffusion models in around 5 steps. In _Proceedings of the IEEE/CVF Conference on Computer_
_Vision and Pattern Recognition (CVPR)_, pages 7777–7786, June 2024.


[579] Zhihan Zhou, Yanrong Ji, Weijian Li, Pratik Dutta, Ramana Davuluri, and Han Liu.

DNABERT-2: Efficient foundation model and benchmark for multi-species genomes.
In B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun, editors,
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2024, pages 41642–
41665, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/2024/file/](https://proceedings.iclr.cc/paper_files/paper/2024/file/b633e7052970b8f5aa1a69164d99e9e8-Paper-Conference.pdf)
[b633e7052970b8f5aa1a69164d99e9e8-Paper-Conference.pdf.](https://proceedings.iclr.cc/paper_files/paper/2024/file/b633e7052970b8f5aa1a69164d99e9e8-Paper-Conference.pdf)


[580] Hongzhou Zhu, Min Zhao, Guande He, Hang Su, Chongxuan Li, and Jun Zhu. Causal

Forcing: Autoregressive diffusion distillation done right for high-quality real-time interactive
video generation. In Tong Zhang, Miroslav Dudik, Martin Jaggi, Alekh Agarwal, Sharon Li,
Dale Schuurmans, Jerry Zhu, Felix Berkenkamp, Hanze Dong, and Alberto Bietti, editors,
_Proceedings_ _of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of
_Proceedings of Machine Learning Research_, pages 168030–168049. PMLR, 06–11 Jul 2026.
[URL https://proceedings.mlr.press/v306/zhu26bf.html.](https://proceedings.mlr.press/v306/zhu26bf.html)


[581] Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li, Haoran Que, Boyi Wei, Zixin

Wen, Fan Yin, He Xing, Lu Li, Jiajun Shi, Kaijing Ma, Shanda Li, Taylor Kergan, Andrew
Smith, Xingwei Qu, Mude Hui, Bohong Wu, Qiyang Min, Hongzhi Huang, Xun Zhou, Wei
Ye, Jiaheng Liu, Jian Yang, Yunfeng Shi, Chenghua Lin, Enduo Zhao, Tianle Cai, Ge Zhang,
Wenhao Huang, Yoshua Bengio, and Jason Eshraghian. Scaling latent reasoning via looped
language models. _arXiv preprint arXiv:2510.25741_, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2510.25741)
[2510.25741.](https://arxiv.org/abs/2510.25741)


[582] Max Zimmer, Christophe Roux, Moritz Wagner, Deborah Hendrych, and Sebastian

Pokutta. SparseSwaps: Tractable LLM pruning mask refinement at scale. _arXiv_ _preprint_
_arXiv:2512.10922_, 2025. [URL https://arxiv.org/abs/2512.10922.](https://arxiv.org/abs/2512.10922)


[583] Jingwei Zuo, Maksim Velikanov, Ilyas Chahed, Younes Belkada, Dhia Eddine Rhayem,

Guillaume Kunsch, Hakim Hacid, Hamza Yous, Brahim Farhat, Ibrahim Khadraoui, Mugariya
Farooq, Giulia Campesan, Ruxandra Cojocaru, Yasser Djilali, Shi Hu, Iheb Chaabane, Puneesh
Khanna, Mohamed El Amine Seddik, Ngoc Dung Huynh, Phuc Le Khac, Leen AlQadi, Billel
Mokeddem, Mohamed Chami, Abdalgader Abubaker, Mikhail Lubinets, Kacper Piskorski,
and Slim Frikha. Falcon-H1: A family of hybrid-head language models redefining efficiency
and performance. _arXiv preprint arXiv:2507.22448_, 2025. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2507.22448)
[2507.22448.](https://arxiv.org/abs/2507.22448)


107

