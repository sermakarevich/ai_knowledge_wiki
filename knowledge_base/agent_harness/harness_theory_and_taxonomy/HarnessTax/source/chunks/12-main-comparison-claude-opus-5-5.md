# - **Main comparison.** Claude Opus 5.5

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
