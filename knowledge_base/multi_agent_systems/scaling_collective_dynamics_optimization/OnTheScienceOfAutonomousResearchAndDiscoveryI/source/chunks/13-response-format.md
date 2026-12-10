# Response format

## Response format

First explain the rationale in a few sentences for legibility. Then emit exactly one fenced `python` code block containing
the complete source. Emit nothing after the code block. Do not emit patches, partial snippets, tests, examples, or
additional code blocks.

![](../images/source-p62-1.png)

![](../images/source-p62-2.png)

![](../images/source-p62-3.png)

62

![](../images/source-p63-1.png)

![](../images/source-p63-2.png)

**C.2** **Circle-packing with variable dimension**

Circle-packing is a classical geometric optimization problem that was popularized by Novikov et al. (2025) as
a canonical hill-climbing task. The task is to fully enclose _n_ non-overlapping circles within the unit square so
as to maximize the sum of the circles’ radii. While Novikov et al. (2025) considered the problem at a fixed
_n_ = 26 and _n_ = 32, making both algorithmic search and hardcoding possible solutions, we consider a variant
of the problem where we score each circle-packing algorithm across an evaluation set _N_ eval. The evaluation
set contains all 1 _≤_ _n ≤_ 8, and eight stratified values each from [9 _,_ 64] and [65 _,_ 256]. The agent knows these
ranges but not the 16 larger values.

**Program space.** Each candidate program is a function construct_packing(n) that accepts an integer _n_ and
outputs a set of _n_ qualifying circle radii and centers. The UTF-8 source code of the solution must not exceed
32 KiB, and the execution time must not exceed 2 CPU-seconds per _n_, nor 16 CPU-seconds in total.

**Landscape.** A solution returned by a candidate program, _x_ ( _n_ ), is valid iff it does not exceed the file size limit,
it compiles and runs, it does not exceed the CPU time limit, and the returned circles are non-overlapping and
fully enclosed within the unit square. Define the candidate score _Sx_ ( _n_ ) to be the sum of radii of a submitted
solution. Define _S_ base( _n_ ) to be the score of a simple public baseline solution (Figure 30). The total candidate
reward is

1
_R_ ( _x_ ) =
_|N_ eval _|_

∑︂

_n∈N_ eval

_Sx_ ( _n_ )
**1** [ _x_ ( _n_ ) is valid] _·_
_S_ base( _n_ )

where **1** is the indicator function. Thus the baseline reward is 1 by construction.

**Sampler.** Every request is a single stateless prompt with no system prompt, and the template is the same for
all three models and all efforts. All prompts begin with a fixed task description (Prompt C.2.1) which specifies
the problem statement, solution format, and reward objective. The static (memoryless) harness was frozen
from the Metropolis cold start and is used verbatim, so it keeps the wording about iterations and rejections
even though the static harness gives no feedback. The Metropolis harness first sends the static harness prompt
(Prompt C.2.2), then switches to the Metropolis continuation prompt (Prompt C.2.4) as soon as the first

valid solution is generated. Note that at each iteration the searching agent receives feedback only in _R_ ( _x_ ),
and does not receive per- _n_ scores. Proposal-reward distributions of both harnesses are shown in Figure 29.

63

None / Minimal Low Medium High Xhigh

1.10

1.00

0.90

1.10

1.05

1.00

0.95

1.100

1.090

1.080

Reasoning effort

1.10

1.00

0.90

1.10

1.05

1.00

0.95

1.100

1.090

1.080

![](../images/source-p64-1.png)

5k 10k 20k 50k
Mean tokens /

request

5k 10k 20k 50k
Mean tokens /

request

5k 10k 20k 50k
Mean tokens /

request

![](../images/source-p64-2.png)

5k 10k 20k 50k
Mean tokens /

request

5k 10k 20k 50k
Mean tokens /

request

5k 10k 20k 50k
Mean tokens /

request

**(c)**

1.0

0.8

0.6

**(g)**

1.0

0.8

0.6

**(k)**

1.0

0.8

0.6

**(d)**

0.1

0.01

0.001

**(h)**

0.1

0.01

0.001

**(l)**

0.1

0.01

0.001

|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|
||||||
||||||
|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|
||||||
||||||
|||2<br>16<br>128<br>1,0<br>IID requests_C_|2<br>16<br>128<br>1,0<br>IID requests_C_|2<br>16<br>128<br>1,0<br>IID requests_C_|

