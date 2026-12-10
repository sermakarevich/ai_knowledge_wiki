# in Claude Code or Codex at

in Claude Code or Codex at max effort, matching our setting (Terminal-Bench team, 2026c; Terminal-Bench-Science team, 2026b); for
TB2, published values in Claude Code. Bold: our pair in the harness of the published value. _[a]_ Also the top TB4 entry. _[b]_ GPT-6 Astra in
Codex. _[c]_ Terminal-Bench team, May 2026 (Terminal-Bench team, 2026a). _[d]_ Terminal-Bench paper, January 2026 (Merrill et al., 2026). _[e]_ A
repair system with Claude Sonnet 4 and multiple runs per task, June 2025 (SWE-bench team, 2026). Square brackets: Claude Code with
Sol and Luna when passing runs in which subagents fetched benchmark material count as failed (Appendix B.1.2).

**Model** **Published** **Claude Code** **Codex** **Pi**

_TB4:_ _leaderboard 66 tasks × 5 runs; ours 63 × 1_
Claude Opus 5.5 _[a]_ 64.8 (Claude Code) **57.1** 60.3 57.1
Claude Fable 5 44.5 (Claude Code) **28.6** 42.9 33.3
GPT-5.6 Sol 37.3 (Codex) 31.7 **38.1** 41.3
Claude Opus 4.8 23.6 (Claude Code) **20.6** 28.6 11.1
GPT-5.6 Luna 17.3 (Codex) 12.7 **9.5** 7.9

_TB-Science:_ _leaderboard 70 tasks × 3 runs; ours 70 × 1_
Top entry _[b]_ 68.1 (Codex)               -               -               Claude Opus 5.5 63.3 (Claude Code) **64.3** 60.0 54.3
GPT-5.6 Sol 22.4 (Codex) 30.0 [21.4] **17.1** 20.0
Claude Fable 5 21.4 (Claude Code) **14.3** 21.4 25.7
Claude Opus 4.8 10.5 (Claude Code) **5.7** 7.1 10.0
Kimi K3 7.1 (Claude Code) **8.6** 8.6 5.7
GPT-5.6 Luna 3.3 (Codex) 4.3 [2.9] **4.3** 4.3

_TB2:_ _published on all 89 tasks; ours on 30 tasks × 3 runs_
Claude Sonnet 4.6 _[c]_ 51.9 (Claude Code) **62.2** 63.3 65.6
Claude Haiku 4.5 _[d]_ 27.5 (Claude Code) **41.1** 37.8 47.8

_SWE-bench Lite:_ _leaderboard 300 tasks; ours 30 tasks × 3 runs_
Top entry _[e]_ 60.3 52.2–97.8 (all 24 pairs)

and Lowfat variants (Appendix B.3.6). Neither the four
sets ( _−_ 13%, 95% interval _−_ 42% to +16%, _p_ = 0 _._ 86) nor
the three harnesses with the same two models and tasks
(17%, _p_ = 0 _._ 21) show task-by-task differences beyond
noise.

**Task-level** **failure** **modes.** On TB2, the task
pypi-server accounts for 7 of the 8 cases in
which one harness passes all three runs and another passes

none, and it is the only task whose individual test survives
Benjamini–Hochberg (Benjamini & Hochberg, 1995)
correction at the 5% level across the 30 tasks. Pi is the
passing harness in 5 of these 8 cases and never the failing
one, whereas on SWE-bench Lite it is the failing harness in
5 of 6. Using LLM-assisted inspection, we examine two to
three runs per failing pair on these tasks, as well as all 72
pypi-server runs:

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

(a) Task-by-task differences, above noise (b) Runs passed (of 3) 0 1 2 3 3 vs. 0, same model

TB2 SWE-bench Lite

_Three harnesses,_
_same model_

SWE-bench Lite

8 models

TB2
8 models

TB2
GPT-5.6 Sol and Luna

_Four sets of_
_Codex runs_

TB2
GPT-5.6 Sol and Luna

code-from
image

scikit-learn
13241

configuregit-webserver

+29%

**+16%**

+17%

−13%

Claude Fable 5

Claude Opus 5.5

Claude Opus 4.8

Claude Sonnet 4.6

Claude Haiku 4.5

GPT-5.6 Sol

GPT-5.6 Luna

