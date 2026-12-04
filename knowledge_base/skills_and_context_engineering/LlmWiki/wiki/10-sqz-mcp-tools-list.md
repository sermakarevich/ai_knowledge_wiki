> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# sqz-mcp: Recall, Stats, Honest Cost Accounting and How Compression Works

**In one sentence:** This gist comment (the tail of the sqz README, posted under Karpathy's llm-wiki gist) describes how sqz lets agents search past tool output (`sqz recall`), measures its own token savings and "regret" honestly, compresses command output with six deterministic stages, and keeps everything local in SQLite.

## Key points
- Everything flowing through sqz is indexed locally in SQLite FTS5; `sqz recall "connection refused"` (also the `sqz_recall` MCP tool) finds output the agent lost when its context compacted, so it need not re-run the command.
- `sqz stats` example: 3,003 compressions, 721,840 tokens in, 543,398 out, 178,442 saved (24.7% average reduction); cache of 43 entries, 39.1 KB.
- `sqz stats --breakdown` ranks commands by token use; in the example `dedup` saved 93% (249 calls, 45,541 in, 3,237 out), `git status` 86%, `auto` 58%, while `ls -la` saved 0%.
- Token reduction is not automatically billed-cost reduction: with provider prompt caching most context re-transmits at ~90% discount, and lossy compression costs extra turns (cited arXiv:2607.12161).
- `sqz stats --cost` models cached billing (cache write ×1.25 once, cache read ×0.10 per later turn) and prints every assumption; regret signals are quick re-runs (byte-identical output within 2 minutes) and ref expands.
- Design avoids known failure modes: deterministic, query-agnostic compression (never invalidates prompt caches), only new tool output touched, piped/redirected commands never intercepted, and a 16-token net-win gate.
- Compression has six stages: per-command formatters (45+ commands, 12 ecosystems), table compactor, structural summaries (~70% reduction), SHA-256 dedup cache (13-token reference), JSON pipeline with TOON encoding, and safe mode (0% compression for stack traces, secrets, migrations).
- Privacy: zero telemetry, fully offline, all processing local; the data lives in `~/.sqz/sessions.db` (overridable with `SQZ_DB_PATH`). Licence is Elastic License 2.0.

---

## Recall: search everything sqz has seen
Everything is indexed locally (SQLite FTS5, nothing leaves the machine). Example:

```
$ sqz recall "connection refused"
  1. [git · 2h ago]  … curl: (7) Failed to connect: >>connection refused<< on port 5432 …
     full content: sqz expand 3f9a1c05e2d84b17
```

Agents get the same via the `sqz_recall` MCP tool.

## Track your own savings
`sqz gain` shows a daily breakdown; `sqz stats` the cumulative report:

| Metric | Value |
|---|---|
| Compressions | 3,003 |
| Tokens in | 721,840 |
| Tokens out | 543,398 |
| Tokens saved | 178,442 |
| Avg reduction | 24.7% |
| Cache entries | 43 |
| Cache size | 39.1 KB |

`sqz stats --breakdown` ("Top Token Consumers"):

| command | calls | tokens in | out | saved |
|---|---|---|---|---|
| dedup | 249 | 45541 | 3237 | 93% |
| stdin | 51 | 30851 | 24289 | 21% |
| auto | 132 | 18288 | 7740 | 58% |
| echo | 17 | 1050 | 558 | 47% |
| ls -la | 8 | 948 | 948 | 0% |
| cargo build | 7 | 170 | 145 | 15% |
| git status | 4 | 56 | 8 | 86% |

Per-project filtering:

```
sqz stats --project .           # stats for current project only
sqz stats --project list        # list all tracked projects
sqz gain --project .            # daily gains for current project
sqz gain --days 30              # last 30 days instead of 7
sqz gain --days 30 --project .  # combine both
```

Stats are stored locally under `~/.sqz/sessions.db`.

## Honest accounting: cost and regret
> "Token reduction is not automatically billed-cost reduction — with provider prompt caching, most context re-transmits at a ~90% discount, and compression that drops something the agent needed costs extra turns instead (arXiv:2607.12161)."

- `sqz stats --cost`: dollars saved under a prompt-cached model (cache write ×1.25 once, cache read ×0.10 per subsequent turn). Overridable with `--price-in`, `--reread-turns`, `--cache-write-mult`, `--cache-read-mult`. It is the conservative estimate; without caching the savings would bill at full input price every turn.
- `sqz stats` regret signals: quick re-runs (identical output within 2 minutes — the repeat bought nothing) and ref expands (`§ref§` tokens recovered to original bytes). If one command keeps showing up, its formatter needs work.
- Design choices: deterministic and query-agnostic compression; only new tool output touched (history never rewritten); piped or redirected commands never intercepted; 16-token net-win gate skips compressions that would not pay for their own markers.

## How compression works
1. **Per-command formatters** — 45+ commands across 12 ecosystems:

| Ecosystem | Commands |
|---|---|
| Git | status, log, diff, show, stash, remote, fetch, push, pull, commit |
| Rust | cargo build/test/clippy/check/nextest |
| JavaScript | npm/pnpm/yarn/bun install/test/audit/outdated, tsc, eslint, vitest |
| Python | pytest, ruff, mypy, pip |
| Go | go test (incl. -json stream), go build, go vet, golangci-lint |
| Cloud | aws, terraform plan/apply/init, gcloud |
| Containers | docker/podman ps/images/build, kubectl get/describe/logs/apply |
| JVM | gradle build/test, maven |
| Mobile | xcodebuild (build + test), adb logcat |
| .NET | dotnet build/publish/test |
| System | grep/rg, tree, find/fd, ls, curl/wget |
| GitHub | gh pr/issue/run (JSON + table) |

   Unknown commands fall through to the generic pipeline — "no output is ever left uncompressed."
2. **Table compactor** — aligned-column output (ps aux, netstat, database CLIs) collapses padding to two-space separators; the detector is strict (indented lines, code, YAML, JSON never match).
3. **Structural summaries** — code files reduced to imports + function signatures + call graph (~70% reduction).
4. **Dedup cache** — SHA-256 content hash, persistent across sessions. Byte-identical output = 13-token reference; a line range of an already-held file = `§ref:HASH:L40-80§`; a re-read after a small edit = only changed lines. References are served only while the original is in context (30-minute window, tunable via `SQZ_REF_TTL_SECS`, reset on compaction).
5. **JSON pipeline** — strip nulls → project out debug fields → flatten → collapse arrays → TOON encoding (lossless compact format).
6. **Safe mode** — stack traces, secrets, migrations detected by entropy analysis and passed through at 0% compression.

A quality benchmark (`docs/quality-benchmark.md`) measures what each stage drops and never touches.

## Configuration and per-project database
Default preset `~/.sqz/presets/default.toml`: `compression.condense` enabled with `max_repeated_lines = 3`; `compression.strip_nulls` enabled; `budget.warning_threshold = 0.70`, `default_window_size = 200000`.

Everything persisted (stats, dedup cache, sessions) lives in one SQLite file, `~/.sqz/sessions.db`. Set `SQZ_DB_PATH` for per-project storage, e.g. `export SQZ_DB_PATH="$PWD/.sqz/sessions.db"` in `.envrc`. Every surface honors it (shell hook, `sqz stats/gain/expand`, the MCP server via `env`). Absolute paths are preferred because relative ones resolve against the process directory; the parent directory is created if missing (mode 0700).

## Privacy, development, licence, links
- Privacy: zero telemetry (no data, no crash reports), fully offline (air-gapped OK), all processing local.
- Development: `git clone https://github.com/ojuschugh1/sqz.git`, `cargo test --workspace`, `cargo build --release`.
- Licence: Elastic License 2.0 (ELv2) — use, fork, modify freely; no competing hosted service, no removing licence notices.
- Links: docs index, stopping re-reads of files, MCP context compression, quality benchmark, context rot vs compression, comparison, white paper "Pre-Injection Context Compression", token savings benchmark, Discord, changelog, MCP Registry name `io.github.ojuschugh1/sqz`.

## Trailing gist comments
The chunk ends with contributor thanks, email-notification boilerplate, and short later comments: jouskaee-tech (Sep 29, 2026) "useful!!"; caspianmd (Sep 29, 2026) says the gist inspired a "second brain LLM wiki with UI in Caspian" they offer free to clone; Sistema2D (Oct 1, 2026) announces FrameCode-VibeWork v0.20.0 (273 → 103 files, ~30% smaller install, a single PROJECT.md replacing seven profiles, upgrades that protect local changes, ADR validation, four languages); a ShootJackal comment (Oct 1, 2026) begins but is cut off.

**Covers:** the sqz README tail ("Available via tools/list when sqz-mcp is running" through Links) and the following gist comments up to the truncated ShootJackal comment.
