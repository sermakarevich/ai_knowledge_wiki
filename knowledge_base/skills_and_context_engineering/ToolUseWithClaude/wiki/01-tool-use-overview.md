> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool use with Claude: overview

**In one sentence:** Tool use lets Claude return a structured call to a function (defined by you or by Anthropic) based on the request and the tool's description, where client tools run in your application and server tools run on Anthropic's infrastructure, and you pay for the extra tokens (tool definitions, tool_use/tool_result blocks, and a fixed tool-use system prompt) plus any server-tool usage fees.

## Key points
- Tool use (function calling) means Claude decides when to call a tool from the user's request and the tool's description, then returns a structured call that either your application executes (client tools) or Anthropic executes (server tools).
- Tools differ mainly by where code runs: client tools (user-defined, plus Anthropic-schema tools like `bash` and `text_editor`) run in your app and need a `tool_result` back; server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) run on Anthropic's side.
- The client round trip is: send request with `tools` → Claude replies with `stop_reason: "tool_use"` and `tool_use` block(s) → your code runs the operation → a second request sends a `tool_result` block (with the matching `tool_use_id`) → Claude answers.
- With the default `tool_choice` of `{"type": "auto"}`, Claude decides each turn whether to call a tool; it calls when the request maps to a described capability and the answer isn't in context, and answers directly for stable knowledge, creative tasks, and conversation.
- Tool-calling behavior is steerable by system prompt ("Use the tools to investigate before responding." → more; "Always call a tool first before responding." → even more; "Use your judgment..." → conservative), and `tool_choice` forces a call.
- When required parameters are missing, Claude Opus is much more likely to ask for them; Claude Sonnet might ask but may infer a value (e.g. guessing `"New York, NY"` and `"fahrenheit"`), and this is not guaranteed for ambiguous prompts or less capable models.
- Pricing = input tokens (including the `tools` parameter) + output tokens + extra usage fees for server tools (e.g. web search per search); client tools cost the same as any request.
- The tool-use system prompt adds a fixed token count per model: 286 for Claude Opus 5.5 and Sonnet 5.5 (auto/none), 496 (auto/none) and 588 (any/tool) for Haiku 4.5; none is added if no tools are provided and `tool_choice` is `none`.

---

## What tool use is
Tool use (also called function calling) lets Claude call functions that you define or that Anthropic provides. Claude determines when to call a tool based on the user's request and the tool's description. It then returns a structured call that your application executes (client tools) or that Anthropic executes (server tools).

Minimal server-tool example (Web search, which Anthropic executes for you), in Python:

```python
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    tools=[{"type": "web_search_20260209", "name": "web_search"}],
    messages=[{"role": "user", "content": "What's the latest on the Mars rover?"}],
)
print(response.content)
```

Claude runs the search on Anthropic's infrastructure and returns the cited results in the same response. To have Claude call a function you define, pass a tool with an `input_schema`, then execute the call when Claude returns a `tool_use` block.

## How tool use works
"Tools differ primarily by where the code executes."

| Kind | Examples | Where it runs | What you do |
|---|---|---|---|
| Client tools | user-defined tools; Anthropic-schema tools such as `bash`, `text_editor` | Your application | Receive `stop_reason: "tool_use"` with one or more `tool_use` blocks, execute, send back a `tool_result` |
| Server tools | `web_search`, `web_fetch`, `code_execution`, `tool_search` | Anthropic's infrastructure | See results directly, no execution handling |

Exception: server tool results are not fully hands-off if Claude calls the server tool in the same group of parallel tool calls as one of your client tools (see "Stop reasons and fallback" in the docs).