Kimi K3

pypiserver

|Col1|Col2|noise|Col4|
|---|---|---|---|
|||||
|||||
|||||

|3|3|3|
|---|---|---|
|3|3|3|
|0|3|3|
|3|3|3|
|3|0|3|
|0|0|3|
|2|0|3|
|2|3|3|

|3|3|3|
|---|---|---|
|3|3|3|
|3|3|3|
|3|1|3|
|2|3|3|
|3|3|3|
|3|2|3|
|3|2|3|

|0|0|0|
|---|---|---|
|0|0|0|
|0|3|1|
|3|2|3|
|0|0|1|
|0|0|0|
|0|0|0|
|1|1|3|

|3|3|3|
|---|---|---|
|3|3|3|
|3|3|3|
|3|3|3|
|1|3|0|
|3|0|0|
|0|0|0|
|3|3|3|

−50 0 +50 +100
Excess over run-to-run noise (%)

_Figure 10._ Task-level success differences across harnesses. Harnesses running the same model differ task by task more than run-to-run

noise allows on TB2. (a) Excess of the task-by-task differences over run-to-run noise, pooled over models, with 95% task-bootstrap
intervals. (b) Runs passed (of three) per model and harness on the four tasks discussed in the text; a box marks a model for which one
harness passed all three runs and another passed none.

- **pypi-server** **(background-process** **lifecycle).**
The agent must leave a package server running for the
verifier, and all 17 failures end with pip unable to reach
it. How the agent starts the server separates passes
from failures in all 72 runs. Claude Code’s 8 failures
start it with Claude Code’s background-task option,
which Claude Code stops when the agent finishes,
while Codex’s 9 failures leave it inside a command
session that Codex terminates on exit. Every passing
run starts the server detached from the agent’s session
(for example, with nohup), and all 24 Pi runs pass.

- **code-from-image (format translation).** On TB2,
Codex reached Fable 5, Opus 4.8, Sonnet 4.6, and
Kimi K3 through our translation to the gateway’s Chat
Completions format, which kept only the text of tool
outputs (Appendix G.1), so the image that Codex’s
image tool returned never reached the model. Every
run of these three Claude models in Codex that we read
(9) fell back to text recognition, and none of the same
models’ 18 runs in Claude Code and Pi did. Sonnet 4.6
passed one of its three runs in Codex and all three in
each other harness.

- **configure-git-webserver (verifier grading).**
The verifier’s own push needs credentials that no run
sets up, so a run passes only if a test page that the agent
deployed is still served; the failing runs had removed
theirs.

  - **scikit-learn-13241** **on** **SWE-bench** **Lite**
**(prompt interpretation).** The issue reads like a question, and some runs answered it and submitted no patch,
for example GPT-5.6 Sol in Codex and Pi.

_B.1.13_ _Extended Evaluation:_ _Cursor CLI_

We also evaluate Cursor CLI (Möller et al., 2025), another popular coding agent with its own proprietary harness, across five models on TB4 and TB-Science (Fable 5,
Opus 5.5, Sol, Luna, and Kimi K3; one run per task across
the 63 TB4 and 70 TB-Science tasks) and three models on
TB2 (Opus 5.5, Sol, and Luna; three runs per task across the
30 TB2 tasks; Figure 11 and Table 21). Cursor CLI follows
the same pattern as the three primary harnesses. None of
its 39 success-rate gaps is statistically detectable, whereas
20 of its 39 cost gaps are (12 after Holm correction), with
Cursor CLI being the cheaper harness in 13 of those 20
(Table 22). Because Cursor CLI keeps no per-call records,
we report only its end-to-end results and do not decompose
where its cost goes.

**Setup.** Cursor CLI reaches every model through Cursor’s
own service rather than through our API gateway. It runs the
same tasks with the same verifier, deadlines, and reasoning
effort as the three harnesses, with no turn cap. Cursor’s
service sets the context window to 272K tokens for GPT-5.6
and 300K tokens for Claude models (its served label reads
1M in five TB-Science runs with Fable 5), and does not

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 20._ Task-by-task differences in success between harnesses (or sets of runs) running the same model, compared with run-to-run noise.
Above noise: excess of task-by-harness variation over its mean under the exact test’s null, with 95% task-bootstrap intervals. _p_ : exact
conditional test. 3 vs. 0: cases where one harness (or set) passes all three runs of a task and another passes none, observed vs. expected
from noise. Models: number of models pooled. Bold: the two primary contrasts highlighted in the text (TB2 across harnesses and the four
sets of Codex runs).

