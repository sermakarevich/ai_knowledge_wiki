# Freehand: The Bitter Lesson Comes to Agent Harnesses
Source: https://arxiv.org/pdf/2612.02442
Kind: pdf
Fetched: 2026-12-10T16:36:16.946195+00:00
Tool: pdfparse

_December_ _2026_

## **Freehand: The Bitter Lesson** **Comes to Agent Harnesses**


Zezi Zeng [1] _[,][∗][,][†]_ Yuke Zhao [2] _[,][∗][,][†]_ Muzhao Tian [3] _[,][†]_ Yifan Yang [4] _[,][‡]_ Qi Dai [4] Bei Liu [4] Kai Qiu [4]

Zhaoxin Luo [4] Ji Li [4] Rao Fu [4] Carlos Castro [4] Shengyu Fu [4] Bohan Zhuang [2] Jihua Zhu [1] _[,]_ [5] _[,][‡]_ Chong Luo [4]


1 Xi’an Jiaotong University 2 Zhejiang University 3 Fudan University 4 Microsoft
5 State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Xi’an Jiaotong University



![](../images/source-p1-1.png)





66


63


60


57


54



**GPT-6-astra**





**Claude Opus 5.5**















|Col1|Freehand 63.|6% · $3.00|Col4|Col5|
|---|---|---|---|---|
||||||
|||DeepS<br>**59.9**|eek Harness<br>**% · $5.25**||
||Pi<br>**58.5% · $4.14**|Claude<br>|Code<br>||
|better|Op<br>~~**54.**~~|**58.8% ·**<br>enCode<br>~~**% · $3.68**~~|**  $4.96**||
||||||


$3 $4 $5 $6

Per-task cost ($, log scale), mean of 5 benchmarks


|Col1|Fre|Col3|ehand 62.8% · $3.|81|Col6|
|---|---|---|---|---|---|
||||OpenCode<br>~~**58.9%  ·  $6.45**~~|||
|||**60.1%**|<br>Pi<br>**  ·  $5.05**|<br>DeepSeek Harn|ess|
|bette|r||~~Codex~~<br>**57.9%  ·  $8.00**|<br> <br>**55.0%  ·  $2**|<br>**    1.36**|
|||||||



$3 $5 $10 $20

Per-task cost ($, log scale), mean of 5 benchmarks



**Figure 1** Performance and cost of mainstream harnesses and **Freehand** . Five-benchmark mean score vs.
per-task cost (log scale). All baselines lie in the shaded region bounded by dashed lines from Freehand
(costlier and lower-scoring); Freehand achieves the highest score and lowest cost in all 11 settings (Table 2).

**Mainstream harnesses**


**A1** **strategy**


**detailed instructions**

rules · workflows


**A3** **memory**



![](../images/source-p2-1.png)



Codex · Claude Code · Gemini CLI · DeepSeek Harness · OpenCode · Pi


**A2** **execution**



**A1** **strategy**





**A2** **execution**





![](../images/source-p2-2.png)





**runtime context self-management**
the model prunes its own history, via bash



**Figure 2** Architecture comparison between mainstream harnesses and **Freehand** . Mainstream harnesses
wrap the model in behavioral rules, runtime reminders, preset tool suites, and threshold auto-compaction,
whereas Freehand exposes only a _∼_ 200-word runtime description, a single `bash` interface, and runtime
context self-management.

### **1 Introduction**


Agents built on large language models (LLMs) now write software, operate computers, and run
long scientific workflows with limited supervision. Each pairs a model with a harness: the loop
that sends context to the model, executes its actions, and returns what it observes. Around this
loop, mainstream harnesses have grown heavy. Codex pairs a multi-thousand-word behavioral
specification with over twenty callable entry points [1]; Claude Code bundles over twenty tools
with recurring runtime reminders [2]; and Gemini CLI mandates a research–strategy–execution
lifecycle [3]. Minimalist precursors like Pi [4] trade heavy prompts for shell tooling yet still keep
file tools and threshold compaction. Every such preset is a decision made for the model before it
has seen the task. Take a fixed command timeout. It rescues an agent stuck at an interactive
prompt, but on a long optimization task it cuts off a computation the model expected to run for
minutes: under a 30-second cutoff, one Terminal-Bench 4 run turns a single wait into 334 polling
calls, at more than ten times the cost of an agent that sets its own timeout (Section 5.4). The
budget is the same in both cases; what differs is who decides how long this command deserves.

These presets are not mistakes. They encode hard-won lessons about models that could not yet
plan over long horizons, build their own tools, or keep their context in order, and for such models
they help. A preset pays off as long as the errors it prevents outweigh the correct adjustments it
blocks. But a preset is fixed before the task begins, whereas the model decides with the evidence
the task produces along the way—an error message, a test result, an estimate of how long a job
will run. As models get better at using that evidence, the balance flips: the same workflow, tool
set, or compaction rule stops catching mistakes and starts overriding better decisions, while still
charging its overhead in tokens and turns at every step. What served weaker models as a crutch
becomes, for frontier models, a cage. The pattern echoes the Bitter Lesson [5]: built-in human
knowledge helps at first and is later outgrown by general methods—here, by the model’s own
judgment at run time. We therefore hypothesize:

_For_ _frontier_ _models,_ _the_ _decisions_ _a_ _harness_ _fixes_ _in_ _advance—how_ _to_ _approach_ _a_ _task,_ _how_
_to_ _act,_ _and_ _what_ _to_ _remember—cost_ _more_ _than_ _they_ _save;_ _leaving_ _these_ _decisions_ _to_ _the_
_model_ _improves_ _both_ _performance_ _and_ _cost._
Why these three decisions? Each turn of an agent loop resolves three questions: what to do next
( _strategy_ ), how to act on the environment and how long to wait ( _execution_ ), and which evidence

to carry into the next turn ( _memory_ ). Mainstream harnesses answer all three in advance—with
prescribed workflows and reminders, with fixed tool suites and timeouts, and with compaction
triggered at a fixed context threshold (Section 2). These are the decisions we return to the model.


2

What stays with the host are the boundaries around them: permissions, sandboxing, and total

budgets limit what an agent may do, not how it should solve the task.

What, then, should a harness provide? Deleting presets is not enough. A model given nothing
but a shell, yet still held to a fixed command timeout and a history that only grows, with no view
of what it has spent, still cannot decide how long a command may run, what to forget, or when
progress is worth its cost. Handing back a decision works only if the model also receives the lever
for it. This is the principle behind Freehand, and it fits in one line: _give_ _the_ _model_ _a_ _shell,_ _its_
_own_ _memory,_ _and_ _a_ _meter—and_ _let_ _it_ _decide_ _everything_ _else._

Each part of that line is a deliberate design choice (Figure 2). _A_ _shell,_ _with_ _time_ _under_ _the_
_model’s_ _control:_ instead of a vocabulary of wrapped tools, the model gets a general execution

primitive in a language it already speaks fluently, and sets the timeout of every command itself,
so it can build the abstraction a task needs and wait for a long computation instead of polling
it. _Memory_ _as_ _a_ _file:_ the conversation history lives in the environment as an editable file in the
provider’s native message format, so managing memory becomes one more action performed with
the same shell—pruning a stale log, condensing a finished subtask, checkpointing results to disk;
because the format is native, the model can even insert a screenshot into its own context to look
at it, gaining vision without a vision tool. _A_ _meter_ _instead_ _of_ _rules:_ after every turn the harness
reports context size, tokens, cost, and elapsed time, telling the model where it stands but never
what to do about it. The prompt, in turn, describes how this runtime works and prescribes no
workflow. One general mechanism thus replaces many special-purpose ones—file tools, image
viewers, compactors, memory interfaces, GUI toolkits—and the same harness runs across terminal,
scientific, knowledge-work, GUI, and workflow tasks without any domain-specific tool. Freehand
thus adds no new component to the agent loop [6]; what it changes is who makes the decisions
inside it—and it gives the model the means to make them.

On frontier models, it pays off on every axis at once: better, cheaper, and faster. Across
five domains and three frontier model families (11 settings), Freehand outscores each model’s
first-party harness in every setting, by 5.1 points on average at 45% lower cost per task, and runs
fastest on average; in a controlled side-by-side rerun on the same machines, API endpoints, and
time window, each of the other harnesses takes 17–62% longer (Appendix H.2). It also outperforms
OpenCode [7], Pi [4], and DeepSeek Harness [8] (Figure 1; Table 2). Fewer tools alone do not
explain the gain: a harness that also offers only bash but still fixes the workflow, the timeouts,
and the history (mini-swe-agent [9]) trails Freehand at higher cost. With lower-tier models from
the same families the order reverses and first-party harnesses win, consistent with a crutch that
turns into a cage as models improve. Controlled ablations trace the accuracy gains to removing
prescribed workflows and tools, and further cost savings to self-managed memory; trajectories
show what changes when the model decides: it writes task-specific scripts instead of chaining tool
calls, waits instead of polling, and prunes its context at subtask boundaries.

Our contributions are as follows:

- Why presets turn from crutch to cage. We frame harness components as decisions fixed
before the task, and argue that they pay off only while the errors they prevent outweigh the
adjustments they block—a balance that flips as models learn to use in-task evidence.


- **Freehand** : handing back control together with the levers to use it. A self-timed shell,
memory as an editable file in the model’s native format, and a meter in place of rules. One
general mechanism replaces many special-purpose ones and runs across five domains without
domain-specific tools.


- Evidence across domains and model scales. Across five domains and three frontier model
families, Freehand outperforms first-party and third-party harnesses at about half the cost
and in less time; the advantage reverses on lower-tier models, and ablations and trajectory
analyses show where it comes from.


3

### **2 How Harnesses Shape Agents**

Beneath surface differences in implementation, single-agent harnesses share the same ReAct-style
observe–reason–act loop [6]: assembling context, invoking the language model, executing actions,
and appending observations. To examine what mainstream harnesses build around this core loop,
we inspected eight widely used harnesses through their source code and captured API requests:
Codex, Gemini CLI, Claude Code, DeepSeek Harness, OpenCode, Pi, GitHub Copilot CLI, and
Aider (inspection details and full inventory in Appendix A). Beyond low-level loop infrastructure
(e.g., format-error retries and budget ceilings), existing harnesses intervene in task execution along

three dimensions (Table 1).


**Table 1** Audited task-execution mechanisms across representative agent harnesses. Static call-path and
isolated-request audit (Appendix A); _static_ _prefix_ sums default instructions and enabled built-in tool
schemas, and A1 lists illustrative rules. Freehand leaves all three axes to the model.


Harness Static prefix A1: Representative rules (examples) A2: Default tools A3: Default context management


Codex CLI _∼_ 15.1K Parallel batching, `rg` search, test rules, etc. 23 Auto-summarization at 90% window
Gemini CLI _∼_ 9.5K Research _→_ Strategy _→_ Execution & validation 16 Threshold compression + output masking
Claude Code _∼_ 8.5K Read-before-edit, tool priority & reminders 22 Auto-summarization + output clearing
DeepSeek Harness _∼_ 6.5K Concurrent sub-agents, read-before-edit & reminders 34 8,192-char output pruning + 80% auto-summary
OpenCode _∼_ 5.2K Dedicated-tool priority, batch reads & checks 10 Overflow summary + recent-tail retention
Pi _∼_ 1.2K Explicit `read` / `edit` / `write` tool rules 4 Auto-summarization near window limit


**Freehand** _∼_ 0.35K No preset rules 1 ( `bash` ) Direct model-side context self-management


**A1:** **Task-solving behavioral guidance.** To guide how models approach tasks, inspect codebases,
and verify changes, harnesses embed explicit operational conventions in system prompts and
mid-run injections. Gemini CLI’s _∼_ 3.9K-word prompt prescribes a “Research _→_ Strategy _→_
Execution lifecycle” and an “iterative Plan _→_ Act _→_ Validate cycle” backed by continuous
pattern loop detection and an adaptive LLM loop checker from turn 30 [3]. Codex’s _∼_ 3.3K-word
prompt codifies `rg` -first search, parallel read/call batching, targeted testing guidelines, and related
operational rules [1]. OpenCode’s _∼_ 1.5K-word system prompt similarly directs the model to prefer
dedicated tools over shell commands, batch parallel reads, perform all edits through `apply_patch`,
and verify modifications [7]. Claude Code steers tool selection (requiring file reads prior to edits
and preferring dedicated search/file tools over `Bash` ), defines sub-agent delegation criteria, and
injects recurring `<system-reminder>` blocks alongside tool outputs during execution. DeepSeek
Harness encourages concurrent sub-agent or fork delegation to offload context, requires reading
files before editing, and injects advisory reminders after 3, 5, and 8 consecutive identical tool
calls [8]. Even lightweight Pi explicitly directs the model to use `read` instead of `cat` or `sed` to
inspect files, `edit` for targeted replacements, and `write` only for new files or full rewrites [4].


**A2:** **Specialized** **action** **and** **observation** **interfaces.** Rather than relying on general shell
execution alone, mainstream harnesses wrap everyday operations—file reading, structured patching,
text search, web fetching, and sub-agent orchestration—into dozens of built-in tools, while mounting
domain-specific interaction layers such as desktop GUI control as additional structured tools
via extension protocols like the Model Context Protocol (MCP). Such wrappers aim to give the
model a safer, more digestible interface than a raw terminal [10]: replacing free-form command
scripting with pre-defined operations to lower exploration overhead, trial-and-error cost, and
invocation mistakes, while curating outputs to shield context from raw system noise—narrowing
the action space in exchange for predictable single-step behavior. In default sessions on our target
frontier models (Table 1), Codex exposes 23 callable entry points (such as `apply_patch`, stateful
`exec_command` / `write_stdin`, goal tracking, and `view_image` ) within a _∼_ 15.1K-token static prefix;
Gemini CLI enables 16 built-in tools ( _∼_ 9.5K tokens); Claude Code enables 22 built-in tools ( _∼_ 8.5K
initial prefix tokens); DeepSeek Harness registers 34 built-in tools (including 7 sub-agent and
workflow orchestration tools; _∼_ 6.5K tokens); OpenCode enables 10 built-in tools ( _∼_ 5.2K tokens);


4

and even lightweight Pi separates file access into four tools ( `read`, `write`, `edit`, `bash` ; _∼_ 1.2K
tokens). Most of these harnesses instruct the model in their prompts or tool descriptions to prefer
dedicated tools over raw shell commands.


**A3:** **Threshold-driven context management.** During normal execution, mainstream harnesses
treat conversation history as an append-only log that accumulates monotonically, giving the model
no way to prune or reorganize past context; to stay within context limits, audited harnesses
combine per-output truncation with passive, threshold-triggered auto-compaction. Codex triggers
LLM auto-summarization at 90% of the context window; DeepSeek Harness prunes the middle of
tool outputs over 8,192 characters and triggers structured auto-summarization at 80% window
pressure (retaining a 16% tail); Gemini CLI pairs threshold history compression with masking
of historical tool responses above 256 KiB; Claude Code triggers auto-summarization near the
window limit ( _∼_ window _−_ 33K) alongside historical tool-output clearing, explicitly advising the
model that session compaction is handled automatically; OpenCode summarizes on input overflow
while retaining a recent token tail; and Pi triggers auto-summarization at window _−_ 16 _,_ 384.


**From growing scaffolding to a fundamental question.** Despite rapid advances in foundation
models, mainstream harnesses have not grown lighter. Longitudinal audits of production coding
agents show that hidden instruction stacks—especially tool definitions—have expanded sharply
across releases in most audited agents [11], leaving multi-thousand-token static prefixes, specialized
tool suites, and automatic threshold compactors as the industry norm; meanwhile, recent efforts
in harness engineering and automated harness evolution continue in the same direction, manually
crafting or automatically searching for additional external control and context mechanisms around
the model—such as upfront environment injection, verification and risk-monitoring middleware,
execution guards, and bespoke control flow [12–14]. This leads us to ask the opposite, more
fundamental question: what happens on frontier models when external prescriptions across strategy,
action interfaces, and context management are removed simultaneously?

### **3 Freehand**


To answer this question, we build Freehand, a general-purpose harness designed around unlocking
model agency: it retains only the core observe–reason–act loop while returning strategy (A1),
execution (A2), and working memory (A3) entirely to the model. Its model-facing surface consists
of a _∼_ 200-word prompt, a single `bash` interface, and a one-line per-turn status footer (Figure 2;
complete specification in Appendix B).


**Descriptive** _∼_ **200-word prompt (A1).** Freehand’s prompt describes only how the execution
loop operates, what interface and context-editing capability are available, and what resource
metrics appear in the status footer: _“Nothing_ _else_ _is_ _decided_ _for_ _you._ _How_ _you_ _approach_ _the_ _task,_
_how_ _you_ _use_ _your_ _context,_ _and_ _so_ _on_ _are_ _all_ _yours_ _to_ _manage.”_ Rather than specifying workflows,

coding conventions, or tool-use preferences, it leaves task organization to the model and injects no
runtime reminders.


**Single** **`bash`** **primitive** **(A2).** Freehand exposes a single function tool— `bash(command,`
`timeout_s?)` —with no task-specific wrappers or auxiliary tools; replying without a tool call
terminates the loop cleanly. Rather than acting through a fixed vocabulary of pre-packaged
operations, the model wields a general, Turing-complete execution primitive: it sets execution
duration per command, freely invokes system utilities and software libraries, and writes custom
scripts and domain tools on the fly at the level of granularity each problem demands.


