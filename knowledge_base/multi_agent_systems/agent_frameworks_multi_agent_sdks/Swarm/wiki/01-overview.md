> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Swarm is an experimental, educational multi-agent orchestration layer on top of the stateless Chat Completions API that coordinates lightweight `Agent`s and handoffs via a client-run loop.
## Key points
- Swarm is marked experimental and educational and is now replaced by the production-ready OpenAI Agents SDK, which is recommended for all production use cases (01-overview.md:7-12).
- Swarm focuses on making agent coordination and execution lightweight, highly controllable, and easily testable through two primitives, `Agent`s and handoffs (01-overview.md:72-74).
- An `Agent` encompasses `instructions` and `tools` and can at any point hand off a conversation to another `Agent`, enabling rich tool and agent-network dynamics without a steep learning curve (01-overview.md:74-76).
- Swarm Agents are unrelated to Assistants API Assistants and are powered entirely by the Chat Completions API, hence stateless between calls (01-overview.md:78-79).
- `client.run()` takes `messages` and returns `messages`, saves no state, and handles Agent function execution, handoffs, context-variable references, and multi-turn execution before returning (01-overview.md:118-119).
- `client.run()` implements a loop of get completion from current Agent, execute tool calls and append results, switch Agent if necessary, update context variables if necessary, and return if no new function calls (01-overview.md:120-126).
- Once finished, `client.run()` returns a `Response` with updated `messages`, last `Agent`, and up-to-date `context_variables` that can be fed into the next call to continue the interaction (01-overview.md:141-141).
---
## Status and install
Swarm is labeled experimental and educational (01-overview.md:7-7), with an IMPORTANT notice that it is replaced by the OpenAI Agents SDK for production use (01-overview.md:10-12).

Requires Python 3.10+ (01-overview.md:18-18). Install via (01-overview.md:20-28):

```shell
pip install git+ssh://git@github.com/openai/swarm.git
```

or

```shell
pip install git+https://github.com/openai/swarm.git
```

## Design primitives
Swarm focuses on making agent **coordination** and **execution** lightweight, highly controllable, and easily testable (01-overview.md:72-72). It does this through two primitive abstractions: `Agent`s and **handoffs** (01-overview.md:74-74). An `Agent` encompasses `instructions` and `tools`, and can hand off a conversation to another `Agent` (01-overview.md:74-74).

> [!NOTE]
> Swarm Agents are not related to Assistants in the Assistants API (01-overview.md:78-79). Swarm is entirely powered by the Chat Completions API and is hence stateless between calls (01-overview.md:79-79).

Why Swarm: it explores lightweight, scalable, highly customizable patterns for situations with many independent capabilities and instructions that are hard to encode in a single prompt (01-overview.md:85-85). Unlike the Assistants API with fully-hosted threads, memory management, and retrieval, Swarm runs (almost) entirely on the client and, like Chat Completions, does not store state between calls (01-overview.md:87-87).

## Minimal usage
Verbatim example from chunk (01-overview.md:34-59):

```python
from swarm import Swarm, Agent

client = Swarm()

def transfer_to_agent_b():
    return agent_b


agent_a = Agent(
    name="Agent A",
    instructions="You are a helpful agent.",
    functions=[transfer_to_agent_b],
)

agent_b = Agent(
    name="Agent B",
    instructions="Only speak in Haikus.",
)

response = client.run(
    agent=agent_a,
    messages=[{"role": "user", "content": "I want to talk to agent B."}],
)

print(response.messages[-1]["content"])
```

Expected output (01-overview.md:62-66):

```
Hope glimmers brightly,
New paths converge gracefully,
What can I assist?
```

## Running Swarm: `client.run()`
Start by instantiating a Swarm client, which internally just instantiates an `OpenAI` client (01-overview.md:106-106):

```python
from swarm import Swarm

client = Swarm()
```

### Run loop
`run()` is analogous to `chat.completions.create()` — it takes `messages` and returns `messages` and saves no state, but also handles Agent function execution, handoffs, context-variable references, and multi-turn execution (01-overview.md:118-119). Core loop (01-overview.md:120-126):

1. Get a completion from the current Agent
2. Execute tool calls and append results
3. Switch Agent if necessary
4. Update context variables, if necessary
5. If no new function calls, return

### Arguments
Table from chunk (01-overview.md:130-139):

| Argument | Type | Description | Default |
| --------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------- |
| **agent** | `Agent` | The (initial) agent to be called. | (required) |
| **messages** | `List` | A list of message objects, identical to Chat Completions `messages` | (required) |
| **context_variables** | `dict` | A dictionary of additional context variables, available to functions and Agent instructions | `{}` |
| **max_turns** | `int` | The maximum number of conversational turns allowed | `float("inf")` |
| **model_override** | `str` | An optional string to override the model being used by an Agent | `None` |
| **execute_tools** | `bool` | If `False`, interrupt execution and immediately returns `tool_calls` message when an Agent tries to call a function | `True` |
| **stream** | `bool` | If `True`, enables streaming responses | `False` |
| **debug** | `bool` | If `True`, enables debug logging | `False` |

