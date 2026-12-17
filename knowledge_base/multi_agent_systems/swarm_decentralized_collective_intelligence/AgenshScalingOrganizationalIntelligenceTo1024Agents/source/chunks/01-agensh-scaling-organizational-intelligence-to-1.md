# **Agensh: Scaling Organizational Intelligence to 1,024 Agents**

## **Agensh: Scaling Organizational Intelligence to 1,024 Agents**

**Zhihao Zhan** _[∗]_ **Ting Song** _[∗]_ **Li Dong** _[†]_

**Shaohan Huang** **Jianxun Lian** **Yan Xia** _[†]_ **Furu Wei** _[†]_

Microsoft Research
```
              https://aka.ms/GeneralAI

```

A multi-agent system can reduce latency on complex tasks by executing work concurrently.
Several pioneering harness frameworks support multi-agent systems. However, the scalability of current multi-agent harnesses is often constrained by a central orchestrator’s capacity
to allocate tasks and coordinate workers. To address this limitation, we introduce Agensh, a
scalable self-organized multi-agent harness without a central orchestrator: concurrent workers execute a multi-agent cooperation loop, continuously gathering context, claiming and
self-assigning sub-tasks, taking action and sharing findings, verifying results, and merging
progress in an asynchronous manner. The loop is supported by the agentic organization
infrastructure comprising three components: a shared workspace holds proposed, ongoing,
and completed work; a message interface lets workers communicate; and shared context
retains reusable findings and work intentions. To test the scalability of Agensh, we evaluate
it on the five hardest ProgramBench tasks with GPT-5.6-sol (high). Scaling from 1 to
128 agents raises the mean final test-pass rate from 19.31% to 28.78%, an approximately
49% relative improvement. Larger organizations reach comparable test-pass rates earlier.
On `pandoc`, scaling from 1 to 1,024 agents raises the final test-pass rate from 33.89% to
55.06%. Worker trajectories further show that different forms of self-organized cooperation
gradually emerges and standardizes as the organization grows. These results reveal the
number of agents as a new scaling dimension for multi-agent organizations to expand the
frontier of general intelligence, offering a practical solution for complex tasks under hard
latency constraints or time budgets.

    - **Project Page:** `[https://aka.ms/Agensh](https://aka.ms/Agensh)`

     - **Code:** `[https://github.com/microsoft/Agensh](https://github.com/microsoft/Agensh)`

![](../images/source-p1-1.png)

Figure 1: Scaling from 1 to 1,024 agents on building `pandoc` [1] from scratch under 6h budget
without Internet access. Final test-pass rate rises from 33.89% for 1 agent to 55.06% for 1,024
agents. As the organization grows, emergent self-organized cooperation gradually expands from peer
coordination to multi-worker integration, standardized workflows, and specialized roles.

_∗_ Equal contribution. _†_ Corresponding authors.

Technical report.

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

Previous: workers organized by orchestrator Agensh: self-organized cooperation via infrastructure

Figure 2: Comparison of multi-agent system. In previous work, cooperation among agent workers is
constrained by the capacity of a central orchestrator. In Agensh, self-organized workers share their
state and communicate their progress through the lightweight agentic organization infrastructure.

**1** **Introduction**

Single-agent systems allow large language models to perceive context, take actions through tools,
update state, and iteratively progress toward a goal [2, 3]. However, their capability is bounded by
one context window, one action stream, and one memory stream. The sequential execution constraint
imposes high latency on complex real-world tasks. When we want to overcome these constraints, we
need to scale the number of agents in multi-agent systems [4].

Several pioneering harness frameworks support multi-agent systems, including Codex sub-agent,
Claude Code sub-agent and agent teams, Copilot fleet, and Kimi Agent Swarm [5, 6, 7, 8, 9]. These
frameworks widely adopt an orchestrator-worker structure, in which a main agent plans, decomposes
tasks, assigns them to concurrent workers, and manages them. This structure usually requires a
trained orchestrator to plan and decompose tasks effectively [9]. However, the scalability of the
overall system remains fundamentally limited by the orchestrator’s capacity to manage and coordinate
its workers and integrate their contributions [10, 11, 12].

To address this limitation, we introduce Agensh, a scalable multi-agent organization harness without
a central orchestrator. Self-organized workers run concurrently and asynchronously, and share
their state and progress through the lightweight agentic organization infrastructure, as illustrated in
Figure 2. The infrastructure consists of three coordination components: a shared workspace that holds
the organization’s ongoing and integrated work, a message interface that carries organization-wide
announcements and urgent direct messages, and shared context that retains peers’ reusable findings
and work intentions.

Agensh further couples an asynchronous cooperation loop based on the infrastructure for each worker.
In each loop iteration, a worker first gathers context for the shared user’s goal and reads peer progress,
and claims a sub-task to carry out itself. After addressing the potential overlaps or conflicts through
messages, the worker takes action to solve the sub-task using available tools. During this work, it
updates the shared context whenever it establishes findings that may help other workers. Finally,
after its work is finished and verified, the worker merges its progress into the shared workspace
and loops back to gathering context for its next sub-task. Overall, the multi-agent cooperation loop
enables workers to turn individual progress into collected contributions, while the infrastructure
makes accumulated work, findings, and messages accessible throughout the organization.

