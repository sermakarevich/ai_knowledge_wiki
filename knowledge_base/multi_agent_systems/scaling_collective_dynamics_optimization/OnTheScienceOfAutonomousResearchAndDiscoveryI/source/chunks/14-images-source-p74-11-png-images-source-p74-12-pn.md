# ![](../images/source-p74-11.png) ![](../images/source-p74-12.png) **Figure 38** As Figure

![](../images/source-p74-11.png)

![](../images/source-p74-12.png)

**Figure 38** As Figure 34, with top-1 classification loss (one minus accuracy) in place of cross-entropy.

74

1.0

low reasoning high reasoning

0.5

0.0

**(d)**

1.0

0.5

0.0

**(g)**

1.0

0.5

0.0

**(j)**

1.0

0.5

0.0

|Col1|tw = 128|
|---|---|
|||
|||
||__high<br>1/2 = 380<br>__low<br>1/2 = 534|

|Col1|tw = 256|Col3|
|---|---|---|
||||
||||
||__high<br>1/2 = 551<br>__low<br>1/2 = 623||

|Col1|tw = 512|Col3|
|---|---|---|
||||
||||
||__low<br>1/2 > 505<br>__high<br>1/2 > 503||

1 16 256 1,024
Valid-response lag __ + 1

**(e)**

1 16 256 1,024
Valid-response lag __ + 1

**(f)**

1 16 256 1,024
Valid-response lag __ + 1

|Col1|Col2|
|---|---|
|||
||__high<br>1/2 = 113<br>__low<br>1/2 = 541|

|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 239<br>__low<br>1/2 = 759||

|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 393<br>__low<br>1/2 > 508||

1 16 256 1,024
Valid-response lag __ + 1

**(h)**

1 16 256 1,024
Valid-response lag __ + 1

**(i)**

1 16 256 1,024
Valid-response lag __ + 1

|Col1|Col2|
|---|---|
|||
||__high<br>1/2 = 90<br>__low<br>1/2 = 177|

|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 67<br>__low<br>1/2 = 287||

|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 114<br>__low<br>1/2 = 310||

1 16 256 1,024
Valid-response lag __ + 1

**(k)**

1 16 256 1,024
Valid-response lag __ + 1

**(l)**

1 16 256 1,024
Valid-response lag __ + 1

|Col1|Col2|
|---|---|
||~~__~~low<br>1/2 = 5.5<br>__high<br>1/2 = 11|
|||

|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 6.9<br>__low<br>1/2 = 14||

|Col1|Col2|Col3|
|---|---|---|
||~~__low~~<br>1/2 = 4.1<br>__high<br>1/2 = 16||
||||

1 16 256 1,024
Valid-response lag __ + 1

1 16 256 1,024
Valid-response lag __ + 1

1 16 256 1,024
Valid-response lag __ + 1

**Figure 39** Two-time behavioral memory of GPT-6 Luna DINOv3-pruning Metropolis walkers at low (dark purple) and
high (yellow-green) reasoning effort, versus lag _τ_ in valid responses. Rows show temperature _T_ and columns waiting
time _tw_ . The memory is _M_ ( _tw, τ_ ) = max(0 _, D× −_ _D_ self ) _/D×_ ( _tw, tw_ ), with _D_ self the behavioral distance (Equation (24)),
i.e. the fraction of mask elements in which a walker differs from itself _τ_ steps later and _D×_ the same fraction between
different walkers. Shading is a pointwise 95% jackknife band over walkers. Horizontal dashed lines mark _M_ = 1 _/_ 2 and
colored dotted lines the first crossing _τ_ 1 _/_ 2, given in the panel labels (censored where not reached). Gray dashed lines
mark the horizon shared by all 32 walkers.

75

**C.3.1** **Prompts**

The Direct (Baseline) request concatenates the task context (Prompt C.3.1) and IID prompt (Prompt C.3.2).
The Diversity (Avoid Wanda) request appends Prompt C.3.3 to that complete request. The literal first-proposal
chain block is retained in every IID request, including its wording about a single-chain search.

