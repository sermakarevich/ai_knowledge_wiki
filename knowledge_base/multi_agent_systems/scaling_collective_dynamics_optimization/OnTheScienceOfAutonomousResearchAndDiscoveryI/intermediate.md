> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# On the science of autonomous research and discovery I — Intermediate

## The problem

Large-budget autonomous research runs have already arrived across mathematics and physics
and code optimization, yet there is no shared science for choosing models and effort levels
and harness rules and compute budgets and progress measures that resist cheating.
Without such principles, a change of baseline compared with another baseline
can reverse what looks like progress,
and it stays unclear whether to run one long-lived agent compared with many independent agents in parallel.

The paper therefore studies the simplest possible autoresearch system,
namely a loop of language-model calls with fixed prompt-generation rules,
in order to build a standardized framework for comparing multiagent research systems.
It isolates three coupled challenges that recur in every such system,
namely learning from trial-and-error feedback within a task compared with mere resampling,
and exploring new directions once the current line stalls compared with refining it,
and communicating promising ideas between agents compared with working alone.

The comparison problem is made explicit because a hill-climbing agent will always beat a single attempt
for two confounded reasons, namely best-of-many sampling luck compared with genuine improvement from feedback,
and because a team spends compute faster than one agent so wall-clock speed compared with total compute cost must be reported separately.
The authors therefore require continual learning to be measured against memoryless sampling at equal compute,
and require teams to be compared against a single agent at both fixed compute and fixed wall-clock time,
with independent non-communicating cohorts as the baseline for any communicating design.

## Main ideas

1. **Autoresearch as sampling with IID and Metropolis harnesses.**
The agent is formalized as a model plus harness that samples valid programs to maximize a verifier-scored reward,
where sampling is a draw from a policy conditioned on harness-managed context compared with an unmanaged prior.
The memoryless IID harness sends the same prompt repeatedly and serves as the best-of-many baseline
in plain Direct compared with prompt-steered Diversity forms,
while the Metropolis harness holds a current program and reward and accepts a successor built on it
with a probability that decays with reward loss divided by temperature,
interpolating from keeping only the all-time best compared with keeping the most recent attempt.

2. **NK-model theory with ruggedness and correlation length and glass temperature.**
Real tasks are mapped onto Kauffman NK landscapes over fixed-length binary strings,
where each locus interacts with a neighborhood whose size tunes ruggedness
from a single separable maximum compared with a fully uncorrelated random-energy limit.
The theory supplies a Gaussian reward distribution and exponential correlation decay with a correlation length
that shrinks as ruggedness grows compared with staying long on smooth landscapes,
plus slow improvement of best reward with log compute and a dynamical glass transition
below which walkers freeze near local optima compared with above which they over-explore,
so beyond a compute threshold the reward-optimal temperature lies just above that transition.

3. **Semantic and behavioral distances with fuzziness and memory.**
Because bit-flip distance does not exist for code, the paper defines a task-agnostic semantic distance
from centered embeddings of multiple natural-language descriptions of each program,
with a fuzziness scale below which programs cannot be distinguished compared with larger distances where ideas are distinct,
alongside task-specific behavioral distances that compare black-box actions on fixed probe inputs.
Behavioral distance is partly reward-informed and concentrates good programs compared with semantic distance which is reward-blind,
and nearby Metropolis programs stay well below the independent-pair distance for hundreds of steps
compared with independent samples that remain near maximal distance.

4. **Roughness via three length scales and rank-based correlations.**
Each landscape is characterized by correlation length from the reward-correlation function
compared with sampler step size between a proposal and its parent
compared with random-pair distance setting the sampled region size, with only ratios treated as metric-independent.
Per-step decorrelation measures how fast reward information is lost per step compared with perfect retention at zero loss,
while the ratio of random-pair distance to correlation length counts effectively independent regions and maps real tasks onto the NK axis,
all estimated from rank-Gaussianized rewards so results survive monotone reparameterization compared with value-based metrics which do not.

5. **Multiagent compute-latency tradeoff with ergodicity diagnostics and Weibull first-passage laws.**
Non-communicating cohorts that report only the population-best reward are analyzed through best reward versus total steps
compared with best reward versus wall-clock time, with latency and cost at fixed target reward and approximate power laws in agent count.
Ergodicity is tested by whether cohort performance equals single-agent performance at equal large compute,
and glassy memory is quantified from same-agent compared with cross-agent distances with relaxation time at half memory,
distinguishing rapid forgetting compared with freezing compared with waiting-time-dependent aging.
Cohort speedups are explained from the single-run first-hit distribution through order statistics near a cost floor and Weibull rescaled minima,
so shape controls whether the fastest of several runs can pay for the extra agents compared with merely adding cost.

