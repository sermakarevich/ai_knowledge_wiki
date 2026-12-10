# MiniMax Code: Harness Engineering for Agent Efficiency
Source: https://arxiv.org/pdf/2612.13801
Kind: pdf
Fetched: 2026-12-10T16:37:34.922338+00:00
Tool: pdfparse

# **MiniMax Code: Harness Engineering for Agent** **Efficiency**

**MiniMax Code** **[1]** | [MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)


Agent harnesses are often dismissed as thin wrappers around a model, yet running the same M4 checkpoint
across eight mainstream coding harnesses on 230 tasks shows that while top-tier scores converge, per-task token
cost varies nearly threefold. Because an agent that saves compute by exhausting its user merely shifts the bill into
a human attention tax, we formulate whole-system efficiency—accepted work per unit of scarce resource under
a non-inferiority quality gate—across three human-centered layers: _Token Efficiency_ (eliminating quadratic
context re-reading), _Attention Efficiency_ (freeing developers from multi-window supervision via asymmetric
model coordination), and _Leverage Efficiency_ (packaging proven workflows into reusable skills, plugins, and
Mini Apps that compound across tasks). Engineered across all three layers, MiniMax Code stands on the Pareto
frontier—matching Claude Code’s frontier quality using **57% fewer tokens** (less than half the token cost per
task), with no harness scoring higher on fewer tokens—and is open-sourced under the MIT license.



![](../images/source-p1-1.png)





**(b) Same M4 Across 8 Harnesses (230 Tasks)**

59











58


57


56


55


54


|MiniM|ax Co|Col3|Col4|de oh-|my-pi|Col7|Claud|e Code|Col10|
|---|---|---|---|---|---|---|---|---|---|
|||||O|penCo|de||||
||Codex|Codex|Codex|De|epSeek|Harne|ss|||
||−**5**|−**5**|−**5**|||||**    e**||
||−**5**|−**5**|−**5**|**7% to**<br>**20.7M**|** kens vs**<br> vs. 48.|**  . Clau**<br>  2M pe|**   de Cod**<br>   r task|**    e**|**    e**|
|||||||||||
|||||||||||
|~~pi~~||||~~ermes~~||||||



15 20 25 30 35 40 45 50

Tokens per assigned task (M, lower is better)


**Pareto frontier:** none scores higher on fewer tokens









Figure 1 | Whole-system efficiency in MiniMax Code. (a) Efficiency is engineered across three humancentered layers—Token, Attention, and Leverage—where savings propagate forward, packaged
workflows compound across later tasks, and every gain must pass a non-inferiority quality gate
(Section 2). (b) Running the same M4 checkpoint across eight coding-agent harnesses on 230 tasks,

MiniMax Code stands on the Pareto frontier, matching Claude Code’s frontier score with 57% fewer
tokens per task (Section 6.5).


1Please send correspondence to `[MiniMaxCode@minimax.io](mailto:MiniMaxCode@minimax.io)` .


_Corresponding author(s):_ _MiniMax Code_
© 2026 MiniMax. All rights reserved

MiniMax Code: Harness Engineering for Agent Efciency

### **Contents**

**1** **Introduction** **3**
1.1 Why Efficiency, Not Capability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
1.2 Three Scarce Resources . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
1.3 Harness and Model, Tuned Together . . . . . . . . . . . . . . . . . . . . . . . . . . . 4

**2** **Efficiency Modeling** **6**
2.1 Definition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
2.2 Three Layers: Denominators and Metrics . . . . . . . . . . . . . . . . . . . . . . . . . 7
2.3 Propagation Across Layers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
2.4 Quality Constraint . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10

**3** **Token Efficiency** **11**
3.1 Problem: The Invisible Context Tax . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
3.2 Tool Search . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
3.3 PTC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
3.4 Prefix-Cache-Friendly Design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
3.5 Compaction and Memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
3.6 Efficient Perception for Computer and Browser Use . . . . . . . . . . . . . . . . . . . 19

**4** **Attention Efficiency** **22**
4.1 Coordinator Architecture and Attention Mechanisms . . . . . . . . . . . . . . . . . . 22
4.2 Converting Boundary Text into Attention Minutes . . . . . . . . . . . . . . . . . . . . 24
4.3 Eight-Group Benchmark Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
4.4 Cost-Efficient Model Pairing and Operating Regimes . . . . . . . . . . . . . . . . . . . 27

**5** **Leverage Efficiency** **30**
5.1 Mini Apps: Dual-Surface Packaging for Humans and Agents . . . . . . . . . . . . . . 30
5.2 Plugins, Marketplaces, and Context Holding Cost . . . . . . . . . . . . . . . . . . . . 30
5.3 Break-even Reuse and Measurement Boundaries . . . . . . . . . . . . . . . . . . . . . 31
5.4 Team and Product Case Studies . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31

**6** **Benchmark** **33**
6.1 Evaluation Principles . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
6.2 Public Benchmarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
6.3 Self-Built Efficiency Benchmark . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
6.4 Harness Gains Across Model Generations and Families . . . . . . . . . . . . . . . . . 36
6.5 Comparison with Other Harnesses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37

**7** **Related Work** **38**

**8** **Discussion** **39**
8.1 Trade-offs Between Layers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
8.2 Limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
8.3 Next Steps . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40

**9** **Conclusion** **41**

**Appendix** **46**


2

MiniMax Code: Harness Engineering for Agent Efciency

### **1. Introduction**

Agent harnesses are often treated as thin wrappers around a frontier model—craftwork assembled by
intuition while real science happens in model training. Yet when we run the same M4 checkpoint inside
eight widely used coding-agent harnesses across 230 tasks, the top six finish within 1.31 percentage
points of one another (56 _._ 87%–58 _._ 18%) while spending up to 2 _._ 3× as many tokens (20 _._ 68M vs.
48 _._ 23M per task, and 2 _._ 8× across all eight; Section 6.5). Model training sets capability—whether an
agent can finish a job—whereas harness engineering governs agent efficiency: what each accepted
job costs. Moreover, people—not machines—pay the final bill: an agent that trims machine tokens
while leaving a developer exhausted from babysitting windows and repeating instructions has merely
shifted compute spend into a human attention tax. We therefore study the model-and-harness pair
as an experimental system optimizing _delivered accepted work divided by consumed scarce resource_
under a non-inferiority quality gate across three human-centered layers (Figure 1): _Token Efficiency_
for machine tokens, _Attention_ _Efficiency_ for human attention, and _Leverage_ _Efficiency_ for reusable
capability.


**1.1.** **Why Efficiency, Not Capability**

For the past two years, agent benchmarks have primarily rewarded capability ceilings: whether a
model can solve a harder problem or sustain a longer horizon on its own. On the suites tracked by
Kwa et al. (2025), the task horizon that frontier agents complete at 50% reliability has doubled
roughly every seven months since 2019. Yet capability parity on everyday work exposes a stark cost
variance across harnesses, turning the deployment bottleneck from _whether_ frontier intelligence can
finish a job to _whether each accepted task is economical enough—in compute, human supervision, and_
_team reuse—to run across a working day_ .

Building MiniMax Code, and using MiniMax Code every day to build MiniMax Code, we meet that
cost in three forms:


 - **Expensive** **in** **tokens** **and** **turns.** A successful task can still take a hundred requests, each
re-reading a growing context. Tool definitions alone can dominate early turns: 162 connected
MCP tools occupy about 46k tokens per request before any work starts (Section 3.2).

 - **Tiring.** An agent can finish the job while a person restates constraints, checks progress, and
relays context across sessions.

 - **Repetitive.** A good workflow stays trapped inside one session; the next teammate or repository
starts over.


These costs are not cosmetic. In a randomized trial with experienced open-source maintainers, early2025 AI tools _increased_ completion time by 19% even though participants believed AI had sped
them up (Becker et al., 2025); OpenAI’s account of agent-native engineering likewise names human
time and attention as the binding resource (Lopopolo, 2026). Following Schwartz et al. (2020),
we treat cost alongside quality as a first-class result, extending the denominator beyond machine
compute to human attention and reusable capability, and evaluating the full system—a single model
or role-assigned model pair inside a harness—against a verifier.

This report makes three contributions, with deliberately uneven empirical maturity across layers:


 - **A unified efficiency model** (Section 2): value over resource as a ratio of suite totals, per-layer
denominators (including multi-model price-weighted cost), cross-layer propagation equations,
and a pre-specified non-inferiority quality gate.


3

MiniMax Code: Harness Engineering for Agent Efciency


Scarce resource Metric & denominator
Layer Typical waste
(who pays) (Section 2)



Machine tokens
Token Efficiency
(the machine)



Attention
Efficiency


Leverage
Efficiency



Human attention
(the individual)

Reusable
capability (the
team)



Unused tool defnitions; full tool
outputs pasted back; prefix
mutations that miss cache

Restating constraints; relaying
between sessions; polling progress;
avoidable rework

Know-how stays in one session; large
context holding cost per installed
tool



_𝜂_ tok = _𝑊_ / _𝜏_, Eq. (3);
_𝜂_ cost = _𝑊_ / _𝐶_ cost, Eq. (4)


_𝐸_ = _𝑊_ / _𝐴_, attention

_𝐴_
minutes, Eq. (6)


Λ _𝑐_ = [∑︁] Δ/( _𝐵_ + _𝑀_ ), build
& upkeep _𝐵_ + _𝑀_, Eq. (8)



Table 1 | The three scarce resources and efficiency layers. Token and attention efficiencies divide
accepted work _𝑊_ (Section 2.1) by current resource spend; leverage Λ _𝑐_ measures dimensionless savings
per unit of capability cost, lowering future task denominators (Section 2.3) under the same quality
gate (Section 2.4).


 - **Controlled token-layer and cross-harness evidence** (Sections 3 and 6): mechanisms targeting
each term of the repeated context bill—Tool Search, programmatic tool calling (PTC), prefixcache-friendly windows, compaction and memory, and compact browser- and computer-use
perception—evaluated on an M4 checkpoint and across Flash-tier models (M3.1-Flash and
DeepSeek-V4.1-Flash-1017), alongside an eight-harness comparison on 230 tasks.

 - **Attention and leverage protocols, plus cost-efficient model pairing** (Sections 4 and 5): an
attention conversion protocol and eight-group evaluation across concurrency caps ( _𝐾_ ∈{3 _,_ 5})
and a 45-setting sensitivity grid; a 111-task coordinator–worker study showing that pairing an
M4 coordinator with M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers cuts price-weighted
cost by 55%–77% vs. M4 High + M4 Medium under the API pricing scenario while retaining
high coordinator rubric scores; and a break-even reuse account for skills, plugins, and Mini
Apps.


To support inspection and reproduction of the harness mechanisms studied here, the standalone
terminal client, headless CLI, and in-process runtime of MiniMax Code are open-sourced under the
MIT license at `[https://github.com/MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)` .


**1.2.** **Three Scarce Resources**

Table 1 and Figure 2 contrast the three resources. Machine tokens are billed on every request, so static
prefixes and accumulated tool outputs are paid repeatedly. Human attention cannot be parallelized

_𝐴_
across concurrent sessions without switching overhead ( recap) and repeated steering. Reusable
capabilities—skills, plugins, and Mini Apps—require up-front attention to build and add per-request
holding cost unless the harness bounds their context footprint. The order token → attention →
leverage runs from the most frequent machine cost to team-level compounding, matching how gains
propagate (Section 2.3).


**1.3.** **Harness and Model, Tuned Together**

This report is written from the harness side. In MiniMax Code, the open-source terminal interface
and turn loop (first-party code under the MIT license, retaining upstream notices) build on MITlicensed `pi` ( `pi-mono` ) (Zechner, 2026) and Apache-2.0 `sandbox-runtime` (Anthropic, 2026b),


4

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p5-1.png)







![](../images/source-p5-2.png)









![](../images/source-p5-3.png)







Figure 2 | Where an agent workflow spends each resource (schematic; heights and lengths are not
measurements). Every request re-reads its context, human attention handles sessions one at a time,
and a reusable capability is built once to lower the cost of later tasks.



with context, tool-discovery, programmatic-calling, perception, coordination, and capability layers
built on top (Figure 3). Because interface choices alter what the same model achieves (Yang et al.,
2024), we treat efficiency as a property of the pair ( **m** _, ℎ_ )—model policy **m** and harness _ℎ_ —under four
working rules: (1) validate every change against the quality gate of Section 2.4; (2) recalibrate harness
thresholds when models change; (3) test whether harness gains transfer across model generations
(M3.1-Flash to M4) and external Flash families (DeepSeek-V4.1-Flash-1017, Section 6.4); and (4)

exploit role asymmetry—delegated workers consume roughly 90% of tokens while the coordinator
consumes roughly 10% yet governs constraint preservation and acceptance—by pairing an M4
coordinator with Flash-tier workers on routine and delegated work while keeping M4 solo for complex
single-session tasks (Section 4.4). We apply the same efficiency discipline to developing the harness
itself, iterating rapidly with lightweight terminal builds on small human-reviewed diagnostic slices
before validating suite-wide quality and cost gains on full and held-out benchmarks (Section 6.1).
We do not describe model training; all claims concern how the harness behaves with a given model

checkpoint.


5

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p6-1.png)











































**Open-Source** **Runtime** **(** **`@minimax/code`** **`0.8.0`** **)**
`pi` turn loop (MIT), `sandbox-runtime` (Apache-2.0),
and host permission gate.



**System-Wide** **Quality** **Gate** **(** _𝑄_ ≥ _𝑄_ 0 − _𝜀_ **,** **Section** **2.4)**

- **57.1%** raw tokens vs. Claude Code on M4 (230 tasks,
−0.59 pt; Section 6.5).



Figure 3 | Whole-system architecture of MiniMax Code ordered along the three efficiency layers
(Token → Attention → Leverage). Inside each session, five mechanisms bound token and observation

costs; across sessions, an M4 coordinator (∼10% of delegated tokens) manages one human thread
and external state, pairing with Flash workers on routine work while keeping M4 solo for tightly
coupled tasks; across tasks, packaged capabilities compound savings under a system-wide quality
gate.


### **2. Efficiency Modeling**

This section formalizes value, per-layer resource denominators, cross-layer propagation, and the noninferiority quality gate shared across Sections 3–6 (full notation summary in Appendix B, Table 17).


**2.1.** **Definition**

We evaluate a system _𝑠_ = ( _𝑚, ℎ_ )—a single model _𝑚_ or multi-model policy **m** inside harness _ℎ_ —on

a task suite X. Each task _𝑥_ ends with a normalized verifier score _𝑞_ ( _𝑥_ ; _𝑠_ ) ∈[0 _,_ 1], inducing binary
acceptance _𝑎_ ( _𝑥_ ; _𝑠_ ) ∈{0 _,_ 1} (pass/fail on binary suites, or strict full credit _𝑎_ ( _𝑥_ ; _𝑠_ ) = **1** [ _𝑞_ ( _𝑥_ ; _𝑠_ ) = 1]
on partial-credit suites; Appendix B.2), with task weight _𝑤_ ( _𝑥_ ) _>_ 0 (such as professional completion


6

MiniMax Code: Harness Engineering for Agent Efciency


time (Kwa et al., 2025); _𝑤_ ( _𝑥_ ) ≡ 1 in all experiments here, summing over scheduled runs).



**Definition** **2.1** (Efficiency) **.** Let _𝑐𝑘_ ( _𝑥_ ; _𝑠_ ) ≥ 0 be the amount of scarce resource _𝑘_ consumed on task
_𝑥_ (accepted or not), and _𝑐_ [sh] _𝑘_ [(] _[𝑠]_ [)] [≥] [0 be shared consumption not attributable to a single task (such as]



_𝑥_ (accepted or not), and _𝑐_ [sh] _𝑘_ [(] _[𝑠]_ [)] [≥] [0 be shared consumption not attributable to a single task (such as]


_𝐴_ _𝑘_
cross-task switching recap or global coordinator overhead). Delivered value and resource- efficiency
are



_𝑘_ [(] _[𝑠]_ [)]



_𝑊_ ( _𝑠_ ) =



∑︁



_._
(1)



_𝑥_ ∈X



_𝑊_ ( _𝑠_ )
_𝑤_ ( _𝑥_ ) _𝑎_ ( _𝑥_ ; _𝑠_ ) _,_ _𝜂𝑘_ ( _𝑠_ ) =
∑



_𝑥_ ∈X _[𝑐][𝑘]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [+] _[𝑐]_ [sh] _𝑘_



Three properties govern all later measurements. First, _𝜂𝑘_ is a _ratio of totals_, not a mean of per-task

_𝑊_
ratios: rejected runs add zero to and their full cost to the denominator, so failing cheaply never looks
efficient; at _𝑤_ ≡ 1, 1/ _𝜂_ tok is tokens per accepted task (on continuous-score suites without a binary
pass threshold, we pair mean quality _𝑄_ ( _𝑠_ ) = |X|1 ∑︁ _𝑥_ ∈X _[𝑞]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [with per-task spend] _[ 𝐶][𝑘]_ [(] _[𝑠]_ [)/|X|][, matching]



pass threshold, we pair mean quality _𝑄_ ( _𝑠_ ) = |X|1 ∑︁ _𝑥_ ∈X _[𝑞]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [with per-task spend] _[ 𝐶][𝑘]_ [(] _[𝑠]_ [)/|X|][, matching]

quality-weighted value _𝑊𝑄_ = |X| _𝑄_ via ( _𝐶𝑘_ /|X|)/ _𝑄_ = _𝐶𝑘_ / _𝑊𝑄_ ). Second, the token and attention layers
share the numerator _𝑊_ ( _𝑠_ ), while the leverage layer prices reusable capabilities by dimensionless
return Λ _𝑐_ in saved tokens or minutes per unit of capability cost, allowing gains across all three layers

_𝑚_ _ℎ_ _ℎ_
to compose over a task stream (Section 2.3). Third, holding fixed across harnesses 1 and 0 defines
the harness gain ratio and cross-model interaction:



∑︁




[|] _[ ℎ]_ [0][;] _[𝑚]_ [new][)]

_[𝜂][𝑘]_ [(] _[𝑚, ℎ]_ [1][)] _𝐼𝑘_ = _[𝐺][𝑘]_ [(] _[ℎ]_ [1]

_𝜂𝑘_ ( _𝑚, ℎ_ 0) _[,]_ _𝐺𝑘_ ( _ℎ_ 1 | _ℎ_ 0 ~~;~~ _𝑚_ old)



_𝐺𝑘_ ( _ℎ_ 1 | _ℎ_ 0; _𝑚_ ) = _[𝜂][𝑘]_ [(] _[𝑚, ℎ]_ [1][)]



_𝐺_ _[𝑘]_ _𝑘_ [(] ( _[ℎ]_ _ℎ_ [1] 1 | [|] _[ ℎ]_ _ℎ_ [0] 0 ~~;~~ _[𝑚]_ _𝑚_ [new] old) [)] _[,]_ (2)



where _𝐺𝑘_ _>_ 1 indicates a transferable harness gain and _𝐼𝑘_ measures whether that gain grows or shrinks
on a stronger or external model (Section 6.4).


**2.2.** **Three Layers: Denominators and Metrics**

**Token layer.** Across all _𝑁_ tot = [∑︁] _𝑥_ ∈X _[𝑁][𝑥]_ [model requests of the suite (including any shared coordinator]

calls), request _𝑗_ reads _𝐿_ _𝑗_ input tokens ( _𝜅_ _𝑗_ from prefix cache) and generates _𝑜_ _𝑗_ output tokens. Singlemodel weighted token cost normalizes uncached input to _𝛼_ u = 1:



_,_ _𝜂_ tok = _[𝑊]_ _𝜏_ _[,]_ (3)



_𝛼_ u ( _𝐿_ _𝑗_ - _𝜅_ _𝑗_ ) + _𝛼_ c _𝜅_ _𝑗_ + _𝛼_ - _𝑜_ _𝑗_



]︂



_𝜏_ =



_𝑁_ tot
∑︁


_𝑗_ =1




[︂



reported alongside raw components ( [∑︁] _𝐿_ _𝑗_, [∑︁] _𝜅_ _𝑗_, [∑︁] _𝑜_ _𝑗_, and per-run request count _𝑁_ ) so readers can
re-weight. When a workflow pairs models of different price and capability—such as an M4 coordinator
over M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers (Sections 3.5 and 4.4)—let _𝑚_ _𝑗_ be the model
serving request _𝑗_ with unit prices ( _𝑝𝑚_ [u] _[, 𝑝]_ _𝑚_ [c] _[, 𝑝]_ _𝑚_ [o] [)][:]



_𝑚_ [u] _[, 𝑝]_ [c]



_𝑚_ [c] _[, 𝑝]_ [o]



_𝑚_ [o] [)][:]



_𝑚_ [c] _𝑗_ _[𝜅]_ _[𝑗]_ [+] _[𝑝]_ [o]



_𝑚_ _𝑗_ _[𝑜]_ _[𝑗]_



_𝑝_ [u]



_𝑚_ [u] _𝑗_ [(] _[𝐿]_ _[𝑗]_ [−] _[𝜅]_ _[𝑗]_ [)] [+] _[𝑝]_ [c]



]︂



_𝑊_
_,_ _𝜂_ cost = _𝐶_
cost



_,_
(4)



_𝐶_ cost =



_𝑁_ tot
∑︁


_𝑗_ =1




