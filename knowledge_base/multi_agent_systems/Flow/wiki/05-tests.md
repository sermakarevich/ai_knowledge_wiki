> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests` component verifies `validate_json` and `generate_proper_json` with a `MockLLMProvider` and `pytest` async cases covering tag stripping, cleaning, LLM repair, retries, and failure modes.
## Key points
- `tests/agent/test_utils.py` imports `ActionModel, AgentLLMOutput` from `index.agent.models`, `generate_proper_json, validate_json` from `index.agent.utils`, and `BaseLLMProvider, LLMResponse, Message` from `index.llm.llm` (tests/agent/test_utils.py:5-14).
- `MockLLMProvider(BaseLLMProvider)` takes `responses=None, call_should_fail=False, exception_to_raise=None`, records `call_history`, and implements `call(messages: list[Message]) -> LLMResponse`, `get_token_limit() -> int`, and `count_tokens(text: str) -> int` (tests/agent/test_utils.py:18-39).
- Valid-input tests assert `validate_json` parses `<output_123>...</output_123>`, ```` ```json ````-fenced, and plain JSON into `ActionModel` + `AgentLLMOutput` without calling the LLM (`len(mock_llm.call_history) == 0`) (tests/agent/test_utils.py:44-86).
- Cleaning tests assert `validate_json` handles escaped `\n` and control characters such as `\x07` without calling the LLM (tests/agent/test_utils.py:89-121).
- `test_generate_proper_json_calls_llm_and_strips` asserts `generate_proper_json(mock_llm, malformed_json)` strips whitespace/fences, makes exactly one LLM call, and sends `"Problematic JSON string:"` plus the malformed input in the prompt (tests/agent/test_utils.py:125-136).
- Repair tests assert `validate_json(malformed_raw_response, mock_llm, max_retries=3)` succeeds after one LLM fix and after one failed fix plus one good fix, with `call_history` lengths 1 and 2 and the prior broken strings forwarded in the repair prompts (tests/agent/test_utils.py:140-180).
- Failure tests assert `validate_json` raises `ValueError` with `"Could not parse or validate response after 3 attempts"` when LLM fixes stay malformed, when extraction yields an empty string, and when the LLM itself raises (e.g. `RuntimeError("LLM service down")`), with `call_history` lengths of 2 in the exhausted/empty/error paths (tests/agent/test_utils.py:183-225).
---
## tests/agent/test_utils.py — MockLLMProvider
Test double for `BaseLLMProvider` so repair paths run without a real LLM (tests/agent/test_utils.py:18-39):

```python
class MockLLMProvider(BaseLLMProvider):
    def __init__(self, responses=None, call_should_fail=False, exception_to_raise=None):
```

```python
    async def call(self, messages: list[Message]) -> LLMResponse:
        self.call_history.append(messages)
        if self.call_should_fail:
            raise self.exception_to_raise
```

```python
    def get_token_limit(self) -> int:
        return 4096
```

```python
    def count_tokens(self, text: str) -> int:
        return len(text.split())
```

Exact parameters: `__init__(responses=None, call_should_fail=False, exception_to_raise=None)`; `call(messages: list[Message]) -> LLMResponse` returns the next queued `responses` entry as `LLMResponse(content=response_content, thinking=None, raw_response=None, cost=None, usage={"prompt_tokens": 10, "completion_tokens": 10})` or an empty-content response by default (tests/agent/test_utils.py:19-39).

## tests/agent/test_utils.py — validate_json valid inputs
Direct-parse cases asserting no LLM call (tests/agent/test_utils.py:44-86):

```python
async def test_validate_json_valid_with_output_tags():
    raw_response = "<output_123>{\"action\": {\"name\": \"click\", \"params\": {\"selector\": \".btn\"}}, \"thought\": \"Thinking...\", \"summary\": \"Clicked button\"}</output_123>"
```

