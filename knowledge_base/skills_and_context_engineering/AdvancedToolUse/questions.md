---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Introducing advanced tool use on the Claude Developer Platform \ Anthropic

### Q1. Why do tool definitions hurt an agent even before it starts working, and what are the two kinds of damage?

> [!tip]- Answer
> Definitions are loaded into context up front. A five-server MCP setup is 58 tools and about 55K tokens, and Anthropic has seen 134K. Besides using up context, they cause wrong tool selection and wrong parameters, especially for similarly named tools. See [[wiki/01-tool-search-and-on-demand-tools|Tool Search and On-Demand Tools]].

### Q2. How does the Tool Search Tool cut the token overhead, and by how much?

> [!tip]- Answer
> Only the search tool (~500 tokens) plus the 3-5 tools it finds (~3K tokens) are loaded, about 8.7K in total against ~77K the traditional way. That is roughly an 85% reduction, and 95% of the context window is preserved. See [[wiki/01-tool-search-and-on-demand-tools|Tool Search and On-Demand Tools]].

### Q3. Which flag marks a tool for on-demand loading, and why does this not break prompt caching?

> [!tip]- Answer
> You set `defer_loading: true` on the tool (or on a whole MCP server via `default_config`). Deferred tools stay out of the initial prompt and are only added after Claude searches. The system prompt and core tools therefore remain cacheable. See [[wiki/01-tool-search-and-on-demand-tools|Tool Search and On-Demand Tools]].

### Q4. In the travel-budget example, what does Claude's context actually receive with Programmatic Tool Calling, and what does that save?

> [!tip]- Answer
> Only the final printed result: the two to three people over budget. The 2,000+ expense line items, intermediate sums and budget lookups are processed by the Python script in the sandbox. This cuts 200KB of raw data to about 1KB. See [[wiki/02-programmatic-tool-calling-and-examples|Programmatic Tool Calling and Tool Use Examples]].

### Q5. Describe the four steps by which Programmatic Tool Calling works, including the role of `allowed_callers` and `caller`.

> [!tip]- Answer
> Tools opt in with `allowed_callers` alongside the `code_execution_20250825` tool, and the API turns them into Python functions. Claude writes orchestration code. When the code calls a tool you get a normal `tool_use` request with a `caller` field, and your result goes to the sandbox, not Claude's context. Only the code's stdout returns to Claude. See [[wiki/02-programmatic-tool-calling-and-examples|Programmatic Tool Calling and Tool Use Examples]].

### Q6. What problem do Tool Use Examples solve that JSON Schema cannot, and what improvement was measured?

> [!tip]- Answer
> JSON Schema defines what is valid, not usage patterns such as date format, ID convention, when to fill nested objects, or how parameters correlate. Sample calls in `input_examples` teach these conventions. Internal testing showed accuracy on complex parameter handling rising from 72% to 90%. See [[wiki/02-programmatic-tool-calling-and-examples|Programmatic Tool Calling and Tool Use Examples]].

### Q7. What do you pass to enable the three features, and which tool types turn on tool search and programmatic calling?

> [!tip]- Answer
> Call `client.beta.messages.create` with `betas=["advanced-tool-use-2025-11-20"]`. Add a `tool_search_tool_regex_20251119` tool for search and a `code_execution_20250825` tool for programmatic calling. Your own tools then carry `defer_loading`, `allowed_callers` and `input_examples`. See [[wiki/03-getting-started|Getting started]].

### Q8. (Evaluation) Your team has a 6-tool internal API with compact definitions, but each call returns thousands of rows of which you need only totals, and calls are sometimes malformed. Which features would you adopt first, and which would you skip?

> [!tip]- Answer
> Start with Programmatic Tool Calling, because large intermediate results are the biggest bottleneck, and add Tool Use Examples for the malformed calls. Skip Tool Search: with fewer than 10 compact tools its extra search step costs more than it saves. The article advises starting with the biggest bottleneck and layering the others. See [[wiki/02-programmatic-tool-calling-and-examples|Programmatic Tool Calling and Tool Use Examples]].
