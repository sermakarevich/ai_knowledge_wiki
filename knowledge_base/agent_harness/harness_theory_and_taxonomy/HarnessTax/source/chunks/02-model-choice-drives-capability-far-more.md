# Model choice drives capability far more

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
