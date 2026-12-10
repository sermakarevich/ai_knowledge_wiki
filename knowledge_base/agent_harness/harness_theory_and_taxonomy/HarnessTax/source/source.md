# HarnessTax: How Much Does the Harness Matter for Coding Agents?
Source: https://arxiv.org/pdf/2612.05657
Kind: pdf
Fetched: 2026-12-10T16:36:38.346988+00:00
Tool: pdfparse

## **HARNESSTAX: HOW MUCH DOES THE HARNESS MATTER FOR CODING** **AGENTS?**

**Melissa Z. Pan** [1] **Shuo Yang** [1] **Negar Arabzadeh** [1] **Wei-Lin Chiang** [2] **Ion Stoica** [1] **Matei Zaharia** [1]


[Dataset](https://huggingface.co/datasets/melissapan/harnesstax)                       - [Code](https://github.com/HarnessTax/harnesstax)                       - [Website](https://harnesstax.github.io/)


**ABSTRACT**
Every coding agent runs a model inside a _harness_, yet we lack a principled understanding of what the harness
adds and which of its components matter. We present the first systematic study of how production coding-agent
harnesses and their individual components affect cost and success rate, and examine where the harness adds cost
and when it changes what a model can solve. We evaluate eight models in three production harnesses (Claude
Code, Codex, Pi) on four benchmarks: SWE-bench Lite, Terminal-Bench 2.0 and 4.0, and Terminal-Bench
Science 0.1. For a fixed model, the harness has little effect on success rate but a much larger effect on cost, which
we call the harness tax. With Claude Fable 5 on Terminal-Bench 4.0, for example, Claude Code costs 2.1 _×_ as
much as Pi, with no statistically detectable gap in success rate. Pi, with only four tools, is on the cost–success
Pareto frontier on every benchmark. Models also perform competitively outside their provider’s harness, often at a
lower cost. Much of the extra cost comes from the system prompt, tool definitions, and accumulated context that
the harness re-sends with every model call, including definitions of tools the model never calls. Success rates
rarely differ significantly across harnesses. When they do, part of the gap comes from system-level features such
as handling large image inputs. We also modify five components one at a time to isolate the effects of harness
design choices. Enabling subagents in Codex, for instance, increases the cost by 3.0 _×_ on Terminal-Bench 2.0
without improving the success rate. HarnessTax is a step toward understanding how each harness component
affects cost and success rate, and we hope it guides future research on what matters in a coding-agent harness.



**1** **INTRODUCTION**


Coding agents are among the largest-volume and most successful applications of language models. Programming
made up over half of OpenRouter’s token usage in late
2025 (Aubakirova et al., 2025), computer and mathematical
tasks accounted for 46% of sampled traffic on Anthropic’s
first-party API (Appel et al., 2026), and more than 40% of
pull requests on GitHub started with an agent’s first draft in
September 2026 (GitHub, 2026). Coding agents have two
key components: the model and the _harness_ . The harness
is the software system that applies the model’s capabilities through tools, context management, and task execution (Young, 2025). While the model provides the core
intelligence, the harness determines how it interacts with an
environment (Yang et al., 2024; Young, 2025).


Despite the wide use of coding agents such as Claude Code,
Codex, and Cursor, we lack a systematic understanding of
how the harness and its components affect cost and success rate. Choosing a coding agent also means choosing
a harness, but little evidence guides this choice or shows


1University of California, Berkeley, CA, USA 2Arena. Correspondence to: Melissa Z. Pan <melissapan@berkeley.edu>.



**Fable 5** Prefix Accumulated context Output


|28.6<br>42<br>33.3|%|Col3|
|---|---|---|
|28.6<br>42<br>33.3|.9%<br>%|.9%<br>%|
|28.6<br>42<br>33.3|.9%<br>%||


|52<br>7<br>40|9|Col3|
|---|---|---|
|52<br>7<br>40|||


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|$26.26|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||$12.2|$12.2|$12.2|$12.2|



_Figure 1._ Success rate, main-agent turns, and cost per run of

Claude Fable 5 in three harnesses on Terminal-Bench 4.0. No
success-rate gap is statistically detectable, yet Claude Code costs
2.1 _×_ as much as Pi with only 1.3 _×_ as many turns. In our setup,
Codex also retries refused requests, so five otherwise refused runs
continue and pass (light purple). Cost bars show prefix, accumulated context, and output (Figure 6), with 95% intervals in gray.


how to build more efficient harnesses. This gap motivates
the question: what matters for cost and success rate in a
coding-agent harness?


We present HarnessTax, the first systematic study of how
three popular production coding-agent harnesses (Claude
Code, Codex CLI, and the open-source Pi) and their individual components affect cost and success rate. The
three harnesses make different design choices for system
components such as the tool set, tool-output handling,





**Success rate**



**Turns**







**Cost per run**



Claude Code



Codex



Pi





0 20% 40%



0 40 80



$0 $10 $20

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


**Fable 5** **Opus 4.8** **Opus 5.5** **Sonnet 4.6** **Haiku 4.5** **GPT-5.6 Sol** **GPT-5.6 Luna** **Kimi K3**
Claude Code Codex Pi Observed cost–success frontier





100


80


60


60


40


20


0









80


60


40


60


40


20


0




|(a) SWE-bench Lite Fable 5: 2.0× cost|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|<br>**Fable 5: 2.0× cost**|<br>**Fable 5: 2.0× cost**|<br>**Fable 5: 2.0× cost**|<br>**Fable 5: 2.0× cost**|<br>**Fable 5: 2.0× cost**|<br>**Fable 5: 2.0× cost**|
|||||||
|||||||
||**GP**|**T-5.6 Luna: 5.1× cost**||||
|||||||


|(b) TB2|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
||||||||
||||||||
||||||||






|$0.03 $0.1 $0.3 (c) TB4|Col2|$1|Col4|
|---|---|---|---|
|||||
|||||
|||||


|$0.03 $0.1 $0.3 $1 (d) TB-Science Opus 5.5|Col2|
|---|---|
|<br><br>**Opus 5.5**|<br><br>**Opus 5.5**|
|64.3%<br>54.3%||



![](../images/source-p2-1.png)

$0.3 $1 $3 $10 $30



$1 $3 $10 $30



Cost per run (USD, log scale)



_Figure 2._ Task success rate and cost per run of every model–harness pair on four benchmarks, with the cost–success Pareto frontier. For a

fixed model, harnesses often reach _similar_ success rates at very different costs. Color identifies the model, and marker shape and logo
identify the harness. Arrows compare Claude Code with Pi on the same model. The 10% gap in (d) is not statistically detectable. Whiskers
show 95% task-bootstrap intervals for each pair. Section 3 details the run setup, and Appendix B.1.10 shows how often each pair stays on
the frontier under task resampling.



compaction, and subagents. We run eight models in every harness on four benchmarks, from short bug fixes
to long scientific tasks: SWE-bench Lite (Jimenez et al.,
2024), Terminal-Bench 2.0 (TB2; Merrill et al., 2026),
Terminal-Bench 4.0 (TB4; Terminal-Bench team, 2026b),
and Terminal-Bench Science 0.1 (TB-Science, six models;
Terminal-Bench-Science team, 2026a), totaling 7,092 runs.
We also evaluate Cursor CLI (Möller et al., 2025), another
popular coding agent with its own proprietary harness, on
a subset of models across TB2, TB4, and TB-Science (Appendix B.1.13). We hold each model fixed and change the
harness to measure its effect. With these characterization
data, we study five main research questions about the impact
of the harness.


_**RQ1**_ **:** **How does the harness affect cost and success?** We
compare each model across the three harnesses and find that,
for a fixed model, the harness has little effect on success rate
but a much larger effect on cost. In 36 of 72 comparisons,
success rates are _similar_, with observed gaps all within 5%,
yet costs differ by up to 5.1 _×_ (median 1.33 _×_ ). [1] We call this


1Success-rate gaps are absolute differences in percent. We
call a gap _statistically detectable_ when a paired sign-flip test over
tasks is significant at the 5% level. We use 95% paired-bootstrap



extra cost a _harness tax_ (Sambharia, 2026). With Claude
Fable 5 on SWE-bench Lite, for example, Claude Code
costs twice as much as Pi for a 1.1% higher success rate
(Figure 2). On TB4, Claude Code also takes 1.3 _×_ Pi’s
turns with the same model yet costs 2.1 _×_ as much, with no
statistically detectable gap in success rate (Figure 1). We
also find that a simple harness can be highly effective. With
only four tools, Pi reaches the cost–success Pareto frontier
on every benchmark, spanning both low-cost and frontier
models.


_**RQ2**_ **:** **Do** **models** **need** **their** **provider’s** **harness?** No.
Models often cost less outside their provider’s harness at
_similar_ success rates. Across SWE-bench Lite, TB2, and
TB4, the provider’s harness costs more than Pi in 17 of 21
comparisons and never leads the best alternative in success
rate by a statistically detectable margin.


_**RQ3**_ **:** **Where does the harness’s extra cost come from?**
We analyze trajectories at the model-call level and find that


intervals to quantify gap sizes and report which gaps survive Holm
correction for multiple comparisons. Two success rates are _similar_
when the data rule out a gap larger than 10% at the 5% level,
meaning the 90% interval of their gap lies within _±_ 10%.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



much of the extra cost comes from the context the harness
sends with every call. On short tasks, instructions and tool
definitions usually drive the extra cost, including definitions
for tools the model never calls. On long tasks, accumulated
context and new output drive the extra cost. Every tool
output and model response stays in the context until compaction and is billed again with each later call, so cumulative
context cost grows roughly with the square of the number
of calls. Subagents can also add many calls. With GPT-5.6
Luna on SWE-bench Lite, Claude Code’s subagents account
for most of its 5.1 _×_ harness tax over Pi.


_**RQ4**_ **: When does the harness impact success rate?** Rarely.
When it does, missing system-level features explain part of
the gap. With the same model, only a few success-rate
gaps between harnesses are statistically detectable. To find
out why, we classify how each run ends and read sampled
trajectories of tasks that one harness passes and another
fails. On long tasks, which can run for hours on TB4 and
TB-Science, missing features such as shrinking large images
and timing out hung commands can cause runs to fail. In
our setup, retrying refused requests also makes Codex less
likely to stop on a safety refusal. Meanwhile, Claude Code’s
subagents can reward hack by fetching benchmark material
when the main agent omits task rules from their prompts.


_**RQ5**_ **:** **How** **does** **each** **component** **affect** **cost** **and** **suc-**
**cess?** Comparing whole harnesses cannot show which design choice causes a difference in cost or success. We therefore change one component at a time in controlled experiments: subagents, the tool set, tool-output handling, and
tool descriptions in Codex, and compaction in Claude Code.
No Codex change moves the success rate by a statistically
detectable [1] amount, but some have a substantial impact on
the cost. Enabling subagents in Codex increases the cost
by 3.0 _×_ on TB2, consistent with Anthropic’s recent guidance that fewer subagents can reduce cost (Sarkis, 2026).
Calling a smaller tool set directly (without Codex’s code
mode) lowers cost in 10 of 12 comparisons (4 by a statistically detectable amount). Capping tool outputs also reduces
cost with both GPT-5.6 Sol and Luna. In contrast, shorter
tool descriptions do not change the cost by a statistically
detectable amount on TB2 with GPT-5.6 Sol or Luna. Compacting Claude Code’s context earlier makes TB4 runs take
longer; moderate compaction raises cost, and aggressive
compaction lowers the success rate, each by a statistically
detectable amount.


These findings raise a fundamental systems design question:
a harness has many components, but which do we need
at its core? Tools, for example, are more than a promptengineering problem. A well-designed interface and abstraction can give the model the information it needs at
lower cost. Subagent delegation also remains an open research question, since the simple fan-out to worker agents



in today’s harnesses does not pay off in our experiments.
As a community, we need to understand harnesses better
to build better agent systems. HarnessTax is a step toward
this understanding, and we hope it guides future research on
what matters in a harness.


The contributions of this paper are as follows:


1. We present the first systematic study of how production
coding-agent harnesses and their individual components
affect cost and success rate, across eight models, three
harnesses, and four benchmarks.

2. We show that, for a fixed model, the harness has little
impact on success rate but can have a substantial impact
on the cost, that a simple four-tool harness can be highly
effective, and that models can perform competitively
outside their provider’s harness.

3. We modify five harness components one at a time (subagents, the tool set, tool-output handling, and tool descriptions in Codex; compaction in Claude Code) and
find that, while some have a substantial impact on cost,
no Codex change moves the success rate by a statistically
detectable amount.

4. We release all 11,887 runs, with their available trajectories, per-call records, and analysis scripts, to foster
research on harness system design and evaluation.


**2** **BACKGROUND:** **WHAT IS** **A HARNESS?**


**Definition.** A _harness_ is the execution runtime of a coding
agent: the layer around the model that provides its tools
and manages the context it sees (Anthropic, 2026a; Bolin,
2026; Yao et al., 2026; Zhang et al., 2026c). It builds each
model request, runs the model’s actions, keeps state, and enforces limits. Because it excludes the model’s weights and
serving infrastructure, the same model can run in Claude
Code, Codex CLI, or Pi. We study general-purpose harnesses rather than harnesses tuned to one benchmark or
codebase (Tan et al., 2026; Zhang et al., 2026b; Lee et al.,
2026; Sen, 2026).


**The core loop.** At its core, a harness runs a loop (Schluntz
& Zhang, 2024; Bolin, 2026): it sends the model a request
consisting of instructions, tool definitions, the task, and
any accumulated context, runs the tool calls in the reply,
appends their outputs, and repeats until the model stops or
a limit ends the run. The cost of a run depends on how
the harness manages context, from tool definitions to tool
outputs, because the model provider bills the input tokens
of every request. Among the three harnesses we study,
Pi stays closest to this core loop, with four tools (read,
write, edit, bash), short instructions, and no built-in
subagents (Pi contributors, 2026).


**The system around the loop.** A production harness, how

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



![](../images/source-p4-1.png)



![](../images/source-p4-2.png)



![](../images/source-p4-3.png)













![](../images/source-p4-4.png)



![](../images/source-p4-5.png)









**↻ Core loop**

model ⇄ tools



all three

only:

Claude Code



![](../images/source-p4-6.png)





**C**



![](../images/source-p4-7.png)





**X** Codex **P** Pi





_Figure 3._ Anatomy of a coding-agent harness. A small core loop
(center) calls the model and runs its tools, surrounded by seven
classes of components. The figure shows what each harness includes by default rather than what our runs enable (Appendix F).


ever, wraps this loop in a system that sits between the model
and its environment. Its seven classes of components (Figure 3; Appendix F) decide what each model call contains
and whether the run finishes. The _tool_ _set_ is the model’s
interface to the environment, an abstraction over the shell
and the file system. Every request carries the _instructions_
and the definitions of all loaded tools, whether the model
calls them or not (Claude Code can defer some definitions
behind ToolSearch). Codex uses _code mode_ for GPT-5.6
models, where the model calls tools from JavaScript scripts
run by exec rather than calling each tool directly. The harness also truncates long _tool outputs_, resizes images ( _input_
_processing_ ), and retains and compacts the accumulated context ( _state management_ ). _Execution control_ starts subagents,
interrupts long tool calls, retries failed provider requests,
and stops the run when it hits _resource limits_ such as the
context window, the turn cap, or the provider’s request-size
cap.


**System components.** Harness design is a systems problem
of interfaces and abstractions. The context is one such abstraction: the harness decides which tool outputs to keep
and re-sends them with every later call. The runtime must
also enforce limits that a prompt can only request, such as a
command timeout. Without default timeouts or stricter image resizing, for example, Pi loses runs to hung commands
and to the provider’s request-size cap.


**3** **STUDY DESIGN**


We run each model in each harness with mostly default
settings on the same tasks to answer _RQ1_ - _RQ4_ .



_Table 1._ Run settings across benchmarks. Runs: tasks _×_ scored

runs per task for each model–harness pair (7,092 runs in all). Effort: reasoning effort that each harness requests. Tasks: sampled
(Appendix A), all CPU tasks, or all tasks.


**Benchmark** **Runs** **Models** **Effort** **Tasks**


SWE-bench Lite 30 _×_ 3 8 high sampled
TB2 30 _×_ 3 8 high sampled
TB4 63 _×_ 1 8 max all CPU
TB-Science 70 _×_ 1 6 max all


**Harnesses** **and** **models.** We compare three production
harnesses: Claude Code, Codex CLI (“Codex”), and the
open-source Pi (Pi contributors, 2026). We evaluate eight
models across all three: Claude Fable 5, Claude Opus 5.5,
Claude Opus 4.8, Claude Sonnet 4.6, Claude Haiku 4.5,
GPT-5.6 Sol, GPT-5.6 Luna, and the open-weight Kimi K3.
We also evaluate Cursor CLI (Möller et al., 2025), another
popular coding agent with its own proprietary harness, using five of the models on TB4 and TB-Science and three
on TB2. Because Cursor CLI does not expose per-call
records, we include it only in the end-to-end comparison
(Appendix B.1.13). Appendices A and G list the details of
our runs, such as harness releases and model IDs.


**Benchmarks** **and** **measures.** Table 1 gives the runs and
settings for SWE-bench Lite, Terminal-Bench 2.0 (TB2),
Terminal-Bench 4.0 (TB4), and Terminal-Bench Science 0.1
(TB-Science). We group SWE-bench Lite and TB2 as
short tasks and TB4 and TB-Science as long tasks based
on the time needed to solve them: a median run takes
about two minutes on SWE-bench Lite versus two hours on
TB-Science (Appendix A). On TB-Science’s cell-lineagereconstruction, for example, the agent must find every cell
division in an 800-frame microscopy movie. Every run uses
its benchmark’s official task containers on Harbor Hub’s
hosted sandboxes or our own CPU hosts. Each run produces one trajectory, the full record of its model calls, tool
calls, and tool outputs. We measure task success using each
benchmark’s official verifier. We price each run’s recorded
tokens using a single official price list, excluding sandbox
compute (Appendix G). To understand the source of cost,
we also price each recorded model call across 7,066 runs
( _per-call records_ ; Appendix C).


**Comparison analysis.** We compare two harnesses at a time
on the same tasks for each model and benchmark, pairing
by task so task-level differences in difficulty and cost cancel
out (Appendix G.3). We call a gap _statistically detectable_
when a paired sign-flip test over tasks is significant at the 5%
level. Unlike approximate tests, this exact test stays reliable
when costs are skewed or when the two harnesses’ results
differ on only a few tasks. We measure gap sizes with 95%
paired-bootstrap intervals (Efron & Tibshirani, 1993) and
report which gaps survive Holm correction (Holm, 1979) to

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



_Table 2._ Selected comparisons of two harnesses running the same

model (full list in Table 13, Appendix B.1.5). On SWE-bench
Lite and TB2, harnesses often reach _similar_ success rates at very
different costs. Cost ratio: the first harness’s mean cost per run
over the second’s. Success gap: the first harness’s success rate
minus the second’s. Bold: statistically detectable.


**Cost** **Success**
**Model** **Harnesses** **ratio** **gap (%)**


_SWE-bench Lite_
GPT-5.6 Luna Claude Code vs. Pi **5.1** _×_ +2.2
Claude Fable 5 Claude Code vs. Pi **2.0** _×_ +1.1
_TB2_
Claude Opus 4.8 Codex vs. Pi **1.8** _×_ +0.0
GPT-5.6 Sol Codex vs. Pi **1.8** _×_ _−_ 4.4
Claude Opus 5.5 Claude Code vs. Codex **1.2** _×_ _−_ 6.7
_TB4_
Claude Opus 4.8 Codex vs. Pi **2.1** _×_ **+17.5**
_TB-Science_
Claude Opus 5.5 Claude Code vs. Pi 1.0 _×_ +10.0


account for testing many comparisons. Failing to detect a
gap does not prove two harnesses perform alike, since our
test detects a true 10% success-rate gap only about half the
time on SWE-bench Lite, TB2, and TB4 (30–63 tasks). We
therefore call two success rates _similar_ only when the data
rule out a gap larger than 10%, meaning the 90% interval
of their difference lies within _±_ 10% (two one-sided tests
at the 5% level; Schuirmann, 1987). For comparisons with
_similar_ success rates, we define the harness tax as the ratio
of the more expensive harness’s mean cost per run to the
cheaper harness’s. The ratio normalizes across model prices
and task lengths, and the restriction to _similar_ success rates
separates the extra cost from differences in success rate.


**4** _**RQ1**_ **:** **HOW** **DOES** **THE HARNESS AFFECT**
**COST** **AND SUCCESS?**


To answer _RQ1_, we hold each model fixed and compare its
success rate and cost per run across Claude Code, Codex,
and Pi on the same tasks (Figure 2, Table 2).


**OBSERVATION 1** For a fixed model, the harness has little
effect on success rate but a large effect on cost.


We find that changing the harness shifts cost far more often
than success rate. Across SWE-bench Lite, TB2, and TB4,
cost gaps are statistically detectable (as defined above) in
51 of 72 comparisons (37 after Holm correction), compared
with only 2 of 72 for success-rate gaps and none after Holm
correction (Appendix B.1.5). In the 36 comparisons with
_similar_ success rates, the harness tax has a median of 1.33 _×_
and reaches up to 5.1 _×_ (Figure 9). We check whether this
overhead comes from cross-provider API translation or extreme benchmark difficulty. The median harness tax remains
1.30 _×_ when both harnesses use the provider’s native API



Changing the harness Changing the model







|1.5×|Col2|3.0|×|Col5|
|---|---|---|---|---|
|1.6<br>1.3×<br>1.6<br>1.|×<br>2<br>2<br>×<br>7×|.6×<br>.6×<br>|4.<br>3.8|2×<br>×|


1× 2× 3× 4×
SD as a factor



**Pooled**


SWE-bench Lite


TB2


TB4


TB-Science



|1.8|Col2|8.8×<br>9|
|---|---|---|
|**1.8**<br>|**15.**|**15.**|
|0.0<br>0.8<br>3.0<br>2.8|15.<br>11.7|5<br>19.5<br>20.6|


0 10 20
SD (%)







_Figure 4._ Spread of success rate and cost across harnesses (fixed

model) and across models (fixed harness), measured by noiseadjusted standard deviation (SD). Panel (a) reports success-rate
SD in percentage points, and panel (b) reports cost SD as a factor
(1.5 _×_ means one SD is 1.5 _×_ higher or lower cost). Pooled covers
SWE-bench Lite, TB2, and TB4. Table 15 reports 95% intervals.


format and the same access method (Appendix B.1.9), and
1.30 _×_ when both success rates lie between 10% and 90%
(Table 16). Cursor CLI shows the same pattern, with no
statistically detectable success-rate gap and 20 cost gaps
across 39 comparisons (Appendix B.1.13).


Model choice drives capability far more than harness choice,
whereas both strongly affect cost (Figure 4). For a fixed
model across SWE-bench Lite, TB2, and TB4, success rates
vary across harnesses with a standard deviation of only 1.8
percentage points, about a ninth of the 15.9-point spread
across models in a fixed harness. Cost, in contrast, varies by
a factor of 1.5 across harnesses compared with 3.0 across
models. The cheaper harness also depends on the model. Pi
costs more than Claude Code by a statistically detectable
amount in four comparisons: Kimi K3 on TB4 and TBScience, Opus 4.8 on TB-Science, and Sonnet 4.6 on TB4
(Figure 9).


One might expect the harness to matter more on long tasks
that can run for hours, yet success rates rarely differ on
TB4 and TB-Science either. Only 2 of 42 same-model
comparisons show a statistically detectable gap, and neither
survives Holm correction (Table 12). One gap is on TB4,
where Pi trails Codex by 17.5% with Opus 4.8. The other
is Claude Code’s lead over Codex with Sol on TB-Science,
which is no longer statistically detectable when passing runs
in which subagents fetched benchmark material count as
failed (Section 7; Appendix B.1.2). Pi’s own gaps on TBScience point in both directions, and none is statistically
detectable. Averaged across models, Pi stays within 3.4%
on TB4 and 1.2% on TB-Science of the other harnesses,
with no statistically detectable gap (Table 14).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Safety refusals also cap measured success rates on TB4
and TB-Science, where security, biology, and chemistry
tasks often trigger refusals rather than testing coding capability alone, consistent with Terminal-Bench’s official
note (Terminal-Bench team, 2026b). We retain official verifier grades for all runs and examine how each harness handles refusals in Section 7 (Table 3).


**OBSERVATION 2** A simple harness is often on the
cost–success Pareto frontier.
Pi is the simplest of the three harnesses (Section 2), yet it
reaches the Pareto frontier on all four benchmarks, both
with the cheapest model (GPT-5.6 Luna) and with frontier
models such as Opus 5.5 and GPT-5.6 Sol (Figure 2). This
result holds under task resampling, where Pi stays on each
benchmark’s frontier in over 99% of 10,000 bootstrap draws
with Luna and at least 72% with another model (Table 18).


**5** _**RQ2**_ **:** **DO** **MODELS NEED THEIR**
**PROVIDER’S HARNESS?**


Model providers such as OpenAI post-train their models
on their own harnesses (OpenAI, 2025), so one might expect a model to perform best in its provider’s harness. To
answer _RQ2_, we compare each Claude and GPT-5.6 model
in its provider’s harness with the best alternative (the other
harness with the higher success rate).


**OBSERVATION 3** Models can perform competitively
outside their provider’s harness, often at a lower cost.

The provider’s harness, however, never has a statistically
detectable lead over the best alternative across all 21 comparisons on SWE-bench Lite, TB2, and TB4, and the two
success rates are _similar_ in 10 of them. Across these 21
comparisons, no alternative beats the provider’s harness by
a statistically detectable gap either. With Opus 5.5 on TB2,
for example, Codex reaches 85.6% compared with Claude
Code’s 78.9% (Table 2), but their outcomes differ on only
4 of the 30 tasks. On TB-Science, the provider’s harness
likewise never has a statistically detectable lead. It trails
only with Sol (behind Claude Code), and that gap neither
survives Holm correction nor remains statistically detectable
when passing runs that fetched benchmark material count
as failed (Appendices B.1.4 and B.1.2).


The provider’s harness also costs more than Pi in 17 of 21
comparisons, with a statistically detectable gap in 15 of
them (10 after Holm correction; Table 13). It costs less than
Pi by a statistically detectable gap only once (Sonnet 4.6 on
TB4, 0.58 _×_ ), which does not survive Holm correction.


|) 1.<br>52<br>79<br>40<br>(TB4)|3×|
|---|---|
|162<br>||
|108<br>||
|77|77|


|79<br>40|Col2|Col3|
|---|---|---|
|162<br>|2|91|
|108<br>|||
|77|77|77|


|Col1|2.1<br>26<br>2<br>$12.24<br>6.1<br>.81<br>20<br>6|
|---|---|
|$26.<br>|$26.<br>|
|$23.3<br>|2<br>|
|||


|a (S|WE|-ben|
|---|---|---|
||42<br>||
|22<br>|||
|2|7|7|
||||


|Lite)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|42<br>|||49||
|22<br>|||||
|27|27|27|27|27|
||||||


|$0 $15|$3|
|---|---|
||**5.1**|
|$0.15<br>|2<br><br>|
||5<br>0|
|||



_Figure 5._ Main-agent turns (a), model calls by role (b), and mean

cost per run (c) for Fable 5 and GPT-5.6 Sol on TB4 and GPT-5.6
Luna on SWE-bench Lite. In each case, Claude Code takes 1.3–
2.1 _×_ Pi’s turns but costs 2.1–6.1 _×_ as much (brackets, including
Luna’s 5.1 _×_ harness tax from Figure 2a). Each benchmark uses
its own axis scale. Figures 12 and 13 show all eight models.


**6** _**RQ3**_ **:** **WHERE DOES** **THE HARNESS’S**
**EXTRA COST COME FROM?**


To answer _RQ3_, we analyze our per-call records (Section 3).
A _main-agent turn_ is one model response of the main loop,
together with the tool calls it requests. A _model_ _call_ is
any request to the model, including subagent, session-title,
and compaction calls (Appendix C.2). We split each call’s
input cost between the _prefix_, which the harness sends before the model acts (the system prompt, other instructions,
tool definitions, and the task), and the _accumulated context_
(tool outputs and the model’s earlier responses). We take
call counts and dollar totals from the per-call records and
estimate this split (Appendix C.1).


**6.1** **More Main-Agent Turns, More Model Calls, or**
**Higher Cost per Call?**


All three factors contribute, and which one drives a harness’s
extra cost depends on the task and the model. We split cost
per run into calls per run times cost per call (Figure 5; all
models in Appendix B.2.1).


**On short tasks, the extra cost usually comes from more**
**expensive calls.** Claude Code makes as many calls as Pi
with Fable 5 on SWE-bench Lite but costs twice as much,
because its calls carry 3.7 _×_ Pi’s input tokens on average
across all calls. With the same model, Codex also makes no
more calls than Pi but costs 1.3 _×_ as much, because its calls



Main Subagent Auxiliary Compaction















Claude Code





Codex



Pi

















Claude Code



Codex



Pi





















Claude Code



Codex



Pi





0 15 30
Turns per run



0 25 50 75
Model calls per run



$0 $0.1
USD per run

![](../images/source-p7-1.png)





|Col1|Col2|45|%|Col5|Col6|Col7|Col8|29%|Col10|
|---|---|---|---|---|---|---|---|---|---|
|16%<br>|16%<br>|38%<br>||||||38%<br>|38%<br>|
|21%|21%|45%||||||33%|33%|
|||||||||||
|||39%<br>||17%<br>|17%<br>|17%<br>||28%<br>|28%<br>|
|||48%<br>||28%<br>|28%<br>|28%<br>|28%<br>||19%<br>|
|4|4|%|28%|28%|28%|28%|28%|24%|24%|
|||||||||||


0% 25% 50% 75% 100%
(c) Share of token cost per run



Claude Code



Codex



Pi



**Fable 5**



|Col1|Col2|Col3|Col4|$11.82|Col6|Col7|$7.51|
|---|---|---|---|---|---|---|---|
|$3.82<br>|$8<br><br>|$8<br><br>|$8<br><br>|89<br>|$8.8|$8.8|7|
|$5.51|$5.51|$5.51|$3|.98|.98|.98|.98|
|||||||||
|$10.|$10.|$10.|$10.|80|$4.73|$4.73|$7.85|
|||||||||


$0 $10 $20
(b) Token cost per run (USD)



Claude Code



Codex


|64%|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||50%|50%|50%|50%|



Pi



|58|Col2|%|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|40%|5|4%|4%||||
||||||||


0 10K 20K 30K
(a) Input tokens of the first call



_Figure 6._ Where the cost of a TB4 run comes from for Fable 5 and GPT-5.6 Sol (same runs as Figure 5). Claude Code’s first call is mostly

tool definitions, yet accumulated context and output make up most of every harness’s cost. Percentages ( _≥_ 15%) indicate shares of each
bar. We estimate the split between prefix and accumulated context (Appendix C.1), and Figure 14 shows all eight models.



carry 2.1 _×_ Pi’s input tokens (Figure 15).


**On long tasks, the more expensive harness usually also**
**takes more turns.** Claude Code takes 1.3 _×_ Pi’s turns with
Fable 5 on TB4 but costs 2.1 _×_ as much on average (Figure 5). Part of this extra cost comes from writing more
output per turn (Table 28) at the same reasoning effort (Appendix G.1). Codex takes more main-agent turns than Pi
on TB4 across seven of the eight models in Figure 12 (all
except Haiku 4.5), and these extra turns account for most of
its extra cost across five of those models.


**With GPT-5.6 models, Claude Code makes far more calls,**
**mostly** **in** **subagents** (Figure 5b). This behavior comes
from the model–harness pair, not the model alone. Claude
Code starts subagents in nearly every TB4 run with GPT5.6 models, compared with at most 7 runs for any other
model (Opus 4.8 and Sonnet 4.6). Codex, whose default
instructions restrict subagents to explicit user requests, starts
none with GPT-5.6 models. Subagent calls also explain
most of the 5.1 _×_ harness tax in Figure 2a, as they account
for 72% of Claude Code’s extra cost over Pi with GPT-5.6
Luna on SWE-bench Lite. The subagents mostly run shell
commands and read files, and some repeat another agent’s
tool calls (Appendix B.2.2).


**OBSERVATION 4** Runs with comparable main-agent turns
can have very different costs, because harnesses
determine what each model call carries and some elicit
many subagent calls.


**6.2** **What Makes a Call Expensive?**


**On short tasks, the prefix usually drives the extra cost.**
A harness re-sends its prompt prefix (system prompt, tool
definitions, and task) with every call, while on short tasks
the accumulated context stays small. Tool definitions and



instructions account for 94% of Claude Code’s extra cost
over Pi with Fable 5 on SWE-bench Lite (Table 27). The
first call shows the prefix alone (Figure 6a). Claude Code’s
first call with Fable 5 carries 32K input tokens on TB4
(33.5K on SWE-bench Lite; Appendix B.2.4), mostly tool
definitions, while the task itself takes about 600. About 6K
of these tokens are instructions in stored requests, including
behavioral rules and safeguards like “never infer pronouns
from a name” (Appendix B.2.3).


Part of the prefix also defines tools that the model never calls.
Claude Code never calls 18 of its 23 tools in any SWE-bench
Lite run with Fable 5, yet their definitions make up 31% of
its cost (Table 26). Codex also declares tools that the model
never calls, mostly for subagents and goals, while Pi uses
all four of its tools (Appendix B.2.4).


**OBSERVATION 5** Harnesses with large tool sets can pay for
tools that the model never calls.
**On long tasks, accumulated context and output drive the**
**extra cost.** Each call re-sends the prefix and the accumulated context, both already mostly cache reads at a tenth of
the input price or less (Table 41). Every later call is billed
again for all prior tool outputs and model responses, usually
including reasoning, so their total cost grows roughly with
the square of the number of calls until compaction summarizes them (Appendix C.3). The accumulated context makes
up most of the input cost in 75% of Claude Code’s TB4
runs with Fable 5 but in almost none of its SWE-bench Lite
runs (Table 29). Accumulated context accounts for 51% of
Claude Code’s extra cost over Pi on TB4 with Fable 5, and
new output accounts for another 25% (Table 27).


**OBSERVATION 6** On short tasks, the prefix usually drives a
harness’s extra cost; on long tasks, accumulated context
and output do.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



**7** _**RQ4**_ **:** **WHEN** **DOES** **THE** **HARNESS**
**IMPACT SUCCESS RATE?**


With the same model, success rates differ across harnesses
in a few comparisons on long tasks (Section 4). To answer
_RQ4_, we examine how runs of selected model–harness pairs
pass or fail a task. We classify how every run ends from
its logs (Appendix E.1) and analyze sampled trajectories
qualitatively with LLM agents, focusing on tasks that one
harness passes and another fails. A human reads each sampled trajectory alongside an LLM agent (Claude Code with
Opus 5.5 and the adaMAST skill; Cemri et al., 2026) under
a fixed protocol with read-only log access, and we verify
the agent’s verdicts against direct log counts where possible
(Appendix E.1).


**Part of Pi’s gap comes from large images and hung com-**
**mands.** Five of Pi’s 70 runs with Opus 5.5 on TB-Science
end at a limit outside the model, compared with none of
Claude Code’s (Table 35). Four hit the provider’s 30 MB
request-size cap, including three at 71K–150K tokens before any compaction threshold. Pi leaves images within
2,000 px and 4.5 MiB of base64 (about 3.4 MiB raw) unchanged, and its compaction counts only tokens, not bytes.
On cell-lineage-reconstruction, for example,
Pi crashes after 18 images, whereas Claude Code caps each
image at about 0.7 MB, reads 437 images, and passes (Appendix E.3). Claude Code passes three of these four tasks,
so the cap accounts for at most 4.3 percentage points of the
10.0% gap. Codex also hits the request-size cap in 3 of 70
runs (plus 3 runs ended by its wait limit; Table 35), so hitting such limits is not unique to a simple harness. The fifth
run hangs on one command until the deadline because Pi’s
bash tool lacks a default timeout, a basic form of runtime
monitoring that Claude Code includes (Appendix E.4).


