> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Gist Comments, Part D: Curated Thoughts Classifier and the sqz README

**In one sentence:** Two gist comments are captured here: a short pitch to use a cheap "system one" classifier (Jev or OpenJev) to label LLM Wiki node types via Curated Thoughts, and a long emailed comment reproducing the README of sqz, a context-compression tool that cut tokens by 24.7% on average across 3,003 real compressions.

## Key points
- The first comment suggests using a fast, low-priced, general-purpose "system one type classifier" like Jev or OpenJev to classify LLM Wiki node types in a knowledge graph, using the Curated Thoughts project (github.com/equationalapplications/curated-thoughts).
- The second comment is an emailed reply (plantdaddy99, Sep 24, 2026, quoting Ojus Chugh's Sep 23, 2026 comment) that promotes sqz (github.com/ojuschugh1/sqz), a "pre-injection context compression and session deduplication" tool for AI coding agents.
- sqz's premise: coding agents spend most input tokens on tool output (build logs, test runs, git status, repeated file reads), and all of it goes into the context window raw and is re-sent on every turn.
- Real session stats: 3,003 compressions, 178,442 tokens saved, 24.7% average reduction, up to 92% on output the model already has; source code, stack traces and secrets pass through untouched (0% by construction).
- Worked example: 5,690 tokens without sqz vs 4,151 with it (27% saved, nothing dropped); `cargo test` with one failure drops from 1,200 to 120 tokens, and a repeated line-range read from 330 to 18.
- Session-level deduplication returns references (about 13 tokens) for content already in context: unchanged `git status` 155 to 13 (92%), lines 41-80 of a file 305 to 16 (95%), identical `cargo test` output 303 to 13 (96%).
- The README is candid about what actually repeats: in 92 counted Claude Code sessions, identical whole-file re-reads were 1 of 542 reads, and line-range re-reads 8.4%.
- sqz is a single Rust binary, deterministic, with no LLM calls, works offline, and every compressed result can be recovered byte-exact with `sqz expand`.

---

## Comment 1: Curated Thoughts and Jev / OpenJev

Page-load noise ("Uh oh! There was an error while loading. Please reload this page.") precedes the comment, which reads:

> Take advantage of the speed and low price of a general purpose, system one type classifier like Jev or OpenJev to classify the LLM Wiki node types in a knowledge graph using Curated Thoughts.

Link given: https://github.com/equationalapplications/curated-thoughts

## Comment 2: sqz (emailed reply by plantdaddy99, Sep 24, 2026)

The body is an email reply quoting Ojus Chugh (Wed, Sep 23, 2026) commenting on the gist as @ojuschugh1, with the header lines (From, Sent, To, Cc, Subject "Re: karpathy/llm-wiki.md") and an ASCII "SQZ" banner. Link: https://github.com/ojuschugh1/sqz

### What sqz is
- Tagline: "Pre-injection context compression and session deduplication for AI coding agents".
- Headline stats: "3,003 compressions · 178,442 tokens saved · 24.7% avg reduction · up to 92% on output the model already has".
- Distribution badges: Crates.io, npm, PyPI, VS Code, Firefox, JetBrains, Discord, Homebrew.
- Problem: "AI coding agents spend most of their input tokens on tool output: build logs, test runs, git status, the same file read again after every edit. All of it goes into the context window raw, and it is re-sent on every turn after that."
- Solution: compress tool output before it enters context. Per-command formatters keep what an agent acts on (failing test, assertion, file:line) and drop the rest. Anything already in context comes back as a short reference. "Source code, stack traces and secrets pass through untouched."
- Setup: `cargo install sqz-cli sqz-mcp` (or brew / `npm i -g sqz-cli` / `pipx install sqz`), then `sqz init` installs hooks, an MCP server and agent guidance for every client it finds.

### Worked example (release binary)

| Command | Without sqz | With sqz | Note |
|---|---|---|---|
| `cat auth.py` (500 lines) | 4,000 tokens | 4,000 | source served in full |
| `cargo test` (1 failure) | 1,200 | 120 | failure, assertion, file:line |
| `sed -n '40,80p' auth.py` | 330 | 18 | `§ref:…:L40-80§` to the earlier read |
| `git status`, unchanged | 160 | 13 | `§ref:…§` |
| **Total** | **5,690** | **4,151** | 27% saved, nothing dropped |

### Token savings
- 24.7% average reduction across 3,003 real compressions; 13-token refs for output the model already has; 100% of agent-critical facts kept in the quality benchmark; 0% by construction on source code, stack traces and secrets.
- One developer's week (`sqz gain`, last 7 days): 04-13 2,329 saved; 04-14 0; 04-15 12,954; 04-16 9,223; 04-17 14,752; 04-18 105,569; 04-19 30,882; 04-20 4,334. Total 178,442 tokens saved.

### Per-command compression (`cargo test -p sqz-engine` benchmarks)

| Content | Before | After | Saved |
|---|---|---|---|
| Repeated log lines | 148 | 62 | 58% |
| Large JSON array | 259 | 142 | 45% |
| JSON API response | 64 | 53 | 17% |
| Git diff | 61 | 54 | 12% |
| Prose/docs | 124 | 121 | 2% |
| Stack trace (safe mode) | 82 | 82 | 0% |

### Session-level deduplication

| Repeat | Without sqz | With sqz | Saved |
|---|---|---|---|
| Unchanged git status run again | 155 | 13 | 92% |
| Lines 41-80 of a 200-line file read earlier | 305 | 16 | 95% |
| Same cargo test output, nothing changed | 303 | 13 | 96% |

### A word on what actually repeats
A user who counted 92 of their own Claude Code sessions found identical whole-file re-reads in 1 of 542 reads, and line-range re-reads in 8.4% of them. So sqz "does not lead with 'the same file read five times'": real repeats are unchanged command output, line ranges of a file already read, and files re-read after a small edit, each with its own reference type. Sessions with noisy command output and repeated commands see the biggest wins.

### Design properties
- "Single Rust binary, deterministic, no LLM calls, works offline. Every compressed result can be recovered byte-exact with `sqz expand`."
- Name disambiguation note: independent project, not affiliated with similarly named compression tools.

### Install
- macOS/Linux: `curl -fsSL https://raw.githubusercontent.com/ojuschugh1/sqz/main/install.sh | sh`
- Windows (PowerShell): `irm .../install.ps1 | iex`
- Any platform: `npm install -g sqz-cli`
- Homebrew: `brew tap ojuschugh1/sqz` then `brew install sqz`
- From source: `cargo install sqz-cli sqz-mcp` (`sqz-cli` provides the `sqz` binary, `sqz-mcp` the MCP server, `sqz-engine` is a library dependency). Needs a C toolchain: build-essential on Linux, Xcode Command Line Tools on macOS, Visual Studio Build Tools ("Desktop development with C++") on Windows; otherwise `cargo install` fails with "linker link.exe not found".
- Then initialize: `sqz init --global` (hooks apply to every project on the machine).

**Covers:** the "Uh oh!" chunk: the Curated Thoughts / Jev comment and the start of the emailed sqz README comment, through the `sqz init --global` install step.
