> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Compress Any MCP Server

**In one sentence:** The sqz README (posted as a gist comment) describes `sqz-mcp`, a proxy that wraps any stdio MCP server to compress tool results and tool descriptions reversibly, plus the sqz CLI, dedup, savings stats, "honest accounting" of cost and regret, formatters, and privacy guarantees.

## Key points

- `sqz-mcp proxy` sits between the agent and any stdio MCP server; tool results go through the full sqz pipeline (dedup refs on repeats, safe mode for stack traces and secrets, error results untouched).
- Everything is reversible: the proxy injects an `sqz_expand` tool so the agent can recover any original byte-exact.
- `--lazy-tools` shortens every tool description to one sentence and injects `sqz_tool_help` to serve full docs on demand; some MCP servers spend 10-40k tokens on `tools/list` alone.
- Dedup: byte-identical output the model already has becomes a 13-token reference (`§ref:HASH§`); refs are only served while the original is in context (30-minute window, tunable via `SQZ_REF_TTL_SECS`, reset on compaction).
- Token reduction is not automatically billed-cost reduction: with prompt caching most context re-transmits at ~90% discount, and over-compression costs extra turns (arXiv:2607.12161). `sqz stats --cost` assumes cache write ×1.25 once and cache read ×0.10 per later turn.
- Regret signals: quick re-runs (byte-identical output within 2 minutes) and ref expands are proxies for "compression dropped something the model needed."
- Design avoids known failure modes: compression is deterministic and query-agnostic (never invalidates prompt caches), only new tool output is touched, piped/redirected commands are never intercepted, and a 16-token net-win gate skips compressions that would not pay for their own markers.
- Privacy: zero telemetry, fully offline, all processing and stats local (SQLite at `~/.sqz/sessions.db`).

---

## Compress Any MCP Server

Wrap a server by prefixing its command in the MCP config:

```json
{
  "mcpServers": {
    "github": {
      "command": "sqz-mcp",
      "args": ["proxy", "--", "npx", "-y", "@modelcontextprotocol/server-github"]
    }
  }
}
```

| Flag | Effect |
|---|---|
| `--lazy-tools` | Shortens each tool description to one sentence; injects `sqz_tool_help` for full original docs on demand |
| `--no-desc` | Keeps descriptions verbatim |
| `--no-cache` | Disables dedup refs |

Works with every MCP client (Claude Code, Cursor, Windsurf, Zed, Codex, Kiro, ...) because the client sees a normal MCP server. The server also has its own `sqz_read_file` / `sqz_grep` / `sqz_list_dir` tools.

## CLI

| Command | Purpose |
|---|---|
| `sqz init [--global]` | Install hooks (all projects / this project); `--only kiro`, `--only opencode`, `--skip cursor`, `--ci` (writes `.github/hooks/sqz.json`) |
| `sqz compress` | Compress text or stdin; `--no-cache` for full output |
| `sqz expand` | Recover original from a `§ref:HASH§` token |
| `sqz compact` / `sqz reset` | Evict stale context / clear dedup cache or stats |
| `sqz gain` | Daily token savings bar chart (`--project .`, `--days 30`) |
| `sqz stats` | Cumulative report; `--cost`, `--breakdown`, `--project`, `--share` |
| `sqz doctor` / `sqz discover` | Verify install; find missed savings (`--replay` replays agent transcripts) |
| `sqz recall "auth timeout"` | Full-text search of everything compressed |
| `sqz resume` | Re-inject session context after compaction |
| `sqz vizit` | Live terminal dashboard ("like htop for AI agents") |
| `sqz hook claude` | Process a PreToolUse hook |
| `sqz proxy --port 8080` | API proxy compressing full request payloads |

### Dedup escape hatch

When sqz sees the same content twice it returns a compact `§ref:HASH§` token. "Most models handle this fine, but some (e.g., GLM 5.1) can't parse the ref format and loop." Workarounds: `sqz expand a1b2c3d4` (prefix match) or `sqz expand '§ref:a1b2c3d4§'`, and `echo "..." | sqz compress --no-cache` per invocation.

