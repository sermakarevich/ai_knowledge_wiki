# ![](../images/source-p94-2.png) **C.7** **Loop lines (AtCoder Heuristic

![](../images/source-p94-2.png)

**C.7** **Loop lines (AtCoder Heuristic Contest 010)**

AtCoder Heuristic Contest 010 (AHC010, “Loop lines”, 2022, 660 entrants) is a combinatorial optimization
problem from a public programming contest. A 30 _×_ 30 grid holds railroad tiles of eight types (curves, double
curves and straights). The program chooses a rotation for every tile so that the two longest closed loops of
track are as long as possible (Figure 49).

**(a)** **Input (public case 0)** **(b)** **After the program's rotations**

Longest loop, _L_ 1 = 400 Second loop, _L_ 2 = 376 Other track

**Figure 49** An AHC010 instance. (a) Public input 0: a 30 _×_ 30 grid of track tiles in their given orientations. (b) The
same tiles after the rotations printed by one IID Direct program (Muse Spark 1.3, high effort) re-run in the verifier
sandbox. The two longest loops have lengths _L_ 1 = 400 and _L_ 2 = 376, so the case score is _L_ 1 _L_ 2 = 150 _,_ 400, or 0 _._ 74 in
reward units.

94

![](../images/source-p94-3.png)

![](../images/source-p94-4.png)

**Program space.** Each candidate program _x_ is one C++17 source file of at most 64 KiB, compiled with g++
-std=gnu++17 -O2 against the standard library only. It reads an instance on standard input and prints

900 rotation digits on standard output. Each case runs in a sandbox with no files or network, limited to 2.0
CPU-seconds, 4.0 s of wall-clock time, 1 GiB of memory and 1 MiB of output. Since the submission must
run within a strict CPU-time limit, the agent solutions are time-bounded heuristic searches rather than a
construction rule.

**Landscape.** Each tile type is drawn independently by the official generator. For a case _i_ with input grid
_gi_, let _L_ 1 and _L_ 2 be the lengths of the two longest loops after the program’s rotations; the case score is
_sx_ ( _gi_ ) = _L_ 1 _L_ 2, or 0 if there are fewer than two loops, and a failed case (compile error, crash, time limit,
malformed output) scores 0 while the other cases still count. The reward is

1
_R_ ( _x_ ) = [1]
202 _,_ 189 _._ 68 _[·]_ _|G|_

∑︂

_g∈G_

_sx_ ( _g_ ) _,_ (48)

where 202 _,_ 189 _._ 68 is the contest winner’s mean score per case (20,218,968 over the 100 official system cases),
so _R_ _≈_ 1 is about the winner’s level, although _G_ is not the contest’s case set. All runs in this section use
the 5-case _public-lite_ suite _G_ (public seeds 0–4 of the official generator); the prompt states that there are
five fixed cases but does not show them. Rewards on five cases are not comparable one-to-one with contest
scores, and the best rewards are selected on these five cases. Programs time their own search and are often
stochastic, so evaluations of the same program can differ. All rewards here come from the verifier with one
pinned physical core per case and a fixed per-case seed in the environment variable AHC010_SEED; the
IID runs, first scored on shared cores, were re-scored this way (every distinct valid program once; the mean
reward changed by at most +5% in any arm, +1 _._ 4% over the Direct runs and 0 _._ 0% over the Diversity runs).
The reward scale is very top-heavy: in the official standings, rank 10 corresponds to _R_ _≈_ 0 _._ 72, rank 50 to
0 _._ 17, rank 100 to 0 _._ 04 and the median entrant to 0 _._ 0006.

**Sampler.** Both harnesses share the task context Γ0 (Prompt C.7.1), which states the problem, the input and
output formats, the score, a reference implementation of loop tracing, the limits and the reward. There is no
system prompt and no starter program. In the _memoryless_ _IID_ harness, Γ( _t_ ) = Γ0 + ΓIID with the Direct
prompt ΓIID (Prompt C.7.2), which asks for a short rationale and one complete C++ program. The _Diversity_
prompt (Prompt C.7.3) forbids simulated annealing and its simple variants, behaviorally defined, and asks for
a genuinely different approach; it is the same for every model and effort.