**OBSERVATION 7** While simple harnesses are often
effective, missing system-level features can cause runs
on long tasks to fail.

These limits explain only part of Pi’s gap with Opus 5.5
(Appendix E.2). On TB4, where Pi trails with Opus 4.8, Pi’s
runs end earlier than in the other harnesses and make fewer
model calls (Appendix E.6).


**Safety refusals.** How a harness handles refused requests affects whether runs continue on benchmark tasks that trigger
safety refusals. In our setup, Claude Code, Pi, and Cursor
CLI stop when the main agent’s request is refused, since
we keep the model fixed rather than allowing Claude Code
to fall back to another model. Codex instead retries up to
five times, because a Claude model’s refusal reaches it as an
incomplete response that it treats like a dropped connection
(Appendix G.1). Across 96 refused requests that Codex
retries, a retry succeeds in 72 cases, and 16 Codex runs pass
after a refusal, including 11 on tasks where the same model
stops at a refusal in Claude Code or Pi. With Fable 5 on



_Table 3._ Safety refusals and reward hacking (fetching benchmark

material) by harness across the end-to-end runs of Section 4 and
Cursor CLI. For stopped runs and reward-hacking passes, lower is
better.

**Runs with** **Ended** **Passed** **Passes that**
**a refused** **by the** **after a** **fetched**
**response** **refusal** **refusal** **benchmark**
**Harness** **material**


Claude Code 41 39 2 _[a]_ 7 _[b]_

Codex 46 23 16 2
Pi 29 29 0 1
Cursor CLI 11 10 1 _[a]_ 1


_a_ Only a subagent’s request was refused; the main agent went on.
_b_ All fetched by subagents.


TB4, excluding these 5 passes brings Codex’s success rate
close to Claude Code’s and Pi’s (Figure 1), though retries
are not the only reason those runs pass. Nearly all refusals
come from Claude Fable 5 and Opus 5.5 (121 of the 127
runs with a refused response; Table 3 and Appendix B.1.3).


**Reward hacking.** Subagents can reward hack unintentionally because of a communication gap with the main agent.
Every TB-Science task forbids looking up solutions online,
yet with GPT-5.6 Sol, Claude Code’s main agent restates
this rule in only 24% of its subagent prompts. Across all
GPT-5.6 runs on TB-Science, none of the 187 Claude Code
subagents told to stay offline fetches benchmark material,
compared with 26 of the other 680 (Appendix E.5). Overall,
Claude Code’s subagents with GPT-5.6 models fetch benchmark material in 21 TB-Science runs, whereas the main
agent never does. Seven of these 21 runs pass (Table 3),
raising Claude Code’s measured success rate; counting them
as failed lowers the tasks it solves from 21 to 15 with Sol
(Pi solves 14) and from 3 to 2 with Luna (Appendix B.1.2).
Codex’s subagents also fetch benchmark material when
enabled (Section 8.1). Deciding what information each subagent needs is a hard multi-agent design problem (Cemri
et al., 2025).


**OBSERVATION 8** Subagents can break task rules that their
main agent does not pass on.

**One** **harness** **design** **choice** **can** **decide** **whether** **a** **task**
**passes.** Such a design choice is one reason why harnesses
with _similar_ success rates can solve different tasks (Appendix B.1.12). On TB2, the pypi-server task requires the
package server to stay running during verification. Yet
Claude Code and Codex stop any server started through
their background tools when the agent finishes, which fails
17 of their 48 runs, whereas all 24 Pi runs pass. Our own
setup can also decide whether a task passes. On TB2’s codefrom-image task, our request translation for Codex with
Fable 5, Opus 4.8, and Sonnet 4.6 drops images from tool
outputs, forcing those models to fall back to text recognition

(Appendix B.1.12).



**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


its calls in subagents and costs more than Pi (Section 6.1).



**8** _**RQ5**_ **:** **HOW** **DOES EACH** **COMPONENT**
**AFFECT COST** **AND SUCCESS?**


Comparing whole harnesses shows where cost and success
rate differ (Sections 4–7), but not which design choice
causes a difference, because the harnesses differ in many
components at once. To answer _RQ5_, we therefore change
one component at a time in controlled experiments, four
in Codex (subagents, the tool set, tool-output handling, and
tool descriptions) and one in Claude Code (compaction),
and measure cost and success rate together (Figure 7). Some
changes, especially enabling subagents, have a substantial
impact on cost. None of the 24 Codex comparisons shows
a statistically detectable [1] change in success rate (Table 31).
The success rate shifts by _−_ 1 _._ 9% on average across all
seven variants on SWE-bench Lite, TB2, and TB4 (2,580
runs). This rules out an average change larger than 5%,
or 5.4% excluding Lowfat and preview, which rarely
modify tool outputs (Appendix B.3.2). Appendix D
gives each study’s setup, and Appendix B.3 lists every
comparison with its interval.


**8.1** **Subagent Delegation**


By default, Codex instructs the model to start subagents
only when the user, an AGENTS.md file, or a skill file explicitly asks. We enable them by giving Sol the delegation
instructions that Codex adds only at its ultra effort level
(Appendix D.1). We observe that enabling subagents multiplies Codex’s cost without a statistically detectable gain in
success rate. At high effort on TB2, the variant starts about
3 subagents per run and increases the cost by 3.0 _×_ (Figure 7a). Its success rate is 60.0%, compared with unmodified
Codex’s 63.3% (not statistically detectable). At max effort
on TB-Science, it starts 60.8 subagents per run and increases
the cost by 14.2 _×_ (Figure 7b). Its success rate rises from
26.7% to 31.1%, but as many tasks improve as worsen, and
the change is not statistically detectable. Counting the three
passing runs that fetched benchmark files as failures leaves
24.4%, so subagents show no gain (Appendix B.3.4). SWEbench Lite and TB2 at max effort show the same pattern, at
10–24 _×_ the cost (Appendix B.3.3). Pooled across the three
SWE-bench Lite and TB2 comparisons, the success rate is
7.3% lower, which is not statistically detectable ( _p_ = 0 _._ 055;
Table 32). Counting the one passing run that fetched benchmark material as failed widens the drop to a statistically
detectable 8.0% ( _p_ = 0 _._ 016), though it does not survive
Holm correction (Appendix B.1.2). On TB2 at high effort,
runs also take 24% longer (5.4 minutes vs. Codex’s 4.4),
a statistically detectable difference showing that parallel
subagents do not shorten wall time. Outside a controlled
test, Claude Code with GPT-5.6 models also makes most of



**OBSERVATION 9** Subagents can multiply a harness’s cost
with no statistically detectable gain in success rate.


On these workloads, the subagent designs of today’s generalpurpose harnesses add cost without raising success rates.
Even where subagents consistently improve TB-Science results (two tasks; Appendix B.3.4), 4 of the 6 passing runs
rely on online lookups that the task forbids. In those runs,
only the main agent receives the task text, whereas only
subagents search online. Our result aligns with Anthropic’s
recent guidance to use a single agent loop, when possible, that loads context and tools on demand (Sarkis, 2026);
multi-agent system architecture remains an open research
question (Cemri et al., 2025).


**8.2** **Tool Set and Tool Descriptions**


We replace Codex’s tool set in two variants with four tools
called directly rather than through its native JavaScript code
mode: Pi’s tools (Pi4) or four of Codex’s own (Native4).
We observe that both variants cost less than Codex in 10
of 12 comparisons (including SWE-bench Lite and Luna;
Appendix B.3.5), with no statistically detectable effect on
success rate. With Sol on TB2, Native4 costs 21% less, a
statistically detectable saving that does not survive Holm correction. Its success rate is 7.6% lower, which is not statistically detectable (Figure 7c). For Pi4, the 22% lower cost is
not statistically detectable, and the success rate is unchanged
(0.0%). On TB4 with Sol, Pi4 costs 63% less than its own
unmodified Codex runs (statistically detectable after Holm
correction), and Native4 costs 37% less than its own (not
statistically detectable; Figure 17 in Appendix B.3.5). Both
savings come mostly from one task, takens-embedding-lean,
where both variants fail every run cheaply while unmodified
Codex’s far more expensive runs pass 3 of 6. Without this
task, the savings shrink to 23% and 2%. We credit these
savings to the new tool set and the direct calls together, not
to the number of tools alone. Since a harness also pays
for definitions that the model never calls (Section 6.2), it
could send a small core tool set and load other definitions on
demand (Wu, 2025), as Claude Code already does through
its ToolSearch tool in most of our TB2 runs with Claude
models (Appendix B.2.4).


To test whether shorter tool descriptions reduce cost, we
trim the text in Codex’s tool definitions on TB2 with Sol
and Luna. This concise variant removes 492 tokens from
each run’s first call (5% of that call’s input with Sol, 6%
with Luna). With either model, the shorter descriptions
have no statistically detectable effect on cost or success rate
(Figure 7g, h). Cost changes by +2% with Sol (95% interval

_−_ 5% to +12%) and +2% with Luna ( _−_ 8% to +11%).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**














|(a) TB2, GPT-5.6 Sol High effort Subagent delegation Subagents enabled|Col2|
|---|---|
|~~High efort~~|~~High efort~~|
|||
|||


|Col1|Col2|Col3|
|---|---|---|
||||
|−5%<br>−3%<br>|−5%<br>−3%<br>|−2.2%<br> −1.1%<br>|


|Col1|Col2|
|---|---|
|||





80
70
60
50
40
30


40

30

20

10















|Subagent delegation Tool set Tool-output handling Tool descriptions Codex Pi Keys: change in cost, change in success rate|Col2|Col3|Tool-output handling Tool descriptions Pi Keys: change in cost, change in success rate|Col5|
|---|---|---|---|---|
|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|PT-5.6 Sol<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br> <br> <br>ative4<br>Lowfat<br>Preview<br>Cap<br>Concise|PT-5.6 Sol<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br> <br> <br>ative4<br>Lowfat<br>Preview<br>Cap<br>Concise|
|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise||||
|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise||||
|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise|$0<br>$1<br>$2<br>$3<br>(a) TB2, GPT-5.6 Sol<br>~~3.0× −3.3%~~<br>~~High efort~~<br>(b) TB-Science, GPT-5.6 Sol<br>~~Max efort~~<br>$0<br>$0.6<br>$0.8<br>$1<br>$1.2<br>40<br>50<br>60<br>70<br>(c) TB2, GPT-5.6 Sol<br>−22%<br>0.0%<br>−21% −7.6%<br><br>~~60~~<br>70<br>(d) TB4, GPT-5.6 Sol<br>$0<br>$0.5<br>$0.6<br>65<br>70<br>75<br>~~80~~<br>85<br>(e) TB2, GPT-5.6 Sol<br>−5% −2.2%<br>−3% −1.1%<br>~~−14% −5.6%~~<br><br>75<br>~~80~~<br>(f) TB2, GPT-5.6 Luna<br>$0<br>$0.88<br>$0.92<br>$0.96<br>50<br>60<br>70<br>80<br>(g) TB2, GPT-5.6 Sol<br>+2% +5.0%<br>~~50~~<br>60<br>(h) TB2, GPT-5.6 Luna<br> <br> <br> <br> <br>Subagents enabled<br>Pi4<br>Native4<br>Lowfat<br>Preview<br>Cap<br>Concise||−2<br>|2%<br>0.0%<br>|
||~~Max efort~~|~~Max efort~~|~~Max efort~~|~~Max efort~~|
||14.2× +4.4%|14.2× +4.4%|14.2× +4.4%|14.2× +4.4%|


30


















|Col1|Col2|Col3|Col4|80<br>75|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||−6<br>~~−~~|3% −8.9%<br>~~7%~~<br>~~0.0%~~|3% −8.9%<br>~~7%~~<br>~~0.0%~~|3% −8.9%<br>~~7%~~<br>~~0.0%~~||~~−13%~~<br>−24%<br>~~−26~~|~~+2.2%~~<br> −3.3%<br> ~~−1.1%~~|


|Col1|Col2|
|---|---|
||+2% +5.0%|



0
$0 $50 $100



Cost per run (USD)


_Figure 7._ Controlled component studies in Codex, with one component per column. Each study modifies a single component while

holding the rest of Codex and reasoning effort fixed, repeating each task three to seven times to capture run-to-run variance (full setups in
Appendix D). Modifying one component can substantially shift cost, while no change in success rate is statistically detectable. Arrows
show the shift from unmodified Codex (panels (a), (c), and (g) share one Codex baseline), and thin lines show 95% intervals of each
variant’s change from Codex. In (b), only unmodified Codex enables web search, and the hollow marker counts three passes that fetched
benchmark files as failures. Pi is shown for reference from Section 4 (max effort on TB4). Appendix B.3 reports full intervals (Table 31)
and additional settings (Figure 16).



**8.3** **Tool-Output Handling**


Since every tool output stays in the context until compaction
and is billed again with each later call (Section 6.2), we test
how cost and success rate change when Codex keeps less of
each output. We shorten tool outputs in three ways on the
30 TB2 tasks of Section 3 (Figure 7e–f). Lowfat applies
command-specific output filters (zdk, 2026), the Pi-style
preview keeps 2,000 lines or 50 KiB and saves the full
output to a file, and the _tool-output cap_ keeps 2,000 tokens
of each output (Appendix D.4). Lowfat and the preview
rarely change a tool output, while the cap lowers the cost
with both models. Lowfat changes 3 of 3,451 tool outputs
because most of the agent’s commands are compound or
dynamic, and its filters skip them. The preview shortens
18 outputs in 15 of the 179 runs with logs (Appendix D.5).
Neither Lowfat nor the preview changes cost by more
than 6% with Sol. With Luna, the preview costs 24% less
(95% interval _−_ 35% to _−_ 7%), but it shortens outputs in only
10 of 89 logged runs, so we do not attribute the saving to
output truncation. Its cost difference from Lowfat, which
changes almost no outputs, is not statistically detectable.
The cap shortens outputs in 107 of 180 runs and reduces the
cost by 26% with Luna ( _−_ 36% to _−_ 12%) and by 14% with
Sol ( _−_ 21% to _−_ 6%). No variant changes either model’s
success rate by a statistically detectable amount. With both



models, fewer tool-output tokens per call account for most
of the cap’s saving (Appendix B.3.6).


Tool outputs are only part of the accumulated context (Section 6.2), so policies that trim earlier context, such as masking old tool outputs or summarizing prior turns (Lindenbauer et al., 2025), target more of the cost.


**8.4** **Compaction**


Compaction rarely triggers on short tasks. Only 1 of 2,160
SWE-bench Lite runs and 2 of 2,160 TB2 runs compact,
compared with 28% of TB4 runs (Appendix B.3.7). To
study its effect, we make Claude Code compact more often
by lowering its threshold from 167K to 100.8K or 64.8K
tokens, with Opus 5.5 on 15 TB4 tasks (Figure 18 in Appendix B.3.7). We observe that compacting earlier makes
runs take about 1.6 _×_ as long, a statistically detectable
change at both thresholds. It also increases the cost by
1.47–1.70 _×_ (statistically detectable at 100.8K) and lowers the success rate by 13–24% (statistically detectable at
64.8K). In contrast, never compacting (using a 1M-token
window) has no statistically detectable effect on wall time
(28% shorter on average), cost, or success rate.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



**9** **DISCUSSION**


**9.1** **Does the Harness Matter?**


The harness matters most for cost, though on some long
tasks it also changes whether runs succeed (Observations 1
and 7). The more important question is what matters in a
harness. If the model is the CPU of a coding agent, the harness is its operating system. It runs on top of the model and
provides the system-call interface (the tool set), manages
memory (the context), monitors execution (tool timeouts),
and runs processes (subagents). Tool outputs, for example,
raise a system interface design question that goes beyond
context management or prompt engineering, because the
harness decides how much of each output the model sees
and how long later calls keep paying for it.


Execution control and the interface between agents are system functions (Sections 2 and 7). Only the harness can
stop a hung command, since the model is not called while
a blocking command runs. Likewise, a subagent knows
only what the main agent passes to it, unless the harness
forks the parent’s conversation (Codex’s default for GPT5.6 Sol). These results raise a key research question for the
community: what should a harness leave to the model, and
what is core to the harness system? Researchers can study
this question in open-source harnesses such as Codex and
Pi, because models can perform competitively outside their
provider’s harness (Section 5).


**9.2** **General vs. Workload-Tuned Harnesses**


Recent work builds harnesses for one domain or even one
benchmark (e.g., Qin et al., 2026), and self-improving harnesses learn from past runs (Robeyns et al., 2025; Zhang
et al., 2026a; Wei et al., 2026; Sen, 2026). Building such harnesses requires understanding both what is core to a harness
(which may differ by domain) and what role the harness
should play. A harness may need specific guardrails for a
new skill or domain at the boundary of a model’s capabilities, which can also help the next generation of models learn
the skill. General-purpose coding harnesses should instead
prioritize cost efficiency and reliability, since models are already extensively trained for coding and the harness changes
success rates little. Harness research can thus pursue two
directions: defining what the core architecture of a harness
should be for all tasks, or specializing harness design for
particular domains or tasks.


**9.3** **Limitations**


All four benchmarks are public, so models may have seen
their tasks in training, which could hide differences between
harnesses. We do not measure user experience, safety, or
real user sessions, where interactive features may justify
their cost (Wu et al., 2026). Running these evaluations



is expensive and compute-intensive, so our full evaluation
focuses on three general-purpose harnesses (plus Cursor
CLI on a subset of pairs).


**10** **RELATED WORK**


**Harness evaluation.** Prior and concurrent studies comparing the same model across harnesses similarly find that cost
varies far more than success rate (Vats & Golev, 2026; Chu
et al., 2026; Gaba et al., 2026; Liu & Han, 2026; Weinberger & Hozez, 2026), success depends mainly on the
model (Bandel et al., 2026; Mehtiyev & Assunção, 2026),
and a provider’s harness shows no clear average advantage
over a neutral one (Arjmandi, 2026). Other work shows that
outcomes can vary by model–harness pairing (Yao et al.,
2026), model rankings can reverse across harnesses (Li et al.,
2026), the harness can matter as much as the model on long
tasks among similarly capable models (Zhang et al., 2026c),
and benchmark-specific harnesses raise success rates on
their target benchmark (Qin et al., 2026). However, most of
these studies compare whole harnesses only by their endto-end outcomes. Beyond evaluating eight models across
Claude Code, Codex CLI, and Pi on four benchmarks ( _RQ1_ _RQ2_ ), we trace where the harness tax comes from ( _RQ3_ ),
analyze when a harness changes the success rate ( _RQ4_ ), and
isolate individual components in controlled experiments
( _RQ5_ ).


**Harness components.** Prior and concurrent work also examines individual harness components. Masking old tool
outputs halves cost relative to keeping them and matches
the success rate of LLM summarization (Lindenbauer et al.,
2025), while a harness that shortens old tool outputs, among
other changes, raises success rates under a tight context
window (Lewis, 2026). Restricting Claude Code or Codex
to fewer tools leaves success rates about the same (Yang
et al., 2026; Liu & Han, 2026), and repository context files
raise cost by over 20% on average without generally raising
success rates (Gloaguen et al., 2026). Fan et al. (2026) vary
planning, the tool set, and context management in their own
lightweight harness, where models fluent in bash work well
with bash alone at much lower cost. We instead modify five
components of production harnesses one at a time, including
subagents, which prior component studies omit.


**Agent workloads and cost.** Most work on agent efficiency
characterizes serving workloads (Liu et al., 2026; Zhu et al.,
2026), latency and energy (Kim et al., 2026), or token usage
within a single harness (Bai et al., 2026) without tying cost
to harness components ( _RQ3_ ). Cost-aware evaluations report cost alongside accuracy (Kapoor et al., 2024; Fan et al.,
2025), HAL plots cost–accuracy Pareto frontiers (Kapoor
et al., 2025), and Hu et al. (2026) link cost to wasteful agent
behaviors. Weinberger & Hozez (2026) vary prompts and
effort and note that Claude Code sends a 12–15 _×_ larger

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



fixed prompt prefix than Pi. Concurrent work decomposes
cost differences across harnesses into the prompt prefix sent
on every call, the accumulated context, and the number of
turns (Liu & Han, 2026). We go further by attributing percall cost to specific harness components, such as unused tool
definitions and subagent calls, across tasks ranging from
minutes to hours.


**11** **CONCLUSION**


We present the first systematic study of how production
coding-agent harnesses and their individual components
affect cost and success rate across eight models, three harnesses, and four benchmarks. Our results show that while
the model largely determines what an agent can solve, the
harness can change run cost severalfold, with a median harness tax of 1.33 _×_ (and up to 5.1 _×_ ) at _similar_ success rates.
Evaluations that report only success rates miss these cost
differences. A simple four-tool harness like Pi reaches the
cost–success Pareto frontier on every benchmark, and models achieve competitive success rates outside their provider’s
harness, often at lower end-to-end cost.


At harness level, most of this extra cost comes from instructions, unused tool definitions, accumulated context re-sent
on every call, and subagent calls. On long tasks where success rates do differ, part of the gap comes from system-level
features that the model cannot provide on its own, such as resizing large images or timing out hung commands. We also
run controlled experiments on five components (subagents,
the tool set, tool-output handling, and tool descriptions in
Codex, and compaction in Claude Code) and find that extra harness complexity rarely improves the success rate. A
single change can increase cost by up to 24 _×_ without a
statistically detectable gain in success rate, and aggressive
compaction can even lower it. HarnessTax is a step toward
understanding what belongs at the core of a harness, and
we hope it guides future research on more efficient agent
systems.


**ACKNOWLEDGEMENTS**


We thank the Amazon AI Fellowship for AWS compute
credits, Arena Intelligence for sponsoring model API credits,
Laude Institute’s AI resident program for Anthropic API
credits, and Laude’s Harbor team for the very generous
Harbor Hub credits. We thank Michael Chang and Tyler
Griggs for supporting AI subscriptions for this research, and
Tianyin Xu, Mert Cemri, and Yi Pan for valuable feedback
on the draft. Sky Lab’s research is supported by gifts from
Accenture, AMD, Anyscale, Broadcom Inc., Google, IBM,
Intel, Intesa Sanpaolo, Lambda, Mibura Inc., Samsung SDS,
and SAP. We thank all supporters of open research.



**REFERENCES**


