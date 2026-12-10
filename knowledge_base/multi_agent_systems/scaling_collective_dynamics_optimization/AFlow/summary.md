# Technical Analysis: FoundationAgents/AFlow

**Repository:** https://github.com/FoundationAgents/AFlow
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: agentic LLM workflows (multi-step prompt chains, tool use, review/revise loops, ensembles) are normally hand-designed per dataset. Manual design does not transfer across QA, math, and code tasks and gives no systematic way to compare structural alternatives.

How the repo addresses it: AFlow replaces manual design with search over a code-represented workflow space. Candidate workflows are Python `Workflow` classes. An LLM-driven Monte Carlo Tree Search variant iteratively selects a parent round, proposes a single structural modification, executes the new graph against a benchmark harness, and records score/cost to bias future selection (`scripts/optimizer.py:1411-1458`, `scripts/optimizer.py:1460-1538`, `scripts/optimizer_utils/data_utils.py:1755-1938`). Supporting roles are fixed: `Operator` encapsulates reusable LLM steps, `Evaluator` routes datasets to benchmark harnesses, and `Benchmark` subclasses score outputs (`scripts/operators.py:1056-1096`, `scripts/evaluator.py:311-359`, `benchmarks/benchmark.py:75-84`).

Primary user: an agent researcher or workflow engineer who wants to automatically discover and freeze a per-dataset workflow (`workspace/{dataset}/workflows/round_N/graph.py`) and then run inference with it, rather than writing prompts by hand.

## 2. High-Level Architecture

```
run.py (ExperimentConfig + parse_args)
  │ ▼
Optimizer (opt_llm + exec_llm via AsyncLLM)
  │ ▼
Workflow graph.py ──► Operators (Custom / AnswerGenerate / ScEnsemble /
  │                   CustomCodeGenerate / Programmer / Test)
  │ ▼
Evaluator.graph_evaluate ──► BaseBenchmark subclass
  │ ▼
data/datasets/*.jsonl ──► scored CSV + log.json + results.json
  │ ▼
GraphUtils / DataUtils / ExperienceUtils / ConvergenceUtils ──► next round
```

Data-flow narrative:

1. `run.py:59-97` parses `--dataset/--sample/--max_rounds/--opt_model_name/--exec_model_name` and resolves both LLM configs via `LLMsConfig.default().get(...)` (`run.py:100-140`, `scripts/async_llm.py:29-96`).
2. `download(["datasets"])` provisions `data/datasets/` from Google Drive archives unless already present (`data/download_data.py:82-137`, `run.py:100-140`).
3. `Optimizer.optimize(mode="Graph")` loops up to `max_rounds`, each iteration sampling a parent round with mixed uniform/softmax weighting, prompting the optimizer LLM for one modification, and writing a new `round_N/graph.py + prompt.py` (`scripts/optimizer.py:1411-1458`, `scripts/optimizer_utils/data_utils.py:1755-1938`, `scripts/optimizer_utils/graph_utils.py:2132-2206`).
4. The candidate graph executes via `Evaluator.graph_evaluate` → `benchmark.run_evaluation` with `asyncio.Semaphore`-bounded concurrency (`max_concurrent_tasks=50`), per-problem `(input, output, expected, score, cost)` tuples, and `avg_score`-stamped CSV output (`scripts/evaluator.py:331-359`, `benchmarks/benchmark.py:87-115`, `benchmarks/benchmark.py:36-46`).
5. `EvaluationUtils` averages repeated validation runs, `ExperienceUtils` aggregates success/failure memory by parent node, and `ConvergenceUtils.check_convergence(top_k=3)` halts after five consecutive non-improving top-k means when `--check_convergence` is set (`scripts/optimizer_utils/evaluation_utils.py:1947-2006`, `scripts/optimizer_utils/experience_utils.py:2023-2106`, `scripts/optimizer_utils/convergence_utils.py:1615-1722`).
6. Inference bypasses search: `aflow_inference` loads the best round via `DataUtils.get_top_rounds` and dynamically imports `{optimized_path}/{dataset}/workflows/round_{round}/graph.py` (`scripts/interface.py:627-697`).

