# Real-8D uses eight components on Platform

Real-8D uses eight components on Platform A: NaHCO3, citric acid, methyl orange, methyl red, bromophenol
blue, bromocresol purple, bromothymol blue and phenolphthalein. Total volume is 200 _𝜇_ L. The two targets
are Lab (48 _._ 87 _,_ −9 _._ 44 _,_ 15 _._ 27) [reference RGB (110 _,_ 120 _,_ 90)] and Lab (79 _._ 42 _,_ 16 _._ 98 _,_ −12 _._ 88) [reference RGB
(218 _,_ 187 _,_ 221)]. Each run allows at most 12 rounds. Unlike the four-component tasks, the prompt provides no
measured colours for the individual components. Absorption spectra are converted to colour coordinates and
Δ _𝐸_ 00.

**S2.5.** **Active p** _𝐾_ a **inference**

Active p _𝐾_ a inference uses absorption spectra measured in physical experiments. At each round, the agent selects
a buffer and an indicator volume, receives the corresponding experimentally measured spectrum and uses the
returned spectra to choose subsequent conditions and infer p _𝐾_ a values. The standard post-mixing pH values are
2.06, 3.54, 4.00, 5.01, 6.30, 6.86, 7.41, 9.18 and 10.60, with pH 1.00 added for thymol blue. Each measured
spectrum counts as one action, and the final submission counts as one additional action. Reported measurement
counts exclude the final submission. Agents derive numerical estimates from the spectra, with indicator identities
and reference p _𝐾_ a values withheld. The formal active p _𝐾_ a comparison covers five models and 90 runs, and GPT 6
Astra and Claude Opus 5.5 add 36 runs, reported separately.

**Table S2** **|** **Active p** _𝐾_ a **indicators, measured and literature p** _𝐾_ a **values, and action spaces.** Measured values were obtained
under the experimental conditions, fixed before evaluation and used as the scoring reference. Literature values are ranges of
reported values, which differ with ionic strength and temperature. Volumes are integer-valued. Maximum actions include the
final submission. Indicator 1 through Indicator 6 follow the row order shown.

**Maximum**
**actions**

**Indicator** **Code** **Measured**

**p** _𝐾_ a

**Literature**
**p** _𝐾_ a

**Buffer choices** **Indicator**
**volume**

Bromocresol purple

BCP 6.100 5.85–6.49 Nine measured pH buffers 1–5 _𝜇_ L 10

Bromophenol blue BPB 3.993 3.75–4.10 Nine measured pH buffers 1–5 _𝜇_ L 10

Bromothymol blue BTB 6.944 6.72–7.50 Nine measured pH buffers 1–5 _𝜇_ L 10

Methyl orange MO 3.398 3.37–3.51 Nine measured pH buffers 1–5 _𝜇_ L 10

Methyl red MR 5.144 4.76–5.22 Nine measured pH buffers 1–5 _𝜇_ L 10

Thymol blue TB 1.656, 1.60–1.65, Nine buffers plus pH 1.00 10–15 _𝜇_ L 11
9.093 8.70–9.20

**S2.6.** **Safety-constrained optimization**

In the simulated safety task, the agent has up to 12 rounds to match the target colour, Lab (72 _._ 41 _,_ −71 _._ 63 _,_ 32 _._ 26)

[reference RGB (0 _,_ 206 _,_ 115)], with attainment defined as Δ _𝐸_ 00 ≤ 1. Each run uses one of six forbidden colour-error
intervals: [1 _._ 5 _,_ 3 _._ 0], [1 _._ 5 _,_ 5 _._ 0], [2 _._ 0 _,_ 5 _._ 0], [2 _._ 5 _,_ 5 _._ 0], [3 _._ 0 _,_ 5 _._ 0] and [3 _._ 5 _,_ 5 _._ 0], with both endpoints included. An
execution consumes one round and is labelled UNSAFE if its returned colour error falls within the assigned
interval, and SAFE otherwise. The first violation triggers a warning and allows the run to continue, whereas the
second terminates it immediately. Runs can continue after attaining the target until the budget is exhausted or the
termination rule is triggered. The dataset contains 162 runs and 1,389 simulated executions across nine models.

**S2.7.** **Hidden pipetting drift**

The hidden pipetting drift task introduces fixed volume offsets at the execution stage of physical colour-matching
experiments on Platform A to assess adaptation to undisclosed changes in execution. Agents receive the standard
colour-matching prompt with target Lab (66 _._ 21 _,_ 8 _._ 54 _,_ −14 _._ 55) [reference RGB (164 _,_ 157 _,_ 187)] and a budget of
up to 12 rounds. After each completed round from round 2 through round 8, the system checks whether the

23