In the _Metropolis_ harness each walker starts from one cold-start request Γ0 + Γcold (Prompt C.7.4) and then
sends Γ( _t_ ) = Γ0 + Γfeedback( _t_ ) (Prompt C.7.5), which shows the source of the current accepted program and
its aggregate verifier feedback (reward, mean case score, failure counts and CPU time, but no per-case scores).
It asks the agent to explore near the incumbent without making incremental diffs, and to keep programs
under 1,000 lines. The cold-start prompt differs from the Direct prompt only in its wording on diversity, a
seeding instruction, its response format and a closing reminder of the limits. A valid proposal is accepted by
Equation (4) applied to log _R_, so a worse proposal is accepted with probability ( _R_ ( _xt_ +1) _/R_ ( _xt_ )) [1] _[/T]_ and ties
are accepted. An invalid proposal (no code block, compile error or source limit) scores 0, leaves the incumbent
unchanged and still counts as a step. The cold start always becomes the first incumbent, even when it is
invalid.

**Experimental setup.** We run Muse Spark 1.3 and GPT-6 Luna at low and high effort, with the provider’s
default sampling temperature and an output-token cap of 128k. The IID harness runs 32 independent runs of
1,024 requests for every model, effort and prompt (131,072 requests per prompt). The Metropolis harness
uses the same four model–effort pairs at _T_ _∈{_ 0 _,_ 0 _._ 03 _,_ 0 _._ 1 _,_ 0 _._ 3 _,_ 1 _}_, with 32 trials per temperature. Each trial
runs 512 independent walkers with fixed lengths of 512, 256, 2 _×_ 128, . . ., 256 _×_ 1 steps (2,816 steps per trial;
450,560 per model and effort). Each walker’s cold start is shared by all five temperatures. Figures 52 and 53
follow the 32 longest walkers per temperature (512 steps each), and use the 16,384 cold starts of each model
and effort as the IID reference: they are independent draws of the cold-start request, scored by the same
verifier.

**C.7.1** **Results:** **memoryless IID harness**

Figure 50 presents the IID results. Proposal-reward distributions of both harnesses are shown in Figure 51.

95

Reasoning effort Low High

**(a)**

0.5

0.2

0.1

0.05

**(e)**

0.1

0.01

![](../images/source-p96-1.png)

2 16 128 1,024
IID requests _C_

2 16 128 1,024
IID requests _C_

![](../images/source-p96-2.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

**(c)**

0.2

0.1

0.05

**(g)**

0.1

0.01

**(b)**

0.5

0.2

0.1

0.05

**(f)**

0.1

0.01

![](../images/source-p96-3.png)

5k 10k 20k 50k
Mean tokens /

request

![](../images/source-p96-4.png)

5k 10k 20k 50k
Mean tokens /

request

**(d)**

10 [−2]

10 [−3]

10 [−4]

**(h)**

10 [−2]

10 [−3]

10 [−4]

![](../images/source-p96-5.png)

5k 10k 20k 50k
Mean tokens /

request

![](../images/source-p96-6.png)

5k 10k 20k 50k
Mean tokens /

request

![](../images/source-p96-7.png)

![](../images/source-p96-8.png)

**Figure 50** Reasoning and prompt effects in memoryless AHC010 (analog of Figure 28). Rows show Muse Spark 1.3
and GPT-6 Luna. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus IID requests _C_ (a, e) and versus mean
cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the proposal reward versus mean output
tokens per request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity
prompt (no simulated annealing) dashed curves and triangles. Reward axes are logarithmic. Bars are 95% bootstrap
intervals over runs.

**More reasoning raises the mean proposal reward.** For Muse Spark 1.3, going from low to high effort raises the
mean Direct proposal reward from 0 _._ 050 to 0 _._ 127, while output grows from about 10,000 to 70,000 tokens per
request. For GPT-6 Luna, the mean rises from 0 _._ 0017 to 0 _._ 0075, while output grows from about 2,600 to
13,600 tokens. After 1,024 requests, the mean best reward is 0 _._ 40 (low) and 0 _._ 58 (high) for Muse Spark 1.3,
and 0 _._ 14 and 0 _._ 32 for GPT-6 Luna.

**Forbidding simulated annealing helps.** Unlike in function minimization, the Diversity prompt raises the mean
proposal reward for every model and effort: to 0 _._ 111 and 0 _._ 231 for Muse Spark 1.3 at low and high effort, and
to 0 _._ 0085 and 0 _._ 098 for GPT-6 Luna, which is a thirteenfold increase at high effort. It also raises the best
reward after 1,024 requests, slightly for Muse Spark 1.3 (0 _._ 46 and 0 _._ 59) and strongly for GPT-6 Luna (0 _._ 28
and 0 _._ 52).

**C.7.2** **Results:** **Metropolis harness**

Figure 52 shows the Metropolis dynamics, and Figure 53 compares the Metropolis harness with IID sampling
of the same cold-start request.

**Higher temperature lets the incumbent drift below the best program.** At _T_ = 0 the incumbent is always the best
program so far, and the acceptance rate falls below 10% within 64 steps. At _T_ = 1, 70–90% of proposals are
accepted throughout, and after 512 steps the incumbent is 0 _._ 16–0 _._ 28 below the best program found.

**Temperature matters less than the harness.** After 512 steps, the mean best reward of a walker differs by at
most 0 _._ 07 across temperatures in each column: it is 0 _._ 22–0 _._ 29 for GPT-6 Luna at low effort, 0 _._ 54–0 _._ 61 at high
effort, and 0 _._ 62–0 _._ 68 and 0 _._ 82–0 _._ 83 for Muse Spark 1.3 at low and high effort. The best of 512 IID cold starts
is lower in every column: 0 _._ 10, 0 _._ 31, 0 _._ 39 and 0 _._ 58 respectively.

**Metropolis beats IID sampling at every temperature.** For both models, efforts and temperatures, the reward
gap _δ_ ( _C_ ) to IID sampling with the same number of requests is positive from _C_ = 14 on and keeps growing,
to 0 _._ 12–0 _._ 30 at _C_ = 512. At the highest rewards that IID sampling reaches within 4,096 requests, the best

96

**(a)** **Muse Spark 1.3**

1.5

1.0

0.5

**(b)** **GPT-6 Luna**

1.0

0.5

![](../images/source-p97-1.png)

0.0

**(c)**

4

3

2

1

0

4

3

2

1

0

|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Hi|gh|||
||||||
||||||
||||||
||||||

**(g)**

2

1

0

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

|)|Col2|Col3|
|---|---|---|
||High||
||||
||||
||||