We test the scalability of Agensh on ProgramBench [13], one of the most challenging benchmarks for
agentic software engineering, where an agent organization must reproduce the behavior of reference
software without Internet access given a 6h budget. We select the five most difficult tasks, whose
reference repositories comprise thousands of files, with source code spanning millions of bytes. In
our experiments, increasing the organization from 1 to 128 agents raises the mean final test-pass rate
across the five tasks from 19.31% to 28.78%, an approximately 49% relative improvement. Larger

2

![](../images/source-p2-1.png)

![](../images/source-p2-2.png)

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

Workers 1..N

![](../images/source-p3-1.png)

Asynchronous read Concurrent write

Figure 3: Agensh multi-agent cooperation loop. Workers concurrently gather context, claim sub-tasks,
take action, verify results, merge progress, in a self-organized manner, and repeat until the user’s goal
is achieved. All workers proceed asynchronously and share progress through the infrastructure.

organizations can reach comparable test-pass rates earlier, showing that more concurrent agents can
reduce the latency to a given level of performance. On `pandoc`, scaling from 1 to 1,024 agents raises
the final test-pass rate from 33.89% to 55.06%. Recorded trajectories further reveal progressively
broader forms of self-organized cooperation as the organization grows, from peer coordination
and multi-worker integration to standardized workflows and specialized roles at organization scale.
Overall, Agensh reveals agent count as a new scaling dimension for multi-agent organizations: it not
only offers a practical solution for complex tasks under hard latency constraints or time budgets, but
also shows how scaling a multi-agent organization can expand the frontier of general intelligence.

**2** **Multi-Agent Organization Harness**

In this section, we introduce Agensh, which couples a multi-agent cooperation loop with the agentic
organization infrastructure. The multi-agent cooperation loop guides all workers in turning individual
progress into verified contribution integrated with the organization’s work. The infrastructure makes
accumulated work, findings and messages available across the multi-agent organization.

**2.1** **Multi-Agent Cooperation Loop**

The core abstraction of a harness is its loop. As illustrated in Figure 3, each worker in Agensh
executes the following five-step cooperation loop concurrently and asynchronously:

1. **Gather** **context.** The worker reads the shared user’s goal, current state, peer progress and
messages, and accumulated findings to understand what has been accomplished and what
remains. It also interacts with the environment to identify and plan its next useful steps.

2. **Claim sub-task.** The worker proposes a sub-task to do and announces its scope as a `CLAIM`
appended to the _shared_ _context_ . When two workers’ claims overlap or conflict, they are
encouraged to resolve the issue through _direct messages_ .

3. **Take action.** The worker works locally to solve the sub-task it proposed by interacting with the
environment through available tools. It also reports intermediate progress through the _shared_
_context_ whenever it establishes findings that may help other workers.

4. **Verify results.** The worker matches its local progress against the sub-task’s acceptance criteria.
If it does not satisfy those criteria, the worker revises its approach until the criteria are met.

5. **Merge progress.** The worker makes its contribution available to peers by merging it into the
_shared workspace_ . Then it publishes an update describing what is changed, the underlying idea,
and verification evidence so that peers can build on the result. If the merge is blocked by a
conflict, the worker incorporates the latest peer progress, resolves the conflict, and merges again.

3

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

Loop

![](../images/source-p4-1.png)

Figure 4: Agensh organization infrastructure. The shared workspace holds the organization’s ongoing
and integrated work, the message interface carries organization-wide announcements and urgent
targeted communication, and shared context retains reusable findings and claims of work. Together,
these infrastructure components sustain a persistent, self-organized multi-agent organization.

After merging progress in step 5, the worker goes back to step 1 and gathers context for its next
sub-task again, based on newly integrated work and the latest peer updates. By proposing and
claiming their own sub-tasks, workers self-organize sub-task discovery and allocation across the
organization. They proceed asynchronously, allowing each worker to continue without waiting for all
peers to complete an iteration. As workers repeat this process, their findings and verified contributions
accumulate through the shared infrastructure, driving the organization towards the user’s goal.

**2.2** **Agentic Organization Infrastructure**

Workers in a multi-agent organization need to access one another’s work, communicate about their
sub-tasks, and retain findings to guide their next steps. As illustrated in Figure 4, Agensh supports
three coordination mechanisms: a _shared workspace_, a _message interface_, and _shared context_ .

**Shared** **workspace.** The shared workspace is a file system intended to hold the organization’s
work, including under development and integrated results. It is expected to support concurrent writes
and asynchronous reads, allowing workers to develop separate contributions while accessing work
published by peers. It should also preserve the version history and support merging contributions,
exposing the merge conflict for workers to backtrack and resolve. In Agensh, we use a Git platform
to manage the shared workspace. Workers modify private checkouts and branches and integrate their
contributions into a main branch. Git records the provenance of changes and detects textual merge
conflicts, while hosting issues and pull requests for all.
