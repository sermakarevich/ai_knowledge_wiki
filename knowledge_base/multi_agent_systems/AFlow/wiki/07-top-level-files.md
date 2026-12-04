[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** The repository root provides the optimization entrypoint (`run.py`), the baseline-comparison entrypoint (`run_baseline.py`), the pinned Python dependencies (`requirements.txt`), and the ignore rules (`.gitignore`) that together launch, evaluate, reproduce, and keep generated artifacts out of version control.
## Key points
- `run.py` declares `ExperimentConfig(dataset, question_type, operators)` and an `EXPERIMENT_CONFIGS` map covering `DROP`, `HotpotQA`, `MATH`, `GSM8K`, `MBPP`, `HumanEval`, and `LiveCodeBench` with per-dataset `question_type` and `operators` lists (run.py:13-56).
- `run.py:parse_args()` exposes the CLI surface `--dataset` (required, choices from `EXPERIMENT_CONFIGS`), `--sample` (default `4`), `--optimized_path` (default `"workspace"`), `--initial_round` (default `1`), `--max_rounds` (default `20`), `--check_convergence` (default `True`), `--validation_rounds` (default `1`), `--if_force_download` (default `False`), `--opt_model_name` (default `"claude-3-5-sonnet-20241022"`), and `--exec_model_name` (default `"gpt-4o-mini"`) (run.py:59-97).
- `run.py`'s `__main__` block resolves both model configs via `LLMsConfig.default().get(...)`, raises `ValueError` when the named optimization or execution model is missing, calls `download(["datasets"], force_download=args.if_force_download)`, constructs `Optimizer(...)`, and calls `optimizer.optimize("Graph")` (with a commented-out `"Test"` mode) (run.py:100-140).
- `run_baseline.py` defines two `Workflow` subclasses: `PoWorkflow(test_prompt, name, llm_config, dataset)` which concatenates `self.prompt + problem` and returns `solution['answer']` plus total cost, and `ModelWorkflow(name, llm_config, dataset)` which calls `CustomCodeGenerate(problem, entry_point, instruction="")` and returns `solution['response']` plus total cost (run_baseline.py:24-57).
- `run_baseline.py:main()` pins evaluation to `LLMsConfig.default().get("o3-mini")`, instantiates `workspace.MBPP.workflows.round_8.graph.Workflow` and `workspace.LiveCodeBench.workflows.round_2.graph.Workflow` plus a `ModelWorkflow`, wires `MBPPBenchmark` (`data/datasets/mbpp_test.jsonl`) and `LiveCodeBench` (`data/datasets/livecodebench_raw_validate.jsonl`, `experiments/lcb`) harnesses, and runs `test_livecodebench.run_baseline(livecodebench_test_workflow)` under `asyncio.run(main())` (run_baseline.py:60-91).
- `requirements.txt` pins 32 dependencies including `openai==1.82.0`, `pydantic==2.11.5`, `httpx==0.28.1`, `tenacity==9.1.2`, `tree-sitter==0.23.2`, `sympy==1.14.0`, `numpy==2.0.2`, and `pandas==2.2.3` (requirements.txt:1-32).
- `.gitignore` excludes local/generated paths — `.DS_Store`, `config/config2.yaml`, `logs`, `data/datasets`, `optimized`, `*/__pycache__`, `*.pyc`, `/workspace`, and `*.json` — so datasets, workspace outputs, caches, and result JSON stay untracked (`.gitignore:1-9`).
---
## run.py — Entrance of AFlow
Header comment identifies the file as `Entrance of AFlow` (run.py:1-4):

```python
# -*- coding: utf-8 -*-
# @Date    : 8/23/2024 20:00 PM
# @Author  : didi
# @Desc    : Entrance of AFlow.
```

Imports wire the three collaborators (run.py:6-11):

```python
import argparse
from typing import Dict, List

from data.download_data import download
from scripts.optimizer import Optimizer
from scripts.async_llm import LLMsConfig
```

Dataset-to-workflow-search configuration (run.py:13-56):

```python
class ExperimentConfig:
    def __init__(self, dataset: str, question_type: str, operators: List[str]):
        self.dataset = dataset
        self.question_type = question_type
        self.operators = operators
```

| `dataset` key (run.py:20-56) | `question_type` | `operators` |
|---|---|---|
| `DROP` | `qa` | `Custom`, `AnswerGenerate`, `ScEnsemble` |
| `HotpotQA` | `qa` | `Custom`, `AnswerGenerate`, `ScEnsemble` |
| `MATH` | `math` | `Custom`, `ScEnsemble`, `Programmer` |
| `GSM8K` | `math` | `Custom`, `ScEnsemble`, `Programmer` |
| `MBPP` | `code` | `Custom`, `CustomCodeGenerate`, `ScEnsemble`, `Test` |
| `HumanEval` | `code` | `Custom`, `CustomCodeGenerate`, `ScEnsemble`, `Test` |
| `LiveCodeBench` | `code` | `Custom`, `CustomCodeGenerate`, `ScEnsemble`, `Test` |

CLI flags defined in `parse_args()` (run.py:59-97):

| Flag | Type / choices | Default |
|---|---|---|
| `--dataset` | `choices=list(EXPERIMENT_CONFIGS.keys())`, `required=True` | — |
| `--sample` | `int` | `4` |
| `--optimized_path` | `str` | `"workspace"` |
| `--initial_round` | `int` | `1` |
| `--max_rounds` | `int` | `20` |
| `--check_convergence` | `bool` | `True` |
| `--validation_rounds` | `int` | `1` |
| `--if_force_download` | `lambda x: x.lower() == "true"` | `False` |
| `--opt_model_name` | `str` | `"claude-3-5-sonnet-20241022"` |
| `--exec_model_name` | `str` | `"gpt-4o-mini"` |

Main flow validates model configs, downloads data, and starts graph optimization (run.py:100-140):

```python
config = EXPERIMENT_CONFIGS[args.dataset]

models_config = LLMsConfig.default()
opt_llm_config = models_config.get(args.opt_model_name)
if opt_llm_config is None:
    raise ValueError(
        f"The optimization model '{args.opt_model_name}' was not found in the 'models' section of the configuration file. "
        "Please add it to the configuration file or specify a valid model using the --opt_model_name flag. "
    )

exec_llm_config = models_config.get(args.exec_model_name)
if exec_llm_config is None:
    raise ValueError(
        f"The execution model '{args.exec_model_name}' was not found in the 'models' section of the configuration file. "
        "Please add it to the configuration file or specify a valid model using the --exec_model_name flag. "
    )

download(["datasets"], force_download=args.if_force_download) # remove download initial_rounds in new version.

optimizer = Optimizer(
    dataset=config.dataset,
    question_type=config.question_type,
    opt_llm_config=opt_llm_config,
    exec_llm_config=exec_llm_config,
    check_convergence=args.check_convergence,
    operators=config.operators,
    optimized_path=args.optimized_path,
    sample=args.sample,
    initial_round=args.initial_round,
    max_rounds=args.max_rounds,
    validation_rounds=args.validation_rounds,
)

# Optimize workflow via setting the optimizer's mode to 'Graph'
optimizer.optimize("Graph")

# Test workflow via setting the optimizer's mode to 'Test'
# optimizer.optimize("Test")
```

## run_baseline.py — Baseline runner
Header comment identifies the file as `Run baseline to test prompts` (run_baseline.py:1-4):

```python
# -*- coding: utf-8 -*-
# @Date    : 4/1/2025 21:01 PM
# @Author  : didi
# @Desc    : Run baseline to test prompts 
```

Imports pull the operators, workflow base, model factory, three benchmark harnesses, logger, evaluator type, and two frozen workspace workflows plus one workspace operator template (run_baseline.py:6-22):

```python
import asyncio
from typing import Literal
from scripts.operators import AnswerGenerate, CustomCodeGenerate
from scripts.workflow import Workflow
from scripts.async_llm import LLMsConfig
from benchmarks.hotpotqa import HotpotQABenchmark
from benchmarks.mbpp import MBPPBenchmark
from benchmarks.livecodebench import LiveCodeBench
from scripts.logs import logger
from scripts.async_llm import create_llm_instance

# Import the new Workflow from MBPP workspace
import workspace.MBPP.workflows.round_8.graph as mbpp_workflow
import workspace.LiveCodeBench.workflows.round_2.graph as livecodebench_workflow
import workspace.MBPP.workflows.template.operator as mbpp_operator

from scripts.evaluator import DatasetType
```

Prompt-only workflow for QA-style probing (run_baseline.py:24-41):

```python
class PoWorkflow(Workflow):
    def __init__(
        self,
        test_prompt: str,
        name: str,
        llm_config,
        dataset: DatasetType,
    ) -> None:
        self.prompt = test_prompt
        self.name = name
        self.dataset = dataset
        self.llm = create_llm_instance(llm_config)
        self.response = AnswerGenerate(self.llm)

    async def __call__(self, problem: str):
        full_input = self.prompt + problem
        solution = await self.response(input=full_input)
        return solution['answer'], self.llm.get_usage_summary()["total_cost"]
```

Single-model code workflow (run_baseline.py:43-57):

```python
class ModelWorkflow(Workflow):
    def __init__(
        self,
        name: str,
        llm_config,
        dataset: DatasetType,
    ) -> None:
        self.name = name
        self.dataset = dataset
        self.llm = create_llm_instance(llm_config)
        self.custom_code_generate = CustomCodeGenerate(self.llm)

    async def __call__(self, problem: str, entry_point: str, question_id: str = ""):
        solution = await self.custom_code_generate(problem=problem, entry_point=entry_point, instruction="") # But When you want to get standard code ,you should use customcodegenerator.
        return solution['response'], self.llm.get_usage_summary()["total_cost"]
```

Async driver hard-codes the `o3-mini` config, builds MBPP round-8 and LiveCodeBench round-2 workspace workflows plus a `ModelWorkflow`, points at `data/datasets/mbpp_test.jsonl` and `data/datasets/livecodebench_raw_validate.jsonl` (`experiments/lcb`), and executes the LiveCodeBench baseline (run_baseline.py:60-91):

```python
async def main():
    mini_llm_config = LLMsConfig.default().get("o3-mini")
    
    # Use the new MBPP Workflow instead of PoWorkflow
    mbpp_test_workflow = mbpp_workflow.Workflow(
        name="mbpp_test", 
        llm_config=mini_llm_config, 
        dataset="MBPP"
    )
    livecodebench_test_workflow = livecodebench_workflow.Workflow(
        name="livecodebench_test", 
        llm_config=mini_llm_config, 
        dataset="LiveCodeBench"
    )
    model_test_workflow = ModelWorkflow(name="mbpp_model_test", llm_config=mini_llm_config, dataset="MBPP")
    
    # file path refer to the dataset you want to use.
    # log_path refer to the folder of output csv.
    # test_hotpotqa_benchmark = HotpotQABenchmark(name="HotpotQA", file_path="data/hotpotqa_validate.jsonl", log_path="")
    test_mbpp_benchmark = MBPPBenchmark(name="MBPP", file_path="data/datasets/mbpp_test.jsonl", log_path="")
    test_livecodebench = LiveCodeBench(name="LiveCodeBench", file_path="data/datasets/livecodebench_raw_validate.jsonl", log_path="experiments/lcb")
    # test_livecodebench = LiveCodeBench(name="LiveCodeBench", file_path="data/datasets/livecodebench_validate.jsonl", log_path="")
    
    # results = await test_mbpp_benchmark.run_baseline(mbpp_test_workflow)
    # results = await test_mbpp_benchmark.run_baseline(model_test_workflow)
    # results = await test_livecodebench.run_baseline(model_test_workflow)
    results = await test_livecodebench.run_baseline(livecodebench_test_workflow)

    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

Trailing score notes record `MBPP o3-mini-raw 0.78886 0.78299` and `MBPP o3-mini-aflow 0.93548 0.94135` with empty `LiveCodeBench o3-mini-raw` / `o3-mini-aflow` placeholders (run_baseline.py:94-100).

## requirements.txt — Pinned dependencies
All 32 pins verbatim (requirements.txt:1-32):

```
aiofiles==24.1.0
annotated-types==0.7.0
anyio==4.9.0
certifi==2025.4.26
distro==1.9.0
exceptiongroup==1.3.0
h11==0.16.0
httpcore==1.0.9
httpx==0.28.1
idna==3.10
jiter==0.10.0
mpmath==1.3.0
numpy==2.0.2
openai==1.82.0
pandas==2.2.3
pyaml==25.1.0
pydantic==2.11.5
pydantic_core==2.33.2
python-dateutil==2.9.0.post0
pytz==2025.2
PyYAML==6.0.2
regex==2024.11.6
six==1.17.0
sniffio==1.3.1
sympy==1.14.0
tenacity==9.1.2
tqdm==4.67.1
tree-sitter==0.23.2
typing-inspection==0.4.1
typing_extensions==4.13.2
tzdata==2025.2
```

## .gitignore — Excluded artifacts
All entries verbatim (`.gitignore:1-9`):

```
.DS_Store
config/config2.yaml
logs
data/datasets
optimized
*/__pycache__
*.pyc
/workspace
*.json
```

**Covers:** `run.py`, `run_baseline.py`, `requirements.txt`, `.gitignore`