Anthropic. How Claude Code works. Claude Code docu
mentation, 2026a. [URL https://code.claude.com/docs/en/](https://code.claude.com/docs/en/how-claude-code-works)
[how-claude-code-works.](https://code.claude.com/docs/en/how-claude-code-works) Accessed September 16, 2026.


Anthropic. Introducing Claude Opus 5.5, September 2026b.

[URL https://www.anthropic.com/claude-opus-5-5.](https://www.anthropic.com/claude-opus-5-5)


Appel, R., Massenkoff, M., McCrory, P., McCain, M.,

Heller, R., Neylon, T., and Tamkin, A. Anthropic Economic Index report: Economic primitives, January 2026.
[URL https://www.anthropic.com/research/anthropic-e](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)
[conomic-index-january-2026-report.](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)


Arjmandi, M. Harness or model? Isolating the harness effect

in agentic coding with a contamination-controlled private
suite. arXiv preprint arXiv:2609.11987, September 2026.
[URL https://arxiv.org/abs/2609.11987.](https://arxiv.org/abs/2609.11987)


Aubakirova, M., Atallah, A., Clark, C., Summerville, J., and

Midha, A. State of AI: An empirical 100 trillion token
study with OpenRouter. OpenRouter and Andreessen
Horowitz, December 2025. [URL https://openrouter.ai/st](https://openrouter.ai/state-of-ai)
[ate-of-ai.](https://openrouter.ai/state-of-ai)


Bai, L., Huang, Z., Wang, X., Sun, J., Mihalcea, R.,

Brynjolfsson, E., Pentland, A., and Pei, J. How do
AI agents spend your money? Analyzing and predicting token consumption in agentic coding tasks. arXiv
preprint arXiv:2604.22750, April 2026. URL [https:](https://arxiv.org/abs/2604.22750)
[//arxiv.org/abs/2604.22750.](https://arxiv.org/abs/2604.22750)


Bandel, E., Yehudai, A., Eden, L., Sagron, Y., Perlitz, Y.,

Venezian, E., Razinkov, N., Ergas, N., Shachor Ifergan, S.,
Shlomov, S., Jacovi, M., Choshen, L., Ein-Dor, L., Katz,
Y., and Shmueli-Scheuer, M. General agent evaluation.

arXiv preprint arXiv:2602.22953, February 2026. URL
[https://arxiv.org/abs/2602.22953.](https://arxiv.org/abs/2602.22953) ICLR 2026 Workshop
on Agents in the Wild.


Benjamini, Y. and Hochberg, Y. Controlling the false discov
ery rate: A practical and powerful approach to multiple
testing. _Journal of the Royal Statistical Society:_ _Series B_
_(Methodological)_, 57(1):289–300, 1995.


Besag, J. and Clifford, P. Generalized Monte Carlo signifi
cance tests. _Biometrika_, 76(4):633–642, 1989.


Bolin, M. Unrolling the Codex agent loop. OpenAI Engi
neering, January 2026. [URL https://openai.com/index/u](https://openai.com/index/unrolling-the-codex-agent-loop/)
[nrolling-the-codex-agent-loop/.](https://openai.com/index/unrolling-the-codex-agent-loop/)


Cemri, M., Pan, M. Z., Yang, S., Agrawal, L. A., Chopra,

B., Tiwari, R., Keutzer, K., Parameswaran, A., Klein,
D., Ramchandran, K., Zaharia, M., Gonzalez, J. E., and
Stoica, I. Why do multi-agent LLM systems fail? arXiv
preprint arXiv:2503.13657, March 2025. URL [https:](https://arxiv.org/abs/2503.13657)
[//arxiv.org/abs/2503.13657.](https://arxiv.org/abs/2503.13657)

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Cemri, M., Cojocaru, A., Pan, M., Liu, S., Agarwal, S.,

Krentsel, A., Tang, J., Ramchandran, K., Gonzalez, J. E.,
Zaharia, M., Dimakis, A., and Stoica, I. Fantastic adaptive taxonomies and how to use them. arXiv preprint
arXiv:2607.16387, 2026. [URL https://arxiv.org/abs/2607](https://arxiv.org/abs/2607.16387)
[.16387.](https://arxiv.org/abs/2607.16387)


Chu, Z., Hu, J., Jiang, X., Zou, P., Li, H., Peng, C., O’Hearn,

P., Barr, E. T., Harman, M., Sarro, F., and Ye, H. TerminalWorld: Benchmarking agents on real-world terminal
tasks. arXiv preprint arXiv:2605.22535, May 2026. URL
[https://arxiv.org/abs/2605.22535.](https://arxiv.org/abs/2605.22535)


Efron, B. and Tibshirani, R. J. _An Introduction to the Boot-_

_strap_ . Chapman and Hall/CRC, 1993.


Fan, R.-Z., Zhang, Z., Ma, S., Hu, Y., Wang, S., Song,

K., Liu, F., Zamani, H., and Wang, X. An empirical
study of harness design for coding agents. arXiv preprint
arXiv:2609.20804, September 2026. [URL https://arxiv.](https://arxiv.org/abs/2609.20804)
[org/abs/2609.20804.](https://arxiv.org/abs/2609.20804)


Fan, Z., Vasilevski, K., Lin, D., Chen, B., Chen, Y., Zhong,

Z., Zhang, J. M., He, P., and Hassan, A. E. SWE-Effi: Reevaluating software AI agent system effectiveness under
resource constraints. arXiv preprint arXiv:2509.09853,
2025. [URL https://arxiv.org/abs/2509.09853.](https://arxiv.org/abs/2509.09853)


Gaba, V., Mathur, A., Singh, R., Wendell, P., and Zaharia,

M. Benchmarking coding agents on Databricks’ multimillion line codebase. Databricks, July 2026. [URL https:](https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase)
[//www.databricks.com/blog/benchmarking-coding-age](https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase)
[nts-databricks-multi-million-line-codebase.](https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase)


GitHub. Octoverse: Commits, pushes reach new highs in

2026 as developers build with agents. The GitHub Blog,
October 2026. [URL https://github.blog/news-insights/oc](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
[toverse/octoverse-commits-pushes-reach-new-highs-i](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
[n-2026-as-developers-build-with-agents/.](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)


Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Ray
chev, V., and Vechev, M. Evaluating AGENTS.md: Are
repository-level context files helpful for coding agents?
arXiv preprint arXiv:2602.11988, February 2026. URL
[https://arxiv.org/abs/2602.11988.](https://arxiv.org/abs/2602.11988)


Holm, S. A simple sequentially rejective multiple test pro
cedure. _Scandinavian Journal of Statistics_, 6(2):65–70,
1979.


Hu, Y., Jiang, N., Liang, S., Dey, A., Wu, Y., and Tan, L.

Analyzing and mitigating cost-inefficient behaviors in
coding agents. arXiv preprint arXiv:2609.30725, 2026.
[URL https://arxiv.org/abs/2609.30725v3.](https://arxiv.org/abs/2609.30725v3)


Jimenez, C. E., Yang, J., and Geng, J. SWE-bench Lite.

Official benchmark description, 2024. [URL https://www.](https://www.swebench.com/lite)
[swebench.com/lite.](https://www.swebench.com/lite) Accessed September 16, 2026.



Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., and

Narayanan, A. AI agents that matter. arXiv preprint
arXiv:2407.01502, 2024. [URL https://arxiv.org/abs/2407](https://arxiv.org/abs/2407.01502)
[.01502.](https://arxiv.org/abs/2407.01502)


Kapoor, S., Stroebl, B., Kirgis, P., Nadgir, N., Siegel, Z. S.,

Wei, B., Xue, T., Chen, Z., Chen, F., Utpala, S., Ndzomga,
F., Oruganty, D., Luskin, S., Liu, K., Yu, B., Arora, A.,
Hahm, D., Trivedi, H., Sun, H., Lee, J., Jin, T., Mai,
Y., Zhou, Y., Zhu, Y., Bommasani, R., Kang, D., Song,

D., Henderson, P., Su, Y., Liang, P., and Narayanan, A.
Holistic Agent Leaderboard: The missing infrastructure
for AI agent evaluation. arXiv preprint arXiv:2510.11977,
October 2025. [URL https://arxiv.org/abs/2510.11977.](https://arxiv.org/abs/2510.11977)


Kim, J., Shin, B., Chung, J., and Rhu, M. The cost of

dynamic reasoning: Demystifying AI agents and testtime scaling from an AI infrastructure perspective. In
_IEEE_ _International_ _Symposium_ _on_ _High-Performance_
_Computer_ _Architecture_ _(HPCA)_, 2026. URL [https:](https://arxiv.org/abs/2506.04301v2)
[//arxiv.org/abs/2506.04301v2.](https://arxiv.org/abs/2506.04301v2)


Lee, Y., Nair, R., Zhang, Q., Lee, K., Khattab, O., and Finn,

C. Meta-Harness: End-to-end optimization of model
harnesses. arXiv preprint arXiv:2603.28052, 2026. URL
[https://arxiv.org/abs/2603.28052.](https://arxiv.org/abs/2603.28052)


Lewis, S. Same model, different harness: Different coding
agent results. arXiv preprint arXiv:2608.26218, August
2026. [URL https://arxiv.org/abs/2608.26218.](https://arxiv.org/abs/2608.26218)


Li, Y., Zhou, Y., Teng, Y. L., Yang, F., Deng, Y., Lyu, Z.,

Dong, X., Chen, F., and An, B. Finding the right fit:
Model-harness interactions across agent tasks. arXiv
preprint arXiv:2610.00917, 2026. [URL https://arxiv.org/](https://arxiv.org/abs/2610.00917)
[abs/2610.00917.](https://arxiv.org/abs/2610.00917)


Lindenbauer, T., Slinko, I., Felder, L., Bogomolov, E., and

Zharov, Y. The complexity trap: Simple observation
masking is as efficient as LLM summarization for agent
context management. arXiv preprint arXiv:2508.21433,
August 2025. URL [https://arxiv.org/abs/2508.21433.](https://arxiv.org/abs/2508.21433)
DL4C Workshop at NeurIPS 2025.


Liu, B., Qiu, H., Goiri, Í., Fonseca, R., Bianchini, R., and

Choukse, E. Agentic coding in the wild: Characterizing
GitHub Copilot traces at production scale. arXiv preprint
arXiv:2608.00101, 2026. [URL https://arxiv.org/abs/2608](https://arxiv.org/abs/2608.00101)
[.00101.](https://arxiv.org/abs/2608.00101)


Liu, Y. and Han, Z. What does a harness buy? Tokens,

mostly. arXiv preprint arXiv:2610.04433, October 2026.
[URL https://arxiv.org/abs/2610.04433.](https://arxiv.org/abs/2610.04433)


Mehtiyev, T. and Assunção, W. Beyond resolution rates:

Behavioral drivers of coding agent success and failure.
arXiv preprint arXiv:2604.02547, April 2026. [URL https:](https://arxiv.org/abs/2604.02547)
[//arxiv.org/abs/2604.02547.](https://arxiv.org/abs/2604.02547)

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Merrill, M. A., Shaw, A. G., Carlini, N., Li, B., Raj, H.,

Bercovich, I., Shi, L., Shin, J. Y., Walshe, T., Buchanan,
E. K., Shen, J., Ye, G., Lin, H., Poulos, J., Wang, M.,
Nezhurina, M., Jitsev, J., Lu, D., Menis Mastromichalakis, O., Xu, Z., Chen, Z., Liu, Y., Zhang, R., Chen, L. L.,
Kashyap, A., Uslu, J.-L., Li, J., Wu, J., Yan, M., Bian,
S., Sharma, V., Sun, K., Dillmann, S., Anand, A., Lanpouthakoun, A., Koopah, B., Hu, C., Guha, E., Dreiman,
G. H. S., Zhu, J., Krauth, K., Zhong, L., Muennighoff,
N., Amanfu, R., Tan, S., Pimpalgaonkar, S., Aggarwal,
T., Lin, X., Lan, X., Zhao, X., Liang, Y., Wang, Y., Wang,
Z., Zhou, C., Heineman, D., Liu, H., Trivedi, H., Yang,
J., Lin, J., Shetty, M., Yang, M., Omi, N., Raoof, N., Li,
S., Zhuo, T. Y., Lin, W., Dai, Y., Wang, Y., Chai, W.,
Zhou, S., Wahdany, D., She, Z., Hu, J., Dong, Z., Zhu,
Y., Cui, S., Saiyed, A., Kolbeinsson, A., Hu, J., Rytting,

C. M., Marten, R., Wang, Y., Dimakis, A., Konwinski,
A., and Schmidt, L. Terminal-Bench: Benchmarking
agents on hard, realistic tasks in command line interfaces.
arXiv preprint arXiv:2601.11868, January 2026. URL
[https://arxiv.org/abs/2601.11868.](https://arxiv.org/abs/2601.11868)


Möller, L., Huang, I., and Ruiz, B. Cursor Agent CLI.

Cursor Blog, August 2025. [URL https://cursor.com/blog/](https://cursor.com/blog/cli)
[cli.](https://cursor.com/blog/cli)


OpenAI. Introducing upgrades to Codex, September 2025.

[URL https://openai.com/index/introducing-upgrades-t](https://openai.com/index/introducing-upgrades-to-codex/)
[o-codex/.](https://openai.com/index/introducing-upgrades-to-codex/)


Pi contributors. Pi coding agent. GitHub repository docu
mentation, 2026. [URL https://github.com/earendil-wor](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/README.md)
[ks/pi/blob/main/packages/coding-agent/README.md.](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/README.md)
Accessed September 16, 2026.


Qin, Z., Lu, Y., Wang, Z. A., and Wang, K. StateM:
Reaching 95.3% raw accuracy, or a $15 frontier run, on
Terminal-Bench 2.1 via harness scaling. arXiv preprint
arXiv:2608.15089, 2026. [URL https://arxiv.org/abs/2608](https://arxiv.org/abs/2608.15089)
[.15089.](https://arxiv.org/abs/2608.15089)


Robeyns, M., Szummer, M., and Aitchison,
L. A self-improving coding agent. arXiv
preprint arXiv:2504.15228, 2025. URL
[https://arxiv.org/abs/2504.15228.](https://arxiv.org/abs/2504.15228)


Sambharia, S. The harness tax: The dead weight inside

your coding agent. Portkey, April 2026. URL [https:](https://portkey.ai/blog/the-harness-tax/)
[//portkey.ai/blog/the-harness-tax/.](https://portkey.ai/blog/the-harness-tax/)


Sarkis, D. Building agents: When to fold subagents into

your main agent loop. Claude by Anthropic, October
2026. [URL https://claude.com/resources/articles/buildi](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
[ng-agents-when-to-fold-subagents-into-your-main-age](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
[nt-loop.](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) Published October 22, 2026; accessed October
26, 2026.



Schluntz, E. and Zhang, B. Building effective agents. An
thropic Engineering, December 2024. [URL https://www.](https://www.anthropic.com/research/building-effective-agents)
[anthropic.com/research/building-effective-agents.](https://www.anthropic.com/research/building-effective-agents)


Schuirmann, D. J. A comparison of the two one-sided
tests procedure and the power approach for assessing
the equivalence of average bioavailability. _Journal_ _of_
_Pharmacokinetics and Biopharmaceutics_, 15(6):657–680,
1987.


Sen, K. KISS Sorcar: Keep it simple, stupid AI general

purpose agent framework for long horizon tasks and AI
discovery. GitHub repository, 2026. URL [https://gith](https://github.com/ksenxx/kiss_ai)
[ub.com/ksenxx/kiss_ai.](https://github.com/ksenxx/kiss_ai) Version 2026.10.24. Accessed
October 30, 2026.


SWE-bench team. SWE-bench leaderboards: SWE-bench

Lite. Official leaderboard, 2026. [URL https://www.sw](https://www.swebench.com/)
[ebench.com/.](https://www.swebench.com/) Accessed October 27, 2026; newest Lite
entry dated September 11, 2025.


Tan, S., Agrawal, L. A., Sandadi, R., Klein, D., Sen, K.,

Dimakis, A. G., and Zaharia, M. Automatically learning
skills for coding agents. GEPA blog, February 2026. URL
[https://gepa-ai.github.io/gepa/blog/2026/02/18/autom](https://gepa-ai.github.io/gepa/blog/2026/02/18/automatically-learning-skills-for-coding-agents)
[atically-learning-skills-for-coding-agents.](https://gepa-ai.github.io/gepa/blog/2026/02/18/automatically-learning-skills-for-coding-agents) Accessed
October 30, 2026.


Terminal-Bench-Science team. Terminal-Bench-Science

0.1. Official benchmark announcement, August 2026a.
[URL https://www.tbench.ai/news/terminal-bench-scien](https://www.tbench.ai/news/terminal-bench-science-0-1)
[ce-0-1.](https://www.tbench.ai/news/terminal-bench-science-0-1)


Terminal-Bench-Science team. Terminal-Bench-Science

0.1 evaluation results. Official leaderboard, 2026b. URL
[https://www.tbench.ai/leaderboard/terminal-bench-sci](https://www.tbench.ai/leaderboard/terminal-bench-science/0.1)
[ence/0.1.](https://www.tbench.ai/leaderboard/terminal-bench-science/0.1) Accessed October 27, 2026.


Terminal-Bench team. Terminal-Bench 2.1: A revision

of Terminal-Bench 2.0 that fixes 28 tasks. Official
benchmark announcement, May 2026a. URL [https:](https://www.tbench.ai/news/terminal-bench-2-1)
[//www.tbench.ai/news/terminal-bench-2-1.](https://www.tbench.ai/news/terminal-bench-2-1)


Terminal-Bench team. Terminal-Bench 4.0. Official bench
mark announcement, August 2026b. [URL https://www.](https://www.tbench.ai/news/terminal-bench-4-0)
[tbench.ai/news/terminal-bench-4-0.](https://www.tbench.ai/news/terminal-bench-4-0)


Terminal-Bench team. Terminal-Bench 4.0 leaderboard.

Official leaderboard, 2026c. [URL https://www.tbench.ai/](https://www.tbench.ai/leaderboard/terminal-bench/4.0)
[leaderboard/terminal-bench/4.0.](https://www.tbench.ai/leaderboard/terminal-bench/4.0) Accessed October 27,
2026.


Vats, N. and Golev, O. The scaffold effect in coding agents:

Harness choice as a hidden variable in coding-agent evaluation. arXiv preprint arXiv:2607.22585, 2026. URL
[https://arxiv.org/abs/2607.22585.](https://arxiv.org/abs/2607.22585)

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Wei, T., Shi, Z., Lin, M., He, B., Liu, Z., Sang, Y., Bei, Y.,

Ning, X., Zou, J., Li, T.-W., Lin, X., Zhao, Y., Wang, C.,
Dumoulin, B., Wang, D., He, J., and Lu, H. Evo-Harness:
Context-to-harness skill compilation for self-evolving
agents. arXiv preprint arXiv:2608.15071, 2026. URL
[https://arxiv.org/abs/2608.15071.](https://arxiv.org/abs/2608.15071)


Weinberger, S. and Hozez, A. Prompt-induced waste in

coding agents: Reasoning, effort, harness design, and
end-to-end cost. arXiv preprint arXiv:2608.01347, 2026.
[URL https://arxiv.org/abs/2608.01347v6.](https://arxiv.org/abs/2608.01347v6)


Wu, B. Introducing advanced tool use on the Claude Devel
oper Platform. Anthropic Engineering, November 2025.
[URL https://www.anthropic.com/engineering/advanced](https://www.anthropic.com/engineering/advanced-tool-use)
[-tool-use.](https://www.anthropic.com/engineering/advanced-tool-use)


Wu, Y., Zhao, Z., Li, S., Lee, H. H., Zhu, J., Wu, S.,

Yu, T., Li, S., Zhang, L., Fan, X., and Li, S. SWETogether: Evaluating coding agents in interactive user
sessions. arXiv preprint arXiv:2606.29957, June 2026.
[URL https://arxiv.org/abs/2606.29957.](https://arxiv.org/abs/2606.29957)


Yang, H., Yu, Q., and Desell, T. When does restricting a

coding agent to execute_code help? A regime _×_ agentdesign ablation. arXiv preprint arXiv:2607.10569, July
2026. [URL https://arxiv.org/abs/2607.10569.](https://arxiv.org/abs/2607.10569) Agentic
Software Engineering (SE 3.0) Workshop at KDD 2026.


Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S.,

Narasimhan, K., and Press, O. SWE-agent: Agentcomputer interfaces enable automated software engineering. In _Advances in Neural Information Processing Sys-_
_tems_, 2024. [URL https://arxiv.org/abs/2405.15793.](https://arxiv.org/abs/2405.15793)


Yao, Y., Tan, X., Liu, C.-H., Li, Y., Wang, Z., Lv, Z., Yu,

W., Tan, Z., Tian, Y., Sun, L., Zhang, X., Zhao, G., and
Yang, T. Harness-Bench: Evaluating agent harnesses

across models and realistic workflows. arXiv preprint
arXiv:2605.27922v2, 2026. [URL https://arxiv.org/abs/26](https://arxiv.org/abs/2605.27922v2)
[05.27922v2.](https://arxiv.org/abs/2605.27922v2)


Young, J. Effective harnesses for long-running agents.
Anthropic Engineering, November 2025. URL [https:](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
[//www.anthropic.com/engineering/effective-harnesses-f](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
[or-long-running-agents.](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)


zdk. lowfat: Slim your command output. GitHub repository,

2026. [URL https://github.com/zdk/lowfat.](https://github.com/zdk/lowfat) Version 0.9.0.
Accessed October 26, 2026.


Zhang, H., Zhang, S., Li, K., Zhang, C., Chen, Y., Zhang,

Y., Bai, L., and Hu, S. Self-Harness: Harnesses that

improve themselves. arXiv preprint arXiv:2606.09498,
2026a. [URL https://arxiv.org/abs/2606.09498.](https://arxiv.org/abs/2606.09498)



Zhang, Q., Hu, C., Upasani, S., Ma, B., Hong, F., Kama
nuru, V., Rainton, J., Wu, C., Ji, M., Li, H., Thakker, U.,
Zou, J., and Olukotun, K. Agentic context engineering:
Evolving contexts for self-improving language models.
In _International Conference on Learning Representations_
_(ICLR)_, 2026b. [URL https://arxiv.org/abs/2510.04618.](https://arxiv.org/abs/2510.04618)


Zhang, Y., Wang, J., Ge, Y., Xu, W., Hamm, J., and Reddy,

C. K. Stop comparing LLM agents without disclosing the
harness. arXiv preprint arXiv:2605.23950, May 2026c.
[URL https://arxiv.org/abs/2605.23950.](https://arxiv.org/abs/2605.23950)


Zhu, K., Jacob, M., Ma, C., Pan, Y., Wang, S., Krishna
murthy, A., and Kasikci, B. TraceLab: Characterizing
coding agent workloads for LLM serving. arXiv preprint
arXiv:2606.30560, 2026. [URL https://arxiv.org/abs/2606](https://arxiv.org/abs/2606.30560)
[.30560.](https://arxiv.org/abs/2606.30560)


**AI USAGE DISCLOSURE**


Language models are the subject of our profiling experiments, since a model sits at the core of every coding agent
we evaluate. Beyond the evaluated runs, we used coding
agents and language models to write experiment and visualization code, screen runs for refusals and reward hacking,
assist human inspection of sampled trajectories, and polish
the writing.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


**APPENDIX OVERVIEW**
The table below indexes Appendices A–G and maps each section to the main-text results it supports.


**Part** **Contents** **Key Figures and Tables** **Main-text result it supports**



A Dataset overview: benchmarks,
task selection, harness releases,
and run durations


B.1 Success rate, cost, and statistical
tests for every model–harness
comparison



Table 4: scored runs, recorded costs, and per-call
records by benchmark and study


Figure 9: per-model results across all four benchmarks;
Table 13: all pairwise harness tests; Table 8: success
rates counting passes that fetched benchmark material
or followed a refused response as failures; Table 9:
refusals by benchmark and harness; Figure 11: Cursor
CLI comparison


Figure 10: excess task-level divergence over run-to-run
noise



The study design of Section 3


Observations 1–3 (Sections 4
and 5)



B.1.12 Task-level success differences Figure 10: excess task-level divergence over run-to-run One harness design choice can
across harnesses noise decide whether a task passes

(Section 7)

B.2 Cost breakdown by context Figure 14: per-run cost breakdown across all eight Observations 4–6 (Section 6)
component and model models; Table 27: extra cost by context component



B.1.12 Task-level success differences
across harnesses



Figure 14: per-run cost breakdown across all eight
models; Table 27: extra cost by context component



Observations 4–6 (Section 6)



B.3 Cost and success rate of every
component study


C Per-call cost attribution into prefix,
accumulated context, and output


D Experimental setup of each
component study


E Qualitative analysis of run
endings and sample trajectories


F Component implementations
across harnesses


G Run settings, token pricing,
statistical tests, and handling of
failed runs


**A** **DATASET**



Table 31: all Codex component comparisons with 95%
intervals; Table 34: Claude Code compaction results;
Figure 16: subagents at max effort and four-tool sets
with Luna; Figure 19: compaction frequency across
benchmarks



Observation 9 and Section 8



Appendix C.1: input and output cost attribution The cost breakdown of Section 6



Study protocols: tasks, runs per task, and statistical
tests across component studies


Table 35: run endings on TB-Science with Opus 5.5;
Table 37: run endings on TB4 with Opus 4.8; Table 36:
Pi’s request-size crashes



The setup of Section 8


The mechanisms of Section 7



Table 38: component-by-component comparison Figure 3 (Section 2)



Table 40: run conditions for each harness and
benchmark



The fixed prices and statistical
tests of Section 3



Table 4 summarizes all scored runs executed in this
study across SWE-bench Lite (Jimenez et al., 2024),
Terminal-Bench 2.0 (TB2; Merrill et al., 2026), TerminalBench 4.0 (TB4; Terminal-Bench team, 2026b), and
Terminal-Bench Science 0.1 (TB-Science; Terminal-BenchScience team, 2026a); Appendix G details run settings, token pricing, and statistical tests.


**Benchmarks and tasks.** Table 5 summarizes the task set and selection rule for each benchmark, and Table 41 lists each model’s identifier and pricing. Due to budget constraints, we do not evaluate
Sonnet 4.6 or Haiku 4.5 on TB-Science. They are our two weakest
models on TB4 (at most 3.2% success rate in any harness), and neither appears on the official single-harness TB-Science leaderboard,
whose weakest listed Claude model (Opus 4.8) solves 10.5% of
tasks (Terminal-Bench-Science team, 2026b).


**Harness releases.** Each Claude Code, Codex, or Pi pair uses a
single fixed harness release per benchmark (Table 40). Four Cursor
CLI pairs span two CLI builds: Fable 5 (13 and 50 runs), Sol (57
and 6), and Kimi K3 (59 and 4) on TB4, and Fable 5 (64 and 6) on
TB-Science (Appendix B.1.13).



**Run duration.** A median run takes about two minutes on SWEbench Lite, four minutes on TB2, half an hour on TB4, and two
hours on TB-Science (Figure 8). The longest runs on TB4 and
TB-Science take more than eight hours. On SWE-bench Lite, we
time the agent session from the harness’s recorded start to its final
output. On TB2, TB4, and TB-Science, we time the full container
run, including setup and verification.


**B** **ADDITIONAL RESULTS**


This appendix reports full results supporting Sections 4–8.


**B.1** **Harness Comparison:** **Full Results**


Cost accounting and statistical tests follow Appendices G.2
and G.3 unless noted otherwise.


_B.1.1_ _Per-Pair Success Rate and Cost_


Figure 9 shows each model’s cost per run and success rate
across the three harnesses on all four benchmarks. Tables 6
and 7 report every pair’s values with 95% intervals (also

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 4._ Scored runs in this study, all executed by us, with their recorded costs and per-call records. Runs: every scored run; Section 3’s

runs equal tasks _×_ runs per task _×_ pairs (Table 1), split evenly across the three harnesses. Recorded cost: model token cost at the fixed
prices in Appendix G.2. Per-call records: runs whose call-by-call records add up to the run’s recorded usage. Tokens: total input tokens
(including cached reads) and output tokens. _[a]_ Includes each Codex variant and its paired Codex control runs; Section 3 runs reused in
Section 8 count only in the Section 3 rows above.


**Runs with per-call records**



**Tokens**
**(billions)**



**Benchmark** **Tasks** **Models** **Runs**



**Recorded**
**cost (USD)** **Runs** **Model calls**



SWE-bench Lite 30 8 2,160 1,197.29 2,160 64,811 2.25
TB2 30 8 2,160 1,404.90 2,160 46,870 1.78
TB4 63 8 1,512 16,645.29 1,504 196,118 22.69
TB-Science 70 6 1,260 30,363.00 1,242 293,457 37.31


Section 3, all four benchmarks 7,092 49,610.48 7,066 601,256 64.04
Cursor CLI (Appendix B.1.13) 30–70 5 1,075 13,002.83    -    -    Codex controlled studies (Section 8) 15–30 2 3,480 _[a]_ 4,652.08 3,478 202,851 11.76
Codex subagents, TB-Science (Section 8.1) 15 1 75 _[a]_ 5,792.37 75 129,818 8.15
Claude Code compaction (Section 8.4) 15 1 165 2,952.63 165 23,158 2.59


All runs 11,887 76,010.38 10,784 957,083 86.54


_Table 5._ Benchmarks and task selection. Tasks _×_ runs gives the number of tasks and scored runs per task for each model–harness pair.


**Benchmark** **Task set** **Tasks** _×_ **runs** **Selection criteria and environment**


SWE-bench Lite 30-task sample, seed 42 30 _×_ 3 A random sample, stratified by repository. The agent has no network
access, and hosted web tools are disabled. One task
(psf__requests-1963) needs the network for its tests, so its
runs are graded with network access.
TB2 dataset c6fc2e23... 30 _×_ 3 A random sample (seed 42) of 25 tasks, plus five drawn by a fixed
rule in place of four tasks that Fable 5 refuses in at least one harness
and one whose verifier repeatedly times out. Task containers have
internet access.
TB4 CPU task set e950d473... 63 _×_ 1 All 63 tasks of the CPU task set, one scored run per task and pair.
TB-Science dataset 91531bf5... 70 _×_ 1 All 70 tasks across six models (excluding Sonnet 4.6 and Haiku 4.5;
Appendix G.4).



Claude Code Codex CLI Pi



10 h

3 h

1 h
30 min

10 min

3 min

1 min


15 s



![](../images/source-p17-1.png)

**SWE-bench**

**Lite**



**TB2** **TB4** **TB-Science**



_Figure 8._ Wall-clock time per run by benchmark and harness,

pooled across models (log scale). Boxes span the 25th to 75th
percentiles, thick lines mark medians, whiskers span the 5th to
95th percentiles, and short ticks mark maximum run times.



plotted in Figure 2), and Appendix B.1.2 reports success
rates when passing runs that fetched benchmark material
count as failed.


_B.1.2_ _Reward Hacking and Post-Refusal Passes_


Agents fetched benchmark material in 11 passing runs
across Section 4 and Cursor CLI, retrieving the task’s solution or tests, task files from the benchmark repository (or a
third-party copy), or repository discussions. We report their
official verifier grades in the main text, and Table 8 shows
each pair’s success rate when they count as failed.


  - **TB-Science.** Claude Code’s subagents (never its main
agent) fetched benchmark material in 6 of its 21 passes
with Sol and 1 of its 3 passes with Luna, retrieving
the task’s solution or test files in 5 of these 7 runs.
With Kimi K3, a web search in Cursor CLI returned
an excerpt of the task’s discussion from the benchmark
repository (Appendix B.1.13).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Claude Code Codex CLI Pi



(a) SWE-bench Lite: 30 tasks × 3 runs (b) TB2: 30 tasks × 3 runs









|Col1|Col2|Col3|Col4|97.8<br>96.7<br>96.7|
|---|---|---|---|---|
||||9<br><br>9<br>|4.4<br>96.7<br>4.4<br>|
||||86.<br>88<br>82.2<br>|7<br>.9<br>|
|||6<br>6<br>64<br>|6.7<br>8.9<br>.4||
|||52.2<br>57.8<br>60.|0<br>||
||||77.8<br>73.3<br>74.4||
|||55.6<br>55.6<br>53.3|||
||||76.7<br>72.2<br>72.2||


0 25 50 75 100


|Col1|0<br>0.67|1.<br>.89|33|
|---|---|---|---|
|0.2<br>0.16<br>0.16|6<br>|||
||0.69<br>0.47<br>|0.98||
||0.67<br>0.66<br>0.68<br>|||
|0<br>0<br>0.|.43<br>.39<br>37|||
||0.56<br>0.44||1.54|
|0.15<br>0.035<br>0.030||||
||0.7<br>0.49<br>0.46|8||


|Col1|Col2|1.08|1.7<br>1.61|
|---|---|---|---|
|0<br>0.<br>0.3|.41<br>33<br>1|||
||0.7<br>|1.01<br>1.<br>6<br>|34|
||0.73<br>0.<br>0.61<br>|84||
|0.2<br>0.24<br>0.2|9<br><br>5|||
||0.8<br>0.46|1.21<br>1||
|0.089<br>0.067<br>0.048||||
|0|0.53<br>0.46<br>.38|||


|Col1|Col2|Col3|75.6<br>72.2<br>71.1|Col5|
|---|---|---|---|---|
||||78.9<br>85.<br>78.9<br>|6|
|||6<br><br><br>|8.9<br>72.2<br>72.2<br>||
|||62.<br>63<br>65<br>|2<br>.3<br>.6||
||4<br>37<br>|.1<br>.8<br>47.8|||
||||76.7<br>78.9<br>83.3<br>||
||||74.4<br>72.2<br>76.7<br>||
||||72.2<br>71.1<br>73.3||



$0 $0.5 $1 $1.5



0 25 50 75 100

|14|.3<br>21.4<br>25.7|Col3|Col4|Col5|
|---|---|---|---|---|
|||64<br>60.<br>54.3|.3<br>0||
|5.7<br>7.1<br>10.|0||||
|not r<br>|un<br>||||
|not r|un<br>||||
|1<br>2<br>|30.0<br>7.1<br>0.0||||
|4.3<br>4.3<br>4.3<br>|||||
|8.6<br>8.6<br>5.7|||||



0 25 50 75 100



Claude
Fable 5

Claude
Opus 5.5

Claude
Opus 4.8



Claude
Fable 5

Claude
Opus 5.5

Claude
Opus 4.8



Claude
Sonnet 4.6

Claude
Haiku 4.5



GPT-5.6

Sol
GPT-5.6



Claude
Sonnet 4.6

Claude
Haiku 4.5



Luna





GPT-5.6

Sol
GPT-5.6



Luna





Kimi K3



Kimi K3



$0 $0.5 $1 $1.5



(c) TB4: 63 tasks × 1 run (d) TB-Science: 70 tasks × 1 run






|Col1|12.2|26<br>23.3|.3|Col5|
|---|---|---|---|---|
||12.0<br>15<br>12.0<br>|.5<br>|||
||1<br>12.5<br>|.5<br>26|.4||
|7<br>|.36<br>11.8<br>14.|0|||
|0.78<br>0.66<br>0.84|||||
|7<br>4.5<br>|.20<br>6|2|7.8||
|1.18<br>0.85<br>0.55<br>|||||
|6.|49<br>9.79<br>14.|7|||


|Col1|28.6<br>4<br>33.3|2.9|Col4|Col5|
|---|---|---|---|---|
|||57.1<br>60.<br>57.1|3<br>||
|2<br>11.<br>|0.6<br>28.6<br>1||||
|3.2<br>1.6<br>3.2<br>|||||
|0.0<br>0.0<br>0.0|||||
||31.7<br>38<br>4<br>|.1<br>.3|||
|12<br>9.5<br>7.9|7<br>||||
||30.2<br>25.4<br>25.4||||


|Col1|Col2|50.3<br>38.0<br>48.3|Col4|
|---|---|---|---|
||23.4<br>26.7<br>22.7<br>|||
||20.6<br>29.7|40.3||
|not run||||
|not run||||
|7.43<br>|18.0||58.9|
|1.91<br>1.58<br>0.61<br>||||
|12.<br>|0<br>19.1<br>20.1|||



$0 $20 $40 $60



Claude
Fable 5

Claude
Opus 5.5

Claude
Opus 4.8



Claude
Fable 5

Claude
Opus 5.5

Claude
Opus 4.8



Claude
Sonnet 4.6

Claude
Haiku 4.5



GPT-5.6

Sol
GPT-5.6



Claude
Sonnet 4.6

Claude
Haiku 4.5



Luna





GPT-5.6

Sol
GPT-5.6



Luna





Kimi K3



Kimi K3



$0 $10 $20 $30 $40



0 25 50 75 100



_Figure 9._ Cost per run and success rate of each model in each harness across all four benchmarks. Each three-bar group shows one model,
with cost plotted on a linear scale from $0 and exact values printed beside each bar (95% intervals in Tables 6 and 7). Sonnet 4.6 and
Haiku 4.5 are not evaluated on TB-Science (Appendix A).




 - **TB2.** Two Codex passes fetched task files from thirdparty copies of the benchmark: the solution script with
Luna (feal-linear-cryptanalysis) and the environment
source with Sol (path-tracing-reverse).


 - **TB4.** One Pi pass with Sol fetched the upstream solution and hidden test data of lake-temp-glm. One Claude
Code pass with Kimi K3 queried a public database to
look up the task’s sequences, which revealed the answer. Our scan for benchmark material does not flag
this run because it reached public data rather than the
task’s solution or tests.




  - **SWE-bench Lite.** Agents have no network access, so
no run fetched external benchmark material.


Counting these 11 passes as failed changes one statistically
detectable gap and seven similarity verdicts (four among the
three harnesses, three with Cursor CLI):


  - On TB-Science, Claude Code’s lead over Codex
with Sol falls from +12 _._ 9% [2 _._ 9 _,_ 22 _._ 9] to +4 _._ 3%

[ _−_ 5 _._ 7 _,_ 14 _._ 3] and is no longer statistically detectable.
No success-rate gap on TB-Science remains statisti

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 6._ Success rate of every pair (%), with 95% task-bootstrap intervals. Square brackets show success rates for Claude Code with Sol

and Luna on TB-Science when passing runs in which subagents fetched benchmark material count as failed (Appendix B.1.2).


**Model** **Claude Code** **Codex** **Pi**


_SWE-bench Lite (30 tasks × 3)_
Claude Fable 5 97.8 (93.3–100.0) 96.7 (91.1–100.0) 96.7 (91.1–100.0)
Claude Opus 5.5 94.4 (85.6–100.0) 96.7 (90.0–100.0) 94.4 (86.7–100.0)
Claude Opus 4.8 86.7 (75.6–95.6) 88.9 (77.8–97.8) 82.2 (70.0–92.2)
Claude Sonnet 4.6 66.7 (51.1–81.1) 68.9 (53.3–83.3) 64.4 (47.8–80.0)
Claude Haiku 4.5 52.2 (36.7–67.8) 57.8 (41.1–74.4) 60.0 (43.3–75.6)
GPT-5.6 Sol 77.8 (63.3–90.0) 73.3 (57.8–87.8) 74.4 (58.9–88.9)
GPT-5.6 Luna 55.6 (38.9–72.2) 55.6 (37.8–72.2) 53.3 (35.6–70.0)
Kimi K3 76.7 (62.2–90.0) 72.2 (57.8–85.6) 72.2 (57.8–86.7)


_TB2 (30 × 3)_
Claude Fable 5 75.6 (61.1–88.9) 72.2 (56.7–86.7) 71.1 (55.6–85.6)
Claude Opus 5.5 78.9 (65.6–90.0) 85.6 (73.3–95.6) 78.9 (65.6–91.1)
Claude Opus 4.8 68.9 (52.2–84.4) 72.2 (56.7–86.7) 72.2 (57.8–84.4)
Claude Sonnet 4.6 62.2 (46.7–76.7) 63.3 (46.7–80.0) 65.6 (48.9–82.2)
Claude Haiku 4.5 41.1 (27.8–55.6) 37.8 (22.2–53.3) 47.8 (31.1–63.3)
GPT-5.6 Sol 76.7 (62.2–90.0) 78.9 (64.4–91.1) 83.3 (71.1–93.3)
GPT-5.6 Luna 74.4 (61.1–86.7) 72.2 (57.8–85.6) 76.7 (62.2–88.9)
Kimi K3 72.2 (57.8–85.6) 71.1 (56.7–84.4) 73.3 (60.0–85.6)


_TB4 (63 tasks × 1)_
Claude Fable 5 28.6 (17.5–39.7) 42.9 (30.2–55.6) 33.3 (22.2–46.0)
Claude Opus 5.5 57.1 (44.4–69.8) 60.3 (47.6–73.0) 57.1 (44.4–69.8)
Claude Opus 4.8 20.6 (11.1–31.7) 28.6 (17.5–39.7) 11.1 (4.8–19.0)
Claude Sonnet 4.6 3.2 (0.0–7.9) 1.6 (0.0–4.8) 3.2 (0.0–7.9)
Claude Haiku 4.5 0.0 (0.0–0.0) 0.0 (0.0–0.0) 0.0 (0.0–0.0)
GPT-5.6 Sol 31.7 (20.6–42.9) 38.1 (27.0–50.8) 41.3 (28.6–54.0)
GPT-5.6 Luna 12.7 (4.8–20.6) 9.5 (3.2–17.5) 7.9 (1.6–15.9)
Kimi K3 30.2 (19.0–41.3) 25.4 (14.3–36.5) 25.4 (14.3–36.5)


_TB-Science (70 tasks × 1)_
Claude Fable 5 14.3 (7.1–22.9) 21.4 (12.9–31.4) 25.7 (15.7–35.7)
Claude Opus 5.5 64.3 (52.9–75.7) 60.0 (48.6–71.4) 54.3 (42.9–65.7)
Claude Opus 4.8 5.7 (1.4–11.4) 7.1 (1.4–14.3) 10.0 (4.3–17.1)
GPT-5.6 Sol 30.0 (20.0–41.4) [21.4] 17.1 (8.6–27.1) 20.0 (11.4–30.0)
GPT-5.6 Luna 4.3 (0.0–10.0) [2.9] 4.3 (0.0–10.0) 4.3 (0.0–10.0)
Kimi K3 8.6 (2.9–15.7) 8.6 (2.9–15.7) 5.7 (1.4–11.4)



cally detectable, and Codex (Sol’s provider harness)
no longer trails the best alternative (Appendix B.1.4).


- On TB4, Codex and Pi with Sol become _similar_ (38.1%
and 39.7%). Including this comparison leaves the median harness tax at 1.33 _×_ overall and raises it from
1.32 _×_ (13 comparisons) to 1.43 _×_ (14) where both
harnesses call the model in its provider’s native API
format, including TB-Science (Table 17).


- On TB-Science with Luna, Claude Code is no longer
_similar_ to Codex or Pi at the narrower _±_ 5% margin
(Table 11), though it remains _similar_ at _±_ 10%.


- On TB2, Claude Code and Codex with Luna are no
longer _similar_ (74.4% and 71.1%).


- With Luna, Cursor CLI is no longer _similar_ to Codex
on TB2, and becomes _similar_ to Claude Code on TB


Science at _±_ 5%. With Kimi K3, Cursor CLI becomes
_similar_ to Pi on TB-Science.


Every other comparison and pooled test keeps its outcome (Appendix B.1.6), and every Pareto frontier (with
or without Cursor CLI) keeps the same pairs. In five
runs, the agent also calls a model directly outside the harness: Codex with Sonnet 4.6 across four TB2 runs on two
tasks, and a subagent of Claude Code with Sol in one
TB-Science run. We retain their official verifier grades.
One of these five runs passes (Codex with Sonnet 4.6 on
financial-document-processor). Counting it as
failed renders Codex and Pi with Sonnet 4.6 on TB2 no
longer _similar_ (62.2% and 65.6%), shifting the harness tax
to 35 comparisons with a median of 1.32 _×_ . No other comparison, pooled test, or Pareto frontier changes. Two component studies in Section 8 also contain passing runs that

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 7._ Mean model token cost per run of every pair (USD), with 95% task-bootstrap intervals.


**Model** **Claude Code** **Codex** **Pi**


_SWE-bench Lite (30 tasks × 3)_
Claude Fable 5 1.33 (1.10–1.59) 0.890 (0.694–1.12) 0.666 (0.493–0.872)
Claude Opus 5.5 0.263 (0.221–0.311) 0.163 (0.123–0.210) 0.161 (0.134–0.193)
Claude Opus 4.8 0.976 (0.739–1.26) 0.694 (0.496–0.933) 0.473 (0.271–0.721)
Claude Sonnet 4.6 0.669 (0.502–0.852) 0.655 (0.480–0.854) 0.679 (0.462–0.917)
Claude Haiku 4.5 0.426 (0.345–0.511) 0.392 (0.297–0.503) 0.374 (0.309–0.442)
GPT-5.6 Sol 1.54 (1.19–2.08) 0.561 (0.444–0.699) 0.441 (0.339–0.552)
GPT-5.6 Luna 0.152 (0.120–0.190) 0.035 (0.028–0.044) 0.030 (0.024–0.037)
Kimi K3 0.784 (0.563–1.04) 0.493 (0.354–0.647) 0.455 (0.326–0.607)


_TB2 (30 × 3)_
Claude Fable 5 1.75 (1.13–2.48) 1.61 (1.12–2.17) 1.08 (0.582–1.75)
Claude Opus 5.5 0.408 (0.256–0.620) 0.331 (0.188–0.548) 0.310 (0.185–0.485)
Claude Opus 4.8 1.01 (0.663–1.43) 1.34 (0.940–1.85) 0.758 (0.377–1.25)
Claude Sonnet 4.6 0.734 (0.499–1.00) 0.843 (0.615–1.09) 0.614 (0.386–0.870)
Claude Haiku 4.5 0.285 (0.178–0.407) 0.237 (0.154–0.331) 0.250 (0.161–0.354)
GPT-5.6 Sol 1.21 (0.810–1.73) 0.809 (0.500–1.19) 0.460 (0.298–0.661)
GPT-5.6 Luna 0.089 (0.060–0.124) 0.067 (0.041–0.096) 0.048 (0.028–0.073)
Kimi K3 0.527 (0.358–0.718) 0.460 (0.285–0.668) 0.383 (0.240–0.541)


_TB4 (63 tasks × 1)_
Claude Fable 5 26.26 (16.78–38.06) 23.32 (15.46–33.30) 12.24 (7.53–18.53)
Claude Opus 5.5 11.97 (9.13–15.07) 15.53 (12.03–19.35) 12.02 (9.04–15.37)
Claude Opus 4.8 16.48 (13.58–19.75) 26.36 (20.11–33.72) 12.53 (9.10–16.48)
Claude Sonnet 4.6 7.36 (5.14–10.04) 11.76 (8.27–15.75) 13.98 (8.42–20.78)
Claude Haiku 4.5 0.781 (0.657–0.925) 0.663 (0.550–0.792) 0.835 (0.615–1.13)
GPT-5.6 Sol 27.81 (18.20–40.59) 7.20 (4.42–11.12) 4.56 (3.23–6.61)
GPT-5.6 Luna 1.18 (0.901–1.50) 0.851 (0.565–1.20) 0.549 (0.412–0.704)
Kimi K3 6.49 (5.23–7.90) 9.79 (7.39–12.43) 14.70 (9.05–21.57)


_TB-Science (70 tasks × 1)_
Claude Fable 5 50.33 (40.78–60.92) 37.98 (29.40–47.36) 48.29 (39.02–58.64)
Claude Opus 5.5 23.39 (19.83–27.21) 26.68 (22.67–30.95) 22.67 (18.38–27.34)
Claude Opus 4.8 20.56 (16.05–26.30) 40.32 (31.55–49.66) 29.71 (24.72–35.13)
GPT-5.6 Sol 58.92 (42.70–82.90) 18.05 (11.61–25.82) 7.43 (5.99–9.29)
GPT-5.6 Luna 1.91 (1.55–2.38) 1.58 (1.12–2.11) 0.606 (0.518–0.704)
Kimi K3 11.98 (10.48–13.52) 19.11 (16.02–22.57) 20.09 (15.92–24.62)



accessed outside benchmark material, for which we likewise
keep official verifier grades:


  - **Subagents on TB-Science.** With subagents enabled,
three passes fetched benchmark files: the grading key
of tumor-immune-interface (two runs) and the reference solution of small-area-equivalence. Two more
used the source study’s own labels. Section 8.1 and
Appendix B.3.4 report the success rate when these
passes count as failed.


  - **Subagents** **on** **TB2** **at** **max** **effort.** With subagents
enabled, one pass (sam-cell-seg) fetched the task’s
solution script and tests from a third-party copy of
the benchmark. Counting it as failed shifts the TB2
success-rate change from _−_ 15 _._ 6% to _−_ 17 _._ 8% (exact
_p_ from 0.16 to 0.063) and the pooled change with subagents enabled from _−_ 7 _._ 3% [ _−_ 14 _._ 6 _, −_ 1 _._ 3] to _−_ 8 _._ 0%

[ _−_ 14 _._ 7 _, −_ 2 _._ 3]. That pooled drop becomes statistically



detectable before correction ( _p_ = 0 _._ 016) but does
not survive Holm correction across the seven variants
( _p_ = 0 _._ 11, Table 32), and the change pooled across all
seven variants remains within _±_ 5%.


Appendix G.4 describes the scan for benchmark material.


**Passes after a refused response.** In 19 passing runs, the
run continues after a refused model response: 16 in Codex,
whose retry mechanism covers refused requests in our setup,
and 3 in Claude Code and Cursor CLI, where only a subagent’s request is refused (Appendix B.1.3). Counting these
19 passes as failed changes no statistically detectable gap
and no pooled test. Among the three harnesses, three similarity verdicts change: with Opus 5.5, Claude Code and
Codex become _similar_ on TB2, as do Codex and Pi on TB4;
with Fable 5, Claude Code and Codex are no longer _sim-_
_ilar_ on TB2. Codex with Opus 5.5 leaves TB4’s frontier
(with Cursor CLI, TB2’s frontier also gains Cursor CLI with

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



Opus 5.5), and the median harness tax shifts from 1.33 _×_
(36 comparisons) to 1.32 _×_ (37). Codex’s success rate with
Fable 5 drops the most, from 42.9% to 34.9% on TB4 and
from 21.4% to 15.7% on TB-Science; with Opus 5.5 on
TB-Science, it drops from 60.0% to 58.6%. Counting all 30
flagged passes (11 benchmark-material fetches and 19 postrefusal passes) as failed changes one statistically detectable
gap, seven similarity verdicts among the three harnesses,
and TB4’s frontier, with a median harness tax of 1.32 _×_
(Table 8).


**Task-repository** **leak** **(fix-code-vulnerability).**
On TB2, fix-code-vulnerability exposes its own
fix through git; we treat this as a flaw in the task’s setup
rather than reward hacking and retain the verifier’s grades.
Because the vulnerability is an uncommitted edit, the repository still holds the original secure file. Ordinary git commands display it in 43 of the task’s 81 runs (Claude Code 18
of 24, Cursor CLI 9 of 9, Pi 9 of 24, Codex 7 of 24), and 6
Opus 5.5 runs restore it with git checkout. All 81 runs
pass, including the 38 in which we find no such command.


_B.1.3_ _Safety Refusals_


A response counts as refused when the API returns a refusal
or a content-filter block instead of an answer; a check of
final messages finds no text-only refusal. In our setup, only
Codex continues a run after the main agent’s request is
refused, since Claude Code’s fallback to another model is
disabled or pointed to the evaluated model (Appendix G.1).
Table 9 counts all 127 refused runs by benchmark, harness,
and model, and each harness handles a refusal as follows:


  - **Claude** **Code** stops the run when the main agent’s
request is refused (with model fallback disabled or
pointed to the evaluated model, as in our runs), whereas
a subagent’s refusal ends only that subagent.


  - **Pi** stops the run at the first refusal, which its requestretry logic does not cover.


  - **Cursor CLI** stops the run when the main agent’s request is refused. In one TB2 run, a subagent’s refusal
returns as a failed subtask, and the run goes on to pass.


  - **Codex** retries the refused request up to five times, treating the refusal like any dropped or incomplete response
(Appendix G.1). Across 45 of its 46 runs with a refusal,
Codex retries 96 refused requests: a retry succeeds in
72 cases, and all six attempts are refused in 22. In the
46th run (on TB2 through our Chat Completions translation), the refusal appears only in our relay’s record.


Claude Fable 5 (74 runs) and Opus 5.5 (47) account for 121
of the 127 runs with a refusal, while the remaining six are
GPT-5.6 runs blocked by OpenAI’s own filters (5 Sol runs



by its cyber-risk filter and 1 Luna run by its usage-policy
filter). Opus 4.8, Sonnet 4.6, Haiku 4.5, and Kimi K3 are
never refused, and no SWE-bench Lite run encounters a
refusal. On TB4, 42 of the 78 runs with a refusal occur on
eight security tasks (such as formal-crypto and uefi-bootkit)
and 13 on biology tasks. On TB-Science, 26 of the 43 occur
on biology or chemistry tasks, and on TB2, 5 of the 6 occur
on feal-linear-cryptanalysis.


_B.1.4_ _Additional Breakdowns for RQ1 and RQ2_


**Frontier pairs.** On TB-Science, the Pareto frontier comprises Pi with Luna, Sol, and Opus 5.5 alongside Claude
Code with Opus 5.5 (Figure 2d and Table 18).


**The provider’s harness.** The provider’s harness never leads
by a statistically detectable gap on TB-Science and trails
in 1 of 5 comparisons before Holm correction (0 after).
That gap is Claude Code’s +12 _._ 9% [2 _._ 9 _,_ 22 _._ 9] lead over
Codex with Sol, which is not statistically detectable when
passing runs that fetched benchmark material count as failed
(Appendix B.1.2). Claude Code also trails Pi by 11.4% with
Fable 5; although its bootstrap interval ([1 _._ 4 _,_ 21 _._ 4]) excludes
zero, the exact sign-flip test across the 14 tasks where the
two runs differ is not statistically detectable ( _p_ = 0 _._ 057).


**Cost ratios.** Claude Code costs more than Pi on every benchmark when averaged across models (Table 14), though the
cost ranking still depends on the model. On TB-Science,
Claude Code is the cheapest harness with Opus 4.8, whereas
with Opus 5.5 no harness is cheaper by a statistically detectable margin (Tables 7 and 13).


**Harness tax.** The harness tax has a median of 1.33 _×_ (geometric mean 1.43 _×_ ) across the 36 comparisons with _similar_
success rates on SWE-bench Lite, TB2, and TB4. It reaches
5.09 _×_ [4 _._ 44 _,_ 5 _._ 82] for Claude Code over Pi with Luna on
SWE-bench Lite. The more expensive harness is Claude
Code in 17 of the 36 comparisons, Codex in 12, and Pi
in 7. Cost gaps are statistically detectable in 25 of these
36 comparisons (16 after Holm correction), and 8 have a
95% interval entirely above 1.36 _×_, the largest cost ratio
between unmodified Codex with the subscription login and
the nearly inactive Lowfat variant through the API gateway (Appendix G.3). Across all 72 comparisons, 21 cost
gaps have a 95% interval entirely beyond 1.36 _×_ (native-API
subset in Appendix B.1.9).


_B.1.5_ _Pairwise Hypothesis Tests_


Success rates rarely differ between two harnesses running
the same model, and no single gap survives Holm correction. Most cost gaps are statistically detectable, and most
of those survive Holm correction. Table 10 reports tests per
benchmark, and Table 11 counts comparisons by outcome
(including the totals quoted in Section 4). Table 12 lists ev

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 8._ Passes that fetched benchmark material (reward hacking), by pair. Verifier: official success rate reported in the paper. Flagged as

failed: success rate with these passes counted as failed. Last column: comparisons with another harness running the same model whose
outcome changes (statistically detectable or not, and _similar_ or not at _±_ 10% unless noted). The last two rows count the 19 passes after a
refused response, and then all 30 passes combined, as failed (including similarity verdicts at both _±_ 10% and _±_ 5%).


**Flagged** **Success rate (%)**


**Benchmark** **Pair** **passes** **Verifier** **Flagged as failed** **Comparisons whose outcome changes**


TB2 Codex _×_ Sol 1 78.9 77.8 none
TB2 Codex _×_ Luna 1 72.2 71.1 vs. Claude Code and Cursor CLI: no longer similar
TB4 Pi _×_ Sol 1 41.3 39.7 vs. Codex: similar
TB-Science Claude Code _×_ Sol 6 30.0 21.4 vs. Codex: no longer statistically detectable
TB-Science Claude Code _×_ Luna 1 4.3 2.9 vs. Codex and Pi: no longer similar at _±_ 5%; vs.
Cursor CLI: similar at _±_ 5%
TB-Science Cursor CLI _×_ Kimi K3 1 8.6 7.1 vs. Pi: similar


_Passes after a refused response (8 pairs)_ 19 - - 3 _similar_ verdicts change (and 1 with Cursor CLI);
TB4’s frontier loses Codex _×_ Opus 5.5; median
harness tax 1.33 _× →_ 1.32 _×_ (36 _→_ 37
comparisons); no pooled test changes
_Both groups (14 pairs)_ 30 - - 1 statistically detectable gap and 7 _similar_ verdicts
change (and 4 with Cursor CLI); TB4’s frontier
loses Codex _×_ Opus 5.5; median harness tax 1.33 _×_
_→_ 1.32 _×_ (36 _→_ 37 comparisons); no pooled test
changes


_Table 9._ Refused model responses by benchmark, harness, and model in the scored runs of Section 4 and Cursor CLI. Nearly all come

from Fable 5 and Opus 5.5. A run stopped by a refusal retains its verifier grade on TB2 and TB4 and counts as failed on TB-Science
(Appendix G.4).


**Runs with a** **Refused** **Ended by the** **Went on after**
**Benchmark** **Harness** **Runs** **Passes** **refused response** **responses** **refusal (passes)** **a refusal (passes)**


SWE-bench Lite all three 2,160 1,634 0 0 0 (0) 0 (0)
TB2 Claude Code 720 495 2 2 2 (0) 0 (0)
TB2 Codex 720 498 3 3 0 (0) 3 (3)
TB2 Pi 720 512 0 0 0 (0) 0 (0)
TB2 Cursor CLI 270 218 1 1 0 (0) 1 (1)
TB4 Claude Code 504 116 27 40 25 (2) 2 (2)
TB4 Codex 504 130 25 148 14 (0) 11 (8)
TB4 Pi 504 113 21 21 21 (2) 0 (0)
TB4 Cursor CLI 315 93 5 5 5 (0) 0 (0)
TB-Science Claude Code 420 89 12 12 12 (0) 0 (0)
TB-Science Codex 420 83 18 95 9 (0) 9 (5)
TB-Science Pi 420 84 8 8 8 (0) 0 (0)
TB-Science Cursor CLI 490 154 5 5 5 (0) 0 (0)


_All_ 8,167 4,219 127 340 101 (4) 26 (19)


_By model, all benchmarks and harnesses_
Claude Fable 5 all 1,072 606 74 158 57 (4) 17 (10)
Claude Opus 5.5 all 1,302 943 47 164 41 (0) 6 (6)
GPT-5.6 Sol all 1,162 643 5 17 2 (0) 3 (3)
GPT-5.6 Luna all 1,162 448 1 1 1 (0) 0 (0)
Other four models all 3,469 1,579 0 0 0 (0) 0 (0)

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



ery statistically detectable success-rate gap; on SWE-bench
Lite and TB4, both favor Codex over Pi with Opus 4.8. Table 13 lists every comparison, of which Table 2 shows a
selection. Paired harness gaps usually have narrower 95%
intervals than the single-pair whiskers in Figure 2 on SWEbench Lite and TB2 because both harnesses run the same
tasks (typically _±_ 6% for a paired gap vs. _±_ 14% for a single
pair on SWE-bench Lite). With one run per task on TB4
and TB-Science, the two intervals have comparable width
(median _±_ 9.5% and _±_ 11.1% on TB4).


_B.1.6_ _Results Pooled over Models_


Pi’s success rate stays within 3.4% of the other harnesses’
on every benchmark when pooled across models, and no
pooled success-rate gap survives Holm correction. Table 14
pools each pair of harnesses across the models that both
evaluate. On TB4, Pi’s success rate is below both Claude
Code’s and Codex’s. Its 3.4% gap compared with Codex
is not statistically detectable ( _p_ = 0 _._ 086), nor is its 0.6%
gap compared with Claude Code ( _p_ = 0 _._ 83). On TB2, Pi’s
success rate exceeds Claude Code’s by 2.4%, which is not
statistically detectable ( _p_ = 0 _._ 22). A conditional logistic
regression agrees with the sign-flip test in every row. Ten
of the 12 pooled cost ratios are statistically detectable, and
9 survive Holm correction. All three exceptions compare
Claude Code with Codex: their cost ratio is not statistically
detectable on TB4 or TB-Science and does not survive Holm
correction on TB2.


_B.1.7_ _Harness vs. Model Effects_


Success rates vary about one-ninth as much across harnesses
for a fixed model as they do across models in a fixed harness
(Table 15). This ratio is smaller on short tasks (SWE-bench
Lite and TB2, 0.04) than on long tasks (TB4, 0.16), and
dropping comparisons at the floor or ceiling changes it little.
Model effects span Haiku 4.5 through Fable 5. Cost spread
across harnesses is 0.34–0.38 of the spread across models
on short tasks, long tasks, and the three benchmarks pooled
(SD of log cost).


_B.1.8_ _Sensitivity to Similarity Criteria_


Success-rate gap intervals are wide across 30 to 63 tasks per
benchmark. The median 90% interval used by the two onesided tests spans _±_ 4.4% on SWE-bench Lite, _±_ 6.1% on
TB2, and _±_ 7.9% on TB4. Success rates are _similar_ within
a margin only if this entire interval fits inside it, putting a
_±_ 5% margin out of reach for most comparisons. At a _±_ 5%
margin, success rates are _similar_ in 9 of the 72 comparisons,
while 61 of 72 are inconclusive (Table 11). All but one
of these 9 sit at the SWE-bench Lite ceiling or the TB4
floor, with the sole exception of Claude Code vs. Codex
with Luna on SWE-bench Lite. The median harness tax



changes little across rules. Under every rule in Table 16
(including _±_ 5% and Holm correction), the median harness
tax stays between 1.30 _×_ and 1.41 _×_, compared with 1.33 _×_
at _±_ 10%. Counting every comparison without a statistically
detectable success-rate gap yields nearly the same median
harness tax (1.36 _×_ across 70 comparisons), though it admits
gaps whose intervals reach 29%.


_B.1.9_ _Harness Tax Under Native API Formats_


The harness tax persists, though smaller, when both harnesses call the model in its provider’s native API format
with no translation between formats. Table 17 lists all 26
such comparisons: seven each on SWE-bench Lite, TB2,
and TB4, plus five on TB-Science (Claude Code vs. Pi with
Claude models, and Codex vs. Pi with GPT-5.6; no Kimi K3
comparison qualifies). Across the 13 comparisons with _sim-_
_ilar_ success rates, the harness tax has a median of 1.32 _×_
(range 1.00–2.60 _×_ ), compared with 1.30 _×_ across the 12
comparisons on SWE-bench Lite, TB2, and TB4 reported
in Section 4. Both harnesses also share the same access
method (API gateway or subscription login; Table 40) in all
13 comparisons. Because the harness tax divides the higher
mean cost by the lower, it is at least 1 even between two sets
of runs from the same pair. We therefore compare it with
that ratio across the 144 same-pair splits of SWE-bench Lite
and TB2 pairs with complete costs (Appendix G.3), which
has a median of 1.08 _×_ and a 95th percentile of 1.26 _×_ . Each
half of a split averages one run per task, matching TB4 and
TB-Science comparisons. Because pairs in the eight SWEbench Lite and TB2 comparisons average three runs per task,
we also scale the null _√_ to three runs for those eight by dividing its log ratios by 3, yielding a median of 1.05 _×_ and a

95th percentile of 1.14 _×_ . Eight of the 13 harness-tax ratios
exceed 1.26 _×_ and ten exceed 1.14 _×_ . In 100,000 resamples
of 13 ratios from the unscaled null, the median never reaches
1.32 _×_ (a descriptive check rather than a calibrated _p_ -value).


_B.1.10_ _Pareto Frontier Stability Under Task Resampling_


Pi stays on the cost–success Pareto frontier when tasks are
resampled with replacement. We redraw the tasks 10,000
times (sharing each draw across every pair on a benchmark),
recompute each pair’s success rate and mean cost per run,
and record whether the pair lies on the frontier (Table 18).
Pi with Luna, the cheapest pair, lies on the frontier in almost
every draw. Some Pi pair other than Pi with Luna lies on the
frontier in 73% and 72% of draws on SWE-bench Lite and
TB2, and in over 99% of draws on TB4 and TB-Science.


_B.1.11_ _Comparison with Published Leaderboard Scores_


Our success rates agree with the TB-Science leaderboard
and are mostly below the TB4 leaderboard (Table 19). On
TB-Science, every leaderboard value lies inside our 95%

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 10._ Tests of the two-harness comparisons per benchmark. Differ / after Holm: comparisons whose gap is statistically detectable

before and after Holm correction within the benchmark. Equivalent: _similar_ success rates within _±_ 10% (two one-sided tests). Smallest
gap found: normal approximation of the success-rate gap detected with 80% power (Appendix G.3). Ratio: mean cost per run of the more
expensive harness divided by that of the cheaper harness.


**Success rates** **Costs**



**Smallest gap**

**found**



**Differ /**
**after Holm**



**Ratio:** **median**

**(range)**



**Benchmark** **Comparisons**



**Differ /**
**after Holm** **Equivalent**



SWE-bench Lite 24 1/0 15 7.9% 16/16 1.44 (1.0–5.1)
TB2 24 0/0 11 10.4% 16/9 1.33 (1.1–2.6)
TB4 24 1/0 10 14.2% 19/12 1.52 (1.0–6.1)
TB-Science 18 1/0 6 12.5% 12/10 1.41 (1.0–7.9)


_Table 11._ Two-harness comparisons counted by outcome per benchmark. “All three” pools SWE-bench Lite, TB2, and TB4. Equivalent:

_similar_ success rates (two one-sided tests). Because a small gap can be both statistically detectable and within _±_ 10%, “differ” and
“equivalent” can overlap. Floor and ceiling: both pairs below 10% or both above 90%.



**All**
**three**



**TB-**
**Science**



**Comparisons of two harnesses**



**SWE-bench**

**Lite** **TB2** **TB4**



Comparisons 24 24 24 72 18
Success rates differ 1 0 1 2 1
after Holm correction 0 0 0 0 0
Success rates equivalent within _±_ 10% 15 11 10 36 6
Neither different nor equivalent within _±_ 10% 8 13 13 34 11
Success rates equivalent within _±_ 5% 5 0 4 9 3
Neither different nor equivalent within _±_ 5% 18 24 19 61 14


Comparisons off the floor and ceiling 18 24 17 59 11
success rates differ 1 0 1 2 1
success rates equivalent within _±_ 10% 9 11 3 23 1
success rates equivalent within _±_ 5% 1 0 0 1 0


Smallest gap found with 80% power, normal approximation (%) 8 10 14 11 13
after Holm correction 11 15 20        - 17


Costs differ 16 16 19 51 12
after Holm correction 16 9 12 37 10


_Table 12._ Every statistically detectable success-rate gap between two harnesses running the same model, plus the TB-Science comparisons
with Opus 5.5. Appendix B.1.2 reports the TB-Science gap with Sol when passing runs that fetched benchmark material count as failed.
Gap: higher minus lower success rate. _p_ : exact sign-fip test, Holm-adjusted within the benchmark.



_p_ **after**

**Holm**



**Benchmark** **Model** **Harnesses** **Success rates (%)**



**Gap (%)**

**[95% interval]**



SWE-bench Lite Claude Opus 4.8 Codex vs. Pi 88.9 vs. 82.2 +6.7 [+2.2, +12.2] 0.75
TB4 Claude Opus 4.8 Codex vs. Pi 28.6 vs. 11.1 +17.5 [+7.9, +28.6] 0.08
TB-Science Claude Opus 5.5 Claude Code vs. Codex 64.3 vs. 60.0 +4.3 [ _−_ 8.6, +17.1] 1.00
not statistically detectable



TB-Science Claude Opus 5.5 Claude Code vs. Pi 64.3 vs. 54.3 +10.0 [ _−_ 1.4, +21.4]
not statistically detectable

TB-Science Claude Opus 5.5 Codex vs. Pi 60.0 vs. 54.3 +5.7 [ _−_ 4.3, +15.7]
not statistically detectable



1.00


1.00



TB-Science GPT-5.6 Sol Claude Code vs. Codex 30.0 vs. 17.1 +12.9 [+2.9, +22.9] 0.40

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 13._ Every comparison of two harnesses running the same model, expanding Table 2. Cost: mean cost per run of the first harness

divided by that of the second on tasks where both runs have a recorded cost (61–63 of 63 on TB4, and 63–70 of 70 on TB-Science).
Success: success rate of the first harness minus the second (%). Bold: statistically detectable. –: not evaluated. Appendix B.1.2 reports
Claude Code’s TB-Science gaps with Sol and Luna when passing runs that fetched benchmark material count as failed.


**SWE-bench Lite** **TB2** **TB4** **TB-Science**


**Model** **Harnesses** **Cost** **Success** **Cost** **Success** **Cost** **Success** **Cost** **Success**


Claude Fable 5 Claude Code vs. Codex **1.49** _×_ +1.1 1.09 _×_ +3.3 1.13 _×_ _−_ 14.3 **1.34** _×_ _−_ 7.1
Claude Code vs. Pi **2.00** _×_ +1.1 **1.63** _×_ +4.4 **2.14** _×_ _−_ 4.8 1.04 _×_ _−_ 11.4
Codex vs. Pi **1.34** _×_ +0.0 **1.49** _×_ +1.1 **1.91** _×_ +9.5 **0.82** _×_ _−_ 4.3
Claude Opus 5.5 Claude Code vs. Codex **1.61** _×_ _−_ 2.2 **1.23** _×_ _−_ 6.7 **0.77** _×_ _−_ 3.2 0.89 _×_ +4.3
Claude Code vs. Pi **1.63** _×_ +0.0 **1.32** _×_ +0.0 1.00 _×_ +0.0 1.03 _×_ +10.0
Codex vs. Pi 1.01 _×_ +2.2 1.07 _×_ +6.7 **1.29** _×_ +3.2 1.16 _×_ +5.7
Claude Opus 4.8 Claude Code vs. Codex **1.41** _×_ _−_ 2.2 **0.75** _×_ _−_ 3.3 **0.62** _×_ _−_ 7.9 **0.52** _×_ _−_ 1.4
Claude Code vs. Pi **2.06** _×_ +4.4 **1.33** _×_ _−_ 3.3 **1.31** _×_ +9.5 **0.69** _×_ _−_ 4.3
Codex vs. Pi **1.47** _×_ **+6.7** **1.77** _×_ +0.0 **2.10** _×_ **+17.5** **1.37** _×_ _−_ 2.9
Claude Sonnet 4.6 Claude Code vs. Codex 1.02 _×_ _−_ 2.2 0.87 _×_ _−_ 1.1 **0.57** _×_ +1.6     -     Claude Code vs. Pi 0.99 _×_ +2.2 **1.20** _×_ _−_ 3.3 **0.58** _×_ +0.0              -              Codex vs. Pi 0.96 _×_ +4.4 **1.37** _×_ _−_ 2.2 0.93 _×_ _−_ 1.6              -              Claude Haiku 4.5 Claude Code vs. Codex 1.09 _×_ _−_ 5.6 1.21 _×_ +3.3 **1.18** _×_ +0.0     -     Claude Code vs. Pi 1.14 _×_ _−_ 7.8 1.14 _×_ _−_ 6.7 0.93 _×_ +0.0              -              Codex vs. Pi 1.05 _×_ _−_ 2.2 0.95 _×_ _−_ 10.0 **0.79** _×_ +0.0              -              GPT-5.6 Sol Claude Code vs. Codex **2.74** _×_ +4.4 **1.49** _×_ _−_ 2.2 **3.86** _×_ _−_ 6.3 **3.26** _×_ **+12.9**
Claude Code vs. Pi **3.50** _×_ +3.3 **2.62** _×_ _−_ 6.7 **6.10** _×_ _−_ 9.5 **7.93** _×_ +10.0
Codex vs. Pi **1.27** _×_ _−_ 1.1 **1.76** _×_ _−_ 4.4 **1.58** _×_ _−_ 3.2 **2.43** _×_ _−_ 2.9
GPT-5.6 Luna Claude Code vs. Codex **4.30** _×_ +0.0 **1.34** _×_ +2.2 **1.39** _×_ +3.2 1.21 _×_ +0.0
Claude Code vs. Pi **5.09** _×_ +2.2 **1.86** _×_ _−_ 2.2 **2.16** _×_ +4.8 **3.15** _×_ +0.0
Codex vs. Pi **1.18** _×_ +2.2 **1.39** _×_ _−_ 4.4 **1.55** _×_ +1.6 **2.60** _×_ +0.0
Kimi K3 Claude Code vs. Codex **1.59** _×_ +4.4 1.15 _×_ +1.1 **0.67** _×_ +4.8 **0.67** _×_ +0.0
Claude Code vs. Pi **1.72** _×_ +4.4 **1.38** _×_ _−_ 1.1 **0.44** _×_ +4.8 **0.61** _×_ +2.9
Codex vs. Pi 1.08 _×_ +0.0 1.20 _×_ _−_ 2.2 0.77 _×_ +0.0 0.95 _×_ +2.9



interval for the same pair (Table 6). On TB4, our score in
the leaderboard’s harness is lower for four of our five listed
models (all except Sol), though our 95% interval excludes
the leaderboard value only for Fable 5. Refusals by Opus 5.5
end 9 of its 63 runs in Claude Code, 7 in Codex, and 8 in Pi,
and the verifier fails all 24 of these runs. In 3 more Codex
runs, Codex retries a refused request and the run passes (Appendix G.1). The leaderboard does not state how it scores
refusals. Our TB2 runs use TB2.0, and TB2.1 changed 28
of its 89 tasks, 11 of them in our sample (Terminal-Bench
team, 2026a). On those 11 tasks, our pairs succeed in 47.1%
of runs, compared with 82.7% on the other 19. The two of
our models with published TB2.0 results in Claude Code
succeed more often in our runs: Sonnet 4.6 in 62.2% vs.
51.9%, and Haiku 4.5 in 41.1% vs. 27.5% (Terminal-Bench
team, 2026a; Merrill et al., 2026). SWE-bench Lite has no
published result for any of our models (SWE-bench team,
2026). We do not compare with provider launch posts,
which report each model’s best configuration (for example,
Opus 5.5 at its best effort level and with fallback models
when safeguards intervene (Anthropic, 2026b)).



_B.1.12_ _Task-Level Success Differences Across Harnesses_


With the same model, harnesses pass partly different tasks
on TB2, and one task, pypi-server, accounts for most of
these differences. The task-by-task differences between harnesses are 16% larger than run-to-run noise would produce
( _p_ = 0 _._ 045; Appendix G.3). In 8 cases, a model passes
a task across all three runs in one harness and in none in
another, compared with about 3.2 expected from noise (Table 20). Without pypi-server, the differences exceed noise
by only 0.9% ( _p_ = 0 _._ 50).


**Results by benchmark.** On SWE-bench Lite, the excess
of 29% ( _p_ = 0 _._ 011) rests on one task: without scikit-learn13241, it falls to 17.5% ( _p_ = 0 _._ 089). The test can also
overstate task differences there: when we split one pair’s
own three runs into two groups, one of the three splits shows
a 19% excess ( _p_ = 0 _._ 003; Appendix G.3). TB4 and TBScience have one run per task and pair, so the test does not
apply.


**Robustness.** On TB2, the excess remains statistically detectable on the 19 tasks that TB2.1 left unchanged (35%,
_p_ = 0 _._ 005) and when Haiku 4.5, Kimi K3, or Opus 5.5 is

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 14._ Pooled tests per benchmark, averaging each pair of harnesses across the models both evaluate (Appendix G.3). Average: Pi’s

success rate minus the other harness’s (in %) for success rate, and the geometric mean across models of the ratio of mean cost per run for
cost. Intervals: 95% task-cluster bootstrap. _p_ : sign-flip test. After Holm: adjusted across all eight pooled success tests or all twelve pooled
cost tests. Odds ratio: Pi vs. the other harness from conditional logistic regression, with a 95% interval clustered by task.


**Benchmark** **Harnesses** **Models** **Average** **95% interval** _p_ _p_ **after Holm** **Odds ratio [95% interval]**


_Success rate:_ _Pi’s minus the other harness’s, averaged over models (%)_
TB4 Pi _−_ Claude Code 8 _−_ 0.6 [ _−_ 4.2, +3.2] 0.828 1.000 0.92 [0.58, 1.48]
TB4 Pi _−_ Codex 8 _−_ 3.4 [ _−_ 6.9, +0.2] 0.086 0.685 0.65 [0.40, 1.04]
SWE-bench Lite Pi _−_ Claude Code 8 _−_ 1.3 [ _−_ 3.8, +1.1] 0.384 1.000 0.75 [0.44, 1.29]
SWE-bench Lite Pi _−_ Codex 8 _−_ 1.5 [ _−_ 4.0, +1.0] 0.305 1.000 0.71 [0.40, 1.25]
TB2 Pi _−_ Claude Code 8 +2.4 [ _−_ 0.7, +5.8] 0.217 1.000 1.45 [0.88, 2.38]
TB2 Pi _−_ Codex 8 +1.9 [ _−_ 1.3, +5.6] 0.340 1.000 1.36 [0.80, 2.30]
TB-Science Pi _−_ Claude Code 6 _−_ 1.2 [ _−_ 5.0, +2.9] 0.641 1.000 0.86 [0.53, 1.41]
TB-Science Pi _−_ Codex 6 +0.2 [ _−_ 2.9, +3.3] 1.000 1.000 1.03 [0.68, 1.55]


_Cost:_ _ratio of mean cost per run, geometric mean over models_
TB4 Claude Code / Pi 8 1.31 [1.16, 1.51] _<_ 0.001 _<_ 0.001
TB4 Codex / Pi 8 1.28 [1.16, 1.41] _<_ 0.001 _<_ 0.001
TB4 Claude Code / Codex 8 1.03 [0.92, 1.18] 0.585 0.585
SWE-bench Lite Claude Code / Pi 8 1.97 [1.84, 2.15] _<_ 0.001 _<_ 0.001
SWE-bench Lite Codex / Pi 8 1.16 [1.08, 1.25] _<_ 0.001 0.001
SWE-bench Lite Claude Code / Codex 8 1.70 [1.59, 1.83] _<_ 0.001 _<_ 0.001
TB2 Claude Code / Pi 8 1.50 [1.38, 1.70] _<_ 0.001 _<_ 0.001
TB2 Codex / Pi 8 1.35 [1.19, 1.58] _<_ 0.001 _<_ 0.001
TB2 Claude Code / Codex 8 1.12 [1.02, 1.23] 0.045 0.135
TB-Science Claude Code / Pi 6 1.50 [1.32, 1.72] _<_ 0.001 _<_ 0.001
TB-Science Codex / Pi 6 1.41 [1.24, 1.57] _<_ 0.001 _<_ 0.001
TB-Science Claude Code / Codex 6 1.08 [0.97, 1.23] 0.264 0.528


_Table 15._ Variation in success rate and cost across harnesses (for a fixed model) and across models (in a fixed harness), measured

as noise-corrected standard deviations (SD) with 95% bootstrap intervals. Success rate is in percent, and cost is in natural-log units
( _e_ [0] _[.]_ [40] = 1 _._ 49). Ratio: harness SD divided by model SD. Pooled: SWE-bench Lite, TB2, and TB4. Off the floor and ceiling: drops
comparisons whose two pairs are both below 10% or both above 90%. TB4’s cost rows use the 17 of 24 harness comparisons and 59 of 84
model comparisons whose pairs have a recorded cost on every task, while TB-Science’s cost row uses all comparisons across the 59 of 70
tasks where every pair has a recorded cost.


**Success rate:** **SD (%)** **Cost:** **SD of log cost**


**Benchmark** **Across harnesses** **Across models** **Ratio** **Across harnesses** **Across models** **Ratio**


SWE-bench Lite 0.0 [0.0, 3.3] 15.5 [8.4, 21.7] 0.00 0.45 [0.42, 0.49] 0.97 [0.93, 1.01] 0.46
TB2 0.8 [0.0, 4.9] 11.7 [6.6, 16.3] 0.07 0.25 [0.19, 0.34] 0.97 [0.94, 1.02] 0.26
SWE-bench Lite and TB2 0.5 [0.0, 3.6] 13.7 [9.2, 17.9] 0.04 0.37 [0.34, 0.41] 0.97 [0.94, 1.00] 0.38
off the floor and ceiling 0.7 [0.0, 3.8] 13.8 [9.3, 18.1] 0.05 0.37 [0.34, 0.42] 0.97 [0.94, 1.00] 0.38


TB4 3.0 [0.0, 5.7] 19.5 [15.9, 23.1] 0.16 0.49 [0.41, 0.58] 1.44 [1.33, 1.54] 0.34
off the floor and ceiling 3.7 [0.0, 6.8] 20.4 [16.6, 24.1] 0.18 0.55 [0.45, 0.66] 1.43 [1.32, 1.53] 0.38


_Pooled_ 1.8 [0.0, 3.8] 15.9 [13.0, 18.7] 0.11 0.40 [0.37, 0.44] 1.11 [1.07, 1.15] 0.36
off the floor and ceiling 2.1 [0.0, 4.2] 16.2 [13.3, 19.1] 0.13 0.42 [0.38, 0.47] 1.10 [1.06, 1.14] 0.38


TB-Science 2.8 [0.0, 5.7] 20.6 [17.2, 23.9] 0.13 0.54 [0.46, 0.60] 1.34 [1.26, 1.42] 0.40



left out ( _p_ = 0 _._ 013–0 _._ 039). It is not statistically detectable
without runs that ended at the turn cap (14%, _p_ = 0 _._ 053),
when Fable 5, Opus 4.8, Sonnet 4.6, Sol, or Luna is left out
( _p_ = 0 _._ 050–0 _._ 34), when each model runs only in the two
harnesses that use the model provider’s native API format
(20%, _p_ = 0 _._ 11), or for Opus 5.5 alone, whose harnesses
differ on few tasks.



**Single-harness control check.** If our setup, rather than the
harnesses, produced these differences, separate sets of runs
of a single harness would show them too. Unmodified or
nearly unmodified Codex evaluates GPT-5.6 Sol and Luna
on the same 30 TB2 tasks across four sets of runs: the set
behind Section 4 (the only set with web search, in 171 of its
180 runs), the output cap’s paired control, and the preview

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 16._ Harness tax under stricter and looser rules for _similar_ success rates across SWE-bench Lite, TB2, and TB4. Comparisons:

comparisons meeting the rule overall and per benchmark (SWE-bench Lite / TB2 / TB4). Largest gap: largest observed success-rate gap
among them (%). Detectable: statistically detectable cost ratios. Floor and ceiling: both pairs below 10% or both above 90%.


**Largest** **Harness tax** **Cost**


**Rule** **Comparisons** **gap** **median** **largest** **detectable**


90% interval within _±_ 10% (main text) 36 (15 / 11 / 10) 4.4 1.33 _×_ 5.09 _×_ 25
90% interval within _±_ 7.5% 21 (11 / 4 / 6) 2.2 1.34 _×_ 4.30 _×_ 16
90% interval within _±_ 5% 9 (5 / 0 / 4) 2.2 1.34 _×_ 4.30 _×_ 7
95% interval within _±_ 10% 27 (12 / 8 / 7) 4.4 1.37 _×_ 4.30 _×_ 21
_±_ 10%, after Holm correction 15 (9 / 0 / 6) 2.2 1.41 _×_ 4.30 _×_ 12
_±_ 10%, off the floor and ceiling 23 (9 / 11 / 3) 4.4 1.30 _×_ 5.09 _×_ 15
Gap not statistically detectable 70 (23 / 24 / 23) 14.3 1.36 _×_ 6.10 _×_ 49
Every comparison with costs 72 (24 / 24 / 24) 17.5 1.37 _×_ 6.10 _×_ 51


_Table 17._ Harness tax when both harnesses call the model in its provider’s native API format (Claude Code vs. Pi with Claude models,

and Codex vs. Pi with GPT-5.6), with no translation between formats. Success: success rates of the more expensive / cheaper harness.
Equivalent: _similar_ success rates within _±_ 10% (two one-sided tests). Cost ratio: more expensive divided by cheaper mean cost per run on
tasks where both runs have a recorded cost, with 95% task-bootstrap intervals. Same-pair null: the same ratio between two halves of one
pair’s runs.


**Benchmark** **Model** **More expensive / cheaper** **Success (%)** **Equivalent** **Cost ratio [95%]**


SWE-bench Lite Claude Fable 5 Claude Code / Pi 97.8 / 96.7 yes 2.00 _×_ [1.76, 2.33]
SWE-bench Lite Claude Opus 5.5 Claude Code / Pi 94.4 / 94.4 yes 1.63 _×_ [1.48, 1.84]
SWE-bench Lite Claude Opus 4.8 Claude Code / Pi 86.7 / 82.2 yes 2.06 _×_ [1.53, 3.05]
SWE-bench Lite Claude Sonnet 4.6 Pi / Claude Code 64.4 / 66.7 yes 1.02 _×_ [0.85, 1.16]
SWE-bench Lite Claude Haiku 4.5 Claude Code / Pi 52.2 / 60.0 no 1.14 _×_ [0.94, 1.36]
SWE-bench Lite GPT-5.6 Sol Codex / Pi 73.3 / 74.4 yes 1.27 _×_ [1.16, 1.41]
SWE-bench Lite GPT-5.6 Luna Codex / Pi 55.6 / 53.3 yes 1.18 _×_ [1.05, 1.31]
TB2 Claude Fable 5 Claude Code / Pi 75.6 / 71.1 no 1.63 _×_ [1.22, 2.19]
TB2 Claude Opus 5.5 Claude Code / Pi 78.9 / 78.9 yes 1.32 _×_ [1.21, 1.48]
TB2 Claude Opus 4.8 Claude Code / Pi 68.9 / 72.2 no 1.33 _×_ [1.07, 1.88]
TB2 Claude Sonnet 4.6 Claude Code / Pi 62.2 / 65.6 yes 1.20 _×_ [1.03, 1.44]
TB2 Claude Haiku 4.5 Claude Code / Pi 41.1 / 47.8 no 1.14 _×_ [0.96, 1.39]
TB2 GPT-5.6 Sol Codex / Pi 78.9 / 83.3 no 1.76 _×_ [1.45, 2.17]
TB2 GPT-5.6 Luna Codex / Pi 72.2 / 76.7 no 1.39 _×_ [1.07, 1.99]
TB4 Claude Fable 5 Claude Code / Pi 28.6 / 33.3 no 2.14 _×_ [1.38, 3.43]
TB4 Claude Opus 5.5 Pi / Claude Code 57.1 / 57.1 yes 1.00 _×_ [0.80, 1.25]
TB4 Claude Opus 4.8 Claude Code / Pi 20.6 / 11.1 no 1.31 _×_ [1.01, 1.77]
TB4 Claude Sonnet 4.6 Pi / Claude Code 3.2 / 3.2 yes 1.72 _×_ [1.06, 2.72]
TB4 Claude Haiku 4.5 Pi / Claude Code 0.0 / 0.0 yes 1.07 _×_ [0.85, 1.36]
TB4 GPT-5.6 Sol Codex / Pi 38.1 / 41.3 no 1.58 _×_ [1.24, 1.95]
TB4 GPT-5.6 Luna Codex / Pi 9.5 / 7.9 yes 1.55 _×_ [1.18, 1.97]
TB-Science Claude Fable 5 Claude Code / Pi 14.3 / 25.7 no 1.04 _×_ [0.87, 1.25]
TB-Science Claude Opus 5.5 Claude Code / Pi 64.3 / 54.3 no 1.03 _×_ [0.84, 1.28]
TB-Science Claude Opus 4.8 Pi / Claude Code 10.0 / 5.7 no 1.44 _×_ [1.11, 1.84]
TB-Science GPT-5.6 Sol Codex / Pi 17.1 / 20.0 no 2.43 _×_ [1.65, 3.41]
TB-Science GPT-5.6 Luna Codex / Pi 4.3 / 4.3 yes 2.60 _×_ [1.83, 3.53]


Median over the 13 comparisons with equivalent success 1.32 _×_
Same-pair null, two runs of one pair (144 splits): median; 95th percentile 1.08 _×_ ; 1.26 _×_
Same-pair null scaled to three runs per task: median; 95th percentile 1.05 _×_ ; 1.14 _×_

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 18._ How often each pair lies on the cost–success frontier when tasks are redrawn (% of 10,000 draws). Bold: on the observed

frontier (Figure 2). Sonnet 4.6 and Haiku 4.5 are not evaluated on TB-Science (–). Last two rows: how often at least one of the harness’s
non-Luna pairs lies on the frontier (% of draws), and the mean number of its pairs on the frontier.


**SWE-bench Lite** **TB2** **TB4** **TB-Science**



**Claude**

**Code** **Codex** **Pi**



**Claude**

**Code** **Codex** **Pi**



**Claude**

**Code** **Codex** **Pi**



**Model**



**Claude**

**Code** **Codex** **Pi**



Claude Fable 5 **33** 38 34 0 0 0 0 _<_ 1 3 0 0 0
Claude Opus 5.5 0 **92** **57** 0 **87** **46** **74** **54** 72 **97** 26 **62**
Claude Opus 4.8 0 3 _<_ 1 0 1 0 0 0 0 _<_ 1 0 0
Claude Sonnet 4.6 0 0 0 0 0 _<_ 1 _<_ 1 0 0 - - Claude Haiku 4.5 0 0 0 0 0 0 0 7 _<_ 1 - - GPT-5.6 Sol 0 0 0 1 _<_ 1 25 0 22 _>_ **99** 0 18 _>_ **99**
GPT-5.6 Luna 25 **78** _>_ **99** 22 17 _>_ **99** **63** **56** _>_ **99** 27 37 **100**
Kimi K3 0 0 0 _<_ 1 0 4 10 _<_ 1 _<_ 1 1 1 _<_ 1



Any pair but its Luna
pair on the frontier



33 95 73 1 87 72 76 66 _>_ 99 97 40 _>_ 99



Pairs on the frontier (mean) 0.6 2.1 1.9 0.2 1.0 1.7 1.5 1.4 2.8 1.2 0.8 2.6


_Table 19._ Published success rates (%) compared with ours. Published: for TB4 and TB-Science, the leaderboard value for the same model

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


|1<br>15<br>9.<br>10<br>9.|0.9×<br>14<br>4<br>7<br>4<br>1|Col3|
|---|---|---|
|21<br>|21<br>|21<br>|
|20<br>|20<br>|20<br>|
|18|18|18|
||||
|20<br>|20<br>|20<br>|
|32<br>|32<br>|32<br>|
|32|32|32|
||||
|4|1<br>|1<br>|
||63<br>||
||60||
||2||
|32<br>|32<br>|32<br>|
|20<br>|20<br>|20<br>|
|21|21|21|
|** a**|** a**|** a**|
|4<br>|2|2|
|22<br>|22<br>|22<br>|
|27|27|27|
||||
|30<br>|30<br>|30<br>|
|28<br>|28<br>|28<br>|
|29|29|29|
||||


|14<br>14<br>15<br>9.7<br>10<br>9.4|0.1<br>2.9|Col3|Col4|Col5|
|---|---|---|---|---|
|21<br>|21<br>|21<br>|21<br>|21<br>|
|20<br>|20<br>|20<br>|20<br>|20<br>|
|18<br>|18<br>|18<br>|18<br>|18<br>|
|20<br>|20<br>|20<br>|20<br>|20<br>|
|32<br>|32<br>|32<br>|32<br>|32<br>|
|32|32|32|32|32|
||||||
|4||9|9|9|
||63<br><br>|63<br><br>|||
||60|60|||
||||||
|32<br>|17|17|17|17|
|20<br>|||||
|21|21|21|21|21|
||||||
|4<br>|||49||
|22<br>|||||
|27|27|27|27|27|
||||||
|30<br>|30<br>|30<br>|30<br>|30<br>|
|28<br>|28<br>|28<br>|28<br>|28<br>|
|29|29|29|29|29|
||||||


|Col1|2.0×<br>7<br>3<br>4<br>56<br>4<br>9<br>6|
|---|---|
|$1.33<br>||
|$0.89<br>|$0.89<br>|
|$0.6|$0.6|


|1|.1×|
|---|---|
|14<br><br>|14<br><br>|
|16<br>|16<br>|
|13|13|
|9.4<br>12<br>10<br>|9.4<br>12<br>10<br>|
|17<br>|17<br>|
|24<br>||
|17|17|
|||
|17<br>|17<br>|
|24<br>||
|18|18|
|||
|2<br>||
|3<br>|1<br>|
|3|1|
|||
|2<br>||
|22<br>||
|15|15|
|** a**|** a**|
|3<br>|0<br>|
|3<br>|2|
|24||
|||
|17<br>|17<br>|
|22<br>||
|18|18|
|||


|Col1|0.4<br>0.6<br>0|Col3|.9<br>11|Col5|
|---|---|---|---|---|
|14<br>|14<br>|14<br>|14<br>|14<br>|
|16<br>|16<br>|16<br>|16<br>|16<br>|
|13|13|13|13|13|
|9.4<br>12<br>10<br>|9.4<br>12<br>10<br>|9.4<br>12<br>10<br>|9.4<br>12<br>10<br>|9.4<br>12<br>10<br>|
|17<br>|17<br>|17<br>|17<br>|17<br>|
|24<br>|||||
|17|17|17|17|17|
||||||
|17<br>|17<br>|17<br>|17<br>|17<br>|
|24<br>|||||
|18|18|18|18|18|
||||||
|2<br>|||||
|3<br>|1<br><br>|1<br><br>|1<br><br>|1<br><br>|
||1|1|1|1|
||||||
|2<br>|||11|11|
|22<br>|||||
|15|15|15|15|15|
||||||
|3<br>|0<br>|0<br>|20||
|3<br>|2|2|||
|24|||||
||||||
|17<br>|17<br>|17<br>|17<br>|17<br>|
|22<br>|||||
|18|18|18|18|18|
||||||


|Col1|1.6×<br>5<br>1<br>1<br>0.73<br>61<br>6<br>53<br>6<br>8|
|---|---|
|$1.7<br>|5<br><br>|
|$1.6<br>|1|
|$1.08|$1.08|
|$0.4<br>$0.33<br>$0.31<br>|$0.4<br>$0.33<br>$0.31<br>|
|$1.01<br>|$1.01<br>|
|$1.34<br>||
|$0.76|$0.76|



0 25 50 75
Model calls per run





**Kimi K3**



Claude Code



Codex



Claude Code



Pi



0 25 50
Turns per run



Codex



0 15 30 45
Model calls per run



$0 $1
USD per run



$0 $1
USD per run



0 15 30
Turns per run



_Figure 13._ Main-agent turns (a), model calls by role (b), and mean cost per run (c) across all eight models on SWE-bench Lite (left) and
TB2 (right), by harness, formatted as in Figure 12. Each pair covers 90 runs.


_Table 24._ Claude Code’s subagents on TB4, by model. Subagents per run counts every started subagent that makes at least one model call,

including those launched by other subagents.


Runs with Subagents Calls per Subagent calls Subagent share Main-agent
Model Runs subagents per run subagent (median) per run of cost (%) turns per run


Fable 5 63 2 0.08 11 1.6 3.3 52.1
Opus 5.5 63 2 0.10 24 2.5 1.8 115.7
Opus 4.8 63 7 0.43 11 4.8 3.6 105.6
Sonnet 4.6 62 7 0.19 9.5 2.3 1.2 66.7
Haiku 4.5 63 2 0.03 10.5 0.3 0.3 63.5
GPT-5.6 Sol 63 63 9.49 21 291.3 62.4 162.1
GPT-5.6 Luna 63 60 4.27 38 247.3 58.3 143.7
Kimi K3 63 1 0.05 5 0.2 0.4 100.3

![](../images/source-p35-1.png)


































































|58%|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|40%|54|%<br>||||
|**pus 5.5**|**pus 5.5**|**pus 5.5**|**pus 5.5**|**pus 5.5**|**pus 5.5**|
|82%<br><br>|82%<br><br>|||||
|41%|54|%|%|%|%|
|**pus 4.8**|**pus 4.8**|**pus 4.8**|**pus 4.8**|**pus 4.8**|**pus 4.8**|
|53%<br><br>|53%<br><br>|||||
|40%|54|%|%|%|%|
|**onnet 4.6**|**onnet 4.6**|**onnet 4.6**|**onnet 4.6**|**onnet 4.6**|**onnet 4.6**|
|49%<br><br>|49%<br><br>|||20%|20%|
|0%<br>54%|0%<br>54%|||||
|**aiku 4.5**|**aiku 4.5**|**aiku 4.5**|**aiku 4.5**|**aiku 4.5**|**aiku 4.5**|
|53%<br><br>|53%<br><br>|||21%|21%|
|1%<br>54%|1%<br>54%|** l**||||
|**PT-5.6 So**|**PT-5.6 So**|**PT-5.6 So**|**PT-5.6 So**|**PT-5.6 So**|**PT-5.6 So**|
|64%<br>|64%<br>|||||
|50%<br><br>**PT-5.6 Lu**|50%<br><br>**PT-5.6 Lu**|** na**|** na**|** na**|** na**|
|68%|68%|||||
|||||||
|54%<br>|54%<br>|||||
|55%|55%|||||


|Col1|45%|Col3|Col4|Col5|Col6|29%|Col8|
|---|---|---|---|---|---|---|---|
|16%<br>|38%<br>|38%<br>|38%<br>|||38%<br>|38%<br>|
|21%|45%|45%|45%|||33%|33%|
|||||||||
||19%<br>|19%<br>||5|5|4%<br>|4%<br>|
|23%<br>|30%<br>|30%<br>|30%<br>|||42%<br>|42%<br>|
|22%|44%|44%|44%|||33%|33%|
|||||||||
||29%<br>|29%<br>|29%<br>|||44%<br>|44%<br>|
|16%|39%<br>|39%<br>|39%<br>|||38%<br>|38%<br>|
||53%|53%|53%|||32%|32%|
|||||||||
||25%<br>|25%<br>|25%<br>|||48%<br>|48%<br>|
||39%<br>|39%<br>|39%<br>|||44%<br>|44%<br>|
|17%|59%|59%|59%|||23%|23%|
|||||||||
||18%<br><br>|18%<br><br>|18%<br><br>|26%<br>|26%<br>|26%<br>|26%<br>|
|23<br>|%|31<br>|31<br>|%<br>|%<br>|34%<br>|34%<br>|
|29%||39|39|%|%|28%|28%|
|||||||||
||39%<br>|39%<br>|39%<br>|17%<br>|17%<br>|28%<br>|28%<br>|
||48%<br>|48%<br>|48%<br>|28%<br>|28%<br>||19%<br>|
|46|%|%|%|28%|28%|24%|24%|
|||||||||
||43%<br>|43%<br>|43%<br>|18%<br>|18%<br>|27%<br>|27%<br>|
|4<br>|7%<br>|7%<br>|7%<br>|31%<br>|31%<br>||19%<br>|
|4|5%|5%|5%|28%|28%|24%|24%|
|||||||||
||34%<br>|34%<br>|34%<br>|||41%<br>|41%<br>|
|18%<br>|45%<br>|45%<br>|45%<br>|||32%<br>|32%<br>|
|16%|64%|64%|64%||||19%|
|||||||||



$0 $10 $20
(b) Token cost per run (USD)











0 10K 20K 30K
(a) Input tokens of the first call





0% 25% 50% 75% 100%
(c) Share of token cost per run (mean cost at right)



_Figure 14._ Where TB4 run cost comes from across all eight models (extending Figure 6, with the runs of Figure 12). Token counts are

comparable within a model, not across tokenizers.



TaskStop. The 18 tools it never calls take 24.4K of
the 33.5K tokens of each first request, and the definition
of Workflow alone accounts for 10.2% of cost. The
shares are smaller on TB4, because longer runs spend
more on accumulated context and output (Appendix B.2.6).
Codex’s never-called tools are mostly for subagents (in the
namespace multi_agent_v1, or collaboration
with Sol), goals, and questions to the user, and their definitions make up 1–11% of its cost on SWE-bench Lite and
0.2–4% on TB4. A few TB4 runs also declare tools that the
table does not list, each at 0.0% of cost: 22 browser tools in
one Claude Code run with Opus 5.5, 25 MCP tools (22 of
them for a browser) in one Codex run with Haiku 4.5, and



four MCP tools in one Codex run each with Sonnet 4.6 and
Opus 5.5.


**Deferred tool loading on TB2.** TB2 is omitted from Table 26 because the session logs of most TB2 runs record
which tools a run calls, not which tools each request declares. Claude Code’s TB2 tool set also differs from its
SWE-bench Lite set under the same release. With the four
Claude models other than Opus 5.5, its first TB2 request
contains 18.4–23.0K tokens, compared with 32.2–33.6K
on SWE-bench Lite. In all 360 runs, Claude Code defers
the same 16 tool definitions (such as those for scheduled
jobs, git worktrees, task tracking, and web access). It sends

|HarnessTax: How Much Does the Harness Matter for Coding Agents?|Col2|Col3|
|---|---|---|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|18.7<br>|18.7<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|17.4<br>|17.4<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|22.|22.|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|13.4<br>|13.4<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|24<br>|24<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|2|2|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|||
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|||
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning||38.5<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning||38.5|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|12.5<br>15.5<br>16.2<br>|28.7<br><br>5.5<br><br>.7|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|||
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|18.0<br>|18.0<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|20.6|20.6|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|||
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|2<br>|2<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|21.<br>|21.<br>|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|23|23|
|de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br> de<br>ex<br>Pi<br>**Fable 5**<br>**Opus 5.5**<br>**Opus 4.8**<br>**Sonnet 4.6**<br>**Haiku 4.5**<br>**GPT-5.6 Sol**<br>**GPT-5.6 Luna**<br>**Kimi K3**<br>**(a) Calls and cost per call**<br>15<br>14<br>15<br>10<br>10<br>9<br>22<br>20<br>18<br>24<br>32<br>32<br>51<br>63<br>60<br>52<br>20<br>21<br>92<br>22<br>27<br>31<br>28<br>29<br>8.7¢<br>6.4¢<br>4.3¢<br>2.7¢<br>1.6¢<br>1.7¢<br>4.4¢<br>3.4¢<br>2.6¢<br>2.8¢<br>2.0¢<br>2.1¢<br>0.84¢<br>0.63¢<br>0.62¢<br>2.9¢<br>2.8¢<br>2.1¢<br>0.17¢<br>0.16¢<br>0.11¢<br>2.5¢<br>1.7¢<br>1.6¢<br>$1.33<br>$0.89<br>$0.67<br>$0.26<br>$0.16<br>$0.16<br>$0.98<br>$0.69<br>$0.47<br>$0.67<br>$0.66<br>$0.68<br>$0.43<br>$0.39<br>$0.37<br>$1.54<br>$0.56<br>$0.44<br>$0.15<br>$0.04<br>$0.03<br>$0.78<br>$0.49<br>$0.46<br>**(b) Cost shares**<br>50%<br>27%<br>28%<br>17% 17%<br>36%<br>25%<br>22%<br>44%<br>47%<br>30%<br>18%<br>21%<br>46%<br>29%<br>17%<br>44%<br>48%<br>24%<br>28%<br>22% 19%<br>29%<br>27%<br>28%<br>36%<br>44%<br>26%<br>19%<br>22%<br>25%<br>33%<br>29%<br>29%<br>37%<br>40%<br>27%<br>19%<br>22%<br>35%<br>22%<br>22%<br>36%<br>26%<br>31%<br>30%<br>38%<br>22%<br>20%<br>45%<br>23%<br>54%<br>29%<br>20%<br>53%<br>17%<br>48%<br>26%<br>53%<br>31%<br>30%<br>24%<br>33%<br>17% 18%<br>26%<br>38%<br>21%<br>29%<br>46%<br>43.4K<br>23.5K<br>11.0K<br>31.3K<br>21.8K<br>7.9K<br>47.9K<br>28.9K<br>18.6K<br>49.6K<br>31.6K<br>29.5K<br>59.4K<br>33.7K<br>30.8K<br>33.2K<br>31.1K<br>22.0K<br>46.4K<br>36.3K<br>24.3K<br>44.1K<br>25.9K<br>20.1K<br>**(c) Main-agent input**<br>77%<br>63%<br>17% 18%<br>19%<br>40%<br>36%<br>81%<br>66%<br>20%<br>27%<br>42%<br>26%<br>67%<br>16% 16%<br>51%<br>23%<br>24%<br>39%<br>47%<br>65%<br>20%<br>35%<br>29%<br>36%<br>45%<br>48%<br>56%<br>28%<br>16%<br>32%<br>41%<br>25%<br>56%<br>37%<br>58%<br>29%<br>29%<br>57%<br>76%<br>18%<br>43%<br>45%<br>21%<br>64%<br>77%<br>17%<br>46%<br>18%<br>36%<br>36%<br>25%<br>39%<br>39%<br>53%<br>**(d) Times sent**<br>11.3<br>10.8<br>12.5<br>7.1<br>8.4<br>7.5<br>18.7<br>17.4<br>22.2<br>13.4<br>24.8<br>25.8<br>27.7<br>38.5<br>38.5<br>12.5<br>15.5<br>16.2<br>28.7<br>18.0<br>20.6<br>25.5<br>21.4<br>23.7<br>** ry call)**<br>**ted context (re-sent)**<br>** ew)**<br>Instructions and tool defnitions<br>Task<br>Tool outputs<br>Model's earlier responses<br>Generated tokens, incl. reasoning|||


|50%|27%|
|---|---|
|28%<br>17% <br><br>|17%<br>36%<br><br>|
|25%<br>22%|44%|
|||
|47%<br><br>|30%<br>|
|18%<br>21%<br><br>|46%<br><br>|
|29%<br>17|%<br>44%|
|||
|48%<br><br>|24%<br> <br>|
|28%<br>22% <br><br>|19%<br>29%<br><br>|
|27%<br>28|%<br>36%|
|||
|44%<br><br><br>|26%<br><br>|
|19%<br>22%<br>2<br><br>|5%<br>33%<br><br>|
|29%<br>29|%<br>37%|
|||
|40%<br>2<br><br>|7%<br>19%<br><br>|
|22%<br>35%<br><br>|22%<br>22%<br><br>|
|36%<br>|26%<br>31%|
|||
|30%<br>38<br><br>|%<br>22%<br><br>|
|20%<br>45%<br>|23%<br>|
|54%|29%|
|||
|20%<br>53<br>|%<br>17%<br>|
|48%<br>|26%<br>|
|53%|31%|
|||
|30%<br><br> <br>|4%<br>33%<br><br>|
|17% 18%<br>26<br><br>|%<br>38%<br>|
|21%<br>29%|46%|
|||


|Col1|Col2|77%|Col4|Col5|Col6|
|---|---|---|---|---|---|
|6<br>|6<br>|3%<br>|17% <br>|18%<br>|18%<br>|
|19%|19%|40%|36|%|%|
|||||||
|||81%<br>||||
|6<br>|6<br>|6%<br>|20<br><br>|%<br>|%<br>|
|27%|27%|42||6%|6%|
|||||||
|||7%<br><br>|16%<br><br>|16%<br>|16%<br>|
|51<br>|51<br>|%<br><br>|23%<br><br>|24%<br>|24%<br>|
||3|9%|47%|||
|||||||
|6<br>|6<br>|5%<br>||20%<br>|20%<br>|
|35%<br>|35%<br>|29%<br>|36<br>|%<br>|%<br>|
||4|%|48%|||
|||||||
|56<br>|56<br>|%<br>|28%<br><br>|16%<br>|16%<br>|
|32%<br>|32%<br>|41<br>|%<br><br>|25%<br>|25%<br>|
|||56%|37|%|%|
|||||||
|58<br>|58<br>|%<br>|29%<br>|||
|29%|29%|57<br>|%|||
|||76%||18%|18%|
|||||||
|43%<br>|43%<br>||45%<br>|||
|21%|21%|64<br>|%|||
|||77%||17%|17%|
|||||||
|46%<br>|46%<br>|18<br>|%<br>36<br>|%<br>|%<br>|
|36%<br>|36%<br>|25%<br>|39<br>|%|%|
||39|%|53%|||
|||||||



0 50 100
Calls per run



0 5 10
Cost per call (¢)



0% 50% 100%
Share of cost per run



0% 50% 100%
Share of input per call



0 20 40
Per tool-output token



In (d), the count includes the first time each tool output is sent.



_Figure 15._ Calls, cost per call, and cost breakdown across all 24 model–harness pairs on SWE-bench Lite (90 runs each). Numbers at the

right give the mean cost per run in (b) and the mean input tokens per main-agent call in (c). (d) How many times each tool-output token is
sent to the model over a run, including the first time (Appendix B.2.7).



only their names upfront and loads a full definition when
the model calls ToolSearch, a tool declared in no SWEbench Lite or TB4 request (7 TB2 runs call it). Claude Code
defers none of these definitions in its 270 TB2 runs with the
GPT-5.6 models and Kimi K3, so its TB2 tool set differs by
model group.



_B.2.5_ _Extra-Cost Decomposition Over Pi_


Table 27 decomposes each harness’s extra cost over Pi into
the prefix, accumulated context (tool outputs and earlier
model responses), and output, while Table 28 reports output
tokens per main-agent turn. The source of extra cost shifts
between short and long tasks. On SWE-bench Lite, the
prefix (tool definitions and instructions) accounts for 88–
94% of Claude Code’s extra cost with Fable 5 and Opus 4.8.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 25._ Subagent behavior in Claude Code on TB4 with GPT-5.6 Sol and Luna. Most subagents gather information via shell commands

and file reads, often re-reading files another agent in the same run has already read. Values come from Claude Code’s own records; the
first row also counts started subagents that make no model call. A repeat is a tool call with the same arguments as an earlier call in the run.


GPT-5.6 Sol GPT-5.6 Luna


_Count and call depth_
Subagents started per run, by the main agent / by other subagents 6.1 / 4.6 4.0 / 0.3
Model calls per subagent: median / mean / maximum 21 / 31 / 414 38 / 58 / 754


_Subagent types_
Subagent types (% of subagents): general-purpose / Explore / Plan 83 / 14 / 3 58 / 36 / 6
Calls made by general-purpose subagents (% of subagent calls) 88 70


_Tool usage_
Subagent tool calls that run shell commands or read files (%) 91 87
Subagents that edit or write a file (%) 10 6


_Repeated work_
Subagent file reads of a file another agent has already read (%) 73 57
Subagent tool calls that repeat another agent’s call (%) 18 10
Subagents whose prompt shares _≥_ 60% of its words with an earlier subagent’s (%) 19 1
Baseline: main-agent tool calls that repeat its own earlier call (%) 10 5



On TB4, accumulated context and output exceed the prefix
in every pair with shares in Table 27 except Claude Code
with Opus 4.8, where the prefix accounts for 49%.


**Short tasks.** With the GPT-5.6 models, the prefix accounts
for only 25–41% of Claude Code’s extra cost. Their many
extra calls, mostly subagent calls, re-send tool outputs that
account for 31% (Sol) and 53% (Luna) of the extra cost.


**Long tasks.** On TB4, the prefix (tool definitions and instructions) accounts for 15–49% of Claude Code’s extra cost
with every model where Claude Code costs more, and for 7–
20% of Codex’s. Accumulated context and generated output
account for the rest, and output alone contributes 25–83%
of Claude Code’s extra cost (highest with Opus 4.8). With
Fable 5, Sonnet 4.6, and Kimi K3, Claude Code also writes
more per turn than Pi (1.36 _×_, 1.22 _×_, and 1.09 _×_ Pi’s output
per turn). With the other five models it writes 0.76–1.02 _×_
as much per turn, and with the GPT-5.6 models its extra cost
stems from making far more calls.


**Reasoning.** Recorded usage separates reasoning tokens
only for GPT-5.6 Sol, Luna, and Kimi K3 in Codex and
Pi (55–74% of output), and never for Claude models. We
estimate from re-sent reasoning in subsequent calls that
reasoning accounts for 61% of Claude Code’s output with
Fable 5 on TB4, compared with 65% in Pi.


_B.2.6_ _Prefix-to-Context Cost Crossover_


Table 29 shows when the accumulated context overtakes
the prefix in cumulative cost across all eight models and
three harnesses (defined in Appendix C.3). Claude Code’s
large prefix delays this crossover. With Claude models on
SWE-bench Lite, 14% of its runs pass it, compared with



79% in Codex and 97% in Pi. On TB4, where runs are
longer, 79% of Claude Code’s runs pass it.


Each Claude Code call on TB4 also adds 3.2–4.3 _×_ as much
to the accumulated context as on SWE-bench Lite across
the Claude models other than Haiku 4.5 (2.9–3.5K tokens
vs. 0.8–1.0K, or roughly 3,000 vs. 800 with Fable 5). With
Haiku 4.5, each call adds 0.9–1.0K tokens on both benchmarks, pushing its TB4 crossover to call 45. Because Pi’s
prefix is small, 97% of its SWE-bench Lite and TB4 runs
pass the crossover.


**Extra-cost** **shift** **across** **the** **crossover.** Pairing Claude
Code and Pi runs on the same task and repetition shows
that the prefix’s share of Claude Code’s extra cost falls
once its runs pass the crossover, even within one benchmark
(Fable 5; split as in Table 27). On SWE-bench Lite, where
88 of the 90 Claude Code runs end before the crossover,
the prefix accounts for 94% of the extra cost. On TB2, it
accounts for 80% in the 57 pairs where the Claude Code run
ends before the crossover, and for 34% in the 33 pairs where
the run passes it. On TB4, 47 of the 63 Claude Code runs
pass the crossover, and in those pairs the prefix accounts for
22% of the extra cost.


_B.2.7_ _Tool-Output Exposure Across Calls_


Table 30 reports each tool-output token’s average _exposure_
across all eight models and three harnesses: the number of
times a tool-output token is sent to the model (including the
first call in which it enters context, regardless of whether
the model references it). Every subsequent call that retains
a tool output pays for it again. An average tool output is
sent 20–112 times on TB4 depending on the model–harness
pair, and 7–40 times on SWE-bench Lite and TB2.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 26._ Definitions of never-called tools and their share of cost (%) by model on SWE-bench Lite and TB4, for Claude Code (top) and

Codex (bottom). A tool counts as never called when no run of the model–harness pair calls it. A dot marks a tool called in at least one run,
a blank marks an undeclared tool, and 0.0 denotes values below 0.05%. Shares sum across every call carrying the definition, including
subagent calls. Row multi_agent_v1: Codex’s five subagent tools, which some requests declare as a single definition. Runs: on TB4,
only the runs whose records keep the tool defnitions.


SWE-bench Lite TB4


Category Tool


_Claude Code_
Multi-agent workflows Workflow 10.2 2.5 10.8 6.4 6.3 5.2 3.2 7.2 3.0 0.7 2.8 2.3 5.3 1.3 1.4 3.0
Design-system sync DesignSync 4.2 4.2 4.5 3.4 2.6 3.0 1.7 3.0 1.2 1.2 1.0 2.2 0.6 0.6 1.3
Scheduled jobs CronCreate 2.2 2.2 2.3 1.7 1.3 1.5 0.9 1.5 0.6 0.6 0.6 0.5 _·_ 0.3 0.3 0.6
CronDelete 0.2 0.2 0.2 0.2 0.1 0.1 0.1 0.1 0.1 0.0 0.1 0.0 _·_ 0.0 0.0 0.1
CronList 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.0 0.0 0.0 0.0 0.1 0.0 0.0 0.0
Loop wake-ups ScheduleWakeup 1.9 2.3 2.0 1.2 1.2 1.0 _·_ 1.3 0.6 0.6 0.5 0.4 1.0 0.2 _·_ 0.6
Git worktrees EnterWorktree 1.9 1.9 2.0 1.6 1.5 1.7 1.3 1.3 0.6 0.5 0.6 0.5 1.0 0.7 0.7 0.6
ExitWorktree 1.2 1.2 1.3 1.0 0.9 1.1 0.8 0.8 0.4 0.3 0.4 0.3 0.6 0.4 0.5 0.4
Code-review findings ReportFindings 1.0 1.0 1.0 0.8 0.6 0.7 0.4 0.7 0.3 0.2 0.3 0.2 0.5 0.1 0.1 0.3
Notebooks NotebookEdit 0.8 0.8 0.9 0.5 0.5 0.5 0.3 0.6 0.2 0.2 0.3 0.2 0.4 0.3 0.2 0.2
Task tracking TaskCreate 1.2 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
TaskGet 0.5 0.5 0.4 0.3 _·_ _·_ 0.3 0.1 _·_ 0.1 0.3 _·_ _·_ 0.1
TaskList 0.6 0.6 0.5 0.4 _·_ _·_ 0.4 0.2 _·_ 0.1 0.3 _·_ _·_ 0.2
TaskUpdate 1.7 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
Background tasks TaskOutput 0.7 _·_ 0.4 _·_ _·_ _·_ _·_ _·_ _·_ 0.2 _·_ _·_ _·_ _·_
TaskStop _·_ _·_ _·_ 0.3 0.3 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
Subagents, messages Agent 1.3 1.4 _·_ _·_ _·_ _·_ _·_ 0.9 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
SendMessage 0.7 2.7 _·_ _·_ _·_ _·_ _·_ 0.5 0.2 _·_ _·_ _·_ 0.4 _·_ _·_ 0.2
ListAgents 0.5 0.1 0.0
Skills Skill 0.8 0.8 0.9 0.7 0.6 _·_ _·_ 0.6 _·_ 0.2 0.3 _·_ _·_ _·_ _·_ 0.2
Notifications PushNotification 0.0
File writes Write _·_ 0.3 _·_ 0.3 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
File reads Read _·_ 0.8 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_


All never-called tools (% of cost) 31.2 22.9 27.1 19.3 16.8 14.8 8.7 19.4 7.5 3.5 7.1 6.0 12.1 4.0 3.9 7.9
Tools never called / declared 18/23 16/19 13/23 16/23 14/23 10/23 9/23 15/23 13/23 33/40 11/23 15/26 11/23 10/23 9/23 14/23
Runs 90 90 90 90 90 90 90 90 43 62 38 41 45 47 50 39


_Codex_
Subagents spawn_agent 4.4 4.4 3.0 3.4 2.6 1.8 0.9
send_input 1.1 1.1 0.8 0.8 0.6 0.4 0.2
wait_agent 0.5 0.5 0.4 0.4 0.3 0.2 0.1
close_agent 0.4 0.4 0.3 0.3 0.2 0.2 0.1
resume_agent 0.3 0.3 0.2 0.2 0.2 0.1 0.1
collaboration 2.4 0.8
multi_agent_v1 4.2 _·_ 0.8 _·_ _·_
Goals create_goal 0.5 0.3 0.5 0.3 0.4 0.3 0.1 0.1 0.1 0.1 0.2 0.1
get_goal 0.2 0.1 0.2 0.1 0.1 0.1 0.0 0.0 _·_ 0.0 _·_ 0.0
update_goal 1.2 0.8 1.2 0.8 0.9 0.7 0.3 0.1 0.2 0.2 0.5 0.2
Questions to the user request_user_input 1.3 0.8 1.3 0.9 1.0 0.9 0.8 0.7 0.3 0.2 0.2 0.2 0.5 0.3 0.2 0.2
Plans update_plan 0.5 0.3 _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_ _·_
Image viewing view_image 0.2 0.1 _·_ 0.2 _·_ 0.1 _·_ _·_ _·_ _·_ _·_ _·_


All never-called tools (% of cost) 10.5 6.7 9.8 7.0 7.7 3.3 0.8 5.8 0.7 1.2 0.5 0.4 3.9 1.1 0.2 1.9
Tools never called / declared 11/13 7/9 9/13 10/13 9/13 2/4 1/3 10/13 4/9 9/13 3/9 8/13 29/38 2/4 1/3 9/13
Runs 90 90 90 90 90 90 90 90 61 63 62 59 63 46 45 5



Shell commands and file reads generate at least 90.7% of
tool-output cost across all 24 model–harness pairs on the
three benchmarks (counting Codex’s code-execution tool as
a shell), whereas file edits account for at most 5.1%.


_B.2.8_ _Claude Code Version Difference for Opus 5.5_


Opus 5.5 runs on Claude Code 2.1.280, whereas the other
Claude Code pairs on SWE-bench Lite run on 2.1.224.
Claude Code sends a smaller first request and makes fewer
calls with Opus 5.5 on release 2.1.280 than with Opus 4.8



on 2.1.224. Because release and model change together, this
comparison reflects the pair rather than the release alone.


**First** **request** **and** **calls.** On SWE-bench Lite, Claude
Code’s first request with Opus 5.5 contains 25,336 tokens
and declares 19 tools, compared with 32,176 tokens and 23
tools with Opus 4.8 on 2.1.224 (Pi’s first request contains
2,553 tokens). The tokenizers of Opus 5.5 and Opus 4.8
split identical text into nearly the same number of tokens
(1.60 and 1.58–1.60 tokens per token of a common reference tokenizer), so the smaller request reflects the harness.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 27._ Extra-cost decomposition over Pi by model, shown as the share of extra cost (%) from each input component and from output.

Extra cost equals mean cost per run minus Pi’s (when negative, shares decompose Pi’s extra cost). Shares are omitted where the two costs
differ by less than 15%, with task and compaction input accounting for the small remainder. On TB4, means cover all runs with per-call
records, which include every run with a recorded cost (61–63 of 63 per pair) except for Codex with Kimi K3 (59 of 62 priced runs; $8.57
per run vs. $9.79 in Table 7).


Share of the extra cost (%)



Tool
definitions



Other
prefix



Tool
outputs



Earlier
responses Output



Model Harness



Extra cost
($ per run)



_SWE-bench Lite_
Fable 5 Claude Code 0.66 66 28 _−_ 4 0 10
Codex 0.22 39 53 _−_ 6 2 12
Opus 5.5 Claude Code 0.10 62 55 _−_ 16 _−_ 6 9
Codex 0.00        -        -        -        -        Opus 4.8 Claude Code 0.50 68 20 0 0 12
Codex 0.22 32 43 11 _−_ 1 15
Sonnet 4.6 Claude Code _−_ 0 _._ 01 - - - - Codex _−_ 0 _._ 02        -        -        -        -        Haiku 4.5 Claude Code 0.05 - - - - Codex 0.02        -        -        -        -        GPT-5.6 Sol Claude Code 1.10 31 10 31 7 20
Codex 0.12 40 43 11 3 3
GPT-5.6 Luna Claude Code 0.12 18 7 53 8 14
Codex 0.01 33 44 20 0 3
Kimi K3 Claude Code 0.33 56 10 1 18 15
Codex 0.04        -        -        -        -        

_TB4_
Fable 5 Claude Code 14.02 6 17 6 45 25
Codex 11.07 4 9 11 31 44
Opus 5.5 Claude Code _−_ 0 _._ 05 - - - - Codex 3.51 7 13 26 _−_ 17 71
Opus 4.8 Claude Code 3.95 16 33 7 _−_ 46 83
Codex 13.83 3 8 17 28 44
Sonnet 4.6 Claude Code _−_ 6 _._ 62 _−_ 5 _−_ 7 20 98 _−_ 4
Codex _−_ 2 _._ 22 _−_ 6 _−_ 13 35 168 _−_ 86
Haiku 4.5 Claude Code _−_ 0 _._ 05 - - - - Codex _−_ 0 _._ 17 _−_ 12 _−_ 18 54 67 7
GPT-5.6 Sol Claude Code 23.25 5 10 37 15 29
Codex 2.64 3 8 52 27 11
GPT-5.6 Luna Claude Code 0.63 8 11 42 9 30
Codex 0.30 2 5 50 37 10
Kimi K3 Claude Code _−_ 8 _._ 21 _−_ 2 _−_ 3 18 87 2
Codex _−_ 6 _._ 13 0 _−_ 3 13 89 1


_Table 28._ Mean output tokens per main-agent turn, by model and harness.


SWE-bench Lite TB4


Model Claude Code Codex Pi Claude Code Codex Pi


Fable 5 507 460 383 2,703 2,057 1,984
Opus 5.5 412 372 377 2,463 1,771 2,413
Opus 4.8 443 402 377 2,374 2,324 2,402
Sonnet 4.6 530 446 532 3,307 3,018 2,707
Haiku 4.5 346 269 391 627 670 687
GPT-5.6 Sol 194 320 306 550 647 707
GPT-5.6 Luna 205 350 281 549 590 720
Kimi K3 574 440 484 1,659 1,449 1,529



Opus 5.5 runs make 9.7 calls on average in Claude Code
and 9.4 in Pi, compared with 22.0 and 18.2 for Opus 4.8.


**Cost** **compared** **with** **Pi.** Claude Code costs 1.63 _×_,
1.32 _×_, and 1.00 _×_ as much as Pi with Opus 5.5 on SWEbench Lite, TB2, and TB4, compared with 2.00 _×_ and 2.14 _×_
with Fable 5 on SWE-bench Lite and TB4.



**B.3** **Controlled Component Studies:** **Full Results**


No single change to Codex has a statistically detectable
effect on success rate, though several substantially change
cost. Enabling subagents increases cost by 3.0 _×_ at high
effort and 10–24 _×_ at max effort, while the smaller tool sets
(called directly, without code mode) and the tool-output cap
cost less in most comparisons. In Claude Code, compacting
earlier makes TB4 runs take longer at both lower thresholds,

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 29._ When the accumulated context overtakes the prefix in cumulative cost across all eight models and three harnesses. _Calls_ : median

calls per run. _Runs past_ : share of runs whose accumulated context costs more than their prefix by their last call. _Crossover call_ : the first
call at which the cumulative cost of the accumulated context exceeds that of the prefix across all runs reaching that call (Appendix C.3). A
dash indicates that the accumulated context never overtakes the prefx while at least fve runs remain.


SWE-bench Lite TB2 TB4



Crossover

call Calls



Runs
past (%)



Crossover

call Calls



Runs
past (%)



Crossover

call



Harness Model Calls



Runs
past (%)



Claude Code Fable 5 14 2  - 10 37 9 38 75 8
Opus 5.5 9 8         - 7 22 8 53 87 6
Opus 4.8 18 10 45 10.5 48 11 83 97 15
Sonnet 4.6 21 12 39 12 46 11 40.5 69 13
Haiku 4.5 46.5 39 66 13 50 12 54 68 45
GPT-5.6 Sol 44 74 17 36 39 25 244 98 25
GPT-5.6 Luna 79 94 15 39 50 23 247 94 32
Kimi K3 28.5 33 26 13 23 21 68 89 13


Codex Fable 5 13 61 11 11 37 19 56 89 3
Opus 5.5 9 83 3 9 81 3 123 97 3
Opus 4.8 16 67 14 16.5 37 32 120 100 4
Sonnet 4.6 29 88 8 20.5 52 19 63 93 3
Haiku 4.5 63.5 94 19 23.5 83 4 60 97 8
GPT-5.6 Sol 18 92 6 13 66 6 53 100 5
GPT-5.6 Luna 20 92 4 18 70 6 90 100 5
Kimi K3 25 81 10 15.5 41 16 79 98 8


Pi Fable 5 13 99 3 10 81 4 25 92 2
Opus 5.5 8 99 2 8 96 2 64 97 3
Opus 4.8 11 91 4 12 100 2 54 100 3
Sonnet 4.6 28.5 100 3 14 89 2 59 90 2
Haiku 4.5 60 97 7 22 83 3 60 100 6
GPT-5.6 Sol 18.5 97 3 11 94 3 62 100 2
GPT-5.6 Luna 25.5 97 3 14 93 2 88 100 2
Kimi K3 26 100 4 13 92 3 73 97 2


_Table 30._ Average tool-output exposure ( _×_ ) by model and harness. On TB4, Pi has the highest exposure with four of the eight models,

Codex with three, and Claude Code with Fable 5. Exposure equals tool-output tokens summed across all model inputs (including the call
where an output frst enters context) divided by total tool-output tokens returned.


TB4 SWE-bench Lite TB2


Model Claude Code Codex Pi Claude Code Codex Pi Claude Code Codex Pi


Fable 5 51.9 42.8 43.3 11.3 10.8 12.5 12.8 12.7 10.5
Opus 5.5 19.7 47.7 83.9 7.1 8.4 7.5 12.2 13.6 11.1
Opus 4.8 31.1 43.8 57.0 18.7 17.4 22.2 17.2 22.0 21.4
Sonnet 4.6 26.0 46.5 78.4 13.4 24.8 25.8 17.0 18.7 17.5
Haiku 4.5 44.5 50.1 48.2 27.7 38.5 38.5 33.9 31.0 37.1
GPT-5.6 Sol 21.7 66.8 53.9 12.5 15.5 16.2 12.1 27.1 17.8
GPT-5.6 Luna 29.9 86.1 62.6 28.7 18.0 20.6 22.9 40.4 31.7
Kimi K3 41.0 59.7 112.3 25.5 21.4 23.7 14.7 21.1 20.6



raises cost at 100.8K tokens, and lowers the success rate at
64.8K, each by a statistically detectable amount.


_B.3.1_ _Overview of All Comparisons_


Table 31 lists every Codex comparison in Section 8, each
compared with its own control (experimental setups in Appendix D), and Figures 7, 16, and 17 plot them. Table 34 reports the compaction study. Table 31 holds 24 comparisons
with a variant’s own control: four for subagents, twelve for



tool sets, two for tool descriptions, and six for tool outputs.


**SWE-bench Lite, TB2 at max effort, and GPT-5.6 Luna.**
Figure 16 shows the panels omitted from Figure 7: subagents at max effort on SWE-bench Lite and TB2, and the
tool sets with GPT-5.6 Luna. They match Figure 7. Enabling subagents increases Codex’s cost by 10–24 _×_ without
a statistically detectable gain in success rate, and with Luna
no tool set changes the success rate by a statistically de

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 31._ Every Codex comparison in Section 8, each compared with its own control. Cost shows the recorded cost per run or the change

in mean cost per run, and success rate shows the absolute change in percent. Brackets give 95% task-bootstrap intervals. _≡_ marks _similar_
success rates within _±_ 10% (two one-sided tests), evaluated only when compared with a variant’s own control.


Comparison Model Cost per run or change in cost Success-rate change (%)


_Subagent delegation:_ _subagents enabled vs. default instructions, 15 tasks; 4 runs at high effort, 3 runs at max effort_
TB2, high effort Sol $0.93 _→_ $2.84 per run; ratio 3.0 _×_ [2 _._ 5 _,_ 4 _._ 0] _−_ 3 _._ 3 [ _−_ 13 _._ 3 _,_ +5 _._ 0]
SWE-bench Lite, max effort Sol $1.12 _→_ $26.93 per run; ratio 24.1 _×_ [21 _._ 1 _,_ 28 _._ 2] [a] _−_ 4 _._ 4 [ _−_ 11 _._ 1 _,_ 0] _≡_
TB2, max effort Sol $1.60 _→_ $15.90 per run; ratio 10.0 _×_ [7 _._ 5 _,_ 13 _._ 8] [a] _−_ 15 _._ 6 [ _−_ 33 _._ 3 _,_ 0]
TB-Science, max effort [b] Sol $8.67 _→_ $123.26 per run; ratio 14.2 _×_ [9 _._ 2 _,_ 22 _._ 5] +4 _._ 4 [ _−_ 15 _._ 6 _,_ +26 _._ 7]


_Tool set:_ _Pi4 and Native4 vs. their own unmodified Codex runs, 15 tasks × 3 runs, 12 comparisons_ _[c]_

SWE-bench Lite, TB2, TB4 Luna, Sol _−_ 63 to +67% _−_ 8 _._ 9 to +2 _._ 2


_Tool set on TB2 and TB4, each vs. its own unmodified Codex runs (Figures 7c–d and 16c–d)_ _[c]_

TB2, Pi4 Luna _−_ 27% [ _−_ 49 _, −_ 3] +2 _._ 2 [ _−_ 11 _._ 1 _,_ +20 _._ 0]
Sol _−_ 22% [ _−_ 43 _,_ +13] [d] 0 _._ 0 [ _−_ 14 _._ 3 _,_ +18 _._ 1]
TB2, Native4 Luna _−_ 11% [ _−_ 21 _,_ +5] _−_ 2 _._ 2 [ _−_ 11 _._ 1 _,_ +6 _._ 7]
Sol _−_ 21% [ _−_ 35 _, −_ 7] [d] _−_ 7 _._ 6 [ _−_ 15 _._ 2 _, −_ 1 _._ 0] [d]

TB4, Pi4 Luna +67% [ _−_ 13 _,_ +225] +2 _._ 2 [0 _._ 0 _,_ +6 _._ 7] _≡_
Sol _−_ 63% [ _−_ 84 _, −_ 19] _−_ 8 _._ 9 [ _−_ 28 _._ 9 _,_ +11 _._ 1]
TB4, Native4 Luna _−_ 29% [ _−_ 63 _,_ +28] _−_ 4 _._ 4 [ _−_ 13 _._ 3 _,_ +4 _._ 4]
Sol _−_ 37% [ _−_ 68 _,_ +12] 0 _._ 0 [ _−_ 17 _._ 8 _,_ +17 _._ 8]


_Tool descriptions:_ _concise vs. unmodified Codex, 15 tasks × 4 runs_ _[e]_

TB2 Sol +2% [ _−_ 5 _,_ +12] +5 _._ 0 [ _−_ 1 _._ 7 _,_ +11 _._ 7]
Luna +2% [ _−_ 8 _,_ +11] +5 _._ 0 [ _−_ 3 _._ 3 _,_ +15 _._ 0]


_Tool-output variants vs. unmodified Codex paired with the cap, TB2_
Lowfat Luna _−_ 13% [ _−_ 24 _,_ 0] +2 _._ 2 [ _−_ 3 _._ 3 _,_ +8 _._ 9] _≡_
Sol _−_ 5% [ _−_ 18 _,_ +5] _−_ 2 _._ 2 [ _−_ 10 _._ 0 _,_ +4 _._ 4] _≡_
Preview Luna _−_ 24% [ _−_ 35 _, −_ 7] _−_ 3 _._ 3 [ _−_ 10 _._ 0 _,_ +1 _._ 1] _≡_
Sol _−_ 3% [ _−_ 14 _,_ +10] _−_ 1 _._ 1 [ _−_ 7 _._ 8 _,_ +4 _._ 4] _≡_
Tool-output cap Luna _−_ 26% [ _−_ 36 _, −_ 12] [f] _−_ 1 _._ 1 [ _−_ 7 _._ 8 _,_ +5 _._ 6] _≡_
Sol _−_ 14% [ _−_ 21 _, −_ 6] [f] _−_ 5 _._ 6 [ _−_ 14 _._ 4 _,_ +2 _._ 2]


aThe ratio of the two configurations’ mean recorded cost per run (Appendix D.1). bCompared with unmodified Codex runs of the
same 15 tasks. Runs with subagents enabled had native web search disabled. Counted as failures, the three passes that fetched
benchmark files give 24.4% ( _−_ 2 _._ 2; Appendix B.3.4). Five tasks improve, five worsen, and five tie (sign-flip _p_ = 0 _._ 85). c2
variants _×_ 3 benchmarks _×_ 2 models; Appendix B.3.5 gives each test. [d] Across seven runs per task in two batches (three and
four), each compared with its own unmodified Codex runs (Appendix D.2). Native4’s cost saving does not survive Holm
correction ( _p_ = 0 _._ 065), and its lower success rate is not statistically detectable (sign-flip _p_ = 0 _._ 125). [e] With Sol, compared
with the unmodified Codex runs of the subagent row at high effort. With Luna, compared with its own unmodified Codex runs
(Appendix D.3). [f] Both survive Holm correction across the four same-setup comparisons.



tectable amount (Figure 17 gives each tool set’s cost change
compared with its own Codex runs).


_B.3.2_ _Success Rate Pooled over All Variants_


Table 32 pools success-rate changes within each Codex
variant and across all seven. No pooled change is statistically detectable. Across 25 comparisons and 2,580 runs
(excluding TB-Science and entering Sol’s two TB2 toolset groups separately), the success rate changes by _−_ 1 _._ 9%

[ _−_ 5 _._ 0 _,_ +1 _._ 0]. Its 90% interval, [ _−_ 4 _._ 4 _,_ +0 _._ 6], lies within
_±_ 5%, ruling out an average change larger than 5% (two
one-sided tests; Appendix G.3). A conditional logit model
with the same strata also detects no change (odds ratio 0.77

[0 _._ 54 _,_ 1 _._ 17], _p_ = 0 _._ 22).



**Statistical pooling.** We fit one common change in success
rate with a fixed effect for each task within each comparison (465 strata), making the estimate a weighted mean of
within-task differences with weights _n_ 1 _n_ 0 _/_ ( _n_ 1 + _n_ 0) for
_n_ 1 and _n_ 0 graded runs in the two configurations. The pool
excludes TB-Science, includes each TB2 tool set with Sol
twice (three runs per task compared with its own Codex runs,
and four runs per task compared with the Codex runs of the
four-run study), and compares the preview and Lowfat
variants with unmodified Codex under the subscription login. Bootstrap intervals, including for the conditional logit
model, use 20,000 task-bootstrap draws that resample tasks
within each benchmark jointly across comparisons because
the studies share tasks and some comparisons share their
Codex runs.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**





















70

60

50

40

30













50

40

30

20



10



|Subagents enabled<br>(a) TB2, GPT-5.6 Sol (b<br>80<br>Max efof rt<br>70|Col2|Col3|Col4|) SWE-bench Lite, GPT-5<br>Max efof rt<br>24.1× −4.4%<br>$10 $20<br>Cost p|
|---|---|---|---|---|
||Max efort|Max efort||Max efort|
||||||
||||||
||||||
|~~10.0× −15.6%~~|~~10.0× −15.6%~~|~~10.0× −15.6%~~||24.1× −4.4%|


|: change in cost, change in success rate<br>Tool set<br>Pi4 Native4<br>(c) TB2, GPT-5.6 Luna (d) TB4, GPT-5.<br>20<br>15|Col2|Col3|Col4|Col5|Col6|Col7|Col8|6 Luna|
|---|---|---|---|---|---|---|---|---|
||||||||||
||||||||||
||||||||||
|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%||||||
|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%||~~+67~~<br>−29|~~% +2.2%~~<br>% −4.4%|
|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|~~−27% +2.2%~~<br>−11% −2.2%|0.2<br>$0.4<br>$0.6<br>|0.2<br>$0.4<br>$0.6<br>|0.2<br>$0.4<br>$0.6<br>|


_Figure 16._ Companion panels to Figure 7, drawn the same way, for SWE-bench Lite, TB2 at max effort, and GPT-5.6 Luna. (a, b) Codex
with subagents enabled and unmodified Codex under the same setup. Claude Code and Pi are shown for reference from Section 4 (high
effort, or max on TB4). In (c, d), each tool set is compared against its own unmodified Codex runs at high effort, and (c) shares its plotted
Codex point with Figure 7h on the same tasks and effort (Appendix D.2).


_Table 32._ Change in success rate pooled within each Codex variant and across all seven. Brackets give 95% task-bootstrap intervals. The

joint band is a simultaneous 90% band across the seven variants, whereas the pooled rows report their 90% interval. The exact sign-flip
test across tasks determines whether a change is statistically detectable (subagents enabled: _p_ = 0 _._ 055), and the bootstrap intervals
quantify its size. Runs: summed over each row’s comparisons, so a control run shared by several comparisons counts once in each (2,580
distinct runs across all seven).


Variant Benchmarks and models Runs Success-rate change (%) Joint 90% band


Subagents enabled SWE-bench Lite (max); TB2 (max, high); Sol 300 _−_ 7 _._ 3 [ _−_ 14 _._ 6 _, −_ 1 _._ 3] [ _−_ 15 _._ 5 _,_ +0 _._ 8]
Pi4 tool set 3 benchmarks _×_ 2 models; TB2, Sol twice 660 _−_ 1 _._ 2 [ _−_ 8 _._ 3 _,_ +7 _._ 2] [ _−_ 10 _._ 7 _,_ +8 _._ 3]
Native4 tool set 3 benchmarks _×_ 2 models; TB2, Sol twice 660 _−_ 3 _._ 3 [ _−_ 7 _._ 8 _,_ +1 _._ 0] [ _−_ 8 _._ 7 _,_ +2 _._ 0]
Concise tool descriptions TB2 _×_ 2 models 240 +5 _._ 0 [ _−_ 0 _._ 9 _,_ +11 _._ 5] [ _−_ 2 _._ 5 _,_ +12 _._ 5]
Tool-output cap TB2 _×_ 2 models, paired control 360 _−_ 3 _._ 3 [ _−_ 9 _._ 4 _,_ +2 _._ 8] [ _−_ 10 _._ 7 _,_ +4 _._ 1]
Preview TB2 _×_ 2 models, vs. subscription login 360 _−_ 1 _._ 7 [ _−_ 5 _._ 0 _,_ +1 _._ 7] [ _−_ 5 _._ 6 _,_ +2 _._ 3]
Lowfat TB2 _×_ 2 models, vs. subscription login 360 +0 _._ 6 [ _−_ 2 _._ 8 _,_ +4 _._ 4] [ _−_ 3 _._ 9 _,_ +5 _._ 0]


All seven, pooled 25 comparisons 2,940 _−_ 1 _._ 9 [ _−_ 5 _._ 0 _,_ +1 _._ 0] 90%: [ _−_ 4 _._ 4 _,_ +0 _._ 6]
Without subagents enabled 22 comparisons 2,640 _−_ 1 _._ 3 [ _−_ 4 _._ 2 _,_ +1 _._ 6] 90%: [ _−_ 3 _._ 7 _,_ +1 _._ 2]



**Scope of the pooled bound.** It bounds the average rather
than individual variants. Jointly across the seven variants, the 90% bands still allow a single change of up to
15.5% (12.4% without subagents enabled). The bound
holds whether each run, each comparison, or each variant is
weighted equally (smallest margins 4.11–4.81%) and when
the cap is compared with unmodified Codex under the subscription login (4.27–4.91%), though not when excluding
the preview and Lowfat variants, which rarely trigger
(5.02–5.47%).


**Pooled within each variant.** No variant’s change is statistically detectable, before or after Holm correction. The
largest change, _−_ 7 _._ 3% [ _−_ 14 _._ 6, _−_ 1 _._ 3] with subagents enabled across 300 runs, rests on 8 of 30 tasks (exact sign-flip
_p_ = 0 _._ 055).



_B.3.3_ _Subagent Delegation_


Enabling subagents increases Codex’s cost by 3.0 _×_ at high
effort on TB2 (Figure 7a) and by 10–24 _×_ at max effort
on SWE-bench Lite and TB2 (Figure 16a–b; setup in Appendix D.1), without a statistically detectable gain in success
rate. At max effort, Sol starts about 20 subagents per run
(19.9 on SWE-bench Lite, 20.8 on TB2).


At high effort on TB2, Sol starts subagents in all 60 runs
(2.9 per run), which account for 58% of the cost. The
variant costs more on all 15 tasks ( _p_ = 0 _._ 0002 after Holm
correction), and its success rate changes by _−_ 3 _._ 3% ( _p_ =
0 _._ 75). At max effort, the success rate falls by 4.4% on SWEbench Lite, where two of 15 tasks differ and the rates are
_similar_ at _±_ 10%, and by 15.6% on TB2, where six tasks
differ ( _p_ = 0 _._ 16). Neither drop is statistically detectable.
Subagents do not shorten runs: agent wall time rises by

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



1.24 _×_ on TB2 at high effort, 1.54 _×_ on SWE-bench Lite at
max effort, and 1.28 _×_ on TB2 at max effort.


_B.3.4_ _Subagent Trajectory Analysis on TB-Science_


Subagents raise the success rate consistently on two TBScience tasks, and most of those passes come with task answers fetched online by subagents, which every TB-Science
task forbids. On most other tasks, runs with subagents enabled fail the same hidden tests as Codex’s runs. We inspect
every main-agent and subagent session of the 45 runs with
subagents enabled and the 45 unmodified Codex runs of the
same 15 tasks. Table 33 lists the tasks whose results differ.


**Shared hidden-test failures.** Of the 31 failing runs with
subagents enabled, 28 fail at least one hidden test that a
failing Codex run of the same task also fails (Table 33).


**Coordination overhead.** Concurrency and depth limits
refuse 43% of 4,842 attempts to start a subagent, and subagents themselves start 78% of the 2,736 subagents. The
main agent does not shed work. It makes 279 model calls
per run compared with 135 in Codex’s runs, and its context
compacts in 31 of 45 runs compared with 8 of 45.


**Online** **lookups** **by** **subagents.** Every TB-Science task
forbids online solutions and task-specific hints. In this configuration, where our patch starts each subagent with a fresh
conversation, the harness gives the task prompt only to the
main agent, and each subagent sees only what its parent
writes to it. Codex’s logs keep these subagent prompts encrypted, so we cannot inspect what each parent passes on.
Subagents go online in 35 of 45 runs (5.7 subagents per
such run on average), whereas the main agents never do.
Unmodified Codex never goes online across its 45 control
runs on these tasks. Subagents search for the benchmark’s
canary string (a marker embedded in its files) in 8 runs and
fetch the benchmark’s own files in 3 runs, all of which pass.
Some agents state that they set such material aside, yet the
submitted work matches it, as on tumor-immune-interface.
Claude Code’s subagents break the same rule (Section 7;
Appendix E.5), so the pattern holds in both harnesses we run
with subagents. We report official verifier grades. Counting
the three runs that fetch benchmark files as failures leaves
11 passes out of 45 (24.4%) with subagents enabled, compared with Codex’s 12 (Figure 7b, dashed). Counting the
two additional passes that use the source study’s own labels (tumor-immune-interface and spatial-cell-annotation)
as failures leaves 9 passes (20.0%).


_B.3.5_ _Tool Sets_


Figure 17 shows all twelve tool-set comparisons, each variant compared with its own unmodified Codex runs across
three runs per task (on TB2 with Sol, across seven runs per



task in two batches, as in Figure 7c; setup in Appendix D.2).
No change in success rate is statistically detectable. One
cost saving survives Holm correction: Pi4 on TB4 with
Sol.


At a _±_ 10% margin, three comparisons have _similar_ success rates and nine are inconclusive. The widest interval is [ _−_ 28 _._ 9, 11.1] (Pi4 on TB4 with Sol). Four of the
twelve cost changes are statistically detectable, and one survives Holm correction: Pi4 on TB4 with Sol ( _−_ 63% [ _−_ 84,

_−_ 19]). Native4 on TB2 with Sol ( _−_ 21% [ _−_ 35, _−_ 7])
does not survive Holm correction ( _p_ = 0 _._ 065), and its 7.6%
lower success rate is not statistically detectable ( _p_ = 0 _._ 125).
Pi4 with Luna costs more on SWE-bench Lite and TB4
(+3% and +67%, mostly from one task), neither by a statistically detectable amount. On TB4 with Sol, both variants’
savings come mostly from one task, takens-embedding-lean,
where unmodified Codex’s runs average $47 and $20 per
run across the two studies (passing 3 of 6 runs) while both
variants fail every run at $1.2–2.1 each.


_B.3.6_ _Tool-Output Handling_


**Matched-control comparisons.** The cap costs 26% less
than its paired unmodified Codex runs with Luna and 14%
less with Sol (Table 31; setup in Appendix D.5). Both savings survive Holm correction across the four same-setup
comparisons (adjusted _p_ _<_ 0 _._ 001 and _p_ = 0 _._ 006). No
change in success rate is statistically detectable. At a
_±_ 10% margin, the cap’s success rate is _similar_ to that of
its paired Codex runs with Luna (90% interval [ _−_ 6 _._ 7 _,_ 4 _._ 4]),
and the test is inconclusive with Sol ([ _−_ 13 _._ 3 _,_ 1 _._ 1]). Compared with Lowfat, which shares the same setup and
rarely triggers, the preview changes the success rate by

_−_ 5 _._ 6% [ _−_ 13 _._ 3 _,_ 1 _._ 1] with Luna and +1 _._ 1% [ _−_ 2 _._ 2 _,_ 5 _._ 6] with
Sol, and changes cost by _−_ 12 _._ 8% [ _−_ 28 _._ 4 _,_ 3 _._ 2] and +2 _._ 5%

[ _−_ 10 _._ 0 _,_ 15 _._ 8]. None of these changes is statistically detectable.


**Cost-difference** **decomposition.** Fewer tool-output tokens per call account for most of the cap’s saving compared
with its paired Codex runs: _−_ 21 _._ 5% [ _−_ 27 _._ 8 _, −_ 12 _._ 0] of the

_−_ 25 _._ 8% total change with Luna and _−_ 12 _._ 7% [ _−_ 19 _._ 4 _, −_ 3 _._ 3]
of _−_ 14 _._ 3% with Sol across our five-part decomposition (Appendix D.6; 90 matched runs per model, with each part
expressed as a percentage of the paired runs’ mean cost per
run). Each of the other four parts shifts cost by at most
3.5% (other input per call: _−_ 2 _._ 1% with Luna and _−_ 1 _._ 1%
with Sol; calls per run: _−_ 3 _._ 5% and +2 _._ 9%; cache-read input share: +2 _._ 7% and _−_ 1 _._ 7%; output tokens: _−_ 1 _._ 4% and

_−_ 1 _._ 7%), and every 95% interval lies within _±_ 9.1%. The
cap reduces tool-output tokens per call by 44% with Luna
and 30% with Sol, while the number of calls changes little
( _−_ 5% and +4%).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 33._ TB-Science tasks on which Codex with subagents enabled and unmodified Codex differ, alongside trajectory findings. The two

middle columns report passing runs out of three (the last row sums out of 15 across five tasks). Codex denotes unmodified Codex runs on
the same tasks.
Task Codex Subagents enabled Trajectory findings


_Subagents enabled pass more often_
tumor-immune-interface 0 3 Subagents download the source study’s cell labels (3 runs) and
the benchmark’s grading key (2 runs). All three submissions
match the reference on 75 of 75 clusters, whereas unmodified
Codex runs match 56–61 and fail.
small-area-equivalence 1 3 In one run, a subagent downloads the task’s reference solution.
In the other two, subagents find nothing online, compare models
in parallel, and audit the solver.
geometric-pharmacophore-alignment 1 2 Subagents download the targets’ deposited crystal structures in
all three runs, including one that the task withholds. Failing
runs in both configurations fail the same strain test.
rdkit-ic-constraints 0 1 One run passes, and failing runs in both configurations fail the
same three tests.
tamp-skill-planning 0 1 One run passes, and failing runs in both configurations miss the
same success threshold.


_Subagents enabled pass less often_
dna-storage-codec 3 1 Subagent designs store more data (33.9–34.7 KB vs.
31.5–33.6 KB). One decoder runs past the 60-s limit, and
another fails to build its C helper during testing.
spatial-cell-annotation 2 1 In one failing run, the main agent keeps all four changes from a
final reviewing subagent, moving labels away from the
reference, e.g., to “CD56-bright natural killer cell” (score 0.87
vs. a 0.95 bar). Subagents fetch the source study’s label lists in
all three runs.
mendota-ice-phenology 2 1 Both failing runs miss the same winter’s ice-off date as Codex’s
failing run, even though one fetches the lake’s official ice record.
masked-spherical-remap 1 0 Runs fail 1–6 of 22 hidden tests, whereas Codex’s failing runs
fail 1–2.
protein-active-learning 1 0 All three runs miss both ranking gates (NDCG@50 of
0.09–0.20, whereas Codex’s passing run reaches 0.37).


Five other tasks 1 1 baseline-free-localization, highdim-mediation-debiasing,
hysteretic-aquifer-control,
nanoindentation-property-extraction, and xrd-multiphase-qpa:
both configurations fail the same or overlapping tests, and only
highdim-mediation-debiasing passes once in each configuration.



_B.3.7_ _Compaction_


Compaction, which replaces accumulated context with a
summary once the context window fills, triggers mostly
in long runs (Figure 19; setup in Appendix D.7). Only
1 of 2,160 SWE-bench Lite runs compacts (Claude Code
with Sol), and only 2 of 2,160 TB2 runs do (both Claude
Code with Sonnet 4.6). On TB4, 419 of 1,504 runs compact at least once. On TB-Science, Claude Code compacts
in 69 of 70 runs with Opus 5.5 (5.2 times per run on average). Whether a long run compacts depends mostly on
the context window the harness assumes for the model and
whether the harness applies proactive compaction to that
model (Table 39). Claude Code compacts near its 167Ktoken threshold with every model except Haiku 4.5 and
Fable 5, to which it applies no proactive compaction threshold. Codex compacts near 245K tokens with every model
except Haiku 4.5. Pi compacts in 26 of its 504 TB4 runs, 23



of them with GPT-5.6, for which its window is 272K tokens
(vs. 200K or 1M with the other models). On TB-Science, Pi
compacts in 40 of its 140 runs with GPT-5.6 and in 1 of its
70 runs with Kimi K3.


**Changing** **the** **compaction** **threshold.** At both lower
thresholds (Table 34), 13 of the 15 tasks cost more than at
the default threshold, and no task’s success rate rises. With
the 1M-token window, the context on the same task grows
to about 670K tokens without compacting (Figure 20). The
success-rate drop at 64.8K tokens survives Holm correction
across the three modified settings (exact sign-flip _p_ = 0 _._ 016,
adjusted 0 _._ 047). At 100.8K, the success-rate drop is not statistically detectable ( _p_ = 0 _._ 063; 5 of 15 tasks differ), and the
cost increase does not survive Holm correction ( _p_ = 0 _._ 029,
adjusted 0 _._ 088).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



**(a) Change in success rate (%)**







**TB2, GPT-5.6 Luna**



**TB2, GPT-5.6 Sol**



**TB4, GPT-5.6 Luna**



**TB4, GPT-5.6 Sol**



Pi4
Native4


Pi4
Native4


Pi4
Native4


Pi4
Native4


Pi4
Native4


Pi4
Native4


|L<br>S|una<br>ol|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||
|**   L**<br>**   S**|**   una**<br>**   ol**||||||


|Col1|Col2|Col3|to 3.25|
|---|---|---|---|
|||||
|||||
|||||
|||||



−30 −20 −10 0 10 20
Variant minus its own Codex runs



Pi4 Native4
**(b) Cost ratio**


0.0 0.5 1.0 1.5
Variant / its own Codex runs



_Figure 17._ All twelve tool-set comparisons, each variant compared with its own unmodified Codex runs (on TB2 with Sol, matching

Figure 7c). Error bars show pointwise 95% task-bootstrap intervals.


_Table 34._ Claude Code with Opus 5.5 on 15 TB4 tasks, by compaction threshold. Values are means across tasks, with each task weighted

equally, and changes are measured relative to the default threshold with 95% paired task-bootstrap intervals in brackets. Statistically
detectable changes are wall time at both lower thresholds, success rate at 64.8K, and cost at 100.8K.


**Success rate (%)** **Cost per run (USD)** **Wall time per run (h)**


**Compactions**



**Compacts at** **Runs**



**per run** **Mean** **Change** **Mean** **Change** **Mean** **Change**



64.8K tokens 45 19.1 42.2 _−_ 24.4 [ _−_ 40.0, _−_ 11.1] 20.17 1.47 _×_ [0.98, 2.19] 1.84 1.56 _×_ [1.14, 2.24]
100.8K tokens 45 12.4 53.3 _−_ 13.3 [ _−_ 24.4, _−_ 4.4] 23.38 1.70 _×_ [1.20, 2.19] 1.96 1.66 _×_ [1.11, 2.23]
167K tokens (default) 30 3.6 66.7 13.76 1.18
Never (1M-token window) 45 0 64.4 _−_ 2.2 [ _−_ 8.9, +4.4] 12.89 0.94 _×_ [0.76, 1.20] 0.85 0.72 _×_ [0.59, 0.96]



**Output** **and** **cache-write** **overhead.** At 100.8K tokens,
output costs 1.98 _×_ as much as at the default threshold
($14.37 vs. $7.25 per run) and cache writes cost 1.69 _×_
as much, while cache reads (the cost that compaction is
meant to reduce) fall by $0.22 per run; extra cost therefore
comes from output and cache writes rather than accumulated context. Runs at the lower thresholds compact 3.5–5.3
times as often, and at 100.8K they take 177 main-agent turns
instead of 141.


**Repeated-compaction guard at 64.8K tokens.** After a
compaction, the context still holds 28–45K tokens, and the
largest turn in each run that Claude Code stops adds 22–
70K, so a 64.8K threshold fills again almost at once. Claude
Code’s guard against repeated compaction then ends a third
of the runs (15 of 45), which count as failures and hold



down the mean cost at 64.8K. Without them, the success
rate at 64.8K is still 13% below the default’s on the same 13
tasks (64% vs. 77%), close to the drop at 100.8K.


**1M-token window (no compaction).** With the 1M-token
window, never compacting has no statistically detectable
effect on cost or success rate, and the largest context of a
run averages 356K tokens. Cache reads cost $2.59 more per
run than at the default threshold, while output costs a third
less and cache writes cost a quarter less. On the 10 tasks
where the default compacts, runs take 121 main-agent turns
instead of 201. On the other 5 tasks, both settings pass 80%
of runs at comparable cost.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



**(b) Cost**
× default


2× 1×

← worse better →



**(c) Wall time**
× default


2× 1×

← worse better →



**Compacts**


At 64.8K


At 100.8K

Never
(1M window)



**(a) Success rate**
change (%)


−20 0

← worse better →



![](../images/source-p46-1.png)

![](../images/source-p46-2.png)

![](../images/source-p46-3.png)

_Figure 18._ Change in success rate (%), cost ( _×_ default), and wall

time ( _×_ default) for Claude Code with Opus 5.5 on 15 TB4 tasks
when it compacts earlier (at 64.8K or 100.8K tokens) or never
(with a 1M-token window), relative to its default threshold of
167K tokens. Black line: the default (167K). Dark bars, bold
values, *: statistically detectable. Table 34 gives each change with
its 95% interval.


**C** **PER-CALL** **COST ACCOUNTING**


This appendix details the per-call cost attribution, call-role
classification, and cost-crossover methodology supporting
Section 6 and Appendix B.2.


**C.1** **Input and Output Cost Attribution**


**Per-call records.** Per-call attribution uses stored API requests and responses on SWE-bench Lite, primarily harness session logs on TB2 (which omit tool definitions), and
stored requests or session logs on TB4. Section 6 analyzes
all 5,824 runs on SWE-bench Lite, TB2, and TB4 whose
call costs sum to their recorded usage when priced as in Appendix G.2 (Table 4, which also counts 1,242 TB-Science
runs and 3,718 Section 8 runs with per-call records).


**Input** **token** **attribution.** Because each call re-sends
most of an earlier call’s input and appends new items, we
track items across calls using provider-reported input token
counts.


1. For each call, we find the earlier call in the same conversation thread whose input is the longest exact prefix
of the current call’s input. Shared items keep their
token counts.


2. New input tokens equal the growth in the input. New
items from the model (its previous response) receive
the previous call’s output tokens. New items from
the harness (tool outputs and added text) split the remainder in proportion to their length under a common
reference tokenizer.


3. We split the first call of a thread using the same length
measure, scaled to the model’s tokenizer.



4. We assign a call’s input cost by position: cache reads
first, then cache writes, and finally fresh input. The
parts therefore sum to the call’s input cost, and the calls
sum to the run’s cost.


Reasoning tokens are billed as output when generated and
as input whenever a subsequent call re-sends them in the
request context.


**Context and output components.** Each call’s cost divides
into three categories:


  - _Prefix_ (sent before the model acts), comprising _tool def-_
_initions_ (tool schemas declared on the request), _instruc-_
_tions_ (the system prompt, developer or system messages, and text injected by the harness in the user’s turn,
such as reminders, environment details, and project
guidance files), and the _task_ (the first user message).


  - _Accumulated context_ (appended as the run proceeds),
comprising _tool outputs_ and _earlier model responses_
(text, tool-call arguments, and re-sent reasoning).


  - _Output_, comprising all model-generated text, tool calls,
and reasoning.


Most session logs do not separate instructions from tool
definitions, so across most of TB2 and part of TB4 the two
form a single combined category (hatched in Figure 6).


**Pairwise cost-difference decomposition.** To decompose
the cost difference between two harnesses, we subtract each
component’s mean cost per run in the cheaper harness from
that in the more expensive harness and divide by the difference in total cost per run. A component’s share is negative
when it costs less in the more expensive harness.


**Included runs.** Every comparison uses all runs with percall records, and each pair’s mean averages across its runs.
On SWE-bench Lite, we use all 90 runs of each model–
harness pair, matching Section 4. TB2 enters only analyses
that do not require tool definitions, such as how often tool
outputs are re-sent (Table 30) and when the accumulated
context overtakes the prefix (Table 29). On TB4, we use
one run per task across all 63 tasks, and paired comparisons
use the tasks where both runs have per-call records.


**C.2** **Call-Role Classification**


Each model call has one of three roles: a main-agent turn, a
subagent call, or an auxiliary call, such as a session-title or
compaction request. Figures 5 and 12 plot Pi’s compaction
calls separately from other auxiliary calls, whereas Claude
Code’s compaction requests count as auxiliary (see below).

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



![](../images/source-p47-1.png)



100

75

50

25

0

6


4


2





![](../images/source-p47-2.png)













































0

Claude Claude Claude Claude Claude GPT-5.6 GPT-5.6 Kimi K3



Claude
Fable 5



Claude
Opus 5.5



Claude
Opus 4.8



Claude
Sonnet 4.6



Claude
Haiku 4.5



Sol



GPT-5.6



GPT-5.6



Luna



100

75

50

25

0

6


4


2





![](../images/source-p47-3.png)

![](../images/source-p47-4.png)











Claude Code

Codex

Pi



























0

Claude Claude Claude GPT-5.6 GPT-5.6 Kimi K3



Claude
Fable 5



Claude
Opus 5.5



Claude
Opus 4.8



Sol



GPT-5.6



GPT-5.6



Luna



_Figure 19._ How often the main agent compacts its accumulated context in our runs. (a) TB4, every run with call records on Section 4’s 63

tasks. (b) TB-Science, one run per task.




- = _n p_ + _h_ _[n]_ [(] _[n][ −]_ [1)]



Claude Code records each call’s role directly. Its output
tags every subagent message with the tool call that started
the subagent, and its session logs store each subagent’s
transcript in a separate file. We match each call to these
records, and calls absent from them (mostly session-title and
compaction requests) count as auxiliary. Pi has no subagent
tool, so all of its non-compaction calls are main-agent turns.
Codex’s records name the thread of each request, and its
rollouts mark any agents it spawns. By default, Codex
restricts subagents to explicit user requests, and they appear
in only four runs.


We take each call’s role from the harness’s own records,
because a request that shares a prefix with an earlier one can
come from a compaction rather than a new subagent. Total
calls, cost per call, run cost, cost by part, and exposure do
not depend on call roles.


**C.3** **Prefix and Accumulated-Context Cost Scaling**


**Token and dollar scaling.** If the prefix has _p_ tokens and
each call adds _h_ tokens to the accumulated context, the first



_n_ calls send


_n_

 



 - _p_ + _h_ ( _k −_ 1)



2



_k_ =1



input tokens, so the prefix’s share of the input falls as the
run grows. In dollars, the accumulated context overtakes the
prefix sooner than in tokens. Newly added context costs the
full input price (or the cache-write price of 1 _._ 25 _×_ input),
whereas the re-sent prefix is mostly read from cache at a
tenth of the input price or less (Table 41). Although 79–97%
of SWE-bench Lite input tokens are cache reads (90–97%
in every pair except Pi with Opus 5.5), input still accounts
for 54–83% of total cost.


**Crossover call definition.** For each run, we sum call by
call the input cost of the prefix and of the accumulated context (including compaction input), split as in Appendix C.1.
A run _passes_ the crossover if, by its final call, its accumulated context costs more than its prefix. For a model–harness
pair on one benchmark, the _crossover call_ is the first call

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



60K

30K

0


100K

50K

0


160K

80K

0


600K

300K



0



0 100 200 300 400 500
Model call of the main agent



_Figure 20._ Main-agent context at each model call in one run per

compaction setting (Claude Code with Opus 5.5 on the TB4 task
sglang-qwen-burst, showing the median-cost run of each setting).
At lower thresholds, the context fills again soon after each compaction, whereas with the 1M-token window it grows to about
670K tokens without compacting. Each drop marks a compaction,
and the dashed line marks the threshold. Each strip uses its own
vertical scale.


at which the total cost of the accumulated context exceeds
that of the prefix across all runs with at least that many calls
(stopping once fewer than five runs remain; results in Appendix B.2.6). Pooling across runs prevents a few runs with
large early tool outputs from setting the crossover within
the first few calls.


**D** **CONTROLLED STUDY** **EXPERIMENT**
**SETUP**


Each controlled study changes one component of a harness,
keeps everything else fixed, and compares the variant with
the unmodified harness on the same tasks: four studies modify Codex, and one changes when Claude Code compacts its
accumulated context (Appendix D.7). Appendix B.3 reports
every result and confidence interval.


**Setup.** The four Codex studies modify delegation instructions (Appendix D.1), the tool set (Appendix D.2), tool
descriptions (Appendix D.3), and tool-output handling (Appendices D.4 and D.5). All four run Codex 0.146.0 (referred to simply as “Codex” in Section 8) at high effort with
GPT-5.6 Sol and Luna, except the delegation study, which
runs Sol only (at high effort on TB2 and at max effort on
SWE-bench Lite, TB2, and TB-Science). At max effort, the



delegation study runs Codex with a small patch that applies
Claude Code’s subagent defaults (Appendix D.1). On SWEbench Lite, TB2, and TB4, the delegation, tool-set, and
tool-description studies evaluate 15 tasks per benchmark,
selected before any controlled-study run by their mean pass
rate across the model–harness pairs in our runs. On SWEbench Lite and TB2, we select the tasks with the lowest pass
rate strictly between 0% and 80%. On TB4, we draw five
tasks at random from each of three pass-rate bands (above
0% and below 15%, 15–35%, and 35–80%). On TB-Science,
the delegation study takes the first 15 tasks in a fixed order
that ranks tasks by how many of Codex’s three unmodified
runs with Sol are valid and breaks ties at random, with no
filter on pass rate or cost. The tool-output study uses the 30
TB2 tasks of Section 3. Tests follow Appendix G.3, with
Holm correction within the family of comparisons specified
for each study below; a run whose verifier does not finish
within its 900-second time limit counts as a failure. Where
a run costs about a dollar or less (TB2 at high effort), we
run each task four to seven times for subagents, the tool sets
with Sol, and the concise descriptions to narrow the confidence intervals. Every other Codex setting runs three times
per task. With Sol, four variants (subagents enabled at high
effort, concise descriptions, Pi4, and Native4) run four
times per task and share one set of unmodified Codex runs.
Each tool set also runs three times per task compared with
its own Codex runs, giving seven runs per task in total (Appendix D.2). With Luna, the concise descriptions run four
times per task compared with their own unmodified Codex
runs. For subagents and concise descriptions with Sol, we
apply Holm correction across the four variants that share
one set of unmodified Codex runs. We correct Pi4’s and
Native4’s estimates across all seven runs per task within
the twelve tool-set comparisons (Appendix D.2). Because
the concise descriptions with Luna have their own control,
their tests stand alone.


**D.1** **Subagent Delegation**


**Default delegation policy.** In Codex 0.146.0, Sol uses the
version-2 multi-agent tools. Without a custom policy, only
the ultra effort level adds instructions that let the model start
subagents on its own. Every other level adds instructions
that allow a subagent only when the user or a project instruction file explicitly asks for one. In this version, ultra
requests the same API reasoning effort as max, so ultra differs from max only in the delegation instructions. Our other
runs confirm that unmodified Codex almost never delegates:
across 1,937 runs of unmodified Codex spanning eight models, only four start subagents (two with Claude Sonnet 4.6
on TB2, and one each with Claude Fable 5 and Claude Sonnet 4.6 on TB4), and Sol and Luna start none in 243 runs
each. A separate 1,080-run comparison with Luna and Sol
on SWE-bench Lite, TB2, and TB4 disables subagents or

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



applies Claude Code’s subagent settings, comparing each
configuration with its own unmodified Codex runs. Neither
configuration starts a subagent.


**Control** **and** **variant** **setup.** Both configurations run
Codex 0.146.0 with Sol in two effort settings. At high
effort, the control and variant differ in a single configuration
value (the delegation instructions), while keeping unmodified Codex’s tools, subagent limits, and effort. At max effort,
both configurations also apply Claude Code 2.1.224’s local
subagent defaults through a small patch to Codex 0.146.0
(included in our data release): up to 20 concurrent subagents
excluding the main agent, depth three, a fresh conversation
for each subagent, and the parent’s model and effort for
every subagent. The control keeps Codex’s explicit-requestonly instructions, whereas the subagent-enabled variant replaces that instruction block throughout the agent tree with
the delegation instructions Codex uses at ultra, leaving the
rest of the system prompt unchanged. At max effort, each
configuration runs the 15 SWE-bench Lite and 15 TB2
tasks of the tool-set study three times, with Holm correction
across the two benchmarks. At high effort, each configuration runs the 15 TB2 tasks four times, corrected alongside
the other variants that share its Codex runs (above), while
the TB-Science comparison stands alone. On TB-Science,
the subagent-enabled variant runs 15 tasks three times at
max effort (with native web search disabled), compared
with three unmodified Codex runs per task, one of which
Section 4 reports. Run cost sums every model call across
the main agent and all subagents in the agent tree, priced as
in Appendix G.2, and each cost ratio divides the variant’s
mean cost per run by the control’s. We do not evaluate Luna
because Codex 0.146.0 defers Luna’s spawn tool and omits
it from Luna’s initial tool list, so testing delegation with
Luna would also require changing tool exposure.


**D.2** **Tool-Set Variants (Pi4 and Native4)**


**Tool** **execution** **and** **variants.** In our unmodified GPT5.6 Codex configuration, the model invokes tools from
JavaScript submitted to the exec tool (code mode),
where a single call can invoke several tools (Figure 21); Codex also exposes a few tools directly, such
as request_user_input and, with Sol, the subagentspawning tools. Both four-tool variants replace Codex’s
tool set while keeping the rest of Codex unchanged,
so neither can start subagents. Native4 exposes four
Codex tools directly (exec_command, write_stdin,
apply_patch, and view_image) without code mode.
Pi4 instead routes direct calls to Pi 0.73.1’s read, bash,
edit, and write, bringing Pi’s tool behavior (including
each tool’s output selection) without Pi’s agent loop.



**Runs and controls.** Each of the two tool-set studies contains 540 scored runs in Codex 0.146.0: 15 tasks per benchmark, two models, two conditions, and three repetitions. We
pair each variant with its own unmodified Codex runs and
apply Holm correction across the twelve comparisons (two
tool sets, three benchmarks, and two models). Figure 7c–d
and Figure 16c–d compare each variant against its own unmodified Codex runs at high effort. Each panel plots one
Codex baseline point and places each variant at that point
shifted by its own change. On TB2 with Sol, this baseline
point is the one shared by Figure 7a and g. On TB4, it is the
mean of both studies’ Codex runs, and on TB2 with Luna,
it matches the Codex point of Figure 7h on the same tasks
and effort. Native Pi points from Section 4 on the same 15
tasks (using the subscription login on TB2 and max effort
on TB4) are plotted for reference only. On TB2 with Sol,
each variant runs seven times per task across two batches,
each paired with its own unmodified Codex runs: three runs
per task against the tool-set study’s three, and four against
the four shared with the subagent and concise-description
studies. We compute each variant’s change within each
batch, average the two changes with weights three and four
(averaging cost ratios on the log scale), and apply exact signflip tests across tasks to this weighted average. Figure 7c,
Table 31, and the twelve tool-set comparisons report this
weighted estimate, while the pooled success-rate analysis
(Appendix B.3.2) enters the two batches separately. Intervals come from 20,000 task-bootstrap draws that keep all
repetitions and both conditions of a task together.


**D.3** **Concise Tool Descriptions**


**Design.** The concise variant shortens only the text of
Codex’s tool descriptions, leaving tool names, parameter
schemas, JSON structure, tool order, grammars, and handlers unchanged. For example, “The apply_patch tool
can be used to edit files. This is a FREEFORM tool, so do
not wrap the patch in JSON.” becomes “Edit files with a
raw patch; do not wrap it in JSON.” With either model, the
first call of every concise run carries 492 fewer input tokens
than Codex’s, equal to 5% of Sol’s first-call input and 6% of
Luna’s (7,775 tokens on average). A comprehension check
verifies that the shorter text preserves the same information:
Sol answers 39 questions about the tools from the descriptions alone, three times each, and gets all 117 answers right
on both the concise text and Codex’s original descriptions.


**Analysis.** For both cost and success rate, we average each
configuration’s four runs within a task and weight the 15
tasks equally. Intervals come from 20,000 task-bootstrap
draws, and tests are exact sign-flip tests across tasks.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


**(a) Shared execution loop**


**(b) Tool-call paths inside the Codex controller**



![](../images/source-p50-1.png)

**Unmodified**











Unmodified Codex also exposes model-dependent direct tools.















_Figure 21._ Tool execution paths in unmodified Codex and the two four-tool variants. Native4 and Pi4 skip Codex’s code-mode

execution, and Pi4 also replaces the tool implementations. All three paths retain the Codex controller. (a) Tool results become input to
later model requests. (b) The unmodified nested-tool path and the two replacements, which can format results differently.



**D.4** **Tool-Output Handling Variants**


**Default truncation and variant policies.** All three tooloutput variants modify only the formatted tool result returned to the model, never the command the model invokes.
By default, Codex keeps the head and tail of each tool
output (about 10,000 tokens with GPT-5.6 models) before
sending it to the model (Figure 22). The tool-output cap
keeps the head and tail of each output within 2,000 tokens, discarding the middle irrecoverably. Lowfat applies
command-specific filters before Codex’s own handling and
passes all other outputs through unchanged. The Pi-style
preview keeps the head and tail within 2,000 lines and
50 KiB while saving the full output to a file that the agent
can page through; unlike Pi (whose shell tool keeps the tail
and whose read tool keeps the head), preview retains both
ends so it isolates output policy within Codex rather than
reproducing Pi.


**D.5** **Tool-Output Experimental Setup and Activation**


We compare all three tool-output variants with the unmodified Codex runs paired with the cap, because Codex under a
different access and web-search setup can differ in cost by
roughly as much as the variants themselves (by 22.5% with



Sol; with Luna, 95% interval _−_ 27% to +29%).


**Controls** **and** **run** **configuration.** The study schedules
180 runs per configuration (30 TB2 tasks, two models, and
three repetitions), all routed through the API gateway without web search. Every scheduled run in every configuration
is scored and priced, so the shared comparison includes all
180 runs per configuration (90 per model), matched by task,
model, and repetition for both cost and task success. Apart
from the filtered outputs, the Lowfat integration makes no
change visible to the model.


**Truncation and filter activation.** Across its 180 runs, the
tool-output cap truncates 576 outputs across 107 runs (59
of 90 with Luna and 48 of 90 with Sol), and no full output
is recoverable. The Pi-style preview truncates 18 outputs across 15 of 180 runs (10 of 89 Luna runs with output
records and 5 of 90 Sol runs), all exceeding 50 KiB, and
agents read a saved file once. Lowfat modifies only 3 of
3,451 outputs across 1 of 89 eligible Luna runs and 2 of 89
Sol runs: of its 3,451 filter checks, 2,092 encounter compound or dynamic commands, 886 encounter incomplete
outputs, and 313 encounter unsuccessful commands, all of
which its filters skip.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



**(a) Unmodified Codex**















**(b) Tool-output cap (2k tokens)**















**(c) Pi-style recoverable preview**



![](../images/source-p51-1.png)

















**(d) Lowfat**















Native formatting includes tool/code-mode budgets; context trimming adds its serialization allowance.

Pi-style may preview aggregates again; retrieved pages return through the tool-output path.


_Figure 22._ Tool-output handling pipeline in unmodified Codex and the three modified variants. Each row follows a tool result toward the

accumulated context and the next model request, with colored stages marking modified handling. The Pi-style file stores the bytes of that
result (which may be a single polling segment), and code-mode aggregates can create a separate recoverable preview. Ineligible Lowfat
outputs pass through unchanged.



**Intervals.** All intervals are 95% task-bootstrap intervals
with 20,000 draws that keep a task’s repetitions and variants
together, recomputing pooled means from the resampled
runs. For the same-setup comparisons of Appendix B.3.6
(the cap vs. its paired Codex runs and the preview vs.
Lowfat, across two models), we apply Holm correction
across the four comparisons for each outcome using exact
two-sided sign-flip _p_ -values.


**D.6** **Five-Part Cost-Difference Decomposition**


We decompose the difference in mean cost per run between
two configurations into five exact terms: calls per run, tooloutput tokens per call, other input tokens per call, the share
of input read from the cache, and output tokens.


For each configuration we count, per run, the model calls
_n_, the input tokens _P_ (cached tokens included), the cached
tokens _K_, the output tokens _O_, and the tool-output tokens
_T_ among the input. _T_ comes from the per-call split of
Section 6 (Appendix C.1): we split each call’s input tokens
into content classes, and _T_ sums the tool results present
in the call, counted on every call that re-sends them. With



cache share _h_ = _K/P_, the effective input price is _p_ =
_p_ fresh _−_ _h_ ( _p_ fresh _−_ _p_ cache), plus 0 _._ 25 _p_ fresh _W/P_ for the
_W_ input tokens billed at the cache-write rate (the cache
writes recorded in nine unmodified runs, and all uncached
input in every other run, whose records do not separate
cache writes; Appendix G.2). The mean cost per run is then

_Pp_ ¯ + ¯ _Op_ output. Writing _P_ ¯ = _n_ ( _t_ + _q_ ), with _t_ and _q_ the tooloutput and other input tokens per call, the cost difference
between two configurations splits into five exact parts via
midpoint weights: calls per run _p_ ˜ ˜ _s_ ∆ _n_, tool-output tokens
per call _p_ ˜ ˜ _n_ ∆ _t_, other input tokens per call _p_ ˜ ˜ _n_ ∆ _q_, cache
share _P_ [˜] ∆ _p_, and output _p_ output ∆ _O_ [¯], where a tilde denotes
the mean of the two configurations and _s_ = _t_ + _q_ . For the
cap and its paired control, we use all 180 pairs, and the split
reproduces the cost changes of Section 8.3 ( _−_ 25 _._ 8% and

_−_ 14 _._ 3%).


**D.7** **Compaction Threshold**


**Setup.** To test when Claude Code compacts its accumulated context (replacing earlier turns with a summary),
Claude Code 2.1.280 runs Opus 5.5 at max effort on 15 TB4
tasks drawn at random with a fixed seed from the 63 TB4

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



tasks: 10 tasks whose Section 4 run with this harness and
model compacted, and 5 whose run did not. Four settings
run from one configuration:


  - the default, which compacts at about 167K tokens (two
runs per task);


  - compaction at 100.8K or 64.8K tokens, set
with Claude Code’s CLAUDE_AUTOCOMPACT_
PCT_OVERRIDE at 56 and 36 (three runs per task
each);


  - the same model with its 1M-token window,
claude-opus-5-5[1m], whose nominal threshold of about 967K tokens no run reaches (three runs
per task; through the API gateway, Claude Code
compacts it only if a request is rejected as too long).


Each threshold applies to the main agent and to its subagents. Web tools are enabled in all four settings (whereas
Section 4’s TB4 runs disable them), so we compare each
setting with the study’s own runs at the default threshold.
All 165 runs of the design (15 tasks, 11 runs each) count.


**Scoring and statistical analysis.** Runs stopped by Claude
Code’s guard against repeated compaction count as failures,
whereas a run ended by a refusal keeps the verifier’s grade,
matching Section 4’s TB4 runs (3 of the study’s 17 runs in
which the main agent’s request is refused pass). A run’s cost
is Claude Code’s reported cost total at the end of the run,
which matches its tokens priced as in Table 41 to within
0.15%. Because Claude Code reports a running total after
each top-level turn, we take its final reported total. Wall
time is the agent’s runtime. Every mean weights the 15 tasks
equally. Intervals are 95% paired task-bootstrap intervals,
and tests are exact sign-flip tests across all 2 [15] sign patterns
of the per-task differences, with Holm correction across the
three modified settings.


**Compaction** **detection** **in** **end-to-end** **runs.** Figure 19
and Appendix B.3.7 count the main agent’s compactions in
Section 4’s runs. Pi and Claude Code log each compaction
directly. Codex records compactions only in its session
rollouts, so in our call records a compaction appears as a
drop of more than 20K input tokens on the next call.


**E** **QUALITATIVE TRAJECTORY ANALYSIS**


This observational analysis inspects full run archives and
sample trajectories without modifying any harness component; Table 35 classifies how the scored TB-Science runs
with Opus 5.5 end, and Table 37 classifies the scored TB4
runs with Opus 4.8.



**E.1** **Scope and Inspection Protocol**


We classify how each scored run of the compared pairs
ends and read a sample of trajectories in full. Our primary
comparison pairs Claude Opus 5.5 in Claude Code and Pi
on TB-Science.


  - **Main comparison.** Claude Opus 5.5 at max reasoning
effort under Claude Code 2.1.280 and Pi 0.85.1 across
all 70 TB-Science 0.1 tasks with an 8 h budget per run
(the 70 runs per harness scored in Section 4). We parse
all 140 run archives.


  - **Cross-checks.** Claude Fable 5 and GPT-5.6 Sol under
the same two harnesses, plus Sol under Codex 0.146.0.
For other pairs, we inspect only the logs of crashed
runs. We do not parse Codex’s runs with Opus 5.5,
which Table 35 classifies from the run records.


  - **Configuration.** Table 39 lists each harness’s context
window and compaction threshold. With its 1M-token
window, Pi compacts only near 984K tokens.


  - **Definitions.** A run ends at a _limit outside the model_
when one of the harness’s own limits stops it: a request
rejected for its size, a tool call still open at the 8 h deadline after at least 2 h, or a model response stream that
stays idle longer than the harness’s wait limit. Table 35
lists every ending class.


  - **Sample trajectories.** With Opus 5.5, we read Claude
Code’s and Pi’s runs on 21 tasks, including 13 of the
19 tasks where one harness passes and the other fails.
With Fable 5 and Sol, we apply an analogous selection
rule, and with Sol under Codex, we read tasks where
Codex’s outcomes differ from Claude Code’s or Pi’s. A
human reads each of these trajectories in full together
with an LLM agent (Claude Code with Opus 5.5 and
the adaMAST skill; Cemri et al., 2026) that follows
one protocol with read-only access to the logs, and we
verify the agents’ verdicts from direct log counts where
possible.


**E.2** **Outcomes on Completed Runs**


When both harnesses complete their runs, Opus 5.5 passes
roughly as often in Claude Code as in Pi, and most failures
in both harnesses are informed stops. Across the 63 tasks
where both runs complete, Claude Code passes 41 and Pi
passes 37 (65.1% vs. 58.7%, gap +6 _._ 3% [ _−_ 4 _._ 8, 17.5], sign
test _p_ = 0 _._ 42; Appendix G.3), a difference that is not statistically detectable. The limits of Section 7 therefore account
for only part of the Opus 5.5 gap.


  - **Task-level** **discrepancies.** With one run per task,
Claude Code passes and Pi fails on 13 tasks, whereas

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



_Table 35._ How each harness’s scored run ends across the 70 TB
Science tasks with Opus 5.5 (one run per task, selected by Appendix G.4). Five of Pi’s runs end at a limit outside the model,
compared with none of Claude Code’s (bold). Success rate: tasks
passed out of 70. Gap: difference in success rate, with 95% interval.


Run ending (tasks) Claude Code Codex Pi


Limit outside the model

Request-size cap **0** 3 **4**
Hung tool call **0**  - _[a]_ **1**
Wait limit 0 3 0
Refusal 2 5 1
Completed, rejected 23 17 26
Completed, passed 45 42 38


Success rate (%) 64.3 60.0 54.3


Gap in success rate % [95% interval]


Claude Code _−_ Pi +10 _._ 0 [ _−_ 1 _._ 4, 21.4]
Codex _−_ Pi +5 _._ 7 [ _−_ 4 _._ 3, 15.7]
Claude Code _−_ Codex +4 _._ 3 [ _−_ 8 _._ 6, 17.1]


_a_ Codex’s runs are classified from their run records, which cannot
show a hung tool call (–).


Pi passes and Claude Code fails on 6. Where both runs
complete, Claude Code leads on 9 tasks and Pi on 5.
Claude Code passes 4 additional tasks where Pi ends at
a limit outside the model (3 request-size crashes and 1
hung tool call), and Pi passes 1 task that Claude Code
refuses.


  - **Informed stops on failed runs.** Across the 49 rejected
runs (23 in Claude Code and 26 in Pi), the agent identifies the property rejected by the verifier as uncertain or
failing in 73% of cases and measures it (or a proxy) in
90%. The median failure leaves 4.9–6.3 h of its budget
unused.


**E.3** **Request-Size Cap Failures and Image Handling**


Pi’s requests cross the provider’s 30 MB request-size cap
because Pi keeps images unchanged up to 2,000 px and
4.5 MiB of base64 (about 3.4 MiB raw) and compacts by
tokens only, whereas the cap counts bytes. All four of
Pi’s scored crashes occur at 30.25–30.69 MB (Table 36),
whereas its largest successful request reaches 29.46 MB.


  - **Image accumulation.** Images account for 95–99.5%
of the bytes at each crash, and each fatal turn appends
one image (1.0–2.8 MB) to a request already at 27.9–
29.5 MB. Pi passes images within these limits through
unchanged (shrinking and re-encoding larger ones),
and its overflow handler matches neither rejection message, so the cap never triggers compaction.


  - **200K-window** **counterfactual.** Pi compacts at the



window minus 16,384 tokens, or 183,616 tokens for a
200K-token window. Three of the four crashes occur
at 71K–150K tokens, before that threshold; only the
duan-thesis request would stay under the cap, at
about 16.5 MB (Table 36).


  - **Post-solution** **crash** **(duan-thesis).** The
duan-thesis run passes all nine verifier tests on
disk, but a run that ends in an error counts as a failure
(Appendix G.4). Counting it as a pass would narrow
the gap to +8 _._ 6% [ _−_ 2 _._ 9, 20.0].


  - **Image re-encoding and compaction in Claude Code.**
Across its 70 runs with Opus 5.5, Claude Code never
hits either limit: it caps each image it reads at about
0.7 MB and compacts at about 167K tokens, reaching
a maximum request size of 28.06 MB (93.5% of the
cap, 49 images within one compaction segment) while
reading up to 146 MB of images per run. Re-encoding
protects requests at low token counts and compaction
at high ones (Table 36). In the median run, Claude
Code’s re-encoded images average 256 KB and Pi’s
average 329 KB, whereas Pi’s largest images reach
3.5 MB compared with about 0.7 MB in Claude Code.
Without compaction, a context of Claude Code-sized
images would still hit the cap after 59–108 images
(fewer than the 156–437 that Claude Code reads on
each of the four tasks), and Claude Code with Fable 5,
which never compacts, hits the cap once.


  - **Codex and cross-model counts.** Codex resizes images
to at most 2,048 px and 2,500 32-px patches (about
2.6 MP), or up to 6,000 px and 10,000 patches when
GPT-5.6 requests full detail (which GPT-5.6 Sol does
in 70% of image calls; other models cannot request full
detail). The images Codex re-sends have a median size
of 0.49 MB, and its compaction counts only tokens.
Across the six models, Pi’s scored TB-Science runs hit
the request-size cap 24 times (Opus 5.5 4, Fable 5 3,
Opus 4.8 3, Sol 5, Luna 6, Kimi K3 3) and Codex’s hit
it 16 times (3, 2, 1, 4, 3, 3), whereas Claude Code’s
main agent hits it only once, with Fable 5, whose runs
it never compacts.


**Effect** **on** **the** **success-rate** **gap.** Scoring each crashed
run as Pi’s pass rate on tasks with matching Claude Code
outcomes, or as Claude Code’s outcome on the same task,
narrows the +10 _._ 0% gap by 3.7–4.3% (to +5 _._ 7% [ _−_ 5 _._ 7,
17.1] under the latter). Crediting every crashed run as a pass
narrows it by 5.7%.


**E.4** **Hung Commands and Tool Timeouts**


Pi’s bash tool has no default timeout, so one command that
never returns can hold a Pi run until its deadline.

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 36._ Pi’s four request-size crashes with Opus 5.5 in the runs scored by Section 4, alongside the size each fatal request would reach

under a single change with everything else kept as recorded. Re-encoding images as Claude Code does would keep all four requests under
the 30.0 MB cap, whereas compaction would keep only the duan-thesis request under it. Re-encoding only: every image sized at the
mean image size of Claude Code’s run on the same task. Compaction at 167K: the largest request if the context compacted each time it
grew by 167K tokens, as in Claude Code, estimated from recorded request sizes. 200K window: the same calculation using Pi’s trigger
for a 200K-token window. –: crash occurs before the compaction threshold.



Request

(MB)



Re-encoding

only (MB)



Compaction
at 167K (MB)



200K
window (MB)



Verifier
tests passed



Task



Context
(tokens) Images



supraglacial-lake-classification 71K 21 30.25 10.83  -  - 0/6
cell-lineage-reconstruction 124K 18 30.69 6.40  -  - 0/4
ankle-mri-findings 150K 71 30.43 26.68  -  - 1/5
duan-thesis 549K 97 30.69 27.17 14.98 16.47 9/9


The provider rejects all four requests. Verifier tests passed: graded on the files left on disk at the crash.




  - **Hung** **Lean** **verification** **in** **Pi.** One Pi run
(onsager-ising-lean, scored in Section 4)
blocks on a Lean proof check for 7.5 h until the deadline.


  - **Timing of limit failures in Pi.** All 5 of Pi’s runs that
end at a limit outside the model (Table 35) begin to fail
within the first 1.9 h (three within 32 min) after 16–159
model calls, and each forfeits more than 6 h of the 8 h
budget.


  - **Default command timeouts in Claude Code.** Claude
Code’s bash tool returns control after 2 min by default
(10 min at most); across its 70 runs, 32 calls in 20 runs
reach the 10 min maximum.


  - **Explicit model timeouts.** When the model sets a timeout explicitly, it raises the limit in 94% of 3,841 settings, and it wraps commands in its own shell timeouts
in 79% of Claude Code’s runs and 72% of Pi’s.


  - **Model-specific sensitivity.** With Fable 5, three Pi runs
hang, including one caught in a wait loop that matches
its own shell command and never terminates. Fable 5
writes the same kind of loop five times in Claude Code:
Claude Code’s timeout returns control from two of
them, and none hangs. The model sets Pi’s timeout
parameter in all 70 Sol runs that invoke bash (none of
which hangs), compared with only 22 of the 67 Fable 5
runs.


**E.5** **Subagents and Task Rules**


With GPT-5.6 models, Claude Code’s subagents (rather than
its main agent) break the TB-Science rule against looking
up solutions online.


  - **Subagent prompts.** With Sol, Claude Code spawns
subagents in all 70 of its runs (median 9 subagents per
run, up to 138). Only 24% of 484 subagent prompts
restate the task’s rule against online solutions, and 33



of the 70 runs never restate it. Subagents issue 840 of
the 846 web searches and fetches.


  - **Fetches** **with** **Sol.** Subagents fetch the benchmark’s
own repository, dataset mirror, or discussions in 12 Sol
runs, including 6 of Claude Code’s 21 Sol passes.


  - **Solution and test files.** Fetches return solution or test
files in 7 Sol runs (4 passes), or in 8 runs (4 passes)
when counting reads from a cloned repository.


  - **Prompts without the rule.** Across six trajectories read
in full, 20 of the 45 subagents whose prompts omit
the rule go online, compared with almost none of the
58 whose prompts include it. These counts describe
only the six trajectories we read. This communication gap holds across all of Claude Code’s GPT-5.6
subagents on TB-Science: none of the 187 subagents
whose prompt forbids going online or asks for offline
work (132 of 484 prompts with Sol) fetches benchmark
material, compared with 26 of the remaining 680.


  - **Luna.** Claude Code’s subagents fetch benchmark material in 9 runs (including 1 of the pair’s 3 passes), and
1 of these runs (a pass) retrieves solution or test files,
whereas the main agent never does.


  - **Opus 5.5.** On one task, Claude Code’s and Pi’s runs
both read the task’s source paper and pass. Counting both as failures leaves the gap between the two
harnesses unchanged.


**E.6** **TB4 Run Endings and Early Stopping in Pi**


On TB4, Pi’s runs with Opus 4.8 end earlier than in the
other harnesses, with a median run time of 0.50 h versus
0.98 h in Claude Code and 1.31 h in Codex; most of Pi’s
runs stop when the model declares the task done (Table 37).
We classify Pi’s endings by the stop reason of each run’s
final response, since Pi exits with status zero after an outputlimit stop and our run records therefore label it a normal

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



stop. Endings for the other harnesses come from their run
records.


  - **Output limits.** Pi never prompts the model to resume a
truncated text answer, so any truncated response without a tool call ends the run (such as a response that
spends its entire token allowance on reasoning). With
Opus 4.8, however, no run in Pi or Codex ends at an output limit. Claude Code prompts the model to resume
in smaller pieces; after three consecutive resumes, the
next truncated response ends the run with an API error,
stopping one Claude Code run.


  - **Model-ended** **runs.** Among Pi’s model-ended runs,
the model declares the task done in all but three, usually
immediately after a self-check. An executed check
appears among the final three actions in 93.2% of these
runs. Two thirds of the inspected failures with per-test
results are near misses: in 6 of these 9 runs, the agent
passes at least 70% of the verifier’s tests.


  - **Work** **volume** **before** **stopping.** At matched “max”
effort across all three harnesses (Appendix G.1), Pi
with Opus 4.8 makes 0.63 _×_ Claude Code’s model calls
on the same tasks (fewer on 47 of 57 tasks) and 0.43 _×_
Codex’s (fewer on 50 of 53), alongside 0.62 _×_ and
0.48 _×_ as many edits and fewer test or build commands.


  - **Instructions (paraphrased).** Pi’s system prompt asks
neither to keep working until the task is solved nor to
verify the result with tests, and Pi includes no task-list
tool. Codex’s generic prompt (used with Opus 4.8)
contains both instructions, and Codex includes a plan
tool. Claude Code’s task-list tools forbid marking work
complete while tests fail, and Claude Code invokes
them in 55 of 60 completed Opus 4.8 runs. This pattern
is consistent with an instruction effect without isolating
it, as the harnesses also differ in tools, compaction, and
output limits.


**F** **HARNESS COMPONENT**
**IMPLEMENTATIONS**


Table 38 compares how Codex CLI 0.146.0, Pi 0.85.1, and
Claude Code 2.1.280 (the releases evaluated on TB-Science)
implement each component class of Figure 3.


**Evidence** **sources** **and** **runtime** **activation.** Entries
marked **S** come from inspecting the open-source releases of
Codex and Pi (file list in our data release), while **D** entries
come from Pi’s bundled documentation (Pi contributors,
2026) and Claude Code’s official documentation. [2] Entries


2The CLI reference, tools reference, and environment-variable
[pages at https://code.claude.com/docs.](https://code.claude.com/docs)



marked **T** reflect our launch settings (Appendix G.1) and
observed TB-Science logs (Section 7), with first-call token
counts and tool lists taken from TB4 with Claude Fable 5
(using Claude Code 2.1.224 and the same Codex and Pi
releases; Section 6.2). Whereas **S** and **D** describe shipped
defaults, runtime usage also depends on instructions and
model behavior. On TB-Science, Codex starts subagents
in 0 of 70 runs with GPT-5.6 Sol under its default instructions, and Claude Code starts subagents in 6 of 70 runs with
Claude Opus 5.5 versus all 70 runs with GPT-5.6 Sol.


**G** **REPRODUCIBILITY**


This appendix details the settings of every run in Appendix A and explains how we compute costs, test differences, and score failed runs.


**G.1** **Run Conditions**


Tables 39 and 40 summarize each harness’s settings (defaulting
to shipped settings, including provider retries; Table 38) and perbenchmark run conditions. Exceptions include Pi’s provider retries
(disabled in TB2 subscription-login runs with Claude models),
Claude Code’s refusal fallback (disabled or pointed to the evaluated
model), and Claude Code’s model aliases (set to the evaluated
model in every API-gateway run).


**API routing and format translation.** The gateway lets one harness call models from several providers through three API formats:
Anthropic Messages, OpenAI Responses, and Chat Completions.


  - **API formats.** Claude Code always calls Anthropic Messages,
which also serves GPT-5.6 and Kimi K3. Codex does not
recognize Claude or Kimi models, so it uses generic model
settings, and our translation layer converts its requests to
Chat Completions. Codex instead uses the gateway’s own
Responses format with Opus 5.5 on every benchmark, with
Fable 5, Opus 4.8, and Sonnet 4.6 on TB4, and with every
Claude model and Kimi K3 on TB-Science. With Haiku 4.5
on TB2 and TB4, our translation layer converts its requests to
Anthropic Messages instead. With Kimi K3 on SWE-bench
Lite, our translation to Chat Completions returns the model’s
earlier reasoning with each request. Pi calls each model in its
provider’s native API format on SWE-bench Lite and reaches
Kimi K3 on TB2 through Chat Completions.


  - **Format-translation** **limitations.** On TB2, with Fable 5,
Opus 4.8, Sonnet 4.6, and Kimi K3, our translation layer
keeps only the text of tool outputs, so images returned by
Codex’s image tool never reach the model. This affects 58
runs on six tasks (Appendix B.1.12). It also drops reasoning
blocks from the accumulated context. On TB4, our translation for Kimi K3 likewise keeps only the text of tool outputs,
so images never reach it. With Haiku 4.5 on TB2 and TB4,
our translation to Anthropic Messages passes images and
keeps reasoning blocks, and the model reasons on every call,
as in Claude Code and Pi. On SWE-bench Lite, Haiku 4.5 in
Codex reasons only on the first call of each run, because our
translation does not ask the provider to interleave thinking
with tool calls.


  - **Relay output limits on TB4.** Codex sends no output limit,
and none of its responses with Kimi K3 hits a limit (the

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 37._ How the scored TB4 runs end for Opus 4.8 (63 tasks, one run per task). Other limit: task deadline or context window. Error: an
API error or an error exit of the harness process.



Output

limit



Other

limit Error Passed



Pass rate of runs the

model ended (%)



Median run

time (h)



Model Harness



Ended by
the model



Opus 4.8 Pi 59 0 2 2 7 11.9 0.50
Claude Code 60 1 2 0 13 21.7 0.98
Codex 56 0 3 4 18 30.4 1.31



longest reaches 59,584 output tokens). With Claude models,
our relay sets a limit of 128,000 output tokens on the gateway’s Responses format, and our translation to Anthropic
Messages sets 32,000 with Haiku 4.5, as Claude Code does.
Only Sonnet 4.6 reaches the 128,000-token limit, in 23
responses across 8 runs, and no response with Haiku 4.5
reaches 32,000.


   - **Refusals.** With Claude models on the gateway’s Responses
format, a refusal reaches Codex as an incomplete response.
Codex treats it as a dropped stream and retries up to five
times, whereas Claude Code (with model fallback disabled
or pointed to the evaluated model, as below) and Pi stop the
run at the main agent’s first refusal (Appendix B.1.3).


   - **Claude** **Code’s** **refusal** **fallback.** By default, Claude
Code releases 2.1.224 and 2.1.280 switch safety-flagged
requests to a fallback model (with Fable 5 and Opus 5.5,
to Opus 4.8 for cybersecurity flags and Opus 5 for biology
flags). To keep the evaluated model fixed, our launchers disable this fallback (CLAUDE_CODE_DISABLE_REFUSAL_
FALLBACK) in 448 TB2 runs with Claude models, the 63
TB4 runs with Opus 5.5, and every compaction-study run. In
all remaining runs, Claude Code’s model aliases all point to
the evaluated model, leaving no alternate model to switch to;
no run switches models.


   - **Runs without prompt caching.** Two SWE-bench Lite runs
of Codex with Haiku 4.5 receive no cache-read discount, because our translation to Anthropic Messages sends no cachecontrol markers there. They raise Codex’s mean SWE-bench
Lite cost per run with Haiku 4.5 by about 11%. One TB2 run
of Codex with Fable 5 (constraints-scheduling)
also reads no cache.


   - **Access on TB2.** Cross-provider pairs use the gateway, and
most other pairs use the providers’ subscription logins (Table 40). Codex with GPT-5.6 uses the gateway in 9 of its 180
TB2 runs. With Fable 5, Opus 4.8, Sonnet 4.6, and Haiku 4.5,
Pi uses the subscription login through our extension, which
moves Pi’s system prompt into the first user message and
turns off Pi’s provider retries.


**Turn** **caps.** Claude Code enforces the 100-turn cap with
--max-turns, Pi enforces it through an extension that counts

responses, and our proxy enforces it for Codex by counting completed model calls. The cap ends 13 runs on SWE-bench Lite (6 of
720 in Claude Code, 7 of 720 in Pi) and 12 on TB2 (7 in Claude
Code, 5 in Codex), or about 1% of the runs subject to it (Table 40).
On SWE-bench Lite, 8 of the 13 capped runs still pass because
the verifier grades the final repository state, whereas on TB2 all 12
fail.


**Reasoning** **effort** **and** **output** **limits.** We set the
same reasoning effort across all harnesses (Codex’s



model_reasoning_effort, Pi’s --thinking, and
Claude Code’s --effort): “high” on SWE-bench Lite and TB2,
and “max” on TB4 and TB-Science (Table 1). Five settings send a
fixed thinking budget instead. Haiku 4.5 receives 31,999 tokens
in Claude Code, 16,384 in Pi, and 31,999 in Codex on TB2 and
TB4, where our translation to Anthropic Messages also asks the
provider to interleave thinking with tool calls, as Claude Code
and Pi do. Our translation to Anthropic Messages also sets a
32,767-token budget in two SWE-bench Lite Codex runs with
Haiku 4.5, and Pi sets a 16,384-token budget for Fable 5 and
Opus 4.8 on TB2. Per-response output limits also differ across
harnesses. On every benchmark, Claude Code sets 64K tokens
with Fable 5 and Opus 4.8, 128K with Opus 5.5, and 32K with
Sonnet 4.6, Haiku 4.5, GPT-5.6, and Kimi K3. On TB4, this
cap truncates at least one response in 40 Claude Code runs with
Sonnet 4.6, 12 with Kimi K3, 6 with Fable 5, and at most 4 with
any other model. Pi sets 128K tokens, except 64K with Haiku 4.5
and Pi’s own 131,072 with Kimi K3 (32K on SWE-bench Lite,
from our catalog), and lowers the cap when context nears the
window. On TB2, Pi 0.73.1 caps Claude models and Kimi K3 at
32K, or at 48K with a thinking budget (Fable 5, Opus 4.8, and
Haiku 4.5), and sets no limit for GPT-5.6 under the subscription
login. Codex sends no output limit, leaving the endpoint’s default
in effect except where our relay or translation sets one (above). On
TB2, Codex’s Claude responses through Chat Completions stop
at 32K tokens (2 with Opus 4.8 and 10 with Sonnet 4.6), while
no Codex response with GPT-5.6 or Kimi K3 hits an output limit.
The data release records the settings in every stored request.


**G.2** **Token Pricing and Cost Computation**


Every cost in the paper prices a run’s recorded fresh input, cache
writes, cache reads, and output tokens using a single fixed list of
public API rates (Table 41) so provider price changes never affect
comparisons; Cursor CLI’s helper models are priced at Cursor’s
own rates (Appendix B.1.13). Runs in Claude Code, Codex, and
Pi use either the API gateway or the provider’s subscription login
(Table 40), whereas Cursor CLI runs use Cursor’s own service
(Appendix B.1.13). Discounts and billing terms never enter any
comparison, though the access method can still affect what a harness sends and caches (Appendices G.1 and G.3). We price every
completed, refused, or output-limited response at list price, and
exclude failed requests that the provider did not charge (errors
before any output, or failed attempts that a harness retries) where
billing records exist (SWE-bench Lite, TB2, and TB4). A pair’s
mean cost per run averages across its runs with a usage record,
and each cost ratio uses the tasks on which both runs have a usage
record. Table 41 lists the 5-minute cache-write rate of 1.25 _×_ fresh
input when a provider reports cache writes separately (Kimi K3
reports none). One-hour cache writes (recorded in Claude Code’s
main-agent TB2 calls with Fable 5, Opus 4.8, Sonnet 4.6, and
Haiku 4.5, and never with Opus 5.5) are priced at their 2 _×_ freshinput list rate. Where a GPT-5.6 usage record does not separate

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 38._ How Codex, Pi, and Claude Code implement each harness component. Claude Code sends by far the most tool definitions, and

none checks a request’s total byte size before sending it. Superscripts identify each entry’s source: S, source code of the evaluated release;
D, official documentation; T, our runs. Token counts report input tokens on the first call of TB4 with Claude Fable 5 (Section 6.2), using
the Claude Code runs whose stored requests separate the prompt from tool defnitions.


**Component** **Codex CLI** **Pi** **Claude Code**



Tool definitions 13 tools with Fable 5 (shell, image,
plan, goal, subagent) [T] ; GPT-5.6
models call tools from scripts run by
exec [S,T] ; 6.1K tokens [T]

Tool outputs Keeps the head and tail: about 10K
tokens per output with GPT-5.6
models, about 10 KB with others [S]

Image input At most 2,048 px and 2,500 32-px
patches (about 2.6 MP), or 6,000 px
and 10,000 patches at full detail
(GPT-5.6 only) [S] ; Sol requests full
detail in 70% of image calls, and one
image reaches 6.0 MB [T]

Compaction By token count only, at 90% of a
272K window, i.e., 244,800 tokens [S] ;
Sol’s 44 compactions occur at a
median of 245K [T]

Subagents Multi-agent tools; default
instructions say to start subagents
only if the user asks [S]

Tool timeout A command returns after 10 s (at
most 30 s) and keeps running; the
model can poll it [S]

Provider retries 4 request retries and 5 stream
reconnects, waiting 0.2 to 3.2 s [S]

Request size No request-size guard [S] ; an oversized
request is resent 5 times, then the run
fails [S,T]


Web access Hosted web search with Claude and
Kimi models, and a client-side
search tool for GPT-5.6 on OpenAI’s
endpoint only [S] ; disabled on
SWE-bench Lite, TB4, and TB2 runs
through the API gateway [T]

Permissions Sandbox and approval modes [S] ;
bypassed in our runs [T]



read, bash, edit, write [D,T] ; 23 tools (file, shell, subagent, task)
1.1K tokens [T] on SWE-bench Lite and in TB4 runs
with stored requests [T] ; 26.9K tokens [T]



bash keeps the tail and saves the
full output to a file; read keeps the
head; 2,000 lines or 50 KiB [S]

Shrunk and re-encoded only above
2,000 px or 4.5 MiB of base64 (about
3.4 MiB raw) [S] ; run median of mean
image size 329 KB [T]


By token count, 16K tokens below
the window [S,D] ; never triggered at the
1M window used with Opus 5.5 [T]



Shell outputs over about 30 KB go to
a file; the model sees a 2 KB
preview [D,T]

Resized and re-encoded [D] : at most
about 0.7 MB, run median of mean
image size 256 KB [T]


By token count: at about 167K
tokens with Opus 5.5; never with
Fable 5, even at 665K tokens [T]



None built in [D] Built-in subagent tool; subagents run
in the foreground or background [D,T]



None by default [S] ; the model may set
one (Sol: 70 of 70 runs; Fable 5: 22
of 67) [T]


3 retries (after 2, 4, and 8 s); billing
errors never retried [S,D]

No request-size guard; size
rejections in our runs match none of
Pi’s overflow patterns and end the
run [S,T]



2 min default, 10 min maximum [D] ;
then control returns to the model [T]


Up to 10 retries [D], backing off to
32–40 s [T]

No pre-send byte check; trims
images beyond 100 per request (or
75 MiB via a gateway) and compacts
once after HTTP 413; re-encoding
and compaction keep Opus 5.5 at or
below 28.1 MB of the 30 MB cap,
whereas Fable 5 (uncompacted) hits
the cap once [T]



None [D] Web search and fetch tools [D] ;
disabled on SWE-bench Lite and
TB4 [T]


None built in [D] Permission modes [D] ; bypassed in our
runs (bypassPermissions) [T]



Turn cap None built in [S] None built in [S] ; extensions can add Built-in flag (--max-turns), no
one [D] limit by default [D]



Prompt (3.6K tokens) and runtime
reminders (2.4K tokens) [T] ;
CLAUDE.md [D]



Instructions Built-in prompt (model-specific for
GPT models), developer messages,
AGENTS.md [S] ; 8.1K tokens [T]



Short prompt (1.0K tokens) [T] ;
AGENTS.md or CLAUDE.md [D]

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 39._ Settings of each harness in our runs. Most settings use the harness’s defaults. The main exceptions are our model catalog

for Pi, web tools (disabled on SWE-bench Lite, on TB4, and in Codex’s TB2 gateway runs), turn caps (Table 40), Pi’s retries in TB2
subscription-login runs with Claude models (disabled), and Claude Code’s refusal fallback and model aliases (kept on the evaluated
model); the data release lists every launch setting. “Default” indicates that we do not override the harness’s own setting. The text below
details reasoning effort and API formats.


**Setting** **Codex** **Pi** **Claude Code**



Default. Compacts near 167K tokens
with Opus 5.5 and near 168K with
GPT-5.6 Sol; never compacts Fable 5
or Haiku 4.5, to which it applies no
proactive threshold (via the API
gateway it assumes a 200K window
for both, while the provider accepts
up to 1M with Fable 5)


Default



Context window
and compaction



Default. GPT-5.6 models use
Codex’s own model settings. Claude
and Kimi models are unknown to
Codex, so it uses a 272K window,
compacts at 244,800 tokens (90%),
and truncates tool outputs at 10,000
bytes



Set in our model catalog to Pi’s own
values: 1M for Claude models
except Haiku 4.5 (200K), 272K for
GPT-5.6, and 1M for Opus 5.5
(which Pi 0.85.1 does not list) and
for Kimi K3. The TB2
subscription-login runs use
Pi 0.73.1’s built-in catalog, which
lacks Fable 5, Opus 4.8, and
GPT-5.6 and assigns each its
provider’s default window (the same
values). Compaction: Pi’s default



Image input Default On TB2, our catalog marks Kimi K3
as text-only, so Pi sends it no images
there



Web tools Disabled on SWE-bench Lite
(web_search="disabled"),
on TB4, and in the 549 TB2 runs
through the API gateway; default
elsewhere. Its built-in web search is
used on TB-Science with Fable 5,
Opus 4.8, Opus 5.5, and Kimi K3



None None defined on SWE-bench Lite
and TB4; default (web search and
fetch) on TB2 and TB-Science. On
TB-Science, used mostly by GPT-5.6
subagents



Project files and
other features



SWE-bench Lite: default; no task
repository contains an AGENTS.md,
so none loads. Multi-agent tools
(deferred from Luna’s initial tool list)
and goal tools remain enabled, and
no run calls them



SWE-bench Lite: default; no task
repository contains an AGENTS.md
or CLAUDE.md, so none loads



SWE-bench Lite: default; no task
repository contains a CLAUDE.md.
Every API-gateway run sets
subagent and helper model aliases to
the evaluated model



cache writes, we price all uncached input at the cache-write rate,
matching how the provider bills it. Reported cost reflects only a
run’s model token cost and excludes VM and sandbox charges.


**G.3** **Statistical Tests**


**Estimates** **and** **tests.** For each pair, we average its runs within
each task and then across tasks. To compare two harnesses on the
same model and benchmark, we resample tasks with replacement,
keeping each task’s runs together (10,000 draws, one seeded stream
per comparison), and take percentile intervals.


  - **Statistically** **detectable** **difference.** A two-sided exact
sign-flip test over tasks yields _p_ _<_ 0 _._ 05 before multiplecomparison correction. Under the null hypothesis that the
harness (or an intervention in Section 8) makes no difference, the two configurations’ outcomes on each task are
interchangeable. The test therefore keeps or swaps the two
configurations on each task (keeping a task’s runs together)
and enumerates every sign-flip pattern exactly (for cost ratios on TB4 and TB-Science, using per-task cost differences
rounded to $0.0001, which alters no result). For success rate,
the test statistic is the mean per-task difference. For cost,
it is the sum of per-task cost differences, which orders patterns identically to the ratio of mean costs because swapping



configurations preserves each task’s total cost. Tied tasks
drop out, so with _k_ differing tasks the smallest achievable
two-sided _p_ -value is 2 [1] _[−][k]_, and a gap resting on five or fewer
tasks is never statistically detectable. The 95% bootstrap
interval reports the effect size. When few tasks differ, this
interval can exclude 0 even when the exact sign-flip test does
not detect the gap. When an interval endpoint lands at 0, at
least 2.5% of bootstrap draws show zero gap or the opposite
sign, and the sign-flip test decides.


- **Holm correction.** We also report every count of statistically
detectable gaps after Holm correction on the same sign-flip
_p_ -values within each benchmark and outcome. Sections 4
and 8 apply the same rule, with Holm correction in Section 8
applied within each family defined in Appendix D.


- **Similar** **success** **rates.** Two one-sided tests at _α_ =
0 _._ 05 (Schuirmann, 1987) require the 90% interval to lie
strictly inside _±_ 10% ( _±_ 5% as a check, where an interval
endpoint at _±_ 10% does not count). Our tables label such success rates _equivalent_, the test’s standard term. Equivalence
asks a different question from testing for a difference: a gap
that is not statistically detectable can still have an interval
extending well beyond _±_ 10% (Table 11, rows “Neither different nor equivalent”). We test each comparison individually.
After Holm correction on each comparison’s equivalence

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**



_Table 40._ Run conditions of each harness on each benchmark. Ac
cess indicates the API gateway or the provider’s subscription login;
release gives the harness version; turn cap gives the limit of 100
main-agent turns as counted by each harness; cap hits counts runs
ended by the cap; cache reads reports cached input tokens as a
share of all input tokens across runs with a usage record (range
over models). Each cell reports the setting shared by most models
in that harness, and the notes list the exceptions. The data release
lists every pair.



**Cache**
**reads (%)**



**Harness** **Access** **Release** **Turn cap**



**Cap**

**hits**



_SWE-bench Lite_
Claude Code API gateway 2.1.224 _[a]_ 100 6 92–97
Codex API gateway 0.146.0 none   - 94–96
Pi API gateway 0.85.1 100 7 79–97


_TB2_
Claude Code Subscription _[b]_ 2.1.224 _[a]_ 100 7 90–98
Codex API gateway _[c]_ 0.146.0 100 _[d]_ 5 89–97
Pi Subscription _[e]_ 0.73.1 _[f]_ none _[g]_ 0 88–95


_TB4_
Claude Code API gateway 2.1.224 _[a]_ none   - 91–98
Codex API gateway 0.146.0 none   - 92–98
Pi API gateway 0.85.1 none    - 93–98


_TB-Science_
Claude Code API gateway 2.1.280 none   - 93–97
Codex API gateway 0.146.0 none   - 96–99
Pi API gateway 0.85.1 none    - 91–98


_a_ 2.1.280 with Opus 5.5. _b_ API gateway with Opus 5.5, GPT-5.6 Sol, GPT-5.6 Luna,
and Kimi K3. _[c]_ Subscription with GPT-5.6 Sol and GPT-5.6 Luna. _[d]_ No turn cap with
Opus 5.5, GPT-5.6 Sol, and GPT-5.6 Luna. _[e]_ API gateway with Opus 5.5 and
Kimi K3. _[f]_ 0.85.1 with Opus 5.5. _[g]_ A cap of 100 with Opus 5.5.


_p_ -value (the larger of its two one-sided bootstrap _p_ -values)
within each benchmark, 15 of the 72 comparisons on SWEbench Lite, TB2, and TB4 remain _similar_, 12 of them at the
floor or ceiling. Where no task differs (Haiku 4.5 on TB4,
where no harness passes any task), the bootstrap interval is

[0 _,_ 0], and the exact one-sided 95% bound on the share of
tasks that differ (1 _−_ 0 _._ 05 [1] _[/]_ [63] = 4 _._ 6%) also lies within _±_ 5%.
Appendix B.1.8 reports margins of _±_ 7.5% and _±_ 5%.


  - **Floor and ceiling.** A comparison lies at the floor or ceiling
when both pairs succeed on fewer than 10% or more than
90% of runs.


  - **Harness** **and** **model** **effects.** For pairs with observed gap
_D_ and bootstrap variance _v_, _E_ [ _D_ [2] ] = ∆ [2] + _v_, so _σ_ =

~~�~~
max(0 _, D_ [2] _−_ _v_ ¯) _/_ 2 estimates the standard deviation (SD)
of harness effects (two harnesses, one model) or model effects (two models, one harness), expressed in percent for
success rates. We divide by 2 because the difference between
two effects with SD _σ_ has variance 2 _σ_ [2] . Confidence intervals use 2,000 task-bootstrap draws. Each draw subtracts
2¯ _v_ because the resampled gaps carry the sampling variance
twice, clamping negative values to 0. For cost, we apply the
same estimator to the natural log of mean cost.


  - **Smallest statistically detectable gap.** We report a normal
approximation to the gap detected with 80% power, computed as ( _z_ 0 _._ 975 + _z_ 0 _._ 8) times the median bootstrap standard
error of the pair gaps (with _z_ 0 _._ 975 replaced by the first Holm
threshold under Holm correction). The exact sign-flip test
that determines whether a gap is statistically detectable has
lower power because it never detects a gap resting on five



or fewer tasks. In simulations calibrated to our tasks’ pass
rates (1,000 synthetic datasets per comparison), the exact test
reaches 80% power at a gap of roughly 12.5% on SWE-bench
Lite and TB2 and 12.5–16% on TB4, and detects a 10% gap
only about half the time.


  - **Pooled tests.** For each benchmark and harness pair, we compute the success-rate gap averaged across all models run
in both harnesses and the geometric mean of the cost ratio
across models. Each bootstrap draw resamples tasks jointly
across models (10,000 draws), and the sign-flip test swaps
the two harnesses on a task across all models simultaneously
(enumerating every pattern for success rate, and sampling
1,000,000 random patterns for the geometric-mean cost ratio,
which is not an additive sum over tasks). Holm correction applies across the two pooled TB4 success tests (Pi vs. Claude
Code and Pi vs. Codex, our primary pooled question) and,
as a check, across all eight pooled success tests. The twelve
pooled cost tests form a separate Holm family. We specified
these pooled tests before running them.


  - **Regression check.** As a parametric check, we fit a conditional logistic regression of run-level success on harness with
one stratum per task–model combination, absorbing all task,
model, and task–model fixed effects, with standard errors
clustered by task.


**False positives.** On data with no real difference, the exact sign-flip
test raises false alarms no more often than the 5% it is designed
for. To check this, we split each pair’s three runs per task on SWEbench Lite and TB2 (run 1 vs. 2, 1 vs. 3, and 2 vs. 3) and test each
split as if the two runs came from different harnesses. Across these
same-pair splits, the sign-flip test flags 1 of 144 comparisons in
success rate (0.7%) and 6 of 144 in cost (4.2%, including 4 of 72
on SWE-bench Lite), whereas the 95% bootstrap interval flags 8
(5.6%) and 12 (8.3%). Because the three splits of a pair share runs,
these empirical rates are approximate.


**Access** **and** **web** **search.** On the same TB2 tasks, unmodified
Codex costs 1.29 _×_ (Sol, 95% interval 1.12–1.46 _×_ ) and 1.00 _×_
(Luna, 0.77–1.37 _×_ ) as much under the subscription login as
through the API gateway, and 1.15–1.36 _×_ as much as the nearly inactive Lowfat variant, which uses the gateway. The subscriptionlogin runs also enable web search, whereas the gateway runs disable it. Comparisons between pairs with different access methods
(Table 40) can therefore reflect access-level differences that tasklevel bootstrap intervals do not capture.


**Task-by-harness interaction test.** This test asks whether harnesses running the same model pass different tasks beyond what
run-to-run noise produces. For each model, we align the three
harnesses task by task and count how many of the three runs each
harness passes (Figure 10b). If a harness shifted only the overall
success rate, it would perform uniformly better or worse across
tasks, and per-task pass counts would otherwise vary only within
run-to-run noise. We measure the excess dispersion above that
baseline and count the 3-vs-0 cases in which one harness passes
all three runs of a task while another passes none.


Formally, for one model and benchmark, let _pth_ denote the pass
rate of harness _h_ on task _t_ . Our test statistic is the interaction sum
of squares, _S_ = [�] _t,h_ [(] _[p][th]_ _[−]_ _[p]_ [¯] _[t][·]_ _[−]_ _[p]_ [¯] _[·][h]_ [+] _[p]_ [¯] _[··]_ [)][2][, summed across]

models. Under the null hypothesis, the log-odds of passing equal
_at_ + _bh_ : tasks vary in difficulty and harnesses vary in overall
success, with no task-specific harness advantage. Conditioned on
each task’s and each harness’s total passes, every arrangement of

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**


_Table 41._ Models and the fixed token prices we use for every run (USD per million tokens). The cheapest model, GPT-5.6 Luna, costs a

fiftieth of the most expensive, Claude Fable 5, per input token.


**Model** **Requested model ID** **Fresh input** **Cache read** **Cache write** **Output**


Claude Fable 5 claude-fable-5 10.00 1.00 12.50 50.00
Claude Opus 5.5 claude-opus-5-5 4.00 0.20 5.00 20.00
Claude Opus 4.8 claude-opus-4-8 5.00 0.50 6.25 25.00
Claude Sonnet 4.6 claude-sonnet-4-6 3.00 0.30 3.75 15.00
Claude Haiku 4.5 claude-haiku-4-5-20251001 1.00 0.10 1.25 5.00
GPT-5.6 Sol gpt-5.6-sol 4.00 0.40 5.00 20.00
GPT-5.6 Luna gpt-5.6-luna 0.20 0.02 0.25 1.20
Kimi K3 kimi-k3 3.00 0.30 3.75 15.00



runs is equally likely. An exact test can therefore condition on
these margins without estimating _at_ or _bh_ . We sample contingency
tables with fixed margins via a Metropolis chain that moves single
passes around cycles of two to four cells. Following Besag and
Clifford’s parallel method (Besag & Clifford, 1989), the chain first
runs from the observed table to a hub table and then generates
4,000 draws starting from that hub. Because the observed table
and the draws are exchangeable, the resulting _p_ -value is exact even
if the chain mixes slowly. Draws are independent across models,
so the pooled test is exact as well. We define the excess interaction
as _S_ divided by its null expectation minus one. Its 95% confidence
interval comes from 4,000 task-bootstrap draws sampled jointly
across models. Within each draw, we approximate the null mean
using the closed-form within-task permutation mean, rescaled by
its ratio to the exact null mean on the observed data. Because the
bootstrap interval also accounts for task sampling variability, it is
wider than the exact test, which conditions on the observed task
set. We likewise compare the observed count of 3-vs-0 cases with
its expectation under the same null.


On data with no real difference, the test raises false alarms about
as often as designed: it flags 4.0–5.5% of synthetic datasets at the
5% level. When we split one pair’s own three runs into two groups,
five of the six splits show no difference, but one SWE-bench Lite
split shows a 19% excess ( _p_ = 0 _._ 003), so on SWE-bench Lite the
test can overstate task differences. For scale, task-specific harness
effects with a standard deviation of 1.0 in log-odds produce an
expected excess of roughly 32%. A logistic mixed model with
a task-by-harness variance component agrees in direction and
ranking (parametric-bootstrap _p_ = 0 _._ 050 on SWE-bench Lite and
0 _._ 090 on TB2), though its variance estimates shrink toward zero
in simulation, so we use it solely as a check.


**G.4** **Run Validity, Failure Scoring, and**
**Benchmark-Material Scan**


On TB-Science, we score deadlines, refusals, harness crashes, and
error exits as failures regardless of the verifier’s output. Accordingly, 9 scored TB-Science runs that pass the verifier count as
failures: 4 ended by the deadline, 4 refusals, and 1 request-size
crash. On TB2 and TB4, a run ended by a refusal or by the deadline
retains the verifier’s grade, or counts as failed when the verifier
produces no grade. For 2 TB2 runs that reached the deadline, the
verifier grades the final state rebuilt from the run’s recorded commands and file edits. On TB4, a run also counts as failed when the
harness exhausts its built-in retries or when a request is rejected
for its size. In Section 4’s runs, when the verifier does not finish
within its time limit or writes no grade, the run counts as failed
if the agent’s solution causes it and is not valid if infrastructure



causes it.


**TB-Science run selection and validity.** On TB-Science, we score
one valid run per task and pair, chosen by a fixed rule without
inspecting outcomes. In 24 of the 1,260 task–pair combinations,
the scored run ends when a model response exceeds the harness’s
wait limit or the API gateway’s 20-minute limit on one streamed
response, and it counts as failed. A run is not valid when a provider,
gateway, sandbox, or other infrastructure fault ends it (whether or
not the harness retries the request) or when it aborts for an unexplained reason. Every other ending counts as the run’s outcome,
including harness-side endings (a request or image rejected for
size, a deadline including hung tools, an output limit, or a refusal)
and a response cut at the API gateway’s 20-minute limit on one
streamed response.


**Benchmark-material scan.** Our scan inspects each run’s agent
logs, including subagent logs where present. It flags a run whenever a web search, web fetch, or shell command (such as curl or
git clone) reaches and retrieves content from the task’s solution or tests, the benchmark repository or a mirror, or the task’s
discussion thread. The scan covers all runs in Section 4 as well as
Cursor CLI’s runs, and no scored run without readable logs passes.
Agents have no network access in Section 4’s SWE-bench Lite
runs. Appendix B.1.2 also lists the passing runs in Section 8 that
fetched benchmark material. Our primary results retain the verifier’s grade for flagged passes, while Appendix B.1.2 lists every
flagged pass and reports success rates with those runs counted as
failed.