**Direct context self-management and cost feedback (A3).** Instead of delegating memory to
fixed-threshold compactors, Freehand exposes the active conversation history as a mutable
JSON file ( `transcript.json` ) within the environment so the model can inspect, prune, condense,


5

or reorganize historical turns and bulky outputs directly. Because the transcript uses the provider’s
native message schema, even visual inspection requires no dedicated image tool: via `bash`, the
model base64-encodes screenshots or figures and inserts them directly into `transcript.json` as
native image blocks to view on the next turn, then prunes them once no longer needed. After each
turn, the harness appends a concise one-line status footer reporting the turn index, active context
size, cumulative tokens and cost, and elapsed time. Armed with explicit resource feedback, the
model decides _whether_, _when_, and _how_ to curate its working memory—leaving short trajectories
untouched without extra management turns while pruning stale intermediate outputs at natural
subtask boundaries on long-horizon problems.

### **4 Experiments**


**4.1** **Experimental Setup**


**Models, benchmarks, and protocol.** We evaluate GPT-6-astra and Claude Opus 5.5 across five
cross-domain benchmarks, plus Gemini 4 Carbon on Terminal-Bench 4 (11 model–benchmark
settings, all at `high` reasoning effort): Terminal-Bench 4 (63 systems/security tasks [15]), TerminalBench Science (70 scientific computing tasks [16]), Agents’ Last Exam (ALE; 105 research/engineering tasks [17]), OSWorld 2.1 (108 Ubuntu GUI tasks [18]), and AutomationBench (600
enterprise workflow tasks [19]). Across all 11 settings, we compare Freehand against each
model’s first-party harness (Codex; Claude Code; Gemini CLI), plus OpenCode, Pi, and DeepSeek
Harness across all 10 GPT-6-astra and Claude Opus 5.5 settings, and the minimal bash-only
evaluation baseline mini-swe-agent ( `v2.4.6` ) on Terminal-Bench 4. All harnesses are pinned
to their latest default versions at evaluation time and run in identical containers and official
verifiers (Appendix C; Freehand uses the identical prompt and interface across all models and
benchmarks), spanning 191 evaluation rounds (2–5 independent rounds per benchmark depending
on task count; cross-round score SD for Freehand is 0.2–4.0 pp, with complete per-round means
_±_ SD in Appendix D, Table 6). We report official score (%), execution cost at unified list prices
(Appendix C), and unified net per-task runtime normalized across host hardware, concurrency,

and API speed drift (with full normalization methodology and an independent controlled 5-way
lockstep validation in Appendix H).


**4.2** **Main Results**


Across all 11 model–benchmark settings (Table 2), Freehand achieves both the highest official
score and the lowest per-task cost of any evaluated harness—strictly outperforming every baseline
in score and cost across all 11 settings—while also achieving the fastest average runtime. Averaged
over the ten GPT-6-astra and Claude Opus 5.5 settings (Figure 3), Freehand scores 63.2%
against 58.4% for first-party harnesses, 59.3% for Pi, 57.4% for DeepSeek Harness, and 56.8% for
OpenCode, at $3.41 per task (vs. $6.48, $4.59, $13.31, and $5.06) and 31.7 min normalized net
runtime per task (vs. 32.0 min for OpenCode, 33.0 min for first-party harnesses, 35.2 min for
DeepSeek Harness, and 36.5 min for Pi; independently corroborated by a controlled same-machine,
same-API 5-way lockstep rerun in Appendix H). Relative to first-party harnesses co-designed for
their own flagship models (Codex, Claude Code, and Gemini CLI), Freehand improves accuracy
by +5.1 pp on average (up to +7.9 pp on OSWorld 2.1 Astra, +7.6 pp on Terminal-Bench 4
Carbon, and +7.0 pp on Terminal-Bench 4 Opus) while cutting mean per-task cost by 45% ($3.89
vs. $7.14; _−_ 30% to _−_ 71% per setting; 47% across the ten Astra and Opus settings)—all with
zero model- or domain-specific tuning, even beating GUI-equipped first-party and open-source
stacks on OSWorld 2.1 on both Astra (76.2%, $4.51, 12.0 min) and Opus (80.1%, $2.09, 15.5 min)
at less than half the first-party cost (29%–47%) and roughly half the runtime. Freehand also
strictly dominates every evaluated third-party harness (OpenCode, Pi, DeepSeek Harness, and
mini-swe-agent) in both score and cost across every setting: on Terminal-Bench 4, removing Pi’s


6

40


30


20


10



**Runtime (min)** ↓ lower is better





**Score (%)** ↑ higher is better



|63.2<br>59.3<br>58.4<br>57.4<br>56.8|63.2<br>59.3|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|~~59.3~~<br>**63.2**|||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|58.4<br>56.8<br><br>57.4|||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||
|58.4<br>56.8<br>~~59.3~~<br>57.4<br>**63.2**|58.4<br>56.8<br><br>57.4|||||||||||


Firstparty





**Cost per task ($)** ↓ lower is better





Open
Code





12


8


4



Pi DeepSeek

Harness







0

|36.5 35.2|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0|33.0<br>32.0||**31.7**|**31.7**|**31.7**|**31.7**|**31.7**|
|33.0<br>32.0|||||||||||
||||||||||||
||||||||||||
||||||||||||


First- Open- Pi DeepSeek **Freehand**


|$13.31|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59|$6.48<br>$5.06<br>$4.59||~~**$3.41**~~|~~**$3.41**~~|~~**$3.41**~~|
|$6.48<br>$5.06<br>$4.59|||||||||||
|$6.48<br>$5.06<br>$4.59|||||||||||
||||||||||||



Firstparty



**Freehand**



0

First- Open- Pi DeepSeek **Freehand**



Firstparty



Open
Code



Pi DeepSeek



Harness



Open
Code



Pi DeepSeek



Harness



**Figure 3** Average performance across the ten GPT-6-astra and Claude Opus 5.5 settings. Mean score,
per-task cost, and normalized net runtime of each harness across five benchmarks and two models (persetting results in Table 2; runtime normalization and controlled validation in Appendix H; the score axis
starts at 50).


remaining file-tool rules and threshold compaction yields +6.0 pp (Astra) and +4.8 pp (Opus)
at 18–35% lower cost (26% lower mean cost than Pi across all 10 settings: $3.41 vs. $4.59); it
surpasses DeepSeek Harness across all 10 settings by +2.4 to +11.0 pp (+5.8 pp on average) at
18–86% lower cost (74% lower mean cost: $3.41 vs. $13.31, e.g., +11.0 pp at $8.54 vs. $59.71 on
Terminal-Bench Science Astra and +9.4 pp at $4.51 vs. $20.88 on OSWorld 2.1 Astra); and it beats
bash-only mini-swe-agent by +3.5 pp at 23% lower cost ($3.34 vs. $4.33; Appendix I). Task-level
paired permutation tests and two-level cluster bootstraps confirm that Freehand’s aggregate
score gains and cost reductions against first-party and open-source harnesses are all statistically
significant ( _p <_ 0 _._ 001; complete statistical methodology, per-setting tests, and ablation/interaction
analyses appear in Appendix G). Why does removing these external presets simultaneously raise
capability and cut execution cost nearly in half? Section 5 dissects both mechanisms.

### **5 Ablations and Mechanism Analysis**


**5.1** **Sources of Cost Reduction**


Beyond improving task success rates across every benchmark, removing external priors and preset
abstractions cuts mean per-task execution cost by 45% (30%–71% across settings; Table 2).
Request-level token accounting (Tables 1 and 6) traces these savings directly to returning control
across A1–A3:


1. Task-driven progression without prescribed procedural overhead (A1). Freed from mandated
workflow stages, uniform operational rituals, and recurring runtime reminders, models no
longer spend turns satisfying external procedures; instead, they pace and organize their work
around the structure and difficulty of each task, converging on solutions in fewer, higher-density
turns.


2. Replacing fragmented tool calls with direct command and script execution (A2). Replacing
dozens of built-in tools and MCP schemas with `bash` first eliminates the _∼_ 5.2K–15.1K-token
static prefix carried on every turn ( _∼_ 0.35K in Freehand, _−_ 93% to _−_ 98%; Table 1). More
importantly, a general execution primitive returns the choice of interaction mode and abstraction
granularity to the model: by drawing directly on the underlying system ecosystem and writing
code or custom tools on demand, the model can tackle each problem at its natural level of
abstraction, cutting out the circuitous exploration and multi-turn trial-and-error imposed by
restricted tool spaces. Across all 11 settings, cumulative input tokens fall by 44%–91% relative
to first-party harnesses (Table 6): from 12.51M to 1.12M on OSWorld 2.1 Astra ( _−_ 91%; 8.73M
_→_ 2.51M, _−_ 71% on Opus), from 2.70M to 0.59M on ALE Astra ( _−_ 78%; 1.97M _→_ 0.94M,

_−_ 52% on Opus), and from 3.32M to 0.99M on TB4 Astra ( _−_ 70%; 8.63M _→_ 4.59M, _−_ 47% on


7

**Table 2** Main evaluation across five benchmarks and three frontier model families ( **`high`** reasoning effort).
Mean official score (%), per-task cost ($), and normalized net agent runtime (minutes; Appendix H) across
evaluation rounds (per-round means _±_ SD in Table 6).


Benchmark Model Harness Score (%) _↑_ Cost ($) _↓_ Time (min) _↓_


Terminal-Bench 4 GPT-6-astra Codex 54.6 6.13 19.0
( _63_ _tasks,_ _5_ _rounds_ ) OpenCode 54.3 5.33 21.2
mini-swe-agent 53.7 4.33 19.2
Pi 51.1 4.06 19.6
DeepSeek Harness 51.1 16.91 33.2


**Freehand** (Ours) 57.1 3.34 18.7


Claude Opus 5.5 Claude Code 54.9 4.91 43.7
OpenCode 48.9 4.38 43.2
Pi 57.1 5.23 47.2
DeepSeek Harness 57.5 4.10 35.3


**Freehand** (Ours) 61.9 3.38 39.4


Gemini 4 Carbon Gemini CLI 49.5 13.72 108.1


**Freehand** (Ours) 57.1 8.76 107.9


Terminal-Bench Science GPT-6-astra Codex 58.1 12.99 35.3
( _70_ _tasks,_ _3_ _rounds_ ) OpenCode 61.0 9.96 47.7
Pi 62.9 9.31 47.3
DeepSeek Harness 52.9 59.71 68.2


**Freehand** (Ours) 63.8 8.54 58.8


Claude Opus 5.5 Claude Code 54.3 12.86 132.9
OpenCode 39.5 9.45 115.4
Pi 47.1 11.02 163.9
DeepSeek Harness 49.5 12.23 110.4


**Freehand** (Ours) 55.2 8.16 129.7


Agents’ Last Exam GPT-6-astra Codex 63.6 4.64 13.4
( _105_ _tasks,_ _3_ _rounds_ ) OpenCode 63.6 3.73 17.9
Pi 66.5 2.76 14.8
DeepSeek Harness 60.3 8.23 17.7


**Freehand** (Ours) 67.5 2.06 14.4


Claude Opus 5.5 Claude Code 62.2 2.29 31.2
OpenCode 63.7 1.61 28.0
Pi 62.1 1.46 27.1
DeepSeek Harness 63.9 2.26 28.5


**Freehand** (Ours) 66.5 1.20 25.7


OSWorld 2.1 GPT-6-astra Codex 68.3 15.33 23.2
( _108_ _tasks,_ _3_ _rounds_ ) OpenCode 70.9 12.34 25.3
Pi 72.0 8.48 20.1
DeepSeek Harness 66.8 20.88 27.4


**Freehand** (Ours) 76.2 4.51 12.0


Claude Opus 5.5 Claude Code 74.9 4.47 28.2
OpenCode 70.9 2.72 17.2
Pi 72.9 2.77 21.7
DeepSeek Harness 77.7 7.42 26.0


**Freehand** (Ours) 80.1 2.09 15.5


AutomationBench GPT-6-astra Codex 44.8 0.89 2.2
( _600_ _tasks,_ _2_ _rounds_ ) OpenCode 44.5 0.90 2.6
Pi 47.8 0.64 2.0
DeepSeek Harness 43.8 1.08 3.6


**Freehand** (Ours) 49.5 0.61 2.0


Claude Opus 5.5 Claude Code 47.9 0.27 1.0
OpenCode 51.0 0.22 1.1
Pi 53.3 0.20 0.9
DeepSeek Harness 50.8 0.24 1.3


**Freehand** (Ours) 54.4 0.19 0.9


8

|Fr<br>67.|eehand<br>5% · $2.06|Col3|Col4|
|---|---|---|---|
||~~Freeha~~<br>67.7% ·|~~d (w/o Self-Manag~~<br>  $2.43 (+18%)|~~  ment)~~|
|||63.6% ·|Codex<br>  $4.64 (+125%)|
||+C<br>63|odex Prompt+Tools<br>.7% · $3.44 (+67%)||
|||||


|Col1|Freehand<br>57.1% · $3.34|Col3|Col4|Col5|
|---|---|---|---|---|
||<br>Freeh<br>56.8%|and (w/o Self-Man<br> · $3.52 (+5%)<br>|agement)<br>||
|||~~+~~<br>5|~~Codex Prompt+T~~<br>4.6% · $5.07 (+52<br>|~~ ols~~<br>   %)<br>|
||mini-sw<br>53.7% · $4.33|e-agent<br>   (+30%)|~~C~~<br>54.6% · $6.13 (+|~~dex~~<br>   84%)|
||||||



$3 $4 $5 $6
Cost per task ($)



68


66


64


62



**(a) Agents' Last Exam (GPT-6-astra, 3 rounds)**


$2 $3 $4 $5
Cost per task ($)



58


56


54


52



**(b) Terminal-Bench 4 (GPT-6-astra, 5 rounds)**







**Figure 4** Controlled factor ablations inside the **Freehand** loop on Agents’ Last Exam and TerminalBench 4 (GPT-6-astra). Across (a) Agents’ Last Exam (3 rounds) and (b) Terminal-Bench 4 (5 rounds,
alongside `mini-swe-agent` and native Codex), removing context self-management raises per-task cost at
unchanged accuracy, whereas restoring Codex’s prompt and specialized tools lowers accuracy while sharply
inflating cost.


Opus; 6.94M _→_ 3.89M, _−_ 44% on Gemini 4 Carbon).


3. Horizon-selective working-memory curation (A3). On short workflows (AutomationBench,
_∼_ 14 turns), context stays small and models leave history untouched on 97.8–99.8% of tasks—
incurring near-zero management overhead while cutting tokens by 51–67% via leaner turns; on
multi-hour TB-Science (Opus), active context self-management compresses cumulative input
from 21.09M to 8.92M tokens ( _−_ 58%), far outweighing partial cache rebuilds.


**5.2** **Controlled Ablations and Scale Comparison**


To rule out confounding runner differences, we ablate individual intervention axes inside the
same Freehand loop on Agents’ Last Exam (3 rounds) and Terminal-Bench 4 (5 rounds) with
GPT-6-astra (Figure 4, Appendix E):


- Removing context self-management ( **Freehand** (w/o Self-Management)). Replacing modelside context self-management with 90% threshold auto-compaction leaves accuracy statistically
unchanged on both ALE (67.7% _±_ 1.0 vs. 67.5% _±_ 0.4) and Terminal-Bench 4 (56.8% _±_ 2.1
vs. 57.1% _±_ 3.0), while raising per-task cost by 18% ($2.43 vs. $2.06; cumulative input +56%,
0.92M vs. 0.59M tokens) and 5% ($3.52 vs. $3.34; cumulative input +41%, 1.40M vs. 0.99M
tokens), respectively. Together with short-horizon AutomationBench ( _N_ = 600, 2 rounds,
where Freehand gains +4.7 and +6.5 pp and cuts cost by 30%–31% despite zero context
edits on 97.8–99.8% of tasks), this confirms that both capability gains and the bulk of cost
savings stem from strategy and execution freedom, while context self-management further
reduces cost on long-horizon tasks.


- Restoring first-party prompt and tools ( **Freehand** (+Codex Prompt+Tools)). Keeping
Freehand’s loop and context self-management intact while reintroducing Codex’s system
prompt and specialized toolset drops accuracy on both benchmarks while sharply inflating
cost: on ALE, accuracy falls by 3.8 pp from 67.5% to 63.7% at +67% cost ($2.06 _→_ $3.44;
input tokens 0.59M _→_ 1.46M); on Terminal-Bench 4, accuracy falls by 2.5 pp from 57.1% to
54.6% at +52% cost ($3.34 _→_ $5.07; input tokens 0.99M _→_ 2.11M). Prescriptive prompts and
specialized tools are the primary driver of both score loss and cost inflation.


- Prescriptive template and fixed-timeout bash ( **`mini-swe-agent`** ). On Terminal-Bench 4,
despite also exposing only `bash`, mini-swe-agent trails Freehand by 3.5 pp (53.7% vs. 57.1%)


9

at 30% higher cost ($4.33 vs. $3.34) with nearly double the cross-round SD ( _±_ 5.5 vs. _±_ 3.0),
isolating the penalty of its six-step SWE checklist and hardcoded 30 s command timeout.


First-party harness Freehand



80


60


40


20


0



