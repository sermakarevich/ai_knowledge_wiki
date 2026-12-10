# Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework
Source: https://deepeval.com/blog/eval-driven-development
PDF: https://deepeval.com/blog/eval-driven-development (no source.pdf in run dir; article source, no local PDF)
Kind: article
Fetched: 2026-11-13T06:31:35.266430+00:00
Tool: urllib

Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework

💥 Introducing JevEval: Jev-as-a-Judge for LLM evaluation.Read the post →

# Eval Driven Development: What it is, how to do it right, and real examples to learn from

Eval driven development is the practice of building LLM applications around evals first. Here's what it is, how to do it right, and the common mistakes to avoid.

Copy MarkdownOpen

First authorJeffrey Ip

Community

When you set out to build an AI app, there are two ways to go about it. The bottom-up approach is the default: start building, wire up the agent, and figure out whether it's any good later. The top-down approach flips the order — you first define the standards that separate a good AI app from a great one, then build toward them.

Eval driven development is the top-down approach, and the standards are your evals.

It borrows the spirit of test-driven development, but if you treat it exactly like TDD you'll burn your API budget and learn the wrong lessons.

This post covers what eval driven development is, how to do it right, the mistakes that quietly waste everyone's time, and how it all comes together — whether you're writing the code yourself or letting a coding agent do it for you.

## What is Eval Driven Development?

Eval driven development (EDD) is the process of using evals to iterate on LLM apps and AI agents. It is a 3-step process as follows:

Curate a dataset with a reasonable number of goldens (~100), ideally including expected outputs.

Define around 3-5 metrics that correlate well to how your AI agent performs.

Iterate until all metrics pass on your test cases.

Here's a visual diagram to show what this process looks like:

If you're building AI agents, these metrics might also expand into evaluating sub-agents — something we call component-level evaluation.

If you come from a traditional software engineering background, this probably sounds like the AI equivalent of Test-Driven Development (TDD). While the core philosophy is similar, treating EDD exactly like TDD—and trying to map their concepts 1:1—will quickly lead to bottlenecks, high API costs, and frustration.

## How to do eval driven development right

The biggest mistake developers make when adopting EDD is treating it exactly like TDD. Here is why that doesn't work:

FeatureEval-Driven Development (EDD)Test-Driven Development (TDD)

Quantity vs QualityHigh quality, low quantity (~100 goldens)As many tests as possible

CostExpensive, LLM API callsEssentially free

SpeedTakes time (LLM generation and evaluation)Instantaneous

NatureSubjective (LLM-as-a-judge, fuzzy matching)Objective (pass/fail)

The good news is, while EDD is inherently harder and more expensive than TDD, it doesn't mean you can't find the same level of success. The key difference is that EDD forces you to focus on things that actually matter, rather than optimizing for vanity metrics or 100% test coverage.

Because eval-driven development is expensive and takes time to run, you must rely on high-quality datasets rather than sheer volume. After working with dozens of enterprise customers, our recommendation is simple: start with 100 goldens, and scale to 500 at most. The worst mistake you can make is auto-generating so many test cases that your dataset devolves into meaningless AI slop.

In fact, research like the LIMA: Less Is More for Alignment paper shows that just 1,000 carefully curated examples can align a 65B parameter model to perform on par with GPT-4. The same principle applies to evals: a small, high-quality dataset of ~100 goldens is far more effective than thousands of low-quality, auto-generated test cases.

## Evals that matter in eval driven development

When you're paying for every test run and waiting for LLMs to evaluate other LLMs, you simply can't afford to test everything.

So the real question becomes: what does "success" look like for your AI app?

This is the hardest part, and it's exactly where most people get stuck. By far the most common question I get is some version of:

"Can you please tell me what metrics other companies in my industry use?"

"I'm building an agent for [insert use case here], which metrics should I pick?"

I completely understand why these questions come up. When you're early and under pressure to ship, it's natural to look for a checklist someone else has already validated. But the honest answer is that no one outside your team can hand you that list — and that's not a limitation, it's actually good news. Why? Because that's where moats come from, insights into your product that someone can't easily copy.

### Finding what matters

The reason I can't pick your metrics for customers is that I don't know what success looks like for their AI app, and more often than not, I usually haven't ever seen their customers interacting with their AI.