```python
async def test_validate_json_valid_with_json_markdown():
    raw_response = "```json\n{\"action\": {\"name\": \"type\", \"params\": {\"text\": \"hello\"}}, \"thought\": \"Typing...\", \"summary\": \"Typed hello\"}\n```"
```

```python
async def test_validate_json_valid_plain_json_no_tags_no_markdown():
    raw_response = "{\"action\": {\"name\": \"scroll\", \"params\": {\"direction\": \"down\"}}, \"thought\": \"Scrolling...\", \"summary\": \"Scrolled down\"}"
```

Each calls `await validate_json(raw_response, mock_llm)` and asserts `result.action == expected_action`, `result.thought`, `result.summary`, and `len(mock_llm.call_history) == 0` (tests/agent/test_utils.py:51-86).

## tests/agent/test_utils.py — validate_json cleaning
Escaped-character and control-character cases asserting no LLM call (tests/agent/test_utils.py:89-121):

```python
async def test_validate_json_needs_cleaning_escaped_chars():
    raw_response = "<output>{\"action\": {\"name\": \"navigate\", \"params\": {\"url\": \"test.com\"}}, \"thought\": \"Navigating...\\nNext line.\", \"summary\": \"Navigated\"}</output>"
```

```python
async def test_validate_json_needs_cleaning_control_chars():
    raw_response = "<output>{\"action\": {\"name\": \"wait\", \"params\": {}}, \"thought\": \"Waiting...\x07\", \"summary\": \"Waited\"}</output>"
```

Exact expectations: escaped `\\n` becomes a real newline (`"Navigating...\nNext line."`); bell `\x07` is removed (`"Waiting..."`) (tests/agent/test_utils.py:96-121).

## tests/agent/test_utils.py — generate_proper_json
Single direct-LLM-call test (tests/agent/test_utils.py:125-136):

```python
async def test_generate_proper_json_calls_llm_and_strips():
    mock_llm = MockLLMProvider(responses=["  ```json\n{\"key\": \"fixed_value\"}```  "])
    malformed_json = "{key: 'broken_value'"
    result = await generate_proper_json(mock_llm, malformed_json)
    assert result == "{\"key\": \"fixed_value\"}"
```

Exact parameters: `generate_proper_json(mock_llm, malformed_json)` positionally; assertions check `len(mock_llm.call_history) == 1` and that `"Problematic JSON string:"` and `malformed_json` appear in `mock_llm.call_history[0][0].content[0].text` (tests/agent/test_utils.py:129-136).

| Input | Queued LLM response | Expected result | LLM calls |
|---|---|---|---|
| `{key: 'broken_value'` | `"  ```json\n{\"key\": \"fixed_value\"}```  "` | `"{\"key\": \"fixed_value\"}"` | 1 |

## tests/agent/test_utils.py — validate_json LLM repair
Repair-success cases with explicit retry counts (tests/agent/test_utils.py:140-180):

```python
async def test_validate_json_llm_fix_succeeds_on_first_llm_call():
    malformed_raw_response = "<output>{\"action\": {\"name\": \"bad\", \"params\": {\"selector\": \".err\"}}, \"thought\": \"Oops\"summary\": \"Bad JSON\"}</output>"
```

```python
async def test_validate_json_llm_fix_succeeds_after_one_failed_llm_fix_attempt():
    malformed_raw_response = "<output>this is very broken</output>"
    still_malformed_json_from_llm1 = "{still: \"broken\""
```

Exact parameters: `await validate_json(malformed_raw_response, mock_llm)` for the one-shot fix (`call_history == 1`); `await validate_json(malformed_raw_response, mock_llm, max_retries=3)` for the two-attempt fix (`call_history == 2`) (tests/agent/test_utils.py:149-180).

| Case | `max_retries` | Queued fixes | LLM calls |
|---|---|---|---|
| First-call fix | default | one corrected JSON string | 1 |
| Second-try fix | `3` | `"{still: \"broken\""` then corrected JSON | 2 |

## tests/agent/test_utils.py — validate_json failures and truncation
Exhaustion, empty-extraction, LLM-error, and unescaped-quote cases (tests/agent/test_utils.py:183-250):

```python
async def test_validate_json_fails_after_max_retries_with_llm():
    malformed_raw_response = "<output>totally unfixable {</output>"
```

```python
async def test_validate_json_empty_string_after_extraction():
    raw_response = "<output>  </output>"
```

```python
async def test_validate_json_llm_call_itself_fails():
    mock_llm = MockLLMProvider(call_should_fail=True, exception_to_raise=RuntimeError("LLM service down"))
```

```python
async def test_validate_json_llm_fix_unescaped_quotes():
    malformed_raw_response = f"<output_7>{malformed_core.strip()}</output_7>"
```

Exact failure contract: `pytest.raises(ValueError)` with `"Could not parse or validate response after 3 attempts"` (or `"Could not parse or validate response"` for the empty case), `call_history == 2` in the exhausted/empty/LLM-error paths, and the final problematic string echoed via `"Final problematic JSON string after all attempts: '...'"` (tests/agent/test_utils.py:191-225).

Truncated in chunk: `tests/agent/test_utils.py` is 279 lines but the chunk cuts off mid-`test_validate_json_llm_fix_unescaped_quotes` at file line ~250 (`"index": 24,` / `"wait_after_click": true` block), with 1163 further characters unseen, so the corrected-JSON expectation and any later tests are not covered here.

**Covers:** `tests/agent/test_utils.py`
