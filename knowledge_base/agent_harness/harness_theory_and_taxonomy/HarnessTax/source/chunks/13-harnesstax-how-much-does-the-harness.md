# **HarnessTax:** **How Much Does the Harness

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