What I do know however, is the TaskCompletionMetric works almost everywhere — while the custom G-Eval criteria that truly move the needle have to come from your understanding of what "good" looks like for your users.

When that definition of "good" can be written as explicit bounded questions, JevEval gives you another custom-metric path: Jev answers each question with calibrated probabilities, and DeepEval calculates the score with fixed math.

This is where human-in-the-loop annotations come in: divide the work across your team, annotate how 100 or so of your AI's outputs actually perform, and then figure out which combination of metrics has the highest alignment rate to those human judgments. But that's a story for another day.

## Types of harnesses for eval driven development

There's really two dimensions to decide on the tests to setup for EDD. The first dimension is about the nature of the concern:

Security: Prompt injection, toxicity, PII leakage, and jailbreaks. These are non-negotiable—if your agent is insecure, nothing else matters.

Functionality: Does the agent actually do what it's supposed to do? This covers task completion, tool calling accuracy, and factual correctness (hallucination).

While the second, is the type of eval harness to setup around your eval driven development workflow:

Unit tests: These evaluate specific components of your agent. For example, if your agent has a retrieval step, you should evaluate context precision and recall independently of the final generation. If it uses a tool, evaluate the tool selection accuracy.

Regression tests: These are end-to-end evaluations run on your curated dataset of goldens. You run these every time you change the prompt, swap the model, or tweak the agent architecture to ensure you haven't degraded overall performance.

Both work, and they're not mutually exclusive. The examples below show how to run unit-tests on different types of AI applications, assuming you have access to the source code of the AI app you're building.

### Example 1: AI agents

Typically this involves the same three steps: load your dataset, instrument your agent, and evaluate. Here's what that looks like across some common AI agent frameworks:

Manual InstrumentationLangChainLangGraphOpenAIPydantic AIAgentCoreStrandsAnthropicLlamaIndexOpenAI AgentsGoogle ADKCrewAI

test_llm_app.py

import pytestfrom deepeval import assert_testfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetricfrom deepeval.tracing import observe, update_current_trace# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agent@observe()def my_ai_agent(query: str) -> str:    answer = "Pi rounded to 2 decimal places is 3.14."    update_current_trace(input=query, output=answer)    return answer# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_llm_app(golden: Golden):    my_ai_agent(golden.input)    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Wrap your agent's top-level function with @observe and set the trace-level test case fields with update_current_trace(...). See LLM tracing for the full surface.

test_langchain_app.py

import pytestfrom langchain.agents import create_agentfrom deepeval import assert_testfrom deepeval.integrations.langchain import CallbackHandlerfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentagent = create_agent(    model="openai:gpt-4o-mini",    tools=[],    system_prompt="Answer math questions concisely.",)# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_langchain_app(golden: Golden):    agent.invoke(        {"messages": [{"role": "user", "content": golden.input}]},        config={"callbacks": [CallbackHandler()]},    )    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Pass deepeval's CallbackHandler to your agent's invoke method. See the LangChain integration for the full surface.

test_langgraph_app.py

import pytestfrom langchain.chat_models import init_chat_modelfrom langgraph.graph import StateGraph, MessagesState, START, ENDfrom deepeval import assert_testfrom deepeval.integrations.langchain import CallbackHandlerfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentllm = init_chat_model("openai:gpt-4o-mini")def chatbot(state: MessagesState):    return {"messages": [llm.invoke(state["messages"])]}graph = (    StateGraph(MessagesState)    .add_node(chatbot)    .add_edge(START, "chatbot")    .add_edge("chatbot", END)    .compile())# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_langgraph_app(golden: Golden):    graph.invoke(        {"messages": [{"role": "user", "content": golden.input}]},        config={"callbacks": [CallbackHandler()]},    )    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Pass deepeval's CallbackHandler to your StateGraph's invoke method. See the LangGraph integration for the full surface.

test_openai_app.py

import pytestfrom deepeval import assert_testfrom deepeval.openai import OpenAIfrom deepeval.tracing import tracefrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agent (drop-in replace `from openai import OpenAI`)client = OpenAI()# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_openai_app(golden: Golden):    with trace():        client.chat.completions.create(            model="gpt-4o-mini",            messages=[                {"role": "system", "content": "Answer in one short sentence."},                {"role": "user", "content": golden.input},            ],        )    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Drop-in replace from openai import OpenAI with from deepeval.openai import OpenAI — every completion call becomes an LLM span automatically. See the OpenAI integration for the full surface.

