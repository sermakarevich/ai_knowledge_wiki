# the mean reward of the agents

the mean reward of the agents produced across 3 independent edits of target _B_ by editor _A_ . We calculate the evolved
editor’s mean advantage over the initial editor across the _m_
shared targets, ¯ _e_ ( _T_ ; _Ak, A_ 0):

- _B_ [[] _[A]_ []][�]

_e_ ¯( _T_ ; _Ak, A_ 0) = [1]

_m_

_m_

_i_ =1

_r_ ¯

_ti_

- _A_ [[] _[A][k]_ []]

- _−_ _r_ ¯

- _A_ [[] _[A]_ [0][]]

- [�]
_._

_ti_

**4. Results**

**4.1. Experimental setup**

We run our experiments on the following benchmarks: Polyglot (Aider, 2024), Terminal-Bench 2.0 (Merrill et al., 2026)
and ARC-AGI-3 (ARC Prize Foundation, 2025), specifically
the ARC-Interactive community corpus (ARC Interactive,
2026). Each benchmark is split into train and validation set
(Section A.7). Editors have access to the full trajectories and
per-task rewards of the train set. For validation set, editors
can only access each generation’s mean reward, not per-task
results or trajectories. We use this mean validation reward
for parent selection and report it throughout.

We compare five models as editors: the open-weight KimiK3 (Kimi Team et al., 2026), Kimi-K3.1-Pro (Kimi Team,
2026) and GLM-5.3-Flash (Z.ai, 2026; GLM-5-Team et al.,
2026), and Claude Sonnet 5.5 (Anthropic, 2026d) and
Claude Opus 5.5 (Anthropic, 2026b). As in Section 3, each
agent’s repository implements two roles: a _meta agent_ that
edits agent repositories, and a _task agent_ that solves benchmark tasks. Each open-weight model plays both roles in
its own runs. Claude Sonnet 5.5 and Opus 5.5 act only as
the meta agent, while GLM-5.3-Flash backs the task agent
for every agent Claude produces. This makes Claude runs
comparable with the GLM-5.3-Flash run. Further details
about the experimental setup are presented in Appendix A.

**4.2. All models improve, stronger ones stay ahead and**
**find better edits**

We first report results from _agent generation_, where agents
iteratively modify their harnesses to improve both task performance and editing ability. Figure B.2 in Section B.2
shows the generated agent trees. Here we examine the resulting gains in task performance. We find that all models are
capable of producing agents with higher held-out validation
reward compared to their initial agent _A_ 0 (Figure 3). When
the same model serves as both meta and task agent, models ranked as more capable by external evaluations achieve
higher initial and final rewards: on the normalised aggregate,
Kimi-K3.1-Pro starts and ends above Kimi-K3, which starts
and ends above GLM-5.3-Flash. With GLM-5.3-Flash fixed
as the task agent and only the editor differing, Opus 5.5
achieves the highest final reward, followed by Sonnet 5.5
and then GLM-5.3-Flash. Thus, among these three editors,
stronger models produce larger improvements when paired
with the same task-solving model. Prior work on harness
optimisation similarly finds that more capable versions of
the same model family achieve larger gains when improving
an agent’s harness (Ursekar et al., 2026). In our setting, the
editor is itself an agent whose harness changes with every
self-edit, so we extend this comparison from improving a
fixed target to self-modification, where the editor and the
target change together.

5

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

_Figure 3._ **All models improve task performance, with stronger models achieving higher scores and producing better edits.** Each

curve shows the best-so-far validation reward achieved up to each generation, including agents produced when measuring editor advantage
(Section 3.3). The Aggregate panel averages rewards across the three benchmarks after rescaling each benchmark to [0 _,_ 1] using the
minimum and maximum rewards observed across all agents and models. Generation counts are divided by each benchmark’s generation
limit: 20 for Polyglot and ARC-AGI-3, and 10 for Terminal-Bench.

_Figure 4._ **Evolved editors show limited gains in editing ability over the initial editors.** The multi-target editor swap compares the

initial editor _A_ 0 (blue) with an evolved editor _Ak_ (purple). Left of each dashed line, bars show the effects of edits by _A_ 0 and _Ak_ on
individual targets. Each bar extends from the target’s original mean reward (orange, the no-edit control) to its mean reward after editing,
so upward bars indicate improvements and downward bars indicate regressions. Right of each dashed line, the solid purple bar shows
_e_ ¯( _T_ ; _Ak, A_ 0) (Section 3.4), the difference in post-edit reward between _Ak_ and _A_ 0 averaged across targets; positive values favour the
evolved editor. All rewards are measured on validation tasks. Error bars show _±_ 1 standard error of the corresponding means or mean
differences.