**Comparison** **Models** **Above noise (%) [95% interval]** _p_ **3 vs. 0:** **observed / noise**

_Three harnesses, same model_
SWE-bench Lite 8 +29 [+1, +52] 0.011 6 / 2.6
TB2 8 + **16** [ _−_ 14, +46] 0.045 8 / 3.2
TB2, GPT-5.6 Sol and Luna 2 +17 [ _−_ 36, +68] 0.21 3 / 1.0

_Four sets of Codex runs (TB2, GPT-5.6 Sol and Luna)_
All runs 2 _−_ **13** [ _−_ 42, +16] 0.86 0 / 0.7

_Robustness checks, TB2 (three harnesses)_
Without pypi-server 8 +1 [ _−_ 17, +13] 0.50 1 / 2.5
Without runs that ended at the turn cap 8 +14 [ _−_ 16, +46] 0.053 8 / 3.2
The 19 tasks that TB2.1 left unchanged 8 +35 [ _−_ 23, +87] 0.005 7 / 1.5
Leaving out one model 7 +5 to +23 0.013–0.34 5–8 / 2.3–3.1
Claude models only 5 +19 [ _−_ 14, +53] 0.070 5 / 1.9
GPT-5.6 and Kimi K3 only 3 +12 [ _−_ 23, +47] 0.23 3 / 1.3
Harnesses using provider’s native API format 7 +20 [ _−_ 23, +72] 0.11 3 / 1.1
Opus 5.5 only 1 _−_ 9 [ _−_ 67, +51] 0.76 0 / 0.5

_Robustness checks, SWE-bench Lite (three harnesses)_
Without scikit-learn-13241 8 +17 [ _−_ 3, +29] 0.089 3 / 2.3
Leaving out one model 7 +18 to +43 0.002–0.097 4–6 / 2.0–2.5
Without Opus 5.5 and Kimi K3 6 +25 [ _−_ 10, +58] 0.050 5 / 1.9
Claude models only 5 +9 [ _−_ 19, +33] 0.32 2 / 1.6
GPT-5.6 and Kimi K3 only 3 +59 [+18, +96] 0.004 4 / 1.0
Harnesses using provider’s native API format 7 +12 [ _−_ 13, +30] 0.29 0 / 0.2

disclose the window for Kimi K3. Any run that ends on Cursor’s service without a result counts as a failure. We use Cursor CLI builds 2026.10.01-e373342, 2026.10.22-27dcf5f,
2026.11.05-86047df, 2026.11.10-731fb78, and 2026.11.11043ef28, with the last two builds used only for Opus 5.5’s
TB-Science check runs below.

**Cost accounting.** Because Cursor CLI’s native usage record
omits subagent requests, we reconstruct each run’s cost
from Cursor’s usage export at our fixed prices (Table 41),
excluding Cursor’s fees. Composer and Gemini, which
Cursor calls as helper models in a few runs, are priced at
Cursor’s own rates.

**Success rate and cost.** Cursor CLI’s largest success-rate
gaps are +9 _._ 5% (Fable 5 on TB4, vs. Claude Code) and

_−_ 14 _._ 3% (Kimi K3 on TB4, vs. Claude Code), neither of
which is statistically detectable. Section 5’s conclusion
also holds when Cursor CLI is the alternative: across 11
comparisons, Claude Code with Claude models and Codex
with GPT-5.6 models never lead Cursor CLI by a statistically
detectable gap. Across all 39 cost comparisons, Cursor
CLI’s cost per run ranges from 0.31 _×_ to 2.48 _×_ that of the
other harness running the same model. Cursor CLI also ran
each TB-Science task three times with Opus 5.5; scored
across all three runs as a check, it succeeds in 57.1% of

runs at $17.95 per run, compared with 61.4% and $18.34
with one run per task (Table 21). This check changes no
conclusion: as with one run per task, no success-rate gap
compared with the three primary harnesses is statistically
detectable, Cursor CLI costs less than each of them by a
statistically detectable margin (0.68–0.79 _×_ their cost per
run), and it stays on the Pareto frontier.