test_pydantic_ai_app.py

import pytestfrom pydantic_ai import Agentfrom deepeval import assert_testfrom deepeval.integrations.pydantic_ai import DeepEvalInstrumentationSettingsfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentagent = Agent(    "openai:gpt-5",    system_prompt="Answer in one short sentence.",    instrument=DeepEvalInstrumentationSettings(),)# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_pydantic_ai_app(golden: Golden):    agent.run_sync(golden.input)    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Pass DeepEvalInstrumentationSettings() to your Agent's instrument keyword. See the Pydantic AI integration for the full surface.

test_agentcore_app.py

import pytestfrom bedrock_agentcore import BedrockAgentCoreAppfrom strands import Agentfrom deepeval import assert_testfrom deepeval.integrations.agentcore import instrument_agentcorefrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentinstrument_agentcore()app = BedrockAgentCoreApp()agent = Agent(model="amazon.nova-lite-v1:0")@app.entrypointdef invoke(payload):    result = agent(payload["prompt"])    return {"result": result.message}# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_agentcore_app(golden: Golden):    invoke({"prompt": golden.input})    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Call instrument_agentcore() before creating your AgentCore app — it also instruments Strands agents running inside AgentCore. See the AgentCore integration for the full surface.

test_strands_agent.py

import pytestfrom strands import Agentfrom strands.models.openai import OpenAIModelfrom deepeval import assert_testfrom deepeval.integrations.strands import instrument_strandsfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="Help me return my order.")])# 2. Instrument your agentinstrument_strands()agent = Agent(    model=OpenAIModel(model_id="gpt-4o-mini"),    system_prompt="You are a helpful assistant.",)# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_strands_agent(golden: Golden):    agent(golden.input)    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Call instrument_strands() before creating or invoking your agent (for AgentCore-hosted Strands, use the AgentCore tab). See the Strands integration for the full surface.

test_anthropic_app.py

import pytestfrom deepeval import assert_testfrom deepeval.anthropic import Anthropicfrom deepeval.tracing import tracefrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agent (drop-in replace `from anthropic import Anthropic`)client = Anthropic()# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_anthropic_app(golden: Golden):    with trace():        client.messages.create(            model="claude-sonnet-4-5",            max_tokens=1024,            system="Answer in one short sentence.",            messages=[{"role": "user", "content": golden.input}],        )    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Drop-in replace from anthropic import Anthropic with from deepeval.anthropic import Anthropic — every messages.create(...) call becomes an LLM span automatically. See the Anthropic integration for the full surface.

test_llamaindex_app.py

import asyncioimport pytestfrom llama_index.llms.openai import OpenAIfrom llama_index.core.agent import FunctionAgentimport llama_index.core.instrumentation as instrumentfrom deepeval import assert_testfrom deepeval.integrations.llama_index import instrument_llama_indexfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentinstrument_llama_index(instrument.get_dispatcher())agent = FunctionAgent(    tools=[],    llm=OpenAI(model="gpt-4o-mini"),    system_prompt="Answer math questions concisely.",)# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_llamaindex_app(golden: Golden):    asyncio.run(agent.run(golden.input))    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Register deepeval's event handler against LlamaIndex's instrumentation dispatcher. See the LlamaIndex integration for the full surface.

test_openai_agents_app.py

import pytestfrom agents import Runner, add_trace_processorfrom deepeval import assert_testfrom deepeval.openai_agents import Agent, DeepEvalTracingProcessorfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentadd_trace_processor(DeepEvalTracingProcessor())agent = Agent(    name="math_agent",    instructions="Answer math questions concisely.",)# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_openai_agents_app(golden: Golden):    Runner.run_sync(agent, golden.input)    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Register DeepEvalTracingProcessor once, then build your agent with deepeval's Agent shim. See the OpenAI Agents integration for the full surface.

test_google_adk_app.py

