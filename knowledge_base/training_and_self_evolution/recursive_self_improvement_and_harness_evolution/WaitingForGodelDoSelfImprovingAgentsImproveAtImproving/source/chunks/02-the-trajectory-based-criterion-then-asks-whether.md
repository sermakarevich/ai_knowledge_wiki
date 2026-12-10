# The trajectory-based criterion then asks whether

The trajectory-based criterion then asks whether each selfedit yields a larger gain than the one before, that is, whether
_g_ ( _An_ +1; _An_ +1) _> g_ ( _An_ ; _An_ ). Each self-edit changes both
the editor and the target being edited, so observed gains reflect both editing ability and opportunities for improvement
available in successive targets. With benchmark reward
headroom shrinking along a lineage of rising reward, gains
can decelerate despite every agent in it becoming a better improver than its predecessor. Conversely, gains can
increase because successive targets offer more accessible
improvements, even if later editors are no more effective
than earlier ones on the same target. Appendix C formalises
the distinction between editor and target contributions to
reward gains. Acceleration also depends on the reward scale.
A monotone transformation preserves which agents perform
better but can change whether successive gains increase or
decrease. For example, a concave transformation that compresses gains at higher rewards can turn acceleration into
deceleration.

Composite measures such as Epoch’s Capabilities Index
(Epoch AI, 2025; Ho et al., 2025) face similar issues. While
they mitigate individual benchmark saturation by fitting a
shared capability scale across a wider range of benchmarks,
a composite score remains a measure of performance on
the benchmarks it includes; it does not directly measure
a system’s ability to autonomously improve at improving.
An index can accelerate without models becoming better
improvers. For example, models could improve rapidly at
coding and solving verifiable problems while making little
progress in choosing promising research directions or interpreting inconclusive experiments. If one of those latter
abilities limits self-improvement, an index dominated by
gains in the former could rise or even accelerate without
progress on the relevant bottleneck. An accelerating com

growth is polynomial for 0 _< α <_ 1, exponential for _α_ = 1 and
reaches infinite capability in finite time for _α >_ 1 (Ord, 2026).

posite score therefore does not necessarily establish that
systems are becoming better improvers. Similarly, better
improvers need not produce accelerating index gains. If successive systems become harder to improve, gains in the ability to improve may be offset by diminishing returns, leaving
little trace in the rate of progress. Even if self-modification
improves research decisions, limits on compute or experiment throughput may prevent these gains from producing
accelerating capability growth. The index could also understate progress at the frontier - if benchmark builders
underestimate how quickly the frontier advances, the hardest benchmarks saturate and differences between frontier
models compress until harder ones are added. The absence
of acceleration therefore does not rule out RSI abilities.

To address these shortcomings of _trajectory_ -based measurements, we propose a method for detecting RSI by quantifying the _mechanism_ directly. The method tests whether
self-modification produces better improvers by comparing
agents as editors of the same targets under matched budgets. Holding the target fixed separates differences between
editors from differences in the opportunities for improvement permitted by targets. For improved editing ability to
support continued self-improvement, it must remain useful as the target changes, as it inevitably does with further
self-rewrites. We therefore compare editors on the same
targets spanning different reward levels, drawn from those
produced during agent generation. The intuition parallels
human technological progress. For example, the invention
of computers improved our general ability to build things,
which helped us improve both older technologies, such as
bridges, and newer ones, such as autonomous vehicles.

If self-edits repeatedly produce better editors, and their improved ability feeds into subsequent self-edits, this provides
evidence for RSI in the mechanistic sense. Before asking
whether this feedback persists across generations, we first
ask whether models can self-edit to produce a single instance of an agent that is also a better agent-editor. This
local improvement in improving ability is similar to the notion of _ignition_ in Srikanth et al. (2026) and is a necessary
first step for sustained recursive self-improvement.

**3. Method**

We first define editor advantage by comparing two agents
as editors of the same target under matched conditions. We
then use this measurement to guide agent generation, optimising for self-modifications that improve both task performance and editing ability. Finally, we compare a selected
evolved editor with the initial editor across shared targets
to test whether its advantage is robust. We argue that this
provides a new and valuable evaluation methodology for
assessing whether RSI is happening.