|)|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||
|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|
|||||
|||||
|104<br>1<br>Mea<br>**)**|104<br>1<br>Mea<br>**)**|05<br>106<br>107<br>n cumulative<br>tokens|05<br>106<br>107<br>n cumulative<br>tokens|
|||||
|||||
|104<br>1<br>Mea|104<br>1<br>Mea|05<br>106<br>107<br>n cumulative<br>tokens|05<br>106<br>107<br>n cumulative<br>tokens|

![](../images/source-p64-3.png)

![](../images/source-p64-4.png)

![](../images/source-p64-5.png)

![](../images/source-p64-6.png)

**Figure 28** Reward behavior for circle-packing with memoryless harness, across models (rows) and reasoning effort
levels (colors). The first and second columns show best-reward curves across effort levels; the first column compares at
fixed number of proposals, while the second column compares at fixed compute. The third and fourth columns show
summary statistics of the reward histogram (mean and variance, respectively) as a function of effort. Solid lines denote
the baseline direct prompt, whereas dashed lines denote the diversity prompt, which forbids packings constructed from
regular lattices.

64

**(a)** **Muse Spark 1.3**

60

40

20

0

0.8 0.9 1.0 1.1
Reward

**(d)**

10.0

7.5

5.0

2.5

0.0

0.8 0.9 1.0 1.1
Reward

**(g)**

**(b)** **GPT-6 Luna**

40

20

0

0.8 0.9 1.0 1.1
Reward

**(e)**

15

10

5

0

0.8 0.9 1.0 1.1
Reward

**(h)**

**(c)** **Claude Opus 5.5**

150

100

50

0

1.00 1.04 1.08
Reward

**(f)**

100

50

0

1.00 1.04 1.08
Reward

Reasoning effort

None / Minimal
Low
Medium
High
Xhigh

Reasoning effort

None / Minimal
Low
Medium
High
Xhigh

|Medium|Col2|
|---|---|
|Medium||
|||
|||
|||

|Medium|Col2|
|---|---|
|~~Medium~~||
|||
|||
|||

|Col1|Me|dium|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||

![](../images/source-p65-1.png)

![](../images/source-p65-2.png)

1.00 1.04 1.08
Reward

|Col1|No|t run|Col4|
|---|---|---|---|
|||||

1.00 1.04 1.08
Reward

**(i)**
150

100

50

0

**(l)**

IID prompt

Direct
Diversity

![](../images/source-p65-3.png)

![](../images/source-p65-4.png)

0.8 0.9 1.0 1.1
Reward

30

20

10

0

![](../images/source-p65-5.png)

![](../images/source-p65-6.png)

0.8 0.9 1.0 1.1
Reward

30

20

10

0

40

30

20

10

0

30

20

10

0

Metropolis
temperature

_T_ = 0
_T_ = 0.1

|)|Col2|
|---|---|
|High<br>||
|~~highest~~~~_T_ = 0.1~~||
|||
|||
|||
|||

|)|Col2|
|---|---|
|High<br>||
|highest_T_ = 0.1||
|||
|||
|||

0.8 0.9 1.0 1.1
Reward

0.8 0.9 1.0 1.1
Reward

**Figure 29** Reward histograms for circle-packing (analog of Figure 25), across models (columns). The first row compares
reasoning effort levels for the memoryless harness with the direct prompt. Second row is the same, but using the
diversity prompt, which forbids packings constructed from regular lattices. The third row compares the direct and
diversity prompts at medium reasoning effort. The final row compares two different temperatures for the Metropolis
harness, where rewards are collected along and across trajectories.

65

![](../images/source-p66-1.png)

**Figure 30** The public baseline solution for circle-packing, depicted for _n_ = 5 _,_ 13 _,_ 26 _,_ 55 circles. It constructs a balanced
row layout: it tries row counts within three of round( ~~_[√]_~~ _n_ ), distributes _n_ points evenly across those rows, and gives
every circle the largest common radius allowed by walls and pair distances.

1.10

1.05

1.00

0.95

0.04

0.03

0.02

0.01

0

1

0.75

0.5

0.25

0

|)|Col2|Low reasonin GPT-6 Luna|
|---|---|---|
||||
||||
||||
|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|
||||
||||
||||
||||
|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|
||||
||||
||||
||||
||||

2 16 128 1,024
Proposals _s_

1.10

1.05

1.00

0.95

0.04

0.03

0.02

0.01

0

|)|Col2|High reasonin GPT-6 Luna|
|---|---|---|
||||
||||
||||
|2<br>16<br>128<br>Proposals_s_<br>|2<br>16<br>128<br>Proposals_s_<br>|2<br>16<br>128<br>Proposals_s_<br>|

