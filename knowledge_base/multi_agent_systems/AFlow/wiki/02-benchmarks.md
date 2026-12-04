> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks
**In one sentence:** The `benchmarks/` component provides a `BaseBenchmark` harness plus one subclass per dataset that generates model outputs via a `graph` callable, scores them, and writes scored CSVs plus mismatch logs.
## Key points
- `BaseBenchmark.__init__(name, file_path, log_path)` stores the dataset name, JSONL input path, and log directory, and defines `PASS`/`FAIL` constants used by code benchmarks (`benchmarks/benchmark.py:17-24`).
- `BaseBenchmark.load_data(specific_indices)` reads the JSONL `file_path` line-by-line and optionally filters by index, while `evaluate_all_problems(data, agent, max_concurrent_tasks=50)` fans out with an `asyncio.Semaphore` and `tqdm_asyncio.gather` (`benchmarks/benchmark.py:26-38`, `benchmarks/benchmark.py:87-95`).
- `BaseBenchmark.save_results_to_csv(results, columns)` builds a `pandas.DataFrame`, computes `avg_score = df["score"].mean()` and costs, and writes `<avg_score>_<timestamp>.csv` into `log_path` (`benchmarks/benchmark.py:36-46`).
- `BaseBenchmark.run_evaluation(agent, va_list, max_concurrent_tasks=50)` loads only `va_list` indices then evaluates and saves, while `run_baseline(agent, max_concurrent_tasks=50)` loads all data and additionally logs `Avg Cost` (`benchmarks/benchmark.py:97-115`).
- Math benchmarks extract `\boxed{}` answers and compare with numeric (`isclose(abs_tol=1e-3)`), normalized-string, and SymPy (`simplify`/`parse_latex`/`parse_expr`) equality (`benchmarks/amc.py:20-31`, `benchmarks/amc.py:40-98`, `benchmarks/math.py:20-43`).
- Text/QA benchmarks score either normalized exact-match (`BBHBenchmark`, `GPQABenchmark`, `WSCBenchmark`, `LairBenchmark`) or token-F1 with `Counter` overlap (`DROPBenchmark`, `HotpotQABenchmark`) (`benchmarks/bbh.py:12-23`, `benchmarks/drop.py:36-48`, `benchmarks/hotpotqa.py:32-42`).
- Code benchmarks (`HumanEvalBenchmark`, `MBPPBenchmark`, `LiveCodeBench`) sanitize with `sanitize(code, entrypoint)`, execute tests with thread/process timeouts, and score `1.0` only on `PASS` / all-tests-passed (`benchmarks/humaneval.py:20-45`, `benchmarks/mbpp.py:21-46`, `benchmarks/livecodebench.py:180-221`).
- Every `evaluate_problem(problem, graph)` wraps `_generate_output(graph, ...)` (tenacity `stop_after_attempt(5)`/`stop_after_attempt(3)`, `wait_fixed(1)`/`wait_fixed(2)`) and returns `(input, output, expected, score, cost)` with `0.0` on retry exhaustion (`benchmarks/gsm8k.py:38-47`, `benchmarks/humaneval.py:110-144`, `benchmarks/livecodebench.py:175-180`).
---
## Base harness (`benchmark.py`)
Abstract interface every benchmark implements (`benchmarks/benchmark.py:75-84`):

```python
@abstractmethod
async def evaluate_problem(self, problem: dict, agent: Callable) -> Tuple[Any, ...]: ...
@abstractmethod
def calculate_score(self, expected_output: Any, prediction: Any) -> Tuple[float, Any]: ...
@abstractmethod
def get_result_columns(self) -> List[str]: ...
```

Lifecycle (`benchmarks/benchmark.py:17-24`, `benchmarks/benchmark.py:26-46`, `benchmarks/benchmark.py:87-115`):

```python
class BaseBenchmark(ABC):
    def __init__(self, name: str, file_path: str, log_path: str): ...
    async def load_data(self, specific_indices: List[int] = None) -> List[dict]: ...
    def save_results_to_csv(self, results: List[Tuple[Any, ...]], columns: List[str]): ...
    async def evaluate_all_problems(self, data: List[dict], agent: Callable, max_concurrent_tasks: int = 50): ...
    async def run_evaluation(self, agent: Callable, va_list: List[int], max_concurrent_tasks: int = 50): ...
    async def run_baseline(self, agent: Callable, max_concurrent_tasks: int = 50): ...
```

Mismatch logging appends `{"question", "right_answer", "model_output", "extracted_output", "extract_answer_code"}` to `<log_path>/log.json` (`benchmarks/benchmark.py:48-73`):

```python
def log_mismatch(self, problem: str, expected_output: Any, prediction: str,
                 extracted_output: Any, extract_answer_code: str = "None"): ...
```

## Custom-benchmark guide (`README.md`)
To add a dataset (`benchmarks/README.md:1-14`):

```python
from benchmarks.benchmark import BaseBenchmark
class MyDatasetBenchmark(BaseBenchmark):
    def __init__(self, name: str, file_path: str, log_path: str):
        super().__init__(name, file_path, log_path)
```

