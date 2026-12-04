> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Programmatic Tool Calling and Tool Use Examples

**In one sentence:** Programmatic Tool Calling lets Claude write Python that calls many tools inside a code-execution sandbox so only the final result enters its context (37% fewer tokens, fewer round-trips, better accuracy), while Tool Use Examples put concrete sample calls into tool definitions to teach conventions JSON Schema cannot express (accuracy 72% → 90%).

## Key points
- In the travel-budget example, Claude's context receives only the final result (the two to three people over budget); the 2,000+ line items, intermediate sums and budget lookups stay out, cutting 200KB of raw expense data to about 1KB.
- Token savings: average usage dropped from 43,588 to 27,297 tokens, a 37% reduction on complex research tasks.
- Latency: when Claude orchestrates 20+ tool calls in one code block, 19+ model inference passes are eliminated, because the API runs the tools without returning to the model each time.
- Accuracy: explicit orchestration code makes fewer errors than juggling tool results in natural language; internal knowledge retrieval rose from 25.6% to 28.5% and GIA benchmarks from 46.5% to 51.2%.
- Mechanism: tools opt in with `allowed_callers: ["code_execution_20250825"]`, the API turns them into Python functions, tool requests carry a `caller` field, and only the code's stdout returns to Claude.
- Use PTC for large datasets needing only aggregates, workflows with three or more dependent calls, filtering/sorting before Claude sees data, and parallel operations (e.g. 50 endpoints); skip it for single calls, small lookups, or when Claude should see all intermediate results.
- JSON Schema defines what is valid but not usage patterns (date format, ID convention, when to fill nested objects, parameter correlations); `input_examples` fix this, improving accuracy from 72% to 90% on complex parameter handling in internal testing.
- Best practice: start with your biggest bottleneck (Tool Search for definition bloat, PTC for large intermediate results, Examples for malformed calls), then layer the others.

---

## The travel-budget example (PTC)

Claude writes this orchestration code:

```python
# Find employees who exceeded their travel budget
exceeded = []
for member, exp in zip(team, expenses):
    budget = budgets[member["level"]]
    total = sum(e["amount"] for e in exp)
    if total > budget["travel_limit"]:
        exceeded.append({
            "name": member["name"],
            "spent": total,
            "limit": budget["travel_limit"]
        })

print(json.dumps(exceeded))
```

> "Claude's context receives only the final result: the two to three people who exceeded their budget. The 2,000+ line items, the intermediate sums, and the budget lookups do not affect Claude's context, reducing consumption from 200KB of raw expense data to just 1KB of results."

### Efficiency gains

| Gain | Detail |
|---|---|
| Token savings | 43,588 → 27,297 average tokens, 37% reduction on complex research tasks |
| Reduced latency | 20+ tool calls in one code block removes 19+ inference passes |
| Improved accuracy | Internal knowledge retrieval 25.6% → 28.5%; GIA benchmarks 46.5% → 51.2% |

## How Programmatic Tool Calling works

1. **Mark tools as callable from code.** Add the `code_execution_20250825` tool and set `allowed_callers` on each tool to opt in (the example tools are `get_team_members`, `get_expenses`, `get_budget_by_level`). The API converts these definitions into Python functions Claude can call.
2. **Claude writes orchestration code.** Instead of requesting tools one at a time, Claude emits a `server_tool_use` block named `code_execution` whose `input.code` holds the Python (e.g. `team = get_team_members('engineering')...`).
3. **Tools execute without hitting Claude's context.** When the code calls `get_expenses()`, you receive a normal `tool_use` request with a `caller` field (`type: code_execution_20250825`, `tool_id: srvtoolu_abc`). You provide the result, which is processed in the Code Execution environment, not Claude's context. The cycle repeats for each call.
4. **Only final output enters context.** A `code_execution_tool_result` returns just the stdout, e.g. `[{"name": "Alice", "spent": 12500, "limit": 10000}...]`. "This is all Claude sees, not the 2000+ expense line items processed along the way."

## When to use Programmatic Tool Calling

PTC adds a code execution step, so the overhead must be repaid by token, latency and accuracy gains.

