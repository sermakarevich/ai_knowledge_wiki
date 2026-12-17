> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agensh Overview and Scaling Claim
**In one sentence:** Agensh replaces the central orchestrator with self-organized concurrent workers running a gather–claim–act–verify–merge loop over shared workspace, messaging, and shared context, and scaling that organization from 1 to 128 agents (and to 1,024 on `pandoc`) substantially raises ProgramBench test-pass rates while reaching given performance levels earlier.
## Key points
- Current multi-agent harnesses are limited because a central orchestrator's capacity to allocate tasks and coordinate workers bounds overall scalability.
- Agensh removes the central orchestrator: concurrent workers run a five-step cooperation loop — gather context, claim a sub-task, take action, verify results, merge progress — asynchronously and repeat until the user's goal is achieved.
- The loop is supported by three infrastructure components: a shared workspace holding proposed, ongoing, and completed work; a message interface for worker communication; and shared context retaining reusable findings and work intentions.
- Single-agent systems are bounded by one context window, one action stream, and one memory stream, and their sequential execution imposes high latency on complex real-world tasks.
- On the five hardest ProgramBench tasks with GPT-5.6-sol (high) under a 6h budget without Internet access, scaling from 1 to 128 agents raises the mean final test-pass rate from 19.31% to 28.78%, an approximately 49% relative improvement.
- Larger organizations reach comparable test-pass rates earlier, so more concurrent agents reduce latency to a given level of performance.
- On `pandoc`, scaling from 1 to 1,024 agents raises the final test-pass rate from 33.89% to 55.06%, and worker trajectories show self-organized cooperation emerging and standardizing as the organization grows — from peer coordination to multi-worker integration, standardized workflows, and specialized roles.
---
## Paper framing and scaling claim
**Covers:** Title/abstract — paper framing and headline results (Figures 1–2)

> "A multi-agent system can reduce latency on complex tasks by executing work concurrently."

> "To address this limitation, we introduce Agensh, a scalable self-organized multi-agent harness without a central orchestrator: concurrent workers execute a multi-agent cooperation loop, continuously gathering context, claiming and self-assigning sub-tasks, taking action and sharing findings, verifying results, and merging progress in an asynchronous manner."

- Authors: Zhihao Zhan (*), Ting Song (*), Li Dong (†), Shaohan Huang, Jianxun Lian, Yan Xia (†), Furu Wei (†); Microsoft Research; technical report.
- Project page: `https://aka.ms/Agensh`; code: `https://github.com/microsoft/Agensh`.
- The loop is supported by "the agentic organization infrastructure comprising three components: a shared workspace holds proposed, ongoing, and completed work; a message interface lets workers communicate; and shared context retains reusable findings and work intentions."
- Evaluation: five hardest ProgramBench tasks with GPT-5.6-sol (high); 1→128 agents raises mean final test-pass rate from 19.31% to 28.78% ("an approximately 49% relative improvement"); "Larger organizations reach comparable test-pass rates earlier."
- On `pandoc`, 1→1,024 agents raises the final test-pass rate from 33.89% to 55.06%.
- "Worker trajectories further show that different forms of self-organized cooperation gradually emerges and standardizes as the organization grows."
- Stated conclusion: "These results reveal the number of agents as a new scaling dimension for multi-agent organizations to expand the frontier of general intelligence, offering a practical solution for complex tasks under hard latency constraints or time budgets."

![Scaling from 1 to 1,024 agents on building pandoc from scratch under 6h budget without Internet access](images/source-p1-1.png)

> "Figure 1: Scaling from 1 to 1,024 agents on building `pandoc` [1] from scratch under 6h budget without Internet access. Final test-pass rate rises from 33.89% for 1 agent to 55.06% for 1,024 agents. As the organization grows, emergent self-organized cooperation gradually expands from peer coordination to multi-worker integration, standardized workflows, and specialized roles."

## Prior harnesses and the orchestrator bottleneck
**Covers:** Section 1 — Introduction (single-agent limits; orchestrator-worker prior work; Figure 2)

> "Single-agent systems allow large language models to perceive context, take actions through tools, update state, and iteratively progress toward a goal [2, 3]. However, their capability is bounded by one context window, one action stream, and one memory stream."

- "The sequential execution constraint imposes high latency on complex real-world tasks. When we want to overcome these constraints, we need to scale the number of agents in multi-agent systems [4]."
- Pioneering harness frameworks named: "Codex sub-agent, Claude Code sub-agent and agent teams, Copilot fleet, and Kimi Agent Swarm [5, 6, 7, 8, 9]."
- These frameworks "widely adopt an orchestrator-worker structure, in which a main agent plans, decomposes tasks, assigns them to concurrent workers, and manages them," which "usually requires a trained orchestrator to plan and decompose tasks effectively [9]."
- Bottleneck claim: "the scalability of the overall system remains fundamentally limited by the orchestrator's capacity to manage and coordinate its workers and integrate their contributions [10, 11, 12]."

> "Figure 2: Comparison of multi-agent system. In previous work, cooperation among agent workers is constrained by the capacity of a central orchestrator. In Agensh, self-organized workers share their state and communicate their progress through the lightweight agentic organization infrastructure."

![Previous workers organized by orchestrator versus Agensh self-organized cooperation via infrastructure, part 1](images/source-p2-1.png)

![Previous workers organized by orchestrator versus Agensh self-organized cooperation via infrastructure, part 2](images/source-p2-2.png)

## Agensh overview: self-organized loop plus infrastructure
**Covers:** Section 1 — Agensh overview; Section 2 intro (Figures 3–4)