[︂



whose reciprocal _𝐶_ cost/ _𝑊_ is _cost per accepted task_ . Cross-model comparisons report dimensionless cost
ratios normalized to the all-M4 reference (1 _._ 00×, such as M4 High + M4 Medium in Section 4.4)
alongside explicit API rate-card schedules and CNY totals.

Within a single run of _𝑁_ requests, decomposing request _𝑗_ into system prompt _𝑆_, tool declarations _𝐷_ _𝑗_,

accumulated history _𝐻_ _𝑗_ ≈( _𝑗_ - 1) _𝑔_, and turn input _𝑢_ _𝑗_ (Figure 4),



_𝐿_ _𝑗_ ≈ _𝑁_ ( _𝑆_ + _𝐷_ [¯] + ¯ _𝑢_ ) + _𝑔_ _[𝑁]_ [(] _[𝑁]_ [−] [1][)] _._ (5)

~~2~~


7



_𝐿_ _𝑗_ = _𝑆_ + _𝐷_ _𝑗_ + _𝐻_ _𝑗_ + _𝑢_ _𝑗,_



_𝑁_
∑︁


_𝑗_ =1

MiniMax Code: Harness Engineering for Agent Efciency


_𝑁_ _𝑁_
Static prefixes are paid times and history grows quadratically in . Each mechanism in Section 3
targets a distinct term: Tool Search shrinks _𝐷_ _𝑗_, PTC and action batching cut _𝑁_ and _𝑔_, compaction and
compact perception bound _𝑔_, and compaction-window freezing preserves cache hits _𝜅_ _𝑗_ .


_𝑆_ : system prompt _𝐷_ _𝑗_ : tool declarations _𝐻_ _𝑗_ : accumulated history _𝑢_ _𝑗_ : turn input



**(a) Unbounded loop: context tax compounds**


_𝑗_ _𝑁_
Request ( turns)



![](../images/source-p8-1.png)

_𝑗_ _𝑁_
Request (reduced )



**(b) MiniMax Code: bound each term**





_𝑔_


_𝑁_



![](../images/source-p8-2.png)

Figure 4 | Anatomy of the repeated context bill of one run (schematic), Eq. (5). (a) Without bounding,
inline declarations _𝐷_ _𝑗_ are re-billed across all _𝑁_ requests and raw history _𝐻_ _𝑗_ ≈( _𝑗_ - 1) _𝑔_ compounds
quadratically. (b) Section 3 bounds each term: compaction-window freezing preserves the byteidentical cached prefix _𝜅_ _𝑗_, PTC and compact perception bound per-step growth _𝑔_, Tool Search shrinks

_𝐷_ _𝑗_, and multi-step programs and batches cut request count _𝑁_ .



**Attention layer.** Human attention _𝐴_ counts active goal minutes across the |X| tasks—on-task reading

_𝐴_ read _,𝑖_, on-task writing _𝐴_ write _,𝑖_, and between-task recap _𝐴_ recap (re-orienting, polling, switching, crosstask finding)—excluding passive waiting:



_𝑊_

_𝑖_ [(] _[𝐴]_ read _,𝑖_ [+] _[𝐴]_ write _,𝑖_ [)] _[,]_ _𝐸_ = _𝜂_ att = _[𝑊]_ _𝐴_



_𝐴_
recap



_𝑊_
_,_ _𝑌_ =
_𝐴_ ∑ [(] _[𝐴]_



_𝐴_ [=] _[ 𝛾𝑌.]_



_𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_ )︁ + _𝐴_ recap _,_ _𝛾_ = 1 −



_𝐴_ =



|X|
∑︁


_𝑖_ =1



(︁



_𝑖_ (6)


_𝛾_ _𝑌_ _𝐸_
Here is on-task share, is on-task return, and is accepted work per attention minute (Section 4
also reports hourly throughput _𝐸_ hr = 60 _𝐸_ in tasks/h). Comparing coordinator harness _ℎ_ 1 against

_ℎ_ _𝑚_
single-session baseline 0 at matched worker model factors into amplification and retention:




- _[𝑌]_ [1]
_𝑌_
0



_𝐺_ att( _ℎ_ 1 | _ℎ_ 0; _𝑚_ ) = _[𝐸]_ _𝐸_ [1]

0



_𝛾_
1
=
_𝛾_
0
⏞⏟⏟⏞

amplification



_𝑌_
1
×
_𝑌_
0
⏞⏟⏟⏞

retention



1
≤
_𝛾_
0



_,_
(7)



bounded at unchanged _𝑌_ by 1/ _𝛾_ 0 as in Amdahl’s law (Amdahl, 1967). Because _𝛾_ and _𝑌_ interact—

_𝛾_ _𝑌_ _𝛾_
absorbing switches raises, condensing reports raises even if falls, whereas lossy relay lowers
_𝑌_ - _𝐸_ is the headline metric and ( _𝛾, 𝑌_ ) are read together alongside quality.

**Leverage layer.** Evaluated within one resource ledger—either weighted tokens or attention minutes,
without adding across units—a reusable capability _𝑐_ (skill, plugin, or Mini App) with build cost _𝐵𝑐_,
cumulative upkeep _𝑀𝑐_, and per-reuse saving Δ _𝑐,𝑖_ (mean Δ [¯] _𝑐_ ) over _𝑛𝑐_ uses at non-inferior quality has
dimensionless leverage, amortized task cost, and break-even reuse count:




[∗] _𝑐_ [=] _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_



_._
(8)


8



Δ ~~¯~~ _𝑐_



Λ _𝑐_ =



∑︁ _𝑛𝑐_

_𝑖_ =1 [Δ] _[𝑐,𝑖]_
_𝐵𝑐_ + _𝑀𝑐_



_,_ ¯ _𝑐_ ( _𝑛_ ) = _𝑐_ 0 − Δ [¯] _𝑐_ + _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_




_[𝑐]_

_,_ _𝑛_ [∗] _𝑐_
_𝑛_

MiniMax Code: Harness Engineering for Agent Efciency



When _𝑀𝑐_ consists only of fixed revision upkeep _𝑀𝑐_ [upkeep]



When _𝑀𝑐_ consists only of fixed revision upkeep _𝑀𝑐_ [upkeep] (as on the attention ledger, or for zero-footprint

capabilities), ¯ _𝑐_ ( _𝑛_ ) approaches _𝑐_ 0 − Δ [¯] _𝑐_ past finite break-even _𝑛_ [∗] _𝑐_ [(Figure][ 5][); when] _[𝑀][𝑐]_ [also accrues per-]



capabilities), ¯ _𝑐_ ( _𝑛_ ) approaches _𝑐_ 0 − Δ [¯] _𝑐_ past finite break-even _𝑛_ [∗] _𝑐_ [(Figure][ 5][); when] _[𝑀][𝑐]_ [also accrues per-]

request token holding cost across unrelated turns, that ongoing tax shifts the asymptote and requires
a minimum per-request reuse rate to break even (Section 5.3).



cost per task



![](../images/source-p9-1.png)







4 8 12 16 20

_𝑛_
reuses

Figure 5 | Amortized cost per task of a reusable capability under fixed build and revision upkeep _𝐵_ + _𝑀_,
Eq. (8) (ongoing token holding cost shifts the asymptote as derived in Section 5.3). Past break-even
_𝑛_ [∗], each further reuse yields a net saving approaching _𝑐_ 0 − Δ [¯] .


**2.3.** **Propagation Across Layers**


_𝑊_
Because the token and attention layers share, attention efficiency factors through token efficiency
(Figure 6):



= _𝛾𝜂_ tok _𝜌_ [task] _,_ _𝐺_ att = _𝛾_ _[𝛾]_ [1]

0



_𝑊_
_𝐸_ =



_𝜌_ [task]

1
_𝜌_ [task]



1 _,_

(9)

[task]

0



_𝜏_

⏞⏟⏟⏞



× _𝐺_ tok ×



_𝜂_ tok



_𝜏_
×
_𝐴_

⏞⏟⏟⏞

_𝜌_



where _𝐴_ [task] = [∑︁] _𝑖_ [(] _[𝐴]_ read _,𝑖_ [+] _[𝐴]_ write _,𝑖_ [)] [and] _[𝜌]_ [task] [=] _[ 𝜏]_ [/] _[𝐴]_ [task] [measures weighted agent tokens sustained per]

_𝑛_ _𝑤_ _𝑛_
on-task human minute. With int interventions of mean writing time ¯ and sw switches of resumption
_𝑟_
cost ¯,
∑︁



where _𝐴_ [task] = [∑︁]



_𝐴_ write _,𝑖_ ≈ _𝑛_ int _𝑤,_ ¯ _𝐴_ recap ≈ _𝑛_ sw ¯ _𝑟._ (10)



_𝑖_

Leaner, cleaner contexts lengthen autonomous spans and reduce lost-in-the-middle constraint drift (Liu

_𝑛_ _𝑊_ _𝜌_
et al., 2024), lowering int, while simply burning more tokens for unchanged raises and lowers

_𝜂_ _𝐸_
tok identically without moving . On the attention ledger, freed minutes fund capability creation and
revision upkeep ( _𝐵𝑐_ + _𝑀𝑐_, with attention-layer return Λ _𝑐_ ), closing the loop over a task stream of value
_𝑊𝑃_ and baseline attention _𝐴_ [0] _𝑃_ [:]



_𝑊𝑃_
_𝐸𝑃_ =
_𝐴_ ~~[0]~~ [−] [∑] [(][Λ] [−]



_._
(11)



_𝑃_ [−] [∑]



_𝑐_ [(][Λ] _[𝑐]_ [−] [1][) (] _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_ [)]



Capabilities with Λ _𝑐_ _>_ 1 compound efficiency across future tasks; unused capabilities (Λ _𝑐_ _<_ 1) lower
it.


9

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p10-1.png)



















**Quality gate on every arrow:** a gain counts only if _𝑄_ ( _𝑚, ℎ_ ) ≥ _𝑄_ ( _𝑚, ℎ_ 0) − _𝜀_ (Section 2.4)


Figure 6 | Serial transmission across the three layers, Eqs. (9)–(11). Every transfer must clear the
same quality gate (Section 2.4).


**2.4.** **Quality Constraint**

Abandoning hard, below-average-efficiency tasks _𝐹_ artificially inflates _𝑊_ / _𝐶_ whenever



_𝑊_ - _𝑊𝐹_


_𝐶_ - _𝐶𝐹_



_𝐶𝐹_




_>_ _[𝑊]_




_[𝑊]_ ⇐⇒ _𝑊𝐹_

_𝐶_ _𝐶_



_<_ _[𝑊]_ _𝐶_ _[.]_ (12)



Every harness optimization is therefore posed subject to an explicit quality gate:

max _ℎ_ _𝜂𝑘_ ( _𝑚, ℎ_ ) subject to _𝑄_ ( _𝑚, ℎ_ ) ≥ _𝑄_ ( _𝑚, ℎ_ 0) − _𝜀,_ (13)

with _𝜀_ = 0 _._ 05 on the native 0–1 scale—equivalent to 5 points on 100-point suites and 5 percentage

_ℓ_
points on pass-rate suites—fixed _before_ execution and tested via the lower bound of the 95% paired
task-bootstrap intervaland Figure 7). Comparisons run without a pre-specified margin report intervals without claiming a[ _ℓ, 𝑢_ ] for Δ [ˆ︂] _𝑄_ = _𝑄_ ( _𝑚, ℎ_ ) − _𝑄_ ( _𝑚, ℎ_ 0) (Efron, 1979) (one-sided _𝛼_ = 0 _._ 025; Table 2
formal optimization verdict, reporting resource savings accompanied by a score drop separately as
cost–quality trade-offs.

Quality (Δ [ˆ︂] _𝑄_ with 95% CI [ _ℓ, 𝑢_ ]) (Target resource _𝐶𝑘_ ) Verdict



_ℓ>_
Superior ( 0) Not higher Valid optimization
Non-inferior (− _𝜀<_ _ℓ_ ≤ 0) Lower Valid optimization



_ℓ>_ Quality–cost trade-off; reported
Superior ( 0) Higher
separately



Inferior ( _𝑢_ ≤− _𝜀_ ) Lower Cost–quality trade-off (not a valid
optimization); reported separately



Crosses margin ( _ℓ_ ≤− _𝜀<_ _𝑢_ ), or
_ℓ_ ≤ 0 without fixed _𝜀_ Lower



Inconclusive gate (not claimed as
optimization; add runs or report
trade-off)



Not superior ( _ℓ_ ≤ 0) Not lower Not an optimization (equal/higher cost
or regression)



Table 2 | Decision rule for every efficiency claim in this report on the layer’s target resource _𝐶𝑘_ ( _𝜏_, _𝐶_ cost,

_𝐴_
or ), reported alongside task score, success rate, raw/uncached/cached/output tokens, requests,
retries, and tokens per accepted task.


10

MiniMax Code: Harness Engineering for Agent Efciency



_𝑄_
quality



![](../images/source-p11-1.png)





_𝑄_ 0


_𝑄_ 0 − _𝜀_













resource _𝐶𝑘_ (tokens, requests, minutes)

Figure 7 | The quality-constrained decision plane (schematic). Savings count as valid optimizations
only when the 95% CI stays above _𝑄_ 0 − _𝜀_ .

### **3. Token Efficiency**


_𝜏_
Token efficiency seeks the same accepted work with fewer weighted tokens, Eq. (3). Section 3.1
diagnoses the repeated context bill of an agent loop; Sections 3.2–3.6 present the five harness mechanisms that bound each term—Tool Search, programmatic tool calling, prefix-cache-friendly windows,
compaction and memory, and compact browser and desktop perception. Following Section 6.1, each
mechanism was iterated rapidly via offline request-assembly replays or lightweight terminal builds on
small human-reviewed diagnostic traces before locked evaluations—primarily full-suite runs on an M4
checkpoint, complemented by deterministic skill-catalog replay (Section 3.4) and a long-conversation
compaction-threshold sweep on M3.1-Flash (Section 3.5).


**3.1.** **Problem: The Invisible Context Tax**

An agent pays for its context on every request, not once. By Eq. (5), system instructions, tool declara
_𝑁_
tions, and accumulated tool outputs are re-billed across all requests of a run—at the cached weight

_𝛼_ _𝛼_
c while the prefix stays byte-identical, and at the full uncached weight u after the first differing byte.
Two components grow without doing task work: tool definitions scale with connected servers rather
than with the user’s goal (46,168 estimated tokens per request across 162 MCP tools), and verbose
intermediate tool outputs remain in _𝐻_ _𝑗_ to be re-read on every later turn. Short sessions pay primarily
for the static prefix; long sessions pay quadratically for accumulated history. Tool Search bounds

_𝐷_ _𝑗_ (Section 3.2), window freezing preserves _𝜅_ _𝑗_ (Section 3.4), and PTC, compaction, and compact

_𝑁_ _𝑔_
perception jointly cut request count and per-step history growth (Sections 3.3, 3.5, and 3.6).


**3.2.** **Tool Search**

Tool Search targets the declaration term _𝐷_ _𝑗_ in interleaved reasoning–acting loops (Schick et al., 2023;
Yao et al., 2023). While a harness can keep its built-in tools lean, user-connected MCP servers (Anthropic and Model Context Protocol contributors, 2024) and plugins inject full JSON Schemas into
every turn. Across the 32 MCP servers (162 tools) of our tool-use suite, inline declarations occupy
46,168 estimated tokens before work starts (Figure 9). Even though prefix caching discounts repeated
reads, cached input is not free: with all tools inline in Table 3, tool schemas account for roughly 60%


11

MiniMax Code: Harness Engineering for Agent Efciency


of total input tokens and—at _𝛼_ c = 0 _._ 2—remain the single largest share of weighted cost _𝜏_ (about
40%).

**What is deferred.** Core file, search, and shell tools used on nearly every turn stay inline. Extension
tools from MCP servers and plugins stay inline while their schemas total at most 27.5k estimated tokens
and at most 64 tools (respecting provider function-count limits); beyond either cap, all extension tools
are _deferred_ together (using window-relative caps on smaller contexts and PTC turns; Appendix D.1).

**Discovery, catalog, and lossless repair.** Two client-side discovery tools replace deferred declarations
across any model API (unlike provider-specific server-side search (Anthropic, 2025)): `tool_search`
ranks deferred schemas with BM25 (Robertson and Zaragoza, 2009) over names, descriptions, and
parameters (contrasting with learned API retrievers (Qin et al., 2024)), returning exact single-tool
matches or paged `mcp__<server>` listings; `mcp_invoke` executes a deferred tool under the same
validation, hooks, and permission gates as a direct call. Because cross-lingual Chinese queries over
English schemas reached only 0.111 Recall@5 offline (versus 24/24 exact-name hits), every request
carries a ≤ 2 _,_ 000-token server-grouped _catalog_ (listing each server in full or as a one-line tool count
so partial listings never imply missing tools). Because deferred arguments travel without an inline
JSON Schema, `mcp_invoke` applies lossless round-trip type coercion (such as numeric strings or
object-wrapped arrays) before schema validation; on M3.1-Flash repair lowered call errors from
3.15% to 0.46%, whereas M4 already sits near a 0.41%–0.31% floor.

**Prefix** **stability** **within** **a** **compaction** **window.** Re-planning the tool list whenever MCP servers
connect or disconnect mid-session would mutate the prefix and incur an extra ( _𝛼_ u - _𝛼_ c) _𝜅_ cache
miss—roughly 4× the input cost of a cached turn at 150k context and _𝛼_ c = 0 _._ 2. Tool Search instead
freezes inline declarations and the catalog across each compaction window (Figure 8): schemas
fetched via `tool_search` stay in conversation tool results rather than mutating the tool list, removed
tools return an explicit unavailable notice, and mid-window tool changes arrive as user-message
notices appended after the cached prefix.


_𝑡_
**Turn** first request of the window



Tool declarations
System prompt
frozen for the window



Deferred-tool catalog _𝑡_

Conversation history User message
request-only, frozen



Between turns an MCP server is added, removed, or changes a tool: the tool list and catalog stay unchanged; new
tools are only searchable, removed tools return “not available”, and the change is stated in the next user message.


**Turn** _𝑡_ + 1 after the change



Tool declarations
System prompt

byte-identical



Deferred-tool catalog

byte-identical



History incl.

_𝑡_
user message



Availability notice
+ user message _𝑡_ + 1



_𝑡_
cached prefix: everything sent in turn is reused new input


Without the window, re-planning the tools would change the tool list or catalog and invalidate the cache from that
point on, so the whole conversation history would be re-processed as uncached input. The window ends at the next
compaction, which rewrites the history anyway; the following turn plans the tool set again from the current tools.


Figure 8 | Request layout within one compaction window. Mid-session tool changes arrive as trailing
notices rather than mutating declarations or catalog bytes, preserving the cached prefix.


**Evaluation and process trade-offs.** We evaluated Tool Search on an M4 checkpoint (direct tool calls,
five epochs, pre-specified margins (Piaggio et al., 2012); Appendix B.3) across a 42-task bilingual


12

50k


40k


30k


20k


10k



MiniMax Code: Harness Engineering for Agent Efciency


All tools inline (Tool Search off) Tool Search, 512k or 1M window



![](../images/source-p13-1.png)





0
(5)



(32)



(94) (129) (162)

MCP servers connected (tools)



(94)



(129)



Figure 9 | Tool-definition tokens per request as 32 MCP servers (162 tools) connect one by one (offline
count; core tools excluded). Inline declarations grow to 46.2k tokens at 162 tools; under the 27.5k
fixed budget (512k/1M windows), the 64-tool cap defers all MCP tools from the 12th server on (66
tools) to roughly 2.0k tokens per request (on a 128k window, the 0 _._ 15× cap of 19.2k triggers one
server earlier).


suite over 32 MCP-Atlas servers (Bandi et al., 2026) (−5 pt margin) and a 16-task threshold suite
across seven 25k–44k pools (−3 pt margin), pricing _𝜏_ at _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4 (Table 3, Figure 10). With

_,_ _𝜏_
162 tools, deferral halves input tokens (1 016k to 545k) and cuts estimated cost by 44% [26, 64]
(−43 _._ 8% point estimate) at +4 _._ 5 pt non-inferior pass rate: the first request carries 43k fewer tool

tokens while uncached input barely moves, because the saving comes from cached prefix that every
request re-reads. On the threshold suite, the 27.5k budget saves 45% of input and 39.2% of cost
across 25k–44k pools (38%–64% at each pool size); the 1.3k-token catalog cuts total input by 11%
by moving the first valid tool call 39% earlier (request 6.3 to 3.8); and the window freeze raises
post-change byte-identical prefixes from 0% to 100% across 54 paired sessions, cutting uncached
input by 95.9% (matching M3.1-Flash’s −94 _._ 7%). Deferral’s overhead shows up in process metrics
rather than pass rate: searching shifts the first valid tool call about one request later (2 _._ 9 → 3 _._ 9
on the main suite, 2 _._ 0 → 2 _._ 8 on the threshold suite), adds 3.5 requests per session (13 _._ 3 → 16 _._ 8,
+26%), doubles call errors from 0.13 to 0.26/session, and triggers benign searches on 2 of 30 no-tool
sessions—yet total input still falls by half because every request re-reads 43k fewer prefix tokens.


**3.3.** **PTC**

While Tool Search shrinks _𝐷_ _𝑗_, programmatic tool calling (PTC) targets request count _𝑁_ and history

growth _𝐻_ _𝑗_ in Eq. (5), building on executable code actions (Wang et al., 2024) and typed code APIs
over tools (Anthropic, 2025; Jones and Kelly, 2025; Varda and Pai, 2025).

**Programs over tools and cache interaction.** With PTC active, the model writes an async JavaScript
body for `run_code` that invokes `tools.*` inside a sandboxed worker with no ambient filesystem,
network, or process globals. Every `tools.*` call traverses the host’s standard schema validation,
hooks, and permission approvals, returning structured error values instead of throwing so one failed
call does not discard sibling results. User-interaction, session-control, skill-loading, `tool_search`,
and subagent-dispatch tools remain top-level so the model loads deferred schemas before generating


13

MiniMax Code: Harness Engineering for Agent Efciency


Tool Search, 162 tools Catalog Budget, 25k–44k sets

Per session (mean) All inline On Without With All inline 27.5k

Pass rate (%) 88.5 93.0 92.0 93.0 84.7 87.4
Δ pass, pt [95% CI] +4 _._ 5 [−0 _._ 5, +10 _._ 5] +1 _._ 0 [−3 _._ 5, +5 _._ 5] +2 _._ 7 [−1 _._ 1, +7 _._ 9]
Margin, pt −5 −5 −3

Input tokens 1,016k 545k 613k 545k 1,165k 636k
Uncached input tokens 34.9k 29.0k [†] 35.5k 29.0k 38.2k 30.3k
Requests 13.3 16.8 18.0 16.8 [†] 16.5 15.1 [†]

Input tokens per pass 1,148k 586k 666k 586k 1,376k 727k
Est. cost, relative [95% CI] −43 _._ 8% [−64 _._ 3, −25 _._ 8] −11 _._ 6% [−21 _._ 3, −2 _._ 5] −39 _._ 2% [−57 _._ 7, −23 _._ 0]

_𝐺_
tok, Eq. (2) 1.87 1.14 1.70

Table 3 | Tool Search on an M4 checkpoint, direct tool calls, mean per session (200 main-suite pairs
across 40 gradable tasks; 555 threshold-suite pairs; Appendix B.3). All three comparisons clear their
pre-specified non-inferiority margins; paired resource differences are significant (95% CI excludes
zero) except †.


**(a) Δ pass rate (pt)** **(b) Ratio to baseline (×)**


**Catalog and search**
vs. search without a catalog


**Deferral at 27.5k tokens**
vs. all tools inline, 25k–44k-token
tool sets

**Deferral of 162 tools**
vs. tool discovery disabled


**Argument repair**
vs. deferral without repair


**Compaction-window freeze**
vs. tool set planned every turn

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||||||
||||||||||
||||||||||



Δ pass rate, 95% CI Pre-specified non-inferiority margin

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||
|||||||||


Input tokens Call-error rate Uncached input after a tool change

Filled markers: interval excludes 1× (b) or lies above the margin (a); hollow: otherwise.
Bars: 95% confidence intervals. All tools called one per request.

Figure 10 | Controlled Tool Search evaluations on M4. (a) Pass-rate change with 95% CI and prespecified margin. (b) Variant-to-baseline resource or error ratios (1× = no change). Four of five
components pass; argument repair is absorbed by M4’s low baseline error rate.


14

MiniMax Code: Harness Engineering for Agent Efciency


a program. Inside `run_code`, tools appear as compact TypeScript signatures (13k–17k tokens for
25k–44k JSON Schemas, setting the deferral threshold to 0 _._ 15 × window); toggling PTC mode starts a
fresh compaction window (one cache miss), after which batching parallel reads and filtering outputs
inside JS avoids dozens of cached-context re-reads—for example, collecting 25 product records in 3
program requests (14 total) versus 69 single-step collection requests (93 total).

**Evaluation** **and** **the** **GDPval** **trade-off.** On an M4 checkpoint at max reasoning effort across our
150-task internal coding benchmark and 63 GDPval tasks (Patwardhan et al., 2026) (three runs per
task; Table 4 and Figure 11), PTC cuts tokens per run by 23% and 44% (0 _._ 77× and 0 _._ 56×) and
model requests by 28% and 36% (0 _._ 72× and 0 _._ 64×), mainly by eliminating repeated reads of cached
context. Coding score rises by +2 _._ 0 pt (49 _._ 1 → 51 _._ 1, 95% CI [−0 _._ 2 _,_ +4 _._ 7], with no pre-registered
margin). On GDPval, mean score shifts by −1 _._ 7 pt (81 _._ 9 → 80 _._ 2, 95% CI [−4 _._ 6 _,_ +0 _._ 7]). Timed-out and
prematurely terminated zero-score runs (four vs. two) account for most of that difference (excluding
affected pairs leaves −0 _._ 7 pt across 184 matched runs), but post-hoc exclusion violates Section 2.4
and no margin was fixed in advance: under Table 2, PTC on GDPval cannot be claimed as a valid
optimization and is reported separately as a cost-saving quality trade-off. An earlier matched-build
M3.1-Flash round on the same suites similarly cut tokens by 13% and 35% and requests by 11% and
31% without significant score change (Appendix B.5, Table 18).


Benchmark Score (0–100) Tokens/run (M) Requests/run

Internal coding benchmark (150 tasks) 49.1 → 51.1 8.08 → 6.24 (−23%) 73.4 → 52.8 (−28%)
GDPval (63 tasks) 81.9 → 80.2 14.92 → 8.36 (−44%) 93.9 → 59.7 (−36%)

Table 4 | PTC off → on with an M4 checkpoint at max effort (three runs per task; scores over all
scheduled runs with failures scored zero; tokens, including cache reads, and requests over completed
runs, 450/450 and 189/188; judge excluded; Appendix B.5).


**3.4.** **Prefix-Cache-Friendly Design**

Serving prefix caches (Gim et al., 2024) match only up to the first differing byte; every subsequent
token pays an extra ( _𝛼_ u − _𝛼_ c) in Eq. (3). MiniMax Code enforces one layout invariant: session-mutable
fields never precede immutable prefix blocks, and unavoidable early catalogs—both the MCP tool list
(Section 3.2) and the system-prompt `<available_skills>` catalog—are frozen per compaction
window, reporting mid-window changes as trailing user-message notices (Appendix D.1).

Replaying request assembly across 61 installed skills (17 built-in, 44 user; 512k window, stub provider;
Appendix B.4) shows that mutating skills without freezing alters the 6.8k system prompt starting at
token 863–4,531 and invalidates the entire conversation history—adding ∼ 120k weighted tokens on
a 150k history at _𝛼_ c = 0 _._ 2—whereas freezing keeps the system prompt byte-identical in every scenario
for a one-turn 140–296-token notice (Table 5). To bound catalog size when users install hundreds of
skills, every enabled skill appears by name while whole descriptions fill a min(2% of window _,_ 5 _,_ 000)token budget ranked by 30-day-decayed usage: from 25 to 2,000 skills, the catalog grows only from
3.1k to 9.6k tokens on a 128k window (3.3k to 12.6k on 1M), capping marginal skill holding cost to
its name (Section 5).


**3.5.** **Compaction and Memory**

For long-horizon sessions, MiniMax Code bounds _𝐻_ _𝑗_ at two levels (building on multi-agent delegation (Wu et al., 2023) and paged context memory (Packer et al., 2023)): splitting execution into
isolated task sessions so the persistent coordinator (Bunny, Section 4.1) never ingests raw tool outputs,


15

MiniMax Code: Harness Engineering for Agent Efciency


Each square is one model request, in call order; color = main action of the request.

Read / search Edit / write Run command

Other Final reply Program combining ≥2 tool calls

**(a) Coding: add “Delete topic” to the topic action sheet (zulip-mobile; hidden tests)**


**PTC off**
134 req.

**PTC on**
64 req.
34 of 63 programs combine ≥2 tool calls

Median of 3 runs per mode: 134 →64 requests, 11.34M →7.18M tokens, 17.6 →19.5 min of agent time; hidden tests
passed in all 6 runs.
Requests per run: off 141/134/109; on 64/94/64. Rows show the run with the median request count in each mode.


**(b) Office document: write a change-control SOP (GDPval; DOCX, rubric-scored)**


**PTC off**
96 req.

**PTC on**
44 req.
25 of 42 programs combine ≥2 tool calls

Median of 3 runs per mode: 96 →44 requests, 10.75M →4.93M tokens, 21.0 →13.9 min of agent time; scores
0.92/0.84/0.87 →0.82/0.85/0.87.
Requests per run: off 115/84/96; on 51/43/44. Rows show the run with the median request count in each mode.

Figure 11 | Illustrative request timelines on the median-request runs of two coding and GDPval
tasks on an M4 checkpoint: median requests fell from 134 to 64 on a Zulip Mobile coding task (6/6
passed) and from 96 to 44 on a GDPval procedure task (three-run mean score 0 _._ 875 → 0 _._ 845; plotted
median-request runs 0 _._ 87 → 0 _._ 87).


Freeze of Freeze on

Change between two turns Identical First difering token System prompt after it Identical Notice

Add one skill no 1,068 5,737 yes 142
Remove one skill no 4,352 2,404 yes 140
Edit one description no 4,531 2,257 yes 296
Install a plugin with five skills no 863 5,934 yes 245
No change yes - 0 yes 0

Table 5 | Request-assembly replay after a skill change (61 skills, 512k window, estimated tokens).
Freezing keeps the system prompt byte-identical and appends a single notice after the cached prefix.


16

MiniMax Code: Harness Engineering for Agent Efciency


and compacting the coordinator asynchronously with on-demand transcript retrieval (Figure 12).

**Coordinator–worker** **hand-offs** **and** **two-model** **routing.** The coordinator interprets requests,
dispatches project-scoped task sessions (runtime-capped at depth one), and reviews structured
completion reports (goal, criteria, status, and head/tail excerpts), passing the user’s verbatim words
and ≤ 500-token active ledger constraints downward as non-persisted reminders while shared
workspace conventions live in `AGENTS.md` . Because coordinator and worker contexts are disjoint,
they bind models independently: keeping M4 on coordination (∼10% of tokens) while routing
bounded worker execution (∼90% of tokens) to M3.1-Flash or DeepSeek-V4.1-Flash-1017 shifts

_𝜏_ _𝐶_
optimization from single-model to multi-model cost, Eq. (4) (evaluated in Section 4.4), trading a
per-worker static-prefix start cost against bounded coordinator history (Section 8.1).

**(a) Message fow**






































|Col1|: goal,<br>assignment_create<br>,<br>done_when user_words<br>(verbatim user request)|Task session<br>(one per assignment)<br>ordinary agent sessions<br>in a project or space;<br>load project rules; routed<br>worker model (e.g.,<br>Flash High); depth-1 cap|Col4|
|---|---|---|---|
||`assignment_create`: goal,<br>`done_when`, `user_words`<br>(verbatim user request)<br>|**Task session**<br>**(one per assignment)**<br>ordinary agent sessions<br>in a project or space;<br>load project rules; routed<br>worker model (e.g.,<br>Flash High); depth-1 cap||
|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|



**(b) Coordinator context (one segment)**



![](../images/source-p17-1.png)







_𝐿_ max = window − min(max output _,_ window/4).
Header budget: min(0 _._ 2 _𝐿_ soft _,_ 25k) tokens.
Older detail is retrieved from the log on demand.

**(c) Properties**



_𝐿_


|hard line095max|Col2|Col3|
|---|---|---|
|**hard line** ≈0_._95_ 𝐿_max|**hard line** ≈0_._95_ 𝐿_max||
|growth room|growth room||
|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn||
|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn|**Background compactor**<br>summary + ledger delta|**Background compactor**<br>summary + ledger delta|



**Isolation**
A task sees its brief, the user’s

words and shared state,
not the coordinator’s turns.



**Hand-off** **up**
Only the final reply returns;

the full transcript stays in
the task session for review.



**Long** **horizon**
Constraints live in the ledger,
not in summaries, so rebuilding

a segment does not drop them.



Figure 12 | Coordinator and task sessions in MiniMax Code. Task sessions never inherit coordinator
history; the coordinator receives structured reports rather than intermediate tool traces.


17

MiniMax Code: Harness Engineering for Agent Efciency


**Asynchronous compaction, retrieval, and long-term memory.** When coordinator input crosses
_𝐿_ soft = 0 _._ 6 _𝐿_ max, the runtime summarizes covered turns in the background (≤ min(0 _._ 2 _𝐿_ soft _,_ 25k)
tokens) and swaps the header before the next turn without rewriting the constraint ledger, while
older details remain searchable on demand and cross-session notes are extracted during idle/archive
windows. On an audited 8-conversation, 144-question subset of BEAM’s 1M tier (Tavakoli et al.,
2025) with M3.1-Flash (Appendix B.4; Table 6 and Figure 13), lowering the compaction trigger
from 0 _._ 95 _𝐿_ max to 0 _._ 6 _𝐿_ max with retrieval cuts main-request cost by 28% (1 _._ 03× → 0 _._ 74×, −26% vs.
default compaction) at unchanged score (+0 _._ 033, 95% CI [−0 _._ 03 _,_ +0 _._ 09]), whereas turning retrieval

_._ _._
off drops score from 0 65 back to 0 47. Main-request cost excludes background compaction calls:

_._ _𝐿_ _._ _𝐿_
although lowering the trigger from 0 95 max to 0 6 max raises compactions per conversation from

_._ _._ _._ _._ _._
4 25 (default) to 7 9, each call summarizes a proportionally shorter segment (1 55M–1 62M vs. 1 40M
cumulative compactor input tokens), keeping uncached upper-bound compactor spend flat across all

_._ _𝐿_
four thresholds ($0.23–$0.27 per conversation, or 11%–12% of main-request cost at 0 6 max) for a
combined replay-plus-compaction cost of 0 _._ 77× (−23% vs. default compaction).


Confguration Compaction line On-demand retrieval Main-request cost Per-turn context Mean score (95% CI)

Default compaction 0 _._ 95 _𝐿_ max None 1.00× 185k 0.47 (0.41–0.52)
Coordinator 0 _._ 95 _𝐿_ max On 1.03× 181k 0.62 (0.53–0.69)
Coordinator 0 _._ 8 _𝐿_ max On 0.92× 164k 0.66 (0.59–0.71)
Coordinator 0 _._ 7 _𝐿_ max On 0.83× 148k 0.65 (0.58–0.72)
Coordinator 0 _._ 6 _𝐿_ max On **0.74** × 130k **0.65** (0.59–0.71)
Coordinator 0 _._ 6 _𝐿_ max Of 0.74× [†] 130k [†] 0.47 (0.43–0.52)

Table 6 | **Not comparable to public BEAM leaderboards.** Compaction-line sweep on adapted BEAM
(M3.1-Flash; scores and per-turn context over 8 conversations, shadow-billed main-request costs over


_._ _𝐿_
3 excluding background compaction and idle memory extraction; Appendix B.4). [†] Shares the 0 6 max
replay trajectory with Retrieval On; retrieval is toggled only during post-replay probing.


0.75



0.70


0.65


0.60


0.55


0.50


0.45


0.40



|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||0.6_L_max|0.7_L_max|0.8_L_max|0.8_L_max|0.8_L_max|
||||||Hard line (0.95<br>_L_max|
|||||||
|||||||
|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|||
|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|
|||||||


0.70 0.75 0.80 0.85 0.90 0.95 1.00 1.05 1.10
Main-request cost per conversation, relative to default compaction







Figure 13 | Main-request cost versus mean score across compaction thresholds on adapted BEAM
(M3.1-Flash; Table 6).


18

MiniMax Code: Harness Engineering for Agent Efciency


**3.6.** **Efficient Perception for Computer and Browser Use**

Browser-use and computer-use agents expose the context tax of Section 3.1 at its largest. An agent
that inspects a page or window through a DOM, accessibility tree, or screenshot after nearly every

_𝑁_
click inflates both terms of Eq. (5) at once: request count, because every look and action costs a
round trip, and history growth _𝑔_, because raw state dumps stay in _𝐻_ _𝑗_ to be re-read on every later
request. Across MiniMax Code’s three product surfaces—the desktop app’s embedded browser, the
TUI’s headless Chrome, and the user’s Chrome extension—all browser tasks share one Browser Core,
while computer-use tasks run on our accessibility and screenshot driver.


_𝑁_ _𝑔_
On both substrates we cut with multi-step execution and with decision-scoped observations.
Figure 14 illustrates the resulting shift on two representative tasks: long chains of alternating single
actions and full-state reads collapse into short sequences of page programs or action batches. The
following subsections detail the three mechanisms behind this shift: browser programs and compact
page observations for browser use, followed by action batches with semantic change feedback for
computer use.

**(a) Browser use: fork every repository of a GitLab user**
**Single steps, PTC off** 132 requests, 15.9M tokens


**Browser programs, PTC on** 26 requests, 1.43M tokens

one program forks four repositories (Figure 15)

**(b) Computer use: pick the best run in a tracking dashboard and complete a paper on Overleaf**
**Original interfaces** 439 requests, 129.7M tokens


**Optimized interfaces** 79 requests, 16.9M tokens



![](../images/source-p19-1.png)

one batch: nine clicks, each followed by a wait



Observation: page query or inspect, window state, screenshot
Single action: navigate, click, type, key, scroll
Other tool or final answer



Program or batch
program with a loop



Figure 14 | Request traces before and after perception optimizations. (a) Browser use, forking
GitLab repositories: single steps vs. browser programs (M3.1-Flash, both passed). (b) Computer
use, dashboard selection and Overleaf editing: original vs. optimized computer-use interfaces (M4
checkpoint, both full credit).


**Browser** **programs.** Wrapping single-step browser calls inside outer `run_code` programs (Sec
_𝑁_
tion 3.3) failed to cut : snapshot element references expire whenever a click navigates or re-renders
the page, and prose receipts cannot be looped over, so most programs still issued a single browser call.
With PTC enabled, the browser tool’s `run_script` instead executes JavaScript in an isolated worker

against a Playwright-style API whose role-, label-, and text-based locators resolve against the live
page on each step with built-in waiting. Because the model already knows Playwright idioms, it writes
one program per sub-goal—look, act, and read back—without inspecting the page first. Intermediate
reads remain inside the worker; only the return value or failure point enters _𝐻_ _𝑗_ (Figure 15).


19

MiniMax Code: Harness Engineering for Agent Efciency

```
  const page = await browser.page();
  const results = [];
  for (const p of ["nvidia-patch", "SimCache", "viewgrades-scraper", "dots"]) {
   await page.goto("/aklsh/" + p + "/-/forks/new");
   await page.getByRole("button", { name: "Select a namespace" }).click();
   await page.getByRole("menuitem", { name: "byteblaze", exact: true }).click();
   const slug = await page.getByRole("textbox", { name: "Project slug" })
                .inputValue();
   await page.getByRole("button", { name: "Fork project", exact: true }).click();
   await page.waitFor({ url: /byteblaze/ });
   results.push({ project: p, slug, url: await page.url() });
  }
  return results; // four summaries enter history; form pages stay in worker
```

Figure 15 | Abridged M4 browser program for the four-repository fork step of the GitLab task in
Figure 14(a), completing all four forks in a single model turn.


**Compact** **observations.** When an observation does enter _𝐻_ _𝑗_, a full browser dump emits every
interactive element with attributes, geometry, and children. Our compact format writes one line
per actionable element—reference, role, name, only decision-relevant states (disabled, checked,
expanded, values), and link targets (Yang et al., 2025)—shrinking per-call `inspect` output to 0 _._ 10×
on WA60 (40 _._ 5k → 4 _._ 2k characters; 7 _,_ 035 → 925 on the row in Figure 16a) and cumulative `inspect`
characters to 0 _._ 18× (0 _._ 10× with short instructions, as lighter reads are called more often). Keeping
link targets ( `href` ) inline lets the model navigate directly to target URLs in one step rather than
falling back to screenshots and coordinate clicks, while truncated pages report remaining element
counts and retain complete element records in Browser Core for targeted follow-up queries.



**(a) Browser use: one table row returned by** **`inspect`**

**Full output** 7,035 characters

```
 { "role": "combobox", "name": "Status user37",
  "state": { "focusable": true, "expanded": false },
  "ref": "browser-element:2-837d...",
  "frame": "browser-frame:e81c...", "actionable": true,
  "rect": { "x": 89, "y": 15, "width": 86, "height": 19 },
  "children": [ { "role": "option", "name": "Active", ...},
   { "role": "option", "name": "Suspended", ...} ] },
 { "role": "button", "name": "Delete user37",
  "state": { "invalid": "false", "focusable": true }, ...},
 ...

```


**Compact output** 925 characters

```
 e1 checkbox Select user37 [checked]
 e2 link user37 [href=/users/37]
 e3 combobox Status user37 [expanded=false]
 e4 button Delete user37
 e5 button Export [disabled] [not-actionable]

```

References are shortened to e1–e5 here. The
selected option of the status box is not in the
compact line; reading it takes one more query.



**(b) Computer use: the result of one click carries what changed**


`Clicked` `at` `(1070.4,` `30.2)` × `1` `(delivery_mode=foreground,` `...)`
```
 Window screenshot: 1433x802 pixels. ...
 Changes in this window since the previous read:
 ~ e1: label "LoanHub - Application Dashboard - Google Chrome" -> "ADP Workforce Now - Login - Google Chrome"
 ~ e39: selected true -> false
 + e93 document web "ADP Workforce Now - Login" [actions=[doDefault,showContextMenu]]
 + e98 entry "User ID" [actions=[activate,showContextMenu]]
 + e99 password text "Password" [actions=[activate,showContextMenu]]
 ...
```

Figure 16 | Compact perception payloads entering _𝐻_ _𝑗_ : (a) full vs. compact browser-use row; (b)
post-click computer-use semantic diff enabling immediate form entry without an extra window read.


**Computer use: batches and change feedback.** Computer-use agents operate over an accessibility
tree and pixels rather than a DOM. `computer_batch` executes a sequence of GUI actions and waits
in one request, stopping at the first failure with progress recorded so far. Instead of returning an
unverified receipt that forces a separate window read, any action on a previously read window re-reads


20

MiniMax Code: Harness Engineering for Agent Efciency


the window and returns a semantic diff—added, removed, and changed elements keyed by short
references such as `e12` (Figure 16b)—computed across before-and-after accessibility snapshots rather

_𝑔_
than driver events or pixels (Wang et al., 2026). To bound on complex windows with thousands of
nodes (such as spreadsheets or IDEs), default window reads cap node count with explicit truncation
notices; when controls lack accessibility labels or sit in dense layouts, `computer_zoom` crops and
enlarges only the target region with coordinates mapped back to the window, avoiding repeated
full-screen screenshots and misclick retries.



Resources


Suite Confguration Score Tokens (M) Requests



Tokens per
success (M)



WebArena Verifed Programs of 81.0 1.974 31.8 2.44
hard subset, 210 × 1 Programs on 82.9 1.192 17.5 1.44
_Change_ +1 _._ 9 −40% −45% −41%

OSWorld 2.1 Original interfaces 62.8 64.56 299.1 201.75
108 tasks × 2 Optimized interfaces 69.2 31.45 165.0 101.92
_Change_ +6 _._ 4 −51% −45% −49%

Table 7 | End-to-end browser-use and computer-use perception results on an M4 checkpoint. Score
covers all scheduled runs (210 WebArena tasks, 170 → 174 passed; 216 OSWorld 2.1 runs, failed
executions scored zero), whereas resource columns cover runs with complete usage in both arms (all
210 WebArena tasks; 175 OSWorld 2.1 pairs across 93 tasks, where strict full-credit runs _𝑧𝑖_ = **1** [ _𝑞𝑖_ = 1]
in Eq. (18) move 56 → 54 while partial-credit gains raise overall Score; Appendix B.5).


**Evaluation.** Table 7 and Figure 17 report end-to-end and frozen-build ablation results on an M4
checkpoint (full ledgers in Appendix E). On the 210-task WebArena Verified hard subset (El Hattami
et al., 2025; Zhou et al., 2024), browser programs raise pass rate from 81.0% to 82.9% while cutting
tokens per run by 40% and requests by 45% (−41% tokens per pass). On OSWorld 2.1 (Xie et al.,
2024; Yuan et al., 2026) (108 tasks × 2), optimized computer-use interfaces raise mean score from
62.8 to 69.2 while cutting tokens per run by 51% and requests by 45% (−49% tokens per full-credit
run).

Pairing these end-to-end runs with two frozen-build ablations on M4—a 2 × 2 factorial on WA60
(60 × 2 runs crossing observation format with instruction length) and a 24-task computer-use ablation
(24 × 2 runs)—isolates the two orthogonal levers of Eq. (5) (Figure 17): browser programs cut

request counts despite a 9.6% rise in tokens per request, computer-use batches cut request counts at
nearly unchanged request size (within 3%), and compact observations shrink total tokens to 0 _._ 73× at
unchanged request count (1 _._ 01×, 98/120 passes in both). Interface changes selected via trajectory
inspection (Yang et al., 2024) on WA60 and the 24 diagnostic tasks retain their token savings—and,
in computer use, raise score—across full suites and disjoint held-out splits (Kapoor et al., 2025)
(instantiating the two-speed loop of Section 6.1; Appendix C.1).


21

1.1


1.0


0.9


0.8


0.7



MiniMax Code: Harness Engineering for Agent Efciency





|Browser programs (0.60)|Col2|
|---|---|
||reference|
|−50%<br><br><br><br><br><br><br>Compact<br>observations (0.73)<br>Action batches (0.65)<br>All computer-use<br>changes (0.49)|tokens −25%<br><br><br>|


← fewer requests Requests per run, relative to reference (log scale)

Browser use Computer use Total-token ratio in parentheses; dotted lines: equal total tokens

Figure 17 | Request-count ratio versus tokens-per-request ratio on M4 across WebArena Verified (210
tasks), WA60 factorial, 24-task computer-use ablation, and OSWorld 2.1 (175 pairs). Dotted curves
mark equal total-token ratios.

### **4. Attention Efficiency**

Attention efficiency is about the human’s scarce attention, not the model’s attention mechanism.
Section 2.2 fixes the denominator: of the _𝐴_ minutes a person spends on a goal, _𝐴_ read _,𝑖_ and _𝐴_ write _,𝑖_

_𝑖_ _𝐴_
go to reading for and writing to task, while recap goes to between-task overhead—re-orienting,
polling, scheduling, and relaying—that a better harness can absorb, giving _𝐸_ = _𝑊_ / _𝐴_ = _𝛾𝑌_ . Whereas
single-session coding agents scale one task at a time and leave multi-task switching on the person, this

_𝐴_
chapter presents four parts of our response: how Bunny’s coordinator runtime acts on each term of
(Section 4.1), how run transcripts are converted into attention minutes across a parameterized rate

grid (Section 4.2), what an eight-group benchmark across _𝐾_ ∈{3 _,_ 5} (384 task runs) shows under
that protocol (Section 4.3), and how pairing an M4 coordinator with Flash-tier workers eliminates
the monetary token premium of multi-session coordination (Section 4.4).


**4.1.** **Coordinator Architecture and Attention Mechanisms**

Bunny sits between one person and many isolated agent sessions. Rather than manually juggling


_𝐾_
separate chat tabs and remembering what each session knows, the person interacts with a single
persistent main conversation while Bunny decomposes requests into bounded tasks, dispatches each
task to an isolated project session, tracks execution, reviews deliverables, and reports consolidated
outcomes. Four runtime mechanisms map directly onto the terms of Eqs. (6) and (10).

**Chief role, assignment authority, and persistent constraint ledger.** Bunny’s ownership boundary
is enforced in tool availability and state routing rather than left to convention. Only Bunny holds
the task-lifecycle tools—create, send, cancel, stop, summarize—and only Bunny can conclude a task,
sending follow-up instructions exclusively to tasks it dispatched itself. In the main conversation, the
person sees only what Bunny emits through `send_to_user`, which validates payloads rather than


22

MiniMax Code: Harness Engineering for Agent Efciency


silently dropping malformed fields; conversely, browser, phone, and computer-use tools are removed
from the coordinator’s tool surface so environment interaction always executes inside delegated task
sessions under the host permission gate. To carry the working state that a person would otherwise
hold in memory, each task space maintains a shared context file ( `AGENTS.md` ) alongside a compactionpersistent ledger of user corrections, active constraints, and open questions—each recorded with
expiry conditions, supersession links, and closing reasons. Active global constraints from the ledger,
capped at 500 tokens, are injected automatically into every task Bunny dispatches. In Eq. (6), paying
workspace and rule setup once per space shortens _𝐴_ write _,𝑖_ and raises on-task return _𝑌_, while conversing

_𝐾_ _𝐴_
with one coordinator thread instead of separate sessions removes cross-session switching recap
and raises _𝛾_ . This indirection has an explicit floor cost: when only a single task is active ( _𝐾_ = 1), the
coordinator is pure token and turn overhead (Table 9).

**Selective interruption and high-stakes escalation.** A coordinator saves attention only if it does
not turn every background event into a fresh interruption. Bunny interrupts the person only when
progress is blocked on a decision that only the person can make; everything else waits for the next
natural reporting point. At the start of each Bunny turn, an ordered state block surfaces tasks waiting
for approval or an answer, failed, stopped, or failing review ahead of running tasks, so a child task’s
question reaches the person inside Bunny’s next consolidated report rather than as an asynchronous
alert of its own. Stalls—repeated identical errors, lack of progress, or hung commands—are flagged
on the task record for inspection in the next state block without waking either Bunny or the person;
incoming task reports never preempt an in-flight coordinator turn and are rate-limited across rolling
60-second windows; dispatching a child task requires no separate approval click; and turns initiated
directly by the user inside a child session are not re-queued for Bunny approval. For delegated browser
and computer-use tasks, human escalation is restricted to three high-stakes boundaries: _login_ (where
the user enters credentials privately and the agent never asks for passwords or verification codes),
_payment_, and _submission_ (any irreversible or externally visible commit such as publishing, sending,
purchasing, or deleting), while navigation, reading, and reversible form filling proceed within granted

_𝑤_
permissions. Each avoided interruption spares at least one writing interval ¯ in Eq. (10), and folding

_𝑟_
unavoidable questions into a report the user is already reading spares a context-resumption lag ¯.

**Non-blocking** **execution,** **turn-boundary** **batching,** **and** **crash** **recovery.** In an ordinary singlesession agent, the user either waits on blocking tool loops or mentally tracks when to check back on
background work. Non-blocking execution removes both burdens through four runtime guarantees:
(1) _admission and automatic queueing_ run up to twenty concurrent tasks per user across spaces and

dequeue waiting tasks in FIFO order as slots free, while tasks awaiting human input release their
concurrency slot so new work never stalls behind a pending question (at the trade-off that human
decision backlogs can accumulate); (2) _turn-boundary report merging_ holds child completions that
arrive mid-turn and merges all reports of the same window into a single delivery once Bunny’s turn
finishes; (3) _persisted restart recovery_ records delivery watermarks on disk so an unreported completion
before a restart is delivered once afterwards, an interrupted round is reported once as failed without
silent re-execution, and queued tasks resume cleanly; and (4) _non-overlapping hand-over_ stops and
closes a superseded task before its replacement starts. In Eq. (10), these mechanisms act directly on


_𝐴_ _𝜙_
recap even if reading fraction approaches zero, predicting that Bunny’s converted attention remains

_𝐾_
nearly flat as concurrency rises from 3 to 5 (tested in Section 4.3).

**Pre-delivery self-check and closure authority.** Before a deliverable reaches the person, every task
completion arrives at Bunny in a fixed schema—task identity, initiator, status, goal, item-by-item
completion criteria, final reply, and delivered artifact paths—with replies exceeding 4,000 tokens
truncated to their first and last 800 tokens alongside a pointer to the full transcript so Bunny can
inspect details on demand without flooding its window. When Bunny dispatches an independent
review, the runtime copies the goal, criteria, reply, and artifact references directly from the checked


23

MiniMax Code: Harness Engineering for Agent Efciency


round’s stored state rather than relying on coordinator retyping, ensuring reviewers never evaluate
stale or paraphrased outputs; where foreground helper checks are active, closure waits until checking
finishes. Closure authority rests exclusively with Bunny: a task closes only when the coordinator turn
receiving its report explicitly concludes it. Bounding user-facing delivery text lowers _𝐴_ read _,𝑖_, while

_𝑛_
catching missing files or unmet criteria before user delivery reduces corrective interventions int;
Table 9 always pairs converted attention with verifier quality so brevity never disguises incomplete
work.


**4.2.** **Converting Boundary Text into Attention Minutes**

Rather than timing human subjects directly, this report converts the text crossing the human–system
boundary and simulated-user session returns into minutes at parameterized human-factors rates
(Figure 18, Table 8):



_,_ _𝐴_ write _,𝑖_ = _[𝜆𝜇]_ _𝜈𝑤_ _[𝑖]_



(14)



_,_ _𝐴_ recap = _𝜙_ _[𝜆𝑂]_ _𝜈𝑟_ [rec]



+ _𝑛_ sw ¯ _𝑟,_



_𝐴_ _,𝑖_ = _𝜙_
read



_𝜆𝑂_ [vis]

_𝑖_

_𝜈𝑟_



_𝑎𝑖_ = _𝐴_ _,𝑖_ + _𝐴_ _,𝑖,_ _𝐴_ =
read write



∑︁


_𝑖_



_𝑎𝑖_ + _𝐴_ _._
recap



All text counts are tokenized from run records with `tiktoken` `0.12.0` ( `o200k_base` ).


Symbol Meaning



_𝑎𝑖_ On-task attention of task _𝑖_, _𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_, in minutes, Eq. (14)



_𝑂_ [vis]

_𝑖_



_𝑖_
Tokens of text about task shown to the person at first exposure
( `o200k_base` ), including a per-task 4-file inspection quota with



cross-submission hash deduplication



_𝑂_ [rec] Tokens of shown text covering several tasks at once (e.g., status
_𝐴_
summaries), booked to recap



_𝜇𝑖_ Tokens of follow-up messages the simulated user sends after the shared
initial task prompt



_𝜆,_ _𝜙_ Words per token ( _𝜆_ = 1 in Example A token-rate units) and read fraction
( _𝜙_ ∈[0 _,_ 1]; _𝜙_ = 1 in main analysis)

_𝜈𝑟,_ _𝜈𝑤,_ ¯ _𝑟_ Reading and composing rates (tok/min) and per-switch resumption timein minutes (Example A: 300 and 30 tok/min; ¯ _𝑟_ = 5 s = 1/12 min)

_𝐴,_ _𝐸_ hr Total converted attention (minutes over all 24 tasks) and hourly attentionefficiency _𝐸_ hr = 60 _𝐸_ = _𝑊_ /( _𝐴_ /60) (binary tasks/h; Eq. (6) rescaled by 60)

_𝜏_ raw Raw solver tokens (Eq. (cache writes, cache reads, and output3) with unit weights), summing uncached input,



_𝐸_ _𝐸_
_𝐺_ att − 1 control arm,Percentage change in( _𝐸_ cand/ _𝐸_ ctrl −(equivalently1) × 100% hr) of a candidate arm over its



Table 8 | Symbols used in attention conversion; _𝐴_ read _,𝑖_, _𝐴_ write _,𝑖_, _𝐴_ recap, _𝛾_, _𝑌_, _𝐸_, _𝐺_ att, _𝐾_, _𝑛_ sw, _𝑊_, _𝑄_, _𝑛_ int,


_𝑤_ _𝑟_
¯, and ¯ follow Section 2.



_𝑂_ [vis]
**Counting** **rules** **and** **45-point** **sensitivity** **grid.** First-exposure reading _𝑖_ sums public assistant

messages displayed in the user-facing conversation (Bunny’s main thread, the shared batch session,
or each individual task session) plus inspected deliverable files up to a fixed four-file quota per
task, deduplicated by content hash across submissions so unchanged files are never billed twice.
Because initial task prompts are identical across all arms, _𝜇𝑖_ counts only follow-up user messages
sent after initial dispatch. In Bunny and batch arms, all main-thread messages are booked to _𝑂_ [vis]

( _𝑂_ [rec] = 0), and remaining inside one user-facing thread yields _𝑛_ sw = 0 under session-return counting
(even though product UIs allow optional side-panel inspection; Section 8.2). Because GDPval tasks


24

MiniMax Code: Harness Engineering for Agent Efciency


are scored continuously on [0 _,_ 1] without a binary pass threshold whereas shared coordinator and

_𝑊_ _𝐴_
batch threads span the whole suite, counts accepted tasks among the 16 binary tasks while and

_𝜏_ _𝐸_
raw sum across all 24 tasks (making hr a conservative suite-wide binary throughput rather than

_𝐺_
a 16-task-only rate); pairwise ratios att compare arms over the identical 24-task mix and are read
alongside GDPval mean score _𝑄_ in every row. Our primary proxy ( _Example A_ ) sets _𝜈𝑟_ = 300 tokens/min,
_𝜈𝑤_ = 30 tokens/min, and ¯ _𝑟_ = 5 s (1/12 min) per session return ( _𝜆_ = _𝜙_ = 1, literature bounds in
Appendix F.1). To ensure conclusions do not rest on one rate choice, every pairwise comparison
is evaluated across all 45 combinations of _𝜈𝑟_ ∈{200 _,_ 300 _,_ 500} tokens/min × _𝜈𝑤_ ∈{20 _,_ 30 _,_ 60}
tokens/min × ¯ _𝑟_ ∈{0 _,_ 5 _,_ 15 _,_ 30 _,_ 60} s (0–1 min in Eq. (14); Table 26), and a saving is called directionally
robust only if _𝐴_ cand/ _𝐴_ ctrl _<_ 1 across all 45 points.



![](../images/source-p25-1.png)






- · ·



![](../images/source-p25-2.png)



_𝐴_
Relay between tasks: finding, reading and copying in source task 1 is recap; composing and sending the
message in target task 2 is _𝐴_ write _,_ 2.



_𝐴_
recap **:** **booked** **once** **for** **the** **run**
rebuilding context after switching back - polling who is done or stuck



deciding which task to look at next - the source-task side of a relay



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













Figure 22 | API price-weighted cost versus benchmark mean _𝑄_ for six Bunny pairings, normalized
to M4 High + M4 Medium = 1 _._ 00×. Labels use coordinator + worker order; `f` abbreviates Flash,
DS denotes DeepSeek-V4.1-Flash-1017, and Flash models use High reasoning effort. The line marks
the upper convex-hull boundary; M4 High + M3.1-f remains nondominated below it. Segments are
visual guides, not measured configurations or statistical dominance claims. DeepSeek + DeepSeek
retains original online scores without the BrowseComp delivery-extraction rerun used for the other
pairings; its score is not fully harmonized.


_𝐶_ _𝑄_
Coordinator Worker Rel. cost CNY / task

DeepSeek-V4.1-Flash-1017 High DeepSeek-V4.1-Flash-1017 High 0 _._ 18× 2.28 0.658
M4 Medium DeepSeek-V4.1-Flash-1017 High 0 _._ 23× 2.97 0.681
M4 High DeepSeek-V4.1-Flash-1017 High 0 _._ 28× 3.63 0.688
M4 Medium M3.1-Flash High 0 _._ 37× 4.73 0.676
M4 High M3.1-Flash High 0 _._ 45× 5.73 0.689
M4 High M4 Medium 1 _._ 00× 12.87 0.700

Table 10 | Six Bunny pairings under the same API pricing scenario as Figure 22. Costs use ordinaryinput/cache-read/output rates per million tokens of CNY 5/0 _._ 30/20 for M4, 1/0 _._ 10/4 for M3.1-Flash,
and DeepSeek peak rates 2/0 _._ 04/8. Relative costs use M4 High + M4 Medium as the denominator;
no MPlan discount is applied.


two complementary operating regimes without a fragile matrix of task-specific models: within multitask or delegable workflows, _M4 + Flash pairing_ handles routine codebase exploration and bounded
subtask execution at 55%–77% lower API cost than all-M4 delegation (Table 10), whereas on tightly
coupled, ambiguous, or single-thread long-horizon work that does not benefit from multi-session
fan-out, _M4 solo_ avoids coordination indirection and retains the full frontier ceiling.


29

MiniMax Code: Harness Engineering for Agent Efciency

### **5. Leverage Efficiency**

The machine tokens and human minutes saved by the first two layers are spent once, on the current
task. A packaged capability—a skill, a plugin, or a Mini App that encodes an effective workflow—
is paid for once ( _𝐵𝑐_ + _𝑀𝑐_ ) and yields savings Δ _𝑐,𝑖_ across every subsequent task it serves, Eq. (8).
Two structural forces work against this compounding in practice: a capability that users or agents
cannot discover is never reused ( _𝑛𝑐_ ≈ 0), and an installed capability that injects verbose schemas
or instructions into every request taxes the many turns it never serves. This chapter examines the
packaging vehicles in MiniMax Code (Sections 5.1–5.2), derives how bounding context holding cost
lowers the break-even reuse threshold 23-fold while stating why counterfactual Λ _𝑐_ ratios remain open
(Section 5.3), and traces two shipped team and product workflows against Eq. (8) (Section 5.4).


**5.1.** **Mini Apps: Dual-Surface Packaging for Humans and Agents**

A Mini App packages a working domain solution into an installable application inside MiniMax Code.
Each Mini App is a versioned plugin whose manifest declares an interactive web view rendered by
the host alongside a Node backend managed in a separate process, and can bundle skills, subagent
definitions, and MCP server tools within the same unit. Users can author a Mini App conversationally
via `/miniapp-creator` from a task description or concrete workflow: local publishing installs the
package and starts its runtime immediately, while sharing through the public community repository
and official marketplaces separates local prototyping from team-wide or public distribution.

Once installed, the host registers the Mini App’s skills in `<available_skills>` and its MCP tools
in the agent’s tool list, while gating calls from the app backend into host or agent capabilities behind
user-revocable permissions. Consequently, the reusable artifact is no longer a one-off chat transcript
or static export, but an installed dual-surface package that humans operate visually and agents invoke
programmatically across later sessions. In Eq. (8), authoring, runtime maintenance, and marketplace
review contribute to _𝐵𝑐_ + _𝑀𝑐_ [upkeep], whereas the prompt footprint of registered skills and MCP tools

enters per-request holding cost _ℎ𝑐_ below (distinct from OS process memory). Installation and tool-call
logs capture distribution reach and invocation frequency, not counterfactual per-task savings Δ _𝑐,𝑖_, so
we evaluate Mini App leverage structurally rather than claiming unmeasured Λ _𝑐_ ratios.


**5.2.** **Plugins, Marketplaces, and Context Holding Cost**

A plugin is MiniMax Code’s atomic distribution unit: a single versioned package can bundle skills,
MCP servers, hosted-application connectors, lifecycle hooks, subagents, and a Mini App, published
from official China and overseas catalog repositories without waiting for a client binary release. Each
term of Eq. (8) maps to concrete harness machinery.

**Lowering build cost** _𝐵𝑐_ **and sharing upkeep** _𝑀𝑐_ [upkeep] **.** Authors write against one declarative package

contract checked by a deterministic validator before review; merging into the catalog branch distributes
the package to every client at its next sync. External contributions traverse the same contract through
an intake pipeline—deterministic schema and hygiene checks, automated pre-review, and human
merge-request review—while built-in creator skills let the agent scaffold plugins and Mini Apps
itself, shifting part of _𝐵𝑐_ from human attention to machine tokens. Similarly, publishing a bug fix or
workflow refinement once updates every holder automatically: for example, when internal reviewers
found conclusions hard to extract from two product-instrumentation analyses produced with our
data-analytics plugin, updating the plugin’s reporting skill once to place headline findings ahead of
appendix queries and tables propagated that structure to all subsequent analyses without per-user
retraining.


30

MiniMax Code: Harness Engineering for Agent Efciency



**Bounding context holding cost and raising discovery.** On the token ledger of Eq. (8)—keeping
human authoring and revision minutes in their separate attention-layer ledger so units never mix—
every installed capability carries an implicit _context holding cost_ alongside any machine tokens spent
scaffolding or updating it ( _𝐵𝑐_ + _𝑀𝑐_ [upkeep] ). If capability _𝑐_ adds _ℎ𝑐_ tokens to the request prefix across _𝑁𝑃_



scaffolding or updating it ( _𝐵𝑐_ + _𝑀𝑐_ [upkeep] ). If capability _𝑐_ adds _ℎ𝑐_ tokens to the request prefix across _𝑁𝑃_


_𝑐_
total requests from its holders—including the vast majority of turns that never invoke —cumulative
token-layer upkeep becomes



_𝑀𝑐_ = _𝑀𝑐_ [upkeep]



_𝑐_ [upkeep] + _𝛼_ c _ℎ𝑐_ _𝑁𝑃,_ (15)



_𝛼_
billed at the cached-input weight c of Eq. (3) while the prefix remains cached. Without harness
bounds, a rich ecosystem defeats itself: a capability with large _ℎ𝑐_ can burn more weighted tokens idling
in prefixes than it saves on the occasions it runs. MiniMax Code bounds _ℎ𝑐_ through the token-layer
mechanisms of Section 3: Tool Search shrinks average MCP tool footprint in our 162-tool suite from
285 tokens per request (46,168 inline) to roughly 12 tokens (∼ 2 _._ 0k total, independent of server
count); skill budgeting caps total skill descriptions so additional skills cost only their name; and
compaction-window freezing ensures mid-session plugin installation causes zero prefix-cache misses.
On the numerator side ( _𝑛𝑐_ ), capabilities are discovered both in the marketplace UI and inline inside
active conversations, where the agent searches the official catalog when a task needs an uninstalled
integration and offers a non-blocking setup card.



**5.3.** **Break-even Reuse and Measurement Boundaries**

Combining Eqs. (8) and (15) on the token ledger (with _𝐵𝑐_, _𝑀𝑐_ [upkeep], and Δ [¯] _𝑐_ all in weighted tokens _𝜏_ ),

a capability achieves net positive token leverage (Λ _𝑐_ _>_ 1) when

_𝑛𝑐_ Δ [¯] _𝑐_ _>_ _𝐵𝑐_ + _𝑀𝑐_ [upkeep] + _𝛼_ c _ℎ𝑐_ _𝑁𝑃._ (16)



At sustained per-request _reuse_ _rate_ _𝑟𝑐_ = _𝑛𝑐_ / _𝑁𝑃_ (so _𝑁𝑃_ = _𝑛𝑐_ / _𝑟𝑐_ grows with _𝑛𝑐_ ), each reuse absorbs
_𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ in background holding tax, shifting the amortized task-cost asymptote of Eq. (8) from _𝑐_ 0 − Δ [¯] _𝑐_
to _𝑐_ 0 −(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ) and finite break-even to _𝑛_ [∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep] )/(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ). Because _𝐵𝑐_ is paid




[∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep]



to _𝑐_ 0 −(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ) and finite break-even to _𝑛_ [∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep] )/(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ). Because _𝐵𝑐_ is paid