2 16 128 1,024
Proposals _s_

**(j)**

1

0.75

0.5

0.25

0

2 16 128 1,024
Proposals _s_

**Muse Spark 1.3**
**(c)** Low reasoning
1.10

1.05

1.00

0.95

0.90

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||
|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|

**(g)**

0.04

0.03

0.02

0.01

0

2 16 128 1,024
Proposals _s_

**(k)**

1

0.75

0.5

0.25

0

2 16 128 1,024
Proposals _s_

**Muse Spark 1.3**
**(d)** High reasoning
1.10

1.05

1.00

0.95

0.90

2 16 128 1,024
Proposals _s_

**(h)**

0.04

0.03

0.02

0.01

0

2 16 128 1,024
Proposals _s_

**(l)**

1

0.75

0.5

0.25

0

2 16 128 1,024
Proposals _s_

![](../images/source-p66-2.png)

![](../images/source-p66-3.png)

_T_ = 0.001

_T_ = 0.003

![](../images/source-p66-4.png)

![](../images/source-p66-5.png)

incumbent

best so far

Metropolis _T_

_T_ = 0

_T_ = 0.0003

_T_ = 0.01

_T_ = 0.1

![](../images/source-p66-6.png)

![](../images/source-p66-7.png)

![](../images/source-p66-8.png)

**Figure 31** Metropolis dynamics in circle-packing (analog of Figure 24) as a function of number of proposals, across
model–effort pairs (columns) and harness temperatures (colors). (A proposal does not need to succeed the incumbent
to count as a Metropolis step.) The first row shows reward curves; solid lines show incumbents’ mean reward, and
dashed lines show the best reward. The second row tracks the gap between the incumbent mean and the best reward;
since high temperature incurs more proposal variance and allows for suboptimal incumbents, the gap increases with
temperature and with steps. The final row shows acceptance rates (the proportion of incumbents that are succeeded
by the next proposal).

66

Metropolis _T_ 0 0.0003 0.001 0.003 0.01 0.1

high effort

|Mus<br>low effort|Col2|Col3|
|---|---|---|
||||
||||
||||
||||

**(g)**

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

0.989 1.091

**(d)**

2 16 128 1,024
Compute _C_

**(h)**

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

0.954 1.050

high effort

2 16 128 1,024
Compute _C_

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

1.036 1.073

0.05

0.00

−0.05

−0.10

|)|Col2|Col3|
|---|---|---|
||||
||||
||||
|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|

**(e)**

10 [2]

10 [1]

1

10 [−1]

low effort

Compute _C_

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

0.688 1.051

![](../images/source-p67-1.png)

![](../images/source-p67-2.png)

![](../images/source-p67-3.png)

![](../images/source-p67-4.png)

![](../images/source-p67-5.png)

**Figure 32** Metropolis harness vs. memoryless harness for circle-packing (analog of Figure 6), across model–effort pairs
(columns). The first row shows the absolute gap between the best rewards of each harness; bands are _±_ 1 standard

deviation across Metropolis walkers. The second row shows compute efficiency as a function of reward level, where the
optimal-temperature Metropolis walker is chosen separately for each reward level. We find that Muse anchors too
strongly to incumbents at all temperatures, and insufficiently explores the reward landscape (Section E.1).

![](../images/source-p67-6.png)

![](../images/source-p67-7.png)

**Figure 33** Baseline programs for two tasks of Section C: best fit for bin packing (left) and global absolute-magnitude
scoring for DINOv3 pruning (right).

67

**C.2.1** **Prompts**

The Direct (Baseline) request concatenates the task context (Prompt C.2.1) and IID prompt (Prompt C.2.2).
The Diversity (Non-lattice) request appends Prompt C.2.3 to that complete request. The Metropolis cold
start uses the Direct request; subsequent requests concatenate the same task context and the continuation
template (Prompt C.2.4).

![](../images/source-p68-1.png)

![](../images/source-p68-2.png)

68

![](../images/source-p69-1.png)

![](../images/source-p69-2.png)

**C.3** **Network pruning on DINOv3**

**DINOv3-pruning** is a blind post-training weight sparsification search on a frozen DINOv3-small backbone.
The goal is to return one Python function importance, given inputs in Table 3, that defines the importance
function of weights (higher = more likely to be kept). The evaluation code then does global top- _k_ pruning
keeping exactly the highest percentage (by default 50%), which a deterministic GPU evaluator then scores on
a hidden downstream classifier over ImageNet splits. At each iteration, the searching agent gets feedback
from only the scalar cross-entropy loss of the pruned network. Two reward metrics may be tracked by such a
pruned network: the top-1 downstream classification loss, as well as the cross-entropy loss.

