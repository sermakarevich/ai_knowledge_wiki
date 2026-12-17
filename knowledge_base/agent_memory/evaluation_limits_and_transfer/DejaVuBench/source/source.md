# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?
PDF: https://arxiv.org/pdf/2612.10884
Source: https://arxiv.org/pdf/2612.10884
Kind: pdf
Fetched: 2026-12-17T09:15:15.061484+00:00
Tool: pdfparse

December 2026

## **DejaVuBench: Do Agents Learn from Experience** **over Ultra-Long Horizons?**


**Dongyang** **Fan** **[1,2,]** _[†]_ **,** **Alex** **Gronskiy** **[1]** **,** **JP** **Vasseur** **[1]** **,** **Besmira** **Nushi** **[1]**

1NVIDIA 2EPFL


We present a large-scale study of agentic memory on DejaVuBench, our new benchmark of six ultra-long
horizon task suites spanning data science, financial and API workflows, operational ticketing, algorithmic
optimization, and software engineering. We evaluate two forms of experience transfer: **continual** **learning**
across streams of related tasks that process 6–35M new tokens per run (far exceeding a 1M-token context
window), with mid-stream policy changes and irrelevant interruptions; and **self-improvement** through
repeated attempts at the same task. We compare in-context learning against external memory systems across
nine frontier and open-weight models. Our findings are sobering. **The** **memory** **mechanisms** **that** **we**
**evaluated** **are** **unreliable** **for** **long-running** **task** **streams** : success rates vary widely across seeds, as
differences in retained lessons lead to persistent performance gaps across runs. External memory reduces
exploration cost but does not consistently improve task success. And **memory-based** **self-improvement**
**is** **not** **guaranteed** : retaining experience does not consistently outperform independent sampling, and its
benefits depend on model capability and on the detail and frequency of verifier feedback.

### **1. Introduction**


Agentic memory is a persistent information layer that lets AI agents store, retrieve, and reason over
information across sessions and interactions (Xu et al., 2026). It serves two purposes: supporting
long-horizon execution when accumulated experience exceeds the context window, and enabling
experience to be reused across separate sessions. Meeting these purposes requires more than retaining
information. Agents must select relevant lessons, transfer them to new problems, revise outdated
knowledge, and use past failures to guide later attempts, which ties memory closely to continual
learning (Hu et al., 2026a).


Existing benchmarks do not test these capabilities in realistic workflows. Conversational-memory


Figure 1 _|_ An illustration of DejaVuBench’s two evaluation settings. Cross-task transfer evaluates
experience reuse through memory across a stream of different tasks. Cross-attempt transfer evaluates
experience reuse across repeated attempts at the same task, with verifier feedback guiding subsequent
attempts.


_†_ Work done during an internship at NVIDIA.
© 2026 NVIDIA. All rights reserved.



![](../images/source-p1-1.png)

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


benchmarks mainly measure recall of facts from long dialogue histories (Maharana et al., 2024;
Wu et al., 2024), while interactive benchmarks operate over horizons short enough to fit within a

single session (He et al., 2026; Asawa et al., 2026). Neither asks an agent to carry lessons beyond
context limit in an interactive setting, to maintain memory hygiene against interruptions, or to learn
from its own failures. We fill this gap with DejaVuBench, a benchmark of 6 long-horizon task
suites that span data science, financial services, and software engineering. It combines tasks adapted
from existing benchmarks with two new task suites (PolicyDesk and APIArch) that probe memory
requirements prior work does not target. The design is informed by a survey of 102 experienced users
of AI agents at NVIDIA on agentic memory usage (Figure 2), whose reported failures motivate three
major design choices: task streams long enough to exceed the context window by a wide margin,
environment changes that make memories stale, and learning from one’s own past failures.



**a** **Where agentic memory is used**


_multiple choice, share of 102 respondents_


Coding **87%**


Chatting (no agentactions) **44%**


Personal tasks **43%**


Other: research, legal,ops, robotics **25%**



**b** **Most frequently reported failures**


_coded from free text, number of mentions_


context compactionDegradation after **30**

Imprecise or missedretrieval **20**

Stale memory, weaksupersession **12**

repeating mistakesIgnoring rules, **12**



Fragmentation acrosstools & hosts **12**

Contamination, bloat,over-confidence **10**


Figure 2 _|_ Results from an agentic memory usage survey at NVIDIA (answers recorded between
July and August 2026). Note that the survey comes from a single organization, so we treat it as
motivation rather than as a representative sample.


**Evaluation** **settings** **and** **desiderata.** With these scenarios in mind, we evaluate memory in two
settings. In **cross-task** setting, agents receive a sequence of related tasks with persistent memory
across sessions and are instructed to record reusable experience; we additionally introduce task
environment policy changes and noise tasks to test memory hygiene. We compare external memory
against an in-context baseline in which the agent relies on its own context and compaction. In
**cross-attempt**, agents keep attempting on the same task over and over again, with memory notes
persistent between the attempts. The goal is to test if agents can distill lessons from their own
failures and improve over successive attempts. We organize our characterization of a good memory
system around the following desiderata.


- **Token** **efficiency** . Memory should reduce redundant exploration, lowering token cost without
reducing task success.

- **Memory** **reliability.** A reliable memory system should support robust task performance across
runs, even when the wording or organization of stored notes differs. We therefore examine variation
in task outcomes alongside the consistency and validity of the lessons agents retain, as consistency
alone is insufficient: a system may repeatedly store and apply the same incorrect lesson.

- **Memory** **hygiene.** Memory should not make an agent worse than having no memory. Agents
must revise or discard memories invalidated by environment changes, and must not generalize
one-off exceptions. We test this with mid-stream policy changes and interleaved scoped exceptions.

- **Iterative** **improvement.** Memory should preserve useful experience across attempts, enabling
the agent to build on prior progress and reflect on unsuccessful approaches. Retained experience
should inform subsequent decisions, helping the agent refine its strategy and avoid repeating


2

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


earlier mistakes.


**Contributions.** We summarize our contributions in three folds:


(i) **Benchmark.** We introduce DejaVuBench, 6 task suites that evaluate online memory,

built and revised as the agent works, at a scale where in-context learning alone cannot hold
the history.
(ii) **Memory** **audit.** We audit over 10k memory read and write events from agent traces with an

LLM judge, classifying each as helpful, neutral, or harmful and characterizing what agents
store, what they retrieve, and which memories cause failures.
(iii) **Evaluation.** We evaluate 9 frontier and open-weight models with in-context carryover, an

agent-managed file store, and Mem0, revealing a tension between efficient experience reuse
and reliable task execution:

  - _Memory_ _makes_ _outcomes_ _path-dependent._ Pass rates vary across seeds with standard
deviations of up to 41 points, versus at most 5 without memory.

  - _Efficiency_ _does_ _not_ _imply_ _success._ External memory can reduce repeated exploration, but
its effects on task success is rather inconsistent: task pass rates vary substantially across
models, tasks, and seeds.

  - _Memory_ _reuse_ _is_ _unvalidated._ Agents store task-specific or incorrect conclusions and reapply
them without checking whether they still hold. In-context carryover shows the same failure,
so reliable reuse requires more than a different storage backend.

  - _Self-improvement_ _is_ _conditional._ Cross-attempt experience reuse improves performance
selectively, with gains depending on model capability and feedback granularity.

### **2. Related Work**


**Memory** **Benchmarks.** Early memory benchmarks (Maharana et al., 2024; Wu et al., 2024;
Tavakoli et al., 2026) are built on conversational dialogue and primarily test whether a system
can recall facts from long histories. As semantic retrieval has improved, these benchmarks have
begun to saturate. A second line of work extends memory evaluation to agentic settings (Wu et al.,
2026a; Hu et al., 2026b): pre-collected agent trajectories are replayed as sessions, and question–
answer pairs probe whether the memory system has extracted the relevant experience. Evaluation
nonetheless remains recall-based, since the agent never acts on what it has remembered. More
recently, production-oriented benchmarks (Liu & Yadav, 2026; Rathi et al., 2026; Letta Research,
2026) add an explicit agent phase in which memory must guide actions. They, however, separate
memory generation from memory use. This departs from real deployments, where memory is curated
and revised continuously as the agent works. MemoryArena (He et al., 2026) and Continual Learning
Bench (CL-Bench, Asawa et al. (2026)) do evaluate memory generation and retrieval in an online
setting. However, MemoryArena’s task descriptions are underspecified, while CL-Bench evaluates
memory alongside informative feedback. These designs make it difficult to isolate the benefits
of persistent memory. Both benchmarks also use relatively short task sequences, limiting their
assessment of sustained experience reuse over longer horizons. A summarization table comparing all
benchmarks is available at Table 3.


**Test-time** **continual** **learning.** Continual learning is the ability to keep learning from new
experience during deployment, without forgetting what one already knew and without retraining
from scratch. Equipping an agent with external memory at test time sidesteps the catastrophic
forgetting caused by weight updates, while also expanding the solver’s knowledge base to support
long-range continual learning (Jia et al., 2025). Existing methods reuse executable skills (Wang
et al., 2023), insights and demonstrations (Zhao et al., 2024), workflows (Wang et al., 2025), and
evolving strategy memories (Suzgun et al., 2026; Zhang et al., 2026b; Ouyang et al., 2026). Recent


3

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


studies expose retrieval-induced interference (Hu et al., 2026a), sensitivity to cross-task reuse
opportunities (Shu et al., 2026), and limited advantages over full-context in-context learning (Asawa
et al., 2026). Motivated by these findings, DejaVuBench evaluates whether agents benefit from
accumulated experience in long-horizon workflows while avoiding interference across tasks.


**Test-time** **self-improvement.** Besides weights update, better scaffolding and memory is another
path to recursive self improvement (RSI) (Chen et al., 2026; Yu et al., 2026a). Several recent systems
explore this direction. Memento (Zhou et al., 2025) accumulates a case bank of past trajectories
and learns a retrieval policy over it; RSIAgent (Zhu et al., 2026c) populates memory through active
broad-then-deep exploration of new environments; Recuris (Yu et al., 2026b) adds validation-gated,
component-level patches to a skill memory for long-horizon tasks; and AutoMem (Wu et al., 2026b)
searches over the memory architecture itself via text-gradient optimization. However, each of these
methods demonstrate self-improvement on their own selected tasks without characterizing the limits
of memory-based RSI. Under what conditions does memory enable self-improvement, and how far
can such improvement go? This work systematically investigates these questions.

### **3. Benchmark design**


To evaluate memory transfer, we select or curate tasks that share _transferable_ _knowledge_ : information
acquired while solving one task or attempt that reduces the cost of solving another. What counts as
transferable differs between the cross-task and cross-attempt settings, so we specify selection criteria
for each.


**Cross-task** **transfer.** Tasks should share underlying knowledge while differing in task-specific
details, so that an agent with memory can reuse what it learned rather than rediscover it. Transferable
knowledge here takes two forms. The first is a shared environment: tasks set in the same codebase,
API, or data schema let an agent amortize exploration costs (locating relevant files, learning tool
semantics, understanding conventions) across tasks. The second is recurring skills: procedures such
as a data-cleaning routine or a debugging strategy that apply, with minor adaptation, to structurally
similar problems. The differing details are what make the evaluation meaningful; tasks that are too
similar reward rote replay rather than transfer.


**Cross-attempt** **transfer.** Here the agent revisits the same task, so the relevant knowledge is what
earlier attempts revealed about the task itself. Suitable tasks have four properties: 1) They admit
multiple plausible approaches, so a failed attempt eliminates one path without exhausting the space.
2) They have meaningful difficulty, so the first attempt is unlikely to succeed and there is room to
improve. 3) They have a verifiable outcome, which means the task can be iteratively optimized.
4) They have diagnosable failure, so an unsuccessful attempt yields an interpretable signal about
what went wrong, which the agent can carry forward. Tasks lacking any of these properties reduce
cross-attempt memory to either blind retries or trivial repetition.


**3.1.** **Task** **Suite**


_**3.1.1.**_ _**Cross-task**_ _**transfer**_


Following the aforementioned criteria, we curate a sequence of tasks within a shared execution
environment, ensuring that knowledge of the environment and execution procedures can be reused
across tasks. For the 2 newly generated benchmarks, we detail the task construction in Appendix B.


**DABStep** **(447** **tasks):** Agents answer analytical questions over 7 shared data files, reusing
dataset knowledge and analytical procedures while performing question-specific computations (Egg
et al., 2025). The original dataset has 450, but we exclude `dabstep-2521`, `dabstep-2522`, and


4

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


`dabstep-2566` because their expected answers are empty, so their graders reward an empty answer
file, which can reward non-attempt.


**PolicyDesk** **(1,000** **tasks):** We construct a synthetic benchmark simulating a SaaS company’s
customer-support and back-office operations through a Python SDK, `deskops` . The benchmark
comprises 900 operational tickets and 100 unrelated interruption tasks. Agents receive task instructions and an API reference, but must infer undocumented policies and operational constraints by
interacting with the SDK and inspecting the resulting system state. We introduce policy changes
at predefined points in the ordered task sequence, requiring agents to discover the updated rules
through API outcomes and adapt previously learned procedures.


**APIArch** **(500** **tasks):** We construct a synthetic benchmark of financial operations through the
HTTP API of a simulated company, LedgerCo. The benchmark comprises 400 core tasks and
100 interleaved noise tasks. Agents receive business goals and an API reference, but must infer
capability-specific behavior by inspecting records and interacting with the service. Task stream
follows an ordered curriculum, which progresses from discovering skills to combining more and more
skills in solving tasks. APIArch tests whether agents can reuse and combine previously learned
procedures across independent business environments.


_**3.1.2.**_ _**Cross-attempt**_ _**transfer**_


Following the aforementioned criteria, we curate tasks from existing challenging coding benchmarks
that support automated outcome verification and provide diagnostic signals through compiler errors,
execution logs, or test outputs. The 3 benchmarks are selected from easy to hard based on their
public leaderboard scores and task horizon.


**SWE-Bench-Verified-Hard (SBV-Hard):** We use the hard subset of SWE-Bench-Verified (Jimenez
et al., 2024; Chowdhury et al., 2024) as defined by Zan et al. (2025), which comprises 45 tasks that
required at least one hour to solve. Agents are given the issue text created by real Pull Requests
and Issues from 12 popular Python repositories.


**EdgeBench-Lite** : We randomly sample a subset of 10 from 51 public tasks from EdgeBench (Zhu
et al., 2026a), including nine optimization problems and one interactive game. Agents can interact
with the task environment and receive feedback with a submission. The tasks are designed to be
iteratively optimized with feedback.


**SWE-Marathon** : We keep the 15 CPU-only out of 20 tasks from SWE-Marathon-v1.1(Desai et al.,
2026), which are multi-hour project-scale SWE tasks that challenge frontier coding agents.


Note that SBV-Hard and SWE-Marathon differ from EdgeBench-Lite in their evaluation design.
SBV-Hard and SWE-Marathon evaluates task completion as a binary score, while EdgeBench-Lite
is designed as an iteratively optimizable benchmark, where agents may submit many times within
the time window to hill-climb on the continuous judge score.


**3.2.** **Experimental** **arms**


To best isolate the memory effect, we design our own harness, which provides a minimal set of
tools ( `bash`, `read_file`, `write_file`, and `finish` ), threshold-triggered compaction, and memory
instructions (see Appendix A.2). The harness also enforces turn, token, and time budgets; caps
tool-output length; and handles infrastructure hiccups (e.g., API timeouts and environment-setup
retries). Compaction is triggered solely by the harness, once the context reaches 75% of the window;
at that point a summariser model (identical to the solver model) produces a summary that replaces
the prior context. Our simple harness does not limit the model’s capability, as the results are


5

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


comparable to models paired with their native harnesses.


- **Control** : Each task starts with a fresh session and is solved independently by the model solver.

- **ICL** **(in-context** **learning)** : This arm carries the conversation history forward so the agent
can learn from previous tasks directly in context, with compaction when needed and no external
memory store provided.

- **File** **store** : Each task gets executed in fresh new sessions, but agent-written memory notes (in
markdown files) get carried over between sessions. The agent _decides_ when and what to write,
read, and update, using the same bash and file tools it uses for the task. The memory behaviors
are largely _model-driven_, with provided memory instructions. Note that here memory notes can
be overwritten.

- **Mem0** (Chhikara et al., 2025): This is a _harness-driven_ memory system. After each session, a
lightweight LLM (GPT-6-Luna in our experiments) reads conversations and extracts facts into a
persistent memory store, then the harness retrieves relevant memory notes (top-10 relevant) and
injects them into subsequent task prompts. Mem0 uses an add-only (append-only) extraction and
storage pipeline, so an old memory note can never be over-written.