6. **Representative task suite and prompt steering as exploration.**
The paper assembles verifiable code tasks ranging from tasks where iterative refinement helps greatly compared with tasks where it barely helps,
including bin packing and circle packing and matrix multiplication and function minimization
and loop-lines rotation and competitive programming and network pruning and protein design.
Models anchor strongly on dominant memorized strategies and explicitly prohibiting that strategy moves sampling to ideas the model already knows,
sometimes matching the Metropolis harness in compute efficiency without any harness machinery compared with generic creativity instructions which do not,
while initial communicating examples are introduced against the independent-agent baseline to show how communication changes the tradeoff.

## How it works

The single-agent loop is deliberately minimal so that mechanism can be attributed.
A memoryless IID harness reissues the same task prompt at every call compared with a Metropolis harness
that shows the current accepted program and its measured score and asks for a successor built on it,
accepting the proposal with probability one for improvements compared with exponentially small in reward loss over temperature for setbacks.
Temperature therefore controls willingness to cross reward barriers compared with step size set by the model and prompt,
with freezing greed at zero temperature compared with near-random drift at very high temperature.

Landscape roughness is measured behaviorally rather than assumed.
Rewards are replaced by rank-normalized scores so monotone rescalings cannot change conclusions compared with raw values which can,
and correlation between program pairs binned by distance gives correlation length where correlation falls to one over e
compared with random-pair distance for unrelated programs, plus per-step decorrelation from current program compared with proposal.
Semantics tracks idea similarity through description embeddings compared with behavior tracking actions on shared probe states,
and temperature moves walkers between idea clusters rather than changing proposal size compared with a size-changing sampler.

The multiagent analysis fixes policy and target reward and asks when the first of many agents hits the target.
Total compute is steps times agents compared with wall-clock time which is steps alone,
and latency at fixed reward compared with cost at fixed reward traces the central tradeoff curve.
If dynamics are ergodic then cohort reward at time t matches single-agent reward at n times t compared at equal total compute,
while glassy dynamics breaks that equality so independent starts supply missing exploration compared with ergodic dynamics where they add little.
Near the minimum feasible cost the single-run hit probability rises as a power of excess budget,
so the minimum of n runs follows a Weibull law whose shape determines whether taking the fastest run saves compute compared with spending compute on extra agents.

## Evidence

In the NK model, IID sampling leads at smallest compute compared with tuned Metropolis because a few independent draws beat a few small improvements,
after which Metropolis pulls ahead and efficiency grows as a power of compute before the gap peaks at intermediate compute and shrinks in the slow-growth regime,
with a smaller advantage on more rugged landscapes compared with a larger advantage on smooth landscapes.
Real code experiments show the same non-monotonic shape, so single-budget comparisons can point in either direction
compared with curve-wise comparisons that reveal the crossover only after a modest number of requests.

A single agent at its optimal temperature is at least as compute-efficient as any cohort of non-communicating optimally tuned agents at every ruggedness level,
so parallel search buys speed compared with saving compute which it never does in the theory,
while communication can accelerate teams compared with independent cohorts without beating the single agent on compute.
On real tasks larger cohorts lag during the initial rise at fixed total steps compared with the single-agent curve which they then nearly collapse onto,
while at fixed wall-clock time they consistently raise the reward frontier compared with the single agent alone.

What cohorts buy in practice depends on decorrelation and run-to-run variability.
At the highest target, 32 agents reduce latency from 480 steps for a single agent to 13 steps for the cohort in bin packing compared at equal target,
from 91 steps for a single agent to 2 steps for the cohort in circle packing compared at equal target,
and from 497 steps for a single agent to 7 steps for the cohort in function minimization compared at equal target,
while spending no more total compute than a single agent, namely 0.84 times single-agent cost in bin packing compared with 1.0 times for the single agent,
and 0.67 times in circle packing compared with 1.0 times, and 0.45 times in function minimization compared with 1.0 times.

