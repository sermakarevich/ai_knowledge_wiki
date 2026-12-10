> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# HarnessTax: How Much Does the Harness Matter for Coding Agents? — Intermediate
## The problem
A coding agent pairs a language model with a harness, where the harness
is the execution runtime that builds each model request from instructions
and tool definitions plus the task and accumulated context, runs the
requested tool calls, keeps state across turns, and enforces limits on
context and turns while handling timeouts and retries and subagents.
Programming already accounts for a large share of model usage, and tools
such as Claude Code and Codex CLI and Cursor alongside Pi are widely used,
yet teams had little systematic evidence on what that surrounding software
adds beyond the model itself.
The practical question is whether choosing or tuning the harness changes
what gets solved, or mainly changes what a solved task costs, and which
harness components drive any difference.
The paper holds the model fixed while swapping the harness on the same
tasks, so any gap between harnesses running the same model isolates the
harness contribution rather than mixing model capability with scaffolding.
It spans short bug-fix work through long terminal tasks to multi-hour
science tasks, comparing production harnesses with mostly default settings
and then changing single components one at a time to test causality.
## Main ideas
1. **Fixed-model harness comparison with similarity-restricted tax:** run the same model and tasks in different harnesses, test paired gaps for detectability, treat success rates as similar only when the interval fits inside a narrow equivalence margin, and define harness tax as the pricier mean cost per run divided by the cheaper mean cost per run restricted to similar-success comparisons.
2. **Provider-harness test with Pareto analysis:** compare each provider model in its own harness against the best alternative harness running the same model, pool gaps across models, and check which harness pairs sit on the cost-versus-success Pareto frontier under task resampling.
3. **Per-call cost attribution into prefix and accumulated context and output:** split every call into tool definitions plus instructions and task, re-sent tool outputs and earlier responses, and newly generated output, then track how newly added context is billed again on later calls so cumulative cost grows faster than linearly with calls.
4. **One-component controlled experiments:** change a single Codex component at a time while holding the rest of Codex fixed, and change only compaction timing in Claude Code, using matched tasks with shared controls and repeated runs to separate cost effects from success effects.
5. **System-level account of rare success gaps:** combine paired statistics with full-trajectory inspection to attribute residual success differences to features only the harness can provide, such as image handling against a request-size cap and command timeouts against hung tools and retry of refused requests and verification prompts and subagent behavior.
## How it works
The core loop sends a request containing instructions and loaded tool
definitions plus the task and accumulated context, runs the tool calls in
the reply, appends their outputs, and repeats until the model stops or a
limit ends the run, while the provider bills input tokens on every request.
Pi stays closest to that minimal loop, with read and write and edit and
bash tools and short instructions and no built-in subagents, whereas the
commercial harnesses add larger instruction blocks and many more declared
tools plus execution monitoring and context management and subagent
delegation.
Extra cost comes from three places that accumulate differently over a run.
The prefix of instructions and tool definitions is paid on every call even
when the model never calls many of those tools, while each tool output and
earlier response stays in context until compaction and is billed again on
each later call, and each new output adds fresh generation cost plus future
re-send cost.
That structure creates a crossover from prefix-dominated cost on short runs
to context-dominated cost on long runs, because short runs make too few
calls for re-sent history to outweigh the fixed per-call prefix, while long
runs make enough calls that accumulated history plus output overtakes it.
Subagents amplify the same mechanism by adding many extra calls that each
re-send their own prefix and re-read files without the parent context,
whereas tool-output caps and earlier trimming reduce how much history each
later call must re-send, and compaction replaces accumulated context with a
summary once the window fills.
Rare success differences trace to system enforcement rather than prompting,
because only the harness can stop a hung command after the model is blocked
or shrink images before a byte-size provider cap or retry a refused request
or require checks before declaring completion.
## Evidence
Across short benchmarks, cost gaps between harnesses running the same model
are detectable in fifty-one of seventy-two harness-pair comparisons versus
only two of seventy-two harness-pair comparisons for success rate, with
thirty-seven of seventy-two cost comparisons versus none of seventy-two
success comparisons surviving Holm correction across each benchmark.
In the thirty-six of seventy-two comparisons where success rates are similar
within a ten-percentage-point margin, the pricier harness costs a median of
one point three three times as much as the cheaper harness on the same tasks,
with costs reaching five point one times as much as Pi with Luna on
SWE-bench Lite, compared against the null same-pair median of about one
point zero eight times as much as itself.
Concrete pairs show the same pattern on identical tasks: Claude Code costs
two point zero times as much as Pi with Fable Five on SWE-bench Lite for a
success gap of only one point one percentage points above Pi, and two point
one times as much as Pi with Fable Five on Terminal-Bench Four with no
detectable success gap versus Pi despite taking only one point three times
as many turns as Pi.
After correcting for sampling noise, success varies with a standard deviation
of one point eight percentage points across harnesses for a fixed model
versus fifteen point nine percentage points across models in a fixed harness,
a harness-to-model ratio of about one-ninth, smaller on short tasks at about
four hundredths versus long tasks at about sixteen hundredths.
Cost spread tells the opposite story: variation in log cost across harnesses
is about thirty-four to thirty-eight hundredths as large as variation across
models, so harness choice moves cost far more relative to its effect on
capability.
Provider harnesses do not rescue the cost: the provider harness costs more
than Pi in seventeen of twenty-one same-model comparisons versus Pi, with
fifteen of twenty-one cost gaps versus Pi detectable and ten of twenty-one
surviving Holm correction, while it never leads the best alternative harness
by a detectable success margin across those twenty-one comparisons.
Pi stays on the cost-versus-success Pareto frontier on every benchmark
versus Claude Code and Codex, remaining on the frontier in over ninety-nine
percent of ten thousand task resamples with Luna and in at least seventy-two
percent of resamples with another model.
On short tasks the prefix dominates the extra cost versus Pi, accounting for
eighty-eight to ninety-four percent of Claude Code extra cost versus Pi with
Fable Five and Opus Four Eight on SWE-bench Lite, compared with only
twenty-five to forty-one percent versus Pi with Sol and Luna where re-sent
tool outputs from extra subagent calls account for thirty-one percent versus
Pi with Sol and fifty-three percent versus Pi with Luna.
On long Terminal-Bench Four tasks, accumulated context plus output exceeds
the prefix versus Pi in every reported pair except Claude Code versus Pi with
Opus Four Eight at forty-nine percent from the prefix, with output alone
contributing twenty-five to eighty-three percent of Claude Code extra cost
versus Pi.
The crossover explains the shift: with Claude models on SWE-bench Lite only
fourteen percent of Claude Code runs versus seventy-nine percent of Codex
runs and ninety-seven percent of Pi runs pass the point where accumulated
context costs more than the prefix, rising to seventy-nine percent of Claude
Code runs on Terminal-Bench Four, with the prefix share of extra cost versus
Pi falling from ninety-four percent before the crossover to twenty-two
percent after it with Fable Five.
Re-sending is pervasive: each tool-output token is sent an average of seven
to forty times versus its first appearance on short tasks and twenty to
one hundred twelve times versus its first appearance on Terminal-Bench Four,
with shell and file-read outputs generating at least ninety point seven
percent of tool-output cost versus at most five point one percent from
edits.
Single-component changes move cost without moving success versus unmodified
Codex: enabling subagents raises cost to three point zero times the control
cost on Terminal-Bench Two at high effort and ten to twenty-four times the
control cost at maximum effort without a detectable success gain versus the
control, while direct smaller tool sets lower cost versus the control in ten
of twelve comparisons with one surviving Holm correction.
A two-thousand-token output cap cuts cost to twenty-six percent below the
control with Luna and fourteen percent below the control with Sol from fewer
tool-output tokens per call versus the control, with no detectable success
change versus the control, while earlier compaction at one hundred point eight
thousand tokens raises cost to one point four seven to one point seven zero
times the default-threshold cost and lowers success by thirteen to twenty-four
percentage points versus the default threshold.
Long-task success gaps remain rare: only two of forty-two same-model gaps
versus the paired harness are detectable on Terminal-Bench Four plus
Terminal-Bench Science with none surviving Holm correction, and Pi stays
within three point four percentage points of the other harnesses on
Terminal-Bench Four and one point two percentage points on Terminal-Bench
Science with no detectable pooled gap versus the other harnesses.
## How to apply it
Start from the smallest harness that can run the task, because the model
largely determines whether a task passes while the harness largely
determines how much each pass costs, and a minimal loop with a few file and
shell tools already reaches the efficient frontier in these experiments.
Treat every permanent prefix token as recurring cost on every future call,
so remove unused tool definitions and long generic instructions and defer
rare tools rather than declaring everything for every request.
Cap retained tool output and prefer summaries or file-backed previews over
keeping large raw outputs in context, since every retained output token is
re-billed on later calls and shell and file-read outputs dominate that
re-send cost.
Avoid default subagent fan-out for routine coding work, because delegated
calls re-send their own prefix and re-read files while adding coordination
overhead without a measured success benefit in the controlled comparisons.
Add system enforcement where the model cannot act alone, namely timeouts
that return control from hung commands and image resizing before provider
byte caps and retries for dropped or refused requests and verification
prompts that require tests before completion.
Tune compaction conservatively on long runs, because compacting too early
lengthens runs and raises cost while overly aggressive thresholds can lower
success, whereas never compacting within a large window showed no measured
penalty in the tested setting.
Measure both success and cost per run on the same tasks when comparing
harnesses, and judge savings only where success is similar, since reporting
success alone misses severalfold cost differences at indistinguishable
success levels.