Persistent state lives on disk, not in memory: `workspace/{dataset}/workflows/round_N/graph.py`, `prompt.py`, `experience.json`, `results.json`, `processed_experience.json`; evaluation CSVs (`<avg_score>_<timestamp>.csv`) and `log.json` mismatch logs under each benchmark `log_path`; input corpora under `data/datasets/` (`data/download_data.py:68-106`); runtime logs under `logs/` (excluded from git by `.gitignore:1-9`).

## 3. The Code-Represented Workflow Graph

Representation: a workflow is a Python source file defining `class Workflow` with `__init__(name, llm_config, dataset)` and an async `__call__(problem[, entry_point]) -> (response, total_cost)`. The optimizer mutates this source directly; `GraphOptimize` carries the triple `(modification, graph, prompt)` as strings (`scripts/optimizer.py:1366-1369`). Round-1 seeds are minimal: QA/math variants are a single `self.custom(input=problem, instruction="")` passthrough; code variants call `custom_code_generate(problem, entry_point, instruction="")` (`workspace/DROP/workflows/round_1/graph.py:20-25`, `workspace/HumanEval/workflows/round_1/graph.py:12-30`).

Named kinds/types:

- `Workflow` base — `__init__(name, llm_config, dataset)`, `__call__(problem)` raises `NotImplementedError` (`scripts/workflow.py:3185-3200`).
- `Operator` base — `__init__(llm, name)`, `_fill_node(op_class, prompt, mode)`, `_create_formatter` mapping `xml_fill/code_fill/single_fill` (`scripts/operators.py:1056-1096`).
- Concrete operators — `Custom` (`scripts/operators.py:1099-1106`), `AnswerGenerate` (`scripts/operators.py:1109-1116`), `CustomCodeGenerate` (`scripts/operators.py:1119-1126`), `ScEnsemble` (`scripts/operators.py:1129-1153`), `Programmer` with one-worker `ProcessPoolExecutor` and 3-attempt retry (`scripts/operators.py:1156-1195`), `Test` reflection loop (`workspace/HumanEval/workflows/template/operator.py:108-144`).
- Output schemas — `GenerateOp`, `CodeGenerateOp`, `AnswerGenerateOp`, `ScEnsembleOp`, `MdEnsembleOp`, `ReviewOp`, `ReviseOp`, `ReflectionTestOp`, `FormatOp` (`scripts/operator_an.py:960-1005`).
- Formatters — `BaseFormatter.prepare_prompt/validate_response` (`scripts/formatter.py:378-397`), `XmlFormatter` (`scripts/formatter.py:399-434`), `CodeFormatter.create(function_name)` (`scripts/formatter.py:478-593`), `TextFormatter` (`scripts/formatter.py:595-604`).
- Search record — `GraphOptimize(modification, graph, prompt)` (`scripts/optimizer.py:1366-1369`).
- Benchmark interface — `BaseBenchmark.evaluate_problem/calculate_score/get_result_columns` (`benchmarks/benchmark.py:75-84`); 12 subclasses (`AMCBenchmark`, `MATHBenchmark`, `GSM8KBenchmark`, `BBHBenchmark`, `GPQABenchmark`, `WSCBenchmark`, `LairBenchmark`, `DROPBenchmark`, `HotpotQABenchmark`, `HumanEvalBenchmark`, `MBPPBenchmark`, `LiveCodeBench`) with per-class result columns (`benchmarks/amc.py:211-212`, `benchmarks/livecodebench.py:285-286`, `benchmarks/hotpotqa.py:70-71`).

Key queries (retrieval, not mutation):

```python
def load_best_round(dataset, optimized_path="metagpt/ext/aflow/scripts/optimized"):
    ...
    top_rounds = DataUtils(f"{optimized_path}/{dataset}").get_top_rounds(sample=2, mode="Graph")
```

(`scripts/interface.py:627-636`). Related: `DataUtils.get_top_rounds(sample, path, mode)` averages per-round scores with pandas, sorts descending, pins round 1 first (`scripts/optimizer_utils/data_utils.py:1755-1938`); `DataUtils.select_round(items)` applies `lambda_ * uniform + (1-lambda_) * softmax(alpha * (scores - max))` with defaults `ALPHA=0.2, LAMBDA=0.3` (`scripts/optimizer_utils/data_utils.py:1755-1938`); `aflow_inference(dataset, question, entry_point, round, llm_name, optimized_path)` resolves the round then imports `graph.py` via `importlib.util.spec_from_file_location` (`scripts/interface.py:648-697`).

