# **4 Experiments**

### **4 Experiments**


**4.1** **Experimental Setup**


**Models, benchmarks, and protocol.** We evaluate GPT-6-astra and Claude Opus 5.5 across five
cross-domain benchmarks, plus Gemini 4 Carbon on Terminal-Bench 4 (11 model–benchmark
settings, all at `high` reasoning effort): Terminal-Bench 4 (63 systems/security tasks [15]), TerminalBench Science (70 scientific computing tasks [16]), Agents’ Last Exam (ALE; 105 research/engineering tasks [17]), OSWorld 2.1 (108 Ubuntu GUI tasks [18]), and AutomationBench (600
enterprise workflow tasks [19]). Across all 11 settings, we compare Freehand against each
model’s first-party harness (Codex; Claude Code; Gemini CLI), plus OpenCode, Pi, and DeepSeek
Harness across all 10 GPT-6-astra and Claude Opus 5.5 settings, and the minimal bash-only
evaluation baseline mini-swe-agent ( `v2.4.6` ) on Terminal-Bench 4. All harnesses are pinned
to their latest default versions at evaluation time and run in identical containers and official
verifiers (Appendix C; Freehand uses the identical prompt and interface across all models and
benchmarks), spanning 191 evaluation rounds (2–5 independent rounds per benchmark depending
on task count; cross-round score SD for Freehand is 0.2–4.0 pp, with complete per-round means
_±_ SD in Appendix D, Table 6). We report official score (%), execution cost at unified list prices
(Appendix C), and unified net per-task runtime normalized across host hardware, concurrency,

and API speed drift (with full normalization methodology and an independent controlled 5-way
lockstep validation in Appendix H).


**4.2** **Main Results**


Across all 11 model–benchmark settings (Table 2), Freehand achieves both the highest official
score and the lowest per-task cost of any evaluated harness—strictly outperforming every baseline
in score and cost across all 11 settings—while also achieving the fastest average runtime. Averaged
over the ten GPT-6-astra and Claude Opus 5.5 settings (Figure 3), Freehand scores 63.2%
against 58.4% for first-party harnesses, 59.3% for Pi, 57.4% for DeepSeek Harness, and 56.8% for
OpenCode, at $3.41 per task (vs. $6.48, $4.59, $13.31, and $5.06) and 31.7 min normalized net
runtime per task (vs. 32.0 min for OpenCode, 33.0 min for first-party harnesses, 35.2 min for
DeepSeek Harness, and 36.5 min for Pi; independently corroborated by a controlled same-machine,
same-API 5-way lockstep rerun in Appendix H). Relative to first-party harnesses co-designed for
their own flagship models (Codex, Claude Code, and Gemini CLI), Freehand improves accuracy
by +5.1 pp on average (up to +7.9 pp on OSWorld 2.1 Astra, +7.6 pp on Terminal-Bench 4
Carbon, and +7.0 pp on Terminal-Bench 4 Opus) while cutting mean per-task cost by 45% ($3.89
vs. $7.14; _−_ 30% to _−_ 71% per setting; 47% across the ten Astra and Opus settings)—all with
zero model- or domain-specific tuning, even beating GUI-equipped first-party and open-source
stacks on OSWorld 2.1 on both Astra (76.2%, $4.51, 12.0 min) and Opus (80.1%, $2.09, 15.5 min)
at less than half the first-party cost (29%–47%) and roughly half the runtime. Freehand also
strictly dominates every evaluated third-party harness (OpenCode, Pi, DeepSeek Harness, and
mini-swe-agent) in both score and cost across every setting: on Terminal-Bench 4, removing Pi’s


6

40


30


20


10



**Runtime (min)** ↓ lower is better





**Score (%)** ↑ higher is better



|63.2<br>59.3<br>58.4<br>57.4<br>56.8|63.2<br>59.3|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||


Firstparty





**Cost per task ($)** ↓ lower is better





Open
Code





12


8


4



Pi DeepSeek

Harness







0

|36.5 35.2|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0||**31.7**|**31.7**|**31.7**|**31.7**|**31.7**|
|33.0<br>32.0|||||||||||
||||||||||||
||||||||||||
||||||||||||


First- Open- Pi DeepSeek **Freehand**


|$13.31|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59||~~**$3.41**~~|~~**$3.41**~~|~~**$3.41**~~|
|$6.48<br>$5.06<br>$4.59|||||||||||
|$6.48<br>$5.06<br>$4.59|||||||||||
||||||||||||



Firstparty



**Freehand**



0

First- Open- Pi DeepSeek **Freehand**



Firstparty



Open
Code



Pi DeepSeek



Harness



Open
Code



Pi DeepSeek



Harness



**Figure 3** Average performance across the ten GPT-6-astra and Claude Opus 5.5 settings. Mean score,
per-task cost, and normalized net runtime of each harness across five benchmarks and two models (persetting results in Table 2; runtime normalization and controlled validation in Appendix H; the score axis
starts at 50).


remaining file-tool rules and threshold compaction yields +6.0 pp (Astra) and +4.8 pp (Opus)
at 18–35% lower cost (26% lower mean cost than Pi across all 10 settings: $3.41 vs. $4.59); it
surpasses DeepSeek Harness across all 10 settings by +2.4 to +11.0 pp (+5.8 pp on average) at
18–86% lower cost (74% lower mean cost: $3.41 vs. $13.31, e.g., +11.0 pp at $8.54 vs. $59.71 on
Terminal-Bench Science Astra and +9.4 pp at $4.51 vs. $20.88 on OSWorld 2.1 Astra); and it beats
bash-only mini-swe-agent by +3.5 pp at 23% lower cost ($3.34 vs. $4.33; Appendix I). Task-level
paired permutation tests and two-level cluster bootstraps confirm that Freehand’s aggregate
score gains and cost reductions against first-party and open-source harnesses are all statistically
significant ( _p <_ 0 _._ 001; complete statistical methodology, per-setting tests, and ablation/interaction
analyses appear in Appendix G). Why does removing these external presets simultaneously raise
capability and cut execution cost nearly in half? Section 5 dissects both mechanisms.
