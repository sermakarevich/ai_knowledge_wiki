# **MiniMax Code: Harness Engineering for Agent** **Efficiency**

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
