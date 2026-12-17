# forward/backward skipping, runtime microbatch regrouping, native

forward/backward skipping, runtime microbatch regrouping, native shared-expert overlap, and a compact LM
head compressed 8-GPU actor replay (2 _._ 89M tokens) by **6.58** _×_ (118 _._ 1 _→_ 17 _._ 94 s) while cutting peak VRAM by
24 _._ 6 GiB/GPU (70 _._ 4 _→_ 45 _._ 8 GiB). In same-node colocated paired whole-step verification after merge 6 (128
multi-turn episodes, all evidence and parity checks passing), StackEvolve achieved **1.40** _×_ whole-step speedup
(4 _,_ 135 _._ 5 _→_ 2 _,_ 951 _._ 7 s), **1.53** _×_ non-environment speedup (3 _,_ 803 _._ 7 _→_ 2 _,_ 487 _._ 8 s), and **1.71** _×_ Megatron actor

speedup (3 _,_ 257 _._ 3 _→_ 1 _,_ 901 _._ 7 s; 18 _._ 8k _→_ 31 _._ 5k tok/s); the next four merges further trimmed VRAM and lifted
actor throughput to 33 _._ 1k tok/s (2 _,_ 928 _._ 2 s/step; recurring cross-stack lessons in Appendix A5).

**7.3** **Search Compute Economics and Fleet Payback**

Autonomous systems optimization only pays off if verified end-to-end speedups amortize the GPU compute

spent searching and benchmarking. Under the paired-benchmark accounting in Table 2 (Appendix A6), search

consumed **953.5 GPU-h** on `verl`, **409.1 GPU-h** on `vLLM`, and **97.8 GPU-h** on `Slime` ( **1,460.4 GPU-h** total,
alongside 478 _._ 5 mean GPU-hours avoided by Gate 1 static prechecks; Figure 9a). On the unified `Slime` harness,
queue-wall overhead above paired subsystem compute fell below 2% (99 _._ 3 vs. 97 _._ 8 GPU-h), and `verl` hit 4 _._ 04 _×_
learner speedup within _∼_ 298 GPU-h (proposal 54), with subsequent budget compounding rollout-stage gains

across MTP, selective MoE-FP8, and serving kernels.

To evaluate amortization independently of cluster size, every GPU-hour spent running an evolved stack at
speedup _S_ _>_ 1 avoids ( _S −_ 1) baseline GPU-hours, so search breaks even after _C_ break = _C_ search _/_ ( _S −_ 1) evolved
GPU-hours—or _D_ break( _N_ ) = _C_ search _/_ (24 _N_ ( _S −_ 1)) days on an _N_ -GPU fleet assuming identical per-GPU savings
(Figure 9b). On our primary **coding-agent RL** workload at the balanced paired whole-step speedup ( _S_ =2 _._ 32 _×_

per training step; 2 _._ 18 _×_ token-normalized), paired-benchmark search compute (953 _._ 5 GPU-h) breaks even
after **722 GPU-hours** of evolved training— **3.76 days on a single 8-GPU node** ( **2.37 days** at the 3 _._ 09 _×_ snapshot
speedup), or **0.47 days** on a 64-GPU cluster (and under one day on 64 GPUs at _S_ =2 _._ 32 _×_ even under the
broader queue-wall estimate in Appendix A6). On `vLLM` (409 _._ 1 GPU-h), warm steady-state _S_ =1 _._ 214 _×_ breaks
even after 1 _,_ 912 GPU-hours ( **9.96 days** on one 8-GPU node; **1.24 days** on 64 GPUs). An evolved training or
serving stack acts as _reusable infrastructure_ rather than a one-off job tune: once initial search breaks even,

verified stack optimizations transfer across runs and models at zero marginal search cost, as directly observed

when reusing the evolved `verl` stack unchanged on dense 9B coding RL and 200-step dense 9B math RL
( _S_ =1 _._ 65 _×_, saving 65 _._ 4 GPU-h per 8-GPU run).

50

20

10

5

2

1

0.5

0.2

0.1

**(b) Fleet Compute Payback Break-Even Curve**