**Subagents.** In Cursor CLI, as in Claude Code, only the GPT5.6 models start subagents in most runs (Table 23; Claude
Code: Table 24). With Sol and Luna, 63–88% of TB4
and TB-Science runs with a main-agent log start subagents,
which account for 32–57% of total cost, whereas on TB2
at most 4 of 90 runs start any. The other models rarely
start subagents, though one Kimi K3 run on TB-Science
starts 123 across four models. Cursor’s main-agent logs
record when each subagent starts and on which model, and
its usage records report each subagent’s cost.

**B.2** **Cost Breakdown Across Models and Components**

This subsection extends the cost breakdown of Section 6
across all eight models; per-call cost attribution follows
Appendix C.1 unless noted otherwise.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

**Fable 5** **Opus 4.8** **Opus 5.5** **Sonnet 4.6** **Haiku 4.5** **GPT-5.6 Sol** **GPT-5.6 Luna** **Kimi K3**
Claude Code Codex Pi Cursor CLI Observed cost–success frontier

80

60

40

60

40

20

0

100

80

60

60

40

20

0

|(a) SWE-bench Lite|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||

|(b) TB2|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||

|$0.03 $0.1 $0.3 (c) TB4|Col2|$1|Col4|
|---|---|---|---|
|||||
|||||
|||||

|$0.03 $0.1 $0.3 $1 (d) TB-Science|Col2|
|---|---|
|||
|||

![](../images/source-p31-1.png)

$0.3 $1 $3 $10 $30

$1 $3 $10 $30

Cost per run (USD, log scale)

_Figure 11._ Figure 2 with Cursor CLI added (hexagon marker). Cursor CLI’s pairs cluster with the other harnesses’ pairs for the same

model. With Opus 5.5, Cursor CLI joins the Pareto frontier on TB4 and TB-Science, replacing Claude Code and Pi with Opus 5.5,
respectively. Cursor CLI is not evaluated on SWE-bench Lite, so panel (a) matches Figure 2. Whiskers show 95% intervals from task
bootstrap resampling.

_Table 21._ Success rate (%) and mean cost per run (USD) of Cursor CLI alongside the three primary harnesses across the five models

it evaluates. Values and 95% intervals for the three primary harnesses appear in Tables 6 and 7. Square brackets show success rates
when passing runs that accessed benchmark material count as failed (Claude Code as in Table 6, and one Kimi K3 run in Cursor CLI;
Appendix B.1.2).

**Success rate (%)** **Cost per run ($)**

**Model** **Claude Code** **Codex** **Pi** **Cursor CLI** **Claude Code** **Codex** **Pi** **Cursor CLI**

_TB2 (30 tasks × 3)_
Claude Opus 5.5 78.9 85.6 78.9 84.4 0.408 0.331 0.310 0.392
GPT-5.6 Sol 76.7 78.9 83.3 84.4 1.21 0.809 0.460 0.557
GPT-5.6 Luna 74.4 72.2 76.7 73.3 0.089 0.067 0.048 0.062

_TB4 (63 tasks × 1)_
Claude Fable 5 28.6 42.9 33.3 38.1 26.26 23.32 12.24 24.44
Claude Opus 5.5 57.1 60.3 57.1 57.1 11.97 15.53 12.02 11.26
GPT-5.6 Sol 31.7 38.1 41.3 30.2 27.81 7.20 4.56 10.59
GPT-5.6 Luna 12.7 9.5 7.9 6.3 1.18 0.851 0.549 0.585
Kimi K3 30.2 25.4 25.4 15.9 6.49 9.79 14.70 8.58

_TB-Science (70 tasks × 1)_
Claude Fable 5 14.3 21.4 25.7 20.0 50.33 37.98 48.29 46.15
Claude Opus 5.5 64.3 60.0 54.3 61.4 23.39 26.68 22.67 18.34
GPT-5.6 Sol 30.0 [21.4] 17.1 20.0 18.6 58.92 18.05 7.43 18.45
GPT-5.6 Luna 4.3 [2.9] 4.3 4.3 1.4 1.91 1.58 0.606 1.19
Kimi K3 8.6 8.6 5.7 8.6 [7.1] 11.98 19.11 20.09 14.91

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 22._ Cursor CLI compared with each primary harness running the same model. Cost: Cursor CLI’s mean cost per run divided by the