## 4. LLM / External Service Integration

Providers: any OpenAI-compatible chat-completions endpoint behind `AsyncOpenAI`. `config/config2.example.yaml:1-11` declares a `models:` map with per-model `api_type: "openai"` (comment lists `azure / ollama / groq etc.`), `base_url`, `api_key`, `temperature: 0`. Runtime resolution is `LLMsConfig.default()` scanning `config/config2.yaml`, `config2.yaml`, `./config/config2.yaml` and raising `FileNotFoundError` when absent, then `get(llm_name)` mapping stored `api_key` to `key` and the dict key to `model` (`scripts/async_llm.py:39-88`). `LLMConfig.__init__` defaults are `model="gpt-4o-mini"`, `temperature=1`, `base_url="https://oneapi.deepwisdom.ai/v1"`, `top_p=1` (`scripts/async_llm.py:21-28`).

Required vs optional calls: two LLM roles are required for search — optimizer LLM (`--opt_model_name`, default `claude-3-5-sonnet-20241022`) proposes graph edits via `optimize_llm.call_with_format(prompt, XmlFormatter.from_model(GraphOptimize))`; executor LLM (`--exec_model_name`, default `gpt-4o-mini`) runs candidate workflows via `Operator._fill_node` (`run.py:59-97`, `scripts/optimizer.py:1460-1538`, `scripts/operators.py:1056-1096`). `run_baseline.py:60-91` additionally pins `o3-mini`. `ModelPricing.PRICES` covers `gpt-4o`, `gpt-4o-mini`, `gpt-4o-mini-2024-07-18`, `claude-3-5-sonnet`, `o3`, `o3-mini`; unknown models price at `0` (`scripts/async_llm.py:98-123`). Dataset archives are the only non-LLM external fetch: two Google Drive `uc?export=download` URLs for `aflow_data.tar.gz` and `result.tar.gz` (`data/download_data.py:68-106`).

Env vars and secrets:

| Variable | Required | Source |
|---|---|---|
| (none — no `os.environ` reads in covered code) | No | — |
| `api_key` per model entry | Yes, per used model | `config/config2.yaml` (git-ignored per `.gitignore:1-9`), template `config/config2.example.yaml:5` |
| `base_url` per model entry | Yes | `config/config2.yaml`, template `config/config2.example.yaml:4` |
| `api_type` per model entry | Yes | `config/config2.yaml`, template `config/config2.example.yaml:3` |

`TokenUsageTracker` accounts every `AsyncLLM.__call__` via `response.usage.prompt_tokens/completion_tokens` into `total_input_tokens/total_output_tokens/total_cost/usage_history` (`scripts/async_llm.py:125-227`).

## 5. The Graph Optimization Loop

