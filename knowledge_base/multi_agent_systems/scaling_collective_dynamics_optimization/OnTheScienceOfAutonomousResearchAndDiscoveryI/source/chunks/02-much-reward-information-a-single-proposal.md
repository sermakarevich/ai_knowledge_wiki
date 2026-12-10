# much reward information a single proposal

much reward information a single proposal destroys, and comparing it with the random-pair distance _⟨d⟩_
tells us how many effectively independent regions the sampled part of program space contains. A landscape
that stays smooth over many steps rewards sequential refinement, while one that decorrelates within a step,
or contains many independent regions, rewards exploration and parallel search. Roughness from reward
correlations thus provides an alternate experimental lens on the preference for sequential or parallelized
approaches for any given task and model.

**1.2** **Main findings**

In this section we summarize our main findings, and point to the locations in the paper where each is discussed
in detail.

**A minimal theoretical model.** Our starting point is that most interesting autoresearch problems can be viewed
as optimization problems on reward landscapes of varying roughness. The design of agents that hill-climb
them well thus naturally draws on work in the statistical mechanics of disordered systems. Following the
work of Kauffman (Kauffman and Levin, 1987), we model autoresearch problems as reward landscapes in the
“NK model” (Section 2.2), whose landscape ruggedness is set by a single integer _K_ : small _K_ gives a smooth

landscape on which improvements build on each other (a “sequential” task), large _K_ a rugged one whose
optima must be found by parallel search (a “parallelizable” task). We theoretically study how these landscapes
are climbed by _n_ Metropolis agents at temperature _T_ ; in this setting every quantity of Section 1.1 can be
computed analytically or simulated cheaply. After an initial phase of rapid growth, the best reward rises only

_√_

slowly, with time _t_ and compute _C_ = _nt_, in particular as _R_ [ˆ] ( _C_ ) _∝_ ln _C_ . The larger _K_ is, the more quick the

onset of this slow-improvement regime.

**A single agent at its optimal temperature always beats multiagent teams.** One of our most surprising theoretical
findings concerns teams of agents. In the NK model, a single agent at its optimal temperature [2] is at least as
compute efficient as a cohort of non-communicating agents, each at its own optimal temperature, and for all
values of _K_ (Section 4.1). In our theoretical model, parallel search thus buys speed but never saves compute,
regardless of the roughness of the landscape: all of the compute benefits of the diversity of a cohort can be
captured by tuning the temperature of a single agent. We further find that communication can accelerate the
multiagent teams, but does not beat the single agent in compute efficiency (Section F.1). As discussed below,
this conclusion largely transfers to our autoresearch experiments.

**A set of representative autoresearch tasks.** To test these ideas we identify a small set of autoresearch problems
suited to our purposes: each has an automatic verifier that is hidden from the agent and a reward that
LLMs can improve over many steps without quickly saturating, and together they range from tasks on which
iterative refinement helps significantly to tasks on which it barely does (Sections 2.3.1 and C). They are:

1. _bin_ _packing_, writing an online heuristic that packs a stream of items into as few bins as possible
(Romera-Paredes et al., 2024);

2. _circle_ _packing_, placing _n_ non-overlapping circles in the unit square so as to maximize the sum of their
radii, scored over a range of _n_ (Novikov et al., 2025);

3. _matrix_ _multiplication_, writing a fast and accurate GPU kernel for a large single-precision matrix product;

4. _function_ _minimization_, writing a black-box optimizer that locates the minimum of a hidden function
from a small number of queries;

5. _loop_ _lines_, a combinatorial problem from AtCoder Heuristic Contest 010: writing a time-limited C++
program that rotates the track tiles of a 30 _×_ 30 grid so that the product of the lengths of its two longest
closed loops is as large as possible (Section C.7);

6. _competitive_ _programming_, writing an exact C++ solution to a hard Codeforces problem that runs as
fast as possible on a fixed set of hidden tests (Section C.8);

2At large compute this temperature lies close to the so-called “glass temperature”, below which agents get stuck for long times
near local optima.

7

7. _network_ _pruning_, defining a weight-importance function that prunes half of the weights of a frozen
DINOv3 (Siméoni et al., 2025) vision backbone with the smallest loss in downstream performance. This
is the task on which iterative refinement helps most; the Metropolis harness reaches rewards that take
_∼_ 160 times as many IID calls (Figure 6); and

8. _protein_ _design_, writing a program whose output sequence is likely under a frozen protein language model.
This is the task on which iterative refinement helps least; the Metropolis harness does not improve over
IID sampling in most settings (Section C.5).

**The benefits of continual learning are non-monotonic in compute.** In the NK model, IID sampling beats a greedy
Metropolis agent at the smallest compute, because a few independent draws reach higher rewards than a
few small improvements. Beyond this crossover the Metropolis agent pulls ahead, and its compute efficiency
_l_ ( _C_ ) grows as a power of compute. The gap _δ_ ( _C_ ) peaks at intermediate compute and then shrinks as both
samplers enter the slow-growth regime, and the advantage is smaller on rugged landscapes (Section 3.1). Our
numerical experiments on real autoresearch problems show the same shape (Section 3.2): across a wide array
of settings, IID calls lead early on, after which _l_ ( _C_ ) grows with _C_ . Whether continual learning pays off is
therefore a question about a range of compute, and comparisons of harnesses at a single computational budget
can point in either direction.