![](../images/source-p76-1.png)

![](../images/source-p76-2.png)

76

**C.4** **Matrix multiplication**

We specify the task in the format of Section 2.3.1: program space _X_, landscape _R_ ( _x_ ) and sampler _πA_ ( _· |_ Γ( _t−_ 1) ).
The agent writes GPU code for one fixed problem, _Y_ = _AB_ for two contiguous 4096 _×_ 4096 float32 matrices
on an NVIDIA H100 80GB HBM3 (PyTorch 2.9.1+cu128, Triton 3.5.1), and is rewarded for beating eager
PyTorch while reproducing the FP32 product.

**Program space.** Each program _x_ is a self-contained Python module, the single code block of the response, defining a module-level class ModelNew(torch.nn.Module) with an argument-free constructor and forward(self,
A, B) returning _Y_ . The product must be computed by custom Triton kernels defined at module scope.
PyTorch may be used only for output allocation and tensor metadata; a static source check rejects matmul,
mm, einsum, linear and related operations, the @ operator, tensor arithmetic methods and dynamic lookup
of these. Tiling, memory layout, launch configuration, number of kernels, autotuning and the numerical
scheme (plain FP32, or TF32/BF16 tensor-core products with precision splitting) are allowed. Shape, dtype,
layout, operation and device are fixed; the prompt states the GPU model, library versions and per-block
shared-memory limit, all read from the runtime.

**Landscape.** A program is valid if it passes the source check, compiles, finishes within the evaluation deadline
and passes the correctness test. The test draws one fresh hidden input pair from each of five disclosed families:
uniform on [0 _,_ 1), uniform on [ _−_ 1 _,_ 1) (signed-uniform), standard normal, scale-balanced signed-uniform
( _A ×_ 10 _[−]_ [2], _B ×_ 10 [2] ), and signed-uniform with periodic zero rows of _A_ and columns of _B_ . The output must be

finite, match the reference shape, dtype and device, use fresh storage aliasing no input or earlier output, leave
the inputs unchanged, and satisfy max _|Yx −_ _Y_ ref _|/_ max _|Y_ ref _| ≤_ 10 _[−]_ [4], where _Y_ ref is eager torch.matmul with
TF32 disabled. These output checks are repeated on every timed call. For a valid program

_R_ ( _x_ ) = 1 _−_ _[t][x]_

_t_ ref

_,_ (44)

where _tx_ and _t_ ref are median CUDA-event times over 20 timed candidate/reference pairs, after 5 warm-up
pairs, each pair run in randomized order on matched fresh signed-uniform inputs. Higher is better and _R <_ 1:
the reference scores _R_ _≈_ 0, and slower correct programs have arbitrarily negative reward ( _R_ = _−_ 9 is ten
times slower). Invalid programs are recorded and their tokens counted, but they receive no reward rather
than zero. Similarly to fresh-stream bin packing, the landscape is noisy: fresh hidden inputs and timing
fluctuations make repeated evaluations of the same _x_ differ slightly. IID runs draw test inputs fresh per
candidate; Metropolis runs derive them from (seed, attempt index), so walkers with the same seed see the
same inputs at the same attempt across temperatures.