once and _𝑀𝑐_ [upkeep] once per revision whereas _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ grows with every request, breaking even at all



once and _𝑀𝑐_ [upkeep] once per revision whereas _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ grows with every request, breaking even at all

requires exceeding the asymptotic reuse-rate threshold:



_𝑐_ [∗] [=] _[𝛼]_ [c] _[ ℎ][𝑐]_



_._
(17)



_𝑟𝑐_ _>_ _𝑟_ [∗]



Δ ~~¯~~ _𝑐_



Because _𝑟𝑐_ [∗] [scales] [linearly] [with] _[ℎ][𝑐]_ [,] [shrinking] _[ℎ][𝑐]_ [by] [a] [factor] _[𝑘]_ [(at] [unchanged] [Δ][¯] _[𝑐]_ [)] [lowers] [the] [reuse]

frequency a capability needs to pay for itself _𝑘_ -fold. For MCP tools, deferring schemas from ∼ 285 to
∼ 12 tokens cuts _𝑟𝑐_ [∗] [roughly] **[ 23-fold]** [: at] _[𝛼]_ [c] [=][ 0] _[.]_ [2, a tool saving a hypothetical 1] _[,]_ [000 weighted tokens]



Because _𝑟𝑐_ [∗]



∼ 12 tokens cuts _𝑟𝑐_ [∗] [roughly] **[ 23-fold]** [: at] _[𝛼]_ [c] [=][ 0] _[.]_ [2, a tool saving a hypothetical 1] _[,]_ [000 weighted tokens]