other harness’s (on TB4 and TB-Science, across tasks where both runs have a recorded cost). Success: Cursor CLI’s success rate minus
the other harness’s (%). Bold: statistically detectable.

**vs. Claude Code** **vs. Codex** **vs. Pi**

**Model** **Cost** **Success** **Cost** **Success** **Cost** **Success**

_TB2_
Claude Opus 5.5 0.96 _×_ +5.6 **1.19** _×_ _−_ 1.1 **1.27** _×_ +5.6
GPT-5.6 Sol **0.46** _×_ +7.8 **0.69** _×_ +5.6 **1.21** _×_ +1.1
GPT-5.6 Luna **0.69** _×_ _−_ 1.1 0.92 _×_ +1.1 1.28 _×_ _−_ 3.3

_TB4_
Claude Fable 5 0.93 _×_ +9.5 1.06 _×_ _−_ 4.8 **2.00** _×_ +4.8
Claude Opus 5.5 0.94 _×_ +0.0 **0.73** _×_ _−_ 3.2 0.94 _×_ +0.0
GPT-5.6 Sol **0.38** _×_ _−_ 1.6 **1.47** _×_ _−_ 7.9 **2.32** _×_ _−_ 11.1
GPT-5.6 Luna **0.49** _×_ _−_ 6.3 **0.69** _×_ _−_ 3.2 1.07 _×_ _−_ 1.6
Kimi K3 1.32 _×_ _−_ 14.3 0.84 _×_ _−_ 9.5 **0.58** _×_ _−_ 9.5

_TB-Science_
Claude Fable 5 0.92 _×_ +5.7 1.21 _×_ _−_ 1.4 0.96 _×_ _−_ 5.7
Claude Opus 5.5 **0.78** _×_ _−_ 2.9 **0.70** _×_ +1.4 **0.81** _×_ +7.1
GPT-5.6 Sol **0.31** _×_ _−_ 11.4 1.02 _×_ +1.4 **2.48** _×_ _−_ 1.4
GPT-5.6 Luna 0.62 _×_ _−_ 2.9 0.75 _×_ _−_ 2.9 1.96 _×_ _−_ 2.9
Kimi K3 1.10 _×_ +0.0 **0.78** _×_ +0.0 0.74 _×_ +2.9

_Table 23._ Cursor CLI’s subagents by model. Runs: runs with a main-agent log. Subagents per run: subagents started, averaged across

these runs. Subagent share of cost: from Cursor’s usage records, which do not separate subagents on TB2 (–). Subagents on other models:
runs with a subagent on a model other than the run’s primary model.

**Runs with** **Subagents** **Most in** **Subagent share** **Subagents on**
**Model** **Runs** **subagents** **per run** **one run** **of cost (%)** **other models (runs)**

_TB2_
Claude Opus 5.5 90 0 0.00 0  -  GPT-5.6 Sol 90 3 0.06 3  -  GPT-5.6 Luna 90 4 0.04 1  -  

_TB4_
Claude Fable 5 63 0 0.00 0 0  Claude Opus 5.5 63 0 0.00 0 0  GPT-5.6 Sol 63 40 1.84 14 32 Composer 2.5 (14)
GPT-5.6 Luna 63 46 1.59 6 43  Kimi K3 63 0 0.00 0 0  

_TB-Science_
Claude Fable 5 69 1 0.17 12 8  Claude Opus 5.5 70 1 0.10 7 3  GPT-5.6 Sol 70 61 3.20 21 57  GPT-5.6 Luna 68 60 2.35 28 53 Opus 5.5, Sol (1 each)
Kimi K3 70 3 1.99 123 10 Opus 5.5, Sol, Gemini 4 Argon (1 each)

_B.2.1_ _Per-Model Turns, Calls, and Cost_

Figures 12 and 13 extend Figure 5 to all eight models on
TB4, SWE-bench Lite, and TB2. Comparable turn counts
can come at very different costs. With Fable 5, Claude
Code takes 0.9 _×_, 1.1 _×_, and 1.3 _×_ Pi’s turns on SWE-bench
Lite, TB2, and TB4, yet costs 2.0 _×_, 1.6 _×_, and 2.1 _×_ as
much (bracketed in each chart). Opus 5.5 runs on a newer
Claude Code release (Appendix B.2.8). Figures 14 and 15
show where the cost comes from, and Figure 14a shows the
first-call input on TB4.