### The client round trip (get_weather)
1. First request defines a `get_weather` tool (`input_schema` with a required string `location`, described as "City and state, e.g. San Francisco, CA") and sends "What's the weather in San Francisco?". The example sets `tool_choice={"type": "auto", "disable_parallel_tool_use": True}` to ask for at most one tool call per turn.
2. The response carries a `tool_use` block naming the tool and its arguments.
3. Your code runs the lookup (example hard-codes "15 degrees Celsius, partly cloudy").
4. Second request appends the assistant content and a user message with a `tool_result` block (`tool_use_id` = the call's id) so Claude can reply.

Output:
```
Claude called get_weather with {"location": "San Francisco, CA"}
The current weather in San Francisco is 15 degrees Celsius with partly cloudy skies.
```

Pointers: Handle tool calls covers result formatting and error signaling; Parallel tool use covers several tools at once; Tool Runner makes the SDK execute your tools and send results back automatically; "How tool use works" covers the agentic loop; the MCP connector and the guide to building an MCP client cover Model Context Protocol servers.

## When Claude uses tools
- Default `tool_choice` `{"type": "auto"}`: each turn Claude decides to call a tool or respond directly.
- It calls a tool when the request maps to that tool's described capability and the answer isn't already in context.
- It responds directly for stable knowledge, creative tasks, and conversational turns.

Steering through the system prompt:

| Instruction | Effect |
|---|---|
| "Use the tools to investigate before responding." | Light push: increases tool use |
| "Always call a tool first before responding." | Stronger push |
| "Use your judgment about whether to call a tool or respond directly." | Keeps triggering conservative |

To require a tool call rather than rely on prompting, set `tool_choice`. Each server tool's page describes its own trigger boundary.

### When required parameters are missing
If the prompt lacks information for all required parameters, Claude Opus is much more likely to recognize a missing parameter and ask. Claude Sonnet might ask, especially when prompted to think before outputting a tool request, but might also infer a reasonable value. For "What's the weather?" with no location, Sonnet might return:

```json
{ "type": "tool_use", "id": "toolu_01A09q90qw90lq917835lq9", "name": "get_weather",
  "input": { "location": "New York, NY", "unit": "fahrenheit" } }
```

"This behavior is not guaranteed, especially for more ambiguous prompts and for less capable models."

## Choose a tool
Type strings, versions, and beta headers are in the Tool reference.

### Your own tools
You write the schema and your application executes each call. Related pages: Define tools (schemas, descriptions, control of when Claude calls); Handle tool calls (parse `tool_use`, format `tool_result`, handle errors).

### Anthropic-schema client tools
Anthropic publishes the schema and trains Claude on it; your application still executes each call and returns the `tool_result`.
- Memory tool: store and retrieve information across conversations in files you control.
- Bash tool: run shell commands in a persistent session that maintains state.
- Text editor tool: view and modify text files to debug, fix, and improve code.
- Computer use tool: take screenshots and control mouse and keyboard in a desktop environment.
- Browser use tool: navigate, read, and interact with webpages in your own browser environment.

### Server tools
Run on Anthropic's infrastructure, with no handler code in your application.
- Web search tool: search beyond the knowledge cutoff, with cited sources.
- Web fetch tool: retrieve full content of specified web pages and PDF documents.
- Code execution tool: run Python and bash in a sandboxed container to analyze data and generate files.
- Advisor tool: let a faster executor model consult a higher-intelligence advisor model mid-generation.
- Tool search tool: work with thousands of tools by discovering and loading them on demand.
- MCP connector: connect to remote MCP servers from the Messages API without a separate MCP client.

## Pricing
Requests are priced on: total input tokens (including the `tools` parameter), output tokens generated, and for server tools, extra usage-based pricing (e.g. web search charges per search). Client-side tools are priced like any other Claude API request.

Extra tokens come from: the `tools` parameter (names, descriptions, schemas); `tool_use` blocks in requests and responses; `tool_result` blocks in requests. The API also automatically adds a special tool-use system prompt. The table assumes at least 1 tool is provided; with no tools, a tool choice of `none` uses 0 additional system prompt tokens.

| Model | auto, none | any, tool |
|---|---|---|
| Claude Opus 5.5 | 286 | n/a listed |
| Claude Sonnet 5.5 | 286 | n/a listed |
| Claude Haiku 4.5 | 496 | 588 |
| Claude Opus 5 | 286 | 406 |
| Claude Opus 4.8 | 290 | 410 |
| Claude Opus 4.7 | 675 | 804 |
| Claude Opus 4.6 | 497 | 589 |
| Claude Opus 4.5 | 496 | 588 |
| Claude Opus 4.1 | 313 | 315 |
| Claude Opus 4 | 313 | 315 |
| Claude Sonnet 5 | 354 | 474 |
| Claude Sonnet 4.6 | 497 | 589 |
| Claude Sonnet 4.5 | 496 | 588 |
| Claude Sonnet 4 | 313 | 315 |
| Claude Haiku 3.5 | 264 | 355 |

These counts are added to normal input and output tokens for total cost. Per-model prices are in the Models overview. Responses report input and output token counts in usage metrics. Some server tools add usage charges on top of tokens (see Web search tool and Code execution tool).

## Next steps
- How tool use works: the tool use loop, where tools execute, when to use tools instead of prose.
- Tutorial: Build a tool-using agent: from a single tool call to a production-ready agentic loop.
- Tool reference: directory of Anthropic-provided tools and optional tool definition properties.

**Covers:** the whole page (the chunk title "Cookie settings" is only a cookie banner; the body is the full article), from the intro through "Next steps".
