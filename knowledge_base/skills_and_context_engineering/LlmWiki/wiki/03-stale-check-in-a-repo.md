> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Stale check, from inside a repo

**In one sentence:** A `lnk stale` release note for the "link" memory tool (plain-file memory, no LLM, no network code) opens a comment thread where users ask for OpenCode support for the LLM-wiki pattern and others pitch their own implementations (Curated Thoughts, LLMWikiNG, Synapse MCP).

## Key points
- The `lnk stale` post (link v3.0.0) restates four guarantees: every memory is a plain file you can open, nothing durable lands without review, no LLM sits in the memory layer, and CI blocks network code in the runtime.
- The post links release notes, repo (gowtham0992/link), a site, PyPI (`link-mcp`), the MCP registry, and a benchmarks file (`benchmarks/RESULTS.md`).
- chimezie (Sep 17, 2026) calls the pattern "a very powerful paradigm and architectural style" and asks whether an existing OpenCode implementation can be extended, to avoid reinventing the wheel.
- equationalapplications (Sep 18, disclosed as author) answers with Curated Thoughts: MIT-licensed desktop app (Linux, macOS, Windows) with a Karpathy-style LLM wiki over a plain-markdown vault, backed by a local SQLite "brain". Version 2.12 of its MCP server (`curated-thoughts-mcp`) exposes 16 tools.
- The OpenCode integration (opencode v0.1.0) adds an `mcp` entry to the global `opencode.json` without disturbing comments, a plugin that puts a memory health snapshot in the system prompt, and three skills teaching the agent the wiki. The install script previews by default and applies only with `CT_INSTALL_EDIT=1`.
- ZeroDot1 (Sep 19) only posts an "Update" link to LLMWikiNG (github.com/ZeroDot1/LLMWikiNG); chimezie and Withylele reply with thanks.
- spasm-myelixlabs (Sep 19) pitches Synapse MCP, a codebase-specific persistent graph rewritten from Python to Elixir for speed. It adds write safety: edits are simulated in memory, every caller is checked, and the write is rolled back if it would break something.

---

## The post: `lnk stale`
Title: "stale check, from inside a repo" — command `lnk stale`.

> Still: every memory a plain file you can open, nothing durable without review, no LLM in the memory layer, CI blocks network code in the runtime.

Links given: release notes (v3.0.0), Repo `gowtham0992/link`, Site `gowtham0992.github.io/link/`, PyPI `link-mcp`, MCP registry entry `io.github.gowtham0992/link`, Benchmarks `benchmarks/RESULTS.md`.

## Comment: asking for OpenCode support (chimezie)
Mainly uses OpenCode, wants to implement the pattern for that harness, and asks if existing OpenCode implementations can easily be extended.

## Reply: Curated Thoughts (equationalapplications)
| Item | Detail |
|---|---|
| What | Open-source (MIT) desktop app, Linux/macOS/Windows |
| Storage | Karpathy-style LLM wiki over plain-markdown vault, local SQLite "brain" |
| MCP server | `curated-thoughts-mcp`, 16 tools in version 2.12 |
| Example tools | `wiki_context`, `wiki_search`, `wiki_traverse_graph`, `vault_semantic_search`, `vault_write_note` |
| Review | Review-before-merge proposal flow for curated "wisdom" entries |
| OpenCode package | opencode v0.1.0 (`opencode-0.1.0.tar.gz`) |

Install steps: install Curated Thoughts from its releases page (installers include the sidecar), run the app once to create the brain, unpack the tarball, then:

```
./scripts/install.sh                    # preview: prints exactly what it will change, writes nothing
CT_INSTALL_EDIT=1 ./scripts/install.sh  # apply
```

Verify with `opencode mcp list` (should show `curated-thoughts` connected) or the bundled doctor (checks sidecar, brain, vault, registration). Manual wiring is one MCP entry:

```
{ "mcp": { "curated-thoughts": { "type": "local", "command": ["curated-thoughts-mcp", "--mcp"], "enabled": true } } }
```

On extending: the integrations repo is MIT, each integration is small, sibling integrations exist for Hermes and DeepSeek Harness, and issues/PRs are welcome.

## Short comments
- chimezie (Sep 18): "Thank you and for the info and this implementation".
- Withylele (Sep 19): "Thank you".
- ZeroDot1 (Sep 19): "#Update!" with link to LLMWikiNG.

## Comment: Synapse MCP (spasm-myelixlabs)
- Built since January, for codebases specifically; motivation: agents re-grepping the same things is painful and costs tokens.
- Core insight: stop re-deriving structure on every query; build a persistent graph the agent reads instead of grepping.
- Started in Python, too slow for a live in-memory graph; rewritten in Elixir with in-memory tables, concurrent indexing, and graph updates in milliseconds as files change.
- Extension beyond the "read-only" wiki: write safety — simulate edits in memory, check every caller, roll back if breaking, and explain the outcome to the LLM. Searches take "one or two queries".
- Quote: "knowledge should compound, not be re-derived", tied to the DRY mantra. Future goal: agents that "dream, learn and be better when they wake. No compression, only relevant context for the task at hand."
- Links: synapse-mcp.dev and github.com/myelixlabs/synapse-mcp.

**Covers:** the `lnk stale` post and the gist comments from Sep 17–19, 2026 (chimezie, equationalapplications, Withylele, ZeroDot1, spasm-myelixlabs)