per use must be invoked in roughly 1 of 18 requests when declared inline, versus roughly 1 of 400
requests when deferred (modulo one search round trip in Δ [¯] _𝑐_, Section 3.2). Table 11 summarizes what
the harness changes on each term and what remains unmeasured.

We refrain from reporting empirical Λ _𝑐_ values for three methodological reasons. First, Δ [¯] _𝑐_ is counterfac
tual: naive before-and-after comparisons on users who install a plugin confound capability value with
task selection, user expertise, and concurrent model or harness updates, so valid estimates require

_𝑐_
paired fixed-margin evaluations with and without (Sections 2.4 and 4.2). Second, telemetry records
installations (coverage) and raw tool invocations rather than completed independent task reuses _𝑛𝑐_ .
Third, human authoring minutes ( _𝐵𝑐_ on the attention ledger) are not instrumented per package.



We refrain from reporting empirical Λ _𝑐_ values for three methodological reasons. First, Δ [¯] _𝑐_ is counterfac


**5.4.** **Team and Product Case Studies**

Two shipped artifacts illustrate how packaging acts on Eq. (8) across engineering habits and multimodal editing without claiming measured Λ _𝑐_ .


31

MiniMax Code: Harness Engineering for Agent Efciency


Term What the harness changes Evidence in this report Open measurement



