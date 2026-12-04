> [[index|Wiki]] | [[summary|Summary]]

# EvoAgentX: An Automated Framework for Evolving Agentic Workflows — Digest

## 1. [[wiki/01-evoagentx-overview|EvoAgentX: An Automated Framework for Evolving Agentic Workflows — Overview]]

**In one sentence:** This chunk contains only the paper's title block, author list with affiliations and contact emails, and the truncated opening line of the abstract stating that multi-agent systems (MAS) have emerged as a paradigm, with no methods, numbers, or results present.

- The chunk's full title is "EvoAgentX: An Automated Framework for Evolving Agentic Workflows".
- The listed authors are Yingxu Wang, Siwei Liu, Jinyuan Fang, and Zaiqiao Meng, with Meng marked as corresponding author (*).
- The affiliations given are Mohamed bin Zayed University of Artificial Intelligence, University of Aberdeen, and University of Glasgow.
- The contact emails given are yingxv.wang@gmail.com, siwei.liu@abdn.ac.uk, j.fang.2@research.gla.ac.uk, and zaiqiao.meng@glasgow.ac.uk.
- The only substantive claim present is the abstract's opening fragment: "Multi-agent systems (MAS) have emerged as a", which is cut off mid-sentence.
- A trailing text fragment mentions "planning, reasoning, or code generation" and MAS decomposing "intricate problems into controllable sub-" tasks, but it is garbled out of column order and incomplete.
- No framework components, mechanisms, benchmarks, numbers, or verbatim conclusions are present in this chunk, so none are reported here.

## 2. [[wiki/02-background-and-motivation|Background and Motivation]]

**In one sentence:** Multi-agent systems are a powerful paradigm for orchestrating LLMs and tools on complex tasks, but existing frameworks rely on manual workflow configuration without native evolution support, motivating EvoAgentX as an open-source platform that automates generation, execution, and evolutionary optimization of multi-agent workflows.

- Multi-agent systems (MAS) coordinate multiple agents with distinct capabilities, decomposing complex tasks and assigning them to capable agents in a flexible modular architecture.
- MAS have been deployed for multi-hop question answering, software engineering automation, code generation, mathematical problem solving, and dialogue systems.
- Building MAS typically requires manual effort to define agent roles, task decomposition strategies, agent interactions, and execution workflows.
- General-purpose frameworks CrewAI, CAMEL AI (Li et al., 2023), and LangGraph provide infrastructure but primarily rely on hand-crafted configurations or rule-based orchestration.
- Manual/rule-based orchestration limits scalability and usability, especially when adapting workflows to new tasks or domains with changing inputs, intermediate outcomes, or increasing complexity.
- Existing optimization methods such as DSPy (Khattab et al., 2023) and TextGrad (Yuksekgonul et al., 2024) remain fragmented and are not integrated into a unified platform for consistent application and comparison.
- EvoAgentX proposes a five-layer modular architecture plus an evolving layer integrating TextGrad, AFlow, and MIPRO to iteratively refine agent prompts, tool configurations, and workflow topologies, yielding 7.44% HotPotQA F1 gain, 10.00% MBPP pass@1 gain, 10.00% MATH solve accuracy gain, and up to 20.00% overall accuracy improvement on GAIA.

## 3. [[wiki/03-related-work-and-optimization|Related Work and Optimization (tain Agent fragment)]]

**In one sentence:** Prior work moved from reactive topology tweaks to formal search/optimization over prompts and topologies (AutoFlow, GPTSwarm, ScoreFlow, G-Designer, ADAS, FlowReasoner, MaAS), but fragmented toolchains motivate EvoAgentX as an integrated five-layer system that automates generation, execution, evaluation, and evolutionary optimization of agentic workflows.

- Dynamic topology work began with reactive modifications to agent sets or communication links, exemplified by tain Agent (Song et al., 2024).
- AutoFlow (Li et al., 2024) and GPTSwarm (Zhuge et al., 2024) formalized multi-agent topology as search/optimization over natural-language programs or computational graphs with reinforcement learning on agent connections.
- ScoreFlow (Wang et al., 2025) and G-Designer (Zhang et al., 2024a) added preference learning and deep generative models to produce task-adaptive communication structures.
- ADAS (Hu et al., 2024), FlowReasoner (Gao et al., 2025), and MaAS (Zhang et al., 2025b) unified prompt and topology optimization, jointly optimizing configurations, prompts, and execution graphs via meta-search, reinforcement learning, or probabilistic supernets.
- EvoAgentX is presented as an integrated open-source platform unifying these techniques end-to-end, with five layers: basic components, agent, workflow, evolving, and evaluation, plus built-in benchmarks and optimizers such as TextGrad, AFlow, and MIPRO.
- The evolving layer splits into three optimizers — agent optimizer (TextGrad/MIPRO), workflow optimizer (SEW/AFlow), and memory optimizer (under active development) — updating prompts/configurations, graph structure W=(V,E), and memory modules from evaluation feedback E.
- Evaluation combines a task-specific evaluator (ground-truth comparison on HotPotQA, MBPP, MATH) and an LLM-based evaluator for qualitative/consistency/dynamic-criteria assessment, formalized as P = T(W, D).

## 4. [[wiki/04-experiments-gaia-results|Figure 2: Performance Improvements on GAIA (Open Deep Research and OWL)]]

**In one sentence:** EvoAgentX refines agent prompts and workflow configurations of Open Deep Research and OWL to significantly improve accuracy across all GAIA evaluation levels, with overall gains of 18.41% and 20.00% respectively.

