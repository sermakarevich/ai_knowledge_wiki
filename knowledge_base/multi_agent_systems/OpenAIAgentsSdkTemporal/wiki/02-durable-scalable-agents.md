[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Durable, Scalable Agents: OpenAI Agents SDK + Temporal Together
**In one sentence:** You define agents normally with the OpenAI Agents SDK and orchestrate them in a Temporal Workflow, where every agent invocation runs as a Temporal Activity, delivering durability and horizontal scale without adding implementation complexity.
## Key points
- Define agents exactly as with the Agents SDK alone — designate an LLM, provide instructions, supply tools, and designate handoff targets — then orchestrate them inside a Temporal Workflow class with a designated run entrypoint.
- The two key insights are that every agent invocation is executed through a Temporal Activity and, because orchestration runs as a Workflow, Temporal automatically delivers its reliability (retries, state management, crash recovery).
- The mechanism was enabled when OpenAI made the Runner an abstract base class about a month or two ago, allowing Temporal to provide an implementation that creates an Activity per agent invocation and emits data integrating execution into the OpenAI tracing system.
- Handoffs work exactly as before, and code contains "nary a mention of a Temporal Activity" — `await Runner.run(agent, input=prompt)` still produces a visible Activity invocation in the Temporal GUI ("implicit Temporal Activities").
- The deep-research example demonstrates the pattern at scale: a triage agent decides if user input is needed, a clarification agent handles engagement, instruction/planning/search agents conduct research, a writing agent produces the final report, with each agent execution as a separate Activity whether via handoff or parallel Workflow invocation.
- Without Temporal, Agents SDK apps effectively run in a single process with single-process scaling challenges including per-(micro)agent capacity (e.g., little extra triage capacity but much more search-agent capacity); with Temporal each (micro)agent runs in its own process or thread as a loosely-coupled, event-driven system where added Workflow/Activity capacity is used for whatever work arrives.
- Migration is non-breaking: convert existing Agents SDK apps via the outlined steps or build orchestrations as Temporal Workflows from the start, prototype with a local dev instance with zero friction, with the integration open-source in Public Preview.
---
## Let's put them together: Durable, scalable agents
**Covers:** Let's put them together: Durable, scalable agents

The programming model is "largely the same as it would be if you were using the Agents SDK alone, but under the covers, we've done things to make the agents and your agentic application durable."

| Step | What you do |
|---|---|
| 1. Define agents | Exactly as normal: designate LLM, instructions, tools, handoff agents |
| 2. Orchestrate in Workflow | Using Temporal Python SDK, define a class annotated as Workflow definition with a method designated as entrypoint; Workflows are Python code just as agent orchestrations were before |
| 3. Run agents | Define agents in the Workflow and run them with the Runner call; handoffs operate exactly as before |

Key mechanism:

> "every agent invocation is executed through a Temporal Activity, and because the orchestration is now running as a Workflow, Temporal automatically delivers all of the reliability we talked about above."

> "How this is all done is at once simple and clever. Around a month or two ago, OpenAI made the Runner an abstract base class, which allowed Temporal to provide an implementation of that class that would create an Activity for each agent invocation. The integration goes one step further and also emits data that integrates the execution running in these activities into the Open AI tracing system."

Minimal example given (HelloWorldAgent responding only in haikus):

```python
from agents import Agent, Runner
from temporalio import workflow

@workflow.defn
class HelloWorldAgent:
    @workflow.run
    async def run(self, prompt: str) -> str:
        agent = Agent(
            name="Assistant",
            instructions="You only respond in haikus.",
        )
        result = await Runner.run(agent, input=prompt)
        return result.final_output
```

Demo run quoted verbatim:

> `$ uv run openai_agents/run_hello_world_workflow.py "Tell me about quantum computing" Result: Bits dance in twilight, Quantum whispers unfold dreams, New worlds in a chip.`

> "I'd like to draw your attention to the fact that the above code has nary a mention of a Temporal Activity. An agent is defined and run, with the await Runner.run(agent, input=prompt) call, yet in the following screenshot from the Temporal GUI, you can clearly see that an Activity was invoked."

> "Okay, so the first time I saw this → implicit Temporal Activities ← I thought, 'Oh. Now, oh. That's so cool.'"

Deep-research example (built by colleague Steve, extension of research-bot inspired by deep research API cookbook):

- Input: user prompt
- Triage agent decides whether more user input is needed
- If so, clarification agent guides that engagement
- Instruction, planning, and search agents conduct research
- Writing agent produces final report
- Temporal GUI shows every agent execution as a separate Activity, whether via handoff (triage agent handed off to instruction agent) or invoked from the Workflow (numerous, not predetermined search agents invoked in parallel), with corresponding trace in OpenAI dashboard.

> "So here's the tl;dr: you can build durable, reliable, production-ready AI agents using the OpenAI Agents SDK, along with Temporal. And all of that reliability comes without adding any extra complexity to your implementation."

## But wait, that's not all! You also get horizontal scale
**Covers:** But wait, that's not all! You also get horizontal scale

> "In addition to delivering retries, state management and implicit checkpoint-like recovery in the case of an agent crash, this integration brings another very important production-ready feature: scalability!"

| Without Temporal | With Temporal integration |
|---|---|
| Agents SDK applications effectively run in a single process; scaling means managing many app instances and distributing work plus other challenges, including different capacity needs per (micro)agent (e.g., not much more triage capacity but a whole lot more search agent capacity — "eerily reminiscent of microservice scaling challenges") | Each (micro)agent is run in its own process or thread, loosely coupled operationally; add more Workflow and Activity/agent capacity and it is used for whatever work shows up (search agents doing more work than triage agents get the capacity); details beyond scope, "if you're thinking this sounds like an event-driven system, you are absolutely right" |

## Get started building production-ready agents
**Covers:** Get started building production-ready agents

> "You want to build some experimental agents and see potential before investing too much effort in prod-readiness. At the same time, you'd love to avoid throwing away proof-of-concept code when your ideas are ready for prime time."

> "With the integration we've announced here today, you get it all: the ability to get started quickly, all while being on the track for production deployment. You can either take your existing Agent SDK applications and make them production-ready using the steps we've outlined above, or you can build your orchestrations as Temporal Workflows from the get-go. The programming model is intuitive, and we offer a local dev instance to start prototyping with zero friction."

Steps listed:

- Watch the demo video (short version at top of post; Steve's more comprehensive demo recommended; samples in repo; README guidelines on configuring Workflows with the integration).
- Check out the Temporal Python SDK GitHub repo and follow configuration steps.
- Sign up for webinar on September 23rd with Steve, Dominik Kundel from OpenAI, and the author; the first 100 registrants get a limited-edition t-shirt.
- Integration is open-source and in Public Preview — feedback and contributions welcome; join the Temporal community in #topic-ai.