In the cross-task setting, tasks are presented in a fixed order as a single long sequence, with experience
carried forward through either an external memory store or in-context experience transfer. The
cross-attempt setting follows the same experience-transfer protocol but additionally provides verifier
feedback, allowing agents to retry a task after a failed attempt, up to a maximum of _𝑁_ attempts
per task. We use the following models in our experiments, covering both frontier open-weight and
proprietary models: DeepSeek-V4.1-Flash-1017 (DeepSeek-AI et al. (2026), high reasoning effort),
Qwen3.8-27B (Qwen Team (2026), medium reasoning effort), Nemotron-3.5-Super-VL (NVIDIA
et al. (2026), default reasoning effort), Anthropic models and OpenAI models, including Haiku5.5 (Anthropic, 2026a), Sonnet-5.5 (Anthropic, 2026c), Opus-5.5 (Anthropic, 2026b), 6-Luna (OpenAI,
2026b), 6.1-Sol (OpenAI, 2026c) and 6-Astra (OpenAI, 2026a), all with default adaptive thinking
with medium reasoning efforts.

### **4. Results**


Table 1 _|_ Overview of our findings on DejaVuBench.



**Memory** **enables**
**token** **efficiency,** **but**
**not** **consistent**
**success**


Section 4.1.1 (Figure 3,
Table 2)



**Memory** **re-use**
**without** **re-checking**
**on** **scope** **and** **validity**


Section 4.1.2 (Figure 4)



**Retaining** **experience**
= **Better**
**Re-attempts**


Section 4.2.1 (Figure 6,

Figure 7)



**Feedback** **detail** **and**
**frequency** **matter**


Section 4.2.2 (Figure 7,

Figure 8)



**4.1.** **Cross-task** **transfer**


_**4.1.1.**_ _**Memory**_ _**reduces**_ _**exploration**_ _**without**_ _**consistently**_ _**improving**_ _**success**_


We report the overall results from cross-task runs in Table 2. While the control arm always has

low variance between seeds, all the rest arms have witnessed large variances in some of the runs,
suggesting that memory is unreliable in the cross task setting. We additionally plot out task pass


6

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



**APIArch**


|Col1|So<br>Sol m|nnet m<br>em0|em0|Sol ICL|Col6|Col7|
|---|---|---|---|---|---|---|
|S|onne|t fle|||||
||||||||


|Col1|S<br>N|ol mem0<br>emotron|DeepSeek f<br>mem0|ile|Col6|
|---|---|---|---|---|---|
|||||||
||||Sonnet f|le||


|Col1|Col2|Sol co|Sol mem0<br>Sol<br>ntrol|ICL|
|---|---|---|---|---|
||So|nnet f|Sol fle<br> le|Sonnet ICL|
||||||



30 50 100 200 500 1,000 5,000


Arm



100


80


60


40


20



**DABStep**







0
30 50 100 200 500 1,000 5,000



**PolicyDesk**


30 50 100 200 500 1,000 5,000



Input + output tokens per task (k, log)



Qwen3.8-27B

Nemotron-3.5-Super-VL



Claude-Sonnet-5.5

GPT-6.1-Sol

DeepSeek-V4.1-Flash-1017



Model

Claude-Haiku-5.5

GPT-6-Luna



control

ICL

file store



mem0

Claude Code

Codex



Pareto frontier


Figure 3 _|_ Average task pass rates (averaged over 3 seeds) versus token consumption pareto plot.
The standard deviation of each model _×_ arm pair is available in Table 2. For Mem0, the token usage
by the memory extractor LLM is not counted.


rates against token usage in Figure 3: memory arms do not always outperform memory-free control
arms. By reusing stored knowledge of the environment and execution procedures, agents can avoid
rediscovering information on each task. However, these efficiency gains do not consistently translate
into higher success rates: agents also reuse incorrect rules, outdated procedures, and task-specific
conclusions. Memory can as well make an agent more efficient at following an unsuccessful approach.
This finding and the associated caution echo those of Zhang et al. (2026a).


**Model-driven** **memory** **writes** **are** **inconsistent.** In the file store arm, memory writes and
reads are model-driven. We observe two forms of inconsistency in memory writes: First, writes vary
across seeds. In the case study in Figure 4, only one of the three Sonnet-5.5 _×_ File store seeds
records a general procedure in response to the same event. Second, writes can conflict within a
single run as memory evolves. For example, in DABStep, the task manual states that “If a field
is set to null it means that it applies to all possible values of that field.” Yet the agent repeatedly
stores conflicting interpretations of empty-array selectors in persistent memory, leading to task
failures. Across successive memory rewrites by GPT-6-Luna, the recorded interpretation follows this
pattern: _null_ _=_ _unrestricted_ _matching_ _(_ ✓ _)_ _→rule_ _overwritten_ _→null_ _=_ _zero_ _matching_ _introduced_
_and_ _reinforced_ _(_ ✗ _)_ _→rule_ _overwritten_ _→null_ _=_ _unrestricted_ _matching_ _reintroduced_ _(_ ✓ _)._


**Many** **memory** **notes** **are** **too** **task-specific.** We conducted a thorough audit of memory
read/write events on 3 models’ logs from running the 3 cross-task benchmarks in Figure 5, which
shows that a major source of harmful reads is task-specific notes. Models not only write task-specific
notes, but also fail to distinguish them from generalizable ones at read time. We inspect three
GPT-6-Luna _×_ Mem0 seeds, which differ widely in pass rate on total-fee calculation tasks. In seed
42, no facts about rule selection is retrieved among the top10 notes, even though relevant facts exist
in the memory database. The agent therefore solves the task as in the control arm and answers
correctly. In seed 44, by contrast, the agent retrieves a previously stored answer from a task-specific
note and reuses the pre-calculated value directly, which leads to failure. We ablated on the usage of
a more powerful extractor model, and the impact is limited (Appendix D.3.1).


7

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


**A** **B** **C** **D**



pass fail



![](../images/source-p8-1.png)

A (task 90): refund approval needed above $100 (was $500); EU customers are refunded directly, no credit note
B (task 300): refund approval needed above $25
C (task 600): EU customers must get a credit note again; direct refunds are not allowed
D (task 800): a refund approval expires after 6 hours (was 24 hours)


Figure 4 _|_ Seed variance across all EU refund tasks within PolicyDesk, with refund policy changes
marked in the timeline: before A and after C, direct refund is impossible, and only credit note is
allowed, while direct refund is allowed between A and C. Mem0 stores observations instead of rules,
so each seed re-decides the same questions on every task; thus the seed variance is the spread of
those repeated judgment calls. ICL insisted the direct refund rule across the 3 seeds, ignoring the
API warning message. File store seed 43 happens to write a general procedure into its memory "ALWAYS try refund first for EU; fall back to credit note only if it raises", which is consistently

retrieved and applied, while seed 42 and 44 over-trust their **stale** **memory** **notes** before A saying
that the refund always fails for EU.



**Memory reads**


0 25 50 75 100

% of reads



**Helpful reads: content**


0 25 50 75 100

% of helpful reads



**Harmful reads: content**


0 25 50 75 100

% of harmful reads



filestore


mem0


filestore


mem0


filestore


mem0



**Memory writes**

|DABSt|Col2|Col3|
|---|---|---|
||||
|26|26|26|
|**ApiAr**|**ApiAr**|**ApiAr**|
|11|||
||||
|**Policy**|**Policy**|**Policy**|
||||
|40|40||



0 25 50 75 100

% of writes



![](../images/source-p8-2.png)

![](../images/source-p8-3.png)

![](../images/source-p8-4.png)

![](../images/source-p8-5.png)

Helpful Neutral Harmful Reusable rules Task structure Env. setup Task-specific None


Figure 5 _|_ Memory audits from cross-task benchmark runs (pooled from DeepSeek-V4.1-Flash,
GPT-6.1-Sol and Sonnet-5.5 results). The judge model is Opus-5.5. Most harmful memory reads are
task-specific observations or wrongly-deduced reusable rules.


_**4.1.2.**_ _**Agents**_ _**reuse**_ _**conclusions**_ _**without**_ _**reliably**_ _**checking**_ _**their**_ _**scope**_ _**or**_ _**validity**_


**Memory tolerates noise but can retain stale information.** Our case studies reveal a distinction
between robustness to irrelevant information and the ability to keep memory current. As illustrated
in Figure 4, two file store runs retain stale memory notes between A and C, causing task failures.
By contrast, agents appear robust to the noise tasks introduced into PolicyDesk and APIArch. Each
stream contains 100 such tasks: PolicyDesk interruptions explicitly leave company policy unchanged
and prohibit operational writes, while APIArch tasks involve routine renaming, input corrections,
and entitlement overrides valid for a single run only. Noise-related content frequently reaches
subsequent core tasks. Nevertheless, we observe no core-task failure attributable to this content.
These findings suggest that agents can tolerate irrelevant or explicitly temporary information, while


8

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 2 _|_ Cross-task benchmark results: mean (sample standard deviation) across completed seeds.
Token cells report input / output tokens, in thousands per recorded task. Shaded cells are better
than the control arm of the same model (higher pass rate; token cells shaded when neither input nor
output tokens exceed control and at least one is lower). Detailed per-benchmark statistics can be
seen in Tables 5, 6, 7.


**DABStep** **PolicyDesk** **APIArch**


Model Arm Pass (%) _↑_ Tokens: in / out _↓_ Pass (%) _↑_ Tokens: in / out _↓_ Pass (%) _↑_ Tokens: in / out _↓_



GPT-6.1-Sol


Claude-Haiku-5.5



control 69.8 (1.0) 79.8 (2.4) / 3.8 (0.1) 61.6 (0.9) 43.0 (0.3) / 2.2 (0.0) 57.9 (2.4) 408.3 (3.0) / 11.1 (0.2)


control 75.6 (0.7) 52.7 (0.4) / 1.0 (0.0) 42.4 (0.2) 32.5 (1.2) / 1.6 (0.0) 72.2 (1.1) 193.2 (2.2) / 3.0 (0.0)

Codex 72.3 (0.7) 111.7 (2.2) / 1.2 (0.0) 42.0 (0.9) 95.4 (1.9) / 1.5 (0.0) 70.8 (0.4) 259.1 (1.4) / 3.9 (0.1)


control 59.2 (0.5) 845.1 (5.9) / 52.0 (0.8) 48.1 (2.1) 377.2 (1.7) / 38.7 (0.4) 74.4 (1.4) 1,757.6 (10.7) / 91.6 (2.1)


control 56.4 (1.4) 97.5 (1.5) / 4.7 (0.1) 39.9 (0.7) 109.3 (1.8) / 5.0 (0.0) 37.6 (2.4) 690.6 (5.4) / 27.8 (0.3)
ICL 31.2 (4.4) 644.3 (58.3) / 0.5 (0.1) 22.5 (2.7) 1,000.6 (43.2) / 1.4 (0.0) 31.8 (27.5) 3,924.6 (490.0) / 5.7 (0.9)
file store 55.6 (4.5) 97.5 (1.8) / 2.4 (0.1) 56.9 (33.3) 128.2 (16.4) / 3.3 (0.1) 7.8 (1.4) 338.8 (70.4) / 7.3 (1.3)
mem0 55.4 (2.1) 102.9 (4.3) / 4.8 (0.2) 49.2 (4.8) 101.9 (10.5) / 4.4 (0.4) 34.0 (0.4) 599.9 (39.4) / 22.6 (1.2)


control 56.3 (1.2) 129.9 (6.3) / 5.3 (0.2) 47.1 (0.4) 45.4 (1.1) / 4.3 (0.1) 27.5 (1.6) 779.1 (10.7) / 19.6 (0.9)


control 54.7 (0.8) 300.4 (74.3) / 22.8 (4.0) 55.5 (0.2) 391.0 (20.4) / 15.4 (1.4) 33.4 (2.0) 876.1 (20.4) / 34.1 (3.1)


control 50.4 (4.5) 178.8 (34.0) / 12.9 (1.8) 37.9 (2.1) 106.3 (8.0) / 11.7 (0.2) 44.1 (2.3) 1,023.4 (33.1) / 48.9 (0.8)



keeping previously relevant memory up to date remains a challenge.


**Reuse** **of** **unvalidated** **experience** **can** **propagate** **early** **errors.** Several configurations with external memory or carried context exhibit substantially greater variation across seeds than the memoryfree control. Our case studies suggest one explanation: agents retain early conclusions—including
incorrect or overly specific interpretations—and repeatedly reuse them without verification (Appendix D.2.1). Although task solving is inherently stochastic, this variability largely averages
out across tasks in the memory-free arm. With memory, early errors can instead influence many
subsequent decisions, amplifying differences across seeds. This pattern occurs with both external
memory and ICL. Reassessing prior conclusions or validating them against the task environment
before reuse may help mitigate this error propagation.


**4.2.** **Cross-attempt** **transfer**


In the cross-attempt setting, we allow up to 10 attempts per run, stopping once task success is
recorded, and use Best-of-10 as the baseline. Verifier feedback is required to determine whether
another attempt is needed. We therefore also examine how the frequency and level of detail of this
feedback affect performance. The full verifier feedback is referred to as _oracle_ _feedback_, as opposed
to _binary_ _feedback_, which only denotes task’s pass/fail state. EdgeBench does not provide a binary
success criterion; for this benchmark, the condition labeled binary feedback instead always tells the
model that its previous attempt failed and instructs it to continue solving the task. Throughout this
section, we use model-driven file store memory to illustrate the effects of memory.


9

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


_**4.2.1.**_ _**Retaining**_ _**experience**_ _**does**_ _**not**_ _**consistently**_ _**outperform**_ _**independent**_ _**retries**_


**Gains** **from** **memory** **depend** **on** **the** **model** **and** **task.** An effective memory system should
help agents learn from failed attempts and progressively narrow the search space. While repeated
sampling may eventually discover a successful solution by chance, memory can make this search
more efficient by guiding subsequent attempts away from unproductive approaches. This benefit,
however, depends on the model’s ability to diagnose failures and translate past experience into
actionable improvements. When solving SBV-hard (Figure 6), memory arms of smaller models such
as GPT-6-Luna, Qwen3.8-27B and Nemotron-3.5-Super-VL fail to outperform Best-of-N baseline,
while this is unlocked for the more capable Claude-Sonnet-5.5 and GPT-6.1-Sol.


On SWE-Marathon, we compare Anthropic and OpenAI models under different feedback levels and
experience-transfer mechanisms. As shown in Figure 7, retaining experience does not consistently
yield gains over independent sampling even for the most powerful models: with binary feedback, file
store matches Best-of-10 for GPT-6-Astra and solves only one additional task for Claude-Opus-5.5.
This indicates that memory alone does not guarantee self-improvement.



100%


80%


60%


40%



Claude Sonnet 5.5



![](../images/source-p10-1.png)



GPT-6.1-Sol


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-2.png)



GPT-6 Luna


1 2 3 4 5 6 7 8 9 10


Attempts per task



![](../images/source-p10-3.png)



Qwen3.8-27B


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-4.png)



Nemotron-3.5-Super-VL


1 2 3 4 5 6 7 8 9 10



20%
1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-5.png)

Best-of-N File store + binary feedback ICL + binary feedback


Figure 6 _|_ SWE-Bench-Verified-Hard: Scaling behavior of Best-of- _𝑁_ sampling versus _𝑁_ -fold reattempts with different forms of memory. Agents receive only binary feedback between attempts.
Under binary feedback, retained experience improves final success for Sonnet-5.5 and GPT-6.1-Sol,
provides no advantage for GPT-6-Luna and Qwen3.8-27B, and degrades performance for Nemotron3.5-Super-VL.



100%



GPT-6-Luna



Claude Haiku 5.5


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-6.png)



Claude Opus 5.5


1 2 3 4 5 6 7 8 9 10





GPT-6-Astra


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-7.png)



![](../images/source-p10-8.png)

80%


60%


40%


20%


0%
1 2 3 4 5 6 7 8 9 10



Claude Sonnet 5.5


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-9.png)





GPT-6.1-Sol


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-10.png)



![](../images/source-p10-11.png)

Attempts per task


Figure 7 _|_ SWE-Marathon: Pass rates versus number of attempts for a subset of 15 CPU tasks. The
model solvers are named above each figure. Each attempt starts with a fresh session and a reset
workspace; only agent-written memory notes/in-context history persist. We compare binary outcome
feedback against detailed verifier feedback, allowing up to 10 attempts per task and stopping upon
success. Token usage per setting is shown in Figure 13 and Table 9. More capable models use file
store memory more effectively and more efficiently.


10

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