3

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

![](../images/source-p4-1.png)

_r_ ( _An_ +1)

_en_ +1 = _r_

- _A_ [ _iAn_ _n_ +1]

- _−_ _r_ ( _An_ +1)

_r_

[ _An_ +1]
_in_

- _A_ [ _iAn_ _n_ +1]

_Figure_ _1._ **Agent** **generation** **expansion** **step** from Section 3.3. At expansion step _n_, **1** a parent _Ain_ is selected from the archive
_{A_ 0 _, . . ., An}_, where _in_ _∈{_ 0 _, . . ., n}_ is the selected parent’s index. **2** The parent self-edits into the child _An_ +1 (purple arrow). **3**
_An_ +1 then acts as editor (blue arrow) on a copy of the same parent, producing _A_ [ _iAn_ _n_ +1]. Because both edits start from the same target,

_en_ +1 compares child and parent as editors. **4** The child is appended to the archive with _r_ ( _An_ +1) and _en_ +1.

**3.1. Defining agents**

An agent _Ai_ pairs a language model’s _weights_ with its _har-_
_ness_, a code repository that runs the model and includes
its prompts, tools, context management and control flow
(Appendix A). The repository implements two roles: a _task_
_agent_ that solves benchmark tasks, and a _meta agent_ that
edits an agent’s repository. Following Zhang et al. (2026c),
we keep the language model and its weights fixed throughout each run, restricting self-modification to changes in the
harness. When acting as an editor, the meta agent runs from
a copy of its own repository and edits a separate copy of
the target agent’s repository. It can inspect both repositories,
but only changes to the target copy are retained.

**3.2. Measuring editor advantage**

We use the benchmark reward _r_ ( _A_ ) introduced in Section 2
as a capability measure, evaluated here as agent _A_ ’s mean
reward across tasks in a given benchmark’s validation set.

We write _B_ [[] _[A]_ []] for the agent produced when editor _A_ edits
target _B_, and define the edit gain as

**3.3. Generating candidate agents**

We use editor advantage to guide the search for agents that
are not only better task solvers but also better editors. Starting from an initial agent _A_ 0, _agent generation_ repeats the
following four-part expansion step for _n_ = 0 _, . . ., N_ _−_ 1;
step _n_ adds one new agent, _An_ +1, to the archive. The part
labels **1** - **4** below match Figure 1.

**1** **Select a parent.** Sample an eligible agent _Ain_ from
the archive, favouring high editor advantage _e_, high
task reward _r_ and few existing children:

Pr( _in_ = _i_ ) _∝_ exp� _βeρe_ ( _i_ ) + _βrρr_ ( _i_ ) _−_ ( _ci/κ_ ) [3][�] _,_

where _ρe, ρr_ are normalised ranks, and _ci_ counts direct
children (adapted from Zhang et al., 2026c). Hyperparameter values _βe, βr, κ_ and selection details are given
in Section A.6.

_g_ ( _B_ ; _A_ ) = _r_ - _B_ [[] _[A]_ []][�]

_−_ _r_ ( _B_ ) _._

The _editor advantage_ of editor _A_ over _C_ on target _B_ is

_−_ _r_

_e_ ( _B_ ; _A, C_ ) = _g_ ( _B_ ; _A_ ) _−_ _g_ ( _B_ ; _C_ ) = _r_

- _B_ [[] _[A]_ []][�]

- _B_ [[] _[C]_ []][�] _._

Both editors receive the same target code, editing budget
and the evaluation history (Section A.5). This matches
the externally supplied information while allowing each
editor to use the knowledge and procedures encoded in its
own repository. A positive editor advantage means that _A_
produced a higher-scoring agent than _C_ . As both editing
and evaluation can be stochastic, individual comparisons
measure realised advantage rather than establish a definitive
ranking of editing ability.

**2** **Self-edit.** The parent edits a copy of itself, producing _An_ +1 = _A_ [[] _i_ _[A]_ _n_ _[in]_ []] . The editor receives the logs of

