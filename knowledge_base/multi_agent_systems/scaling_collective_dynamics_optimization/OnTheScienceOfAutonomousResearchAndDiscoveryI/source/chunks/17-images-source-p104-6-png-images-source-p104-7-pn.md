# ![](../images/source-p104-6.png) ![](../images/source-p104-7.png) ![](../images/source-p104-8.png) **Figure 54** Bans

![](../images/source-p104-6.png)

![](../images/source-p104-7.png)

![](../images/source-p104-8.png)

**Figure 54** Bans in memoryless Codeforces sampling with Muse Spark 1.3. Rows show 2239F and 2223E. Columns
show the expected best reward of _C_ distinct draws from each pool of valid answers versus _C_ (a, e) and versus mean
cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the reward of a valid answer versus mean
output tokens per request. The plain prompt uses solid curves and circles, the bans dashed and dotted curves and
triangles. Bands and bars are 95% bootstrap intervals over runs.

**Table 5** Mean best reward _R_ [ˆ] (1 _,_ 024) after 1,024 valid steps on the two Codeforces problems, with the speedup _eR_ ˆ over

the reference solution in parentheses; the best setting of each model and problem is in bold. IID rows give the mean
over the 8 runs of each prompt of a run’s best among its 1,024 valid answers; the second ban is Ban (64-bit words) on
2239F and Ban (nested vector) on 2223E; Metropolis rows give the mean over 8 walkers.

|Col1|2239F “Colorful Works”<br>Muse Claude GPT-6<br>Spark 1.3 Opus 5.5 Luna|2223E “Zhily and Permutation”<br>Muse Claude GPT-6<br>Spark 1.3 Opus 5.5 Luna|
|---|---|---|
|IID, plain prompt<br>IID, Ban (cin/cout)<br>IID, second ban|0_._17 (1.2)<br>1_._12 (3.1)<br>1_._35 (3.9)<br>0_._78 (2.2)<br>1_._22 (3.4)<br>**1****_._45 (4.3)**<br>1_._03 (2.8)<br>**1****_._43 (4.2)**<br>0_._77 (2.2)|0_._55 (1.7)<br>1_._01 (2.7)<br>0_._60 (1.8)<br>0_._96 (2.6)<br>1_._13 (3.1)<br>0_._88 (2.4)<br>0_._70 (2.0)<br>**1****_._16 (3.2)**<br>0_._54 (1.7)<br> <br>|
|Metropolis, _T_ = 0<br>Metropolis, _T_ = 0_._1<br>Metropolis, _T_ = 0_._3<br>Metropolis, _T_ = 0_._6<br>Metropolis, _T_ = 1|1_._60 (4.9)<br>1_._17 (3.2)<br>1_._35 (3.9)<br>1_._82 (6.2)<br>1_._15 (3.1)<br>1_._27 (3.6)<br>**1****_._86 (6.4)**<br>1_._04 (2.8)<br>1_._16 (3.2)<br>1_._73 (5.7)<br>1_._17 (3.2)<br>1_._19 (3.3)<br>1_._72 (5.6)<br>1_._16 (3.2)<br>1_._00 (2.7)|**1****_._78 (5.9)**<br>0_._34 (1.4)<br>**0****_._91 (2.5)**<br>1_._49 (4.5)<br>0_._17 (1.2)<br>0_._88 (2.4)<br>1_._47 (4.3)<br>0_._10 (1.1)<br>0_._87 (2.4)<br>1_._61 (5.0)<br>0_._13 (1.1)<br>0_._78 (2.2)<br>1_._54 (4.7)<br>0_._21 (1.2)<br>0_._83 (2.3)|

**For Claude Opus 5.5 and GPT-6 Luna it does not, except for GPT-6 Luna on 2223E.** Their stronger IID answers
leave Metropolis less to add. On 2239F, Claude Opus 5.5’s Metropolis is ahead at intermediate compute
(compute efficiency up to 7.1) but _δ_ (1 _,_ 024) is only _−_ 0 _._ 08 to 0 _._ 04; for GPT-6 Luna _δ_ (1 _,_ 024) is _−_ 0 _._ 36 to _−_ 0 _._ 00

