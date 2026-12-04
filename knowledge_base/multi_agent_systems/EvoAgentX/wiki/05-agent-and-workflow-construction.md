[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent and Workflow Construction
**In one sentence:** The chunk shows how to configure an LLM with `OpenAILLMConfig` and use it to build a minimal `CustomizeAgent` and a two-task `SequentialWorkFlowGraph` in EvoAgentX.
## Key points
- LLM configuration uses `OpenAILLMConfig` with `model = "gpt-4o-mini"`, an API key field (`openai_key`), and `stream = True`.
- A simple agent is created with the `CustomizeAgent` class by specifying `name`, `description`, `prompt`, and `llm_config`.
- The worked agent example is `FirstAgent`, described as "A simple agent that prints 'hello world'", with prompt `Print 'hello world'`.
- The agent is executed by calling `first_agent()` and the reply is read from `message.content.content` and printed with the agent name.
- A basic sequential workflow is built with `SequentialWorkFlowGraph`, where each task declares `name`, `description`, `inputs`, `outputs`, `prompt`, and `parse_mode`.
- The example workflow has goal `"Generate code to solve programming problems"` and two tasks, `Planning` (problem `str` in, plan `str` out) and `Coding` (problem `str` in, code `str` out).
- An `AgentManager` oversees the workflow via `add_agents_from_workflow(graph, llm_config = llm_config)`, and the runnable instance is `WorkFlow(graph = graph, agent_manager = agent_manager, llm = llm)`.
---
## References fragment
The chunk body opens with a garbled reference-list fragment (Wang et al. 2024 GTA, Zhang et al. 2024b AFlow, Wang et al. 2025 ScoreFlow, Zhou et al. 2025, Xiao et al. 2024 CellAgent, Zhou et al. 2024, Xu et al. 2024, Zhuge et al. 2024 GPTSwarm, Yang et al. 2018 HotpotQA, Yuan et al. 2024 EvoAgent, Yuksekgonul et al. 2024 TextGrad, Zeng et al. 2024, Zhang et al. 2025a EvoFlow, Zhang et al. 2025b), carrying no argument beyond citations.

| Citation in chunk | Detail as printed |
|---|---|
| Wang, Zerun et al. 2024 | "Gta: a benchmark for general tool agents", NeurIPS Datasets and Benchmarks Track |
| Zhang et al. 2024b | "Aflow: Automating agentic workflow generation", arXiv:2410.10762 |
| Wang et al. 2025 | "Scoreflow: Mastering llm agent workflows via score-based preference optimization", arXiv:2502.04306 |
| Xiao et al. 2024 | "Cellagent: An llm-driven multi-agent framework for automated single-cell data analysis", arXiv:2407.09811 |

## Creating a simple agent in EvoAgentX
Per Appendix A.1, "a simple agent can be created using the `CustomizeAgent` class, which enables the quick configuration of agents with a specific prompt", and "the first step is to configure the large language model (LLM) ... by defining the LLM settings, such as the model type and API key, using the `OpenAILLMConfig` class."

Verbatim code as printed (two-column layout, reconstructed):

```python
from evoagentx.models import OpenAILLMConfig
from evoagentx.agents import CustomizeAgent

# Configure LLM
openai_config = OpenAILLMConfig(
    model = "gpt-4o-mini",
    openai_key = "YOUR_API_KEY",
    stream = True
)

# Create a simple agent
first_agent = CustomizeAgent(
    name = "FirstAgent",
    description = "A simple agent that prints 'hello world'",
    prompt = "Print 'hello world'",
    llm_config = openai_config
)

# Execute the agent
message = first_agent()
print(f"Response from {first_agent.name}: {message.content.content}")
```

> "This approach showcases how a basic agent can be constructed and executed with minimal configuration in EvoAgentX."

## Creating a simple workflow in EvoAgentX
Per Appendix A.2, "workflows enable multiple agents to collaborate sequentially on tasks", each task with "a name, description, input-output specifications, and a prompt", using `SequentialWorkFlowGraph` to "define and link tasks" with "an agent manager" overseeing execution.

Verbatim details as printed (chunk truncates mid-example):

```python
from evoagentx.workflow import SequentialWorkFlowGraph
from evoagentx.agents import AgentManager
from evoagentx.models import OpenAILLMConfig, OpenAILLM

# Configure the LLM
llm_config = OpenAILLMConfig(model = "gpt-4o-mini", openai_key = OPENAI_API_KEY, stream = True)
llm = OpenAILLM(llm_config)

# Define tasks in the sequential workflow
tasks = [
    {
        "name": "Planning",
        "description": "Create a detailed plan for code generation",
        "inputs": [{"name": "problem", "type": "str", "required": True}],
        "outputs": [{"name": "plan", "type": "str", "required": True}],
        "prompt": "You are a software architect. Create a detailed implementation plan for the given problem.\n\nProblem: {problem}",
        "parse_mode": "str"
    },
    {
        "name": "Coding",
        "description": "Implement the code based on the plan",
        "inputs": [{"name": "problem", "type": "str", "required": True}],
        "outputs": [{"name": "code", "type": "str", "required": True}],
        "prompt": "You are a developer. Implement the code based on the provided plan.\n\nProblem: {problem}\nImplementation Plan: {plan}",
        "parse_mode": "str"
    }
]

# Create the sequential workflow graph
graph = SequentialWorkFlowGraph(goal = "Generate code to solve programming problems", tasks = tasks)

# Initialize the agent manager and add agents
agent_manager = AgentManager()
agent_manager.add_agents_from_workflow(graph, llm_config = llm_config)

# Create the workflow instance
workflow = WorkFlow(graph = graph, agent_manager = agent_manager, llm = llm)
```

The chunk breaks off after `# Configure LLMs` of the following optimizer example; workflow execution inputs/outputs belong to chunk 6/6, not this page.

**Covers:** Appendix A.1 Creating a Simple Agent in EvoAgentX through A.2 Creating a Simple Workflow in EvoAgentX (workflow-graph definition; execution and optimizer material truncated in this chunk)
