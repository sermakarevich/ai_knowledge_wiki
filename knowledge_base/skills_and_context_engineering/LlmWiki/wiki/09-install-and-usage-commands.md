> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# sqz Install, Architecture and CLI Reference

**In one sentence:** A gist comment documents the sqz context-compression tool: how `sqz init` installs hooks (project or global scope, per agent, or by hand), how a PreToolUse hook compresses shell output (e.g. 85% smaller), which tools are supported, how `sqz-mcp` proxies any MCP server, the full CLI, and how to work around dedup refs.

## Key points
- `sqz init` writes hooks to the project (`.claude/settings.local.json`); `sqz init --global` writes to `~/.claude/settings.json` (user scope), so the hook fires in every Claude Code session, and existing permissions, env, statusLine and unrelated hooks are merged, not overwritten.
- `sqz doctor` checks the whole chain (binary, database, shell hook, detected vs actually routed clients, recent compression) and prints a fix for each gap.
- `sqz discover --replay` replays local Claude Code/Kiro transcripts, computed locally with nothing uploaded; the sample shows 24 sessions, 43 tool outputs, 116,598 tokens original vs 92,560 compressed, an estimated 24,038 avoidable tokens (20.6%).
- sqz installs a PreToolUse hook that intercepts bash commands before the AI tool runs them; the example `git status` output is "85% smaller". It compresses shell output (45+ per-command formatters), JSON, logs and test output, but stack traces, error messages and secrets go to safe mode (0% compression).
- `sqz-mcp proxy` wraps any stdio MCP server, compresses tool results, and injects `sqz_expand` so the agent can recover originals byte-exact; `--lazy-tools` shortens tool descriptions (some servers spend 10-40k tokens on `tools/list` alone).
- Dedup returns a compact `§ref:HASH§` token for repeated content; some models (e.g. GLM 5.1) cannot parse it and loop, so there are escape hatches: `sqz expand`, `--no-cache`, `SQZ_NO_DEDUP=1`, `SQZ_REF_TTL_SECS`.
- `--only` and `--skip` limit which agent configs are written and cannot be combined; manual install exists for OpenCode to preserve comments in `opencode.jsonc`.

---

## Install scope and `sqz doctor`
```
# or
sqz init              # hooks apply to just this project (.claude/settings.local.json)
```
`--global` writes to `~/.claude/settings.json` (the user scope per the Anthropic scope table), so the sqz hook fires in every Claude Code session on this machine. "This is the common case on first install." Existing permissions, env, statusLine and unrelated hooks are preserved: "sqz merges its entries rather than overwriting." Plain `sqz init` (project scope) is for when sqz should be active only inside one repo.

After installing, `sqz doctor` checks the binary, database, shell hook, which clients are detected vs actually routed through sqz, and whether anything was compressed recently, and prints the fix for each gap.

## Counterfactual replay: `sqz discover --replay`
Transcripts on disk (Claude Code, Kiro) are replayed through the sqz engine, locally, "nothing uploaded".

| Metric | Value |
|---|---|
| Sessions replayed (last 7 days) | 24 |
| Tool outputs | 43 |
| Tokens (original) | 116,598 |
| Tokens (compressed) | 92,560 |
| Estimated avoidable | 24,038 tokens (20.6%) |

| Source | Tokens in | Avoidable |
|---|---|---|
| web_fetch | 58,102 | 12,288 |
| read | 37,085 | 10,486 |

It scans `~/.claude/projects` and `~/.kiro/sessions/cli`, or use `--transcripts PATH`. Each session replays against a fresh throwaway cache so dedup references never span sessions, and the report says "estimate" because the outputs were not compressed at the time.

## Limiting agents: `--only` / `--skip`
```
sqz init --only opencode
sqz init --only opencode,codex
sqz init --skip cursor,windsurf
```
Accepted names: claude, cursor, windsurf, cline, gemini, kiro, opencode, codex. Aliases (claude-code, gemini-cli, roo, kiro-cli) also work. `--only` and `--skip` can't be combined.

