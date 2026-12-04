[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Example 1: AI agents
**In one sentence:** EDD for AI agents means the same three steps — load a dataset of goldens, instrument the agent, and evaluate end-to-end with `assert_test` and `TaskCompletionMetric` — with only the instrumentation call differing per framework.
## Key points
- The pattern is identical across frameworks: build an `EvaluationDataset` with `Golden(input=...)` entries, run the agent, then call `assert_test(golden=golden, metrics=[TaskCompletionMetric()])`.
- Tests use `@pytest.mark.parametrize("golden", dataset.goldens)` so each golden runs end-to-end as its own test case.
- The example golden used in most frameworks is `Golden(input="What is pi rounded to 2 decimal places?")` with expected answer "3.14".
- Manual agents are instrumented by wrapping the top-level function with `@observe()` and setting trace fields via `update_current_trace(input=..., output=...)`.
- Framework integrations each need one specific call: `CallbackHandler()` for LangChain/LangGraph, drop-in `deepeval.openai` / `deepeval.anthropic` clients, `instrument_*()` helpers or settings objects for Pydantic AI, AgentCore, Strands, LlamaIndex, Google ADK, and CrewAI.
- The whole suite is run with a single command: `deepeval test run test_llm_app.py`.
---
## The three-step pattern
**Covers:** Example 1: AI agents — overview

Every framework example follows the same three steps: "load your dataset, instrument your agent, and evaluate."

## Manual instrumentation
**Covers:** Example 1: AI agents — Manual Instrumentation (`test_llm_app.py`)

- Wrap the agent's top-level function with `@observe` and set trace-level test case fields with `update_current_trace(...)`.
- Verbatim: "Wrap your agent's top-level function with @observe and set the trace-level test case fields with update_current_trace(...). See LLM tracing for the full surface."

```python
import pytest
from deepeval import assert_test
from deepeval.dataset import EvaluationDataset, Golden
from deepeval.metrics import TaskCompletionMetric
from deepeval.tracing import observe, update_current_trace
# 1. Load your dataset of goldens
dataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])
# 2. Instrument your agent
@observe()
def my_ai_agent(query: str) -> str:
    answer = "Pi rounded to 2 decimal places is 3.14."
    update_current_trace(input=query, output=answer)
    return answer
# 3. Evaluate end-to-end on each golden
@pytest.mark.parametrize("golden", dataset.goldens)
def test_llm_app(golden: Golden):
    my_ai_agent(golden.input)
    assert_test(golden=golden, metrics=[TaskCompletionMetric()])
```

## LangChain
**Covers:** Example 1: AI agents — LangChain (`test_langchain_app.py`)

- Pass deepeval's `CallbackHandler` to the agent's `invoke` method (`config={"callbacks": [CallbackHandler()]}`); agent built with `create_agent(model="openai:gpt-4o-mini", tools=[], system_prompt="Answer math questions concisely.")`.
- Verbatim: "Pass deepeval's CallbackHandler to your agent's invoke method. See the LangChain integration for the full surface."

## LangGraph
**Covers:** Example 1: AI agents — LangGraph (`test_langgraph_app.py`)

- Pass deepeval's `CallbackHandler` to the `StateGraph`'s `invoke` method; graph is `StateGraph(MessagesState)` with a `chatbot` node wired `START -> chatbot -> END`, using `init_chat_model("openai:gpt-4o-mini")`.
- Verbatim: "Pass deepeval's CallbackHandler to your StateGraph's invoke method. See the LangGraph integration for the full surface."

## OpenAI
**Covers:** Example 1: AI agents — OpenAI (`test_openai_app.py`)

- Drop-in replace `from openai import OpenAI` with `from deepeval.openai import OpenAI` so every completion call becomes an LLM span automatically; evaluate inside `with trace():` calling `client.chat.completions.create(model="gpt-4o-mini", ...)`.
- Verbatim: "Drop-in replace from openai import OpenAI with from deepeval.openai import OpenAI — every completion call becomes an LLM span automatically. See the OpenAI integration for the full surface."

## Pydantic AI
**Covers:** Example 1: AI agents — Pydantic AI (`test_pydantic_ai_app.py`)

- Pass `DeepEvalInstrumentationSettings()` to the `Agent`'s `instrument` keyword (`Agent("openai:gpt-5", system_prompt="Answer in one short sentence.", instrument=DeepEvalInstrumentationSettings())`), then `agent.run_sync(golden.input)`.
- Verbatim: "Pass DeepEvalInstrumentationSettings() to your Agent's instrument keyword. See the Pydantic AI integration for the full surface."

## AgentCore (Bedrock) + Strands
**Covers:** Example 1: AI agents — AgentCore (`test_agentcore_app.py`)

- Call `instrument_agentcore()` before creating the `BedrockAgentCoreApp`; it also instruments Strands agents running inside AgentCore. Agent uses `Agent(model="amazon.nova-lite-v1:0")` with an `@app.entrypoint def invoke(payload)` returning `{"result": result.message}`.
- Verbatim: "Call instrument_agentcore() before creating your AgentCore app — it also instruments Strands agents running inside AgentCore. See the AgentCore integration for the full surface."

## Strands
**Covers:** Example 1: AI agents — Strands (`test_strands_agent.py`)

- Call `instrument_strands()` before creating or invoking the agent (for AgentCore-hosted Strands, use the AgentCore tab); golden here is `Golden(input="Help me return my order.")` with `Agent(model=OpenAIModel(model_id="gpt-4o-mini"), system_prompt="You are a helpful assistant.")`.
- Verbatim: "Call instrument_strands() before creating or invoking your agent (for AgentCore-hosted Strands, use the AgentCore tab). See the Strands integration for the full surface."

## Anthropic
**Covers:** Example 1: AI agents — Anthropic (`test_anthropic_app.py`)

- Drop-in replace `from anthropic import Anthropic` with `from deepeval.anthropic import Anthropic` so every `messages.create(...)` call becomes an LLM span automatically; evaluated inside `with trace():` with `model="claude-sonnet-4-5", max_tokens=1024`.
- Verbatim: "Drop-in replace from anthropic import Anthropic with from deepeval.anthropic import Anthropic — every messages.create(...) call becomes an LLM span automatically. See the Anthropic integration for the full surface."

## LlamaIndex
**Covers:** Example 1: AI agents — LlamaIndex (`test_llamaindex_app.py`)

- Register deepeval's event handler against LlamaIndex's instrumentation dispatcher: `instrument_llama_index(instrument.get_dispatcher())`; agent is `FunctionAgent(tools=[], llm=OpenAI(model="gpt-4o-mini"), system_prompt="Answer math questions concisely.")`, run via `asyncio.run(agent.run(golden.input))`.
- Verbatim: "Register deepeval's event handler against LlamaIndex's instrumentation dispatcher. See the LlamaIndex integration for the full surface."

## OpenAI Agents
**Covers:** Example 1: AI agents — OpenAI Agents (`test_openai_agents_app.py`)

- Register `DeepEvalTracingProcessor` once via `add_trace_processor(DeepEvalTracingProcessor())`, then build the agent with deepeval's `Agent` shim (`Agent(name="math_agent", instructions="Answer math questions concisely.")`) and run `Runner.run_sync(agent, golden.input)`.
- Verbatim: "Register DeepEvalTracingProcessor once, then build your agent with deepeval's Agent shim. See the OpenAI Agents integration for the full surface."

## Google ADK
**Covers:** Example 1: AI agents — Google ADK (`test_google_adk_app.py`)

- Call `instrument_google_adk()` once before building the `LlmAgent(model="gemini-2.0-flash", name="assistant", instruction="Answer math questions concisely.")`, run through `InMemoryRunner(agent=agent, app_name="deepeval-google-adk")` with a `run_async` helper that returns the final response text.
- Verbatim: "Call instrument_google_adk() once before building your LlmAgent. See the Google ADK integration for the full surface."

## CrewAI
**Covers:** Example 1: AI agents — CrewAI (`test_crewai_app.py`)

- Call `instrument_crewai()` once, then build the crew with deepeval's `Crew` and `Agent` shims; tutor agent has `role="Math Tutor"`, `goal="Answer math questions accurately and concisely."`, `backstory="An experienced tutor who explains simple math clearly."`, task `description="{question}"` with `expected_output="Pi rounded to 2 decimal places is 3.14."`, run via `crew.kickoff({"question": golden.input})`.
- Verbatim: "Call instrument_crewai() once, then build your crew with deepeval's Crew and Agent shims. See the CrewAI integration for the full surface."

## Running the suite
**Covers:** Example 1: AI agents — run command

- Verbatim: "Then run the whole suite with a single command:"
- Command: `deepeval test run test_llm_app.py`
- Verbatim: "That's it. You can get started with the full walkthrough in the AI agent evaluation quickstart."
