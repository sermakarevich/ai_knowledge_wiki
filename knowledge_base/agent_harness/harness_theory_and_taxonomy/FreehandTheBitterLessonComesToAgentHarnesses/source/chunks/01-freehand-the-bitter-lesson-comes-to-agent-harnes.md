# **Freehand: The Bitter Lesson** **Comes to Agent Harnesses**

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