![](../images/source-p97-2.png)

![](../images/source-p97-3.png)

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

Metropolis
temperature

_T_ = 0
_T_ = 1

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

0.0

**(d)**

3

2

1

0

1.0

0.5

0.0

**(h)**

1.00

0.75

0.50

0.25

0.00

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward

Reasoning effort

Low
High

Reasoning effort

Low
High

IID prompt

Direct
Diversity

![](../images/source-p97-4.png)

![](../images/source-p97-5.png)

![](../images/source-p97-6.png)

**Figure 51** Distribution of proposal rewards in AHC010, in the format of Figure 25. Columns show Muse Spark 1.3 and
GPT-6 Luna. Rows show Direct IID sampling at each reasoning effort (first row), Diversity-prompt IID sampling at
each effort (second row), Direct versus Diversity prompt at high effort (third row), and proposals of the Metropolis
harness at high effort at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (fourth row; continuation proposals of
all walkers, without the shared cold starts). Because rewards span four decades, the reward axis is logarithmic and
densities are per decade. Histograms share one bin width and are normalized over all valid programs, including those
with reward 0 or below the plotted range (at most 12% of an arm).

97

**GPT-6 Luna**

**(a)** Low reasoning

0.1

0.01

8 64 512
Proposals _s_

**(e)**

0.2

0.1

0

8 64 512
Proposals _s_

**(i)**

1

0.75

0.5

0.25

0

8 64 512
Proposals _s_

**GPT-6 Luna**

**(b)** High reasoning

**Muse Spark 1.3**
**(d)** High reasoning

0.5

0.2

8 64 512
Proposals _s_

**(h)**

0.2

0.1

0

8 64 512
Proposals _s_

**(l)**
1

0.75

0.5

0.25

0

8 64 512
Proposals _s_

![](../images/source-p98-1.png)

0.5

0.1

0.05

0.01

**(f)**

0.2

0.1

0

**(j)**
1

0.75

0.5

0.25

0

8 64 512
Proposals _s_

8 64 512
Proposals _s_

8 64 512
Proposals _s_

**Muse Spark 1.3**
**(c)** Low reasoning

0.5

0.2

0.1

0.05

8 64 512
Proposals _s_

**(g)**

0.2

0.1

0