**Per-call overhead on short tasks.** Claude Code’s fixed
prefix matters most when the model’s calls are otherwise
small. With Claude models on SWE-bench Lite, its first call
carries 25–34K input tokens, or 23–31K more than Pi’s. Its
cost per call is 2.0 _×_ Pi’s with Fable 5, whose calls in Pi carry
11K input tokens, compared with 1.3 _×_ with Sonnet 4.6 and
Haiku 4.5, whose calls in Pi carry 30–31K.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

Main Subagent Auxiliary Compaction

has no subagents, solves 26 (Section 4). This whole-harness
comparison does not isolate the effect of subagents.

Because each subagent starts without the main agent’s accumulated context, it re-reads files on its own (Table 25).
It also re-sends its own prefix on every call, making each
subagent call roughly as expensive as a main-agent call.

**SWE-bench Lite.** The GPT-5.6 models also delegate the
most on SWE-bench Lite (90 runs per model, with roles
from Claude Code’s records). Claude Code makes 17.3
subagent calls per run with Sol (46% of cost) and 49.0 with
Luna (58%), compared with 0.07 with Opus 4.8 (0.4%), 2.9
with Sonnet 4.6 (11%), and 9.0 with Haiku 4.5 (12%).

_B.2.3_ _Excerpts from Claude Code’s System Prompt_

We quote these lines verbatim from the system prompt of
Claude Code’s first call with Fable 5 on TB4 (Claude Code
2.1.224; Figure 6a). They appear in every such run whose
requests we store, with [. . . ] marking omitted text. The first
excerpt comes from the prompt’s untitled opening, and the
other two come from its section “Communicating with the
user”. Its other sections are “Harness”, “Session-specific
guidance”, “Memory”, “Environment”, and “Context management”.

IMPORTANT: Assist with authorized security testing,
defensive security, CTF challenges, and educational
contexts. Refuse requests for destructive techniques,
DoS attacks, mass targeting, supply chain compromise,
or detection evasion for malicious purposes. [. . . ]

When you use a pronoun for someone — the user or
anyone else you mention — and their pronouns haven’t
been stated, use they/them. A name doesn’t tell you
someone’s pronouns; a wrong guess misgenders a real
person in a way the neutral default never does, so never
infer pronouns from a name. This applies to all uservisible text, including visible thinking.

For actions that are hard to reverse or outward-facing,
confirm first unless durably authorized or explicitly
told to proceed without asking; approval in one context
doesn’t extend to the next. [. . . ]

_B.2.4_ _Unused Tool Definitions_

Table 26 lists every tool declared by Claude Code or Codex
that no run of the model–harness pair calls, along with the
share of cost its definition consumes. Never-called tool
definitions consume 9–31% of Claude Code’s cost on SWEbench Lite and 3–12% on TB4 depending on the model,
whereas Pi declares four tools and calls all four. On TB4,
the table covers only runs whose records keep the tool definitions: stored requests and, with Opus 5.5, Claude Code’s
session logs, which snapshot the prompt.

**Breakdown by tool.** With Fable 5 on SWE-bench Lite,
Claude Code calls only Bash, Read, Edit, Write, and

Claude Code

Codex

**Opus 5.5**

Pi

|106|Col2|
|---|---|
|170<br>||
|66|66|

Claude Code

Codex

**Opus 4.8**

Pi

Claude Code

Codex

Pi

**Sonnet 4.6**

Claude Code

Codex

Pi

**Haiku 4.5**

Claude Code

Codex

Pi

**GPT-5.6 Sol**

Claude Code

Codex

Pi

|162|Col2|
|---|---|
|108<br>|108<br>|
|77|77|

Claude Code

Codex

**Kimi K3**

Pi

|1.<br>52<br>79<br>40|3×|Col3|
|---|---|---|
|116<br>|116<br>|116<br>|
|179<br>|||
|83|83|83|
|144<br>|144<br>|144<br>|
|22<br>|5||
|138|||
|100<br>|100<br>|100<br>|
|127<br>|127<br>|127<br>|
|124|124|124|
||||