Multi-version plugin updates
shared across all installations



_𝐵𝑐_



Official China and overseas
catalogs populated without
client releases



_𝑐_ [upkeep] Single catalog merge updates
all holders at next sync



∼ 285 → 12 tok/MCP tool (23×
lower _𝑟𝑐_ [∗][); marginal skill costs]



_𝑀_ [upkeep]



Declarative contract, validator,
client-decoupled catalog
publish, intake pipeline,
creator skills



Authoring effort per
capability

Maintenance effort
per revision

Active request volume
_𝑁𝑃_ per capability



_𝛼_ _ℎ𝑐_ _𝑁𝑃_
c



Tool Search deferral; skill
description budget;
compaction-window freeze



lower _𝑟𝑐_ [∗][); marginal skill costs]

its name; zero miss on install



_𝑛𝑐_ Marketplace search and inline Installation coverage records Completed task-level
conversation setup cards reuse counts



Δ¯ _𝑐_ - 


Paired counterfactual
token and attention
savings



Table 11 | How MiniMax Code acts on each term of Eq. (8). Holding costs are measured offline from
request assembly; no capability’s Λ _𝑐_ is claimed.


**MiniMax Code Stack: turning engineering habits into portable skills.** The MiniMax Code Stack [2]

packages the workflows our team uses to build MiniMax Code—when to delegate to a subagent,
how long to wait on background commands, when to compact context, and how to audit agentauthored diffs—into contributor _stacks_ containing `SKILL.md` skills, plain-text checklists, and day-today `WORKFLOW.md` guides. Four stacks ship in the repository, including a 19-skill daily engineering
stack, an evidence-backed merge-request review stack whose pass/fail verdict is enforced by a
deterministic script tuned weekly on team MRs (which, in one merge request, caught a batched
update path that truncated a tool’s input preview and prompted a regression test), a requirementmanagement stack, and an architecture-walkthrough slide skill; several skills directly operationalize
mechanisms from Section 3 (context-bill audits, prefix-cache inspection, and compaction selection)
alongside engineering-notes articles. Templates and CI runs of the official plugin validator bound _𝐵𝑐_ ;
version-gated marketplace updates share _𝑀𝑐_ while costing one catalog line per skill until loaded; and
strict hygiene checks forbidding internal hostnames, codenames, metrics, or secrets let _𝑛𝑐_ expand
from one author to the team, external developers, and other `SKILL.md` -compatible agents.

**MiniMax Video: co-editing a persistent project surface.** MiniMax Video [3] illustrates how a Mini
App changes rework between human and agent by preserving an editable multi-track timeline across
turns (Figure 23). Unlike an exported MP4 where lettering is baked into pixels, motion-graphic title
cards retain wording, typography, and color as object-level properties that the person can tweak
directly during playback (with undo) and the agent can read, batch-update via `edit_item`, and
preview frame by frame before the user approves a proposal.

Figure 24 contrasts revising a six-title sequence in chat-only export mode versus the shared project
surface. In chat-only review, even a minor wording and pacing tweak on the opening card must be
translated into natural-language coordinates, executed by the agent on a fresh turn, and re-inspected
in a re-exported file before style propagation is verified. With the shared project open, the person
adjusts the opening card directly during playback without an agent round trip, then asks the agent
to propagate matching typography and color across the remaining five cards in one reviewable

_𝑐_
draft. In Eq. (8), the packaged Video editor is the capability and the saved timeline is the task
artifact: reopening yesterday’s timeline to finish the same assignment counts as a single task, whereas

2 `[https://github.com/MiniMax-AI/mcode-stack](https://github.com/MiniMax-AI/mcode-stack)`, released under the MIT license.
3MiniMax Video 1.1.6, `plugins/minimax-video` in the official China marketplace catalog.


32

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p33-1.png)





















Figure 23 | Shared work surface in MiniMax Video: the graphical editor and the agent’s tools operate
on the same persistent timeline, and both inspect previews before export.

**(a) Review an export in chat**



![](../images/source-p33-2.png)















**(b) Edit the shared project**



![](../images/source-p33-3.png)













Figure 24 | Revising one opening title and propagating its style across five later cards: (a) chat-only
export review requires describing the local tweak in prose; (b) shared-project co-editing lets the
person adjust the opening card directly during playback and delegate batch style propagation to the
agent (schematic; block widths are not measured durations).


producing a new cut for a separate assignment increments _𝑛𝑐_ by one even when starting from an
existing template. Packaging and maintaining the editor enter _𝐵𝑐_ + _𝑀𝑐_, while quantifying net token
and attention savings Δ [¯] _𝑐_ requires paired multi-task timing at matched output quality.

### **6. Benchmark**

This chapter presents whole-system evaluation methods and cross-suite results: our two-speed iteration
loop and decision rules (Section 6.1), public benchmarks on an M4 checkpoint (Section 6.2), our
79-task general-work suite and kernel regressions (Section 6.3), cross-generation and cross-family
transfer of harness gains (Section 6.4), and an eight-harness comparison across 230 tasks (Section 6.5).


33

MiniMax Code: Harness Engineering for Agent Efciency


multi-round iteration at low build and token cost until mechanism converges

























**Fast inner**
**iteration**


**Full-suite**
**validation**















|Curated diagnostic slice Lightweight TUI build Diagnose & refine<br>Small human-reviewed Shared core runtime Audit trajectories<br>high-value in container and token ledgers;<br>cases targeting sandboxes; fast, fix tool contract,<br>core failure modes low-cost runs prompt, or runtime<br>curate small promote converged build<br>diagnostic slice<br>Full & held-out suites Full-scale sandbox run Suite-wide gains<br>Versioned Evaluate terminal Verify generalized<br>benchmarks, disjoint or desktop build score and<br>𝑄<br>held-out splits, across isolated token/request<br>frozen verifei rs container/VM pools savings (Table 2)<br>Verifei r calibration: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifei r version to the task store; earlier results are never overwritten.|Col2|Col3|Col4|
|---|---|---|---|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime|**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)|
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)||
|**Curated diagnostic slice**<br>Small human-reviewed<br>high-value<br>cases targeting<br>core failure modes<br>**Lightweight TUI build**<br>Shared core runtime<br>in container<br>sandboxes; fast,<br>low-cost runs<br>**Diagnose & refne**<br>Audit trajectories<br>and token ledgers;<br>fx tool contract,<br>prompt, or runtime<br>**Full & held-out suites**<br>Versioned<br>benchmarks, disjoint<br>held-out splits,<br>frozen verifers<br>**Full-scale sandbox run**<br>Evaluate terminal<br>or desktop build<br>across isolated<br>container/VM pools<br>**Suite-wide gains**<br>Verify generalized<br>score _𝑄_and<br>token/request<br>savings (Table 2)<br>curate small<br>diagnostic slice<br>promote converged build<br>**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|**Verifer calibration**: replay archived trajectories and inspect changed verdicts.<br>Publish a new verifer version to the task store; earlier results are never overwritten.|
|||||


Figure 25 | Two-speed harness iteration and full-suite validation. Rapid inner-loop iterations pair
a lightweight TUI build (sharing the core runtime) with a small human-reviewed diagnostic slice;
converged mechanisms are promoted to full and held-out suites under frozen verifiers (verifier updates
replay over archived trajectories without overwriting prior verdicts).


**6.1.** **Evaluation Principles**

Frontier agent benchmarks consist of high-difficulty, long-horizon tasks whose full execution consumes
billions of tokens and multi-hour sandbox runs, making full-suite reruns impractical for multi-round
trial and error on an evolving harness. We therefore apply the same efficiency discipline to developing
the harness itself through a two-speed loop (Figure 25). Because our terminal (TUI) and desktop
clients share one core agent runtime, prompt assembly, and tool layer, day-to-day iteration packages
a lightweight TUI build for fast container execution—reserving heavier desktop VM builds for GUIspecific paths—and iterates rapidly on a small, human-reviewed slice of high-value diagnostic cases
chosen to expose general prompt, tool-contract, context, or runtime flaws rather than benchmarkspecific quirks. Only after a mechanism converges on this diagnostic slice do we promote the build to
full benchmarks and disjoint held-out splits against versioned verifiers (Appendix B.1); across browser,
desktop, and tool-use suites, general fixes refined on small reviewed slices consistently translate into
suite-wide score and token-efficiency gains (Sections 3 and 6.2–6.5). When PTC is active, verifiers
inspect executed tool operations inside `run_code` rather than top-level tool names alone; alongside
agent evaluations, each release also gates desktop and CLI responsiveness—startup, idle CPU/RSS,
long-history scrolling, streaming latency, and multi-hour soak stability—across 50 client scenarios so
runtime regressions never ship behind unchanged task scores.


_𝑄_
Quality averages normalized verifier scores over all scheduled runs (execution failures scored zero),
paired with raw tokens, requests, and retries per accepted run (Eq. (18); Appendix B.2). Under
Table 2, an optimization must either improve quality without raising resources or cut resources

_𝜀_
within a pre-specified margin ; comparisons lacking a pre-registered margin report paired bootstrap
intervals without claiming a formal optimization verdict.


34

MiniMax Code: Harness Engineering for Agent Efciency


**6.2.** **Public Benchmarks**

Table 12 summarizes end-to-end scores across twelve public suites integrated into MiniMax Code
spanning software engineering, web research, professional knowledge work, and GUI use. Software
engineering, BrowseComp, DRACO, and GDPval run MiniMax Code `0.8.0` on one M4 checkpoint at
max reasoning effort; WebArena Verified reports the programs-on arm of Table 7; and APEX-Agents,
AutomationBench, and OSWorld 2.1 use suite-specific configurations. The suite spans established agent
benchmarks alongside recent unsaturated CLI and scientific-workflow suites (Terminal-Bench 4.0
CPU and Terminal-Bench-Science 0.1) to anchor frontier capability across difficulty regimes; because
task horizons, scoring rules, and suite-specific harnesses differ across rows, cross-row token totals are
not pooled here and paired resource ledgers are reported in Sections 3–4 and 6.3–6.5.


Benchmark Evaluation scope Score (0–100)

_Software engineering and terminal execution_
DeepSWE (Datacurve, 2026) 113 × 4 68.14
ProgramBench (Yang et al., 2026) 200 × 1 74.81
Terminal-Bench 2.1 (Merrill et al., 2026) 89 × 5 92.13
Terminal-Bench 4.0 CPU (Marten, 2026) 63 × 3 35.98
Terminal-Bench-Science 0.1 (Terminal-Bench-Science Team, 70 × 3 15.24
2026)

_Web research and professional work_
BrowseComp (Wei et al., 2025) 1266 × 1 87.44
DRACO (Zhong et al., 2026) 100 × 1 69.36
GDPval (Patwardhan et al., 2026) 220 × 1 88.33
APEX-Agents (Vidgen et al., 2026) 480 × 1 48.33
AutomationBench (Shepard and Salimans, 2026) 600 × 1 46.17

_Computer and browser use_
OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026) 108 × 2 69.21
WebArena Verifed (El Hattami et al., 2025; Zhou et al., 2024) 210 × 1 (hard subset) 82.86

Table 12 | Internal evaluations on public benchmarks integrated into MiniMax Code on an M4
checkpoint (tasks × repeats; execution failures scored zero; BrowseComp and DRACO use an M4
judge).


**6.3.** **Self-Built Efficiency Benchmark**

To evaluate end-to-end deliverables alongside mechanism-specific suites, we maintain a 79-task
internal general-work regression suite spanning software construction, debugging, data analysis, and
business/scientific/legal document production (three capabilities and at least one non-obvious failure
mode per task; protocol in Appendix C.1). Each task averages equally weighted binary rubric checks
fixed before execution and gates releases at _𝜀_ = 5 pt paired-bootstrap non-inferiority (Section 2.4).
Table 13 reports quality and token ledgers by expected artifact type on an M4 checkpoint at max

_𝜏_
reasoning effort; spreadsheets account for 52 of 79 tasks and 71.6% of total weighted cost, with a
suite-wide cache-hit rate of 98.1%. Addressing general edit and truncation failure modes identified
on small human-reviewed diagnostic traces and then measuring on fixed targeted kernel suites on

_._ _._
M4 (Table 19), cumulative improvements to the file-edit kernel raised pass rate from 0 925 to 0 978
across 93 tasks, and result-handling with truncation-recovery guidance raised retrieval accuracy from

_._ _._
0 706 to 0 754.


35

MiniMax Code: Harness Engineering for Agent Efciency


_𝜏_
Score Raw tokens Cache-hit Share of
Artifact type (tasks) _𝜏_
(%) per run (M) per run (M) rate suite

Spreadsheet (52) 77.51 26.53 6.90 98.2% 71.6%
Document (20) 80.76 15.14 4.16 97.9% 17.1%
Workspace (4) 92.45 32.60 9.06 97.7% 7.5%
Web page or slides (3) 80.96 22.04 6.16 97.1% 3.8%

Whole suite (79) 79.22 23.72 6.28 98.1% 100%

Table 13 | 79-task general-work suite by artifact type on an M4 checkpoint at max effort (three
runs/task, 237 scheduled runs; five execution failures scored zero; resources over 232 usage-complete
runs at _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4; Appendix C.1).


**6.4.** **Harness Gains Across Model Generations and Families**

A harness mechanism tuned on one model may persist, shrink, or be absorbed on a stronger or
third-party model (Eq. (2)). Table 14 compares five token-layer mechanisms across M3.1-Flash,
DeepSeek-V4.1-Flash-1017, and an M4 checkpoint (historical M3.1-Flash build notes and `0.8.0`
cross-family protocols in Appendices B.3 and E.1).



Component Measure M3.1-Flash DeepSeek-V4.1Flash-1017



M4 Reading



Tool Search
deferral (§3.2)

Argument repair
(§3.2)


Window freeze
(§3.2)


Compact browser
observations
(§3.6)

Compact
observations +
programs (§3.6)



_𝐺_
tok, 162-tool main suite 2.02 1.85 1.87 Persists
across tiers



_𝐺_
raw on WA60 1.63 1.38 1.59 Persists


_𝐺_
raw on WA60 3.58 2.37 3.31 Persists
across
families



Call-error rate, without →
with repair


Byte-identical prefix after
tool change; Δ uncached
input



3.15% → 0.45% → 0.51%
0.46% (n.s.)



0.41% → Absorbed by
0.31% (n.s.) newer
models



2% → 98%;
−94 _._ 7%



0% → 100%;
−95 _._ 9%



0% →
100%;
−95 _._ 9%



Modelindependent



Table 14 | Token-layer gains across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and M4 ( _𝐺_ tok uses

_𝜏_ _𝐺_ _𝜂_
weighted cost, Eq. (3); raw uses unit-weight raw tokens raw, Eq. (18); protocols in Appendices B.3
and E.1).


The rows illustrate all three regimes of Eq. (2). _Context-bounding mechanisms persist_ : in MiniMax
Code `0.8.0`, 162-tool deferral yields _𝐺_ tok = 2 _._ 02 on M3.1-Flash (95% CI [1 _._ 58 _,_ 2 _._ 57]; pass rate
87 _._ 8% → 94 _._ 9%, +7 _._ 1 pt [+1 _._ 0 _,_ +14 _._ 5]; input tokens −36 _._ 6%, weighted cost −46 _._ 6%) and _𝐺_ tok = 1 _._ 85
on DeepSeek-V4.1-Flash-1017 ([1 _._ 48 _,_ 2 _._ 30]; pass rate 83 _._ 0% → 91 _._ 0%, +8 _._ 0 pt [+2 _._ 0 _,_ +15 _._ 0]; input
tokens −42 _._ 9%, weighted cost −40 _._ 7%), matching 1 _._ 87 on M4. On WA60 in `0.8.0` —where single-step
baselines already defer the browser schema via Tool Search—compact observations on DeepSeekV4.1-Flash-1017 yield _𝐺_ raw = 1 _._ 38 (95% CI [1 _._ 17 _,_ 1 _._ 64]; 96/120 vs. 100/120 passes, raw tokens

0 _._ 694×, requests 0 _._ 998×; weighted _𝐺_ tok = 1 _._ 38) and adding browser programs yields _𝐺_ raw = 2 _._ 37
([1 _._ 94 _,_ 2 _._ 89]; 101/120 passes, raw tokens 0 _._ 427×, requests 0 _._ 622×; weighted _𝐺_ tok = 2 _._ 10), tracking


36

MiniMax Code: Harness Engineering for Agent Efciency


_𝐺_ _._ _._
the M4-to-M3.1-Flash raw ratios (0 98 and 0 92). _Model-error shims get absorbed_ : lossless argument
repair cut call errors nearly sevenfold on M3.1-Flash (3 _._ 15% → 0 _._ 46%), whereas both DeepSeek-V4.1Flash-1017 (0 _._ 45% → 0 _._ 51%, 33/7 _,_ 324 vs. 40/7 _,_ 858 calls; pass rate −0 _._ 9 pt [−4 _._ 7 _,_ +2 _._ 7]) and M4
(0 _._ 41% → 0 _._ 31%) already sit near a 0 _._ 4%–0 _._ 5% floor. _Pure runtime invariants are model-independent_ :