### Recall

Everything flowing through sqz is indexed locally (SQLite FTS5, nothing leaves the machine). After the agent compacts and loses an old error, `sqz recall "connection refused"` finds it instead of re-running the command. Agents get it as the `sqz_recall` MCP tool.

## Track your own savings

Example `sqz stats` output: 178,442 tokens saved, 24.7% average reduction, 3,003 compressions, 721,840 tokens in, 543,398 out; cache 43 entries, 39.1 KB.

`sqz stats --breakdown` (top token consumers):

| command | calls | tokens in | out | saved |
|---|---|---|---|---|
| dedup | 249 | 45541 | 3237 | 93% |
| stdin | 51 | 30851 | 24289 | 21% |
| auto | 132 | 18288 | 7740 | 58% |
| echo | 17 | 1050 | 558 | 47% |
| ls -la | 8 | 948 | 948 | 0% |
| cargo build | 7 | 170 | 145 | 15% |
| git status | 4 | 56 | 8 | 86% |

### Honest accounting: cost and regret

- `sqz stats --cost` prints every assumption and lets you override it (`--price-in`, `--reread-turns`, `--cache-write-mult`, `--cache-read-mult`). It is the conservative estimate; without caching the same savings bill at full input price every turn.
- Regret signals: quick re-runs and ref expands. "If one command keeps showing up, its formatter needs work — file an issue."
- Stats stored locally in `~/.sqz/sessions.db`.

## How compression works

45+ commands across 12 ecosystems have purpose-built formatters: Git, Rust (cargo), JavaScript (npm/pnpm/yarn/bun, tsc, eslint, vitest), Python (pytest, ruff, mypy, pip), Go, Cloud (aws, terraform, gcloud), Containers (docker/podman, kubectl), JVM (gradle, maven), Mobile (xcodebuild, adb logcat), .NET, System (grep/rg, tree, find, ls, curl), GitHub (gh). "Unknown commands fall through to the generic compression pipeline — no output is ever left uncompressed."

- **Table compactor:** aligned-column output (ps aux, netstat, database CLIs) collapses padding to two-space separators; strict detector never matches indented lines, code, YAML, or JSON.
- **Structural summaries:** code files compressed to imports + function signatures + call graph (~70% reduction).
- **Dedup cache:** SHA-256 content hash, persistent across sessions; a line range of an already-held file becomes `§ref:HASH:L40-80§`; a re-read after a small edit returns only changed lines.
- **JSON pipeline:** strip nulls → project out debug fields → flatten → collapse arrays → TOON encoding (lossless compact format).
- **Safe mode:** stack traces, secrets, migrations detected by entropy analysis pass through at 0% compression.

Preset `~/.sqz/presets/default.toml`: condense enabled (`max_repeated_lines = 3`), strip_nulls enabled, budget `warning_threshold = 0.70`, `default_window_size = 200000`.

### Per-project database

Stats, dedup cache and sessions live in `~/.sqz/sessions.db`; set `SQZ_DB_PATH` (e.g. in `.envrc`) to keep it per project. Every surface honors it, including the MCP server (set under `env`). Prefer absolute paths; the parent directory is created if missing (mode 0700).

## Privacy, development, links

Zero telemetry, fully offline (works air-gapped), all processing local. Build: `git clone https://github.com/ojuschugh1/sqz.git`, `cargo test --workspace`, `cargo build --release`. Links include docs index, MCP context compression, quality benchmark, "Context rot vs context compression", a white paper on pre-injection context compression, and MCP Registry name `io.github.ojuschugh1/sqz`. The chunk ends with a contributors note and a GitHub page-load error, followed by a comment by equationalapplications dated Sep 23, 2026 (no body).

**Covers:** the "Compress Any MCP Server" section through the contributors and trailing page-error / comment header (whole chunk 07).