|Col1|Col2|Col3|Col4|Col5|Coding RL brea|ak-even = 722 GPU-|-h|
|---|---|---|---|---|---|---|---|
||||||~~**Coding RL bre**~~<br>**• 1× 8-**<br>**• 8 nodes (**|~~** k-even = 722 GPU**~~<br>** GPU node: 3.76 day**<br>**  64 GPUs): 0.47 day**|~~**   h**~~<br>**   s**<br>**   s**|
|||||||||
|||||||||
|||||||||
|||||||||
||verl 262k RL · 95<br>verl 262k RL · 95<br>vLLM warm · 409<br>vLLM 5-suite geo|h (S=3.09× snapsho<br>  4h (S=2.32× paired; 3<br>  h (S=1.21×; 9.96 d @<br> mean · 409h (S=1.04|t; 2.37 d @ 8 GPUs)<br>    .76 d @ 8 GPUs)<br>    8 GPUs)<br>   1×; 6.51 d @ 64 GP|s)||||

8 16 32 64 128 256
**Fleet Size** _N_ **(GPUs,** log2 **Scale)**

1000

800

600

400

200

0

**(a) Paired Search Compute vs. Static Filtering Savings**

|Paired benchmark GPU-h (Table 2)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|~~**953.5**~~<br> <br>Gate-1 static precheck saved (mean est.)|
|||||||
|||||||
|||**409.1**|**409.1**|**409.1**|**409.1**|
|||~~**352**~~|~~**352**~~|||
||||||**77**<br>**97.8**<br>**50**|

**verl 262k RL**
**(297 proposals)**

**vLLM 8-GPU**
**(142 proposals)**

**Slime 262k RL**
**(32 proposals)**

Figure 9: **Paired search compute versus static filtering savings and fleet payback scaling.** (a) Completed

paired subsystem benchmark GPU-hours across all three stacks (Table 2; Appendix A6) alongside mean GPUhours saved by Gate 1 zero-GPU static prechecks. (b) Fleet break-even days _D_ break( _N_ ) = _C_ search _/_ (24 _N_ ( _S −_ 1))
across 8 to 256 GPUs.

17

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**8** **Related Work and Conclusion**

**8.1** **Related Work**

We position StackEvolve along three axes that distinguish autonomous infrastructure systems: _what is evaluated_,
_who controls the evaluator_, and _what updates during a run_ (Table 6).

Table 6: **Comparison of StackEvolve with autonomous code, kernel, and self-improving agent frameworks.**

**Framework** **Target Scale** **What Evolves** **Evaluator Control** **Drift / Rollback Guard** **Long-Horizon RL Eval**

FunSearch / AlphaEvolve [1, 7] Algorithms, isolated kernels Target functions Frozen deterministic Single-node deterministic Not applicable

ADRS / KernelAgent [2, 3] Systems algorithms, GPU kernels Target code / kernels Frozen benchmark Fixed harness Isolated / short-horizon

GLM Infra Agent [8] Serving Serving code Harness-gated Single-stack Serving only

EvoTrainer [9] RL training capability Policy + RL harness Co-evolved Task reward Capability-focused

DGM / Hyperagents [10, 11] Agent coding benchmarks Agent code / meta-loop Benchmark harness Archive selection Coding benchmarks

PACEvolve / ACE [12, 13] Context / search evolution Non-parametric memory Fixed benchmark Search regularization Short-horizon / non-RL

**StackEvolve (this work)** **Long-ctx RL + 8-GPU serving** **Target code + read-only context** **Frozen harness + isolated review** **AB/BA EB-** _t_ **+ Gate-4 rollback** **200-step 9B math + 35B coding**

**Autonomous** **Optimization** **of** **Code** **and** **AI** **Systems.** FunSearch [7], AlphaEvolve [1], ADRS [2], Ker
nelAgent [3], and GLM’s Infra Agent [8] demonstrate that LLM-guided search can accelerate algorithms,

isolated GPU kernels, and serving components under executable evaluators, while EvoTrainer [9] co-evolves RL

policies and harnesses to improve task capability. StackEvolve extends autonomous code search to sustained,

semantics-preserving efficiency evolution across live, untruncated long-context distributed RL training stacks

( `verl` [4], `Slime` ) and multi-GPU serving ( `vLLM` ), where external sandbox drift, colocated phase transitions,

