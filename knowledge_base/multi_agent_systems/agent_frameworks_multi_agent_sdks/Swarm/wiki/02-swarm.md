> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# swarm
**In one sentence:** The `swarm/` package implements the Swarm client loop that turns `Agent` definitions into Chat Completions calls, executes tool calls and agent handoffs, and ships a CLI demo REPL.
## Key points
- `Swarm` wraps an `openai.OpenAI` client, defaulting to `OpenAI()` when `client=None` is passed to `__init__` (swarm/core.py:27).
- `get_chat_completion` builds a system-plus-history message list, converts each `agent.functions` entry via `function_to_json`, and strips `context_variables` from the tool schemas before calling `client.chat.completions.create` (swarm/core.py:32).
- `handle_function_result` normalizes tool returns via `match`: `Result` passes through, `Agent` becomes a handoff `Result` with `value=json.dumps({"assistant": agent.name})`, and anything else is coerced with `str()` or raises `TypeError` (swarm/core.py:71).
- `handle_tool_calls` dispatches each `tool_call.function.name` through a `{f.__name__: f}` map, injects `context_variables` when the function declares it, and accumulates tool messages plus `context_variables` updates and the last handoff `agent` into a `Response` (swarm/core.py:89).
- `run` loops `get_chat_completion` → append message → `handle_tool_calls` until there are no tool calls, `execute_tools=False`, `max_turns` is reached, or `stream=True` delegates to `run_and_stream` (swarm/core.py:231).
- `run_and_stream` repeats the same loop with `stream=True`, stitches streamed deltas with `merge_chunk`, yields `{"delim": "start"}` / delta / `{"delim": "end"}` chunks, and finally yields `{"response": Response(...)}` (swarm/core.py:139).
- `Agent`, `Response`, and `Result` are Pydantic models in `swarm/types.py`, and `function_to_json`, `merge_chunk`/`merge_fields`, and `debug_print` in `swarm/util.py` provide tool schemas, stream merging, and timestamped debug output (swarm/types.py:15, swarm/util.py:5).
- `run_demo_loop` in `swarm/repl/repl.py` runs an interactive `User:` prompt, calls `Swarm().run(...)`, prints via `pretty_print_messages` or `process_and_print_streaming_response`, and carries `messages` and the active `agent` forward across turns (swarm/repl/repl.py:60).
---
## `swarm/__init__.py` — public exports
Re-exports the client and models (swarm/__init__.py:1):

```python
from .core import Swarm
from .types import Agent, Response

__all__ = ["Swarm", "Agent", "Response"]
```

## `swarm/types.py` — Agent, Response, Result
Covers `swarm/types.py:1` imports of `ChatCompletionMessage`, `ChatCompletionMessageToolCall`, `Function`, and `BaseModel` (swarm/types.py:1).

### Agent
Pydantic model with defaults (swarm/types.py:15):

```python
class Agent(BaseModel):
    name: str = "Agent"
    model: str = "gpt-4o"
    instructions: Union[str, Callable[[], str]] = "You are a helpful agent."
    functions: List[AgentFunction] = []
    tool_choice: str = None
    parallel_tool_calls: bool = True
```

| Field | Default | Meaning in chunk |
|---|---|---|
| `name` | `"Agent"` | Sender label stamped on assistant messages (swarm/types.py:16) |
| `model` | `"gpt-4o"` | Fallback when `model_override` is not given (swarm/types.py:17) |
| `instructions` | `"You are a helpful agent."` | String or callable resolved per turn with `context_variables` (swarm/types.py:18) |
| `functions` | `[]` | Agent functions exposed as tools via `function_to_json` (swarm/types.py:19) |
| `tool_choice` | `None` | Passed through as `tool_choice` in `create_params` (swarm/types.py:20) |
| `parallel_tool_calls` | `True` | Passed through as `parallel_tool_calls` only when `tools` is non-empty (swarm/types.py:21) |

`AgentFunction = Callable[[], Union[str, "Agent", dict]]` aliases the allowed function shape (swarm/types.py:12).

### Response and Result

```python
class Response(BaseModel):
    messages: List = []
    agent: Optional[Agent] = None
    context_variables: dict = {}
```

```python
class Result(BaseModel):
    value: str = ""
    agent: Optional[Agent] = None
    context_variables: dict = {}
```

`Response` carries new `messages`, the active `agent`, and `context_variables` (swarm/types.py:24); `Result` documents `value`, `agent`, and `context_variables` as the three return channels for an agent function (swarm/types.py:30).

## `swarm/core.py` — Swarm client loop
Defines `__CTX_VARS_NAME__ = "context_variables"` (swarm/core.py:23) and `class Swarm` with `self.client` set in `__init__(self, client=None)` (swarm/core.py:26).