**Sampler.** Γ0 is the task prompt, which states everything above, followed by a response format asking for
a short rationale and one Python code block. The system prompt is empty and there are no algorithmic
hints. We use two harnesses. In the _memoryless_ _IID_ harness Γ( _t_ ) = Γ0, so requests are independent draws
from _πA_ ( _· |_ Γ0). Direct uses the task prompt alone; Diversity appends a constraint forbidding one or two
named approaches that make up one model- and effort-specific dominant strategy (direct FP32 arithmetic,
native TF32x3, manual or compensated TF32 splitting, or BF16 splitting), including behaviorally equivalent
variants. In the _Metropolis_ harness Γ( _t_ ) = Γ0 + Γfeedback( _t_ ), where Γfeedback( _t_ ) holds the source and measured
reward of the current accepted program and a fixed note that a Metropolis rule is applied, that the incumbent
need not be the best program so far, and that the agent may improve it or try a different approach. It
contains neither _T_, the attempt history, nor errors from invalid attempts. Each seed starts from the first
valid response to Γ0, shared by all _T_ _∈{_ 0 _,_ 0 _._ 2 _, . . .,_ 1 _}_ and counted as the first valid step. A valid proposal is
accepted by Equation (4) on raw rewards, ties included; invalid proposals leave the incumbent unchanged
and are not counted as steps. There are 32 walkers per temperature, each with a target of 1 _,_ 024 valid steps.
The Metropolis runs in this paper use Muse Spark 1.3 at medium effort (Figures 6 and 41, Figure 8), GPT-6
Luna at medium (Figure 41) and high effort (Figure 14), and Claude Opus 5.5 at low effort (Figure 41).
Sampling temperature is explicitly 1.0 for Muse Spark 1.3 and omitted for Claude Opus 5.5 and GPT-6 Luna;
output-token caps are 48k, 128k and 64k respectively, and observed horizons differ.

Figure 40 uses the memoryless IID harness with Direct and Diversity prompts. Diversity restrictions are
model- and effort-specific and exclude one or two common strategy families. At each effort we select one
whole compatible family by its mean raw best reward at the largest completed-request budget shared by

77

