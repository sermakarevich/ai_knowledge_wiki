# **Waiting for Gödel: Do Self-Improving Agents Improve at Improving?**

## **Waiting for Gödel: Do Self-Improving Agents Improve at Improving?**

**Anja Surina** [1 2] **Thomas Foster** [1] **Louis Kirsch** [1] **Edward Hughes** [1]

**Abstract**

Recursive self-improvement (RSI) is a feedback
loop in which improvements to a system also
make it better at producing further improvements.
As AI models contribute to the research and engineering behind their successors, measuring the
strength of this feedback becomes increasingly
important. Attempting to detect RSI by looking
for accelerating benchmark performance can be
misleading   - benchmark improvements do not
necessarily isolate changes in a system’s ability
to produce further improvements. We distinguish
two roles of a self-improving agent: the editor
making a modification and the target being modified. By comparing initial and self-modified
agents as editors of the same targets, we can
quantify a model’s capability to recursively selfimprove. We apply our evaluation method to the
self-modification of agent harnesses across five
models and three benchmarks. Our results show
that self-modification improves validation task
performance across all models, but evolved editors do not consistently produce better edits than
their initial counterparts, even with explicit selection for editor advantage. They do, however,
generate fewer tokens per edit. We revisit apparently conflicting evidence from prior work and
find that a simple prompt change substantially
narrows the reported advantage of evolved editors. By isolating changes in improving ability,
our methodology can inform efforts to understand
and steer recursive self-improvement.

**1. Introduction**

Frontier AI laboratories report that their models already play
a substantial role in developing the next generation of AI systems (Anthropic, 2026c; OpenAI, 2026; Cunningham et al.,
2026; Google DeepMind, 2026). These contributions raise a
central question: as AI systems become more capable, how

1Inherent Laboratories 2EPFL. Correspondence to: Anja Surina
<anja@inherentlaboratories.com>.

much better do they become at autonomously developing
the next generation (Schmidhuber, 1987; Kirsch, 2025)?
AI safety frameworks (Anthropic, 2026a; OpenAI, 2025;
Google DeepMind, 2025; METR, 2025; Bengio et al., 2026)
and emerging regulation (European Commission, 2025; California Government Operations Agency, 2026) depend on
measuring the strength of this feedback; yet, there is no
widely accepted protocol for its measurement. Existing
benchmarks measure capabilities relevant to this loop, including machine learning engineering (Chan et al., 2025),
language model post-training (Rank et al., 2026), researchlevel mathematics (Glazer et al., 2024), training-data design
(Meng et al., 2026) and autonomous AI R&D (Wijk et al.,
2025; Chen et al., 2026; RSI-Exam Team, 2026; Lupidi
et al., 2026). These evaluations determine whether agents
can improve a model or research method, but not what happens when models run the loop on themselves - _to_ _what_
_extend would a system left to modify itself become a better_
_improver?_

Self-improving agentic systems provide a setting for studying this question: an agent modifies itself, and the modified
agent carries out the next modification. The modifications
can target the model’s weights, through self-generated training data and training algorithms (Zelikman et al., 2022;
Huang et al., 2023; Gulcehre et al., 2023; Singh et al.,
2024; Yuan et al., 2024; Zweiger et al., 2025; Zhao et al.,
2025), or its harness, the code that runs the model, including
its prompts, tools and control flow (Zelikman et al., 2024;
Zhang et al., 2026a;b;c). These methods are evaluated by
whether the loop raises reward on some pre-specified distribution of tasks. Rising reward shows that the agent has
become better at the benchmark tasks, but not necessarily
that it has become a better improver.

The _mechanism_ underlying RSI is recursive feedback in
which self-improvements improve the system’s ability to
produce further improvements. Accelerating benchmark
performance may appear to indicate this feedback, but it is
neither necessary nor sufficient evidence of it. Shrinking
headroom can hide better improvers, while changes in the
opportunities for improvement or axis rescaling can produce
acceleration without them. Composite capability indices
(Epoch AI, 2025; Artificial Analysis, 2026) face related
interpretive limitations (Section 2).

1

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

Reliably measuring RSI is highly consequential for AI
safety. A system whose self-modifications already produce
better improvers may show flat or decelerating benchmark
rewards, so the mechanism for RSI could be in place, and
in deployment, before trajectory-based indicators register
it. _Ceteris_ _paribus_, we would rather identify (and make
safe) RSI in controlled lab settings, before it takes hold “in
the wild”. Thus, it is imperative to develop more sophisticated methodologies to quantify the degree to which a
self-modifying system is capable of RSI.

The central measurement problem is that each self-edit
changes both the agent making the next edit and the target
it will edit. Changes in successive self-edit gains therefore
reflect both changes in the agent’s ability to improve a target
and changes in the opportunities for improvement which
that target permits. We propose a method that separates
these effects, and so measures the _mechanism_ underlying
RSI directly: we compare agents as improvers of the same
target agents under matched budgets. We define _editor ad-_
_vantage_ as the difference in the gains two editors achieve on
a fixed target. Both the editors and the targets we pick are
products of self-referential edits from a single starting point,
so we do not introduce any additional external factors.

