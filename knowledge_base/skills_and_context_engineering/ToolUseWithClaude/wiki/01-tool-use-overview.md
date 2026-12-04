> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tool Use Overview

**In one sentence:** Tool use lets Claude return a structured call to a function (yours, run by your app, or Anthropic's, run on Anthropic's servers), decided by the request and the tool description, and you pay normal token prices plus a fixed tool-use system prompt overhead and any server-tool usage fees.

## Key points
- Tool use (also called function calling) lets Claude call functions you define or that Anthropic provides; Claude decides when to call based on the user's request and the tool's description.
- Tools differ mainly by where code executes: client tools (user-defined, plus Anthropic-schema tools like bash and text_editor) run in your app; server tools (web_search, web_fetch, code_execution, tool_search) run on Anthropic's infrastructure.
- For client tools, Claude responds with `stop_reason: "tool_use"` and one or more `tool_use` blocks; your code runs the operation and sends back a `tool_result` block in a second request.
- With the default `tool_choice` of `{"type": "auto"}`, Claude chooses each turn whether to call a tool; system prompt wording ("Use the tools to investigate before responding." / "Always call a tool first before responding.") makes it call more, and "Use your judgment..." keeps it conservative. To force a call, set `tool_choice`.
- When required parameters are missing, Claude Opus is much more likely to ask for them; Claude Sonnet might ask but might infer a value (e.g. guessing "New York, NY" for "What's the weather?"). This is not guaranteed.
- Pricing: input tokens (including the `tools` parameter), output tokens, plus extra usage-based charges for server tools (e.g. web search per search). Client tools cost the same as any request.
- A tool-use system prompt is added automatically: 286 tokens for Opus 5.5 and Sonnet 5.5 (auto/none), 496 (auto/none) and 588 (any/tool) for Haiku 4.5. Older models range from 264 to 804 tokens.
- Tool Runner in the SDK can run tools and return results automatically, skipping the hand-written round trip.

---

## Overview and minimal server-tool example
Tool use returns a structured call that your application executes (client tools) or Anthropic executes (server tools). Minimal example with the Web search tool, which Anthropic executes:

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

Claude runs the search on Anthropic's infrastructure and returns cited results in the same response. To call your own function, pass a tool with an `input_schema`, then execute the call when Claude returns a `tool_use` block.

## How tool use works
Server tools show results directly without you handling execution, unless Claude calls the tool in the same group of parallel tool calls as one of your client tools (see "Stop reasons and fallback").

Round trip for a client tool (`get_weather`):
1. First request defines the tool (`name`, `description`, `input_schema` with a required `location` string) and uses `tool_choice={"type": "auto", "disable_parallel_tool_use": True}` (at most one tool call per turn).
2. Response carries a `tool_use` block (name, input, id).
3. Your code runs the lookup and appends the assistant content plus a user message with a `tool_result` block carrying `tool_use_id`.
4. Second request returns the final text.

Output:
```
Claude called get_weather with {"location": "San Francisco, CA"}
The current weather in San Francisco is 15 degrees Celsius with partly cloudy skies.
```

Related: "Handle tool calls" (result formatting, error signaling), "Parallel tool use", Tool Runner, MCP connector, and the Model Context Protocol guide to building an MCP client.

## When Claude uses tools
- Default `auto`: calls a tool when the request maps to the tool's described capability and the answer isn't already in context; answers directly for stable knowledge, creative tasks, and conversational turns.
- Steerable via system prompt (see key points); require a call with `tool_choice`.
- Each server tool's page describes its own trigger boundary.

### When required parameters are missing
Opus is much more likely to notice and ask; Sonnet might ask (especially when prompted to think before the tool request) or infer a value. Example guessed output:

```json
{ "type": "tool_use", "id": "toolu_01A09q90qw90lq917835lq9", "name": "get_weather", "input": { "location": "New York, NY", "unit": "fahrenheit" } }
```

"This behavior is not guaranteed, especially for more ambiguous prompts and for less capable models."

## Choose a tool
| Category | Who executes | Tools |
|---|---|---|
| Your own tools | Your app (you write the schema) | Define tools; Handle tool calls |
| Anthropic-schema client tools | Your app (Anthropic publishes schema and trains Claude on it) | Memory, Bash, Text editor, Computer use, Browser use |
| Server tools | Anthropic infrastructure | Web search, Web fetch, Code execution, Advisor, Tool search, MCP connector |

- Memory: store/retrieve information across conversations in files you control.
- Bash: shell commands in a persistent session.
- Text editor: view and modify text files.
- Computer use: screenshots, mouse and keyboard in a desktop environment.
- Browser use: navigate and interact with webpages in your own browser environment.
- Web search: search beyond the knowledge cutoff, with cited sources.
- Web fetch: full content of web pages and PDFs.
- Code execution: Python and bash in a sandboxed container.
- Advisor: a faster executor model consults a higher-intelligence advisor model mid-generation.
- Tool search: work with thousands of tools by discovering and loading on demand.
- MCP connector: connect to remote MCP servers from the Messages API without a separate MCP client.

## Pricing
Priced on total input tokens (including the `tools` parameter), output tokens, and for server tools extra usage-based pricing. Extra tokens come from the `tools` parameter (names, descriptions, schemas), `tool_use` blocks in requests and responses, and `tool_result` blocks in requests. The API also adds a tool-use system prompt. The table assumes at least 1 tool; with no tools, tool choice `none` adds 0 tokens.

| Model | auto, none | any, tool |
|---|---|---|
| Claude Opus 5.5 | 286 | n/a in source |
| Claude Sonnet 5.5 | 286 | n/a in source |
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

These counts are added to normal input and output tokens. Responses report input and output token counts in usage metrics. See the Models overview for per-model prices; web search and code execution pages give server-tool rates.

## Next steps
- How tool use works: the loop, where tools execute, when to use tools instead of prose.
- Tutorial: Build a tool-using agent, from a single call to a production agentic loop.
- Tool reference: directory of Anthropic-provided tools and optional tool definition properties.

Note: the chunk begins with a cookie-consent banner (Customize / Reject all / Accept all), which carries no technical content.

**Covers:** whole article, from the cookie banner through "Next steps"