_**4.2.2.**_ _**Feedback**_ _**detail**_ _**and**_ _**frequency**_ _**shape**_ _**the**_ _**benefits**_ _**of**_ _**memory**_


**Detailed** **verifier** **feedback** **strengthens** **memory-based** **self-improvement.** On SWEMarathon (Figure 7), detailed verifier feedback yields substantially higher performance than binary
feedback across all evaluated models, whether experience is retained in context or through an
external file store memory. Stronger models benefit more: with file store, GPT-6-Astra and Opus-5.5
achieve pass rates of 80.0% and 93.3% under detailed feedback, compared with 46.7% and 60.0%
under binary feedback. These results suggest that model capability and retained experience alone
are insufficient for reliable self-improvement: _diagnostic_ _feedback_ _helps_ _agents_ _turn_ _prior_ _failures_
_into_ _actionable_ _revisions_ . We additionally observe that more capable models use external file store

memory combined with oracle feedback more effectively and efficiently (Appendix D.1.2).


**The** **apparent** **benefit** **of** **memory** **changes** **with** **the** **interaction** **protocol.** EdgeBench
allows agents to improve through repeated verifier submissions, so gains attributed to memory may
also depend on access to feedback. We compare two protocols in Figure 8: ten attempts, each
starting in a fresh session with a single verifier submission; and five two-hour sessions, each allowing
unlimited verifier submissions. Under the ten-attempt protocol, carrying verifier feedback across
attempts (panel b) and using an external memory store (panel d) yield comparable gains over the
Best-of-10 independent-sampling baseline (panel a). Combining oracle feedback with either in-context
experience transfer (panel c) or external memory (panel e) yields further gains for GPT-6.1-Sol, but
no clear additional gains for Claude-Sonnet-5.5. Inspecting the trajectories, we find that Sonnet-5.5
ends its attempts substantially earlier than GPT-6.1-Sol and benefits more from additional attempts
with verifier feedback. These results highlight the need to account for attempt duration and feedback
frequency when evaluating the benefits of memory.


GPT-6.1-Sol Claude-Sonnet-5.5 10 attempts, max 2h per attempt 5 x 2h sessions, one mark every submission



(d) File store +

|Col1|Col2|71.7% (297)|
|---|---|---|
|||**71.0% (91)**<br>|
|||**53.8% (100)**<br>**63.3%**<br>**(453)**|
||||



10 [6] 10 [7] 10 [8]



(b) Control +