1. `run.py:59-97` — `parse_args()` defines `--dataset` (required, choices `DROP/HotpotQA/MATH/GSM8K/MBPP/HumanEval/LiveCodeBench`), `--sample` (default `4`), `--optimized_path` (`workspace`), `--initial_round` (`1`), `--max_rounds` (`20`), `--check_convergence` (`True`), `--validation_rounds` (`1`), `--if_force_download` (`False`), `--opt_model_name`, `--exec_model_name`.
2. `run.py:100-140` — `__main__` resolves `LLMsConfig.default().get(opt/exec)`, raises `ValueError` on missing model, calls `download(["datasets"])`, constructs `Optimizer(...)`, calls `optimizer.optimize("Graph")`.
3. `data/download_data.py:82-137` — `download(required_datasets, force_download)` iterates the `datasets_to_download` registry and delegates to `process_dataset`; `data/download_data.py:37-67` — `process_dataset(url, filename, extract_path, force)` skips when `extract_path` exists, else downloads via `download_file` (`data/download_data.py:17-29`) and extracts via `extract_tar_gz` (`data/download_data.py:31-35`).
4. `scripts/optimizer.py:1372-1409` — `Optimizer.__init__(dataset, question_type, opt_llm_config, exec_llm_config, operators, sample, check_convergence, optimized_path, initial_round, max_rounds, validation_rounds)` builds `optimize_llm`, sets `root_path`, wires `GraphUtils/DataUtils/ExperienceUtils/EvaluationUtils/ConvergenceUtils`.
5. `scripts/optimizer.py:1411-1458` — `optimize(mode)` loops `max_rounds` with a fresh event loop and one retry; `test()` (`scripts/optimizer.py:1578-1596`) is the `mode == "Test"` single-round path.
6. `scripts/optimizer.py:1460-1538` — `_optimize_graph()` evaluates round 1 as-is, else samples a parent (`get_top_rounds` + `select_round`), reads its `graph.py/prompt.py`, assembles the optimize prompt (`WORKFLOW_OPTIMIZE_PROMPT` + `WORKFLOW_INPUT`, `scripts/prompts/optimize_prompt.py:2242-2301`), calls the optimizer LLM with regex fallback `_extract_fields_from_response` (`scripts/optimizer.py:1540-1576`), rejects repeats via `check_modification`, writes the round via `GraphUtils.write_graph_files`, records experience.
7. `scripts/optimizer_utils/evaluation_utils.py:1947-2006` — `EvaluationUtils.evaluate_graph(optimizer, directory, validation_n, data, initial)` averages `validation_n` `graph_evaluate` calls; `evaluate_graph_test` is the held-out variant.
8. `scripts/evaluator.py:331-359` — `Evaluator.graph_evaluate(dataset, graph, params, path, is_test)` instantiates the benchmark class for `data/datasets/{dataset}_validate|_test.jsonl` and returns `run_evaluation`; `_configure_graph` injects `params["llm_config"]`; `_get_data_path` selects validate vs test.
9. `benchmarks/benchmark.py:87-115` — `evaluate_all_problems(data, agent, max_concurrent_tasks=50)` fans out with semaphore; `run_evaluation(agent, va_list, ...)` filters to `va_list`; `run_baseline` covers the full file; `benchmarks/benchmark.py:36-73` — `save_results_to_csv` writes `<avg_score>_<timestamp>.csv`, `log_mismatch` appends failures to `log.json`.
10. `scripts/optimizer_utils/convergence_utils.py:1615-1722` — `ConvergenceUtils.check_convergence(top_k=3, z=0, consecutive_rounds=5)` compares successive top-k means within tolerance and returns `(True, convergence_round, final_round)` after five consecutive hits.
11. `scripts/interface.py:627-697` — `load_best_round`, `load_workflow_class(graph_path)`, `aflow_inference(dataset, question, entry_point, round, llm_name, optimized_path)` execute the frozen winner without search.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `run.py` | 140 | CLI entrypoint; `ExperimentConfig`, `EXPERIMENT_CONFIGS`, `parse_args`, model-config validation, download, `optimizer.optimize("Graph")` |
| `scripts/optimizer.py` | ~1596 | `GraphOptimize` schema, `Optimizer.optimize/_optimize_graph/test`, LLM-proposed single-modification loop |
| `scripts/async_llm.py` | ~288 | `LLMConfig/LLMsConfig/AsyncLLM/TokenUsageTracker/ModelPricing`, `create_llm_instance`, cost-tracked chat calls |
| `scripts/operators.py` | ~1334 | Reusable steps `Custom/AnswerGenerate/CustomCodeGenerate/ScEnsemble/Programmer/Test`, sandboxed `run_code` |
| `scripts/evaluator.py` | ~359 | `DatasetType` literal (7 datasets), `Evaluator.graph_evaluate`, graph configuration, validate/test path selection |
| `scripts/formatter.py` | ~604 | `XmlFormatter/CodeFormatter/TextFormatter`, prompt preparation and strict response validation |
| `scripts/interface.py` | ~707 | Best-round loading, dynamic `graph.py` import, `aflow_inference` test-time execution |
| `scripts/workflow.py` | ~3200 | `Workflow` base class (`__init__`/`__call__` contract) |
| `benchmarks/benchmark.py` | ~115 | `BaseBenchmark` ABC, concurrent evaluation, CSV persistence, mismatch logging |
| `benchmarks/livecodebench.py` | ~286+ | Timeout/process-pool code grading, base64-zlib-pickle test loading (tail truncated in source chunk) |
| `benchmarks/humaneval.py`, `benchmarks/mbpp.py` | ~151, ~123 | Sanitize-and-execute code scoring (`PASS`/`FAIL`, 15 s timeout) |
| `scripts/optimizer_utils/data_utils.py` | ~183 | Result aggregation, top-round ranking, softmax parent sampling, log sampling |
| `scripts/optimizer_utils/experience_utils.py` | ~2106 | Success/failure memory, duplicate-modification rejection |
| `scripts/optimizer_utils/convergence_utils.py` | ~1722 | Top-k mean convergence detector and result printer |
| `scripts/optimizer_utils/evaluation_utils.py` | ~2006 | Repeated validation averaging, initial-round and test evaluation |
| `data/download_data.py` | ~138 | Drive-archive registry, idempotent download/extract/cleanup, self-test |
| `run_baseline.py` | ~100 | `PoWorkflow/ModelWorkflow` baselines, hard-coded `o3-mini` MBPP/LiveCodeBench comparison driver |
| `requirements.txt` | 32 | Exact third-party pins (see §7) |
| `config/config2.example.yaml` | 11 | LLM endpoint template (`api_type/base_url/api_key/temperature`) |