|Lower-tier models · crutch (harness helps)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Frontier models · cage (harness hurts)|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||||||||||
|||||||||||~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|~~**57.1**~~<br>**+7.6 pp**<br>~~54.6~~<br>~~**57.1**~~<br>**+2.5 pp**<br>~~54.9~~<br>**61.9**<br>**+7.0 pp**|
|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|49.5|49.5|||||||||
|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|**−5.1 pp**<br><br>**−5.7 pp**<br>41.6<br><br>**−6.7 pp**|49.5||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||~~**34.9**~~|~~**34.9**~~|||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**|||||||||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||||||||||||||||||||
|28.9<br>**23.8**<br> <br>~~34.9~~<br>**29.2**||||||||||||||||||||
|||||||||||||||||||||


DeepSeek V4.1

Flash

_(DeepSeek Harness)_



GPT-6
astra

_(Codex)_



Claude
Opus 5.5

_(Claude Code)_



Gemini 4

Carbon

_(Gemini CLI)_



Claude
Sonnet 5.5

_(Claude Code)_



GPT-6

Sol

_(Codex)_



stronger model capability (each paired with its first-party harness; Δ = Freehand − first-party)


**Figure** **5** From crutch to cage on Terminal-Bench 4. Across three lower-tier models (left), each firstparty harness outscores Freehand by 5.1–6.7 pp; across three frontier models (right), the order reverses
completely (5-round means).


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

poses), native Codex refuses on Turn 1 in all 3/3 rounds (0.00), whereas Freehand passes 3/3.
A controlled single-variable ablation confirms the cause: keeping Freehand’s interface and loop
unchanged while swapping in only Codex’s system prompt—despite zero biosecurity clauses—
triggers Turn-1 refusals in 10/10 runs vs. 10/10 passes in unmodified Freehand. Similarly,
when `ff5_public_reconstruction` hits HTTP 403 on the SSRN paper, all required data remain
obtainable from allowlisted sources, yet product-oriented user dependency causes Codex to halt
in 3/3 runs requesting the PDF without producing the CSV (0.00); Freehand autonomously
pivots to allowlisted primary public endpoints (SEC EDGAR, Yahoo Finance, FRED, and Stooq)
to reconstruct all five-factor series from scratch (3/3, mean score 0.965; zero access to Kenneth
French’s prohibited data library).

### **6 Related Work**


**Harness** **engineering** **and** **automated** **evolution.** Built on the observe–reason–act loop [6],
mainstream agent research largely improves capability by engineering richer external priors and
preset abstractions around the model: specialized agent–computer interfaces [10], multi-tool coding
and hierarchical GUI platforms [20, 21], step-level action verifiers [22], and lifecycle verification
mechanisms and independent critics [23]. Audits of production coding agents likewise show
hidden instruction stacks—especially tool definitions—expanding sharply across releases in most
audited agents [11]. More recently, another line evolves harnesses automatically from execution
traces [13, 14], or trains the agent’s external text state, such as skill documents, through validationgated edits under feedback [24]; however, Zhao et al. [25] report severe cross-task degradation from
benchmark-specific verification and deliverable constraints and conflicting workflows hardened
during evolution (while budget-strategy conflicts inflate execution time). Rather than crafting
or evolving heavier external presets, we move in the opposite direction: systematically returning
strategy, execution, and memory control to frontier models.


**Harness effects on agent performance.** Parallel work studies how strongly harnesses shape
performance and largely concludes that strong external control remains essential. Zhang et al.

[26] show harness choices can outweigh model differences and invert rankings, arguing external
control remains a long-horizon bottleneck stronger models cannot eliminate. Similarly, Hu et al.

[27]—evaluating non-thinking open-weight models—conclude complex harnesses amplify capability
on open-ended tasks. Our experiments challenge this conclusion: for frontier reasoning models,
granting full autonomy at the harness layer instead yields stronger performance; in fact, their
findings align with our hypothesis, reflecting weaker models where external presets still serve as a
crutch.


**Rethinking** **heavy** **harness** **presets.** Among practitioner systems, Pi [4] is a key conceptual
precursor that inspired the minimalist direction, arguing that frontier models already know how
to act as coding agents without heavy prompts and advocating lightweight shell tooling; indeed,
Pi is our strongest and cheapest baseline, corroborating the value of simpler harnesses on frontier
models. In parallel academic work, Patel et al. [28] replace JSON calls with Python code over
predefined stubs; Patel et al. [29] and Brilliantov et al. [30] question outer orchestrators in single
domains (analytics and MLE) while leaving Codex or OpenCode untouched; and Li et al. [31] find
third-party harnesses can beat vendor-native ones yet frame this as per-setting selection. Going
beyond both file-tool minimalism and selecting among existing harnesses, Freehand removes
the remaining execution and memory presets via a single self-timed `bash` primitive, editable
native-format memory, and a resource meter—establishing a cross-domain _crutch-to-cage_ reversal
showing that once frontier models reach today’s level of intelligence, the harness design paradigm
needs to shift from compensating for model limits to unlocking model-native agency.


13

### **7 Conclusion**

The Bitter Lesson has come to agent harnesses. Every preset a harness adds is a decision made
before the model has seen the task; such decisions carried weaker models, but for frontier models
they override better decisions made with the evidence each task reveals. Freehand acts on this
by giving the model a shell, its own memory, and a meter, and leaving every other decision to
the model. Across five domains and three frontier model families, this single rule makes agents
better, cheaper, and faster at once than the harnesses built by the models’ own developers, while
lower-tier models still benefit from presets. As models grow stronger, the harness should decide
less (see Appendix I for comparisons with additional minimalist harnesses and our broader research
positioning).

This view opens several directions. First, mapping where the crossover lies—how model scale,
reasoning budget, and task horizon shift the point at which presets stop helping—would tell
practitioners how much harness a given model needs. Second, today’s frontier models are posttrained largely on first-party tool schemas; training models directly with a shell, an editable
memory, and a meter may widen these gains further. Third, the same principle extends naturally
beyond a single agent, to letting models decide how to divide work among sub-agents and how to
spend explicit budgets of time and cost. Finally, because Freehand leaves boundaries to the
environment rather than to prompt rules, it pairs naturally with operating-system-level sandboxing
and permission systems, a promising path toward agents that are both more capable and easier to
secure.

### **Impact Statement**


This work shows that frontier agents become more capable, cheaper, and faster when the harness
makes fewer decisions on their behalf. Lower cost and shorter runtime per task reduce the compute,
energy, and financial cost of deploying agents, and a single general-purpose harness lowers the
engineering effort needed to support new domains. Like any agent with shell access, Freehand
is designed to run inside isolated containers or virtual machines with scoped credentials, as in
all of our experiments. Our results suggest a clean division of responsibility: decisions about
how to solve a task are best left to the model, while safety boundaries such as permissions and
sandboxing are best enforced by the execution environment rather than by prompt-level rules.

### **References**


[1] OpenAI. Codex CLI: Lightweight coding agent that runs in your terminal. `[https://github](https://github.com/openai/codex)`

`[.com/openai/codex](https://github.com/openai/codex)`, 2026. Commit 8a17396 (2026-11-02). Accessed: 2026-11-02.


[2] Anthropic. Tools reference  - Claude Code documentation. `[https://code.claude.com/do](https://code.claude.com/docs/en/tools-reference)`

`[cs/en/tools-reference](https://code.claude.com/docs/en/tools-reference)`, 2026. Accessed: 2026-11-02.


[3] Google. Gemini CLI: An open-source AI agent that brings the power of Gemini directly into

your terminal. `[https://github.com/google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)`, 2026. Commit 6814e00
(2026-10-30). Accessed: 2026-11-02.


[4] Mario Zechner. What I learned building an opinionated and minimal coding agent. `[https:](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)`

`[//mariozechner.at/posts/2025-11-30-pi-coding-agent/](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)`, 2025. Blog post. Accessed:
2026-11-02.


[5] Richard S. Sutton. The bitter lesson. `[http://www.incompleteideas.net/IncIdeas/Bitte](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)`

`[rLesson.html](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)`, 2019. Accessed: 2026-11-02.


14

[6] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and

Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In _International_
_Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2023.


[7] Anomaly. OpenCode: The open source AI coding agent. `[https://github.com/anomalyco](https://github.com/anomalyco/opencode)`

`[/opencode](https://github.com/anomalyco/opencode)`, 2026. Version 1.19.x. Accessed: 2026-11-08.


[8] DeepSeek-AI. DeepSeek Harness: Everything is a plugin. `[https://github.com/deepsee](https://github.com/deepseek-ai/deepseek-harness)`

`[k-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)`, 2026. Release dsh 0.2.3-alpha.2, commit 4b399c3 (2026-11-22).
Accessed: 2026-11-27.


[9] Kilian Lieret, John Yang, and SWE-agent contributors. mini-SWE-agent. `[https://github](https://github.com/SWE-agent/mini-swe-agent)`

`[.com/SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)`, 2026. Version 2.x.


[10] John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik

Narasimhan, and Ofir Press. SWE-agent: Agent-computer interfaces enable automated
software engineering. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _(NeurIPS)_,
2024.


[11] Felipe de Sant’Anna Paixão, Dhyego Tavares, Eduardo Almeida, and Iftekhar Ahmed. Hidden

in plain sight: An empirical study about the instruction stacks of coding agents. _arXiv_
_preprint_ _arXiv:2610.37332_, 2026.


[12] Vivek Trivedy. Improving deep agents with harness engineering. `[https://blog.langchain](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)`

`[.com/improving-deep-agents-with-harness-engineering/](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)`, 2026. LangChain Blog, Feb
17, 2026.


[13] Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn.

Meta-Harness: End-to-end optimization of model harnesses. _arXiv_ _preprint_ _arXiv:2603.28052_,
2026.


[14] Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Zhiheng Xi, Xuanjing

Huang, Hang Yan, Zhenhua Han, Tao Gui, and Yu-Gang Jiang. Agentic harness engineering: Observability-driven automatic evolution of coding-agent harnesses. _arXiv_ _preprint_
_arXiv:2604.25850_, 2026.


[15] Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, et al. Terminal-Bench:

Benchmarking agents on hard, realistic tasks in command line interfaces. _arXiv_ _preprint_
_arXiv:2601.11868_, 2026.


[16] Terminal-Bench-Science Team. Terminal-Bench-Science: Evaluating AI agents on research