### `get_chat_completion`
Signature (swarm/core.py:32):

```python
def get_chat_completion(
    self,
    agent: Agent,
    history: List,
    context_variables: dict,
    model_override: str,
    stream: bool,
    debug: bool,
) -> ChatCompletionMessage:
```

Behavior, verbatim logic (swarm/core.py:42):
- Resolves instructions: `agent.instructions(context_variables) if callable(agent.instructions) else agent.instructions`, with `context_variables` wrapped in `defaultdict(str, context_variables)` (swarm/core.py:41).
- Prepends `{"role": "system", "content": instructions}` to `history` (swarm/core.py:47).
- Builds `tools = [function_to_json(f) for f in agent.functions]`, then pops `context_variables` from each tool's `parameters.properties` and `required` so the model never sees it (swarm/core.py:50).
- Calls:

```python
create_params = {
    "model": model_override or agent.model,
    "messages": messages,
    "tools": tools or None,
    "tool_choice": agent.tool_choice,
    "stream": stream,
}
if tools:
    create_params["parallel_tool_calls"] = agent.parallel_tool_calls
return self.client.chat.completions.create(**create_params)
```
(swarm/core.py:58).

### `handle_function_result` and `handle_tool_calls`
`handle_function_result(self, result, debug) -> Result` uses structural matching (swarm/core.py:71):

```python
match result:
    case Result() as result:
        return result
    case Agent() as agent:
        return Result(
            value=json.dumps({"assistant": agent.name}),
            agent=agent,
        )
    case _:
        try:
            return Result(value=str(result))
        except Exception as e:
            error_message = f"Failed to cast response to string: {result}. Make sure agent functions return a string or Result object. Error: {str(e)}"
            debug_print(debug, error_message)
            raise TypeError(error_message)
```

`handle_tool_calls(self, tool_calls, functions, context_variables, debug) -> Response` (swarm/core.py:89):
- Builds `function_map = {f.__name__: f for f in functions}` and an empty `Response(messages=[], agent=None, context_variables={})` (swarm/core.py:96).
- On unknown tool `name`, appends `{"role": "tool", "tool_call_id": tool_call.id, "tool_name": name, "content": f"Error: Tool {name} not found."}` and continues (swarm/core.py:103).
- Otherwise parses `args = json.loads(tool_call.function.arguments)`, injects `args[__CTX_VARS_NAME__] = context_variables` when `__CTX_VARS_NAME__ in func.__code__.co_varnames`, calls `raw_result = function_map[name](**args)`, normalizes via `handle_function_result`, and appends `{"role": "tool", "tool_call_id": tool_call.id, "tool_name": name, "content": result.value}` while merging `result.context_variables` and keeping `result.agent` as the handoff target (swarm/core.py:114).

### `run` (non-streaming)
Signature (swarm/core.py:231):

```python
def run(
    self,
    agent: Agent,
    messages: List,
    context_variables: dict = {},
    model_override: str = None,
    stream: bool = False,
    debug: bool = False,
    max_turns: int = float("inf"),
    execute_tools: bool = True,
) -> Response:
```

Loop (swarm/core.py:231):
- If `stream` is true, delegates to `run_and_stream` with the same arguments (swarm/core.py:242).
- Deep-copies `context_variables` and `messages` into `history`, records `init_len = len(messages)`, and loops `while len(history) - init_len < max_turns and active_agent` (swarm/core.py:252).
- Each turn calls `get_chat_completion`, sets `message.sender = active_agent.name`, appends `json.loads(message.model_dump_json())`, breaks when `not message.tool_calls or not execute_tools`, else extends `history` with `handle_tool_calls` output, updates `context_variables`, and follows `partial_response.agent` (swarm/core.py:259).
- Returns `Response(messages=history[init_len:], agent=active_agent, context_variables=context_variables)` (swarm/core.py:288).

| `run` parameter | Default | Effect |
|---|---|---|
| `agent` | required | Starting agent; `active_agent` can change on handoff (swarm/core.py:231) |
| `messages` | required | Copied to `history`; only `history[init_len:]` is returned (swarm/core.py:253) |
| `context_variables` | `{}` | Deep-copied, passed to instructions/functions, merged back each turn (swarm/core.py:252) |
| `model_override` | `None` | Falls back to `agent.model` inside `get_chat_completion` (swarm/core.py:58) |
| `stream` | `False` | `True` delegates to `run_and_stream` generator (swarm/core.py:242) |
| `debug` | `False` | Gates every `debug_print` call (swarm/core.py:269) |
| `max_turns` | `float("inf")` | Loop bound `len(history) - init_len < max_turns` (swarm/core.py:257) |
| `execute_tools` | `True` | `False` skips `handle_tool_calls` and ends the turn (swarm/core.py:275) |