## 7. Dependencies

All from `requirements.txt:1-32` (all required; no optional extras declared):

| Package | Version constraint | Purpose |
|---|---|---|
| `openai` | `==1.82.0` | `AsyncOpenAI` chat client behind `AsyncLLM` |
| `httpx` | `==0.28.1` | HTTP transport for OpenAI client |
| `httpcore` / `h11` | `==1.0.9` / `==0.16.0` | HTTP stack under httpx |
| `anyio` / `sniffio` | `==4.9.0` / `==1.3.1` | Async primitives for concurrent evaluation |
| `pydantic` / `pydantic_core` | `==2.11.5` / `==2.33.2` | `BaseModel` schemas (`GraphOptimize`, `*Op`, formatters) |
| `annotated-types` / `typing_extensions` / `typing-inspection` | `==0.7.0` / `==4.13.2` / `==0.4.1` | Pydantic typing support |
| `tenacity` | `==9.1.2` | Retries on generation (`stop_after_attempt(3/5)`, `wait_fixed(1/2)`) and `Programmer` loop |
| `tqdm` | `==4.67.1` | Download and evaluation progress bars |
| `numpy` | `==2.0.2` | Score means/stds in convergence checks, index sampling |
| `pandas` | `==2.2.3` | `DataFrame` result aggregation, `avg_score` CSV export |
| `sympy` / `mpmath` | `==1.14.0` / `==1.3.0` | Symbolic/numeric math-answer equality (`simplify`, `parse_latex`) |
| `regex` | `==2024.11.6` | `\boxed{}`, number, and option-marker extraction |
| `tree-sitter` | `==0.23.2` | Syntax-aware code sanitization (`sanitize`) |
| `pyaml` / `PyYAML` | `==25.1.0` / `==6.0.2` | `config2.yaml` model-config loading |
| `jiter` | `==0.10.0` | Fast JSON parsing under OpenAI/pydantic path |
| `aiofiles` | `==24.1.0` | Async file I/O |
| `certifi` / `idna` | `==2025.4.26` / `==3.10` | TLS/hostname handling for downloads and API calls |
| `distro` / `exceptiongroup` | `==1.9.0` / `==1.3.0` | Platform/async-error support |
| `python-dateutil` / `pytz` / `tzdata` / `six` | `==2.9.0.post0` / `==2025.2` / `==2025.2` / `==1.17.0` | Timestamp handling for result files |

## 8. CLI / Usage Surface

Entry points: `run.py` (search), `run_baseline.py` (frozen-workflow comparison), `data/download_data.py` (self-test download via `__main__` → `test_download`).

Commands:

| Command | Effect |
|---|---|
| `pip install -r requirements.txt` | Installs the 32 pinned dependencies (`01-overview.md:46-53`) |
| `conda create -n <env> python=3.9` | Creates the documented Python 3.9 environment (`01-overview.md:46-53`) |
| `python run.py --dataset MATH` | Runs graph search with defaults (`optimized_path=workspace`, `max_rounds=20`, `sample=4`) |
| `python run.py --dataset MATH --sample n --optimized_path xxx ...` | Runs search with overrides for sample count, output path, rounds, models |
| `python data/download_data.py` | Executes `test_download()` (fresh + skip + force paths with assertions) (`data/download_data.py:98-138`) |

`run.py` flags (`run.py:59-97`):

