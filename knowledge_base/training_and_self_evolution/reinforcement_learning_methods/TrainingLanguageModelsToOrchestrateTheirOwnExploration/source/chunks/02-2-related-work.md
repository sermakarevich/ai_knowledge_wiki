# **2. Related Work**

### **2. Related Work**


**Test-time compute and reasoning harnesses.** Early approaches to scaling test-time compute largely
viewed exploration through the lens of stochastic sampling: a model explores by generating diverse candidate solutions, which are then selected or aggregated through methods such as best-of- _𝑁_ and majority
voting [3, 7, 45, 48]. Rather than sampling complete solutions independently, other early approaches
instead perform search over intermediate reasoning states and allow exploration to branch from these
partial solutions [15, 51, 55]. However, such methods still largely depend on sampling a successful
reasoning path within a single reasoning trace. To overcome this limitation, a complementary line of work
investigates how to extend reasoning over longer horizons by allowing additional computation to build
upon previous attempts. Approaches include iterative refinement [21, 25, 31], budget forcing [27], and
adaptive allocation of sequential and parallel compute [37]. More recent approaches support longer or
more structured inference through repeated model calls, compaction, and aggregation [8, 23, 36, 41, 49],
while Recursive Language Models (RLMs) [53] further generalize this paradigm by allowing models to
recursively decompose problems and invoke additional model calls. Although these approaches substantially expand the amount of test-time compute used by the model, the discovery of new problem-solving
directions remains largely driven by the CoTs generated within individual model calls. As we show in
Section 3, these CoTs tend to contract toward previously established approaches, which in turn limits the
extent to which additional computation enables exploration of different regions of the search space. This
motivates our focus on explicitly learning to direct exploration across model calls, rather than relying on
new directions to emerge implicitly through sampling or continued reasoning.


**Multi-agent RL and orchestration.** Another line of work studies how multiple LLMs can jointly allocate
computation to solve tasks, including through multi-agent debate, mixture-of-agents, and multi-agent
training [11, 26, 30, 42]. Methods such as APR [29] and PARL [17] learn to coordinate parallel reasoning
through adaptive subagent invocation and delegation, while others train shared policies for recursive
delegation [13] or task decomposition and tool selection [38, 52]. These approaches often consider tasks
such as browsing or software engineering, where problems admit relatively natural decompositions into
independent subtasks. Here, models already have access to easy priors for identifying and delegating
subtasks, with training primarily aiming to improve the coordination and utilization of parallel compute.
In contrast, our work considers open-ended reasoning problems where promising directions of exploration
are not known in advance and must be identified by the model on the fly. We find that existing LLMs
struggle to exhibit the behaviors required for effective exploration orchestration, often solving problems
themselves rather than delegating, proposing redundant directions, or terminating prematurely (Section 3.3). Our direct comparison with PARL-style training (Section 5.3) further demonstrates that existing
parallel-agent RL architectures do not readily induce these behaviors in our setting. Thus, while **`LOrE`**
shares architectural similarity with prior multi-agent RL methods, our central contribution is to study and
train the distinct behaviors required to sustain productive exploration on long-horizon reasoning tasks.


3

Training Language Models to Orchestrate Their Own Exploration


**Exploration on hard problems.** Recent work identifies exploration within CoTs as a major bottleneck
when solving difficult, long-horizon reasoning tasks [22, 32, 34, 35]. Prior work addresses this through
prompt-length curricula [35], hint-guided training [22, 32, 54], or selectively optimizing high-entropy
tokens within the CoT [44]. However, sustaining exploration over long reasoning horizons remains
challenging. In particular, Xu et al. [50] find that uncertainty decreases as reasoning progresses, consistent
with our observation that CoTs increasingly concentrate on previously established approaches rather than
exploring new directions. Concurrently, Cai et al. [4] identify “idea basins” in long-horizon autoresearch
agents, and find that agents often become stuck in localized regions of the solution space. They propose
periodically forking trajectories and resetting conversational context to encourage exploration beyond
these basins. Together, these findings point to a common challenge: additional test time compute does
not necessarily lead to exploration of new directions. We instead study how to sustain exploration _across_
coordinated reasoning trajectories by explicitly training an orchestrator to allocate test-time compute
toward complementary directions rather than repeatedly revisiting the same regions of the search space.
