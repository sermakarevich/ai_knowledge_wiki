# Table 2: Task scores out of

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
