> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# sqz: Pre-Injection Context Compression for Coding Agents (Gist Comment, Part C)

**In one sentence:** A gist commenter (ojuschugh1, Sep 23, 2026) presents sqz, a deterministic single-binary Rust tool that compresses coding-agent tool output before it enters the context window, saving about 24.7% of tokens on average (up to 92–96% on repeated output) while leaving source code, stack traces and secrets untouched.

## Key points
- sqz targets the fact that coding agents spend most input tokens on tool output (build logs, test runs, git status, repeated file reads), which goes into the context raw and is re-sent every turn.
- Real session stats: 3,003 compressions, 178,442 tokens saved, 24.7% average reduction, up to 92% on output the model already has.
- Per-command formatters keep what the agent acts on (failing test, assertion, file:line); anything already in context becomes a short reference (about 13 tokens, e.g. `§ref:…§`).
- Worked example: 5,690 tokens without sqz vs 4,151 with it (27% saved, nothing dropped); `cat auth.py` stays 4,000 tokens because source is served in full, while `cargo test` with one failure drops from 1,200 to 120.
- Source code, stack traces and secrets pass through at 0% compression ("safe mode"); the quality benchmark kept 100% of agent-critical facts.
- It is a single Rust binary, deterministic, with no LLM calls, works offline, and every compressed result can be recovered byte-exact with `sqz expand`.
- Honest caveat from the author: a user counting 92 of their own Claude Code sessions found identical whole-file re-reads in only 1 of 542 reads and line-range re-reads in 8.4%, so real repeats are mostly unchanged command output, line ranges and files re-read after small edits.
- It integrates via a PreToolUse hook (Claude Code, Cursor, Windsurf, Cline, Copilot CLI), a BeforeTool hook (Gemini CLI), a plugin (OpenCode), or guidance plus an MCP server (Kiro, Codex, Zed), and `sqz-mcp` can proxy any MCP server.

---

## Page error
The chunk begins with the GitHub placeholder "Uh oh! There was an error while loading. Please reload this page." before the comment text.

## The comment: what sqz is
Posted by ojuschugh1 on Sep 23, 2026, linking https://github.com/ojuschugh1/sqz. Tagline: "Pre-injection context compression and session deduplication for AI coding agents".

Headline stats: 3,003 compressions · 178,442 tokens saved · 24.7% avg reduction · up to 92% on output the model already has.

Problem statement (verbatim): "AI coding agents spend most of their input tokens on tool output: build logs, test runs, git status, the same file read again after every edit. All of it goes into the context window raw, and it is re-sent on every turn after that."

Solution (verbatim): "sqz compresses tool output before it enters the context. Per-command formatters keep what an agent acts on (the failing test, the assertion, the file:line) and drop what it does not. Anything the model already has in context comes back as a short reference instead of the content. Source code, stack traces and secrets pass through untouched."

Quick start: `cargo install sqz-cli sqz-mcp` (or `brew install ojuschugh1/sqz/sqz`, `npm i -g sqz-cli`, `pipx install sqz`), then `sqz init` (hooks + MCP server + agent guidance for every client it finds).

### Demo table (release binary, assets/demo.tape)
| Command | Without sqz | With sqz | Note |
|---|---|---|---|
| `cat auth.py` (500 lines) | 4,000 | 4,000 | source served in full |
| `cargo test` (1 failure) | 1,200 | 120 | failure, assertion, file:line |
| `sed -n '40,80p' auth.py` | 330 | 18 | `§ref:…:L40-80§` to the read above |
| `git status`, unchanged | 160 | 13 | `§ref:…§` |
| **Total** | **5,690** | **4,151** | 27% saved, nothing dropped |

Also: "Single Rust binary, deterministic, no LLM calls, works offline. Every compressed result can be recovered byte-exact with sqz expand." A note disambiguates the repo from similarly named compression projects; packages from crates.io, npm, PyPI or Homebrew come from this repository.

## Token Savings
- 24.7% average reduction across 3,003 real compressions
- 13-token refs for output the model already has
- 100% of agent-critical facts kept in the quality benchmark
- 0% by construction on source code, stack traces and secrets

One developer's week (`sqz gain`, last 7 days):

| Date | Tokens saved |
|---|---|
| 04-13 | 2,329 |
| 04-14 | 0 |
| 04-15 | 12,954 |
| 04-16 | 9,223 |
| 04-17 | 14,752 |
| 04-18 | 105,569 |
| 04-19 | 30,882 |
| 04-20 | 4,334 |

Total: 3,003 compressions, 178,442 tokens saved (24.7% avg reduction).

### Per-command compression
Measured via `cargo test -p sqz-engine` benchmarks. Column order in the source is Before, After, Saved; the source table is flattened, so the values are read as follows:

| Content | Before | After | Saved |
|---|---|---|---|
| Repeated log lines | 148 | 62 | 58% |
| Large JSON array | 259 | 142 | 45% |
| JSON API response | 64 | 53 | 17% |
| Git diff | 61 | 54 | 12% |
| Prose/docs | 124 | 12 | 12% |
| Stack trace (safe mode) | 82 | 82 | 0% |

Note: the flattened source reads "Prose/docs1241212%" and "Stack trace (safe mode)82820%"; the split above is an interpretation, and the Prose/docs row (124 to 12 tokens) does not match 12% saved as parsed.

### Session-level with dedup
Measured with the release binary against a throwaway database (fixtures in sqz/tests/quality_bench.rs and demo/):

| Repeat | Without sqz | With sqz | Saved |
|---|---|---|---|
| Unchanged git status run again | 155 | 13 | 92% |
| Lines 41-80 of a 200-line file read earlier | 305 | 16 | 95% |
| Same cargo test output, nothing changed | 303 | 13 | 96% |