8 64 512
Proposals _s_

**(k)**
1

0.75

0.5

0.25

0

8 64 512
Proposals _s_

![](../images/source-p98-2.png)

![](../images/source-p98-3.png)

![](../images/source-p98-4.png)

_T_ = 0.1

_T_ = 0.3

![](../images/source-p98-5.png)

![](../images/source-p98-6.png)

incumbent

best so far

Metropolis _T_

_T_ = 0

_T_ = 0.03

_T_ = 1

![](../images/source-p98-7.png)

![](../images/source-p98-8.png)

![](../images/source-p98-9.png)

![](../images/source-p98-10.png)

![](../images/source-p98-11.png)

![](../images/source-p98-12.png)

**Figure 52** Metropolis dynamics in AHC010 (analog of Figure 24) as a function of number of proposals, across model–
effort pairs (columns) and harness temperatures (colors), for the 32 longest walkers (512 steps) per temperature. The
first row shows reward curves on a logarithmic axis; solid lines show incumbents’ mean reward, and dashed lines show
the best reward. The second row tracks the gap between the best reward and the incumbent mean, which grows
with temperature and with steps. The final row shows acceptance rates (the proportion of proposals that succeed the
incumbent, over the trailing 16 steps).

temperature at each reward level needs 29 (GPT-6 Luna, low effort) to 83 (Muse Spark 1.3, low effort) times
fewer requests. In circle packing, by contrast, Muse Spark 1.3 stays anchored to its incumbents and falls
behind IID sampling (Figure 32).

98

Metropolis _T_ 0 0.03 0.1 0.3 1

**GPT-6 Luna** **Muse Spark 1.3**

**(a)**

0.3

0.2

0.1

0

**(e)**

10 [1]

1

low effort

8 64 512
Compute _C_

8 64 512
Metropolis compute _C_ Met

Target reward ̂ _R_

0.009 0.172

**(b)**

**(f)**

high effort

8 64 512
Compute _C_

8 64 512
Metropolis compute _C_ Met

Target reward ̂ _R_

0.030 0.399

**(c)**

**(g)**

low effort

8 64 512
Compute _C_

8 64 512
Metropolis compute _C_ Met

Target reward ̂ _R_

0.088 0.447

**(d)**

**(h)**

high effort

8 64 512
Compute _C_

8 64 512
Metropolis compute _C_ Met

Target reward ̂ _R_

0.241 0.707

![](../images/source-p99-1.png)

![](../images/source-p99-2.png)

![](../images/source-p99-3.png)

![](../images/source-p99-4.png)

![](../images/source-p99-5.png)

![](../images/source-p99-6.png)

![](../images/source-p99-7.png)

![](../images/source-p99-8.png)

**Figure 53** Metropolis harness vs. memoryless sampling for AHC010 (analog of Figure 6), across model–effort pairs
(columns). The IID reference is the run’s own pool of 16,384 cold starts, which are independent draws of the first

request of every walker. The first row shows the gap between the mean best reward of a Metropolis walker after _C_
steps and the expected best of _C_ IID draws; bands are _±_ 1 standard error across the 32 walkers. The second row shows
compute efficiency as a function of reward level, where the optimal-temperature Metropolis walker is chosen separately
for each reward level, up to the highest reward IID sampling reaches within 4,096 draws.

99

**C.7.3** **Prompts**

Every request begins with the same task context (Prompt C.7.1), which states the public-lite suite. The
Direct request appends the IID prompt (Prompt C.7.2). The Diversity request is the Direct request with its
paragraph “Write one complete C++17 program . . . implement it in full.” replaced by Prompt C.7.3. The
Metropolis cold start appends Prompt C.7.4 to the task context; every later request of a walker appends the
continuation template (Prompt C.7.5) over the walker’s own incumbent.

![](../images/source-p100-1.png)

100

![](../images/source-p101-1.png)

![](../images/source-p101-2.png)

![](../images/source-p101-3.png)

![](../images/source-p101-4.png)

101

![](../images/source-p102-1.png)

**C.8** **Fast solutions to hard Codeforces problems**

We took two recent, difficult Codeforces problems, 2239F “Colorful Works” and 2223E “Zhily and Permutation”,

rated 3500 (the highest rating). A program has to solve the problem exactly, and its reward measures how
fast it runs on a fixed set of tests.