import asyncioimport pytestfrom google.adk.agents import LlmAgentfrom google.adk.runners import InMemoryRunnerfrom google.genai import typesfrom deepeval import assert_testfrom deepeval.integrations.google_adk import instrument_google_adkfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentinstrument_google_adk()agent = LlmAgent(model="gemini-2.0-flash", name="assistant", instruction="Answer math questions concisely.")runner = InMemoryRunner(agent=agent, app_name="deepeval-google-adk")async def run_agent(prompt: str) -> str:    session = await runner.session_service.create_session(app_name="deepeval-google-adk", user_id="demo-user")    message = types.Content(role="user", parts=[types.Part(text=prompt)])    async for event in runner.run_async(user_id="demo-user", session_id=session.id, new_message=message):        if event.is_final_response() and event.content:            return "".join(part.text for part in event.content.parts if getattr(part, "text", None))    return ""# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_google_adk_app(golden: Golden):    asyncio.run(run_agent(golden.input))    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Call instrument_google_adk() once before building your LlmAgent. See the Google ADK integration for the full surface.

test_crewai_app.py

import pytestfrom crewai import Taskfrom deepeval import assert_testfrom deepeval.integrations.crewai import instrument_crewai, Crew, Agentfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.metrics import TaskCompletionMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="What is pi rounded to 2 decimal places?")])# 2. Instrument your agentinstrument_crewai()tutor = Agent(    role="Math Tutor",    goal="Answer math questions accurately and concisely.",    backstory="An experienced tutor who explains simple math clearly.",)task = Task(    description="{question}",    expected_output="Pi rounded to 2 decimal places is 3.14.",    agent=tutor,)crew = Crew(agents=[tutor], tasks=[task])# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_crewai_app(golden: Golden):    crew.kickoff({"question": golden.input})    assert_test(golden=golden, metrics=[TaskCompletionMetric()])

Call instrument_crewai() once, then build your crew with deepeval's Crew and Agent shims. See the CrewAI integration for the full surface.

Then run the whole suite with a single command:

deepeval test run test_llm_app.py

That's it. You can get started with the full walkthrough in the AI agent evaluation quickstart.

### Example 2: RAG pipelines

For RAG, the same three steps apply, except you score the answer against the chunks it retrieved using RAG metrics like answer relevancy and faithfulness. The key is capturing the retrieval_context at evaluation time, since that's what metrics like faithfulness check the answer against:

test_rag.py

import pytestfrom deepeval import assert_testfrom deepeval.dataset import EvaluationDataset, Goldenfrom deepeval.tracing import observe, update_current_tracefrom deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric# 1. Load your dataset of goldensdataset = EvaluationDataset(goldens=[Golden(input="How do I reset my password?")])# 2. Instrument your RAG pipeline (capture retrieval_context for grounding)@observe()def rag_pipeline(query: str) -> str:    chunks = retrieve(query)            # your retrieval logic    answer = generate(query, chunks)    # your LLM call    update_current_trace(input=query, output=answer, retrieval_context=chunks)    return answer# 3. Evaluate end-to-end on each golden@pytest.mark.parametrize("golden", dataset.goldens)def test_rag(golden: Golden):    rag_pipeline(golden.input)    assert_test(golden=golden, metrics=[AnswerRelevancyMetric(), FaithfulnessMetric()])

Then run the whole suite with a single command:

deepeval test run test_rag.py

That's it. You can get started with the full walkthrough in the RAG evaluation quickstart.

### Example 3: multi-turn chatbots

For chatbots, the unit of evaluation is the whole conversation rather than a single response. Instead of pre-writing turns, you start from a scenario and let ConversationSimulator drive a multi-turn conversation against your chatbot, then score each simulated conversation with multi-turn metrics like turn relevancy and knowledge retention:

test_chatbot.py

import pytestfrom typing import Listfrom deepeval import assert_testfrom deepeval.dataset import EvaluationDataset, ConversationalGoldenfrom deepeval.test_case import Turnfrom deepeval.simulator import ConversationSimulatorfrom deepeval.metrics import TurnRelevancyMetric, KnowledgeRetentionMetric# 1. Load your dataset of conversational goldensdataset = EvaluationDataset(goldens=[    ConversationalGolden(        scenario="User wants to buy a VIP ticket to a Coldplay concert.",        expected_outcome="Successful purchase of a ticket.",    ),])# 2. Simulate conversations by wrapping your chatbot in a callbackasync def model_callback(input: str, turns: List[Turn], thread_id: str) -> Turn:    response = await your_chatbot(input, turns, thread_id)  # your chatbot    return Turn(role="assistant", content=response)simulator = ConversationSimulator(model_callback=model_callback)test_cases = simulator.simulate(conversational_goldens=dataset.goldens, max_user_simulations=10)# 3. Evaluate each simulated conversation end-to-end@pytest.mark.parametrize("test_case", test_cases)def test_chatbot(test_case):    assert_test(test_case=test_case, metrics=[TurnRelevancyMetric(), KnowledgeRetentionMetric()])