During search, only tuning cross-entropy is used to select candidates whereas top-1 accuracy is a private
metric we track. For each image _xi_, we extract and _ℓ_ 2-normalize the final-layer CLS representation of the
pruned DINOv3 backbone,

CLSpruned( _xi_ )
_fi_ = _∥_ CLSpruned( _xi_ ) _∥_ 2

_._

We convert these features into class predictions using a frozen cosine-prototype classifier constructed before

the search: each class prototype _pc_ is the normalized mean of the dense backbone’s normalized features for
the head-training images in class _c_ . The logit for class _c_ is

_zic_ = _αfi_ _[⊤][p][c][,]_

where the global scale _α ∈{_ 1 _,_ 2 _,_ 4 _,_ 8 _,_ 16 _,_ 32 _,_ 64 _,_ 128 _}_ is selected once by minimizing the dense model’s crossentropy on a disjoint head-validation split. Both the prototypes and _α_ are then held fixed throughout the hill
climb. Finally, both the number of non-import, non-docstring Python statements and the physical lines they
occupy must be strictly less than 50 (Prompt C.3.1).

69

**Input** **Description**

weights Dict of copies of the _∼_ 72 weight matrices allowed to prune (name
_→_ Tensor). Program candidates inspect values/shapes/names to
score importance.
backbone Fresh complete copy of the frozen DINOv3-small model in eval
mode (including non-prunable layers). Program candidates can
run forwards and inspect activations/gradients.
synthetic_inputs Single fixed random tensor to feed the backbone. Not a real
ImageNet image.
seed integer value for random seeds.

**Table 3** Input space for DINO pruning task. Each candidate program is a function that receives the above inputs and
returns importance of each weight.

**(d)**

2

1

**(h)**

2

1

0.5

**(l)**

1

None / Minimal Low Medium High Xhigh

**(c)**

**(a)**

6

4

**(e)**

6

4

**(i)**

4

3

Reasoning effort

**(b)**

6

4

2 16 128 1,024
IID requests _C_

**(f)**

6

4

![](../images/source-p70-1.png)

![](../images/source-p70-2.png)

2 16 128 1,024
IID requests _C_

2 16 128 1,024
IID requests _C_

![](../images/source-p70-3.png)

2k 5k 10k 20k
Mean tokens /

request

1k 2k 5k 10k
Mean tokens /

request

5k 10k 20k
Mean tokens /

request

![](../images/source-p70-4.png)

2k 5k 10k 20k
Mean tokens /

request

1k 2k 5k 10k
Mean tokens /

request

5k 10k 20k
Mean tokens /

request

10 [−1]

10 [−2]

10 [−3]

![](../images/source-p70-5.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

6

5

4

**(g)**

6.5

6.0

5.5

5.0

**(k)**

5.5

5.0

4.5

![](../images/source-p70-6.png)

10 [3] 10 [5] 10 [7]

Mean cumulative

tokens

**(j)**

4

3

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

![](../images/source-p70-7.png)

![](../images/source-p70-8.png)

![](../images/source-p70-9.png)

![](../images/source-p70-10.png)

![](../images/source-p70-11.png)

![](../images/source-p70-12.png)

**Figure 34** Reasoning and prompt effects in memoryless DINOv3 pruning. Rows show Muse Spark 1.3, GPT-6 Luna
and Claude Opus 5.5. Columns show the mean per-run best cross-entropy versus IID requests (a, e, i) and versus
mean cumulative tokens (b, f, j), and the mean (c, g, k) and variance (d, h, l) of the proposal loss versus mean tokens
per request; lower loss is better. Color denotes reasoning effort; the Baseline prompt uses solid curves and circles, the
Avoid Wanda prompt dashed curves and triangles. Bars are 95% bootstrap intervals over runs.

70

**(a)** **Muse Spark 1.3**

10.0

7.5

5.0

2.5

0.0

−6 −4 −2
Reward

**(d)**

0.4

0.2

0.0

−6 −4 −2
Reward

**(b)** **GPT-6 Luna**

15

10

5

0

−6 −4 −2
Reward

**(e)**

2

1

0

−6 −4 −2
Reward

**(c)** **Claude Opus 5.5**

20

15

10

5

0

−6 −4 −2
Reward

**(f)**

6

4

2

0

−6 −4 −2
Reward

Reasoning effort

None / Minimal
Low
Medium
High
Xhigh

Reasoning effort

None / Minimal
Low
Medium
High
Xhigh

|)|Col2|
|---|---|
|Medium||
|||
|||
|||
|||

