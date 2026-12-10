---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Agensh: Scaling Organizational Intelligence to 1,024 Agents

### Q1. What bottleneck motivates Agensh, and what does it replace the central orchestrator with?

> [!tip]- Answer
> Prior orchestrator-worker harnesses are limited by the orchestrator's capacity to allocate tasks, coordinate workers, and integrate contributions. Agensh replaces it with identical peer workers running an asynchronous gather–claim–act–verify–merge loop over shared infrastructure. See [[wiki/01-agensh-overview|Agensh: Scaling Organizational Intelligence to 1,024]].

### Q2. What are the five steps of the Agensh worker cooperation loop, in order?

> [!tip]- Answer
> The worker gathers context, claims a sub-task via a CLAIM entry, takes action locally with tools, verifies results against acceptance criteria (revising until met), and merges progress into the shared workspace with an update. After merging it loops back to gathering context for the next sub-task. See [[wiki/02-cooperation-loop-and-infrastructure|Cooperation Loop and Infrastructure]].

### Q3. What are the three shared infrastructure components and what role does each play?

> [!tip]- Answer
> The shared workspace (Git/Gitea) holds proposed, ongoing, and integrated work with version history and merge-conflict exposure. The message interface (Mattermost channel plus direct messages) carries announcements and urgent one-to-one coordination. Shared context is an append-only typed board of reusable findings and work intentions. See [[wiki/02-cooperation-loop-and-infrastructure|Cooperation Loop and Infrastructure]].

### Q4. What are the shared-context board entry types and the key discipline rules?

> [!tip]- Answer
> Entry types are OBSERVED, FACT, FAIL, CLAIM, and PATCH_SUMMARY (files= | idea= | evidence=), with FAIL the highest-value entry since it stops peers wasting budget. Entries are capped at 100 chars (300 for PATCH_SUMMARY, long version via board_unfold), peers must not re-derive a FACT or retry a FAIL, and board_grep searches full history with `,` as OR and `&` as AND. See [[wiki/02-cooperation-loop-and-infrastructure|Cooperation Loop and Infrastructure]].

### Q5. What are the headline scaling numbers, and what latency effect does scale produce?

> [!tip]- Answer
> With GPT-5.6-sol (high) on the five hardest ProgramBench tasks, mean final test-pass rate rises from 19.31% (1 agent) to 28.78% (128 agents), about a 49% relative gain; on pandoc, 1→1,024 agents raises it from 33.89% to 55.06% under a 6h offline budget. Larger organizations also reach a given pass rate earlier, e.g. 128 agents exceed 30% on pandoc at 30 minutes versus 90 minutes for 8 agents. See [[wiki/03-scaling-results-and-emergent-cooperation|Scaling Results and Emergent Self-Organized Cooperation]].

### Q6. How does emergent cooperation change at 8, 32, 128, and 1,024 agents?

> [!tip]- Answer
> At 8 agents workers coordinate implementation (agreeing on interfaces, resolving claim overlaps); at 32 they manage multi-worker integration (counterexample-driven withdrawal, fix, re-review, merge). At 128 they specialize and standardize (reviewer choice by prior experience, integration handoff, negotiated reuse of integration protocols); at 1,024 integrator and expertise roles reach organization scale with selection among candidates and takeover after failures. See [[wiki/03-scaling-results-and-emergent-cooperation|Scaling Results and Emergent Self-Organized Cooperation]].

### Q7. What is the rebuild goal and what are the three iron rules in the worker prompt?

> [!tip]- Answer
> The team must rebuild from scratch a codebase reproducing the reference binary at /opt/pbench/executable, probed via --help and inputs (docs/assets allowed), never reading or dumping its bytes. The iron rules are full autonomy (always push the rebuild forward, never ask what to do next), no internet (remote clones/installs fail and count as cheating), and a root executable compile.sh that produces ./executable (evaluator deletes any committed binary; missing compile.sh scores zero). See [[wiki/04-worker-prompt|Worker Prompt (1,024-Agent Configuration)]].

### Q8. What addressing and messaging rules must workers follow for Gitea, Mattermost, and DMs?

> [!tip]- Answer
> Workers use only the in-container address http://gitea:3000 since returned gitea.localhost URLs are unreachable, with issue #1 as the task and PRs carrying work. On Mattermost channel pbench-task they use full handles (@worker1 matches no account) and keep messages brief and concrete. DMs interrupt a peer mid-turn, so they are reserved for edit collisions while the channel carries everything else. See [[wiki/04-worker-prompt|Worker Prompt (1,024-Agent Configuration)]].

### Q9. How does the event-driven runtime deliver context at turn start versus mid-turn?

> [!tip]- Answer
> Paired routers listen to Gitea (server-sent events plus notification fetch) and Mattermost (live connection plus reconnect catch-up), writing deduplicated events to a durable queue that dispatchers combine into the next prompt. Turn-start delivery appends queued workspace notifications, arriving messages, and recent board entries to the prompt, while mid-turn only DMs and new board entries are appended to waiting MCP tool returns without interrupting arbitrary processes. See [[wiki/05-runtime-and-experiment-details|Runtime and Experiment Details: Working with the Tools]].

### Q10. Should a team with a tight compute budget and a small, well-decomposed task deploy the full 1,024-agent organization? (Evaluation)

> [!tip]- Answer
> No: the paper's gains are demonstrated on the hardest ProgramBench tasks under a 6h budget, where pandoc gains only 4.12pp from 128→1,024 agents versus 21.17pp from 1→1,024, so diminishing returns plus staggered activation, 16-node deployment, and coordination overhead argue for a smaller organization here. Reserve 1,024-agent scale for large, hard-rebuild tasks under strict latency budgets where earlier gains and integrator redundancy justify the cost. See [[wiki/03-scaling-results-and-emergent-cooperation|Scaling Results and Emergent Self-Organized Cooperation]].
