---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Tool use with Claude - Claude Platform Docs

### Q1. What does Claude actually do when it "uses a tool", and what decides when it does so?
> [!tip]- Answer
> Claude returns a structured call to a function; it does not run anything itself. It decides based on the user's request and the tool's description. Your application or Anthropic then executes the call. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q2. What is the main difference between client tools and server tools, and which tools belong to each group?
> [!tip]- Answer
> They differ by where the code runs. Client tools (your own tools, plus Anthropic-schema tools like `bash` and `text_editor`) run in your app and need a `tool_result` sent back. Server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`) run on Anthropic's infrastructure. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q3. Walk through the four steps of the client round trip, and name the field that links the result to the call.
> [!tip]- Answer
> You send a request with `tools`; Claude replies with `stop_reason: "tool_use"` and a `tool_use` block; your code runs the operation; a second request sends a `tool_result` block, and Claude answers. The `tool_result` carries a `tool_use_id` matching the call's id. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q4. With the default `tool_choice`, when does Claude call a tool and when does it answer directly? How can you push it to call more or force a call?
> [!tip]- Answer
> With `{"type": "auto"}` it calls a tool when the request maps to a described capability and the answer isn't already in context. It answers directly for stable knowledge, creative tasks, and conversation. System-prompt wording ("Use the tools to investigate…", "Always call a tool first…") raises usage, and setting `tool_choice` forces a call. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q5. A user asks "What's the weather?" with no location. How do Opus and Sonnet differ in handling the missing required parameter?
> [!tip]- Answer
> Opus is much more likely to notice the gap and ask the user. Sonnet might ask, but may infer a value, such as `"New York, NY"` and `"fahrenheit"`. The docs say this is not guaranteed, especially for ambiguous prompts and less capable models. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q6. Which extra tokens and fees make a tool-using request cost more than a plain one?
> [!tip]- Answer
> Input tokens include the `tools` parameter (names, descriptions, schemas), plus `tool_use` and `tool_result` blocks. The API also adds a fixed tool-use system prompt, for example 286 tokens for Opus 5.5 and Sonnet 5.5 with auto/none. Server tools can add usage fees, such as per web search; client tools cost like any request. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q7. When is no tool-use system prompt tokens added at all?
> [!tip]- Answer
> When no tools are provided and `tool_choice` is `none`, the extra system prompt adds 0 tokens. The pricing table assumes at least one tool is provided. See [[wiki/01-tool-use-overview|Tool use overview]].

### Q8. Evaluation: You are building an assistant that must read a customer's order from your private database and also look up current public news. How would you split the tools, and what cost or control trade-offs would you weigh?
> [!tip]- Answer
> Make the database lookup a client tool, since only your app can reach private data, and use the server `web_search` tool for news, which needs no handler code. Client tools add no usage fee, but you write the execution and `tool_result` handling. Server search adds per-search fees. Keep tool definitions few and short, since they add input tokens on every request, and use the system prompt or `tool_choice` to control how eagerly Claude calls them. See [[wiki/01-tool-use-overview|Tool use overview]].