![](../images/source-p78-1.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

output tokens

10 [3] 10 [4] 10 [5] 10 [6]

Mean cumulative

output tokens

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

output tokens

None / Minimal Low Medium High Xhigh

**(a)**

0.8

0.6

0.4

0.2

0.0

**(e)**

0.8

0.6

0.4

0.2

0.0

**(i)**

0.8

0.6

0.4

0.2

0.0

Reasoning effort

**(b)**
0.8

0.6

0.4

0.2

0.0

2 16 128 1,024
Valid IID requests _C_

**(f)**
0.8

0.6

0.4

0.2

0.0

2 16 128 1,024
Valid IID requests _C_

**(j)**

0.8

0.6

0.4

0.2

0.0

2 16 128 1,024
Valid IID requests _C_

**(d)**

0.7
0.6

0.5

0.4

2,000 5,000 20,000
Mean output tokens /

valid request

**(h)**

1

0.5

0.2

0.1

1,000 5,000
Mean output tokens /

valid request

**(l)**

0.5

0.2

0.1

10 [4] 10 [5]

Mean output tokens /

valid request

**(c)**

0.6

0.4

0.2

0.0

−0.2

−0.4

2,000 5,000 20,000
Mean output tokens /

valid request

**(g)**

0.2
0.0

−0.2
−0.4
−0.6
−0.8

1,000 5,000
Mean output tokens /

valid request

**(k)**

0.8

0.6

0.4

0.2

0.0

−0.2

10 [4] 10 [5]

Mean output tokens /

valid request

![](../images/source-p78-2.png)

![](../images/source-p78-3.png)

![](../images/source-p78-4.png)

![](../images/source-p78-5.png)

![](../images/source-p78-6.png)

![](../images/source-p78-7.png)

![](../images/source-p78-8.png)

![](../images/source-p78-9.png)

![](../images/source-p78-10.png)

![](../images/source-p78-11.png)

![](../images/source-p78-12.png)

**Figure 40** Reasoning and prompt effects in memoryless square matrix multiplication. Rows show Muse Spark 1.3,
GPT-6 Luna and Claude Opus 5.5. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus valid IID requests _C_ (a,
e, i) and versus mean cumulative output tokens (b, f, j), and the mean (c, g, k) and standard deviation (d, h, l) of the
proposal reward versus mean output tokens per valid request. Color denotes reasoning effort; the Direct prompt uses
solid curves and circles, the Diversity prompt dashed curves and triangles. Bars are 95% bootstrap intervals over runs.

the candidates, with numerical ties favoring fewer restrictions; its full own horizon is then plotted. This
is exploratory selection, not a pointwise envelope or a matched-horizon comparison. For Luna, the nativeTF32x3-only replacement wins at Low, Medium, and High; the original Diversity family wins at no reasoning
and XHigh. For Muse Medium, a compensated-TF32-only candidate wins against the two-strategy restriction.
Opus XHigh also has a single-restriction candidate. Summary connectors group prompt treatment, not identical
restriction text. The explicit Opus High exception uses the original Diversity family’s complete mean/variance
measurements and intervals, matching Medium’s original prompt-generation family, while keeping the selected
one-ban High performance curve. All settings share the benchmark, correctness requirements and 32-run
cohorts.

We maximize verified reward within each run, including its measured calibration, before averaging across

runs. Proposal moments exclude calibration and invalid completions, but completed-response counts and
measured output-token costs include invalid completions. The token panels count all generated output tokens,
including reasoning and excluding input tokens. Provider output totals already include reasoning, which
is not counted a second time. The token curve reuses the same reward observations at mean cumulative
output-token exposure, rather than imposing an equal-token stopping rule.

For the displayed proposal moments we apply the exploratory lower-tail sensitivity filter _R_ _<_ min _{Q_ 1 _−_
3( _Q_ 3 _−_ _Q_ 1) _, −_ 9 _}_ separately within each exact model/effort/prompt family; _Q_ 1 _, Q_ 3 are its empirical quartiles.
For matmul, _R < −_ 9 means a correct kernel takes more than ten times the reference runtime. This removes

78

**(a)** **Muse Spark 1.3**

15

10

5

0

−1.0 −0.5 0.0 0.5
Reward

**(d)**

8

6

4

2

0

−1.0 −0.5 0.0 0.5
Reward

10

5

0

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||Me|dium||||
|||||||
|||||||
|||||||

−1.0 −0.5 0.0 0.5
Reward

**(b)** **GPT-6 Luna**

40

20

0

−1.0 −0.5 0.0 0.5
Reward

**(e)**

10

5

0

−1.0 −0.5 0.0 0.5
Reward

**(c)** **Claude Opus 5.5**

15

10

5

0

−0.4 0.0 0.4 0.8
Reward

**(f)**

40

30

20

10

0

−0.4 0.0 0.4 0.8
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

![](../images/source-p79-1.png)

![](../images/source-p79-2.png)

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||||M|M|dium|
|||||||
|||||||
|||||||

−1.0 −0.5 0.0 0.5
Reward

|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||M<br>hi|edium<br>ghest_T_|= 1||
||||||
||||||
||||||

−1.0 −0.5 0.0 0.5
Reward

![](../images/source-p79-3.png)

![](../images/source-p79-4.png)

10

5

0

30

20

10

0

IID prompt

Direct
Diversity

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||Me|dium||||
|||||||
|||||||
|||||||

−0.4 0.0 0.4 0.8
Reward

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||Lo<br>hig|w<br>hest_T_ = 1||||
|||||||
|||||||
|||||||

−0.4 0.0 0.4 0.8
Reward

15

10

5

0

![](../images/source-p79-5.png)

![](../images/source-p79-6.png)

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||~~Me~~<br>hig|~~dium~~<br>hest_T_ =|1|||
|||||||
|||||||
|||||||

−1.0 −0.5 0.0 0.5
Reward

15

10

5

0

10

5

0

Metropolis
temperature

_T_ = 0
_T_ = 1

**Figure 41** Distribution of proposal rewards in square matrix multiplication, in the format of Figure 25. Columns show
Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Rows show Direct IID sampling at each reasoning effort (first
row), Direct versus Diversity prompt at medium effort (third row), Diversity-prompt IID sampling at each effort
(second row), and proposals of the Metropolis harness at the coldest and hottest temperature, _T_ = 0 and _T_ = 1, at

medium effort (low for Claude Opus 5.5; fourth row). The Diversity prompts are the model- and effort-specific families
of Figure 40; xhigh effort is shown for GPT-6 Luna only. IID histograms pool all valid responses of 32 runs over the
horizons of Figure 40. Metropolis histograms pool the first 1024 valid steps of 32 runs (Muse Spark 1.3, GPT-6 Luna)
or all recorded valid steps of 32 runs that stopped early (Claude Opus 5.5, 93–495 per run). Histograms (density, linear
_y_ ) share one bin width, 0 _._ 015 in reward, and are normalized over all valid proposals, including those below the plotted
range (at most 27% of an arm).

0.117% of displayed valid proposals, not established erroneous timings. All original rewards remain in the
archived data and best-record curves, and all measured output-token costs remain counted. The 5,000
whole-seed bootstrap resamples hold the filter and selected family fixed, so intervals are conditional and not
selection-adjusted. Bin packing uses the same numerical threshold with a different score: below _−_ 9 means

79

more than 9% excess bins over the volume lower bound. Its filtered moments exclude 4.23% overall and up
to 16.79% within one displayed family, so they do not represent the full valid-proposal distribution. These
comparisons remain preliminary sensitivity analyses, not compute-matched model rankings or independent
re-measurements.

Proposal-reward distributions of the IID and Metropolis harnesses are shown in Figure 41.

**C.4.1** **Prompts**

The Direct IID request is the task prompt alone (Prompt C.4.1), sent as one user message with an empty
system prompt for every model and effort. Underlined values are read from the runtime of the evaluation
GPU; all runs in this paper used the values shown. Diversity requests append a model- and effort-specific
constraint that excludes one or two named strategies, as described above. The first Metropolis request of a
walker is the task prompt alone; every later request appends the search-state block of Prompt C.4.2, the same
block as in bin packing.

![](../images/source-p80-1.png)

80

Before the code, explain your rationale in a few sentences for legibility. Then emit exactly one fenced `python` code block
containing the complete module. Do not emit patches, partial snippets, tests, usage examples, additional code blocks, or
anything after the code block.

![](../images/source-p81-1.png)

**C.5** **Protein design**

In **protein design**, the agent writes a program that returns a protein sequence, and the reward is the likelihood
of that sequence under a frozen protein language model. We specify the task in what follows.

**Program space.** Each program _x_ is a Python module that defines a function design(seed: int), which returns
a list with one string of 100 letters from the 20 amino-acid letters ACDEFGHIKLMNPQRSTVWY. Table 4
summarizes the interface, the allowed imports and the determinism check. The evaluator calls design(0), and
the program may construct and select its sequence with any algorithm it implements, for example with helper
functions, constants, loops or sequence templates. However, the program cannot call a protein model or the
evaluator, and a static source check rejects file access, networking, subprocesses, dynamic execution, reflection,
private attributes, classes, decorators and asynchronous functions. Each program runs on CPU in a fresh
subprocess without network access, so only the returned sequence reaches the GPU evaluator. Limits of 30
minutes of CPU time, 40 minutes of wall-clock time and 16 GiB of memory only stop runaway programs.

**Landscape.** We score the sequence _s_ returned by a program _x_ with the 650M-parameter ESM-2 protein
language model (Lin et al., 2022), using the mean pseudo-log-likelihood

_R_ ( _x_ ) = [1]

_L_

_L_
∑︂

_i_ =1

_si_ _| s\i_

_,_ _L_ = 100 _,_ (45)

)︁

