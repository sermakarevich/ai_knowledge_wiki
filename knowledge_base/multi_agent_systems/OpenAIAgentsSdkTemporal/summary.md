# Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal

**Article:** [Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal](https://temporal.io/blog/announcing-openai-agents-sdk-integration) — Temporal, Jul 30, 2025

## Human Readable TL;DR

Building helpers powered by language models is quick to try but hard to keep running when something goes wrong. This article describes joint work by OpenAI and Temporal to solve that problem. Developers write normal program code while the underlying system takes care of waiting, trying again, and picking up after crashes. As a result, early test programs can grow into dependable products without being rewritten.

## TL;DR

The post announces an integration, in Public Preview at publication and noted as Generally Available for the Python SDK as of March 23rd, 2026, that brings Temporal Durable Execution to agents built with the OpenAI Agents SDK. Developers define agents as usual and orchestrate them inside a Temporal Workflow, where every agent invocation runs as a Temporal Activity through a Temporal-provided Runner implementation, so retries, state management, crash recovery, and horizontal scale come without added implementation complexity. The article introduces both sides of the stack, explains the integration mechanism including OpenAI tracing integration and implicit activities visible in the Temporal UI, and demonstrates it with a haiku hello-world and a multi-agent deep-research example before giving migration and getting-started steps.

---

## Problem & Motivation

Prototype agents are easy to build with the OpenAI Agents SDK, but moving them to production exposes the failure modes of distributed systems. Language models get rate-limited, networks drop downstream requests, and long-running tasks can crash near completion, wasting compute and token costs or forcing proof-of-concept code to be discarded. The motivation is to let teams start fast and stay on a path to production, coding the happy path while the platform handles waiting for capacity, retrying failed calls, and resuming from stored progress, including continuing a running execution after fixing a bug.

## Main Original Ideas

1. **Durable Execution for Agents SDK agents:** the central proposition that Temporal keeps an agent application running through rate limits, connectivity problems, and crashes by tracking activity invocations and workflow progress and resuming from checkpoints rather than restarting from scratch.

2. **Minimal four-primitive Agents SDK model:** agents as the core compute unit combining a language model with focused instructions, tools, handoff lists, and configuration, complemented by handoffs for passing control between agents, guardrails for input checks, and sessions for memory, with small single-purpose agents stitched together via handoffs or sequential Runner calls.

3. **Workflow plus Activity separation:** Temporal Workflows hold orchestration logic as native code while Activities encapsulate unpredictable work such as API and model calls, with Temporal recording invocation arguments, completion status, and return values so failures can be compensated and crashes recovered.

4. **Runner abstraction as integration point:** the mechanism enabled by OpenAI making the Runner an abstract base class, allowing Temporal to supply an implementation that executes each agent invocation as an Activity and emits data integrating the execution into OpenAI tracing, so existing `Runner.run` and handoff code works unchanged while activities appear implicitly in the Temporal interface.

5. **Workflow-native orchestration with implicit activities:** the programming pattern where agents are defined exactly as before but run inside a Workflow class with a designated run entrypoint, demonstrated by a HelloWorldAgent that responds only in haikus and by a deep-research pipeline of triage, clarification, instruction, planning, search, and writing agents, with parallel search invocations and handoffs each surfacing as separate activities.

6. **Event-driven horizontal scale:** the scaling argument that without Temporal agent apps run effectively in a single process with per-agent capacity problems, whereas with the integration each micro-agent runs in its own process or thread as a loosely coupled system where added workflow and activity capacity is consumed by whatever work arrives.

## Key Findings

The integration preserves the developer experience of the Agents SDK while delivering production reliability underneath, with no mention of Temporal Activities required in application code yet full visibility of them in the Temporal UI and corresponding traces in the OpenAI dashboard. The deep-research example validates the pattern at larger scale, showing handoff-driven and workflow-driven parallel invocations side by side as tracked activities. The shared design tenet emphasized throughout is developer productivity with agency, keeping the model simple while staying out of the developer's way and supporting local prototyping with zero friction. Availability is stated as open-source Public Preview at post time, with a later update noting General Availability for the Python SDK.

## Suggestions & Future Directions

The post invites readers to migrate existing Agents SDK applications using the outlined Workflow steps or to build new orchestrations as Temporal Workflows from the start, prototype against a local development instance, and follow the samples and README in the Temporal Python SDK repository for configuration. It points to a short demo video and a more comprehensive demo, community feedback and contributions during preview, discussion in the Temporal community, and a September 23rd webinar with participants from Temporal and OpenAI as concrete next steps for adoption and hardening.

## Authors & Institutions

The article was written by Cornelia Davis and published on the Temporal blog on Jul 30, 2025 in the Announcements category, presenting joint work by OpenAI and Temporal with contributions noted from OpenAI and Temporal participants and a deep-research sample built by a Temporal colleague.
