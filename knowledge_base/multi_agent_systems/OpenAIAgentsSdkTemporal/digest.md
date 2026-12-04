> [[index|Wiki]] | [[summary|Summary]]
# Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal — Digest

## 1. [[wiki/01-production-ready-openai-agents-sdk-temporal|Production-ready agents with the OpenAI Agents SDK + Temporal]]
**In one sentence:** OpenAI and Temporal teamed up to add Durable Execution to agents built with the OpenAI Agents SDK, so quick-to-build agent prototypes can run crash-proof in production without added code complexity.
## Key points
- OpenAI and Temporal released an integration in Public Preview (at post time, Jul 30, 2025) that adds Durable Execution to OpenAI Agents SDK agents; update notes it became Generally Available for the Python SDK as of March 23rd, 2026.
- Durable Execution means the app survives rate-limited LLMs by waiting for capacity, retries downstream requests through spotty networks, and on crash restarts picks up where it left off, saving compute and token costs — even allowing a bug fix to be applied and running executions continued.
- The shared design tenet is developer productivity with agency: code the happy path and let Temporal handle error handling, while the Agents SDK keeps the model as simple as possible yet out of the way of the developer.
- The Agents SDK defines only four primitives — Agents, Handoffs, Guardrails, Sessions — where each Agent pairs an LLM (each agent can use a different model) with focused instructions, tools, a handoff list, and other config, and each agent runs as its own independent unit whether invoked via `Runner.run` or agent-to-agent handoff.
- Agents are orchestrated either by handoffs (one agent passing control to another, e.g. triage agent handing off to `weather_agent` or `local_biz_agent`) or by application code calling `Runner.run_sync` sequentially (e.g. `Runner.run_sync(agent, "How late is Costco open?")`).
- Temporal's core primitives are Workflows, Activities, Updates, and Queries; the Workflow holds orchestration logic as native code (the app's `main`), while Activities hold unpredictable work such as API calls and LLM calls.
- Temporal tracks every Activity invocation, its arguments, completion status, and return values, plus how the Workflow combined them, enabling compensation and resume-after-crash; the example agentic loop calls `invoke_model` and `invoke_tool` activities on task queue `openai-agents-task-queue` with `schedule_to_close_timeout=10`.

## 2. [[wiki/02-durable-scalable-agents|Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together]]
**In one sentence:** You define agents normally with the OpenAI Agents SDK and orchestrate them in a Temporal Workflow, where every agent invocation runs as a Temporal Activity, delivering durability and horizontal scale without adding implementation complexity.
## Key points
- Define agents exactly as with the Agents SDK alone — designate an LLM, provide instructions, supply tools, and designate handoff targets — then orchestrate them inside a Temporal Workflow class with a designated run entrypoint.
- The two key insights are that every agent invocation is executed through a Temporal Activity and, because orchestration runs as a Workflow, Temporal automatically delivers its reliability (retries, state management, crash recovery).
- The mechanism was enabled when OpenAI made the Runner an abstract base class about a month or two ago, allowing Temporal to provide an implementation that creates an Activity per agent invocation and emits data integrating execution into the OpenAI tracing system.
- Handoffs work exactly as before, and code contains "nary a mention of a Temporal Activity" — `await Runner.run(agent, input=prompt)` still produces a visible Activity invocation in the Temporal GUI ("implicit Temporal Activities").
- The deep-research example demonstrates the pattern at scale: a triage agent decides if user input is needed, a clarification agent handles engagement, instruction/planning/search agents conduct research, a writing agent produces the final report, with each agent execution as a separate Activity whether via handoff or parallel Workflow invocation.
- Without Temporal, Agents SDK apps effectively run in a single process with single-process scaling challenges including per-(micro)agent capacity (e.g., little extra triage capacity but much more search-agent capacity); with Temporal each (micro)agent runs in its own process or thread as a loosely-coupled, event-driven system where added Workflow/Activity capacity is used for whatever work arrives.
- Migration is non-breaking: convert existing Agents SDK apps via the outlined steps or build orchestrations as Temporal Workflows from the start, prototype with a local dev instance with zero friction, with the integration open-source in Public Preview.

## The argument in five moves
1. Agent prototypes are easy with the OpenAI Agents SDK's minimal primitives, but production breaks them via rate limits, flaky networks, and crashes.
2. Temporal's Durable Execution — Workflows for orchestration, Activities for unpredictable calls, with full tracking of invocations and results — is the crash-proofing answer, since agents are distributed systems.
3. The integration joins them cleanly: define agents unchanged, orchestrate in a Temporal Workflow, and each `Runner.run` becomes an implicit Temporal Activity via Temporal's Runner subclass, with OpenAI tracing preserved.
4. The same mechanism scales from a haiku hello-world to a multi-agent deep-research pipeline, where handoffs and parallel Workflow invocations each surface as separate Activities.
5. Beyond reliability, the Workflow/Activity split turns single-process agent apps into loosely-coupled, event-driven systems with per-micro-agent horizontal scale.
6. Therefore teams can prototype fast and go to production without rewrite: migrate existing SDK apps non-breaking or start Workflow-first, prototyping on a local dev instance.
