# **HARNESSTAX: HOW MUCH DOES THE HARNESS MATTER FOR CODING** **AGENTS?**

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