| Flag | Type | Default | Meaning |
|---|---|---|---|
| `--dataset` | choices `DROP/HotpotQA/MATH/GSM8K/MBPP/HumanEval/LiveCodeBench`, required | — | Selects `EXPERIMENT_CONFIGS` entry (`question_type` + operator set) |
| `--sample` | `int` | `4` | Parent-round resample count |
| `--optimized_path` | `str` | `"workspace"` | Root for `round_N` outputs |
| `--initial_round` | `int` | `1` | Starting round index |
| `--max_rounds` | `int` | `20` | Search budget |
| `--check_convergence` | `bool` | `True` | Enable early stop via `ConvergenceUtils` |
| `--validation_rounds` | `int` | `1` | Repeated validations per candidate |
| `--if_force_download` | `true`-string lambda | `False` | Re-download datasets |
| `--opt_model_name` | `str` | `"claude-3-5-sonnet-20241022"` | Optimizer (proposal) model key |
| `--exec_model_name` | `str` | `"gpt-4o-mini"` | Executor (workflow-run) model key |

Config surface (`config/config2.example.yaml:1-11`):

| Key | Value in template | Meaning |
|---|---|---|
| `models.<model_name>.api_type` | `"openai"` | Backend family (`azure / ollama / groq etc.` also noted) |
| `models.<model_name>.base_url` | `"<your base url>"` | Endpoint URL |
| `models.<model_name>.api_key` | `"<your api key>"` | Credential (real file is git-ignored) |
| `models.<model_name>.temperature` | `0` | Deterministic decoding |

No environment variables are read in the covered code; all credentials and endpoints come from the YAML file.

## 9. Extensibility Points

- New dataset: subclass `BaseBenchmark` in `benchmarks/` implementing `evaluate_problem`, `calculate_score`, `get_result_columns` (optional `load_data`/`save_results_to_csv` overrides), register the name in `scripts/evaluator.py:319-347` and the optimizer config, add an `EXPERIMENT_CONFIGS` entry in `run.py:13-56` (`benchmarks/README.md:1-30`, `01-overview.md:38-44`).
- New reusable step: subclass `Operator` in `scripts/operators.py` (or a workspace `template/operator.py`), declare its Pydantic schema in `operator_an.py`, describe it in `template/operator.json` (`description` + `interface`), and list it in the dataset's `operators` list in `run.py:20-56` (`workspace/DROP/workflows/template/operator.json:1-14`).
- New output contract: add a `BaseModel` in `scripts/operator_an.py:960-1005` or extend `scripts/formatter.py:378-604` with a new `BaseFormatter` subclass (`prepare_prompt` + `validate_response`).
- New search behavior: edit `scripts/optimizer.py:1460-1538` (prompt assembly, parent sampling, modification acceptance) or `scripts/optimizer_utils/` (`data_utils.py` sampling weights, `experience_utils.py` memory format, `convergence_utils.py:1615-1722` stop rule, `evaluation_utils.py:1947-2006` validation count).
- New scoring rule: override `calculate_score` in the relevant `benchmarks/*.py` (e.g. `\boxed{}` + `isclose(abs_tol=1e-3)` + SymPy chain in `benchmarks/amc.py:40-98`, token-F1 in `benchmarks/drop.py:36-48`, sanitize-and-exec in `benchmarks/humaneval.py:20-60`).
- New prompt: edit `scripts/prompts/prompt.py:2312-2395` operator prompts or `scripts/prompts/optimize_prompt.py:2242-2301` search prompts; per-round prompts live in `workspace/{dataset}/workflows/round_N/prompt.py`.

## 10. Limitations and Gotchas

