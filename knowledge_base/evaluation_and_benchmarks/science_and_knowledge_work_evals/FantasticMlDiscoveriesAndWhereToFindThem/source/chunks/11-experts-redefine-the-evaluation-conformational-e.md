# **Experts redefine the evaluation.** _Conformational ensembles:_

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