compaction-window freezing yields 0% → 100% byte-identical prefixes across 54 changed-tool pairs
and −95 _._ 9% ([−96 _._ 3 _,_ −95 _._ 3]) uncached input at +0 _._ 0 pt pass-rate change on DeepSeek-V4.1-Flash1017, identical to M4.


**6.5.** **Comparison with Other Harnesses**

Because many public benchmarks test standalone model intelligence rather than joint model-andharness capability, we curate 230 tasks that heavily exercise the harness from public suites across
software engineering, terminal and collaborative workflows, computer and artifact use, cybersecurity,
deep web search, tool-assisted reasoning, and multimodal understanding (hereafter the _230-task_
_benchmark_ ). We compare MiniMax Code against seven external harnesses—Claude Code (Anthropic,
2026a), oh-my-pi (omp) (Stencil Labs, 2026), OpenCode (OpenCode contributors, 2026), Codex (OpenAI, 2026), DeepSeek Harness (DeepSeek-AI, 2026), standalone pi (Zechner, 2026), and Hermes
Agent (Nous Research, 2026)—on the 230-task benchmark using one M4 checkpoint and frozen
verifiers, each under its native default configuration (Appendix D.2; Table 15 and Figure 26).


Raw candidate tokens Weighted cost


_𝜏_
Harness Version Score (%) Total (B) Per task (M) per task (M)

claude-code 2.1.280 58.18 11.092 48.23 11.16
omp 18.2.7 57.64 5.478 23.82 6.14
minimax-code 0.8.0 57.59 4.755 20.68 5.01
opencode 1.18.32 56.96 5.911 25.70 6.04
codex 0.153.4 56.90 4.901 21.31 5.03
deepseek-harness 0.2.0-rc.2 56.87 5.522 24.01 6.03
pi 0.80.7 54.19 3.991 17.35 4.21
hermes 0.18.2 53.89 5.433 23.62 5.62

Table 15 | Eight harnesses on the 230-task benchmark with one M4 checkpoint (single snapshot;
execution failures scored zero and one trailing in-flight task each in `minimax-code` and `pi` excluded
from Score at capture [229/230; Appendix D.2], while per-task token columns divide total M4
gateway uncached input, cache reads, and output by all 230 assigned tasks; _𝜏_ uses _𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4).


_._ _._
Scores among the top six harnesses span just 1.31 points (58 18% vs. 56 87%), whereas candidate

_._ _._ _._
tokens vary nearly threefold (17 35M to 48 23M per task). MiniMax Code scores 57 59%—with
paired task-cluster 95% bootstrap intervals spanning zero against every top-tier peer (Δ _𝑄_ = −0 _._ 59 pt

[−3 _._ 65 _,_ +2 _._ 46] vs. Claude Code, −0 _._ 05 pt [−3 _._ 93 _,_ +3 _._ 76] vs. oh-my-pi, +0 _._ 62 pt [−3 _._ 27 _,_ +4 _._ 56] vs.
OpenCode, +0 _._ 69 pt [−3 _._ 39 _,_ +4 _._ 73] vs. Codex, and +0 _._ 71 pt [−3 _._ 26 _,_ +4 _._ 63] vs. DeepSeek Harness;

_._ _._
Appendix D.2)—while consuming 57 1% fewer raw candidate tokens than Claude Code, 19 6% fewer

_._ _._ _._
than OpenCode, 13 9% fewer than DeepSeek Harness, 13 2% fewer than oh-my-pi, 12 5% fewer

_._ _._ _._
than Hermes, and 3 0% fewer than Codex; standalone pi uses 16 1% fewer raw tokens (16 0% lower
_𝜏_ ) but trails by 3 _._ 40 pt ([−0 _._ 45 _,_ +7 _._ 46]; +3 _._ 70 pt [−0 _._ 22 _,_ +7 _._ 60] vs. Hermes), so _no harness scores_
_higher with fewer raw or weighted candidate tokens than MiniMax Code_ . Gateway cache reads account

_._ _._ _._
for 94 5% (oh-my-pi) to 97 7% (Claude Code) of candidate tokens across all eight harnesses (96 4%
in MiniMax Code: 4 _._ 582B cache reads, 152 _._ 73M uncached input, and 20 _._ 75M output, _𝜏_ ≈ 1 _._ 15B or

_._ _𝜏_ _._
5 01M/task), so weighted cost preserves the advantage: even against Claude Code’s 97 7% cache-hit

_𝜏_ _._ _._ _._ _._ _._
rate, MiniMax Code cuts by 55 1% (5 01M vs. 11 16M/task), and by 18 5% vs. oh-my-pi (6 14M),


37

59


58


57


56


55


54



MiniMax Code: Harness Engineering for Agent Efciency

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||~~**Mini**~~|<br>~~**ax Code**~~|~~oh-my-pi (omp~~|~~ )~~||~~Cla~~|~~de Code~~||
||||Ope|nCode|||||
||||||||||
|||Codex|DeepSee|k Harness|||||
||||||||||
||pi||Hermes||||||



15 20 25 30 35 40 45 50

Candidate tokens per assigned task (M), lower is better



MiniMax Code Other harnesses Observed Pareto frontier (guide only)

MiniMax Code vs. Claude Code
Tokens: 4.755 B vs. 11.092 B (57.13% fewer)
Score: 57.59% vs. 58.18% (0.59 pt lower)


Figure 26 | Score versus candidate tokens per assigned task across eight harnesses on one M4
checkpoint (230 tasks, single run). The dashed line connects observed non-dominated points.


_._ _._ _._ _._ _._ _._
17 0% vs. OpenCode (6 04M), 16 9% vs. DeepSeek Harness (6 03M), 10 8% vs. Hermes (5 62M),

_._ _._
and 0 4% vs. Codex (5 03M). Because Claude Code, MiniMax Code, DeepSeek Harness, Hermes,
OpenCode, and Codex route subagents to the M4 checkpoint while role-routed harnesses omit non-M4
auxiliary calls from candidate totals, MiniMax Code’s token advantage against role-routed setups
is conservative. Combined with Section 4.4, whole-system cost per accepted task ( _𝐶_ cost/ _𝑊_ ) drops
through two multiplicative levers: MiniMax Code cuts single-model token volume on M4, and M4 +
Flash pairing cuts per-token price across delegated execution.

### **7. Related Work**

**Cost-aware evaluation of agents.** Schwartz et al. (2020) argued for reporting compute cost alongside
accuracy; in agent evaluation, Kapoor et al. (2025) and the Holistic Agent Leaderboard (Kapoor et al.,
2026) expose cost–accuracy trade-offs, FrugalGPT routes queries across model cascades (Chen et al.,
2023), and task-horizon and developer-productivity studies measure capability growth and human
steering cost (Becker et al., 2025; Kwa et al., 2025). We extend this line by evaluating ( **m** _, ℎ_ ) jointly
across model generations and families (Eq. (2)) under multi-model cost per accepted task (Eq. (4)),
accounting for human attention and reusable capability alongside tokens, and gating efficiency claims
on pre-specified non-inferiority margins (Piaggio et al., 2012).

**Tool and context cost in agent loops.** Interleaved tool loops (Schick et al., 2023; Yao et al., 2023)
pay repeatedly for growing schemas and histories. Learned tool retrieval (Patil et al., 2024; Qin


38

MiniMax Code: Harness Engineering for Agent Efciency


et al., 2024), server-side tool search (Anthropic, 2025), and code-action interfaces (Jones and Kelly,
2025; Varda and Pai, 2025; Wang et al., 2024) shrink schemas or round trips; prompt/context
compression (Jiang et al., 2023; Kang et al., 2026), trajectory reduction (Xiao et al., 2026), paged
memory (Packer et al., 2023), and serving prefix caches (Gim et al., 2024; Zheng et al., 2024) cut
per-request compute; and compact browser- and computer-use action spaces improve GUI agent
efficiency (Wang et al., 2026; Yang et al., 2024, 2025). We unify these mechanisms as targeted levers
on Eq. (5), enforce byte-identical prefixes across compaction windows (Section 3.4), and evaluate
every lever on an M4 checkpoint under one quality gate.

**Human attention and multi-session coordination.** Mixed-initiative design (Horvitz, 1999) and
interruption research (Altmann and Trafton, 2004; Iqbal and Horvitz, 2007; Mark et al., 2005; Parnin
and Rugaber, 2011) quantify switching and resumption cost, while multi-agent and human-in-the-loop
systems (Mozannar et al., 2025; Wu et al., 2023) and subjective workload scales (Hart, 2006) study
oversight. Concurrently, the DeepSeek Harness team’s Super-agent architecture identifies the same
three-to-five-session human attention bottleneck in multi-task engineering and decouples a persistent
router session from isolated worker sessions (DeepSeek Harness Team, 2026). We complement
architectural decoupling with a quantitative decomposition of attention into reading, writing, and
recap ( _𝐸_ = _𝛾𝑌_, Eq. (7)), a 45-point rate-grid conversion protocol, and a 111-task cost–quality study
showing that frontier coordination over Flash-tier workers eliminates the multi-session cost premium
(Section 4.4).

**Reusable** **capability** **and** **plugin** **composition.** Skill-accumulating agents improve benchmark
reuse (Wang et al., 2023, 2025), while Shi et al. (2026) formalize spatiotemporal plugin composability
via revertible effects and reactive coeffects in Cordis underneath DeepSeek Harness (DeepSeek-AI,
2026). Whereas Cordis guarantees clean runtime mounting and unloading, Section 5 prices what
installed capabilities cost in model context across every unrelated turn ( _𝛼_ c _ℎ𝑐_ _𝑁𝑃_, Eq. (15)) and shows
how Tool Search and skill budgeting lower the break-even reuse rate 23-fold (Eq. (17)).

### **8. Discussion**

**8.1.** **Trade-offs Between Layers**

The model of Section 2 is useful partly because it shows where the three layers pull against one

_𝜌_
another (Table 16). Spending tokens on pre-delivery verification pays only when the gain in exceeds
the cost in _𝜏_ ; skipping verification saves machine tokens only until human rework inflates _𝐴_ [task] and

_𝑌_
lowers . Delegating work to isolated task sessions bounds the coordinator’s context and human

_𝐴_
switching recap, but each worker pays its own static prefix and misses the coordinator’s cache on
its first turn unless worker volume is routed onto Flash-tier models (Section 4.4). Suppressing user

_𝛾_ _𝑌_
questions raises at the risk of intent drift ( down), so both factors of Eq. (7) must be read together;
and because large instruction files and plugins “rot” without upkeep (Lopopolo, 2026), any capability
with Λ _𝑐_ _<_ 1 lowers composed efficiency in Eq. (11).


**8.2.** **Limitations**

Six boundaries govern how our model and empirical results should be read:


  - **Verifier** **and** **value** **proxies.** _𝑊_ counts verifier-accepted tasks ( _𝑤_ ≡ 1) rather than economic
worth or baseline human completion time (5–18× variance across maintainers and contractors (Kwa et al., 2025)), and Eq. (13) inherits any blind spot of the verifier; wall-clock latency
enters only indirectly through attention.


39

MiniMax Code: Harness Engineering for Agent Efciency


Lever Helps Can hurt What to report



_𝐴_ [task] _𝑌_ First-pass rate and
_𝜏_ Rework: up,
Less verification down interventions next to token
down

savings
Delegation to task Coordinator Total [∑︁] _𝐿_ _𝑗_ up (static Tokens of all sessions, not only
sessions context down prefix per session) the coordinator



_𝐴_ [task] _𝑌_
_𝜏_ Rework: up,
Less verification down
down



Delegation to task Coordinator Total [∑︁] _𝐿_ _𝑗_ up (static Tokens of all sessions, not only
sessions context down prefix per session) the coordinator


_𝐶_

Routing workers to _𝐶_ Quality drop on Rate-card schedule, cost vs.
Flash cost down (Eq. (4)) tightly coupled tasks all-M4, and Δ _𝑄_



Coordinator
context down



Total [∑︁] _𝐿_ _𝑗_ up (static
prefix per session)



_𝐶_

Routing workers to _𝐶_ Quality drop on Rate-card schedule, cost vs.
Flash cost down (Eq. (4)) tightly coupled tasks all-M4, and Δ _𝑄_

Fewer questions to _𝐴_ _𝛾_ _𝑌_ Both factors of Eq. (7), not
recap down, up Intent drift: down _𝛾_
the user only



Building a capability Later _𝑐_ tok, _𝑐_ att down Up-frontif rarely reused _𝐵_ + _𝑀_ ; Λ _<_ 1 Λ _𝑐_ and _𝑛_ [∗] _𝑐_




[∗] _𝑐_ [per capability]



Table 16 | Cross-layer trade-offs and the paired metrics required to keep each lever honest.


 - **Converted** **rather** **than** **human-timed** **attention.** Section 4 converts boundary text and
simulated-user returns across a 45-point rate grid rather than timing human participants

_𝑊_
(self-reports alone are unreliable (Becker et al., 2025)), in Table 9 counts the 16 binary tasks


_𝑄_
alongside continuous GDPval, and M4 + Flash pairing is evaluated on single-turn cost and
quality in Section 4.4 rather than jointly timed for multi-turn attention.

 - **Observational leverage.** Table 11 bounds context holding cost offline (285 → 12 tokens/tool)
and tracks catalog coverage, without paired counterfactual estimates of Δ [¯] _𝑐_ or completed task
reuse _𝑛𝑐_ .

 - **Pre-specified** **margins** **vs.** **post-hoc** **intervals.** Only the Tool Search suite (and the 79-task

_𝜀_
release gate) fixed prior to execution; PTC, perception ablations, BEAM, the single-run attention
and eight-harness evaluations, and the 111-task pairing study report point differences or paired
intervals without a pre-registered non-inferiority verdict (Table 2).

 - **Development overlap and summary aggregates.** Parts of WebArena Verified (92/210 template
overlap with WA60) and OSWorld 2.1 (24/108 diagnostic tasks) informed iteration, though heldout subsets preserve token savings (Appendix C.1); Table 18, BEAM, and file-edit/retrieval rows
come from evaluation summaries, and the eight-harness snapshot reflects a single run where
each harness keeps its native defaults and task-level gateway totals include any automatically
retried attempts (Appendix D.2).

_𝐶_

 - **Price** **schedules** **and** **build** **evolution.** Multi-model cost (Eq. (4)) reflects a point-in-time
API list-price scenario (with DeepSeek peak rates and no MPlan subscription discount), so

_𝐶_
explicit per-million-token rate schedules are stated alongside cost; historical M3.1-Flash rows
in Section 6.4 also span earlier client builds (Appendix B.3).


**8.3.** **Next Steps**

Closing these gaps requires five concrete extensions under the same quality gate: (1) wiring perlayer efficiency metrics (Table 1) and Table 2 directly into every client release gate; (2) calibrating
converted attention against instrumented human dwell times and cross-task focus switches with
repeated multi-epoch runs; (3) logging per-capability build cost and running paired counterfactuals
to measure Λ _𝑐_ directly; (4) freezing two harness builds across M3.1-Flash, DeepSeek-V4.1-Flash-1017,
and M4 on one shared suite to estimate _𝐼𝑘_ (Eq. (2)) and learned complexity routing between M4 +
Flash and M4 solo; and (5) linking multi-session rework in field studies so shorter failed sessions are
never miscounted as lower cost per accepted task.


40

MiniMax Code: Harness Engineering for Agent Efciency

### **9. Conclusion**

Capability decides whether an agent can finish a task; efficiency—accepted work per unit of machine
tokens, human attention, and reusable capability under a non-inferiority quality gate—decides what
each finished task costs. Across our evaluations, three empirical principles govern how whole-system
agent efficiency behaves and scales:



1. **The Harness Cost Gap, and What Persists Across Models.** Once multiple systems can solve
the task, the model sets the capability ceiling while the harness governs a 2×–3× spread in

_._ _._
cost: on 230 tasks with one M4 checkpoint, the top six harnesses land within 1 31 pt (56 87%–

_._ _._ _._
58 18%) yet spend 20 68M to 48 23M candidate tokens per task, with MiniMax Code cutting

_._ _._ _𝜏_
raw tokens by 57 1% (55 1% in weighted cost ) relative to Claude Code and no harness scoring
higher on fewer tokens (Section 6.5). Cross-tier and cross-family ablations across M3.1-Flash,
DeepSeek-V4.1-Flash-1017, and M4 explain which investments endure: shims that patch local
model mistakes (such as lossless argument repair) are absorbed as models improve, whereas
mechanisms that bound the quadratic context bill—prefix-window freezing (100% byte-identical
prefixes after tool updates, −95 _._ 9% uncached input), Tool Search (−46 _._ 4% input across 162
MCP tools, _𝐺_ tok = 1 _._ 85–2 _._ 02), browser programs and computer-use interfaces (−40% tokens
on WebArena Verified and −51% on OSWorld 2.1 at higher scores), and PTC—persist across
model generations and families (Sections 3 and 6.4).

2. **The 90/10 Role Asymmetry of Multi-Agent Coordination.** In delegated multi-task execution,
workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet
governs constraint preservation, verification, and human interruptions. Routing multi-task
supervision through one Bunny coordinator thread lowers converted human attention across all
45 reading, writing, and switch settings at _𝐾_ ∈{3 _,_ 5} (Section 4.3), while placing M4 on the 10%
coordinator role and M3.1-Flash or DeepSeek-V4.1-Flash-1017 on the 90% worker volume cuts
API list-price cost to 0 _._ 23×–0 _._ 45× M4 High + M4 Medium (−55% to −77%) across 111 tasks
( _𝑄_ = 0 _._ 688–0 _._ 689 on M4 High + Flash vs. 0 _._ 700, reported as point estimates without claiming



formal equivalence; Section 4.4). Reversing that assignment—Flash coordinator over M4 High
workers—leaves over 94% of tokens on M4, raising cost to 1 _._ 08× while dropping quality to

_._
0 654, whereas _M4 solo_ remains the complementary regime for tightly coupled single-thread
frontier work.



3. **The Holding-Cost Paradox of Reusable Capabilities.** Skills, plugins, and Mini Apps compound
team efficiency (Λ _𝑐_ _>_ 1) only when cumulative per-reuse savings exceed build cost plus ongoing
context holding tax ( _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ ) across the many turns that never invoke them. Declaring 162 MCP
tools inline taxes every request by roughly 46k tokens before work begins, pricing rarely used
tools out of net positive return; deferring schemas from ∼285 to ∼12 tokens per tool alongside
skill-description budgets and window freezing lowers the break-even reuse-rate threshold
roughly 23-fold (from ∼1/18 to ∼1/400 requests in our reference example; Section 5.3), making
a broad long-tail capability ecosystem economical while human-timed attention and paired
counterfactual Λ _𝑐_ measurements remain open next steps (Section 8).



Lowering the cost of each accepted task across tokens, human minutes, and reusable know-how is
what turns frontier capability into everyday engineering practice. The open-source terminal client,
headless CLI, and in-process runtime of MiniMax Code are available at `[https://github.com/](https://github.com/MiniMax-AI/minimax-code)`
`[MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)` .


41

MiniMax Code: Harness Engineering for Agent Efciency

### **References**

Erik M. Altmann and J. Gregory Trafton. Task interruption: Resumption lag and the role of cues. In

_Proceedings of the 26th Annual Conference of the Cognitive Science Society_, 2004.

Gene M. Amdahl. Validity of the single processor approach to achieving large scale computing

capabilities. In _Proceedings of the April 18–20, 1967, Spring Joint Computer Conference (AFIPS ’67_
_Spring)_, pages 483–485, 1967.

Anthropic. Introducing advanced tool use on the Claude developer platform. Anthropic engineering

blog, 2025. `[https://www.anthropic.com/engineering/advanced-tool-use](https://www.anthropic.com/engineering/advanced-tool-use)` . Published
24 November 2025.

Anthropic. Claude Code. Software, version 2.1.280, 2026a.

`[https://github.com/anthropics/claude-code](https://github.com/anthropics/claude-code)` .

Anthropic. Sandbox Runtime. Software, version 0.0.74, 2026b.

`[https://github.com/anthropic-experimental/sandbox-runtime](https://github.com/anthropic-experimental/sandbox-runtime)` .

Anthropic and Model Context Protocol contributors. Model Context Protocol (MCP). Specification /

documentation, 2024. `[https://modelcontextprotocol.io/introduction](https://modelcontextprotocol.io/introduction)` .

Chaithanya Bandi et al. MCP-Atlas: A large-scale benchmark for tool-use competency with real MCP

servers. _arXiv preprint arXiv:2602.00933_, 2026.

Joel Becker, Nate Rush, Elizabeth Barnes, and David Rein. Measuring the impact of early-2025 AI on

experienced open-source developer productivity. _arXiv preprint arXiv:2507.09089_, 2025.

BIRD Team. LiveSQLBench: A dynamic and contamination-free benchmark for evaluating LLMs on

real-world text-to-SQL tasks. Public benchmark repository, 2025.
`[https://github.com/bird-bench/livesqlbench](https://github.com/bird-bench/livesqlbench)` .

Marc Brysbaert. How many words do we read per minute? A review and meta-analysis of reading

rate. _Journal of Memory and Language_, 109:104047, 2019.

Lingjiao Chen, Matei Zaharia, and James Zou. FrugalGPT: How to use large language models while

reducing cost and improving performance. _arXiv preprint arXiv:2305.05176_, 2023.

Neil Chowdhury et al. Introducing SWE-bench Verified, 2024.

`[https://openai.com/index/introducing-swe-bench-verified/](https://openai.com/index/introducing-swe-bench-verified/)` .

Datacurve. DeepSWE. Public benchmark repository, 2026.

`[https://github.com/datacurve-ai/deep-swe](https://github.com/datacurve-ai/deep-swe)` . Accessed 2026-11-23.

DeepSeek-AI. DeepSeek Harness. Software, version 0.2.0-rc.2, 2026.

`[https://github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)` .