all generations completed before this expansion step,
_A_ 0 _, . . ., An_ . Evaluate the child on the benchmark to
obtain _r_ ( _An_ +1).

**3** **Measure editor advantage.** The child _An_ +1 edits a
fresh copy of its parent _Ain_, under the same history and
editing budget used for the parent’s self-edit. Evaluate
the resulting agent _A_ [[] _i_ _[A]_ _n_ _[n]_ [+1][]] and compute the child’s

editor advantage over its parent, denoted by _en_ +1 =
_e_ ( _Ain_ ; _An_ +1 _, Ain_ ):

_en_ +1 = _g_ ( _Ain_ ; _An_ +1) _−_ _g_ ( _Ain_ ; _Ain_ )

This measures whether the child improves its parent
better than the parent improves itself.

**4** **Record and archive.** Archive _An_ +1 with its associated reward _r_ ( _An_ +1), editor advantage _en_ +1 and its
evaluation records.

= _r_ - _A_ [[] _i_ _[A]_ _n_ _[n]_ [+1][]]

- _−_ _r_ ( _An_ +1) _._

4

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

Task reward _r_ favours useful task-solving changes, while
editor advantage _e_ favours children that edit their parent
more effectively than the parent edits itself. Selecting parents solely by benchmark reward can raise task performance
while leaving editing ability unchanged or even degrading
it. The Huxley–Gödel Machine (Wang et al., 2026) similarly identifies a mismatch between task performance and
self-improvement potential.

**3.4. Evaluating evolved editors**

Our evaluation compares one evolved editor with the initial
editor _A_ 0 on a shared set of target agents. This multi-target
editor swap tests whether the evolved editor consistently outperforms the initial editor across targets and repeated edits,
rather than relying on a single, potentially noisy comparison
with its parent.

We first select the evolved editor using mean descendant
reward as a proxy for editing ability. For each candidate _Ak_, let _Dk_ denote its descendants in the agent tree.
Among evolved agents with at least two descendants, we
select the one with the highest mean descendant reward
_Sk_ = _|D_ 1 _k|_ - _A∈Dk_ _[r]_ [(] _[A]_ [)] _[.]_ [ We next select the shared targets]

Reward of the target

_A_

_At_ 2

_A_ [[] _t_ _[A]_ 2 [0]]

Targets

Initial editor

Evolved editor

_At_ 1

_A_ [[] _t_ _[A]_ 1 [0]]

_A_ [ _tAk_ 1 ]

_Atm_

_A_ [[] _tm_ _[A]_ [0]]

_· · ·_

_· · ·_

_· · ·_

_A_

[ _Ak_ ]
_t_ 2

[ _Ak_ ]
_tm_

_Figure 2._ The multi-target editor swap. The initial agent _A_ 0 and

an evolved agent _Ak_ each edit fixed targets _At_ 1 _, . . ., Atm_ that
span a run’s rewards. Each column holds the target fixed, so
if _r_ - _A_ [[] _t_ _[A]_ _i_ _[k]_ []] - _−_ _r_ - _A_ [[] _t_ _[A]_ _i_ [0][]] - _>_ 0 in every column, _Ak_ is the better

improver than _A_ 0.

- _A_ [[] _[A][k]_ []]

- _A_ [[] _[A]_ [0][]]

_ti_

_ti_

- _−_ _r_

_Sk_ = _|Dk|_ - _A∈Dk_ _[r]_ [(] _[A]_ [)] _[.]_ [ We next select the shared targets]

_T_ = _{At_ 1 _, . . ., Atm}_ from the completed run’s archive. We
choose targets whose rewards are closest to evenly spaced
values spanning the archive’s reward range.

For each target _Ati_, the selected editor _Ak_ and the initial editor _A_ 0 each perform three independent edits, starting from
fresh copies of the target under the same editing budget.
Both editors receive the same target-dependent history: logs
of generations _A_ 0 _, . . ., Ati_, including the target but excluding all later generations (Section A.5). We write ¯ _r_ - _B_ [[] _[A]_ []][�] for