Pruning parallelizes much less well than those tasks.
There 32 agents reduce latency from 179 steps for a single agent to 24 steps for the cohort compared at equal high target,
a 7.5-fold reduction compared with the 38-fold to 70-fold reductions above,
while spending 4.3 times the single-agent compute compared with 1.0 times for the single agent.
In matrix multiplication, cohorts of 8 or more agents reach even the highest target within about 2 steps for the cohort compared with many more steps for harder tasks,
so latency is set by the minimum time of a single proposal and further agents only add cost,
reaching 2.6 times single-agent cost at 32 agents compared with 1.0 times for the single agent.

Roughness measurements place behavior-space landscapes in the moderately smooth regime with about 2 correlation lengths between unrelated programs
compared with many more in fully rugged limits, corresponding to K plus 1 of about 3 to 5 compared with much larger values in rugged theory.
Bin-packing proposals change 12 to 13 percent of decisions for proposals compared with 0 percent for identical programs,
about 1 correlation length per step compared with a small fraction for local edits,
and scramble more than half the reward information per step with decorrelation of 0.56 to 0.66 compared with near zero for tiny moves,
while pruning proposals are local edits with decorrelation of 0.03 to 0.15 compared with 0.56 to 0.66 in bin packing.

Cohort efficiency rises with per-step decorrelation in both NK and code compared across low-decorrelation and high-decorrelation tasks,
albeit about 3-fold higher in code compared with NK at matched decorrelation.
To reach the highest target, 8 pruning agents with decorrelation near 0.15 need 1.5 times single-agent compute compared with 1.0 times for the single agent,
while 8 function-minimization agents with decorrelation near 0.82 need only 0.6 times compared with 1.0 times.
An efficiency above 1.0 times compared with exactly 1.0 times for parity requires single runs that differ widely in duration,
which holds when about one fifth of single walkers never reach the high target within the horizon compared with NK landscapes where walkers progress similarly.

Memory analysis shows low-temperature walkers retaining identity for hundreds of steps compared with high-temperature walkers that forget within steps.
Bin-packing walkers at zero temperature take 100 to 180 steps to halve memory compared with 10 to 40 steps at the best-reward temperature and within the first 8 steps at high temperature,
while pruning walkers at cold temperature keep memory for hundreds of steps with half-life growing from 113 steps at early waiting time to 393 steps at late waiting time compared with 4 to 16 steps at hot temperature.
An agent that never forgets its start is exactly the regime where independent starting points help most compared with ergodic forgetting where they add little.

Practically important exceptions sharpen the picture.
Network pruning refinement reaches rewards needing about 160 times as many IID calls for IID sampling compared with 1 times for Metropolis at matched reward,
while protein design refinement usually does not beat IID sampling with Metropolis compared with IID at matched compute.
Loop-lines Metropolis beats same-request IID sampling from 14 requests onward compared with IID at equal requests
and reaches high IID rewards with 29 times fewer requests for one setting compared with IID, up to 83 times fewer for another compared with IID,
while Muse Spark in circle packing is trapped in an over-anchored glassy regime with conditioned proposals setting new records only 0.31 times as often as fresh samples
at low effort compared with 1.0 times for parity and 0.18 times at high effort compared with 1.0 times, versus 1.9 and 1.8 times for a competing model compared with 1.0 times.

## How to apply it

Start with a few dozen IID proposals grouped by behavior compared with jumping straight to a harness,
because that baseline reveals the dominant strategy and gives the best-reward curve against which any harness must be judged.
In the reported tasks, models collapse to one memorized solution in more than 90 percent of attempts for small models compared with diverse output after the dominant strategy is banned,
so inspect clusters before trusting a harness comparison.

Try prompt steering before building any harness by explicitly naming and forbidding the dominant strategy compared with generic instructions to be creative which do not alter behavior.
In matrix multiplication and circle packing and loop lines, that targeted ban alone was as compute-efficient as the Metropolis harness compared at equal reward, while generic diversity instructions were not.
Require a continual single agent to beat best-of-many IID sampling at the same cost against both plain and prompt-steered IID samplers compared at matched compute,
and report efficiency as a curve over compute because the advantage is non-monotonic and appears only after roughly 4 to 16 requests compared with early compute where IID leads.

Use teams of agents to reduce wall-clock time rather than to reduce compute, plotting latency and cost at equal reward across agent counts compared at fixed target.
If a team wins at fixed compute compared with a single agent at equal total steps, suspect a stuck single agent and raise its temperature or restart it,
since the theory says a tuned single agent matches any independent cohort on compute.
Track idea and behavioral diversity during hill climbing compared with tracking reward alone, because a system that consumes idea entropy stalls when it runs out,
and compare any communicating system against independent non-communicating agents at matched compute before claiming a communication benefit.
