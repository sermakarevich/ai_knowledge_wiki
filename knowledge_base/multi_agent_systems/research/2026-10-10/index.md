---
type: Research
title: "multi_agent_systems 2026-10-10 — durable engines, agent SDKs, and failure modes"
description: "Extension of the 2026-10-08 agentic factories survey with the sources it missed: durable execution engines, uncovered agent SDKs, and measured failure modes with numbers."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T06:08:19Z
focus: >-
  Extend the 2026-10-08 agentic factories survey (research/2026-10-08 under this topic) with the sources it missed. For engineers building fully autonomous multi-step agent workflows with dynamic task graphs: (1) durable execution engines and workflow runtimes used to run agent workflows: Temporal, Inngest, Restate, DBOS, Hatchet, Prefect, Dagster, Airflow, n8n; what each offers for state persistence, retries, crash recovery, scheduling and triggering, human approval steps, and what it costs to operate; (2) agent SDKs and frameworks not yet covered: Microsoft AutoGen and Magentic-One, Google ADK, Mastra, Pydantic AI, Letta, the Claude Agent SDK (Anthropic), CAMEL and MetaGPT; orchestration model, state, retries, evals and observability; (3) measured failure modes and evaluations of agentic workflows in production: the AgentFail dataset paper (Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows, arXiv 2509.23735), failure attribution in multi-agent systems, and any study with numbers on reliability, cost multipliers, or success rates of multi-step autonomous runs. Prefer primary sources (repos, papers, vendor engineering posts with numbers) over opinion. Coding-agent orchestrators (Gas Town, claude-swarm) are already in the knowledge base and must not be re-collected.
topics:
  - durable_execution_engines
  - agent_sdks_and_frameworks
  - failure_modes_and_evals
lenses:
  - tech
  - ai
sources:
  processed: 14
  in_kb: 1
  unreachable: 1
runs:
  - at: 2026-10-10
    added: 14
tags:
  - durable-execution
  - agent-frameworks
  - failure-attribution
  - multi-agent
---

# multi_agent_systems — research 2026-10-10

## How to work through this

Read in order: [[overview]] for the TL;DR, [[digest]] for the condensed synthesis, [[agreements]] for claims backed by two or more sources, [[disagreements]] for what was checked and not found, [[open_questions]] for what stays unanswered.

## Cross-cutting

- Durability means persisted progress plus deterministic resume-without-redo and bounded retries rather than ephemeral queuing, and every engine implements it as SDK-authored work plus a server-side scheduler and dispatcher over a durable store ([[topics/01-durable_execution_engines/digest|Durable execution engines and workflow orchestrators]]).
- Core workflow runtimes call no LLM on the hot path, so agent behavior lives in SDK user code above the durable layer rather than in the orchestrator itself ([[topics/01-durable_execution_engines/digest|Durable execution engines and workflow orchestrators]]).
- Agent SDKs converge on a typed agent-loop-plus-tools core with provider routing, session/memory persistence, MCP tools, and human-approval pause/resume, splitting sharply from a CLI-coupled single-provider binding to full-stack platforms and a frozen multi-agent lab ([[topics/02-agent_sdks_and_frameworks/digest|Agent SDKs and frameworks]]).
- Agentic failures are mostly non-local reasoning/coordination breakdowns best defined as the earliest counterfactually decisive agent-step, so symptom location cannot stand in for root cause ([[topics/03-failure_modes_and_evals/digest|Failure modes, failure attribution and evaluation of agentic workflows]]).
- Plain LLM-judge attribution without causal/counterfactual verification is weak on exact step localization and degrades toward zero on long logs, while counterfactual re-rollout verification and joint location-plus-taxonomy guidance sharply lift attribution and repair success ([[topics/03-failure_modes_and_evals/digest|Failure modes, failure attribution and evaluation of agentic workflows]]).

## Lenses

| lens | for |
|---|---|
| [[lenses/tech\|tech]] | Software and platform engineers who choose and run the orchestration stack (durable engines, retries, state, deployment) for production agent workflows |
| [[lenses/ai\|ai]] | AI/ML engineers who design multi-agent systems and need to know which agent framework to pick, how agents fail, and how to evaluate and debug them |

## Sub-topics

| sub-topic | in one sentence | sources |
|---|---|---|
| [[topics/01-durable_execution_engines/digest\|Durable execution engines and workflow orchestrators]] | Durable execution is achieved by persisting execution progress in a database-backed store so schedulers and dispatchers can retry and resume work across failures. | 7 |
| [[topics/02-agent_sdks_and_frameworks/digest\|Agent SDKs and frameworks]] | Current agent SDKs converge on a typed agent-loop-plus-tools core with provider routing, session/memory persistence, and UI/server adapters, but differ sharply in scope. | 4 |
| [[topics/03-failure_modes_and_evals/digest\|Failure modes, failure attribution and evaluation of agentic workflows]] | Agentic failures are mostly non-local reasoning/coordination breakdowns best defined as the earliest counterfactually decisive agent-step, and LLM-judge attribution without causal verification is weak. | 3 |

## Sources

| source | kind | folder |
|---|---|---|
| [Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows](https://arxiv.org/abs/2509.23735) | primary-research | [[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary]] |
| [hatchet-dev/hatchet](https://github.com/hatchet-dev/hatchet) | announcement | [[../../Hatchet/summary]] |
| [temporalio/temporal](https://github.com/temporalio/temporal) | announcement | [[../../Temporal/summary]] |
| [inngest/inngest](https://github.com/inngest/inngest) | announcement | [[../../Inngest/summary]] |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | announcement | [[../../ClaudeAgentSdkPython/summary]] |
| [microsoft/autogen](https://github.com/microsoft/autogen) | primary-research | [[../../MicrosoftAutogen/summary]] |
| [restatedev/restate](https://github.com/restatedev/restate) | announcement | [[../../Restate/summary]] |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | announcement | [[../../PydanticAi/summary]] |
| [dagster-io/dagster](https://github.com/dagster-io/dagster) | primary-research | [[../../Dagster/summary]] |
| [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) | primary-research | [[../../Prefect/summary]] |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | announcement | [[../../Mastra/summary]] |
| [apache/airflow](https://github.com/apache/airflow) | announcement | [[../../ApacheAirflow/summary]] |
| [Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference](https://arxiv.org/abs/2509.08682) | primary-research | [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary]] |
| [Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems](https://arxiv.org/abs/2505.00212) | primary-research | [[../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary]] |
| [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) | paper | [[knowledge/research_topics/ai_output_quality/TauBench/summary]] |