Our aim is to identify robust instances of the recursive mechanism where self-modifications not only improve task performance but also produce better improvers. Such instances
link the _mechanism_ to the _trajectory_ ; better improvers increase successive self-edit gains, even without this contribution necessarily manifesting as accelerating benchmark
scores. This provides evidence that self-modification improves the ability to produce further improvements, a prerequisite of sustained RSI, but does not establish that this
recursive feedback will persist indefinitely.

We apply our evaluation method in a study of harness-based
self-improvement across five models and three benchmarks,
keeping model weights fixed. Our agent-generation procedure explicitly selects for both task reward and editor
advantage, and our final evaluation compares initial and
evolved editors on equal footing. Our results show that
harness self-modification improves benchmark performance
across models. Stronger models reach higher scores when
serving as both editor and task solver, and produce larger
gains when the task-solving model is held fixed. However,
evolved editors are not reliably better than the initial one
when it comes to improving at improving. Despite explicit
selection for editor advantage, differences in post-edit reward are small. Evolved editors do generate fewer tokens
per edit, suggesting gains in efficiency rather than edit quality.

Our findings contrast with Hyperagents (Zhang et al.,
2026c), which reports that a self-modifying meta agent
becomes better at improving, based on its advantage over

an ablation whose editor is kept fixed. We rerun that ablation and reproduce the gap under the original prompt, but
find that this gap substantially narrows when the starting
prompt states the location of evaluation logs. Much of the
observed advantage can therefore be recovered by directing
the fixed initial editor to information already available in
the environment.

**2. Measuring RSI: performance trajectory**
**versus recursive mechanism**

RSI is a feedback _mechanism_ that is often discussed in terms
of the resulting _trajectory_ of how capability changes over
time. The _mechanistic_ definition of RSI describes a feedback loop built on the recursive premise that a more capable
system is also a better improver: each improvement then
makes the system better at producing the next (Schmidhuber
et al., 1997; Chalmers, 2010; Yudkowsky, 2013; Bostrom,
2014). The idea goes back to Good (1965), who argued that
a machine surpassing humans at every intellectual activity
would also surpass them at designing machines. If it could
design a more capable successor that was itself a better
designer, the process could repeat, setting off an “intelligence explosion”. The Gödel machine (Schmidhuber, 2003)
makes this loop concrete as a program that may rewrite
any part of itself, including the procedure that searches for
rewrites, once it has proved that the rewrite increases its
expected utility.

A possible observable signature of this feedback is accelerating capability growth: as systems become better improvers,
they would produce larger improvements per unit time. Let
_q_ ( _t_ ) denote a system’s capability score at time _t_ . The exact quantity modelled as _q_ varies across the literature: an
abstract intelligence level in Bostrom (2014), total factor
productivity in economic growth models reviewed by Davidson (2021), level of technology in Cunningham (2026) and
computational efficiency in Ord (2026). A trajectory-based
criterion would therefore look for _q_ ˙ _>_ 0 and _q_ ¨ _>_ 0: performance increases, and its rate of increase also rises (Kirsch,
2025).

A simple model capturing the capability-dependent growth
discussed by Davidson et al. (2026) and Ord (2026) is

_q_ ˙ = _c q_ _[α]_ _,_ _c >_ 0 _,_ _q_ _>_ 0 _._

Under this model, the capability growth accelerates when
_α >_ 0, that is, when a more capable system improves faster,
and decelerates when _α <_ 0; for 0 _< α <_ 1, absolute gains
increase and proportional growth rate declines. [1] We argue
that this link between mechanism and trajectory holds only

1Second-order derivative being positive does not by itself imply
the exponential or super-exponential dynamics usually meant by an
“intelligence explosion” (Cunningham, 2026; Ord, 2026; Davidson

et al., 2026). Under this power law, _q_ ¨ _>_ 0 for every _α >_ 0, while

2

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

under conditions that benchmark reward scores need not
satisfy.

To make this precise, let the self-improving system be an
agent that repeatedly edits itself. We measure capability by
_r_ ( _A_ ), the mean reward of agent _A_ on a set of benchmark
tasks, which play the role of _q_ . We write _B_ [[] _[A]_ []] (read “ _B_
edited by _A_ ”) for the agent that results when editor _A_ edits
target _B_ . _g_ ( _B_ ; _A_ ) := _r_ - _B_ [[] _[A]_ []][�] _−_ _r_ ( _B_ ) is the gain of the edit.

The trajectory is then a lineage in which each agent edits
itself, _An_ +1 := _A_ [[] _n_ _[A][n]_ []],

- _B_ [[] _[A]_ []][�]

_n_ _[n]_,

_−−→A_ 1 _A_ 2

_−−→· · ·A_ 2

_A_ 0

_−−→A_ 0 _A_ 1

where each arrow is labelled with the editor that produces
the next agent. Along the lineage, the gain of each self-edit
is _g_ ( _An_ ; _An_ ) = _r_ ( _An_ +1) _−_ _r_ ( _An_ ), the discrete counterpart
of _q_ ˙, with the generation _n_ in place of time.
