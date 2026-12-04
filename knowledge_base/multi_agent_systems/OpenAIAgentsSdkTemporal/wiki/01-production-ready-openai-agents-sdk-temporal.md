[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Production-ready agents with the OpenAI Agents SDK + Temporal
**In one sentence:** OpenAI and Temporal teamed up to add Durable Execution to agents built with the OpenAI Agents SDK, so quick-to-build agent prototypes can run crash-proof in production without added code complexity.
## Key points
- OpenAI and Temporal released an integration in Public Preview (at post time, Jul 30, 2025) that adds Durable Execution to OpenAI Agents SDK agents; update notes it became Generally Available for the Python SDK as of March 23rd, 2026.
- Durable Execution means the app survives rate-limited LLMs by waiting for capacity, retries downstream requests through spotty networks, and on crash restarts picks up where it left off, saving compute and token costs — even allowing a bug fix to be applied and running executions continued.
- The shared design tenet is developer productivity with agency: code the happy path and let Temporal handle error handling, while the Agents SDK keeps the model as simple as possible yet out of the developer's way.
- The Agents SDK defines only four primitives — Agents, Handoffs, Guardrails, Sessions — where each Agent pairs an LLM (each agent can use a different model) with focused instructions, tools, a handoff list, and other config, and each agent runs as its own independent unit whether invoked via `Runner.run` or agent-to-agent handoff.
- Agents are orchestrated either by handoffs (one agent passing control to another, e.g. triage agent handing off to `weather_agent` or `local_biz_agent`) or by application code calling `Runner.run_sync` sequentially (e.g. `Runner.run_sync(agent, "How late is Costco open?")`).
- Temporal's core primitives are Workflows, Activities, Updates, and Queries; the Workflow holds orchestration logic as native code (the app's `main`), while Activities hold unpredictable work such as API calls and LLM calls.
- Temporal tracks every Activity invocation, its arguments, completion status, and return values, plus how the Workflow combined them, enabling compensation and resume-after-crash; the example agentic loop calls `invoke_model` and `invoke_tool` activities on task queue `openai-agents-task-queue` with `schedule_to_close_timeout=10`.
---
## Announcement: Durable Execution for the Agents SDK
**Covers:** Announcement overview: OpenAI Agents SDK on Temporal for production-ready agents

| Field | Value |
|---|---|
| Authors | Cornelia Davis |
| Published | Jul 30, 2025 |
| Category | Announcements |
| Duration | 16 MIN |
| Tags | AI/ML, Industry Events |
| Integration status at post | Public Preview |
| Integration status update | Generally Available for Python SDK as of March 23rd, 2026 |

> "OpenAI and Temporal have teamed up to add Durable Execution to agents built using OpenAI's Agents SDK, and today we released the new integration in Public Preview."

> "That's what Durable Execution gives you — crash-proof execution. Once the app starts running, Temporal will keep it running even in the face of all of these types of problems."

> "With Temporal, you get to code the happy path, and Temporal does the error handling for you."

Production challenges explicitly listed as handled:

- Rate-limited LLMs: apps hang on and progress when capacity returns.
- Sporadic network connectivity: downstream requests retried until they get through.
- Crash near end of long-running task: restart picks up where it left off, saving compute and token costs.
- Crash due to uncaught bug: fix the bug and continue execution of running apps.

Post scope stated by author: cover how the integration works, what you can do with it, and the value it brings, starting with quick intros to the relevant Agents SDK and Temporal parts, then the integration magic plus steps to add Temporal to existing Agent SDK apps.

## OpenAI Agents SDK: Easy-to-use agent primitives
**Covers:** Chunk section "OpenAI Agents SDK: Easy-to-use agent primitives"

Goal (two stated goals): keep the model as simple as possible, but stay out of the way of the developer.

Four primitives:

| Primitive | Chunk description |
|---|---|
| Agents | Core compute abstraction: LLM + instructions + tools + handoff list + config |
| Handoffs | Pass application control from one agent to another |
| Guardrails | Bumpers around user input (prompts) |
| Sessions | Managing application memory |

Agent anatomy:

- Starts with an LLM; each agent can point to a different model (example uses `model="gpt-4o-mini"`).
- Instructions focusing the LLM (e.g. "you are a research assistant…").
- Tools the LLM can decide to execute.
- List of other agents it may handoff to.
- Other configuration.

Example triage-agent definition (verbatim from chunk):

```python
from agents import Agentagent = Agent(name="Triage Agent",               model="gpt-4o-mini",              instructions="You are to decide whether the user is asking about " +                           "weather or information about local businesses. You " +                           "will handoff to the appropriate agent.",              handoffs=[weather_agent, local_biz_agent],)
```

Running via Runner (establishes a context, then runs the agent):

```python
result = Runner.run_sync(agent, "How late is Costco open?")
```

Second orchestration style — native Python sequencing instead of handoffs (verbatim from chunk):

```python
from agents import Agenttriage_agent = Agent(name="Triage Agent",               model="gpt-4o-mini",              instructions="You are to decide ...",)weather_agent = Agent(...)local_biz_agent = Agent(...)query="How late is Costco open?"result = Runner.run_sync(triage_agent, query)if "weather" in result:    Runner.run_sync(weather_agent, query, ...)elif "business" in result:    Runner.run_sync(local_biz_agent, query. ...)else:    <throw an exception>
```

Key model point: whether invoked with `Runner.run` or via agent-to-agent handoffs, each agent runs as its own independent unit of execution; the recommended pattern is small single-purpose agents stitched together.

## Temporal: Guaranteed reliable execution of your agents
**Covers:** Chunk section "Temporal: Guaranteed reliable execution of your agents"

Four core primitives:

| Primitive | Chunk description |
|---|---|
| Workflows | Hold orchestration logic; native code; the application's main |
| Activities | Unpredictable parts: API calls, LLM calls |
| Updates | Inject control and data into a running Workflow |
| Queries | Get data out of a running Workflow |

Language support stated: Python, TypeScript, Java, Golang, .Net, Ruby and PHP.

> "Don't let the name 'Workflow' fool you — this isn't the BPM (Business Process Management) of the 90s. It's not some obscure representation of your business logic. It's just code (with some fairy dust sprinkled on it 🧚)."

Activity oversight mechanism:

- Workflows house control flow (loops, branching, parallelism); Activities implement unpredictable work (API call that may hit a network hiccup; LLM call that may be rate-limited or non-deterministic).
- Temporal tracks when an Activity is invoked, arguments, completion, and return values; the Workflow tracks how Activity calls combine; on failure Temporal compensates and on crash resumes from stored progress and Activity results.

Example agentic loop in a Workflow (verbatim from chunk):

```python
while True:   # Call the first activity: invoke model   result_one = await client.execute_activity(       "invoke_model",       agent_memory,       task_queue="openai-agents-task-queue",       schedule_to_close_timeout=10,   )   if result_one.next_step == "done"       break   # Call the second activity: invoke tool   result_two = await client.execute_activity(       "invoke_tool",       result_one,       task_queue="openai-agents-task-queue",       schedule_to_close_timeout=10,   )
```

> "In short, Temporal is a Durable Execution framework that makes distributed systems more resilient, even as the development thereof gets easier."

> "And AI agents are distributed systems."
