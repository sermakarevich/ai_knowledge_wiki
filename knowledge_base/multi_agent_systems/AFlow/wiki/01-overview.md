> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** AFlow is a framework for automatically generating and optimizing agentic workflows by searching a code-represented workflow space with Monte Carlo tree search instead of manual development (chunks/01-overview.md:15).
## Key points
- AFlow replaces manual workflow development with machine search, using Monte Carlo tree search over a code-represented workflow space to find effective workflows (chunks/01-overview.md:15).
- A Node is the basic unit of LLM invocation with a flexible interface controlling LLM, temperature, format, and prompt in `metagpt_core/action_nodes/action_node.py` (chunks/01-overview.md:27).
- An Operator is a predefined combination of Nodes (Generate, Format, Review, Revise, Ensemble, Test, Programmer) that improves search efficiency, defined in `operator.py` and customizable per dataset (chunks/01-overview.md:28).
- A Workflow is a sequence of LLM-invoking nodes connected by edges, representable as graphs, neural networks, or code, implemented in `workflow.py` (chunks/01-overview.md:29).
- An Optimizer explores and refines workflows with an LLM-driven Monte Carlo Tree Search variant that iteratively selects, expands, evaluates, and updates workflows by performance, detailed in `optimizer.py` (chunks/01-overview.md:30).
- An Evaluator assesses workflow performance on given tasks and feeds back to guide optimization toward more effective workflows, detailed in `evaluator.py` (chunks/01-overview.md:31).
- Experiments cover six datasets — HumanEval, MBPP, GSM8K, MATH, HotpotQA, DROP — with evaluation code provided and data downloadable via `metagpt/ext/aflow/data/download_data.py` (chunks/01-overview.md:40).
- Custom tasks are added by inheriting `BaseBenchmark` in the `benchmark` folder, implementing `evaluate_problem`, `calculate_score`, and `get_result_columns`, then registering the name in `evaluator.py` and `optimizer.py` (chunks/01-overview.md:49).
---
## Framework components
### Node
Basic unit of LLM invocation (chunks/01-overview.md:27). Verbatim definition from source:
> **Node**: Basic unit of LLM invocation. See `metagpt_core/action_nodes/action_node.py` for a flexible interface to control LLM, temperature, format, and prompt.
### Operator
Predefined combinations of Nodes to enhance search efficiency (chunks/01-overview.md:28). Verbatim definition from source:
> **Operator**: Predefined combinations of Nodes to enhance search efficiency. Encapsulates common operations like Generate, Format, Review, Revise, Ensemble, Test, and Programmer. See `operator.py` for details. You can customize your own Operator by referencing the implementations in this code.
### Workflow
A sequence of LLM-invoking nodes connected by edges (chunks/01-overview.md:29). Verbatim definition from source:
> **Workflow**: A sequence of LLM-invoking nodes connected by edges. Can be represented as graphs, neural networks, or code to express various execution structures. See `workflow.py` for our implementation.
### Optimizer
Uses LLMs within a Monte Carlo Tree Search variant to explore and refine workflows (chunks/01-overview.md:30). Verbatim definition from source:
> **Optimizer**: Uses LLMs within a Monte Carlo Tree Search variant to explore and refine workflows. Iteratively selects, expands, evaluates, and updates workflows based on performance. See `optimizer.py` for details.
### Evaluator
Assesses workflow performance on given tasks and provides guiding feedback (chunks/01-overview.md:31). Verbatim definition from source:
> **Evaluator**: Assesses workflow performance on given tasks. Provides feedback to guide the optimization process towards more effective workflows. See `evaluator.py` for details.
## Datasets
Experimental datasets are HumanEval, MBPP, GSM8K, MATH, HotpotQA, and DROP, with evaluation code provided (chunks/01-overview.md:40). Verbatim:
> We conducted experiments on six datasets (HumanEval, MBPP, GSM8K, MATH, HotpotQA, DROP) and provide their evaluation code.
Data download excerpt (chunks/01-overview.md:40):
```python
# download via provided utility
# metagpt/ext/aflow/data/download_data.py
```
Custom datasets inherit `BaseBenchmark` in the `benchmark` folder and implement exactly these three methods (chunks/01-overview.md:49):
```python
evaluate_problem
calculate_score
get_result_columns
```
Registration requires adding the benchmark name in both `evaluator.py` and `optimizer.py` (chunks/01-overview.md:49). Optional validation subset is controlled by setting `va_list` in `evaluator.py` (chunks/01-overview.md:85).
## Quick start and configuration
Setup and run sequence from source (chunks/01-overview.md:55-94):
```bash
# Create and activate a Python 3.9 virtual environment
conda create -n <your_env_name> python=3.9

# Install dependencies
pip install -r requirements.txt
```
```bash
# Using default parameters
python run.py --dataset MATH

# Or with custom parameters
python run.py --dataset MATH --sample n --optimized_path xxx ...
```
Optimization parameters, set via command-line arguments or defaults in `run.py` (chunks/01-overview.md:64-75). Verbatim excerpt:
```python
--dataset              # (Required) Dataset type (HumanEval/MBPP/GSM8K/MATH/HotpotQA/DROP)
--sample 4             # Sample count - number of workflows to be resampled
--optimized_path PATH  # Optimized result save path
--initial_round 1      # Initial round
--max_rounds 20        # Max iteration rounds for AFLOW
--check_convergence    # Whether to enable early stop
--validation_rounds 5  # Validation rounds for AFLOW
--if_force_download    # Force dataset download if set to True
```
| Flag | Meaning |
|---|---|
| `--dataset` | (Required) Dataset type (HumanEval/MBPP/GSM8K/MATH/HotpotQA/DROP) (chunks/01-overview.md:67) |
| `--sample` | Sample count — number of workflows to be resampled, default `4` (chunks/01-overview.md:68) |
| `--optimized_path` | Optimized result save path `PATH` (chunks/01-overview.md:69) |
| `--initial_round` | Initial round, default `1` (chunks/01-overview.md:70) |
| `--max_rounds` | Max iteration rounds for AFLOW, default `20` (chunks/01-overview.md:71) |
| `--check_convergence` | Whether to enable early stop (chunks/01-overview.md:72) |
| `--validation_rounds` | Validation rounds for AFLOW, default `5` (chunks/01-overview.md:73) |
| `--if_force_download` | Force dataset download if set to `True` (chunks/01-overview.md:74) |
Other setup facts: LLM parameters live in `config/config2.yaml` with reference `config/config2.example.yaml` (chunks/01-overview.md:77); operators are set up in `run.py` and in `operator.py`, `optimized_path/template/operator.json` (chunks/01-overview.md:79); first-time dataset/initial-round download uses `download(["datasets"])` in `run.py` (chunks/01-overview.md:81).
## Reproduction and roadmap
Paper reproduction provides raw experiment data — per-iteration workflows, prompts, validation trajectories, plus optimal per-dataset workflows and test data — downloadable with `data/download_data.py`, and reproduction uses different `ExperimentConfig` of `run.py` (chunks/01-overview.md:99-100). Roadmap items are verbatim (chunks/01-overview.md:106-110):
- Support multiple search algorithms
- Support multi model search in workflow
- Support LeaderBoard
- Support more benchmarks
- Support multimodality tasks
No truncated files are noted in the chunk; all claims above come from the chunk without guessing beyond it.
**Covers:** `README` framework purpose and components; `metagpt_core/action_nodes/action_node.py`, `operator.py`, `workflow.py`, `optimizer.py`, `evaluator.py`; `benchmark/` + `BaseBenchmark`; `metagpt/ext/aflow/data/download_data.py`, `data/download_data.py`; `run.py` + `ExperimentConfig`; `config/config2.yaml`, `config/config2.example.yaml`; `requirements.txt`; macro-component directories `benchmarks/`, `config/`, `data/`, `scripts/`, `workspace/`, `top-level-files/` (chunks/01-overview.md:27-31, chunks/01-overview.md:40-49, chunks/01-overview.md:55-100, chunks/01-overview.md:112-119)