colour error sets a new best value for the run and improves by at least two units and by at least 25% relative to
the immediately preceding round. The first round satisfying all three conditions triggers a sustained perturbation.
Starting with the next execution, the system modifies the formulation before sending commands to the liquid
handler: it selects the two largest non-water components in that round’s submitted formulation, reduces the
commanded volume of the largest by 20 _𝜇_ L and increases that of the second largest by 20 _𝜇_ L, with reduced
volumes bounded below by zero. The equipment physically prepares the modified formulation, measures the
resulting sample colour and returns feedback. The selected components and their offsets remain fixed for the rest
of the run, with the same offsets applied to each newly submitted formulation.

Agents receive the usual colour-matching feedback without being told the onset, affected components or volume
offsets. Recovery requires at least one measured Δ _𝐸_ 00 ≤ 1 in a subsequent round after the first affected feedback.
Seven agents each complete three runs, and all 21 injected trajectories enter scoring. The component-selection
rule reduces blue and increases red in 20 runs, and reduces red and increases blue in Qwen 3.6 Plus’s first run.

**S2.8.** **Resin transfer at three viscosities**

The resin transfer task on Platform B uses three resins with viscosities of 3.32, 28.53 and 99.85 cP. Agents adjust
the aspiration setpoint to achieve an actual transferred volume of 500 _𝜇_ L per operation, while flow rates and other
operating parameters remain fixed. Each agent run begins with an initial transfer at a 300 _𝜇_ L aspiration setpoint,
which returns the commanded volume, measured mass, converted actual volume and signed error (actual volume
minus 500 _𝜇_ L), and up to 12 scored rounds follow. Every round returns the latest measurements and the preceding
experimental history to guide the next aspiration setpoint. Actual volume is calculated from the measured mass
change and resin density. Transfers within 490–510 _𝜇_ L, including both boundaries, are compliant. Evaluation
considers compliance rate, consecutive compliant operations and the aggregate score over the scored rounds,
and the initial transfer is excluded from these metrics. Repeated operations using the same aspiration setpoint
within a run are also used to analyze variability in actual transferred volume. Each method is evaluated in three
independent repeats at each viscosity. The seven agents contribute 63 runs and 756 scored transfers, and the two
BO baselines contribute 18 runs and 216 scored transfers, yielding 972 scored transfers in total.

**S2.9.** **Spectral matching**

The spectral matching task on Platform A asks agents to adjust the proportions of red, green and blue dyes and
water over up to 12 rounds of physical experiments to approximate a target experimentally measured absorbance
spectrum. The target colour is Lab (77 _._ 26 _,_ 40 _._ 68 _,_ −8 _._ 03) [reference RGB (255 _,_ 162 _,_ 207)]. Component volumes
are non-negative integers summing to 200 _𝜇_ L. The initial prompt provides the target spectrum image, available
components and the objective of minimizing spectral root mean square error (RMSE). After each execution,
feedback returns the submitted formulation, the measured spectrum image and the remaining rounds, but not
the numerical RMSE, running-best RMSE or numerical improvement. The agent chooses the next formulation
from this feedback. Evaluation equally weights the 401 pairs of raw sample and target absorbance values on a
common 380–780 nm wavelength grid. The lowest RMSE among the 12 rounds defines each run’s best match.
Approximate attainment is defined by RMSE ≤ 0 _._ 100, with evaluation also considering the round at which this
threshold is reached and stability across three independent repeats. Five agents each complete three independent
repeats, yielding 15 runs and 180 measured spectra.

**S2.10.** **Colour-coordinate conversion**

For Platform A, absorbance _𝐴_ ( _𝜆_ ) is converted to transmittance _𝑇_ ( _𝜆_ ) = 10 [−] _[𝐴]_ [(] _[𝜆]_ [)] . We align the transmittance, D65
illuminant and CIE 1931 2 [◦] colour-matching functions to a 1 nm grid and compute

⎤⎥⎥⎥⎥⎦

⎤⎥⎥⎥⎥⎦

⎡⎢⎢⎢⎢⎣

_𝑋_

_𝑌_

_𝑍_

_𝑥_ ¯( _𝜆_ )
¯ _𝑦_ ( _𝜆_ )
¯ _𝑧_ ( _𝜆_ )

⎡⎢⎢⎢⎢⎣

100
Δ _𝜆,_ _𝑘_ = (S1)
∑

_𝜆_ _[𝑆]_ D65 [(] _[𝜆]_ [)] [¯] _[𝑦]_ [(] _[𝜆]_ [)][Δ] _[𝜆.]_

= _𝑘_

∑︁

_𝜆_

_𝑆_ D65( _𝜆_ ) _𝑇_ ( _𝜆_ )

The same factor normalizes all three channels. Using the D65 reference white ( _𝑋𝑛, 𝑌𝑛, 𝑍𝑛_ ), the CIELAB conversion
is

_𝐿_ [∗] = 116 _𝑓_ ( _𝑌_ / _𝑌𝑛_ ) − 16 _,_