**Program space.** Each candidate program _x_ is one C++ source file, compiled with GNU g++ 11.4. It reads
one test on standard input and writes the answer to standard output. A wrapper runs main on a thread
whose stack is as large as the problem’s memory limit (256 MB for 2239F, 1,024 MB for 2223E). Programs
run in a sandbox that hides the tests, the answers, the reference solutions and all other programs, without
network access.

**Landscape.** A program is _valid_ if it compiles, answers every _small_ _to_ _medium_ test correctly within 30 s, and
gives no wrong answer, crash, or memory or output overrun on the _large_ tests, which only check correctness
(a large test may time out). The small to medium tests (61 for 2239F, 47 for 2223E) are the official examples

and tests of increasing size; the large tests are those on which a slow but correct solution needs more than
10 s (plus additional correctness-only tests added to prevent hacks). The running time _t_ ( _x_ ) is the sum of its
CPU times over the small to medium tests. The reward is the log-speedup over a reference solution,

_[−]_ _[t]_ [f][oor]
_R_ ( _x_ ) = ln _[t]_ [ref]

_t_ ( _x_ ) _−_ _t_ floor

_,_ (49)

where _t_ ref is the running time of the reference solution and _t_ floor that of an empty program. In particular
_R_ = 0 is the reference’s speed. An invalid program is not scored.

**Sampler.** The task context Γ0 (Prompt C.8.1) asks for a complete C++ program, states that the score is
based on the total running time over hidden tests (less is better) and zero for a program that fails any of
them, and gives the answer format and a response limit of about 100,000 tokens; the problem statement

102

follows (with its examples and notes). There is no system prompt and no starter program. In the memoryless
IID harness every request is Γ0 alone (the _plain_ _prompt_ ). There are three _ban_ prompts, each appending
to Γ0 a constraint that forbids a dominant ingredient of the plain answers (Prompts C.8.3 to C.8.5). _Ban_
_(cin/cout)_, used on both problems, forbids stream and formatted input and output; _Ban_ _(64-bit_ _words)_ forbids

doing the shift-and-XOR passes of 2239F one machine word of at most 64 bits at a time; _Ban_ _(nested_ _vector)_
forbids separately allocated rows in 2223E. In the Metropolis harness each request is Γ( _t_ ) = Γ0 + Γfeedback( _t_ )
(Prompt C.8.2), which shows the source of the incumbent and its total running time, says that a Metropolis

rule chose it and that it need not be the fastest program found so far, and asks the agent to improve it or
write a different program. A valid proposal is accepted by Equation (4) applied to _R_, so a slower proposal
is accepted with probability [︁( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)]︁1 _/T_ . An invalid proposal leaves the incumbent

is accepted with probability [︁( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)]︁1 _/T_ . An invalid proposal leaves the incumbent

unchanged and is not a step, but its output tokens are counted. Walker _k_ at every temperature and the _k_ -th
IID run start from the same program, the model’s _k_ -th valid answer to Γ0.

**Experimental setup.** We run Muse Spark 1.3 at low effort, Claude Opus 5.5 at low effort and GPT-6 Luna at
medium effort, with an output cap of 100,000 tokens per response. For every model and problem, the IID
harness runs 8 independent runs of 1,024 valid answers with the plain prompt and with each ban, and the
Metropolis harness 8 walkers of 1,024 valid steps at each temperature _T_ _∈{_ 0 _,_ 0 _._ 1 _,_ 0 _._ 3 _,_ 0 _._ 6 _,_ 1 _}_ .

**C.8.1** **Results:** **memoryless IID harness**

Figure 54 shows the effect of the bans on IID sampling with Muse Spark 1.3, and Figures 55 and 56 the
distributions of proposal rewards of both harnesses for all three models. Table 5 lists the mean best rewards
after 1,024 valid steps.

**The bans raise the best reward.** After 1,024 valid answers, Ban (cin/cout) raises Muse’s mean best reward
from 0 _._ 17 to 0 _._ 78 on 2239F and from 0 _._ 55 to 0 _._ 96 on 2223E. Ban (64-bit words) raises the mean reward of a
valid answer on 2239F (from _−_ 0 _._ 52 to _−_ 0 _._ 36), its variance (from 0 _._ 35 to 0 _._ 83) and the mean best after 1,024
answers (to 1 _._ 03), but only 25% of its answers are valid, so a valid answer costs 245k output tokens, against
73k with the plain prompt. Ban (nested vector) on 2223E raises the mean best to 0 _._ 70.