### `run_and_stream` (streaming)
Signature with identical defaults except no `stream` flag (swarm/core.py:139):

```python
def run_and_stream(
    self,
    agent: Agent,
    messages: List,
    context_variables: dict = {},
    model_override: str = None,
    debug: bool = False,
    max_turns: int = float("inf"),
    execute_tools: bool = True,
):
```

Streaming assembly (swarm/core.py:156): seeds each turn's `message` with `content=""`, `sender=agent.name`, and a `tool_calls` `defaultdict`; calls `get_chat_completion(..., stream=True)`; yields `{"delim": "start"}`; for each `chunk` parses `delta = json.loads(chunk.choices[0].delta.json())`, stamps `delta["sender"] = active_agent.name` when `delta["role"] == "assistant"`, yields `delta`, then pops `role`/`sender` and `merge_chunk(message, delta)`; yields `{"delim": "end"}`; normalizes `message["tool_calls"]` from dict to list or `None`; breaks on no tool calls or `not execute_tools`; otherwise converts tool calls to `Function`/`ChatCompletionMessageToolCall` objects, runs `handle_tool_calls`, and follows handoffs; finally yields `{"response": Response(messages=history[init_len:], agent=active_agent, context_variables=context_variables)}` (swarm/core.py:139).

## `swarm/util.py` — schema, merge, debug helpers
`debug_print(debug: bool, *args: str)` prints a timestamped grey line only when `debug` is true (swarm/util.py:5):

```python
def debug_print(debug: bool, *args: str) -> None:
    if not debug:
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = " ".join(map(str, args))
    print(f"\033[97m[\033[90m{timestamp}\033[97m]\033[90m {message}\033[0m")
```

`merge_fields(target, source)` appends strings and recurses into dicts; `merge_chunk(final_response, delta)` pops `role`, calls `merge_fields`, then pops `index` from `delta["tool_calls"][0]` and merges into `final_response["tool_calls"][index]` (swarm/util.py:13).

`function_to_json(func) -> dict` introspects `inspect.signature(func)`, maps annotations via `{str: "string", int: "integer", float: "number", bool: "boolean", list: "array", dict: "object", type(None): "null"}` defaulting unknown annotations to `"string"`, marks params without defaults as `required`, and returns `{"type": "function", "function": {"name": func.__name__, "description": func.__doc__ or "", "parameters": {"type": "object", "properties": parameters, "required": required}}}` (swarm/util.py:31).

## `swarm/repl/` — demo CLI loop
`swarm/repl/__init__.py` exposes `from .repl import run_demo_loop` (swarm/repl/__init__.py:1). `swarm/repl/repl.py` imports `json` and `Swarm` (swarm/repl/repl.py:1).

`process_and_print_streaming_response(response)` tracks `content` and `last_sender`, prints `sender:` in blue and streamed `content` incrementally, prints each named `tool_calls[].function.name` as `sender: name()` in blue/purple, prints a newline on `{"delim": "end"}` when `content` is non-empty, and returns `chunk["response"]` when present (swarm/repl/repl.py:6).

`pretty_print_messages(messages)` skips non-`assistant` roles, prints `sender:` in blue, prints `content` when present, and prints each tool call as `name(arg_json with ":" replaced by "=")` in purple, with a blank line when more than one tool call exists (swarm/repl/repl.py:37). It parses args with `arg_str = json.dumps(json.loads(args)).replace(":", "=")` and strips the outer braces via `arg_str[1:-1]` (swarm/repl/repl.py:56).

```python
def run_demo_loop(
    starting_agent, context_variables=None, stream=False, debug=False
) -> None:
    client = Swarm()
    print("Starting Swarm CLI \U0001F41D")
    messages = []
    agent = starting_agent
    while True:
        user_input = input("\033[90mUser\033[0m: ")
        messages.append({"role": "user", "content": user_input})
        response = client.run(
            agent=agent,
            messages=messages,
            context_variables=context_variables or {},
            stream=stream,
            debug=debug,
        )
        if stream:
            response = process_and_print_streaming_response(response)
        else:
            pretty_print_messages(response.messages)
        messages.extend(response.messages)
        agent = response.agent
```
(swarm/repl/repl.py:60).

**Covers:** `swarm/__init__.py`, `swarm/core.py`, `swarm/types.py`, `swarm/util.py`, `swarm/repl/__init__.py`, `swarm/repl/repl.py`
