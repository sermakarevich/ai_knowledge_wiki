# plotted in Figure 2), and Appendix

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