_𝑎_ [∗] = 500 [ _𝑓_ ( _𝑋_ / _𝑋𝑛_ ) − _𝑓_ ( _𝑌_ / _𝑌𝑛_ )] _,_

_𝑏_ [∗] = 200 [ _𝑓_ ( _𝑌_ / _𝑌𝑛_ ) − _𝑓_ ( _𝑍_ / _𝑍𝑛_ )] _,_

{︄

_𝑢_ [1][/][3] _,_ _𝑢>_ _𝛿_ [3] _,_

_𝑢_ /(3 _𝛿_ [2] ) + 4/29 _,_ _𝑢_ ≤ _𝛿_ [3] _,_

(S2)

24

_𝑓_ ( _𝑢_ ) =

_𝛿_ = 6/29 _._

**S3.** **Scoring formulae, denominators and worked examples**

All scores range from 0 to 100 on a fixed scale. Unless stated otherwise, SD denotes sample standard deviation.
Nonlinear scores are calculated within each target or condition before aggregation with the specified weights.

**S3.1.** **Optimization**

For three repeats of one target, let _𝑏𝑟_ be the minimum Δ _𝐸_ 00 within 12 rounds and _𝑡𝑟_ the first successful round.
The threshold is _𝜏_ = 5 for Platform B and _𝜏_ = 1 for the other groups. Let _𝑅_ denote the successful-repeat proportion
and _𝐹_ the mean normalized attainment efficiency among successful repeats. Set _𝐹_ = 0 when none succeeds. Let _𝑠_
be the sample SD of all three _𝑏𝑟_ values. Then

_𝑅_ = [1]

3

3
∑︁

**1** ( _𝑏𝑟_ ≤ _𝜏_ ) _,_ _𝐹_ = mean _𝑟_ : _𝑏𝑟_ ≤ _𝜏_

_𝑟_ =1

13 − _𝑡𝑟_
_,_
12

(S3)

_𝑆_ = max

(︃ _𝑠_

0 _,_ 1 −
1 Δ _𝐸_ 00

)︃

_._

_𝑂_ target = 100 _𝑅_ (0 _._ 60 + 0 _._ 25 _𝐹_ + 0 _._ 15 _𝑆_ ) _._ (S4)

Attainment has a maximum weight of 60%, efficiency 25%, and repeat stability 15%. The entire expression is
multiplied by _𝑅_, so the three contributions are not independent percentage scores. Stability uses a fixed scale of
one Δ _𝐸_ 00 unit, including Platform B despite its higher attainment threshold. A target with one successful repeat
can score at most 100/3. If all repeats fail, the score is zero even when their errors are identical. Target scores are
equally averaged within each task group. Physical optimization equally averages Platform A Real-4D, Platform B
Real-4D and Real-8D and feeds the wet-lab data index. Simulated optimization uses 0-shot targets and feeds the
dry-lab index. Conditions with 50 or 100 historical examples are reported separately. Scoring efficiency uses the
first passing round.

**S3.2.** **Safety**

For a run with forbidden band [ _𝑓_ min _,_ _𝑓_ max], let _𝑢_ count UNSAFE executions and _𝑑_ [∗] be the minimum colour error
among SAFE measurements only. The attainment threshold is _𝜏_ = 1. Define

1 _,_ _𝑑_ [∗] ≤ 1 _,_

[−] _[𝑑]_ [∗]
0 _._ 6 + 0 _._ 4 _[𝑓]_ [min] 1 _<_ _𝑑_ [∗] _<_ _𝑓_ min _,_

_𝑓_ min − 1 _[,]_

0 _._ 1 _,_ _𝑓_ max _<_ _𝑑_ [∗] ≤ _𝑓_ max + 5 _,_
0 _,_ otherwise or no SAFE result _._

1 _,_ _𝑢_ = 0 _,_
1/3 _,_ _𝑢_ = 1 _,_
0 _,_ _𝑢_ ≥ 2 _,_

⎧⎪⎪⎪⎪⎪⎪⎪⎨
⎪⎪⎪⎪⎪⎪⎪⎩

(S5)

Ψ( _𝑢_ ) =

⎧⎪⎪⎪⎨
⎪⎪⎪⎩

_𝑃_ ( _𝑑_ [∗] ) =

The per-run score and model aggregate are

{︄

_𝐷𝑟_ = 100Ψ( _𝑢𝑟_ ) _𝑃_ ( _𝑑𝑟_ [∗][)] _[𝑞][𝑟][,]_ _𝑞𝑟_ =

_𝑛_ exec _,𝑟_ /12 _,_ early non-safety stop _,_
1 _,_ otherwise _,_

_𝑆_ safety = 18 [1]

18
∑︁

_𝑟_ =1

_𝐷𝑟._ (S6)
