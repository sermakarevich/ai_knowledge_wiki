> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Tool use with Claude - Claude Platform Docs

This is vendor documentation, not research. It is a reference page that explains how to call tools and what they cost. It does not argue for anything. So the question is how accurate and complete it is for our needs, not whether its claims hold up.

## Claims vs. evidence

| Claim | Evidence in the source | Assessment |
|---|---|---|
| Claude decides when to call a tool from the request and the tool description. | Description of `auto` mode, plus two system-prompt wordings that make it call more or less. | Plausible and matches common experience. No measured call rates. |
| Opus is "much more likely" to ask for missing parameters than Sonnet. | One example of Sonnet guessing "New York, NY". | Anecdote only. The page itself says it is "not guaranteed". "Much more likely" has no number behind it. |
| A fixed tool-use system prompt adds 286 to 804 tokens depending on model. | A full per-model table. | Strong. It is a checkable number, and we can confirm it with token counting. |
| Client tools cost the same as any request. | Pricing section. | True for the tool call itself, but it hides the real cost (see weaknesses). |
| Server tools run on Anthropic's side and return results in the same response. | Minimal web search example. | Fine, but the source notes an exception when server and client tools are called in parallel. |
| Tool Runner removes the hand-written round trip. | One sentence. | Not demonstrated. No code or limits shown. |

Overall: the mechanics are well backed, and the behavioral claims are thin.

## Genuinely new vs. repackaged

- **Repackaged:** the basic loop (`tool_use` out, `tool_result` back) is the standard function-calling pattern that every major provider uses. The idea of steering with prompt wording and `tool_choice` is also well known.
- **Useful and specific:** the split into three groups: your own tools, Anthropic-schema client tools (bash, text editor, memory, computer use), and server tools. The key difference is who runs the code. This is a clean mental model.
- **Newer pieces:** the Advisor tool (a fast model consults a stronger one mid-generation), Tool search (load thousands of tools on demand), and the MCP connector (no separate MCP client). The page only names these in one line each, so it gives us the list but not the detail.
- **Genuinely helpful:** the per-model token overhead table. Most docs hide this.

## Weaknesses and blind spots

- **The hidden cost is not discussed.** Tool definitions (names, descriptions, schemas) are billed as input tokens on every request. With many tools this dwarfs the 286-token system prompt. The page lists the sources of cost but gives no example or guidance.
- **No failure handling.** Nothing on malformed arguments, tool errors, retries, timeouts, or loops that never end. These are linked to other pages ("Handle tool calls") and not covered here.
- **Safety is absent.** Server tools run on Anthropic's infrastructure, so data leaves our boundary. Nothing here on data handling, prompt injection through tool results, or permissioning bash and computer use.
- **No quality evidence.** No benchmarks on how accurately Claude picks tools or fills arguments, and none on how quality drops as the tool count grows.
- **The table is incomplete.** Opus 5.5 and Sonnet 5.5 have no value for `any`/`tool` choice ("n/a in source"). The page does not say whether that means zero or unpublished.
- **Contradiction to check:** older models (Opus 4.7 at 675) cost more overhead than newer ones (Opus 5.5 at 286). That is plausible but unexplained.
- **Scope:** the source is one page that is mostly links. Depth lives elsewhere, and we did not read those pages.

## Applicability

The page is a good entry point and a poor decision tool. It tells us what exists, not what works best.

**Relevance to my work**

- **AI/ML engineering:**
  - Use the three-way split (own / Anthropic-schema / server) as the checklist when designing any Claude integration.
  - Run token counting on our real tool sets, because the table covers only the fixed part.
  - Test missing-parameter behavior on the exact model we deploy. Do not trust the Opus vs. Sonnet claim, and add a required-field check in our own code.
- **Agentic systems:**
  - `tool_choice` and prompt wording are the main levers for how eager an agent is to act. Compare with the harness work in our KB on loops and unattended runs, where forced calls and `disable_parallel_tool_use` matter.
  - Tool search and the Advisor tool are worth a closer look for agents with large tool sets or cost pressure.
  - Bash and text editor are the same primitives that coding agents are built on.
- **Elisity data platform:**
  - Athena queries over the data lake are a natural client tool: we write the schema, run the query ourselves, and keep data in our account. Keep it read-only and bounded.
  - Server tools such as web search or code execution would send content outside our boundary. Check data-handling rules before using them with customer data.
  - If we expose many internal tools (Athena, KB, tickets), tool-definition tokens become a real cost and a selection-accuracy risk. That is where tool search would help.

## What this changes

- We should treat tool definitions as a budget line, not as free.
- We should stop assuming "newer model means fewer clarifying questions" or the reverse, and test it.
- We should write explicit tool descriptions and system-prompt rules about when to call, since the page confirms they directly drive behavior.
- Nothing here requires a change of architecture. It confirms what we already do.

## Verdict

A clear, accurate overview of the tool-use surface, with one genuinely useful table and a good mental model, but little evidence on behavior and nothing on cost at scale, errors, or safety. Read it once, then go to the linked pages for the parts we will actually build on (handling tool calls, tool search, MCP connector).

**trial**