|)|Col2|
|---|---|
||~~Medium~~|
|||
|||
|||

|)|Col2|Col3|Col4|
|---|---|---|---|
||Medium|||
|||||
|||||
|||||
|||||

![](../images/source-p71-1.png)

![](../images/source-p71-2.png)

−6 −4 −2
Reward

|High|Col2|Col3|Col4|
|---|---|---|---|
|highest|_T_ = 1|||
|||||
|||||

−6 −4 −2
Reward

![](../images/source-p71-3.png)

![](../images/source-p71-4.png)

10.0

7.5

5.0

2.5

0.0

**(j)**

2.0

1.5

1.0

0.5

0.0

−6 −4 −2
Reward

−6 −4 −2
Reward

![](../images/source-p71-5.png)

![](../images/source-p71-6.png)

15

10

5

0

**(k)**

1.0

0.5

0.0

20

15

10

5

0

**(l)**

3

2

1

0

IID prompt

Direct
Diversity

−6 −4 −2
Reward

−6 −4 −2
Reward

Metropolis
temperature

_T_ = 0
_T_ = 1

![](../images/source-p71-7.png)

![](../images/source-p71-8.png)

**Figure 35** Distribution of proposal rewards (negative cross-entropy) in DINOv3 pruning, in the format of Figure 25.
Columns show Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Rows show Baseline-prompt (Direct) IID sampling
at each reasoning effort (first row), Baseline versus Avoid Wanda (Diversity) prompt at medium effort (third row),
Avoid-Wanda-prompt IID sampling at each effort (second row), and proposals of the Metropolis harness at high effort
at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (fourth row). Each histogram pools all valid proposals of 32
runs over their first 1024 requests or Metropolis calls. Histograms (density, linear _y_ ) share one bin width, 0 _._ 05 nats,
and are normalized over all valid proposals, including those below the plotted range (up to 39% of an arm).

71

Mean retained-incumbent reward Mean best-so-far reward ̂ _R_ ( _s_ )

Best–incumbent separation

Metropolis _T_

0 1/16 1/4 1

**Muse Spark 1.3**
Low reasoning

**(a)**

−2

−3

−4

−5

**Muse Spark 1.3**
High reasoning

**(b)**

−2

−3

−4

−5

**GPT-6 Luna**

Low reasoning

**GPT-6 Luna**

High reasoning

**Claude Opus 5.5**
High reasoning

**(f)**

−2

−3

−4

−5

**(d)**

−2

−3

−4

−5

**(j)**

1.0

0.5

0.0

4 64 1,024 4 64 1,024
Metropolis steps _s_

**Claude Opus 5.5**
Low reasoning

**(e)**

−2

−3

−4

−5

![](../images/source-p72-1.png)

**(k)**

1.0

0.5

0.0

**(c)**

−2

−3

−4

−5

**(i)**

1.5

1.0

0.5

0.0

![](../images/source-p72-2.png)

**(g)**

0.6
0.4
0.2
0.0

**(m)**

1
0.75
0.5
0.25
0

![](../images/source-p72-3.png)

4 64 1,024 4 64 1,024
Metropolis steps _s_

**(h)**

0.6

0.4

0.2

0.0

4 64 1,024 4 64 1,024
Metropolis steps _s_

![](../images/source-p72-4.png)

**(n)**
1
0.75
0.5
0.25
0
0 512 1,024

![](../images/source-p72-5.png)

![](../images/source-p72-6.png)

**(o)**
1
0.75
0.5
0.25
0

![](../images/source-p72-7.png)

Metropolis steps _s_

**(l)**

3

2

1

0

4 64 1,024 4 64 1,024
Metropolis steps _s_

![](../images/source-p72-8.png)

![](../images/source-p72-9.png)

![](../images/source-p72-10.png)

![](../images/source-p72-11.png)

0 512 1,024 0 512
Committed proposal steps _s_

**(p)**
1
0.75
0.5
0.25
0
0 512 1,024

![](../images/source-p72-12.png)

**(q)**
1
0.75
0.5
0.25
0

![](../images/source-p72-13.png)

![](../images/source-p72-14.png)

![](../images/source-p72-15.png)

