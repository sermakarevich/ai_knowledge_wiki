# |Task environment Neural Operators Workspace|Col2| |---|---|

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
