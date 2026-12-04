> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Tool use with Claude - Claude Platform Docs — In Plain Language

## What is this about?

Claude is a language model. On its own it can only write text. It cannot check today's weather, look up your orders, or run a program.

**Tool use** (also called *function calling*) fixes this. You give Claude a list of tools. Each tool has a name, a short description, and a list of the inputs it needs. When a question needs a tool, Claude does not answer in prose. It sends back a neat, structured request, such as "please run `get_weather` with location = San Francisco".

Claude decides when to ask for a tool. It bases that decision on two things: what the user asked, and how you described the tool.

This page of the docs is the overview. It covers:

- the kinds of tools that exist,
- the back-and-forth that happens when Claude uses one,
- how to nudge Claude to use tools more or less,
- what it costs.

## Why does it matter?

- **Claude gets access to the real world.** Without tools it only knows what it learned in training. With tools it can search the web, read files, run code, and use your own systems.
- **You stay in control.** For tools that run in your app, Claude only *asks*. Your code does the actual work. You decide what is allowed.
- **Costs are predictable.** There is no special "tool fee" for your own tools. You pay normal token prices, plus a small fixed overhead (see below). Only some Anthropic-run tools, such as web search, add a usage fee.
- **It is the base of AI agents.** An agent is mostly Claude calling tools in a loop until the job is done. This page describes the basic step of that loop.

## How does it work?

### Two places where a tool can run

| Kind | Who runs the code | Examples |
|---|---|---|
| Your own tools | Your app. You write the description. | Any function you define |
| Anthropic-designed tools that you run | Your app. Anthropic published the format and trained Claude on it. | Memory, bash, text editor, computer use, browser use |
| Server tools | Anthropic's computers | Web search, web fetch, code execution, advisor, tool search, MCP connector |

Server tools are the easy case. You list the tool in your request. Claude runs it on Anthropic's side, and the answer, with sources, comes back in one response. Your code does nothing.

### The round trip for a tool you run yourself

Take a weather question:

1. **You send** the question and the tool definition: name, description, and the inputs it needs, such as a `location` text field.
2. **Claude replies** with a `tool_use` block. It carries the tool name, the inputs, and an ID. The reply is marked `stop_reason: "tool_use"`, which means "I am waiting on you".
3. **Your code runs** the real weather lookup.
4. **You send a second request.** It includes Claude's tool request and a `tool_result` block with the answer. The block carries the same ID, so Claude knows which request it answers.
5. **Claude writes the final answer**: "It is 15 °C and partly cloudy in San Francisco."

The SDK has a **Tool Runner** that does steps 3 and 4 for you. You skip the hand-written loop.

### Controlling when Claude calls a tool

- **Default (`auto`)**: Claude decides each turn. It calls a tool when the question fits a tool and the answer is not already in the conversation. It answers directly for general knowledge, creative writing, or small talk.
- **System prompt wording matters.** "Use the tools to investigate before responding" or "Always call a tool first" makes it call more. "Use your judgment" keeps it cautious.
- **To force a call**, set `tool_choice`.
- **You can allow only one call per turn** with `disable_parallel_tool_use`. The default lets Claude ask for several at once.

### When the user leaves something out

Say the tool needs a location and the user asks "What's the weather?". The models behave differently:

- **Opus** is much more likely to ask "Which city?".
- **Sonnet** might ask. It might also guess, for example "New York, NY".

The docs say outright that this is *not guaranteed*, especially for vague prompts and weaker models. If a wrong guess would be costly, check the inputs in your own code.

### What it costs

You pay for:

- input tokens, which include the tool definitions you send,
- output tokens, which include Claude's tool requests,
- the `tool_result` text you send back,
- a **hidden system prompt** that Anthropic adds whenever tools are on,
- usage fees for server tools. Web search, for example, is charged per search.

The hidden prompt is small. It is 286 tokens for Opus 5.5 and Sonnet 5.5, and 496 to 588 for Haiku 4.5. Older models range from 264 to 804. A token is roughly three-quarters of a word, so this is about a short paragraph.

## Where can this be used?

- **Questions about live data**: weather, stock prices, order status, today's news (web search or your own function).
- **Company systems**: look up a customer, create a ticket, query a database.
- **Coding helpers**: read and edit files (text editor), run commands (bash), run Python safely (code execution).
- **Remembering things between chats**: the memory tool stores notes in files you control.
- **Using software like a person**: computer use (screenshots, mouse, keyboard) and browser use.
- **Large tool collections**: tool search lets Claude find the right tool among thousands instead of loading them all.
- **Second opinions**: the advisor tool lets a fast model consult a smarter one mid-answer.
- **Plugging into other services**: the MCP connector links to remote tool servers.

## Conclusions & takeaways

1. **Claude never runs your code.** It writes a request, and your app (or Anthropic's server) does the work. This is why you can trust it with real systems.
2. **Good descriptions matter a lot.** Claude picks tools from the name and description you give. Vague descriptions lead to wrong or missed calls.
3. **Check where the tool runs.** Server tools need almost no code from you. Client tools need you to handle the `tool_use` and `tool_result` round trip, or use the Tool Runner.
4. **Steer with the system prompt and `tool_choice`.** Do not assume Claude will always call, or always skip, a tool.
5. **Don't rely on Claude to ask for missing details.** Opus is better at it than Sonnet, but neither is guaranteed.
6. **The cost is mostly the usual one.** Count your tool definitions as input tokens. Add the small fixed overhead and any server-tool fees.
7. **Next reading** in the docs: handling tool calls and errors, parallel tool use, the tool reference, and a tutorial on building a full tool-using agent.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Tool use / function calling | Claude asks for a function to be run instead of only writing text. |
| Client tool | A tool whose code runs in your own app. |
| Server tool | A tool that Anthropic runs on its computers, such as web search. |
| `tool_use` block | Claude's structured request: tool name, inputs, and an ID. |
| `tool_result` block | Your reply to that request, carrying the same ID. |
| `stop_reason` | A label saying why Claude stopped. `"tool_use"` means it is waiting for your tool result. |
| `tool_choice` | A setting for whether Claude may, must, or must not call a tool. |
| `input_schema` | A description of the inputs a tool needs, with names and types. |
| Tool Runner | An SDK helper that runs the tool and sends the result back for you. |
| Token | A small piece of text, about three-quarters of a word, used for pricing. |
| MCP (Model Context Protocol) | A shared standard for connecting AI models to outside tools and data. |