0 512 1,024 0 512
Committed proposal steps _s_

**(r)**
1
0.75
0.5
0.25
0
0 512 1,024

![](../images/source-p72-16.png)

![](../images/source-p72-17.png)

![](../images/source-p72-18.png)

0 512 1,024 0 512
Committed proposal steps _s_

**Figure 36** Metropolis dynamics in DINOv3 pruning. Column pairs show Muse Spark 1.3, GPT-6 Luna and Claude
Opus 5.5 at low and high reasoning effort. Colors denote temperature _T_, with _T_ = 0 dashed. Reward is the negative
cross-entropy. (a–f) Mean retained-incumbent reward (solid), mean best-so-far reward _R_ [ˆ] ( _s_ ) (dashed, open markers)
and their separation (shaded). (g–l) Best–incumbent gap ∆inc( _s_ ). (m–r) Acceptance rate (trailing 16-step mean)
versus committed proposal steps _s_ .

72

Metropolis _T_ 0 1/16 1/4 1

**Muse Spark 1.3** **GPT-6 Luna**

**(a)**

1.6

0.8

0.0

**(e)**

32

8

2

Low

2 16 128 1,024
Valid steps _C_

2 16 128 1,024
Valid steps _C_

**(b)**

1.2

0.6

0.0

**(f)**

128

32

8

2

High

2 16 128 1,024
Valid steps _C_

2 16 128 1,024
Valid steps _C_

**(c)**
1

0

−1

**(g)**

2

1

2 [−1]

2 [−2]

2 [−3]

Low

2 16 128 1,024
Valid steps _C_

2 16 128 1,024
Valid steps _C_

**(d)**

1.2

0.6

0.0

**(h)**
32

8

2

High

2 16 128 1,024
Valid steps _C_

2 16 128 1,024
Valid steps _C_

![](../images/source-p73-1.png)

![](../images/source-p73-2.png)

![](../images/source-p73-3.png)

![](../images/source-p73-4.png)

![](../images/source-p73-5.png)

![](../images/source-p73-6.png)

![](../images/source-p73-7.png)

![](../images/source-p73-8.png)

**Figure 37** Metropolis harness versus Direct IID sampling on DINOv3 pruning for Muse Spark 1.3 (a, b, e, f) and
GPT-6 Luna (c, d, g, h) at low and high reasoning effort; colors and line styles denote the Metropolis temperature.
(a–d) Reward gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ), with reward the negative cross-entropy; bands are _±_ 1 standard error

over runs. (e–h) Compute efficiency _C_ IID( _R_ [ˆ] ) _/C_, where _C_ IID( _R_ [ˆ] ) is the number of IID responses needed to match the
Metropolis reward at compute _C_ . Dots mark the horizon reached by all 32 runs.

Proposal-reward distributions of the IID and Metropolis harnesses are shown in Figure 35.

Figure 37 applies the bin-packing comparison of Figure 6 to the pruning cross-entropy objective, using the
Baseline IID prompt of Figure 34.

73

None / Minimal Low Medium High Xhigh

**(a)**

0.8

0.6

**(e)**

0.8

0.6

**(i)**

0.8

0.7

0.6

Reasoning effort

**(b)**

0.8

0.6

2 16 128 1,024
IID requests _C_

**(f)**

0.8

0.6

![](../images/source-p74-1.png)

![](../images/source-p74-2.png)

![](../images/source-p74-3.png)

![](../images/source-p74-4.png)

**(j)**
0.8

0.7

0.6

2 16 128 1,024
IID requests _C_

![](../images/source-p74-5.png)

2k 5k 10k 20k
Mean tokens /

request

1k 2k 5k 10k
Mean tokens /

request

5k 10k 20k
Mean tokens /

request

![](../images/source-p74-6.png)

2k 5k 10k 20k
Mean tokens /

request

1k 2k 5k 10k
Mean tokens /

request

5k 10k 20k
Mean tokens /

request

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

**(d)**

0.02

0.01

0.005

**(h)**

0.01

0.005

**(l)**

10 [−2]

10 [−3]

10 [−4]

10 [−5]

**(c)**

0.9

0.8

**(g)**

0.95

0.90

0.85

**(k)**

0.84

0.82

0.80

0.78

0.76

2 16 128 1,024
IID requests _C_

10 [3] 10 [5] 10 [7]

Mean cumulative

tokens

![](../images/source-p74-7.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens

![](../images/source-p74-8.png)

![](../images/source-p74-9.png)

![](../images/source-p74-10.png)