### Response
Once finished after potentially multiple agent and tool calls, `run()` returns a `Response` with new `messages`, last `Agent`, and most up-to-date `context_variables`, which plus new user messages can be passed to the next `run()` to continue where it left off (01-overview.md:141-141). The `run_demo_loop` function implements a full execution-loop example in `/swarm/repl/repl.py` (01-overview.md:141-141).

Fields table (01-overview.md:143-149):

| Field | Type | Description |
| --------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **messages** | `List` | A list of message objects generated during the conversation, with a `sender` field indicating which `Agent` the message originated from. |
| **agent** | `Agent` | The last agent to handle a message. |
| **context_variables** | `dict` | The same as the input variables, plus any changes. |

## Agents
An `Agent` encapsulates a set of `instructions` with a set of `functions` plus additional settings, and can hand off execution to another `Agent` (01-overview.md:155-155). It can personify "someone who does X" or represent a specific workflow or step defined by `instructions` and `functions` (e.g. steps, complex retrieval, single data-transformation step), allowing composition into networks of agents, workflows, and tasks from the same primitive (01-overview.md:157-157).

### `Agent` fields
Table from chunk (01-overview.md:163-170):

| Field | Type | Description | Default |
| ---------------- | ------------------------ | ----------------------------------------------------------------------------- | ---------------------------- |
| **name** | `str` | The name of the agent. | `"Agent"` |
| **model** | `str` | The model to be used by the agent. | `"gpt-4o"` |
| **instructions** | `str` or `func() -> str` | Instructions for the agent, can be a string or a callable returning a string. | `"You are a helpful agent."` |
| **functions** | `List` | A list of functions that the agent can call. | `[]` |
| **tool_choice** | `str` | The tool choice for the agent, if any. | `None` |

### Instructions
`Agent` `instructions` are directly converted into the `system` prompt as the first message; only the active `Agent`'s `instructions` are present at a time, so on handoff the `system` prompt changes but chat history does not (01-overview.md:175-175):

```python
agent = Agent(
   instructions="You are a helpful agent."
)
```

`instructions` can be a `str` or a function returning a `str`, optionally receiving a `context_variables` parameter populated from `client.run()` (01-overview.md:183-183):

```python
def instructions(context_variables):
   user_name = context_variables["user_name"]
   return f"Help the user, {user_name}, do whatever they want."

agent = Agent(
   instructions=instructions
)
response = client.run(
   agent=agent,
   messages=[{"role":"user", "content": "Hi!"}],
   context_variables={"user_name":"John"}
)
print(response.messages[-1]["content"])
```

Output (01-overview.md:201-203):

```
Hi John, how can I assist you today?
```

### Functions
Claimed behaviors (01-overview.md:209-212):

- Swarm `Agent`s can call python functions directly.
- Function should usually return a `str` (values will be attempted to be cast as a `str`).
- If a function returns an `Agent`, execution will be transferred to that `Agent`.
- If a function defines a `context_variables` parameter, it will be populated by the `context_variables` passed into `client.run()`.

Truncation note: the chunk's Functions code example is cut off at `greeting = "Hola" i` (01-overview.md:215-217) and does not show the complete function body or return behavior, so no further function details are stated here.

## Examples index
Check out `/examples` for inspiration, each with its own README (01-overview.md:93-93):

- `basic` (examples/basic): fundamentals like setup, function calling, handoffs, and context variables (01-overview.md:95-95)
- `triage_agent` (examples/triage_agent): basic triage step to hand off to the right agent (01-overview.md:96-96)
- `weather_agent` (examples/weather_agent): function calling (01-overview.md:97-97)
- `airline` (examples/airline): multi-agent setup for airline customer-service requests (01-overview.md:98-98)
- `support_bot` (examples/support_bot): customer-service bot with user-interface agent and help-center agent with several tools (01-overview.md:99-99)
- `personal_shopper` (examples/personal_shopper): personal shopping agent for sales and refunds (01-overview.md:100-100)

## Macro-component map
The chunk lists macro components as (01-overview.md:221-225):

- examples/
- logs/
- swarm/
- tests/
- top-level-files/

**Covers:** README install/usage/overview sections, `client.run()` loop/arguments/`Response`, `Agent` fields/instructions/functions, `/examples` index, `swarm/` client reference (`/swarm/repl/repl.py` `run_demo_loop` mention), as grounded in `01-overview.md:1-225`