Required overrides are `evaluate_problem`, `calculate_score`, and `get_result_columns`, with optional `load_data` / `save_results_to_csv` overrides; the worked example is `DROPBenchmark` in `drop.py` (`benchmarks/README.md:15-30`).

## Math answer scoring (`amc.py`, `math.py`)
Both define `extract_model_answer(text)` that returns the last `\boxed{...}` match or else the last sentence (`benchmarks/amc.py:20-29`, `benchmarks/math.py:20-29`):

```python
pattern = r"\\boxed{((?:[^{}]|{[^{}]*})*)}"
boxed_matches = re.findall(pattern, text, re.DOTALL)
```

`AMCBenchmark.calculate_score(expected_output, prediction)` treats `expected_output` as the literal answer, while `MATHBenchmark.calculate_score` unboxes both sides before `math_equal` (`benchmarks/amc.py:31-38`, `benchmarks/math.py:31-36`). `AMCBenchmark.math_equal` layers string equality, `is_digit`+`parse_digits` with `isclose(..., abs_tol=1e-3)`, operator-spacing / `\frac{\pi}` / `+`-term sorting normalizations, then `symbolic_equal` fallback (`benchmarks/amc.py:40-96`); `MATHBenchmark.math_equal` uses only string, numeric, and symbolic stages (`benchmarks/math.py:40-43`). `AMCBenchmark.parse_digits` handles `\frac{a}{b}`, comma stripping via `regex.sub(",", "", num)`, and trailing `%`/`\%` (`benchmarks/amc.py:141-171`); `MATHBenchmark.parse_digits` handles only comma stripping and `%` (`benchmarks/math.py:62-75`).

Problem routing differs only by keys: AMC uses `problem["question"]` / `problem["answer"]` and `get_function_code(extract_model_answer)` in mismatch logs (`benchmarks/amc.py:194-211`); MATH uses `problem["problem"]` / `problem["solution"]` (`benchmarks/math.py:113-130`).

## Numeric extraction (`gsm8k.py`)
`GSM8KBenchmark.extract_number(text)` takes the last regex number match and `float()`s it after comma removal, and `calculate_score(expected_output, prediction)` returns `1.0` only when `abs(expected - predicted) <= 1e-6` (`benchmarks/gsm8k.py:18-29`):

```python
matches = re.findall(r"[-+]?\d+(?:,\d{3})*(?:\.\d+)?|\d+\.\d+", str(text))
```

`evaluate_problem` reads `problem["question"]` and `self.extract_number(problem["answer"])`, then logs mismatches with `log_mismatch(input_text, expected_output, output, extracted_output)` (`benchmarks/gsm8k.py:38-47`).

## Exact-match classification (`bbh.py`, `gpqa.py`, `wsc.py`, `liar.py`)
All four normalize with the same option-marker regex and `lower().strip()`, then score `1.0` on equality (`benchmarks/bbh.py:12-23`, `benchmarks/gpqa.py:12-23`, `benchmarks/wsc.py:12-23`):

```python
s = re.sub(r'[\(\[\{]([A-Za-z])[\)\]\}]|([A-Za-z])[\.:\)]', r'\1\2', s)
```

Input keys differ: BBH uses `problem["input"]` / `problem["target"]` (`benchmarks/bbh.py:34-36`), GPQA uses `problem["question"]` / `problem["answer"]` (`benchmarks/gpqa.py:34-36`), WSC uses `problem["input"]` / `problem["output"]` (`benchmarks/wsc.py:34-36`), and liar uses `problem["text"]` / `problem["label"]` (`benchmarks/liar.py:40-42`). The liar class is spelled `LairBenchmark` in code (`benchmarks/liar.py:9`) and maps normalized `"yes" -> 0`, `"no" -> 1` before comparing against the raw `ground_truth` label (`benchmarks/liar.py:12-29`).

## Span-F1 reading comprehension (`drop.py`, `hotpotqa.py`)
Both normalize with `lower` + punctuation removal + article (`a|an|the`) removal + whitespace fix, then compute `Counter`-overlap precision/recall/F1 (`benchmarks/drop.py:16-35`, `benchmarks/drop.py:36-48`, `benchmarks/hotpotqa.py:16-42`):

```python
common = Counter(prediction_tokens) & Counter(ground_truth_tokens)
f1 = (2 * precision * recall) / (precision + recall)
```

DROP splits `problem["ref_text"]` on `"|"` and the model output on `"|"`, takes `max(f1_scores)`, and logs when `uni_score < 0.3` using `problem["context"]` as input (`benchmarks/drop.py:55-70`). HotpotQA builds `inputs = f"Context: {context_str}\n\nQuestion: {input_text}\n\nAnswer:"` from `problem["context"]` list pairs and returns a 6-tuple including `context_str` (`benchmarks/hotpotqa.py:48-62`).