DeepSeek Harness Team. Exploring super-agent design: Towards a more autonomous agent system.

DeepSeek Technical Article and Open-Source Prototype, 2026.
`[https://github.com/deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)` .

Vivek Dhakal, Anna Maria Feit, Per Ola Kristensson, and Antti Oulasvirta. Observations on typing

from 136 million keystrokes. In _Proceedings of the 2018 CHI Conference on Human Factors in_
_Computing Systems_, 2018.


42

MiniMax Code: Harness Engineering for Agent Efciency


Bradley Efron. Bootstrap methods: Another look at the jackknife. _The Annals of Statistics_, 7(1):1–26,

1979.

Amine El Hattami, Megh Thakkar, Nicolas Chapados, and Chris Pal. WebArena Verified: Reliable

evaluation for web agents. NeurIPS 2025 Workshop on Scaling Environments for Agents, 2025.
`[https://openreview.net/forum?id=94tlGxmqkN](https://openreview.net/forum?id=94tlGxmqkN)` .

In Gim, Guojun Chen, Seung-seob Lee, Nikhil Sarda, Anurag Khandelwal, and Lin Zhong. Prompt

cache: Modular attention reuse for low-latency inference. In _Proceedings of Machine Learning and_
_Systems_, volume 6, 2024.

Sandra G. Hart. NASA-Task Load Index (NASA-TLX); 20 years later. In _Proceedings of the Human_

_Factors and Ergonomics Society Annual Meeting_, volume 50, pages 904–908, 2006.

Eric Horvitz. Principles of mixed-initiative user interfaces. In _Proceedings of the SIGCHI Conference on_

_Human Factors in Computing Systems_, pages 159–166, 1999.

Shamsi T. Iqbal and Eric Horvitz. Disruption and recovery of computing tasks: Field study, analysis,

and directions. In _Proceedings of the SIGCHI Conference on Human Factors in Computing Systems_,
pages 677–686, 2007.

Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing Yang, and Lili Qiu. LLMLingua: Compressing

prompts for accelerated inference of large language models. In _Proceedings of the 2023 Conference_
_on Empirical Methods in Natural Language Processing_, 2023.

Adam Jones and Conor Kelly. Code execution with MCP: Building more efficient agents. Anthropic

Engineering Blog, November 2025.
`[https://www.anthropic.com/engineering/code-execution-with-mcp](https://www.anthropic.com/engineering/code-execution-with-mcp)` .

Minki Kang, Wei-Ning Chen, Dongge Han, Huseyin A. Inan, Lukas Wutschitz, Yanzhi Chen, Robert

Sim, and Saravan Rajmohan. ACON: Optimizing context compression for long-horizon LLM agents.
In _Proceedings of the 43rd International Conference on Machine Learning_, volume 306 of _Proceedings_
_of Machine Learning Research_, pages 55321–55375. PMLR, 2026.

Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, and Arvind Narayanan. AI agents

that matter. _Transactions on Machine Learning Research_, 2025.

Sayash Kapoor et al. Holistic agent leaderboard: The missing infrastructure for AI agent evaluation.

In _International Conference on Learning Representations_, pages 98778–98849, 2026.

Thomas Kwa et al. Measuring AI ability to complete long tasks. _arXiv preprint arXiv:2503.14499_,

2025.

Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and

Percy Liang. Lost in the middle: How language models use long contexts. _Transactions of the_
_Association for Computational Linguistics_, 12:157–173, 2024.

Ryan Lopopolo. Harness engineering: Leveraging Codex in an agent-first world. OpenAI blog, 2026.

`[https://openai.com/index/harness-engineering/](https://openai.com/index/harness-engineering/)` . Published 11 February 2026.

Gloria Mark, Victor M. Gonzalez, and Justin Harris. No task left behind? Examining the nature of

fragmented work. In _Proceedings of the SIGCHI Conference on Human Factors in Computing Systems_,
pages 321–330, 2005.


43

MiniMax Code: Harness Engineering for Agent Efciency


Ryan Marten. Terminal-Bench 4.0, 2026.

`[https://www.tbench.ai/news/terminal-bench-4-0](https://www.tbench.ai/news/terminal-bench-4-0)` . Release v4.0.0; the CPU-only subset
contains 63 tasks.

Mike A. Merrill et al. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line

interfaces. In _The Fourteenth International Conference on Learning Representations_, 2026.

Hussein Mozannar et al. Magentic-UI: Towards human-in-the-loop agentic systems. _arXiv preprint_

_arXiv:2507.22358_, 2025.

Nous Research. Hermes Agent. Software, version 0.18.2, 2026.

`[https://github.com/NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)` .

OpenAI. Codex CLI. Software, version 0.153.4, 2026. `[https://github.com/openai/codex](https://github.com/openai/codex)` .

OpenCode contributors. OpenCode. Software, version 1.18.32, 2026.

`[https://github.com/anomalyco/opencode](https://github.com/anomalyco/opencode)` .

Krista Opsahl-Ong et al. OfficeQA Pro: An enterprise benchmark for end-to-end grounded reasoning.

_arXiv preprint arXiv:2603.08655_, 2026.

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E.

Gonzalez. MemGPT: Towards LLMs as operating systems. _arXiv preprint arXiv:2310.08560_, 2023.

Chris Parnin and Spencer Rugaber. Resumption strategies for interrupted programming tasks.

_Software Quality Journal_, 19(1):5–34, 2011.

Shishir G. Patil, Tianjun Zhang, Xin Wang, and Joseph E. Gonzalez. Gorilla: Large language model

connected with massive APIs. In _Advances in Neural Information Processing Systems_, 2024.

Tejal Patwardhan et al. GDPval: Evaluating AI model performance on real-world economically

valuable tasks. In _The Fourteenth International Conference on Learning Representations_, 2026.

Gilda Piaggio, Diana R. Elbourne, Stuart J. Pocock, Stephen J. W. Evans, Douglas G. Altman, and

CONSORT Group. Reporting of noninferiority and equivalence randomized trials: Extension of the
CONSORT 2010 statement. _JAMA_, 308(24):2594–2604, 2012.

Yujia Qin et al. ToolLLM: Facilitating large language models to master 16000+ real-world APIs. In

_International Conference on Learning Representations_, 2024.

Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: BM25 and beyond.

_Foundations and Trends in Information Retrieval_, 2009.

Timo Schick, Jane Dwivedi-Yu, Roberto Dessí, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer,

Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use
tools. In _Advances in Neural Information Processing Systems_, volume 36, 2023.

Roy Schwartz, Jesse Dodge, Noah A. Smith, and Oren Etzioni. Green AI. _Communications of the ACM_,

63(12):54–63, 2020.

Daniel Shepard and Robin Salimans. AutomationBench. _arXiv preprint arXiv:2604.18934_, 2026.

Yifan Shi, Wei Zhang, and Tianyi Cui. A programming paradigm for spatiotemporal composability.

_arXiv preprint arXiv:2608.25512_, 2026.


44

MiniMax Code: Harness Engineering for Agent Efciency


Stencil Labs. oh-my-pi (omp). Software, version 18.2.7, 2026.

`[https://github.com/can1357/oh-my-pi](https://github.com/can1357/oh-my-pi)` .

Mohammad Tavakoli, Alireza Salemi, Carrie Ye, Mohamed Abdalla, Hamed Zamani, and J. Ross

Mitchell. Beyond a million tokens: Benchmarking and enhancing long-term memory in LLMs.
_arXiv preprint arXiv:2510.27246_, 2025.

Terminal-Bench-Science Team. Terminal-Bench-Science: Evaluating AI agents on research workflows

across scientific domains, 2026.
`[https://github.com/harbor-framework/terminal-bench-science](https://github.com/harbor-framework/terminal-bench-science)` . Version v0.1.0.

Kenton Varda and Sunil Pai. Code mode: the better way to use MCP. Cloudflare Blog, September

2025. `[https://blog.cloudflare.com/code-mode/](https://blog.cloudflare.com/code-mode/)` .

Bertie Vidgen et al. APEX-Agents. _arXiv preprint arXiv:2601.14242_, 2026.

Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and

Anima Anandkumar. Voyager: An open-ended embodied agent with large language models. _arXiv_
_preprint arXiv:2305.16291_, 2023.

Haoqing Wang, Xiaoyi Zhang, Sicheng Fan, Zhexin Zhang, Xinjie Zhang, Jiahao Li, Bin Li, and Yan

Lu. Hybrid Computer Use: A unified programmatic, semantic, and visual interface for general
agents. _arXiv preprint arXiv:2610.41432_, 2026.

Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, and Heng Ji. Executable

code actions elicit better LLM agents. In _International Conference on Machine Learning_, 2024.

Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent workflow memory. In

_Proceedings of the 42nd International Conference on Machine Learning_, 2025.

Jason Wei, Zhiqing Sun, Spencer Papay, Scott McKinney, Jeffrey Han, Isa Fulford, Hyung Won Chung,

Alex Tachard Passos, William Fedus, and Amelia Glaese. BrowseComp: A simple yet challenging
benchmark for browsing agents. _arXiv preprint arXiv:2504.12516_, 2025.

Qingyun Wu et al. AutoGen: Enabling next-gen LLM applications via multi-agent conversation. _arXiv_

_preprint arXiv:2308.08155_, 2023.

Yuan-An Xiao, Pengfei Gao, Chao Peng, and Yingfei Xiong. Reducing cost of LLM agents with

trajectory reduction. _Proceedings of the ACM on Software Engineering_, 3(FSE):1241–1263, 2026.

Tianbao Xie et al. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer

environments. In _The Thirty-eighth Conference on Neural Information Processing Systems Datasets_
_and Benchmarks Track_, 2024.

John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and

Ofir Press. SWE-agent: Agent-computer interfaces enable automated software engineering. In
_Advances in Neural Information Processing Systems_, volume 37, pages 50528–50652, 2024.

John Yang et al. ProgramBench: Can language models rebuild programs from scratch? _arXiv preprint_

_arXiv:2605.03546_, 2026.

Ke Yang, Yao Liu, Sapana Chaudhary, Rasool Fakoor, Pratik Chaudhari, George Karypis, and Huzefa

Rangwala. AgentOccam: A simple yet strong baseline for LLM-based web agents. In _International_
_Conference on Learning Representations_, pages 97533–97565, 2025.


45

MiniMax Code: Harness Engineering for Agent Efciency


Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao.

ReAct: Synergizing reasoning and acting in language models. In _International Conference on_
_Learning Representations_, 2023.

Mengqi Yuan et al. OSWorld 2.0: Benchmarking computer use agents on long-horizon real-world

tasks. _arXiv preprint arXiv:2606.29537_, 2026.

Mario Zechner. Pi coding agent. Software, version 0.80.7, 2026.

`[https://github.com/earendil-works/pi](https://github.com/earendil-works/pi)` .

Lianmin Zheng et al. SGLang: Efficient execution of structured language model programs. In

_Advances in Neural Information Processing Systems_, 2024.

Joey Zhong, Hao Zhang, Clare Southern, Jeremy Yang, Thomas Wang, Kate Jung, Shu Zhang, Denis

Yarats, Johnny Ho, and Jerry Ma. DRACO: A cross-domain benchmark for deep research accuracy,
completeness, and objectivity. _arXiv preprint arXiv:2602.11685_, 2026.

Shuyan Zhou et al. WebArena: A realistic web environment for building autonomous agents. In _The_

_Twelfth International Conference on Learning Representations_, 2024.

### **Appendix**

**A.** **Contributors**

The contributors to the report are listed in alphabetical order as follows:

Bowen Mao, Canyu Cai, Chenhao Zhang, Chunfu Zhou, Dian Li, Dongyang Lian, Fanjing Luo, Guang
Zheng, Hanyu Wang, Haotian Long, Hezijian Xiao, Honglin Wang, Hongyan Li, Jiachen Yu, Jiahao
Zheng, Jue Dong, Junjie Yan, Kewei Li, Li Xiong, Lirui Wang, Minlong Zhou, Peng Yu, Qihua Han,
Qiyue Sun, Shijie Xie, Shuangyuan Wang, Sijie Tong, Tao He, Wenhui Gu, Xiaojie Wu, Xiaoyu Que,
Xihao Song, Yan Zhang, Yixuan Diao, Yonghong Duan, Yuan He, Yuan Li, Yuping Guo, Yuting Tao,
Zhen Wang, Zhixuan Li, Zijie Han.


**B.** **Experimental Setup**

Table 17 summarizes the notation shared across Sections 2–8.


_**B.1.**_ _**Evaluation system (Section 6.1)**_

All experiments run on one internal evaluation platform holding versioned task stores, container/VM
sandbox images (Linux, Windows, macOS), and frozen verifiers. Over the same versioned task stores,
the platform decouples fast inner-loop runs—executing lightweight TUI builds on small curated
diagnostic slices in container sandboxes—from full-suite and multi-platform evaluations scheduled
across hundreds of concurrent sandboxes on identical task images after environment readiness checks.
Revised verifiers never overwrite historical verdicts and are validated by archive replay (one replay
across 1,687 trajectories changed two verdicts).


46

MiniMax Code: Harness Engineering for Agent Efciency


Symbol Meaning



_𝑠_ = ( _𝑚, ℎ_ ) _,_ ( **m** _, ℎ_ ) Single model _𝑚_ or multi-model policy **m** inside harness _ℎ_ ( _ℎ_ 0: reference harness)

_𝑥_ ∈X _,_ _𝑞_ ( _𝑥_ ; _𝑠_ ) _,_ _𝑎_ ( _𝑥_ ; _𝑠_ ) _,_ _𝑤_ ( _𝑥_ ) weight (Task in suite _𝑤_ ≡ X1 here), normalized score in [0 _,_ 1], binary acceptance in {0 _,_ 1}, and task



_𝑊_ ( _𝑠_ ) _,_ _𝐶𝑘_ ( _𝑠_ ) _,_ _𝜂𝑘_ ( _𝑠_ ) Accepted work [∑︁]



Accepted work [∑︁] _𝑥_ _[𝑤]_ [(] _[𝑥]_ [)] _[𝑎]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)][, total resource-] _[𝑘]_ [cost (incl. shared] _[𝑐]_ [sh] _𝑘_ [), and efficiency]

_𝑊_ / _𝐶𝑘_



_𝑥_ _[𝑤]_ [(] _[𝑥]_ [)] _[𝑎]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)][, total resource-] _[𝑘]_ [cost (incl. shared] _[𝑐]_ [sh] _𝑘_



_𝑁_ tot _,_ _𝑁,_ _𝐿_ _𝑗,_ _𝜅_ _𝑗,_ _𝑜_ _𝑗_ Suite-total and per-run model requests; total input, cached input, and output tokens _𝑗_
of request

_𝜏,_ _𝐶_ cost Suite-total single-model weighted tokens, Eq. (cost, Eq. (4) 3), and multi-model price-weighted



_𝑛_
_𝐴_ read _,𝑖,_ _𝐴_ write _,𝑖,_ _𝐴_ recap _,_ _𝐴_ On-task reading/writing minutes, between-task recap minutes (with _𝑛_ int
interventions, sw switches), and total attention, Eqs. (6), (10)



_𝛾,_ _𝑌,_ _𝐸,_ _𝐸_ hr _,_ _𝐺_ att On-task share 1 _𝐸_ - _𝐴_ recap/ _𝐴_, on-task return, attention efficiency _𝛾𝑌_ (tasks/min),
hourly 60 (tasks/h), and gain ratio, Eq. (7)



_𝐵𝑐,_ _𝑀𝑐,_ Δ _𝑐,𝑖,_ Λ _𝑐_ Same-unit capability build cost, upkeep ( _𝑀𝑐_ [upkeep]



_𝐵𝑐,_ _𝑀𝑐,_ Δ _𝑐,𝑖,_ Λ _𝑐_ per-reuse saving, and dimensionless leverage, Eqs. (Same-unit capability build cost, upkeep ( _𝑀𝑐_ [upkeep] + _𝛼_ 8c), ( _ℎ𝑐_ _𝑁_ 15 _𝑃_ on token ledger),)

_𝑄_ ( _𝑠_ ) _,_ _𝜀_ Suite quality score and pre-specifed non-inferiority margin ( _𝜀_ = 0 _._ 05 default)



Table 17 | Notation summary across Sections 2–8.


_**B.2.**_ _**Metrics, statistics, and reporting (Section 6.1)**_

For run _𝑖_ ∈P with normalized score _𝑞𝑖_ ( _ℎ_ ) ∈[0 _,_ 1], binary acceptance _𝑧𝑖_ ( _ℎ_ ) ∈{0 _,_ 1} ( _𝑧𝑖_ = **1** [ _𝑞𝑖_ = 1] on
partial-credit suites), raw tokens _𝜏_ raw _,𝑖_ ( _ℎ_ ), requests _𝑁𝑖_ ( _ℎ_ ), and retries _𝑟𝑖_ ( _ℎ_ ):



_𝑄_ ( _ℎ_ ) = [1]

|P|



∑︁


_𝑖_ ∈P




_[ℎ]_
raw _[,𝑖]_ _,_ RPS( _ℎ_ ) =

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)]




_[𝑁][𝑖]_ _[ℎ]_

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)] _[,]_ RtPS( _ℎ_ ) =



∑



∑

_𝑖_ _[𝑁][𝑖]_ [(] _[ℎ]_ [)]

∑



∑



∑

_𝑖_ _[𝑟][𝑖]_ [(] _[ℎ]_ [)]

∑



_𝑖_ _[𝑟][𝑖]_ _[ℎ]_

_𝑖_ _[𝑧][𝑖]_ [(] _[ℎ]_ [)] _[.]_ (18)



∑



_𝑖_ _[𝜏]_ raw _[,𝑖]_ [(] _[ℎ]_ [)]
∑



_𝑞𝑖_ ( _ℎ_ ) _,_ TPS( _ℎ_ ) =



At _𝑤_ ≡ 1, the unit-weight raw-token gain is _𝐺_ raw = _𝜂_ raw( _ℎ_ 1)/ _𝜂_ raw( _ℎ_ 0) = TPS( _ℎ_ 0)/TPS( _ℎ_ 1) ( _𝛼_ u = _𝛼_ c =
_𝛼_ - = 1), whereas _𝐺_ tok in Eq. (2) uses weighted cost _𝜏_ from Eq. (3). Quality averages all scheduled runs
(execution failures scored zero); resource means cover runs with complete usage across compared

arms (judge and simulated-user calls excluded). Confidence intervals use 95% task-cluster bootstrap
percentiles (Efron, 1979). Pre-specified non-inferiority margins are _𝜀_ = 0 _._ 05 (5 pt; −3 pt on the Tool
Search threshold suite) and are never reconstructed post hoc.


_**B.3.**_ _**Tool Search evaluation (Section 3.2)**_

Main, threshold, and freeze evaluations used an M4 checkpoint (1M window, Anthropic-compatible
API, direct tool calls, web search disabled) in MCP-Atlas sandboxes (Bandi et al., 2026), with all
M4 arms executed concurrently and graded by an M4 rubric judge (claims scored 1/0 _._ 5/0, pass at
≥ 0 _._ 5; exact file match on the freeze suite). Argument repair and window freeze pair the shipped
build against builds immediately preceding each feature; other arms toggle configuration only (inline
cap 10 [9] vs. deferred cap 1). Weighted cost uses _𝛼_ u = 1 _, 𝛼_ c = 0 _._ 2 _, 𝛼_ - = 4 over 10,000 task-bootstrap
replicates. Excluding two main-suite tasks with unobtainable sandbox Bitcoin prices leaves 40 tasks
(200 pairs across five epochs; 36 full 162-tool tasks and 4 medium-pool tasks); all 2,439 M4 sessions

finished and all 2,295 judged sessions received valid first-attempt verdicts. For Table 14, eight crossfamily arms (2,094 scheduled sessions, 2,089 terminal: 207 and 209 of 210 on M3.1-Flash deferral

[196 pairs], all 210 in both arms on DeepSeek-V4.1-Flash-1017 deferral [200 pairs], 554 and 555 of
555 on DeepSeek-V4.1-Flash-1017 argument repair [554 pairs], and all 72 in both arms on DeepSeekV4.1-Flash-1017 window freeze [54 changed-tool and 18 unchanged-tool pairs]; 1,945/1,945 valid

M4-judge verdicts) ran in MiniMax Code `0.8.0` at 1M context on M3.1-Flash and DeepSeek-V4.1Flash-1017 (high effort, 128k output cap); earlier M3.1-Flash threshold/repair/freeze figures come
from 512k-window development rounds.


47

MiniMax Code: Harness Engineering for Agent Efciency


_**B.4.**_ _**Skill-catalog replay and BEAM memory setup (Sections 3.4–3.5)**_

The skill-catalog replay runs the production local configuration builder and window hooks against
a stub provider across 61 real skills (17 built-in, 44 user; 512k window, three turns per mutation)
and 25–2,000 synthetic skills (128k and 1M windows), counting four ASCII characters per estimated
token. The memory sweep uses M3.1-Flash on 8 conversations (144 questions) from BEAM’s 1M
tier (Tavakoli et al., 2025) after auditing ∼20% of reference rubrics; scripted assistant replays bound
cache-hit rates from above, retrieval tools are toggled during post-replay probing in coordinator arms,
and shadow-billed main-request costs cover 3 conversations excluding background compaction and
idle memory-extraction calls (Section 3.5).


_**B.5.**_ _**Benchmark cohorts and historical rounds**_

_Computer-use_ _and_ _browser-use_ _cohorts._ OSWorld 2.1 schedules 108 × 2 runs on an M4 checkpoint
(800-step cap, 16 h timeout): completed/failed runs are 191/25 (original) vs. 204/12 (optimized),

yielding 175 usage-complete final-trajectory pairs across 93 tasks (64 _._ 56M → 31 _._ 45M tokens/run,
−51%, 95% CI [−57 _._ 9 _,_ −43 _._ 7]%, 20,000 task-bootstrap draws). WebArena Verified schedules all 210
hard-subset tasks with complete final ledgers in both arms, passing 170 vs. 174 tasks (+1 _._ 9 pp, 95%
CI [−2 _._ 4 _,_ 6 _._ 7]).