**Claude Opus 5.5 and GPT-6 Luna sample faster programs than Muse Spark 1.3.** On 2239F the mean reward of a
valid plain answer is 0 _._ 36 for Claude Opus 5.5 and 0 _._ 09 for GPT-6 Luna, against _−_ 0 _._ 52 for Muse Spark 1.3,
and the mean best of an IID run of 1,024 answers is 1 _._ 12 and 1 _._ 35, against 0 _._ 17. On 2223E only Claude Opus
5.5 is far ahead: the means are _−_ 0 _._ 01, _−_ 0 _._ 52 and _−_ 0 _._ 67, and the mean bests 1 _._ 01, 0 _._ 60 and 0 _._ 55.

**C.8.2** **Results:** **Metropolis harness**

Figures 57 and 59 show the Metropolis dynamics, and Figures 58 and 60 compare the Metropolis harness
with IID sampling of the plain prompt.

**Above** _T_ = 0 **most proposals are accepted.** At _T_ = 0 the walkers accept 2%–5% of their proposals; by step
64 the acceptance rate over the trailing 16 steps is at most 23% for every model and problem. At _T_ _≥_ 0 _._ 1,
Muse Spark 1.3 accepts 57%–92% of its proposals, and Claude Opus 5.5 and GPT-6 Luna 92%–100%. Their
proposals mostly run as fast as the incumbent: at _T_ _≥_ 0 _._ 1, 92%–98% of them have a reward within 0 _._ 05 of
the incumbent’s (Muse Spark 1.3: 44%–66%), and a Claude Opus 5.5 walker spends 2.0–2.3M output tokens
on 2239F (GPT-6 Luna: 5.8–6.5M), against 15.5M and 85.5M for an IID run with the same number of valid
answers. After 1,024 steps, the incumbent of a Muse Spark 1.3 walker at _T_ _≥_ 0 _._ 1 is 0 _._ 19–0 _._ 56 below the best
program its walk has found on 2239F and 0 _._ 22–0 _._ 75 on 2223E.

**For Muse Spark 1.3, Metropolis beats IID sampling at every temperature.** On 2239F the gap _δ_ ( _C_ ) is already
0 _._ 16–0 _._ 41 after the first proposal and grows to 1 _._ 42–1 _._ 69 at _C_ = 1 _,_ 024: a mean best speedup of 4.9–6.4 _×_
at the five temperatures, against 1.19 _×_ for IID runs of 1,024 answers. The best reward that IID sampling
reaches within 2,048 draws, 0 _._ 21, is passed after 2 steps, so the compute efficiency there exceeds 1,024. On
2223E _δ_ ( _C_ ) is positive from _C_ = 4–13 on (depending on _T_ ) and reaches 0 _._ 91–1 _._ 22 at _C_ = 1 _,_ 024 (4.3–5.9 _×_,
against 1.74 _×_ ); the IID best within 2,048 draws, 0 _._ 67, is passed after 22 steps, where the compute efficiency
exceeds 93. The five temperatures end close to each other compared with their lead over IID sampling: at
_C_ = 1 _,_ 024 they are within 0.27 of each other on 2239F and 0.31 on 2223E. The bans do not close the gap:
their mean best after 1,024 answers, 1 _._ 03 on 2239F and 0 _._ 96 on 2223E, is below every temperature.

103

[︁

( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)

**(a)**

1.0

0.5

0.0

−0.5

**(e)**

1.0

0.5

0.0

−0.5

![](../images/source-p104-1.png)

2 16 128 1,024
IID answers _C_

2 16 128 1,024
IID answers _C_

![](../images/source-p104-2.png)

10 [5] 10 [6] 10 [7] 10 [8]

Mean cumulative

tokens

10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

![](../images/source-p104-3.png)

50k 60k
Mean tokens /

request

40k
Mean tokens /

request

![](../images/source-p104-4.png)

50k 60k
Mean tokens /

request

40k
Mean tokens /

request

**(c)**

−0.2

−0.4

**(g)**

−0.5

−0.6

**(b)**

1.0

0.5

0.0

−0.5

**(f)**

1.0

0.5

0.0

−0.5

**(d)**

0.8

0.6

0.4

**(h)**

0.44

0.42

0.40

0.38

![](../images/source-p104-5.png)
