> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Agensh: Scaling Organizational Intelligence to 1,024

**In one sentence:** Agensh replaces the central orchestrator with a self-organized harness where concurrent workers run an asynchronous gather–claim–act–verify–merge loop over shared infrastructure, and scaling agent count (1→128, 1→1,024) substantially raises test-pass rates while emergent cooperation expands.

## Key points

- Agensh is a scalable self-organized multi-agent harness without a central orchestrator; concurrent workers execute a multi-agent cooperation loop asynchronously.
- Prior harnesses (Codex sub-agent, Claude Code sub-agent and agent teams, Copilot fleet, Kimi Agent Swarm) use an orchestrator-worker structure whose scalability is limited by the orchestrator's capacity to allocate tasks, coordinate workers, and integrate contributions.
- The infrastructure has three components: a shared workspace holding proposed, ongoing, and completed/integrated work; a message interface for organization-wide announcements and urgent direct messages; and shared context retaining reusable findings and work intentions.
- Each worker's loop iteration is: gather context, claim/self-assign a sub-task, resolve overlaps/conflicts via messages, take action with tools, update shared context with helpful findings, verify results, merge progress into the shared workspace, then repeat.
- On the five hardest ProgramBench tasks with GPT-5.6-sol (high), scaling from 1 to 128 agents raises the mean final test-pass rate from 19.31% to 28.78%, an approximately 49% relative improvement.
- On pandoc, scaling from 1 to 1,024 agents raises the final test-pass rate from 33.89% to 55.06% under a 6h budget without Internet access.
- Larger organizations reach comparable test-pass rates earlier, showing more concurrent agents reduce latency to a given performance level.
- As the organization grows, self-organized cooperation gradually emerges and standardizes: from peer coordination to multi-worker integration, standardized workflows, and specialized roles.

---

## Abstract and thesis

Agensh is introduced to address the orchestrator bottleneck:

> "the scalability of current multi-agent harnesses is often constrained by a central orchestrator's capacity to allocate tasks and coordinate workers."

The proposed alternative:

> "concurrent workers execute a multi-agent cooperation loop, continuously gathering context, claiming and self-assigning sub-tasks, taking action and sharing findings, verifying results, and merging progress in an asynchronous manner."

The paper's conclusion from the chunk:

> "These results reveal the number of agents as a new scaling dimension for multi-agent organizations to expand the frontier of general intelligence, offering a practical solution for complex tasks under hard latency constraints or time budgets."

Paper metadata in chunk: Agensh: Scaling Organizational Intelligence to 1,024 Agents; Zhihao Zhan∗, Ting Song∗, Li Dong†, Shaohan Huang, Jianxun Lian, Yan Xia†, Furu Wei†; Microsoft Research; arXiv:2609.26781v1 [cs.CL] 22 Sep 2026; Project Page: https://aka.ms/Agensh; Code: https://github.com/microsoft/Agensh.

## Introduction: why scale agent count

- Single-agent systems let LLMs "perceive context, take actions through tools, update state, and iteratively progress toward a goal," but are bounded by "one context window, one action stream, and one memory stream."
- The sequential execution constraint "imposes high latency on complex real-world tasks," motivating scaling the number of agents in multi-agent systems.
- Orchestrator-worker frameworks "usually require[] a trained orchestrator to plan and decompose tasks effectively," and remain "fundamentally limited by the orchestrator's capacity to manage and coordinate its workers and integrate their contributions."
- Figure 2 contrast: "In previous work, cooperation among agent workers is constrained by the capacity of a central orchestrator. In Agensh, self-organized workers share their state and communicate their progress through the lightweight agentic organization infrastructure."

## Headline scaling results

| Setting | Scale | Final test-pass rate |
|---|---|---|
| Mean over five hardest ProgramBench tasks, GPT-5.6-sol (high) | 1 agent → 128 agents | 19.31% → 28.78% (~49% relative improvement) |
| pandoc from scratch, 6h budget, no Internet | 1 agent → 1,024 agents | 33.89% → 55.06% |

Additional result claims:

- "Larger organizations reach comparable test-pass rates earlier."
- "On pandoc, scaling from 1 to 1,024 agents raises the final test-pass rate from 33.89% to 55.06%."
- "Worker trajectories further show that different forms of self-organized cooperation gradually emerges and standardizes as the organization grows."
- Figure 1 caption: "Scaling from 1 to 1,024 agents on building pandoc [1] from scratch under 6h budget without Internet access. Final test-pass rate rises from 33.89% for 1 agent to 55.06% for 1,024 agents. As the organization grows, emergent self-organized cooperation gradually expands from peer coordination to multi-worker integration, standardized workflows, and specialized roles."

## Evaluation setting (as stated in chunk)

- Benchmark: "ProgramBench [13], one of the most challenging benchmarks for agentic software engineering, where an agent organization must reproduce the behavior of reference software without Internet access given a 6h budget."
- Task selection: "the five most difficult tasks, whose reference repositories comprise thousands of files, with source code spanning millions of bytes."
- Model: GPT-5.6-sol (high).

**Covers:** chunk 01 (paper title/abstract, Figures 1–3 captions, Section 1 Introduction, start of Section 2 up to §2.1 loop header)
