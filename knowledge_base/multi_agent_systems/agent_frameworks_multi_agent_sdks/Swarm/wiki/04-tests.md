> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests` component provides a mock OpenAI client and pytest suites that verify the Swarm run loop, tool calls, handoffs, and function-schema generation without network calls.
## Key points
- `create_mock_response` builds fake `ChatCompletion` objects from a `message` dict plus optional `function_calls` list, serializing each call's `args` with `json.dumps` (tests/mock_client.py:16).
- `MockOpenAIClient` stubs `chat.completions.create` with `MagicMock` and offers `set_response(response)` for a fixed reply and `set_sequential_responses(responses)` for ordered replies (tests/mock_client.py:52).
- `tests/test_core.py` verifies a simple user message round-trip through `Swarm(client=mock_openai_client)` and asserts the last message is `assistant` with `DEFAULT_RESPONSE_CONTENT` (tests/test_core.py:128).
- `tests/test_core.py` verifies tool execution by queuing a `get_weather` function-call response followed by a text response and asserting the mock was called once with `location="San Francisco"` (tests/test_core.py:140).
- `tests/test_core.py` verifies `execute_tools=False` suppresses function execution while preserving the `tool_calls` entry with `function.name == "get_weather"` and decoded `arguments` (tests/test_core.py:179).
- `tests/test_core.py` verifies handoffs by returning a function whose return value is `agent2` and asserting `response.agent == agent2` after `client.run` (tests/test_core.py:227).
- `tests/test_util.py` verifies `function_to_json` maps untyped args to `{"type": "string"}` and typed args (`int`, `str`, `float`, `bool`) to `integer/string/number/boolean` with only non-default args in `required` (tests/test_util.py:269).
---
## tests/mock_client.py
Mock factory and mock client used by all core tests (tests/mock_client.py:16).

Verbatim entry points:
```python
def create_mock_response(message, function_calls=[], model="gpt-4o"):
def set_response(self, response: ChatCompletion):
def set_sequential_responses(self, responses: list[ChatCompletion]):
def assert_create_called_with(self, **kwargs):
```

| Parameter | Meaning |
|---|---|
| `message` | Dict with `role` (default `"assistant"`) and `content` (default `""`) used for the fake message (tests/mock_client.py:16) |
| `function_calls` | List of `{"name": ..., "args": ...}` dicts converted to `ChatCompletionMessageToolCall` entries with fixed `id="mock_tc_id"`, or `None` when empty (tests/mock_client.py:16) |
| `model` | Model string stamped on the fake `ChatCompletion`, default `"gpt-4o"` (tests/mock_client.py:16) |
| `response` / `responses` | Single `ChatCompletion` for `set_response` vs ordered list for `set_sequential_responses` via `return_value` / `side_effect` (tests/mock_client.py:57) |

Construction details:
- Returns `ChatCompletion(id="mock_cc_id", created=1234567890, model=model, object="chat.completion", ...)` with a single `Choice(message=..., finish_reason="stop", index=0)` (tests/mock_client.py:35).
- `MockOpenAIClient.__init__` sets `self.chat = MagicMock()` and `self.chat.completions = MagicMock()` (tests/mock_client.py:52).
- Module-level demo creates `client = MockOpenAIClient()`, queues a `process_refund` call with `args {"item_id": "item_123", "reason": "too expensive"}` followed by `{"role": "assistant", "content": "Second"}` (tests/mock_client.py:75).

## tests/test_core.py
Run-loop tests using the mock client (tests/test_core.py:110).

| Test | Setup | Assertion |
|---|---|---|
| `test_run_with_simple_message` | `mock_openai_client` fixture preloaded with `DEFAULT_RESPONSE_CONTENT = "sample response content"`; `client.run(agent=agent, messages=messages)` (tests/test_core.py:119) | `response.messages[-1]["role"] == "assistant"` and content equals `DEFAULT_RESPONSE_CONTENT` (tests/test_core.py:128) |
| `test_tool_call` | Queues `create_mock_response(message={"role": "assistant", "content": ""}, function_calls=[{"name": "get_weather", "args": {"location": expected_location}}])` then a text response (tests/test_core.py:140) | `get_weather_mock.assert_called_once_with(location=expected_location)` plus final assistant content check (tests/test_core.py:140) |
| `test_execute_tools_false` | Same two-response queue but calls `client.run(..., execute_tools=False)` (tests/test_core.py:179) | `get_weather_mock.assert_not_called()`; `response.messages[-1].get("tool_calls")` has length 1 with `tool_call["function"]["name"] == "get_weather"` and `json.loads(...["arguments"]) == {"location": expected_location}` (tests/test_core.py:179) |
| `test_handoff` | `agent1 = Agent(name="Test Agent 1", functions=[transfer_to_agent2])` where `transfer_to_agent2()` returns `agent2`; queues `function_calls=[{"name": "transfer_to_agent2"}]` (tests/test_core.py:227) | `response.agent == agent2` plus final assistant role/content checks (tests/test_core.py:227) |

Exact signatures exercised:
```python
def test_run_with_simple_message(mock_openai_client: MockOpenAIClient):
def test_tool_call(mock_openai_client: MockOpenAIClient):
def test_execute_tools_false(mock_openai_client: MockOpenAIClient):
def test_handoff(mock_openai_client: MockOpenAIClient):
```
Fixture verbatim (tests/test_core.py:119):
```python
@pytest.fixture
def mock_openai_client():
    m = MockOpenAIClient()
    m.set_response(
        create_mock_response({"role": "assistant", "content": DEFAULT_RESPONSE_CONTENT})
    )
    return m
```

## tests/test_runs/test_20240402-113647.json
Single recorded turn artifact with one `task_id` shared by both entries (tests/test_runs/test_20240402-113647.json:1):
```json
[{"task_id": "02b37e8e-e436-445c-abdc-13e227616e07", "role": "user", "content": "If I have 5 ducks, and lose 2 of them. How many do I have left"}, {"task_id": "02b37e8e-e436-445c-abdc-13e227616e07", "role": "assistant", "content": "Response to user: 3 ducks"}]
```

## tests/test_util.py
Schema-generation tests for `swarm.util.function_to_json` (tests/test_util.py:266).

Verbatim cases:
```python
def test_basic_function():
def test_complex_function():
```

- `test_basic_function` defines `def basic_function(arg1, arg2): return arg1 + arg2` and expects `{"type": "function", "function": {"name": "basic_function", "description": "", ...}}` with both properties `{"type": "string"}` and `required: ["arg1", "arg2"]` (tests/test_util.py:269).
- `test_complex_function` defines `def complex_function_with_types_and_descriptions(arg1: int, arg2: str, arg3: float = 3.14, arg4: bool = False):` with docstring `"This is a complex function with a docstring."` and expects `description` preserved, properties `integer/string/number/boolean`, and `required: ["arg1", "arg2"]` only (tests/test_util.py:291).

**Covers:** tests/mock_client.py, tests/test_core.py, tests/test_runs/test_20240402-113647.json, tests/test_util.py