- **Validation/test plumbing ignores `is_test` in one path:** `Evaluator.graph_evaluate` sets `va_list = None` in both branches and `_get_data_path` is the only validate/test switch, so callers expecting a held-out split from the flag alone get full-file evaluation (`scripts/evaluator.py:331-359`).
- **Duplicate YAML keys in the template:** `config/config2.example.yaml:2-7` repeats the `"<model_name>"` key twice, so a literal copy produces one entry silently overwriting the other until renamed.
- **Misspelled benchmark class:** the liar-benchmark class is `LairBenchmark`, not `LiarBenchmark` (`benchmarks/liar.py:9`), and its label mapping (`"yes" -> 0`, `"no" -> 1`) is compared against the raw ground-truth label (`benchmarks/liar.py:12-29`) — easy to miswire when registering or querying by name.
- **Truncated coverage at analysis time:** the wiki notes `benchmarks/livecodebench.py` cut off after `run_baseline_with_load_data` begins (1101 chars) and `scripts/utils/lcb_runner.py` cut mid-`grade_stdio` (6856 chars), so resume-from-past-data and stdio-grading tails are unverified (`02-benchmarks.md:100-101`, `05-scripts.md:56-58`).
- **Hard-coded baselines and paths:** `run_baseline.py:60-91` pins `o3-mini`, `workspace.MBPP.workflows.round_8`, `workspace.LiveCodeBench.workflows.round_2`, and `data/datasets/mbpp_test.jsonl`, with trailing empty `LiveCodeBench o3-mini-raw/aflow` score placeholders (`run_baseline.py:94-100`) — reproduction requires editing source, not flags.
- **Sandbox is string-match based:** `run_code` blocks imports by substring (`import os`, `from sys`, plotting libs) before `exec` plus a 30 s `ProcessPoolExecutor` timeout (`workspace/GSM8K/workflows/template/operator.py:8-75`), which both over-blocks legitimate imports and under-blocks obfuscated access.

## 11. How It Compares to Alternatives

- **DSPy (Stanford):** compiles declarative programs by optimizing prompts and few-shot examples against a metric, keeping program structure fixed. AFlow instead searches the structure itself (operator graph source), at higher execution cost.
- **AutoGen (Microsoft):** provides hand-composed multi-agent conversation patterns (sequential, group chat) with human-in-the-loop support. AFlow provides no conversation runtime; it generates the pattern automatically and freezes it to a file.
- **LangGraph (LangChain):** a developer framework for explicitly authoring stateful agent graphs with persistence and control flow. AFlow sits one level above: it outputs such graphs via search rather than helping a developer write one.
- **ADAS / GPTSwarm:** closest relatives — both frame automated agent design as graph search over code. AFlow differentiates with per-dataset operator palettes (`qa` vs `math` vs `code` in `run.py:20-56`), SymPy/execution-grounded scorers, and file-per-round artifacts that are directly re-runnable.

Positioning: choose AFlow when the goal is offline discovery of a static, high-scoring workflow per benchmark; choose DSPy/LangGraph/AutoGen when the goal is interactive development, serving, or human-supervised multi-agent behavior.

## Appendix: Selected Code Snippets

1. Round-1 QA/math workflow passthrough (`workspace/DROP/workflows/round_1/graph.py:20-25`):

```python
async def __call__(self, problem: str):
    """
    Implementation of the workflow
    """
    solution = await self.custom(input=problem, instruction="")
    return solution['response'], self.llm.get_usage_summary()["total_cost"]
```

2. Benchmark abstract interface (`benchmarks/benchmark.py:75-84`):

```python
@abstractmethod
async def evaluate_problem(self, problem: dict, agent: Callable) -> Tuple[Any, ...]: ...
@abstractmethod
def calculate_score(self, expected_output: Any, prediction: Any) -> Tuple[float, Any]: ...
@abstractmethod
def get_result_columns(self) -> List[str]: ...
```

3. `LLMConfig` defaults (`scripts/async_llm.py:21-28`):

```python
class LLMConfig:
    def __init__(self, config: dict):
        self.model = config.get("model", "gpt-4o-mini")
        self.temperature = config.get("temperature", 1)
        self.key = config.get("key", None)
        self.base_url = config.get("base_url", "https://oneapi.deepwisdom.ai/v1")
        self.top_p = config.get("top_p", 1)
```

4. Dataset registry (`data/download_data.py:68-106`):

```python
datasets_to_download: Dict[str, Dict[str, str]] = {
    "datasets": {
        "url": "https://drive.google.com/uc?export=download&id=1DNoegtZiUhWtvkd2xoIuElmIi4ah7k8e",
        "filename": "aflow_data.tar.gz",
        "extract_path": "data/datasets",
    },
    "results": {
        "url": "https://drive.google.com/uc?export=download&id=1Sr5wjgKf3bN8OC7G6cO3ynzJqD4w6_Dv",
        "filename": "result.tar.gz",
        "extract_path": "data/results",
    },
}
```
