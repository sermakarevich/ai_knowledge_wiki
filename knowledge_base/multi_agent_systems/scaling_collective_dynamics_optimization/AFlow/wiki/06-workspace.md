> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Workspace
**In one sentence:** The `workspace/` tree stores per-dataset generated workflow artifacts — one `round_1/graph.py` workflow plus its `template/` operators, prompts, schemas, and interface manifest — for DROP, GSM8K, HotpotQA, HumanEval, MATH, and MBPP.
## Key points
- `workspace/` holds 36 source files organized as six per-dataset groups (`DROP`, `GSM8K`, `HotpotQA`, `HumanEval`, `MATH`, `MBPP`), each with `workflows/round_1/graph.py`, `workflows/round_1/prompt.py`, and `workflows/template/op_prompt.py`, `operator.json`, `operator.py`, `operator_an.py` (`workspace/DROP/workflows/round_1/graph.py:1`, `workspace/MBPP/workflows/template/operator_an.py:1`).
- Every `round_1/graph.py` defines a `Workflow` class taking `(name: str, llm_config, dataset: DatasetType)`, building its LLM via `create_llm_instance(llm_config)`, and exposing an async `__call__` that returns `(response, total_cost)` (`workspace/DROP/workflows/round_1/graph.py:6-25`, `workspace/HotpotQA/workflows/round_1/graph.py:8-25`).
- The QA/math `round_1` workflows (`DROP`, `GSM8K`, `HotpotQA`, `MATH`) are single-`Custom`-operator pass-throughs calling `self.custom(input=problem, instruction="")` and returning `solution['response']` (`workspace/DROP/workflows/round_1/graph.py:20-25`, `workspace/GSM8K/workflows/round_1/graph.py:20-25`, `workspace/MATH/workflows/round_1/graph.py:20-25`).
- The code-benchmark `round_1` workflows (`HumanEval`, `MBPP`) instead wire `Custom` plus `CustomCodeGenerate` and call `custom_code_generate(problem=problem, entry_point=entry_point, instruction="")` with `__call__(self, problem: str, entry_point: str)` (`workspace/HumanEval/workflows/round_1/graph.py:8-30`, `workspace/MBPP/workflows/round_1/graph.py:11-30`).
- All six `round_1/prompt.py` files are identical 7-line commented-out `XXX_PROMPT` stubs containing only `# Solve it.` (`workspace/DROP/workflows/round_1/prompt.py:1-7`, `workspace/GSM8K/workflows/round_1/prompt.py:1-7`, `workspace/MBPP/workflows/round_1/prompt.py:1-7`).
- Each `template/operator.py` defines `Custom(input, instruction)` via `prompt = instruction + input` plus `_fill_node(GenerateOp, prompt, mode="single_fill")`, alongside a `ScEnsemble` voter that letter-indexes solutions (`A`, `B`, `C`, …), formats `SC_ENSEMBLE_PROMPT`, and returns `solutions[answer_mapping[answer]]` (`workspace/DROP/workflows/template/operator.py:21-63`, `workspace/HotpotQA/workflows/template/operator.py:21-63`).
- `GSM8K`/`MATH` templates add a `Programmer(problem, analysis="None")` operator with sandboxed `run_code`/`exec_code` (30s `ProcessPoolExecutor` timeout, disallowed-import filter) and a 3-attempt generate-execute-feedback loop, while `HumanEval`/`MBPP` add `CustomCodeGenerate(problem, entry_point, instruction)` plus a `Test(problem, solution, entry_point, test_loop=3)` reflection loop (`workspace/GSM8K/workflows/template/operator.py:8-60`, `workspace/MATH/workflows/template/operator.py:60-143`, `workspace/HumanEval/workflows/template/operator.py:35-144`).
- Each `template/` ships a pydantic `operator_an.py` schema module (`GenerateOp`, `ScEnsembleOp`, plus `AnswerGenerateOp` / `CodeGenerateOp` / `ReflectionTestOp` depending on dataset) and an `operator.json` manifest declaring each operator's `description` and `interface` string (`workspace/DROP/workflows/template/operator_an.py:1-18`, `workspace/HumanEval/workflows/template/operator_an.py:1-19`, `workspace/GSM8K/workflows/template/operator.json:1-15`).
---
## Round-1 workflows (`workflows/round_1/graph.py`)
All six datasets share the same `Workflow` constructor shape (`workspace/DROP/workflows/round_1/graph.py:6-18`):
```python
class Workflow:
    def __init__(
        self,
        name: str,
        llm_config,
        dataset: DatasetType,
    ) -> None:
        self.name = name
        self.dataset = dataset
        self.llm = create_llm_instance(llm_config)
        self.custom = operator.Custom(self.llm)
```
QA/math variant body, repeated verbatim in DROP, GSM8K, HotpotQA, and MATH (`workspace/DROP/workflows/round_1/graph.py:20-25`):
```python
    async def __call__(self, problem: str):
        """
        Implementation of the workflow
        """
        solution = await self.custom(input=problem, instruction="")
        return solution['response'], self.llm.get_usage_summary()["total_cost"]
```
Code variant body, shared by HumanEval and MBPP with `entry_point` threading (`workspace/HumanEval/workflows/round_1/graph.py:12-30`):
```python
class Workflow:
    def __init__(
        self,
        name: str,
        llm_config,
        dataset: DatasetType,
    ) -> None:
        self.name = name
        self.dataset = dataset
        self.llm = create_llm_instance(llm_config)
        self.custom = operator.Custom(self.llm)
        self.custom_code_generate = operator.CustomCodeGenerate(self.llm)

    async def __call__(self, problem: str, entry_point: str):
        """
        Implementation of the workflow
        Custom operator to generate anything you want.
        But when you want to get standard code, you should use custom_code_generate operator.
        """
        # await self.custom(input=, instruction="")
        solution = await self.custom_code_generate(problem=problem, entry_point=entry_point, instruction="") # But When you want to get standard code ,you should use customcodegenerator.
        return solution['response'], self.llm.get_usage_summary()["total_cost"]
```
Exact parameter names: `name`, `llm_config`, `dataset` on `__init__`; `problem` (plus `entry_point` on HumanEval/MBPP) on `__call__` (`workspace/MBPP/workflows/round_1/graph.py:11-30`).
## Round-1 prompts (`workflows/round_1/prompt.py`)
All six files are the same stub (`workspace/HotpotQA/workflows/round_1/prompt.py:1-7`):
```python
# XXX_PROMPT = """
#
# Solve it.
#
# """
```
No active prompt string is defined; the workflows pass `instruction=""` instead (`workspace/MATH/workflows/round_1/graph.py:20-25`).
## Template prompts (`workflows/template/op_prompt.py`)
DROP and HotpotQA share the short ensemble + answer-generation pair (`workspace/DROP/workflows/template/op_prompt.py:1-15`, `workspace/HotpotQA/workflows/template/op_prompt.py:1-15`):
```python
SC_ENSEMBLE_PROMPT = """
Several answers have been generated to a same question. They are as follows:
{solutions}

Identify the concise answer that appears most frequently across them. This consistency in answers is crucial for determining the most reliable solution.

In the "thought" field, provide a detailed explanation of your thought process. In the "solution_letter" field, output only the single letter ID (A, B, C, etc.) corresponding to the most consistent solution. Do not include any additional text or explanation in the "solution_letter" field.
"""

ANSWER_GENERATION_PROMPT = """
Think step by step and solve the problem.
1. In the "thought" field, explain your thinking process in detail.
2. In the "answer" field, provide the final answer concisely and clearly. The answer should be a direct response to the question, without including explanations or reasoning.
Your task: {input}
"""
```
GSM8K and MATH replace `ANSWER_GENERATION_PROMPT` with a problem-aware ensemble prompt plus a code-verifier prompt (`workspace/GSM8K/workflows/template/op_prompt.py:1-24`, `workspace/MATH/workflows/template/op_prompt.py:1-24`):
```python
SC_ENSEMBLE_PROMPT = """
Given the question described as follows: {problem}
Several solutions have been generated to address the given question. They are as follows:
{solutions}

Carefully evaluate these solutions and identify the answer that appears most frequently across them. This consistency in answers is crucial for determining the most reliable solution.

In the "thought" field, provide a detailed explanation of your thought process. In the "solution_letter" field, output only the single letter ID (A, B, C, etc.) corresponding to the most consistent solution. Do not include any additional text or explanation in the "solution_letter" field.
"""

PYTHON_CODE_VERIFIER_PROMPT = """
You are a professional Python programmer. Your task is to write complete, self-contained code based on a given mathematical problem and output the answer. ...
Problem description: {problem}
Other analysis: {analysis}
{feedback}

Your code should:
1. Implement the calculation steps described in the problem.
2. Define a function named `solve` that performs the calculation and returns the result. ...
3. `solve` function return the final calculation result.
...
"""
```
HumanEval and MBPP keep the same problem-aware `SC_ENSEMBLE_PROMPT` but pair it with `REFLECTION_ON_PUBLIC_TEST_PROMPT` (`workspace/HumanEval/workflows/template/op_prompt.py:1-27`, `workspace/MBPP/workflows/template/op_prompt.py:1-27`):
```python
REFLECTION_ON_PUBLIC_TEST_PROMPT = """
Given a code problem and a python code solution which failed to pass test or execute, you need to analyze the reason for the failure and propose a better code solution.:
### problem
{problem}

### Code Solution
{solution}

### Execution Result
{exec_pass}

#### Failed Test Case
{test_fail}

Please provide a reflection on the failed test cases and code solution, followed by a better code solution without any additional text or test cases.
"""
```
## Template operators (`workflows/template/operator.py`)
Base `Custom` operator, identical across all six templates (`workspace/DROP/workflows/template/operator.py:21-28`):
```python
class Custom(Operator):
    def __init__(self, llm: AsyncLLM, name: str = "Custom"):
        super().__init__(llm, name)

    async def __call__(self, input, instruction):
        prompt = instruction + input
        response = await self._fill_node(GenerateOp, prompt, mode="single_fill")
        return response
```
DROP/HotpotQA-only `AnswerGenerate` (`workspace/DROP/workflows/template/operator.py:30-37`):
```python
class AnswerGenerate(Operator):
    def __init__(self, llm: AsyncLLM, name: str = "AnswerGenerate"):
        super().__init__(llm, name)

    async def __call__(self, input: str, mode: str = None) -> Tuple[str, str]:
        prompt = ANSWER_GENERATION_PROMPT.format(input=input)
        response = await self._fill_node(AnswerGenerateOp, prompt, mode="xml_fill")
        return response
```
`ScEnsemble` voter; DROP/HotpotQA take `(solutions)`, the other four take `(solutions, problem)` (`workspace/DROP/workflows/template/operator.py:39-63`, `workspace/GSM8K/workflows/template/operator.py:85-143`):
```python
class ScEnsemble(Operator):
    async def __call__(self, solutions: List[str]):
        answer_mapping = {}
        solution_text = ""
        for index, solution in enumerate(solutions):
            answer_mapping[chr(65 + index)] = index
            solution_text += f"{chr(65 + index)}: \n{str(solution)}\n\n\n"

        prompt = SC_ENSEMBLE_PROMPT.format(solutions=solution_text)
        response = await self._fill_node(ScEnsembleOp, prompt, mode="xml_fill")

        answer = response.get("solution_letter", "")
        answer = answer.strip().upper()

        return {"response": solutions[answer_mapping[answer]]}
```
GSM8K/MATH `Programmer` sandbox and retry loop (`workspace/GSM8K/workflows/template/operator.py:8-60`, `workspace/MATH/workflows/template/operator.py:60-143`):
```python
def run_code(code):
    try:
        global_namespace = {}
        disallowed_imports = [
            "os", "sys", "subprocess", "multiprocessing",
            "matplotlib", "seaborn", "plotly", "bokeh", "ggplot",
            "pylab", "tkinter", "PyQt5", "wx", "pyglet"
        ]
        for lib in disallowed_imports:
            if f"import {lib}" in code or f"from {lib}" in code:
                logger.info("Detected prohibited import: %s", lib)
                return "Error", f"Prohibited import: {lib} and graphing functionalities"
        exec(code, global_namespace)
        if 'solve' in global_namespace and callable(global_namespace['solve']):
            result = global_namespace['solve']()
            return "Success", str(result)
        else:
            return "Error", "Function 'solve' not found"
    except Exception as e:
        ...
```
| `Programmer` member | Exact signature / setting | File |
|---|---|---|
| `exec_code` | `async def exec_code(self, code, timeout=30)` via `ProcessPoolExecutor(max_workers=1)` + `asyncio.wait_for(future, timeout=timeout)` | `workspace/GSM8K/workflows/template/operator.py:60-75` |
| `code_generate` | `async def code_generate(self, problem, analysis, feedback, mode)` formatting `PYTHON_CODE_VERIFIER_PROMPT` with `problem`/`analysis`/`feedback` | `workspace/MATH/workflows/template/operator.py:82-92` |
| `__call__` | `async def __call__(self, problem: str, analysis: str = "None")`, `@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))`, 3-iteration `code_fill` loop with `function_name="solve"` | `workspace/GSM8K/workflows/template/operator.py:94-115` |
HumanEval/MBPP `CustomCodeGenerate` + `Test` (`workspace/HumanEval/workflows/template/operator.py:35-50`, `workspace/MBPP/workflows/template/operator.py:35-50`):
```python
class CustomCodeGenerate(Operator):
    def __init__(self, llm: AsyncLLM, name: str = "CustomCodeGenerate"):
        super().__init__(llm, name)

    async def __call__(self, problem, entry_point, instruction):
        prompt = instruction + problem
        response = await self._fill_node(GenerateOp, prompt, mode="code_fill", function_name=entry_point)
        return response
```
| `Test` member | Exact behavior | File |
|---|---|---|
| `exec_code(solution, entry_point)` | Loads cases via `extract_test_cases_from_jsonl(entry_point, dataset="HumanEval")` (or `"MBPP"`), builds each with `test_case_2_test_function(solution, test_case, entry_point)`, returns `"no error"`, a `fail_cases` list, or `{"exec_fail_case": str(e)}`; appends failures to `tester.txt` | `workspace/HumanEval/workflows/template/operator.py:76-106`, `workspace/MBPP/workflows/template/operator.py:76-106` |
| `__call__(problem, solution, entry_point, test_loop=3)` | Loops `test_loop` times: returns `{"result": True, "solution": solution}` on `"no error"`, else re-prompts `REFLECTION_ON_PUBLIC_TEST_PROMPT` with `exec_pass`/`test_fail` and `_fill_node(ReflectionTestOp, prompt, mode="code_fill")`; final check returns `{"result": bool, "solution": str}` | `workspace/HumanEval/workflows/template/operator.py:108-144` |
## Action-node schemas (`workflows/template/operator_an.py`)
DROP/HotpotQA triple (`workspace/DROP/workflows/template/operator_an.py:1-18`):
```python
class GenerateOp(BaseModel):
    response: str = Field(default="", description="Your solution for this problem")

class ScEnsembleOp(BaseModel):
    thought: str = Field(default="", description="The thought of the most consistent solution.")
    solution_letter: str = Field(default="", description="The letter of most consistent solution.")

class AnswerGenerateOp(BaseModel):
    thought: str = Field(default="", description="The step by step thinking process")
    answer: str = Field(default="", description="The final answer to the question")
```
GSM8K/MATH triple swaps `AnswerGenerateOp` for code generation (`workspace/GSM8K/workflows/template/operator_an.py:1-20`, `workspace/MATH/workflows/template/operator_an.py:1-20`):
```python
class GenerateOp(BaseModel):
    response: str = Field(default="", description="Your solution for this problem")


class CodeGenerateOp(BaseModel):
    code: str = Field(default="", description="Your complete code solution for this problem")


class ScEnsembleOp(BaseModel):
    solution_letter: str = Field(default="", description="The letter of most consistent solution.")
```
HumanEval/MBPP triple swaps in test reflection (`workspace/HumanEval/workflows/template/operator_an.py:1-19`, `workspace/MBPP/workflows/template/operator_an.py:1-19`):
```python
class ReflectionTestOp(BaseModel):
    reflection_and_solution: str = Field(
        default="", description="Corrective solution for code execution errors or test case failures"
    )
```
## Interface manifests (`workflows/template/operator.json`)
| Operator key | `description` → `interface` | Present in |
|---|---|---|
| `Custom` | Generates anything based on customized input and instruction. → `custom(input: str, instruction: str) -> dict with key 'response' of type str` | All six (`workspace/DROP/workflows/template/operator.json:1-5`, `workspace/MBPP/workflows/template/operator.json:1-5`) |
| `ScEnsemble` | Uses self-consistency to select the solution that appears most frequently in the solution list… → `sc_ensemble(solutions: List[str]) -> dict with key 'response' of type str` on DROP/HotpotQA; `sc_ensemble(solutions: List[str], problem: str) -> dict with key 'response' of type str` on GSM8K/MATH/HumanEval/MBPP | All six (`workspace/DROP/workflows/template/operator.json:6-9`, `workspace/GSM8K/workflows/template/operator.json:6-9`) |
| `AnswerGenerate` | Generate step by step based on the input… → `answer_generate(input: str) -> dict with key 'thought' of type str, 'answer' of type str` | DROP, HotpotQA only (`workspace/HotpotQA/workflows/template/operator.json:10-14`) |
| `Programmer` | Automatically writes, executes Python code, and returns the solution… → `programmer(problem: str, analysis: str = 'None') -> dict with keys 'code' and 'output' of type str` | GSM8K, MATH only (`workspace/MATH/workflows/template/operator.json:10-14`) |
| `CustomCodeGenerate` | Generates code based on customized input and instruction. → `custom_code_generate(problem: str, entry_point: str, instruction: str) -> dict with key 'response' of type str` | HumanEval, MBPP only (`workspace/HumanEval/workflows/template/operator.json:6-10`) |
| `Test` | Tests the solution using public test cases… → `test(problem: str, solution: str, entry_point: str) -> dict with key 'result' of type bool and key 'solution' of type str` | HumanEval, MBPP only (`workspace/MBPP/workflows/template/operator.json:15-19`) |
**Covers:** `workspace/DROP/workflows/`, `workspace/GSM8K/workflows/`, `workspace/HotpotQA/workflows/`, `workspace/HumanEval/workflows/`, `workspace/MATH/workflows/`, `workspace/MBPP/workflows/` — each with `round_1/graph.py`, `round_1/prompt.py`, `template/op_prompt.py`, `template/operator.json`, `template/operator.py`, `template/operator_an.py` (36 files; no truncation noted in the chunk).
