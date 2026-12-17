# **I Comparison with Minimalist Harnesses and Research Positioning**

### **I Comparison with Minimalist Harnesses and Research Positioning**


**Supplementary** **comparison** **against** **other** **minimalist** **harnesses.** In the main evaluation
(Table 2), we include `mini-swe-agent` as a bash-only baseline on Terminal-Bench 4 and Pi as

a lightweight four-tool coding harness across ten settings. To examine how Freehand relates
to other minimalist designs more broadly, we additionally evaluate two representative minimal
terminal harnesses—Terminus-2 (a prompt-driven `tmux` keystroke harness) and DeepSeek Harness
Minimal (a stripped-down, single- `bash` variant of DeepSeek Harness)—on Terminal-Bench 4 (63
tasks, 5 rounds, 315 trials) and Agents’ Last Exam (105 tasks, 3 rounds, 315 trials) under the
exact same GPT-6-astra ( `high` ) setup, containers, official verifiers, and unified 1.25 _×_ cache-write
pricing ($10.00 / $1.00 / $12.50 / $50.00 per 10 [6] tokens; Appendix C). Table 17 summarizes the
results.

Across both benchmarks, Freehand remains both more accurate and substantially less expensive than every evaluated minimalist baseline: on Terminal-Bench 4 it leads Terminus-2 by
+1.9 pp at 23% lower cost ($3.34 vs. $4.36), DeepSeek Harness Minimal by +2.5 pp at 15% lower

cost ($3.34 vs. $3.91), and `mini-swe-agent` by +3.5 pp at 23% lower cost ($3.34 vs. $4.33); on
Agents’ Last Exam it outperforms Terminus-2 by +6.3 pp at 15% lower cost ($2.06 vs. $2.42),
while matching DeepSeek Harness Minimal in accuracy (+0.3 pp) at 35% lower cost ($2.06 vs.
$3.17).


**Giving the model a free hand, not merely making the harness simpler.** These results reinforce
an essential distinction: reducing harness complexity alone is not the full story; what matters
for frontier models is _which_ _decisions_ _are_ _returned_ _to_ _the_ _model_ . Freehand is designed around
giving the model a free hand—letting it decide how to solve the task, which underlying shell


32

**Table 17** Comparison of minimalist harnesses on Terminal-Bench 4 and Agents’ Last Exam (GPT-6-astra,
**`high`** reasoning effort). All costs are computed under the unified 1.25 _×_ cache-write pricing of Appendix C.
Freehand and `mini-swe-agent` match Table 2 verbatim. _[†]_ Indicates runs with minor incomplete-telemetry
tails (307/315 for TB4 DeepSeek Harness Minimal, 311/315 for ALE DeepSeek Harness Minimal, and
305/315 for ALE Terminus-2); mean costs average recorded spend across all 315 trials and thus represent
conservative lower bounds.


Benchmark Harness Score (%) _↑_ Cost ($) _↓_


Terminal-Bench 4 mini-swe-agent 53.7 4.33
( _63_ _tasks,_ _5_ _rounds_ ) DeepSeek Harness Minimal 54.6 3.91 _[†]_
Terminus-2 55.2 4.36


**Freehand** (Ours) 57.1 3.34


Agents’ Last Exam Terminus-2 61.2 2.42 _[†]_

( _105_ _tasks,_ _3_ _rounds_ ) DeepSeek Harness Minimal 67.2 3.17 _[†]_


**Freehand** (Ours) 67.5 2.06


commands and scripts to compose, how long each command should run, and how to curate its
own context. By contrast, other minimalist baselines still retain subtle structural bottlenecks or
withhold self-regulation handles:


 - Terminus-2 replaces structured tool calls with JSON keystroke sequences injected into a `tmux`
session, making multi-line script and file generation fragile (quoting or newline desynchronizations can wedge the shell at continuation prompts), while enforcing a fixed 60 s per-step
wait cap and append-only history growth that trigger polling and costly cache misses on
long-horizon tasks.


 - DeepSeek Harness Minimal shares Freehand’s native single- `bash` interface, cleanly isolating
the value of the remaining control handles: it lacks a model-specified `timeout_s` parameter
(hard-resetting its persistent shell after a fixed 300 s cutoff, which forces `sleep` / `tail` polling

on long jobs) and provides neither editable working memory nor per-turn cost and context
feedback, leaving long trajectories vulnerable to unpruned context bloat and cost spikes.


 - **`mini-swe-agent`**, as analyzed in Section 5.4, couples a single `bash` call with a hardcoded 30 s
timeout and a fixed six-step task template, inducing heavy polling overhead and premature
exits.

Freehand’s advantage over these minimalist systems therefore comes not from being “even more
minimal” in line count or harness structure, but from returning the remaining levers of execution
timing, working memory, and resource awareness directly to the model.


**Research positioning:** **a paradigm signal rather than a harness claim.** Although Freehand
outperforms both heavyweight production harnesses and these minimalist baselines in accuracy
and cost, we wish to be explicit about what this work is—and is not—claiming. Our goal is
_not_ to declare that we have engineered an exceptionally strong or definitive “minimalist harness.”

Rather, our work is motivated by a more fundamental question: _once_ _frontier_ _model_ _intelligence_
_reaches_ _today’s_ _level,_ _is_ _returning_ _more_ _decision-making_ _authority_ _to_ _the_ _model_ _the_ _right_ _direction_

_for_ _future_ _agent_ _harnesses?_

Accordingly, our primary contribution is not a single artifact, but the comprehensive crossdomain empirical evidence and the clear signal revealed by the phenomenon itself: at the current
level of frontier reasoning capability, the harness design paradigm needs to shift away from
encoding external prescriptions and toward better unlocking model autonomy so that models
can exercise their native intelligence. Freehand is simply an initial, concrete exploration built
around this philosophy. We believe this agency-first direction represents the future of agent
harness design, and we present Freehand and our findings as a starting point to spark broader


33

reflection—realizing the full potential of next-generation harnesses will require the collective effort
of the wider community of developers and researchers.


34