Reality check (verbatim): "A user who counted 92 of their own Claude Code sessions (script) found identical whole-file re-reads in 1 of 542 reads, and line-range re-reads in 8.4% of them. So sqz does not lead with 'the same file read five times': the repeats that happen in practice are unchanged command output, line ranges of a file already read, and files re-read after a small edit, and each has its own reference type... Sessions with noisy command output and repeated commands see the biggest wins."

## Install
- Prebuilt: `curl -fsSL https://raw.githubusercontent.com/ojuschugh1/sqz/main/install.sh | sh` (macOS/Linux); `irm …/install.ps1 | iex` (Windows PowerShell); `npm install -g sqz-cli`; Homebrew (`brew tap ojuschugh1/sqz`, `brew install sqz`).
- From source: `cargo install sqz-cli sqz-mcp`. `sqz-cli` provides the `sqz` binary, `sqz-mcp` provides the MCP server, `sqz-engine` is a library dependency compiled automatically. Needs a C toolchain: build-essential on Linux, Xcode Command Line Tools on macOS, Visual Studio Build Tools ("Desktop development with C++") on Windows; without them `cargo install` fails with `link.exe not found`.
- Initialize: `sqz init --global` writes to `~/.claude/settings.json` (user scope, hook fires in every Claude Code session); plain `sqz init` is project scope (`.claude/settings.local.json`). Existing permissions, env, statusLine and unrelated hooks are preserved (entries are merged, not overwritten).
- `sqz doctor` checks the whole chain (binary, database, shell hook, detected vs actually routed clients, recent compression) and prints a fix for each gap.

### Counterfactual replay before installing
`sqz discover --replay` replays local Claude Code / Kiro transcripts through the engine, computed locally, nothing uploaded. Example (last 7 days):

| Metric | Value |
|---|---|
| Sessions replayed | 24 |
| Tool outputs | 43 |
| Tokens (original) | 116,598 |
| Tokens (compressed) | 92,560 |
| Estimated avoidable | 24,038 tokens (20.6%) |

Largest opportunities: web_fetch 58,102 tokens in / 12,288 avoidable; read 37,085 in / 10,486 avoidable. It scans `~/.claude/projects` and `~/.kiro/sessions/cli` (or `--transcripts PATH`); each session replays against a fresh throwaway cache so dedup references never span sessions, and the report says "estimate" because the outputs were not compressed at the time.

### Limiting which agents are configured
`sqz init --only opencode`, `--only opencode,codex`, `--skip cursor,windsurf`. Accepted names: claude, cursor, windsurf, cline, gemini, kiro, opencode, codex (aliases claude-code, gemini-cli, roo, kiro-cli). `--only` and `--skip` cannot be combined.

### Manual installation (keep config comments)
`sqz init` round-trips config through a JSON parser, which drops comments in `opencode.jsonc`. For OpenCode, do it by hand: `mkdir -p ~/.config/opencode/plugins`, then `sqz print-opencode-plugin >~/.config/opencode/plugins/sqz.ts`, and add this inside the top-level `mcp` object:

```
"sqz": {
  "type": "local",
  "command": ["sqz-mcp", "--transport", "stdio"],
  "enabled": true
}
```

OpenCode auto-discovers the plugin file; adding a plugin array entry causes double-loading (issue #10). Claude Code, Cursor, Windsurf, Cline, Gemini CLI and Codex use plain JSON configs, so the automated path is non-destructive there (`sqz init --only <tool>`).

## How It Works
sqz installs a PreToolUse hook that intercepts bash commands before the AI tool runs them: "Claude → git status → [sqz hook rewrites] → compressed output (85% smaller)".

Compressed:
- Shell output: 45+ per-command formatters (git, cargo, npm/pnpm/yarn, pytest, ruff, go test, docker, kubectl, aws, terraform, gradle, xcodebuild, adb logcat, dotnet, gh, grep/rg, tree, curl, and more)
- JSON: strips nulls, compact encoding, TOON format
- Logs: collapses repeated lines
- Test output: shows failures only (state-machine parsers for Rust, Go, Python, JS, JVM)

Not compressed:
- Stack traces, error messages, secrets: routed to safe mode (0% compression)
- Prompts and the AI's responses: controlled by the AI tool, not sqz

## Supported Tools
| Tool | Integration | Setup |
|---|---|---|
| Claude Code | PreToolUse hook (transparent) | `sqz init` |
| Cursor | PreToolUse hook (transparent) | `sqz init` |
| Windsurf | PreToolUse hook (transparent) | `sqz init` |
| Cline | PreToolUse hook (transparent) | `sqz init` |
| Gemini CLI | BeforeTool hook (transparent) | `sqz init` |
| Kiro | Steering + MCP server | `sqz init` |
| OpenCode | TypeScript plugin (transparent) | `sqz init` |
| Codex CLI | AGENTS.md guidance + MCP server | `sqz init` |
| Zed | AGENTS.md guidance + MCP server | `sqz init` |
| Copilot CLI | preToolUse hook (transparent) | `sqz init` |
| Copilot coding agent (CI) | Repo-level hook, self-bootstraps in the cloud sandbox | `sqz init --ci` + commit |
| Any MCP server | sqz-mcp proxy wraps it, compresses its tool results | see below |
| VS Code | Extension | Install from Marketplace |
| JetBrains | Plugin | Install from Marketplace |
| Chrome | Browser extension | ChatGPT, Claude.ai, Gemini, Grok, Perplexity |
| Firefox | Browser extension | Same sites |

**Covers:** the whole chunk "Uh oh!" (6/11): the GitHub error placeholder and the sqz comment from its header through the Supported Tools table (the chunk ends before the MCP Proxy section).