| Most beneficial when | Less beneficial when |
|---|---|
| Large datasets where you only need aggregates or summaries | Simple single-tool invocations |
| Multi-step workflows with three or more dependent tool calls | Claude should see and reason about all intermediate results |
| Filtering, sorting, or transforming results before Claude sees them | Quick lookups with small responses |
| Intermediate data shouldn't influence Claude's reasoning | |
| Parallel operations across many items (e.g. 50 endpoints) | |

## Tool Use Examples: the challenge

JSON Schema handles structure (types, required fields, enums) but "can't express usage patterns: when to include optional parameters, which combinations make sense, or what conventions your API expects." The sample `create_ticket` API (title, priority enum low/medium/high/critical, labels, nested reporter with contact, due_date, escalation with level/notify_manager/sla_hours; only `title` required) leaves open:

- **Format ambiguity:** "2024-11-06", "Nov 6, 2024", or "2024-11-06T00:00:00Z"?
- **ID conventions:** UUID, "USR-12345", or "12345"?
- **Nested structure usage:** when to populate `reporter.contact`?
- **Parameter correlations:** how `escalation.level` and `escalation.sla_hours` relate to priority?

These can cause malformed tool calls and inconsistent parameter usage.

## Our solution: `input_examples`

Sample calls go directly in the tool definition. Three examples are shown:

1. Full: critical "Login page returns 500 error", labels, reporter with contact, due date 2024-11-06, escalation level 2, notify_manager true, sla_hours 4.
2. Partial: "Add dark mode support", labels `feature-request`, `ui`, reporter without contact.
3. Minimal: only "Update API documentation".

From these Claude learns:
- **Format conventions:** dates are YYYY-MM-DD, user IDs follow USR-XXXXX, labels use kebab-case.
- **Nested structure patterns:** how to build `reporter` with its nested `contact`.
- **Optional parameter correlations:** critical bugs get full contact info plus escalation with tight SLAs; feature requests have a reporter but no contact/escalation; internal tasks have title only.

> "In our own internal testing, tool use examples improved accuracy from 72% to 90% on complex parameter handling."

## When to use Tool Use Examples

Examples add tokens to definitions, so they pay off when accuracy gains outweigh the cost.

| Most beneficial when | Less beneficial when |
|---|---|
| Complex nested structures where valid JSON doesn't imply correct usage | Simple single-parameter tools with obvious usage |
| Many optional parameters where inclusion patterns matter | Standard formats like URLs or emails Claude already understands |
| Domain-specific API conventions not in the schema | Validation better handled by JSON Schema constraints |
| Similar tools where examples clarify which to use (e.g. `create_ticket` vs `create_incident`) | |

## Best practices

The three features solve different bottlenecks; start with the biggest one:

| Bottleneck | Feature |
|---|---|
| Context bloat from tool definitions | Tool Search Tool |
| Large intermediate results polluting context | Programmatic Tool Calling |
| Parameter errors and malformed calls | Tool Use Examples |

They are complementary: "Tool Search Tool ensures the right tools are found, Programmatic Tool Calling ensures efficient execution, and Tool Use Examples ensure correct invocation."

**Tool Search Tool setup.** Search matches names and descriptions, so write clear ones: good is `search_customer_orders` ("Search for customer orders by date range, status, or total amount. Returns order details including items, shipping, and payment info."), bad is `query_db_orders` ("Execute order query"). Add system prompt guidance naming what is available (Slack, Google Drive, Jira, GitHub) and telling Claude to use tool search. Keep the three to five most-used tools always loaded and defer the rest.

**Programmatic Tool Calling setup.** Because Claude writes code to parse outputs, document return formats clearly (e.g. `get_orders` returns a list of objects with id str, total float in USD, status one of 'pending'/'shipped'/'delivered', items list of {sku, quantity, price}, created_at ISO 8601 string). Opt in tools that can run in parallel (independent operations) or are safe to retry (idempotent).

**Tool Use Examples setup.** Use realistic data (real city names, plausible prices, not "string" or "value"); show variety with minimal, partial and full specifications; keep to 1-5 examples per tool; focus on ambiguity, adding examples only where correct usage isn't obvious from the schema.

**Covers:** the travel-budget code example and PTC results, how PTC works (steps 1-4), when to use PTC, the Tool Use Examples challenge/solution/when-to-use, and the Best practices section.