![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

**4.3. Evolved editors do not consistently produce better**
**edits, but mostly use fewer tokens**

We next test whether the task-performance gains during
agent generation are accompanied by improved editing ability. From each run, we select the evolved agent _Ak_ with
the highest mean descendant reward and compare it with
the initial editor _A_ 0 using the _multi-target editor swap_ (Section 3.4). Both editors edit the same _m_ = 3 targets from the
run’s archive, with each editor making three independent
attempts to edit each target. We measure ¯ _e_ ( _T_ ; _Ak, A_ 0), the
evolved editor’s advantage over the initial editor in postedit reward, averaged across the shared targets. The mean

![](../images/source-p6-3.png)

![](../images/source-p6-4.png)

difference bars in Figure 4 show limited gains in editing
ability. Estimated editor advantages are positive in most
configurations, but vary across models and benchmarks and
are not uniformly distinguishable from zero. Both editors
tend to improve lower-reward targets, but can degrade the
reward of already strong targets. Thus, although agent generation explicitly incentivises improvements in both task
performance and editing ability, the gains in task performance are accompanied by only limited improvements in
editing ability across shared targets.

Qualitative inspection of evolved repositories reveals sensible changes to the editing workflow itself, including machin

6

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

_Figure 5._ **Evolved editors often generate fewer tokens per edit than the initial editor.** Each subplot compares the initial editor _A_ 0 with

the evolved editor _Ak_, named in purple, on the same targets as Figure 4. Left of each dashed line, faded bars show the mean number of
generated tokens per edit for each target. The solid bars on the right average these target means. Error bars show _±_ 1 standard error. Token
counts sum completion tokens across all model calls made during an edit, including reasoning tokens, and exclude prompt tokens.

![](../images/source-p7-1.png)

ery for analysing evaluation logs, maintaining editing guidelines, reconstructing repository lineage, identifying regressions across generations, validating code patches, spawning
separate reviewers and context management. We present examples of code modifications in Appendix D. Despite these
changes, the evolved editors do not consistently produce
better edits compared to initial editors. They do, however,
mostly generate fewer tokens per edit (Figure 5), suggesting that harness evolution can reduce token use without
consistently increasing the reward gains achieved by an edit.

The evolved machinery may streamline operations that the
initial editor can already discover and perform using its existing tools, reducing the work needed to analyse a repository
and implement a change without improving the choice of
intervention. Evolved editors may also benefit from lessons
encoded in their harnesses from earlier evaluations. However, this experience offers less additional value when the
targets are already accompanied with evaluation history and
themselves include reusable editing tools, such as log analysers, that both editors can inspect and use. Evaluation
on the validation set further limits the benefit of trainingtask-specific hints or memorised solutions, so accumulated
experience must transfer beyond those tasks to improve
measured edit quality.

**4.4. Revisiting the Hyperagents ablation**

Our finding of limited gains in editing ability contrasts with
the large benefit of editor evolution via harness modifications reported by Hyperagents (Zhang et al., 2026c). Hyperagents’ full method substantially outperforms an ablation that keeps the editor fixed at its initial implementation
(DGM-H w/o self-improve), a gap interpreted as evidence

![](../images/source-p7-2.png)

![](../images/source-p7-3.png)

![](../images/source-p7-4.png)

![](../images/source-p7-5.png)

_Figure 6._ **The benefit of editor evolution depends strongly on the**

**starting prompt.** Hyperagents (Zhang et al., 2026c) is compared
with an ablation that keeps the editor fixed at its initial implementation. The starting editor prompt is (a) the original Hyperagents
prompt, (b) the original with added location of evaluation logs,
or (c) a prompt that also explicitly states the self-improvement
objective. Lines show the median best-so-far joint score across five
runs; shading indicates 95% bootstrap confidence intervals for the
median. The joint score averages paper-review validation accuracy
and robotics walking fitness, following Figure 2 of Zhang et al..
Figure B.1 shows results for each benchmark separately.

of improved self-improvement ability (Zhang et al., 2026c,
Section 5.1). To investigate this contrast, we rerun the ablation on paper review and robotics reward design, with the
same base models, varying only the starting editor prompt
(Section A.8). With the original prompt, we reproduce a
large gap in favour of full Hyperagents (Figure 6a). However, adding the following sentence to the prompt

The path to previously generated
agents and their evaluation results
is {eval_path}.

substantially narrows the gap in median performance (Figure 6b). With a longer prompt that also explicitly states the

7

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

self-improvement objective, the two methods reach similar
median scores (Figure 6c; prompt in Section A.8). These
results show that the ablation gap is sensitive to the information made explicit in the starting prompt. They suggest
that directing the initial editor to existing evaluation history
recovers much of the benefit attributed to improvements
in the self-modification process, while a prompt that also
makes the objective explicit closes the remaining gap.

**5. Related work**

**Foundations of self-improvement** Schmidhuber (1987)
first discussed how multiple levels of meta-learning can be
collapsed into a self-referential system of symbolic genetic
algorithms. Self-referential weight matrices (Schmidhuber, 1993) then demonstrated a concrete neural instantiation of a self-improving mechanism, where a neural network may self-modify any of its own weights. This selfmodification capability alone is insufficient to enable recursive self-improvement without premature collapse. The
Gödel machine (Schmidhuber, 2003) approaches this by
producing proofs of rewrites that increase its expected utility. Alternatively, the success story algorithm (Schmidhuber et al., 1997) empirically undoes self-modifications that
haven’t been shown to accelerate reward. Fitness monotonic
execution (Kirsch & Schmidhuber, 2022) argued that selfmodification generates an ever-growing tree of solutions,
and the most minimal inductive bias is to run all solutions
by assigning compute based on their empirical reward.
