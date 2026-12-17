# **From** **crutch** **to** **cage** **as** **model**

**From** **crutch** **to** **cage** **as** **model** **capability** **grows.** Our central hypothesis predicts that the
net effect of the same external presets flips from positive to negative as the underlying model
strengthens. To test this directly, we evaluate lower-tier and frontier models paired with their
first-party harnesses on Terminal-Bench 4 (5 rounds each; Figure 5, Table 8). Across all three
lower-tier models from distinct families, first-party harnesses clearly help: Codex leads Freehand
by 5.7 pp on GPT-6 Sol (34.9% vs. 29.2%), Claude Code leads by 6.7 pp on Claude Sonnet 5.5
(41.6% vs. 34.9%), and DeepSeek Harness leads by 5.1 pp on DeepSeek V4.1 Flash (28.9% vs.

23.8%). On frontier models, the outcome flips completely: within the same GPT-6 and Claude
families, Freehand leads by 2.5 pp on GPT-6-astra (57.1% vs. 54.6%) and 7.0 pp on Claude
Opus 5.5 (61.9% vs. 54.9%), while also leading Gemini CLI by 7.6 pp on Gemini 4 Carbon (57.1%
vs. 49.5%) and holding across all 11 frontier settings (+5.1 pp mean). Notably, the exact same
DeepSeek Harness ( `0.2.2rc2` ) that aids DeepSeek V4.1 Flash by +5.1 pp trails Freehand by
6.0 pp on GPT-6-astra and 4.4 pp on Claude Opus 5.5 (5.8 pp mean across all 10 frontier settings),
confirming that the reversal reflects model capability rather than weak harness implementation.
Harnesses designed for earlier or weaker models still serve as a useful crutch, whereas for today’s
frontier intelligence those same designs become constraints and warrant reconsideration (full
lower-tier metrics appear in Appendix E; formal capability-by-harness interaction tests confirming
the reversal appear in Appendix G).

**5.3** **Trajectory-Level Behavioral Dynamics**

Request-level logs reveal three behavioral shifts explaining both higher scores and lower cost:
(1) Task-adapted programmatic execution: Given direct `bash` access, frontier models build custom

probes, parsers, and verification pipelines matched to each problem’s granularity—for example, on
ALE (Astra), 85.1% of Freehand calls execute multi-stage pipelines or bespoke Python scripts vs.
51.5% in Codex. (2) Elimination of polling and reminder loops: Codex averages 11.6 `write_stdin`
PTY polls per task on ALE vs. 0 in Freehand, while Claude Code injects 38–199 runtime
reminders per task across benchmarks, roughly doubling model turns at matched command
counts. (3) Horizon-adaptive memory curation: Context editing rises smoothly from 0.2–2.2% on
AutomationBench to 58.6–64.3% on TB-Science, and reaches 77.8–91.7% on GUI OSWorld 2.1
where models also insert and prune cropped screenshots directly via `transcript.json` (Figure 6a).
On matched-pass `microarch-modeling` (Figure 6b), GPT-6-astra trims bulky simulator outputs

10

**(a) Context self-management across benchmarks**

|GPT-6-astra<br>Claude Opus 5.5|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|×28|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|92%<br>78%<br>×30|92%<br>78%<br>×30|92%<br>78%<br>×30|92%<br>78%<br>×30|
|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|92%<br>78%<br>×30||||
|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|||||
|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task|64%<br>×7.8<br>59%<br>×13.9<br>×N: mean edits per edited task||||||||
|40%<br>×2.4<br>~~×1.3~~|40%<br>×2.4<br>~~×1.3~~|40%<br>×2.4<br>~~×1.3~~|40%<br>×2.4<br>~~×1.3~~|40%<br>×2.4<br>~~×1.3~~|40%<br>×2.4<br>~~×1.3~~||||||||
|24%<br>×2.3|24%<br>×2.3|24%<br>×2.3||29%<br>|29%<br>||||||||
|24%<br>×2.3|24%<br>×2.3|24%<br>×2.3|||||||||||
|0.2%<br>×1.0<br>2.2%<br>×1.0||7%<br>~~×7.0~~|||||||||||
|0.2%<br>×1.0<br>2.2%<br>×1.0|||||||||||||

