---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Tool use with Claude - Claude Platform Docs

### Q1. What is the main difference between client tools and server tools, and which category do bash and text_editor fall into?
> [!tip]- Answer
> The difference is where the code runs. Client tools run in your app; server tools (web_search, web_fetch, code_execution, tool_search) run on Anthropic's infrastructure. Bash and text_editor are Anthropic-schema client tools: Anthropic publishes the schema and trains Claude on it, but your app executes them. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q2. Walk through the round trip for a client tool such as `get_weather`. What does each side send?
> [!tip]- Answer
> Your first request defines the tool (name, description, input_schema). Claude replies with `stop_reason: "tool_use"` and a `tool_use` block holding the name, input and id. Your code runs the lookup, then sends a second request with the assistant content plus a user message containing a `tool_result` block carrying the `tool_use_id`. Claude then returns the final text. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q3. With the default `tool_choice` of auto, when does Claude call a tool, and how can you make it call more or less often?
> [!tip]- Answer
> Claude calls a tool when the request maps to a tool's described capability and the answer isn't already in context. It answers directly for stable knowledge, creative tasks and conversation. Prompts like "Always call a tool first before responding." push it to call more, and "Use your judgment..." keeps it conservative. To require a call, set `tool_choice`. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q4. A user asks "What's the weather?" with no location. How do Opus and Sonnet tend to behave, and can you rely on it?
> [!tip]- Answer
> Opus is much more likely to notice the missing required parameter and ask for it. Sonnet might ask, especially if prompted to think first, but might infer a value such as "New York, NY". The behavior is not guaranteed, particularly for ambiguous prompts and less capable models. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q5. What costs do you pay when using tools, and which cost applies only to server tools?
> [!tip]- Answer
> You pay normal input tokens (including the `tools` parameter, `tool_use` blocks and `tool_result` blocks) and output tokens. The API also adds a fixed tool-use system prompt, for example 286 tokens for Opus 5.5 and Sonnet 5.5 with auto/none. Only server tools add extra usage-based fees, such as a charge per web search. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q6. In the minimal web search example, who executes the search, and what do you have to do to call your own function instead?
> [!tip]- Answer
> Anthropic executes the search on its infrastructure and returns cited results in the same response, so you handle no execution. For your own function you pass a tool with an `input_schema`, then execute the call yourself when Claude returns a `tool_use` block. The Tool Runner in the SDK can automate that loop. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q7. How does the tool-use system prompt overhead differ across models and tool_choice settings, and what does a `tool_choice` of any or tool change?
> [!tip]- Answer
> The overhead varies by model: 286 tokens for Opus 5.5 and Sonnet 5.5, and 496 for Haiku 4.5 under auto/none. For `any` or `tool`, Haiku 4.5 rises to 588. Older models range from 264 to 804 tokens, and with no tools, choice `none` adds 0. See [[wiki/01-tool-use-overview|Tool Use Overview]].

### Q8. (Evaluation) You are building a support agent that must look up internal orders and also cite recent public web information. How would you split the tools, and what cost or reliability concerns would you plan for?
> [!tip]- Answer
> Define the order lookup as your own client tool, since it touches internal data and must run in your app, and use the server web_search tool for public information, since Anthropic runs it and returns citations. Plan for the fixed system prompt overhead plus per-search fees, and use the Tool Runner to cut round-trip code. Don't rely on the model to ask for missing parameters (Sonnet may guess): validate inputs in your tool and tune prompt wording or `tool_choice` for when calls must happen. See [[wiki/01-tool-use-overview|Tool Use Overview]].