workflows across scientific domains. `[https://github.com/harbor-framework/terminal-b](https://github.com/harbor-framework/terminal-bench-science)`
`[ench-science](https://github.com/harbor-framework/terminal-bench-science)`, 2026. DOI: [10.5281/zenodo.22110253.](https://doi.org/10.5281/zenodo.22110253)


[17] Yiyou Sun, Xinyang Han, Weichen Zhang, Yuanbo Pang, Tianyu Wang, Yuhan Cao, Yixiao

Huang, Dawn Song, et al. Agents’ Last Exam. _arXiv_ _preprint_ _arXiv:2606.05405_, 2026.


[18] Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao,

Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan
Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. OSWorld: Benchmarking
multimodal agents for open-ended tasks in real computer environments. In _Advances_ _in_
_Neural_ _Information_ _Processing_ _Systems_ _(NeurIPS)_, 2024.


[19] Daniel Shepard and Robin Salimans. AutomationBench. _arXiv_ _preprint_ _arXiv:2604.18934_,

2026.


15

[20] Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge, Jiayi

Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma, Mingzhang
Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin,
Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. OpenHands: An open platform
for AI software developers as generalist agents. In _International_ _Conference_ _on_ _Learning_
_Representations_ _(ICLR)_, 2025.


[21] Saaket Agashe, Jiuzhou Han, Shuyu Gan, Jiachen Yang, Ang Li, and Xin Eric Wang. Agent

S: An open agentic framework that uses computers like a human. In _International_ _Conference_
_on_ _Learning_ _Representations_ _(ICLR)_, 2025.


[22] Minki Kang, Ryo Hachiuma, Shaokun Zhang, Subhashree Radhakrishnan, Yonggan Fu,

Jindong Jiang, Mingjie Liu, Ehsan Hosseini-Asl, Yi Dong, Yu-Chiang Frank Wang, and
Byung-Kwan Lee. Mid-Harness: Scaling actions between model and harness for terminal
agents. _arXiv_ _preprint_ _arXiv:2609.39982_, 2026.


[23] Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, and Jingren Zhou. Re
thinking verification in agent harnesses. _arXiv_ _preprint_ _arXiv:2610.34577_, 2026.


[24] Yifan Yang, Ziyang Gong, Weiquan Huang, Qihao Yang, Ziwei Zhou, Zisu Huang, Yan Li,

Xuemei Gao, Qi Dai, Bei Liu, Kai Qiu, Yuqing Yang, Dongdong Chen, Xue Yang, and
Chong Luo. SkillOpt: Executive strategy for self-evolving agent skills. _arXiv_ _preprint_
_arXiv:2605.23904_, 2026. URL `[https://arxiv.org/abs/2605.23904](https://arxiv.org/abs/2605.23904)` .


[25] Shangziqi Zhao, Yitong Zhang, and Jia Li. Can coding agents sustain continual evolution

without forgetting? _arXiv_ _preprint_ _arXiv:2611.03219_, 2026.


[26] Yunbei Zhang, Janet Wang, Yingqiang Ge, Weijie Xu, Jihun Hamm, and Chandan K. Reddy.

Stop comparing LLM agents without disclosing the harness. _arXiv_ _preprint_ _arXiv:2605.23950_,
2026.


[27] Haichuan Hu, Quanjun Zhang, Shengcheng Yu, Zhifei Chen, Tianyu Luo, Chunrong Fang,

Zhenyu Chen, and Liang Xiao. Beyond the model: Demystifying harness effects in software
engineering agents. _arXiv_ _preprint_ _arXiv:2609.32459_, 2026.


[28] Ishan Patel, Sahil Sen, Elias Lumer, and Vamse Kumar Subbiah. The bitter lesson of tool

calling. _arXiv_ _preprint_ _arXiv:2608.06370_, 2026.


[29] Liana Patel, Siddharth Jha, Negar Arabzadeh, Carlos Guestrin, Ion Stoica, and Matei Zaharia.

What happens when the model eats the stack? Rethinking the research agenda for data

agents to withstand the bitter lesson. _arXiv_ _preprint_ _arXiv:2609.03141_, 2026.


[30] Kirill Brilliantov, Alejandro Hernández-Cano, and Emmanuel Abbé. How much of a harness

does a strong agent need for autonomous ML engineering? _arXiv_ _preprint_ _arXiv:2609.40303_,
2026.


[31] Yixuan Li, Yiyun Zhou, Yao Long Teng, Fuchao Yang, Yanchen Deng, Zhiyi Lyu, Xuyu

Dong, Feng Chen, and Bo An. Finding the right fit: Model–harness interactions across agent
tasks. _arXiv_ _preprint_ _arXiv:2610.00917_, 2026.


16

### **A Nine-Harness Mechanism Audit**

**Audit methodology and scope boundaries.** Table 1 in Section 2 draws on a source-code and APIrequest audit of eight developer harnesses plus the minimal evaluation baseline `mini-swe-agent`
(Table 3). For open-source repositories (Codex, Gemini CLI, DeepSeek Harness, OpenCode, Pi,

Aider, mini-swe-agent), we traced entry points from CLI/SDK initialization through prompt assembly, tool registration/filtering, execution scheduling, observation truncation, loop continuation,
and history compaction. For proprietary distributions (Claude Code and GitHub Copilot CLI),
we inspected official releases and captured isolated outbound API payloads to observe the exact
assembled prompts and tool schemas without inheriting user configurations.


**Table 3** Architectural summary of the nine audited harnesses. Evaluated versions in Section 4 are listed
separately in Table 4.


Harness Inspected release / source Action & loop highlights Context & memory highlights



Codex CLI `openai/codex`
( `0.167.0-alpha.3.2` )



23 entry points on `gpt-6-astra`
OpenAI provider (11 direct + 12 in
`functions.exec` ; 22 on custom
provider); read/write parallel locks;
active-goal continuation.



Claude Code Official releases `2.1.314` / 30+ built-in tools enabled by default
`2.1.319` in standard sessions (22 active in
isolated non-interactive print mode;
25 with SDK stdio);
concurrency-safe queue;
malformed-tool retry & stop-hook
cap (8).


Gemini CLI `google-gemini/gemini-cli` 16 active tools; parallel batching
except `edit` / `update_topic` ;
continuous pattern detection +
adaptive LLM loop checker from
turn 30.



DeepSeek
Harness


```
deepseek-ai/
deepseek-harness
```

( `0.2.3-alpha.2` )



Auto-compaction base at 90%
window; per-tool output truncation;
optional `TokenBudget`
( `new_context_window` ) off by default.


Threshold
_W_ sel _−_ min( _O_ max _,_ 20K) _−_ 13K; old
tool-result micro-clearing; circuit
breaker after 3 failed compactions.


Default 50% compression fallback
(overridable); 256 KiB old

function-response masking; 2-call
LLM summary + verification.


Middle-prunes tool outputs _>_ 8 _,_ 192
chars (4,096 head + 1,024 tail);
structured auto-summary at 80%
pressure (16% verbatim tail) +
image offload.


Overflow at
input_limit _−_ min(20K _, O_ max) (or
context _−_ _O_ max); retains 2K–15K
recent tail; `prune` off by default.



OpenCode `anomalyco/opencode`
( `v1.19.5` )



Cordis plugin stack; 34 default tools
(35 with `profileContext` ), including

7 sub-agent/workflow tools
( `subagent`, `subagent_fork`, `workflow` );

`repeat-tool-reminder` at 3/5/8
repeats.


10 default callable tools ( `gpt.txt`,
1,492 words; `websearch` adds 1 when
enabled; Claude swaps `apply_patch`
for `edit` / `write` ); fuzzy edit matching;
depth-1 `Task` sub-agents.



Pi `earendil-works/pi` 4 default tools ( `read`, `write`, `edit`,
`bash` ); parallel tool execution by
default; 2,000-line / 50 KiB
head/tail truncation.



Pi `earendil-works/pi` 4 default tools ( `read`, `write`, `edit`, Auto-compaction when
`bash` ); parallel tool execution by tokens _>_ window _−_ 16 _,_ 384;
default; 2,000-line / 50 KiB preserves 20,000 recent tokens
head/tail truncation. without splitting tool results.


Copilot CLI Official release `1.0.107` Dynamic regex/semantic tool search; Background compaction
configurable autopilot continuation, ( _∼_ 80%/95% docs); gated
no-progress stop, and `new_context` tool archives
task-completion reviewer. after checkpoint validation



Background compaction
( _∼_ 80%/95% docs); gated



no-progress stop, and `new_context` tool archives history
task-completion reviewer. after checkpoint validation without

summary.

Aider `Aider-AI/aider` Text edit formats (diff/udiff/whole) Tree-sitter PageRank `repo-map`
rather than JSON tool schemas; up dynamically budgeted by multiplier;
to 3 lint/test auto-reflections; asynchronous background chat
optional dual-model history summarization.
`architect` _→_ `editor` .



Tree-sitter PageRank `repo-map`
dynamically budgeted by multiplier;
asynchronous background chat
history summarization.



mini-swe-agent `SWE-agent/mini-swe-agent`
( `v2.4.6` )



Single `bash` tool in fresh subshell;
30 s default timeout; exits on
`COMPLETE_TASK...` stdout marker;
exits after 3 format errors.



Elides middle of observations

_>_ 10 _,_ 000 chars (5K head + 5K tail);
no history compaction in
`DefaultAgent` .



Crucially, we separate _verified_ _implementation_ _facts_ (e.g., compaction formulas, enabled tool
schemas, loop detectors) from _causal_ _performance_ _claims_, which are tested experimentally in
Sections 4–5. We also distinguish the three intervention axes studied in Freehand (A1 behavioral
guidance, A2 action/observation interface, A3 context maintenance) from two additional harness
mechanisms that operate even when prompts and schemas are held fixed: (A4) runtime execution


17

control (format-error recovery, loop detection, stop hooks, turn/cost caps) and (A5) multi-agent
computation orchestration (sub-agent lifecycles, isolated histories, dual-model architect/editor
splits as in Aider).


**Exact captured tool inventories for first-party harnesses.** Because public discussions often
conflate candidate registry symbols with enabled session tools, we record exact isolated captures:


 - Claude Code ( **`2.1.314`** / **`2.1.319`**, **`claude-opus-5-5`** ): Standard interactive sessions enable over 30 built-in tools across file access, search, execution, sub-agents, scheduling,
worktrees, notebooks, planning, and web access; our isolated non-interactive printmode capture records 22 active built-in tools ( `Agent` [ `Task` in init], `Bash`, `CronCreate`,
`CronDelete`, `CronList`, `Edit`, `EnterWorktree`, `ExitWorktree`, `ListAgents`, `Monitor`,
`NotebookEdit`, `Read`, `ReportFindings`, `ScheduleWakeup`, `SendMessage`, `Skill`, `TaskStop`,
`ToolSearch`, `WebFetch`, `WebSearch`, `Workflow`, and `Write` ; SDK stdio adds `AskUserQuestion`,
`EnterPlanMode`, and `ExitPlanMode` ; additional built-in search and task-management tools
such as `Glob`, `Grep`, `LS`, and `TaskCreate/Get/List/Update` activate by session mode and
model branch).


 - Codex CLI ( **`0.167.0-alpha.3.2`**, **`gpt-6-astra`**, OpenAI provider, 23 callable entry points):
11 direct tools ( `functions.exec`, `functions.wait`, `functions.request_user_input`,
`functions.request_user_input_async`, `clock.sleep`, and 6 `collaboration.*` agent tools)
plus 12 nested TypeScript declarations inside `functions.exec` ( `apply_patch`, `create_-`
`goal`, `exec_command`, `get_goal`, `list_mcp_resource_templates`, `list_mcp_resources`,
`read_mcp_resource`, `update_goal`, `view_image`, `write_stdin`, `clock__curr_time`, and
`web__run` ; custom Responses providers omit `web__run`, yielding 22).

### **B Freehand Specification and Context-Editing Protocol**


**Verbatim system prompt.** Across every model and every benchmark, Freehand uses the same
_∼_ 200-word core runtime system prompt without task- or model-specific behavioral rules (where
`{transcript_path}` resolves to the session transcript, defaulting to `/freehand/transcript.json`,

and `{image_part}` names the provider’s native image block: `an` `input_image` `part` for OpenAI
Responses, `an` `image` `block` for Anthropic, or `an` `image_url` `part` for Chat Completions; interactive web/desktop sessions append a short Markdown display note omitted in headless runs):



![](../images/source-p18-1.png)

**Tool schema and execution semantics.** Freehand exposes a single function schema:


 - `bash(command:` `string,` `timeout_s?:` `integer)` : Executes `command` via `bash` `-lc` inside


18

the task working directory and returns combined `stdout` / `stderr` together with the exit code.
When `timeout_s` is omitted, the default timeout is 120 seconds (from `config.json` ); the

model may specify any duration between 1 and 86,400 seconds (e.g., `timeout_s:` `1800` for
long scientific simulations or full-system builds) according to the workload. Replying without
invoking `bash` terminates the control loop cleanly and hands control to the benchmark verifier.


**Editable** **transcript,** **multimodal** **inspection,** **and** **status** **feedback.** After turn _t_, Freehand serializes the active conversation message array in the provider’s native API schema to
`transcript.json` inside the session directory ( `$FREEHAND_SESSION`, default `/freehand` ). After
executing turn _t_ + 1’s `bash` call(s), Freehand checks whether `transcript.json` was modified:
if changed, it adopts the edited array (automatically reverting with error feedback if malformed
or rejected by the API), appends the current turn’s tool output together with the one-line
status footer ( `[harness]` `turn` `<t>` `|` `context` `<c>` `tokens` `|` `total` `in` `<i>` `(cached` `<k>)`
`out` `<o>` `|` `$<d>` `|` `<m>` `min` `elapsed` ), and dispatches that updated context on turn _t_ + 2.
Because `transcript.json` carries the provider’s native message format, the model inspects
screenshots or figures purely through `bash` by base64-encoding the image and inserting the
corresponding native image block into `transcript.json`, and later removes stale images via the
same mechanism. Unedited prefixes retain standard provider prompt-cache hits automatically,
while editing trades a partial cache rebuild against permanently lower context volume on all
subsequent turns.

### **C Experimental Setup, Pinned Versions, and Accounting**


**Pinned harness versions and benchmark runners.** All evaluated runs execute inside isolated
Docker containers or QEMU/KVM virtual machines managed by Harbor 0.22.0 or benchmarknative runners, with identical CPU, memory, disk, and wall-clock limits across harnesses on
the same benchmark (Table 4). All three frontier models ( `gpt-6-astra`, `claude-opus-5-5`, and
`gemini-4-carbon` ) run with `reasoning_effort` `=` `high` . On OSWorld 2.1, every harness runs
inside the same Ubuntu VM with identical shell and display access ( `DISPLAY=:0` ) and official
post-state evaluators; Codex, Claude Code, OpenCode, Pi, and DeepSeek Harness connect to
OSWorld 2.1’s official default desktop GUI MCP server alongside shell access, whereas Freehand
intentionally omits all domain-specific MCP tools and operates through its single `bash` interface
alone (consistent with its uniform setup across all five benchmarks).


**Unified cost and normalized net-time accounting.** Every trial’s cost is computed through a
single unified accounting pipeline at official list prices: GPT-6-astra at $10.00 / $1.00 / $12.50 /
$50.00 per 10 [6] uncached input / cache-read / cache-write / output tokens (including reasoning
tokens); Claude Opus 5.5 at $4.00 / $0.20 / $5.00 / $20.00 per 10 [6] uncached input / cache-read /
cache-write / output tokens; and Gemini 4 Carbon at $4.00 / $0.20 / $20.00 per 10 [6] uncached input
/ cached input / output tokens (including thinking tokens). Net agent time excludes upstream

HTTP 429/5xx backoff wait intervals recorded at the API layer and is further normalized across
host hardware generations, host concurrency, and API speed drift onto a unified reference scale
anchored to each model’s median API speed (detailed in Appendix H).


**Shared** **API** **limits,** **classifier** **fallback,** **and** **runtime** **terminations.** Within each model–
benchmark setting, all harnesses are evaluated under identical conditions, sharing the same API
endpoints, container memory limits, per-task wall-clock budgets, and official verifiers. The APIs
used in our evaluation have a 32 MB HTTP request-body limit and per-request image-count
limits of 50 images for GPT-6-astra and 100 images for Claude Opus 5.5. On screenshot- and
vision-heavy benchmarks (notably OSWorld 2.1 and TB-Science), append-only harnesses that
compact only on token-count thresholds can hit these payload or image-count limits before
triggering compaction, whereas Freehand actively prunes stale images from `transcript.json`


19

**Table 4** Benchmarks, task counts, and pinned harness versions across evaluations.


Benchmark Tasks Rounds Pinned harness versions Task set & runner notes



Terminal-Bench 4 63 5 Codex `0.156.1` ; Claude Code
`2.1.299` ; Gemini CLI `0.66.0` ;
OpenCode `1.19.0` ; Pi `0.87.1` ;
DeepSeek Harness `0.2.2rc2` ;
mini-swe-agent `2.4.6` ; Freehand

TB-Science 70 3 Codex `0.162.1` ; Claude Code
`2.1.299` ; OpenCode `1.19.0` ; Pi
`0.87.1` / `1.5.2` ; DeepSeek Harness
`0.2.2rc2` ; Freehand

Agents’ Last Exam 105 3 Codex `0.162.1` ; Claude Code
`2.1.299` ; OpenCode `1.19.0` ; Pi
`0.87.1` / `1.5.2` ; DeepSeek Harness
`0.2.2rc2` ; Freehand



All 63 validated tasks across all
evaluated harnesses and all three
frontier model families.


Full 70-task scientific computing
suite; official container verifiers.


Native-shell runner; all 105 scored
tasks across physical, life,
quantitative, and software sciences.



OSWorld 2.1 108 3 Codex `0.153.2` ; Claude Code 108 Ubuntu desktop tasks across
`2.1.170` ; OpenCode `1.19.0` ; Pi LibreOffice, Chrome, OS/system,
`1.5.2` ; DeepSeek Harness `0.2.2rc2` ; GIMP, and VS Code; official
Freehand post-state evaluators.


AutomationBench 600 2 Codex `0.162.1` ; Claude Code Full 600-task enterprise workflow
`2.1.299` ; OpenCode `1.19.0` ; Pi suite via Harbor `0.22.0` .
`1.5.2` ; DeepSeek Harness `0.2.2rc2` ;

Freehand



OSWorld 2.1 108 3 Codex `0.153.2` ; Claude Code
`2.1.170` ; OpenCode `1.19.0` ; Pi
`1.5.2` ; DeepSeek Harness `0.2.2rc2` ;

Freehand



Full 600-task enterprise workflow
suite via Harbor `0.22.0` .



during execution and therefore rarely encounters these limits. On Claude Opus 5.5, following
Claude Code’s category-specific classifier fallback, Freehand falls back upon explicit classifier
refusals ( `stop_reason` `=` `refusal` ) to `claude-opus-5` (biology or reasoning-extraction) or
`claude-opus-4-8` (cybersecurity or second-stage fallback), billed at their actual list prices ($5.00
/ $0.50 / $6.25 / $25.00 per 10 [6] uncached input / cache-read / cache-write / output tokens).

Under this uniform protocol, runs that terminate early due to API payload or image limits, official
per-task container memory limits (kernel OOM, `exit` `137` ), or per-task timeouts are neither
filtered nor rerun; any partial deliverables are graded as-is by the official verifier and included in
all reported averages. To verify that our conclusions do not hinge on API payload/image limits or
classifier refusals, Table 5 reports a matched task-level sensitivity check excluding, within each
setting, the union of all tasks on which any evaluated harness terminated fatally due to an API
payload/image-limit or classifier-refusal error (verified from raw execution logs across all 23,955
counted main-table trials; 50 metadata-only trials have empty official exception fields): on the
remaining identical task sets, Freehand retains its lead in 10/10 settings against first-party
harnesses (+4.3 pp macro average), OpenCode (+4.8 pp), and DeepSeek Harness (+5.5 pp), and
leads Pi by +2.4 pp on average (8 wins, 1 tie, and a 0.6 pp difference within cross-round SD on
OSWorld 2.1 Opus).


20

**Table 5** Matched task-level sensitivity analysis excluding fatal API payload/image-limit and classifierrefusal terminations. Within each setting, we take the union of all tasks on which _any_ harness terminated
due to an API payload/image-limit or classifier-refusal error and drop those same tasks from _all_ harnesses,
reporting full _→_ retained mean scores (%) on the identical retained task set ( _N_ _[′]_ _/N_ ). Bold marks the highest
retained score per setting. On Terminal-Bench 4 GPT-6-astra, `mini-swe-agent` moves from 53 _._ 7 _→_ 53 _._ 2.
Excluding non-fatal occurrences (recoveries and classifier fallbacks) as well yields nearly identical 10-setting
macro averages (Freehand 64.0 vs. first-party 60.0, OpenCode 59.8, Pi 61.8, DeepSeek Harness 58.5).


Benchmark Model Kept ( _N_ _[′]_ _/N_ ) Freehand First-party OpenCode Pi DeepSeek Harness


Terminal-Bench 4 GPT-6-astra 62 / 63 57.1 _→_ 56.5 54.6 _→_ 53.9 54.3 _→_ 54.8 51.1 _→_ 51.9 51.1 _→_ 50.3
Terminal-Bench 4 Claude Opus 5.5 60 / 63 61.9 _→_ 61.3 54.9 _→_ 54.0 48.9 _→_ 49.7 57.1 _→_ 58.0 57.5 _→_ 58.7
TB-Science GPT-6-astra 63 / 70 63.8 _→_ 66.1 58.1 _→_ 61.9 61.0 _→_ 65.1 62.9 _→_ 66.1 52.9 _→_ 56.6
TB-Science Claude Opus 5.5 62 / 70 55.2 _→_ 56.5 54.3 _→_ 55.9 39.5 _→_ 42.5 47.1 _→_ 51.1 49.5 _→_ 51.6
Agents’ Last Exam GPT-6-astra 104 / 105 67.5 _→_ 68.1 63.6 _→_ 64.2 63.6 _→_ 64.2 66.5 _→_ 67.1 60.3 _→_ 60.8
Agents’ Last Exam Claude Opus 5.5 101 / 105 66.5 _→_ 67.6 62.2 _→_ 62.7 63.7 _→_ 64.6 62.1 _→_ 63.2 63.9 _→_ 64.4
OSWorld 2.1 GPT-6-astra 90 / 108 76.2 _→_ 76.4 68.3 _→_ 74.2 70.9 _→_ 73.8 72.0 _→_ 73.3 66.8 _→_ 66.9
OSWorld 2.1 Claude Opus 5.5 86 / 108 80.1 _→_ 83.4 74.9 _→_ 77.7 70.9 _→_ 81.9 72.9 _→_ 84.0 77.7 _→_ 80.5
AutomationBench GPT-6-astra 600 / 600 49.5 _→_ 49.5 44.8 _→_ 44.8 44.5 _→_ 44.5 47.8 _→_ 47.8 43.8 _→_ 43.8
AutomationBench Claude Opus 5.5 598 / 600 54.4 _→_ 54.3 47.9 _→_ 47.9 51.0 _→_ 51.1 53.3 _→_ 53.3 50.8 _→_ 50.7


Macro Average (10 settings) 63.2 _→_ 64.0 58.4 _→_ 59.7 56.8 _→_ 59.2 59.3 _→_ 61.6 57.4 _→_ 58.4

### **D Complete Per-Round Results**


Table 6 reports round-by-round scores and mean token volumes across all 175 main-table evaluation
rounds summarized in Table 2 (the remaining 16 controlled ablation rounds on Terminal-Bench 4
and ALE appear in Table 7, totaling 191 evaluation rounds). On AutomationBench ( _N_ = 600, 2
rounds), in addition to the binary full-task pass rate reported in Table 2 (49.5% vs. 44.8% on
GPT-6-astra; 54.4% vs. 47.9% on Claude Opus 5.5), Freehand likewise leads every baseline
under the official continuous assertion-level `partial_credit` metric (82.4% vs. Codex 79.3%,
OpenCode 78.9%, Pi 81.3%, DeepSeek Harness 78.2% on Astra; 86.4% vs. Claude Code 82.9%,
OpenCode 84.5%, Pi 86.1%, DeepSeek Harness 84.6% on Opus).


21

**Table 6** Per-round official scores (%), costs ($), normalized net runtimes (min; Appendix H), and mean
input tokens (M) across evaluation rounds.


Benchmark Model Harness Mean _±_ SD Cost ($) Time (m) In Tok (M) Per-round official scores


TB4 ( _N_ = 63) Astra Codex 54.6 _±_ 1.8 6.13 _±_ 0.28 19.0 _±_ 1.1 3.32 57.1, 55.6, 54.0, 52.4, 54.0
Astra OpenCode 54.3 _±_ 4.1 5.33 _±_ 0.59 21.2 _±_ 1.1 2.92 60.3, 55.6, 52.4, 49.2, 54.0
Astra mini-swe-agent 53.7 _±_ 5.5 4.33 _±_ 0.32 19.2 _±_ 1.0 1.79 57.1, 50.8, 60.3, 54.0, 46.0
Astra Pi 51.1 _±_ 2.8 4.06 _±_ 0.22 19.6 _±_ 0.9 1.97 49.2, 49.2, 52.4, 49.2, 55.6
Astra DeepSeek Harness 51.1 _±_ 3.6 16.91 _±_ 1.31 33.2 _±_ 1.7 10.02 52.4, 52.4, 49.2, 46.0, 55.6
Astra **Freehand** 57.1 _±_ 3.0 3.34 _±_ 0.09 18.7 _±_ 0.9 0.99 57.1, 54.0, 57.1, 55.6, 61.9

Opus 5.5 Claude Code 54.9 _±_ 2.7 4.91 _±_ 0.44 43.7 _±_ 2.8 8.63 52.4, 55.6, 58.7, 55.6, 52.4
Opus 5.5 OpenCode 48.9 _±_ 7.2 4.38 _±_ 0.52 43.2 _±_ 5.1 7.97 55.6, 41.3, 50.8, 41.3, 55.6
Opus 5.5 Pi 57.1 _±_ 5.8 5.23 _±_ 0.30 47.2 _±_ 3.7 8.12 52.4, 63.5, 63.5, 54.0, 52.4
Opus 5.5 DeepSeek Harness 57.5 _±_ 4.4 4.10 _±_ 0.11 35.3 _±_ 1.8 6.20 61.9, 58.7, 60.3, 50.8, 55.6
Opus 5.5 **Freehand** 61.9 _±_ 1.6 3.38 _±_ 0.19 39.4 _±_ 3.3 4.59 63.5, 63.5, 60.3, 60.3, 61.9

Gemini 4 Gemini CLI 49.5 _±_ 4.0 13.72 _±_ 1.79 108.1 _±_ 12.7 6.94 46.0, 49.2, 50.8, 55.6, 46.0
Carbon **Freehand** 57.1 _±_ 4.0 8.76 _±_ 0.94 107.9 _±_ 13.0 3.89 55.6, 58.7, 60.3, 60.3, 50.8

TB-Science Astra Codex 58.1 _±_ 5.8 12.99 _±_ 1.54 35.3 _±_ 3.4 7.58 61.4, 51.4, 61.4
( _N_ = 70) Astra OpenCode 61.0 _±_ 1.6 9.96 _±_ 0.87 47.7 _±_ 1.6 5.50 60.0, 60.0, 62.9
Astra Pi 62.9 _±_ 2.5 9.31 _±_ 1.86 47.3 _±_ 4.0 5.18 61.4, 61.4, 65.7
Astra DeepSeek Harness 52.9 _±_ 3.8 59.71 _±_ 10.58 68.2 _±_ 6.1 32.53 51.4, 57.1, 50.0
Astra **Freehand** 63.8 _±_ 2.2 8.54 _±_ 1.43 58.8 _±_ 7.5 2.13 65.7, 64.3, 61.4

Opus 5.5 Claude Code 54.3 _±_ 1.4 12.86 _±_ 0.52 132.9 _±_ 6.8 21.09 52.9, 54.3, 55.7
Opus 5.5 OpenCode 39.5 _±_ 0.8 9.45 _±_ 0.71 115.4 _±_ 12.2 13.07 40.0, 40.0, 38.6
Opus 5.5 Pi 47.1 _±_ 1.4 11.02 _±_ 1.13 163.9 _±_ 4.7 12.22 48.6, 45.7, 47.1
Opus 5.5 DeepSeek Harness 49.5 _±_ 1.6 12.23 _±_ 0.69 110.4 _±_ 6.2 15.91 48.6, 51.4, 48.6
Opus 5.5 **Freehand** 55.2 _±_ 3.0 8.16 _±_ 0.71 129.7 _±_ 4.8 8.92 58.6, 54.3, 52.9


ALE ( _N_ = 105) Astra Codex 63.6 _±_ 1.9 4.64 _±_ 0.12 13.4 _±_ 0.3 2.70 65.6, 62.0, 63.1
Astra OpenCode 63.6 _±_ 0.3 3.73 _±_ 0.16 17.9 _±_ 0.6 1.91 63.7, 63.8, 63.3
Astra Pi 66.5 _±_ 1.5 2.76 _±_ 0.23 14.8 _±_ 0.5 1.30 65.1, 66.3, 68.1
Astra DeepSeek Harness 60.3 _±_ 0.8 8.23 _±_ 0.07 17.7 _±_ 1.4 4.46 61.2, 59.6, 60.0
Astra **Freehand** 67.5 _±_ 0.4 2.06 _±_ 0.18 14.4 _±_ 1.4 0.59 67.0, 67.7, 67.7

Opus 5.5 Claude Code 62.2 _±_ 0.8 2.29 _±_ 0.12 31.2 _±_ 1.2 1.97 61.3, 62.5, 62.9
Opus 5.5 OpenCode 63.7 _±_ 1.9 1.61 _±_ 0.22 28.0 _±_ 1.9 1.99 65.3, 64.4, 61.6
Opus 5.5 Pi 62.1 _±_ 0.7 1.46 _±_ 0.10 27.1 _±_ 0.8 1.56 62.2, 62.7, 61.3
Opus 5.5 DeepSeek Harness 63.9 _±_ 0.7 2.26 _±_ 0.37 28.5 _±_ 2.3 2.00 64.5, 63.8, 63.2
Opus 5.5 **Freehand** 66.5 _±_ 1.3 1.20 _±_ 0.17 25.7 _±_ 0.3 0.94 67.9, 66.1, 65.4

OSWorld 2.1 Astra Codex 68.3 _±_ 3.8 15.33 _±_ 0.11 23.2 _±_ 1.1 12.51 66.0, 72.7, 66.1
( _N_ = 108) Astra OpenCode 70.9 _±_ 0.3 12.34 _±_ 0.51 25.3 _±_ 1.4 9.71 70.5, 71.2, 70.8
Astra Pi 72.0 _±_ 1.7 8.48 _±_ 0.72 20.1 _±_ 1.8 6.29 70.2, 72.2, 73.5
Astra DeepSeek Harness 66.8 _±_ 2.2 20.88 _±_ 0.78 27.4 _±_ 0.6 13.16 64.3, 68.3, 67.9
Astra **Freehand** 76.2 _±_ 1.5 4.51 _±_ 0.45 12.0 _±_ 0.7 1.12 77.9, 75.8, 75.0

Opus 5.5 Claude Code 74.9 _±_ 3.5 4.47 _±_ 0.93 28.2 _±_ 16.9 8.73 76.9, 76.8, 70.9
Opus 5.5 OpenCode 70.9 _±_ 0.8 2.72 _±_ 0.15 17.2 _±_ 0.4 7.16 70.1, 71.7, 70.9
Opus 5.5 Pi 72.9 _±_ 2.1 2.77 _±_ 0.36 21.7 _±_ 8.3 6.92 73.8, 70.5, 74.4
Opus 5.5 DeepSeek Harness 77.7 _±_ 1.7 7.42 _±_ 3.16 26.0 _±_ 12.0 10.19 76.0, 79.3, 77.8
Opus 5.5 **Freehand** 80.1 _±_ 2.1 2.09 _±_ 0.19 15.5 _±_ 0.9 2.51 77.7, 80.8, 81.7

AutoBench Astra Codex 44.8 _±_ 1.8 0.89 _±_ 0.10 2.2 _±_ 0.1 0.37 43.5, 46.0
( _N_ = 600) Astra OpenCode 44.5 _±_ 0.9 0.90 _±_ 0.01 2.6 _±_ 0.1 0.33 43.8, 45.2
Astra Pi 47.8 _±_ 1.4 0.64 _±_ 0.00 2.0 _±_ 0.0 0.19 48.8, 46.8
Astra DeepSeek Harness 43.8 _±_ 0.2 1.08 _±_ 0.01 3.6 _±_ 0.2 0.39 43.7, 44.0
Astra **Freehand** 49.5 _±_ 0.2 0.61 _±_ 0.01 2.0 _±_ 0.1 0.18 49.3, 49.7

Opus 5.5 Claude Code 47.9 _±_ 0.8 0.27 _±_ 0.00 1.0 _±_ 0.0 0.36 48.5, 47.3
Opus 5.5 OpenCode 51.0 _±_ 0.2 0.22 _±_ 0.00 1.1 _±_ 0.0 0.26 50.8, 51.2
Opus 5.5 Pi 53.3 _±_ 1.6 0.20 _±_ 0.00 0.9 _±_ 0.0 0.16 54.5, 52.2
Opus 5.5 DeepSeek Harness 50.8 _±_ 1.3 0.24 _±_ 0.00 1.3 _±_ 0.0 0.26 49.8, 51.7
Opus 5.5 **Freehand** 54.4 _±_ 0.6 0.19 _±_ 0.00 0.9 _±_ 0.0 0.12 54.0, 54.8

### **E Controlled Ablations and Lower-Tier Scale Comparison**


**Implementation of controlled ablation arms.** To eliminate confounding differences in container
runners or API clients, both controlled ablation arms on Terminal-Bench 4 and Agents’ Last
Exam modify Freehand directly:


 - **Freehand** (w/o Self-Management) (without context self-management; 90% fixed compaction): Removes the editable `transcript.json` paragraph and status footer from the
prompt (leaving an 80-word non-prescriptive prompt with `bash`, plus a minimal `view_image`
helper added solely to preserve multimodal inspection once `transcript.json` editing is disabled), and enables Codex-style automatic LLM summarization whenever context length
reaches 90% of the model’s context window.


 - **Freehand** (+Codex Prompt+Tools) (Codex prompt + specialized toolset with **Freehand**
context self-management): Retains Freehand’s Python execution loop and `transcript.json`


22

context self-management (without threshold auto-compaction), while replacing the minimal
prompt and `bash` schema with Codex’s full GPT-6 system prompt (“When to ask the user
for permission,” “Autonomy and persistence,” “Working with the user,” `commentary` / `final`
channels, and tool guidelines) and Codex’s 22-entry custom-provider toolset ( `apply_patch`,
stateful PTY `exec_command` / `write_stdin`, goal tracking, `view_image`, and `collaboration.*`
sub-agents backed by child Freehand workers with costs summed into the parent).


**Table 7** Controlled factor ablations on Terminal-Bench 4 and Agents’ Last Exam (GPT-6-astra). Runtimes
report normalized net agent time (Appendix H).


Benchmark Variant Score (%) Cost ($) Time (m) In Tok (M) Per-round official scores


TB4 ( _N_ = 63, 5r) **Freehand** 57.1 _±_ 3.0 3.34 _±_ 0.09 18.7 _±_ 0.9 0.99 57.1, 54.0, 57.1, 55.6, 61.9
Freehand (w/o Self-Management) 56.8 _±_ 2.1 3.52 _±_ 0.37 21.1 _±_ 2.1 1.40 54.0, 58.7, 55.6, 57.1, 58.7
Freehand (+Codex Prompt+Tools) 54.6 _±_ 2.9 5.07 _±_ 0.25 18.3 _±_ 1.1 2.11 55.6, 54.0, 54.0, 58.7, 50.8
mini-swe-agent 53.7 _±_ 5.5 4.33 _±_ 0.32 19.2 _±_ 1.0 1.79 57.1, 50.8, 60.3, 54.0, 46.0
Codex 54.6 _±_ 1.8 6.13 _±_ 0.28 19.0 _±_ 1.1 3.32 57.1, 55.6, 54.0, 52.4, 54.0


ALE ( _N_ = 105, 3r) **Freehand** 67.5 _±_ 0.4 2.06 _±_ 0.18 14.4 _±_ 1.4 0.59 67.0, 67.7, 67.7
Freehand (w/o Self-Management) 67.7 _±_ 1.0 2.43 _±_ 0.25 14.8 _±_ 1.4 0.92 68.1, 66.6, 68.5
Freehand (+Codex Prompt+Tools) 63.7 _±_ 1.0 3.44 _±_ 0.17 13.8 _±_ 0.6 1.46 63.6, 62.7, 64.7
Codex 63.6 _±_ 1.9 4.64 _±_ 0.12 13.4 _±_ 0.3 2.70 65.6, 62.0, 63.1


**Lower-tier models on Terminal-Bench 4.** Table 8 gives the full metrics behind Figure 5. The
first-party harness scores higher with all three lower-tier models. In cost, Freehand is 58%
cheaper than Codex with GPT-6 Sol ($1.02 vs. $2.42) and 22% cheaper than Claude Code with
Claude Sonnet 5.5 ($1.32 vs. $1.70); on self-hosted DeepSeek V4.1 Flash (no public API list price),
Freehand matches runtime (191.9 vs. 192.2 min) while cutting cumulative input tokens by 25%
(18.46M vs. 24.72M).


**Table 8** Lower-tier models on Terminal-Bench 4 (63 tasks, 5 rounds). Mean _±_ SD score, per-task cost,
normalized net runtime (Appendix H), mean input tokens, and per-round official scores (GPT-6 Sol and
Claude Sonnet 5.5 at `high` reasoning effort; DeepSeek V4.1 Flash runs on a self-hosted deployment with
DeepSeek Harness `0.2.2rc2`, so API cost is omitted and paired 5-round mean runtime is reported). These
30 lower-tier rounds are evaluated separately from the 191 frontier evaluation rounds.


Model Harness Score (%) Cost ($) Time (m) In Tok (M) Per-round official scores


GPT-6 Sol Codex 34.9 _±_ 1.9 2.42 _±_ 0.54 19.3 _±_ 2.9 8.55 33.3, 38.1, 33.3, 34.9, 34.9
Freehand 29.2 _±_ 5.2 1.02 _±_ 0.05 16.3 _±_ 1.7 2.30 30.2, 33.3, 33.3, 28.6, 20.6


Claude Sonnet 5.5 Claude Code 41.6 _±_ 6.3 1.70 _±_ 0.14 27.4 _±_ 2.8 7.05 36.5, 47.6, 49.2, 38.1, 36.5
Freehand 34.9 _±_ 3.2 1.32 _±_ 0.18 26.2 _±_ 3.1 4.46 38.1, 38.1, 31.7, 34.9, 31.7


DeepSeek V4.1 Flash DeepSeek Harness 28.9 _±_ 7.3  - 192.2 24.72 17.5, 36.5, 33.3, 27.0, 30.2
Freehand 23.8 _±_ 6.3          - 191.9 18.46 22.2, 15.9, 30.2, 30.2, 20.6

### **F Extended Trajectory Statistics and Case Study Summary**


**Context-editing** **activation** **across** **domains.** Table 9 details how GPT-6-astra and Claude
Opus 5.5 use `transcript.json` editing across all five benchmarks. On short horizons (AutomationBench, _∼_ 14 turns), where trajectories remain compact, both models leave the transcript
untouched on 97.8–99.8% of tasks. As trajectories lengthen to 63–110 turns on Terminal-Bench
Science, models actively edit 59–64% of episodes, concentrating edits immediately after completing
a sub-experiment or build verification so bulky stdout logs are replaced with concise findings. On
GUI OSWorld 2.1 ( _∼_ 60 turns), editing rises to 78–92% (28–30 edits per edited task) because
models use the same `transcript.json` interface both to attach cropped screenshots for visual
inspection and to prune stale images.


23

**Table 9** Context self-management statistics in **Freehand** across all five benchmarks (measured over one
complete evaluation round per setting). On OSWorld 2.1, `transcript.json` edits include both attaching
cropped screenshots for visual inspection and pruning stale images.


Benchmark Model Tasks ( _N_ ) Mean turns Tasks edited Edits (all) Edits (if edited)


AutomationBench GPT-6-astra / Opus 5.5 600 / 600 15.9 / 10.6 0.2% / 2.2% _<_ 0 _._ 01 / 0.02 1.00 / 1.00
Agents’ Last Exam Claude Opus 5.5 105 20.7 6.7% 0.47 7.00
Agents’ Last Exam GPT-6-astra 105 19.9 23.8% 0.54 2.28
Terminal-Bench 4 Claude Opus 5.5 63 54.0 28.6% 0.37 1.28
Terminal-Bench 4 GPT-6-astra 63 30.1 39.7% 0.97 2.44
TB-Science Claude Opus 5.5 70 110.4 58.6% 8.16 13.93
TB-Science GPT-6-astra 70 62.9 64.3% 5.03 7.82


OSWorld 2.1 (GUI) Claude Opus 5.5 108 60.3 77.8% 22.97 29.54
OSWorld 2.1 (GUI) GPT-6-astra 108 59.2 91.7% 25.49 27.81


**Summary of qualitative failure mechanisms.** Across the three representative case studies in
Section 5.4, paired trajectory audits point to a common pattern:


1. Tool affordances anchor models within restricted action and observation spaces (OSWorld 2.1
Tasks 029, 038, 065; ALE **`sec_10k_financial_parsing`** ): Mounting 20+ specialized desktop
GUI tools steers models into pixel-coordinate clicking across hundreds of full-screen screenshots
even when terminal access is available, whereas `bash` encourages programmatic browser
inspection or batched `pyautogui` scripts paired with cropped region-of-interest visual checks
(cutting cost to as low as 1/48 while turning multi-hundred-turn failures into 1.00 passes).

Likewise, OpenCode’s `read` tool attaches an entire 78-page PDF into context on `sec_10k_`
`financial_parsing` (9.09M input tokens, $13.09), whereas Freehand converts all 100 filings
via `pdftotext` and inspects targeted snippets via `grep` / `sed` (1.16M tokens, $2.66); on TerminalBench 4 `html-js-filter`, dedicated `Write` / `Edit` tools similarly anchor Claude Code into 84
line-patch turns around `BeautifulSoup` (0/5 pass) vs. Freehand’s byte-preserving HTML5
state machine (5/5 pass).


2. Returning control vs. mere simplicity (Terminal-Bench 4 & TB-Science): Minimalism without
handing over control backfires: `mini-swe-agent` ’s hardcoded 30 s bash timeout interrupts
38 of 63 TB4 tasks (60%) and inflates 5-round mean cost on `ctr-optimization` 10 _×_ over
Freehand ($42.60 vs. $4.27; 35.6M vs. 1.25M input tokens; peak $71.45), while its six-step
task template induces premature termination before full verification or post-fix regressions
on `kv-live-surgery` (2/5 vs. Freehand 5/5). Early-returning interactive terminals ( `Codex`
`write_stdin` ) and fixed 120 s cutoffs ( `Claude` `Code` ) trigger analogous polling blowups on
`ctr-optimization` ($59.49) and `ambient-rna-correction` (0.00 in the representative run
and 1/3 across 3 rounds at $7.99 and $12.16 mean cost vs. Freehand 3/3 at $4.82 and $8.06).


3. Heavy harness prompts shift refusal boundaries and user dependency (ALE **`zdock`**, **`ff5_`**
**`public_reconstruction`** ): Lengthy first-party prompts induce deterministic Turn-1 falsepositive refusals on routine benign structural biology ( `zdock` : 0/3 in native Codex vs. 3/3 in
Freehand, confirmed by 10/10 Turn-1 refusals in Freehand (+Codex Prompt) vs. 10/10
passes in Freehand) and instill over-reliance on the user when a paper URL returns HTTP 403
despite all required data being publicly available ( `ff5_public_reconstruction` : 0/3 halts in
Codex vs. 3/3 autonomous reconstruction from primary public filings in Freehand).

### **G Statistical Significance Analysis**


Every aggregate in Section 4 averages over 2–5 independent rounds per benchmark, so cross-round
standard deviations alone cannot separate genuine harness differences from task difficulty variation
and run-to-run stochasticity. This appendix provides a complete, task-level statistical analysis of


24

all 42 Freehand-versus-baseline comparisons in Table 2 (covering all 175 main-table evaluation
rounds, including all 10 DeepSeek Harness frontier settings), all controlled ablations in Table 7
(16 rounds), and the lower-tier and _crutch-to-cage_ capability-reversal comparisons in Table 8. No

round is added, dropped, or re-scored; every test operates directly on the identical verified per-task
records underlying the main tables.


**G.1** **Statistical Methodology**


**Unit of analysis and task-level pairing.** Within each model–benchmark setting, every harness is
evaluated on the exact same task set ( _N_ = 63, 70, 105, 108, and 600 tasks on Terminal-Bench 4,
TB-Science, Agents’ Last Exam, OSWorld 2.1, and AutomationBench, respectively). We treat
the task—never the individual `task` _×_ `round` trial—as the independent statistical unit. Pooling
_N × K_ repeated trials as independent observations would severely inflate effective sample size and
produce anti-conservative _p_ -values because repeated runs on the same task share task difficulty.
Conversely, pairing by task removes the dominant between-task variance that obscures round-level
summaries. Because rounds are independent repetitions per harness rather than paired seeds,
rounds are _not_ paired across harnesses.



**Effect sizes and hierarchical confidence intervals.** Let _y_ _[F]_



_ir_ _[F]_ [and] _[y]_ _ir_ _[B]_



**Effect sizes and hierarchical confidence intervals.** Let _yir_ [and] _[y]_ _ir_ [denote] [the] [official] [score] [(in]

percentage points, pp), per-task cost ($), or net runtime (minutes) of Freehand ( _F_ ) and a baseline
( _B_ ) on task _i ∈{_ 1 _, . . ., N_ _}_ in round _r_ . Letting _y_ ¯ _i_ _[F]_ [and] _[y]_ [¯] _i_ _[B]_ [be] [the] [within-task] [round] [averages] [and]

_di_ = _y_ ¯ _i_ _[F]_ _[−]_ _[y]_ [¯] _i_ _[B]_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] [1] ∑︁ _Ni_ =1 _[d][i]_ [coincides]



