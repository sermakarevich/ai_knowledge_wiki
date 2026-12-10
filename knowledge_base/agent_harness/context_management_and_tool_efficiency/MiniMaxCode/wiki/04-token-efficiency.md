[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3. Token Efficiency
**In one sentence:** Token efficiency seeks the same accepted work with fewer weighted tokens (Eq. 3) via five harness mechanisms — Tool Search, programmatic tool calling, prefix-cache-friendly windows, compaction and memory, and compact browser and desktop perception — that bound each cost term, iterated via offline replays and lightweight builds before locked M4 / M3.1-Flash evaluations.
## Key points
- An agent re-pays context on every request per Eq. (5): static prefix at cached weight α_c while byte-identical, full uncached weight α_u after the first differing byte, with short sessions dominated by the static prefix and long sessions paying quadratically for accumulated history.
- Tool definitions scale with connected servers, not the user goal: 46,168 estimated tokens per request across 162 MCP tools (32 servers), about 60% of total input tokens and about 40% of weighted cost τ at α_c = 0.2 when all tools are inline.
- Tool Search defers extension (MCP/plugin) tools when schemas exceed 27.5k estimated tokens or 64 tools: core file, search, and shell tools stay inline, with window-relative caps on smaller contexts and PTC turns.
- Discovery uses client-side `tool_search` (BM25 over names, descriptions, parameters) plus `mcp_invoke` under the same validation, hooks, and permission gates; every request carries a ≤ 2,000-token server-grouped catalog, and `mcp_invoke` applies lossless round-trip type coercion (repair cut M3.1-Flash call errors from 3.15% to 0.46%; M4 floor 0.41%–0.31%).
- Inline declarations and catalog are frozen across each compaction window (Figure 8): schemas fetched via search stay in tool results, removed tools return an explicit unavailable notice, and mid-window changes arrive as trailing user-message notices, raising post-change byte-identical prefixes from 0% to 100% and cutting uncached input by 95.9%.
- On an M4 checkpoint with 162 tools, deferral halves input tokens (1,016k to 545k) and cuts estimated cost by 44% (−43.8% point estimate) at +4.5 pt non-inferior pass rate (88.5% to 93.0%), because the first request carries 43k fewer tool tokens saved on every cached re-read.
- Overhead appears in process metrics, not pass rate: first valid tool call shifts ~1 request later (2.9 → 3.9 main suite; 2.0 → 2.8 threshold suite), +3.5 requests per session (13.3 → 16.8, +26%), call errors double 0.13 to 0.26/session, with benign searches on 2 of 30 no-tool sessions.
- Programmatic tool calling (PTC) targets request count N and history growth H_j: the model writes an async JavaScript body for `run_code` invoking `tools.*` in a sandboxed worker, with compact TypeScript signatures (13k–17k tokens for 25k–44k JSON Schemas, 0.15× window deferral threshold); e.g. 25 product records in 3 program requests (14 total) versus 69 single-step requests (93 total).
---
**Covers:** Section 3 intro through Section 3.3 (chunk truncated mid-3.3 PTC example; Sections 3.4–3.6 not present in chunk body)

## 3.1 Problem: The Invisible Context Tax
**Covers:** Section 3.1

By Eq. (5), system instructions, tool declarations, and accumulated tool outputs are re-billed across all requests of a run — at cached weight α_c while the prefix stays byte-identical, and at full uncached weight α_u after the first differing byte. Two components grow without doing task work: tool definitions (46,168 estimated tokens per request across 162 MCP tools) and verbose intermediate tool outputs retained in H_j and re-read every later turn. Tool Search bounds D_j (Section 3.2), window freezing preserves κ_j (Section 3.4), and PTC, compaction, and compact perception jointly cut request count and per-step history growth (Sections 3.3, 3.5, and 3.6).

## 3.2 Tool Search
**Covers:** Section 3.2

Tool Search targets the declaration term D_j in interleaved reasoning–acting loops. While built-in tools stay lean, user-connected MCP servers and plugins inject full JSON Schemas into every turn; across 32 MCP servers (162 tools), inline declarations occupy 46,168 estimated tokens before work starts (Figure 9). At α_c = 0.2, tool schemas account for roughly 60% of total input tokens and remain the single largest share of weighted cost τ (about 40%).

**What is deferred:** core file, search, and shell tools used on nearly every turn stay inline; extension tools stay inline only while schemas total at most 27.5k estimated tokens and at most 64 tools, beyond either cap all extension tools are deferred together (window-relative caps on smaller contexts and PTC turns).

**Discovery, catalog, and lossless repair:** two client-side discovery tools replace deferred declarations across any model API — `tool_search` ranks deferred schemas with BM25 over names, descriptions, and parameters, returning exact single-tool matches or paged `mcp__<server>` listings; `mcp_invoke` executes a deferred tool under the same validation, hooks, and permission gates as a direct call. Cross-lingual Chinese queries over English schemas reached only 0.111 Recall@5 offline (versus 24/24 exact-name hits), so every request carries a ≤ 2,000-token server-grouped catalog (each server in full or as a one-line tool count so partial listings never imply missing tools). Because deferred arguments travel without an inline JSON Schema, `mcp_invoke` applies lossless round-trip type coercion (e.g. numeric strings, object-wrapped arrays) before validation; on M3.1-Flash repair lowered call errors from 3.15% to 0.46%, whereas M4 sits near a 0.41%–0.31% floor.

**Prefix stability within a compaction window:** re-planning the tool list on mid-session MCP connect/disconnect would mutate the prefix and incur an extra (α_u − α_c)κ cache miss — roughly 4× the input cost of a cached turn at 150k context and α_c = 0.2. Tool Search instead freezes inline declarations and the catalog across each compaction window (Figure 8): fetched schemas stay in conversation tool results rather than mutating the tool list, removed tools return an explicit unavailable notice, and mid-window changes arrive as appended user-message notices after the cached prefix. The window ends at the next compaction, which rewrites history anyway; the following turn re-plans from current tools.

> "Figure 8 | Request layout within one compaction window. Mid-session tool changes arrive as trailing notices rather than mutating declarations or catalog bytes, preserving the cached prefix."

![Tool-definition tokens per request as MCP servers connect](images/source-p13-1.png)

> "Figure 9 | Tool-definition tokens per request as 32 MCP servers (162 tools) connect one by one (offline count; core tools excluded). Inline declarations grow to 46.2k tokens at 162 tools; under the 27.5k fixed budget (512k/1M windows), the 64-tool cap defers all MCP tools from the 12th server on (66 tools) to roughly 2.0k tokens per request (on a 128k window, the 0.15× cap of 19.2k triggers one server earlier)."

**Evaluation (M4 checkpoint, direct tool calls, five epochs, pre-specified margins; 42-task bilingual suite over 32 MCP-Atlas servers, −5 pt margin; 16-task threshold suite across seven 25k–44k pools, −3 pt margin; τ priced at α_c = 0.2):**

| Per session (mean) | All inline (162 tools) | Tool Search, 162 tools | Without catalog | With catalog | All inline (25k–44k) | 27.5k budget |
|---|---|---|---|---|---|---|
| Pass rate (%) | 88.5 | 93.0 | 92.0 | 93.0 | 84.7 | 87.4 |
| Δ pass, pt [95% CI] | — | +4.5 [−0.5, +10.5] | — | +1.0 [−3.5, +5.5] | — | +2.7 [−1.1, +7.9] |
| Margin, pt | — | −5 | — | −5 | — | −3 |
| Input tokens | 1,016k | 545k | 613k | 545k | 1,165k | 636k |
| Uncached input tokens | 34.9k | 29.0k | 35.5k | 29.0k | 38.2k | 30.3k |
| Requests | 13.3 | 16.8 | 18.0 | 16.8 | 16.5 | 15.1 |
| Input tokens per pass | 1,148k | 586k | 666k | 586k | 1,376k | 727k |
| Est. cost, relative | — | −43.8% [−64.3, −25.8] | — | −11.6% [−21.3, −2.5] | — | −39.2% [−57.7, −23.0] |
| G_tok, Eq. (2) | — | 1.87 | — | 1.14 | — | 1.70 |

All three comparisons clear their pre-specified non-inferiority margins; paired resource differences are significant (95% CI excludes zero) except marked † (uncached input and requests in threshold comparisons). Additional reported effects: the 1.3k-token catalog cuts total input by 11% by moving the first valid tool call 39% earlier (request 6.3 to 3.8); the window freeze raises post-change byte-identical prefixes from 0% to 100% across 54 paired sessions, cutting uncached input by 95.9% (matching M3.1-Flash's −94.7%); on the threshold suite the 27.5k budget saves 45% of input and 39.2% of cost across 25k–44k pools (38%–64% at each pool size).

## 3.3 PTC (partial — chunk truncated)
**Covers:** Section 3.3 start only

While Tool Search shrinks D_j, programmatic tool calling (PTC) targets request count N and history growth H_j in Eq. (5). With PTC active, the model writes an async JavaScript body for `run_code` that invokes `tools.*` inside a sandboxed worker with no ambient filesystem, network, or process globals. Every `tools.*` call traverses the host's standard schema validation, hooks, and permission approvals, returning structured error values instead of throwing so one failed call does not discard sibling results. User-interaction, session-control, skill-loading, `tool_search`, and subagent-dispatch tools remain top-level so the model loads deferred schemas before generating a program. Inside `run_code`, tools appear as compact TypeScript signatures (13k–17k tokens for 25k–44k JSON Schemas, setting the deferral threshold to 0.15× window); toggling PTC mode starts a fresh compaction window (one cache miss), after which batching parallel reads and filtering outputs inside JS avoids dozens of cached-context re-reads — for example, collecting 25 product records in 3 program requests (14 total) versus 69 single-step collection requests (93 total). [Chunk ends here mid-section; remainder of 3.3 and Sections 3.4–3.6 not present.]