|b) Active context on microarch-modeling|Col2|
|---|---|
|~~**241.6K**~~<br>|~~**241.6K**~~<br>|
|~~Codex · 114 turns · $25.13~~<br>Freehand · 104 turns · $9.32<br>context edit (6)|~~Codex · 114 turns · $25.13~~<br>Freehand · 104 turns · $9.32<br>context edit (6)|
|||
|||
|**peak 48.7K**|**peak 48.7K**|
|||

0 20 40 60 80 100 120
Model turn

100

80

60

40

20

250

200

150

100

50

0

0
AutoBench ALE TB 4 TB-Sci OSWorld

~13 turns ~20 turns ~42 turns multi-hour GUI+img

**Figure 6** Cross-benchmark context self-management distribution and per-turn memory trajectories. (a)
Share of Freehand tasks invoking `transcript.json` editing (bars), scaling monotonically with task
horizon across text/CLI benchmarks without prompt rules on when to prune, and reaching 78–92% on GUI
OSWorld 2.1 where models also insert and prune screenshots directly via `transcript.json` ( _×N_ : mean
edits per edited task). (b) Paired context trajectories on TB-Science `microarch-modeling` (GPT-6-astra),
contrasting Codex’s monotonic context growth (241.6K) against Freehand’s six subtask-boundary resets
(48.7K peak).

and checkpoints surrogate-model progress to disk across six sawtooth resets, capping peak context
5.0 _×_ lower (48.7K, resetting down to 6.9K) and finishing in 104 turns at $9.32 vs. Codex’s
uncompacted climb to 241.6K across 114 turns at $25.13 ( _−_ 63% cost).

**5.4** **Qualitative Case Studies**

Comparing paired trajectories across all 191 evaluation rounds shows concretely how specialized
tools, fixed timeouts, and heavy harness prompts constrain frontier models (Figure 7; extended
statistics in Appendix F):

**1.** **Specialized** **tools** **anchor** **the** **model** **within** **restricted** **action** **and** **observation** **spaces**
**(OSWorld 2.1 & ALE).** Even when the container or VM grants full terminal access, fine-grained
tools pull the model into inefficient interaction spaces. On OSWorld 2.1, 20+ desktop tools draw
Codex into hundreds of screenshot-and-click turns (202 turns and $19.53 for 0.00 on Task 029; 545
turns and $72.68 on Task 038), whereas Freehand—holding only `bash` —writes scripts paired
with cropped visual checks by base64-encoding cropped screenshots into `transcript.json` (0.96
in 25 turns/$2.00, and 1.00 in 36 turns/$1.52); even on pure GUI railway booking (Task 065),
Freehand scripts batched `pyautogui` inputs with local verification to pass on both Astra ($9.95
vs. Codex’s $57.45 failure) and Opus ($3.62 vs. Claude Code’s 931 turns/$34.55). File reading
shows the same effect: on ALE `sec_10k_financial_parsing`, OpenCode directs the model to
prefer its dedicated `read` tool, yet such pre-packaged wrappers can only load an entire PDF
directly into the conversation rather than filtering outside context as on the command line—a
single Turn-3 call loads a full 78-page filing into context, forcing dozens of subsequent calls to
carry and repeatedly pay for that massive token payload (44 calls totaling 9.09M input tokens,
$13.09). Freehand instead batch-converts filings on disk via `pdftotext` and pipes only target
statement snippets into context via `grep` / `sed`, matching accuracy in 27 calls, 1.16M tokens, and
$2.66 with zero context edits (0.915 vs. 0.914).