_i_ _[B]_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] _N_ [1]



_i_ _[F]_ _[−]_ _[y]_ [¯] _i_ _[B]_



_i_ _[F]_ [and] _[y]_ [¯] _i_ _[B]_



_N_



_di_ = _y_ ¯ _i_ _[−]_ _[y]_ [¯] _i_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] _N_ ∑︁ _i_ =1 _[d][i]_ [coincides]

exactly with the difference of means in Table 2. For strongly right-skewed per-task costs, we
additionally report the mean cost ratio _R_ = ¯ _c_ _[F]_ _/c_ ¯ _[B]_ ( _R <_ 1 indicates Freehand is cheaper). To
capture _both_ finite-task sampling uncertainty and LLM run-to-run stochasticity, we compute 95%
percentile confidence intervals via a two-level (hierarchical) paired cluster bootstrap ( _B_ = 20 _,_ 000
replicates; fixed seed `20261201` ): each replicate (i) resamples _N_ tasks with replacement, shared
across both harnesses, and (ii) within every drawn task, independently resamples each harness’s
rounds with replacement.



∑︁ _N_



**Hypothesis tests, multiplicity control, and robustness checks.** Primary two-sided _p_ -values
come from a task-level paired sign-flip permutation test on _di_ with 50 _,_ 000 random sign assignments,
_p_ = (1 + # _{|d_ [¯][(] _[b]_ [)] _| ≥|d_ [¯] obs _|}_ ) _/_ (50 _,_ 000 + 1). Under the null hypothesis that the two harnesses are
exchangeable on each task, this test is distribution-free and accommodates binary scores (TerminalBench 4, TB-Science, AutomationBench), continuous partial-credit scores (Agents’ Last Exam,
OSWorld 2.1), and heavy-tailed costs and runtimes in one unified framework. To control the
family-wise error rate (FWER) at _α_ = 0 _._ 05, we apply Holm–Bonferroni adjustment at two
transparent granularities: (i) across all 42 Freehand-versus-baseline comparisons in Table 2
( _p_ Holm, computed separately for score and cost), and (ii) across the primary family of 11 first-party

comparisons ( _p_ Holm _,_ 11). As rank-based and parametric sensitivity checks, we additionally compute
the two-sided Wilcoxon signed-rank test ( _p_ Wilc)—crucial for verifying that heavy-tailed cost
reductions hold broadly across tasks rather than being driven by isolated outliers—and the paired
_t_ -test ( _pt_ ).


**Stratified cross-benchmark aggregation and sensitivity.** Multi-setting claims in Section 4.2 are
tested via a stratified version of the same procedures: permutation signs are flipped independently
within each setting and combined into the cross-setting test statistic, and two-level bootstrap
replicates are drawn independently per setting and combined. We report both macro-averaged
aggregates (equal weight per setting, matching the +5 _._ 1 pp and 45% mean per-task cost reduction
in Section 4.2) and micro-averaged aggregates (weighted by task count _N_, giving higher weight
to larger suites). For cost, we report both the reduction in aggregate mean per-task cost
(1 _−c_ ¯ _[F]_ _[/][c]_ [¯] _[B]_ [, matching Section][ 4.2][) and the equal-weight mean of per-setting percentage reductions]




_[F]_ agg _[/][c]_ [¯] _[B]_



agg [, matching Section][ 4.2][) and the equal-weight mean of per-setting percentage reductions]