## Manual installation (keeping config comments)
`sqz init` round-trips the config through a JSON parser, which drops comments in `opencode.jsonc` (and similar files). For OpenCode, install by hand in two steps:
1. `mkdir -p ~/.config/opencode/plugins` then `sqz print-opencode-plugin > ~/.config/opencode/plugins/sqz.ts`.
2. Add inside the top-level `mcp` object:
```
"sqz": {
  "type": "local",
  "command": ["sqz-mcp", "--transport", "stdio"],
  "enabled": true
}
```
OpenCode auto-discovers the plugin; adding a plugin array entry causes double-loading (issue #10). Claude Code, Cursor, Windsurf, Cline, Gemini CLI and Codex use plain JSON configs, so the automated path is non-destructive; use `sqz init --only <tool>`. "That's it. Shell hooks installed, AI tool hooks configured."

## How it works
sqz installs a PreToolUse hook that intercepts bash commands before the AI tool runs them; "The output gets compressed transparently — the AI tool never knows."

`Claude → git status → [sqz hook rewrites] → compressed output (85% smaller)`

| Compressed | Not compressed |
|---|---|
| Shell output: 45+ per-command formatters (git, cargo, npm/pnpm/yarn, pytest, ruff, go test, docker, kubectl, aws, terraform, gradle, xcodebuild, adb logcat, dotnet, gh, grep/rg, tree, curl...) | Stack traces, error messages, secrets: safe mode (0% compression) |
| JSON: strips nulls, compact encoding, TOON format | Your prompts and the AI's responses (controlled by the AI tool) |
| Logs: collapses repeated lines | |
| Test output: failures only (state-machine parsers for Rust, Go, Python, JS, JVM) | |

## Supported tools
| Tool | Integration | Setup |
|---|---|---|
| Claude Code, Cursor, Windsurf, Cline | PreToolUse hook (transparent) | `sqz init` |
| Gemini CLI | BeforeTool hook (transparent) | `sqz init` |
| Kiro | Steering + MCP server | `sqz init` |
| OpenCode | TypeScript plugin (transparent) | `sqz init` |
| Codex CLI, Zed | AGENTS.md guidance + MCP server | `sqz init` |
| Copilot CLI | preToolUse hook (transparent) | `sqz init` |
| Copilot coding agent (CI) | Repo-level hook, self-bootstraps in cloud sandbox | `sqz init --ci` + commit |
| Any MCP server | sqz-mcp proxy wraps it | see below |
| VS Code, JetBrains | Marketplace extension/plugin | Install from Marketplace |
| Chrome, Firefox | Browser extension (ChatGPT, Claude.ai, Gemini, Grok, Perplexity) | Install |

## Compress any MCP server
The `sqz-mcp` proxy sits between the agent and any stdio MCP server. Tool results go through the full pipeline (dedup refs on repeats, safe mode for stack traces and secrets, error results untouched); verbose tool descriptions are compacted so `tools/list` stops eating context. It is reversible: the proxy injects an `sqz_expand` tool to recover any original byte-exact. Wrap by prefixing the command:
```
{ "mcpServers": { "github": { "command": "sqz-mcp",
  "args": ["proxy", "--", "npx", "-y", "@.../server-github"] } } }
```
Flags: `--lazy-tools` (one-sentence descriptions plus an `sqz_tool_help` tool serving full docs; some servers spend 10-40k tokens on `tools/list` alone), `--no-desc` (keep descriptions verbatim), `--no-cache` (disable dedup refs). Works with every MCP client since the client sees a normal MCP server. Details in docs/mcp-context-compression.md.

## CLI
| Command | Purpose |
|---|---|
| `sqz init [--global] [--only X] [--skip X] [--ci]` | Install hooks (machine, project, selected agents, Copilot CI file `.github/hooks/sqz.json`) |
| `sqz compress <text>` / `--no-cache` | Compress (stdin ok) / without dedup |
| `sqz expand <ref>` | Recover original from a `§ref:HASH§` token |
| `sqz compact` | Evict stale context to free tokens |
| `sqz reset` | Clear dedup cache or stats |
| `sqz gain` (`--project .`, `--days 30`) | Daily token savings bar chart |
| `sqz stats` (`--cost`, `--breakdown`, `--project .`, `--project list`, `--share`) | Cumulative report incl. regret signals; $ saved under prompt-cached billing; per-command usage; share card |
| `sqz doctor` | Verify install, wiring, activity |
| `sqz discover` / `--replay` | Find missed savings / replay transcripts |
| `sqz recall "auth timeout"` | Full-text search of everything compressed |
| `sqz resume` | Re-inject session context after compaction |
| `sqz vizit` | Live terminal dashboard ("like htop for AI agents") |
| `sqz hook claude` / `kiro` | Process a PreToolUse hook (kiro is legacy) |
| `sqz print-opencode-plugin` | Print OpenCode plugin TS |
| `sqz proxy --port 8080` | API proxy compressing full request payloads |

## Dedup escape hatch
Repeated content returns a compact `§ref:HASH§` token. "Most models handle this fine, but some (e.g., GLM 5.1) can't parse the ref format and loop." Workarounds:
1. Recover: `sqz expand a1b2c3d4` (prefix match) or `sqz expand '§ref:a1b2c3d4§'`.
2. Per invocation: `echo "..." | sqz compress --no-cache`.
3. Globally: `export SQZ_NO_DEDUP=1`.
4. `export SQZ_REF_TTL_SECS=300`, useful on clients without a compaction hook; 0 disables refs.

**Covers:** the whole chunk "or": from `sqz init` scope options through install, how it works, supported tools, MCP proxy, CLI, and dedup escape hatch.