log _pθ_

(︁

where _pθ_ ( _si_ _| s\i_ ) is the probability that ESM-2 assigns to the original amino acid at position _i_ when only that
position is masked. We compute these probabilities over the full model vocabulary, without renormalizing over
the 20 amino acids, so the reward is measured in nats per residue, is at most zero, and higher is better. The
reward contains no term for diversity, novelty or biological plausibility, so homopolymers and short repeats
are valid sequences. Since programs are deterministic and the evaluator is frozen, the reward depends on a
program only through the sequence it returns, and distinct programs that return the same sequence share
the same reward. A response is invalid if it does not contain exactly one program, or if its program fails the
source check, crashes, returns an invalid sequence or is not deterministic. Invalid responses are recorded and
their tokens are counted, but they receive no reward rather than zero.

**Sampler.** The context Γ0 consists of a fixed system instruction and a task prompt specifying the interface,
allowed imports, reward and validity requirements. The system instruction asks for complete Python source
and states that the agent has no tools or access to the evaluator. The task prompt contains no algorithmic
hints. In the _memoryless_ _IID_ harness, every request sends the same context, Γ( _t_ ) = Γ0, without scores,
previous programs or conversation history. The Baseline prompt is given in Prompt C.5.1, and the Diversity
prompt in Prompt C.5.2 appends the instruction to be creative and explore beyond the first or most obvious

81

**Item** **Details**

Entry point design(seed: int), called once as design(0).
Output A list with exactly one string of 100 letters from ACDEFGHIKLMNPQRSTVWY.
Imports math, random and NumPy only. File access, networking, subprocesses, dynamic execution and reflection are blocked.
Determinism The module is executed twice in fresh processes and design(0) is
called twice in each; the four outputs must agree.
Reward Mean ESM-2 pseudo-log-likelihood of the returned sequence, in
nats per residue.

**Table 4** Task details for protein design.

approach. We use Muse Spark 1.3 at minimal, low, medium, high and xhigh effort, GPT-6 Luna at low,
medium, high and xhigh effort, and Claude Sonnet 5.5 without reasoning and at low, medium, high and
xhigh effort. For each IID prompt and model–effort setting, the computational budget is 32 independent runs
of 1,024 proposals; invalid attempts remain in the record and count toward this computational budget. In
the _Metropolis_ harness, the continuation prompt in Prompt C.5.3 adds the source and reward of the current
program to Γ0. It describes the current program as an example of what has been tried rather than a target to
reproduce, and states that it is not always the best program so far. The feedback contains neither _T_, the
attempt history, nor invalid attempts. Each walker starts from its first valid response to the task prompt,
which counts as step one. A valid proposal is accepted according to Equation (4) on raw rewards, with ties
accepted; an invalid proposal leaves the current program unchanged and does not count as a valid step. We
run 32 walkers at _T_ = 0 _._ 1 for each of the 14 model–effort settings, with 1,024 valid steps per walker. In both
harnesses, the sampling temperature is the provider default and the output-token cap is 128k tokens.

**C.5.1** **Results:** **memoryless IID harness**

In Figure 42, we compare the Baseline and Diversity prompts across models and reasoning efforts. In Figure 43,
we show the corresponding proposal-reward distributions.

**Baseline IID proposes a small set of simple repeats.** The proposed sequences are mostly homopolymers and short
repeats, such as poly-alanine, (EAAAK) _n_ and (GPP) _n_ . These sequences produce the sharp peaks in Figure 43.
For every model and effort, the best observed Baseline sequence is poly-leucine, with _R_ = _−_ 7 _._ 47 _×_ 10 _[−]_ [4] . Once
a run proposes this sequence, its best reward remains flat; later requests do not find a better sequence in
these experiments.

**More reasoning changes the proposals without improving the best observed score.** For Muse Spark 1.3, increasing
effort from minimal to xhigh increases the number of requests needed to find poly-leucine, lowers the mean
proposal reward and increases its standard deviation. The output per valid request grows from about 730 to
about 33,000 tokens. Thus the additional reasoning broadens the distribution of proposals and increases their
computational cost, without improving the best observed sequence.

**Diversity IID increases variety but not the highest reward.** The Diversity prompt increases the number of distinct
proposed sequences by roughly 6 to 10 times for Muse Spark 1.3. In Figure 43, it fills the gaps between the
sharp peaks, while it changes the reward distribution much less for GPT-6 Luna. However, it lowers the mean
proposal reward in most model–effort settings. Both prompts reach the same highest observed reward in every
setting, so greater variety does not by itself improve the final best reward for this task.

**C.5.2** **Results:** **Metropolis harness**

In Figure 44, we show the completed trajectories at _T_ = 0 _._ 1. All 32 walkers in each of the 14 model–effort
settings reach 1,024 valid steps, for a total of 458,752 valid proposals and 6,276 invalid attempts.

**Highacceptancedoesnotimplythatthesequencechanges.** The harness accepts 83.4% to 100% of valid proposals,
including 55.1% to 94.5% of proposals whose reward is lower than that of the current program. These rates

82

None / Minimal Low Medium High Xhigh