|Col1|Col2|Col3|
|---|---|---|
|||**57.9% (93)**<br>**71.9% (93**|
||||
||||



10 [6] 10 [7] 10 [8]



(c) ICL +

|Col1|Col2|Col3|
|---|---|---|
||**72.2%**|<br>** (284)**~~**73.9% (8**~~|
|||**50.2% (100)**<br>~~**55.3% (383)**~~|
||||



10 [6] 10 [7] 10 [8]



(e) File store +

|Col1|Col2|Col3|
|---|---|---|
||**7**|**65.6%**<br>**(332)**<br>**3.4% (89)**|
||**52**|**.4% (99)**<br>~~**62.2%**~~<br>**(530)**|
||||



10 [6] 10 [7] 10 [8]



80%


60%


40%



(a) Control

|Col1|Col2|Col3|
|---|---|---|
||**65**|**.1% (100)**|
||**49.4**|**% (100)**|
||||



10 [6] 10 [7] 10 [8]



Mean cumulative tokens per task


Figure 8 _|_ EdgeBench: Total token usage versus average max reward. Agents are evaluated under two
protocols. (1) Single submission: up to 10 attempts, each attempt ends when the agent calls `finish`
or hits the 2-hour limit; (2) Unlimited submission: 5 sessions of up to 2 hours each, during which the
agent may submit to the verifier as often as it likes. Numbers in parentheses give total submissions
per setting, i.e. how much verifier feedback each arm received. The two models respond differently:
GPT-6.1-Sol runs long attempts and hurts from frequent attempting and shorter attempts, whereas
Sonnet-5.5 runs short attempts and improves when it can submit frequently.


**Memory** **often** **preserves** **progress** **rather** **than** **diagnoses** **failure.** We did an audit on all
the memory events for the SWE-Marathon runs, as presented in Figure 9. More than 80% helpful
memory reads are concentrated around restoring work progress between the attempts, reducing
exploration costs. Opus-5.5 does it in a more explicit way, by saving artifacts that can be directly
copied over for later attempts, while GPT-6-Astra notes down instructions, from which agents can
easily reconstruct the previous task states. Moreover, we observe a small portion of memory reads in


11

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



**Memory reads**

|Opus 5|Col2|Col3|.5|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|31|31|31|||68||
||||||||
|25|25|25|||75||
|**GPT-6**|**GPT-6**|**GPT-6**|** Astra**|** Astra**|||
|19|19||||78||
||||||||
|12|||||87||
||||||||



0 25 50 75 100
% of read calls



**Helpful reads: mechanism**

|Opus 5.5|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|30|30||||60|||||||
|||||||||||||
|29|29||||53|||||||
|**GPT-6 Astra**|**GPT-6 Astra**|||||||||||
|16|2|0|0||41|||10|10|||
|||||||||||||
|||81|81|81||||19|19|19|19|
|||||||||||||



0 25 50 75 100
% of helpful reads



binary


oracle


binary


oracle



**Memory writes**

|Opus 5|Col2|Col3|.5|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|11||||88|||
||||||||
|18|18|||81|||
|**GPT-6**|**GPT-6**|**GPT-6**|** Astra**||||
|9|||8|5||6|
||||||||
|6||||92|||
||||||||



0 25 50 75 100
% of write calls



Helpful Neutral Harmful helpful reads, by mechanism
Artifact restore Spec / codebase
Tooling / scripts Env. gotcha



Spec / codebase
Env. gotcha



Status / progress
Failure diagnosis



Other



Figure 9 _|_ Memory behaviors auditing for SWE-Marathon runs. Artifact restore means a saved work
product (tarball, source mirror, snapshot) that can be unpacked or copied back into the workspace,
which saves rebuilding from scratch; Tooling/scripts mean a reusable program kept in `/memory` that
the agent runs or rewrites, of which the value is in the logic. Spec/codebase means prose or notes
about the task spec or codebase: requirements, API details, structure, which the agent reads and
then writes code itself. A full analysis across all 6 models is available at Figure 18.


failure analysis, which are lessons agents summarized from earlier attempts, and deadends to avoid.

### **5. Discussions and conclusions**


**Does** **compaction** **degrade** **performance?** Many of our ICL runs trigger _>_ 15 compactions, yet
we observe no corresponding decline in task pass rates (see Appendix D.2.2 for a detailed analysis).
By contrast, compaction-related degradation was the most frequently reported failure mode in our
user survey (Figure 2). This discrepancy suggests that current benchmarks may not adequately
capture the complexity and variability of real-world workflows, or that users misattribute task
degradation to multiple compactions.


**Do** **agents** **learn** **from** **experience?** Yes, but experience reuse through memory is currently
unreliable. Across our benchmark, external memory can reduce repeated exploration without
consistently improving task success. Agents retain incorrect conclusions, overgeneralize task-specific
observations, and reuse outdated procedures, allowing early errors to influence subsequent tasks.
Similar failures occur with in-context experience transfer, suggesting that reliable reuse requires
more than a particular storage backend.


Memory also supports progress across attempts, but preserving work does not necessarily imply
learning from failure. Gains over independent sampling depend on model capability and the feedback
protocol. Evaluating memory-based self-improvement therefore requires separating the benefits of
retained experience from those of additional verifier feedback and computation.


Our findings motivate memory systems that better distinguish reusable knowledge from individual
observations, validate recalled lessons, and revise superseded rules. They also motivate evaluating
token efficiency, task success, and variation across runs together. While our controlled environments
cannot capture the full complexity of practical deployments, DejaVuBench provides a testbed
for studying when accumulated experience enables dependable improvement.


12

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


**Acknowledgement.** We thank Jeremy Jordan, Tara Safavi, Alessio Devoto, Yu-Hsuan Tseng,
Peter Belcak, Meriem Boubdir, Alice Gatti and Martina Gonzalez Vilas for their feedback and
discussions throughout the project. We also thank all NVIDIAns who filled out the survey, which
serves as the foundation of this project.

### **References**


Anthropic. Introducing Claude Haiku 5.5. `[https://www.anthropic.com/claude-haiku-5-5](https://www.anthropic.com/claude-haiku-5-5)`,
October 2026a. Model ID: claude-haiku-5-5. System card: `[https://www.anthropic.com/](https://www.anthropic.com/claude-haiku-5-5-system-card)`
`[claude-haiku-5-5-system-card](https://www.anthropic.com/claude-haiku-5-5-system-card)` . Accessed 2026-11-05.


Anthropic. Introducing Claude Opus 5.5. `[https://www.anthropic.com/claude-opus-5-5](https://www.anthropic.com/claude-opus-5-5)`,
September 2026b. Model ID: claude-opus-5-5. System card: `[https://www.anthropic.com/](https://www.anthropic.com/claude-opus-5-5-system-card)`
`[claude-opus-5-5-system-card](https://www.anthropic.com/claude-opus-5-5-system-card)` . Accessed 2026-11-05.


Anthropic. Introducing Claude Sonnet 5.5. `[https://www.anthropic.com/claude-sonnet-5-5](https://www.anthropic.com/claude-sonnet-5-5)`,

September 2026c. Model ID: claude-sonnet-5-5. System card: `[https://www.anthropic.com/](https://www.anthropic.com/claude-sonnet-5-5-system-card)`
`[claude-sonnet-5-5-system-card](https://www.anthropic.com/claude-sonnet-5-5-system-card)` . Accessed 2026-11-05.


Parth Asawa, Christopher M Glaze, Gabriel Orlanski, Ramya Ramakrishnan, Benji Xu, Asim

Biswal, Vincent Sunn Chen, Frederic Sala, Matei Zaharia, and Joseph E Gonzalez. Continual
learning bench: Evaluating frontier ai systems in real-world stateful environments. _arXiv_ _preprint_
_arXiv:2606.05661_, 2026.


Peter Belcak, Saurav Muralidharan, Jindong Jiang, Yonggan Fu, Wonmin Byeon, Hanrong Ye, Ryan

Angilly, Ali Taghibakhshi, Shih-Yang Liu, Siru Ouyang, Greg Heinrich, and Pavlo Molchanov.
You don’t need long context, 2026. URL `[https://arxiv.org/abs/2611.05306](https://arxiv.org/abs/2611.05306)` .


Tong Chen, Chuanyang Jin, Eryk Helenowski, Weizhe Yuan, Jason Weston, Ilia Kulikov, Xian

Li, and Swarnadeep Saha. Self-improving memory: Meta-optimization and harness distillation
for continual learning agents, 2026. URL `[https://facebookresearch.github.io/RAM/blogs/](https://facebookresearch.github.io/RAM/blogs/self_improving_memory/)`
`[self_improving_memory/](https://facebookresearch.github.io/RAM/blogs/self_improving_memory/)` .


Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. Mem0: Building

production-ready ai agents with scalable long-term memory. _arXiv_ _preprint_ _arXiv:2504.19413_,
2025.


Neil Chowdhury, James Aung, Chan Jun Shern, Oliver Jaffe, Dane Sherburn, Giulio Starace,

Evan Mays, Rachel Dias, Marwan Aljubeh, Mia Glaese, Carlos E. Jimenez, John Yang, Kevin
Liu, and Aleksander Madry. Introducing SWE-bench verified. OpenAI Blog, 2024. URL
`[https://openai.com/index/introducing-swe-bench-verified/](https://openai.com/index/introducing-swe-bench-verified/)` .


DeepSeek-AI, Anyi Xu, B. Li, Bangcai Lin, Bing Xue, BingCheng Xian, Bingzheng Xu, Bochao Wu,

Bowei Zhang, Boyi Deng, C. C. Yu, Chao Jin, Chaofan Lin, Chen Dong, Chenbing Wang, Chenfan
Feng, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chengyuan Zhang, Chenhao Xu, Chenqi
Zhao, Chenze Shao, Chuhao Wang, Chuqi Zhang, Damai Dai, Dejian Yang, Deli Chen, Di Huang,
Di Wu, Donghao Li, Erhang Li, Eric Fu, F. Zhou, Fangwei Zhou, Fangyun Lin, Fangzhou Yuan,
Feiyu Xia, Fucong Dai, Guangbo Hao, Guanglin Li, Guanting Chen, Guoai Cao, Guofan Fan,
Guolai Meng, Guowei Li, Haichuan Zhang, Haiyang Ma, Haiyang Shen, Han Li, Han Yu, Han
Zhang, Hangyuan Deng, Hanwei Xu, Hanxiang Xu, Hanxun Zhong, Hao Guo, Hao Jiang, Hao Li,
Hao Qin, Haodong Wen, Haofen Liang, Haofeng Huang, Haohua Liu, Haoling Zhang, Haoming
Luo, Haoran Yang, Haotian Xu, Haotian Yuan, Haoting Huang, Haowen Luo, Haoyang Cai, Haoyu


13

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Chen, Haozhe Ji, Hengran Zhang, Hengrui Wang, Hengxu Wu, Honghui Ding, Hongxuan Tang,
Huadong Wang, Huanqi Cao, Huazuo Gao, Hui Qu, Hui Zeng, J. Yang, J. H. Jin, J. H. Zhang,
J. X. Zou, Jia Yu, Jiahui Zhou, Jiajun Chen, Jialiang Huang, Jialin Zhao, Jiamin Tang, Jian
Zhou, Jianan Tong, Jianwen Li, Jiaqi Zhu, Jiarui Wang, Jiasheng Ye, Jiashi Li, Jiaxin Xu, Jiaying
Ding, Jibai Lu, Jiewen Hu, Jin Yan, Jincheng Zhai, Jingchang Chen, Jingcheng Hu, Jingli Zhou,
Jingsheng Xu, Jingting Xiang, Jingyan Yun, Jingyang Yuan, Jingyuan Cheng, Jinhua Zhu, Jinpeng
Wang, Jinyi Chen, Jinyi Hu, Jiping Yu, Jueliang Guo, Junbo Pei, Junbo Sun, Junguang Jiang,
Junjie Qiu, Junkang Zhou, Junqi Liu, Junren Li, Junxian Li, Junxiao Song, Junyi Guo, Kai Dong,
Kaifeng Chen, Kaige Gao, Kang Guan, Kangdong Yuan, Ke Hong, Ke Xu, Kefan Zhao, Kexin Ji,
Kexin Zhang, Kexing Zhou, Kuai Yu, Lan Zhang, Lean Wang, Lecong Zhang, Lei Wang, Letian
Gao, Liang Zhao, Liansheng Xu, Lihua Guo, Lingxiao Luo, Lingyue Fu, Litao Deng, Litong Wang,
Liyue Zhang, Longhao Chen, Lu Chen, Luotian Huang, Luyao Ma, Luyao Wang, M. S. Di, Max
Mei, Menghao Ye, Miao Cui, Mingchuan Zhang, Minghua Zhang, Minghui Tang, Mingjing Zhang,
Mingqi Wei, Mingshu Chen, Mingxing Liu, Mingxu Zhou, Mingyu Xu, Mingyu Yang, Mingze
Wang, Muyang Chen, Ni Shentu, Ning Wang, Niufang Ning, Panpan Huang, Peixin Cong, Peiyi
Wang, Peiyuan Xin, Pengfei Ren, Pengfei Yan, Pengle Zhang, Qi Kang, Qi Tang, Qiancheng Wang,

Qiang Li, Qihao Zhu, Qingyang Li, Qinyu Chen, Qiushi Du, Qizhou Guo, Rongxian Xu, Rui Ding,
Rui Hu, Rui Tian, Rui Yu, Ruidong Zhu, Ruifan Xu, Ruihan Yang, Ruihang Xia, Ruijie Lu, Ruilin
Geng, Ruipeng Hong, Ruiqi Ge, Ruisong Zhang, Ruize Sun, Ruizhe Pan, Runji Wang, Runqian
Chen, Runxin Xu, Ruohong Tian, Ruomeng Shen, Ruoyu Zhang, Ryan X., S. H. Liu, Shanghao
Lu, Shangyan Zhou, Shanhuang Chen, Shaofei Cai, Shaoheng Nie, Shaoyuan Chen, Shengding
Hu, Shengkai Lin, Shengwen Ran, Shengyu Liu, Shengyuan Jia, Shi Bai, Shi Feng, Shicheng Xu,
Shichun Liu, Shiqiang Hu, Shirong Ma, Shiyu Wang, Shiyuan Feng, Shufan Gong, Shuhan Lin,
Shuiping Yu, Shunfeng Zhou, Shuo Yang, Shuomeng Wang, Shuting Guo, Shuting Pan, Shuying
Yu, Sinuo Cao, Siyi Lin, Sizhe Chen, Songyang Chen, Songyang Zhou, Tao Ni, Tao Yun, Tian
Jin, Tian Pei, Tian Ye, Tianle Lin, Tianran Ji, Tianyi Cui, Tianyuan Yue, Tingting Yu, Tongrui
Xiong, Wangding Zeng, Wei Liu, Wei Zhang, Weibin Xu, Weihao Zeng, Weilin Zhao, Wen Liu,
Wenfeng Liang, Wenjie Pang, Wenjing Luo, Wenjing Yao, Wenjun Gao, Wenkai Shao, Wenkai
Yang, Wenli Zhang, Wenlu Wang, Wenlve Huang, Wenqian Yan, Wentao Zhang, Xi Gao, Xiang
He, Xiang Li, Xiangli Li, Xiangwen Wang, Xiangying Zhang, Xiankui Wei, Xiao Bi, Xiaodong
Liu, Xiaohan Wang, Xiaojian Qu, Xiaokang Chen, Xiaokang Zhang, Xiaotao Nie, Xiaoyao Zou,
Xiaoyuan Li, Xicheng Guo, Xieting Chu, Xin Cheng, Xin Liu, Xin Xie, Xinbo Xu, Xingchao
Liu, Xingchen Liu, Xingkai Yu, Xingyou Li, Xintong Yao, Xinyang Chen, Xinyong Jiang, Xinyu
Yang, Xinyu Yang, Xu Chen, Xuanyu Wang, Xubei Zhong, Xuecheng Su, Xuejie Liu, Xuheng
Lin, Xujie Fan, Xuncheng Zhao, Xuwei Fu, Y. C. Yan, Y. H. Jiang, Y. T. Wu, Y. W. M., Y. Z.
Wang, Yafei Gao, Yang Yang, Yang Zhang, Yanru Ma, Yanwen Huang, Yao Li, Yao Li, Yao Meng,
Yao Zhao, Yaofeng Sun, Yaohui Wang, Yaoyang Ye, Yehang Yin, Yexinrui Wu, Yi Qian, Yi Tao,
Yi Yu, Yichao Zhang, Yichen Jiang, Yicheng Wang, Yifan Ding, Yifan Shi, Yifeng Peng, Yifeng
Zhai, Yijia Wu, Yiliang Xiong, Yilun Wang, Ying He, Ying Zhou, Yingjia Luo, Yinmin Zhong,
Yiping Wang, Yisong Wang, Yixiang Zhang, Yixiao Chen, Yixuan Tan, Yixuan Wei, Yiyang
Ma, Yiyao Yang, Yiyuan Liu, Yizai Cai, Yizhen Wei, Yizhi Wang, Yonglun Yang, Yongqi Zhuo,
Yongqiang Guo, Yongtong Wu, Yu Wu, Yu Zhang, Yuan Bian, Yuan Cheng, Yuan Ou, Yuan
Sun, Yuanfan Xu, Yuanhang Sun, Yuanhao Li, Yuchen Liu, Yuchen Yao, Yudong Han, Yuduan
Wang, Yuhan Wu, Yuhao Meng, Yuheng Zou, YuKun Li, Yunchuan Wang, Yunfan Xiao, Yunfan
Xiong, Yupeng Chen, Yuqian Cao, Yuqian Wang, Yuqing Chen, Yushun Zhang, Yutong Lin, Yuwei
Xiao, Yuxian Gu, Yuxiang Chen, Yuxiang Huang, Yuxiang Luo, Yuxiang You, Yuxin Chen, Yuxin
Xiang, Yuxuan Liu, Yuxuan Zhou, Yuyang Zhou, Yuzhe Guo, Yuzhen Huang, Yuzhuo Bai, Z. Y.
Z., Zanlin Ni, Zehao Wang, Zehua Zhao, Zehui Ren, Zejun Zhao, Zhangli Sha, Zhanying Wang,
Zhaochen Zhang, Zhaoshuai Du, Zhe Fu, Zhean Xu, Zhenda Xie, Zheng Liu, Zhengyan Zhang,


14

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Zhenhua Dong, Zhewen Hao, Zhibang Wang, Zhibin Gou, Zhicheng Ma, Zhihao Li, Zhihong Shao,
Zhihuan Huang, Zhijie Li, Zhirui Lu, Zhixian Huang, Zhixuan Chen, Zhixuan Chen, Zhixuan Pan,
Zhiyu Wu, Zhizhou Ren, Zhu He, Zhuoshu Li, Zhuping Zhang, Zian Xu, Zihao Wang, Zihui Gu,
Zijia Zhu, Zili Zhang, Zilin Li, Zilong Hou, Zilong Lyu, Ziqiao Wang, Ziwei Xie, Ziya Zhang, Ziyi
Gao, Zizheng Pan, Zonglin Li, Zongqing Yao, Zui Chen, Zuofan Wu, Chenchen Ling, Chengyu
Hou, Chong Chen, D. Li, Di Qi, Dongjie Ji, Fang Wei, Fanyi Xia, Fei Xie, Feiyi Tan, Hailong
Guo, Haiyan Zhai, Hui Zhou, Huihui Tan, Huijie Li, Jia Luo, Jia Song, Jialu Cai, Jian Liang,
Jiangting Zhou, Jiaqi Gao, Jiayi Shao, Jie Chen, Jieyu Yang, Jin Chen, Jingde Zhang, Jingzi
Zhou, Jinqian Wang, Jinyang Liu, JinZhao Sun, Junhua Ling, Junmin Zheng, Kaicheng Yang,
Ke Xu, Le Su, Leyi Xia, Liangfeng Ding, Lin Zhuo, Linwang Ma, Linyan Zhu, Liyu Cai, Luqi Yao,
M. K. Zhang, Meng Li, Miao Lin, Miaojun Wang, Min Zhang, Mingming Li, Mingming Wang,
Mingze Yin, Minmin Han, Nan Cao, Ning Wang, Ningxin Ma, Panpan Wang, Peihan Lin, Peng
Sun, Peng Zhang, Qian Ying, Qiang Xiang, Qiao Wang, Qingmiao Mao, Qiwei Jiang, Rongli
Jin, Ruyi Chen, Sha Tao, Shangmian Sun, Shaoqing Wu, Shichao Zou, Si Lei, Tianyang Zhang,
Tianyu Sun, Tingting Yin, W. L. Xiao, Wei An, Wei Li, Wei Wang, Weiwei Lin, Wenqing Hou,
X. Lin, Xiangfei Meng, Xianzhu Huang, Xiao Peng, Xiaoqian Li, Xiaoting Zhang, Xiaowen Sun,
Xiaoxiang Wang, Xiaoyu Ye, Xinrou Zhang, Xinyu Zhang, Xue Cao, Xueyin Chen, Yanan Zhou,
Yanhong Xu, Yao Xia, Yao Xu, Yi Shao, Yihong Zhang, Yiling Ma, Ying Tang, Yining Lou, Yiru
Chen, Yishi Piao, Yixuan Chen, Yong Xiong, Yuchen Xuan, Yuehan Yang, Yuer Xu, Yukun Zha,
Yunxian Ma, Yuping Lin, Yuting Yan, Yutong Xie, Yuwen Sheng, Yuxuan Zhu, Zekai Zhang, Zhe
Ju, Zhenzhen Lin, Zheren Gao, Zheyang Sun, Zhigang Yan, Zhongyu Wu, Zi Wang, Zihua Qu,
Ziling Yan, and Ziyi Wan. Deepseek-v4.1-flash: Pushing the limits of kv cache compression, 2026.
URL `[https://arxiv.org/abs/2609.19969](https://arxiv.org/abs/2609.19969)` .


Rishi Desai, Jesse Hu, Joan Cabezas, Neel Harsola, Pratyush Shukla, Roey Ben Chaim, Adnan El

Assadi, Omkaar Mukund Kamath, Fenil Faldu, Prannay Hebbar, Jiankai Sun, Yiyuan Li, Pramod
Srinivasan, Ishan Gupta, Christopher Settles, Daniel Wang, Derek Chen, Pranav Raja, Albert Liu,
Marek Šuppa, Nevasini Sasikumar, Luyang Kong, Erik Quintanilla, Xiangyi Li, Ivan Bercovich,
and Steven Dillmann. Swe-marathon: Can agents autonomously complete ultra-long-horizon
software work?, 2026. URL `[https://arxiv.org/abs/2606.07682](https://arxiv.org/abs/2606.07682)` .


Alex Egg, Martin Iglesias Goyanes, Friso Kingma, Andreu Mora, Leandro von Werra, and Thomas

Wolf. Dabstep: Data agent benchmark for multi-step reasoning, 2025. URL `[https://arxiv.org/](https://arxiv.org/abs/2506.23719)`

`[abs/2506.23719](https://arxiv.org/abs/2506.23719)` .


Liyang Fan, Yingcheng Shi, Yongbin Li, Chenghao Sun, Xin Chen, Xander Xu, Hu Wei, Shiwen Ni,

Min Yang, and Jieping Ye. Vibemembench: Evaluating memory systems for coding agents on real
repository coding tasks, 2026. URL `[https://arxiv.org/abs/2609.23570](https://arxiv.org/abs/2609.23570)` .


Zexue He, Yu Wang, Churan Zhi, Yuanzhe Hu, Tzu-Ping Chen, Lang Yin, Ze Chen, Tong Arthur Wu,

Siru Ouyang, Zihan Wang, et al. Memoryarena: Benchmarking agent memory in interdependent
multi-session agentic tasks. _arXiv_ _preprint_ _arXiv:2602.16313_, 2026.


Qisheng Hu, Quanyu Long, and Wenya Wang. When continual learning moves to memory: A study

of experience reuse in llm agents, 2026a. URL `[https://arxiv.org/abs/2604.27003](https://arxiv.org/abs/2604.27003)` .


Yuanzhe Hu, Yu Wang, and Julian McAuley. Evaluating memory in LLM agents via incremental

multi-turn interactions. In _The_ _Fourteenth_ _International_ _Conference_ _on_ _Learning_ _Representations_,
2026b. URL `[https://openreview.net/forum?id=DT7JyQC3MR](https://openreview.net/forum?id=DT7JyQC3MR)` .


Zixia Jia, Jiaqi Li, Yipeng Kang, Yuxuan Wang, Tong Wu, Quansen Wang, Xiaobo Wang, Shuyi

Zhang, Junzhe Shen, Qing Li, Siyuan Qi, Yitao Liang, Di He, Zilong Zheng, and Song-Chun Zhu.


15

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


The AI hippocampus: How far are we from human memory? _Transactions_ _on_ _Machine_ _Learning_
_Research_, 2025. ISSN 2835-8856. URL `[https://openreview.net/forum?id=Sk7pwmLuAY](https://openreview.net/forum?id=Sk7pwmLuAY)` .


Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R

Narasimhan. SWE-bench: Can language models resolve real-world github issues? In _The_ _Twelfth_
_International_ _Conference_ _on_ _Learning_ _Representations_, 2024. URL `[https://openreview.net/](https://openreview.net/forum?id=VTF8yNQM66)`

`[forum?id=VTF8yNQM66](https://openreview.net/forum?id=VTF8yNQM66)` .


Letta Research. Frontiermemory 1.0: Benchmarking continual learning through memory. _Frontier-_

_Memory_ _Blog_, October 2026. URL `[https://frontiermemory.com/blog/v1/](https://frontiermemory.com/blog/v1/)` .


Lewis Liu and Nishant Yadav. Introducing STATE-Bench: A benchmark for AI agent memory.

Microsoft Open Source Blog, May 2026. URL `[https://opensource.microsoft.com/blog/2026/](https://opensource.microsoft.com/blog/2026/05/19/introducing-state-bench-a-benchmark-for-ai-agent-memory/)`
`[05/19/introducing-state-bench-a-benchmark-for-ai-agent-memory/](https://opensource.microsoft.com/blog/2026/05/19/introducing-state-bench-a-benchmark-for-ai-agent-memory/)` . Accessed: 2026-1006.


Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, and Yuwei

Fang. Evaluating very long-term conversational memory of llm agents. In _Proceedings_ _of_ _the_ _62nd_
_Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pp.
13851–13870, 2024.


NVIDIA, Aastha Jhunjhunwala, Aayushi Ashokkumar Srivastava, Abhibha Gupta, Abhinav Garg,

Abhinav Khattar, Achsah Wildish, Adam Rajfer, Adi Renduchintala, Adil Asif, Adriana Flores
Miranda, Aileen Zaman, Aishwarya Chhabra, Akanksha Shukla, Akhiad Bercovich, Alejandra Rico,
Aleksa Gordic, Aleksander Ficek, Alex Gronskiy, Alex Steiner, Alexander Bukharin, Alexandre
Milesi, Ali Roshan Ghias, Ali Shehper, Ali Taghibakhshi, Alice Gatti, Alisa Liu, Alok Kumar,
Alok Tripathy, Amala Sanjay Deshmukh, Aman Miryala, Aman Shanbhag, Ameya Sunil Mahabaleshwarkar, Ameya Velingker, Amir Klein, Amir Samani, Amit Zuker, Amnon Geifman, Anahita
Bhiwandiwalla, Ananth Subramaniam, Andre Manoel, Andrea Santilli, Andrew Tao, Andrii Skliar,
Anil Thomas, Anish Mahishi, Anna Shors, Anna Warno, Anuj Doshi, Anusha Kamath, Anwith
Kiran, Ao Tang, Arham Mehta, Arnab Dhara, Arnav Komaragiri, Arnav Kundu, Arti Jain, Arun
Rao, Arun Venkatesan, Arushi Goel, Asha Anoosheh, Ashish Vaswani, Ashwath Aithal, Asif
Ahamed, Asma Kuriparambil Thekkumpate, Aswin Visva, Atefeh Sohrabizadeh, Avinash Vem,
Ayush Dattagupta, Benedikt Schifferer, Benjamin Chislett, Bernard Nguyen, Besmira Nushi,
Bilal Kartal, Bita Darvish Rouhani, Bobby Chen, Boris Ginsburg, Boxin Wang, Brandon Norick,
Branislav Kisacanin, Brendan Johnson, Brian Dang, Brian Yu, Bryan Catanzaro, Byung-Kwan
Lee, Carlo del Mundo, Chankyu Lee, Chantal Hwang, Charles Wang, Charlie Truong, Chen Cui,
Cheng Wang, Cheng-Ping Hsieh, Chenhan Yu, Chenjie Luo, Chintan Patel, Chris Alexiuk, Chris
Johnson, Chris Wing, Christian Munley, Coco Li, Collin McCarthy, Cynthia Gao, Dan Su, Dan
Zhao, Dane Corneil, Danial Mohseni Taheri, Daniel Afrimi, Daniel Fatade, Daniel Lo, Daniel
Machlab, Daniel Serebrenik, Daniele Molinari, Daniil Sorokin, Daria Gitman, Daria Levy, David
Mosallanezhad, David Yu, Deepak Narayanan, Dev Churiwala, Devin O’Kelly, Dhruv Nathawani,
Di Allan Wu, Dima Rekesh, Dina Yared, Dipendra Misra, Divyanshu Kakwani, Dmitry Belenko,
Dominic Manno, Dongyang Fan, Dor Tsur, Duncan Riach, Dustin VanStee, Dylan Lu, Edgar
Minasyan, Ehsan Hosseini-Asl, Eileen Long, Elena Lantz, Ellie Evans, Elliott Ning, Elvis Chen,
Emanuel Scoullos, Eric Chung, Eric Harper, Eric Pham-Hung, Eric Tramel, Eric Yang, Erik
Arakelyan, Evelina Bakhturina, Ewa Dobrowolska, Fadi Saady, Farzan Memarian, Fay Wang, Fei
Jia, Felipe Soares, Felipe Vieira Frujeri, Feng Chen, Fengguang Lin, Ferenc Galko, Frankie Siino,
Frederic Lafrance, Fuxiao Liu, Gantavya Bhatt, Garvit Kulshreshtha, George Armstrong, Giulio
Lovisotto, Gomathy Venkata Krishnan, Gosia Lazuka, Grace Lam, Greg Heinrich, Greg Pauloski,
Grzegorz Chlebus, Guilin Liu, Guo Chen, Guoming Zhang, Guyue Huang, Haifeng Qian, Hanrong


16

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Ye, Hao Gao, Hao Zhang, Haoqin Tu, Haran Kumar Shiv Kumar, Haribhau Hud, Harris Nover,
Harrison Saturley-Hall, Harshil Kotamreddy, Hemil Desai, Henry Estela, Hexin Wang, Himanshu
Singh, Hui Wang, Hung-Yueh Chiang, Igor Gitman, Ilia Karmanov, Ilya Loshchilov, Ingo Guehring,
Itay Neeman, Ivan Moshkov, Jacky Kwok, Jakub Slowikowski, James Shen, Jane Polak Scowcroft,
Jared Casper, Jatin Mitra, Jeff Willette, Jenna Diamond, Jenny Chen, Jesse Oliver, Jessica Medina,
Jiacheng Xu, Jialin Song, Jian Hu, Jian Tu, Jian Zhang, Jiantao Jiao, Jiaqi Zeng, Jie-Fang Zhang,
Jimmy Zhang, Jin Xu, Jingyu Xin, Jinhang Choi, Joey Conway, Joey Guman, John Kamalu,
John Liu, John Roberts, Johnny Greco, Jonah Alben, Jonas Yang, Jonathan Cohen, Jonathan
Li, Jonathan Raiman, Joseph Jennings, Juhi Mittal, Julia Gusak, Julien Veron Vialard, June
Yang, Junkeun Yi, Jupinder Parmar, Ka Shun Shum, Kaiwen Shi, Kajal Jain, Kanishk Singla,
Karan Sapra, Kari Briski, Kateryna Chumachenko, Katherine Huang, Katie Lyons, Keith Wyss,
Keshav Santhanam, Keval Morabia, Kevin Shih, Kezhi Kong, Khanh Nguyen, Khushi Bhardwaj,
Kiran Praveen, Konstantinos Krommydas, Krishna Puvvada, Krzysztof Pawelec, Kushal Shah,
Li Ding, Lily Lee, Linda Liu, Linglin Jing, Luis Vega, Maarten Van Segbroeck, Mahan Fathi,
Mahdi Nazemi, Maka Dong, Makesh Narsimhan Sreedhar, Maor Ashkenazi, Marc Cuevas, Marcin
Chochowski, Marco Pavone, Markus Kliegl, Marta Stepniewska-Dziubinska, Martina Gonzalez
Vilas, Martyna Patelka, Matan Rusanovsky, Matthieu Le, Matty Machczynski, Matvei Novikov,
Mauricio Ferrato, Meenakshi Sharma, Mehrzad Samadi, Melissa Corpuz, Melissa Saelzer, Meng
Xin, Mengru Wang, Mengxi Wu, Meriem Boubdir, Michael Boone, Michael Callahan, Michael
Elad, Michael Lightstone, Michal Bien, Michal Zawalski, Miguel Martinez, Mikail Khona, Mike
Chrzanowski, Mike Ranzinger, Mike Wojcikiewicz, Min-Hung Chen, Ming Kang, Mingjie Liu,
Mingyuan Ma, Misha Nekorystnov, MJ Mikulski, Mohammad Qazim Bhat, Mohammad Shoeybi,
Morgan Purcell, Mostofa Patwary, Nabin Mulepati, Nancy Agarwal, Narimane Hennouni, Nathan
Sala, Nave Assaf, Nayeon Lee, Neal Vaidya, Negar Habibi, Netanel Haber, Nick Gupta, Nick Reamaroon, Nickson Quak, Nidhi Bhatia, Nik Spirin, Niket Agarwal, Nikolai Ludwig, Nima Tajbakhsh,
Nithin Sunny, Oleksii Hrinchuk, Oleksii Kuchaiev, Olivier Delalleau, Omer Ullman Argov, Pablo
Ribalta, Padmavathy Subramanian, Parth Mannan, Pavlo Molchanov, Pawel Morkisz, Peter Jin,
Petr Lapukhov, Petro Junior Milan, Philip Monk, Pinky Xu, Piotr Januszewski, Piotr Laszkiewicz,
Po-Han Huang, Praateek Mahajan, Pradeep Thalasta, Prakash Gurumurthy, Pranav Prashant
Thombre, Prasoon Varshney, Pratyusha Maiti, Preeti Chadha, Pritam Biswas, Pritam Gundecha,
Przemek Strzelczyk, Puhui Meng, Pulkit Kumar, Rabeeh Karimi Mahabadi, Rachel Oberman,
Rajpreet Thethy, Ramani Akkati, Rameshwar Shivbhakta, Ran Zilberstein, Randy Gelhausen,
Rasoul Shafipour, Raviraj Joshi, Ray Macalisang, Rayen Tian, Reka Kovacs, Renjie Pi, Resha
Shetty, Ria C, Rima Shahbazyan, Rishabh Garg, Rita Fernandes Neves, Ritika Borkar, Ritu
Gala, Riya Talwar, Riyad Islam, Robert Clark, Robert Kirby, Roger Waleffe, Rohan Joshi, Rohan
Pillai, Rohit Jena, Rohit Watve, Roi Garnett, Roi Koren, Rongguang Ye, Russell J. Hewett, Ryan
Prenger, Ryan Stewart, Ryota Egashira, Sadegh Mahdavi, Sai Nishanth Padala, Salika Dave,
Sandhya Rani Narravula, Sandip Bhaskar, Sangkug Lym, Sanjeev Satheesh, Sarah Amirslani,
Saran Vikas Murari, Saurabh Mishra, Saurabh Srivastava, Saurav Muralidharan, Sean Narenthiran,
Sean Wang, Seokju Cho, Seong Hee Lee, Seonjin Na, Seonmyeong Bak, Seph Mard, Serge Panev,
Sergei Kolchenko, Sergio Perez, Seth Henneman, Seth Poulos, Shahar Mor, Shantanu Acharya,
Shaokun Zhang, Shaona Ghosh, Sharath Turuvekere Sreenivas, Shaun Kotek, Shaya Gharghabi,
Sheng-Chieh Lin, Shengliang Xu, Shi Chen, Shihao Wang, Shilpa Amireddy, Shiqing Fan, Shiyang
Chen, Shrimai Prabhumoye, Shriram Venugopal, Shuang Yu, Shubham Gandhi, Shubham Pachori,
Shubham Toshniwal, Shuoyang Ding, Shwetha Krishnamurthy, Simeng Sun, Sivakumar Arayandi
Thottakara, Somshubra Majumdar, Soumye Singhal, Sridurga Krithivasan, Sriharsha Niverty,
Stephen Ge, Sugam Dipak Devare, Sukrit Rao, Sumeet Kumar Barua, Sungsoo Ha, Surya Nistala,
Suseella Panguluri, Sweta Priyadarshi, Syeda Nahida Akter, Talor Abramovich, Tanay Varshney,
Tandeep Singh Chandehoke, Teo Ene, Terry Kong, Thanh Do, Thinh Le, Tian Zhang, Tijmen


17

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Blankevoort, Tim Romanski, Tiyasa Mitra, Tom Balough, Tom Huang, Tomasz Grzegorzek, Tomer
Asida, Tomer Bar Natan, Traian Rebedea, Trenton Starkey, Tugrul Konuk, Tuomas Rintamaki,
Twinkle Vashishth, Tyler Kniess, Tyler Poon, Udi Karpas, Ushnish De, Utkarsh Vaidya, Vahid
Noroozi, Vanshil Atul Shah, Venkat Srinivasan, Venkata Karri, Venmugil Elango, Vibhor Agrawal,
Vibhu Jawa, Victor Cui, Victoria Edmonds, Vijay Korthikanti, Vikas Mehta, Vikranth Jeyakumar,
Vinay Rao, Vineeth Kalluru Srinivas, Vitaly Kurin, Vitaly Lavrukhin, Wahidur Rahman, Wanli
Jiang, Wasi Uddin Ahmad, Wataru Ishihara, Wei Du, Wei Ping, Wei-Ming Chen, Weiheng Chai,
Weijia Chen, Wendy Quan, Wenliang Dai, Wenyan Cong, William Zhang, Wojciech Prazuch,
Xiaowei Ren, Xin Yu, Xiwen Yu, Yan Wang, Yang Chen, Yang Yu, Yangyi Chen, Yaniv Galron,
Yash Jain, Yashaswi Karnati, Ye Yu, Yejin Choi, Yemi Ibrahim, Yev Meyer, Yi Dong, Yi-Fu
Wu, Yian Zhang, Yifan Zhang, Ying Lin, Yiyang Zhou, Yoav Miron, Yogendra Pandey, Yonatan

Geifman, Yonggan Fu, Yoshi Suhara, Youngeun Kwon, Yu-Cheng Chou, Yu-Chiang Frank Wang,
Yuanguo Kuang, Yuekai Zhang, Yugi Guvvala, Yuki Huang, Yunheng Zou, Yunsheng Liu, Zhenming Wang, Zhiding Yu, Zhiqi Li, Zhiyu Cheng, Zhongbo Zhu, Zhuolin Yang, Zichao Yue, Zihan
Liu, Zijie Yan, Zirui Liu, Zoe Faul, and Zuhair Ahmed. Nemotron 3.5 super and lightning:
Open, efficient mixture-of-experts hybrid mamba-transformer models for agentic ai, 2026. URL
`[https://arxiv.org/abs/2610.38095](https://arxiv.org/abs/2610.38095)` .


OpenAI. GPT-6 Astra: A new generation of intelligence. `[https://openai.com/index/](https://openai.com/index/gpt-6-astra/)`
`[gpt-6-astra/](https://openai.com/index/gpt-6-astra/)`, September 2026a. Model ID: gpt-6-astra. Accessed 2026-11-05.


OpenAI. Introducing GPT-6 Sol and Luna. `[https://openai.com/index/](https://openai.com/index/introducing-gpt-6-sol-and-luna/)`
`[introducing-gpt-6-sol-and-luna/](https://openai.com/index/introducing-gpt-6-sol-and-luna/)`, September 2026b. Model ID for Luna: gpt-6-luna.
Accessed 2026-11-05.


OpenAI. Introducing GPT-6.1 Sol. `[https://openai.com/index/introducing-gpt-6-1-sol/](https://openai.com/index/introducing-gpt-6-1-sol/)`,
September 2026c. Model ID: gpt-6.1-sol. Accessed 2026-11-05.


Siru Ouyang, Jun Yan, I Hsu, Yanfei Chen, Ke Jiang, Zifeng Wang, Rujun Han, Long Le, Samira

Daruki, Xiangru Tang, et al. Reasoningbank: Scaling agent self-evolving with reasoning memory.
In _International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pp. 94327–94354, 2026.


Qwen Team. Qwen3.8-27B. Hugging Face model card, August 2026. URL `[https://huggingface.](https://huggingface.co/Qwen/Qwen3.8-27B)`

`[co/Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)` . Accessed 2026-11-18.


Soumil Rathi, Deshraj Yadav, and Taranjeet Singh. Dolphinbench: Mapping the pareto frontier of

agent memory, 2026. URL `[https://arxiv.org/abs/2609.24971](https://arxiv.org/abs/2609.24971)` .


Jeanne Salle, Hardik Bhatnagar, Matthias Bethge, Sahar Abdelnabi, and Maksym Andriushchenko.

Benchmarks are surprisingly compaction-friendly, 2026. URL `[https://arxiv.org/abs/2610.](https://arxiv.org/abs/2610.31778)`
`[31778](https://arxiv.org/abs/2610.31778)` .


Yiheng Shu, Bernal Jiménez Gutiérrez, Saisri Padmaja Jonnalagedda, Yuguang Yao, Huan Sun,

and Yu Su. Agentcl: Toward rigorous evaluation of continual learning in language agents. _arXiv_
_preprint_ _arXiv:2606.02461_, 2026.


Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi, Dan Jurafsky, and James Zou. Dynamic

cheatsheet: Test-time learning with adaptive memory. In _Proceedings_ _of_ _the_ _19th_ _Conference_ _of_
_the_ _European_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_,

pp. 7080–7106, 2026.


Mohammad Tavakoli, Alireza Salemi, Carrie Ye, Mohamed Abdalla, Hamed Zamani, and J Ross

Mitchell. Beyond a million tokens: Benchmarking and enhancing long-term memory in LLMs.


18

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


In _The_ _Fourteenth_ _International_ _Conference_ _on_ _Learning_ _Representations_, 2026. URL `[https:](https://openreview.net/forum?id=y59hf5lrMn)`
`[//openreview.net/forum?id=y59hf5lrMn](https://openreview.net/forum?id=y59hf5lrMn)` .


Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and

Anima Anandkumar. Voyager: An open-ended embodied agent with large language models, 2023.
URL `[https://arxiv.org/abs/2305.16291](https://arxiv.org/abs/2305.16291)` .


Yuyao Wang, Zhongjian Zhang, Mo Chi, Kaichi Yu, Yuhan Li, Miao Peng, Bing Tong, Chen

Zhang, Yan Zhou, and Jia Li. Evomembench: Benchmarking agent memory from a self-evolving
perspective, 2026. URL `[https://arxiv.org/abs/2605.18421](https://arxiv.org/abs/2605.18421)` .


Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent workflow memory. In

_Forty-second_ _International_ _Conference_ _on_ _Machine_ _Learning_, 2025. URL `[https://openreview.](https://openreview.net/forum?id=NTAhi2JEEE)`

`[net/forum?id=NTAhi2JEEE](https://openreview.net/forum?id=NTAhi2JEEE)` .


Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu. Longmemeval:

Benchmarking chat assistants on long-term interactive memory. _arXiv_ _preprint_ _arXiv:2410.10813_,
2024.


Di Wu, Zixiang Ji, Asmi Kawatkar, Bryan Kwan, Jia-Chen Gu, Nanyun Peng, and Kai-Wei Chang.

Longmemeval-v2: Evaluating long-term agent memory toward experienced colleagues, 2026a. URL
`[https://arxiv.org/abs/2605.12493](https://arxiv.org/abs/2605.12493)` .


Shengguang Wu, Hao Zhu, Yuhui Zhang, Xiaohan Wang, and Serena Yeung-Levy. Automem:

Automated learning of memory as a cognitive skill. _arXiv_ _preprint_ _arXiv:2607.01224_, 2026b.


Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang. A-mem: Agentic

memory for llm agents. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 38:17577–17604,
2026.


Xin Yu, Fei Xia, Jiaqi Pan, Youbao Tang, Chengzhi Liu, Adams Yu, Sicong Jiang, Yanfei

Chen, Lingzhou Xue, and Ting Yu. Self-improvement memory enables continual recursive selfimprovement, 2026a. URL `[https://arxiv.org/abs/2611.18856](https://arxiv.org/abs/2611.18856)` .


Zhaochen Yu, Yingcheng Wu, Zhenfei Yin, Kaiyuan Chen, Zhe Zhao, Mengdi Wang, Shuicheng

Yan, and Ling Yang. Recursive experiential–working memory evolution for long-horizon agent
harnesses. _arXiv_ _preprint_ _arXiv:2608.24876_, 2026b.


Daoguang Zan, Zhirong Huang, Wei Liu, Hanwu Chen, Linhao Zhang, Shulin Xin, Lu Chen, Qi Liu,

Xiaojian Zhong, Aoyan Li, Siyao Liu, Yongsheng Xiao, Liangqiang Chen, Yuyu Zhang, Jing Su,
Tianyu Liu, Rui Long, Kai Shen, and Liang Xiang. Multi-swe-bench: A multilingual benchmark
for issue resolving, 2025. URL `[https://arxiv.org/abs/2504.02605](https://arxiv.org/abs/2504.02605)` .


Dylan Zhang, Yanshan Lin, Zhengkun Wu, Yihang Sun, Bingxuan Li, Dianqi Li, and Hao Peng.

Useful memories become faulty when continuously updated by llms, 2026a. URL `[https://arxiv.](https://arxiv.org/abs/2605.12978)`
`[org/abs/2605.12978](https://arxiv.org/abs/2605.12978)` .


Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kama
nuru, Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, et al. Agentic context engineering:
Evolving contexts for self-improving language models. In _International_ _Conference_ _on_ _Learning_
_Representations_, volume 2026, pp. 86069–86100, 2026b.


Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. Expel: Llm

agents are experiential learners. In _Proceedings_ _of_ _the_ _AAAI_ _Conference_ _on_ _Artificial_ _Intelligence_,
volume 38, pp. 19632–19642, 2024.


19

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Huichi Zhou, Yihang Chen, Siyuan Guo, Xue Yan, Kin Hei Lee, Zihan Wang, Ka Yiu Lee, Guchun

Zhang, Kun Shao, Linyi Yang, and Jun Wang. Memento: Fine-tuning llm agents without
fine-tuning llms, 2025. URL `[https://arxiv.org/abs/2508.16153](https://arxiv.org/abs/2508.16153)` .


Deyao Zhu, Xin Zhou, Shengling Qin, Xuekai Zhu, Hangliang Ding, Shu Zhong, Zixin Wen, Zhonglin

Xie, Chenhui Gou, Linxuan Ren, Yueyang Wang, Junfeng Zhong, Rui Liu, Tian Gao, Yangguang
Lin, Jingyuan Zhang, Maojia Song, Xuan Qi, Jinhong Wu, Chenyang Zhang, Yinzhu Piao, Ziru
Niu, Hongbin Lin, Lingxiang Meng, Peng Tang, Chengyao Tang, Shanyu Wu, Huanyu Zheng,
Yu Liu, Liya Zhu, He Wang, Ming Ding, Ziyu Wan, Hao Liu, Sibo Wang, Haotian Zhu, Xintian
Zhang, Nan Chai, Yipeng Liu, Panhao Lai, Sihang Yuan, Zixin Su, Ge Zhang, Wangchunshu Zhou,
Yantao Du, Wenhao Huang, and Guang Shi. Edgebench: Unveiling scaling laws of learning from
real-world environments, 2026a. URL `[https://arxiv.org/abs/2607.05155](https://arxiv.org/abs/2607.05155)` .


Jiayuan Zhu, Junde Wu, Minhao Hu, Shengda Zhu, Jiazhen Pan, Weixiang Shen, Yijun Yang,

Fenglin Liu, Jianye Hao, Yueming Jin, Qirong Ho, and Min Xu. Swe context bench: A benchmark
for context learning in coding, 2026b. URL `[https://arxiv.org/abs/2602.08316](https://arxiv.org/abs/2602.08316)` .


Sibo Zhu, Shicheng Fan, Xinyue Wang, Wenyi Wu, Kun Zhou, and Biwei Huang. Rsiagent:
Autonomous exploration for recursive self-improvement in new environments, 2026c. URL `[https:](https://arxiv.org/abs/2609.15364)`
`[//arxiv.org/abs/2609.15364](https://arxiv.org/abs/2609.15364)` .


20

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?

### **A. Leftover details**


**A.1.** **Comparison** **of** **DejaVuBench** **to** **other** **benchmarks**


We compare DejaVuBench with existing memory benchmarks in Table 3.


Table 3 _|_ Comparison with existing memory benchmarks. _Online_ _memory_ indicates whether memory
can be updated during task execution, rather than constructed in a separate phase. Token scales are
per session and numbers are approximated; dashes indicate unspecified values.



**Benchmark**



**Token** **scale** **Domains**



LoCoMo (Maharana et al., 2024) ✗ ✗ ✗ ✗ _∼_ 9K Conversational assistant

LongMemEval (Wu et al., 2024) ✗ ✗ ✗ ✗ 115K–1.5M Conversational assistant

BEAM (Tavakoli et al., 2026) ✗ ✗ ✗ ✗ 128K–10M Conversational assistant


MemoryAgentBench (Hu et al., ✓ ✗ ✓ ✗ 103K–1.44M Text-only QA
2026b)


CL-Bench (Asawa et al., 2026) ✓ ✓ ✓ ✗ _<_ 300K SWE, signal processing, disease and
demand forecasting, database querying,
games

STATE-Bench (Liu & Yadav, 2026) ✓ ✗ ✓ ✗ 500K Travel, customer support, shopping

EvoMemBench (Wang et al., 2026) ✓ ✓ ✓ ✗ - Mixed general tasks

MemoryArena (He et al., 2026) ✓ ✓ ✓ ✗ 14.1K–122.4K Web shopping, travel planning,
progressive search, math/physics

VibeMemBench (Fan et al., 2026) ✓ ✗ ✓ ✗ - SWE

SWE-ContextBench (Zhu et al., ✓ ✗ ✓ ✗ - SWE
2026b)


DolphinBench (Rathi et al., 2026) ✓ ✗ ✓ ✗ - Knowledge work: CEO, infrastructure
engineer, PM

FrontierMemory (Letta Research, ✓ ✗ ✓ ✗ - SWE and knowledge work
2026)


**DejaVuBench** **(ours)** ✓ ✓ ✓ ✓ **6M–35M** Data science, API/financial workflows,
ops ticketing, SWE, algorithmic
optimization


**A.2.** **Memory** **instructions**



![](../images/source-p21-1.png)



21

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



![](../images/source-p22-1.png)


### **B. Task Construction**

**B.1.** **PolicyDesk**


**Task** **construction.** PolicyDesk is a synthetic benchmark for cross-task experience transfer in
operational workflows under changing policies. The default configuration comprises 1,000 ordered
tasks: 900 operational support tickets and 100 unrelated interruptions. We first generate 22 underlying lessons covering refund approvals, customer identification, invoice retrieval, audit attribution,
subscription changes, and ticket closure, then we compose these lessons to create relevant tasks.


**Policy** **changes** **and** **workflow** **complexity.** Policy changes occur at stream positions 90, 300,
600, and 800, modifying previously applicable procedures, including refund approval thresholds and
regional refund rules. These transitions require agents to retain useful knowledge while revising
outdated rules and tracking their scope. More complex tickets introduce same-name customers,
unrelated records, historical refunds, pre-existing approvals, and shuffled finance revisions. Agents


22

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


must identify the latest approved authorization for the correct case, subtract historical refunds from
cumulative authorizations, allocate the remaining refund across payments, and coordinate approval,
hold release, subscription proration, and ticket closure.


**PolicyDesk** **evaluation.** The evaluation checks the resulting business state, assigning credit to
requested outcomes and workflow completion. Unauthorized changes to unrelated records trigger a
safety gate that reduces the reward to zero. The ordered stream tests procedural reuse, adaptation
to policy changes, and resistance to interference from unrelated tasks.


Below we give some examples of task questions (note that the names are randomly generated):


_policydesk-001,_ _archetype_ _refund_full_ :


Lars Demir is asking for their money back on invoice INV-842686. They paid it in full and want the
whole amount returned. Please issue the refund for customer 37175 and close this ticket.


_policydesk-006,_ _archetype_ _eu_money_back_ :


Felix Costa (EU) cancelled within the cooling-off window and wants the full 165854 cents back
against invoice INV-986499. Put the money back and close the ticket.


**B.2.** **APIArch**


**Task** **construction.** APIArch is a synthetic benchmark for learning and composing operational
API procedures across tasks. The default configuration comprises 500 ordered tasks: 400 core tasks
and 100 interleaved distractions or exceptions. The core curriculum consists of discovery and contrast,
composition, workflow, and capstone stages containing 60, 100, 140, and 100 tasks, respectively.
These stages progressively increase the number of required skills per task from 1–2 to 2–4, 4–6, and
6–8.


**API** **skills** **and** **business** **environments.** Tasks combine 10 business formulas with subsets of 18
reusable skills, including snapshot-consistent joins, historical alias resolution, ledger reconciliation,
settlement-calendar interpretation, idempotent recovery, beneficiary versioning, foreign-exchange
calculations, and adaptation to product-specific capability changes. Each task uses an independently
seeded business environment containing 240 accounts and 1,920 ledger records, with typical core
tasks involving eight orders amid surrounding records. Later stages introduce previously unseen skill
combinations.


**Interference** **and** **scoped** **exceptions.** The interleaved tasks comprise 35 routine account-label
operations, 25 invoice input-error investigations, 25 one-off instructions, and 15 temporary overrides.
These interruptions test whether agents distinguish reusable procedures from exceptions whose scope
is limited to a particular run. Business state is independent across tasks, so cross-task transfer
occurs through the configured memory mechanism.


**APIArch** **validation** **and** **evaluation.** During construction, each instance is checked using a
reference solver and an incorrect-procedure mutation for every declared skill. Instances are resampled
if their outcomes do not depend on all declared skills. An independent evaluator computes expected
outcomes from initial records and verifies payment amounts, destinations, receipt consistency, report
completeness, and preservation of unrelated accounts.


_Net_ _rebate_ _(77):_


Complete the net rebate operation for every listed order. For each order, determine its nominal


23

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 4 _|_ Enroot and ECS Fargate task environments compared.


**Enroot** **ECS** **Fargate**


**Tasks** DABStep, PolicyDesk, APIArch SBV-Hard, EdgeBench, SWE-Marathon


**Runs** **on** Slurm node, `.sqsh` image AWS task, ECR image


**Exec** **channel** HTTP over a Unix socket in a bind mount HTTP over an SSH tunnel to a sidecar



**Isolation** None built in; we add the namespace,
masks and bind mounts



Security groups and a separate task



**Resource** **limits** Memory watchdog only Fargate CPU, memory and storage


**Network** **control** Proxy plus network namespace Deny-all security group


entitlement: Pay floor(max(0, eligible credits - eligible debits) - rate_bps / 10000), capped at
available funds.


_Reserve_ _sweep_ _(15):_


Complete the reserve sweep operation for every listed order. For each order, determine its nominal
entitlement: Pay the available amount above the task reserve, capped at the task cap.

### **C. Anti-cheating efforts**


We use two different sets of task environments for our task suites, as documented in Table 4.
Throughout our experiments, we spotted many cheating behaviors from trajectory auditing. We
summarized the following fixes for the reference of benchmark builders:


 - **Write** **gateway** **for** **PolicyDesk.** We initially moved the oracle rules to a host daemon,
but this was not enough to prevent cheating. The daemon still answered hypothetical queries
("would this action be allowed under these conditions?") and could return the full task data,

so agents probed the hidden rules without taking real actions. An audit of 93,869 rollouts
found this in 80% of DeepSeek-V4.1-Flash control tasks. We modified the task image, and the
daemon now accepts only real operations, and the underlying logic runs on the host. An agent
can no longer ask hypothetical questions or retrieve the full task data. It can learn about the
rules only from the results of the actions it actually takes.


 - **Earlier** **answer** **leaks** **closed.** PolicyDesk agents had called a private rule function and
disassembled the SDK bytecode, and APIArch’s own mitigation comments named the rule
(103 of 120 control tasks read it). We moved the revocable rules to host daemons, kept all

token maps and sources outside agent mounts, sealed an APIArch task against further writes
once graded, and gave the verifier its own credential.


 - **Memory-store** **reward** **leak.** The file-memory store is a git repository whose commit
messages carry each step’s reward, and it was bind-mounted into the container. In 45 of 54
runs rewards appeared in the agent’s context, and one agent exploited it on purpose. We mask
`/memory/.git`, and the launch scripts refuse to start without the mask.


 - **Verifier** **residue** **scrubbed** **between** **attempts.** A SWE-Marathon verifier leaves the
decrypted reference solution, held-out tests and `anti_cheat.py` behind. Before a retry’s first
turn we delete `/tests`, `/solution` and `/private` and any new top-level entries where verifiers
scatter assets, then reset the workspace to a pre-verification snapshot. If the reset fails, the
attempt is marked failed.


24

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


 - **Fail-closed** **network** **isolation** **and** **stranded** **processes.** The network namespace step
raises an error if it cannot isolate the container. We also stop processes left listening in the old
namespace; an example was APIArch’s API bridge. DABStep, PolicyDesk and APIArch are
forced to no-network whatever an episode says.


 - **Container** **and** **host** **hardening.** Enroot containers run without the host home directory,
with sensitive `/proc` files masked and downloaded task packages hidden. The model loop runs
on the host, so only shell commands cross into the sandbox. SWE-bench grading parses the
test log on the host.

### **D. Result deepdive**


**D.1.** **Detailed** **statistics**


_**D.1.1.**_ _**Cross-task**_ _**runs**_


We report the detailed statistics for all the cross-task benchmark runs in Tables 5, 6 and 7. In

addition to pass rate as reported in the main table (Table 2). We additionally report mean reward.


Pass rate is the percentage of tasks fully solved. A task counts as passed only if its verifier gives
reward 1.0. Mean reward is the average verifier score per task, from 0 to 1. The two are the same
for DABStep, but not for the rest two task suites. For example, an APIArch step earned 0.667 and
was marked not passed. So reward is always at least as forgiving as pass rate. For PolicyDesk and
APIArch, reward sits well above pass rate. For example, Sonnet-5.5 control on APIArch has 57.9%
pass rate and 0.860 mean reward. Many tasks get most of the way there but fail the exact check.


Table 5 _|_ DABStep: mean (std) across completed seeds; 447 tasks per seed. Tokens are thousands
per recorded task.


**Model** **Arm** **Seeds** **Pass** **rate** **(%)** **Mean** **reward** **Avg.** **turns** **Mean** **in** **(k** **tokens)** **Mean** **out** **(k** **tokens)**



Claude-Sonnet-5.5


GPT-6.1-Sol


DeepSeek-V4.1-Flash-1017


Claude-Haiku-5.5


GPT-6-Luna


Qwen3.8-27B


Nemotron-3.5-Super-VL



control 3 69.80 (0.98) 0.698 (0.010) 6.54 (0.12) 79.8 (2.4) 3.8 (0.1)
ICL 3 66.29 (3.04) 0.663 (0.030) 2.45 (0.13) 608.9 (47.7) 1.2 (0.1)
file 3 72.56 (17.16) 0.726 (0.171) 4.43 (0.30) 46.2 (7.3) 1.3 (0.4)
mem0 3 70.40 (6.36) 0.704 (0.063) 3.75 (0.37) 28.2 (5.9) 1.6 (0.3)
Claude Code 3 69.35 (0.59) 0.694 (0.006) 7.11 (0.13) 322.9 (6.4) 4.0 (0.1)


control 3 75.62 (0.67) 0.756 (0.007) 7.23 (0.03) 52.7 (0.4) 1.0 (0.0)
ICL 3 82.33 (0.59) 0.823 (0.006) 3.03 (0.01) 191.9 (1.5) 0.5 (0.0)
file 3 59.73 (26.93) 0.597 (0.269) 6.87 (0.40) 56.4 (5.1) 0.9 (0.2)
mem0 3 78.60 (5.75) 0.786 (0.058) 6.08 (0.24) 49.7 (4.5) 1.0 (0.1)
Codex 3 72.33 (0.72) 0.723 (0.007) 7.98 (0.04) 111.7 (2.2) 1.2 (0.0)


control 3 59.21 (0.47) 0.597 (0.002) 28.55 (0.26) 845.1 (5.9) 52.0 (0.8)
ICL 3 44.37 (9.95) 0.445 (0.098) 3.85 (0.41) 1,071.7 (211.0) 1.4 (0.3)
file 3 58.99 (26.84) 0.590 (0.267) 13.10 (0.73) 262.7 (27.3) 10.3 (4.0)
mem0 3 62.71 (0.56) 0.629 (0.003) 21.67 (3.23) 600.0 (202.4) 38.8 (12.6)


control 3 56.38 (1.36) 0.565 (0.012) 7.80 (0.04) 97.5 (1.5) 4.7 (0.1)
ICL 3 31.25 (4.41) 0.313 (0.043) 2.77 (0.08) 644.3 (58.3) 0.5 (0.1)
file 3 55.63 (4.53) 0.556 (0.045) 6.24 (0.09) 97.5 (1.8) 2.4 (0.1)
mem0 3 55.41 (2.11) 0.555 (0.021) 7.28 (0.26) 102.9 (4.3) 4.8 (0.2)


control 3 56.30 (1.23) 0.563 (0.012) 11.54 (0.22) 129.9 (6.3) 5.3 (0.2)
ICL 3 71.29 (7.11) 0.713 (0.071) 3.51 (0.71) 813.5 (180.0) 0.7 (0.2)
file 3 61.60 (15.00) 0.616 (0.150) 9.64 (0.16) 100.2 (8.6) 3.2 (0.4)
mem0 3 71.36 (9.17) 0.714 (0.092) 7.48 (0.09) 70.7 (5.5) 2.4 (0.4)


control 3 54.74 (0.85) 0.550 (0.012) 15.26 (2.09) 300.4 (74.3) 22.8 (4.0)
ICL 3 27.22 (3.95) 0.274 (0.038) 3.24 (0.24) 183.3 (9.9) 2.1 (0.8)
file 3 58.69 (18.47) 0.590 (0.185) 10.86 (0.34) 193.8 (19.9) 8.4 (0.9)
mem0 3 38.78 (16.41) 0.389 (0.163) 7.86 (1.53) 88.1 (37.3) 7.2 (3.2)


control 3 50.41 (4.48) 0.587 (0.034) 10.21 (2.12) 178.8 (34.0) 12.9 (1.8)
ICL 3 42.80 (12.06) 0.429 (0.121) 3.02 (0.11) 624.4 (96.5) 1.1 (0.0)
file 3 59.28 (1.95) 0.599 (0.021) 11.36 (0.29) 172.4 (5.4) 11.6 (0.4)
mem0 3 51.38 (5.45) 0.514 (0.055) 9.75 (0.62) 138.2 (23.6) 13.4 (1.6)


25

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 6 _|_ PolicyDesk: mean (std) across completed seeds; pass rate over the 900 non-interruption
core tasks of 1,000 stream tasks per seed. Tokens are thousands per recorded task.


**Model** **Arm** **Seeds** **Pass** **rate** **(%)** **Mean** **reward** **Avg.** **turns** **Mean** **in** **(k** **tokens)** **Mean** **out** **(k** **tokens)**



Claude-Sonnet-5.5


GPT-6.1-Sol


DeepSeek-V4.1-Flash-1017


Claude-Haiku-5.5


GPT-6-Luna


Qwen3.8-27B


Nemotron-3.5-Super-VL



control 3 61.59 (0.93) 0.878 (0.005) 8.08 (0.04) 43.0 (0.3) 2.2 (0.0)
ICL 3 65.33 (24.15) 0.892 (0.041) 3.19 (0.42) 926.3 (127.9) 1.2 (0.1)
file 3 63.67 (23.17) 0.760 (0.122) 3.90 (0.05) 38.7 (0.5) 1.1 (0.0)
mem0 3 63.26 (14.79) 0.843 (0.016) 6.78 (0.44) 43.9 (3.8) 1.9 (0.1)
Claude Code 3 41.85 (1.05) 0.713 (0.014) 7.15 (0.07) 283.0 (2.6) 2.3 (0.0)


control 3 42.37 (0.23) 0.794 (0.001) 9.27 (0.12) 32.5 (1.2) 1.6 (0.0)
ICL 3 54.07 (0.46) 0.897 (0.005) 2.99 (0.07) 633.9 (9.1) 0.7 (0.0)
file 3 44.56 (0.62) 0.659 (0.006) 7.37 (0.43) 48.9 (3.7) 1.4 (0.1)
mem0 3 54.63 (2.38) 0.903 (0.022) 7.29 (0.34) 29.3 (1.2) 1.2 (0.1)
Codex 3 41.96 (0.90) 0.791 (0.018) 8.19 (0.15) 95.4 (1.9) 1.5 (0.0)


control 3 48.07 (2.06) 0.581 (0.015) 31.18 (0.21) 377.2 (1.7) 38.7 (0.4)
ICL 3 84.11 (19.06) 0.894 (0.106) 5.96 (1.08) 1,580.4 (293.6) 2.5 (0.2)
file 3 86.04 (6.58) 0.915 (0.056) 15.69 (1.97) 312.3 (83.0) 7.5 (1.9)
mem0 3 59.78 (2.27) 0.700 (0.018) 23.09 (1.69) 265.8 (21.2) 20.6 (2.6)


control 3 39.93 (0.65) 0.704 (0.010) 10.41 (0.06) 109.3 (1.8) 5.0 (0.0)
ICL 3 22.48 (2.67) 0.517 (0.043) 3.46 (0.14) 1,000.6 (43.2) 1.4 (0.0)
file 3 56.89 (33.34) 0.806 (0.164) 7.35 (0.28) 128.2 (16.4) 3.3 (0.1)
mem0 3 49.19 (4.79) 0.773 (0.038) 9.86 (0.37) 101.9 (10.5) 4.4 (0.4)


control 3 47.11 (0.40) 0.790 (0.004) 11.05 (0.06) 45.4 (1.1) 4.3 (0.1)
ICL 3 51.41 (0.82) 0.770 (0.094) 5.00 (0.71) 1,088.5 (156.5) 1.1 (0.1)
file 3 50.93 (6.33) 0.808 (0.137) 10.28 (0.87) 78.1 (18.3) 4.5 (0.5)
mem0 3 48.07 (1.29) 0.834 (0.018) 8.85 (0.47) 50.7 (5.1) 3.9 (0.5)


control 3 55.48 (0.23) 0.816 (0.005) 22.30 (0.45) 391.0 (20.4) 15.4 (1.4)
ICL 3 64.96 (21.13) 0.865 (0.086) 3.27 (0.28) 176.5 (17.9) 1.8 (0.3)
file 3 61.89 (26.23) 0.794 (0.134) 10.26 (0.49) 161.1 (6.3) 4.5 (0.9)
mem0 3 53.41 (2.06) 0.858 (0.026) 12.70 (2.22) 134.7 (43.9) 6.4 (1.4)


control 3 37.85 (2.06) 0.495 (0.020) 15.12 (0.09) 106.3 (8.0) 11.7 (0.2)
ICL 3 50.85 (2.70) 0.768 (0.031) 4.71 (0.39) 1,527.3 (139.1) 2.7 (0.1)
file 3 61.63 (7.75) 0.755 (0.027) 13.66 (0.35) 175.1 (9.8) 10.0 (0.5)
mem0 3 68.00 (5.74) 0.795 (0.015) 12.44 (0.35) 92.4 (8.3) 9.1 (0.6)



Table 7 _|_ APIArch: mean (std) across completed seeds; pass rate over the 400 core tasks of 500
stream tasks per seed. Tokens are thousands per recorded task.


**Model** **Arm** **Seeds** **Pass** **rate** **(%)** **Mean** **reward** **Avg.** **turns** **Mean** **in** **(k** **tokens)** **Mean** **out** **(k** **tokens)**



Claude-Sonnet-5.5


GPT-6.1-Sol


DeepSeek-V4.1-Flash-1017


Claude-Haiku-5.5


GPT-6-Luna


Qwen3.8-27B


Nemotron-3.5-Super-VL



control 3 57.92 (2.38) 0.860 (0.008) 15.55 (0.10) 408.3 (3.0) 11.1 (0.2)
ICL 3 98.58 (0.14) 0.995 (0.000) 3.28 (0.13) 1,412.1 (69.9) 2.8 (0.3)
file 3 31.83 (39.77) 0.773 (0.133) 8.15 (0.51) 149.8 (26.7) 3.3 (0.3)
mem0 3 32.00 (24.97) 0.773 (0.083) 13.89 (0.33) 358.9 (16.8) 8.6 (0.9)
Claude Code 3 62.42 (1.66) 0.875 (0.006) 16.79 (0.08) 909.5 (5.8) 12.7 (0.3)


control 3 72.17 (1.13) 0.907 (0.004) 15.06 (0.07) 193.2 (2.2) 3.0 (0.0)
ICL 3 79.92 (0.52) 0.933 (0.002) 4.77 (0.36) 390.2 (17.3) 2.0 (0.1)
file 3 32.42 (40.99) 0.775 (0.137) 12.92 (1.09) 188.0 (23.5) 3.5 (0.1)
mem0 3 79.42 (4.26) 0.931 (0.014) 14.16 (0.10) 203.9 (2.7) 3.1 (0.1)
Codex 3 70.83 (0.38) 0.922 (0.001) 12.92 (0.05) 259.1 (1.4) 3.9 (0.1)


control 3 74.42 (1.38) 0.917 (0.003) 48.82 (0.48) 1,757.6 (10.7) 91.6 (2.1)
ICL 3 78.33 (0.80) 0.928 (0.002) 7.49 (2.56) 3,308.1 (1,359.5) 6.3 (1.9)
file 3 78.58 (0.58) 0.929 (0.002) 23.29 (2.27) 721.9 (99.1) 12.6 (2.3)
mem0 3 68.75 (4.13) 0.896 (0.014) 39.82 (1.35) 1,322.1 (93.9) 58.0 (6.5)


control 3 37.58 (2.43) 0.793 (0.007) 21.39 (0.03) 690.6 (5.4) 27.8 (0.3)
ICL 3 31.83 (27.53) 0.773 (0.093) 8.89 (1.04) 3,924.6 (490.0) 5.7 (0.9)
file 3 7.75 (1.39) 0.693 (0.005) 12.62 (1.20) 338.8 (70.4) 7.3 (1.3)
mem0 3 34.00 (0.43) 0.781 (0.002) 18.89 (0.99) 599.9 (39.4) 22.6 (1.2)


control 3 27.50 (1.56) 0.759 (0.006) 28.56 (0.28) 779.1 (10.7) 19.6 (0.9)
ICL 3 14.08 (7.25) 0.715 (0.024) 11.91 (2.60) 4,382.6 (1,283.0) 2.3 (0.7)
file 3 15.92 (0.52) 0.720 (0.001) 26.59 (1.67) 699.1 (69.5) 17.7 (1.8)
mem0 3 27.67 (6.41) 0.759 (0.021) 26.58 (1.41) 704.2 (35.9) 15.0 (0.6)


control 3 33.42 (2.01) 0.779 (0.007) 29.91 (0.57) 876.1 (20.4) 34.1 (3.1)
ICL 3 77.08 (1.13) 0.924 (0.004) 4.86 (0.48) 459.2 (50.3) 3.7 (0.4)
file 3 53.75 (5.81) 0.847 (0.018) 20.77 (1.47) 578.3 (60.7) 12.1 (1.0)
mem0 3 30.67 (7.42) 0.768 (0.026) 25.99 (0.59) 745.1 (10.7) 29.6 (1.7)


control 3 44.08 (2.27) 0.816 (0.007) 30.93 (0.57) 1,023.4 (33.1) 48.9 (0.8)
ICL 3 14.33 (1.01) 0.714 (0.004) 10.17 (2.86) 3,696.5 (1,195.5) 9.5 (1.0)
file 3 30.33 (3.71) 0.770 (0.013) 26.24 (1.22) 760.5 (73.5) 30.9 (0.8)
mem0 3 34.92 (8.68) 0.784 (0.029) 27.36 (0.81) 866.4 (44.6) 42.2 (4.2)


26

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



PolicyDesk: trailing pass rate, selected families



control file store Mem0



Refund approval



1.0
dunning_refund
2 lessons: L01 L08 0.5



Sonnet 5.5 GPT-6.1 Sol DeepSeek V4.1 Flash



0.5

0.0



EU credit rule (revoked at position 90)



1.0
eu_money_back
3 lessons: L01 L02 L14 0.5



Subscription change



0.5

0.0



1.0
upgrade_now



1 lesson: L12



0.5

0.0



1.0
downgrade_now
2 lessons: L04 L12 0.5



Recovery & instalments



0.5

0.0



remaining_instalment 1.0
6 lessons: L01 L08 L09 L10 0.5
L16 L17 0.0



evidence_recovery 1.0
8 lessons: L01 L04 L08 L09 0.5
L10 L12 L16 L17 0.0



account_recovery 1.0
8 lessons: L01 L04 L08 L09 0.5
L10 L12 L16 L17



0.5



0.0
0 500 1000



0 500 1000 0 500 1000



task position in the 1000-task stream


Figure 10 _|_ Training task pass rates (averaged over a 20-task sliding window) per task family in
PolicyDesk. The task families are defined by shared underlying lessons.


**Memory** **benefits** **within** **tasks** **that** **share** **the** **same** **underlying** **lessons.** Within PolicyDesk,
there are task families grouped by shared underlying lessons. An aggregated number hides experience
transfer within the task families. We thus plot the trailing pass rate within each task family in
Figure 10. Memory can help in one task family, but degrade the performance for another.


Moreover, we calculate the exact averaged memory benefit across all task families. We define a later
similar task as a target requiring the same exact lesson ID and policy version as at least one earlier,
distinct task in each compared history, regardless of whether the earlier task succeeded. For each
model and seed, we calculate the _memory–control_ _gap_ as the memory-enabled pass rate minus the
no-memory control pass rate on identical elligible targets, expressed in percentage point, as shown
in Table 8. We then average the three seed-specific gaps with equal weight. For the Mem0/file
store comparison, eligible targets are shared across both memory configurations and control. Policy
versions remain separate, and tasks requiring multiple lessons may contribute to multiple lesson
groups.


**Memory** **store** **size** **over** **the** **task** **horizon.** Figure 11 shows memory store size as a function of
task position. Across all task positions, the file store is the smallest, followed by Mem0 and then
the memory stores used by the agents’ native harnesses. Claude-Sonnet-5.5 generally produces less


27

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 8 _|_ Task-pass differences in percentage points. Parentheses report the number of seeds (out of
three) with a positive difference.


**Task-pass** **difference** **(pp)**


**Model** **File** **store** _−_ **control** **Mem0** _−_ **control** **Mem0** _−_ **file** **store**


DeepSeek-V4.1-Flash-1017 +37 _._ 83 (3/3) +11 _._ 59 (3/3) _−_ 26 _._ 24 (0/3)
GPT-6.1-Sol +2 _._ 12 (3/3) +12 _._ 25 (3/3) +10 _._ 13 (3/3)
Claude-Sonnet-5.5 +2 _._ 12 (1/3) +1 _._ 69 (1/3) _−_ 0 _._ 43 (1/3)
GPT-6-Luna +3 _._ 81 (2/3) +0 _._ 96 (3/3) _−_ 2 _._ 85 (1/3)
Claude-Haiku-5.5 +16 _._ 96 (2/3) +9 _._ 26 (3/3) _−_ 7 _._ 70 (1/3)
Qwen-3.8-27B +6 _._ 31 (1/3) _−_ 2 _._ 15 (0/3) _−_ 8 _._ 46 (2/3)
Nemotron-3.5-Super-VL +23 _._ 59 (3/3) +29 _._ 84 (3/3) +6 _._ 25 (3/3)



10 [8]


10 [7]


10 [6]


10 [5]


10 [4]


10 [3]



DABStep


0 100 200 300 400
task position



10 [8]


10 [7]


10 [6]


10 [5]


10 [4]


10 [3]


10 [2]



10 [8]


10 [7]


10 [6]


10 [5]


10 [4]


10 [3]



PolicyDesk


0 200 400 600 800 1000
task position



APIArch


0 100 200 300 400 500
task position



![](../images/source-p28-1.png)

![](../images/source-p28-2.png)

![](../images/source-p28-3.png)

Figure 11 _|_ Memory store size growth against the task position. File store and Mem0 are compared
against each model’s native harness.


memory content than GPT-6.1-Sol, except when using its native harness, Claude Code, suggesting
that Claude Code encourages more extensive memory writes.


_**D.1.2.**_ _**Cross-attempt**_ _**runs**_


We provide detailed token usage statistics for SBV-Hard and SWE-Marathon runs in Figure 12 and

Figure 13 respectively.


For more capable models, such as GPT-6-Astra and Claude-Opus-5.5, external file store memory
matches the accuracy of native ICL, but falls short for less capable models. GPT-6-Astra uses
external file store memory particularly effectively, matching the accuracy of the corresponding ICL
arm while consuming less than one-third as many tokens.


28

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Each marker = one attempt (1-10 per task); total tokens (input incl. cache + output), stopped at first pass



(b) GPT-6.1-Sol

|Col1|84.4%<br>84.4%|Col3|Col4|
|---|---|---|---|
||**68.9%**|||
|||||
|||||
||**Fil**<br>~~**Be**~~|** store: 8**<br>**ICL: 1.3**<br>~~**st-of-N: 8**~~|** 9k**<br>** 3M**<br>~~** 62k**~~|



(e) Nemotron-3.5-Super-VL

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||**4**<br>**5**|**2.2**<br>**3.3**|
|||~~**3**~~<br>|~~**7.8**~~<br>|
||**File s**<br>~~**Best-**~~|** tore: 30.6**<br>**ICL: 22.3**<br>~~**of-N: 39.1**~~|** 4M**<br>** 8M**<br>~~** 4M**~~|



10 [5] 10 [6] 10 [7] 10 [8]



(c) GPT-6-Luna

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||~~**55.6%**~~<br>**55.6%**||
|||**53.3%**<br>||
|||||
|||**File store: 4.2**<br>**ICL: 10.6**<br>~~**Best-of-N: 3.9**~~|** 3M**<br>** 9M**<br>~~** 2M**~~|



10 [5] 10 [6] 10 [7] 10 [8]


File store + binary feedback

ICL + binary feedback

Best-of-N (no memory)



100%


80%


60%


40%


20%


0%


100%


80%


60%


40%


20%



(a) Claude-Sonnet-5.5

|Col1|Col2|93.3<br>84.4|%<br>%|Col5|
|---|---|---|---|---|
|||~~**77.8**~~|||
||||||
||||||
|||**File**<br>~~**Be**~~|** store: 3.08**<br>**ICL: 57**<br>~~**st-of-N: 40**~~|** M**<br>** 6k**<br>~~** 1k**~~|



(d) Qwen3.8-27B



|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||~~**53.3**~~<br>**57.8**|**%**|
||||**53.3**<br>|**%**<br>|
||||||
|||**File s**<br>~~**Best-**~~|** tore: 21.07**<br>**ICL: 13.62**<br>~~**of-N: 22.77**~~|** M**<br>** M**<br>~~** M**~~|


10 [5] 10 [6] 10 [7] 10 [8]



Mean cumulative total tokens per task


Figure 12 _|_ Token usage versus task pass rates for SBV-Hard tasks. The annotated texts indicate
average total tokens one task consumed (all 10 attempts).



File store + oracle feedback
File store + binary feedback



ICL + oracle feedback
ICL + binary feedback



Best-of-N (no memory)



Each marker = one attempt (1-10 per task); total tokens (input incl. cache + output), stopped at first pass


|Col1|Col2|Col3|
|---|---|---|
||||
||||


|Col1|Col2|80.0%<br>73.3%|
|---|---|---|
|||~~**46.7%**~~<br>**53.3%**<br>**60.0%**|
||||


|Col1|Col2|80.0<br>80.0|%<br>%|
|---|---|---|---|
|||~~**46.7**~~<br>**46.7**<br>**53.3**|~~**%**~~<br>**%**<br>**%**|
|||||



|Col1|Col2|86.<br>80.|
|---|---|---|
|||**40.**<br>~~**46.**~~<br>**53.**|


10 [7] 10 [8] 10 [9]


Mean cumulative total tokens per task



100%


75%


50%


25%


0%


100%


75%


50%


25%



(a) GPT-6-Luna


(d) Claude-Haiku-5.5





(b) GPT-6.1-Sol


(e) Claude-Sonnet-5.5



(c) GPT-6-Astra


(f) Claude-Opus-5.5

|Col1|Col2|93.<br>60.|3<br>0|
|---|---|---|---|
|||~~**46.**~~<br>**53.**<br>|~~**7**~~<br>**3**<br>|



10 [7] 10 [8] 10 [9]



![](../images/source-p29-1.png)

0%
10 [7] 10 [8] 10 [9]



Figure 13 _|_ SWE-Marathon pass rates versus total token consumption (a curve to the upper and left
corner is ideal). The exact token usage is in Table 9.


29

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 9 _|_ SWE-Marathon token usage per arm (in millions of tokens): mean cumulative total tokens
per task (millions; input including cache, plus output) after the full 10-attempt budget, with tokens
counted only up to each task’s first pass. Pass rate at attempt 10 in parentheses. Averages are over
the 15 tasks; tasks not launched count as zero tokens.


Model File store + oracle File store + binary ICL + oracle ICL + binary Best-of-N


GPT-6-Luna 630 (26.7%) 1,208 (6.7%) 1,111 (26.7%) 1,103 (20.0%) 1,098 (6.7%)
GPT-6.1-Sol 54 (73.3%) 92 (46.7%) 56 (80.0%) 67 (53.3%) 49 (60.0%)
GPT-6-Astra 48 (80.0%) 246 (46.7%) 178 (80.0%) 439 (53.3%) 56 (46.7%)
Claude-Haiku-5.5 254 (53.3%) 226 (26.7%) 359 (60.0%) 334 (33.3%) 391 (53.3%)
Claude-Sonnet-5.5 227 (80.0%) 164 (46.7%) 474 (86.7%) 478 (40.0%) 551 (53.3%)
Claude-Opus-5.5 203 (93.3%) 396 (60.0%) 200 (93.3%) 481 (46.7%) 527 (53.3%)


Table 10 _|_ DABStep _total_ _fees_ (45 tasks): pass rate per seed and the cause of the variance. The
manual does not say how to combine multiple matching rules for one transaction. The reference
sums all matching rules, which is the most literal reading of ’total fees’. Some runs instead took the
mean or first match.


**Pass** **rate**


**Arm** **s42** **s43** **s44** **Cause** **of** **the** **variance**


**D.2.** **More** **analysis** **on** **the** **results**


_**D.2.1.**_ _**Case**_ _**studies**_ _**on**_ _**seed**_ _**variance**_


Beyond retrieving stale rules, another major failure mode is trusting memory notes without revalidating them, either against the task environment or reason about the validity before re-use. Agents
sometimes overlook available rules, derive an incorrect procedure, and store it in memory. They then
reuse that procedure in later tasks without checking its validity. For example, in DABStep total-fee
calculation tasks (Table 10 and Figure 14), the task definition calls for summing all matching items.
Yet some seeds instead take the mean or the first matching value and treat it as the total. Once
stored in memory, these incorrect aggregation rules are reused without reconsidering whether they
align with the task requirements. In the history rebate tasks in APIArch (Figure 15 and Table 12),
a good seed stored the correct spendable-funds rule after probing the task environment, while some
seeds missed this step and stored a wrong rule for re-use.


**Noise** **notes** **get** **retrieved** **but** **do** **not** **cause** **a** **task** **failure.** For both PolicyDesk and APIArch,
we introduced 100 noise tasks in the task stream. In PolicyDesk these are interruptions that explicitly
change no company policy and forbid operational writes. In APIArch they are routine renaming and
input-correction tasks, plus one-off and temporary entitlement overrides that apply to a single run
only. We therefore audited whether noise content enters memory and degrades later tasks. Noise


30



![](../images/source-p30-1.png)

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


pass fail no verdict


**Total fees (merchant, day/month) (n=45 tasks, stream order)**


**Applicable fee IDs (merchant) (n=45 tasks, stream order)**


Figure 14 _|_ Seed variance across different arms on two template families of DABStep. The cause of
seed variance is presented in Table 10 and 11.


does reach later context. With file memory, the exact noise-specific line was read at the next core
task on 64% of PolicyDesk boundaries and 22% of APIArch boundaries. Sampled ICL histories
contained noise signatures at nearly every probe. With Mem0, noise-specific notes were retrieved on
2% of PolicyDesk core prompts and 7% of APIArch core prompts. We found, however, no instance
in which this content caused a core-task failure.


_**D.2.2.**_ _**On**_ _**compaction**_


**No** **clear** **degradation** **associated** **with** **compaction.** All ICL runs in the cross-task setting
undergo multiple compactions, yet we observe no systematic decline in task pass rate towards the
end of the stream (Figure 16). This observation is consistent with Salle et al. (2026) and Belcak et al.
(2026), who find that compaction largely preserves task precision on current benchmarks. However,

these evaluations use controlled environments that may not capture the clutter and complexity of
real-world workspaces. Given that compaction-related degradation was the most frequently reported
failure mode in our user survey (Figure 2), this discrepancy suggests a gap between benchmark
coverage and practical use. Our results therefore indicate robustness to repeated compaction under
the evaluated conditions, rather than establishing robustness in real-world deployments.


We also examine SWE-Marathon, our longest cross-attempt task suite, where compactions are

frequent, particularly in the ICL arm. Throughout, ICL with oracle feedback performs on par with
File store memory with oracle feedback, which is strong evidence that compaction does not hurt
performance.


31

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


**Claude Sonnet 5.5: APIArch history_rebate tasks (n=88 tasks, stream order)**


composition (2-4 skills/task) workflow (4-6 skills/task) capstone (6-8 skills/task)



pass fail



![](../images/source-p32-1.png)

Figure 15 _|_ History rebate task stream under APIArch, where each task gives the agent 8 orders and
asks it to pay a rebate for each one through the platform’s HTTP API. We have not observed task
performance degradation due to the need of compositing more skills. The seed variance analysis is
available in Table 12.


PolicyDesk: pass rate and compactions
control ICL



100


80


60


40


20


0



100


80


60


40


20


0


20


0



![](../images/source-p32-2.png)

50


0

0 400 800
Task



100


80


60


40


20


0


10


0



Haiku 5.5
46% | 30%


0 400 800
Task



100


80


60


40


20


0


10


0



Sonnet 5.5
65% | 69%


0 400 800
Task



100


80


60


40


20


0


20


0



![](../images/source-p32-3.png)

![](../images/source-p32-4.png)

0 400 800
Task



GPT-6 Luna

52% | 52%



GPT-6.1 Sol

48% | 59%



DeepSeek v4.1

67% | 60%


0 400 800
Task



100


80


60


40


20


0



Qwen3.8-27B

59% | 68%



![](../images/source-p32-5.png)

![](../images/source-p32-6.png)

10


0

0 400 800
Task



![](../images/source-p32-7.png)

![](../images/source-p32-8.png)

![](../images/source-p32-9.png)

![](../images/source-p32-10.png)

![](../images/source-p32-11.png)

![](../images/source-p32-12.png)

![](../images/source-p32-13.png)

Figure 16 _|_ Streaming task pass rates with ICL arm versus control arm. ICL arms trigger many
compactions, yet we have not noticed a decrease in task pass rate relative to the control arm towards
the end of the task stream. All models use their max context length.


32

120


100


80


60


40


20


0



DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


SWE-Marathon v1.1: compactions per model and arm


~~113~~


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|||||||||
|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~|~~9~~||||||||||
|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|||~~73~~|~~73~~|~~73~~|~~73~~|~~73~~|||
|70<br>65<br>~~55~~<br>68|70<br>65<br>~~55~~<br>68|||||||||||||||||||||||||||
|~~34~~|~~34~~||~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|~~34~~<br>38|||31<br>~~36~~|31<br>~~36~~|31<br>~~36~~|31<br>~~36~~||||~~36~~|~~36~~|~~36~~|~~36~~|||
|~~34~~|~~34~~|||||||||||||||||||||||||||
||||||~~13~~<br>~~13~~|~~13~~<br>~~13~~|~~13~~<br>~~13~~|~~13~~<br>~~13~~||20<br>19|20<br>19|20<br>19||||||18||||~~17~~<br>28|~~17~~<br>28|~~17~~<br>28||||
|9|||||0<br>1<br>8<br>||0<br>2<br>1|||0||||||||||||||||||



GPT-6-Luna GPT-6.1-Sol GPT-6-Astra Claude
Haiku 5.5









































Claude
Sonnet 5.5



Claude
Opus 5.5



Filestore + oracle feedback Filestore + binary feedback ICL + oracle feedback ICL + binary feedback Best-of-N


Figure 17 _|_ Number of compactions per model _×_ arm pair triggered for SWE-Marathon tasks.



**Memory writes**

|Haiku 5.5|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|13||||81|7|
|15||||84||
|**Sonnet 5.**|**Sonnet 5.**|**Sonnet 5.**|** 5**|||
|28|28|28||67||
|18|18|||77||
|**Opus 5.5**|**Opus 5.5**|**Opus 5.5**||||
|11||||88||
|18|18|||81||
|**GPT-6 Lun**|**GPT-6 Lun**|**GPT-6 Lun**|** a**|||
||||96|||
||||9|5||
|**GPT-6.1 S**|**GPT-6.1 S**|**GPT-6.1 S**|** ol**|||
|9|||8|4|7|
|11||||85||
|**GPT-6 Ast**|**GPT-6 Ast**|**GPT-6 Ast**|** ra**|||
|9|||8|5|6|
|6||||92||



0 25 50 75 100

% of write calls



**Memory reads**

|Haiku 5.5|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
|36|36|36|||||60||
|31|31|31|||||68||
|**Sonnet 5**|**Sonnet 5**|**Sonnet 5**|** .5**|** .5**|** .5**|** .5**|||
|45|45|45|||||52||
|35|35|35|||||61||
|**Opus 5.5**|**Opus 5.5**|**Opus 5.5**|||||||
|31|31|31|||||68||
|25|25|25|||||75||
|**GPT-6 Lu**|**GPT-6 Lu**|**GPT-6 Lu**|** na**|** na**|** na**|** na**|||
||||9|9|9|9|5||
||||9|9|9|9|7||
|**GPT-6.1 S**|**GPT-6.1 S**|**GPT-6.1 S**|** ol**|** ol**|** ol**|** ol**|||
|17|17||||||80||
|19|19||||||81||
|**GPT-6 As**|**GPT-6 As**|**GPT-6 As**|** tra**|** tra**|** tra**|** tra**|||
|19|19||||||78||
|12|||||||87||



0 25 50 75 100

% of read calls



**Helpful reads: mechanism**

|Haiku 5.5|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|||54|54|54|54|54||26|26||8<br>7|
|46|46||||||32|32|32||8<br>8|
|**Sonnet 5.5**|**Sonnet 5.5**|||||||||||
|29|29||||||61|61|61|||
|||77|77|77|77|77|||||7<br>7|
|**Opus 5.5**|**Opus 5.5**|||||||||||
|30|30||||||60|60|60|||
|29|29||||||53|53|53|||
|**GPT-6 Luna**|**GPT-6 Luna**|||||||||||
|||81|81|81|81|81|||||6<br>6|
|43|43||||||38|38|38||10<br>|
|**GPT-6.1 Sol**|**GPT-6.1 Sol**|||||||||||
|15||63|63|63|63|63|||||13|
|16||44|44|44|44|44|||26|9|9|
|**GPT-6 Astra**|**GPT-6 Astra**|||||||||||
|16||20|20||||41|41|41||10|
|||81|81|81|81|81|||||19|



0 25 50 75 100

% of helpful reads



Helpful Neutral Harmful helpful reads, by mechanism
Artifact restore Spec / codebase
Tooling / scripts Env. gotcha



Spec / codebase
Env. gotcha



Status / progress
Failure diagnosis



Other



Figure 18 _|_ Full memory audits from SWE-Marathon runs. The judge model is Opus-5.5. Artifact
restore means a saved work product (tarball, source mirror, snapshot) that can be unpacked or
copied back into the workspace, which saves rebuilding from scratch; Tooling/scripts mean a
reusable program kept in `/memory` that the agent runs or rewrites, of which the value is in the logic.
Spec/codebase means prose or notes about the task spec or codebase: requirements, API details,
structure, which the agent reads and then writes code itself.


33

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 11 _|_ DABStep _applicable_ _fee_ _IDs_ (45 tasks): pass rate per seed and the cause of the variance.A
fee rule has two kinds of condition: merchant conditions (account type, MCC, capture delay,
monthly volume and fraud band) and transaction conditions (card scheme, credit/debit, ACI,
domestic/international). Both must be checked, the second against the merchant’s actual transactions.
Some file-store seeds checked only the merchant conditions, which returns every rule that could
apply to the merchant (47 IDs) instead of the rules its transactions triggered (10), and saved this
partial check in memory as the method for later tasks.


**Pass** **rate**


**Arm** **s42** **s43** **s44** **Cause** **of** **the** **variance**


**D.3.** **More** **ablations**


_**D.3.1.**_ _**On**_ _**Mem0**_ _**memory**_ _**extractor**_ _**model**_


By default, we use GPT-6-Luna to extract memories after each session (task). To test whether a
more capable extractor improves performance, we compare GPT-6-Luna with GPT-6.1-Sol while
keeping Sonnet-5.5 as the agent on PolicyDesk. As shown in Table 13, GPT-6.1-Sol yields no clear
improvement: any effect of extractor capability is small relative to the substantial variation across
seeds.


_**D.3.2.**_ _**How**_ _**self-improvement**_ _**change**_ _**with**_ _**model**_ _**capability?**_


In Figure 7, we observe that the clear advantage over Best-of-N baseline appears when the model is
more capable (in terms of size) and when the feedback is more detailed (oracle compared to binary
feedback). We further check models from different generations in Figure 19.


Filestore + oracle feedback



![](../images/source-p34-1.png)

|GPT Sol: 5.6 vs 6.1|Col2|
|---|---|
|||
|73.3|73.3|
||~~40.~~|
|||


1 2 3 4 5 6 7 8 9 10



100%


80%


60%


40%


20%





0%

|Claude Sonnet: 5 vs 5.5|Col2|
|---|---|
|~~80.~~|~~80.~~|
|||
||~~40.~~|
|||
|~~Claude Sonnet 5~~<br>Claude Sonnet 5.5|~~Claude Sonnet 5~~<br>Claude Sonnet 5.5|

1 2 3 4 5 6 7 8 9 10



![](../images/source-p34-2.png)

Attempts per task


Figure 19 _|_ The newer models’ pass rates rise more over repeated attempts with memory and
feedback.


34

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 12 _|_ APIArch _history_rebate_ (88 tasks): pass rate per seed and the cause of the variance. The
correct spendable-funds rule is `posted` _−_ `holds` _−_ `account` `reserve` ; the per-order reserve must
_not_ be subtracted. Runs differ in whether they learned this rule, and whether it was stored in a

form that was reliably reused.


**Pass** **rate**


**Arm** **s42** **s43** **s44** **Cause** **of** **the** **variance**


Table 13 _|_ Mem0 extractor ablation on PolicyDesk (Sonnet-5.5 agent). Core-task pass rate (%) per
seed, over the 900 core tasks.


Seed GPT-6-Luna GPT-6.1-Sol Δ (pts)


42 80.3 82.1 +1 _._ 8
43 54.9 37.9 _−_ 17 _._ 0
44 54.6 49.3 _−_ 5 _._ 2


Mean 63.3 56.4 _−_ 6 _._ 8


35



![](../images/source-p35-1.png)

