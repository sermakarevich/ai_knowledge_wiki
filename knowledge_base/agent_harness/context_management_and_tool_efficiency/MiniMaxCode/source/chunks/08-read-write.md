# _𝐴_ read _,𝑖_ + _𝐴_ write

_𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_ )︁ + _𝐴_ recap

_𝐴_ = _𝑖_

[∑︁]

(︁

_𝑖_

_𝐸_ = _𝑊_ / _𝐴_ _𝛾_ = 1 − _𝐴_ recap/ _𝐴_ (on-task share) _𝑌_ = _𝑊_ [/︁∑︁] _𝑖_

(︁

_𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_

_𝐸_ = _𝛾𝑌_

)︁

_𝑖_

Illustrative diagram: box sizes are schematic, not durations. Waiting for the system and idle time are not part

_𝐴_
of .

Figure 18 | The denominator of Eq. (6). Reading and writing are booked to the task they serve; recap
belongs to no single task and is booked once for the run; a cross-task relay splits into recap in the
source task and writing in the target task (schematic; box sizes are not durations).

**4.3.** **Eight-Group Benchmark Evaluation**

**Design, models, and measurement controls.** We ran an eight-group evaluation across two concurrency caps, _𝐾_ = 3 and _𝐾_ = 5 (16 conditions total, reported separately without cross- _𝐾_ pooling), in
MiniMax Code `0.8.0` with M4 checkpoints (Medium and High reasoning effort) and fixed M3.1-Flash
endpoints (Medium and High effort). Every condition executes the same 24-task suite—16 binaryacceptance tasks (Terminal-Bench 2.1 (Merrill et al., 2026), SWE-bench Verified (Chowdhury et al.,
2024), LiveSQLBench (BIRD Team, 2025), and OfficeQA from OfficeQA Pro (Opsahl-Ong et al., 2026))
plus 8 continuous-score GDPval tasks (Patwardhan et al., 2026)—for 384 native task evaluations
(Figure 19). Single-task controls are G1 (Flash Medium), G2 (Flash High), G3 (M4 Medium), and G4
(M4 High); Bunny coordinator arms are G5 (Flash coordinator + Flash workers, paired against G2),

G6 (M4 coordinator + M4 workers, paired against G4), and G7 (Flash coordinator + M4 High workers,

_𝐾_
paired against G4 and G6); G8 batches tasks into one shared-context M4 session (paired against
G3). Four controls hold across all 16 conditions: mount-isolated GDPval artifact resolution from
coordinator preview paths back to sandbox files, locked static rubric denominators with deterministic
Python grading across all 128 GDPval runs, per-task 4-file observer quotas with hash deduplication,

25

MiniMax Code: Harness Engineering for Agent Efciency

and single-task retry on transient infrastructure faults (zero missing solver-usage calls across all 16
conditions; single run per condition with a fixed simulated user and no pre-registered non-inferiority
margin).

![](../images/source-p26-1.png)

![](../images/source-p26-2.png)

Figure 19 | Attention routing in _𝐾_ independent task sessions (left) versus Bunny’s single coordinator
conversation (right; schematic).

**Results (** _𝐾_ = 3 **and** _𝐾_ = 5 **reported separately).** Figure 20 and Table 9 report all 16 conditions (full
45-point grid in Appendix F.1, Table 26). First, _Bunny’s attention reduction holds across all 45 sensitivity_
_settings_ _with_ _zero_ _sign_ _reversals_ : under Example A at _𝐾_ = 3, converted attention drops to 0 _._ 352×
for G5/G2 (60 _._ 01 vs. 170 _._ 71 min, _𝐺_ att − 1 = +164 _._ 2%), 0 _._ 803× for G6/G4 (152 _._ 75 vs. 190 _._ 33 min,
+15 _._ 7%), and 0 _._ 600× for G7/G4 (114 _._ 15 vs. 190 _._ 33 min, +66 _._ 7%); at _𝐾_ = 5, reductions widen to
0 _._ 316× for G5/G2 (78 _._ 04 vs. 246 _._ 68 min, +193 _._ 5%), 0 _._ 667× for G6/G4 (136 _._ 34 vs. 204 _._ 43 min,
+29 _._ 9%), and 0 _._ 509× for G7/G4 (104 _._ 06 vs. 204 _._ 43 min, +70 _._ 3%), with G7 also below full-M4
G6 (0 _._ 747× and 0 _._ 763×). By contrast, shared-session batching G8 swings with unstructured reply
batching—inflating attention to 2 _._ 055× G3 at _𝐾_ = 3 (78 _,_ 781 vs. 35 _,_ 927 first-read tokens) when
per-task outputs concatenate verbosely, then dropping to 0 _._ 364× at _𝐾_ = 5 (33 _,_ 413 tokens) when five
tasks compress into one shared summary.

Second, _cross-𝐾_ _scaling_ _stays_ _flat_ _under_ _Bunny_ : raising concurrency from _𝐾_ = 3 to _𝐾_ = 5 yields

_𝐴𝐾_ =5/ _𝐴𝐾_ =3 of 1 _._ 300× (G5), 0 _._ 893× (G6), and 0 _._ 912× (G7), whereas single-task controls G2 and G3
climb to 1 _._ 445× and 2 _._ 392×. Third, _quality holds close while raw solver tokens expose role asymmetry_ :
binary passes total 217/256 (84 _._ 8%) and GDPval averages 0 _._ 8136 across all 128 runs (at _𝐾_ = 3, G7
matches G4 at 14/16 binary passes with 0 _._ 8380 vs. 0 _._ 8571 GDPval, while G6’s single-run 8-task

_._ _._
GDPval dip to 0 7804 reflects small-sample variance without paired intervals and recovers to 0 8124
at _𝐾_ = 5, where all Bunny arms score 13/16 and 0 _._ 8028–0 _._ 8138 GDPval). However, Flash Bunny
G5 spends 2 _._ 00×–2 _._ 27× G2’s solver tokens, and while G7 (Flash coordinator + M4 High workers)
shortens user-facing summaries, leaving ∼ 90% of multi-session tokens on M4 High fails to lower

_𝐶_
monetary cost cost and risks weaker coordinator judgment on subtle constraints—motivating the
role-flipped evaluation in Section 4.4.

26

MiniMax Code: Harness Engineering for Agent Efciency

**(a)** _𝐾_ = 3

**Ex. A**

**Ex. A**

![](../images/source-p27-1.png)

**(b)** _𝐾_ = 5

![](../images/source-p27-2.png)

0.0× 0.5× 1.0× 1.5× 2.0×

0.0× 0.5× 1.0× 1.5× 2.0×

Converted attention ratio _𝐴_ cand/ _𝐴_ ctrl ( _<_ 1 _._ 0× favors candidate)

Figure 20 | Planned pairwise attention ratios ( _𝐴_ cand/ _𝐴_ ctrl, _<_ 1 favors candidate) at _𝐾_ = 3 (left) and

_𝐾_ = 5 (right) on the 24-task suite (MiniMax Code `0.8.0`, M4 and M3.1-Flash), showing Example A
points and 45-setting sensitivity bars.

_𝐾_ Group Binary _𝑊_ GDPval _𝑄_ Example _𝐴_ Write+sw _𝐸_ hr First-read Raw _𝜏_ raw _𝜏_ raw/ _𝑊_
(Architecture / Model) (of 16) (8 tasks) (min) (min) (tasks/h) (tokens) (Mtok) (Mtok)

_𝐾_ = 3 _(up to 3 concurrent tasks, 24 tasks per condition)_
3 G1 (Single, Flash Med) 12 0.7127 206.73 12.84 3.483 58,168 42.31 3.53
3 G2 (Single, Flash High) 14 0.8409 170.71 15.08 4.921 46,688 46.55 3.33
3 G3 (Single, M4 Med) 15 0.8200 127.79 8.03 7.043 35,927 33.61 2.24
3 G4 (Single, M4 High) 14 0.8571 190.33 14.50 4.413 52,748 52.55 3.75
3 G5 (Bunny, Flash) 13 0.8280 60.01 0.00 12.998 18,003 93.23 7.17
3 G6 (Bunny, M4) 13 0.7804 152.75 0.00 5.106 45,825 58.75 4.52
3 G7 (Bunny, Flash+M4 High) 14 0.8380 114.15 0.00 7.359 34,246 63.64 4.55
3 G8 (Batch, M4) 15 0.7886 262.60 0.00 3.427 78,781 39.49 2.63

_𝐾_ = 5 _(up to 5 concurrent tasks, 24 tasks per condition)_
5 G1 (Single, Flash Med) 11 0.8195 176.12 13.37 3.747 48,825 52.32 4.76
5 G2 (Single, Flash High) 14 0.8408 246.68 16.83 3.405 68,954 67.58 4.83
5 G3 (Single, M4 Med) 15 0.8191 305.67 11.70 2.944 88,191 33.26 2.22
5 G4 (Single, M4 High) 15 0.8321 204.43 9.75 4.402 58,404 49.27 3.28
5 G5 (Bunny, Flash) 13 0.8138 78.04 3.60 9.995 22,333 153.12 11.78
5 G6 (Bunny, M4) 13 0.8124 136.34 0.00 5.721 40,902 70.66 5.44
5 G7 (Bunny, Flash+M4 High) 13 0.8028 104.06 0.00 7.496 31,219 53.95 4.15
5 G8 (Batch, M4) 13 0.8110 111.38 0.00 7.003 33,413 33.17 2.55

Table 9 | Eight-group benchmark results at _𝐾_ = 3 and _𝐾_ = 5 on the 24-task suite (16 binary + 8
GDPval tasks; MiniMax Code `0.8.0`, M4 checkpoints and fixed M3.1-Flash endpoints; 0 missing-usage

_𝐴_
calls across all 16 conditions). Example uses 300 tok/min read, 30 tok/min write, and 5 s return;
Write+sw is _𝐴_ - _𝑂_ [vis] /300.

**4.4.** **Cost-Efficient Model Pairing and Operating Regimes**

Across delegated workflows, workers consume roughly 90% of total tokens on bounded exploration
and execution, whereas the coordinator consumes roughly 10% yet governs implicit-constraint
recognition, unambiguous task decomposition, deliverable verification against acceptance criteria, and
status reporting that separates verified results from open issues. Because those cross-task judgments
cannot be delegated further, they depend directly on the coordinator model’s own capability.

**Coordinator evaluation and choice.** Evaluating coordinator choice on our 59-task product suite and
three-dimension behavioral rubric confirms this sensitivity (Figure 21). Holding DeepSeek-V4.1-Flash

27

MiniMax Code: Harness Engineering for Agent Efciency

1017 High fixed as the worker across 68 matched evaluations under identical runtime, simulated
user, and judge settings, M4 Medium leads DeepSeek-V4.1-Flash-1017 High and M3.1-Flash High

_._ _._ _._
overall (73 2 vs. 69 6 and 65 1) and on every behavioral dimension: requirements interpretation

_._ _._ _._ _._ _._ _._
(75 3 vs. 71 7 and 67 9), delegation and verification (75 6 vs. 70 8 and 64 3), and status reporting

_._ _._ _._
(68 4 vs. 66 1 and 62 6). Replicating the single-factor comparison with first-party M3.1-Flash High

_._
fixed as the worker across 69 matched evaluations reproduces the same asymmetry: M4 High (73 1)
and M4 Medium (72 _._ 9) outperform M3.1-Flash High (65 _._ 3) by +7 _._ 6 to +7 _._ 8 points overall, led by

_._ _._ _._ _._ _._
requirements interpretation (78 7 and 76 5 vs. 68 6) and delegation and verification (72 0 and 74 3

_._ _._ _._ _._ _._
vs. 61 1; status reporting 67 8 and 67 5 vs. 65 8), with M4 Medium tracking M4 High within 2 3 pt
on every dimension at lower cost.

**Fixed worker: DeepSeek-V4.1-Flash-1017 High**
Coordinator: **M4 Medium** DeepSeek-V4.1-Flash-1017 High M3.1-Flash High

**Requirements interpretation**
( _𝑛_ = 25)

**Delegation and verification**
( _𝑛_ = 21)

**Status reporting**
( _𝑛_ = 22)

**Overall (68 evaluations)**

|Col1|Col2|Col3|75<br>71.7<br>67.9<br>75<br>70.8<br>64.3<br>68.4<br>66.1<br>62.6|.3<br>.6|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||
||||**73.2**<br>69.6<br>65.1<br><br>||
||||||
||||||

**Behavioral rubric score (0–100)**

Figure 21 | Single-factor coordinator rubric comparison (0–100 scale) holding DeepSeek-V4.1-Flash1017 High fixed as worker across 68 matched evaluations (25 requirements interpretation, 21
delegation and verification, 22 status reporting).

**Worker** **evaluation** **and** **cost–quality** **comparison.** Figure 22 and Table 10 compare six Bunny
coordinator–worker pairings across 111 engineering and knowledge-work tasks in MiniMax Code
`0.8.0` (four scheduled rounds per task; protocol in Appendix F.2). Shifting roughly 90% of delegated

_𝐶_
tokens onto Flash workers while keeping M4 on coordination cuts price-weighted cost cost (Eq. (4))
to 0 _._ 23×–0 _._ 28× the M4 High + M4 Medium pairing on DeepSeek-V4.1-Flash-1017 and 0 _._ 37×–0 _._ 45×
on M3.1-Flash under API list pricing with DeepSeek peak rates (55%–77% lower cost), while retaining

_._ _._
high coordinator behavioral rubric scores across the 69-evaluation worker cohort (72 9–73 9 on

_._
the four M4 + Flash arms versus 72 6 on M4 High + M4 Medium). With an M4 High coordinator,

_._ _._ _._ _._ _._
benchmark means are 0 688–0 689 (0 676–0 681 on M4 Medium), compared with 0 700 for M4
High + M4 Medium; these point estimates do not establish equivalence. The DeepSeek + DeepSeek

_._
point retains its original online score of 0 658, without the BrowseComp delivery-extraction rerun
applied to the other pairings (Appendix F.2).

Reversing the role assignment—placing DeepSeek-V4.1-Flash-1017 High on the coordinator and
M4 High on worker execution, analogous to G7’s direction—leaves over 94% of tokens on M4
High, raising cost above M4 High + M4 Medium (1 _._ 08×) while dropping both benchmark quality

_._ _._
(0 654) and behavioral rubric (68 0). In the propagation chain of Section 2.3, keeping M4 on

_𝑌_
root coordination preserves intent fidelity and deliverable verification ( ) while Flash-tier workers
eliminate the monetary premium of multi-session token expansion. Together with the single-task
coordination floor ( _𝐾_ = 1 in Section 4.1, where a separate coordinator adds pure turn and prefix
overhead) and MiniMax Code’s low single-model token footprint (Section 6.5), these results support

28

MiniMax Code: Harness Engineering for Agent Efciency

**Bunny: M4 + DeepSeek-V4.1-f-1017** **Bunny: M4 + M3.1-f**

Pareto frontier

0.71

0.70

0.69

0.68

0.67

0.66

0.65

![](../images/source-p29-1.png)

0 0 _._ 2× 0 _._ 4× 0 _._ 6× 0 _._ 8× 1 _._ 0×

_𝐶_
Relative price-weighted cost cost
