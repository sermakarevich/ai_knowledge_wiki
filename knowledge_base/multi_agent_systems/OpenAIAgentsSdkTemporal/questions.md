---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal

### Q1. What integration did OpenAI and Temporal announce, and what production failures does its Durable Execution handle?

> [!tip]- Answer
> OpenAI and Temporal released an integration in Public Preview on Jul 30, 2025 that adds Durable Execution to OpenAI Agents SDK agents, noted as Generally Available for the Python SDK as of March 23rd, 2026. It waits out rate-limited LLMs until capacity returns and retries downstream requests through sporadic network failures. On a crash it resumes where it left off to save compute and token costs, even allowing a bug fix to be applied and running executions continued. See [[wiki/01-production-ready-openai-agents-sdk-temporal|Production-ready agents with the OpenAI Agents SDK + Temporal]].

### Q2. What are the four OpenAI Agents SDK primitives, and how is an Agent defined and run?

> [!tip]- Answer
> The four primitives are Agents, Handoffs, Guardrails, and Sessions, with the design goals of keeping the model simple yet staying out of the developer's way. Each Agent pairs an LLM (each agent can use a different model, e.g. `gpt-4o-mini`) with focused instructions, tools, a handoff list, and other config, and runs as its own independent unit via `Runner.run` or agent-to-agent handoff. Agents are orchestrated either by handoffs such as a triage agent passing to `weather_agent` or `local_biz_agent`, or by application code sequencing `Runner.run_sync` calls. See [[wiki/01-production-ready-openai-agents-sdk-temporal|Production-ready agents with the OpenAI Agents SDK + Temporal]].

### Q3. What are Temporal's four core primitives, and how do Workflows and Activities deliver crash-proof execution?

> [!tip]- Answer
> The primitives are Workflows, Activities, Updates, and Queries, where the Workflow holds orchestration logic as native code (the application's `main`) and Activities hold unpredictable work such as API and LLM calls. Temporal tracks every Activity invocation, its arguments, completion status, and return values, plus how the Workflow combined them, enabling compensation and resume-after-crash. The example agentic loop calls `invoke_model` and `invoke_tool` activities on task queue `openai-agents-task-queue` with `schedule_to_close_timeout=10`. See [[wiki/01-production-ready-openai-agents-sdk-temporal|Production-ready agents with the OpenAI Agents SDK + Temporal]].

### Q4. How do you combine the Agents SDK with Temporal, and what makes agent invocations implicitly durable?

> [!tip]- Answer
> You define agents exactly as with the SDK alone — LLM, instructions, tools, handoff targets — then orchestrate them inside a Temporal Workflow class with a designated run entrypoint using `await Runner.run(agent, input=prompt)`. The two key insights are that every agent invocation executes through a Temporal Activity and, because orchestration runs as a Workflow, retries, state management, and crash recovery come automatically. This was enabled when OpenAI made Runner an abstract base class, letting Temporal's subclass create an Activity per invocation and emit data into OpenAI tracing, so code has "nary a mention of a Temporal Activity" yet the GUI shows one. See [[wiki/02-durable-scalable-agents|Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together]].

### Q5. How does the deep-research example demonstrate the integration pattern at scale?

> [!tip]- Answer
> A triage agent decides whether more user input is needed, a clarification agent handles that engagement, instruction/planning/search agents conduct research, and a writing agent produces the final report. Every agent execution appears as a separate Activity in the Temporal GUI, whether via handoff (triage handed off to instruction agent) or parallel Workflow invocation (numerous search agents), with a corresponding trace in the OpenAI dashboard. The minimal haiku HelloWorldAgent shows the same mechanism: one `Runner.run` call with no Activity code still produces a visible Activity invocation. See [[wiki/02-durable-scalable-agents|Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together]].

### Q6. What horizontal-scaling problem does Temporal solve for Agents SDK applications?

> [!tip]- Answer
> Without Temporal, Agents SDK apps effectively run in a single process, so scaling means managing many app instances with per-(micro)agent capacity mismatches — little extra triage capacity but much more search-agent capacity, like microservice scaling challenges. With the integration, each (micro)agent runs in its own process or thread as a loosely-coupled, event-driven system. Added Workflow and Activity capacity is then used for whatever work arrives, so busy search agents absorb the capacity. See [[wiki/02-durable-scalable-agents|Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together]].

### Q7. Evaluation: Your team has an Agents SDK prototype hitting rate limits and crashes — should you move it to the Temporal integration, and how?

> [!tip]- Answer
> Yes, move it rather than rewriting for reliability, since the integration keeps the Agents SDK programming model while adding Durable Execution and per-agent horizontal scale without extra implementation complexity. Migrate the existing app via the outlined steps or build orchestrations as Temporal Workflows from the start, prototyping on the local dev instance with zero friction. Because the integration is open-source and preserves handoffs plus OpenAI tracing, pilot the prototype on Temporal and confirm retries, resume, and Activity-level scaling in the GUI before committing to production. See [[wiki/02-durable-scalable-agents|Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together]] and [[wiki/01-production-ready-openai-agents-sdk-temporal|Production-ready agents with the OpenAI Agents SDK + Temporal]].
