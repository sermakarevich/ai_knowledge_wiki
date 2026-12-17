# **5 Ablations and Mechanism Analysis**

### **5 Ablations and Mechanism Analysis**

**5.1** **Sources of Cost Reduction**

Beyond improving task success rates across every benchmark, removing external priors and preset
abstractions cuts mean per-task execution cost by 45% (30%–71% across settings; Table 2).
Request-level token accounting (Tables 1 and 6) traces these savings directly to returning control
across A1–A3:

1. Task-driven progression without prescribed procedural overhead (A1). Freed from mandated
workflow stages, uniform operational rituals, and recurring runtime reminders, models no
longer spend turns satisfying external procedures; instead, they pace and organize their work
around the structure and difficulty of each task, converging on solutions in fewer, higher-density
turns.

2. Replacing fragmented tool calls with direct command and script execution (A2). Replacing
dozens of built-in tools and MCP schemas with `bash` first eliminates the _∼_ 5.2K–15.1K-token
static prefix carried on every turn ( _∼_ 0.35K in Freehand, _−_ 93% to _−_ 98%; Table 1). More
importantly, a general execution primitive returns the choice of interaction mode and abstraction
granularity to the model: by drawing directly on the underlying system ecosystem and writing
code or custom tools on demand, the model can tackle each problem at its natural level of
abstraction, cutting out the circuitous exploration and multi-turn trial-and-error imposed by
restricted tool spaces. Across all 11 settings, cumulative input tokens fall by 44%–91% relative
to first-party harnesses (Table 6): from 12.51M to 1.12M on OSWorld 2.1 Astra ( _−_ 91%; 8.73M
_→_ 2.51M, _−_ 71% on Opus), from 2.70M to 0.59M on ALE Astra ( _−_ 78%; 1.97M _→_ 0.94M,

_−_ 52% on Opus), and from 3.32M to 0.99M on TB4 Astra ( _−_ 70%; 8.63M _→_ 4.59M, _−_ 47% on

7

**Table 2** Main evaluation across five benchmarks and three frontier model families ( **`high`** reasoning effort).
Mean official score (%), per-task cost ($), and normalized net agent runtime (minutes; Appendix H) across
evaluation rounds (per-round means _±_ SD in Table 6).

Benchmark Model Harness Score (%) _↑_ Cost ($) _↓_ Time (min) _↓_

Terminal-Bench 4 GPT-6-astra Codex 54.6 6.13 19.0
( _63_ _tasks,_ _5_ _rounds_ ) OpenCode 54.3 5.33 21.2
mini-swe-agent 53.7 4.33 19.2
Pi 51.1 4.06 19.6
DeepSeek Harness 51.1 16.91 33.2

**Freehand** (Ours) 57.1 3.34 18.7

Claude Opus 5.5 Claude Code 54.9 4.91 43.7
OpenCode 48.9 4.38 43.2
Pi 57.1 5.23 47.2
DeepSeek Harness 57.5 4.10 35.3

**Freehand** (Ours) 61.9 3.38 39.4

Gemini 4 Carbon Gemini CLI 49.5 13.72 108.1

**Freehand** (Ours) 57.1 8.76 107.9

Terminal-Bench Science GPT-6-astra Codex 58.1 12.99 35.3
( _70_ _tasks,_ _3_ _rounds_ ) OpenCode 61.0 9.96 47.7
Pi 62.9 9.31 47.3
DeepSeek Harness 52.9 59.71 68.2

**Freehand** (Ours) 63.8 8.54 58.8

Claude Opus 5.5 Claude Code 54.3 12.86 132.9
OpenCode 39.5 9.45 115.4
Pi 47.1 11.02 163.9
DeepSeek Harness 49.5 12.23 110.4

**Freehand** (Ours) 55.2 8.16 129.7

Agents’ Last Exam GPT-6-astra Codex 63.6 4.64 13.4
( _105_ _tasks,_ _3_ _rounds_ ) OpenCode 63.6 3.73 17.9
Pi 66.5 2.76 14.8
DeepSeek Harness 60.3 8.23 17.7

**Freehand** (Ours) 67.5 2.06 14.4

Claude Opus 5.5 Claude Code 62.2 2.29 31.2
OpenCode 63.7 1.61 28.0
Pi 62.1 1.46 27.1
DeepSeek Harness 63.9 2.26 28.5

**Freehand** (Ours) 66.5 1.20 25.7

OSWorld 2.1 GPT-6-astra Codex 68.3 15.33 23.2
( _108_ _tasks,_ _3_ _rounds_ ) OpenCode 70.9 12.34 25.3
Pi 72.0 8.48 20.1
DeepSeek Harness 66.8 20.88 27.4

**Freehand** (Ours) 76.2 4.51 12.0

Claude Opus 5.5 Claude Code 74.9 4.47 28.2
OpenCode 70.9 2.72 17.2
Pi 72.9 2.77 21.7
DeepSeek Harness 77.7 7.42 26.0

**Freehand** (Ours) 80.1 2.09 15.5

AutomationBench GPT-6-astra Codex 44.8 0.89 2.2
( _600_ _tasks,_ _2_ _rounds_ ) OpenCode 44.5 0.90 2.6
Pi 47.8 0.64 2.0
DeepSeek Harness 43.8 1.08 3.6

**Freehand** (Ours) 49.5 0.61 2.0

Claude Opus 5.5 Claude Code 47.9 0.27 1.0
OpenCode 51.0 0.22 1.1
Pi 53.3 0.20 0.9
DeepSeek Harness 50.8 0.24 1.3

**Freehand** (Ours) 54.4 0.19 0.9

8

|Fr<br>67.|eehand<br>5% · $2.06|Col3|Col4|
|---|---|---|---|
||~~Freeha~~<br>67.7% ·|~~d (w/o Self-Manag~~<br>  $2.43 (+18%)|~~  ment)~~|
|||63.6% ·|Codex<br>  $4.64 (+125%)|
||+C<br>63|odex Prompt+Tools<br>.7% · $3.44 (+67%)||
|||||

|Col1|Freehand<br>57.1% · $3.34|Col3|Col4|Col5|
|---|---|---|---|---|
||<br>Freeh<br>56.8%|and (w/o Self-Man<br> · $3.52 (+5%)<br>|agement)<br>||
|||~~+~~<br>5|~~Codex Prompt+T~~<br>4.6% · $5.07 (+52<br>|~~ ols~~<br>   %)<br>|
||mini-sw<br>53.7% · $4.33|e-agent<br>   (+30%)|~~C~~<br>54.6% · $6.13 (+|~~dex~~<br>   84%)|
||||||

$3 $4 $5 $6
Cost per task ($)

68

66

64

62

**(a) Agents' Last Exam (GPT-6-astra, 3 rounds)**

$2 $3 $4 $5
Cost per task ($)

58

56

54

52

**(b) Terminal-Bench 4 (GPT-6-astra, 5 rounds)**

**Figure 4** Controlled factor ablations inside the **Freehand** loop on Agents’ Last Exam and TerminalBench 4 (GPT-6-astra). Across (a) Agents’ Last Exam (3 rounds) and (b) Terminal-Bench 4 (5 rounds,
alongside `mini-swe-agent` and native Codex), removing context self-management raises per-task cost at
unchanged accuracy, whereas restoring Codex’s prompt and specialized tools lowers accuracy while sharply
inflating cost.

Opus; 6.94M _→_ 3.89M, _−_ 44% on Gemini 4 Carbon).