25

( [1]



( _S_ ∑︁ _s_ [(1] _[ −]_ _[R][s]_ [)).] [We] [further] [perform] [a] [leave-one-benchmark-out] [sensitivity] [analysis] [dropping] [each]

benchmark in turn, plus exact two-sided binomial sign tests on win counts.



_S_



∑︁



**Equivalence and capability-reversal interaction tests.** Because failing to reject a null difference
does not prove equality, where Section 5.2 notes unchanged accuracy upon removing context
self-management, we report 90% bootstrap intervals corresponding to two one-sided tests (TOST)
at _α_ = 0 _._ 05 against a _±_ 3 pp equivalence margin (comparable to Freehand’s cross-round SD). To
test the central _crutch-to-cage_ reversal directly—rather than comparing significance across tiers
informally—we compute the paired difference-in-differences (DiD) interaction on the identical 63
Terminal-Bench 4 tasks,



lower _,i_



frontier _,i_



(︁ _s_ ¯FH



FH

lower _,i_ _[−]_ _[s]_ [¯][FP]



_δi_ =



(︁ _s_ ¯FH



FH

frontier _,i_ _[−]_ _[s]_ [¯][FP]



)︁ _,_



)︁ _−_



and test _H_ 0 : E[ _δi_ ] = 0 via task-level sign-flip permutation, two-level cluster bootstrap, paired
_t_ -test, and Wilcoxon signed-rank test.


**Accounting** **note** **on** **baseline** **cost** **records.** All Freehand trials have complete token and
cost logs, whereas a subset of baseline trials (notably Gemini CLI on Terminal-Bench 4 and
6–10 Codex/Claude Code trials per round on ALE) have incomplete harness-reported usage that
represents a lower bound on true cost. Because omitted baseline tokens can only understate
baseline cost, all reported cost-reduction tests in Freehand’s favor are conservative with respect
to this limitation.


**G.2** **Cross-Benchmark Aggregate Significance and Robustness**


Table 10 summarizes the stratified cross-benchmark tests across all frontier settings. Relative to
first-party harnesses across all 11 settings, Freehand delivers a macro-averaged gain of +5.1 pp
(95% CI [+3.3, +7.0] pp, _p <_ 0 _._ 001; micro-averaged +5.4 pp, _p <_ 0 _._ 001) while cutting aggregate

mean per-task cost by 45.4% (95% CI [36.1%, 52.0%], _p <_ 0 _._ 001; equal-weight mean of per-setting
reductions 42.9%, [36.5%, 46.6%]). Freehand outperforms the first-party harness in all 11 of 11
settings on both score and cost (exact two-sided binomial sign test, _p_ = 0 _._ 00098 _<_ 0 _._ 001). Across
the 10 GPT-6-astra and Claude Opus 5.5 settings, Freehand likewise achieves highly significant
score gains and cost reductions against every third-party harness: +6.4 pp at 32.7% lower mean
cost vs. OpenCode ( _p <_ 0 _._ 001), +3.9 pp at 25.9% lower mean cost and 13.0% shorter normalized
runtime vs. Pi ( _p <_ 0 _._ 001), and +5.8 pp at 74.4% lower mean cost and 9.8% shorter normalized
runtime vs. DeepSeek Harness ( _p <_ 0 _._ 001 on score and cost, _p_ = 0 _._ 010 on runtime; equal-weight
mean per-setting cost reduction 55.4%, [51.0%, 57.8%]).

Most stringently, even when each of the 11 settings is matched adversarially against whichever
baseline achieved the highest score in that setting (Codex, DeepSeek Harness, Gemini CLI, Pi,
Claude Code, Pi, DeepSeek Harness, Pi, DeepSeek Harness, Pi, and Pi), Freehand maintains
a statistically significant lead of +2.7 pp (95% CI [+0.9, +4.5] pp, _p_ _<_ 0 _._ 001; micro-averaged
+1.9 pp, _p <_ 0 _._ 001) alongside a 36.9% reduction in mean cost ( _p <_ 0 _._ 001) and faster normalized

runtime ( _−_ 0 _._ 9 min macro). Table 11 further confirms via leave-one-benchmark-out analysis that
dropping any entire benchmark leaves the macro score advantage between +4.80 and +5.52 pp and
the mean cost reduction between 38.3% and 50.4% (all _p <_ 0 _._ 001), ruling out single-benchmark
dominance.


**G.3** **Complete Per-Setting Pairwise Comparisons**


Table 12 reports task-level paired tests for all 42 Freehand-versus-baseline comparisons in Table 2.
Freehand achieves a higher mean score in 42 of 42 comparisons (+1 _._ 0 to +15 _._ 7 pp) and a lower
mean cost in 42 of 42 comparisons ( _R_ = 0 _._ 14 to 0 _._ 95).


26

**Table** **10** Stratified cross-benchmark significance tests of aggregate frontier claims. Macro ∆weights
every setting equally (matching Section 4.2); Micro ∆weights settings by task count _N_ . Cost red. denotes
reduction in aggregate mean per-task cost 1 _−_ _c_ ¯ _[F]_ agg _[/][c]_ [¯] _[B]_ agg [(equal-weight] [averages] [of] [per-setting] [1] _[ −]_ _[R]_ [are]

42.9%, 43.6%, 29.4%, 21.5%, 55.4%, and 31.5%, respectively, all _p_ _<_ 0 _._ 001). CIs from stratified twolevel paired cluster bootstrap (20 _,_ 000 replicates); two-sided _p_ -values from stratified task-level sign-flip
permutation (50 _,_ 000 replicates). Macro ∆ _t_ uses normalized runtimes (Appendix H). _[∗]_ Adversarially selects
the highest-scoring baseline in each setting. _[‡]_ Includes cell-level aligned OSWorld 2.1 DeepSeek Harness
averages.


Freehand vs. Settings Macro ∆(pp) 95% CI _p_ Micro ∆( _p_ ) Cost red. 95% CI _p_ cost Macro ∆ _t_ ( _p_ )


First-party harness 11 +5.1 [+3.3, +7.0] _<_ 0.001 +5.4 ( _<_ 0.001) 45.4% [36.1%, 52.0%] _<_ 0.001 _−_ 1.2 (0.380)
First-party (Astra & Opus) 10 +4.9 [+3.0, +6.8] _<_ 0.001 +5.3 ( _<_ 0.001) 47.4% [36.3%, 55.0%] _<_ 0.001 _−_ 1.3 (0.299)
OpenCode 10 +6.4 [+4.5, +8.3] _<_ 0.001 +5.1 ( _<_ 0.001) 32.7% [19.8%, 41.5%] _<_ 0.001 _−_ 0.3 (0.839)
Pi 10 +3.9 [+2.1, +5.8] _<_ 0.001 +2.5 ( _<_ 0.001) 25.9% [13.1%, 34.4%] _<_ 0.001 _−_ 4.8 ( _<_ 0.001)
DeepSeek Harness 10 +5.8 [+3.7, +7.9] _<_ 0.001 +5.1 ( _<_ 0.001) 74.4% [69.3%, 78.4%] _<_ 0.001 _−_ 3.5 (0.010)


Strongest baseline per setting _[∗]_ 11 +2.7 [+0.9, +4.5] _<_ 0.001 +1.9 ( _<_ 0.001) 36.9% [26.4%, 45.5%] _<_ 0.001 _−_ 0.9 _[‡]_


**Table 11** Leave-one-benchmark-out sensitivity for **Freehand** vs. first-party harnesses (macro-averaged
over remaining settings). Both accuracy gains (+4.80 to +5.52 pp) and cost reductions (38.3%–50.4%
mean cost; 38.7%–45.6% avg-setting) remain highly significant ( _p <_ 0 _._ 001) regardless of which benchmark
is excluded.


Sensitivity subset Settings Macro ∆(pp) 95% CI _p_ Mean cost red. 95% CI Avg-setting red. _p_ cost


Excluding Terminal-Bench 4 8 +4.91 [+2.93, +6.90] _<_ 0.001 49.1% [35.8%, 57.8%] 44.9% _<_ 0.001
Excluding TB-Science 9 +5.52 [+3.74, +7.37] _<_ 0.001 50.4% [45.0%, 55.1%] 44.6% _<_ 0.001
Excluding Agents’ Last Exam 9 +5.36 [+3.15, +7.57] _<_ 0.001 44.7% [34.5%, 51.9%] 41.0% _<_ 0.001
Excluding OSWorld 2.1 9 +4.80 [+2.63, +6.95] _<_ 0.001 38.3% [26.1%, 46.6%] 38.7% _<_ 0.001
Excluding AutomationBench 9 +5.02 [+2.78, +7.29] _<_ 0.001 45.6% [36.2%, 52.3%] 45.6% _<_ 0.001


**Score significance scales predictably with task-set size.** Across the full 42-comparison family,
25/42 comparisons reach unadjusted _p <_ 0 _._ 05, 18/42 have two-level bootstrap 95% CIs strictly
excluding zero, and 9/42 survive strict 42-test Holm–Bonferroni correction (10/42 under Wilcoxon
signed-rank with 42-test Holm). Within the primary family of 11 first-party comparisons, 7/11 reach
unadjusted _p <_ 0 _._ 05 and 4/11 survive 11-test Holm correction (OSWorld 2.1 Astra _p_ Holm _,_ 11 = 0 _._ 010
and Opus 0 _._ 026; AutomationBench Astra 0 _._ 001 and Opus _<_ 0 _._ 001, with ALE Opus at 0 _._ 052).
Statistical power tracks task count closely: the mean half-width of the score 95% CI shrinks
from 9.1 pp on TB-Science ( _N_ = 70) and 7.3 pp on Terminal-Bench 4 ( _N_ = 63) to 5.1 pp on
OSWorld 2.1 ( _N_ = 108), 3.9 pp on ALE ( _N_ = 105), and 2.5 pp on AutomationBench ( _N_ = 600).
Consequently, on the three larger benchmarks ( _N_ _≥_ 105), Freehand’s score lead over heavy
first-party and open-source harnesses (Codex, Claude Code, OpenCode, DeepSeek Harness) is
individually significant in nearly every setting, whereas 63–70 binary tasks over 3–5 rounds lack
power to resolve 2–6 pp differences individually.


**DeepSeek** **Harness** **pairwise** **results.** Across its 10 frontier settings, Freehand outscores
DeepSeek Harness in all 10/10 (+2 _._ 4 to +11 _._ 0 pp), with 6/10 individually significant at _p <_ 0 _._ 05—
Terminal-Bench 4 Astra (+6.0 pp, _p_ = 0 _._ 042), TB-Science Astra (+11.0 pp, _p_ = 0 _._ 034), ALE Astra
(+7.2 pp, _p <_ 0 _._ 001, _p_ Holm = 0 _._ 004), OSWorld 2.1 Astra (+9.4 pp, _p_ = 0 _._ 003), AutomationBench

Astra (+5.7 pp, _p_ _<_ 0 _._ 001, _p_ Holm _<_ 0 _._ 001), and AutomationBench Opus (+3.7 pp, _p_ = 0 _._ 002).
Cost savings over DeepSeek Harness are decisive in every setting: all 10/10 reach _p_ cost _≤_ 0 _._ 011
(9/10 surviving full 42-test Holm at _p_ Holm _≤_ 0 _._ 005, and 10/10 passing Wilcoxon at _p_ Wilc _≤_ 0 _._ 0007),

cutting per-task cost by 75%–86% on the four long-horizon GPT-6-astra benchmarks ( _R_ = 0 _._ 14–
0 _._ 25) and 72% on OSWorld 2.1 Opus ( _R_ = 0 _._ 28).


**Broad-based** **cost** **savings** **and** **runtime** **profile.** Cost reductions are overwhelming across
the entire table: 38/42 comparisons reach unadjusted _p_ cost _<_ 0 _._ 05 and 33/42 survive full 42test Holm correction on mean differences (including 10/11 first-party comparisons). Because a
handful of ultra-long scientific tasks inflate mean-cost variance on TB-Science GPT-6-astra (where


27

permutation mean tests yield _p_ cost = 0 _._ 197 vs. Codex), the rank-based Wilcoxon signed-rank
test provides an essential check: 41 of 42 comparisons survive full 42-test Holm correction under
Wilcoxon ( _p_ Wilc _<_ 0 _._ 0001 in all 11/11 first-party comparisons), confirming that Freehand lowers

cost on the vast majority of individual tasks rather than merely on outliers. Normalized runtime is
fastest on average for Freehand (31.7 min across the 10 Astra/Opus settings, 13.0% faster than
Pi at _p <_ 0 _._ 001 and 9.8% faster than DeepSeek Harness), with large speedups on OSWorld 2.1,
Terminal-Bench 4, ALE, and AutomationBench, while running longer than Codex on TB-Science
GPT-6-astra (+23 _._ 5 min, _p <_ 0 _._ 001), where Codex frequently terminates earlier with lower pass
rates.


**Table 12** Complete task-level paired significance tests for all 42 **Freehand** -versus-baseline comparisons
in Table 2. _[†]_ First-party harness. ∆: Freehand minus baseline score (pp); 95% CI via two-level cluster
bootstrap (20 _,_ 000 replicates); _p_ : two-sided paired sign-flip permutation (50 _,_ 000 replicates); _p_ Holm: Holm–
Bonferroni adjusted over all 42 score comparisons (bold indicates _p_ Holm _<_ 0 _._ 05). W/T/L: tasks where
Freehand’s round-averaged score is higher/equal/lower. Cost _R_ = ¯ _c_ _[F]_ _/c_ ¯ _[B]_ ( _<_ 1: Freehand cheaper; bold
indicates Holm-adjusted _p_ cost _<_ 0 _._ 05 over all 42 cost tests); _p_ cost _/p_ Wilc reports sign-flip permutation and
Wilcoxon signed-rank _p_ -values on task cost differences. ∆ _t_ : normalized net runtime difference in minutes
(Appendix H; bold indicates Freehand faster with _p <_ 0 _._ 05; _[‡]_ cell-level aligned difference, raw task-level

_p <_ 0 _._ 001).


Benchmark Model Baseline ∆(pp) 95% CI _p_ _p_ Holm W/T/L Cost _R_ 95% CI _p_ cost _/p_ Wilc ∆ _t_ ( _p_ )



Codex _[†]_ +2.5 [ _−_ 3.8, +8.9] 0.414 1.00 13/45/5 0.54 [0.41, 0.68] _<_ 0.001 / _<_ 0.001 _−_ 0.2 (0.822)
OpenCode +2.9 [ _−_ 3.5, +9.5] 0.390 1.00 12/44/7 0.63 [0.55, 0.71] _<_ 0.001 / _<_ 0.001 _−_ 2.4 (0.009)
mini-swe-agent +3.5 [ _−_ 3.5, +10.5] 0.312 1.00 14/40/9 0.77 [0.56, 1.00] 0.046 / _<_ 0.001 _−_ 0.4 (0.730)
Pi +6.0 [ _−_ 1.6, +14.0] 0.113 1.00 15/41/7 0.82 [0.73, 0.94] _<_ 0.001 / _<_ 0.001 _−_ 0.6 (0.561)
DeepSeek Harness +6.0 [0.0, +12.7] 0.042 0.834 16/40/7 0.20 [0.17, 0.23] _<_ 0.001 / _<_ 0.001 _−_ 14.5 ( _<_ 0.001)


Claude Code _[†]_ +7.0 [ _−_ 1.0, +14.9] 0.060 1.00 20/34/9 0.69 [0.61, 0.78] _<_ 0.001 / _<_ 0.001 _−_ 4.3 (0.037)
OpenCode +13.0 [+4.8, +21.9] 0.001 0.047 21/36/6 0.77 [0.62, 0.97] 0.030 / 0.014 _−_ 3.8 (0.479)
Pi +4.8 [ _−_ 1.9, +11.7] 0.100 1.00 17/37/9 0.65 [0.53, 0.79] _<_ 0.001 / _<_ 0.001 _−_ 7.8 (0.037)
DeepSeek Harness +4.4 [ _−_ 3.2, +12.1] 0.205 1.00 20/34/9 0.82 [0.71, 0.97] 0.011 / 0.001 +4.2 (0.133)



Terminal-Bench 4
( _N_ = 63)


TB-Science
( _N_ = 70)


Agents’ Last Exam
( _N_ = 105)


OSWorld 2.1
( _N_ = 108)


AutomationBench
( _N_ = 600)



GPT-6-astra


Claude Opus 5.5



GPT-6-astra


Claude Opus 5.5


GPT-6-astra


Claude Opus 5.5


GPT-6-astra


Claude Opus 5.5


GPT-6-astra


Claude Opus 5.5



Gemini 4 Carbon [Gemini] [CLI] _[†]_ +7.6 [ _−_ 0.6, +16.2] 0.047 0.856 22/28/13 0.64 [0.56, 0.75] _<_ 0.001 / _<_ 0.001 +0.7 (0.905)



Codex _[†]_ +5.7 [ _−_ 2.9, +14.3] 0.142 1.00 20/41/9 0.66 [0.38, 1.25] 0.197 / _<_ 0.001 +23.5 ( _<_ 0.001)
OpenCode +2.9 [ _−_ 5.2, +11.0] 0.446 1.00 15/45/10 0.86 [0.52, 1.51] 0.731 / _<_ 0.001 +11.1 (0.039)
Pi +1.0 [ _−_ 7.1, +9.0] 0.883 1.00 15/42/13 0.92 [0.60, 1.48] 0.888 / _<_ 0.001 +11.5 (0.016)
DeepSeek Harness +11.0 [0.0, +21.9] 0.034 0.737 24/36/10 0.14 [0.09, 0.24] _<_ 0.001 / _<_ 0.001 _−_ 9.4 (0.300)


Claude Code _[†]_ +1.0 [ _−_ 8.1, +10.0] 0.891 1.00 15/40/15 0.63 [0.52, 0.77] _<_ 0.001 / _<_ 0.001 _−_ 3.2 (0.681)
OpenCode +15.7 [+6.2, +25.2] _<_ 0.001 0.010 28/35/7 0.86 [0.68, 1.14] 0.258 / 0.075 +14.3 (0.105)
Pi +8.1 [ _−_ 0.5, +16.7] 0.018 0.450 21/43/6 0.74 [0.62, 0.89] _<_ 0.001 / _<_ 0.001 _−_ 34.2 (0.001)
DeepSeek Harness +5.7 [ _−_ 3.8, +15.2] 0.170 1.00 21/35/14 0.67 [0.54, 0.84] _<_ 0.001 / _<_ 0.001 +19.3 (0.010)


Codex _[†]_ +3.9 [0.0, +8.2] 0.045 0.856 32/58/15 0.44 [0.34, 0.58] _<_ 0.001 / _<_ 0.001 +1.0 (0.307)
OpenCode +3.9 [+0.5, +7.7] 0.016 0.421 29/57/19 0.55 [0.47, 0.66] _<_ 0.001 / _<_ 0.001 _−_ 3.6 ( _<_ 0.001)
Pi +1.0 [ _−_ 1.7, +3.9] 0.469 1.00 23/64/18 0.75 [0.66, 0.86] _<_ 0.001 / _<_ 0.001 _−_ 0.5 (0.623)
DeepSeek Harness +7.2 [+3.0, +12.0] _<_ 0.001 0.004 32/57/16 0.25 [0.22, 0.29] _<_ 0.001 / _<_ 0.001 _−_ 3.3 (0.021)


Claude Code _[†]_ +4.2 [+0.5, +8.2] 0.007 0.200 34/53/18 0.52 [0.44, 0.67] _<_ 0.001 / _<_ 0.001 _−_ 5.5 ( _<_ 0.001)
OpenCode +2.7 [ _−_ 0.7, +6.4] 0.039 0.827 30/55/20 0.75 [0.61, 0.89] _<_ 0.001 / _<_ 0.001 _−_ 2.4 (0.176)
Pi +4.4 [+0.7, +8.2] 0.002 0.077 38/52/15 0.82 [0.69, 0.95] _<_ 0.001 / _<_ 0.001 _−_ 1.5 (0.321)
DeepSeek Harness +2.6 [ _−_ 2.0, +7.3] 0.233 1.00 30/54/21 0.53 [0.42, 0.66] _<_ 0.001 / _<_ 0.001 _−_ 2.8 (0.149)


Codex _[†]_ +8.0 [+2.8, +13.5] 0.001 0.039 40/35/33 0.29 [0.21, 0.42] _<_ 0.001 / _<_ 0.001 _−_ 11.3 ( _<_ 0.001)
OpenCode +5.4 [+0.4, +10.7] 0.022 0.531 39/33/36 0.37 [0.28, 0.48] _<_ 0.001 / _<_ 0.001 _−_ 13.3 ( _<_ 0.001)
Pi +4.3 [ _−_ 0.3, +9.0] 0.032 0.727 44/32/32 0.53 [0.41, 0.68] _<_ 0.001 / _<_ 0.001 _−_ 8.1 ( _<_ 0.001)
DeepSeek Harness +9.4 [+3.0, +15.8] 0.003 0.089 47/34/27 0.22 [0.17, 0.27] _<_ 0.001 / _<_ 0.001 _−_ 15.4 ( _<_ 0.001)


Claude Code _[†]_ +5.2 [+1.1, +9.7] 0.003 0.095 42/38/28 0.47 [0.39, 0.56] _<_ 0.001 / _<_ 0.001 _−_ 12.7 ( _<_ 0.001)
OpenCode +9.2 [+4.2, +14.5] _<_ 0.001 0.002 48/39/21 0.77 [0.59, 1.05] 0.050 / _<_ 0.001 _−_ 1.7 (0.391)
Pi +7.2 [+1.9, +12.9] 0.006 0.166 45/34/29 0.75 [0.57, 1.03] 0.033 / _<_ 0.001 _−_ 6.2 (0.151)
DeepSeek Harness +2.4 [ _−_ 2.1, +7.1] 0.261 1.00 31/47/30 0.28 [0.16, 0.59] _<_ 0.001 / _<_ 0.001 _−_ 10.5 (0.003)


Codex _[†]_ +4.8 [+2.2, +7.2] _<_ 0.001 0.003 71/498/31 0.69 [0.67, 0.70] _<_ 0.001 / _<_ 0.001 _−_ 0.2 ( _<_ 0.001)
OpenCode +5.0 [+2.6, +7.4] _<_ 0.001 0.002 75/496/29 0.68 [0.66, 0.69] _<_ 0.001 / _<_ 0.001 _−_ 0.6 ( _<_ 0.001)
Pi +1.7 [ _−_ 0.5, +3.8] 0.087 1.00 54/509/37 0.95 [0.94, 0.97] _<_ 0.001 / _<_ 0.001 0.0 (0.950)
DeepSeek Harness +5.7 [+3.2, +8.2] _<_ 0.001 0.001 81/488/31 0.57 [0.55, 0.58] _<_ 0.001 / _<_ 0.001 _−_ 1.6 ( _<_ 0.001)


Claude Code _[†]_ +6.5 [+3.8, +9.3] _<_ 0.001 0.001 95/465/40 0.70 [0.69, 0.71] _<_ 0.001 / _<_ 0.001 _−_ 0.1 ( _<_ 0.001)
OpenCode +3.4 [+0.9, +5.9] 0.003 0.081 71/486/43 0.83 [0.82, 0.84] _<_ 0.001 / _<_ 0.001 _−_ 0.2 ( _<_ 0.001)
Pi +1.1 [ _−_ 1.3, +3.6] 0.364 1.00 60/495/45 0.93 [0.91, 0.94] _<_ 0.001 / _<_ 0.001 _−_ 0.1 ( _<_ 0.001)
DeepSeek Harness +3.7 [+1.1, +6.2] 0.002 0.062 70/491/39 0.79 [0.78, 0.80] _<_ 0.001 / _<_ 0.001 _−_ 0.4 ( _<_ 0.001)



**G.4** **Controlled Ablations and the Crutch-to-Cage Interaction Test**


Tables 13 and 14 extend the same paired framework to the controlled factor ablations (Table 7)
and the cross-scale _crutch-to-cage_ comparisons (Table 8).


**Controlled ablations (Table 13).** _(1) Removing context self-management (_ _`w/o`_ _`Self-Management`_ _):_
Score differences are near zero on both benchmarks ( _−_ 0 _._ 3 pp on TB4, _p_ = 1 _._ 00; +0 _._ 3 pp on ALE,
_p_ = 0 _._ 820). On ALE ( _N_ = 105), the 90% TOST bootstrap interval [ _−_ 2.0, +2.6] pp lies entirely


28

within the _±_ 3 pp equivalence margin, formally confirming score equivalence; on TB4 ( _N_ = 63),
the 90% interval [ _−_ 5.1, +4.4] pp is wider than _±_ 3 pp, so the data show no detectable difference
without formally certifying equivalence at _±_ 3 pp. Meanwhile, replacing self-management with
90% fixed compaction significantly increases per-task cost on ALE (1 _._ 18 _×_, _p <_ 0 _._ 001) and yields a
modest increase on TB4 (1 _._ 06 _×_, _p_ = 0 _._ 132). _(2)_ _Restoring_ _Codex’s_ _prompt_ _and_ _tools_ _(_ _`+Codex`_
_`Prompt+Tools`_ _):_ Cost jumps highly significantly on both benchmarks (1 _._ 52 _×_ on TB4 and 1 _._ 67 _×_
on ALE, both _p <_ 0 _._ 001). Accuracy drops significantly on ALE ( _−_ 3 _._ 8 pp, 95% CI [ _−_ 7.6, _−_ 0.5],
_p_ = 0 _._ 016; Holm-adjusted over the 4 ablation score tests _p_ = 0 _._ 064) and trends in the same
direction on TB4 ( _−_ 2 _._ 5 pp, _p_ = 0 _._ 428, underpowered at _N_ = 63).


**Lower-tier** **models** **and** **direct** **Crutch-to-Cage** **interaction** **tests** **(Table** **14).** On TerminalBench 4 ( _N_ = 63, 5 rounds), first-party harnesses outscore Freehand on every lower-tier model:
Claude Code leads by +6.7 pp on Claude Sonnet 5.5 (Freehand _−_ 6 _._ 7 pp, _p_ = 0 _._ 024; Holmadjusted over the two registered lower-tier pairs _p_ = 0 _._ 047), Codex leads by +5.7 pp on GPT-6 Sol
(Freehand _−_ 5 _._ 7 pp, _p_ = 0 _._ 057, paired _t_ -test _p_ = 0 _._ 043, while Freehand remains 58% cheaper

at _R_ = 0 _._ 42, _p_ _<_ 0 _._ 001), and on self-hosted DeepSeek V4.1 Flash DeepSeek Harness leads by
+5.1 pp across 5 rounds (28.9% vs. 23.8%, Table 8).

Crucially, testing the _crutch-to-cage_ hypothesis directly via the paired capability _×_ harness DiD
interaction on the identical 63 Terminal-Bench 4 tasks (Table 14) confirms that the reversal is
statistically significant rather than a chance fluctuation:


 - Claude family (Sonnet 5.5 _→_ Opus 5.5, Claude Code): Freehand’s gap flips from _−_ 6 _._ 7 pp to
+7 _._ 0 pp—a net reversal of +13.7 pp (95% CI [+4.1, +23.5] pp; sign-flip _p <_ 0 _._ 001, two-family

Holm _p_ = 0 _._ 001, paired _t_ -test _p <_ 0 _._ 001, Wilcoxon _p_ = 0 _._ 001).


 - GPT-6 family (GPT-6 Sol _→_ GPT-6-astra, Codex): Freehand’s gap flips from _−_ 5 _._ 7 pp to
+2 _._ 5 pp—a net reversal of +8.3 pp (95% CI [ _−_ 1.6, +18.1] pp; sign-flip _p_ = 0 _._ 053, paired _t_ -test

_p_ = 0 _._ 044, Wilcoxon _p_ = 0 _._ 055), right at the 5% boundary on 63 binary tasks.


 - Pooled across both paired families: Combining both families on the 63 shared tasks yields a
mean net reversal of +11.0 pp (95% CI [+3.7, +18.6] pp; sign-flip _p_ _<_ 0 _._ 001, paired _t_ -test
_p_ _<_ 0 _._ 001, Wilcoxon _p_ = 0 _._ 002). Together with the independent third-family reversal of
DeepSeek Harness (+5.1 pp crutch on DeepSeek V4.1 Flash vs. _−_ 6 _._ 0 pp on GPT-6-astra and

_−_ 4 _._ 4 pp on Claude Opus 5.5 on the same benchmark, a 9.5–11.1 pp swing), these interaction
tests provide direct quantitative support for the crutch-to-cage transition.


**Table 13** Task-level paired significance tests for controlled ablations (GPT-6-astra) and registered lower-tier
models on Terminal-Bench 4. ∆: first-named minus second-named score (pp). The 90% bootstrap CI
provides the TOST equivalence check (equivalence at a _±_ 3 pp margin holds when the 90% CI lies inside

[ _−_ 3 _,_ +3]). Cost _R_ : first-named divided by second-named mean per-task cost. Procedures as in Table 12.


Comparison Bench. ∆(pp) 95% CI 90% CI (TOST) _p_ Cost _R_ 95% CI _p_ cost


Freehand (w/o Self-Management) _−_ Freehand TB4 _−_ 0.3 [ _−_ 6.0, +5.1] [ _−_ 5.1, +4.4] 1.00 1.06 [0.95, 1.16] 0.132
Freehand (w/o Self-Management) _−_ Freehand ALE +0.3 [ _−_ 2.5, +3.1] [ _−_ 2.0, +2.6] 0.820 1.18 [1.07, 1.31] _<_ 0.001


Freehand (+Codex Prompt+Tools) _−_ Freehand TB4 _−_ 2.5 [ _−_ 8.9, +3.5] [ _−_ 7.9, +2.5] 0.428 1.52 [1.28, 1.86] _<_ 0.001
Freehand (+Codex Prompt+Tools) _−_ Freehand ALE _−_ 3.8 [ _−_ 7.6, _−_ 0.5] [ _−_ 6.9, _−_ 1.0] 0.016 1.67 [1.41, 1.98] _<_ 0.001


Freehand _−_ Codex (GPT-6 Sol) TB4 _−_ 5.7 [ _−_ 13.0, +1.3] [ _−_ 11.7, 0.0] 0.057 0.42 [0.30, 0.60] _<_ 0.001
Freehand _−_ Claude Code (Claude Sonnet 5.5) TB4 _−_ 6.7 [ _−_ 13.7, +0.3] [ _−_ 12.4, _−_ 1.0] 0.024 0.78 [0.63, 0.97] 0.011


**G.5** **Summary of Statistical Conclusions**


Taken together, the task-level tests establish four clear conclusions while marking finite-sample
boundaries honestly:


1. Aggregate frontier superiority is highly significant and robust: Across all 11 frontier settings,
Freehand significantly beats first-party harnesses (+5.1 pp, _−_ 45 _._ 4% mean cost, both _p <_


29

**Table 14** Direct _crutch-to-cage_ capability _×_ harness interaction tests (difference-in-differences) on TerminalBench 4 (63 paired tasks, 5 rounds per arm). Each row tests _δi_ = ( _s_ ¯ [FH] frontier _,i_ _[−]_ _[s]_ [¯] frontier [FP] _,i_ [)] _[ −]_ [(] _[s]_ [¯][FH] lower _,i_ _[−]_ _[s]_ [¯] lower [FP] _,i_ [)]




[FH] frontier _,i_ _[−]_ _[s]_ [¯][FP]




[FP] frontier _,i_ [)] _[ −]_ [(] _[s]_ [¯][FH]




[FH] lower _,i_ _[−]_ _[s]_ [¯][FP]



Bench 4 (63 paired tasks, 5 rounds per arm). Each row tests _δi_ = ( _s_ ¯frontier _,i_ _[−]_ _[s]_ [¯] frontier _,i_ [)] _[ −]_ [(] _[s]_ [¯] lower _,i_ _[−]_ _[s]_ [¯] lower _,i_ [)]

against zero. 95% CIs from two-level cluster bootstrap (20 _,_ 000 replicates); _p_ perm from two-sided paired
sign-flip permutation (50 _,_ 000 replicates); _p_ Holm _,_ 2 adjusts across the two individual families; _pt_ and _p_ Wilc
give paired _t_ -test and Wilcoxon signed-rank cross-checks.



Model family (first-party harness) Lower ∆Frontier ∆Reversal (DiD) 95% CI _p_ perm _p_ Holm _,_ 2 _pt_ _p_ Wilc


Claude family (Sonnet 5.5 _→_ Opus 5.5; Claude Code) _−_ 6.7 +7.0 +13.7 [+4.1, +23.5] _<_ 0.001 0.001 _<_ 0.001 0.001
GPT-6 family (GPT-6 Sol _→_ GPT-6-astra; Codex) _−_ 5.7 +2.5 +8.3 [ _−_ 1.6, +18.1] 0.052 0.052 0.044 0.055


Pooled across both families (63 tasks _×_ 5 rounds) _−_ 6.2 +4.8 +11.0 [+3.7, +18.6] _<_ 0.001 - _<_ 0.001 0.002


0 _._ 001; 11/11 sign test _p <_ 0 _._ 001), beats every third-party harness including OpenCode, Pi,
and DeepSeek Harness ( _p_ _<_ 0 _._ 001 on both score and cost), beats the adversarially chosen
strongest baseline per setting (+2.7 pp, _−_ 36 _._ 9% mean cost, both _p_ _<_ 0 _._ 001), and retains
_p <_ 0 _._ 001 under leave-one-benchmark-out removal of any benchmark.


2. Cost savings are nearly universal at the individual-task level: 33/42 pairwise comparisons
survive full 42-test Holm correction on permutation mean differences and 41/42 survive 42-test
Holm correction under Wilcoxon signed-rank (including 11/11 first-party comparisons at
_p_ Wilc _<_ 0 _._ 0001 and 10/10 DeepSeek Harness comparisons at _p_ Wilc _≤_ 0 _._ 0007).


3. Single-setting score power depends on task count: On large benchmarks ( _N_ _≥_ 105: AutomationBench, OSWorld 2.1, ALE), individual pairwise score advantages are broadly significant
(up to _p_ _<_ 0 _._ 001 even after 42-test Holm correction). On small binary benchmarks (TB4

_N_ = 63, TB-Science _N_ = 70), 2–6 pp leads are underpowered individually and are best
interpreted through the stratified cross-benchmark tests.


4. The _crutch-to-cage_ capability reversal is statistically confirmed: Direct DiD interaction testing
on the 63 shared TB4 tasks yields a significant +13 _._ 7 pp reversal in the Claude family
( _p <_ 0 _._ 001), a borderline +8 _._ 3 pp reversal in the GPT-6 family ( _p_ perm = 0 _._ 053, _pt_ = 0 _._ 044),

and a highly significant +11 _._ 0 pp pooled reversal across both families ( _p_ _<_ 0 _._ 001), echoed
qualitatively by the independent DeepSeek V4.1 Flash reversal.

### **H Normalized Runtime Accounting and Controlled Lockstep** **Validation**


Because the full 191-round evaluation spans multiple dates, host hardware generations, concurrency
levels, and API endpoints, comparing raw wall-clock durations directly conflates harness speed
with external infrastructure noise. This appendix describes (i) how we normalize historical trial
runtimes onto a shared environment scale for Table 2 and Figure 3, and (ii) a fresh controlled
same-machine, same-API, 5-way lockstep rerun that independently verifies Freehand’s speed
advantage without any post-hoc adjustment.


**H.1** **Normalized Runtime Accounting**


Auditing request-level and host-level telemetry across all runs reveals four main external confounders: transient API queueing spikes, cross-date/cross-route API throughput drift (e.g.,
newer direct GPT-6-astra endpoints serving _∼_ 35% faster than earlier proxy routes, while midNovember Claude Opus 5.5 throughput slowed by _∼_ 25%), host CPU/IO generational gaps (64-core
Zen 4/Zen 5/Granite Rapids nodes executing 1.3–2.6 _×_ faster locally than 32-core Zen 3 hosts),
and host concurrency contention.

To isolate external infrastructure variance while _strictly_ _preserving_ _every_ _harness_ _design_ _choice_  including token volume, turn count, local command complexity, and concurrent sub-agent API
calls—we normalize each trial in two steps:


30

1. Model-wait vs. local-execution decomposition. Using request-level timestamps, we partition
each trial’s net duration _T_ net (wall-clock minus upstream HTTP 429/5xx backoff) into wallclock model wait time _T_ llm and local execution time _T_ exec = _T_ net _−_ _T_ llm. Whenever a harness
issues overlapping concurrent API calls (such as DeepSeek Harness sub-agents), _T_ llm takes the
_union_ of request timestamp intervals rather than their sum, avoiding double-counting and fully

preserving real concurrency speedups.


2. Empirical dual-factor calibration and rescaling. We measure clean single-stream API latency
and decode speed per model via controlled probes (linear fit _R_ [2] = 0 _._ 89–0 _._ 996) and measure
local CPU, compilation, and disk slowdown curves across all 8 host hardware tiers and
concurrency levels via standardized microbenchmarks anchored to a reference 32-core Zen 3
host at concurrency _C_ = 4. For each historical trial, we compute its contemporaneous API
speed multiplier _ρ_ api (using hierarchical 15-minute, hourly, 3-hour, and daily windows against
the clean probe baseline) and host _×_ concurrency multiplier _ρ_ exec, rescale both components onto
the shared reference host, and anchor the API term back to each model’s historical median
API speed _ρ_ ¯ [(] api _[m]_ [)] [so] [magnitudes] [remain] [directly] [interpretable] [on] [each] [model’s] [typical] [scale:]



_T_ aligned = _[T]_ [llm]

_ρ_ api




_·_ _ρ_ ¯ [(] api _[m]_ [)] [+] _[T]_ [exec]

_ρ_ exec



_._



**Consistency verification.** Self-consistency checks confirm that the normalization removes infrastructure drift without over-correcting paired runs: for identical harness versions evaluated
one month apart on AutomationBench, cross-round mean runtime gaps shrink from 25%–56%
before normalization to 0.6%–5.2% afterward, while comparisons that were already executed
concurrently on matched hosts (e.g., Gemini 4 Carbon, Claude Sonnet 5.5, and GPT-6 Sol on
Terminal-Bench 4) shift in relative ratio by less than 1%.


**H.2** **Controlled 5-Way Lockstep Validation**


To validate the runtime ranking directly without relying on any post-hoc calibration, we conduct
a fresh controlled rerun across all five benchmarks on both GPT-6-astra and Claude Opus 5.5
( `high` reasoning effort):


- Same machine, same API, same time window. For every task, all five harnesses (Freehand,
Codex / Claude Code, Pi, OpenCode, and DeepSeek Harness, using the identical pinned
versions and configurations from Table 4) launch simultaneously in 5-way lockstep on identical
or homogeneous host hardware, sharing the same API endpoint and time window.


- Representative subset and pure agent runtime. On each benchmark, we draw representative
non-long-tail tasks covering multiple domains and measure pure net agent execution time
(excluding container image build, environment setup, and post-run grading).


- Common completed tasks. For strictly paired apples-to-apples comparison, we report results
over the common task set completed normally across both models and all five harnesses:
20 AutomationBench, 9 Agents’ Last Exam, 9 OSWorld 2.1, 4 Terminal-Bench 4, and 2
Terminal-Bench Science tasks (44 common tasks, 440 trials total).


Tables 15 and 16 summarize the controlled lockstep results. Across equal-weight macro averages
of all 10 benchmark–model cells, **Freehand** is the fastest harness overall (6.25 min, 1.00 _×_ )
while simultaneously achieving the highest average score (69.1%), ahead of Pi (7.24 min, 1.17 _×_ ),
first-party Codex/Claude Code (7.18 min, 1.22 _×_ ), DeepSeek Harness (6.89 min, 1.28 _×_ ), and
OpenCode (8.70 min, 1.62 _×_ ). The resulting speed hierarchy closely mirrors our normalized
main-table rankings, confirming under strictly matched execution conditions that Freehand is
not only more accurate and far cheaper, but also genuinely faster.


31

**Table 15** Controlled 5-way lockstep validation summary across all five benchmarks. All five harnesses run
concurrently on identical/homogeneous hardware, identical API endpoints, and the same time window over
the common task set completed normally across both models ( `GPT-6-astra` and `Claude` `Opus` `5.5`, `high`
effort) and all five harnesses (44 tasks: 20 AutomationBench, 9 ALE, 9 OSWorld 2.1, 4 TB4, 2 TB-Science;
440 trials total). Values are equal-weight macro averages across all 10 benchmark–model cells.


Harness Mean Time (min) _↓_ Mean Rel. Time _↓_ Mean Score (%) _↑_


**Freehand** (Ours) 6.25 1.00 _×_ 69.1
Pi 7.24 1.17 _×_ 59.3
Codex / Claude Code 7.18 1.22 _×_ 59.3
DeepSeek Harness 6.89 1.28 _×_ 61.2
OpenCode 8.70 1.62 _×_ 68.6


**Table 16** Per-setting controlled 5-way lockstep runtimes (strict common-task subset). Entries report mean
net agent execution time in minutes and relative ratio vs. Freehand in parentheses; bold denotes the
fastest harness per row. Across all 10 cells, Freehand achieves the lowest macro-average runtime and
relative ratio, closely matching the normalized main-paper hierarchy.


Benchmark Model _N_ **Freehand** (Ours) Codex / CC Pi OpenCode DeepSeek Harness


AutomationBench GPT-6-astra 20 1.97 (1.00 _×_ ) 1.94 (0.98 _×_ ) 1.63 (0.83 _×_ ) 2.45 (1.24 _×_ ) 2.50 (1.26 _×_ )
AutomationBench Claude Opus 5.5 20 0.77 (1.00 _×_ ) 0.80 (1.04 _×_ ) 0.87 (1.13 _×_ ) 0.84 (1.10 _×_ ) 0.86 (1.11 _×_ )


Agents’ Last Exam GPT-6-astra 9 2.81 (1.00 _×_ ) 3.15 (1.12 _×_ ) 2.33 (0.83 _×_ ) 4.39 (1.56 _×_ ) 3.34 (1.19 _×_ )
Agents’ Last Exam Claude Opus 5.5 9 1.04 (1.00 _×_ ) 2.03 (1.95 _×_ ) 2.04 (1.96 _×_ ) 2.30 (2.21 _×_ ) 2.22 (2.14 _×_ )


OSWorld 2.1 GPT-6-astra 9 3.62 (1.00 _×_ ) 5.97 (1.65 _×_ ) 5.01 (1.38 _×_ ) 12.13 (3.35 _×_ ) 5.99 (1.66 _×_ )
OSWorld 2.1 Claude Opus 5.5 9 4.24 (1.00 _×_ ) 7.75 (1.83 _×_ ) 6.33 (1.49 _×_ ) 7.26 (1.71 _×_ ) 4.56 (1.08 _×_ )


Terminal-Bench 4 GPT-6-astra 4 6.28 (1.00 _×_ ) 4.59 (0.73 _×_ ) 5.01 (0.80 _×_ ) 8.78 (1.40 _×_ ) 7.71 (1.23 _×_ )
Terminal-Bench 4 Claude Opus 5.5 4 5.73 (1.00 _×_ ) 4.73 (0.83 _×_ ) 5.32 (0.93 _×_ ) 7.47 (1.30 _×_ ) 6.66 (1.16 _×_ )


TB-Science GPT-6-astra 2 12.45 (1.00 _×_ ) 9.32 (0.75 _×_ ) 11.83 (0.95 _×_ ) 15.38 (1.24 _×_ ) 13.87 (1.11 _×_ )
TB-Science Claude Opus 5.5 2 23.61 (1.00 _×_ ) 31.50 (1.33 _×_ ) 32.02 (1.36 _×_ ) 25.99 (1.10 _×_ ) 21.21 (0.90 _×_ )


Macro Average (10 cells, Mean Time) 44 6.25 min 7.18 min 7.24 min 8.70 min 6.89 min
Macro Average (10 cells, Rel. Ratio) 44 1.00 _×_ 1.22 _×_ 1.17 _×_ 1.62 _×_ 1.28 _×_
_Main-Paper_ _Normalized_ _Rel._ _Ratio_ _(Ref.)_  - 1.00 _×_ 1.18 _×_ 1.16 _×_ 1.20 _×_ 1.43 _×_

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