**2. Returning control, not mere simplicity (Terminal-Bench 4 & Science).** `mini-swe-agent`
likewise exposes only `bash` yet scores lower and costs 30% more per task because it withholds control
from the model: its hardcoded 30 s timeout interrupts 60% (38/63) of Terminal-Bench 4 tasks,
forcing backgrounding and repetitive log polling. On `ctr-optimization` (Figure 7c), Freehand

11

**(a)** **Constrained action tools vs. model-authored automation** `OSWorld 2.1 · Task 065`

**…**

click

50.7M tokens

![](../images/source-p12-1.png)

**Codex**

20+ GUI tools

capture

view

key

capture

view

click

capture

view

9 tool calls for 3 actions: acting, capturing the screen and viewing it each take a call (430 in total)

2.86M tokens

failed

booked

task: book 2 rail tickets

316 GUI actions in 139 calls (up to 14 per call); the same script also prunes the model's own context

**(b)** **Predefined tool actions vs. selective querying** `ALE · sec_10k_financial_parsing`

**OpenCode**

**78-page PDF**

**the entire PDF**

**+138K tokens**

**read tool**

returns the whole file

![](../images/source-p12-2.png)

model call
**1** **3** same final score (0.914 vs 0.915) **27** **44**

**matching lines only**

**260K**

**157K**

**73K**

**0**

**(c)** **Static harness limits vs. model-controlled pacing** `Terminal-Bench 4 · ctr-optimization`

**mini-swe-agent**

**long wait**
for campaign data

![](../images/source-p12-3.png)

fixed limit

**$2.28**
0.72M tokens
42 calls

**false refusal**
10 / 10 runs

60.32M tokens
403 calls

**(d)** **Heavy first-party prompt: false refusal of a benign task** `ALE · zdock_hiv_dimer_interface_scoring_v1`

![](../images/source-p12-4.png)

**Codex prompt**

3,000+ words

**no biosecurity clause**

**10 poses ranked** **completed**

**Figure** **7** Trajectory case studies of three harness-preset bottlenecks. (a, b) Specialized tools: Codex
spends a separate tool call on every action, screen capture, and image view, whereas Freehand batches
them into model-written scripts that also prune stale screenshots; OpenCode’s `read` tool loads an entire
PDF that every later call re-sends, whereas Freehand greps the converted text. (c) Fixed limits: a
hardcoded 30 s timeout forces `mini-swe-agent` into 334 polling steps, whereas Freehand sets its own
timeouts. (d) Heavy prompts: swapping in Codex’s prompt alone triggers false refusals of a benign task.
Panels (a–c) show single runs; coin stacks are to scale within each pair.

sets workload-matched `timeout_s` values and waits up to 24 min in a single call, finishing the round
in 42 calls for $2.47, whereas `mini-swe-agent` polls 334 times across 403 calls for $71.45 (5-round
means: $4.27 vs. $42.60, 10 _×_ ); its preset six-step template also triggers premature exit or post-fix
regressions on `kv-live-surgery` (2/5 vs. Freehand 5/5). Mainstream harnesses suffer similarly:
Codex’s early-returning interactive terminal drives `ctr-optimization` to a 5-round mean of $59.49
(14 _×_ Freehand); in a representative run of TB-Science `ambient-rna-correction`, Codex fires

104 `write_stdin` polls costing $9.13 while Claude Code’s 120 s cutoff and 127 budget reminders
burn 298 turns and $8.83—both scoring 0.00 (3-round mean $7.99 and $12.16, each passing
only 1/3), whereas Freehand runs likelihood fits synchronously and passes 3/3 on both models
(3-round mean $4.82 and $8.06).

**3.** **Heavy** **harness** **prompts** **induce** **false** **refusals** **on** **benign** **tasks** **and** **over-reliance** **on**
**the** **user** **(ALE).** On the benign structural-biology task `zdock` (scoring protein-dimer docking

12