> "To address this limitation, we introduce Agensh, a scalable multi-agent organization harness without a central orchestrator. Self-organized workers run concurrently and asynchronously, and share their state and progress through the lightweight agentic organization infrastructure, as illustrated in Figure 2."

- "The infrastructure consists of three coordination components: a shared workspace that holds the organization's ongoing and integrated work, a message interface that carries organization-wide announcements and urgent direct messages, and shared context that retains peers' reusable findings and work intentions."
- Per-iteration loop summary: "a worker first gathers context for the shared user's goal and reads peer progress, and claims a sub-task to carry out itself. After addressing the potential overlaps or conflicts through messages, the worker takes action to solve the sub-task using available tools. During this work, it updates the shared context whenever it establishes findings that may help other workers. Finally, after its work is finished and verified, the worker merges its progress into the shared workspace and loops back to gathering context for its next sub-task."
- "Overall, the multi-agent cooperation loop enables workers to turn individual progress into collected contributions, while the infrastructure makes accumulated work, findings, and messages accessible throughout the organization."
- Test setting restated: "ProgramBench [13], one of the most challenging benchmarks for agentic software engineering, where an agent organization must reproduce the behavior of reference software without Internet access given a 6h budget"; the five most difficult tasks have "reference repositories comprise thousands of files, with source code spanning millions of bytes."
- Restated scaling results: 1→128 agents raises the mean final test-pass rate "from 19.31% to 28.78%, an approximately 49% relative improvement"; "larger organizations can reach comparable test-pass rates earlier"; on `pandoc`, 1→1,024 agents raises the final rate "from 33.89% to 55.06%"; trajectories reveal "progressively broader forms of self-organized cooperation," "from peer coordination and multi-worker integration to standardized workflows and specialized roles at organization scale."
- "Overall, Agensh reveals agent count as a new scaling dimension for multi-agent organizations: it not only offers a practical solution for complex tasks under hard latency constraints or time budgets, but also shows how scaling a multi-agent organization can expand the frontier of general intelligence."
- Section 2 framing: "we introduce Agensh, which couples a multi-agent cooperation loop with the agentic organization infrastructure. The multi-agent cooperation loop guides all workers in turning individual progress into verified contribution integrated with the organization's work. The infrastructure makes accumulated work, findings and messages available across the multi-agent organization."

![Agensh multi-agent cooperation loop](images/source-p3-1.png)

> "Figure 3: Agensh multi-agent cooperation loop. Workers concurrently gather context, claim sub-tasks, take action, verify results, merge progress, in a self-organized manner, and repeat until the user's goal is achieved. All workers proceed asynchronously and share progress through the infrastructure."

## Multi-agent cooperation loop (five steps)
**Covers:** Section 2.1 — Multi-Agent Cooperation Loop

> "The core abstraction of a harness is its loop. As illustrated in Figure 3, each worker in Agensh executes the following five-step cooperation loop concurrently and asynchronously:"

1. "**Gather** **context.** The worker reads the shared user's goal, current state, peer progress and messages, and accumulated findings to understand what has been accomplished and what remains. It also interacts with the environment to identify and plan its next useful steps."
2. "**Claim sub-task.** The worker proposes a sub-task to do and announces its scope as a `CLAIM` appended to the _shared_ _context_ . When two workers' claims overlap or conflict, they are encouraged to resolve the issue through _direct messages_ ."
3. "**Take action.** The worker works locally to solve the sub-task it proposed by interacting with the environment through available tools. It also reports intermediate progress through the _shared_ _context_ whenever it establishes findings that may help other workers."
4. "**Verify results.** The worker matches its local progress against the sub-task's acceptance criteria. If it does not satisfy those criteria, the worker revises its approach until the criteria are met."
5. "**Merge progress.** The worker makes its contribution available to peers by merging it into the _shared workspace_ . Then it publishes an update describing what is changed, the underlying idea, and verification evidence so that peers can build on the result. If the merge is blocked by a conflict, the worker incorporates the latest peer progress, resolves the conflict, and merges again."
- Looping and asynchrony: "After merging progress in step 5, the worker goes back to step 1 and gathers context for its next sub-task again, based on newly integrated work and the latest peer updates. By proposing and claiming their own sub-tasks, workers self-organize sub-task discovery and allocation across the organization. They proceed asynchronously, allowing each worker to continue without waiting for all peers to complete an iteration. As workers repeat this process, their findings and verified contributions accumulate through the shared infrastructure, driving the organization towards the user's goal."

## Agentic organization infrastructure (shared workspace)
**Covers:** Section 2.2 — Agentic Organization Infrastructure (shared workspace portion in this chunk)

> "Workers in a multi-agent organization need to access one another's work, communicate about their sub-tasks, and retain findings to guide their next steps. As illustrated in Figure 4, Agensh supports three coordination mechanisms: a _shared workspace_, a _message interface_, and _shared context_ ."

- "**Shared** **workspace.** The shared workspace is a file system intended to hold the organization's work, including under development and integrated results."
- "It is expected to support concurrent writes and asynchronous reads, allowing workers to develop separate contributions while accessing work published by peers."
- "It should also preserve the version history and support merging contributions, exposing the merge conflict for workers to backtrack and resolve."
- "In Agensh, we use a Git platform to manage the shared workspace. Workers modify private checkouts and branches and integrate their contributions into a main branch. Git records the provenance of changes and detects textual merge conflicts, while hosting issues and pull requests for all."

![Agensh organization infrastructure](images/source-p4-1.png)

> "Figure 4: Agensh organization infrastructure. The shared workspace holds the organization's ongoing and integrated work, the message interface carries organization-wide announcements and urgent targeted communication, and shared context retains reusable findings and claims of work. Together, these infrastructure components sustain a persistent, self-organized multi-agent organization."