- EvoAgentX was applied to optimize two representative open-source frameworks from the GAIA leaderboard (Mialon et al., 2023): Open Deep Research and OWL.
- Optimization refines agent prompts and workflow configurations, evaluated by accuracy measuring correctness of generated answers against ground truth.
- Open Deep Research overall accuracy increases by 18.41% after EvoAgentX optimization.
- Open Deep Research level breakdown: +20.00% at Level 1, +8.71% at Level 2, and +7.69% at Level 3.
- OWL overall accuracy improves by 20.00% after EvoAgentX optimization.
- OWL level breakdown: +28.57% at Level 1, +10.00% at Level 2, and +100.00% at Level 3.
- Both systems improve across all evaluation levels, demonstrating effectiveness of EvoAgentX in enhancing real-world multi-agent systems through automated prompt and topology optimization.

## 5. [[wiki/05-agent-and-workflow-construction|Agent and Workflow Construction]]

**In one sentence:** The chunk shows how to configure an LLM with `OpenAILLMConfig` and use it to build a minimal `CustomizeAgent` and a two-task `SequentialWorkFlowGraph` in EvoAgentX.

- LLM configuration uses `OpenAILLMConfig` with `model = "gpt-4o-mini"`, an API key field (`openai_key`), and `stream = True`.
- A simple agent is created with the `CustomizeAgent` class by specifying `name`, `description`, `prompt`, and `llm_config`.
- The worked agent example is `FirstAgent`, described as "A simple agent that prints 'hello world'", with prompt `Print 'hello world'`.
- The agent is executed by calling `first_agent()` and the reply is read from `message.content.content` and printed with the agent name.
- A basic sequential workflow is built with `SequentialWorkFlowGraph`, where each task declares `name`, `description`, `inputs`, `outputs`, `prompt`, and `parse_mode`.
- The example workflow has goal `"Generate code to solve programming problems"` and two tasks, `Planning` (problem `str` in, plan `str` out) and `Coding` (problem `str` in, code `str` out).
- An `AgentManager` oversees the workflow via `add_agents_from_workflow(graph, llm_config = llm_config)`, and the runnable instance is `WorkFlow(graph = graph, agent_manager = agent_manager, llm = llm)`.

## 6. [[wiki/06-workflow-execution-and-optimization-examples|Workflow Execution and Optimization Examples]]

**In one sentence:** The chunk shows how to execute a sequential EvoAgentX workflow on an input problem and how to configure the AFlow optimizer with separate optimization and execution LLMs plus case studies of AFlow workflow optimization and TextGrad/MIPRO prompt optimization for math problem-solving.

- A sequential workflow is executed with `workflow.execute(inputs={"problem": "Write a function to find the longest palindromic substring in a given string."})`, demonstrating agents collaborating in a defined sequence.
- The AFlow optimizer workflow uses two LLMs: `optimizer_llm` from `claude_config` with model `anthropic/claude-3-5-sonnet-20240620` for optimization and `executor_llm` from `openai_config` with model `gpt-4o-mini` for execution.
- The optimizer is initialized as `AFlowOptimizer` with `graph_path="examples/aflow/code_generation"`, `optimized_path="examples/aflow/humaneval/optimized"`, `validation_rounds=3`, `eval_rounds=3`, `max_rounds=20`, and `task_config=EXPERIMENTAL_CONFIG["humaneval"]`.
- Optimization is run with `optimizer.optimize(humaneval)` and `optimizer.test(humaneval)` on benchmark `humaneval = AFlowHumanEval()`, illustrating dynamic optimization through multiple evaluation rounds.
- AFlow optimization for math problem-solving transforms a single-`Custom`-operator workflow (Example 1) into a multi-agent workflow (Example 2) with problem analysis, Python code generation, 3-sample generation, `ScEnsemble` selection, and `FORMAT_ANSWER_PROMPT` final formatting.
- TextGrad prompt optimization expands a minimal boxed-answer prompt (Example 3) into a structured step-by-step prompt (Example 4) requiring complexity assessment, mathematical principles, executable Python code, logical coherence, transitions, alternative-method comparison, visual aids, assumption verification, and `\boxed{{answer}}` verification.
- MIPRO prompt optimization expands a minimal boxed-answer prompt (Example 5) into a detailed few-shot prompt (Example 6) with intermediate steps and four worked examples yielding `\boxed{88}`, `\boxed{75}`, `\boxed{12}`, and `\boxed{385_9}`.

## The argument in five moves

1. Multi-agent systems decompose complex tasks across specialized LLM agents but remain costly to build because roles, decompositions, interactions, and workflows are hand-crafted.
2. Existing frameworks and point optimizers stay fragmented and rule-based, lacking integrated, evolvable workflow support across diverse tasks.
3. EvoAgentX unifies generation, execution, evaluation, and evolution in five layers with TextGrad/MIPRO agent optimization, SEW/AFlow workflow optimization, and task-specific plus LLM-based evaluation.
4. Minimal code constructs (CustomizeAgent, SequentialWorkFlowGraph, WorkFlow.execute) make agents and workflows constructible and runnable, while AFlowOptimizer iteratively refines them over validation and test rounds.
5. Evolution pays off consistently: gains on HotPotQA, MBPP, and MATH, GAIA improvements for Open Deep Research and OWL at every level, and concrete before/after cases where workflows gain analysis, code, and ensemble selection and prompts gain structured reasoning and few-shot detail.