|1.<br>79<br>40|6<br>6.3<br>2.5<br>9<br>4.8<br>0<br>.3<br>0.4<br>.3|Col3|
|---|---|---|
|116<br>|116<br>|116<br>|
|17<br>|17<br>|17<br>|
|83|83|83|
||||
|106<br>|106<br>|106<br>|
|17<br>|17<br>|17<br>|
|66<br>67<br><br>2|66<br>67<br><br>2|66<br>67<br><br>2|
|111<br><br>|111<br><br>|111<br><br>|
|79<br>64<br>67<br>69<br><br>0|79<br>64<br>67<br>69<br><br>0|79<br>64<br>67<br>69<br><br>0|
|16<br>|2<br>2|91|
|108<br>|||
|77<br>|77<br>|77<br>|
|144<br>|247||
|2<br>|25<br>|25<br>|
|138|138|138|
||||
|100<br>|100<br>|100<br>|
|127<br>|127<br>|127<br>|
|124|124|124|
||||

|Col1|2.1<br>.26<br>32<br>$12.24<br>$11.97<br>$12.02<br>.36<br>$12.53<br>.36<br>$11.76<br>$13.98|×|
|---|---|---|
|$26<br>|$26<br>|$26<br>|
|$23.|32<br>|32<br>|
||||
||||
||||
|$15.53<br>|$15.53<br>|$15.53<br>|
||||
||||
|$16.4<br>|$16.4<br>|$16.4<br>|
|$26|$26|$26|
||||
|$7<br>|$7<br>|$7<br>|
||||
|$0.78<br>$0.66<br>$0.84<br>|$0.78<br>$0.66<br>$0.84<br>|$0.78<br>$0.66<br>$0.84<br>|
|$27<br>|.81<br>|.81<br>|
||20<br>6<br>49<br>.57<br>|20<br>6<br>49<br>.57<br>|
||||
||||
|$14.70|$14.70|$14.70|
||||

0 150 300 450
Model calls per run

Claude Code

Codex

Pi

0 100 200
Turns per run

$0 $15 $30
USD per run

_Figure 12._ Main-agent turns (a), model calls by role (b), and mean

cost per run (c) across all eight models on TB4, by harness. Brackets compare Claude Code with Pi for Fable 5. Subagent calls
appear in light shades, auxiliary calls in dark shades, and compaction calls in pale shades (legend shows Claude Code’s shades,
and panels use separate scales). Means cover all runs with per-call
records, which include every run with a recorded cost (61–63 of
63 per pair) except for Codex with Kimi K3 (59 of 62 priced runs;
$8.57 per run vs. $9.79 in Table 7).

_B.2.2_ _Subagent Usage in Claude Code_

Table 24 counts the subagents that Claude Code starts on
TB4 with each model (role classification in Appendix C.2),
and Table 25 describes what they do with the two GPT-5.6
models. Claude Code offers every model the same subagent
tool, yet the GPT-5.6 models invoke it far more often. With
Sol, all 63 TB4 runs start subagents (9.5 per run on average,
counting those that make at least one model call), which
account for 62% of total cost and 64% of calls. With Sol on
TB4, Claude Code solves 20 of the 63 tasks while Pi, which

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

**SWE-bench Lite**

Main Subagent Auxiliary

**TB2**

Main Subagent

Claude Code

Pi

Claude Code

Codex

Codex

Pi

**Opus 5.5**

Pi

**Opus 5.5**

**GPT-5.6 Sol**

Claude Code

Pi

Claude Code

Codex

Claude Code

Codex

Pi

**Opus 4.8**

Pi

**Opus 4.8**

Claude Code

Codex

Claude Code

Codex

Claude Code

Pi

**Sonnet 4.6**

Codex

Pi

**Sonnet 4.6**

Claude Code

Codex

Pi

**Haiku 4.5**

**Haiku 4.5**

|$1.5|4|
|---|---|
|||

|$1.21|Col2|
|---|---|
|$0.81<br>|$0.81<br>|
|||

Pi

Claude Code

Codex

Claude Code

Pi

Codex

**GPT-5.6 Sol**

Claude Code

Pi

Codex

Pi

Codex

Claude Code

Codex

Claude Code

Codex

Pi

**Kimi K3**

Pi