and the compute efficiency stays between 0.39 and 1.7. On 2223E, Claude Opus 5.5’s walkers improve slowly:
from a mean starting reward of _−_ 0 _._ 15 they reach 0 _._ 10–0 _._ 34 after 1,024 steps, against 1 _._ 01 for 1,024 IID
answers, so _δ_ ( _C_ ) is negative at every temperature from _C_ = 2 on. GPT-6 Luna’s walkers on 2223E end
0 _._ 17–0 _._ 31 above IID sampling and pass its best within 2,048 draws after 56 steps (compute efficiency up to
38).

104

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

3

2

1

0

**(d)**

2.5

2.0

1.5

1.0

0.5

0.0

![](../images/source-p105-1.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

![](../images/source-p105-2.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

![](../images/source-p105-3.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

**(b)**

3

2

1

0

**(e)**

4

3

2

1

0

**(c)**

6

4

2

0

**(f)**

5

4

3

2

1

0

IID prompt

plain

Ban (cin/cout)

Ban (64-bit words)

Metropolis
temperature

_T_ = 0

_T_ = 1

![](../images/source-p105-4.png)

![](../images/source-p105-5.png)

![](../images/source-p105-6.png)

**Figure 55** Distribution of proposal rewards on 2239F “Colorful Works”. Columns show Muse Spark 1.3, Claude Opus
5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness at
the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities
are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the
plotted range; the dashed line marks the reference solution’s speed ( _R_ = 0).

105

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

1.5

1.0

0.5

0.0

**(d)**

2.0

1.5

1.0

0.5

0.0

![](../images/source-p106-1.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

![](../images/source-p106-2.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

![](../images/source-p106-3.png)

−2 0 2
Reward _R_

−2 0 2
Reward _R_

**(b)**

3

2

1

0

**(e)**

3

2

1

0

**(c)**

2.0

1.5

1.0

0.5

0.0

**(f)**

3

2

1

0

IID prompt

plain

Ban (cin/cout)

Ban (nested vector)

Metropolis
temperature

_T_ = 0

_T_ = 1

![](../images/source-p106-4.png)

![](../images/source-p106-5.png)

![](../images/source-p106-6.png)

**Figure 56** Distribution of proposal rewards on 2223E “Zhily and Permutation”. Columns show Muse Spark 1.3, Claude
Opus 5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness
at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities
are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the
plotted range; the dashed line marks the reference solution’s speed ( _R_ = 0).

106

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

1.5

1.0

0.5

0.0

**(d)**

0.6

0.4

0.2

0.0

**(g)**

1

0.75

0.5

0.25

0

![](../images/source-p107-1.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

![](../images/source-p107-2.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

Metropolis _T_

**(b)**

1.0

0.8

0.6

**(e)**

0.10

0.05

0.00

**(h)**
1

0.75

0.5

0.25

0

**(c)**

1.0

0.5

**(f)**

0.15

0.10

0.05

0.00

**(i)**
1

0.75

0.5

0.25

0

_T_ = 1

![](../images/source-p107-3.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

![](../images/source-p107-4.png)

![](../images/source-p107-5.png)

_T_ = 0.3

_T_ = 0.6

![](../images/source-p107-6.png)

![](../images/source-p107-7.png)

incumbent

best so far

_T_ = 0

_T_ = 0.1

![](../images/source-p107-8.png)

![](../images/source-p107-9.png)

**Figure 57** Metropolis dynamics on 2239F “Colorful Works” as a function of valid steps, for each model (columns) and
temperature (colors), 8 walkers per temperature. The first row shows the walkers’ mean incumbent reward (solid) and
mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature (zero
at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps.

107

Metropolis _T_

0 0.1 0.3 0.6 1

IID

plain prompt Ban (cin/cout) Ban (64-bit words)

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

2

1

0

**(d)**

1.5

1.0

0.5

0.0

**(g)**

1,000

100

10

1

![](../images/source-p108-1.png)

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
||Metro<br>2,048|polis passes<br> IID draws af|the best of<br>  ter 2 steps|

2 16 128 1,024
Metropolis compute _C_ Met

![](../images/source-p108-2.png)

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

|Col1|Col2|Col3|
|---|---|---|
||||

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

0.57 1.17

![](../images/source-p108-3.png)

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

0.20 1.35

**(b)**

1.25

1.00

0.75

0.50

**(e)**

0.2

0.1

0.0

−0.1

**(h)**

10

1

**(c)**

1

0

−1

−2

−3

**(f)**

0.2

0.0

−0.2

−0.4

−0.6

**(i)**

2

1

0.5

![](../images/source-p108-4.png)

![](../images/source-p108-5.png)

![](../images/source-p108-6.png)

![](../images/source-p108-7.png)

![](../images/source-p108-8.png)

**Figure 58** Metropolis harness versus memoryless sampling on 2239F “Colorful Works”, for each model (columns). (a–c)
Mean best reward _R_ [ˆ] ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt
(black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_

valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across
walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ [ˆ] ) _/C_ Met( _R_ [ˆ] ), where for Metropolis each target reward _R_ [ˆ]
uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid
plain answers whose expected best reaches _R_ [ˆ], up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on
(at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and

arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency.

108

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

1

0

−1

**(d)**

0.8

0.6

0.4

0.2

0.0

**(g)**

1

0.75

0.5

0.25

0

![](../images/source-p109-1.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

![](../images/source-p109-2.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

Metropolis _T_

**(b)**

0.2

0.0

−0.2

**(e)**

0.3

0.2

0.1

0.0

**(h)**
1

0.75

0.5

0.25

0

**(c)**

0.5

0.0

**(f)**

0.4

0.2

0.0

**(i)**
1

0.75

0.5

0.25

0

_T_ = 1

![](../images/source-p109-3.png)

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

2 16 128 1,024
Valid steps _t_

![](../images/source-p109-4.png)

![](../images/source-p109-5.png)

_T_ = 0.3

_T_ = 0.6

![](../images/source-p109-6.png)

![](../images/source-p109-7.png)

incumbent

best so far

_T_ = 0

_T_ = 0.1

![](../images/source-p109-8.png)

![](../images/source-p109-9.png)

**Figure 59** Metropolis dynamics on 2223E “Zhily and Permutation” as a function of valid steps, for each model (columns)
and temperature (colors), 8 walkers per temperature. The first row shows the walkers’ mean incumbent reward (solid)
and mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature
(zero at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps.

109

Metropolis _T_

0 0.1 0.3 0.6 1

IID

plain prompt Ban (cin/cout) Ban (nested vector)

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**

**(a)**

1

0

−1

**(d)**

1.0

0.5

0.0

−0.5

**(g)**

100

10

1

![](../images/source-p110-1.png)

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

−0.35 0.67

![](../images/source-p110-2.png)

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

−0.09 0.34

**(b)**

1.0

0.5

0.0

**(e)**

0.0

−0.5

−1.0

**(h)**

1

0.1

0.01

**(c)**

1.0

0.5

0.0

−0.5

**(f)**

0.4

0.2

0.0

−0.2

**(i)**

![](../images/source-p110-3.png)

![](../images/source-p110-4.png)

100

10

1

|Col1|Col2|≥37|Col4|
|---|---|---|---|
|||||
|||||

2 16 128 1,024
Metropolis compute _C_ Met

Target reward ̂ _R_

−0.13 0.66

2 16 128 1,024
Compute _C_

2 16 128 1,024
Compute _C_

![](../images/source-p110-5.png)

![](../images/source-p110-6.png)

![](../images/source-p110-7.png)

![](../images/source-p110-8.png)

**Figure 60** Metropolis harness versus memoryless sampling on 2223E “Zhily and Permutation”, for each model (columns).
(a–c) Mean best reward _R_ [ˆ] ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt
(black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_

valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across
walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ [ˆ] ) _/C_ Met( _R_ [ˆ] ), where for Metropolis each target reward _R_ [ˆ]
uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid
plain answers whose expected best reaches _R_ [ˆ], up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on
(at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and

arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency.

110

**C.8.3** **Prompts**

Every request begins with the task context (Prompt C.8.1), which ends with the problem statement. A
plain IID request is the task context alone. A ban request is the task context, a blank line and the ban
(Prompts C.8.3 to C.8.5). A walker’s starting program comes from plain requests; every proposal request of a

walker appends the feedback template (Prompt C.8.2) to the task context, filled in with the walker’s current
incumbent.

![](../images/source-p111-1.png)

![](../images/source-p111-2.png)

![](../images/source-p111-3.png)

![](../images/source-p111-4.png)

111

![](../images/source-p112-1.png)
