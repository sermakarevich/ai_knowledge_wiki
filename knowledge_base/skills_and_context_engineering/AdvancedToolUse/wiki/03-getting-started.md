> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Getting started

**In one sentence:** The advanced tool use features are in beta and are enabled by passing the beta header `advanced-tool-use-2025-11-20` plus the tools you need, moving tool use from simple function calling toward intelligent orchestration.

## Key points
- The features are in beta; enabling them takes a beta header: `betas=["advanced-tool-use-2025-11-20"]`.
- The call goes through `client.beta.messages.create`, shown with model `claude-sonnet-4-5-20250929` and `max_tokens=4096`.
- Tool Search is enabled by adding a tool of type `tool_search_tool_regex_20251119` (name `tool_search_tool_regex`).
- Programmatic tool calling is enabled by adding a tool of type `code_execution_20250825` (name `code_execution`).
- Your own tools are then added with the per-tool options `defer_loading`, `allowed_callers`, and `input_examples`.
- Documentation exists for Tool Search Tool and Programmatic Tool Calling (each with a cookbook), and for Tool Use Examples (docs only).
- The article's closing claim: as agents tackle workflows spanning dozens of tools and large datasets, dynamic discovery, efficient execution, and reliable invocation become foundational.

---

## Enabling the beta

"These features are available in beta. To enable them, add the beta header and include the tools you need:"

```python
client.beta.messages.create(
    betas=["advanced-tool-use-2025-11-20"],
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    tools=[
        {"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"},
        {"type": "code_execution_20250825", "name": "code_execution"},
        # Your tools with defer_loading, allowed_callers, and input_examples
    ]
)
```

| Element | Value |
|---|---|
| Beta header | `advanced-tool-use-2025-11-20` |
| Example model | `claude-sonnet-4-5-20250929` |
| `max_tokens` | 4096 |
| Tool search tool | type `tool_search_tool_regex_20251119`, name `tool_search_tool_regex` |
| Code execution tool | type `code_execution_20250825`, name `code_execution` |
| Per-tool options on your tools | `defer_loading`, `allowed_callers`, `input_examples` |

## Documentation links

| Feature | Resources |
|---|---|
| Tool Search Tool | Documentation and cookbook |
| Programmatic Tool Calling | Documentation and cookbook |
| Tool Use Examples | Documentation |

## Closing

"These features move tool use from simple function calling toward intelligent orchestration. As agents tackle more complex workflows spanning dozens of tools and large datasets, dynamic discovery, efficient execution, and reliable invocation become foundational."

"We're excited to see what you build."

The chunk ends with a developer newsletter signup (monthly product updates, how-tos, community spotlights), which carries no technical content.

**Covers:** the "Getting started" section through the closing remarks and newsletter footer.