3. Horizon-selective working-memory curation (A3). On short workflows (AutomationBench,
_∼_ 14 turns), context stays small and models leave history untouched on 97.8–99.8% of tasks—
incurring near-zero management overhead while cutting tokens by 51–67% via leaner turns; on
multi-hour TB-Science (Opus), active context self-management compresses cumulative input
from 21.09M to 8.92M tokens ( _−_ 58%), far outweighing partial cache rebuilds.

**5.2** **Controlled Ablations and Scale Comparison**

To rule out confounding runner differences, we ablate individual intervention axes inside the
same Freehand loop on Agents’ Last Exam (3 rounds) and Terminal-Bench 4 (5 rounds) with
GPT-6-astra (Figure 4, Appendix E):

- Removing context self-management ( **Freehand** (w/o Self-Management)). Replacing modelside context self-management with 90% threshold auto-compaction leaves accuracy statistically
unchanged on both ALE (67.7% _±_ 1.0 vs. 67.5% _±_ 0.4) and Terminal-Bench 4 (56.8% _±_ 2.1
vs. 57.1% _±_ 3.0), while raising per-task cost by 18% ($2.43 vs. $2.06; cumulative input +56%,
0.92M vs. 0.59M tokens) and 5% ($3.52 vs. $3.34; cumulative input +41%, 1.40M vs. 0.99M
tokens), respectively. Together with short-horizon AutomationBench ( _N_ = 600, 2 rounds,
where Freehand gains +4.7 and +6.5 pp and cuts cost by 30%–31% despite zero context
edits on 97.8–99.8% of tasks), this confirms that both capability gains and the bulk of cost
savings stem from strategy and execution freedom, while context self-management further
reduces cost on long-horizon tasks.

- Restoring first-party prompt and tools ( **Freehand** (+Codex Prompt+Tools)). Keeping
Freehand’s loop and context self-management intact while reintroducing Codex’s system
prompt and specialized toolset drops accuracy on both benchmarks while sharply inflating
cost: on ALE, accuracy falls by 3.8 pp from 67.5% to 63.7% at +67% cost ($2.06 _→_ $3.44;
input tokens 0.59M _→_ 1.46M); on Terminal-Bench 4, accuracy falls by 2.5 pp from 57.1% to
54.6% at +52% cost ($3.34 _→_ $5.07; input tokens 0.99M _→_ 2.11M). Prescriptive prompts and
specialized tools are the primary driver of both score loss and cost inflation.

- Prescriptive template and fixed-timeout bash ( **`mini-swe-agent`** ). On Terminal-Bench 4,
despite also exposing only `bash`, mini-swe-agent trails Freehand by 3.5 pp (53.7% vs. 57.1%)

9

at 30% higher cost ($4.33 vs. $3.34) with nearly double the cross-round SD ( _±_ 5.5 vs. _±_ 3.0),
isolating the penalty of its six-step SWE checklist and hardcoded 30 s command timeout.

First-party harness Freehand

80

60

40

20

0

|Lower-tier models · crutch (harness helps)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Frontier models · cage (harness hurts)|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||||||||||
|||||||||||~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|
|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|49.5|49.5|||||||||
|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|49.5||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||~~**34.9**~~|~~**34.9**~~|||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|||||||||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||||||||||||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||||||||||||||||||||
|||||||||||||||||||||

DeepSeek V4.1

Flash

_(DeepSeek Harness)_

GPT-6
astra

_(Codex)_

Claude
Opus 5.5

_(Claude Code)_

Gemini 4

Carbon

_(Gemini CLI)_

Claude
Sonnet 5.5

_(Claude Code)_

GPT-6

Sol

_(Codex)_

stronger model capability (each paired with its first-party harness; Δ = Freehand − first-party)

**Figure** **5** From crutch to cage on Terminal-Bench 4. Across three lower-tier models (left), each firstparty harness outscores Freehand by 5.1–6.7 pp; across three frontier models (right), the order reverses
completely (5-round means).
