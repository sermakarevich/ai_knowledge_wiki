# **DejaVuBench: Do Agents Learn from Experience** **over Ultra-Long Horizons?**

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