**More agents buy speed, not reward, at fixed compute.** In the NK model, a cohort of optimally tuned agents
reaches a given reward sooner in wall-clock time than a single agent, but never with less compute (Figure 1(d)).
How much speed it buys depends on the task: on smooth landscapes extra agents give strongly diminishing
returns, while on rugged ones they give nearly perfect speedup. Cohorts beat a single agent at equal compute
only when that agent is poorly tuned: an agent that is too greedy gets stuck near a local optimum, and a
cohort started from different states supplies the missing exploration, over an intermediate range of compute
(Section 4.1). Experiments on real autoresearch tasks reproduce this picture (Section 4): at a fixed total

number of steps, larger cohorts lag during the initial rise and then nearly collapse onto the single-agent curve,
while at fixed wall-clock time they consistently raise the reward frontier.

**Memory in autoresearch.** The tools we use for measuring distances between programs show directly when
agents get stuck. We measure how much an agent remembers its earlier programs by comparing its distance
from its own past with the distance between different agents (Section 4.1). In the NK model, agents at low
temperature keep this memory essentially indefinitely, and the longer they have been running, the more
slowly they forget; agents at high temperature forget within a few steps, and the optimal temperature lies
near the boundary between the two. Metropolis agents in code optimization behave in the same way: at low
temperature they remember their earlier programs for hundreds of steps, while at high temperature they
forget them rapidly (Section 4). An agent that never forgets where it started is exactly the kind of agent that
a cohort of independent agents (with a diverse enough distribution of initially sampled programs) can most
strongly compete with.

**Roughness of the reward landscape.** Correlating rewards with the distance between programs places real task
landscapes on the NK axis (Section 3.2.2). We choose the bin packing task as a canonical example. With the
behavioral distance, about two correlation lengths separate unrelated programs, which corresponds to a small
_K_ in the theoretical model: a moderately smooth landscape with a large plateau of _Best-fit_ -like programs
favored by the model’s prior. LLM proposals, however, are about one correlation length long, so a single
proposal scrambles more than half of the reward information, and the landscape looks much rougher to the
agent than its correlation length alone suggests. Temperature then controls how often such a step is accepted
rather than how large it is. The semantic distance resolves the landscape only coarsely: two independent sets
of descriptions of the same program are already a third of the random-pair distance apart.

**Where the theory falls short.** We have analyzed dynamics in the NK model using a uniform sampler that makes
small moves, and real LLMs satisfy neither assumption. LLMs strongly prefer a few solutions, and this makes
prompt steering a form of exploration that our present model of dynamics cannot capture: prohibiting the
dominant strategy in the prompt moves the sampler to other ideas the model already knows (Figure 1(c)),
and in matrix multiplication and circle packing this alone is as compute efficient as the Metropolis harness.
In addition, our measurements of the reward landscape indicate that for many problems it has large plateaus,
which the NK reward landscape does not possess.

8

**1.3** **Takeaways for practitioners**

Our experience building and analyzing autoresearch systems, together with the specific findings summarized in
the previous section, suggests the following practical takeaways for those working on experimental autoresearch
problems or building harnesses for autoresearch agents. We also include a more thorough literature review in
Appendix A.

  - **Start with IID calls and inspect the proposals.** A few dozen proposals with a plain prompt, grouped by
behavior, usually reveal one dominant strategy, and the same samples give the baseline _R_ [ˆ] IID( _C_ ) against
which any harness should be measured.

  - **Try prompt steering before building a harness.** Ask the model to explore beyond its dominant strategy, and
name that strategy explicitly: generic instructions such as “be creative” or “try many approaches” do not
significantly alter the agent’s behavior. Constraints breed creativity, and in several of our experiments
this prompt alone was as compute efficient as the Metropolis harness.

  - **Measure** **continual** **learning** **against** **the** **stronger** **IID** **baseline,** **across** **compute.** A single agent working
continuously should beat best-of- _n_ IID sampling at the same computational cost, and it should beat the
prompt-steered IID sampler as well as the plain one. Both our theoretical model and our experiments
suggest that this condition can be difficult to satisfy; when it fails, the agent anchors too much on its
initial idea or its exploration has collapsed. Since the advantage of continual learning is non-monotonic
in compute, report _l_ ( _C_ ) as a curve rather than at a single computational budget.

  - **Use continual learning when better ideas are refinements of good ones.** In function minimization and
fixed-stream bin packing the Metropolis harness was far more compute efficient than both IID samplers.
Its advantage appears only after the first 4–16 requests and can keep growing up to the largest budgets
we ran, so the computational budget should be large enough, and the temperature should be tuned,
since at low temperatures agents get stuck near their first good idea.

  - **Track diversity over time.** Measure (appropriately defined) idea and behavioral diversity during hillclimbing to make sure it is not collapsing. MARS is a system that consumes compute and idea entropy;
if it runs out of either, progress stops. Unrestricted communication tends to collapse diversity (Lazer
and Friedman, 2007; Bernstein et al., 2018; Chen et al., 2026b).

  - **Use teams of agents to reduce wall-clock time, but don’t expect them to reduce compute.** Multiagency is a
very general parallelization method that, in most circumstances, trades computational cost for speed. To
quantify this tradeoff, plot the time and computational cost at equal rewards and for different numbers
of agents _n_, and optimize these curves. If a team beats a single agent at fixed compute, the single agent
is probably stuck near a local optimum, and raising its temperature or restarting it may recover the
difference.

  - **Compare against independent agents.** If a multiagent system does not have well-defined individual agents,
make sure it beats a simple system of _n_ well-defined, non-communicating agents at fixed computational
cost.