_PTC historical M3.1-Flash round and summary aggregates._ Table 18 records the matched-build M3.1Flash PTC evaluation referenced in Section 3.3 (reported, like BEAM and the kernel suites, from
evaluation summaries; Table 4 uses 10,000 paired task-cluster bootstrap resamples over per-run
records).


Benchmark Score (0–100) Tokens/run (M) Requests/run

Internal coding benchmark (150 tasks × 3) 45.1 → 46.0 10.96 → 9.54 (−13%) 104.3 → 92.6 (−11%)
GDPval (63 tasks × 3) 70.5 → 69.2 12.55 → 8.18 (−35%) 101.8 → 70.1 (−31%)

Table 18 | Historical PTC off → on round with M3.1-Flash on a fixed harness build (scores over all
450 and 189 runs; resource means over 448 and 114 matched completed first-attempt runs, verifier
excluded).


**C.** **Evaluation Task Sets**

Table 19 indexes the task suites not detailed in Table 12.


_**C.1.**_ _**Tool Search, perception holdout, and 79-task general-work suites**_

_Tool Search suites._ The 42-task bilingual main suite spans seven groups over 32 MCP-Atlas servers (162
tools, ∼48k tokens incl. core tools); the 16-task threshold suite crosses seven nested pools (25k–44k
tokens, ≤ 64 tools, 111 records × 5 epochs); the 24-record three-turn freeze suite mutates local stub
servers between turns 2 and 3; and the 120-query offline retrieval set splits English and Chinese
exact/keyword queries equally.

_Perception development vs. held-out splits._ In WebArena Verified (210 tasks), 92 tasks share templates
with WA60 and 118 use disjoint held-out templates; in OSWorld 2.1 (108 tasks), 24 diagnostic tasks
informed iteration and 84 were held out from selection. Table 20 confirms substantial request and
token reductions on both held-out subsets with no statistically significant score drop.

_79-task_ _general-work_ _protocol._ Tasks span eleven workflow families and nine capability tags, with


48

MiniMax Code: Harness Engineering for Agent Efciency


Task set Size Source Used in



Internal coding
150 tasks Internal §3.3
benchmark



63 / 8 / 25 / 220 Public (Patwardhan et al., §3.3, §4.3, §4.4,
GDPval
tasks 2026) §6.2

BEAM (1M-tier 8 conv., 144 Adapted BEAM (Tavakoli

§3.5

subset) questions et al., 2025)



63 / 8 / 25 / 220
GDPval
tasks



Adapted BEAM (Tavakoli
§3.5
et al., 2025)



8 conv., 144
questions



WA60 / WebArena Public (El Hattami et al.,
60 / 210 tasks §3.6, §6.2
Verified 2025; Zhou et al., 2024)

OSWorld 2.1 / diag. Public (Xie et al., 2024; Yuan
108 / 24 tasks §3.6, §6.2
subset et al., 2026)



Eight-group
attention suite



24 tasks (16 bin. +
8 GDPval)



Public (BIRD Team, 2025;
Chowdhury et al., 2024;
Merrill et al., 2026;
Opsahl-Ong et al., 2026;
Patwardhan et al., 2026)



§4.3



Product coordination
59 tasks Internal rubric §4.4
suite

Coordinator–worker
111 tasks 9 suites (App. F.2) §4.4
suite

File-edit / retrieval
93 / internal tasks Internal §6.3
suites

230-task benchmark 230 tasks Curated from public suites §6.5



Table 19 | Summary of evaluation task suites used across Sections 3–6.


Set Tasks Requests Tokens Score (diference)



_Browser use, 210-task set (M3.1-Flash)_
All tasks 210 0.54 [0.51, 0.58] 0.38 [0.34, 0.41] 170 → 166 (−1 _._ 9 [−7 _._ 1, 3.3])
Shared WA60 92 0.57 [0.52, 0.62] 0.41 [0.36, 0.47] 74 → 76 (+2 _._ 2 [−6 _._ 5, 10.9])
templates



92 0.57 [0.52, 0.62] 0.41 [0.36, 0.47] 74 → 76 (+2 _._ 2 [−6 _._ 5, 10.9])



Held-out templates 118 0.53 [0.48, 0.58] 0.35 [0.31, 0.41] 96 → 90 (−5 _._ 1 [−11 _._ 0, 0.8])



_Computer use, OSWorld 2.1 (M4, tasks / runs)_
All tasks 101 (189) 0.57 [0.51, 0.64] 0.51 [0.44, 0.58] 70.8 → 73.7 (+2 _._ 9 [−1 _._ 1, 7.3])
Diagnostic set 24 (45) 0.46 [0.37, 0.56] 0.36 [0.28, 0.47] 77.4 → 81.7 (+4 _._ 2 [−6 _._ 4, 15.8])
Held-out tasks 77 (144) 0.61 [0.53, 0.69] 0.56 [0.47, 0.65] 68.6 → 71.2 (+2 _._ 5 [−1 _._ 5, 7.0])

Table 20 | Optimized-over-reference request and token ratios ( _<_ 1 saves resources) with 95% taskcluster bootstrap intervals on development-overlap versus held-out subsets (202 usage-complete
M3.1-Flash browser-use tasks; 189 complete per-request M4 computer-use runs, distinct from the
175 pairs of Appendix B.5).


goals, inputs, deliverable contracts, and executable/rubric binary items ( _𝑞𝑖_ = [∑︁] _[𝑚]_ _𝑗_ = _[𝑖]_ 1 _[𝑏][𝑖𝑗]_ [/] _[𝑚][𝑖]_ [) locked prior]

to agent execution; evaluator-script faults are separated from agent execution failures. The baseline
snapshot in Table 13 was recorded in MiniMax Code `0.8.0` on the M4 checkpoint (max effort).


49

MiniMax Code: Harness Engineering for Agent Efciency


**D.** **Implementation Details**


_**D.1.**_ _**Tool Search and Skill Catalog (Sections 3.2 and 3.4)**_


_>_
User, project, and plugin MCP tools are deferred together when count 64 or estimated schema
tokens exceed min(27 _,_ 500 _,_ 0 _._ 15 × window) on direct-call turns (0 _._ 15 × window on PTC turns); native
tools stay inline and built-in on-demand tools stay deferred. Both the MCP tool list/catalog and
`<available_skills>` freeze their bytes from the first answered request of each compaction window

until compaction or a model/prefix change rebuilds the window; mid-window tool or skill updates
arrive as cumulative user-message notices that supersede earlier notices within the same window. In
`<available_skills>`, two core guides keep full descriptions, all enabled skills appear by name,

and whole descriptions (≤ 1 _,_ 024 chars) fill a min(2% of window _,_ 5 _,_ 000)-token budget prioritized by
30-day half-life usage score.


_**D.2.**_ _**Eight-Harness Configuration (Section 6.5)**_

All eight harnesses in Table 15 share the same M4 checkpoint, 230-task specification, task timeouts,
frozen verifiers, and scheduler concurrency 250. Context windows were 1M tokens (pi declared 1.5M
client-side); output caps were 128k (unbounded in Codex). Claude Code binds subagents to M4;
DeepSeek Harness, MiniMax Code, Hermes, OpenCode, and Codex inherit the parent M4 model by
default; oh-my-pi routes by role; and pi uses extensions. Configured compaction thresholds were 800k
(DeepSeek Harness), 850k–872k (oh-my-pi), 828.4k (MiniMax Code, Hermes), 872k (OpenCode,

Codex, Claude Code override), and overflow-retry compaction (pi). Candidate tokens sum M4 gateway
uncached input, cache reads, and output across all task attempts per harness (excluding judge and
non-M4 auxiliary models). Score differences Δ _𝑄_ in Section 6.5 report 95% percentile intervals over
10,000 paired task-cluster bootstrap resamples of the 230 tasks; at snapshot capture one trailing task
each in MiniMax Code and pi was still running (229/230 completed; once both finished, full 230-task
scores are 57 _._ 75% and 53 _._ 99%, giving Δ _𝑄_ = −0 _._ 43 pt [−3 _._ 47 _,_ +2 _._ 61] vs. Claude Code).


**E.** **Perception Experiment Details**


_**E.1.**_ _**Frozen-build ablation tables, mechanism indicators, and cross-family rounds**_

Both ablations run all arms from one frozen build on an M4 checkpoint at max effort with PTC
disabled (10,000 task-cluster bootstrap draws, seed 20261112; ratios over all runs including failures).
On WA60 (60 × 2 runs/arm; Table 21), switching from Full/Long to Compact/Long cuts raw tokens
to 0 _._ 730× at identical pass count (98/120), and Compact/Short reaches 0 _._ 597× (100/120 passes).
On the 24-task computer-use diagnostic set (24 × 2 runs/arm; 39 tools in Full and No auto-feedback,
38 without `computer_batch` in No batch; Table 22), removing batching inflates requests by 51 _._ 3%

_._ _._
and raw tokens by 54 6%, while removing post-action semantic diffs inflates requests by 11 6% and

_._
tokens by 15 8%. Table 23 confirms the underlying mechanism shifts: compact browser observations
shrink per-call `inspect` output from 40 _._ 5k to 4 _._ 2k characters (0 _._ 104×) and total `inspect` output
characters to 0 _._ 179× (0 _._ 104× with short instructions), while removing computer-use batching halves
GUI actions per request (0 _._ 527×) and triples explicit `app_state` reads per action (3 _._ 154×).

Table 24 records the WA60 development rounds underlying the M3.1-Flash and M4 browser entries

_._ _._
of Table 14 (aggregate program-to-full token ratios 0 285 and 0 302 in rounds 7 and 8). For the
DeepSeek-V4.1-Flash-1017 column of Table 14, matched 60×2 WA60 runs in MiniMax Code `0.8.0` (all
360 runs completed) passed 100/120 (full single steps), 96/120 (compact single steps; −3 _._ 3 pt, 95%
CI [−9 _._ 2 _,_ 1 _._ 7]; raw-token ratio 0 _._ 694 [0 _._ 596 _,_ 0 _._ 805], request ratio 0 _._ 998, _𝐺_ raw = 1 _._ 38 [1 _._ 17 _,_ 1 _._ 64]),
and 101/120 (compact + programs; +0 _._ 8 pt [−5 _._ 0 _,_ 6 _._ 7]; raw-token ratio 0 _._ 427 [0 _._ 362 _,_ 0 _._ 507], request


50

MiniMax Code: Harness Engineering for Agent Efciency


Observation Instructions _𝑊_ /120 Δ pass rate (pp) Raw-token ratio _𝜂_ raw gain

Full Long 98 reference 1.000 1.000
Compact Long 98 +0 _._ 00 [−5 _._ 00, 5.00] 0.730 [0.644, 0.830] 1.371 [1.179, 1.595]
Full Short 95 −2 _._ 50 [−8 _._ 33, 3.33] 0.815 [0.643, 1.020] 1.189 [0.942, 1.495]
Compact Short 100 +1 _._ 67 [−3 _._ 33, 6.67] 0.597 [0.514, 0.674] 1.710 [1.459, 2.046]

Table 21 | WA60 2 × 2 browser perception factorial on an M4 checkpoint (120 runs/arm, 95% taskbootstrap CIs).


Measure Full No batch No auto-fb No batch / Full No auto-fb / Full



Platform Binary (of 48) /
Partial



27 / 0.789 23 / 0.784 27 / 0.814 −4 [−10, 2] 0 [−4, 4]



_𝑁_
Model requests 8,204 12,410 9,155 1.513 [1.320, 1.738] 1.116 [1.018, 1.235]
Raw tokens (M) 1,455.54 2,249.98 1,685.43 1.546 [1.298, 1.888] 1.158 [1.018, 1.344]

_𝜂_ _𝑊_
raw ( per 10 [9] tok) 18.55 10.22 16.02 0.551 [0.403, 0.726] 0.864 [0.674, 1.098]

Table 22 | 24-task computer-use ablation on an M4 checkpoint (48 runs/arm; binary differences and
resource ratios with 95% CIs).


Browser use, ratio to Full/Long (120 runs/arm) Compact/Long Compact/Short


_𝑁_
Model requests 1.010 [0.941, 1.079] 0.932 [0.854, 1.008]

_𝐿_
Mean input per request [¯] 0.722 [0.671, 0.786] 0.640 [0.592, 0.679]
Total `inspect` output characters 0.179 [0.149, 0.215] 0.104 [0.084, 0.126]
Total browser result characters 0.385 [0.338, 0.438] 0.365 [0.320, 0.414]

Computer use, ratio to Full (19 trace-complete tasks) No batch No auto-feedback

GUI actions per model request 0.527 [0.460, 0.595] 0.998 [0.846, 1.151]
`app_state` reads per GUI action 3.154 [2.519, 4.156] 2.004 [1.459, 2.817]
Explicit images 0.850 [0.743, 0.998] 1.274 [1.067, 1.537]

Table 23 | Mechanism-level indicator ratios with 95% task-cluster bootstrap intervals.


ratio 0 _._ 622, _𝐺_ raw = 2 _._ 37 [1 _._ 94 _,_ 2 _._ 89]).


_**E.2.**_ _**Exact token ledger**_


_𝑈_ _𝑅_ _𝑂_
Table 25 reports exact summed request and token components ( : uncached input, : cache reads, :

_<_ _._
output; cache-write counts are zero; evaluator calls 0 01% excluded) across all scheduled runs of
the WA60 M4 factorial, the WA60 DeepSeek-V4.1-Flash-1017 cross-family evaluation, and the 24-task
M4 desktop ablation.


Round Model Full Compact Program Compact / Full token ratio

5 / 6 M3.1-Flash 47 / 50 51 / 44 50 / 51 0.650 / 0.841
7 M3.1-Flash 50 49 51 0.602
8 M4 49 50 49 0.641

Table 24 | WA60 development rounds (passed tasks out of 60; rounds 7–8 supply the M3.1-Flash and

_𝐺_
M4 browser raw cells in Table 14).


51

MiniMax Code: Harness Engineering for Agent Efciency


_𝑁_ _𝑈_ _𝑅_ _𝑂_
Confguration Uncached Cached Output Raw tokens

Browser Full/Long 3,985 8,658,012 325,216,888 1,141,186 335,016,086
Browser Compact/Long 4,023 4,732,656 238,547,148 1,115,568 244,395,372
Browser Full/Short 3,593 8,903,804 263,106,128 1,015,549 273,025,481
Browser Compact/Short 3,713 4,404,554 194,527,760 944,641 199,876,955



Browser Full
(DeepSeek-V4.1-Flash-1017)

Browser Compact
(DeepSeek-V4.1-Flash-1017)

Browser Program
(DeepSeek-V4.1-Flash-1017)



3,407 8,139,754 239,883,904 981,667 249,005,325

3,401 4,599,140 167,224,820 948,418 172,772,378

2,119 4,861,382 100,472,576 984,478 106,318,436



Computer use Full 8,204 25,435,356 1,425,700,616 4,406,713 1,455,542,685
Computer use No batch 12,410 22,418,518 2,223,464,764 4,096,406 2,249,979,688
Computer use No auto-feedback 9,155 23,375,114 1,657,702,040 4,356,282 1,685,433,436

Table 25 | Exact summed token ledger of the perception experiments on M4 and DeepSeek-V4.1Flash-1017 (including failed/timed-out runs; evaluator calls excluded).


**F.** **Attention Sensitivity, Reference Rates, and Pairing Protocol**


_**F.1.**_ _**Sensitivity grid, reference rates, and record fields (Sections 4.2–4.3)**_

Table 26 evaluates all 10 planned pairwise comparisons from Table 9 across the 45-combination
session-switch sensitivity grid ( _𝜈𝑟_ ∈{200 _,_ 300 _,_ 500} tok/min × _𝜈𝑤_ ∈{20 _,_ 30 _,_ 60} tok/min × ¯ _𝑟_ ∈
{0 _,_ 5 _,_ 15 _,_ 30 _,_ 60} s, i.e., 0–1 min in Eq. (14)). Every core Bunny comparison (G5/G2, G6/G4, G7/G4,
G7/G6) stays strictly below 1 _._ 0 across all 45 settings at both _𝐾_ = 3 and _𝐾_ = 5, with non-reading
overhead equal to 0 _._ 00 min in five of six Bunny cells (3 _._ 60 min on G5 at _𝐾_ = 5) versus 8 _._ 03–16 _._ 83 min
on single-task controls. Tables 27 and 28 document the human-factors literature rates and exact
run-log record fields behind Eq. (14).


_𝐾_ Control → Candidate Example _𝐴_ Session-switch Δ _𝑊_ GDPval _𝐺_ att − 1 Direction
ratio range (45 pts) (of 16) Δ _𝑄_ (%) stable?

3 G2 → G5 (Flash Bunny) 0.352 0.131–0.386 −1 −0 _._ 0129 +164 _._ 2 Yes ( _<_ 1)
3 G4 → G6 (M4 Bunny) 0.803 0.328–0.869 −1 −0 _._ 0767 +15 _._ 7 Yes ( _<_ 1)
3 G4 → G7 (Flash+M4 Bunny) 0.600 0.245–0.649 0 −0 _._ 0191 +66 _._ 7 Yes ( _<_ 1)
3 G6 → G7 (Mixed vs. M4) 0.747 0.747–0.747 +1 +0 _._ 0576 +44 _._ 1 Yes ( _<_ 1)
3 G3 → G8 (M4 Batch) 2.055 0.958–2.191 0 −0 _._ 0314 −51 _._ 3 No (crosses 1)

5 G2 → G5 (Flash Bunny) 0.316 0.137–0.363 −1 −0 _._ 0270 +193 _._ 5 Yes ( _<_ 1)
5 G4 → G6 (M4 Bunny) 0.667 0.350–0.700 −2 −0 _._ 0197 +29 _._ 9 Yes ( _<_ 1)
5 G4 → G7 (Flash+M4 Bunny) 0.509 0.267–0.535 −2 −0 _._ 0293 +70 _._ 3 Yes ( _<_ 1)
5 G6 → G7 (Mixed vs. M4) 0.763 0.763–0.763 0 −0 _._ 0096 +31 _._ 0 Yes ( _<_ 1)
5 G3 → G8 (M4 Batch) 0.364 0.228–0.378 −2 −0 _._ 0081 +137 _._ 8 Yes ( _<_ 1)

Table 26 | Pairwise attention ratios ( _𝐴_ cand/ _𝐴_ ctrl, _<_ 1 favors candidate) and 45-combination sensitivity
ranges at _𝐾_ = 3 and _𝐾_ = 5.


_**F.2.**_ _**Coordinator–worker pairing protocol (Section 4.4)**_


_𝜋_
The 111-task suite spans DeepSWE (25), GDPval (25), DRACO (14), BrowseComp (14), -Bench
(14), Terminal-Bench 2.1 (10), ProgramBench (5), GAIA2 (3), and Async (1) (Datacurve, 2026;

Merrill et al., 2026; Patwardhan et al., 2026; Wei et al., 2025), evaluated for four scheduled rounds


52

MiniMax Code: Harness Engineering for Agent Efciency


Action Term Example A [grid / lit. range] Literature basis



Adult non-fiction silent reading meta-analysis
(238 wpm) (Brysbaert, 2019)



Read result / artifact _𝐴_ read _,𝑖_



300 tok/min [200–500; 175–300
wpm]



Copy-typing 52 wpm across 168,960
Compose instruction _𝐴_ write _,𝑖_ 30 tok/min [20–60; 15–35 wpm] users (Dhakal et al., 2018); composition at
half keying rate



_𝐴_ 5 s (1/12 min) [0–60 s; lit.
Session-return switch recap 3.8 s–5 min]



Lab resumption lag (Altmann and Trafton,
2004) to IDE task resumption (Parnin and
Rugaber, 2011)



Table 27 | Literature reference rates underlying Example A and the 45-point sensitivity grid.


Term What is counted Source log / grader



_𝐴_ read _,𝑖,_ _𝐴_ write _,𝑖_



First-exposure shown text + 4-file
quota (hash-deduplicated); follow-up
user messages after initial prompt



User-facing thread and observer logs,
`tiktoken` `0.12.0` ( `o200k_base` )



_𝐴_ Session-return switches × ¯ _𝑟_ across
recap 45-point grid ( _𝑂_ [rec] = 0 in Bunny/batch) Simulated-user observation log



_𝑊,_ _𝑄,_ _𝜏_ raw



Binary passes (of 16); deterministic
GDPval mean (8 tasks); unit-weight
solver tokens over all 24 tasks



Native graders, Python GDPval scorer, and
provider usage logs (0 missing calls)



Table 28 | Run-record fields mapped to each term in the eight-group attention evaluation.


per task in MiniMax Code `0.8.0` on an M4 checkpoint, M3.1-Flash, and DeepSeek-V4.1-Flash-1017
with equal task weights (execution failures scored zero, platform faults excluded: 434–442 valid
task-rounds of 444 per arm; complete-usage resource means exclude simulated-user and grader calls).
Single-turn Bunny runs project coordinator `send_to_user` deliveries to the benchmark grader,
except that the reversed-role comparison and the DeepSeek + DeepSeek pairing retain original runs.
The latter has not received the BrowseComp delivery-extraction rerun, so its reported _𝑄_ = 0 _._ 6582
is not fully harmonized with the other plotted pairings; no offline substring-matching projection or
estimated bias adjustment is applied. Behavioral rubric extraction ignores projection markers. The

_._
behavioral rubric study uses the 69-evaluation cross-provider worker cohort (73 9 on M4 Medium +

_._
DeepSeek-V4.1-Flash-1017 High, versus 73 2 on the 68-evaluation three-coordinator intersection of
Figure 21) and the 69-evaluation first-party M3.1-Flash cohort, whose 65-evaluation joint intersection
agrees within 1.3 points across all arms (the reversed-role arm used a separate M4 judge endpoint).


53