Then run the whole suite with a single command:

deepeval test run test_chatbot.py

That's it. You can get started with the full walkthrough in the chatbot evaluation quickstart.

## Evals driven development in Claude Code or any other coding assistant

Everything above assumed you're the one writing the test files. Increasingly, you're not — your coding agent is. Developers don't write as much code by hand anymore; we describe what we want and let Claude Code (or Cursor, Codex, and the rest) do the typing.

That shift is exactly why the eval harness matters more than ever. I wrote a whole article on what an eval harness is and why it's the one piece a coding agent's own harness doesn't ship with: there's no assertEqual for "was this response faithful?" A coding agent can write deterministic code and check it with lint and unit tests, but it can't tell whether the agent it just wrote actually behaves — unless you hand it an eval harness to measure against.

DeepEval is that harness. Install the DeepEval skill once:

npx skills add confident-ai/deepeval --skill "deepeval"

Then say something like "add evals to this repo and fix the failing ones." From there your coding agent drives the EDD loop itself — generating datasets, running deepeval test run, reading the failures, and iterating until the metrics pass:

The result is subtle but important: you're no longer shipping whatever the model wrote on the first pass. You're shipping the version that survived the evals — a deliberate choice, not a side effect of the model being good. The full loop, including every CLI command the agent shells out to, is documented in Vibe Coding with DeepEval.

## Conclusion: Start small, iterate fast

Eval driven development isn't about building a massive test suite from day one. It's about establishing a baseline of quality that gives you the confidence to iterate on your AI agent. Start with a small, high-quality dataset, pick a few metrics that actually matter, and use them to guide your development.

DeepEval is built specifically for this workflow, providing the metrics, dataset management, and testing infrastructure you need to do EDD right. It's free and 100% open-source on ⭐ GitHub.

## FAQs

What is eval driven development (EDD)?

A three-step loop: curate ~100 goldens, define 3-5 metrics that correlate with how your app performs, then iterate until those metrics pass.

How is EDD different from test-driven development (TDD)?

TDD tests are objective, free, and instant, so you write as many as possible. EDD evals are subjective (oftenLLM-as-a-judge), cost money, and take time — so you keep the dataset small and high quality.

How many goldens do I need for EDD?

Start with ~100 high-quality goldens and scale to 500 at most. Quality beats quantity — see theLIMA paper — and auto-generating thousands of low-quality cases just turns your dataset into AI slop.

What should I actually evaluate?

Security (prompt injection, toxicity, PII leakage) and functionality (task completion, tool-calling accuracy, factual correctness). Which specific metrics matter most is product-specific — annotate ~100 of your outputs and pick the metrics with the highest alignment to those human judgments.

Unit tests or regression tests for EDD?

Both. Unit tests score individual components in isolation (component-level evals), while regression tests run end-to-end over your full dataset whenever you change a prompt, model, or the architecture.

Can I do EDD with a coding agent like Claude Code or Cursor?

Yes. Install the DeepEvaleval harness skill (npx skills add confident-ai/deepeval --skill "deepeval"), and your agent drives the loop itself. SeeVibe Coding with DeepEval.

How does eval driven development work for enterprise teams?

DeepEval runs locally and isopen-source, and covers the development side of EDD: datasets, regression tests, and CI gates. For enterprise teams,Confident AI closes the loop in production as one system for AI quality: failing production traces become goldens for the next eval, and AI governance enforces release gates across every project.

Eval harness: What it is, how to use it, and why you should care

An eval harness is the infrastructure that runs your LLM evaluations end to end. Here's what it is, why it matters, and what a good one looks like.

Build and Evaluate a Multi-Turn Chatbot Using DeepEval

Improve chatbot performance by evaluating conversation quality, memory, and custom metrics using DeepEval.

### On this page

What is Eval Driven Development?How to do eval driven development rightEvals that matter in eval driven developmentFinding what mattersTypes of harnesses for eval driven developmentExample 1: AI agentsExample 2: RAG pipelinesExample 3: multi-turn chatbotsEvals driven development in Claude Code or any other coding assistantConclusion: Start small, iterate fastFAQs