## Executed code tests (`humaneval.py`, `mbpp.py`)
Both sanitize via `sanitize(code=solution, entrypoint=entry_point)`, `exec` solution plus test, fetch `check` from `global_dict`, and run it with a 15s `run_with_timeout`; success is `(self.PASS, ...)` and score `1.0 if ret[0] == self.PASS else 0.0` (`benchmarks/humaneval.py:20-60`, `benchmarks/humaneval.py:110-130`, `benchmarks/mbpp.py:21-62`, `benchmarks/mbpp.py:92-110`). HumanEval adds `decode_cyclic` / `decode_shift` / `find_zero` preamble injection, a `decode_cyclic`-style `global_dict` with `math/hashlib/re/List/Dict/Tuple/Optional/Any`, and an `asyncio.wait_for(..., timeout=60)` generation wrapper taking `(graph, prompt, entry_point)` (`benchmarks/humaneval.py:45-108`). MBPP's `run_with_timeout(func, timeout)` takes no `args` and its stub `calculate_score` returns `(0.0, prediction)` since scoring lives in `evaluate_problem` (`benchmarks/mbpp.py:21-33`, `benchmarks/mbpp.py:118-122`).

## Live code generation (`livecodebench.py`)
`LiveCodeBench.__init__(name, file_path, log_path, timeout: int = 6)` adds `self.timeout` and `self.num_process_evaluate = min(16, os.cpu_count() or 4)` (`benchmarks/livecodebench.py:91-94`). `parse_code(prediction)` strips fences via `prediction.split("```python")[-1].split("```")[0]` (`benchmarks/livecodebench.py:122-124`). Overridden `load_data` decodes `private_test_cases` (plain JSON or `base64 -> zlib -> pickle -> json`) into `{"question", "input_output", "question_id", "canonical_solution", "metadata"}` records (`benchmarks/livecodebench.py:126-174`). `_generate_output(agent, prompt, entry_point, question_id="")` awaits `asyncio.wait_for(agent(prompt, entry_point, question_id), timeout=120)` with tenacity `stop_after_attempt(3)` / `wait_fixed(2)` (`benchmarks/livecodebench.py:175-180`). `evaluate_problem(problem, agent, save_path=None)` runs `evaluate_generations_by_problem` in a `ProcessPoolExecutor`, scores `1.0` only if `all(r == 1 ...)`, and returns `(question, prediction, json.dumps(expected_output), score, evaluation_details, cost)` (`benchmarks/livecodebench.py:180-221`). The chunk truncates this file after `run_baseline_with_load_data` begins (1101 further characters cut), so resume-from-`past_data_path` logic past that point is not covered here.

## Sampling and standalone logging (`utils.py`)
`generate_random_indices(n, n_samples, test=False)` seeds `np.random.seed(42)`, shuffles `np.arange(n)`, and returns the head (`test=False`) or tail (`test=True`) slice (`benchmarks/utils.py:17-24`); `split_data_set(file_path, samples, test=False)` loads a JSONL file and selects by those indices (`benchmarks/utils.py:34-41`). Module-level `log_mismatch(problem, expected_output, prediction, predicted_number, path)` appends the same four keys to `<path>/log.json` via `read_json_file`/`write_json_file` (`benchmarks/utils.py:45-67`).

## Result-column table
| Benchmark class | `get_result_columns()` return |
|---|---|
| `AMCBenchmark` | `["question", "prediction", "expected_output", "score", "cost"]` (`benchmarks/amc.py:211-212`) |
| `BBHBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/bbh.py:49-50`) |
| `DROPBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/drop.py:82-83`) |
| `GPQABenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/gpqa.py:49-50`) |
| `GSM8KBenchmark` | `["question", "prediction", "expected_output", "score", "cost"]` (`benchmarks/gsm8k.py:56-57`) |
| `HotpotQABenchmark` | `["question", "context", "prediction", "expected_output", "score", "cost"]` (`benchmarks/hotpotqa.py:70-71`) |
| `HumanEvalBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/humaneval.py:150-151`) |
| `LairBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/liar.py:55-56`) |
| `LiveCodeBench` | `["question", "prediction", "expected_output", "score", "evaluation_details", "cost"]` (`benchmarks/livecodebench.py:285-286`) |
| `MATHBenchmark` | `["question", "prediction", "expected_output", "score", "cost"]` (`benchmarks/math.py:136-137`) |
| `MBPPBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/mbpp.py:122-123`) |
| `WSCBenchmark` | `["inputs", "prediction", "expected_output", "score", "cost"]` (`benchmarks/wsc.py:49-50`) |

**Covers:** `benchmarks/README.md`, `benchmarks/benchmark.py`, `benchmarks/amc.py`, `benchmarks/math.py`, `benchmarks/gsm8k.py`, `benchmarks/bbh.py`, `benchmarks/gpqa.py`, `benchmarks/wsc.py`, `benchmarks/liar.py`, `benchmarks/drop.py`, `benchmarks/hotpotqa.py`, `benchmarks/humaneval.py`, `benchmarks/mbpp.py`, `benchmarks/livecodebench.py` (truncated in chunk: tail of `run_baseline_with_load_data` cut, 1101 characters missing), `benchmarks/utils.py`
