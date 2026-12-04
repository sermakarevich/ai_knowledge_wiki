[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Workflow Execution and Optimization Examples
**In one sentence:** The chunk shows how to execute a sequential EvoAgentX workflow on an input problem and how to configure the AFlow optimizer with separate optimization and execution LLMs plus case studies of AFlow workflow optimization and TextGrad/MIPRO prompt optimization for math problem-solving.
## Key points
- A sequential workflow is executed with `workflow.execute(inputs={"problem": "Write a function to find the longest palindromic substring in a given string."})`, demonstrating agents collaborating in a defined sequence.
- The AFlow optimizer workflow uses two LLMs: `optimizer_llm` from `claude_config` with model `anthropic/claude-3-5-sonnet-20240620` for optimization and `executor_llm` from `openai_config` with model `gpt-4o-mini` for execution.
- The optimizer is initialized as `AFlowOptimizer` with `graph_path="examples/aflow/code_generation"`, `optimized_path="examples/aflow/humaneval/optimized"`, `validation_rounds=3`, `eval_rounds=3`, `max_rounds=20`, and `task_config=EXPERIMENTAL_CONFIG["humaneval"]`.
- Optimization is run with `optimizer.optimize(humaneval)` and `optimizer.test(humaneval)` on benchmark `humaneval = AFlowHumanEval()`, illustrating dynamic optimization through multiple evaluation rounds.
- AFlow optimization for math problem-solving transforms a single-`Custom`-operator workflow (Example 1) into a multi-agent workflow (Example 2) with problem analysis, Python code generation, 3-sample generation, `ScEnsemble` selection, and `FORMAT_ANSWER_PROMPT` final formatting.
- TextGrad prompt optimization expands a minimal boxed-answer prompt (Example 3) into a structured step-by-step prompt (Example 4) requiring complexity assessment, mathematical principles, executable Python code, logical coherence, transitions, alternative-method comparison, visual aids, assumption verification, and `\boxed{{answer}}` verification.
- MIPRO prompt optimization expands a minimal boxed-answer prompt (Example 5) into a detailed few-shot prompt (Example 6) with intermediate steps and four worked examples yielding `\boxed{88}`, `\boxed{75}`, `\boxed{12}`, and `\boxed{385_9}`.
---
## Workflow execution with inputs
**Covers:** Sequential workflow execution snippet (palindromic-substring problem)

| Item | Value from chunk |
|------|------------------|
| Input problem | `"Write a function to find the longest palindromic substring in a given string."` |
| Call | `output = workflow.execute(inputs={"problem": "..."})` |
| Prints | `print("Workflow completed !")` and `print("Workflow output :\n", output)` |
| Claim | `"This example demonstrates how a simple sequential workflow can be created and executed in EvoAgentX, where agents collaborate in a defined sequence to accomplish a task."` |

## A.3 Simple example about using Optimizer within EvoAgentX
**Covers:** A.3 AFlow optimizer configuration and code

- Purpose stated as: `"In EvoAgentX, the AFlow optimizer optimizes multi-agent workflows for tasks like code generation."`
- Configuration mechanism: `"configuring the LLMs for both optimization and execution, one for optimizing the workflow (e.g., Claude 3.5 Sonnet) and one for task execution (e.g., GPT-4o-mini)."`
- Task configuration: `"specifies operators (e.g., Custom, CustomCodeGenerate, ScEnsemble), and the workflow is created using the SequentialWorkFlowGraph class."`
- Optimizer initialization inputs: `"paths to the workflow, LLM configurations, and optimization parameters."`

Verbatim code values:

| Parameter | Value |
|-----------|-------|
| `claude_config` model | `anthropic/claude-3-5-sonnet-20240620` |
| `openai_config` model | `gpt-4o-mini` |
| `graph_path` | `"examples/aflow/code_generation"` |
| `optimized_path` | `"examples/aflow/humaneval/optimized"` |
| `validation_rounds` | `3` |
| `eval_rounds` | `3` |
| `max_rounds` | `20` |
| `task_config` | `EXPERIMENTAL_CONFIG["humaneval"]` |
| benchmark | `humaneval = AFlowHumanEval()` |
| run | `optimizer.optimize(humaneval)` then `optimizer.test(humaneval)` |

> `"This illustrates how EvoAgentX dynamically optimizes workflows to improve performance through multiple evaluation rounds."`

## A.4.1 AFlow for Workflow Optimization
**Covers:** A.4–A.4.1, Example 1 (before) and Example 2 (after)

- Goal: `"enhance the efficiency and effectiveness of multi-agent workflows for mathematical problem-solving by optimizing workflows using AFlow, as shown in the Example 1 and Example 2."`
- Before: `"The initial workflow used a basic agent configuration to solve mathematical problems with a simple prompt."`
- After: `"After optimization with AFlow within EvoAgentX, the workflow was significantly enhanced by incorporating detailed problem analysis, Python code generation, and solution refinement through an ensemble approach."`
- Result: `"The workflow now involves multiple agents for problem analysis, code generation, and solution refinement, improving both accuracy and clarity."`

Example 1 — workflow before optimization (verbatim structure):
```python
class Workflow:
    def __init__(self, name: str, llm_config: LLMConfig, benchmark: Benchmark):
        self.name = name
        self.llm = create_llm_instance(llm_config)
        self.benchmark = benchmark
        self.custom = operator.Custom(self.llm)
    async def __call__(self, problem: str):
        solution = await self.custom(input=problem, instruction=prompt_custom.SOLVE_MATH_PROBLEM_PROMPT)
        return solution['response']
```

Example 2 — workflow after AFlow optimization (verbatim structure):
```python
class Workflow:
    def __init__(self, name: str, llm_config: LLMConfig, benchmark: Benchmark):
        self.name = name
        self.llm = create_llm_instance(llm_config)
        self.benchmark = benchmark
        self.custom = operator.Custom(self.llm)
        self.programmer = operator.Programmer(self.llm)
        self.sc_ensemble = operator.ScEnsemble(self.llm)
    async def __call__(self, problem: str):
        analysis = await self.programmer(problem=problem, analysis="Analyze the math problem and provide a step-by-step approach to solve it.")
        code_solution = await self.programmer(problem=problem, analysis=f"Generate Python code to solve this problem : {problem}")
        solutions = []
        for _ in range(3):
            solution = await self.custom(input=problem + f"\nAnalysis : {analysis['output']}\nCode Solution : {code_solution['output']}", instruction=prompt_custom.SOLVE_MATH_PROBLEM_PROMPT)
            solutions.append(solution['response'])
        best_solution = await self.sc_ensemble(solutions=solutions, problem=problem)
        final_answer = await self.custom(input=f"Problem : {problem}\nSolution : {best_solution['response']}", instruction=prompt_custom.FORMAT_ANSWER_PROMPT)
        return final_answer['response']
```

Prompts quoted in chunk:

| Prompt | Verbatim text |
|--------|---------------|
| `SOLVE_MATH_PROBLEM_PROMPT` | `"Given the math problem, its analysis, and a Python code solution, provide a detailed step-by-step solution. Ensure your explanation is clear and thorough. If the code solution is relevant, incorporate its logic into your explanation."` |
| `FORMAT_ANSWER_PROMPT` | `"Given the problem and its solution, extract the final numerical answer and format it in a box using LaTeX notation \\boxed{}. Ensure the answer is accurate and properly formatted. Problem and Solution : "` |

## A.4.2 TextGrad for Prompt Optimization
**Covers:** A.4.2, Example 3 (before) and Example 4 (after)

- Goal: `"improve the efficiency and effectiveness of multi-agent workflows for mathematical problem-solving by optimizing prompts using TextGrad, as demonstrated in Example 5 and Example 6."` [section header references Examples 5/6; contained prompt examples are labeled Example 3 and Example 4]
- Before: `"The initial prompt employed a minimalistic instruction, directing the agent to solve mathematical problems by simply providing the final answer in a boxed format."`
- After: `"Following optimization with TextGrad within EvoAgentX, the prompt was substantially refined to support a structured, step-by-step reasoning process."`
- Enhanced-prompt behavior: `"guides the agent to assess problem complexity, apply appropriate mathematical principles, and generate executable Python code. It further emphasizes logical coherence, justification of each solution step, and the use of explanatory transitions to enhance interpretability."`
- Claimed effect: `"These improvements lead to increased solution accuracy and significantly improve the clarity and transparency of the reasoning process."`

| Example | Verbatim prompt |
|---------|-----------------|
| Example 3: prompt before optimization | `"Answer the math question. The answer should be in box format, e.g., \\boxed{{123}}\n"` |
| Example 4: prompt after TextGrad optimization | `"Begin by assessing the complexity of the math problem to determine the appropriate level of detail required. For complex problems, provide a brief introduction to set the context and explain the relevance of key mathematical concepts. For simpler problems, focus on delivering a direct and concise solution. Identify and apply relevant mathematical properties or theorems that can simplify the problem-solving process, such as the arithmetic sequence property. Prioritize methods that offer a concise and efficient solution, minimizing unnecessary steps while maintaining clarity. Solve the problem using the most direct and appropriate mathematical methodologies, ensuring each calculation step is accurate. Clearly explain the reasoning behind each step, enhancing understanding by providing brief explanations of why specific mathematical properties or methods are applicable. Maintain a smooth and coherent logical flow throughout the solution, using transitional phrases to connect different parts of the problem-solving process. Where applicable, compare alternative methods to solve the problem, discussing the benefits of each approach to provide a comprehensive understanding. Encourage the use of visual aids, such as diagrams or charts, to illustrate complex concepts and enhance comprehension when necessary. Explicitly state and verify any assumptions made during the problem-solving process, clarifying why certain methodologies are chosen. Conclude with a verification step to confirm the solution's correctness, and present the final answer in a consistent format, such as \\boxed{{answer}}. Ensure that the final expression is in its simplest form and that all calculations are accurate and justified. Problem : <input>{problem}</input>"` |

## A.4.3 MIPRO for Prompt Optimization
**Covers:** A.4.3, Example 5 (before) and Example 6 (after)

- Goal: `"improve the efficiency and effectiveness of multi-agent workflows for mathematical problem-solving by optimizing prompts using MIPRO, as demonstrated in Example 5 and Example 6."`
- Before: `"The initial prompt was designed to provide a mathematical solution in a simple boxed format, without elaborating on the solution steps or offering detailed explanations."`
- After: `"Following optimization with MIPRO within EvoAgentX, the prompt was significantly improved to guide the agent through a comprehensive, step-by-step solution process."`
- Enhanced-prompt content: `"incorporates intermediate steps, clear explanations of relevant mathematical concepts, and a thorough breakdown of the problem-solving approach. Each step is carefully articulated, ensuring a deeper understanding of the solution."`
- Claimed effect: `"This optimization not only improves the accuracy of the solution but also enhances the clarity and transparency of the reasoning process."`

| Example | Content |
|---------|---------|
| Example 5: prompt before optimization | `"Answer the math question. The answer should be in box format, e.g., \\boxed{{123}}\n"` |
| Example 6: prompt after MIPRO optimization | Instruction + `** Problem :** {problem}` + 4 few-shot Examples (see below) |
| Example 6 instruction (verbatim) | `"Please solve the following math problem, providing a detailed and clear solution process for better understanding. Ensure that the final answer is presented in a boxed format, according to the LaTeX convention (e.g., \\(\\boxed{{123}}\\)). Make sure to include any necessary intermediate steps, calculations, or explanations that lead you to the final answer."` |

Few-shot examples inside Example 6 (verbatim results):

| # | Problem | Output result |
|---|---------|---------------|
| 1 | `"The function $f(x)$ satisfies \\[ f(x + y) = f(x) + f(y) + 2xy \\] for all real numbers $x$ and $y.$ If $f(1) = 4,$ then find $f(8).$"` | `"Setting $x = y,$ we get [ f(2x) = 2f(x) + 2x^2.] Then f(2)=10, f(4)=28, f(8)=\\boxed{88}."` |
| 2 | `"The product $ab = 1200$, $a$ is an integer, and $b$ is an odd integer. What is the largest possible value of $b$?"` | `"Factoring out the highest power of 2 from 1200, we find that $1200 = 2^4 \\cdot 75$. Therefore, the largest possible value of $b$ is $\\boxed{75}$."` |
| 3 | `"What is the product (in base 10) of the first and last digits of the base-6 representation of $682_{10}$?"` | `"We begin by converting $682_{10}$ into base-6... $682_{10}=3054_6$. The first and last digits are 3 and 4, respectively, making the product ... $\\boxed{12}$."` |
| 4 | `"Compute $817_9 - 145_9 - 266_9$. Express your answer in base 9."` | `"$817_9 - 145_9 - 266_9 = 817_9 - (145_9 + 266_9) = 817_9 - 422_9 = \\boxed{385_9}$."` |

**Covers:** Appendix fragment A.3–A.4.3: sequential workflow execution, AFlow optimizer setup (`validation_rounds=3`, `eval_rounds=3`, `max_rounds=20`), AFlow workflow before/after (Examples 1–2), TextGrad prompts before/after (Examples 3–4), MIPRO prompts before/after (Examples 5–6).
