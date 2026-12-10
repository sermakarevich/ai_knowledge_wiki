[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** Prior test-time compute, multi-agent orchestration, and exploration methods expand compute or coordinate subagents but still rely on within-call CoTs or natural task decompositions, motivating explicit training of an orchestrator that directs exploration across coordinated trajectories.
## Key points
- Early test-time scaling treated exploration as stochastic sampling of full solutions, aggregated via best-of-N and majority voting [3, 7, 45, 48].
- Search-over-reasoning-states methods branch from partial solutions [15, 51, 55], but still depend on sampling a successful path within a single reasoning trace.
- Longer-horizon inference methods — iterative refinement [21, 25, 31], budget forcing [27], adaptive sequential/parallel allocation [37], repeated calls with compaction and aggregation [8, 23, 36, 41, 49], and Recursive Language Models [53] — expand compute yet leave discovery of new directions driven by CoTs inside individual calls.
- The chunk claims those CoTs contract toward previously established approaches (shown in Section 3), limiting how much extra compute explores new regions of the search space.
- Multi-agent methods (debate, mixture-of-agents, multi-agent training [11, 26, 30, 42]; APR [29], PARL [17], recursive delegation [13], decomposition and tool selection [38, 52]) target tasks like browsing or software engineering with natural independent subtasks, where training mainly improves coordination of parallel compute.
- In contrast, this work targets open-ended reasoning where promising directions are unknown in advance; existing LLMs instead solve problems themselves rather than delegating, propose redundant directions, or terminate prematurely (Section 3.3), and PARL-style training does not readily induce the needed behaviors (Section 5.3).
- Prior exploration fixes use prompt-length curricula [35], hint-guided training [22, 32, 54], or optimizing high-entropy CoT tokens [44]; Xu et al. [50] find uncertainty decreases as reasoning progresses, and Cai et al. [4] find "idea basins" where auto-research agents get stuck, proposing periodic forking and context resets.
---
## Test-time compute and reasoning harnesses
**Covers:** Related work: test-time compute and reasoning harnesses, multi-agent RL/orchestration, and exploration on hard problems

Early approaches scaled test-time compute via stochastic sampling of diverse complete solutions, selected or aggregated through best-of-N and majority voting [3, 7, 45, 48]. Others searched over intermediate reasoning states and branched from partial solutions [15, 51, 55], but still depended on sampling a successful path within a single trace.

A complementary line extends reasoning over longer horizons by building on previous attempts: iterative refinement [21, 25, 31], budget forcing [27], adaptive allocation of sequential and parallel compute [37], repeated model calls with compaction and aggregation [8, 23, 36, 41, 49], and Recursive Language Models (RLMs) [53] that recursively decompose problems and invoke additional calls.

The chunk's verdict on this line:

> "Although these approaches substantially expand the amount of test-time compute used by the model, the discovery of new problem-solving directions remains largely driven by the CoTs generated within individual model calls."

Since those CoTs contract toward established approaches (Section 3), extra compute alone does not explore different search-space regions — motivating explicit learning to direct exploration across model calls.

## Multi-agent RL and orchestration
**Covers:** Related work: test-time compute and reasoning harnesses, multi-agent RL/orchestration, and exploration on hard problems

Another line jointly allocates computation across multiple LLMs via multi-agent debate, mixture-of-agents, and multi-agent training [11, 26, 30, 42]. APR [29] and PARL [17] coordinate parallel reasoning through adaptive subagent invocation and delegation; others train shared policies for recursive delegation [13] or task decomposition and tool selection [38, 52].

These approaches typically assume tasks such as browsing or software engineering with relatively natural decompositions into independent subtasks, where models already have easy priors for identifying and delegating subtasks and training improves coordination and utilization of parallel compute. This work instead considers open-ended reasoning where promising directions must be identified on the fly, and reports that existing LLMs struggle with orchestration — solving problems themselves rather than delegating, proposing redundant directions, or terminating prematurely (Section 3.3) — with PARL-style training failing to induce the behaviors in this setting (Section 5.3):

> "Thus, while **`LOrE`** shares architectural similarity with prior multi-agent RL methods, our central contribution is to study and train the distinct behaviors required to sustain productive exploration on long-horizon reasoning tasks."

## Exploration on hard problems
**Covers:** Related work: test-time compute and reasoning harnesses, multi-agent RL/orchestration, and exploration on hard problems

Recent work identifies exploration within CoTs as a major bottleneck on difficult, long-horizon reasoning tasks [22, 32, 34, 35]. Prior fixes include prompt-length curricula [35], hint-guided training [22, 32, 54], and selectively optimizing high-entropy tokens within the CoT [44], but sustaining exploration over long horizons remains challenging.

Two findings are cited as consistent with the paper's contraction observation: Xu et al. [50] find uncertainty decreases as reasoning progresses, matching CoTs concentrating on established approaches; concurrently, Cai et al. [4] identify "idea basins" in long-horizon auto-research agents that get stuck in localized solution-space regions, proposing periodic trajectory forking and conversational-context resets.

> "Together, these findings point to a common challenge: additional test time compute does not necessarily lead to exploration of new directions."

The stated contrast: instead of within-trajectory fixes, this work sustains exploration *across* coordinated reasoning trajectories by explicitly training an orchestrator to allocate test-time compute toward complementary directions rather than repeatedly revisiting the same regions.
