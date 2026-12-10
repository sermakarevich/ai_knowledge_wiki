> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# evals
**In one sentence:** The `evals` component scores agent task runs with Laminar `evaluate` harnesses — one for LLM JSON repair and one for structured country-info extraction.
## Key points
- `evals/eval_generate_json.py` defines `run_json_correction(data)` that reads `data["malformed_json"]` and calls `generate_proper_json(llm=llm, json_str=malformed_json)` to repair it (evals/eval_generate_json.py:19-25).
- The same file pins a module-level LLM to `AnthropicProvider(model="claude-3-7-sonnet-20250219", enable_thinking=True, thinking_token_budget=1024)` (evals/eval_generate_json.py:17).
- `run_json_correction` validates the repaired string with `json.loads` and returns the parsed dict on success or the raw string on `JSONDecodeError` (evals/eval_generate_json.py:28-32).
- `eval_json_correction(output, target)` scores JSON-repair accuracy by exact dict equality, re-parsing string outputs with `json.loads` before comparing (evals/eval_generate_json.py:35-54).
- `evals/eval_output_model.py` defines `CountryInfo(BaseModel)` with fields `country`, `capital`, `currency` and a `run_agent(data)` executor that runs `Agent.run(prompt=prompt, output_model=output_model, start_url=start_url)` and returns `output.result.content` (evals/eval_output_model.py:159-181).
- `run_agent` pins its LLM to `GeminiProvider(model="gemini-2.5-pro-preview-03-25")` (evals/eval_output_model.py:172).
- `eval_extraction(output, target)` scores extraction accuracy by `json.dumps(output, sort_keys=True) == json.dumps(target, sort_keys=True)` exact match (evals/eval_output_model.py:184-189).
- Both files invoke Laminar `evaluate(data=..., executor=..., evaluators=..., concurrency_limit=..., group_name=...)`: JSON repair uses `concurrency_limit=10` and `group_name="json_correction_eval"` with 6 cases in `test_data`, while country extraction uses `concurrency_limit=1` and `group_name="country_extraction"` with 3 cases in `data` (evals/eval_generate_json.py:138-144, evals/eval_output_model.py:230-236).
---
## evals/eval_generate_json.py
Executor plus evaluator for LLM JSON correction (evals/eval_generate_json.py:1-144):

```python
llm = AnthropicProvider(model="claude-3-7-sonnet-20250219", enable_thinking=True, thinking_token_budget=1024)
```

```python
async def run_json_correction(data: Dict[str, Any]):
    malformed_json = data["malformed_json"]
    corrected_json_str = await generate_proper_json(llm=llm, json_str=malformed_json)
    try:
        return json.loads(corrected_json_str)
    except json.JSONDecodeError:
        return corrected_json_str
```

```python
async def eval_json_correction(output: Any, target: Dict[str, Any]):
    if isinstance(output, str):
        try:
            output_dict = json.loads(output)
            exact_match = output_dict == target
        except json.JSONDecodeError:
            exact_match = False
    else:
        exact_match = output == target
    return exact_match
```

Exact parameters: `run_json_correction(data)` reads `data["malformed_json"]` and passes `llm=llm, json_str=malformed_json` to `generate_proper_json` (evals/eval_generate_json.py:19-25); `eval_json_correction(output, target)` takes `output: Any` and `target: Dict[str, Any]` and returns `exact_match` bool (evals/eval_generate_json.py:35-54).

`test_data` holds 6 `{data, target}` cases (evals/eval_generate_json.py:56-135): trailing-comma single-quoted object, unescaped `"Great Gatsby"` quotes, missing closing brace, `//` comment with `product_id`/`status`, incomplete `"unfinished_array"` structure, and single-quoted keys with boolean/numeric-string values.

Harness invocation (evals/eval_generate_json.py:138-144):

```python
evaluate(
    data=test_data,
    executor=run_json_correction,
    evaluators={"json_correction_accuracy": eval_json_correction},
    concurrency_limit=10,
    group_name="json_correction_eval",
)
```

| Flag | Value in this file |
|---|---|
| `data` | `test_data` (6 cases) |
| `executor` | `run_json_correction` |
| `evaluators` | `{"json_correction_accuracy": eval_json_correction}` |
| `concurrency_limit` | `10` |
| `group_name` | `"json_correction_eval"` |

## evals/eval_output_model.py
Executor plus evaluator for structured extraction via `output_model` (evals/eval_output_model.py:147-236):

```python
class CountryInfo(BaseModel):
    country: str
    capital: str
    currency: str
```

```python
async def run_agent(data: Dict[str, Any]):
    prompt = data["prompt"]
    output_model = data.get("output_model")
    start_url = data.get("start_url")
    llm = GeminiProvider(model="gemini-2.5-pro-preview-03-25")
    agent = Agent(llm=llm)
    output = await agent.run(
        prompt=prompt,
        output_model=output_model,
        start_url=start_url
    )
    return output.result.content
```

```python
async def eval_extraction(output: Dict[str, Any], target: Dict[str, Any]):
    exact_match = json.dumps(output, sort_keys=True) == json.dumps(target, sort_keys=True)
    return exact_match
```

Exact parameters: `run_agent` reads `prompt`, `output_model`, `start_url` from `data` and forwards `prompt=prompt, output_model=output_model, start_url=start_url` to `agent.run` (evals/eval_output_model.py:166-180); `eval_extraction(output, target)` compares canonical `json.dumps(..., sort_keys=True)` strings (evals/eval_output_model.py:184-189).

`data` holds 3 `{data, target}` cases (evals/eval_output_model.py:191-228): France/Paris/Euro from `https://en.wikipedia.org/wiki/France`, Japan/Tokyo/`Japanese yen` from `https://en.wikipedia.org/wiki/Japan`, and Brazil/Brasília/`Real` from `https://en.wikipedia.org/wiki/Brazil`, each passing `"output_model": CountryInfo`.

Harness invocation (evals/eval_output_model.py:230-236):

```python
evaluate(
    data=data,
    executor=run_agent,
    evaluators={"accuracy": eval_extraction},
    concurrency_limit=1,
    group_name="country_extraction",
)
```

| Flag | Value in this file |
|---|---|
| `data` | `data` (3 country cases) |
| `executor` | `run_agent` |
| `evaluators` | `{"accuracy": eval_extraction}` |
| `concurrency_limit` | `1` |
| `group_name` | `"country_extraction"` |

**Covers:** `evals/eval_generate_json.py`, `evals/eval_output_model.py`