and long-horizon RL convergence dominate.

**Autonomous Experimentation, Self-Improvement, and Memory.** AI Scientist-v2 [14], AIDE [15], Curie

[16], RSI-Master [17], AutoScientists [18], and EvoScientist [19] structure automated research via tree search,

controlled transitions, and multi-agent graphs, building on classical multi-fidelity screening [20–22] alongside

recent multi-fidelity LLM configuration search [23] and simulator-assisted exploration [24]. Self-modifying
agent lines—STOP [25], SICA [26], the Darwin Gödel Machine [10], Hyperagents [11], AIDE [2] [27], and
R [2] Flow [28]—allow agents to modify their own code or meta-procedures, while Reflexion, AWM, ACE,

ReasoningBank, PACEvolve, PACEvolve++, and RRSI adapt base models through non-parametric memory,

search regularization, or test-time advisor learning [12, 13, 29–33]. In StackEvolve, agent weights and the

verification kernel stay fixed within a run; only target code and read-only context evolve.

**Reliable** **Evaluation** **and** **Anti-Exploitation.** Methodological work in systems benchmarking [34], few
run RL evaluation [35], and adaptive data analysis [36] warns against noisy point estimates and repeated

holdout queries. More recently, PaperBench [37] and RSIGym [38] advance rubric-validated and permission
controlled agent evaluation environments, while PostTrainBench [39], BenchGuard [40], and Rollout Cards

[41] document evaluator exploitation and advocate provenance auditing. StackEvolve operationalizes these

principles in executable code through isolated agent worktrees, evidence-only review, fixed-denominator

AB/BA testing, and post-merge rollback.

**8.2** **Future Work**

Building on our 8-GPU deployments across three target stacks, two directions naturally extend StackEvolve.

First, applying the same frozen verification core to multi-node RL clusters, additional training and serving

engines, and broader model families will test how verification contracts scale across inter-node collectives

and heterogeneous hardware. Second, training specialized systems-optimization agents on verified evolution

trajectories alongside automated adapter synthesis can turn accumulated optimization experience into reusable

capability across future AI infrastructure.

**8.3** **Conclusion**

Can coding agents autonomously optimize real-world AI systems without chasing cluster noise or introducing

silent regressions? Our evidence across 471 proposals on three live 8-GPU stacks demonstrates that they

can—provided the loop treats every proposed patch as untrusted until proven under frozen contracts. When

shared infrastructure drifts across runs and dozens of patches win timing benchmarks while silently violating

numerical or service invariants, sustained progress depends less on prompting smarter code generators

18

StackEvolve: Autonomous Optimization of AI Systems Technical Report

than on building a disciplined, isolated measurement and verification substrate around them. By coupling

profile-guided, failure-aware multi-agent exploration with an isolated four-gate verification core, empirically

validating small-sample sequential statistics against real multi-block replays, turning every verified outcome

into read-only search context, and reporting each gain under its exact measurement protocol, StackEvolve

turns autonomous code search into a practical, reusable systems-engineering framework across distributed RL

training and multi-GPU serving.

**References**

[1] Alexander Novikov, Ngân Vu, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner,˜

Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail

See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej

Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery, 2025. URL `[https://](https://arxiv.org/abs/2506.13131)`
`arxiv` _._ `[org/abs/2506](https://arxiv.org/abs/2506.13131)` _._ `13131` . arXiv preprint arXiv:2506.13131.

[2] Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, Shubham Agarwal, Mert Cemri, Bowen Wang, Alexander

Krentsel, Tian Xia, Jongseok Park, Shuo Yang, Jeff Chen, Lakshya Agrawal, Ashwin Naren, Shulu Li,

Ruiying Ma, Aditya Desai, Jiarong Xing, Koushik Sen, Matei Zaharia, and Ion Stoica. Let the Barbarians In:
How AI Can Accelerate Systems Performance Research, 2025. URL `https://arxiv` _._ `[org/abs/2512](https://arxiv.org/abs/2512.14806)` _._ `14806` .

arXiv preprint arXiv:2512.14806.

[3] Kaiming Cheng, Laura Wang, Jack Khuu, Mark Saroufim, Wenyuan Chi, Jiannan Wang, and Joe Isaac
